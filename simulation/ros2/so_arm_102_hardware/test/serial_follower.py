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
from contextlib import closing, contextmanager
from pathlib import Path

import rclpy
import yaml
from ament_index_python.packages import get_package_share_path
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
        self.drop_next_reply = False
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
            if start == 42 and not any(r[40] for r in self.table.values()):
                assert set(data[2::width + 1]) == set(self.table)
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
                    if self.drop_next_reply:
                        self.drop_next_reply = False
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
                            or (op == 2 and params[0] <= 56 < sum(params[:2]))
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


STARTUP_ERRORS = {
    "model": "Unexpected servo model",
    "version": "Expected STS extension v9.0",
    "calibration": "Saved calibration differs from servo",
}


def wait_for(condition, message, timeout=3, node=None):
    deadline = time.monotonic() + timeout
    while not condition():
        if time.monotonic() >= deadline:
            raise AssertionError(message)
        if node is None:
            time.sleep(0.02)
        else:
            rclpy.spin_once(node, timeout_sec=0.1)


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
    wait_for(
        lambda: "Node servo bridge disconnected" in log.read_text() and "Deactivating" in log.read_text(),
        "Missing ROS hardware error or controller deactivation",
    )
    assert not bus.writes
    print("Bridge loss reported and controllers deactivated", flush=True)


def check_live_limits(bus, cfg):
    share = get_package_share_path("so_arm_102_hardware")
    cmd = ["node", str(share / "node/inspect"), bus.port, "--limits"]
    limits = json.loads(subprocess.check_output(cmd, timeout=5))
    assert limits["clamp1"] == [200, 4100]
    assert limits["link2_to_link3"] == [0, 4095]
    struct.pack_into("<HH", bus.table[3], 9, 526, 3140)
    try:
        assert json.loads(subprocess.check_output(cmd, timeout=5))["link2_to_link3"] == [526, 3140]
        result = subprocess.run(
            ["node", str(share / "node/servo_bridge.cjs"), bus.port, "read-only", str(cfg)],
            input="check\n", capture_output=True, text=True, timeout=5,
            env=dict(os.environ, SO102_PREVIEW_LIMITS=json.dumps(limits)),
        )
        assert result.returncode and "limits changed during startup" in result.stderr
        struct.pack_into("<HH", bus.table[3], 9, 0, 0)
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        assert result.returncode and "disabled travel limits" in result.stderr
        assert not bus.writes
    finally:
        struct.pack_into("<HH", bus.table[3], 9, 0, 4095)

    # Old files may contain stale copies. The device must supply the active limits.
    data = yaml.safe_load(cfg.read_text())
    data["joints"]["link1_to_link2"].update(min_count=100, max_count=3900)
    cfg.write_text(yaml.safe_dump(data))


def check_feedback_cutoff(bus, cfg):
    share = get_package_share_path("so_arm_102_hardware")
    bridge = share / "node/servo_bridge.cjs"
    for access, excess in (("read-only", 11), ("command", 1)):
        struct.pack_into("<H", bus.table[6], 56, 200 - excess)
        result = subprocess.run(
            ["node", str(bridge), bus.port, access, str(cfg)],
            input="check\n", capture_output=True, text=True, timeout=5,
        )
        assert result.returncode != 0 and "outside calibrated travel on clamp1" in result.stderr, result.stderr
        assert not bus.writes
    struct.pack_into("<H", bus.table[6], 56, 4100)


def check_active_endstops(bus, positions, node, log):
    # The gripper is holding closed. Inject encoder noise without moving the goal.
    for count, opening in ((4102, 0.0), (4110, 0.0), (198, 0.0415),
                           (190, 0.0415), (2150, 0.02075)):
        struct.pack_into("<H", bus.table[6], 56, count)
        arrivals = len(bus.frames)
        wait_for(
            lambda: len(bus.frames) >= arrivals + 5 and math.isclose(positions["clamp1"], opening, abs_tol=1e-8),
            f"Feedback lost at {count}", timeout=2, node=node,
        )
        assert all(regs[40] for regs in bus.table.values())
    struct.pack_into("<H", bus.table[6], 56, 4111)
    wait_for(
        lambda: "outside calibrated travel on clamp1" in log.read_text()
        and not any(regs[40] for regs in bus.table.values()),
        "11 excess counts did not fault and release torque",
    )


