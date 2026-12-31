<!-- translation-navigation -->
[English](assembly-guide.md) · [Русский](../../ru/docs/assembly-guide.md) · [Español](../../es/docs/assembly-guide.md) · [Français](../../fr/docs/assembly-guide.md) · [Deutsch](../../de/docs/assembly-guide.md) · [Português (Brasil)](../../pt-BR/docs/assembly-guide.md) · [简体中文](../../zh-CN/docs/assembly-guide.md) · [日本語](../../ja/docs/assembly-guide.md) · [हिन्दी](../../hi/docs/assembly-guide.md) · [العربية](../../ar/docs/assembly-guide.md)

[English source](../../../assembly-guide.md)

[Documentation](../README.md) · [Printing](printing.md) · [BOM](bom.md) · [Assembly](assembly-guide.md) · [Specifications](specifications.md) · [Models](../models/README.md) · [Contributing](../CONTRIBUTING.md) · [Licensing](../LICENSING.md) · [Translations](translations.md)

> English reference. Shared illustrations and the original PDF booklet are unchanged.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="assembly-guide"></a>
# Assembly guide

This guide follows the printed booklet
[SO-ARM102_assembly_A5_v0.12.pdf](../../../SO-ARM102_assembly_A5_v0.12.pdf) page by page.
Print the booklet on A5 landscape if you prefer paper.
The follower arm has its own booklet, [SO-ARM102_Follower_assembly_A5_v0.1.pdf](../../../SO-ARM102_Follower_assembly_A5_v0.1.pdf).
Assembly clarifications and known quality issues: [SO-ARM102_Known_issues_v0.1.pdf](../../../SO-ARM102_Known_issues_v0.1.pdf).

Before you start:

