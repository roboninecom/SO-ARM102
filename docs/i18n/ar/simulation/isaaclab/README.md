[English](../../../en/simulation/isaaclab/README.md) · [Русский](../../../ru/simulation/isaaclab/README.md) · [Español](../../../es/simulation/isaaclab/README.md) · [Français](../../../fr/simulation/isaaclab/README.md) · [Deutsch](../../../de/simulation/isaaclab/README.md) · [Português (Brasil)](../../../pt-BR/simulation/isaaclab/README.md) · [简体中文](../../../zh-CN/simulation/isaaclab/README.md) · [日本語](../../../ja/simulation/isaaclab/README.md) · [हिन्दी](../../../hi/simulation/isaaclab/README.md) · [العربية](README.md)

<!-- translated-content -->
# SO-ARM102 · Isaac Lab

يحرّك كل اختبار آلي مفاصل الذراع الخمسة وفكّي القابض. يعرض الفيديو الحركة التي سجلها PhysX بضعف السرعة الأصلية.

![SO-ARM102 · Isaac Lab · PhysX](../../../../../assets/video/so-arm-102-isaaclab.gif)

[MP4 · 1280 × 720](../../../../../assets/video/so-arm-102-isaaclab.mp4)

| المهمة | `--task` | الهدف |
|---|---|---|
| Reach | `reach` | تحريك القابض إلى النقطة الخضراء. |
| Lift | `lift` | رفع المكعب 45 مم على الأقل ثم إعادته إلى مكانه. |
| Pick-and-Place | `pick-place` | نقل المكعب إلى المربع الأخضر. |
| Stack | `stack` | وضع المكعب البرتقالي فوق المكعب الأزرق. |
| Push | `push` | دفع المكعب إلى المربع الأخضر دون رفعه. |
| Sort | `sort` | وضع كل مكعب في الحاوية المطابقة للونه. |
| Insert | `insert` | إدخال الوتد المربع في الفتحة. |
| Open Drawer | `open-drawer` | سحب الدرج إلى الخارج مسافة 75 مم على الأقل. |

## Isaac Lab 3.1

استخدم نظام Linux مع بطاقة رسوميات تدعم CUDA وأداة `uv`. نفّذ هذه الأوامر من المجلد الرئيسي للمستودع.

```bash
git clone --depth 1 --branch v3.1.0 https://github.com/isaac-sim/IsaacLab.git ../IsaacLab-3.1.0
(cd ../IsaacLab-3.1.0 && uv sync --frozen --extra importers --extra ovphysx --no-dev)
source ../IsaacLab-3.1.0/.venv/bin/activate
python simulation/isaaclab/run.py --task all --num-envs 8
```

استخدم `--export-only` لإنشاء `simulation/isaaclab/build/so102.usdc` من ملف URDF المحلي. معاملات الكسب للمحركات تقديرية. استخدم `--record DIR` لحفظ مواضع العناصر واتجاهاتها في المشهد الأول لكل مهمة.

## PPO

يتحكم PPO في زوايا المفاصل الخمسة وفتحة القابض. تتغير وضعية الذراع ومواضع المكعبات والوتد عند بدء كل جولة تدريب. يتحقق الاختبار القصير التالي من التدريب وحفظ النموذج.

```bash
python simulation/isaaclab/run.py --task reach --train 2 --num-envs 8
```

اختر المهمة نفسها ومرّر إلى `--play` مسار نقطة حفظ من مجلد `simulation/isaaclab/runs/`. يجب أن تحافظ السياسة على الحالة المطلوبة لمدة 0.5 ثانية.
<!-- /translated-content -->
