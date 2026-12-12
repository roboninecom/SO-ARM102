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
# Keep the native modules and JS entry points together for Node's local lookup.
set(bundle "${CMAKE_CURRENT_SOURCE_DIR}/vendor/so-arm-102-node-runtime-0.1.0.tgz")
set(node_modules "${CMAKE_CURRENT_BINARY_DIR}/node/package/node_modules")
set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS "${bundle}")
file(REMOVE_RECURSE "${node_modules}")
file(ARCHIVE_EXTRACT INPUT "${bundle}" DESTINATION "${CMAKE_CURRENT_BINARY_DIR}/node")
install(DIRECTORY scripts/ "${node_modules}"
  DESTINATION share/${PROJECT_NAME}/node USE_SOURCE_PERMISSIONS)

# ros2 run discovers executables in lib/<package>.
set(entrypoints "${CMAKE_CURRENT_BINARY_DIR}/cli")
file(MAKE_DIRECTORY "${entrypoints}")
foreach(cli inspect import_calibration)
  file(CREATE_LINK "../../share/${PROJECT_NAME}/node/${cli}" "${entrypoints}/${cli}" SYMBOLIC)
endforeach()
install(DIRECTORY "${entrypoints}/" DESTINATION lib/${PROJECT_NAME} USE_SOURCE_PERMISSIONS)
install(DIRECTORY config launch DESTINATION share/${PROJECT_NAME})
if(BUILD_TESTING)
  find_package(ament_cmake_test REQUIRED)
  find_package(Python3 REQUIRED COMPONENTS Interpreter)
  function(follower_test name domain)
    ament_add_test(${name}
      COMMAND ${Python3_EXECUTABLE} ${CMAKE_CURRENT_SOURCE_DIR}/test/serial_follower.py ${ARGN}
      ENV ROS_DOMAIN_ID=${domain} ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
      TIMEOUT 65 GENERATE_RESULT_FOR_RETURN_CODE_ZERO)
  endfunction()
  ament_add_test(firmware_calibration
    COMMAND node --test ${CMAKE_CURRENT_SOURCE_DIR}/test/firmware_calibration.cjs
    ENV NODE_PATH=${node_modules}
    TIMEOUT 60 GENERATE_RESULT_FOR_RETURN_CODE_ZERO)
  ament_add_test(calibration
    COMMAND ${Python3_EXECUTABLE} ${CMAKE_CURRENT_SOURCE_DIR}/test/calibration.py
    TIMEOUT 60 GENERATE_RESULT_FOR_RETURN_CODE_ZERO)
  # Paired tests use adjacent, isolated ROS domains.
  function(follower_pair scenario domain)
    math(EXPR extended_domain "${domain} + 1")
    follower_test(legacy_${scenario} ${domain} legacy ${scenario})
    follower_test(extended_${scenario} ${extended_domain} extended ${scenario})
  endfunction()
  follower_pair(read_only 91)
  follower_pair(trajectory 93)
  follower_pair(disconnect 95)
  follower_pair(parent_loss 101)
  follower_pair(interactive 103)
  follower_test(extended_rejection 97 extended rejection)
  follower_test(wrong_model 98 legacy model)
  follower_test(wrong_version 99 extended version)
  follower_test(stale_calibration 100 legacy calibration)
endif()
ament_package()
