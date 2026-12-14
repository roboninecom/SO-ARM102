[English](../../../../en/simulation/ros2/so_arm_102_gazebo/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_gazebo/README.md) · [Español](README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_gazebo/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_gazebo/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_gazebo/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_gazebo/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_gazebo/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_gazebo/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_gazebo/README.md)

<!-- translated-content -->
# SO-ARM102 · Gazebo Harmonic

El brazo sujeta por contacto un cubo de 40 mm de lado y 20 g, lo eleva unos 54 mm y lo deja en otro punto de la mesa. La demostración comprueba la posición de ambas mordazas y del cubo.

En ROS 2 Jazzy, usa el mismo dominio ROS para ambos comandos de Gazebo. Elige un dominio distinto al de la demo de MoveIt con hardware simulado y al del brazo físico. Compila e inicia la simulación desde la raíz del repositorio.

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_gazebo
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 launch so_arm_102_gazebo demo.launch.py
```

En una segunda terminal, ejecuta un ciclo desde la raíz del repositorio.

```bash
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 run so_arm_102_gazebo pick_place
```

Reinicia la simulación para devolver el cubo a su posición inicial. Añade `gui:=false` al comando de inicio para ejecutarla sin interfaz gráfica.

La demostración usa las mismas acciones `FollowJointTrajectory` de `arm_controller` y `gripper_controller` que MoveIt. Envía órdenes solo a `clamp1` en metros por mordaza. Gazebo usa Bullet Featherstone para que la segunda mordaza se mueva de forma simétrica.
<!-- /translated-content -->
