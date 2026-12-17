cmake_minimum_required(VERSION 3.18)
project(so_arm_102_hardware)

find_package(ament_cmake REQUIRED)
find_package(hardware_interface REQUIRED)
find_package(pluginlib REQUIRED)
find_package(rclcpp REQUIRED)
find_package(nlohmann_json REQUIRED)

add_library(${PROJECT_NAME} SHARED src/servo_bridge.cpp src/follower.cpp)
target_compile_features(${PROJECT_NAME} PRIVATE cxx_std_17)
ament_target_dependencies(${PROJECT_NAME} hardware_interface pluginlib rclcpp)
target_link_libraries(${PROJECT_NAME} nlohmann_json::nlohmann_json)
pluginlib_export_plugin_description_file(hardware_interface plugin.xml)
install(TARGETS ${PROJECT_NAME} LIBRARY DESTINATION lib)

# Keep npm out of the source tree and install node_modules beside the scripts.
find_program(NPM_EXECUTABLE npm REQUIRED)
configure_file(package.json package.json COPYONLY)
configure_file(package-lock.json package-lock.json COPYONLY)
set(node_modules "${CMAKE_CURRENT_BINARY_DIR}/node_modules")
add_custom_command(
  OUTPUT "${node_modules}/.installed"
  COMMAND "${NPM_EXECUTABLE}" ci --omit=dev --no-audit --no-fund
  COMMAND "${CMAKE_COMMAND}" -E touch "${node_modules}/.installed"
  DEPENDS package.json package-lock.json
  COMMENT "Installing the STS32XX servo driver"
  VERBATIM)
add_custom_target(servo_driver ALL DEPENDS "${node_modules}/.installed")
install(DIRECTORY scripts/ "${node_modules}"
  DESTINATION share/${PROJECT_NAME}/node USE_SOURCE_PERMISSIONS)

# ros2 run discovers executables in lib/<package>.
set(entrypoints "${CMAKE_CURRENT_BINARY_DIR}/cli")
file(MAKE_DIRECTORY "${entrypoints}")
file(CREATE_LINK "../../share/${PROJECT_NAME}/node/inspect" "${entrypoints}/inspect" SYMBOLIC)
install(DIRECTORY "${entrypoints}/" DESTINATION lib/${PROJECT_NAME} USE_SOURCE_PERMISSIONS
  FILES_MATCHING PATTERN "inspect")
install(DIRECTORY config launch DESTINATION share/${PROJECT_NAME})
if(BUILD_TESTING)
  find_package(ament_cmake_test REQUIRED)
  find_package(Python3 REQUIRED COMPONENTS Interpreter)
  # Each launch needs its own ROS domain when tests run in parallel.
  set(domain 89)
  macro(follower_test name mode scenario)
    ament_add_test(${name}
      COMMAND ${Python3_EXECUTABLE} ${CMAKE_CURRENT_SOURCE_DIR}/test/serial_follower.py ${mode} ${scenario}
      ENV ROS_DOMAIN_ID=${domain} ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
      TIMEOUT 65 GENERATE_RESULT_FOR_RETURN_CODE_ZERO)
    math(EXPR domain "${domain} + 1")
  endmacro()
  ament_add_test(firmware_calibration
    COMMAND node --test ${CMAKE_CURRENT_SOURCE_DIR}/test/firmware_calibration.cjs
    ENV NODE_PATH=${node_modules}
    TIMEOUT 60 GENERATE_RESULT_FOR_RETURN_CODE_ZERO)
  ament_add_test(endstops
    COMMAND ${Python3_EXECUTABLE} ${CMAKE_CURRENT_SOURCE_DIR}/test/calibration.py
    TIMEOUT 60 GENERATE_RESULT_FOR_RETURN_CODE_ZERO)
  follower_test(interactive legacy interactive)
  foreach(scenario read_only trajectory disconnect parent_loss partial rejection drift alarm)
    foreach(mode legacy extended)
      follower_test(${mode}_${scenario} ${mode} ${scenario})
    endforeach()
  endforeach()
  follower_test(wrong_model legacy model)
  follower_test(wrong_version extended version)
  follower_test(stale_calibration legacy calibration)
endif()
ament_package()
