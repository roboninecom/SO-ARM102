[English](../../../en/simulation/isaaclab/README.md) · [Русский](../../../ru/simulation/isaaclab/README.md) · [Español](../../../es/simulation/isaaclab/README.md) · [Français](../../../fr/simulation/isaaclab/README.md) · [Deutsch](../../../de/simulation/isaaclab/README.md) · [Português (Brasil)](README.md) · [简体中文](../../../zh-CN/simulation/isaaclab/README.md) · [日本語](../../../ja/simulation/isaaclab/README.md) · [हिन्दी](../../../hi/simulation/isaaclab/README.md) · [العربية](../../../ar/simulation/isaaclab/README.md)

<!-- translated-content -->
# SO-ARM102 · Isaac Lab

Cada teste automatizado move as cinco articulações do braço e os dois dedos da garra. O vídeo reproduz os movimentos registrados no PhysX com o dobro da velocidade.

![SO-ARM102 · Isaac Lab · PhysX](../../../../../assets/video/so-arm-102-isaaclab.gif)

[MP4 · 1280 × 720](../../../../../assets/video/so-arm-102-isaaclab.mp4)

| Tarefa | `--task` | Objetivo |
|---|---|---|
| Reach | `reach` | Levar a garra ao ponto verde. |
| Lift | `lift` | Erguer o cubo pelo menos 45 mm e devolvê-lo ao lugar. |
| Pick-and-Place | `pick-place` | Levar o cubo até o quadrado verde. |
| Stack | `stack` | Colocar o cubo laranja sobre o azul. |
| Push | `push` | Deslizar o cubo até o quadrado verde sem levantá-lo. |
| Sort | `sort` | Colocar cada cubo no recipiente da mesma cor. |
| Insert | `insert` | Inserir o pino quadrado na abertura. |
| Open Drawer | `open-drawer` | Abrir a gaveta pelo menos 75 mm. |

## Isaac Lab 3.1

Use Linux com uma GPU compatível com CUDA e `uv`. Execute estes comandos na raiz do repositório.

```bash
git clone --depth 1 --branch v3.1.0 https://github.com/isaac-sim/IsaacLab.git ../IsaacLab-3.1.0
(cd ../IsaacLab-3.1.0 && uv sync --frozen --extra importers --extra ovphysx --no-dev)
source ../IsaacLab-3.1.0/.venv/bin/activate
python simulation/isaaclab/run.py --task all --num-envs 8
```

Use `--export-only` para gerar `simulation/isaaclab/build/so102.usdc` a partir do URDF local. Os ganhos dos atuadores são estimativas. Use `--record DIR` para salvar as posições e orientações da primeira cena de cada tarefa.

## PPO

O PPO controla os ângulos das cinco articulações e a abertura da garra. A postura inicial do braço e as posições iniciais dos cubos e do pino variam durante o treinamento. Este teste rápido verifica o treinamento e o salvamento do modelo.

```bash
python simulation/isaaclab/run.py --task reach --train 2 --num-envs 8
```

Selecione a mesma tarefa e passe a `--play` o caminho de um modelo de `simulation/isaaclab/runs/`. A política deve manter o resultado por 0.5 s.
<!-- /translated-content -->
