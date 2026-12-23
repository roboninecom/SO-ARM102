[English](../../../en/simulation/isaaclab/README.md) · [Русский](../../../ru/simulation/isaaclab/README.md) · [Español](../../../es/simulation/isaaclab/README.md) · [Français](../../../fr/simulation/isaaclab/README.md) · [Deutsch](README.md) · [Português (Brasil)](../../../pt-BR/simulation/isaaclab/README.md) · [简体中文](../../../zh-CN/simulation/isaaclab/README.md) · [日本語](../../../ja/simulation/isaaclab/README.md) · [हिन्दी](../../../hi/simulation/isaaclab/README.md) · [العربية](../../../ar/simulation/isaaclab/README.md)

<!-- translated-content -->
# SO-ARM102 · Isaac Lab

Jeder Test bewegt alle fünf Armgelenke und beide Greifbacken. Das Video zeigt die in PhysX aufgezeichneten Bewegungen in doppelter Geschwindigkeit.

![SO-ARM102 · Isaac Lab · PhysX](../../../../../assets/video/so-arm-102-isaaclab.gif)

[MP4 · 1280 × 720](../../../../../assets/video/so-arm-102-isaaclab.mp4)

| Aufgabe | `--task` | Ziel |
|---|---|---|
| Reach | `reach` | Den Greifer zum grünen Ziel bewegen. |
| Lift | `lift` | Den Würfel mindestens 45 mm anheben und wieder absetzen. |
| Pick-and-Place | `pick-place` | Den Würfel auf das grüne Quadrat legen. |
| Stack | `stack` | Den orangefarbenen Würfel auf den blauen setzen. |
| Push | `push` | Den Würfel auf das grüne Quadrat schieben, ohne ihn anzuheben. |
| Sort | `sort` | Jeden Würfel in den gleichfarbigen Behälter legen. |
| Insert | `insert` | Den Vierkantstift in die Öffnung stecken. |
| Open Drawer | `open-drawer` | Die Schublade mindestens 75 mm herausziehen. |

## Isaac Lab 3.1

Verwenden Sie Linux mit einer CUDA-fähigen GPU und `uv`. Führen Sie die Befehle im Stammverzeichnis des Repositorys aus.

```bash
git clone --depth 1 --branch v3.1.0 https://github.com/isaac-sim/IsaacLab.git ../IsaacLab-3.1.0
(cd ../IsaacLab-3.1.0 && uv sync --frozen --extra importers --extra ovphysx --no-dev)
source ../IsaacLab-3.1.0/.venv/bin/activate
python simulation/isaaclab/run.py --task all --num-envs 8
```

Mit `--export-only` erzeugen Sie `simulation/isaaclab/build/so102.usdc` aus der lokalen URDF-Datei. Die Verstärkungsfaktoren der Antriebe sind Schätzwerte. Mit `--record DIR` speichern Sie die Positionen und Ausrichtungen der ersten Szene jeder Aufgabe.

## PPO

PPO steuert die fünf Gelenkwinkel und die Öffnung des Greifers. Beim Training variieren die Ausgangsstellung des Arms und die Startpositionen der Würfel und des Stifts. Dieser kurze Test prüft das Training und das Speichern des Modells.

```bash
python simulation/isaaclab/run.py --task reach --train 2 --num-envs 8
```

Wählen Sie dieselbe Aufgabe und übergeben Sie mit `--play` den Pfad zu einem Modell aus `simulation/isaaclab/runs/`. Die Strategie muss das Ziel 0.5 s lang halten.
<!-- /translated-content -->
