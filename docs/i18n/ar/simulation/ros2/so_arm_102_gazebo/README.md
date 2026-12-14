[English](../../../../en/simulation/ros2/so_arm_102_gazebo/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_gazebo/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_gazebo/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_gazebo/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_gazebo/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_gazebo/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_gazebo/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_gazebo/README.md) · [हिन्दी](../../../../hi/simulation/ros2/so_arm_102_gazebo/README.md) · [العربية](README.md)

<!-- translated-content -->
# SO-ARM102 · Gazebo Harmonic

تمسك الذراع بمكعب طول ضلعه 40 مم وكتلته 20 غرامًا عن طريق تلامس الفكّين معه، وترفعه نحو 54 مم ثم تضعه في موقع آخر على الطاولة. يتحقق العرض من موضع الفكّين والمكعب.

في ROS 2 Jazzy، استخدم نطاق ROS نفسه لأمرَي Gazebo. اختر نطاقًا مختلفًا عن نطاق عرض MoveIt بالعتاد الوهمي ونطاق الذراع الحقيقية. ابنِ المحاكاة وشغّلها من المجلد الجذر للمستودع.

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_gazebo
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 launch so_arm_102_gazebo demo.launch.py
```

شغّل دورة واحدة من المجلد الجذر للمستودع في نافذة طرفية ثانية.

```bash
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 run so_arm_102_gazebo pick_place
```

أعد تشغيل المحاكاة لإرجاع المكعب إلى موضعه الأصلي. أضف `gui:=false` إلى أمر التشغيل للعمل دون واجهة رسومية.

يستخدم العرض إجراءات `FollowJointTrajectory` نفسها التي يستخدمها MoveIt مع `arm_controller` و`gripper_controller`. أرسل الأوامر إلى `clamp1` فقط، وحدد مسافة حركة الفك الواحد بالمتر. يستخدم Gazebo محرك Bullet Featherstone لتحريك الفك الثاني بشكل متناظر.
<!-- /translated-content -->
