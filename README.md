# SO-ARM 102

<!-- documentation-languages -->
[English](docs/i18n/en/README.md) · [Русский](docs/i18n/ru/README.md) · [Español](docs/i18n/es/README.md) · [Français](docs/i18n/fr/README.md) · [Deutsch](docs/i18n/de/README.md) · [Português (Brasil)](docs/i18n/pt-BR/README.md) · [简体中文](docs/i18n/zh-CN/README.md) · [日本語](docs/i18n/ja/README.md) · [हिन्दी](docs/i18n/hi/README.md) · [العربية](docs/i18n/ar/README.md)
<!-- /documentation-languages -->

<div align="center">

![SO-ARM 102](assets/images/photos/so-arm-102-live.jpg)

**🎥 [Watch the preview video](https://www.youtube.com/watch?v=0L-BLQ0befc)** · **🛒 [Buy the kit](https://robonine.com/shop/so-arm102-robotic-arm-kit/)**

**SO-ARM 102 is an open-source leader–follower robot arm kit for teleoperation and imitation learning. Each arm has five degrees of freedom plus a gripper.**

<p align="left">
Building on SO-ARM 100 and 101, it combines a stiffer PET-CF frame with a parallel gripper.
</p>

[![Hardware: CERN-OHL-P-2.0](https://img.shields.io/badge/Hardware-CERN--OHL--P--2.0-blue.svg)](HARDWARE-LICENSE.txt)
[![Software: Apache-2.0](https://img.shields.io/badge/Software-Apache--2.0-blue.svg)](SOFTWARE-LICENSE.txt)
[![Docs: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-blue.svg)](DOCS-LICENSE.txt)
[![GitHub release](https://img.shields.io/github/v/release/roboninecom/SO-ARM-102)](https://github.com/roboninecom/SO-ARM-102/releases/latest)

📩 [hello@robonine.com](mailto:hello@robonine.com)

**DIY budget: ~$342 for components, or ~$375 including printing material.**
[BOM summary](#bill-of-materials) · [Itemised costs and purchase links](docs/bom.md#estimated-kit-cost)

> Rather not source the parts and print them yourself? **[Buy the SO-ARM 102 kit](https://robonine.com/shop/so-arm102-robotic-arm-kit/)**.

</div>

---

## ✨ What changed against SO-ARM 101

| | SO-ARM 101 | SO-ARM 102 |
|---|---|---|
| **Parallel gripper** | Angular jaw | **Two parallel jaws, 85 mm span** |
| **Stiffer frame: deflection at 300 g ¹** | 7.5 mm | **3.4–3.9 mm (−48–55%)** |
| **Faster shoulder and elbow, no load** | 45 RPM (STS3215) | **75 RPM (STS3250), +67%** |
| **Higher rated payload** | 150 g | **300 g (+100%)** |
| **Wider base rotation** | 220° | **352° (+60%)** |
| **Reach: horizontal / behind the base** | 441 / 377 mm | **483 / 473 mm (+9.5% / +25.5%)** |
| **Lower base joint backlash** | 8.75 counts | **5.00 counts (−43%)** |
| **Quieter at 1 m** | 70 dB | **60 dB (−10 dB)** |

¹ Frame test at full extension with printed servo dummies in joints 2, 3 and 4: SO-ARM 101 in PLA, SO-ARM 102 in Fiberon PET-CF17 at 25% infill. Servo speeds are manufacturer no-load ratings at 12 V; payloads are rated values. Full results and test conditions: [docs/specifications.md](docs/specifications.md).

---

## 🎥 Preview

<div align="center">

[![SO-ARM 102 preview](assets/video/so-arm-102-preview.gif)](https://www.youtube.com/watch?v=0L-BLQ0befc)

*Click for the full video, 21 s*

</div>

---

## 🤝 Configurations

### Single-arm: one leader + one follower

The standard kit. Move the leader by hand, and the follower repeats the motion.
Use it for teleoperation and for recording demonstrations for imitation learning.

![One leader and one follower](assets/images/renders/config-single-arm.jpg)

### Bimanual: two leaders + two followers

Two kits side by side. Each hand drives its own leader, so the followers can pass objects,
hold and work on a part, or do any task that needs two hands.

![Two leaders and two followers](assets/images/renders/config-dual-arm.jpg)

### The two arms

| Follower | Leader |
|:-:|:-:|
| ![Follower arm](assets/images/renders/follower.jpg) | ![Leader arm](assets/images/renders/leader.jpg) |
| Parallel gripper, wrist camera, 12 V | Handle with trigger, 5 V |

---

## 🚀 Build it in four steps

Prefer a ready kit? **[Buy the SO-ARM 102 kit](https://robonine.com/shop/so-arm102-robotic-arm-kit/)**.

### 1. Print the parts

Individual parts fit a 180 × 180 mm bed. The largest part is 160 mm long.
The supplied 3MF plate layouts use a 256 × 256 mm bed.

- 3MF slicer projects with saved orientation and support settings: [`models/3mf/`](models/3mf/)
  — [leader](models/3mf/SO102.3.01_Leader_table_PLA+.3mf), [follower arm links](models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf),
  [follower gripper and base D6.0](models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf),
  [D6.1](models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf),
  [D6.2](models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf)
- Choose D6.0, D6.1 or D6.2 after printing the [rod-fit test plate](models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL). Print the leader in PLA+.
- Project contents and printer profiles: [models/README.md](models/README.md)
- STL files, ready to slice: [`models/stl/`](models/stl/)
- STEP sources: [`models/step/`](models/step/)
- Material, settings and part quantities: [docs/printing.md](docs/printing.md)

### 2. Buy the hardware

Source the components from the [BOM summary](#bill-of-materials) and
[full BOM with purchase links](docs/bom.md). Budget **$342.4** for components,
or **$375.1** including printing material, before shipping and taxes.

| Arm | Servos | Controller | Power |
|---|---|---|---|
| Follower | 2 × STS3235, 2 × STS3250, 2 × STS3215 | Waveshare Bus Servo Adapter | **12 V** |
| Leader | 6 × STS3215 | Waveshare Bus Servo Adapter | **5 V** |

> ⚠️ **The leader runs on 5 V and the follower on 12 V.** Do not swap the power supplies.

### 3. Assemble

- Printable booklet, 48 pages A5: [docs/SO-ARM102_assembly_A5_v0.12.pdf](docs/SO-ARM102_assembly_A5_v0.12.pdf)
- Follower assembly booklet, 31 pages A5: [docs/SO-ARM102_Follower_assembly_A5_v0.2.pdf](docs/SO-ARM102_Follower_assembly_A5_v0.2.pdf)
- Assembly clarifications and known quality issues, 5 pages: [docs/SO-ARM102_Known_issues_v0.1.pdf](docs/SO-ARM102_Known_issues_v0.1.pdf)
- Step list with parts and fasteners: [docs/assembly-guide.md](docs/assembly-guide.md)

Tools: hex keys 1.5 mm (M2 screws) and 2 mm (M3 screws), and a Phillips PH1 screwdriver for the servo horn screws.

### 4. Set up the software

Servo IDs, calibration and lessons: **[lab.robonine.com](https://lab.robonine.com)**.
Use the SO-ARM 102 follower plugin with the standard `so101_leader` type.
**[LeRobot installation and setup](docs/lerobot.md)**.

---

## Bill of materials

Quantities and reference costs for **one leader + one follower**:

| Category / purchase links | Kit contents | Total (USD) |
|---|---|---:|
| [Servos](docs/bom.md#servos) | 6 × STS3215 7.4 V, 2 × STS3215 12 V, 2 × STS3235, 2 × STS3250 | $240.7 |
| [Electronics](docs/bom.md#electronics) | 2 controllers, 2 power supplies, 2 USB cables, 1 wrist camera | $50.5 |
| [Mechanical parts](docs/bom.md#mechanical-parts) | 4 bearings, 2 steel guide rods, 4 table clamps | $40.0 |
| [Fasteners](docs/bom.md#fasteners) | Screws and nuts; specified servo-kit screws included | $11.2 |
| **Components subtotal** | | **$342.4** |
| [Printing material](docs/bom.md#printing-materials) | 0.4 kg PET-CF17 + 0.3 kg PETG-CF + 0.5 kg PLA+ | $32.7 |
| **Total with printing material** | | **$375.1** |

Buying the example full packs and filament spools from scratch costs about **$430**,
including unused spares. These are reference estimates, not new supplier quotes.
Shipping, taxes, tools, a computer, a printer, electricity and assembly labour are excluded.
Confirm supplier prices, variants and minimum order quantities before ordering;
re-slice the 3MF projects to check filament consumption.

[Full BOM, purchase links and cost assumptions](docs/bom.md#estimated-kit-cost).

---

## URDF export

The [standalone export](simulation/urdf/) includes [URDF](simulation/urdf/so_arm_102.urdf) and
[Xacro](simulation/urdf/so_arm_102.xacro) descriptions. Keep the `meshes/` folder beside both files.

- The Follower model uses **D6.1 jaws**. Each jaw moves 41.5 mm for a maximum opening of **83 mm**.
  `clamp2` follows `clamp1` with a multiplier of `-1`.
- All eight links use STL visuals and fitted collision boxes. The model includes the
  controller enclosure, camera holder and one cable snap.
- The **0.938 kg** estimate includes six 70 g servos, a 105 g base bearing and solid steel guide rods.
  The print model assumes PLA, 30% infill, 6 perimeters, 6 top and bottom layers,
  0.2 mm layers and a 0.4 mm extrusion width. See the [printing guide](docs/printing.md) for fabrication settings.

---

## MuJoCo model

A [MuJoCo](https://mujoco.org) model of the follower is in [`simulation/mjcf/`](simulation/mjcf/):
[model](simulation/mjcf/so_arm_102.xml) · [scene with a floor](simulation/mjcf/scene.xml).
It is generated from the URDF and reuses its meshes, inertials, joint limits and collision boxes.
After changing the URDF, regenerate it with `python simulation/mjcf/build_mjcf.py`.

- **Joints:** LeRobot names (`shoulder_pan` … `wrist_roll`), in radians, with zero at the middle of each range,
  as in the SO-101 model. Shoulder lift and elbow flex turn the SO-101 way, opposite to the URDF axes,
  so that the SO-101 leader maps one to one in degrees. Keyframe `cad` is the CAD pose.
- **Gripper:** one `gripper` actuator sets the jaw span, 0 to 0.083 m; a constraint keeps the jaws symmetric.
- **Servos:** position actuators limited to the URDF stall torques. Gains, damping and friction are scaled
  from the SO-101 STS3215 model; they are estimates, not measured on this arm.
- **Check:** in 100,000 random collision-free poses the gripper tip reaches 488 mm horizontally and 541 mm high,
  against 483 mm and 544 mm in [the specifications](docs/specifications.md).

```bash
pip install mujoco
python -m mujoco.viewer --mjcf=simulation/mjcf/scene.xml   # mjpython on macOS
```

---

## 📁 Repository structure

```
├── models/
│   ├── 3mf/                 # Slicer projects: leader, follower arm links, gripper and base
│   ├── stl/                 # Print-ready meshes
│   │   ├── follower/        # All parts for the follower arm
│   │   ├── leader/          # All parts for the leader arm
│   │   └── test/            # Gripper rod-fit test plate
│   └── step/                # CAD sources, follower/ and leader/
├── docs/
│   ├── printing.md          # Material, slicer settings, quantities
│   ├── bom.md               # Bill of materials
│   ├── assembly-guide.md    # Step list with parts and fasteners
│   ├── specifications.md    # Geometry, servos, measured results vs SO-ARM 101
│   ├── SO-ARM102_assembly_A5_v0.12.pdf
│   ├── SO-ARM102_Follower_assembly_A5_v0.2.pdf
│   └── SO-ARM102_Known_issues_v0.1.pdf
├── assets/
│   ├── images/              # Photos, renders, booklet pages, test photos
│   └── video/               # Preview video and GIF
├── LICENSING.md             # Which licence covers which file
└── NOTICE                   # Third-party attribution
```

---

## ⚠️ Known issues

Build notes from independent testing; check these when assembling.

1. **Use booklet v0.12.** Earlier booklets show the HAT controller and older gripper parts. v0.12 fits a Bus Servo Adapter on both arms. Assembly clarifications are in [docs/SO-ARM102_Known_issues_v0.1.pdf](docs/SO-ARM102_Known_issues_v0.1.pdf).
2. **M2 screws are hard to reach in several places.** Expect to fight a few of them.
3. **The gripper clamps run tight on carbon rods.** Print the [rod-fit test plate](models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) and choose the D6.0, D6.1 or D6.2 clamp set. Rod diameters vary between suppliers, so check the fit before assembly.
4. **Use the black servo cables** from the separate package, not the multicoloured cables that come with the servos. Check the cable lengths before closing each joint, especially from the base to the shoulder.
5. **The assembly order is awkward in two places** of the booklet. Read two steps ahead before fastening.
6. **Leader joints can feel loose.** The booklet fits one 8 × 2 mm rubber O-ring between each leader servo and its horn.

Found something else? Please [open an issue](https://github.com/roboninecom/SO-ARM-102/issues).

---

## ⭐ Star History

[![Star History Chart for SO-ARM 102](https://api.star-history.com/chart?repos=roboninecom/SO-ARM102&type=date&legend=top-left&v=20261112)](https://www.star-history.com/?repos=roboninecom%2FSO-ARM102&type=date&legend=top-left)

---

## 🔗 Related projects

- [SO-ARM100/101 Parallel Gripper](https://github.com/roboninecom/SO-ARM100-101-Parallel-Gripper), the gripper the SO-ARM 102 gripper grew from
- [SO-ARM101](https://github.com/TheRobotStudio/SO-ARM100) by TheRobotStudio, the arm this design succeeds
- [Practical comparison of smart serial servos](https://robonine.com/smart-serial-servo-motor-comparison-robotics/), the tests behind the servo choice
- [Choosing a filament for robotic arms](https://robonine.com/choosing-filament-for-robotic-arm-applications/), the tests behind PET-CF

---

## 📄 License

Copyright (c) 2026 Robonine. Different kinds of material carry different licences:

| Material | Licence |
|---|---|
| Hardware designs in `models/` | [CERN-OHL-P-2.0](HARDWARE-LICENSE.txt) |
| Software and configuration | [Apache-2.0](SOFTWARE-LICENSE.txt) |
| Documentation and images in `docs/`, `assets/`, all `README.md` | [CC BY 4.0](DOCS-LICENSE.txt) |

See [LICENSING.md](LICENSING.md) and [REUSE.toml](REUSE.toml) for the file-by-file map.

---

## 👥 Team

| Name | Role | Contact |
|------|------|---------|
| **Alan Subin** | Design Engineer: mechanical design, CAD, assembly booklet | [LinkedIn](https://www.linkedin.com/in/alan-subin/) |
| **Boris Kotov** | Software and Test Engineer: prototypes, printing, test rigs | [Telegram](https://t.me/bkotov) |
| **Nikita Bragin** | Project Manager | [LinkedIn](https://www.linkedin.com/in/nikita-bragin-82296b29/) |
| **Mikhail Chistiakov** | Industrial Designer: look and form of the arm | [Telegram](https://t.me/brrryska) |
| **Mikhail Zhmaylo** | Structural Engineer: stiffness models, design changes to cut deflection | [Telegram](https://t.me/mikhail_zhmaylo) |
| **Vladislav Eremenko** | Structural Engineer: strength and thermal analysis, topology optimisation | [Telegram](https://t.me/v1ad_eremenko) |
| **Vladimir Osipov** | Tester and Consultant: independent test build | [LinkedIn](https://www.linkedin.com/in/vladimirosipov/) |

<div align="center">

**Built for the robotics community by [Robonine](https://robonine.com)** 🤖

</div>
