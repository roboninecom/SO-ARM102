from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder


def generate_launch_description():
    package = 'so_arm_102_moveit_config'
    config = Path(get_package_share_directory(package)) / 'config'
    controllers = Path(get_package_share_directory('so_arm_102_description')) / 'config/ros2_controllers.yaml'
    model = (MoveItConfigsBuilder('so_arm_102', package_name=package)
             .robot_description(file_path='config/mock.urdf.xacro', mappings={
                 'mesh_prefix': 'package://so_arm_102_description/urdf/meshes'})
             .robot_description_semantic(file_path='config/so_arm_102.srdf')
             .trajectory_execution(file_path='config/moveit_controllers.yaml')
             .planning_pipelines(pipelines=['ompl'])
             .to_moveit_configs())
    model.planning_pipelines["ompl"].setdefault("arm", {})["longest_valid_segment_fraction"] = 0.002
    nodes = [
        DeclareLaunchArgument('rviz', default_value='true'),
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[model.robot_description, {'publish_frequency': 60.0}]),
        Node(package='controller_manager', executable='ros2_control_node',
             parameters=[str(controllers)]),
        Node(package='controller_manager', executable='spawner',
             arguments=['joint_state_broadcaster', 'arm_controller', 'gripper_controller']),
        Node(package='moveit_ros_move_group', executable='move_group', output='screen',
             parameters=[model.to_dict(), {'publish_robot_description_semantic': True}]),
        Node(package='rviz2', executable='rviz2',
             arguments=['-d', str(config / 'moveit.rviz')],
             parameters=[model.to_dict()], condition=IfCondition(LaunchConfiguration('rviz'))),
    ]
    return LaunchDescription(nodes)
