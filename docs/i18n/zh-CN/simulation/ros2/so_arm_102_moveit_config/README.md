[English](../../../../en/simulation/ros2/so_arm_102_moveit_config/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_moveit_config/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_moveit_config/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_moveit_config/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_moveit_config/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_moveit_config/README.md) · [简体中文](README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_moveit_config/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_moveit_config/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_moveit_config/README.md)

<!-- translated-content -->
# SO-ARM102 · MoveIt 2

在仓库根目录编译并启动模拟从臂：

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_moveit_config
source install/setup.bash
ros2 launch so_arm_102_moveit_config demo.launch.py
```

在同一目录打开第二个终端，运行关节空间示例：

```bash
source install/setup.bash
ros2 run so_arm_102_moveit_config mock_demo
```

机械臂绕过箱子。关节反馈验证两个夹爪分别移动到 20 mm、41.5 mm 并闭合。仅向 `clamp1` 发送指令（每个夹爪的位移，单位为米）。无图形界面测试请使用 `rviz:=false`。逆运动学以 `link5_1` 的位置为目标，五个轴无法独立指定任意工具姿态。
<!-- /translated-content -->
