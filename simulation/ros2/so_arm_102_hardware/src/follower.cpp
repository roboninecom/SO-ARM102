#include <yaml-cpp/yaml.h>

#include <algorithm>
#include <array>
#include <cmath>
#include <hardware_interface/system_interface.hpp>
#include <pluginlib/class_list_macros.hpp>
#include <optional>
#include <random>
#include <rclcpp/rclcpp.hpp>
#include <thread>

#include "feedback_bridge.hpp"
#include "sts_bus.hpp"

namespace so102 {
using Callback = hardware_interface::CallbackReturn;
using Result = hardware_interface::return_type;
using State = rclcpp_lifecycle::State;
constexpr double radians_per_tick = 6.283185307179586 / 4096;
constexpr double jaw_travel = 0.0415;
constexpr size_t axes = 6;
const std::array<std::string, axes> names = {"base_to_link1",  "link1_to_link2", "link2_to_link3",
                                             "link3_to_link4", "link4_to_link5", "clamp1"};

void require(bool condition, const std::string& message) {
  if (!condition) throw std::runtime_error(message);
}
int field(const YAML::Node& n, const char* name, int low, int high) {
  int v = n[name].as<int>();
  require(v >= low && v <= high, std::string("Invalid ") + name);
  return v;
}

Bytes profile(const YAML::Node& n) {
  Bytes b;
  for (auto key : {"kpQ8", "kdQ8", "kiQ8"}) append16(b, field(n, key, 0, 65535));
  int effort = field(n, "effortLimit", 1, 1000);
  append16(b, field(n, "integralLimit", 0, effort));
  append16(b, effort);
  append16(b, field(n, "velocityLimit", 1, 65535));
  append16(b, field(n, "accelerationLimit", 1, 30000));
  b.push_back(field(n, "velocityFilterQ8", 1, 255));
  b.push_back(field(n, "rampTimeMs", 1, 255));
  const auto ff = n["velocityFeedforward"];
  int cap = field(ff, "effortLimit", 0, effort);
  for (auto key : {"positiveGainQ8", "negativeGainQ8"})
    append16(b, field(ff, key, 0, cap ? 65535 : 0));
  append16(b, cap);
  append16(b, field(n, "gravitySlewEffortPerS", 1, 10000));
  return b;
}

struct Axis {
  int zero{}, minimum{}, maximum{}, model{}, speed{}, legacy_rate_scale{1};
  double scale{}, lower{}, upper{}, position{}, velocity{}, command{};
  int last_target{};
  std::optional<int> homing_offset;
  Bytes config;
};

class Follower : public hardware_interface::SystemInterface {
  std::array<Axis, axes> motors_{};
  double mirror_{}, mirror_velocity_{};
  Bus bus_;
  FeedbackBridge bridge_;
  bool node_feedback_{};
  bool extended_{}, writable_{}, owns_torque_{}, active_{}, fault_{};
  uint16_t session_{}, sequence_{};
  Clock::time_point last_sample_{};

  void torque(bool enable) {
    Bytes params{40, 1};
    for (uint8_t id = 1; id <= axes; ++id) {
      params.push_back(id);
      params.push_back(enable);
    }
    bus_.broadcast(0x83, params);
  }
  bool release() noexcept {
    active_ = false;
    if (!owns_torque_) return true;
    owns_torque_ = false;
    try {
      torque(false);
      for (uint8_t id = 1; id <= axes; ++id) {
        require(bus_.read(id, 40, 1)[0] == 0, "Torque still enabled on ID " + std::to_string(id));
      }
      return true;
    } catch (const std::exception& e) {
      RCLCPP_ERROR(get_logger(), "Torque-off delivery unconfirmed: %s", e.what());
    }
    return false;
  }
  void fail(const std::exception& e) {
    RCLCPP_ERROR(get_logger(), "%s", e.what());
    release();
    bridge_.close();
    bus_.close();
    fault_ = true;
  }

