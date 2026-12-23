"""Export the SO-ARM102 follower and run an Isaac Lab task."""

import argparse
from pathlib import Path

import gymnasium as gym
import torch
from isaaclab.app import add_launcher_args, launch_simulation

from demo import demo
from export import export_props, export_robot
from layouts import TASKS
from tasks import make_cfg


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", choices=[*TASKS, "all"], default="lift")
    parser.add_argument("--num-envs", type=int, default=1, help="Number of parallel scenes")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--export-only", action="store_true", help="Write the USD and exit")
    mode.add_argument("--train", type=int, metavar="ITERATIONS", help="Train a PPO policy")
    mode.add_argument("--play", type=Path, metavar="CHECKPOINT", help="Evaluate a local PPO checkpoint")
    mode.add_argument("--record", type=Path, metavar="DIR", help="Save demo poses by task")
    add_launcher_args(parser)
    args = parser.parse_args()
    if args.num_envs < 1 or (args.train is not None and args.train < 1):
        parser.error("Use positive counts for environments and training iterations.")
    if args.task == "all" and (args.train or args.play):
        parser.error("Choose one task to train or evaluate a policy.")
    names = list(TASKS) if args.task == "all" else [args.task]
    cfg = make_cfg(names[0])
    with launch_simulation(cfg, args):
        export_robot()
        if args.export_only:
            return
        for name in names:
            export_props(name)
            current = make_cfg(name)
            current.sim = cfg.sim
            current.seed = 42
            current.scene.num_envs = args.num_envs
            current.randomize = bool(args.train or args.play)
            env = gym.make(TASKS[name].gym_id, cfg=current)
            try:
                if args.train or args.play:
                    from ppo import run_ppo

                    run_ppo(env, args.train, args.play)
                else:
                    with torch.inference_mode():
                        demo(env.unwrapped, args.record)
            finally:
                env.close()


if __name__ == "__main__":
    main()
