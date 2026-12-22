<!-- translation-navigation -->
[English](../../en/docs/printing.md) · [Русский](../../ru/docs/printing.md) · [Español](../../es/docs/printing.md) · [Français](../../fr/docs/printing.md) · [Deutsch](../../de/docs/printing.md) · [Português (Brasil)](../../pt-BR/docs/printing.md) · [简体中文](printing.md) · [日本語](../../ja/docs/printing.md) · [हिन्दी](../../hi/docs/printing.md) · [العربية](../../ar/docs/printing.md)

[英文原文](../../../printing.md)

[文档](../README.md) · [打印](printing.md) · [物料清单](bom.md) · [装配](assembly-guide.md) · [规格](specifications.md) · [模型](../models/README.md) · [参与贡献](../CONTRIBUTING.md) · [许可说明](../LICENSING.md) · [翻译](translations.md)

> 本文为完整译文。各语言共用插图和原始 PDF 手册。翻译由人工智能辅助完成，尚未经母语使用者审校。
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="printing-the-parts"></a>
# 打印零件

SO-ARM 102 套件的全部打印件位于 [`../models/stl/`](../../../../models/stl/)。
同名可编辑 CAD 源文件位于 [`../models/step/`](../../../../models/step/)。

- `follower/` — 从动臂的全部零件。
- `leader/` — 主动臂的全部零件。
- `test/` — 夹爪导杆配合测试板。

所有零件均可放在 180 × 180 mm 热床上。最大零件底座尺寸为 160 × 112.5 mm。

![套件全部打印件](../../../../assets/images/assembly/printed-parts.jpg)

<a id="material"></a>
## 材料

| 位置 | 材料 | 原因 |
|---|---|---|
| 从动臂连杆和舵机支架 | PET-CF，尽可能退火 | 在发热舵机附近测试过的最刚且最耐热选项 |
| 从动臂夹爪与底座 | PETG-CF | 更耐冲击 |
| 主动臂 | PLA+ | 合适的廉价材料 |

