"""LeRobot calibration and live EEPROM checks."""

import json
import subprocess

from ament_index_python.packages import get_package_share_path


HARDWARE = get_package_share_path("so_arm_102_hardware")
INSPECT = HARDWARE / "node/inspect"
BRIDGE = HARDWARE / "node/servo_bridge.cjs"
NAMES = [
    "base_to_link1",
    "link1_to_link2",
    "link2_to_link3",
    "link3_to_link4",
    "link4_to_link5",
    "clamp1",
]


def write_extended_profile(path):
    joints = {name: {"speed_counts_s": 400} for name in NAMES}
    for joint in joints.values():
        joint["extension"] = dict(
            kpQ8=256,
            kdQ8=0,
            kiQ8=0,
            effortLimit=100,
            integralLimit=0,
            velocityLimit=500,
            accelerationLimit=1000,
            rampTimeMs=50,
            velocityFilterQ8=16,
            gravitySlewEffortPerS=500,
            velocityFeedforward=dict(positiveGainQ8=0, negativeGainQ8=0, effortLimit=0),
        )
    path.with_name("motion.json").write_text(json.dumps(dict(mode="extended", joints=joints)))


def write_lerobot_calibration(path):
    names = (
        "shoulder_pan",
        "shoulder_lift",
        "elbow_flex",
        "wrist_flex",
        "wrist_roll",
        "gripper",
    )
    data = {
        name: dict(
            id=i,
            drive_mode=int(i == 6),
            homing_offset=-25 if i == 2 else 0,
            range_min=200 if i == 6 else 0,
            range_max=4100 if i == 6 else 4095,
        )
        for i, name in enumerate(names, 1)
    }
    path.write_text(json.dumps(data))


def check_request(bus, access):
    bounds = [INSPECT, bus.port, "--bounds", access]
    snapshot = json.loads(subprocess.check_output(bounds, timeout=5))
    return f"check {snapshot['digest']}\n"


def check_live_limits(bus, cfg):
    bounds = [INSPECT, bus.port, "--bounds", "read-only"]
    bridge = [BRIDGE, bus.port, "command"]
    check = check_request(bus, "read-only")
    for address, mask, field in (
        (9, 1, "min_count"), (11, 1, "max_count"), (31, 1, "homing_offset"),
        (18, 0x80, "encoder_reverse"), (30, 3, "resolution"), (33, 1, "operation_mode"),
    ):
        bus.table[2][address] ^= mask
        try:
            for command in (bounds, bridge):
                result = subprocess.run(command, input=check, capture_output=True, text=True, timeout=5)
                assert result.returncode and field + " expected" in result.stderr, result.stderr
                assert not bus.writes
        finally:
            bus.table[2][address] ^= mask

    original = cfg.read_text()
    try:
        cfg.write_text(original + "\n")
        result = subprocess.run(bridge, input=check, capture_output=True, text=True, timeout=5)
        assert result.returncode and "file changed during startup" in result.stderr
        assert not bus.writes
    finally:
        cfg.write_text(original)
