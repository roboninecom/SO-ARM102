# SO-ARM102 USB follower on ROS 2 Jazzy

One USB adapter at 1 Mbaud serves all six motors. The hardware plugin supports standard STS position commands and STS32XX extension v9.0. Both publish the same joint states and expose the #61 arm and gripper trajectory actions when commands are enabled.

## Build and inspect

Install Node.js 20+ and the [STS32XX servo driver](https://github.com/roboninecom/STS32XX-Firmware/tree/fbd7b3d/host/servo-driver). From the STS32XX-Firmware checkout, package the driver and install its archive with the YAML parser.

```bash
npm pack --workspace sts32xx-servo-driver --pack-destination /tmp
npm install --prefix "$HOME/.local/share/so102-node" /tmp/sts32xx-servo-driver-0.1.0.tgz yaml@2
export NODE_PATH="$HOME/.local/share/so102-node/node_modules"
```

Keep this environment for inspection, launch and tests. Build from the SO-ARM102 repository root.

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

The importer uses the five arm joints’ calibrated midpoints and URDF axes. Wrist roll is homed at the CAD pose. The gripper’s high count is closed and its low count is open (0.0415 m per jaw). At startup the driver checks the motor models, saved limits and homing offsets. Import a fresh file after recalibrating.

The top-level `mode` in `follower.yaml` defaults to `legacy`. Set `mode: extended` for v9 feedback and control.

## Bring up and command

```bash
ros2 launch so_arm_102_hardware follower.launch.py port:=/dev/ttyACM0 calibration:=/absolute/path/follower.yaml
ros2 topic echo /joint_states --once
```

Run the second command in another sourced terminal. Support the arm and move it by hand to verify zero positions, joint signs and jaw travel.

For motion, set `speed_counts_s` per joint and restart the launch with `command:=true` and torque off. Activation holds the measured pose. Both controllers accept `FollowJointTrajectory`: `arm_controller` uses five angles in radians and `gripper_controller` uses one jaw position in metres.

For v9 commands, add a validated `extension` RAM profile to each joint, including `accelerationLimit` and `rampTimeMs`. The driver verifies profiles at activation and checks target acceptance during motion. [Firmware profiles and units](https://github.com/roboninecom/STS32XX-Firmware/blob/c079717/host/arm-control/README.md)

Deactivation or a fault requests torque-off when the driver owns motor power. A lost cable or terminated Node process can leave servos powered and holding their last target. Support the arm and verify torque locally before restarting. [Firmware behavior on host loss](https://github.com/roboninecom/STS32XX-Firmware/blob/c079717/DETAILED_DOCUMENTATION.md#if-host-commands-stop-arriving)

## Integration tests

From the workspace root after building and sourcing the package:

```bash
colcon test --packages-select so_arm_102_hardware --return-code-on-test-failure
colcon test-result --verbose
```

The suite uses localhost ROS domains 91–102 and a new pseudo-terminal per test. It exercises six emulated servos, bidirectional calibration, both trajectory actions, read-only startup, rejected hardware, missing replies and partial target acceptance. The emulator reports ideal positions. On a supported physical follower, verify joint signs and travel by hand first, then measure tracking for a bounded arm trajectory and a partial gripper opening in each mode.
