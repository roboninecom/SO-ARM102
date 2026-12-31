<!-- translation-navigation -->
[English](../en/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português (Brasil)](../pt-BR/README.md) · [简体中文](../zh-CN/README.md) · [日本語](../ja/README.md) · [हिन्दी](README.md) · [العربية](../ar/README.md)

[अंग्रेज़ी मूल](../../../README.md)

[दस्तावेज़](README.md) · [प्रिंटिंग](docs/printing.md) · [सामग्री सूची](docs/bom.md) · [असेंबली](docs/assembly-guide.md) · [विनिर्देश](docs/specifications.md) · [मॉडल](models/README.md) · [योगदान](CONTRIBUTING.md) · [लाइसेंस](LICENSING.md) · [अनुवाद](docs/translations.md)

> यह दस्तावेज़ का पूर्ण अनुवाद है। चित्र और मूल PDF पुस्तिका सभी भाषाओं में साझा हैं। अनुवाद AI की सहायता से तैयार किया गया है; मूल भाषा बोलने वालों ने अभी इसकी समीक्षा नहीं की है।
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="so-arm-102"></a>
# SO-ARM 102

<div align="center">

![SO-ARM 102](../../../assets/images/photos/so-arm-102-live.jpg)

**🎥 [पूर्वावलोकन वीडियो देखें](https://www.youtube.com/watch?v=0L-BLQ0befc)**·**🛒 [किट खरीदें](https://robonine.com/shop/so-arm102-robotic-arm-kit/)**

**SO-ARM 102 टेलीऑपरेशन और अनुकरण से सीखने के लिए एक ओपन-सोर्स लीडर–फॉलोअर रोबोट आर्म किट है। प्रत्येक आर्म में पाँच स्वतंत्रता की डिग्रियाँ और एक ग्रिपर है।**

<p align="left">
SO-ARM 100 और 101 पर आधारित यह किट अधिक कठोर PET-CF फ्रेम को समानांतर ग्रिपर के साथ जोड़ता है।
</p>

[![हार्डवेयर: CERN-OHL-P-2.0](https://img.shields.io/badge/Hardware-CERN--OHL--P--2.0-blue.svg)](../../../HARDWARE-LICENSE.txt) [![सॉफ्टवेयर: Apache-2.0](https://img.shields.io/badge/Software-Apache--2.0-blue.svg)](../../../SOFTWARE-LICENSE.txt) [![डॉक्यूमेंट्स: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-blue.svg)](../../../DOCS-LICENSE.txt) [![GitHub release](https://img.shields.io/github/v/release/roboninecom/SO-ARM-102)](https://github.com/roboninecom/SO-ARM-102/releases/latest)

📩 [hello@robonine.com](mailto:hello@robonine.com)

**DIY बजट: ~$340 घटकों के लिए, या ~$374 मुद्रण सामग्री सहित. ** [BOM सारांश](#bill-of-materials) · [Itemised लागत और खरीद लिंक](docs/bom.md#estimated-kit-cost)

> बजाय भागों का स्रोत नहीं और उन्हें स्वयं मुद्रित करें? **[SO-ARM 102 किट खरीदें](https://robonine.com/shop/so-arm102-robotic-arm-kit/)**.

</div>

---

<a id="-what-changed-against-so-arm-101"></a>
## ✨ SO-ARM 101 के खिलाफ क्या बदल गया

| | SO-ARM 101 | SO-ARM 102 |
|---|---|---|
| **समानांतर ग्रिपर** | कोणीय जबड़ा | **दो समानांतर जबड़े, 85 mm खुलाव** |
| **अधिक कठोर फ्रेम: 300 g पर विक्षेप ¹** | 7.5 mm | **3.4–3.9 mm (−48–55%)** |
| **कंधे और कोहनी की अधिक गति, बिना भार** | 45 RPM (STS3215) | **75 RPM (STS3250), +67%** |
| **अधिक निर्धारित वहन क्षमता** | 150 g | **300 g (+100%)** |
| **बेस का अधिक घुमाव** | 220° | **352° (+60%)** |
| **पहुँच: क्षैतिज / बेस के पीछे** | 441 / 377 mm | **483 / 473 mm (+9.5% / +25.5%)** |
| **बेस जोड़ में कम बैकलैश** | 8.75 काउंट | **5.00 काउंट (−43%)** |
| **1 m दूरी पर कम शोर** | 70 dB | **60 dB (−10 dB)** |

¹ पूरी तरह फैले फ्रेम का परीक्षण, जोड़ 2, 3 और 4 में प्रिंट किए गए सर्वो प्रतिरूपों के साथ: SO-ARM 101 में PLA, SO-ARM 102 में Fiberon PET-CF17 और 25% इनफिल। सर्वो की गति निर्माता के अनुसार 12 V पर बिना भार की है; वहन क्षमता निर्धारित मान है। परिणाम और परीक्षण की शर्तें: [docs/specifications.md](docs/specifications.md)।

---

<a id="-preview"></a>
## 🎥 पूर्वावलोकन

<div align="center">

[![SO-ARM 102 पूर्वावलोकन](../../../assets/video/so-arm-102-preview.gif)](https://www.youtube.com/watch?v=0L-BLQ0befc)

* पूर्ण वीडियो के लिए क्लिक करें, 21 s *

</div>

---

<a id="-configurations"></a>
## कॉन्फ़िगरेशन

<a id="single-arm-one-leader--one-follower"></a>
### एकल रोबोट हाथ: एक नेता रोबोट हाथ + एक अनुयायी रोबोट हाथ

मानक किट. लीडर रोबोट हाथ को हाथ से चलाएं, और फॉलोवर रोबोट हाथ इस गति को दोहराता है. इसे दूरसंचार के लिये तथा अनुकरण सीखने के लिये प्रदर्शन रिकॉर्ड करने के लिये प्रयोग करें.

![एक लीडर और एक फॉलोअर](../../../assets/images/renders/config-single-arm.jpg)

<a id="bimanual-two-leaders--two-followers"></a>
### द्वि- हस्त: दो नेता + दो अनुयायी

दो किट्स एक दूसरे के पास. हर हाथ अपने नेता रोबोट आर्म को चलाता है, इसलिये अनुयायी वस्तुओँ को पार कर सकते है, किसी भाग पर काम कर सकते है या कोई कार्य कर सकते है जिसके लिये दो हाथों की जरुरत होती है.

![दो लीडर और दो फॉलोअर](../../../assets/images/renders/config-dual-arm.jpg)

<a id="the-two-arms"></a>
### दो रोबोट हाथ

| फ़ॉलोअर | लीडर |
|:-:|:-:|
| ![फॉलोअर आर्म](../../../assets/images/renders/follower.jpg) | ![लीडर आर्म](../../../assets/images/renders/leader.jpg) |
| समानांतर ग्रिपर, कलाई कैमरा, 12 V | ट्रिगर के साथ हैंडल करें, 5 V |

---

<a id="-build-it-in-four-steps"></a>
## 🚀 इसे चार चरणों में बनाएं

तैयार किट पसंद करते हैं? **[SO-ARM 102 किट खरीदें](https://robonine.com/shop/so-arm102-robotic-arm-kit/) **.

<a id="1-print-the-parts"></a>
### 1. भागों को छापें

व्यक्तिगत भाग 180 × 180 mm 3D प्रिंटर बिल्ड प्लेट में फिट होते हैं. सबसे बड़ा हिस्सा 160 mm लंबा है. उपलब्ध 3MF प्लेट लेआउट 256 × 256 mm 3D प्रिंटर बिल्ड प्लेट का उपयोग करते हैं.

- 3MF सहेजे गए अभिमुखीकरण और समर्थन विन्यास के साथ स्लाइसर परियोजनाएँ: [`models/3mf/`](../../../models/3mf) - [लीडर रोबोट आर्म](../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf), [फ़ोलोअर रोबोट आर्म](../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf), [फॉलोअर ग्रिपर और बेस D6.0](../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf), [D6.1](../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf), [D6.2](../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf)
- [रॉड फिट परीक्षण प्लेट](../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) छापने के बाद D6.0, D6.1 या D6.2 चुनें। लीडर को PLA+ में छापें।
- परियोजना सामग्री और प्रिंटर प्रोफ़ाइल: [models/README.md](models/README.md)
- STL फ़ाइलें, स्लाइस करने के लिए तैयार: [`models/stl/`](../../../models/stl)
- STEP स्रोत: [`models/step/`](../../../models/step)
- सामग्री, विन्यास और भाग मात्रा: [docs/printing.md](docs/printing.md)


<a id="2-buy-the-hardware"></a>
### 2. हार्डवेयर खरीदें

[BOM सारांश](#bill-of-materials) से घटकों का स्रोत और [पूरा BOM खरीदारी लिंक के साथ](docs/bom.md). घटकों के लिए बजट **$340.22**, या **$373.97** प्रिंटिंग सामग्री सहित, शिपिंग और करों से पहले.

| भुजा | सर्वो | नियंत्रक | बिजली आपूर्ति |
|---|---|---|---|
| फ़ॉलोअर | 2 × STS3235, 2 × STS3250, 2 × STS3215 | Waveshare Bus Servo Adapter | **12 V** |
| लीडर | 6 × STS3215 | Waveshare Bus Servo Adapter | **5 V** |

> ⚠️ **लीडर आर्म 5 V पर और फॉलोअर आर्म 12 V पर चलता है।** दोनों की बिजली आपूर्ति आपस में न बदलें।

<a id="3-assemble"></a>
### 3. इकट्ठा करें

- मुद्रण योग्य पुस्तिका, 48 पृष्ठ A5: [docs/SO-ARM102_assembly_A5_v0.12.pdf](../../SO-ARM102_assembly_A5_v0.12.pdf)
- फॉलोअर आर्म असेंबली पुस्तिका, 31 पृष्ठ A5: [docs/SO-ARM102_Follower_assembly_A5_v0.2.pdf](../../SO-ARM102_Follower_assembly_A5_v0.2.pdf)
- असेंबली स्पष्टीकरण और ज्ञात गुणवत्ता समस्याएँ, 5 पृष्ठ: [docs/SO-ARM102_Known_issues_v0.1.pdf](../../SO-ARM102_Known_issues_v0.1.pdf)
- भागों और फास्टनर के साथ चरण सूची: [docs/assembly-guide.md](docs/assembly-guide.md)

औज़ार: हेक्स कुंजियाँ 1.5 mm (M2 स्क्रू) और 2 mm (M3 स्क्रू), तथा सर्वो हॉर्न स्क्रू के लिए फिलिप्स PH1 स्क्रूड्राइवर.

<a id="4-set-up-the-software"></a>
### 4. सॉफ्टवेयर सेटअप करें

सर्वो आईडी, कैलिब्रेशन तथा पाठ: **[lab.robonine.com](https://lab.robonine.com)**.
SO-ARM 102 फॉलोअर प्लगइन का उपयोग मानक `so101_leader` प्रकार के साथ करें।
**[LeRobot इंस्टॉलेशन और सेटअप](docs/lerobot.md)**.

---

<a id="bill-of-materials"></a>
## सामग्री सूची

**एक लीडर रोबोट आर्म + एक फॉलोवर रोबोट आर्म** के लिए मात्रा और संदर्भ लागत:

| श्रेणी / खरीदारी लिंक | किट की सामग्री | कुल (USD) |
|---|---|---:|
| [सर्वो](docs/bom.md#servos) | 6 × STS3215 7.4 V, 2 × STS3215 12 V, 2 × STS3235, 2 × STS3250 | $240.72 |
| [इलेक्ट्रॉनिक्स](docs/bom.md#electronics) | 2 नियंत्रक, 2 पावर सप्लाई, 2 यूएसबी केबल, 1 कलाई कैमरा | $50.50 |
| [यांत्रिक पुर्ज़े](docs/bom.md#mechanical-parts) | 4 बेयरिंग्स, 2 स्टील गाइड रॉड्स, 4 टेबल क्लैंप्स | $37.76 |
| [फ़ास्टनर](docs/bom.md#fasteners) | स्क्रू तथा नट्स; निर्दिष्ट सर्वोमोटर- किट स्क्रू शामिल हैं | $11.24 |
| **पुर्ज़ों का उप-योग** |  | **$340.22** |
| [मुद्रण सामग्री](docs/bom.md#printing-materials) | 0.4 kg PET-CF17 + 0.75 kg PETG आवंटन | $33.75 |
| **प्रिंट सामग्री सहित कुल** |  | **$373.97** |

उदाहरण के पूर्ण पैक और फ़िलामेंट स्पूल को खरीदने में **$435** की लागत होती है, जिसमें अप्रयुक्त spares शामिल हैं. ये संदर्भ अनुमान हैं, नए आपूर्तिकर्ता उद्धरण नहीं. शिपिंग, कर, उपकरण, एक कंप्यूटर, एक प्रिंटर, बिजली और इकट्ठा श्रम को बाहर किया जाता है. आदेश देने से पहले आपूर्तिकर्ता मूल्यों, भिन्नताओं और न्यूनतम आदेश मात्रा की पुष्टि करें; फ़िलामेंट खपत जाँचने के लिए 3MF परियोजना को फिर से 3D प्रिंटिंग स्लाइसर का उपयोग करके काट लें.

[पूर्ण BOM, खरीद लिंक और लागत धारणा](docs/bom.md#estimated-kit-cost).

---

<a id="urdf-export"></a>
## URDF निर्यात

मौज़ूदा स्टैंडअलोन निर्यात [`simulation/urdf/`](../../../simulation/urdf): [URDF](../../../simulation/urdf/so_arm_102.urdf) · [Xacro](../../../simulation/urdf/so_arm_102.xacro) में है. `meshes/` को वर्णन फ़ाइल के बगल में रखें; मेश पथ इस फ़ोल्डर से संबंधित हैं.

- फ़ॉलोअर के मॉडल में **D6.1 के जबड़े** हैं। हर जबड़ा 41.5 mm चलता है और दोनों के बीच की अधिकतम दूरी **83 mm** है। `clamp2`, `clamp1` की गति का `-1` गुणक के साथ अनुसरण करता है।
- सभी आठ लिंक दिखाने के लिए STL मेश और टक्कर की जाँच के लिए आकार के अनुरूप बॉक्स इस्तेमाल होते हैं। मॉडल में कंट्रोलर का खोल, कैमरा होल्डर और एक केबल क्लिप शामिल हैं।
- **0.938 kg के अनुमानित द्रव्यमान** में 70 g के छह सर्वो, आधार का 105 g का बेयरिंग और ठोस स्टील की गाइड रॉड शामिल हैं। गणना में PLA, 30% इनफ़िल, 6 परिधियाँ, ऊपर और नीचे 6 परतें, 0.2 mm परत की ऊँचाई और 0.4 mm एक्सट्रूज़न चौड़ाई मानी गई है। निर्माण की सेटिंग के लिए [प्रिंटिंग गाइड](docs/printing.md) देखें।

---

<a id="-repository-structure"></a>
## रिपोजिटरी संरचना

```
├── models/
│   ├── 3mf/                 # स्लाइसर परियोजनाएँ: लीडर, फॉलोअर लिंक, ग्रिपर और बेस
│   ├── stl/                 # प्रिंट-तैयार मेश
│   │   ├── follower/        # फॉलोअर आर्म के सभी भाग
│   │   ├── leader/          # लीडर आर्म के सभी भाग
│   │   └── test/            # ग्रिपर रॉड फिट परीक्षण प्लेट
│   └── step/                # CAD स्रोत, follower/ और leader/
├── docs/
│   ├── printing.md          # सामग्री, स्लाइसर विन्यास, मात्रा
│   ├── bom.md               # सामग्री सूची
│   ├── assembly-guide.md    # भागों और फास्टनर के साथ चरण सूची
│   ├── specifications.md    # ज्यामिति, सर्वोमोटर, मापा परिणाम vs SO-ARM 101
│   ├── SO-ARM102_assembly_A5_v0.12.pdf
│   ├── SO-ARM102_Follower_assembly_A5_v0.2.pdf
│   └── SO-ARM102_Known_issues_v0.1.pdf
├── assets/
│   ├── images/              # फोटो, रेंडर, पुस्तिका पृष्ठ, परीक्षण फोटो
│   └── video/               # वीडियो तथा GIF का पूर्वावलोकन करें
├── LICENSING.md             # कौन सा लाइसेंस किस फ़ाइल को कवर करता है
└── NOTICE                   # तृतीय पक्ष श्रेय
```

---

<a id="-known-issues"></a>
## ⚠️ ज्ञात समस्याएँ

स्वतंत्र परीक्षण से मिले असेंबली नोट; जोड़ते समय इन्हें जाँचें।

1. **v0.12 पुस्तिका का उपयोग करें।** पुरानी पुस्तिकाएँ HAT नियंत्रक और पुराने ग्रिपर भाग दिखाती हैं। v0.12 में दोनों आर्म पर Bus Servo Adapter लगाया जाता है। असेंबली स्पष्टीकरण [docs/SO-ARM102_Known_issues_v0.1.pdf](../../SO-ARM102_Known_issues_v0.1.pdf) में हैं।
2. **M2 स्क्रू कई स्थानों पर पहुँचना कठिन है.** उनमें से कुछ के साथ लड़ने की उम्मीद करें.
3. **ग्रिपर्स क्लैंप्स कार्बन रॉड्स पर सख्त चलते हैं.** [रॉड फिट परीक्षण प्लेट](../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) छापें और D6.0, D6.1 या D6.2 क्लैंप सेट चुनें. रॉड व्यास आपूर्तिकर्ताओं के बीच भिन्न होता है, इसलिए असेंबली से पहले फिट जाँचें.
4. **अलग पैकेट के काले सर्वो केबल इस्तेमाल करें**, सर्वो के साथ आने वाले रंगीन केबल नहीं। प्रत्येक जोड़ को बंद करने से पहले केबल की लंबाई जाँचें, विशेष रूप से आधार से कंधे तक।
5. ** पुस्तक के दो स्थानों पर इकट्ठा करने का अनुक्रम असुविधाजनक है. फिक्सिंग से पहले दो कदम आगे पढ़ें.
6. **लीडर जोड़ ढीले लग सकते हैं।** पुस्तिका प्रत्येक लीडर सर्वो और उसके हॉर्न के बीच एक 8 × 2 mm रबर O-रिंग लगाती है।

कुछ और मिला? कृपया [एक मुद्दा खोलें](https://github.com/roboninecom/SO-ARM-102/issues).

---

<a id="-star-history"></a>
## ⭐ स्टार का इतिहास

[![स्टार का इतिहास — SO-ARM 102](https://api.star-history.com/chart?repos=roboninecom/SO-ARM102&type=date&legend=top-left&v=20261112)](https://www.star-history.com/?repos=roboninecom%2FSO-ARM102&type=date&legend=top-left)

---

<a id="-related-projects"></a>
## संबंधित परियोजनाएँ

- [SO-ARM100/101 पैरेलल ग्रिपर](https://github.com/roboninecom/SO-ARM100-101-Parallel-Gripper), ग्रिपर जिसे SO-ARM 102 ग्रिपर से विकसित किया गया
- [SO-ARM101](https://github.com/TheRobotStudio/SO-ARM100) द्वारा TheRobotStudio, रोबोट हाथ इस डिजाइन सफल है
- [स्मार्ट सीरियल सर्वोमोटर की व्यावहारिक तुलना](https://robonine.com/smart-serial-servo-motor-comparison-robotics/), सर्वोमोटर विकल्प के पीछे परीक्षण
- [रोबोटिक रोबोट हाथों के लिए एक फिलामेंट चुनें](https://robonine.com/choosing-filament-for-robotic-arm-applications/), PET-CF के पीछे परीक्षण

---

<a id="-license"></a>
## लाइसेंस

सर्वाधिकार (c) 2026 Robonine. विभिन्न प्रकार की सामग्री के लिए भिन्न लाइसेंस हैं:

| सामग्री | लाइसेंस |
|---|---|
| `models/` में हार्डवेयर डिजाइन | [CERN-OHL-P-2.0](../../../HARDWARE-LICENSE.txt) |
| सॉफ्टवेयर तथा कॉन्फ़िगरेशन | [Apache-2.0](../../../SOFTWARE-LICENSE.txt) |
| `docs/`, `assets/`, सभी `README.md` में दस्तावेज़ीकरण और छवियाँ | [CC BY 4.0](../../../DOCS-LICENSE.txt) |

फ़ाइल-दर-फ़ाइल मैप के लिए [LICENSING.md](LICENSING.md) और [REUSE.toml](../../../REUSE.toml) देखें.

---

<a id="-team"></a>
## टीम

| नाम | भूमिका | संपर्क |
|------|------|---------|
| **Alan Subin** | डिज़ाइन इंजीनियर: यांत्रिक डिजाइन, CAD, एसेम्बलिंग पुस्तिका | [LinkedIn](https://www.linkedin.com/in/alan-subin/) |
| **Boris Kotov** | सॉफ्टवेयर तथा परीक्षण इंजीनियर: प्रोटोटाइप, मुद्रण, परीक्षण rigs | [Telegram](https://t.me/bkotov) |
| **Nikita Bragin** | परियोजना प्रबंधक | [LinkedIn](https://www.linkedin.com/in/nikita-bragin-82296b29/) |
| **Mikhail Chistiakov** | औद्योगिक डिज़ाइनर: रोबोट हाथ का रूप व आकार | [Telegram](https://t.me/brrryska) |
| **Mikhail Zhmaylo** |  संरचनात्मक इंजीनियर: कठोरता मॉडल, विवर्तन को कम करने के लिए डिजाइन परिवर्तन | [Telegram](https://t.me/mikhail_zhmaylo) |
| **Vladislav Eremenko** |  संरचनात्मक इंजीनियर: शक्ति और थर्मल विश्लेषण, टोपोलॉजी अनुकूलन | [Telegram](https://t.me/v1ad_eremenko) |
| **Vladimir Osipov** | जाँचकर्ता तथा सलाहकार: स्वतंत्र परीक्षण निर्माण | [LinkedIn](https://www.linkedin.com/in/vladimirosipov/) |

<div align="center">

** [Robonine](https://robonine.com) द्वारा रोबोटिक्स समुदाय के लिए बनाया गया** 🤖

</div>
<!-- /translated-content -->
