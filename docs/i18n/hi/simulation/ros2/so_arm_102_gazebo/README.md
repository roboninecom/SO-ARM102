[English](../../../../en/simulation/ros2/so_arm_102_gazebo/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_gazebo/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_gazebo/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_gazebo/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_gazebo/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_gazebo/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_gazebo/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_gazebo/README.md) · [हिन्दी](README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_gazebo/README.md)

<!-- translated-content -->
# SO-ARM102 · Gazebo Harmonic

रोबोट की भुजा दोनों जबड़ों के संपर्क से 40 मिमी भुजा और 20 ग्राम द्रव्यमान वाले घन को पकड़ती है, उसे लगभग 54 मिमी उठाती है और मेज़ पर दूसरी जगह रखती है। डेमो दोनों जबड़ों और घन की स्थिति जाँचता है।

ROS 2 Jazzy में दोनों Gazebo कमांड के लिए एक ही ROS डोमेन इस्तेमाल करें। यह डोमेन MoveIt मॉक डेमो और वास्तविक रोबोटिक आर्म के डोमेन से अलग होना चाहिए। रिपॉज़िटरी की मूल डायरेक्टरी से सिमुलेशन को बिल्ड और शुरू करें।

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_gazebo
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 launch so_arm_102_gazebo demo.launch.py
```

दूसरे टर्मिनल में रिपॉज़िटरी की मूल डायरेक्टरी से एक चक्र चलाएँ।

```bash
source install/setup.bash
ROS_DOMAIN_ID=63 ros2 run so_arm_102_gazebo pick_place
```

घन को शुरुआती स्थिति में वापस लाने के लिए सिमुलेशन दोबारा शुरू करें। ग्राफ़िकल इंटरफ़ेस के बिना चलाने के लिए लॉन्च कमांड के अंत में `gui:=false` जोड़ें।

डेमो में MoveIt की तरह ही `arm_controller` और `gripper_controller` के `FollowJointTrajectory` ऐक्शन इस्तेमाल होते हैं। केवल `clamp1` को कमांड दें और एक जबड़े की दूरी मीटर में बताएँ। Gazebo में Bullet Featherstone दूसरे जबड़े को विपरीत दिशा में उतनी ही दूरी तक चलाता है।
<!-- /translated-content -->
