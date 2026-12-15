from ament_index_python.packages import get_package_share_path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.substitutions import IfElseSubstitution, LaunchConfiguration
from launch_ros.actions import Node
import xacro


def generate_launch_description():
    package = get_package_share_path('so_arm_102_gazebo')
    meshes = get_package_share_path('so_arm_102_description') / 'urdf/meshes'
    robot = xacro.process_file(package / 'config/gazebo.urdf.xacro',
                               mappings={'mesh_prefix': meshes.as_uri()}).toxml()
    gazebo = get_package_share_path('ros_gz_sim') / 'launch/gz_sim.launch.py'
    world = package / 'worlds/pick_place.sdf'
    server = IfElseSubstitution(LaunchConfiguration('gui'), if_value='', else_value='-s ')
    return LaunchDescription([
        DeclareLaunchArgument('gui', default_value='true'),
        IncludeLaunchDescription(str(gazebo), launch_arguments={
            'gz_args': [server, '-r --physics-engine gz-physics-bullet-featherstone-plugin ', str(world)],
            'on_exit_shutdown': 'true',
        }.items()),
        Node(package='ros_gz_bridge', executable='parameter_bridge', arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
            '/model/cube/pose@geometry_msgs/msg/Pose[gz.msgs.Pose',
        ]),
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': robot, 'use_sim_time': True}]),
        Node(package='ros_gz_sim', executable='create',
             arguments=['-world', 'pick_place', '-topic', 'robot_description', '-name', 'so_arm_102']),
        Node(package='controller_manager', executable='spawner',
             arguments=['joint_state_broadcaster', 'arm_controller', 'gripper_controller']),
    ])
