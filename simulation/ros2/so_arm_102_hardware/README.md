# SO-ARM102 USB follower on ROS 2 Jazzy

One USB adapter at 1 Mbaud serves all six motors. The hardware plugin supports standard STS position commands and STS32XX extension v9.0. Both publish the same joint states and expose the #61 arm and gripper trajectory actions when commands are enabled.

## Build and inspect

Use ROS 2 Jazzy and Node.js 20 or newer. The ROS package includes the STS32XX driver, serial bindings, and calibration readers. Build from the SO-ARM102 repository root.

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

Import the JSON from either the [STS32XX calibration CLI](https://github.com/roboninecom/STS32XX-Firmware/tree/fbd7b3d/tools/settings#calibrate-joint-offsets-and-limits) or the [SO-ARM102 LeRobot plugin](../../../docs/lerobot.md). If the arm is already calibrated, use its saved file. The importer runs offline.

```bash
ros2 run so_arm_102_hardware import_calibration /path/to/calibration.json follower.yaml
```

The firmware report must be verified and cover IDs 1–6 on this follower. The importer assumes a full mechanical sweep: it aligns arm mid-travel with the URDF travel midpoint, centers wrist roll, and maps the measured jaw endpoints to 0–0.0415 m. Firmware reports preserve the saved encoder direction and the clearance inside each mechanical stop. Check the mapping by hand after calibration.

Startup reads each servo's saved minimum and maximum. Older YAML `min_count` and `max_count` entries are ignored. Keep the joint zeros, directions, homing offsets and measured jaw endpoints in the calibration. The encoder reference is not necessarily the model zero. Run `ros2 run so_arm_102_hardware inspect /dev/ttyACM0 --limits` with the driver stopped to see the limits in counts.

The top-level `mode` in `follower.yaml` defaults to `legacy`. Set `mode: extended` for v9 feedback and control.

## Bring up and command

```bash
ros2 launch so_arm_102_hardware follower.launch.py port:=/dev/ttyACM0 calibration:=/absolute/path/follower.yaml
ros2 topic echo /joint_states --once
```

Run the second command in another sourced terminal. Support the arm and move it by hand to verify zero positions, joint signs and jaw travel.

For read-only planning, use the follower's `/robot_description` in MoveIt and RViz. Its arm limits follow the calibrated mechanical travel, including any recorded clearance. After activation and in read-only mode, feedback up to 10 encoder counts beyond a calibrated stop is reported at the endpoint. Larger deviations or servo alarms cause a fault. The tolerance does not extend startup or command limits.

For interactive motion, set each joint's `speed_counts_s` and stop the preview. Start with torque off, the arm supported and everyone clear.

```bash
ros2 launch so_arm_102_hardware follower.launch.py command:=interactive port:=/dev/ttyACM0 calibration:=/absolute/path/follower.yaml
```

Startup enables torque at the measured pose. In RViz, select `arm` or `gripper`, set a goal, then **Plan** and **Execute**. Close RViz or press Ctrl+C to request torque release. Keep the arm supported when releasing.

Use `command:=true` for the trajectory controllers alone. Both accept `FollowJointTrajectory`. The arm uses five angles in radians and the gripper uses one jaw position in metres.

For v9 commands, add a validated `extension` RAM profile to each joint, including `accelerationLimit` and `rampTimeMs`. The driver verifies profiles at activation and checks target acceptance during motion. [Firmware profiles and units](https://github.com/roboninecom/STS32XX-Firmware/blob/c079717/host/arm-control/README.md)

Deactivation or a fault requests torque-off when the driver owns motor power. A lost cable or terminated Node process can leave servos powered and holding their last target. Support the arm and verify torque locally before restarting. [Firmware behavior on host loss](https://github.com/roboninecom/STS32XX-Firmware/blob/c079717/DETAILED_DOCUMENTATION.md#if-host-commands-stop-arriving)

## Integration tests

From the workspace root after building and sourcing the package:

```bash
colcon test --packages-select so_arm_102_hardware --return-code-on-test-failure
colcon test-result --verbose
```

The suite uses localhost ROS domains 91–104 and a new pseudo-terminal per test. It exercises six emulated servos, bidirectional calibration, MoveIt execution for both groups, both trajectory actions, read-only startup, rejected hardware, missing replies and partial target acceptance. The emulator reports ideal positions. On a supported physical follower, verify joint signs and travel by hand first, then measure tracking for a bounded arm trajectory and a partial gripper opening in each mode.
