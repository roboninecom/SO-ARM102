<!-- translation-navigation -->
[English](README.md) · [Русский](../../ru/models/README.md) · [Español](../../es/models/README.md) · [Français](../../fr/models/README.md) · [Deutsch](../../de/models/README.md) · [Português (Brasil)](../../pt-BR/models/README.md) · [简体中文](../../zh-CN/models/README.md) · [日本語](../../ja/models/README.md) · [हिन्दी](../../hi/models/README.md) · [العربية](../../ar/models/README.md)

[English source](../../../../models/README.md)

[Documentation](../README.md) · [Printing](../docs/printing.md) · [BOM](../docs/bom.md) · [Assembly](../docs/assembly-guide.md) · [Specifications](../docs/specifications.md) · [Models](README.md) · [Contributing](../CONTRIBUTING.md) · [Licensing](../LICENSING.md) · [Translations](../docs/translations.md)

> English reference. Shared illustrations and the original PDF booklet are unchanged.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="3d-models"></a>
# 3D models

| Folder | Content |
|---|---|
| `3mf/` | Bambu Studio projects with saved plate layouts, orientation and support settings |
| `stl/` | Print-ready meshes, binary STL, millimetres |
| `step/` | CAD parts and assemblies |

The `stl/` and `step/` folders use the same split:

- `follower/` — All parts for the follower arm.
- `leader/` — All parts for the leader arm.

`stl/test/` holds the gripper rod-fit test plate.

<a id="3mf-slicer-projects"></a>
## 3MF slicer projects

| Project | Contents | Saved filament profile |
|---|---|---|
| [SO102.1.01_Follower_table_arm_links_PET-CF.3mf](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | Follower arm links and base holder | Fiberon PET-CF17 |
| [Follower gripper and base D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | Follower gripper and base, 6.0 mm rod bores | Bambu PETG-CF |
| [Follower gripper and base D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | Follower gripper and base, 6.1 mm rod bores | Bambu PETG-CF |
| [Follower gripper and base D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | Follower gripper and base, 6.2 mm rod bores | Bambu PETG-CF |
| [SO102.3.01_Leader_table_PLA+.3mf](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | Full leader arm | Bambu PLA Basic |
| [aruco_cube.3mf](../../../../models/3mf/aruco_cube.3mf) | Aruco cube parts | Bambu PLA |
| [colored_figures.3mf](../../../../models/3mf/colored_figures.3mf) | Figures of 3 colors and 4 types | Bambu PLA |

Open these files as projects in **Bambu Studio** to retain the saved settings.
The arm projects use the **Bambu Lab A1, 0.4 mm nozzle** profile on a **256 × 256 mm** bed.
Select your printer, nozzle and filament before slicing. For a smaller bed, split the parts
across additional plates while preserving their orientations and support settings.

Print the leader in **PLA+**. The saved leader project uses the **Bambu PLA Basic** preset; select PLA+ in the slicer if that is the filament you load.

For one leader + one follower print the leader project, the follower arm-links project and one gripper-and-base project.

Saved settings, layout previews, part numbers, quantities and print settings are in [docs/printing.md](../docs/printing.md).

<a id="test-plate-for-gripper-rods"></a>
## Test plate for Gripper Rods

![Gripper rods test plate](../../../../assets/images/3d%20print/rod-test-plate.png)

To make the follower gripper move smoothly, match the clamp hole size to the rod diameter. Print the [test plate](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) with the same material and settings as the clamps (PETG-CF). Insert a 6 mm rod into the 6.0–6.2 mm holes from largest to smallest and choose the hole with a smooth fit and minimal play. Then print the matching **D6.0**, **D6.1** or **D6.2** follower gripper and base 3MF.
<!-- /translated-content -->
