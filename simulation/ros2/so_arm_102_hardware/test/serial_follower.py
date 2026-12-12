"""Jazzy integration test. The only serial port opened is a newly allocated PTY."""

import argparse
import json
import math
import os
import pty
import select
import signal
import struct
import subprocess
import tempfile
import threading
import time
import tty
from pathlib import Path

import rclpy
import yaml
from calibration import import_command, lerobot_fixture
from action_msgs.msg import GoalStatus
from control_msgs.action import FollowJointTrajectory
from controller_manager_msgs.srv import ListControllers
from rclpy.action import ActionClient
from sensor_msgs.msg import JointState
from trajectory_msgs.msg import JointTrajectoryPoint

NAMES = [
    "base_to_link1",
    "link1_to_link2",
    "link2_to_link3",
    "link3_to_link4",
    "link4_to_link5",
    "clamp1",
]
# SO-ARM 102 model IDs. The test uses synthetic limits, offsets and gains.
MODELS = [2057, 2825, 2825, 2057, 777, 777]


class ServoBus:
    def __init__(self, mode, startup_fault):
        self.master, self.slave = pty.openpty()
        tty.setraw(self.slave)
        self.port = os.ttyname(self.slave)
        self.mode = mode
        self.startup_fault = startup_fault
        self.table = {}
        self.profile = {}
        self.sessions = dict.fromkeys(range(1, 7), 0)
        self.sequences = dict(self.sessions)
        self.frames = []
        self.writes = []
        self.disconnected = False
        self.reject_next = False
        self.failure = None
        self.stop = threading.Event()
        for i, model in enumerate(MODELS, 1):
            regs = self.table[i] = bytearray(87)
            struct.pack_into("<H", regs, 3, model)
            struct.pack_into(
                "<HH", regs, 9, 200 if i == 6 else 0, 4100 if i == 6 else 4095
            )
            struct.pack_into("<H", regs, 56, 4100 if i == 6 else 2048)
            if i == 2:
                struct.pack_into(
                    "<H",
                    regs,
                    31,
                    0x800 | (26 if startup_fault == "calibration" else 25),
                )
            regs[55] = 1
            regs[82:85] = bytes((1, 1, 100))
            if startup_fault == "model" and i == 6:
                regs[3] ^= 1
        self.thread = threading.Thread(target=self.serve, daemon=True)
        self.thread.start()

    def close(self):
        self.stop.set()
        self.thread.join(2)
        os.close(self.master)
        os.close(self.slave)
        if self.failure:
            raise self.failure

    def process(self, motor, op, data):
        if op == 2:
            start, length = data
            return self.table[motor][start : start + length]
        if op != 0x90:
            self.writes.append(op)
        if op == 0x83:
            start, width = data[:2]
            for offset in range(2, len(data), width + 1):
                i = data[offset]
                regs = self.table[i]
                regs[start : start + width] = data[offset + 1 : offset + 1 + width]
                if start == 42 and regs[40]:
                    regs[56:58] = regs[42:44]
                if start == 40 and regs[40]:
                    if self.mode == "legacy":
                        assert regs[42:44] == regs[56:58]
                    else:
                        assert i in self.profile and self.sessions[i] != 0
                if start == 40 and not regs[40]:
                    self.sessions[i] = self.sequences[i] = 0
            return
        if self.mode == "legacy":
            raise AssertionError("Unexpected extension request to a factory servo")
        if op == 0x91:
            if data[0] == 0xA0:
                assert len(data) == 25 and not self.table[motor][40]
                self.profile[motor] = data[1:]
            elif data[0] == 0xB8:
                assert data[1] == 1 and len(data) == 4
                self.sessions[motor] = struct.unpack_from("<H", data, 2)[0]
            return b"\0"
        if op == 0x90:
            selector, length = data
            if selector == 0x90:
                payload = b"ARMC\x09\x00\x00\x01"
            elif selector == 0xA0:
                payload = self.profile[motor]
            elif selector == 0xC1:
                payload = bytearray(32)
                struct.pack_into(
                    "<HH", payload, 6, self.sessions[motor], self.sequences[motor]
                )
                struct.pack_into(
                    "<Hi",
                    payload,
                    12,
                    0xB3 if self.table[motor][40] else 0,
                    struct.unpack_from("<H", self.table[motor], 56)[0] * 256,
                )
                payload[26:28] = bytes((120, 25))
            else:
                raise AssertionError(selector)
            if self.startup_fault == "version" and selector == 0x90 and motor == 6:
                payload = b"ARMC\x08\x00\x00\x01"
            assert len(payload) == length
            return b"\0" + payload
        assert op == 0x9A and motor == 254 and len(data) == 56
        for i, seq, q8, speed in struct.iter_unpack("<BHiH", data[2:]):
            assert (
                self.table[i][40]
                and self.sessions[i] == struct.unpack_from("<H", data)[0]
                and speed > 0
            )
            if self.reject_next and i == 3:
                continue
            self.sequences[i] = seq
            struct.pack_into("<H", self.table[i], 56, round(q8 / 256))

    def serve(self):
        buf = bytearray()
        try:
            while not self.stop.is_set():
                if not select.select([self.master], [], [], 0.1)[0]:
                    continue
                buf.extend(os.read(self.master, 4096))
                while len(buf) >= 4 and len(buf) >= buf[3] + 4:
                    size = buf[3] + 4
                    packet = bytes(buf[:size])
                    del buf[:size]
                    assert packet[:2] == b"\xff\xff" and sum(packet[2:]) % 256 == 255
                    if self.disconnected:
                        continue
                    motor = packet[2]
                    op, params = packet[4], packet[5:-1]
                    if motor == 254 and op == 1:
                        responses = [(i, b"") for i in self.table]
                    else:
                        result = self.process(motor, op, params)
                        responses = [(motor, result)] if motor != 254 else []
                        if motor == 6 and (
                            (op == 0x90 and params[0] == 0xC1)
                            or (op == 2 and params[0] == 56)
                        ):
                            self.frames.append(time.monotonic())
                    for motor, result in responses:
                        body = bytes((motor, len(result) + 2, 0)) + result
                        os.write(
                            self.master, b"\xff\xff" + body + bytes((~sum(body) & 255,))
                        )
        except Exception as error:
            self.failure = error


