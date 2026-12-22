<div dir="rtl" lang="ar">

<!-- translation-navigation -->
[English](../../en/models/README.md) · [Русский](../../ru/models/README.md) · [Español](../../es/models/README.md) · [Français](../../fr/models/README.md) · [Deutsch](../../de/models/README.md) · [Português (Brasil)](../../pt-BR/models/README.md) · [简体中文](../../zh-CN/models/README.md) · [日本語](../../ja/models/README.md) · [हिन्दी](../../hi/models/README.md) · [العربية](README.md)

[الأصل الإنجليزي](../../../../models/README.md)

[الوثائق](../README.md) · [الطباعة](../docs/printing.md) · [قائمة المواد](../docs/bom.md) · [التجميع](../docs/assembly-guide.md) · [المواصفات](../docs/specifications.md) · [النماذج](README.md) · [المساهمة](../CONTRIBUTING.md) · [التراخيص](../LICENSING.md) · [الترجمات](../docs/translations.md)

> هذه ترجمة كاملة للوثيقة. الرسوم وكتيب PDF الأصلي مشتركة بين اللغات. أعدت الترجمة بمساعدة الذكاء الاصطناعي ولم يراجعها متحدثون أصليون بعد.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="3d-models"></a>
# نماذج 3D

| المجلد | المحتوى |
|---|---|
| `3mf/` | مشاريع Bambu Studio مع تخطيط اللوح والاتجاه والدعم المحفوظ |
| `stl/` | شبكات جاهزة للطباعة، STL ثنائي، مليمترات |
| `step/` | أجزاء وتجميعات CAD |

يستخدم مجلدا `stl/` و `step/` التقسيم نفسه:

- `follower/` — كل أجزاء الذراع التابعة.
- `leader/` — كل أجزاء الذراع القائدة.

يحتوي `stl/test/` على لوحة اختبار ملاءمة قضبان القابض.

<a id="3mf-slicer-projects"></a>
## مشاريع التقطيع 3MF

| المشروع | المحتوى | ملف الخيط المحفوظ |
|---|---|---|
| [SO102.1.01_Follower_table_arm_links_PET-CF.3mf](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | وصلات الذراع التابعة وحامل القاعدة | Fiberon PET-CF17 |
| [القابض والقاعدة D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | قابض وقاعدة الذراع التابعة، فتحات قضيب 6.0 mm | Bambu PETG-CF |
| [القابض والقاعدة D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | قابض وقاعدة الذراع التابعة، فتحات قضيب 6.1 mm | Bambu PETG-CF |
| [القابض والقاعدة D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | قابض وقاعدة الذراع التابعة، فتحات قضيب 6.2 mm | Bambu PETG-CF |
| [SO102.3.01_Leader_table_PLA+.3mf](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | الذراع القائدة كاملة | Bambu PLA Basic |
| [aruco_cube.3mf](../../../../models/3mf/aruco_cube.3mf) | أجزاء مكعب Aruco | Bambu PLA |
| [colored_figures.3mf](../../../../models/3mf/colored_figures.3mf) | أشكال بـ 3 ألوان و 4 أنواع | Bambu PLA |

افتح هذه الملفات كمشاريع في **Bambu Studio** للاحتفاظ بالإعدادات. تستخدم مشاريع الأذرع ملف **Bambu Lab A1، فوهة 0.4 mm** على سرير **256 × 256 mm**. اختر الطابعة والفوهة والخيط قبل التقطيع. لسرير أصغر وزّع الأجزاء على ألواح إضافية مع الحفاظ على الاتجاه والدعم.

اطبع الذراع القائدة من **PLA+**. مشروع الذراع القائدة المحفوظ يستخدم إعداد **Bambu PLA Basic**؛ اختر PLA+ في برنامج التقطيع إذا كان هذا هو الخيط المحمّل.

لذراع قائدة وذراع تابعة اطبع مشروع الذراع القائدة ومشروع وصلات الذراع التابعة ومشروع قابض وقاعدة واحداً.

الإعدادات المحفوظة ومعاينات التخطيط وأرقام الأجزاء والكميات وإعدادات الطباعة في [docs/printing.md](../docs/printing.md).

<a id="test-plate-for-gripper-rods"></a>
## لوحة اختبار قضبان القابض

![لوحة اختبار ملاءمة قضبان القابض](../../../../assets/images/3d%20print/rod-test-plate.png)

لكي يتحرك قابض الذراع التابعة بسلاسة طابق فتحة الفك مع قطر القضيب. اطبع [لوحة الاختبار](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) بنفس مادة وإعدادات الفكوك (PETG-CF). أدخل قضيب 6 mm في فتحات 6.0–6.2 mm من الأكبر إلى الأصغر واختر الفتحة ذات الحركة السلسة وأقل خلوص. ثم اطبع ملف 3MF المطابق للقابض والقاعدة **D6.0** أو **D6.1** أو **D6.2**.
<!-- /translated-content -->

</div>
