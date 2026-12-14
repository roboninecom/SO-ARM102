[English](../../../../en/simulation/ros2/so_arm_102_gazebo/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_gazebo/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_gazebo/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_gazebo/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_gazebo/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_gazebo/README.md) · [简体中文](README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_gazebo/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_gazebo/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_gazebo/README.md)

<!-- translated-content -->
# SO-ARM102 · Gazebo Harmonic

机械臂通过夹爪接触抓住边长 40 mm、质量 20 g 的立方体，将其抬高约 54 mm，再放到桌面上的另一处。演示程序会检查两侧夹爪的位置和立方体的位姿。

在 ROS 2 Jazzy 中，两条 Gazebo 命令应使用同一个 ROS 域。请选择与 MoveIt 模拟硬件演示和实体机械臂不同的域。从仓库根目录构建并启动仿真。

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_gazebo
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 launch so_arm_102_gazebo demo.launch.py
```

打开第二个终端，在仓库根目录运行一个抓放周期。

```bash
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 run so_arm_102_gazebo pick_place
```

重新启动仿真可将立方体复位。如需无界面运行，请在启动命令末尾添加 `gui:=false`。

演示程序与 MoveIt 使用相同的 `arm_controller` 和 `gripper_controller` 的 `FollowJointTrajectory` 动作。只向 `clamp1` 发送指令，数值为单侧夹爪的位移，单位为米。Gazebo 使用 Bullet Featherstone 使另一侧夹爪做镜像运动。
<!-- /translated-content -->
