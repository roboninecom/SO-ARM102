"""Native calibration files, URDF limits and startup at the physical stops."""

import json
import math
import os
import struct
import subprocess
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from runpy import run_path
from xml.etree import ElementTree

from ament_index_python.packages import get_package_share_path

from servo_bus import ServoBus

HARDWARE = get_package_share_path("so_arm_102_hardware")
BRIDGE = HARDWARE / "node/servo_bridge.cjs"
REPORTS = json.loads(Path(__file__).with_name("fixtures.json").read_text())
NAMES = ["base_to_link1", "link1_to_link2", "link2_to_link3", "link3_to_link4", "link4_to_link5", "clamp1"]
STEP = math.tau / 4096
JAW_STEP = 0.0415 / 3900


def write_config(path, bus):
    report = REPORTS["firmware" if bus.scenario == "endstops" else "lerobot"]
    path.write_text(json.dumps(report))
    for key, joint in report.get("joints", {}).items():
        settings = joint["settings"]
        struct.pack_into("<HH", bus.table[int(key)], 9, settings["minAngleLimit"], settings["maxAngleLimit"])
    if bus.mode == "extended":
        profile = dict(
            kpQ8=256, kdQ8=0, kiQ8=0, effortLimit=100, integralLimit=0, velocityLimit=500,
            accelerationLimit=1000, rampTimeMs=50, velocityFilterQ8=16, gravitySlewEffortPerS=500,
            velocityFeedforward=dict(positiveGainQ8=0, negativeGainQ8=0, effortLimit=0),
        )
        joints = {name: dict(speed_counts_s=400, extension=profile) for name in NAMES}
        path.with_name("motion.json").write_text(json.dumps(dict(mode="extended", joints=joints)))


def check_endstops(bus, path):
    describe = run_path(str(HARDWARE / "launch/follower.launch.py"))["follower_description"]

    def limits(command):
        # Building the planning model must work before the USB port is opened.
        description, moveit, file = describe("/dev/invalid-so102-test-port", command)
        assert file == str(path)
        assert (moveit is not None) == (command == "interactive")
        if moveit:
            assert moveit.robot_description == description
        robot = ElementTree.fromstring(description["robot_description"])
        assert bool(robot.findall(".//command_interface")) == (command != "false")
        result = {}
        for name in NAMES + ["clamp2"]:
            limit = robot.find(f"./joint[@name='{name}']/limit")
            if command != "false":
                speed = 400 if bus.mode == "extended" else 1000
                step = JAW_STEP if name.startswith("clamp") else STEP
                assert math.isclose(float(limit.get("velocity")), speed * step)
            result[name] = (float(limit.get("lower")), float(limit.get("upper")))
        return result

    powered = limits("true")
    if bus.mode == "legacy":
        view = limits("false")
        assert view["link3_to_link4"] == (-1198 * STEP, 1163 * STEP)
        assert view["link1_to_link2"] == ((2048 - 3579) * STEP, (2048 - 1043) * STEP)
        assert view["clamp1"] == (0, 0.0415) and view["clamp2"] == (-0.0415, 0)
        assert limits("interactive") == powered
        assert powered["link1_to_link2"][1] == (2048 - 1053) * STEP
        assert powered["clamp1"] == (10 * JAW_STEP, 3890 * JAW_STEP)
        assert powered["clamp2"] == (-3890 * JAW_STEP, -10 * JAW_STEP)
        for angle, degrees in zip(powered["link3_to_link4"], (-99, 97)):
            assert math.isclose(angle, math.radians(degrees))
    assert not bus.writes

    # Use the exact bounds that ros2_control passes to the bridge.
    cmd = [BRIDGE, bus.port, "command"]
    activate = "activate " + json.dumps([powered[name] for name in NAMES])

    def refused(request, reason):
        reply = subprocess.run(cmd, input=request + "\n", capture_output=True, text=True, timeout=5)
        assert reply.returncode and reason in reply.stderr, reply.stderr
        assert not bus.writes

    bus.set_position(6, 2048)
    if bus.mode == "legacy":
        refused("check stale-digest", "file changed during startup")
        bus.set_position(6, 99)  # Do not add play twice to firmware clearance.
        refused(activate, "outside calibrated travel on clamp1")
        bus.set_position(6, 2048)
        bus.set_position(4, 911)  # 11 counts past the wrist URDF limit.
        refused(activate, "outside calibrated travel on link3_to_link4")

    bus.set_position(4, 912)
    bus.set_position(2, 1043)
    bus.set_position(3, 3000)
    if bus.mode == "extended":
        refused(activate, "v9 cannot arm")
        return

    bus.expected_holds = {2: 1053, 3: 2990, 4: 922}
    with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as proc:
        def request(command):
            print(command, file=proc.stdin, flush=True)
            return json.loads(proc.stdout.readline())

        states = request(activate)
        for i, hold in bus.expected_holds.items():
            assert states[i - 1] == [(hold - 2048) * (1 if i == 4 else -1) * STEP, 0]
        frames = len(bus.frames)
        bus.delay_tail = True
        assert request("sample") == states
        assert len(bus.frames) == frames + 1, "Retried before the complete scan arrived"
        assert request("release") is True
        assert len(request(activate)) == 6
        proc.terminate()
        assert proc.wait(timeout=5) == 0
    assert bus.torque_writes == [1, 0, 1, 0]


if __name__ == "__main__":
    for mode in ("legacy", "extended"):
        with closing(ServoBus(mode, "endstops")) as bus, TemporaryDirectory() as tmp:
            os.environ["XDG_CONFIG_HOME"] = tmp
            path = Path(tmp) / "so_arm_102/arm.json"
            path.parent.mkdir()
            write_config(path, bus)
            check_endstops(bus, path)
