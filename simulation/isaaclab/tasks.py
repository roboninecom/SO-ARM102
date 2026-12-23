"""Eight SO-ARM102 manipulation tasks with independent position commands."""

from functools import partial

import gymnasium as gym
import isaaclab.sim as sim_utils
import torch
from isaaclab.assets import ArticulationCfg, AssetBaseCfg, RigidObjectCfg
from isaaclab.envs import DirectRLEnv, DirectRLEnvCfg
from isaaclab.scene import InteractiveSceneCfg
from isaaclab.utils import configclass
from isaaclab.utils.math import quat_apply
from isaaclab.visualizers import VisualizerCfg

from layouts import DRAWER, TASKS
from robot import (
    HERE,
    JOINTS,
    LIMITS,
    SO102_CFG,
    Physics,
    PhysxCollisionCfg,
    PhysxRigidBodyCfg,
)


def material(color):
    return sim_utils.PreviewSurfaceCfg(diffuse_color=color)


@configclass
class Workbench(InteractiveSceneCfg):
    robot: ArticulationCfg = SO102_CFG
    light = AssetBaseCfg(prim_path="/World/Light", spawn=sim_utils.DomeLightCfg(intensity=2000.0))


@configclass
class TaskCfg(DirectRLEnvCfg):
    task: str = "lift"
    randomize: bool = False
    decimation = 4
    episode_length_s = 16.0
    action_space = 6
    observation_space = 33
    state_space = 0
    sim: sim_utils.SimulationCfg = sim_utils.SimulationCfg(
        dt=1 / 240,
        render_interval=decimation,
        physics=Physics(),
        default_visualizer_cfg=VisualizerCfg(eye=(0.60, -0.5, 0.40), lookat=(0.145, 0.0, 0.13)),
    )
    scene: Workbench = Workbench(num_envs=1, env_spacing=1.5)


def make_cfg(task):
    cfg = TaskCfg(task=task)
    cfg.scene.table = AssetBaseCfg(
        prim_path="{ENV_REGEX_NS}/Table",
        spawn=sim_utils.UsdFileCfg(usd_path=str(HERE / f"build/{task}.usdc")),
    )
    layout = TASKS[task]
    # Joint state, tool position, body poses and velocities, then goal positions.
    cfg.observation_space = 17 + 13 * len(layout.objects) + 3 * len(layout.goals)
    for i, box in enumerate(layout.objects):
        contact = PhysxCollisionCfg(contact_offset=0.001, rest_offset=0.0)
        if task == "open-drawer":
            spawn = sim_utils.UsdFileCfg(usd_path=str(HERE / "build/drawer.usdc"), collision_props=contact)
        else:
            spawn = sim_utils.CuboidCfg(
                size=box.size,
                visual_material=material(box.color),
                rigid_props=PhysxRigidBodyCfg(
                    solver_position_iteration_count=16, solver_velocity_iteration_count=2
                ),
                collision_props=[sim_utils.UsdPhysicsCollisionCfg(), contact],
                mass_props=sim_utils.MassCfg(mass=0.02),
                physics_material=sim_utils.PhysxRigidBodyMaterialCfg(
                    static_friction=1.0, dynamic_friction=0.9
                ),
            )
        obj = RigidObjectCfg(
            prim_path=f"{{ENV_REGEX_NS}}/Object{i}",
            spawn=spawn,
            init_state=RigidObjectCfg.InitialStateCfg(pos=box.pos),
        )
        setattr(cfg.scene, f"object{i}", obj)
    return cfg


