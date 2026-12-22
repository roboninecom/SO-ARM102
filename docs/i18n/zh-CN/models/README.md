<!-- translation-navigation -->
[English](../../en/models/README.md) · [Русский](../../ru/models/README.md) · [Español](../../es/models/README.md) · [Français](../../fr/models/README.md) · [Deutsch](../../de/models/README.md) · [Português (Brasil)](../../pt-BR/models/README.md) · [简体中文](README.md) · [日本語](../../ja/models/README.md) · [हिन्दी](../../hi/models/README.md) · [العربية](../../ar/models/README.md)

[英文原文](../../../../models/README.md)

[文档](../README.md) · [打印](../docs/printing.md) · [物料清单](../docs/bom.md) · [装配](../docs/assembly-guide.md) · [规格](../docs/specifications.md) · [模型](README.md) · [参与贡献](../CONTRIBUTING.md) · [许可说明](../LICENSING.md) · [翻译](../docs/translations.md)

> 本文为完整译文。各语言共用插图和原始 PDF 手册。翻译由人工智能辅助完成，尚未经母语使用者审校。
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="3d-models"></a>
# 3D 模型

| 文件夹 | 内容 |
|---|---|
| `3mf/` | 保存了平台布局、方向和支撑设置的 Bambu Studio 项目 |
| `stl/` | 可打印网格，二进制 STL，毫米 |
| `step/` | CAD 零件和装配 |

`stl/` 和 `step/` 文件夹使用相同划分：

- `follower/` — 从动臂的全部零件。
- `leader/` — 主动臂的全部零件。

`stl/test/` 存放夹爪导杆配合测试板。

<a id="3mf-slicer-projects"></a>
## 3MF 切片项目

| 项目 | 内容 | 保存的耗材配置 |
|---|---|---|
| [SO102.1.01_Follower_table_arm_links_PET-CF.3mf](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | 从动臂连杆和底座支架 | Fiberon PET-CF17 |
| [夹爪与底座 D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | 从动臂夹爪与底座，6.0 mm 导杆孔 | Bambu PETG-CF |
| [夹爪与底座 D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | 从动臂夹爪与底座，6.1 mm 导杆孔 | Bambu PETG-CF |
| [夹爪与底座 D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | 从动臂夹爪与底座，6.2 mm 导杆孔 | Bambu PETG-CF |
| [SO102.3.01_Leader_table_PLA+.3mf](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | 完整主动臂 | Bambu PLA Basic |
| [aruco_cube.3mf](../../../../models/3mf/aruco_cube.3mf) | Aruco 立方体零件 | Bambu PLA |
| [colored_figures.3mf](../../../../models/3mf/colored_figures.3mf) | 3 种颜色、4 种类型的图形 | Bambu PLA |

请在 **Bambu Studio** 中作为项目打开这些文件以保留设置。手臂项目使用 **Bambu Lab A1、0.4 mm 喷嘴**配置和 **256 × 256 mm** 热床。切片前选择打印机、喷嘴和耗材。较小热床需把零件分到更多平台，并保持方向和支撑。

主动臂请使用 **PLA+** 打印。保存的主动臂项目使用 **Bambu PLA Basic** 预设；如果装入的是 PLA+，请在切片软件中改选 PLA+。

一台主动臂加一台从动臂时，打印主动臂项目、从动臂连杆项目，以及一个夹爪与底座项目。

保存的设置、布局预览、零件编号、数量和打印参数见 [docs/printing.md](../docs/printing.md)。

<a id="test-plate-for-gripper-rods"></a>
## 夹爪导杆测试板

![夹爪导杆配合测试板](../../../../assets/images/3d%20print/rod-test-plate.png)

要使从动臂夹爪运动顺畅，需让夹爪孔径匹配导杆直径。用与夹爪相同的材料和设置（PETG-CF）打印[测试板](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL)。将 6 mm 导杆从大到小插入 6.0–6.2 mm 孔，选择滑动顺畅且间隙最小的孔。然后打印对应的夹爪与底座 3MF：**D6.0**、**D6.1** 或 **D6.2**。
<!-- /translated-content -->
