<!-- translation-navigation -->
[English](../../en/docs/assembly-guide.md) · [Русский](../../ru/docs/assembly-guide.md) · [Español](../../es/docs/assembly-guide.md) · [Français](assembly-guide.md) · [Deutsch](../../de/docs/assembly-guide.md) · [Português (Brasil)](../../pt-BR/docs/assembly-guide.md) · [简体中文](../../zh-CN/docs/assembly-guide.md) · [日本語](../../ja/docs/assembly-guide.md) · [हिन्दी](../../hi/docs/assembly-guide.md) · [العربية](../../ar/docs/assembly-guide.md)

[Original anglais](../../../assembly-guide.md)

[Documentation](../README.md) · [Impression](printing.md) · [Composants](bom.md) · [Montage](assembly-guide.md) · [Caractéristiques](specifications.md) · [Modèles](../models/README.md) · [Contribuer](../CONTRIBUTING.md) · [Licences](../LICENSING.md) · [Traductions](translations.md)

> Traduction intégrale du document. Les illustrations et le livret PDF original sont communs aux langues. Traduction assistée par IA, pas encore relue par des locuteurs natifs.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="assembly-guide"></a>
# Guide de montage

Ce guide suit le livret imprimé [SO-ARM102_assembly_A5_v0.12.pdf](../../../SO-ARM102_assembly_A5_v0.12.pdf) page par page, imprimé sur A5 paysage si vous préférez du papier.
Le bras suiveur a son propre livret, [SO-ARM102_Follower_assembly_A5_v0.2.pdf](../../../SO-ARM102_Follower_assembly_A5_v0.2.pdf).
Précisions d'assemblage et problèmes de qualité connus : [SO-ARM102_Known_issues_v0.1.pdf](../../../SO-ARM102_Known_issues_v0.1.pdf).

Avant de commencer :

- Imprimez toutes les pièces à partir de [printing.md](printing.md) et récupérez le matériel à partir de [bom.md](bom.md).
- Vous avez besoin de clés hexagonales 1.5 mm (M2) et 2 mm (M3), et d'un tournevis Phillips PH1 pour les vis des palonniers.
- Deux endroits dans l'ordre actuel sont mal placés, voir [Problèmes connus](../README.md#-known-issues) pour plus d'informations.

> ⚠️ **Le bras maître fonctionne sous 5 V, le bras suiveur sous 12 V.** Gardez leurs alimentations séparées.