原型使用 **Fiberon PET-CF17** 打印。在我们的耗材测试中，退火使 PET-CF17 在 65–70 °C 下一小时后的挠度从 3.4 mm 降至 0.3 mm。退火也会让零件更脆，因此不要退火承受冲击的零件。详情见：[为机械臂选择耗材](https://robonine.com/choosing-filament-for-robotic-arm-applications/)。

<a id="3mf-slicer-projects"></a>
## 3MF 切片项目

[3MF 项目](../models/README.md#3mf-slicer-projects)保存了零件方向、平台布局和支撑设置。请在 **Bambu Studio** 中作为项目打开，选择打印机和耗材，切片并检查支撑预览。

| 项目 | 保存的耗材配置 | 层高 | 墙 | 顶层 / 底层 | 填充 | 重量 | 时间 |
|---|---|---|:-:|:-:|---|:-:|:-:|
| [从动臂连杆](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | Fiberon PET-CF17 | 0.20 mm | 6 | 6 / 6 | 30% 立方 | 394 gr | 15,5 h |
| [从动臂夹爪与底座 D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30% 立方 | 287 gr | 14 h |
| [从动臂夹爪与底座 D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30% 立方 | 287 gr | 14 h |
| [从动臂夹爪与底座 D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30% 立方 | 287 gr | 14 h |
| [主动臂](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | Bambu PLA Basic | 0.20 mm | 3 | 5 / 4 | 15% 螺旋体 | 457 gr | 23 h |

主动臂请使用 **PLA+** 打印。保存的主动臂项目使用 **Bambu PLA Basic** 预设；如果装入的是 PLA+，请在切片软件中改选 PLA+。

用与夹爪相同的设置以 PETG-CF 打印[导杆配合测试板](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL)。将 6 mm 导杆从大到小插入 6.0、6.1 和 6.2 mm 孔，选择滑动顺畅且间隙最小的孔。然后打印对应的 **D6.0**、**D6.1** 或 **D6.2** 夹爪与底座项目。

手臂项目保存了 **Bambu Lab A1、0.4 mm 喷嘴**配置，热床为 **256 × 256 mm**。单个零件仍可放在 180 × 180 mm 热床上，但所提供的布局需要拆到更多平台。默认使用自动树状支撑；部分零件有支撑覆盖、手动支撑或支撑屏蔽。

| 主动臂布局 | 从动臂连杆 | 从动臂夹爪与底座 |
|:-:|:-:|:-:|
| ![切片软件中的主动臂布局](../../../../assets/images/3d%20print/leader_3dprint_layout.png) | ![从动臂连杆](../../../../assets/images/3d%20print/follower_3dprint_layout.png) | ![从动臂夹爪与底座](../../../../assets/images/3d%20print/gripper_3dprint.png) |

夹爪齿轮和齿条使用 100% 填充。

**更高填充会让从动臂更刚。** 连杆 100% 填充、底座 35% 填充时，夹爪在 300 g 载荷下的挠度从 3.4 mm 降至 2.34 mm。代价是耗材和时间：约 720 g 和 27 h，而不是 500 g 和 21 h，不含夹爪。主动臂保持低填充：它只需轻且打印快。

**方向很重要。** 上臂最好倾斜打印，表面更干净，薄壁也不易开裂。长零件应让层线沿长度方向。

<a id="part-list"></a>
## 零件清单

数量按完整套件计算：一台从动臂和一台主动臂。

<a id="follower-arm"></a>
### 从动臂

| 零件编号 | 名称 | 数量 |
|---|---|:-:|
| SO102.02.010 | 底座 | 1 |
| SO102.02.020 | 底座环 | 1 |
| SO102.02.030 | 底座垫圈 | 1 |
| SO102.02.040 | 底部顶板 | 1 |
| SO102.02.050 | 下环 | 1 |
| SO102.02.060 | 下部舵机支架 | 1 |
| SO102.02.070 | 下臂左侧 | 1 |
| SO102.02.070-01 | 下臂右侧 | 1 |
| SO102.02.080 | 上臂左侧 | 1 |
| SO102.02.080-01 | 上臂右侧 | 1 |
| SO102.02.090 | 腕部支架 | 1 |
| SO102.02.101 | 电路板支架 | 1 |
| SO102.02.101-01 | 电路板盖 | 1 |
| SO102.02.130 | 线缆卡扣 | 1 |
| RB9.01.062.012 | 主框架 (D6.1) | 1 |
| RB9.01.062.025 | 夹爪 (D6.0、D6.1 或 D6.2) | 2 |
| RB9.01.062.030 | 齿条 | 2 |
| RB9.01.062.040 | 夹爪齿轮 | 1 |
| RB9.01.062.050 | 垫圈 | 2 |
| RB9.01.062.075 | 相机支架 | 1 |
| RB9.01.062.090 | 相机垫块 | 1 |
| RB9.01.062.100 | 销钉 | 2 |

`D6.0`、`D6.1` 和 `D6.2` 表示导杆孔分别为 6.0 mm、6.1 mm 或 6.2 mm。用测试板选择尺寸。目前提供的主框架 STL 为 D6.1。

<a id="leader-arm"></a>
### 主动臂

| 零件编号 | 名称 | 数量 |
|---|---|:-:|
| — | SO102 手柄 | 1 |
| — | SO102 扳机 | 1 |
| — | SO102 垫圈 | 1 |
| — | SO102 腕部旋转件 | 1 |
| SO102.02.010 | 底座 | 1 |
| SO102.02.020 | 底座环 | 1 |
| SO102.02.030 | 底座垫圈 | 1 |
| SO102.02.040 | 底部顶板 | 1 |
| SO102.02.050 | 下环 | 1 |
| SO102.02.060 | 下部舵机支架 | 1 |
| SO102.02.070 | 下臂左侧 | 1 |
| SO102.02.070-01 | 下臂右侧 | 1 |
| SO102.02.080 | 上臂左侧 | 1 |
| SO102.02.080-01 | 上臂右侧 | 1 |
| SO102.02.090 | 腕部支架 | 1 |
| SO102.02.101 | 电路板支架 | 1 |
| SO102.02.101-01 | 电路板盖 | 1 |
| SO102.02.130 | 线缆卡扣 | 1 |

<a id="about-the-stl-files"></a>
## 关于 STL 文件

STL 文件由 STEP 源以 0.02 mm 弦高公差导出。若修改零件，请编辑 STEP 并导出同名新 STL。
<!-- /translated-content -->