  void load_axes() {
    auto root = YAML::LoadFile(info_.hardware_parameters.at("calibration"));
    for (size_t i = 0; i < axes; ++i) {
      auto& a = motors_[i];
      const auto n = root["joints"][names[i]];
      a.model = field(n, "model_number", 0, 65535);
      a.homing_offset.reset();
      if (n["homing_offset"]) a.homing_offset = field(n, "homing_offset", -2047, 2047);
      a.minimum = field(n, "min_count", 0, 32767);
      a.maximum = field(n, "max_count", a.minimum + 1, 32767);
      if (i == axes - 1) {
        a.zero = field(n, "closed_count", a.minimum, a.maximum);
        int open = field(n, "open_count", a.minimum, a.maximum);
        require(open != a.zero, "Gripper endpoints must differ");
        a.scale = jaw_travel / (open - a.zero);
      } else {
        a.zero = field(n, "zero_count", a.minimum, a.maximum);
        int sign = field(n, "direction", -1, 1);
        require(sign != 0, "Joint direction must be +1 or -1");
        a.scale = sign * radians_per_tick;
      }
      if (writable_) {
        const auto& lim = info_.limits.at(names[i]);
        require(lim.has_position_limits, "Missing URDF limits for " + names[i]);
        a.lower = lim.min_position;
        a.upper = lim.max_position;
        a.speed = field(n, "speed_counts_s", 1, 32767);
        if (extended_) {
          a.config = profile(n["extension"]);
          require(a.speed <= int(word(a.config, 10)), "Speed exceeds extension profile");
        }
      }
    }
  }

  void preflight() {
    const auto tables = node_feedback_ ? bridge_.request("info", 3000) : YAML::Node();
    for (size_t i = 0; i < axes; ++i) {
      auto& a = motors_[i];
      uint8_t id = i + 1;
      Bytes table;
      if (node_feedback_) {
        for (const auto& value : tables[i]) table.push_back(value.as<unsigned>());
      } else {
        table = bus_.read(id, 3, 39);
      }
      require(table.size() == 39, "Invalid servo metadata");
      require(int(word(table, 0)) == a.model, "Unexpected servo model on " + names[i]);
      require(table[33 - 3] == 0 && table[30 - 3] <= 1,
              "Expected absolute position mode and unit resolution");
      const int low = word(table, 9 - 3), high = word(table, 11 - 3);
      if (a.homing_offset) {
        const unsigned raw = word(table, 31 - 3);
        const int offset = (raw & 0x800 ? -1 : 1) * static_cast<int>(raw & 0x7ff);
        require(offset == *a.homing_offset && low == a.minimum && high == a.maximum,
                "LeRobot calibration differs from servo on " + names[i]);
      }
      if (writable_) {
        require(table[40 - 3] == 0,
                "Support the arm and disable existing torque before activation");
        require(low == high || (a.minimum >= low && a.maximum <= high),
                "Calibration exceeds servo limits");
        const auto status = bus_.read(id, 55, 11);
        require(status[0] == 1 && status[9] == 0 && status[10] == 0,
                "Expected locked EEPROM, no pending writes or alarms");
        // Native legacy goal speed is scaled according to the saved servo configuration.
        if (!extended_) {
          const auto motion = bus_.read(id, 82, 3);
          a.legacy_rate_scale = (table[18 - 3] & 4) ? 1 : std::max(1, int(motion[0]));
          const int min_speed =
              std::max(a.legacy_rate_scale, motion[1] * std::max(1, int(motion[0])));
          require(a.speed >= min_speed && a.speed <= int(motion[2]) * 50,
                  "Requested speed outside saved legacy speed limits on " + names[i]);
        }
      }
      if (extended_ && !node_feedback_) {
        auto caps = bus_.read(id, 0x90, 8, true);
        require(caps == Bytes{'A', 'R', 'M', 'C', 9, 0, 0, 1},
                "Expected STS extension v9.0 on " + names[i]);
      }
    }
  }

