"""Train a cube lift policy with RSL-RL."""

from datetime import datetime

import torch
from isaaclab_rl.rsl_rl import (
    RslRlMLPModelCfg,
    RslRlOnPolicyRunnerCfg,
    RslRlPpoAlgorithmCfg,
    RslRlVecEnvWrapper,
)
from rsl_rl.runners import OnPolicyRunner

from robot import HERE


def run_ppo(env, iterations, checkpoint):
    cfg = RslRlOnPolicyRunnerCfg(
        num_steps_per_env=32,
        max_iterations=iterations or 1,
        save_interval=50,
        experiment_name=env.unwrapped.task,
        obs_groups={"actor": ["policy"], "critic": ["policy"]},
        actor=RslRlMLPModelCfg(
            hidden_dims=[128, 64],
            activation="elu",
            obs_normalization=True,
            distribution_cfg=RslRlMLPModelCfg.GaussianDistributionCfg(init_std=0.4),
        ),
        critic=RslRlMLPModelCfg(hidden_dims=[128, 64], activation="elu", obs_normalization=True),
        algorithm=RslRlPpoAlgorithmCfg(
            value_loss_coef=1.0,
            use_clipped_value_loss=True,
            clip_param=0.2,
            entropy_coef=0.002,
            num_learning_epochs=5,
            num_mini_batches=4,
            learning_rate=0.001,
            schedule="adaptive",
            gamma=0.99,
            lam=0.95,
            desired_kl=0.01,
            max_grad_norm=1.0,
        ),
    )
    folder = HERE / "runs" / env.unwrapped.task / datetime.now().strftime("%Y%m%d-%H%M%S")
    if hasattr(cfg.actor, "stochastic"):  # Isaac Lab 3.0 includes legacy policy fields.
        from importlib.metadata import version

        from isaaclab_rl.rsl_rl import handle_deprecated_rsl_rl_cfg

        params = handle_deprecated_rsl_rl_cfg(cfg, version("rsl-rl-lib")).to_dict()
    else:
        from isaaclab.utils import to_dict

        params = to_dict(cfg)
    wrapped = RslRlVecEnvWrapper(env)
    runner = OnPolicyRunner(
        wrapped, params, log_dir=None if checkpoint else str(folder), device=env.unwrapped.device
    )
    if checkpoint is None:
        print(f"Saving checkpoints in {folder}")
        runner.learn(num_learning_iterations=iterations)
        return

    runner.load(str(checkpoint), map_location=env.unwrapped.device)
    policy = runner.get_inference_policy()
    with torch.inference_mode():
        obs = wrapped.get_observations()
        task = env.unwrapped
        active = torch.ones(task.num_envs, device=task.device, dtype=torch.bool)
        held = torch.zeros(task.num_envs, device=task.device)
        longest = torch.zeros_like(held)
        for _ in range(wrapped.max_episode_length):
            obs, _, done, _ = wrapped.step(policy(obs))
            active &= ~done.bool()
            held = torch.where(active & task.success(), held + 1, 0)
            longest = torch.maximum(longest, held)
        passed = (longest >= round(0.5 / task.step_dt)).sum()
        print(f"{task.task}: {passed}/{task.num_envs} scenes held the goal for 0.5 s.")
