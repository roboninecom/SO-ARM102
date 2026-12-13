"""Shared planning and trajectory settings for mock and physical followers."""

from ament_index_python.packages import get_package_prefix
from launch.actions import Shutdown
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder


def moveit_config(xacro, mappings):
    model = (
        MoveItConfigsBuilder("so_arm_102", package_name="so_arm_102_moveit_config")
        .robot_description(file_path=xacro, mappings=mappings)
        .robot_description_semantic(file_path="config/so_arm_102.srdf")
        .trajectory_execution(file_path="config/moveit_controllers.yaml")
        .planning_pipelines(pipelines=["ompl"])
        .to_moveit_configs()
    )
    ompl = model.planning_pipelines["ompl"]
    ompl.setdefault("arm", {})["longest_valid_segment_fraction"] = 0.002
    # TOTG also applies its default 0.001 threshold to jaw travel in metres.
    ompl.setdefault("totg", {})["min_angle_change"] = 1e-6
    return model


def move_group_node(model):
    # Keep the controller plugin loaded through move_group teardown on Jazzy.
    prefix = get_package_prefix("moveit_simple_controller_manager")
    return Node(
        package="moveit_ros_move_group", executable="move_group", output="screen",
        parameters=[model.to_dict(), {
            "allow_trajectory_execution": True,
            "publish_robot_description_semantic": True,
        }],
        additional_env={"LD_PRELOAD": f"{prefix}/lib/libmoveit_simple_controller_manager.so"},
        on_exit=[Shutdown(reason="MoveIt exited")],
    )
