cmake_minimum_required(VERSION 3.8)
project(so_arm_102_moveit_config LANGUAGES NONE)

find_package(ament_cmake REQUIRED)
find_package(ament_cmake_python REQUIRED)

ament_python_install_module(scripts/so_arm_102_moveit_config.py)

install(PROGRAMS scripts/mock_demo.py scripts/mock_demo DESTINATION lib/${PROJECT_NAME})
install(DIRECTORY launch config DESTINATION share/${PROJECT_NAME})
ament_package()