  void sample(bool startup = false) {
    const auto rows = node_feedback_ ? bridge_.request("sample", 100) : YAML::Node();
    auto now = Clock::now();
    double dt = std::chrono::duration<double>(now - last_sample_).count();
    for (size_t i = 0; i < axes; ++i) {
      auto& a = motors_[i];
      double count, speed = 0;
      if (node_feedback_) {
        require(rows[i].IsSequence() && rows[i].size() == 2, "Invalid Node feedback row");
        count = rows[i][0].as<double>();
        speed = rows[i][1].as<double>() * a.scale;
        require(std::isfinite(speed), "Invalid Node feedback velocity");
      } else if (extended_) {
        auto data = bus_.read(i + 1, 0xc1, 32, true);
        // With power off v9 still reports measured position; readiness applies to a live session.
        require(!data[28] && word(data, 30) <= (owns_torque_ ? 2 : 150),
                "Stale measurement or servo alarm on " + names[i]);
        if (owns_torque_) {
          constexpr unsigned ready_flags = 0x01 | 0x02 | 0x10 | 0x20 | 0x80;
          require(word(data, 6) == session_ && (word(data, 12) & ready_flags) == ready_flags &&
                      word(data, 8) == sequence_,
                  "Unready session or rejected extension target on " + names[i]);
        }
        auto q8 = [&](size_t offset) {
          uint32_t bits = word(data, offset) | (uint32_t(word(data, offset + 2)) << 16);
          return (bits >= 0x80000000u ? double(bits) - 4294967296.0 : double(bits)) / 256.0;
        };
        count = q8(14);
        speed = q8(18) * a.scale;
      } else {
        auto data = bus_.read(i + 1, 40, 26);
        require(!data[25], "Servo alarm on " + names[i]);
        require(!owns_torque_ || (data[0] == 1 && int(word(data, 2)) == a.last_target),
                "Legacy torque or goal readback mismatch on " + names[i]);
        count = word(data, 16);
      }
      if (!extended_ && !startup && dt > 0) speed = ((count - a.zero) * a.scale - a.position) / dt;
      require(count >= a.minimum - 0.5 && count <= a.maximum + 0.5,
              "Feedback outside calibrated travel on " + names[i]);
      a.position = (count - a.zero) * a.scale;
      a.velocity = speed;
      if (startup) {
        a.command = a.position;
        a.last_target = std::lround(count);
      }
    }
    last_sample_ = now;
    mirror_ = -motors_.back().position;
    mirror_velocity_ = -motors_.back().velocity;
  }

  void send_targets(const std::array<int, axes>& ticks) {
    Bytes packet;
    if (extended_) {
      ++sequence_;
      append16(packet, session_);
    } else
      packet = {42, 2};
    for (size_t i = 0; i < axes; ++i) {
      packet.push_back(i + 1);
      if (extended_) {
        append16(packet, sequence_);
        uint32_t q8 = uint32_t(ticks[i]) << 8;
        append16(packet, q8);
        append16(packet, q8 >> 16);
        append16(packet, motors_[i].speed);
      } else
        append16(packet, ticks[i]);
      motors_[i].last_target = ticks[i];
    }
    bus_.broadcast(extended_ ? 0x9a : 0x83, packet);
  }

 public:
  ~Follower() override { release(); }
  Callback on_init(const hardware_interface::HardwareComponentInterfaceParams& params) override {
    if (SystemInterface::on_init(params) != Callback::SUCCESS) return Callback::ERROR;
    try {
      auto mode = info_.hardware_parameters.at("mode");
      require(mode == "legacy" || mode == "extended", "Unknown control mode");
      extended_ = mode == "extended";
      writable_ = info_.hardware_parameters.at("command") == "true";
      const auto backend = info_.hardware_parameters.find("backend");
      if (backend != info_.hardware_parameters.end()) {
        require(backend->second == "native" || backend->second == "node", "Unknown feedback backend");
        node_feedback_ = backend->second == "node";
      }
      require(!node_feedback_ || !writable_, "Node backend supports read-only feedback");
      load_axes();
      return Callback::SUCCESS;
    } catch (const std::exception& e) {
      RCLCPP_ERROR(get_logger(), "%s", e.what());
      return Callback::ERROR;
    }
  }