def config(path, mode):
    source = path.with_suffix(".json")
    source.write_text(json.dumps(lerobot_fixture()))
    subprocess.run(import_command(source, path), check=True)
    joints = yaml.safe_load(path.read_text())["joints"]
    for joint in joints.values():
        joint["speed_counts_s"] = 400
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
    settings = {"joints": joints}
    if mode == "extended":
        settings["mode"] = mode
    path.write_text(yaml.safe_dump(settings))


def result(node, future, timeout=12):
    rclpy.spin_until_future_complete(node, future, timeout_sec=timeout)
    assert future.done(), "ROS request timed out"
    return future.result()


def trajectory(node, controller, names, positions):
    client = ActionClient(
        node, FollowJointTrajectory, controller + "/follow_joint_trajectory"
    )
    assert client.wait_for_server(timeout_sec=8)
    goal = FollowJointTrajectory.Goal()
    goal.trajectory.joint_names = names
    point = JointTrajectoryPoint(positions=positions)
    point.time_from_start.sec = 1
    goal.trajectory.points = [point]
    handle = result(node, client.send_goal_async(goal))
    assert handle.accepted
    reply = result(node, handle.get_result_async())
    assert reply.status == GoalStatus.STATUS_SUCCEEDED, str(reply.result)


def kill_process_in_group(proc, name):
    members = subprocess.check_output(["ps", "-eo", "pid=,pgid=,comm="], text=True)
    children = [
        int(pid)
        for pid, group, comm in (line.split(None, 2) for line in members.splitlines())
        if int(group) == proc.pid and comm == name
    ]
    assert len(children) == 1, children
    os.kill(children[0], signal.SIGKILL)


