[English](../../../../en/simulation/ros2/so_arm_102_moveit_config/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_moveit_config/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_moveit_config/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_moveit_config/README.md) · [Deutsch](README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_moveit_config/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_moveit_config/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_moveit_config/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_moveit_config/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_moveit_config/README.md)

<!-- translated-content -->
# SO-ARM102 · MoveIt 2

Im Stammverzeichnis des Repositorys den simulierten Folgearm bauen und starten:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_moveit_config
source install/setup.bash
ros2 launch so_arm_102_moveit_config demo.launch.py
```

In einem zweiten Terminal im selben Verzeichnis das Beispiel im Gelenkraum starten:

```bash
source install/setup.bash
ros2 run so_arm_102_moveit_config mock_demo
```

Der Arm umfährt eine Box. Die Gelenkrückmeldung bestätigt beide Backen bei 20 mm, 41.5 mm und in geschlossener Stellung. Nur `clamp1` erhält einen Sollwert (Meter pro Backe). Ohne Grafik `rviz:=false` verwenden. Die inverse Kinematik steuert die Position von `link5_1`; mit fünf Achsen ist die Werkzeugorientierung nicht beliebig wählbar.
<!-- /translated-content -->
