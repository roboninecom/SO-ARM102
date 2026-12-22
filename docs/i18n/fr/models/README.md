<!-- translation-navigation -->
[English](../../en/models/README.md) · [Русский](../../ru/models/README.md) · [Español](../../es/models/README.md) · [Français](README.md) · [Deutsch](../../de/models/README.md) · [Português (Brasil)](../../pt-BR/models/README.md) · [简体中文](../../zh-CN/models/README.md) · [日本語](../../ja/models/README.md) · [हिन्दी](../../hi/models/README.md) · [العربية](../../ar/models/README.md)

[Original anglais](../../../../models/README.md)

[Documentation](../README.md) · [Impression](../docs/printing.md) · [Composants](../docs/bom.md) · [Montage](../docs/assembly-guide.md) · [Caractéristiques](../docs/specifications.md) · [Modèles](README.md) · [Contribuer](../CONTRIBUTING.md) · [Licences](../LICENSING.md) · [Traductions](../docs/translations.md)

> Traduction intégrale du document. Les illustrations et le livret PDF original sont communs aux langues. Traduction assistée par IA, pas encore relue par des locuteurs natifs.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="3d-models"></a>
# Modèles 3D

| Dossier | Contenu |
|---|---|
| `3mf/` | Projets Bambu Studio avec dispositions, orientation et supports enregistrés |
| `stl/` | Maillages prêts à imprimer, STL binaire, millimètres |
| `step/` | Pièces et assemblages CAD |

Les dossiers `stl/` et `step/` utilisent le même découpage :

- `follower/` — Toutes les pièces du bras suiveur.
- `leader/` — Toutes les pièces du bras leader.

`stl/test/` contient la plaque d'essai des tiges de la pince.

<a id="3mf-slicer-projects"></a>
## Projets de slicer 3MF

| Projet | Contenu | Profil de filament enregistré |
|---|---|---|
| [SO102.1.01_Follower_table_arm_links_PET-CF.3mf](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | Segments du suiveur et support de base | Fiberon PET-CF17 |
| [Pince et base D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | Pince et base du suiveur, alésages 6.0 mm | Bambu PETG-CF |
| [Pince et base D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | Pince et base du suiveur, alésages 6.1 mm | Bambu PETG-CF |
| [Pince et base D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | Pince et base du suiveur, alésages 6.2 mm | Bambu PETG-CF |
| [SO102.3.01_Leader_table_PLA+.3mf](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | Bras leader complet | Bambu PLA Basic |
| [aruco_cube.3mf](../../../../models/3mf/aruco_cube.3mf) | Pièces du cube Aruco | Bambu PLA |
| [colored_figures.3mf](../../../../models/3mf/colored_figures.3mf) | Figurines de 3 couleurs et 4 types | Bambu PLA |

Ouvrez ces fichiers comme projets dans **Bambu Studio** pour conserver les réglages. Les projets des bras utilisent le profil **Bambu Lab A1, buse 0.4 mm** sur un plateau de **256 × 256 mm**. Choisissez imprimante, buse et filament avant de trancher. Pour un plateau plus petit, répartissez les pièces en conservant orientation et supports.

Imprimez le bras leader en **PLA+**. Le projet leader enregistré utilise le préréglage **Bambu PLA Basic** ; sélectionnez PLA+ dans le slicer si c'est le filament chargé.

Pour un leader et un suiveur, imprimez le projet leader, le projet des segments du suiveur et un projet de pince et base.

Réglages enregistrés, aperçus, références, quantités et impression : [docs/printing.md](../docs/printing.md).

<a id="test-plate-for-gripper-rods"></a>
## Plaque d'essai des tiges de pince

![Plaque d'essai des tiges de la pince](../../../../assets/images/3d%20print/rod-test-plate.png)

Pour que la pince du suiveur se déplace sans à-coups, adaptez le trou des mâchoires au diamètre de la tige. Imprimez la [plaque d'essai](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) avec le même matériau et les mêmes réglages que les mâchoires (PETG-CF). Insérez une tige de 6 mm dans les trous de 6.0–6.2 mm du plus grand au plus petit et choisissez le trou au coulissement doux avec un jeu minimal. Imprimez ensuite le 3MF correspondant de pince et base **D6.0**, **D6.1** ou **D6.2**.
<!-- /translated-content -->
