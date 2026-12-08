cmake_minimum_required(VERSION 3.8)
project(so_arm_102_moveit_config LANGUAGES NONE)

find_package(ament_cmake REQUIRED)

install(DIRECTORY launch config DESTINATION share/${PROJECT_NAME})
ament_package()
