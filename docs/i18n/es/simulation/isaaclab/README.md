[English](../../../en/simulation/isaaclab/README.md) · [Русский](../../../ru/simulation/isaaclab/README.md) · [Español](README.md) · [Français](../../../fr/simulation/isaaclab/README.md) · [Deutsch](../../../de/simulation/isaaclab/README.md) · [Português (Brasil)](../../../pt-BR/simulation/isaaclab/README.md) · [简体中文](../../../zh-CN/simulation/isaaclab/README.md) · [日本語](../../../ja/simulation/isaaclab/README.md) · [हिन्दी](../../../hi/simulation/isaaclab/README.md) · [العربية](../../../ar/simulation/isaaclab/README.md)

<!-- translated-content -->
# SO-ARM102 · Isaac Lab

Cada prueba programada mueve las cinco articulaciones del brazo y las dos mordazas. El vídeo reproduce al doble de velocidad los movimientos registrados en PhysX.

![SO-ARM102 · Isaac Lab · PhysX](../../../../../assets/video/so-arm-102-isaaclab.gif)

[MP4 · 1280 × 720](../../../../../assets/video/so-arm-102-isaaclab.mp4)

| Tarea | `--task` | Objetivo |
|---|---|---|
| Reach | `reach` | Llevar la pinza al punto verde. |
| Lift | `lift` | Elevar el cubo al menos 45 mm y devolverlo a su sitio. |
| Pick-and-Place | `pick-place` | Llevar el cubo al cuadrado verde. |
| Stack | `stack` | Colocar el cubo naranja sobre el azul. |
| Push | `push` | Deslizar el cubo hasta el cuadrado verde sin levantarlo. |
| Sort | `sort` | Depositar cada cubo en el recipiente de su color. |
| Insert | `insert` | Insertar el pasador cuadrado en la abertura. |
| Open Drawer | `open-drawer` | Abrir el cajón al menos 75 mm. |

## Isaac Lab 3.1

Usa Linux con una GPU compatible con CUDA y `uv`. Ejecuta estos comandos desde la raíz del repositorio.

```bash
git clone --depth 1 --branch v3.1.0 https://github.com/isaac-sim/IsaacLab.git ../IsaacLab-3.1.0
(cd ../IsaacLab-3.1.0 && uv sync --frozen --extra importers --extra ovphysx --no-dev)
source ../IsaacLab-3.1.0/.venv/bin/activate
python simulation/isaaclab/run.py --task all --num-envs 8
```

Usa `--export-only` para generar `simulation/isaaclab/build/so102.usdc` a partir del URDF local. Las ganancias de los actuadores son estimaciones. Usa `--record DIR` para guardar las posiciones y orientaciones de la primera escena de cada tarea.

## PPO

PPO controla los ángulos de las cinco articulaciones y la apertura de la pinza. El entrenamiento varía la postura inicial del brazo y las posiciones iniciales de los cubos y del pasador. Esta prueba breve comprueba el entrenamiento y el guardado del modelo.

```bash
python simulation/isaaclab/run.py --task reach --train 2 --num-envs 8
```

Selecciona la misma tarea y pasa a `--play` la ruta de un modelo de `simulation/isaaclab/runs/`. La política debe mantener el resultado durante 0.5 s.
<!-- /translated-content -->
