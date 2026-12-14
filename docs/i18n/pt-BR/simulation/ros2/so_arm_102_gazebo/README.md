[English](../../../../en/simulation/ros2/so_arm_102_gazebo/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_gazebo/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_gazebo/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_gazebo/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_gazebo/README.md) · [Português (Brasil)](README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_gazebo/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_gazebo/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_gazebo/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_gazebo/README.md)

<!-- translated-content -->
# SO-ARM102 · Gazebo Harmonic

O braço segura por contato um cubo de 40 mm de aresta e 20 g, levanta-o cerca de 54 mm e o coloca em outro ponto da mesa. A demonstração verifica a posição dos dois dedos da garra e do cubo.

No ROS 2 Jazzy, use o mesmo domínio ROS para os dois comandos do Gazebo. Escolha um domínio diferente dos usados pela demonstração do MoveIt com hardware simulado e pelo braço físico. Compile e inicie a simulação na raiz do repositório.

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_gazebo
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 launch so_arm_102_gazebo demo.launch.py
```

Em um segundo terminal, execute um ciclo na raiz do repositório.

```bash
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 run so_arm_102_gazebo pick_place
```

Reinicie a simulação para retornar o cubo à posição inicial. Acrescente `gui:=false` ao comando de inicialização para executar sem interface gráfica.

A demonstração usa as mesmas ações `FollowJointTrajectory` de `arm_controller` e `gripper_controller` que o MoveIt. Envie comandos apenas para `clamp1`, em metros por dedo. O Gazebo usa o Bullet Featherstone para espelhar o movimento do segundo dedo.
<!-- /translated-content -->
