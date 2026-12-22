<!-- translation-navigation -->
[English](printing.md) · [Русский](../../ru/docs/printing.md) · [Español](../../es/docs/printing.md) · [Français](../../fr/docs/printing.md) · [Deutsch](../../de/docs/printing.md) · [Português (Brasil)](../../pt-BR/docs/printing.md) · [简体中文](../../zh-CN/docs/printing.md) · [日本語](../../ja/docs/printing.md) · [हिन्दी](../../hi/docs/printing.md) · [العربية](../../ar/docs/printing.md)

[English source](../../../printing.md)

[Documentation](../README.md) · [Printing](printing.md) · [BOM](bom.md) · [Assembly](assembly-guide.md) · [Specifications](specifications.md) · [Models](../models/README.md) · [Contributing](../CONTRIBUTING.md) · [Licensing](../LICENSING.md) · [Translations](translations.md)

> English reference. Shared illustrations and the original PDF booklet are unchanged.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="printing-the-parts"></a>
# Printing the parts

Every printed part of the SO-ARM 102 kit is in [`../models/stl/`](../../../../models/stl/).
The editable CAD sources with the same names are in [`../models/step/`](../../../../models/step/).

- `follower/` — All parts for the follower arm.
- `leader/` — All parts for the leader arm.
- `test/` — Gripper rod-fit test plate.

All parts fit a 180 × 180 mm bed. The largest part, the base, is 160 × 112.5 mm.

![All printed parts of the kit](../../../../assets/images/assembly/printed-parts.jpg)

<a id="material"></a>
## Material

| Where | Material | Why |
|---|---|---|
| Follower arm links and servo holders | PET-CF, annealed if possible | Stiffest and most heat-resistant option tested near warm servos |
| Follower gripper and base | PETG-CF | Tougher against knocks |
| Leader | PLA+ | Optimal cheap material |

