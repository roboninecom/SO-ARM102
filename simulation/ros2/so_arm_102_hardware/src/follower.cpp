#include <array>
#include <cmath>
#include <hardware_interface/system_interface.hpp>
#include <nlohmann/json.hpp>
#include <optional>
#include <pluginlib/class_list_macros.hpp>
#include <rclcpp/rclcpp.hpp>
#include <stdexcept>

#include "servo_bridge.hpp"

namespace so102 {
using Callback = hardware_interface::CallbackReturn;
using Result = hardware_interface::return_type;
using State = rclcpp_lifecycle::State;
constexpr size_t axes = 6;
const std::array<std::string, axes> names = {"base_to_link1",  "link1_to_link2", "link2_to_link3",
                                             "link3_to_link4", "link4_to_link5", "clamp1"};

class Follower : public hardware_interface::SystemInterface {
  ServoBridge bridge_;
  std::optional<std::array<double, axes>> last_targets_;
  bool writable_{}, active_{}, fault_{};

  void fault(const std::exception& error) {
    RCLCPP_ERROR(get_logger(), "%s", error.what());
    active_ = false;
    fault_ = true;
    bridge_.close();
  }

  void update(const nlohmann::json& rows, bool seed = false) {
    if (!rows.is_array() || rows.size() != axes)
      throw std::runtime_error("Invalid joint feedback");
    for (size_t i = 0; i < axes; ++i) {
      const auto& row = rows[i];
      if (!row.is_array() || row.size() != 2 || !row[0].is_number() || !row[1].is_number())
        throw std::runtime_error("Invalid joint feedback row");
      const auto position = row[0].get<double>();
      const auto velocity = row[1].get<double>();
      set_state(names[i] + "/position", position);
      set_state(names[i] + "/velocity", velocity);
      if (seed && writable_) set_command(names[i] + "/position", position);
      if (names[i] == "clamp1") {
        set_state("clamp2/position", -position);
        set_state("clamp2/velocity", -velocity);
      }
    }
  }

 public:
  Callback on_configure(const State&) override {
    try {
      const auto& p = info_.hardware_parameters;
      writable_ = has_command("base_to_link1/position");
      bridge_.start(p.at("bridge_script"), p.at("port"), writable_, p.at("calibration"));
      update(bridge_.request("check", 3000), true);
      fault_ = false;
      return Callback::SUCCESS;
    } catch (const std::exception& e) {
      fault(e);
      return Callback::ERROR;
    }
  }

  Callback on_activate(const State&) override {
    try {
      if (fault_) throw std::runtime_error("Reconfigure the follower after a fault");
      auto limits = nlohmann::json::array();
      if (writable_) {
        for (const auto& name : names) {
          const auto& lim = info_.limits.at(name);
          if (!lim.has_position_limits) throw std::runtime_error("Missing URDF limits for " + name);
          limits.push_back({lim.min_position, lim.max_position});
        }
      }
      update(bridge_.request("activate " + limits.dump(), 3000), true);
      last_targets_.reset();
      active_ = true;
      return Callback::SUCCESS;
    } catch (const std::exception& e) {
      fault(e);
      return Callback::ERROR;
    }
  }

  Callback on_deactivate(const State&) override {
    try {
      if (active_ && writable_) bridge_.request("release", 1000);
      active_ = false;
      return Callback::SUCCESS;
    } catch (const std::exception& e) {
      fault(e);
      return Callback::ERROR;
    }
  }
  Callback on_cleanup(const State& s) override {
    auto result = on_deactivate(s);
    bridge_.close();
    return result;
  }
  Callback on_shutdown(const State& s) override { return on_cleanup(s); }
  Callback on_error(const State& s) override { return on_cleanup(s); }

  Result read(const rclcpp::Time&, const rclcpp::Duration&) override {
    if (!active_) return fault_ ? Result::ERROR : Result::OK;
    try {
      update(bridge_.request("sample", writable_ ? 100 : 200));
      return Result::OK;
    } catch (const std::exception& e) {
      fault(e);
      return Result::ERROR;
    }
  }

  Result write(const rclcpp::Time&, const rclcpp::Duration&) override {
    if (!active_ || !writable_) return fault_ ? Result::ERROR : Result::OK;
    try {
      std::array<double, axes> targets;
      for (size_t i = 0; i < axes; ++i) {
        targets[i] = get_command(names[i] + "/position");
        if (!std::isfinite(targets[i])) throw std::runtime_error("Invalid joint command");
      }
      if (last_targets_ != targets) {
        if (bridge_.request("targets " + nlohmann::json(targets).dump(), 100) != true)
          throw std::runtime_error("Node servo bridge did not acknowledge targets");
        last_targets_ = targets;
      }
      return Result::OK;
    } catch (const std::exception& e) {
      fault(e);
      return Result::ERROR;
    }
  }
};
}  // namespace so102
PLUGINLIB_EXPORT_CLASS(so102::Follower, hardware_interface::SystemInterface)
