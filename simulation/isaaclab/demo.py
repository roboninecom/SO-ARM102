"""Run contact-based trajectories through the same six actions as PPO."""

from math import acos, atan2, cos, hypot, pi, sin

import numpy as np
import torch

from layouts import TASKS
from robot import HOME, OPEN


def pose(x, y, z, opening, yaw=0.0, tilt=0.0):
    """Solve the shoulder and elbow triangle. Tilt is measured from vertical."""
    # Link offsets come from the follower URDF. The base axis is 6 mm behind the origin.
    angle = atan2(y, x + 0.006)
    tool = 0.059195 + 0.117
    r = hypot(x + 0.006, y) - 0.040 - tool * sin(tilt)
    h = z + tool * cos(tilt) - 0.098357
    upper = 0.113001
    fore = hypot(0.135059, 0.033638)
    d = hypot(r, h)
    shoulder = atan2(h, r) + acos((upper**2 + d**2 - fore**2) / (2 * upper * d)) - pi / 2
    pitch = atan2(h, r) - acos((fore**2 + d**2 - upper**2) / (2 * fore * d)) - atan2(0.033638, 0.135059)
    return [-angle, shoulder, pitch - shoulder, pitch + pi / 2 - tilt, yaw - angle, opening]


def trajectory(task):
    """Return one row of joint targets per control step and the hold interval."""
    layout = TASKS[task]
    home = HOME + [OPEN]
    rows = [home]

    def move(end, steps):
        start = rows[-1]
        for k in range(1, steps + 1):
            t = (1 - cos(pi * k / steps)) / 2
            rows.append([a + (b - a) * t for a, b in zip(start, end)])

    def hold():
        nonlocal check
        move(rows[-1], 10)
        check = len(rows)
        move(rows[-1], 30)

    def transfer(i):
        x, y, z = layout.objects[i].pos
        u, v, w = layout.goals[i]
        insert = task == "insert"
        grasp = 0.011 if insert else 0.018
        above = 0.075
        offset = 0.010 if insert else 0.0
        move(pose(x, y, above, OPEN), 69)
        move(pose(x, y, z + offset, OPEN), 40)
        move(pose(x, y, z + offset, grasp), 42)
        move(pose(x, y, above, grasp), 48)
        if task == "lift":
            hold()
            w = z
        else:
            move(pose(u, v, above, grasp), 85)
        move(pose(u, v, w + offset + 0.001, grasp), 44)
        move(pose(u, v, w + offset + 0.001, OPEN), 42)
        move(pose(u, v, above, OPEN), 42)
        if task == "stack":
            # Clear the upper cube before the base turns back.
            move(pose(u, v, 0.119, OPEN, tilt=0.35), 42)

    check = None
    move(home, 12)
    if task == "reach":
        move(pose(0.13, 0.018, 0.067, OPEN, yaw=-0.65), 55)
        move(pose(*layout.goals[0], 0.014), 66)
        hold()
    elif task == "push":
        x, y, z = layout.objects[0].pos
        start = x - 0.048
        end = layout.goals[0][0] - 0.036
        move(pose(start, y, 0.067, 0.005), 78)
        move(pose(start, y, z, 0.005), 36)
        for t in np.linspace(0, 1, 94):
            rows.append(pose(start + (end - start) * (1 - cos(pi * t)) / 2, y, z, 0.005))
        move(pose(end - 0.032, y, z, 0.005), 36)
        move(pose(end - 0.032, y, 0.072, OPEN), 42)
        hold()
    elif task == "open-drawer":
        move(pose(0.216, 0, 0.071, OPEN), 72)
        move(pose(0.216, 0, 0.030, OPEN), 42)
        move(pose(0.216, 0, 0.030, 0.013), 42)
        for t in np.linspace(0, 1, 112):
            rows.append(pose(0.216 - 0.044 * (1 - cos(pi * t)), 0, 0.030, 0.013))
        move(pose(0.128, 0, 0.030, OPEN), 42)
        move(pose(0.128, 0, 0.070, OPEN), 42)
        hold()
    else:
        transfer(0)
        if task == "sort":
            transfer(1)
        if task != "lift":
            hold()
    move(home, 72)
    return rows, check


def demo(env, record=None):
    env.reset()
    if not env.robot.is_fixed_base:
        raise RuntimeError("PhysX did not anchor the arm to the table.")
    rows, check = trajectory(env.task)
    actions = (torch.tensor(rows, device=env.device, dtype=torch.float32) - env.center) / env.scale
    if actions.abs().max() > 1:
        raise RuntimeError(f"{env.task} target exceeds a joint limit.")
    frames = []
    joints = []
    success = torch.ones(env.num_envs, device=env.device, dtype=torch.bool)
    for k, action in enumerate(actions):
        obs, reward, terminated, timeout, _ = env.step(action.expand(env.num_envs, -1))
        success &= torch.isfinite(obs["policy"]).all(dim=1) & torch.isfinite(reward)
        success &= ~(terminated | timeout)
        joints.append(env.robot.data.joint_pos.torch[:, env.ids])
        if check <= k < check + 30:
            success &= env.success()
        if record:
            poses = [env.robot.data.body_link_pose_w.torch[0]]
            poses.extend(obj.data.root_link_pose_w.torch[:1] for obj in env.objects)
            frames.append(torch.cat(poses))
    q = torch.stack(joints)
    travel = q.amax(dim=0) - q.amin(dim=0)
    success &= (travel[:, :5] > 0.09).all(dim=1) & (travel[:, 5:] > 0.005).all(dim=1)
    success &= (q[:, :, 5] + q[:, :, 6]).abs().amax(dim=0) < 0.001
    if env.task == "lift":
        rest = env.objects[0].data.default_root_pose.torch[:, :3]
        success &= (env.pos() - rest).norm(dim=1) < 0.005
    elif env.task != "reach":
        # The result must survive the return motion.
        success &= env.success()
    angles = torch.rad2deg(travel[:, :5].amin(dim=0)).cpu().numpy().round(1)
    stroke = travel[:, 5:].amin().item() * 1000
    print(
        f"{env.task}: {success.sum()}/{env.num_envs} passed. Arm travel {angles} deg, jaw travel {stroke:.1f} mm."
    )
    if record:
        record.mkdir(parents=True, exist_ok=True)
        np.savez(
            record / f"{env.task}.npz",
            pose=torch.stack(frames).cpu().numpy(),
            names=env.robot.body_names,
            origin=env.scene.env_origins[0].cpu().numpy(),
            joints=q[:, 0].cpu().numpy(),
            dt=env.step_dt,
            check=check,
        )
    if not success.all():
        raise RuntimeError(f"{env.task} failed in {(~success).sum()} scenes.")