def check_node_feedback(node, bus, proc, log, arrivals):
    arrivals.clear()
    bus.frames.clear()
    deadline = time.monotonic() + 8
    while len(arrivals) < 151 and time.monotonic() < deadline:
        rclpy.spin_once(node, timeout_sec=0.1)
    for name, times in (("six-servo reads", bus.frames), ("joint_states", arrivals)):
        assert len(times) >= 148, (name, len(times))
        intervals = sorted(b - a for a, b in zip(times, times[1:]))
        hz = len(intervals) / (times[-1] - times[0])
        print(
            f"{name}: {hz:.2f} Hz, p95 {intervals[int(.95 * len(intervals))]*1000:.2f} ms",
            flush=True,
        )
        assert 28.5 <= hz <= 31.5
    kill_process_in_group(proc, "node")
    deadline = time.monotonic() + 3
    while time.monotonic() < deadline:
        text = Path(log.name).read_text()
        if "Node servo bridge disconnected" in text and "Deactivating" in text:
            break
        time.sleep(0.05)
    else:
        raise AssertionError("Missing ROS hardware error or controller deactivation")
    assert not bus.writes
    print("Bridge loss reported and controllers deactivated", flush=True)


def run(mode, scenario):
    command = scenario != "read_only"
    startup_fault = (
        scenario if scenario in ("model", "version", "calibration") else None
    )
    bus = ServoBus(mode, startup_fault)
    try:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp) / "calibration.yaml"
            config(cfg, mode)
            inspected = subprocess.check_output(
                ["ros2", "run", "so_arm_102_hardware", "inspect", bus.port], text=True
            )
            assert len(inspected.splitlines()) == 7 and not bus.writes
            with (Path(tmp) / "launch.log").open("w+") as log:
                proc = subprocess.Popen(
                    [
                        "ros2",
                        "launch",
                        "so_arm_102_hardware",
                        "follower.launch.py",
                        f"port:={bus.port}",
                        f"calibration:={cfg}",
                        f"command:={str(command).lower()}",
                    ],
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    start_new_session=True,
                )
                node = rclpy.create_node("serial_follower_test")
                positions = {}
                arrivals = []

                def receive(msg):
                    positions.update(zip(msg.name, msg.position))
                    if not command:
                        arrivals.append(time.monotonic())

                sub = node.create_subscription(
                    JointState,
                    "joint_states",
                    receive,
                    10,
                )
                try:
                    if startup_fault:
                        error = {
                            "model": "Unexpected servo model",
                            "version": "Expected STS extension v9.0",
                            "calibration": "LeRobot calibration differs from servo",
                        }[startup_fault]
                        deadline = time.monotonic() + 15
                        while (
                            error not in Path(log.name).read_text()
                            and time.monotonic() < deadline
                        ):
                            time.sleep(0.1)
                        assert error in Path(log.name).read_text()
                        assert not bus.writes
                        return
                    deadline = time.monotonic() + 18
                    while "clamp2" not in positions and time.monotonic() < deadline:
                        rclpy.spin_once(node, timeout_sec=0.2)
                    assert "clamp2" in positions
                    if not command:
                        struct.pack_into("<H", bus.table[2], 56, 2112)
                        struct.pack_into("<H", bus.table[6], 56, 2150)
                        deadline = time.monotonic() + 3
                        while time.monotonic() < deadline:
                            rclpy.spin_once(node, timeout_sec=0.1)
                            if abs(positions["clamp1"] - 0.02075) < 0.00001:
                                break
                        assert abs(positions["clamp2"] + 0.02075) < 0.00001
                        assert (
                            abs(positions[NAMES[1]] + (2112 - 1809) * math.tau / 4096)
                            < 0.00001
                        )
                        assert not bus.writes
                        assert not any(regs[40] for regs in bus.table.values())
                        check_node_feedback(node, bus, proc, log, arrivals)
                    else:
                        service = node.create_client(
                            ListControllers, "controller_manager/list_controllers"
                        )
                        assert service.wait_for_service(timeout_sec=10)
                        deadline = time.monotonic() + 12
                        while time.monotonic() < deadline:
                            controllers = result(
                                node, service.call_async(ListControllers.Request())
                            ).controller
                            if {"arm_controller", "gripper_controller"} <= {
                                c.name for c in controllers if c.state == "active"
                            }:
                                break
                            time.sleep(0.1)
                        else:
                            raise AssertionError(
                                "Trajectory controllers did not activate"
                            )
                        target = [0.08, -0.04, 0.06, -0.03, 0.05]
                        trajectory(node, "arm_controller", NAMES[:5], target)
                        for opening in (0.012, 0.0):
                            trajectory(
                                node, "gripper_controller", ["clamp1"], [opening]
                            )
                            expected_count = 4100 - opening * 3900 / 0.0415
                            deadline = time.monotonic() + 3
                            while time.monotonic() < deadline:
                                rclpy.spin_once(node, timeout_sec=0.15)
                                count = struct.unpack_from("<H", bus.table[6], 56)[0]
                                if (
                                    abs(count - expected_count) < 1
                                    and abs(positions["clamp1"] - opening) < 0.0003
                                    and abs(positions["clamp2"] + opening) < 0.0003
                                ):
                                    break
                            else:
                                raise AssertionError(
                                    f"Gripper missed {opening} m: encoder {count}, "
                                    f"jaw positions {positions['clamp1']}, {positions['clamp2']}"
                                )
                        assert all(
                            abs(positions[n] - v) < 0.003 for n, v in zip(NAMES, target)
                        )
                        if scenario == "parent_loss":
                            assert all(r[40] for r in bus.table.values())
                            kill_process_in_group(proc, "ros2_control_no")
                            deadline = time.monotonic() + 3
                            while (
                                any(r[40] for r in bus.table.values())
                                and time.monotonic() < deadline
                            ):
                                time.sleep(0.02)
                            assert not any(r[40] for r in bus.table.values())
                        if scenario == "disconnect":
                            bus.disconnected = True
                        elif scenario == "rejection":
                            bus.reject_next = True
                            try:
                                trajectory(node, "arm_controller", NAMES[:5], [0.0] * 5)
                            except AssertionError:
                                pass
                            else:
                                raise AssertionError("Rejected target reported success")
                        if scenario in ("disconnect", "rejection"):
                            deadline = time.monotonic() + 6
                            while time.monotonic() < deadline:
                                if (
                                    "Deactivating" in Path(log.name).read_text()
                                    or "return type: ERROR"
                                    in Path(log.name).read_text()
                                ):
                                    break
                                time.sleep(0.1)
                            assert (
                                "STS request timed out"
                                if scenario == "disconnect"
                                else "rejected extension target"
                            ) in Path(log.name).read_text()
                            if scenario != "disconnect":
                                assert not any(r[40] for r in bus.table.values())
                except BaseException:
                    print(Path(log.name).read_text()[-5500:], flush=True)
                    raise
                finally:
                    node.destroy_node()
                    if proc.poll() is None:
                        proc.send_signal(signal.SIGINT)
                    try:
                        proc.wait(timeout=8)
                    except subprocess.TimeoutExpired:
                        os.killpg(proc.pid, signal.SIGTERM)
                        proc.wait(timeout=6)
                if scenario != "disconnect":
                    assert not any(r[40] for r in bus.table.values())
    finally:
        bus.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["legacy", "extended"])
    parser.add_argument(
        "scenario",
        choices=[
            "read_only",
            "trajectory",
            "disconnect",
            "rejection",
            "model",
            "version",
            "calibration",
            "parent_loss",
        ],
    )
    args = parser.parse_args()
    if (
        not os.environ.get("ROS_DOMAIN_ID")
        or os.environ["ROS_DOMAIN_ID"] == "0"
        or os.environ.get("ROS_AUTOMATIC_DISCOVERY_RANGE") != "LOCALHOST"
    ):
        parser.error(
            "Use a dedicated nonzero ROS_DOMAIN_ID and ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST"
        )
    rclpy.init()
    try:
        probe = rclpy.create_node("serial_follower_domain_check")
        try:
            cm = probe.create_client(
                ListControllers, "/controller_manager/list_controllers"
            )
            if cm.wait_for_service(timeout_sec=1.5):
                raise RuntimeError("Test ROS domain already has a controller manager")
        finally:
            probe.destroy_node()
        run(args.mode, args.scenario)
    finally:
        rclpy.shutdown()
    print(f"PASS {args.mode} {args.scenario}")
