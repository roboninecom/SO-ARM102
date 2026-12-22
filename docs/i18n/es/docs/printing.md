<!-- translation-navigation -->
[English](../../en/docs/printing.md) · [Русский](../../ru/docs/printing.md) · [Español](printing.md) · [Français](../../fr/docs/printing.md) · [Deutsch](../../de/docs/printing.md) · [Português (Brasil)](../../pt-BR/docs/printing.md) · [简体中文](../../zh-CN/docs/printing.md) · [日本語](../../ja/docs/printing.md) · [हिन्दी](../../hi/docs/printing.md) · [العربية](../../ar/docs/printing.md)

[Original en inglés](../../../printing.md)

[Documentación](../README.md) · [Impresión](printing.md) · [Materiales](bom.md) · [Montaje](assembly-guide.md) · [Especificaciones](specifications.md) · [Modelos](../models/README.md) · [Contribuir](../CONTRIBUTING.md) · [Licencias](../LICENSING.md) · [Traducciones](translations.md)

> Traducción completa del documento. Las ilustraciones y el manual PDF original se comparten entre idiomas. Traducción realizada con ayuda de IA; aún no revisada por hablantes nativos.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="printing-the-parts"></a>
# Impresión de las piezas

Todas las piezas impresas del kit SO-ARM 102 están en [`../models/stl/`](../../../../models/stl/).
Las fuentes CAD editables con los mismos nombres están en [`../models/step/`](../../../../models/step/).

- `follower/` — Todas las piezas del brazo seguidor.
- `leader/` — Todas las piezas del brazo líder.
- `test/` — Placa de prueba de las varillas del gripper.

Todas las piezas caben en una cama de 180 × 180 mm. La pieza más grande, la base, mide 160 × 112.5 mm.

![Todas las piezas impresas del kit](../../../../assets/images/assembly/printed-parts.jpg)

<a id="material"></a>
## Material

| Ubicación | Material | Motivo |
|---|---|---|
| Eslabones del brazo seguidor y soportes de servo | PET-CF, recocido si es posible | La opción más rígida y resistente al calor probada cerca de servos calientes |
| Pinza y base del seguidor | PETG-CF | Más resistente a los golpes |
| Brazo líder | PLA+ | Material económico óptimo |

