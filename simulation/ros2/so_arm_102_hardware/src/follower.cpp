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

class Follower : public hardware_interface::SystemInterface {
  ServoBridge bridge_;
  std::array<std::string, axes> names_;
  std::optional<std::array<double, axes>> last_targets_;
  enum class Control { inactive, active, faulted };
  Control control_ = Control::inactive;
  bool writable_ = false;

  void stop_control() {
    control_ = Control::faulted;
    bridge_.disconnect();
  }

  void fault(const std::exception& error) {
    RCLCPP_ERROR(get_logger(), "%s", error.what());
    stop_control();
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
      set_state(names_[i] + "/position", position);
      set_state(names_[i] + "/velocity", velocity);
      if (seed && writable_) set_command(names_[i] + "/position", position);
    }
    for (const auto& mimic : info_.mimic_joints) {
      const auto& source = info_.joints.at(mimic.mimicked_joint_index).name;
      const auto& target = info_.joints.at(mimic.joint_index).name;
      set_state(target + "/position", mimic.multiplier * get_state(source + "/position") + mimic.offset);
      set_state(target + "/velocity", mimic.multiplier * get_state(source + "/velocity"));
    }
  }

 public:
  Callback on_configure(const State&) override {
    try {
      const auto& p = info_.hardware_parameters;
      writable_ = !info_.joints.at(0).command_interfaces.empty();
      bridge_.start(p.at("bridge_script"), p.at("port"), writable_);
      const auto check = bridge_.request("check " + p.at("calibration_digest"), 3000);
      check.at("names").get_to(names_);
      for (const auto& name : names_) {
        if (!has_state(name + "/position") || !has_state(name + "/velocity") ||
            has_command(name + "/position") != writable_)
          throw std::runtime_error("Unexpected joint interfaces for " + name);
      }
      update(check.at("states"), true);
      control_ = Control::inactive;
      return Callback::SUCCESS;
    } catch (const std::exception& e) {
      fault(e);
      return Callback::ERROR;
    }
  }

  Callback on_activate(const State&) override {
    try {
      if (control_ == Control::faulted)
        throw std::runtime_error("Reconfigure the follower after a fault");
      auto limits = nlohmann::json::array();
      if (writable_) {
        for (const auto& name : names_) {
          const auto& lim = info_.limits.at(name);
          if (!lim.has_position_limits) throw std::runtime_error("Missing URDF limits for " + name);
          limits.push_back({lim.min_position, lim.max_position});
        }
      }
      update(bridge_.request("activate " + limits.dump(), 3000), true);
      last_targets_.reset();
      control_ = Control::active;
      return Callback::SUCCESS;
    } catch (const std::exception& e) {
      fault(e);
      return Callback::ERROR;
    }
  }

  Callback on_deactivate(const State&) override {
    try {
      if (control_ != Control::active) return Callback::SUCCESS;
      if (writable_) bridge_.request("release", 1000);
      control_ = Control::inactive;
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

  Callback on_error(const State&) override {
    stop_control();
    return Callback::SUCCESS;
  }

  Result read(const rclcpp::Time&, const rclcpp::Duration&) override {
    if (control_ == Control::faulted) return Result::ERROR;
    if (control_ != Control::active) return Result::OK;
    try {
      update(bridge_.request("sample", writable_ ? 100 : 200));
      return Result::OK;
    } catch (const std::exception& e) {
      fault(e);
      return Result::ERROR;
    }
  }

  Result write(const rclcpp::Time&, const rclcpp::Duration&) override {
    if (control_ == Control::faulted) return Result::ERROR;
    if (control_ != Control::active || !writable_) return Result::OK;
    try {
      std::array<double, axes> targets;
      for (size_t i = 0; i < axes; ++i) {
        targets[i] = get_command(names_[i] + "/position");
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
