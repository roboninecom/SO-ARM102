"""Bring up the USB follower; read-only unless command:=true is requested."""

import xacro
from ament_index_python.packages import get_package_share_path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def bring_up(context):
    if "mode" in context.launch_configurations:
        raise ValueError(
            "Set mode in the follower calibration YAML and omit the mode launch argument"
        )
    args = {
        key: LaunchConfiguration(key).perform(context)
        for key in ("port", "calibration", "command")
    }
    share = get_package_share_path("so_arm_102_hardware")
    description = get_package_share_path("so_arm_102_description")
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
                str(description / "config/ros2_controllers.yaml"),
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
                "command", default_value="false", choices=["false", "true"]
            ),
            OpaqueFunction(function=bring_up),
        ]
    )
