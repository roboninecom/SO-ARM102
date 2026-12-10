[English](../../../../en/simulation/ros2/so_arm_102_moveit_config/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_moveit_config/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_moveit_config/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_moveit_config/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_moveit_config/README.md) · [Português (Brasil)](README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_moveit_config/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_moveit_config/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_moveit_config/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_moveit_config/README.md)

<!-- translated-content -->
# SO-ARM102 · MoveIt 2

Na raiz do repositório, compile e inicie o braço seguidor simulado:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_moveit_config
source install/setup.bash
ros2 launch so_arm_102_moveit_config demo.launch.py
```

Em outro terminal no mesmo diretório, execute o exemplo em espaço articular:

```bash
source install/setup.bash
ros2 run so_arm_102_moveit_config mock_demo
```

O braço contorna uma caixa. O retorno das juntas confirma ambas as garras em 20 mm, 41.5 mm e fechadas. Apenas `clamp1` recebe comandos (metros por garra). Use `rviz:=false` para testar sem interface gráfica. A cinemática inversa visa a posição de `link5_1`; cinco eixos não permitem escolher livremente qualquer orientação da ferramenta.
<!-- /translated-content -->
