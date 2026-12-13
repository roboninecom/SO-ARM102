from ament_index_python.packages import get_package_share_path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from so_arm_102_moveit_config import move_group_node, moveit_config


def generate_launch_description():
    config = get_package_share_path('so_arm_102_moveit_config') / 'config'
    controllers = get_package_share_path('so_arm_102_description') / 'config/ros2_controllers.yaml'
    model = moveit_config('config/mock.urdf.xacro', {
        'mesh_prefix': 'package://so_arm_102_description/urdf/meshes'})
    nodes = [
        DeclareLaunchArgument('rviz', default_value='true'),
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[model.robot_description, {'publish_frequency': 60.0}]),
        Node(package='controller_manager', executable='ros2_control_node',
             parameters=[str(controllers)]),
        Node(package='controller_manager', executable='spawner',
             arguments=['joint_state_broadcaster', 'arm_controller', 'gripper_controller']),
        move_group_node(model),
        Node(package='rviz2', executable='rviz2',
             arguments=['-d', str(config / 'moveit.rviz')],
             parameters=[model.to_dict()], condition=IfCondition(LaunchConfiguration('rviz'))),
    ]
    return LaunchDescription(nodes)
