"""Exercise both native calibration formats and the installed launch description."""

import json
import math
import os
import struct
import subprocess
from runpy import run_path
from xml.etree import ElementTree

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


def firmware_fixture(bus):
    ids = list(range(1, 7))
    joints = {}
    for i, (low, high) in enumerate(
        [(0, 4095), (1043, 3579), (417, 3000), (850, 3211), (131, 3935), (100, 4000)], 1
    ):
        offset = -25 if i == 2 else 0
        struct.pack_into("<HH", bus.table[i], 9, low + 10, high - 10)
        joints[i] = dict(
            referenceCount=2048,
            settings=dict(minAngleLimit=low + 10, maxAngleLimit=high - 10, positionCorrection=offset),
            encoderCalibration=dict(positionCorrection=offset, resolution=1, reverse=False),
            measuredRange=dict(min=low, max=high),
            clearanceCounts=10,
        )
    return dict(
        format="sts-arm-calibration", version=1, status="verified", stage="complete",
        ids=ids, appliedIds=dict(offsets=ids, limits=ids), joints=joints,
    )


def check_endstops(bus, target):
    report = firmware_fixture(bus)
    target.write_text(json.dumps(report))
    description = run_path(str(HARDWARE / "launch/follower.launch.py"))["follower_description"]

    def limits(command):
        xml, moveit, snapshot = description(bus.port, command)
        assert snapshot["file"] == str(target)
        assert (moveit is not None) == (command == "interactive")
        robot = ElementTree.fromstring(xml)
        assert bool(robot.findall(".//command_interface")) == (command != "false")
        if moveit:
            assert moveit.robot_description["robot_description"] == xml
        if command != "false":
            speed = 400 if bus.mode == "extended" else 1000
            for joint in robot.findall("./ros2_control/joint"):
                name = joint.get("name")
                step = 0.0415 / 3900 if name in ("clamp1", "clamp2") else math.tau / 4096
                limit = robot.find(f"./joint[@name='{name}']/limit")
                assert math.isclose(float(limit.get("velocity")), speed * step)
        return {
            joint.get("name"): tuple(float(joint.find("limit").get(k)) for k in ("lower", "upper"))
            for joint in robot.findall("./joint")
            if joint.find("limit") is not None
        }

    view = limits("false")
    powered = limits("true")
    interactive = limits("interactive")
    step = math.tau / 4096
    assert interactive == powered
    assert powered["link1_to_link2"][1] == (2048 - 1053) * step
    jaw_step = 0.0415 / 3900
    assert interactive["clamp1"] == (10 * jaw_step, 3890 * jaw_step)
    assert interactive["clamp2"] == (-3890 * jaw_step, -10 * jaw_step)
    assert view["link3_to_link4"] == (-1198 * step, 1163 * step)
    assert view["link1_to_link2"] == ((2048 - 3579) * step, (2048 - 1043) * step)
    assert view["clamp1"] == (0, 0.0415)
    assert view["clamp2"] == (-0.0415, 0)
    for angle, degrees in zip(powered["link3_to_link4"], (-99, 97)):
        assert math.isclose(angle, math.radians(degrees))
    assert not bus.writes
    check_endstop_startup(bus, report["joints"][6]["settings"])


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


def check_endstop_startup(bus, jaw):
    check = check_request(bus, "command")
    low, high = jaw["minAngleLimit"], jaw["maxAngleLimit"]
    for count in (low - 10, high + 10, low - 11, high + 11):
        bus.set_position(6, count)
        for access in ("read-only", "command"):
            result = subprocess.run(
                [BRIDGE, bus.port, access], input=check, capture_output=True, text=True, timeout=5,
            )
            if low - 10 <= count <= high + 10:
                assert result.returncode == 0, result.stderr
                reply = json.loads(result.stdout)
                assert reply["names"] == NAMES and len(reply["states"]) == 6
            else:
                assert result.returncode and "outside calibrated travel on clamp1" in result.stderr, result.stderr
            assert not bus.writes

    step = math.tau / 4096
    # One joint at either saved stop, plus a tighter URDF wrist stop at count 922.
    limits = [[-math.pi, math.pi] for _ in range(5)] + [[0, 0.0415]]
    limits[3][0] = math.radians(-99)
    cmd = [BRIDGE, bus.port, "command"]
    activate = "activate " + json.dumps(limits)
    bus.set_position(6, 2048)
    bus.set_position(4, 911)
    result = subprocess.run(cmd, input=activate + "\n", capture_output=True, text=True, timeout=5)
    assert result.returncode and "outside calibrated travel on link3_to_link4" in result.stderr, result.stderr
    assert not bus.writes

    bus.set_position(4, 912)
    bus.set_position(2, 1043)
    bus.set_position(3, 3000)
    bus.expected_holds = {2: 1053, 3: 2990, 4: 922}
    env = dict(os.environ, SO102_VERIFIED_COUNTS=json.dumps({
        name: bus.position(i) for i, name in enumerate(NAMES, 1)
    }))
    if bus.mode == "extended":
        result = subprocess.run(cmd, input=activate + "\n", capture_output=True, text=True, timeout=5, env=env)
        assert result.returncode and "v9 cannot arm" in result.stderr, result.stderr
        assert not bus.writes
        return
    with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, env=env) as proc:
        def request(command):
            print(command, file=proc.stdin, flush=True)
            return json.loads(proc.stdout.readline())

        states = request(activate)
        for i, hold in bus.expected_holds.items():
            sign = 1 if i == 4 else -1
            assert states[i - 1] == [(hold - 2048) * sign * step, 0]
        assert all(r[40] for r in bus.table.values())
        frames = len(bus.frames)
        bus.delay_tail = True
        assert request("sample") == states
        assert len(bus.frames) == frames + 1, "Retried before the complete scan arrived"
        assert request("release") is True
        # Also check a deliberate Node exit after a fresh activation.
        assert len(request(activate)) == 6
        proc.terminate()
        assert proc.wait(timeout=5) == 0
    assert bus.torque_writes == [1, 0, 1, 0]
