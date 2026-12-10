[English](../../../../en/simulation/ros2/so_arm_102_moveit_config/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_moveit_config/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_moveit_config/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_moveit_config/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_moveit_config/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_moveit_config/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_moveit_config/README.md) · [日本語](README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_moveit_config/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_moveit_config/README.md)

<!-- translated-content -->
# SO-ARM102 · MoveIt 2

リポジトリのルートで模擬フォロワーをビルドして起動します。

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_moveit_config
source install/setup.bash
ros2 launch so_arm_102_moveit_config demo.launch.py
```

同じディレクトリで別の端末を開き、関節空間のサンプルを実行します。

```bash
source install/setup.bash
ros2 run so_arm_102_moveit_config mock_demo
```

アームは箱を避けて移動します。関節のフィードバックで両方の爪が 20 mm、41.5 mm、閉位置に達したことを確認します。指令は `clamp1` のみで、単位は爪ごとのメートルです。画面なしで試すには `rviz:=false` を指定します。逆運動学は `link5_1` の位置を目標とし、五軸では任意の工具姿勢を独立に指定できません。
<!-- /translated-content -->
