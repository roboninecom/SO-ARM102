<!-- translation-navigation -->
[English](../../en/models/README.md) · [Русский](../../ru/models/README.md) · [Español](README.md) · [Français](../../fr/models/README.md) · [Deutsch](../../de/models/README.md) · [Português (Brasil)](../../pt-BR/models/README.md) · [简体中文](../../zh-CN/models/README.md) · [日本語](../../ja/models/README.md) · [हिन्दी](../../hi/models/README.md) · [العربية](../../ar/models/README.md)

[Original en inglés](../../../../models/README.md)

[Documentación](../README.md) · [Impresión](../docs/printing.md) · [Materiales](../docs/bom.md) · [Montaje](../docs/assembly-guide.md) · [Especificaciones](../docs/specifications.md) · [Modelos](README.md) · [Contribuir](../CONTRIBUTING.md) · [Licencias](../LICENSING.md) · [Traducciones](../docs/translations.md)

> Traducción completa del documento. Las ilustraciones y el manual PDF original se comparten entre idiomas. Traducción realizada con ayuda de IA; aún no revisada por hablantes nativos.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="3d-models"></a>
# Modelos 3D

| Carpeta | Contenido |
|---|---|
| `3mf/` | Proyectos de Bambu Studio con disposiciones, orientación y soportes guardados |
| `stl/` | Mallas listas para imprimir, STL binario, milímetros |
| `step/` | Piezas y conjuntos CAD |

Las carpetas `stl/` y `step/` usan la misma división:

- `follower/` — Todas las piezas del brazo seguidor.
- `leader/` — Todas las piezas del brazo líder.

`stl/test/` contiene la placa de prueba de las varillas del gripper.

<a id="3mf-slicer-projects"></a>
## Proyectos de slicer 3MF

| Proyecto | Contenido | Perfil de filamento guardado |
|---|---|---|
| [SO102.1.01_Follower_table_arm_links_PET-CF.3mf](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | Eslabones del seguidor y soporte de la base | Fiberon PET-CF17 |
| [Pinza y base D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | Pinza y base del seguidor, orificios de 6.0 mm | Bambu PETG-CF |
| [Pinza y base D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | Pinza y base del seguidor, orificios de 6.1 mm | Bambu PETG-CF |
| [Pinza y base D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | Pinza y base del seguidor, orificios de 6.2 mm | Bambu PETG-CF |
| [SO102.3.01_Leader_table_PLA+.3mf](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | Brazo líder completo | Bambu PLA Basic |
| [aruco_cube.3mf](../../../../models/3mf/aruco_cube.3mf) | Piezas del cubo Aruco | Bambu PLA |
| [colored_figures.3mf](../../../../models/3mf/colored_figures.3mf) | Figuras de 3 colores y 4 tipos | Bambu PLA |

Abra estos archivos como proyectos en **Bambu Studio** para conservar los ajustes. Los proyectos de los brazos usan el perfil **Bambu Lab A1, boquilla 0.4 mm** en una cama de **256 × 256 mm**. Seleccione impresora, boquilla y filamento antes de cortar. Para una cama más pequeña, divida las piezas en placas adicionales conservando orientación y soportes.

Imprima el brazo líder en **PLA+**. El proyecto guardado del líder usa el preajuste **Bambu PLA Basic**; seleccione PLA+ en el slicer si ese es el filamento que carga.

Para un líder y un seguidor, imprima el proyecto del líder, el de eslabones del seguidor y un proyecto de pinza y base.

Los ajustes guardados, vistas de disposición, números de pieza, cantidades e impresión están en [docs/printing.md](../docs/printing.md).

<a id="test-plate-for-gripper-rods"></a>
## Placa de prueba de las varillas

![Placa de prueba de las varillas del gripper](../../../../assets/images/3d%20print/rod-test-plate.png)

Para que la pinza del seguidor se mueva con suavidad, ajuste el orificio de las mordazas al diámetro de la varilla. Imprima la [placa de prueba](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) con el mismo material y ajustes que las mordazas (PETG-CF). Inserte una varilla de 6 mm en los orificios de 6.0–6.2 mm de mayor a menor y elija el de ajuste suave con el mínimo juego. Después imprima el 3MF correspondiente de pinza y base **D6.0**, **D6.1** o **D6.2**.
<!-- /translated-content -->
