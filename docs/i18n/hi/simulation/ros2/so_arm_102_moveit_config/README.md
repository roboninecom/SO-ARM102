[English](../../../../en/simulation/ros2/so_arm_102_moveit_config/README.md) · [Русский](../../../../ru/simulation/ros2/so_arm_102_moveit_config/README.md) · [Español](../../../../es/simulation/ros2/so_arm_102_moveit_config/README.md) · [Français](../../../../fr/simulation/ros2/so_arm_102_moveit_config/README.md) · [Deutsch](../../../../de/simulation/ros2/so_arm_102_moveit_config/README.md) · [Português (Brasil)](../../../../pt-BR/simulation/ros2/so_arm_102_moveit_config/README.md) · [简体中文](../../../../zh-CN/simulation/ros2/so_arm_102_moveit_config/README.md) · [日本語](../../../../ja/simulation/ros2/so_arm_102_moveit_config/README.md) · [हिन्दी](README.md) · [العربية](../../../../ar/simulation/ros2/so_arm_102_moveit_config/README.md)

<!-- translated-content -->
# SO-ARM102 · MoveIt 2

रिपॉज़िटरी की मूल डायरेक्टरी से सिम्युलेटेड फ़ॉलोअर बिल्ड और शुरू करें:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_moveit_config
source install/setup.bash
ros2 launch so_arm_102_moveit_config demo.launch.py
```

उसी डायरेक्टरी में दूसरे टर्मिनल से जॉइंट-स्पेस उदाहरण चलाएँ:

```bash
source install/setup.bash
ros2 run so_arm_102_moveit_config mock_demo
```

भुजा डिब्बे के चारों ओर जाती है। जॉइंट फ़ीडबैक से दोनों जबड़ों की 20 mm, 41.5 mm और बंद स्थिति की पुष्टि होती है। केवल `clamp1` को कमांड दी जाती है (प्रति जबड़ा मीटर में)। बिना ग्राफ़िक्स परीक्षण के लिए `rviz:=false` दें। इनवर्स काइनेमैटिक्स `link5_1` की स्थिति तय करता है; पाँच अक्षों से औज़ार का हर अभिविन्यास स्वतंत्र रूप से तय नहीं हो सकता।
<!-- /translated-content -->