- Print all parts from [printing.md](printing.md) and collect the hardware from [bom.md](bom.md).
- You need hex keys 1.5 mm (M2) and 2 mm (M3), and a Phillips PH1 screwdriver for the servo horn screws.
- Read two steps ahead before tightening anything. Two places in the current order are awkward, see [Known issues](../README.md#-known-issues).

> ⚠️ **The leader runs on 5 V, the follower on 12 V.** Keep the power supplies apart.

Use a removable threadlocker compatible with the printed plastic, e.g. [Vibra-Tite VC-3](https://www.vibra-tite.com/faq/if-vc-3-has-mek-how-can-it-be-plastic-compatible/). Apply VC-3 to metal screw threads and let it dry fully before assembly (at least 30 minutes per its [technical data sheet](https://www.vibra-tite.com/wp-content/uploads/213_tds.pdf)); do not apply it wet to plastic. Confirm compatibility with your filament on a spare print first.

![Tools and voltage warning](../../../../assets/images/assembly/tools-and-voltage.jpg)

<a id="order-of-work"></a>
## Order of work

<a id="reading-the-illustrations"></a>
### Reading the illustrations

Yellow marks a new part; light grey marks a part that is already assembled. The part thumbnail
and quantity show what to add. The numbered circle is the assembly step; the dots show
progress. Part numbers, fastener sizes and servo IDs are the same in every language.

<a id="assembly-sequence"></a>
### Assembly sequence

1. Mount the horns on the servos. On the leader, fit one O-ring between the servo and the horn.
2. Build the follower arm (steps 1–14). Step 14 fits the camera holder. Steps 12–13 fit the Bus Servo Adapter.
3. Build the parallel gripper (gripper steps 1–6).
4. Finish the follower: mount the gripper, then the camera (follower steps 15–16).
5. Build the leader arm (steps 1–13), then fit the handle and trigger (leader steps 14–15).

<a id="servo-ids"></a>
## Servo IDs

Set each servo ID before it goes into the arm. Tools for setting IDs and calibrating are at
[lab.robonine.com](https://lab.robonine.com).

![Servo IDs](../../../../assets/images/assembly/servo-ids.jpg)

| ID | Joint | Follower servo | Leader servo |
|:-:|---|---|---|
| 1 | Base rotation | STS3235 | STS3215 |
| 2 | Shoulder lift | STS3250 | STS3215 |
| 3 | Elbow flex | STS3250 | STS3215 |
| 4 | Wrist flex | STS3235 | STS3215 |
| 5 | Wrist roll | STS3215-C049 | STS3215-C066 |
| 6 | Gripper / trigger | STS3215-C049 | STS3215-C066 |

<a id="0-servo-horns"></a>
## 0. Servo horns

Leader servos are STS3215-C066. On the follower, ID 1 and ID 4 are STS3235, ID 2 and ID 3 are STS3250, and ID 5 and ID 6 are STS3215-C049.

Mount one servo horn disk with an M3 × 6 servo-kit screw on servos ID 1, ID 2, ID 3 and ID 4. Horn screws come with the servos. Screws marked “servo kit” on a step are from the servo pack, not the loose fastener bag.

On the leader, put one O-ring between the servo and the horn disk on ID 1, ID 2, ID 3 and ID 4 now. ID 5 and ID 6 get their horn disks at later steps; on the leader those two servos also get an O-ring then. Getting this order wrong can jam the ring between the servo shell and the horn.

<a id="1-13-arm-body-follower-and-leader"></a>
## 1–13. Arm body, follower and leader

Build the follower first, then repeat these steps for the leader. Printed part names match [printing.md](printing.md). On the leader, steps 3, 6, 7 and 8 use 2×6 servo-kit screws instead of M2×6, and step 9 uses STS3215-C066 and one O-ring. Use the black short and long servo cables from the separate package, not the multicoloured cables that come with the servos.

| Step | Parts | Fasteners |
|:-:|---|---|
| 1 | SO102.02.060 Bottom servo holder, SO102.02.040 Bottom top plate | 3 × M3×16, 3 × M3 nut |
| 2 | — | 3 × M3×16, 3 × M3 nut |
| 3 | Servo ID 1 | Follower: 4 × M2×6. Leader: 4 × 2×6 servo kit |
| 4 | SO102.02.020 Base ring, bearing 6812, SO102.02.050 Bottom ring, SO102.02.010 Base | 6 × M3 nut, 6 × M3×16 |
| 5 | SO102.02.030 Base washer | 4 × M3×10, 6 × M3×16, 6 × M3 nut |
| 6 | Servos ID 2 and ID 3, SO102.02.070 Bottom arm left, SO102.02.070-01 Bottom arm right, 2 × Short servo cable, 1 × Long servo cable | Follower: 16 × M2×6. Leader: 16 × 2×6 servo kit |
| 7 | Servo ID 4, SO102.02.080-01 Upper arm right, 1 × Short servo cable | Follower: 4 × M2×6. Leader: 4 × 2×6 servo kit |
| 8 | SO102.02.080 Upper arm left, servo disk | Follower: 4 × M2×6, 8 × M3×10. Leader: 4 × 2×6 servo kit, 8 × M3×10 |
| 9 | Servo ID 5, SO102.02.090 Wrist holder, servo horn disk. Leader also takes one O-ring | 1 × M3×6 servo kit, 4 × 2×6 servo kit |
| 10 | 1 × Short servo cable, servo disk | 8 × M3×10 |
| 11 | Servo disk | 8 × M3×10 |
| 12 | SO102.02.101 Board holder, Bus Servo Adapter | 4 × M2 nut, 4 × M2×8 |
| 13 | SO102.02.101-01 Board cap, 1 × Long servo cable | — |

| | | |
|:-:|:-:|:-:|
| ![Step 1](../../../../assets/images/assembly/steps/shared-01.jpg) | ![Step 2](../../../../assets/images/assembly/steps/shared-02.jpg) | ![Step 3](../../../../assets/images/assembly/steps/shared-03.jpg) |
| ![Step 4](../../../../assets/images/assembly/steps/shared-04.jpg) | ![Step 5](../../../../assets/images/assembly/steps/shared-05.jpg) | ![Step 6](../../../../assets/images/assembly/steps/shared-06.jpg) |
| ![Step 7](../../../../assets/images/assembly/steps/shared-07.jpg) | ![Step 8](../../../../assets/images/assembly/steps/shared-08.jpg) | ![Step 9](../../../../assets/images/assembly/steps/shared-09.jpg) |
| ![Step 10](../../../../assets/images/assembly/steps/shared-10.jpg) | ![Step 11](../../../../assets/images/assembly/steps/shared-11.jpg) | ![Step 12](../../../../assets/images/assembly/steps/shared-12.jpg) |
| ![Step 13](../../../../assets/images/assembly/steps/shared-13.jpg) | | |

Use the black short and long servo cables from the separate package. Use the black short and long servo cables from the separate package. Check that each servo cable reaches the next joint with some slack before you close the joint.

<a id="14-camera-holder-follower-only"></a>
## 14. Camera holder, follower only

| Step | Parts | Fasteners |
|:-:|---|---|
| 14 | RB9.01.062.075 Camera holder | 5 × M3×10 |

| |
|:-:|
| ![Follower step 14](../../../../assets/images/assembly/steps/follower-01.jpg) |

<a id="gripper-1-6-follower-only"></a>
## Gripper 1–6, follower only

| Step | Parts | Fasteners |
|:-:|---|---|
| 1 | RB9.01.062.040 Gear for gripper on the servo horn disk, servo ID 6 | 4 × M3×4 set screw, 1 × M3×6 servo kit |
| 2 | 2 × RB9.01.062.025 Clamp (D6.1), 2 × RB9.01.062.030 Gear rack, 2 × RB9.01.062.100 Nail | — |
| 3 | 2 × rod Ø6 × 125 mm | — |
| 4 | RB9.01.062.012 Main frame (D6.1), 2 × bearing MF106, 2 × RB9.01.062.050 Washer | 2 × M3×10 |
| 5 | Click the rods into the main frame | — |
| 6 | Push the clamps to their outer stops, insert the servo | 3 × 2×6 servo kit |

The ×2 on step 2 is one jaw assembly for each side. The quantities in the table are the total.
Tighten the set screws from the horn side towards the gear, so no gap opens between them.
Before step 6, move servo ID 6 to its minimum position, so the gripper closes fully and opens to the full 85 mm.
Slide both clamps along the rods by hand before closing up. They should move freely without binding.

| | | |
|:-:|:-:|:-:|
| ![Gripper 1](../../../../assets/images/assembly/steps/gripper-01.jpg) | ![Gripper 2](../../../../assets/images/assembly/steps/gripper-02.jpg) | ![Gripper 3](../../../../assets/images/assembly/steps/gripper-03.jpg) |
| ![Gripper 4](../../../../assets/images/assembly/steps/gripper-04.jpg) | ![Gripper 5](../../../../assets/images/assembly/steps/gripper-05.jpg) | ![Gripper 6](../../../../assets/images/assembly/steps/gripper-06.jpg) |

<a id="follower-15-16"></a>
## Follower 15–16

| Step | Parts | Fasteners |
|:-:|---|---|
| 15 | Gripper assembly onto the wrist | 4 × 2×6 servo kit |
| 16 | RB9.01.062.090 Camera spacer, USB camera, SO102.02.130 Cable snap | 4 × M2×8, 4 × M2 nut |

| | |
|:-:|:-:|
| ![Follower 15](../../../../assets/images/assembly/steps/follower-02.jpg) | ![Follower 16](../../../../assets/images/assembly/steps/follower-03.jpg) |

<a id="leader-14-15"></a>
## Leader 14–15

| Step | Parts | Fasteners |
|:-:|---|---|
| 14 | SO102 Handle, SO102 Wrist roll, SO102.02.130 Cable snap, SO102 Washer, plastic part | 4 × M3×6 servo kit, 1 × 2×6 servo kit, 1 × M3×10 |
| 15 | SO102 Trigger, servo ID 6, one O-ring, servo horn disk | 5 × M3×6 servo kit, 4 × 2×6 servo kit |

| | |
|:-:|:-:|
| ![Leader 1](../../../../assets/images/assembly/steps/leader-01.jpg) | ![Leader 2](../../../../assets/images/assembly/steps/leader-02.jpg) |

<a id="mounting-and-first-start"></a>
## Mounting and first start

1. Clamp each base to the table with two C-clamps.
2. Connect the follower controller to the 12 V supply and the leader controller to the 5 V supply.
3. Connect both controllers to the computer with USB-C.
4. Calibrate both arms and start teleoperation at [lab.robonine.com](https://lab.robonine.com), or with the LeRobot SO-101 workflow.
<!-- /translated-content -->
