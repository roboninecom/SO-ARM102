[English](../../../en/simulation/isaaclab/README.md) · [Русский](../../../ru/simulation/isaaclab/README.md) · [Español](../../../es/simulation/isaaclab/README.md) · [Français](../../../fr/simulation/isaaclab/README.md) · [Deutsch](../../../de/simulation/isaaclab/README.md) · [Português (Brasil)](../../../pt-BR/simulation/isaaclab/README.md) · [简体中文](../../../zh-CN/simulation/isaaclab/README.md) · [日本語](README.md) · [हिन्दी](../../../hi/simulation/isaaclab/README.md) · [العربية](../../../ar/simulation/isaaclab/README.md)

<!-- translated-content -->
# SO-ARM102 · Isaac Lab

各テストでは、アームの全関節とグリッパーの両方の爪を動かします。動画は PhysX で記録した動きを倍速で再生します。

![SO-ARM102 · Isaac Lab · PhysX](../../../../../assets/video/so-arm-102-isaaclab.gif)

[MP4 · 1280 × 720](../../../../../assets/video/so-arm-102-isaaclab.mp4)

| タスク | `--task` | 目標 |
|---|---|---|
| Reach | `reach` | グリッパーを緑の目標点に移動する。 |
| Lift | `lift` | 立方体を 45 mm 以上持ち上げて元に戻す。 |
| Pick-and-Place | `pick-place` | 立方体を緑の正方形に移す。 |
| Stack | `stack` | 青い立方体の上にオレンジ色の立方体を置く。 |
| Push | `push` | 立方体を持ち上げずに緑の正方形まで押す。 |
| Sort | `sort` | 各立方体を同じ色の容器に入れる。 |
| Insert | `insert` | 角形のピンを穴に差し込む。 |
| Open Drawer | `open-drawer` | 引き出しを 75 mm 以上引き出す。 |

## Isaac Lab 3.1

Linux、CUDA 対応 GPU、`uv` を用意します。リポジトリのルートで次のコマンドを実行してください。

```bash
git clone --depth 1 --branch v3.1.0 https://github.com/isaac-sim/IsaacLab.git ../IsaacLab-3.1.0
(cd ../IsaacLab-3.1.0 && uv sync --frozen --extra importers --extra ovphysx --no-dev)
source ../IsaacLab-3.1.0/.venv/bin/activate
python simulation/isaaclab/run.py --task all --num-envs 8
```

`--export-only` を指定するとローカルの URDF から `simulation/isaaclab/build/so102.usdc` を生成します。駆動系のゲインは推定値です。`--record DIR` で各タスクの最初のシーンの位置と姿勢を保存します。

## PPO

PPO は五つの関節角と爪の開き幅を制御します。学習時にはアームの初期姿勢と立方体やピンの初期位置が変わります。以下の短いテストで学習とモデルの保存を確認します。

```bash
python simulation/isaaclab/run.py --task reach --train 2 --num-envs 8
```

同じタスクを選択し、`simulation/isaaclab/runs/` 内のチェックポイントのパスを `--play` に指定します。方策は目標の状態を 0.5 秒間維持する必要があります。
<!-- /translated-content -->
