[English](../../../../en/simulation/ros2/so_arm_102_gazebo/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_gazebo/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_gazebo/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_gazebo/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_gazebo/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_gazebo/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_gazebo/README.md) · [日本語](README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_gazebo/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_gazebo/README.md)

<!-- translated-content -->
# SO-ARM102 · Gazebo Harmonic

アームは一辺 40 mm、質量 20 g の立方体を爪の接触でつかみ、約 54 mm 持ち上げてテーブル上の別の場所に置きます。デモでは両方の爪の位置と立方体の位置・姿勢を確認します。

ROS 2 Jazzy では、両方の Gazebo コマンドに同じ ROS ドメインを指定します。MoveIt のモックデモや実機とは異なるドメインを選んでください。リポジトリのルートでビルドし、シミュレーションを起動します。

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_gazebo
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 launch so_arm_102_gazebo demo.launch.py
```

別のターミナルを開き、リポジトリのルートで 1 サイクル実行します。

```bash
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 run so_arm_102_gazebo pick_place
```

シミュレーションを再起動すると立方体が初期位置に戻ります。画面を表示せずに実行するには、起動コマンドの末尾に `gui:=false` を追加します。

このデモは MoveIt と同じく、`arm_controller` と `gripper_controller` の `FollowJointTrajectory` アクションを使用します。`clamp1` にのみ、片側の爪の移動量をメートル単位で指定します。Gazebo は Bullet Featherstone を使い、もう一方の爪を左右対称に動かします。
<!-- /translated-content -->
