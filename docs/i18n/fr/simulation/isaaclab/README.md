[English](../../../en/simulation/isaaclab/README.md) · [Русский](../../../ru/simulation/isaaclab/README.md) · [Español](../../../es/simulation/isaaclab/README.md) · [Français](README.md) · [Deutsch](../../../de/simulation/isaaclab/README.md) · [Português (Brasil)](../../../pt-BR/simulation/isaaclab/README.md) · [简体中文](../../../zh-CN/simulation/isaaclab/README.md) · [日本語](../../../ja/simulation/isaaclab/README.md) · [हिन्दी](../../../hi/simulation/isaaclab/README.md) · [العربية](../../../ar/simulation/isaaclab/README.md)

<!-- translated-content -->
# SO-ARM102 · Isaac Lab

Chaque test automatisé fait bouger les cinq articulations du bras et les deux mors. La vidéo reproduit à vitesse double les mouvements enregistrés dans PhysX.

![SO-ARM102 · Isaac Lab · PhysX](../../../../../assets/video/so-arm-102-isaaclab.gif)

[MP4 · 1280 × 720](../../../../../assets/video/so-arm-102-isaaclab.mp4)

| Tâche | `--task` | Objectif |
|---|---|---|
| Reach | `reach` | Amener la pince au point vert. |
| Lift | `lift` | Soulever le cube d’au moins 45 mm et le reposer à sa place. |
| Pick-and-Place | `pick-place` | Déposer le cube sur le carré vert. |
| Stack | `stack` | Poser le cube orange sur le cube bleu. |
| Push | `push` | Faire glisser le cube jusqu’au carré vert sans le soulever. |
| Sort | `sort` | Placer chaque cube dans le bac de la même couleur. |
| Insert | `insert` | Insérer la tige carrée dans l’ouverture. |
| Open Drawer | `open-drawer` | Ouvrir le tiroir d’au moins 75 mm. |

## Isaac Lab 3.1

Utilisez Linux avec un GPU compatible CUDA et `uv`. Exécutez ces commandes à la racine du dépôt.

```bash
git clone --depth 1 --branch v3.1.0 https://github.com/isaac-sim/IsaacLab.git ../IsaacLab-3.1.0
(cd ../IsaacLab-3.1.0 && uv sync --frozen --extra importers --extra ovphysx --no-dev)
source ../IsaacLab-3.1.0/.venv/bin/activate
python simulation/isaaclab/run.py --task all --num-envs 8
```

Utilisez `--export-only` pour générer `simulation/isaaclab/build/so102.usdc` à partir du fichier URDF local. Les gains des actionneurs sont des estimations. Utilisez `--record DIR` pour enregistrer les positions et orientations de la première scène de chaque tâche.

## PPO

PPO contrôle les angles des cinq articulations et l’ouverture de la pince. La pose initiale du bras et la position initiale des cubes et de la tige varient pendant l’entraînement. Ce test court vérifie l’entraînement et l’enregistrement du modèle.

```bash
python simulation/isaaclab/run.py --task reach --train 2 --num-envs 8
```

Sélectionnez la même tâche et indiquez à `--play` le chemin d’un modèle de `simulation/isaaclab/runs/`. La politique doit maintenir le résultat pendant 0.5 s.
<!-- /translated-content -->
