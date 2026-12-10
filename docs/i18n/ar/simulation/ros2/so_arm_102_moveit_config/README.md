[English](../../../../en/simulation/ros2/so_arm_102_moveit_config/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_moveit_config/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_moveit_config/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_moveit_config/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_moveit_config/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_moveit_config/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_moveit_config/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_moveit_config/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_moveit_config/README.md) · [العربية](README.md)

<!-- translated-content -->
# SO-ARM102 · MoveIt 2

من جذر المستودع، ابنِ الذراع التابعة الافتراضية وشغّلها:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_moveit_config
source install/setup.bash
ros2 launch so_arm_102_moveit_config demo.launch.py
```

من نافذة طرفية ثانية في المجلد نفسه شغّل مثال الحركة في فضاء المفاصل:

```bash
source install/setup.bash
ros2 run so_arm_102_moveit_config mock_demo
```

تتحرك الذراع حول صندوق. تؤكد قراءات المفاصل وصول كل فك إلى 20 مم ثم 41.5 مم ثم الإغلاق. يتلقى `clamp1` وحده الأوامر (بالمتر لكل فك). استخدم `rviz:=false` للاختبار دون واجهة رسومية. تستهدف الحركيات العكسية موضع `link5_1`؛ ولا تتيح المحاور الخمسة تحديد أي اتجاه للأداة بصورة مستقلة.
<!-- /translated-content -->
