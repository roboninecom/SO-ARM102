<!-- translation-navigation -->
[English](../../en/docs/assembly-guide.md) · [Русский](../../ru/docs/assembly-guide.md) · [Español](assembly-guide.md) · [Français](../../fr/docs/assembly-guide.md) · [Deutsch](../../de/docs/assembly-guide.md) · [Português (Brasil)](../../pt-BR/docs/assembly-guide.md) · [简体中文](../../zh-CN/docs/assembly-guide.md) · [日本語](../../ja/docs/assembly-guide.md) · [हिन्दी](../../hi/docs/assembly-guide.md) · [العربية](../../ar/docs/assembly-guide.md)

[Original en inglés](../../../assembly-guide.md)

[Documentación](../README.md) · [Impresión](printing.md) · [Materiales](bom.md) · [Montaje](assembly-guide.md) · [Especificaciones](specifications.md) · [Modelos](../models/README.md) · [Contribuir](../CONTRIBUTING.md) · [Licencias](../LICENSING.md) · [Traducciones](translations.md)

> Traducción completa del documento. Las ilustraciones y el manual PDF original se comparten entre idiomas. Traducción realizada con ayuda de IA; aún no revisada por hablantes nativos.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="assembly-guide"></a>
# Guía de montaje

Esta guía sigue el folleto impreso [SO-ARM102_assembly_A5_v0.12.pdf](../../../SO-ARM102_assembly_A5_v0.12.pdf) página por página, imprimiéndolo en A5 horizontal si prefiere papel.
El brazo seguidor tiene su propio folleto, [SO-ARM102_Follower_assembly_A5_v0.2.pdf](../../../SO-ARM102_Follower_assembly_A5_v0.2.pdf).
Aclaraciones de montaje y problemas de calidad conocidos: [SO-ARM102_Known_issues_v0.1.pdf](../../../SO-ARM102_Known_issues_v0.1.pdf).

Antes de empezar:

