# SO-ARM102 · MoveIt 2

<!-- documentation-languages -->
[English](../../../docs/i18n/en/simulation/ros2/so_arm_102_moveit_config/README.md) · [Русский](../../../docs/i18n/ru/simulation/ros2/so_arm_102_moveit_config/README.md) · [Español](../../../docs/i18n/es/simulation/ros2/so_arm_102_moveit_config/README.md) · [Français](../../../docs/i18n/fr/simulation/ros2/so_arm_102_moveit_config/README.md) · [Deutsch](../../../docs/i18n/de/simulation/ros2/so_arm_102_moveit_config/README.md) · [Português (Brasil)](../../../docs/i18n/pt-BR/simulation/ros2/so_arm_102_moveit_config/README.md) · [简体中文](../../../docs/i18n/zh-CN/simulation/ros2/so_arm_102_moveit_config/README.md) · [日本語](../../../docs/i18n/ja/simulation/ros2/so_arm_102_moveit_config/README.md) · [हिन्दी](../../../docs/i18n/hi/simulation/ros2/so_arm_102_moveit_config/README.md) · [العربية](../../../docs/i18n/ar/simulation/ros2/so_arm_102_moveit_config/README.md)
<!-- /documentation-languages -->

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
