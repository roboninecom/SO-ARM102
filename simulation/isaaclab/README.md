# SO-ARM102 · Isaac Lab

<!-- documentation-languages -->
[English](../../docs/i18n/en/simulation/isaaclab/README.md) · [Русский](../../docs/i18n/ru/simulation/isaaclab/README.md) · [Español](../../docs/i18n/es/simulation/isaaclab/README.md) · [Français](../../docs/i18n/fr/simulation/isaaclab/README.md) · [Deutsch](../../docs/i18n/de/simulation/isaaclab/README.md) · [Português (Brasil)](../../docs/i18n/pt-BR/simulation/isaaclab/README.md) · [简体中文](../../docs/i18n/zh-CN/simulation/isaaclab/README.md) · [日本語](../../docs/i18n/ja/simulation/isaaclab/README.md) · [हिन्दी](../../docs/i18n/hi/simulation/isaaclab/README.md) · [العربية](../../docs/i18n/ar/simulation/isaaclab/README.md)
<!-- /documentation-languages -->

Each scripted test moves all five arm joints and both jaws. The replay shows poses recorded in PhysX at double speed.

![SO-ARM102 · Isaac Lab · PhysX](../../assets/video/so-arm-102-isaaclab.gif)

[MP4 · 1280 × 720](../../assets/video/so-arm-102-isaaclab.mp4)

| Task | `--task` | Goal |
|---|---|---|
| Reach | `reach` | Move the gripper to the green target. |
| Lift | `lift` | Raise the cube by at least 45 mm and put it back. |
| Pick-and-Place | `pick-place` | Move the cube to the green square. |
| Stack | `stack` | Leave the orange cube on the blue cube. |
| Push | `push` | Slide the cube to the green square without lifting it. |
| Sort | `sort` | Put each cube in the bin of the same colour. |
| Insert | `insert` | Fit the square peg into the opening. |
| Open Drawer | `open-drawer` | Pull the drawer out by at least 75 mm. |

## Isaac Lab 3.1

Use Linux with a CUDA GPU and `uv`. Run these commands from the repository root.

```bash
git clone --depth 1 --branch v3.1.0 https://github.com/isaac-sim/IsaacLab.git ../IsaacLab-3.1.0
(cd ../IsaacLab-3.1.0 && uv sync --frozen --extra importers --extra ovphysx --no-dev)
source ../IsaacLab-3.1.0/.venv/bin/activate
python simulation/isaaclab/run.py --task all --num-envs 8
```

Use `--export-only` to build `simulation/isaaclab/build/so102.usdc` from the local URDF. Drive gains are estimates. Use `--record DIR` to save the first scene’s poses for each task.

## PPO

PPO controls five joint angles and the jaw opening. Training varies the initial arm pose and the starting positions of cubes and pegs. The short run below checks training and checkpoint saving.

```bash
python simulation/isaaclab/run.py --task reach --train 2 --num-envs 8
```

Pass a checkpoint from `simulation/isaaclab/runs/` to `--play` with the same task. The policy must hold the goal for 0.5 s.
