"""Launch a read-only follower, trajectory controllers or interactive MoveIt."""

import json
import subprocess
from copy import deepcopy
from math import tau
from pathlib import Path
from xml.etree import ElementTree as ET

import xacro
import yaml
from ament_index_python.packages import get_package_prefix, get_package_share_path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction, Shutdown
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder

HARDWARE = get_package_share_path("so_arm_102_hardware")
XACRO = str(HARDWARE / "config/follower.urdf.xacro")


def use_fold_meshes(robot):
    # The fitted boxes overlap before the forearm touches the shoulder.
    for name in ("link1_1", "link3_1"):
        link = robot.find(f"link[@name='{name}']")
        for box in link.findall("collision"):
            link.remove(box)
        collision = ET.SubElement(link, "collision")
        for tag in ("origin", "geometry"):
            collision.append(deepcopy(link.find(f"visual/{tag}")))


def apply_limits(robot, axes, limits, powered):
    for joint in robot.findall("joint"):
        name = joint.get("name")
        jaw = name in ("clamp1", "clamp2")
        if joint.get("type") != "revolute" and not (powered and jaw):
            continue
        key = "clamp1" if jaw else name
        axis = axes[key]
        minimum, maximum = limits[key]
        if jaw:
            zero = axis["closed_count"]
            scale = (0.0415 if name == "clamp1" else -0.0415) / (axis["open_count"] - zero)
        else:
            zero = axis["zero_count"]
            scale = axis["direction"] * tau / 4096

        # Only hand-guided feedback can include travel beyond saved stops.
        margin = 0 if powered else axis.get("clearance_counts", 0)
        lo, hi = sorted(((minimum - margin - zero) * scale, (maximum + margin - zero) * scale))
        limit = joint.find("limit")
        if powered:
            lo = max(lo, float(limit.get("lower")))
            hi = min(hi, float(limit.get("upper")))
            speed = axis.get("speed_counts_s")
            if lo >= hi or type(speed) is not int or speed <= 0:
                raise ValueError(f"Invalid travel or speed_counts_s for {name}")
            limit.set("velocity", str(min(abs(scale) * speed, float(limit.get("velocity")))))
        limit.set("lower", str(lo))
        limit.set("upper", str(hi))


def follower_description(args, limits):
    powered = args["command"] != "false"
    mappings = dict(args, command=str(powered).lower())
    moveit = None
    if args["command"] == "interactive":
        moveit = (
            MoveItConfigsBuilder("so_arm_102", package_name="so_arm_102_moveit_config")
            .robot_description(file_path=XACRO, mappings=mappings)
            .robot_description_semantic(file_path="config/so_arm_102.srdf")
            .trajectory_execution(file_path="config/moveit_controllers.yaml")
            .planning_pipelines(pipelines=["ompl"])
            .to_moveit_configs()
        )
        xml = moveit.robot_description["robot_description"]
    else:
        xml = xacro.process_file(XACRO, mappings=mappings).toxml()

    robot = ET.fromstring(xml)
    use_fold_meshes(robot)
    if limits is not None:
        axes = yaml.safe_load(Path(args["calibration"]).read_text())["joints"]
        apply_limits(robot, axes, limits, powered)
    xml = ET.tostring(robot, encoding="unicode")
    if moveit:
        moveit.robot_description["robot_description"] = xml
    return xml, moveit


def interactive_nodes(moveit):
    ompl = moveit.planning_pipelines["ompl"]
    # TOTG also applies its default 0.001 threshold to jaw travel in metres.
    ompl.setdefault("totg", {})["min_angle_change"] = 1e-6
    ompl.setdefault("arm", {})["longest_valid_segment_fraction"] = 0.002
    params = [moveit.to_dict(), {"allow_trajectory_execution": True, "publish_robot_description_semantic": True}]
    # Keep the controller plugin loaded through move_group teardown on Jazzy.
    prefix = get_package_prefix("moveit_simple_controller_manager")
    return [
        Node(
            package="moveit_ros_move_group", executable="move_group", output="screen",
            parameters=params,
            additional_env={"LD_PRELOAD": f"{prefix}/lib/libmoveit_simple_controller_manager.so"},
            on_exit=[Shutdown(reason="MoveIt exited")],
        ),
        Node(
            package="rviz2", executable="rviz2", parameters=params,
            arguments=["-d", str(HARDWARE / "config/interactive.rviz")],
            condition=IfCondition(LaunchConfiguration("rviz")),
            on_exit=[Shutdown(reason="RViz closed")],
        ),
    ]


def bring_up(context):
    if "mode" in context.launch_configurations:
        raise ValueError("Set mode in the follower calibration YAML and omit the mode launch argument")
    args = {key: LaunchConfiguration(key).perform(context) for key in ("port", "calibration", "command")}
    controllers = ["joint_state_broadcaster"]
    if args["command"] != "false":
        controllers.extend(["arm_controller", "gripper_controller"])

    # The controllers-only launch needs no planning model. Its bridge reads limits directly.
    limits = None
    if args["command"] != "true":
        limits = json.loads(subprocess.check_output(
            ["node", str(HARDWARE / "node/inspect"), args["port"], "--limits"], timeout=8
        ))
    xml, moveit = follower_description(args, limits)
    nodes = interactive_nodes(moveit) if moveit else []

    def after_spawn(event, context):
        if context.is_shutdown:
            return []
        if event.returncode:
            return [Shutdown(reason="Follower controllers failed to start")]
        return nodes

    description = get_package_share_path("so_arm_102_description")
    return [
        Node(
            package="robot_state_publisher", executable="robot_state_publisher",
            parameters=[{"robot_description": xml}],
            on_exit=[Shutdown(reason="Robot state publisher exited")],
        ),
        Node(
            package="controller_manager", executable="ros2_control_node", output="screen",
            additional_env={"SO102_PREVIEW_LIMITS": json.dumps(limits)},
            parameters=[str(description / "config/ros2_controllers.yaml"), {"update_rate": 30}],
            on_exit=[Shutdown(reason="Controller manager exited")],
        ),
        Node(
            package="controller_manager", executable="spawner",
            arguments=controllers, on_exit=after_spawn,
        ),
    ]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("port", description="USB adapter device path"),
        DeclareLaunchArgument("calibration", description="Absolute path to the follower calibration"),
        DeclareLaunchArgument("command", default_value="false", choices=["false", "true", "interactive"]),
        DeclareLaunchArgument("rviz", default_value="true", description="Show RViz in interactive mode"),
        OpaqueFunction(function=bring_up),
    ])
