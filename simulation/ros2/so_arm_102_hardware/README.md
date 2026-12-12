# SO-ARM102 USB follower on ROS 2 Jazzy

One USB adapter at 1 Mbaud serves all six motors. The hardware plugin supports standard STS position commands (`mode:=legacy`, default) and STS32XX extension v9.0 (`mode:=extended`). Both publish the same joint states and expose the #61 arm and gripper trajectory actions when commands are enabled.

## Build and inspect

From the repository root:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_hardware
source install/setup.bash
ls -l /dev/serial/by-id/
ros2 run so_arm_102_hardware inspect /dev/ttyACM0
```

Use your adapter's device path, preferably its stable by-ID link. The user needs serial device access (typically the `dialout` group). Stop other users of the bus. `inspect` reads each motor's raw model number, corrected encoder count, saved limits and torque state, and exits.

## Calibrate the follower

Use the [SO-ARM 102 LeRobot plugin](../../../docs/lerobot.md) to calibrate the follower. If this arm already has a calibration, use its saved JSON. Import it from a sourced ROS workspace.

```bash
ros2 run so_arm_102_hardware import_lerobot_calibration /path/to/so102_follower.json follower.yaml
```

The importer runs offline. It maps the five arm joints into URDF coordinates, using mid-travel for the first four and the calibrated CAD pose for wrist roll. For the reversed gripper, the high count is closed and the low count is open (0.0415 m per jaw). ROS checks motor models, saved limits and homing offsets against the connected arm at startup. After recalibrating in LeRobot, import the new JSON to a new file.

Verify zero positions and joint directions in read-only mode. Set `speed_counts_s` per joint before enabling commands. Extended command mode also needs the motor profiles described below.

## Bring up and command

```bash
ros2 launch so_arm_102_hardware follower.launch.py port:=/dev/ttyACM0 calibration:=/absolute/path/follower.yaml
ros2 topic echo /joint_states --once
```

Run the second command in another sourced terminal. This default launch is read-only. Check each displayed joint and its sign by moving the supported arm by hand.

Stop the read-only launch before starting command mode. Support the arm, start with torque off, and choose a modest `speed_counts_s` for each joint. Use `command:=true` and the desired `mode`. Torque enable starts by holding the measured pose. The launch starts `arm_controller/follow_joint_trajectory` (five angles in radians) and `gripper_controller/follow_joint_trajectory` (one jaw in metres), both using `control_msgs/action/FollowJointTrajectory`. Commands must satisfy both the model and calibrated limits. The plugin does not write EEPROM.

In extended command mode add an `extension` mapping under **each** joint using the firmware motor profile fields, including explicit `accelerationLimit` and `rampTimeMs`. Use profiles qualified for the actual arm. The driver probes all six v9.0 capabilities, applies and reads back each RAM profile, starts a fresh session, and checks readiness and the last accepted target sequence for every servo. The speed cap remains fixed for each motor during streaming. Gravity feedforward is not sent. The servo plans locally, so timed multi-axis tracking needs measurement on the physical arm. [Firmware profiles and field units](https://github.com/roboninecom/STS32XX-Firmware/blob/c079717/host/arm-control/README.md)

The first serial timeout, alarm, invalid feedback or rejected command stops further command writes and reports a hardware error. The driver attempts torque-off for the six configured IDs when it owns motor power. A disconnected USB cable prevents delivery. An extended servo can finish its last target and hold it. Support the mechanism, verify motor power locally and restore the connection before restarting bring-up. Normal deactivation also requests torque-off. [Firmware behavior on host loss](https://github.com/roboninecom/STS32XX-Firmware/blob/c079717/DETAILED_DOCUMENTATION.md#if-host-commands-stop-arriving)

## Optional Node.js feedback

Use `backend:=node` with the read-only launch to read all six servos through the STS32XX Node.js driver. Both `mode:=legacy` and `mode:=extended` are supported. The controller manager starts the bridge and reports a hardware error if it stops responding.

With Node.js 20+ on `PATH`, run these commands from the STS32XX-Firmware checkout to install the driver in a separate directory.

```bash
npm pack --workspace sts32xx-servo-driver --pack-destination /tmp
npm install --prefix "$HOME/.local/share/so102-node" /tmp/sts32xx-servo-driver-0.1.0.tgz
export NODE_PATH="$HOME/.local/share/so102-node/node_modules"
```

In the same shell, source the ROS workspace and launch the follower.

```bash
ros2 launch so_arm_102_hardware follower.launch.py backend:=node port:=/dev/ttyACM0 calibration:=/absolute/path/follower.yaml
```

## Integration tests

From the workspace root after building and sourcing the package:

```bash
colcon test --packages-select so_arm_102_hardware --return-code-on-test-failure
colcon test-result --verbose
```

To include the two Node feedback and bridge-loss tests, build with `--cmake-args -DTEST_NODE_FEEDBACK=ON` and keep Node.js and the driver available when running the tests.

The suite uses localhost ROS domains 91–102 and a new pseudo-terminal per test. It exercises six emulated servos, bidirectional calibration, both trajectory actions, read-only startup, rejected hardware, missing replies and partial target acceptance. The emulator reports ideal positions. On a supported physical follower, verify joint signs and travel by hand first, then measure tracking for a bounded arm trajectory and a partial gripper opening in each mode.
