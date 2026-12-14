[English](../../../../en/simulation/ros2/so_arm_102_gazebo/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_gazebo/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_gazebo/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_gazebo/README.md) · [Deutsch](README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_gazebo/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_gazebo/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_gazebo/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_gazebo/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_gazebo/README.md)

<!-- translated-content -->
# SO-ARM102 · Gazebo Harmonic

Der Arm greift einen 40 mm großen und 20 g schweren Würfel durch den Kontakt der Greifbacken, hebt ihn etwa 54 mm an und setzt ihn an einer anderen Stelle auf dem Tisch ab. Die Demo prüft die Position beider Backen und des Würfels.

Verwenden Sie unter ROS 2 Jazzy für beide Gazebo-Befehle dieselbe ROS-Domäne. Wählen Sie eine andere Domäne als für die MoveIt-Mock-Demo und den realen Arm. Bauen und starten Sie die Simulation im Stammverzeichnis des Repositorys.

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_gazebo
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 launch so_arm_102_gazebo demo.launch.py
```

Führen Sie in einem zweiten Terminal im Stammverzeichnis des Repositorys einen Zyklus aus.

```bash
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 run so_arm_102_gazebo pick_place
```

Ein Neustart der Simulation setzt den Würfel zurück. Für den Start ohne grafische Oberfläche hängen Sie `gui:=false` an den Startbefehl an.

Wie MoveIt verwendet die Demo die Aktionen `FollowJointTrajectory` von `arm_controller` und `gripper_controller`. Steuern Sie nur `clamp1` an und geben Sie den Weg pro Backe in Metern an. Gazebo spiegelt die Bewegung der zweiten Backe mit Bullet Featherstone.
<!-- /translated-content -->
