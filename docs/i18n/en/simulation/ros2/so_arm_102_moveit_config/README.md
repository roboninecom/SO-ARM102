[English](README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_moveit_config/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_moveit_config/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_moveit_config/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_moveit_config/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_moveit_config/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_moveit_config/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_moveit_config/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_moveit_config/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_moveit_config/README.md)

<!-- translated-content -->
# SO-ARM102 · MoveIt 2

From the repository root, build and launch the mock follower:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_moveit_config
source install/setup.bash
ros2 launch so_arm_102_moveit_config demo.launch.py
```

In a second terminal at the same directory, run the joint-space example:

```bash
source install/setup.bash
ros2 run so_arm_102_moveit_config mock_demo
```

The arm moves around a box. Joint feedback verifies both jaws at 20 mm, 41.5 mm and closed. Only `clamp1` is commanded (metres per jaw). Use `rviz:=false` for headless testing. Cartesian IK targets the position of `link5_1`; the five axes cannot independently set every tool orientation.
<!-- /translated-content -->
