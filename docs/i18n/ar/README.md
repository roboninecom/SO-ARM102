<div dir="rtl" lang="ar">

<!-- translation-navigation -->
[English](../en/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português (Brasil)](../pt-BR/README.md) · [简体中文](../zh-CN/README.md) · [日本語](../ja/README.md) · [हिन्दी](../hi/README.md) · [العربية](README.md)

[الأصل الإنجليزي](../../../README.md)

[الوثائق](README.md) · [الطباعة](docs/printing.md) · [قائمة المواد](docs/bom.md) · [التجميع](docs/assembly-guide.md) · [المواصفات](docs/specifications.md) · [النماذج](models/README.md) · [المساهمة](CONTRIBUTING.md) · [التراخيص](LICENSING.md) · [الترجمات](docs/translations.md)

> هذه ترجمة كاملة للوثيقة. الرسوم وكتيب PDF الأصلي مشتركة بين اللغات. أعدت الترجمة بمساعدة الذكاء الاصطناعي ولم يراجعها متحدثون أصليون بعد.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="so-arm-102"></a>
# SO-ARM 102

<div align="center">

![SO-ARM 102](../../../assets/images/photos/so-arm-102-live.jpg)

**🎥 [مشاهدة الفيديو المسبق](https://www.youtube.com/watch?v=0L-BLQ0befc)**·**🛒 [شراء المجموعة](https://robonine.com/shop/so-arm102-robotic-arm-kit/)**

**SO-ARM 102 هو طقم أذرع روبوتية مفتوح المصدر يضم ذراعًا قائدة وذراعًا تابعة للتشغيل عن بُعد والتعلم بالتقليد. لكل ذراع خمس درجات حرية وماسك إضافي.**

<p align="left">
يستند إلى SO-ARM 100 و101، ويجمع بين هيكل أكثر صلابة من PET-CF وماسك متوازٍ.
</p>

[![Hardware: CERN-OHL-P-2.0](https://img.shields.io/badge/Hardware-CERN--OHL--P--2.0-blue.svg)](../../../HARDWARE-LICENSE.txt) [![Software: Apache-2.0](https://img.shields.io/badge/Software-Apache--2.0-blue.svg)](../../../SOFTWARE-LICENSE.txt) [![Docs: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-blue.svg)](../../../DOCS-LICENSE.txt) [![GitHub release](https://img.shields.io/github/v/release/roboninecom/SO-ARM-102)](https://github.com/roboninecom/SO-ARM-102/releases/latest)

📩 [hello@robonine.com](mailto:hello@robonine.com)

**ميزانية التجميع الذاتي: ~$340 للمكونات، أو ~$374 مع مواد الطباعة.** [ملخص قائمة المواد](#bill-of-materials) · [التكاليف التفصيلية وروابط الشراء](docs/bom.md#estimated-kit-cost)

> هل تفضل عدم الحصول على الأجزاء وطباعتها بنفسك؟ **[شراء مجموعة SO-ARM 102](https://robonine.com/shop/so-arm102-robotic-arm-kit/)**.

</div>

---

<a id="-what-changed-against-so-arm-101"></a>
## ✨ ما الذي تغير مقابل SO-ARM 101

| | SO-ARM 101 | SO-ARM 102 |
|---|---|---|
| **قابض متوازٍ** | فك زاوي | **فكان متوازيان، فتحة 85 mm** |
| **إطار أكثر صلابة: الانحراف تحت حمل 300 g ¹** | 7.5 mm | **3.4–3.9 mm (−48–55%)** |
| **كتف ومرفق أسرع دون حمل** | 45 RPM (STS3215) | **75 RPM (STS3250), +67%** |
| **حمولة اسمية أكبر** | 150 g | **300 g (+100%)** |
| **نطاق دوران أوسع للقاعدة** | 220° | **352° (+60%)** |
| **المدى: أفقي / خلف القاعدة** | 441 / 377 mm | **483 / 473 mm (+9.5% / +25.5%)** |
| **خلوص أقل في مفصل القاعدة** | 8.75 عدّات | **5.00 عدّات (−43%)** |
| **ضوضاء أقل على مسافة 1 m** | 70 dB | **60 dB (−10 dB)** |

¹ اختبار الإطار عند الامتداد الكامل باستخدام نماذج مطبوعة للمحركات في المفاصل 2 و3 و4: SO-ARM 101 من PLA، وSO-ARM 102 من Fiberon PET-CF17 بحشو 25%. السرعات هي قيم الشركة المصنّعة دون حمل عند 12 V؛ والحمولات قيم اسمية. النتائج وشروط الاختبار: [docs/specifications.md](docs/specifications.md).

---

<a id="-preview"></a>
## فيديو:

<div align="center">

[![SO-ARM 102 استعراض](../../../assets/video/so-arm-102-preview.gif)](https://www.youtube.com/watch?v=0L-BLQ0befc)

*انقر للفيديو الكامل، 21 s*

</div>

---

<a id="-configurations"></a>
## 🤝 التشكيلات

<a id="single-arm-one-leader--one-follower"></a>
### ذراع آلي واحد: ذراع آلي رئيسي + ذراع آلي متابعة

المجموعة القياسية، تحرك ذراع الروبوت القائد يدويا، ويكرر ذراع الروبوت المتتبع الحركة، استخدمه للتشغيل من بعد ولتسجيل العروض للتعلم عن طريق المحاكاة.

![ذراع قائدة وذراع تابعة](../../../assets/images/renders/config-single-arm.jpg)

<a id="bimanual-two-leaders--two-followers"></a>
### ثنائية: قائدان + متبعان

هناك مجموعتان من الروبوتات جنبا إلى جنب، كل يد تقود ذراع روبوت القائد الخاص بها، بحيث يمكن للمتتبعين نقل الأشياء، أو الحصول على جزء والعمل عليه، أو القيام بأي مهمة تتطلب يديك.

![ذراعان قائدتان وذراعان تابعتان](../../../assets/images/renders/config-dual-arm.jpg)

<a id="the-two-arms"></a>
### الذراعان الروبوتيان

| الذراع التابع | الذراع القائد |
|:-:|:-:|
| ![الذراع التابعة](../../../assets/images/renders/follower.jpg) | ![الذراع القائدة](../../../assets/images/renders/leader.jpg) |
| أجهزة تصوير موازية، آلة تصوير بالمعصم، 12 V | يد مع زناد، 5 V |

---

<a id="-build-it-in-four-steps"></a>
## بنّيه في أربع خطوات

هل تفضل مجموعة جاهزة؟ **[شراء المجموعة SO-ARM 102](https://robonine.com/shop/so-arm102-robotic-arm-kit/)**.

<a id="1-print-the-parts"></a>
### 1. طباعة الأجزاء

تتناسب الأجزاء الفردية مع لوحة بناء طابعة ثلاثية الأبعاد 180 × 180 mm. الجزء الأكبر طوله 160 mm. وتستخدم أشكال اللوحات 3MF الموردة لوحة بناء طابعة ثلاثية الأبعاد 256 × 256 mm.

- مشاريع 3MF لقطع اللحوم مع حفظ إعدادات التوجيه والدعم: [`models/3mf/`](../../../models/3mf) - [ذراع روبوت رئيسي](../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf)، [ذراع روبوت متابعة](../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf)، [قابض وقاعدة الذراع التابعة D6.0](../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf), [D6.1](../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf), [D6.2](../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf)
- اختر D6.0 أو D6.1 أو D6.2 بعد طباعة [لوحة اختبار ملاءمة القضبان](../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL). اطبع الذراع القائدة من PLA+.
- محتويات المشروع وملامح الطابعات: [نماذج/README.md](models/README.md)
- STL ملف جاهز للتقطيع: [`models/stl/`](../../../models/stl)
- مصادر STEP: [`models/step/`](../../../models/step)
- كميات المواد والترتيبات والأجزاء: [docs/printing.md](docs/printing.md)


<a id="2-buy-the-hardware"></a>
### 2. شراء المعدات

مصادر المكونات من [موجز قائمة المواد](#bill-of-materials) و[قائمة المواد الكاملة مع روابط الشراء](docs/bom.md). ميزانية ** $340.22**للمكونات، أو** $373.97** بما في ذلك مواد الطباعة، قبل الشحن والضرائب.

| الذراع | محركات السيرفو | وحدة التحكم | التغذية الكهربائية |
|---|---|---|---|
| الذراع التابع | 2 × STS3235, 2 × STS3250, 2 × STS3215 | Waveshare Bus Servo Adapter | **12 V** |
| الذراع القائد | 6 × STS3215 | Waveshare Bus Servo Adapter | **5 V** |

> ⚠️ **تعمل الذراع القائدة بجهد 5 V والذراع التابعة بجهد 12 V.** لا تبدّل مزوّدي الطاقة بينهما.

<a id="3-assemble"></a>
### 3. جمع

- كتيب قابل للطباعة، 48 صفحة A5: [docs/SO-ARM102_assembly_A5_v0.12.pdf](../../SO-ARM102_assembly_A5_v0.12.pdf)
- كتيب تجميع الذراع التابعة، 31 صفحة A5: [docs/SO-ARM102_Follower_assembly_A5_v0.2.pdf](../../SO-ARM102_Follower_assembly_A5_v0.2.pdf)
- توضيحات التجميع ومشكلات الجودة المعروفة، 5 صفحات: [docs/SO-ARM102_Known_issues_v0.1.pdf](../../SO-ARM102_Known_issues_v0.1.pdf)
- قائمة الخطوات مع الأجزاء ووسائل التثبيت: [docs/assembly-guide.md](docs/assembly-guide.md)

الأدوات: المفاتيح السداسية 1.5 mm (M2 مسمار) و 2 mm (M3 مسمار)، ومفك Phillips PH1 لمسامير أذرع السيرفو.

<a id="4-set-up-the-software"></a>
### 4. تثبيت البرمجيات

هويات السيرفو، المعايرة والدروس: **[lab.robonine.com](https://lab.robonine.com)**.
استخدم إضافة الذراع التابع SO-ARM 102 مع النوع القياسي `so101_leader`.
**[تثبيت LeRobot وإعداده](docs/lerobot.md)**.

---

<a id="bill-of-materials"></a>
## قائمة المواد

الكميات والتكاليف المرجعية لـ ** ذراع روبوتي رئيسي واحد + ذراع روبوتي تابع واحد**:

| روابط الفئة/الشراء | محتويات الطقم | الإجمالي (USD) |
|---|---|---:|
| [محركات السيرفو](docs/bom.md#servos) | 6 × STS3215 7.4 V, 2 × STS3215 12 V, 2 × STS3235, 2 × STS3250 | $240.72 |
| [الإلكترونيات](docs/bom.md#electronics) | 2 أجهزة تحكم، 2 إمدادات كهربائية، 2 كابلات USB، 1 كاميرات للمعصم | $50.50 |
| [الأجزاء الميكانيكية](docs/bom.md#mechanical-parts) | 4 محامل، 2 قضبان توجيهية من الفولاذ، 4 صمامات طاولة | $37.76 |
| [المثبتات](docs/bom.md#fasteners) | مسننات وملحقات؛ تشمل مسننات محددة لمجموعات محركات الخدمة | $11.24 |
| **المجموع الفرعي للمكونات** |  | **$340.22** |
| [المواد المطبوعة](docs/bom.md#printing-materials) | 0.4 kg PET-CF17 + 0.75 kg PETG مخصص | $33.75 |
| **الإجمالي مع مواد الطباعة** |  | **$373.97** |

تبلغ تكلفة شراء العبوات الكاملة وأسلاك الفتيل من الصفر حوالي **$435**، بما في ذلك قطع الغيار غير المستخدمة. هذه تقديرات مرجعية، وليست عروضا جديدة من الموردين. لا يشمل الشحن والضرائب والأدوات والحاسوب والطابعة والكهرباء وعمالة التجميع. تأكد من أسعار الموردين والمتغيرات والحد الأدنى لكميات الطلب قبل الشراء؛ تقطيع مرة أخرى باستخدام شريحة الطباعة ثلاثية الأبعاد 3MF مشاريع للتحقق من استهلاك الفتيل.

[قائمة المشتريات الكاملة، وصلات الشراء وافتراضات التكلفة](docs/bom.md#estimated-kit-cost).

---

<a id="urdf-export"></a>
## URDF تصدير

التصدير الحالي المستقل هو في [`simulation/urdf/`](../../../simulation/urdf): [URDF](../../../simulation/urdf/so_arm_102.urdf) · [Xacro](../../../simulation/urdf/so_arm_102.xacro). إبق `meshes/` بجانب ملفات الوصف؛ مسارات الشبكة هي نسبية لهذا المجلد.

- يستخدم نموذج الذراع التابع **فكّين من طراز D6.1**. تبلغ حركة كل فك 41.5 مم ويبلغ أقصى اتساع **83 مم**. يتبع `clamp2` حركة `clamp1` بمعامل ضرب قدره `-1`.
- تستخدم الوصلات الثماني شبكات STL للعرض وصناديق ملائمة لشكل كل وصلة لاكتشاف التصادم. يشمل النموذج غلاف وحدة التحكم وحامل الكاميرا ومشبكًا واحدًا للكابل.
- تشمل **الكتلة التقديرية البالغة 0.938 كغ** ستة محركات مؤازرة بكتلة 70 غ لكل منها ومحمل قاعدة كتلته 105 غ وقضبان توجيه من الفولاذ المصمت. يفترض الحساب استخدام PLA بنسبة حشو 30% و6 محيطات و6 طبقات لكل من السطحين العلوي والسفلي وارتفاع طبقة 0.2 مم وعرض بثق 0.4 مم. راجع [دليل الطباعة](docs/printing.md) لإعدادات التصنيع.

---

<a id="-repository-structure"></a>
## هيكل المستودع

```
├── models/
│   ├── 3mf/                 # مشاريع التقطيع: الذراع القائدة ووصلات التابعة والقابض والقاعدة
│   ├── stl/                 # شبكات جاهزة للطباعة
│   │   ├── follower/        # كل أجزاء الذراع التابعة
│   │   ├── leader/          # كل أجزاء الذراع القائدة
│   │   └── test/            # لوحة اختبار ملاءمة قضبان القابض
│   └── step/                # مصادر CAD، follower/ و leader/
├── docs/
│   ├── printing.md          # المادة، وضوابط المقطعة، والكميات
│   ├── bom.md               # قائمة المواد
│   ├── assembly-guide.md    # قائمة الخطوات مع الأجزاء والملحقات
│   ├── specifications.md    # الهندسة، محركات الخدمة، نتائج القياسات مقابل SO-ARM 101
│   ├── SO-ARM102_assembly_A5_v0.12.pdf
│   ├── SO-ARM102_Follower_assembly_A5_v0.2.pdf
│   └── SO-ARM102_Known_issues_v0.1.pdf
├── assets/
│   ├── images/              # صور فوتوغرافية، ورسوم بيانية، وصفحات كتيب، وصور اختبار
│   └── video/               # عرض مسبق للفيديو والصورة المتحركة
├── LICENSING.md             # ما هو الترخيص الذي يغطي أي ملف
└── NOTICE                   # إسناد الحقوق إلى طرف ثالث
```

---

<a id="-known-issues"></a>
## المسائل المعروفة

ملاحظات من تجميع اختباري مستقل؛ راجعها أثناء التجميع.

1. **استخدم الكتيب v0.12.** تعرض الكتيبات السابقة متحكم HAT وأجزاء القابض القديمة. يستخدم v0.12 وحدة Bus Servo Adapter على كلتا الذراعين. توضيحات التجميع موجودة في [docs/SO-ARM102_Known_issues_v0.1.pdf](../../SO-ARM102_Known_issues_v0.1.pdf).
2. **M2 البراغي يصعب الوصول إليها في أماكن عديدة.** توقع القتال مع عدد قليل منها.
3. **قد تسير فكوك القابض بضيق على قضبان الكربون.** اطبع [لوحة اختبار ملاءمة القضبان](../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) واختر طقم الفكوك D6.0 أو D6.1 أو D6.2. تختلف أقطار القضبان بين الموردين، لذلك تحقق من الملاءمة قبل التجميع.
4. **استخدم كابلات السيرفو السوداء** من العبوة المنفصلة، وليس الكابلات الملونة المرفقة مع السيرفو. افحص أطوال الكابلات قبل إغلاق كل مفصل، وخاصة من القاعدة إلى الكتف.
5. ** ترتيب التجميع غير مناسب في مكانين** من الكتيب، اقرأ خطوتين قبل تثبيتها.
6. **قد تبدو مفاصل الذراع القائدة مرتخية.** يضع الكتيب حلقة مطاطية واحدة بمقاس 8 × 2 mm بين كل سيرفو في الذراع القائدة وذراعه.

هل وجدت شيئًا آخر؟ الرجاء [فتح قضية](https://github.com/roboninecom/SO-ARM-102/issues).

---

<a id="-star-history"></a>
## ⭐ سجل النجوم

[![سجل النجوم — SO-ARM 102](https://api.star-history.com/chart?repos=roboninecom/SO-ARM102&type=date&legend=top-left&v=20261112)](https://www.star-history.com/?repos=roboninecom%2FSO-ARM102&type=date&legend=top-left)

---

<a id="-related-projects"></a>
## المشاريع ذات الصلة

- [SO-ARM100/101 Parallel Gripper](https://github.com/roboninecom/SO-ARM100-101-Parallel-Gripper)، المضخة التي نمت منها المضخة SO-ARM 102
- [SO-ARM101](https://github.com/TheRobotStudio/SO-ARM100) بحلول TheRobotStudio، الذراع الروبوتية هذا التصميم ينجح
- [مقارنة عملية لمحركات الخدمة المتسلسلة الذكية](https://robonine.com/smart-serial-servo-motor-comparison-robotics/)، الاختبارات التي تستند إليها اختيار محرك الخدمة
- [اختيار خيوط لأذرع الروبوتات](https://robonine.com/choosing-filament-for-robotic-arm-applications/)، الاختبارات التي تجريها PET-CF

---

<a id="-license"></a>
## الترخيص

حقوق التأليف والنشر (ج) 2026 Robonine. وتحمل الأنواع المختلفة من المواد تراخيص مختلفة:

| المادة | الترخيص |
|---|---|
| تصاميم المعدات في `models/` | [CERN-OHL-P-2.0](../../../HARDWARE-LICENSE.txt) |
| البرمجيات وتشكيلها | [Apache-2.0](../../../SOFTWARE-LICENSE.txt) |
| الوثائق والصور في `docs/` و`assets/` وجميع `README.md` | [CC BY 4.0](../../../DOCS-LICENSE.txt) |

انظر [LICENSING.md](LICENSING.md) و[REUSE.toml](../../../REUSE.toml) للحصول على خريطة الملف حسب الملف.

---

<a id="-team"></a>
## 👥 الفريق

| الاسم | الدور | التواصل |
|------|------|---------|
| **Alan Subin** | مهندس تصميم: التصميم الميكانيكي، CAD، كتيب التجميع | [LinkedIn](https://www.linkedin.com/in/alan-subin/) |
| **Boris Kotov** | مهندس برامجيات واختبارات: النماذج الأولية، والطباعة، وأدوات الاختبار | [Telegram](https://t.me/bkotov) |
| **Nikita Bragin** | مدير مشروع | [LinkedIn](https://www.linkedin.com/in/nikita-bragin-82296b29/) |
| **Mikhail Chistiakov** | المصمم الصناعي: مظهر وشكل ذراع الروبوت | [Telegram](https://t.me/brrryska) |
| **Mikhail Zhmaylo** | مهندس هيكلي: نماذج الجاذبية، تغييرات التصميم للحد من الانحراف | [Telegram](https://t.me/mikhail_zhmaylo) |
| **Vladislav Eremenko** | مهندس هيكلي: تحليل القوة والتحليل الحراري، وتحقيق الاستفادة المثلى من الطوبولوجيا | [Telegram](https://t.me/v1ad_eremenko) |
| **Vladimir Osipov** | مختبر وخبير استشاري: بناء مستقل للاختبار | [LinkedIn](https://www.linkedin.com/in/vladimirosipov/) |

<div align="center">

**بنيت لمجتمع الروبوتات من قبل [Robonine](https://robonine.com)** 🤖

</div>
<!-- /translated-content -->

</div>
