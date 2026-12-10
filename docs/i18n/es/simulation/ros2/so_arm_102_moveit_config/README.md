[English](../../../../en/simulation/ros2/so_arm_102_moveit_config/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_moveit_config/README.md) · [Español](README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_moveit_config/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_moveit_config/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_moveit_config/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_moveit_config/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_moveit_config/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_moveit_config/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_moveit_config/README.md)

<!-- translated-content -->
# SO-ARM102 · MoveIt 2

Desde la raíz del repositorio, compila e inicia el seguidor simulado:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_moveit_config
source install/setup.bash
ros2 launch so_arm_102_moveit_config demo.launch.py
```

En otra terminal del mismo directorio, ejecuta el ejemplo en espacio articular:

```bash
source install/setup.bash
ros2 run so_arm_102_moveit_config mock_demo
```

El brazo rodea una caja. La realimentación verifica ambas mordazas a 20 mm, 41.5 mm y cerradas. Solo se controla `clamp1` (metros por mordaza). Usa `rviz:=false` sin interfaz gráfica. La cinemática inversa controla la posición de `link5_1`; cinco ejes no permiten elegir cualquier orientación de la herramienta.
<!-- /translated-content -->
