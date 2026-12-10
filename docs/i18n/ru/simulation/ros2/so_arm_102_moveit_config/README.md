[English](../../../../en/simulation/ros2/so_arm_102_moveit_config/README.md) · [Русский](README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_moveit_config/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_moveit_config/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_moveit_config/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_moveit_config/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_moveit_config/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_moveit_config/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_moveit_config/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_moveit_config/README.md)

<!-- translated-content -->
# SO-ARM102 · MoveIt 2

В корне репозитория соберите и запустите модель ведомой руки:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_moveit_config
source install/setup.bash
ros2 launch so_arm_102_moveit_config demo.launch.py
```

Во втором терминале из того же каталога запустите пример движения по суставам:

```bash
source install/setup.bash
ros2 run so_arm_102_moveit_config mock_demo
```

Рука обходит коробку. Обратная связь подтверждает положения обеих губок: 20 мм, 41.5 мм и закрыто. Команда подаётся только на `clamp1` (метры на губку). Для проверки без графики укажите `rviz:=false`. Обратная кинематика задаёт положение `link5_1`; пять осей не позволяют произвольно выбирать любую ориентацию инструмента.
<!-- /translated-content -->