- Imprima todas las piezas de [printing.md](printing.md) y recoja el hardware de [bom.md](bom.md).
- Necesita llaves hexagonales 1.5 mm (M2) y 2 mm (M3), y un destornillador Phillips PH1 para los tornillos de las bocinas.
- Dos lugares en el orden actual son incómodos, consulte [Problemas conocidos](../README.md#-known-issues) para obtener más información.

> ⚠️ **El brazo líder funciona a 5 V y el brazo seguidor a 12 V.** Mantenga separadas las fuentes de alimentación.

Use un fijador de roscas desmontable compatible con el plástico impreso, como [Vibra-Tite VC-3](https://www.vibra-tite.com/faq/if-vc-3-has-mek-how-can-it-be-plastic-compatible/). Aplique VC-3 a la rosca del tornillo metálico y deje secar completamente antes del montaje (al menos 30 minutos según la [ficha técnica](https://www.vibra-tite.com/wp-content/uploads/213_tds.pdf)); no lo aplique húmedo sobre plástico. Compruebe primero la compatibilidad con su filamento en una pieza de prueba.

![Herramientas y advertencia de voltaje](../../../../assets/images/assembly/tools-and-voltage.jpg)

<a id="order-of-work"></a>
## Orden de trabajo

<a id="reading-the-illustrations"></a>
### Lectura de las ilustraciones

El amarillo marca una pieza nueva; el gris claro marca una pieza ya montada. La miniatura y la cantidad muestran lo que hay que añadir. El círculo numerado es el paso de montaje; los puntos indican el progreso. Los números de pieza, los tamaños de fijación y los ID de servo son iguales en todos los idiomas.

<a id="assembly-sequence"></a>
### Secuencia de montaje

1. Monte las bocinas en los servos. En el líder, coloque una junta tórica entre el servo y la bocina.
2. Monte el brazo seguidor (pasos 1–14). El paso 14 coloca el soporte de cámara. Los pasos 12–13 colocan el Bus Servo Adapter.
3. Monte la pinza paralela (pasos de la pinza 1–6).
4. Termine el seguidor: monte la pinza y después la cámara (pasos 15–16 del seguidor).
5. Monte el brazo líder (pasos 1–13) y después el mango y el gatillo (pasos 14–15 del líder).

<a id="servo-ids"></a>
## Identificadores de servos

Establezca el ID de cada servomotor antes de que entre en el brazo del robot.Las herramientas para establecer los ID y calibrar están en [lab.robonine.com](https://lab.robonine.com).

![Servo IDs](../../../../assets/images/assembly/servo-ids.jpg)

| ID | Articulación | Servo del seguidor | Servo del líder |
|:-:|---|---|---|
| 1 | Giro de la base | STS3235 | STS3215 |
| 2 | Elevación del hombro | STS3250 | STS3215 |
| 3 | Flexión del codo | STS3250 | STS3215 |
| 4 | Flexión de la muñeca | STS3235 | STS3215 |
| 5 | Rotación de la muñeca | STS3215-C049 | STS3215-C066 |
| 6 | Pinza / gatillo | STS3215-C049 | STS3215-C066 |

<a id="0-servo-horns"></a>
## 0. Servo bocinas

Los servos del líder son STS3215-C066. En el seguidor, ID 1 e ID 4 son STS3235, ID 2 e ID 3 son STS3250, e ID 5 e ID 6 son STS3215-C049.

Monte un disco de bocina con un tornillo M3 × 6 del kit del servo en los servos ID 1, ID 2, ID 3 e ID 4. Los tornillos de las bocinas vienen con los servos. Los tornillos marcados «servo kit» en un paso proceden del paquete del servo, no de la bolsa de tornillería suelta.

En el líder, coloque ahora una junta tórica entre el servo y el disco de bocina en ID 1, ID 2, ID 3 e ID 4. ID 5 e ID 6 reciben sus discos de bocina en pasos posteriores; en el líder esos dos servos también reciben entonces una junta tórica. Un orden incorrecto puede atascar el anillo entre la carcasa del servo y la bocina.

<a id="111-arm-body-follower-and-leader"></a>
<a id="113-arm-body-follower-and-leader"></a>
## 1–13. Cuerpo del brazo: seguidor y líder

Monte primero el seguidor y después repita estos pasos para el líder. Los nombres de las piezas impresas coinciden con [printing.md](printing.md). En el líder, los pasos 3, 6, 7 y 8 usan tornillos 2×6 del kit del servo en lugar de M2×6, y el paso 9 usa STS3215-C066 y una junta tórica. Use los cables negros cortos y largos del paquete separado, no los cables multicolores que vienen con los servos.

| Paso | Piezas | Elementos de fijación |
|:-:|---|---|
| 1 | SO102.02.060 Soporte inferior del servomotor, SO102.02.040 Placa superior inferior | Tuerca 3 × M3×16, 3 × M3 |
| 2 | — | Tuerca 3 × M3×16, 3 × M3 |
| 3 | ID de servicio 1 | Seguidor: 4 × M2×6. Líder: 4 × 2×6 del kit del servo |
| 4 | SO102.02.020 Anillo base, cojinete 6812, SO102.02.050 Anillo inferior, SO102.02.010 Base | Tuerca 6 × M3×16, 6 × M3 |
| 5 | SO102.02.030 Arandela de base | 4 × M3×10, 6 × M3×16, 6 × tuerca M3 |
| 6 | Servos ID 2 e ID 3, SO102.02.070 Brazo inferior izquierdo, SO102.02.070-01 Brazo inferior derecho, 2 cables cortos de servo, 1 cable largo de servo | Seguidor: 16 × M2×6. Líder: 16 × 2×6 del kit del servo |
| 7 | Servo ID 4, SO102.02.080-01 brazo robot superior derecho, 1 cable corto de servo | Seguidor: 4 × M2×6. Líder: 4 × 2×6 del kit del servo |
| 8 | SO102.02.080 Brazo superior izquierdo, disco de servo | Seguidor: 4 × M2×6, 8 × M3×10. Líder: 4 × 2×6 del kit del servo, 8 × M3×10 |
| 9 | Servo ID 5, SO102.02.090 Soporte de muñeca, disco de bocina. El líder también lleva una junta tórica | 1 × M3×6 (del kit del servo), 4 × 2×6 (del kit del servo) |
| 10 | 1 cable corto de servo, disco de servo | 8 × M3×10 |
| 11 | Disco de servo | 8 × M3×10 |
| 12 | SO102.02.101 Soporte de placa, Bus Servo Adapter | 4 × tuerca M2, 4 × M2×8 |
| 13 | SO102.02.101-01 Tapa de placa, 1 × cable largo de servo | — |

| | | |
|:-:|:-:|:-:|
| ![Paso 1](../../../../assets/images/assembly/steps/shared-01.jpg) | ![Paso 2](../../../../assets/images/assembly/steps/shared-02.jpg) | ![Paso 3](../../../../assets/images/assembly/steps/shared-03.jpg) |
| ![Paso 4](../../../../assets/images/assembly/steps/shared-04.jpg) | ![Paso 5](../../../../assets/images/assembly/steps/shared-05.jpg) | ![Paso 6](../../../../assets/images/assembly/steps/shared-06.jpg) |
| ![Paso 7](../../../../assets/images/assembly/steps/shared-07.jpg) | ![Paso 8](../../../../assets/images/assembly/steps/shared-08.jpg) | ![Paso 9](../../../../assets/images/assembly/steps/shared-09.jpg) |
| ![Paso 10](../../../../assets/images/assembly/steps/shared-10.jpg) | ![Paso 11](../../../../assets/images/assembly/steps/shared-11.jpg) | ![Paso 12](../../../../assets/images/assembly/steps/shared-12.jpg) |
| ![Paso 13](../../../../assets/images/assembly/steps/shared-13.jpg) | | |

Use los cables negros cortos y largos del paquete separado. Compruebe que cada cable del servomotor llegue a la siguiente junta con algo de holgura antes de cerrar la junta.

<a id="14-camera-holder-follower-only"></a>
## 14. Soporte de cámara, solo brazo seguidor

| Paso | Piezas | Elementos de fijación |
|:-:|---|---|
| 14 | RB9.01.062.075 Soporte de cámara | 5 × M3×10 |

| |
|:-:|
| ![Paso 14 del seguidor](../../../../assets/images/assembly/steps/follower-01.jpg) |

<a id="gripper-16-follower-only"></a>
## Pinza 1–6, brazo robot seguidor solamente

| Paso | Piezas | Elementos de fijación |
|:-:|---|---|
| 1 | RB9.01.062.040 Engranaje para pinza en el disco de bocina, ID del servomotor 6 | 4 × M3×4 tornillo de fijación, 1 × M3×6 (del kit del servo) |
| 2 | 2 × RB9.01.062.025 (D6.1) Abrazadera, 2 × RB9.01.062.030 Cremallera, 2 × RB9.01.062.100 Clavo | — |
| 3 | 2 × barra Ø6 × 125 mm | — |
| 4 | RB9.01.062.012 Marco principal (D6.1), 2 × cojinete MF106, 2 × RB9.01.062.050 Arandela | 2 × M3×10 |
| 5 | Encaje las barras en el marco principal | — |
| 6 | Empuje las abrazaderas a sus topes exteriores, inserte el servomotor | 3 × 2×6 (del kit del servo) |

El ×2 del paso 2 indica un conjunto de mordaza para cada lado. Las cantidades de la tabla son los totales.

Apriete los tornillos prisioneros desde el lado del brazo del servo hacia el engranaje, para que no quede ningún hueco entre ambos. Antes del paso 6, lleve el servo con ID 6 a su posición mínima para que la pinza se cierre por completo y se abra hasta los 85 mm. Antes de cerrar el conjunto, deslice a mano ambas mordazas por las varillas. Deben moverse libremente, sin atascarse.

| | | |
|:-:|:-:|:-:|
| ![Gripper 1](../../../../assets/images/assembly/steps/gripper-01.jpg) | ![Gripper 2](../../../../assets/images/assembly/steps/gripper-02.jpg) | ![Gripper 3](../../../../assets/images/assembly/steps/gripper-03.jpg) |
| ![Gripper 4](../../../../assets/images/assembly/steps/gripper-04.jpg) | ![Gripper 5](../../../../assets/images/assembly/steps/gripper-05.jpg) | ![Gripper 6](../../../../assets/images/assembly/steps/gripper-06.jpg) |

<a id="follower-1516"></a>
## Seguidor 15–16

| Paso | Piezas | Elementos de fijación |
|:-:|---|---|
| 15 | Montaje de la pinza en la muñeca | 4 × 2×6 (del kit del servo) |
| 16 | RB9.01.062.090 Espaciador de cámara, cámara USB, SO102.02.130 Clip de cable | Tuerca 4 × M2×8, 4 × M2 |

| | |
|:-:|:-:|
| ![Seguidor 15](../../../../assets/images/assembly/steps/follower-02.jpg) | ![Seguidor 16](../../../../assets/images/assembly/steps/follower-03.jpg) |

<a id="leader-1415"></a>
## Líder 14–15

| Paso | Piezas | Elementos de fijación |
|:-:|---|---|
| 14 | SO102 Mango, SO102 Giro de muñeca, SO102.02.130 Clip de cable, SO102 Arandela, pieza de plástico | 4 × M3×6 (del kit del servo), 1 × 2×6 (del kit del servo), 1 × M3×10 |
| 15 | Gatillo SO102, servo ID 6, una junta tórica, disco de bocina | 5 × M3×6 (del kit del servo), 4 × 2×6 (del kit del servo) |

| | |
|:-:|:-:|
| ![Brazo robótico líder 1](../../../../assets/images/assembly/steps/leader-01.jpg) | ![Brazo robótico líder 2](../../../../assets/images/assembly/steps/leader-02.jpg) |


<a id="mounting-and-first-start"></a>
## Fijación y primera puesta en marcha

1. Sujete cada base a la mesa con dos abrazaderas en C.
2. Conecte el controlador del brazo seguidor a la fuente de 12 V y el controlador del brazo líder a la fuente de 5 V.
3. Conecta ambos controles al ordenador con USB-C.
4. Calibra ambos brazos robot y comienza la teleoperación en [lab.robonine.com](https://lab.robonine.com), o con el flujo de trabajo LeRobot SO-101.
<!-- /translated-content -->
