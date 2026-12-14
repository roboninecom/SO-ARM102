[English](../../../../en/simulation/ros2/so_arm_102_gazebo/README.md) · [Русский](README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_gazebo/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_gazebo/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_gazebo/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_gazebo/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_gazebo/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_gazebo/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_gazebo/README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_gazebo/README.md)

<!-- translated-content -->
# SO-ARM102 · Gazebo Harmonic

Манипулятор захватывает куб со стороной 40 мм и массой 20 г за счёт контакта губок, поднимает его примерно на 54 мм и ставит на другое место на столе. Пример проверяет положение обеих губок и куба.

В ROS 2 Jazzy запускайте обе команды Gazebo в одном домене ROS. Для демо MoveIt с имитацией приводов и для реального робота используйте другие домены. Соберите и запустите симуляцию из корня репозитория.

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_gazebo
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 launch so_arm_102_gazebo demo.launch.py
```

Во втором терминале из корня репозитория запустите один цикл.

```bash
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 run so_arm_102_gazebo pick_place
```

Чтобы вернуть куб в исходное положение, перезапустите симуляцию. Для запуска без графики добавьте `gui:=false` к команде запуска.

Как и MoveIt, пример использует действия `FollowJointTrajectory` контроллеров `arm_controller` и `gripper_controller`. Задавайте только `clamp1` в метрах на одну губку. В Gazebo движок Bullet Featherstone обеспечивает зеркальное движение второй губки.
<!-- /translated-content -->
