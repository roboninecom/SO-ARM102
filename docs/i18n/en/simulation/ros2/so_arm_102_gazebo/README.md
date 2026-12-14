[English](README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_gazebo/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_gazebo/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_gazebo/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_gazebo/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_gazebo/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_gazebo/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_gazebo/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_gazebo/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_gazebo/README.md)

<!-- translated-content -->
# SO-ARM102 · Gazebo Harmonic

The arm grasps a 40 mm, 20 g cube by contact, lifts it about 54 mm and places it back on the table at a new location. The demo checks both jaws and the cube pose.

On ROS 2 Jazzy, use the same ROS domain for both Gazebo commands. Choose a different domain from the MoveIt mock demo and physical arm. Build and launch from the repository root.

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_gazebo
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 launch so_arm_102_gazebo demo.launch.py
```

In a second terminal at the repository root, run one cycle.

```bash
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 run so_arm_102_gazebo pick_place
```

Restart the launch to reset the cube. Append `gui:=false` to the launch command for a headless run.

The demo uses the same `FollowJointTrajectory` actions as MoveIt on `arm_controller` and `gripper_controller`. Command only `clamp1` in metres per jaw. Gazebo uses Bullet Featherstone to mirror the second jaw.
<!-- /translated-content -->
