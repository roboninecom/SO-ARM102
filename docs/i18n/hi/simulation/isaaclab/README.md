[English](../../../en/simulation/isaaclab/README.md) · [Русский](../../../ru/simulation/isaaclab/README.md) · [Español](../../../es/simulation/isaaclab/README.md) · [Français](../../../fr/simulation/isaaclab/README.md) · [Deutsch](../../../de/simulation/isaaclab/README.md) · [Português (Brasil)](../../../pt-BR/simulation/isaaclab/README.md) · [简体中文](../../../zh-CN/simulation/isaaclab/README.md) · [日本語](../../../ja/simulation/isaaclab/README.md) · [हिन्दी](README.md) · [العربية](../../../ar/simulation/isaaclab/README.md)

<!-- translated-content -->
# SO-ARM102 · Isaac Lab

हर स्क्रिप्ट परीक्षण में बाँह के पाँचों जोड़ और ग्रिपर के दोनों जबड़े चलते हैं। वीडियो में PhysX में दर्ज गति दोगुनी रफ़्तार से दिखाई गई है।

![SO-ARM102 · Isaac Lab · PhysX](../../../../../assets/video/so-arm-102-isaaclab.gif)

[MP4 · 1280 × 720](../../../../../assets/video/so-arm-102-isaaclab.mp4)

| कार्य | `--task` | लक्ष्य |
|---|---|---|
| Reach | `reach` | ग्रिपर को हरे बिंदु तक ले जाएँ। |
| Lift | `lift` | घन को कम से कम 45 मिमी उठाकर वापस रखें। |
| Pick-and-Place | `pick-place` | घन को हरे वर्ग पर रखें। |
| Stack | `stack` | नारंगी घन को नीले घन के ऊपर रखें। |
| Push | `push` | घन को बिना उठाए हरे वर्ग तक खिसकाएँ। |
| Sort | `sort` | हर घन को उसी रंग के डिब्बे में रखें। |
| Insert | `insert` | चौकोर पिन को छेद में डालें। |
| Open Drawer | `open-drawer` | दराज़ को कम से कम 75 मिमी बाहर खींचें। |

## Isaac Lab 3.1

Linux पर CUDA का समर्थन करने वाले GPU और `uv` का उपयोग करें। ये कमांड रिपॉज़िटरी की मूल डायरेक्टरी से चलाएँ।

```bash
git clone --depth 1 --branch v3.1.0 https://github.com/isaac-sim/IsaacLab.git ../IsaacLab-3.1.0
(cd ../IsaacLab-3.1.0 && uv sync --frozen --extra importers --extra ovphysx --no-dev)
source ../IsaacLab-3.1.0/.venv/bin/activate
python simulation/isaaclab/run.py --task all --num-envs 8
```

स्थानीय URDF से `simulation/isaaclab/build/so102.usdc` बनाने के लिए `--export-only` का उपयोग करें। ड्राइव के गेन अनुमानित हैं। हर कार्य के पहले दृश्य की स्थितियाँ और दिशाएँ सहेजने के लिए `--record DIR` का उपयोग करें।

## PPO

PPO पाँचों जोड़ों के कोण और ग्रिपर के जबड़ों के बीच की दूरी नियंत्रित करता है। प्रशिक्षण में बाँह की शुरुआती मुद्रा और घनों और पिन की शुरुआती जगह बदलती है। नीचे दिया छोटा परीक्षण प्रशिक्षण और मॉडल को सहेजने की प्रक्रिया जाँचता है।

```bash
python simulation/isaaclab/run.py --task reach --train 2 --num-envs 8
```

वही कार्य चुनें और `--play` के साथ `simulation/isaaclab/runs/` में स्थित चेकपॉइंट का पथ दें। नीति को लक्ष्य की स्थिति 0.5 सेकंड तक बनाए रखनी होगी।
<!-- /translated-content -->