Utilisez un frein-filet démontable compatible avec le plastique imprimé, par exemple [Vibra-Tite VC-3](https://www.vibra-tite.com/faq/if-vc-3-has-mek-how-can-it-be-plastic-compatible/). Appliquez VC-3 sur le filetage des vis métalliques et laissez sécher complètement avant assemblage (au moins 30 minutes selon la [fiche technique](https://www.vibra-tite.com/wp-content/uploads/213_tds.pdf)) ; ne l'appliquez pas humide sur le plastique. Vérifiez d'abord la compatibilité avec votre filament sur une pièce d'essai.

![Outils et avertissement de tension](../../../../assets/images/assembly/tools-and-voltage.jpg)

<a id="order-of-work"></a>
## Ordre des opérations

<a id="reading-the-illustrations"></a>
### Lecture des illustrations

Le jaune marque une pièce neuve ; le gris clair marque une pièce déjà assemblée. La vignette et la quantité indiquent ce qu'il faut ajouter. Le cercle numéroté est l'étape d'assemblage ; les points indiquent la progression. Les numéros de pièce, les tailles de fixation et les ID de servo sont identiques dans toutes les langues.

<a id="assembly-sequence"></a>
### Séquence d'assemblage

1. Montez les palonniers sur les servomoteurs. Sur le leader, placez un joint torique entre le servomoteur et le palonnier.
2. Assemblez le bras suiveur (étapes 1–14). L'étape 14 pose le support de caméra. Les étapes 12–13 posent le Bus Servo Adapter.
3. Assemblez la pince parallèle (étapes de pince 1–6).
4. Terminez le suiveur : montez la pince, puis la caméra (étapes 15–16 du suiveur).
5. Assemblez le bras leader (étapes 1–13), puis la poignée et la gâchette (étapes 14–15 du leader).

<a id="servo-ids"></a>
## Identifiants des servos

Réglez l'ID de chaque servomoteur avant qu'il ne passe dans le bras du robot.Les outils pour régler les ID et calibrer sont disponibles sur [lab.robonine.com](https://lab.robonine.com).

![Servo IDs](../../../../assets/images/assembly/servo-ids.jpg)

| ID | Articulation | Servo du suiveur | Servo du leader |
|:-:|---|---|---|
| 1 | Rotation de la base | STS3235 | STS3215 |
| 2 | Élévation de l’épaule | STS3250 | STS3215 |
| 3 | Flexion du coude | STS3250 | STS3215 |
| 4 | Flexion du poignet | STS3235 | STS3215 |
| 5 | Rotation du poignet | STS3215-C049 | STS3215-C066 |
| 6 | Pince / gâchette | STS3215-C049 | STS3215-C066 |

<a id="0-servo-horns"></a>
## 0. Servo klaxons

Les servomoteurs du leader sont des STS3215-C066. Sur le suiveur, ID 1 et ID 4 sont des STS3235, ID 2 et ID 3 sont des STS3250, et ID 5 et ID 6 sont des STS3215-C049.

Montez un disque de palonnier avec une vis M3 × 6 du kit du servomoteur sur les servomoteurs ID 1, ID 2, ID 3 et ID 4. Les vis des palonniers sont fournies avec les servomoteurs. Les vis marquées « servo kit » à une étape proviennent du sachet du servomoteur, pas du sachet de visserie séparé.

Sur le leader, placez maintenant un joint torique entre le servomoteur et le disque de palonnier sur ID 1, ID 2, ID 3 et ID 4. ID 5 et ID 6 reçoivent leurs disques de palonnier plus tard ; sur le leader ces deux servomoteurs reçoivent alors aussi un joint torique. Un mauvais ordre peut coincer l'anneau entre le boîtier du servomoteur et le palonnier.

<a id="111-arm-body-follower-and-leader"></a>
<a id="113-arm-body-follower-and-leader"></a>
## 1–13. Corps du bras, bras robotique suiveur et bras robotique leader

Assemblez d'abord le suiveur, puis répétez ces étapes pour le leader. Les noms des pièces imprimées correspondent à [printing.md](printing.md). Sur le leader, les étapes 3, 6, 7 et 8 utilisent des vis 2×6 du kit du servomoteur au lieu de M2×6, et l'étape 9 utilise STS3215-C066 et un joint torique. Utilisez les câbles noirs courts et longs du sachet séparé, pas les câbles multicolores fournis avec les servomoteurs.

| Étape | Pièces | Fixations |
|:-:|---|---|
| 1 | SO102.02.060 Support de servomoteur inférieur, SO102.02.040 Plaque supérieure inférieure | Écrou 3 × M3×16, 3 × M3 |
| 2 | — | Écrou 3 × M3×16, 3 × M3 |
| 3 | Numéro de service 1 | Suiveur : 4 × M2×6. Leader : 4 × 2×6 du kit du servomoteur |
| 4 | SO102.02.020 Bague de base, roulement 6812, SO102.02.050 Anneau inférieur, SO102.02.010 Base | Écrou 6 × M3×16, 6 × M3 |
| 5 | SO102.02.030 Rondelle de base | 4 × M3×10, 6 × M3×16, 6 × écrou M3 |
| 6 | Servos ID 2 et ID 3, SO102.02.070 Bras inférieur gauche, SO102.02.070-01 Bras inférieur droit, 2 câbles courts de servomoteur, 1 câble long de servomoteur | Suiveur : 16 × M2×6. Leader : 16 × 2×6 du kit du servomoteur |
| 7 | Servo ID 4, SO102.02.080-01 bras robot supérieur droit, 1 câble court de servomoteur | Suiveur : 4 × M2×6. Leader : 4 × 2×6 du kit du servomoteur |
| 8 | SO102.02.080 Bras supérieur gauche, disque de servomoteur | Suiveur : 4 × M2×6, 8 × M3×10. Leader : 4 × 2×6 du kit du servomoteur, 8 × M3×10 |
| 9 | Servomoteur ID 5, SO102.02.090 Support de poignet, disque de palonnier. Le leader prend aussi un joint torique | 1 × M3×6 (du kit du servomoteur), 4 × 2×6 (du kit du servomoteur) |
| 10 | 1 câble court de servomoteur, disque de servomoteur | 8 × M3×10 |
| 11 | Disque de servomoteur | 8 × M3×10 |
| 12 | SO102.02.101 Support de carte, Bus Servo Adapter | 4 × écrou M2, 4 × M2×8 |
| 13 | SO102.02.101-01 Couvercle de carte, 1 × câble long de servomoteur | — |

| | | |
|:-:|:-:|:-:|
| ![Step 1](../../../../assets/images/assembly/steps/shared-01.jpg) | ![Step 2](../../../../assets/images/assembly/steps/shared-02.jpg) | ![Step 3](../../../../assets/images/assembly/steps/shared-03.jpg) |
| ![Step 4](../../../../assets/images/assembly/steps/shared-04.jpg) | ![Step 5](../../../../assets/images/assembly/steps/shared-05.jpg) | ![Step 6](../../../../assets/images/assembly/steps/shared-06.jpg) |
| ![Step 7](../../../../assets/images/assembly/steps/shared-07.jpg) | ![Step 8](../../../../assets/images/assembly/steps/shared-08.jpg) | ![Step 9](../../../../assets/images/assembly/steps/shared-09.jpg) |
| ![Step 10](../../../../assets/images/assembly/steps/shared-10.jpg) | ![Step 11](../../../../assets/images/assembly/steps/shared-11.jpg) | ![Step 12](../../../../assets/images/assembly/steps/shared-12.jpg) |
| ![Step 13](../../../../assets/images/assembly/steps/shared-13.jpg) | | |

Utilisez les câbles noirs courts et longs du sachet séparé. Vérifiez que chaque câble de servomoteur atteigne le prochain joint avec un certain jeu avant de fermer le joint.

<a id="14-camera-holder-follower-only"></a>
## 14. Support de caméra, bras suiveur uniquement

| Étape | Pièces | Fixations |
|:-:|---|---|
| 14 | RB9.01.062.075 Support de caméra | 5 × M3×10 |

| |
|:-:|
| ![Étape 14 du suiveur](../../../../assets/images/assembly/steps/follower-01.jpg) |

<a id="gripper-16-follower-only"></a>
## Pince 1–6, bras robotique suiveur uniquement

| Étape | Pièces | Fixations |
|:-:|---|---|
| 1 | RB9.01.062.040 Engrenage pour préhenseur sur le disque de palonnier, servomoteur ID 6 | 4 × M3×4 vis de réglage, 1 × M3×6 (du kit du servomoteur) |
| 2 | Pince 2 × RB9.01.062.025 (D6.1), crémaillère 2 × RB9.01.062.030, clou 2 × RB9.01.062.100 | — |
| 3 | 2 × tige Ø6 × 125 mm | — |
| 4 | RB9.01.062.012 Cadre principal (D6.1), 2 × roulement MF106, 2 × RB9.01.062.050 Rondelle | 2 × M3×10 |
| 5 | Encliquetez les tiges dans le cadre principal | — |
| 6 | Poussez les pinces à leurs butées extérieures, insérez le servomoteur | 3 × 2×6 (du kit du servomoteur) |

Le ×2 de l’étape 2 correspond à un ensemble de mâchoire de chaque côté. Les quantités du tableau sont les totaux.

Serrez les vis de pression du côté du palonnier vers l'engrenage afin de ne laisser aucun jeu entre eux. Avant l'étape 6, placez le servo d'ID 6 en position minimale afin que la pince se ferme complètement et s'ouvre sur toute la course de 85 mm. Avant de refermer l'ensemble, faites coulisser les deux mâchoires à la main le long des tiges. Elles doivent se déplacer librement, sans coincer.

| | | |
|:-:|:-:|:-:|
| ![Gripper 1](../../../../assets/images/assembly/steps/gripper-01.jpg) | ![Gripper 2](../../../../assets/images/assembly/steps/gripper-02.jpg) | ![Gripper 3](../../../../assets/images/assembly/steps/gripper-03.jpg) |
| ![Gripper 4](../../../../assets/images/assembly/steps/gripper-04.jpg) | ![Gripper 5](../../../../assets/images/assembly/steps/gripper-05.jpg) | ![Gripper 6](../../../../assets/images/assembly/steps/gripper-06.jpg) |

<a id="follower-1516"></a>
## Suiveur 15–16

| Étape | Pièces | Fixations |
|:-:|---|---|
| 15 | Montage de la pince sur le poignet | 4 × 2×6 (du kit du servomoteur) |
| 16 | RB9.01.062.090 Entretoise de caméra, caméra USB, SO102.02.130 Clip de câble | Écrou 4 × M2×8, 4 × M2 |

| | |
|:-:|:-:|
| ![Suiveur 15](../../../../assets/images/assembly/steps/follower-02.jpg) | ![Suiveur 16](../../../../assets/images/assembly/steps/follower-03.jpg) |

<a id="leader-1415"></a>
## Leader 14–15

| Étape | Pièces | Fixations |
|:-:|---|---|
| 14 | SO102 Poignée, SO102 Rotation du poignet, SO102.02.130 Clip de câble, SO102 Rondelle, pièce en plastique | 4 × M3×6 (du kit du servomoteur), 1 × 2×6 (du kit du servomoteur), 1 × M3×10 |
| 15 | Gâchette SO102, servomoteur ID 6, un joint torique, disque de palonnier | 5 × M3×6 (du kit du servomoteur), 4 × 2×6 (du kit du servomoteur) |

| | |
|:-:|:-:|
| ![Leader robot arm 1](../../../../assets/images/assembly/steps/leader-01.jpg) | ![Leader robot arm 2](../../../../assets/images/assembly/steps/leader-02.jpg) |


<a id="mounting-and-first-start"></a>
## Fixation et première mise en service

1. Fixez chaque base à la table avec deux pinces en C.
2. Branchez le contrôleur du bras suiveur à l'alimentation de 12 V et celui du bras maître à l'alimentation de 5 V.
3. Connectez les deux manettes à l'ordinateur avec USB-C.
4. Étalonnez les deux bras du robot et démarrez la téléopération sur [lab.robonine.com](https://lab.robonine.com), ou avec le flux de travail LeRobot SO-101.
<!-- /translated-content -->
