[English](../../../en/simulation/isaaclab/README.md) · [Русский](../../../ru/simulation/isaaclab/README.md) · [Español](../../../es/simulation/isaaclab/README.md) · [Français](../../../fr/simulation/isaaclab/README.md) · [Deutsch](../../../de/simulation/isaaclab/README.md) · [Português (Brasil)](../../../pt-BR/simulation/isaaclab/README.md) · [简体中文](README.md) · [日本語](../../../ja/simulation/isaaclab/README.md) · [हिन्दी](../../../hi/simulation/isaaclab/README.md) · [العربية](../../../ar/simulation/isaaclab/README.md)

<!-- translated-content -->
# SO-ARM102 · Isaac Lab

每个脚本测试都会驱动机械臂的五个关节和两个夹指。视频以双倍速度回放 PhysX 记录的运动。

![SO-ARM102 · Isaac Lab · PhysX](../../../../../assets/video/so-arm-102-isaaclab.gif)

[MP4 · 1280 × 720](../../../../../assets/video/so-arm-102-isaaclab.mp4)

| 任务 | `--task` | 目标 |
|---|---|---|
| Reach | `reach` | 将夹爪移到绿色目标点。 |
| Lift | `lift` | 将立方体抬高至少 45 mm，再放回原位。 |
| Pick-and-Place | `pick-place` | 把立方体移到绿色方块上。 |
| Stack | `stack` | 把橙色立方体叠放在蓝色立方体上。 |
| Push | `push` | 将立方体推到绿色方块上，全程保持与桌面接触。 |
| Sort | `sort` | 将每个立方体放进同色的容器。 |
| Insert | `insert` | 将方形插销插入孔中。 |
| Open Drawer | `open-drawer` | 将抽屉拉出至少 75 mm。 |

## Isaac Lab 3.1

请在 Linux 系统上使用支持 CUDA 的 GPU 和 `uv`。在仓库根目录运行以下命令。

```bash
git clone --depth 1 --branch v3.1.0 https://github.com/isaac-sim/IsaacLab.git ../IsaacLab-3.1.0
(cd ../IsaacLab-3.1.0 && uv sync --frozen --extra importers --extra ovphysx --no-dev)
source ../IsaacLab-3.1.0/.venv/bin/activate
python simulation/isaaclab/run.py --task all --num-envs 8
```

使用 `--export-only` 可以根据本地 URDF 生成 `simulation/isaaclab/build/so102.usdc`。驱动器增益为估算值。使用 `--record DIR` 可以保存每项任务第一个场景中的位姿。

## PPO

PPO 控制五个关节的角度和夹爪开度。训练时，机械臂的初始姿态、立方体和插销的初始位置会随机变化。以下短时间运行可检查训练和模型保存功能。

```bash
python simulation/isaaclab/run.py --task reach --train 2 --num-envs 8
```

评估时请选择同一任务，并将 `simulation/isaaclab/runs/` 中的模型检查点路径传给 `--play`。策略需将目标状态保持 0.5 s。
<!-- /translated-content -->
