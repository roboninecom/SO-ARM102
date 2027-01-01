[English](../../../en/simulation/isaaclab/README.md) · [Русский](README.md) · [Español](../../../es/simulation/isaaclab/README.md) · [Français](../../../fr/simulation/isaaclab/README.md) · [Deutsch](../../../de/simulation/isaaclab/README.md) · [Português (Brasil)](../../../pt-BR/simulation/isaaclab/README.md) · [简体中文](../../../zh-CN/simulation/isaaclab/README.md) · [日本語](../../../ja/simulation/isaaclab/README.md) · [हिन्दी](../../../hi/simulation/isaaclab/README.md) · [العربية](../../../ar/simulation/isaaclab/README.md)

<!-- translated-content -->
# SO-ARM102 · Isaac Lab

В каждом сценарном тесте движутся все пять суставов руки и обе губки захвата. Движения записаны в PhysX. Видео ускорено вдвое.

![SO-ARM102 · Isaac Lab · PhysX](../../../../../assets/video/so-arm-102-isaaclab.gif)

[MP4 · 1280 × 720](../../../../../assets/video/so-arm-102-isaaclab.mp4)

| Задача | `--task` | Цель |
|---|---|---|
| Reach | `reach` | Подвести захват к зелёной точке. |
| Lift | `lift` | Поднять кубик минимум на 45 мм и поставить на место. |
| Pick-and-Place | `pick-place` | Перенести кубик на зелёный квадрат. |
| Stack | `stack` | Поставить оранжевый кубик на синий. |
| Push | `push` | Сдвинуть кубик на зелёный квадрат, не отрывая его от стола. |
| Sort | `sort` | Разложить кубики по контейнерам соответствующего цвета. |
| Insert | `insert` | Вставить квадратный штифт в отверстие. |
| Open Drawer | `open-drawer` | Выдвинуть ящик минимум на 75 мм. |

## Isaac Lab 3.1

Вам понадобятся Linux, видеокарта с поддержкой CUDA и `uv`. Выполните команды из корня репозитория.

```bash
git clone --depth 1 --branch v3.1.0 https://github.com/isaac-sim/IsaacLab.git ../IsaacLab-3.1.0
(cd ../IsaacLab-3.1.0 && uv sync --frozen --extra importers --extra ovphysx --no-dev)
source ../IsaacLab-3.1.0/.venv/bin/activate
python simulation/isaaclab/run.py --task all --num-envs 8
```

Параметр `--export-only` создаёт `simulation/isaaclab/build/so102.usdc` из локального URDF. Коэффициенты регуляторов приводов подобраны приблизительно. Параметр `--record DIR` сохраняет положения и ориентации объектов первой сцены для каждой задачи.

## PPO

PPO управляет углами пяти суставов и раскрытием захвата. При обучении меняются начальная поза руки и позиции кубиков и штифта. Короткий запуск ниже проверяет обучение и сохранение модели.

```bash
python simulation/isaaclab/run.py --task reach --train 2 --num-envs 8
```

Для проверки модели укажите ту же задачу и передайте параметру `--play` путь к файлу из `simulation/isaaclab/runs/`. Политика должна удерживать результат не менее 0.5 с.
<!-- /translated-content -->