class Manipulation(DirectRLEnv):
    def __init__(self, cfg, **kwargs):
        super().__init__(cfg, **kwargs)
        self.task = cfg.task
        self.robot = self.scene["robot"]
        layout = TASKS[self.task]
        self.objects = [self.scene[f"object{i}"] for i in range(len(layout.objects))]
        self.goals = torch.tensor(layout.goals, device=self.device)
        indices, _ = self.robot.find_joints(JOINTS, preserve_order=True)
        self.ids = torch.tensor(indices, device=self.device)
        self.wrist = self.robot.find_bodies("link5_1")[0][0]
        self.offset = torch.tensor([0.117, 0.0005, 0.0], device=self.device).expand(self.num_envs, 3)
        self.handle = torch.tensor(DRAWER[-1].pos, device=self.device).expand(self.num_envs, 3)
        bounds = torch.tensor(
            [[float(LIMITS[name][key]) for name in JOINTS[:6]] for key in ("lower", "upper")],
            device=self.device,
        )
        self.center = bounds.mean(dim=0)
        self.scale = (bounds[1] - bounds[0]) / 2

    def _pre_physics_step(self, actions):
        q = self.center + self.scale * actions.clamp(-1, 1)
        # The URDF defines clamp2 as the mirror of clamp1.
        self.targets = torch.cat((q, -q[:, 5:6]), dim=1)

    def _apply_action(self):
        self.robot.actuators.target_command.set_position_index(value=self.targets, joint_ids=self.ids)

    def tool_pos(self):
        data = self.robot.data
        return (
            data.body_link_pos_w.torch[:, self.wrist]
            - self.scene.env_origins
            + quat_apply(data.body_link_quat_w.torch[:, self.wrist], self.offset)
        )

    def pos(self, i=0):
        return self.objects[i].data.root_link_pos_w.torch - self.scene.env_origins

    def _get_observations(self):
        q = self.robot.data.joint_pos.torch[:, self.ids]
        v = self.robot.data.joint_vel.torch[:, self.ids]
        parts = [q, v, self.tool_pos()]
        for i, obj in enumerate(self.objects):
            parts.extend((self.pos(i), obj.data.root_link_quat_w.torch, obj.data.root_link_vel_w.torch))
        parts.append(self.goals.flatten().expand(self.num_envs, -1))
        return {"policy": torch.cat(parts, dim=-1)}

    def success(self):
        """Check the task in the local table frame of each scene."""
        goal = self.goals[0]
        if self.task == "reach":
            return (self.tool_pos() - goal).norm(dim=1) < 0.008
        p = self.pos()
        if self.task == "lift":
            return (p[:, 2] >= 0.065) & ((p - self.tool_pos()).norm(dim=1) < 0.016)
        if self.task == "open-drawer":
            return (p[:, 0] <= 0.241) & (p[:, 1].abs() < 0.005) & ((p[:, 2] - goal[2]).abs() < 0.003)
        at_goal = (p - goal).norm(dim=1) < 0.012
        if self.task == "push":
            return at_goal & ((self.tool_pos() - p).norm(dim=1) > 0.045)
        released = self.robot.data.joint_pos.torch[:, self.ids[5]] > 0.026
        if self.task == "sort":
            return released & at_goal & ((self.pos(1) - self.goals[1]).norm(dim=1) < 0.012)
        if self.task == "stack":
            delta = p - self.pos(1)
            return (
                released & at_goal & (delta[:, :2].norm(dim=1) < 0.008) & ((delta[:, 2] - 0.04).abs() < 0.002)
            )
        if self.task == "insert":
            return released & ((p - goal).abs().amax(dim=1) < 0.005)
        return released & at_goal

    def _get_rewards(self):
        tool = self.tool_pos()
        if self.task == "reach":
            return 1 - torch.tanh(12 * (tool - self.goals[0]).norm(dim=1))
        reward = 3.0 * self.success().float()
        for i, goal in enumerate(self.goals):
            p = self.pos(i)
            grasp = p
            if self.task == "open-drawer":
                grasp = p + quat_apply(self.objects[0].data.root_link_quat_w.torch, self.handle)
            reach = 1 - torch.tanh(15 * (grasp - tool).norm(dim=1))
            place = 1 - torch.tanh(8 * (p - goal).norm(dim=1))
            reward += reach + 4 * place
            if self.task not in ("open-drawer", "push"):
                rest = self.objects[i].data.default_root_pose.torch[:, 2]
                reward += reach * ((p[:, 2] - rest) / 0.05).clamp(0, 1)
        return reward

    def _get_dones(self):
        failed = torch.zeros(self.num_envs, device=self.device, dtype=torch.bool)
        for i in range(len(self.objects)):
            failed |= self.pos(i)[:, 2] < -0.02
        if self.task == "push":
            # A lift of more than 3 mm ends the push attempt.
            failed |= self.pos()[:, 2] > 0.023
        return failed, self.episode_length_buf >= self.max_episode_length

    def _reset_idx(self, env_ids):
        super()._reset_idx(env_ids)
        for asset in [self.robot, *self.objects]:
            pose = asset.data.default_root_pose.torch[env_ids].clone()
            pose[:, :3] += self.scene.env_origins[env_ids]
            if self.cfg.randomize and asset is not self.robot and self.task != "open-drawer":
                pose[:, :2] += torch.empty_like(pose[:, :2]).uniform_(-0.005, 0.005)
            asset.write_root_pose_to_sim_index(root_pose=pose, env_ids=env_ids)
            asset.write_root_velocity_to_sim_index(
                root_velocity=asset.data.default_root_vel.torch[env_ids], env_ids=env_ids
            )
        q = self.robot.data.default_joint_pos.torch[env_ids].clone()
        if self.cfg.randomize:
            q[:, self.ids[:5]] += torch.empty_like(q[:, :5]).uniform_(-0.05, 0.05)
        self.robot.write_joint_position_to_sim_index(position=q, env_ids=env_ids)
        self.robot.write_joint_velocity_to_sim_index(velocity=torch.zeros_like(q), env_ids=env_ids)
        self.robot.actuators.target_command.set_position_index(value=q, env_ids=env_ids)


for name, layout in TASKS.items():
    gym.register(
        id=layout.gym_id,
        entry_point=Manipulation,
        disable_env_checker=True,
        kwargs={"env_cfg_entry_point": partial(make_cfg, name)},
    )