def check_moveit(node, bus, positions):
    from moveit_msgs.action import MoveGroup
    from moveit_msgs.msg import Constraints, JointConstraint, PlanningSceneComponents
    from moveit_msgs.srv import GetPlanningScene, GetStateValidity

    client = ActionClient(node, MoveGroup, "/move_action")
    assert client.wait_for_server(timeout_sec=12)
    # move_action is advertised before the planning scene has seen its first feedback.
    scene = node.create_client(GetPlanningScene, "/get_planning_scene")
    assert scene.wait_for_service(timeout_sec=5)
    query = GetPlanningScene.Request()
    query.components.components = PlanningSceneComponents.ROBOT_STATE

    def scene_ready():
        js = result(node, scene.call_async(query)).scene.robot_state.joint_state
        actual = dict(zip(js.name, js.position))
        return all(math.isclose(actual.get(k, math.inf), positions[k], abs_tol=1e-6) for k in NAMES)

    wait_for(scene_ready, "MoveIt state differs from feedback", timeout=5)

    # Check hypothetical poses only. The folded rest must be clear, but the
    # same two links must still be checked for self-collision elsewhere.
    validity = node.create_client(GetStateValidity, "/check_state_validity")
    assert validity.wait_for_service(timeout_sec=5)
    for lift, elbow, clear in ((90.53, -89.65, True), (91, -90, True), (-110, -90, False)):
        query_pose = GetStateValidity.Request()
        state = query_pose.robot_state.joint_state
        state.name = NAMES
        state.position = [0.0, math.radians(lift), math.radians(elbow), math.radians(-98.96), 0.0, 0.02075]
        reply = result(node, validity.call_async(query_pose))
        assert reply.valid == clear, (lift, elbow, reply.contacts)
        if not clear:
            assert any({c.contact_body_1, c.contact_body_2} == {"link1_1", "link3_1"} for c in reply.contacts)

    for group, names, change in (("arm", NAMES[:5], 0.045), ("gripper", NAMES[5:], 0.0005)):
        assert all(regs[40] for regs in bus.table.values())
        goal = MoveGroup.Goal()
        goal.planning_options.plan_only = False
        request = goal.request
        request.group_name = group
        request.start_state.is_diff = True
        request.allowed_planning_time = 4.0
        request.num_planning_attempts = 2
        request.max_velocity_scaling_factor = 0.5
        request.max_acceleration_scaling_factor = 0.5
        constraints = Constraints()
        for name in names:
            constraints.joint_constraints.append(JointConstraint(
                joint_name=name, position=positions[name] + (change if name == names[0] else 0),
                tolerance_above=0.000005, tolerance_below=0.000005, weight=1.0,
            ))
        request.goal_constraints = [constraints]
        regs = bus.table[1 if group == "arm" else 6]
        before = struct.unpack_from("<H", regs, 56)[0]
        handle = result(node, client.send_goal_async(goal))
        assert handle.accepted
        reply = result(node, handle.get_result_async())
        assert reply.result.error_code.val == 1, reply.result.error_code
        after = struct.unpack_from("<H", regs, 56)[0]
        # A single-point plan may report success without changing the motor target.
        steps = change * (4096 / math.tau if group == "arm" else 3900 / 0.0415)
        assert abs(abs(after - before) - steps) <= 2, (group, before, after)
    assert all(regs[40] for regs in bus.table.values())


def check_read_only(node, bus, positions, arrivals, proc, log):
    bus.drop_next_reply = True
    wait_for(lambda: not bus.drop_next_reply, "Missing read retry", timeout=2)
    struct.pack_into("<H", bus.table[2], 56, 2112)
    struct.pack_into("<H", bus.table[6], 56, 2150)
    wait_for(
        lambda: abs(positions["clamp1"] - 0.02075) < 0.00001,
        "Missing gripper feedback", node=node,
    )
    assert abs(positions["clamp2"] + 0.02075) < 0.00001
    assert abs(positions[NAMES[1]] + (2112 - 1809) * math.tau / 4096) < 0.00001

    # Ten counts of hand play must not leak into planning.
    struct.pack_into("<H", bus.table[2], 56, 4095 + 10)
    struct.pack_into("<H", bus.table[6], 56, 200 - 10)
    wait_for(
        lambda: math.isclose(positions["clamp1"], 0.0415)
        and math.isclose(positions[NAMES[1]], -(4095 - 1809) * math.tau / 4096),
        "Expected clamped endpoints", node=node,
    )
    assert not bus.writes and not any(r[40] for r in bus.table.values())
    check_node_feedback(node, bus, proc, log, arrivals)