The prototype was printed in **Fiberon PET-CF17**. In our filament tests, annealing cut PET-CF17
deflection after one hour at 65–70 °C from 3.4 mm to 0.3 mm. Annealing also makes the part more brittle,
so do not anneal parts that take impacts. Details:
[Choosing a filament for robotic arms](https://robonine.com/choosing-filament-for-robotic-arm-applications/).

<a id="3mf-slicer-projects"></a>
## 3MF slicer projects

The [3MF projects](../models/README.md#3mf-slicer-projects) include saved part orientations,
plate layouts and support settings. Open them as projects in **Bambu Studio**, select your
printer and filament, then slice and review the support preview.

| Project | Saved filament profile | Layer height | Walls | Top / bottom layers | Infill | Weight | Time |
|---|---|---|:-:|:-:|---|:-:|:-:|
| [Follower arm links](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | Fiberon PET-CF17 | 0.20 mm | 6 | 6 / 6 | 30 % cubic | 394 gr | 15,5 h |
| [Follower gripper and base D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % cubic | 287 gr | 14 h |
| [Follower gripper and base D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % cubic | 287 gr | 14 h |
| [Follower gripper and base D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % cubic | 287 gr | 14 h |
| [Leader](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | Bambu PLA Basic | 0.20 mm | 3 | 5 / 4 | 15 % gyroid | 457 gr | 23 h |

Print the leader in **PLA+**. The saved leader project uses the **Bambu PLA Basic** preset; select PLA+ in the slicer if that is the filament you load.

Print the [rod-fit test plate](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) in PETG-CF with the same settings as the clamps. Insert a 6 mm rod into the 6.0, 6.1 and 6.2 mm holes from largest to smallest and choose the hole with a smooth fit and minimal play. Then print the matching **D6.0**, **D6.1** or **D6.2** follower gripper and base project.

The arm projects save a **Bambu Lab A1, 0.4 mm nozzle** profile on a **256 × 256 mm** bed.
Individual parts still fit a 180 × 180 mm bed, but the supplied layouts need to be split
across more plates for that size. Automatic tree supports are the global default;
some parts have support overrides, manual support settings or support blockers.

| Leader layout | Follower arm links | Follower gripper and base |
|:-:|:-:|:-:|
| ![Leader slicer layout](../../../../assets/images/3d%20print/leader_3dprint_layout.png) | ![Follower arms](../../../../assets/images/3d%20print/follower_3dprint_layout.png) | ![Follower gripper and base](../../../../assets/images/3d%20print/gripper_3dprint.png) |

For the gripper gear and gear racks use 100 % infill.

**More infill makes the follower stiffer.** With 100 % infill on all links and 35 % on the base,
the gripper deflection under 300 g dropped from 3.4 mm to 2.34 mm. The cost is filament and time:
about 720 g and 27 h instead of 500 g and 21 h, gripper not included.
For the leader, keep the infill low. It only has to be light and quick to print.

**Orientation matters.** Upper arms print best tilted, so the surface
comes out clean and the thin section does not crack. Lay long parts so the layer lines run
along the length of the part.

<a id="part-list"></a>
## Part list

Quantities are for one complete kit: one follower and one leader.

<a id="follower-arm"></a>
### Follower arm

| Part number | Name | Qty |
|---|---|:-:|
| SO102.02.010 | Base | 1 |
| SO102.02.020 | Base ring | 1 |
| SO102.02.030 | Base washer | 1 |
| SO102.02.040 | Bottom top plate | 1 |
| SO102.02.050 | Bottom ring | 1 |
| SO102.02.060 | Bottom servo holder | 1 |
| SO102.02.070 | Bottom arm left | 1 |
| SO102.02.070-01 | Bottom arm right | 1 |
| SO102.02.080 | Upper arm left | 1 |
| SO102.02.080-01 | Upper arm right | 1 |
| SO102.02.090 | Wrist holder | 1 |
| SO102.02.101 | Board holder | 1 |
| SO102.02.101-01 | Board cap | 1 |
| SO102.02.130 | Cable snap | 1 |
| RB9.01.062.012 | Main frame (D6.1) | 1 |
| RB9.01.062.025 | Clamp (D6.0, D6.1 or D6.2) | 2 |
| RB9.01.062.030 | Gear rack | 2 |
| RB9.01.062.040 | Gear for gripper | 1 |
| RB9.01.062.050 | Washer | 2 |
| RB9.01.062.075 | Camera holder | 1 |
| RB9.01.062.090 | Camera spacer | 1 |
| RB9.01.062.100 | Nail | 2 |

`D6.0`, `D6.1` and `D6.2` mean the rod bores are sized for 6.0 mm, 6.1 mm or 6.2 mm. Choose the size with the rod-fit test plate. The main frame STL currently supplied is D6.1.

<a id="leader-arm"></a>
### Leader arm

| Part number | Name | Qty |
|---|---|:-:|
| — | SO102 Handle | 1 |
| — | SO102 Trigger | 1 |
| — | SO102 Washer | 1 |
| — | SO102 Wrist roll | 1 |
| SO102.02.010 | Base | 1 |
| SO102.02.020 | Base ring | 1 |
| SO102.02.030 | Base washer | 1 |
| SO102.02.040 | Bottom top plate | 1 |
| SO102.02.050 | Bottom ring | 1 |
| SO102.02.060 | Bottom servo holder | 1 |
| SO102.02.070 | Bottom arm left | 1 |
| SO102.02.070-01 | Bottom arm right | 1 |
| SO102.02.080 | Upper arm left | 1 |
| SO102.02.080-01 | Upper arm right | 1 |
| SO102.02.090 | Wrist holder | 1 |
| SO102.02.101 | Board holder | 1 |
| SO102.02.101-01 | Board cap | 1 |
| SO102.02.130 | Cable snap | 1 |

<a id="about-the-stl-files"></a>
## About the STL files

The STL files were exported from the STEP sources with a chord tolerance of 0.02 mm.
If you change a part, edit the STEP and export a new STL with the same name.
<!-- /translated-content -->
