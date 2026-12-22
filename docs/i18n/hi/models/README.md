<!-- translation-navigation -->
[English](../../en/models/README.md) · [Русский](../../ru/models/README.md) · [Español](../../es/models/README.md) · [Français](../../fr/models/README.md) · [Deutsch](../../de/models/README.md) · [Português (Brasil)](../../pt-BR/models/README.md) · [简体中文](../../zh-CN/models/README.md) · [日本語](../../ja/models/README.md) · [हिन्दी](README.md) · [العربية](../../ar/models/README.md)

[अंग्रेज़ी मूल](../../../../models/README.md)

[दस्तावेज़](../README.md) · [प्रिंटिंग](../docs/printing.md) · [सामग्री सूची](../docs/bom.md) · [असेंबली](../docs/assembly-guide.md) · [विनिर्देश](../docs/specifications.md) · [मॉडल](README.md) · [योगदान](../CONTRIBUTING.md) · [लाइसेंस](../LICENSING.md) · [अनुवाद](../docs/translations.md)

> यह दस्तावेज़ का पूर्ण अनुवाद है। चित्र और मूल PDF पुस्तिका सभी भाषाओं में साझा हैं। अनुवाद AI की सहायता से तैयार किया गया है; मूल भाषा बोलने वालों ने अभी इसकी समीक्षा नहीं की है।
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="3d-models"></a>
# 3D मॉडल

| फ़ोल्डर | सामग्री |
|---|---|
| `3mf/` | सहेजे गए प्लेट लेआउट, दिशा और सपोर्ट वाली Bambu Studio परियोजनाएँ |
| `stl/` | प्रिंट-तैयार मेश, बाइनरी STL, मिलीमीटर |
| `step/` | CAD भाग और असेंबली |

`stl/` और `step/` फ़ोल्डर एक ही विभाजन उपयोग करते हैं:

- `follower/` — फॉलोअर आर्म के सभी भाग।
- `leader/` — लीडर आर्म के सभी भाग।

`stl/test/` में ग्रिपर रॉड फिट परीक्षण प्लेट है।

<a id="3mf-slicer-projects"></a>
## 3MF स्लाइसर परियोजनाएँ

| परियोजना | सामग्री | सहेजी गई फिलामेंट प्रोफ़ाइल |
|---|---|---|
| [SO102.1.01_Follower_table_arm_links_PET-CF.3mf](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | फॉलोअर आर्म लिंक और बेस होल्डर | Fiberon PET-CF17 |
| [ग्रिपर और बेस D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | फॉलोअर ग्रिपर और बेस, 6.0 mm रॉड छेद | Bambu PETG-CF |
| [ग्रिपर और बेस D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | फॉलोअर ग्रिपर और बेस, 6.1 mm रॉड छेद | Bambu PETG-CF |
| [ग्रिपर और बेस D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | फॉलोअर ग्रिपर और बेस, 6.2 mm रॉड छेद | Bambu PETG-CF |
| [SO102.3.01_Leader_table_PLA+.3mf](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | पूरा लीडर आर्म | Bambu PLA Basic |
| [aruco_cube.3mf](../../../../models/3mf/aruco_cube.3mf) | Aruco क्यूब भाग | Bambu PLA |
| [colored_figures.3mf](../../../../models/3mf/colored_figures.3mf) | 3 रंग और 4 प्रकार की आकृतियाँ | Bambu PLA |

सेटिंग रखने के लिए इन फ़ाइलों को **Bambu Studio** में परियोजना के रूप में खोलें। आर्म परियोजनाएँ **Bambu Lab A1, 0.4 mm नोज़ल** प्रोफ़ाइल और **256 × 256 mm** बेड उपयोग करती हैं। स्लाइस से पहले प्रिंटर, नोज़ल और फिलामेंट चुनें। छोटे बेड पर दिशा और सपोर्ट रखते हुए भागों को अतिरिक्त प्लेटों पर बाँटें।

लीडर को **PLA+** में छापें। सहेजी गई लीडर परियोजना **Bambu PLA Basic** प्रीसेट उपयोग करती है; यदि PLA+ लोड करते हैं तो स्लाइसर में PLA+ चुनें।

एक लीडर और एक फॉलोअर के लिए लीडर परियोजना, फॉलोअर आर्म-लिंक परियोजना और एक ग्रिपर-और-बेस परियोजना छापें।

सहेजी सेटिंग, लेआउट पूर्वावलोकन, भाग संख्या, मात्रा और प्रिंट सेटिंग [docs/printing.md](../docs/printing.md) में हैं।

<a id="test-plate-for-gripper-rods"></a>
## ग्रिपर रॉड परीक्षण प्लेट

![ग्रिपर रॉड फिट परीक्षण प्लेट](../../../../assets/images/3d%20print/rod-test-plate.png)

फॉलोअर ग्रिपर को सहज चलाने के लिए क्लैंप छेद को रॉड व्यास से मिलाएँ। क्लैंप वाली सामग्री और सेटिंग (PETG-CF) से [परीक्षण प्लेट](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) छापें। 6 mm रॉड को 6.0–6.2 mm छेदों में बड़े से छोटे क्रम में डालें और सहज फिट तथा न्यूनतम ढील वाला छेद चुनें। फिर मेल खाती ग्रिपर और बेस 3MF **D6.0**, **D6.1** या **D6.2** छापें।
<!-- /translated-content -->