  std::vector<hardware_interface::StateInterface> export_state_interfaces() override {
    std::vector<hardware_interface::StateInterface> result;
    for (size_t i = 0; i < axes; ++i) {
      result.emplace_back(names[i], "position", &motors_[i].position);
      result.emplace_back(names[i], "velocity", &motors_[i].velocity);
    }
    result.emplace_back("clamp2", "position", &mirror_);
    result.emplace_back("clamp2", "velocity", &mirror_velocity_);
    return result;
  }
  std::vector<hardware_interface::CommandInterface> export_command_interfaces() override {
    std::vector<hardware_interface::CommandInterface> result;
    if (writable_)
      for (size_t i = 0; i < axes; ++i)
        result.emplace_back(names[i], "position", &motors_[i].command);
    return result;
  }
  Callback on_configure(const State&) override {
    try {
      const auto& port = info_.hardware_parameters.at("port");
      if (node_feedback_)
        bridge_.start(info_.hardware_parameters.at("bridge_script"), port, extended_ ? "extended" : "legacy");
      else
        bus_.open(port);
      preflight();
      sample(true);
      fault_ = false;
      return Callback::SUCCESS;
    } catch (const std::exception& e) {
      fail(e);
      return Callback::ERROR;
    }
  }
  Callback on_activate(const State&) override {
    try {
      if (fault_) throw std::runtime_error("Reconfigure the follower after a fault");
      preflight();
      sample(true);
      if (writable_) {
        for (size_t i = 0; i < axes; ++i) {
          const auto& a = motors_[i];
          require(a.position >= a.lower - 1e-8 && a.position <= a.upper + 1e-8,
                  "Startup position outside URDF limits on " + names[i]);
        }
        session_ = std::uniform_int_distribution<unsigned>(1, 65535)(rng_);
        sequence_ = 0;
        owns_torque_ = true;  // Any partial setup must also be disarmed on failure.
        for (size_t i = 0; i < axes; ++i) {
          auto& a = motors_[i];
          if (extended_) {
            bus_.write_extension(i + 1, 0xa0, a.config);
            require(bus_.read(i + 1, 0xa0, 24, true) == a.config,
                    "Extension profile readback mismatch");
            Bytes select{1};
            append16(select, session_);
            bus_.write_extension(i + 1, 0xb8, select);
          } else {
            // Seed the present position and bounded speed before enabling any motor.
            Bytes hold{42, 6, static_cast<uint8_t>(i + 1)};
            append16(hold, a.last_target);
            append16(hold, 0);
            append16(hold, a.speed / a.legacy_rate_scale);
            bus_.broadcast(0x83, hold);
            require(bus_.read(i + 1, 42, 6) == Bytes(hold.begin() + 3, hold.end()),
                    "Legacy hold readback mismatch");
          }
        }
        torque(true);
        std::this_thread::sleep_for(std::chrono::milliseconds(5));
        sample();
      }
      active_ = true;
      return Callback::SUCCESS;
    } catch (const std::exception& e) {
      fail(e);
      return Callback::ERROR;
    }
  }
  Callback on_deactivate(const State&) override {
    return release() ? Callback::SUCCESS : Callback::ERROR;
  }
  Callback on_cleanup(const State&) override {
    release();
    bridge_.close();
    bus_.close();
    return Callback::SUCCESS;
  }
  Callback on_shutdown(const State&) override {
    const bool released = release();
    bridge_.close();
    bus_.close();
    return released ? Callback::SUCCESS : Callback::ERROR;
  }
  Callback on_error(const State&) override {
    release();
    bridge_.close();
    bus_.close();
    return Callback::SUCCESS;
  }

  Result read(const rclcpp::Time&, const rclcpp::Duration&) override {
    if (!active_) return fault_ ? Result::ERROR : Result::OK;
    try {
      sample();
      return Result::OK;
    } catch (const std::exception& e) {
      fail(e);
      return Result::ERROR;
    }
  }
  Result write(const rclcpp::Time&, const rclcpp::Duration&) override {
    if (!active_ || !writable_) return fault_ ? Result::ERROR : Result::OK;
    try {
      std::array<int, axes> ticks;
      bool changed = false;
      for (size_t i = 0; i < axes; ++i) {
        const auto& a = motors_[i];
        require(
            std::isfinite(a.command) && a.command >= a.lower - 1e-8 && a.command <= a.upper + 1e-8,
            "Command outside URDF limits on " + names[i]);
        ticks[i] = std::lround(a.zero + a.command / a.scale);
        require(ticks[i] >= a.minimum && ticks[i] <= a.maximum,
                "Command outside calibrated range on " + names[i]);
        changed |= ticks[i] != a.last_target;
      }
      if (changed) send_targets(ticks);
      return Result::OK;
    } catch (const std::exception& e) {
      fail(e);
      return Result::ERROR;
    }
  }

 private:
  std::random_device rng_;
};
}  // namespace so102
PLUGINLIB_EXPORT_CLASS(so102::Follower, hardware_interface::SystemInterface)
