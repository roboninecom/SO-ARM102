"""Jazzy integration test. The only serial port opened is a newly allocated PTY."""

import argparse
import math
import os
import signal
import subprocess
import tempfile
import time
from contextlib import closing, contextmanager
from pathlib import Path

import rclpy
from action_msgs.msg import GoalStatus
from control_msgs.action import FollowJointTrajectory
from controller_manager_msgs.srv import ListControllers
from rclpy.action import ActionClient
from sensor_msgs.msg import JointState
from trajectory_msgs.msg import JointTrajectoryPoint

import calibration
from calibration import NAMES
from servo_bus import ServoBus

STARTUP_ERRORS = {
    "model": "model_number expected",
    "version": "Expected STS extension v9.0",
    "calibration": "homing_offset expected",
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


def trajectory(node, controller, names, positions, *, expect_failure=False):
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
    if expect_failure:
        assert reply.status != GoalStatus.STATUS_SUCCEEDED, "Rejected target reported success"
    else:
        assert reply.status == GoalStatus.STATUS_SUCCEEDED, str(reply.result)


def processes_in_group(proc, name):
    members = subprocess.check_output(["ps", "-eo", "pid=,pgid=,comm="], text=True)
    return [
        int(pid)
        for pid, group, comm in (line.split(None, 2) for line in members.splitlines())
        if int(group) == proc.pid and comm == name
    ]


def kill_process_in_group(proc, name):
    children = processes_in_group(proc, name)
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


def check_active_endstops(bus, positions, node, log):
    # The gripper is holding closed. Inject encoder noise without moving the goal.
    for count, opening in ((4102, 0.0), (4110, 0.0), (198, 0.0415),
                           (190, 0.0415), (2150, 0.02075)):
        bus.set_position(6, count)
        arrivals = len(bus.frames)
        wait_for(
            lambda: len(bus.frames) >= arrivals + 5 and math.isclose(positions["clamp1"], opening, abs_tol=1e-8),
            f"Feedback lost at {count}", timeout=2, node=node,
        )
        assert all(regs[40] for regs in bus.table.values())
    bus.set_position(6, 4111)
    wait_for(
        lambda: "outside calibrated travel on clamp1" in log.read_text()
        and "Deactivating" in log.read_text(),
        "11 excess counts did not stop the controllers",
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

    if bus.mode == "legacy":
        # The mock demo must refuse a MoveIt server backed by the USB plugin.
        demo = subprocess.run(
            ["ros2", "run", "so_arm_102_moveit_config", "mock_demo"],
            capture_output=True, text=True, timeout=20,
        )
        assert demo.returncode and "requires active SO102Mock hardware" in demo.stderr, demo.stderr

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
        motor = 1 if group == "arm" else 6
        before = bus.position(motor)
        handle = result(node, client.send_goal_async(goal))
        assert handle.accepted
        reply = result(node, handle.get_result_async())
        assert reply.result.error_code.val == 1, reply.result.error_code
        after = bus.position(motor)
        # A single-point plan may report success without changing the motor target.
        steps = change * (4096 / math.tau if group == "arm" else 3900 / 0.0415)
        assert abs(abs(after - before) - steps) <= 2, (group, before, after)
    assert all(regs[40] for regs in bus.table.values())


def check_read_only(node, bus, positions, velocities, arrivals, proc, log):
    zero = 2047
    bus.drop_replies = 1
    wait_for(lambda: not bus.drop_replies, "Missing read retry", timeout=2)
    bus.set_position(2, 2112)
    bus.set_position(6, 2150)
    wait_for(
        lambda: abs(positions["clamp1"] - 0.02075) < 0.00001,
        "Missing gripper feedback", node=node,
    )
    assert abs(positions["clamp2"] + 0.02075) < 0.00001
    assert abs(positions[NAMES[1]] + (2112 - zero) * math.tau / 4096) < 0.00001

    # Ten counts of hand play must not leak into planning.
    bus.set_position(2, 4095 + 10)
    bus.set_position(6, 200 - 10)
    wait_for(
        lambda: math.isclose(positions["clamp1"], 0.0415)
        and math.isclose(positions[NAMES[1]], -(4095 - zero) * math.tau / 4096),
        "Expected clamped endpoints", node=node,
    )
    assert velocities["clamp1"] == velocities[NAMES[1]] == 0.0
    assert not bus.writes and not any(r[40] for r in bus.table.values())
    check_node_feedback(node, bus, proc, log, arrivals)


def wait_for_controllers(node, service):
    assert service.wait_for_service(timeout_sec=10)

    def controllers_ready():
        # Poll readiness within the startup deadline even if a discovery-time query goes unanswered.
        query = service.call_async(ListControllers.Request())
        rclpy.spin_until_future_complete(node, query, timeout_sec=1)
        if not query.done():
            query.cancel()
            return False
        active = {c.name for c in query.result().controller if c.state == "active"}
        return {"arm_controller", "gripper_controller"} <= active

    wait_for(controllers_ready, "Trajectory controllers did not activate", timeout=12)


def check_trajectories(node, bus, positions):
    target = [0.08, -0.04, 0.06, -0.03, 0.05]
    trajectory(node, "arm_controller", NAMES[:5], target)
    for opening in (0.012, 0.0):
        trajectory(node, "gripper_controller", ["clamp1"], [opening])
        expected = 4100 - opening * 3900 / 0.0415
        wait_for(
            lambda: abs(bus.position(6) - expected) < 1
            and abs(positions["clamp1"] - opening) < 0.0003
            and abs(positions["clamp2"] + opening) < 0.0003,
            f"Gripper missed {opening} m", node=node,
        )
    assert all(abs(positions[n] - v) < 0.003 for n, v in zip(NAMES, target))


def check_fault(scenario, node, bus, proc, log):
    if scenario == "parent_loss":
        assert all(r[40] for r in bus.table.values())
        kill_process_in_group(proc, "ros2_control_no")
        wait_for(lambda: not processes_in_group(proc, "node"), "Bridge remained open after parent exit")
        return

    if scenario == "disconnect":
        bus.disconnected = True
        error = "Missing STS responses"
    elif scenario == "drift":
        bus.table[3][11] ^= 1  # One count of calibration drift is not mechanical play.
        error = "max_count expected"
    elif scenario == "partial":
        writes = len(bus.writes)
        start = len(bus.frames)
        bus.corrupt_next = True
        wait_for(
            lambda: len(bus.frames) >= start + 4 and "discarded-bytes" in log.read_text(),
            "Missing packet diagnostic or recovery",
        )
        for missing in (1, 2):
            start = len(bus.frames)
            bus.drop_replies = missing
            wait_for(lambda: len(bus.frames) >= start + 5, "Feedback did not recover")
            assert not bus.drop_replies and len(bus.writes) == writes
        if bus.mode == "extended":
            start = len(bus.frames)
            bus.drop_c1 = True
            wait_for(lambda: len(bus.frames) >= start + 4, "C1 did not recover")
            assert not bus.drop_c1 and len(bus.writes) == writes
        assert bus.torque_writes == [1]
        trajectory(node, "arm_controller", NAMES[:5], [0.05] * 5)
        bus.drop_replies = 3
        error = "Missing STS responses from IDs: 4"
    elif scenario == "alarm":
        # A status bit from ID 3 must survive a simultaneous timeout on ID 4.
        bus.drop_replies = 1
        bus.table[3][65] = 4
        error = "servo 3 returned TEMPERATURE (confirmed)"
    else:
        assert scenario == "rejection"
        bus.reject_next = True
        error = "rejected extension target" if bus.mode == "extended" else "goal readback mismatch"
        trajectory(node, "arm_controller", NAMES[:5], [0.05] * 5, expect_failure=True)

    def deactivated():
        text = log.read_text()
        return error in text and ("Deactivating" in text or "return type: ERROR" in text)

    wait_for(deactivated, f"Missing controller deactivation after {error}", timeout=6)
    assert all(r[40] for r in bus.table.values())


@contextmanager
def launch_follower(bus, cfg, scenario):
    access = {"read_only": "false", "interactive": "interactive"}.get(scenario, "true")
    cmd = [
        "ros2", "launch", "so_arm_102_hardware", "follower.launch.py",
        f"port:={bus.port}",
    ]
    if access != "false":
        cmd.append(f"command:={access}")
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
        if scenario == "interactive":
            assert bus.torque_writes == [1, 0], "Clean shutdown must release torque"
        elif scenario in STARTUP_ERRORS or access == "false":
            assert not bus.writes
        else:
            assert bus.torque_writes == [1], "Failure must not change torque"


def run(node, mode, scenario):
    cm = node.create_client(ListControllers, "/controller_manager/list_controllers")
    if cm.wait_for_service(timeout_sec=1.5):
        raise RuntimeError("Test ROS domain already has a controller manager")
    with closing(ServoBus(mode, scenario)) as bus, tempfile.TemporaryDirectory() as tmp:
        os.environ["XDG_CONFIG_HOME"] = tmp
        os.environ.pop("DISPLAY", None)
        os.environ.pop("WAYLAND_DISPLAY", None)
        cfg = Path(tmp) / "so_arm_102/my robot.json"
        cfg.parent.mkdir()
        if scenario == "alarm":
            # Standalone inspection must work before a calibration is installed.
            bus.table[3][65] = 4
            inspected = subprocess.check_output(
                ["ros2", "run", "so_arm_102_hardware", "inspect", bus.port], text=True, timeout=6
            ).splitlines()
            assert len(inspected) == 7 and inspected[3].endswith("0 TEMPERATURE")
            assert not bus.writes
            bus.table[3][65] = 0

        if mode == "extended":
            calibration.write_extended_profile(cfg)
        if scenario == "endstops":
            calibration.check_endstops(bus, cfg)
            return

        calibration.write_lerobot_calibration(cfg)
        if scenario == "read_only" and mode == "legacy":
            # The two protocols use the same EEPROM verification.
            calibration.check_live_limits(bus, cfg)
        bus.drop_after_enable = scenario == "partial"
        with launch_follower(bus, cfg, scenario) as (proc, log):
            if scenario in STARTUP_ERRORS:
                error = STARTUP_ERRORS[scenario]
                wait_for(lambda: error in log.read_text(), error, timeout=15)
                return

            positions, velocities, arrivals = {}, {}, []

            def receive(msg):
                positions.update(zip(msg.name, msg.position))
                velocities.update(zip(msg.name, msg.velocity))
                if scenario == "read_only":
                    arrivals.append(time.monotonic())

            node.create_subscription(JointState, "joint_states", receive, 10)
            wait_for(lambda: "clamp2" in positions, "Missing joint feedback", timeout=18, node=node)
            if scenario == "interactive":
                check_moveit(node, bus, positions)
            elif scenario == "read_only":
                check_read_only(node, bus, positions, velocities, arrivals, proc, log)
            else:
                wait_for_controllers(node, cm)
                if scenario == "trajectory":
                    check_trajectories(node, bus, positions)
                    check_active_endstops(bus, positions, node, log)
                else:
                    check_fault(scenario, node, bus, proc, log)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["legacy", "extended"])
    parser.add_argument(
        "scenario",
        choices=["read_only", "endstops", "trajectory", "interactive", "disconnect",
                 "partial", "alarm", "drift", "rejection", "parent_loss", *STARTUP_ERRORS],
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
        run(node, args.mode, args.scenario)
    finally:
        node.destroy_node()
        rclpy.shutdown()
    print(f"PASS {args.mode} {args.scenario}")