El prototipo se imprimió en **Fiberon PET-CF17**. En nuestras pruebas de filamento, el recocido redujo la desviación del PET-CF17 tras una hora a 65–70 °C de 3.4 mm a 0.3 mm. El recocido también hace la pieza más frágil, así que no recuezca piezas que reciben impactos. Detalles: [Elegir un filamento para brazos robóticos](https://robonine.com/choosing-filament-for-robotic-arm-applications/).

<a id="3mf-slicer-projects"></a>
## Proyectos de slicer 3MF

Los [proyectos 3MF](../models/README.md#3mf-slicer-projects) incluyen orientaciones, disposiciones de placa y soportes guardados. Ábralos como proyectos en **Bambu Studio**, seleccione su impresora y filamento, corte y revise la vista previa de soportes.

| Proyecto | Perfil de filamento guardado | Altura de capa | Paredes | Capas superiores / inferiores | Relleno | Peso | Tiempo |
|---|---|---|:-:|:-:|---|:-:|:-:|
| [Eslabones del brazo seguidor](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | Fiberon PET-CF17 | 0.20 mm | 6 | 6 / 6 | 30 % cúbico | 394 gr | 15,5 h |
| [Pinza y base del seguidor D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % cúbico | 287 gr | 14 h |
| [Pinza y base del seguidor D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % cúbico | 287 gr | 14 h |
| [Pinza y base del seguidor D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % cúbico | 287 gr | 14 h |
| [Brazo líder](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | Bambu PLA Basic | 0.20 mm | 3 | 5 / 4 | 15 % giroide | 457 gr | 23 h |

Imprima el brazo líder en **PLA+**. El proyecto guardado del líder usa el preajuste **Bambu PLA Basic**; seleccione PLA+ en el slicer si ese es el filamento que carga.

Imprima la [placa de prueba de las varillas](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) en PETG-CF con los mismos ajustes que las mordazas. Inserte una varilla de 6 mm en los orificios de 6.0, 6.1 y 6.2 mm de mayor a menor y elija el orificio con un ajuste suave y el mínimo juego. Después imprima el proyecto correspondiente de pinza y base **D6.0**, **D6.1** o **D6.2**.

Los proyectos de los brazos guardan un perfil **Bambu Lab A1, boquilla 0.4 mm** en una cama de **256 × 256 mm**. Las piezas individuales caben en una cama de 180 × 180 mm, pero hay que dividir las disposiciones en más placas. Los soportes de árbol automáticos son el valor predeterminado; algunas piezas tienen anulaciones, soportes manuales o bloqueadores.

| Disposición del líder | Eslabones del seguidor | Pinza y base del seguidor |
|:-:|:-:|:-:|
| ![Disposición del líder en el slicer](../../../../assets/images/3d%20print/leader_3dprint_layout.png) | ![Eslabones del seguidor](../../../../assets/images/3d%20print/follower_3dprint_layout.png) | ![Pinza y base del seguidor](../../../../assets/images/3d%20print/gripper_3dprint.png) |

Para el engranaje y las cremalleras de la pinza use relleno del 100 %.

**Más relleno hace más rígido el seguidor.** Con relleno del 100 % en todos los eslabones y 35 % en la base, la desviación de la pinza bajo 300 g bajó de 3.4 mm a 2.34 mm. El coste es filamento y tiempo: unos 720 g y 27 h en lugar de 500 g y 21 h, sin la pinza. En el líder mantenga el relleno bajo: solo debe ser ligero y rápido de imprimir.

**La orientación importa.** Los brazos superiores se imprimen mejor inclinados: la superficie queda limpia y la sección fina no se agrieta. Coloque las piezas largas de modo que las capas sigan la longitud.

<a id="part-list"></a>
## Lista de piezas

Las cantidades son para un kit completo: un seguidor y un líder.

<a id="follower-arm"></a>
### Brazo seguidor

| Número de pieza | Nombre | Cant. |
|---|---|:-:|
| SO102.02.010 | Base | 1 |
| SO102.02.020 | Anillo de la base | 1 |
| SO102.02.030 | Arandela de la base | 1 |
| SO102.02.040 | Placa superior inferior | 1 |
| SO102.02.050 | Anillo inferior | 1 |
| SO102.02.060 | Soporte inferior del servo | 1 |
| SO102.02.070 | Brazo inferior izquierdo | 1 |
| SO102.02.070-01 | Brazo inferior derecho | 1 |
| SO102.02.080 | Brazo superior izquierdo | 1 |
| SO102.02.080-01 | Brazo superior derecho | 1 |
| SO102.02.090 | Soporte de muñeca | 1 |
| SO102.02.101 | Soporte de placa | 1 |
| SO102.02.101-01 | Tapa de placa | 1 |
| SO102.02.130 | Clip de cable | 1 |
| RB9.01.062.012 | Bastidor principal (D6.1) | 1 |
| RB9.01.062.025 | Mordaza (D6.0, D6.1 o D6.2) | 2 |
| RB9.01.062.030 | Cremallera | 2 |
| RB9.01.062.040 | Engranaje de la pinza | 1 |
| RB9.01.062.050 | Arandela | 2 |
| RB9.01.062.075 | Soporte de cámara | 1 |
| RB9.01.062.090 | Separador de cámara | 1 |
| RB9.01.062.100 | Pasador | 2 |

`D6.0`, `D6.1` y `D6.2` significan orificios de varilla de 6.0 mm, 6.1 mm o 6.2 mm. Elija el tamaño con la placa de prueba. El STL del bastidor principal suministrado ahora es D6.1.

<a id="leader-arm"></a>
### Brazo líder

| Número de pieza | Nombre | Cant. |
|---|---|:-:|
| — | Empuñadura SO102 | 1 |
| — | Gatillo SO102 | 1 |
| — | Arandela SO102 | 1 |
| — | Giro de muñeca SO102 | 1 |
| SO102.02.010 | Base | 1 |
| SO102.02.020 | Anillo de la base | 1 |
| SO102.02.030 | Arandela de la base | 1 |
| SO102.02.040 | Placa superior inferior | 1 |
| SO102.02.050 | Anillo inferior | 1 |
| SO102.02.060 | Soporte inferior del servo | 1 |
| SO102.02.070 | Brazo inferior izquierdo | 1 |
| SO102.02.070-01 | Brazo inferior derecho | 1 |
| SO102.02.080 | Brazo superior izquierdo | 1 |
| SO102.02.080-01 | Brazo superior derecho | 1 |
| SO102.02.090 | Soporte de muñeca | 1 |
| SO102.02.101 | Soporte de placa | 1 |
| SO102.02.101-01 | Tapa de placa | 1 |
| SO102.02.130 | Clip de cable | 1 |

<a id="about-the-stl-files"></a>
## Acerca de los archivos STL

Los archivos STL se exportaron desde las fuentes STEP con una tolerancia de cuerda de 0.02 mm. Si cambia una pieza, edite el STEP y exporte un STL nuevo con el mismo nombre.
<!-- /translated-content -->
