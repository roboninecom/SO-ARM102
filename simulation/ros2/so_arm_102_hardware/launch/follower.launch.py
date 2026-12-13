"""Launch a read-only follower, trajectory controllers or interactive MoveIt."""

import json
import os
import subprocess
from xml.etree import ElementTree as ET

import xacro
from ament_index_python.packages import get_package_share_path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo, OpaqueFunction, Shutdown
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from so_arm_102_moveit_config import move_group_node, moveit_config

HARDWARE = get_package_share_path("so_arm_102_hardware")
XACRO = str(HARDWARE / "config/follower.urdf.xacro")


def apply_limits(xml, joint_bounds, powered):
    """Preview shows calibrated travel. Powered motion must also fit the URDF."""
    robot = ET.fromstring(xml)
    for name, bounds in joint_bounds.items():
        bounds = bounds.copy()
        limit = robot.find(f"joint[@name='{name}']/limit")
        if limit is None:
            raise ValueError(f"Missing URDF limits for {name}")
        if powered:
            bounds["lower"] = max(bounds["lower"], float(limit.get("lower")))
            for key in ("upper", "velocity"):
                bounds[key] = min(bounds[key], float(limit.get(key)))
        if bounds["lower"] >= bounds["upper"]:
            raise ValueError(f"Invalid travel for {name}")
        limit.attrib.update({key: str(value) for key, value in bounds.items()})
    return ET.tostring(robot, encoding="unicode")


def follower_description(port, command):
    powered = command != "false"
    access = "command" if powered else "read-only"
    snapshot = json.loads(subprocess.check_output(
        [str(HARDWARE / "node/inspect"), port, "--bounds", access], timeout=8,
    ))
    mappings = dict(port=port, command=str(powered).lower(), calibration_digest=snapshot["digest"])
    moveit = None
    if command == "interactive":
        moveit = moveit_config(XACRO, mappings)
        xml = moveit.robot_description["robot_description"]
    else:
        xml = xacro.process_file(XACRO, mappings=mappings).toxml()
    xml = apply_limits(xml, snapshot["bounds"], powered)
    if moveit:
        moveit.robot_description["robot_description"] = xml
    return xml, moveit, snapshot


def interactive_nodes(moveit):
    nodes = [move_group_node(moveit)]
    if os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"):
        nodes.append(Node(
            package="rviz2", executable="rviz2", parameters=[moveit.to_dict()],
            arguments=["-d", str(HARDWARE / "config/interactive.rviz")],
            on_exit=[Shutdown(reason="RViz closed")],
        ))
    else:
        nodes.append(LogInfo(msg="No display available. Running MoveIt without RViz."))
    return nodes


def bring_up(context):
    if "calibration" in context.launch_configurations or "mode" in context.launch_configurations:
        raise ValueError("Place one calibration JSON and optional motion.json in the so_arm_102 config directory")
    port = LaunchConfiguration("port").perform(context)
    command = LaunchConfiguration("command").perform(context)
    controllers = ["joint_state_broadcaster"]
    if command != "false":
        controllers.extend(["arm_controller", "gripper_controller"])

    xml, moveit, snapshot = follower_description(port, command)
    nodes = interactive_nodes(moveit) if moveit else []

    def after_spawn(event, context):
        if context.is_shutdown:
            return []
        if event.returncode:
            return [Shutdown(reason="Follower controllers failed to start")]
        return nodes

    description = get_package_share_path("so_arm_102_description")
    return [
        LogInfo(msg=f"Verified follower calibration {snapshot['file']}"),
        Node(
            package="robot_state_publisher", executable="robot_state_publisher",
            parameters=[{"robot_description": xml}],
            on_exit=[Shutdown(reason="Robot state publisher exited")],
        ),
        Node(
            package="controller_manager", executable="ros2_control_node", output="screen",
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
        DeclareLaunchArgument("command", default_value="false", choices=["false", "true", "interactive"],
                              description="Read only, enable trajectory controllers, or enable MoveIt with RViz"),
        OpaqueFunction(function=bring_up),
    ])
