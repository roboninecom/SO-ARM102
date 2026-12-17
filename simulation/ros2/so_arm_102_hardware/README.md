# SO-ARM102 USB follower on ROS 2 Jazzy

Connect all six motors to one USB adapter at 1 Mbaud. Use ROS 2 Jazzy and Node.js 20 or newer with npm.

## Setup

Run these commands from the repository root. The first build needs internet access to install the locked [STS32XX driver](https://www.npmjs.com/package/sts32xx-servo-driver) and its dependencies with `npm ci`.

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths simulation/ros2 --ignore-src -r -y
colcon build --symlink-install --base-paths simulation/ros2 --packages-up-to so_arm_102_hardware
source install/setup.bash
mkdir -p "${XDG_CONFIG_HOME:-$HOME/.config}/so_arm_102"
```

Put **one calibration JSON file** in `~/.config/so_arm_102/` (or `$XDG_CONFIG_HOME/so_arm_102/`). Any filename ending in `.json` works except `motion.json`, which is reserved for motion settings. Use a [verified STS32XX report](https://github.com/roboninecom/STS32XX-Firmware/tree/fbd7b3d/tools/settings#calibrate-joint-offsets-and-limits) or [LeRobot calibration](../../../docs/lerobot.md) captured in the [SO-102 reference pose](https://github.com/roboninecom/STS32XX-Firmware/blob/fbd7b3d/tools/settings/images/so102-reference-pose.png).

## Check the arm

Close other serial tools and use your adapter's device path. The standalone `inspect` command shows torque and alarm status without calibration.

```bash
ls -l /dev/serial/by-id/
ros2 run so_arm_102_hardware inspect /dev/ttyACM0
ros2 launch so_arm_102_hardware follower.launch.py port:=/dev/ttyACM0
```

Launch is read-only by default. Support the arm and verify alignment, directions and jaw travel by hand with `ros2 topic echo /joint_states`. Launch builds the model from the saved calibration. The bridge checks it against the motors at startup and during feedback. It cannot verify the physical reference pose.

## Motion

Stop the preview. Start with torque off, the arm supported and everyone clear.

```bash
ros2 launch so_arm_102_hardware follower.launch.py port:=/dev/ttyACM0 command:=interactive
```

Startup holds the nearest permitted position. MoveIt opens RViz when a display is available. Select `arm` or `gripper`, set a goal, then **Plan** and **Execute**. Use `command:=true` for trajectory controllers alone.

Feedback allows 10 counts of endstop play with torque off, at startup and during motion. Commands stay inside the saved servo and URDF limits. At startup a legacy servo can move inward by up to 10 counts (0.88°). V9 firmware requires the measured position inside its saved limits to arm. Both protocols use synchronized reads and writes.

Support the arm before normal deactivation or Ctrl+C. Both request torque release.

The bridge retries incomplete feedback twice and rechecks motor alarms. On failure it stops sending targets without requesting torque release. **Motors may keep moving toward the last target or lose holding force.** Support the arm, check `inspect` after the port closes and verify torque is off before restarting.

## Speed and travel limits

[config/motion.json](config/motion.json) defaults to legacy mode and **1,000 encoder counts/s** for all six motors. That is about 88°/s for arm joints. Jaw speed depends on calibrated travel. `clamp2` mirrors `clamp1`.

To customize speeds, copy the file beside your calibration JSON and edit `speed_counts_s` for the desired joints. Keep all six entries. The local file replaces the package defaults on the next launch.

```bash
cp --update=none "$(ros2 pkg prefix --share so_arm_102_hardware)/config/motion.json" "${XDG_CONFIG_HOME:-$HOME/.config}/so_arm_102/motion.json"
```

- Servo EEPROM stores position and speed limits. The calibration JSON records offsets and position limits. Changing `motion.json` leaves both untouched.
- Commands must stay within both servo and URDF travel limits. Legacy startup rejects speeds outside the servo range.
- [MoveIt settings](../so_arm_102_moveit_config/config/joint_limits.yaml) set acceleration limits and default scaling. At 20% velocity scaling, arm joints are capped at about 17.6°/s with the bundled speeds.

If you used `motion.yaml`, convert it to JSON and save it as `motion.json` before launching.

For STS32XX v9, set `"mode": "extended"` and supply a validated [v9 RAM profile](https://github.com/roboninecom/STS32XX-Firmware/blob/c079717/host/arm-control/README.md) under each joint’s `extension` key.

## Tests

```bash
colcon test --packages-select so_arm_102_hardware --return-code-on-test-failure
colcon test-result --verbose
```

Tests use six emulated motors on pseudo-terminals. Both protocols run trajectory and fault tests. The shared MoveIt scenario runs once in legacy mode.
