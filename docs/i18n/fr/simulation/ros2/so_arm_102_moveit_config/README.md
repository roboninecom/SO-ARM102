[English](../../../../en/simulation/ros2/so_arm_102_moveit_config/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_moveit_config/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_moveit_config/README.md) · [Français](README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_moveit_config/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_moveit_config/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_moveit_config/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_moveit_config/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_moveit_config/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_moveit_config/README.md)

<!-- translated-content -->
# SO-ARM102 · MoveIt 2

Depuis la racine du dépôt, compilez et lancez le bras suiveur simulé :

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_moveit_config
source install/setup.bash
ros2 launch so_arm_102_moveit_config demo.launch.py
```

Dans un second terminal, depuis le même répertoire, lancez l’exemple en coordonnées articulaires :

```bash
source install/setup.bash
ros2 run so_arm_102_moveit_config mock_demo
```

Le bras contourne une boîte. Le retour de position confirme les deux mors à 20 mm, à 41.5 mm et en position fermée. Seul `clamp1` reçoit la consigne (mètres par mors). Utilisez `rviz:=false` sans interface graphique. La cinématique inverse cible la position de `link5_1` ; cinq axes ne permettent pas de choisir librement toute orientation de l’outil.
<!-- /translated-content -->
