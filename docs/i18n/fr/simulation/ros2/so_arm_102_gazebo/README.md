[English](../../../../en/simulation/ros2/so_arm_102_gazebo/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_gazebo/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_gazebo/README.md) · [Français](README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_gazebo/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_gazebo/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_gazebo/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_gazebo/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_gazebo/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_gazebo/README.md)

<!-- translated-content -->
# SO-ARM102 · Gazebo Harmonic

Le bras saisit par contact un cube de 40 mm de côté et de 20 g, le soulève d’environ 54 mm et le dépose ailleurs sur la table. La démo vérifie la position des deux mors et du cube.

Sous ROS 2 Jazzy, utilisez le même domaine ROS pour les deux commandes Gazebo. Choisissez un domaine distinct de ceux de la démo MoveIt avec matériel simulé et du bras physique. Compilez et lancez la simulation depuis la racine du dépôt.

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_gazebo
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 launch so_arm_102_gazebo demo.launch.py
```

Dans un second terminal, exécutez un cycle depuis la racine du dépôt.

```bash
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 run so_arm_102_gazebo pick_place
```

Relancez la simulation pour remettre le cube à sa position initiale. Ajoutez `gui:=false` à la commande de lancement pour désactiver l’interface graphique.

Comme MoveIt, la démo utilise les actions `FollowJointTrajectory` de `arm_controller` et `gripper_controller`. Commandez uniquement `clamp1`, en mètres par mors. Gazebo utilise Bullet Featherstone pour reproduire le mouvement symétrique du second mors.
<!-- /translated-content -->