def check_trajectories(node, bus, positions):
    service = node.create_client(ListControllers, "controller_manager/list_controllers")
    assert service.wait_for_service(timeout_sec=10)

    def controllers_ready():
        controllers = result(node, service.call_async(ListControllers.Request())).controller
        active = {c.name for c in controllers if c.state == "active"}
        return {"arm_controller", "gripper_controller"} <= active

    wait_for(controllers_ready, "Trajectory controllers did not activate", timeout=12)
    target = [0.08, -0.04, 0.06, -0.03, 0.05]
    trajectory(node, "arm_controller", NAMES[:5], target)
    for opening in (0.012, 0.0):
        trajectory(node, "gripper_controller", ["clamp1"], [opening])
        expected = 4100 - opening * 3900 / 0.0415
        wait_for(
            lambda: abs(struct.unpack_from("<H", bus.table[6], 56)[0] - expected) < 1
            and abs(positions["clamp1"] - opening) < 0.0003
            and abs(positions["clamp2"] + opening) < 0.0003,
            f"Gripper missed {opening} m", node=node,
        )
    assert all(abs(positions[n] - v) < 0.003 for n, v in zip(NAMES, target))


def check_fault(scenario, node, bus, proc, log):
    if scenario == "parent_loss":
        assert all(r[40] for r in bus.table.values())
        kill_process_in_group(proc, "ros2_control_no")
        wait_for(lambda: not any(r[40] for r in bus.table.values()), "Torque still enabled")
        return

    if scenario == "disconnect":
        bus.disconnected = True
        error = "STS request timed out"
    else:
        assert scenario == "rejection"
        bus.reject_next = True
        error = "rejected extension target"
        try:
            trajectory(node, "arm_controller", NAMES[:5], [0.0] * 5)
        except AssertionError:
            pass
        else:
            raise AssertionError("Rejected target reported success")

    def deactivated():
        text = log.read_text()
        return error in text and ("Deactivating" in text or "return type: ERROR" in text)

    wait_for(deactivated, f"Missing controller deactivation after {error}", timeout=6)
    if not bus.disconnected:
        assert not any(r[40] for r in bus.table.values())


@contextmanager
def launch_follower(bus, cfg, scenario):
    access = {"read_only": "false", "interactive": "interactive"}.get(scenario, "true")
    cmd = [
        "ros2", "launch", "so_arm_102_hardware", "follower.launch.py",
        f"port:={bus.port}", f"calibration:={cfg}", f"command:={access}", "rviz:=false",
    ]
    log = cfg.with_name("launch.log")
    with log.open("w") as output:
        proc = subprocess.Popen(cmd, stdout=output, stderr=subprocess.STDOUT, start_new_session=True)
        try:
            yield proc, log
        except BaseException:
            print(log.read_text()[-5500:], flush=True)
            raise
        finally:
            if proc.poll() is None:
                proc.send_signal(signal.SIGINT)
            try:
                proc.wait(timeout=8)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGTERM)
                proc.wait(timeout=6)
        if not bus.disconnected:
            assert not any(r[40] for r in bus.table.values())


def run(node, mode, scenario):
    fault = scenario if scenario in STARTUP_ERRORS else None
    with closing(ServoBus(mode, fault)) as bus, tempfile.TemporaryDirectory() as tmp:
        cfg = Path(tmp) / "calibration.yaml"
        config(cfg, mode)
        if scenario == "read_only":
            check_live_limits(bus, cfg)
            check_feedback_cutoff(bus, cfg)
        inspected = subprocess.check_output(
            ["ros2", "run", "so_arm_102_hardware", "inspect", bus.port], text=True
        )
        assert len(inspected.splitlines()) == 7 and not bus.writes
        with launch_follower(bus, cfg, scenario) as (proc, log):
            if fault:
                error = STARTUP_ERRORS[fault]
                wait_for(lambda: error in log.read_text(), error, timeout=15)
                assert not bus.writes
                return

            positions, arrivals = {}, []

            def receive(msg):
                positions.update(zip(msg.name, msg.position))
                if scenario == "read_only":
                    arrivals.append(time.monotonic())

            node.create_subscription(JointState, "joint_states", receive, 10)
            wait_for(lambda: "clamp2" in positions, "Missing joint feedback", timeout=18, node=node)
            if scenario == "interactive":
                check_moveit(node, bus, positions)
            elif scenario == "read_only":
                check_read_only(node, bus, positions, arrivals, proc, log)
            else:
                check_trajectories(node, bus, positions)
                if scenario == "trajectory":
                    check_active_endstops(bus, positions, node, log)
                else:
                    check_fault(scenario, node, bus, proc, log)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["legacy", "extended"])
    parser.add_argument(
        "scenario",
        choices=[
            "read_only",
            "trajectory",
            "interactive",
            "disconnect",
            "rejection",
            *STARTUP_ERRORS,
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
    node = rclpy.create_node("serial_follower_test")
    try:
        cm = node.create_client(ListControllers, "/controller_manager/list_controllers")
        if cm.wait_for_service(timeout_sec=1.5):
            raise RuntimeError("Test ROS domain already has a controller manager")
        run(node, args.mode, args.scenario)
    finally:
        node.destroy_node()
        rclpy.shutdown()
    print(f"PASS {args.mode} {args.scenario}")
