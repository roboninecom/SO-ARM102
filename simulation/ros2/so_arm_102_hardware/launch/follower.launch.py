"""Bring up the USB follower; read-only unless command:=true is requested."""

from pathlib import Path

import xacro
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def bring_up(context):
    args = {
        key: LaunchConfiguration(key).perform(context)
        for key in ("port", "calibration", "mode", "command", "backend")
    }
    if args["backend"] == "node" and args["command"] == "true":
        raise ValueError("backend:=node supports read-only feedback")
    share = Path(get_package_share_directory("so_arm_102_hardware"))
    moveit = Path(get_package_share_directory("so_arm_102_moveit_config"))
    args["mesh_prefix"] = "package://so_arm_102_description/urdf/meshes"
    model = xacro.process_file(str(share / "config/follower.urdf.xacro"), mappings=args)
    controllers = ["joint_state_broadcaster"]
    if args["command"] == "true":
        controllers.extend(["arm_controller", "gripper_controller"])
    return [
        Node(
            package="robot_state_publisher",
            executable="robot_state_publisher",
            parameters=[{"robot_description": model.toxml()}],
        ),
        Node(
            package="controller_manager",
            executable="ros2_control_node",
            output="screen",
            parameters=[
                str(moveit / "config/ros2_controllers.yaml"),
                {"update_rate": 30},
            ],
        ),
        Node(package="controller_manager", executable="spawner", arguments=controllers),
    ]


def generate_launch_description():
    return LaunchDescription(
        [
            DeclareLaunchArgument("port", description="USB adapter device path"),
            DeclareLaunchArgument(
                "calibration",
                description="Absolute path to the measured follower calibration",
            ),
            DeclareLaunchArgument(
                "backend", default_value="native", choices=["native", "node"]
            ),
            DeclareLaunchArgument(
                "mode", default_value="legacy", choices=["legacy", "extended"]
            ),
            DeclareLaunchArgument(
                "command", default_value="false", choices=["false", "true"]
            ),
            OpaqueFunction(function=bring_up),
        ]
    )
