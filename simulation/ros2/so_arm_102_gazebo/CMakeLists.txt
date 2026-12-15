cmake_minimum_required(VERSION 3.8)
project(so_arm_102_gazebo LANGUAGES NONE)

find_package(ament_cmake REQUIRED)
install(DIRECTORY config launch worlds DESTINATION share/${PROJECT_NAME})
install(PROGRAMS scripts/pick_place DESTINATION lib/${PROJECT_NAME})
ament_package()
