<!-- translation-navigation -->
[English](../../en/docs/printing.md) · [Русский](../../ru/docs/printing.md) · [Español](../../es/docs/printing.md) · [Français](printing.md) · [Deutsch](../../de/docs/printing.md) · [Português (Brasil)](../../pt-BR/docs/printing.md) · [简体中文](../../zh-CN/docs/printing.md) · [日本語](../../ja/docs/printing.md) · [हिन्दी](../../hi/docs/printing.md) · [العربية](../../ar/docs/printing.md)

[Original anglais](../../../printing.md)

[Documentation](../README.md) · [Impression](printing.md) · [Composants](bom.md) · [Montage](assembly-guide.md) · [Caractéristiques](specifications.md) · [Modèles](../models/README.md) · [Contribuer](../CONTRIBUTING.md) · [Licences](../LICENSING.md) · [Traductions](translations.md)

> Traduction intégrale du document. Les illustrations et le livret PDF original sont communs aux langues. Traduction assistée par IA, pas encore relue par des locuteurs natifs.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="printing-the-parts"></a>
# Impression des pièces

Toutes les pièces imprimées du kit SO-ARM 102 sont dans [`../models/stl/`](../../../../models/stl/).
Les sources CAD modifiables portant les mêmes noms sont dans [`../models/step/`](../../../../models/step/).

- `follower/` — Toutes les pièces du bras suiveur.
- `leader/` — Toutes les pièces du bras leader.
- `test/` — Plaque d'essai des tiges de la pince.

Toutes les pièces tiennent sur un plateau de 180 × 180 mm. La plus grande pièce, la base, mesure 160 × 112.5 mm.

![Toutes les pièces imprimées du kit](../../../../assets/images/assembly/printed-parts.jpg)

<a id="material"></a>
## Matériau

| Emplacement | Matériau | Pourquoi |
|---|---|---|
| Segments du bras suiveur et supports de servo | PET-CF, recuit si possible | Option la plus rigide et résistante à la chaleur testée près des servos chauds |
| Pince et base du suiveur | PETG-CF | Plus résistant aux chocs |
| Bras leader | PLA+ | Matériau économique optimal |

Le prototype a été imprimé en **Fiberon PET-CF17**. Lors de nos essais de filament, le recuit a réduit la flèche du PET-CF17 après une heure à 65–70 °C de 3.4 mm à 0.3 mm. Le recuit rend aussi la pièce plus fragile : ne recuisez pas les pièces soumises aux chocs. Détails : [Choisir un filament pour bras robotisés](https://robonine.com/choosing-filament-for-robotic-arm-applications/).

<a id="3mf-slicer-projects"></a>
## Projets de slicer 3MF

Les [projets 3MF](../models/README.md#3mf-slicer-projects) contiennent l'orientation, la disposition des plateaux et les supports. Ouvrez-les comme projets dans **Bambu Studio**, choisissez imprimante et filament, tranchez et vérifiez l'aperçu des supports.

| Projet | Profil de filament enregistré | Hauteur de couche | Parois | Couches haut / bas | Remplissage | Masse | Temps |
|---|---|---|:-:|:-:|---|:-:|:-:|
| [Segments du bras suiveur](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | Fiberon PET-CF17 | 0.20 mm | 6 | 6 / 6 | 30 % cubique | 394 gr | 15,5 h |
| [Pince et base du suiveur D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % cubique | 287 gr | 14 h |
| [Pince et base du suiveur D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % cubique | 287 gr | 14 h |
| [Pince et base du suiveur D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % cubique | 287 gr | 14 h |
| [Bras leader](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | Bambu PLA Basic | 0.20 mm | 3 | 5 / 4 | 15 % gyroïde | 457 gr | 23 h |

Imprimez le bras leader en **PLA+**. Le projet leader enregistré utilise le préréglage **Bambu PLA Basic** ; sélectionnez PLA+ dans le slicer si c'est le filament chargé.

Imprimez la [plaque d'essai des tiges](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) en PETG-CF avec les mêmes réglages que les mâchoires. Insérez une tige de 6 mm dans les trous de 6.0, 6.1 et 6.2 mm du plus grand au plus petit et choisissez le trou au coulissement doux avec un jeu minimal. Imprimez ensuite le projet correspondant de pince et base **D6.0**, **D6.1** ou **D6.2**.

Les projets des bras enregistrent un profil **Bambu Lab A1, buse 0.4 mm** sur un plateau de **256 × 256 mm**. Les pièces individuelles tiennent sur 180 × 180 mm, mais les dispositions fournies doivent être réparties sur plus de plateaux. Les supports arborescents automatiques sont le défaut ; certaines pièces ont des exceptions, des supports manuels ou des bloqueurs.

| Disposition du leader | Segments du suiveur | Pince et base du suiveur |
|:-:|:-:|:-:|
| ![Disposition du leader dans le slicer](../../../../assets/images/3d%20print/leader_3dprint_layout.png) | ![Segments du suiveur](../../../../assets/images/3d%20print/follower_3dprint_layout.png) | ![Pince et base du suiveur](../../../../assets/images/3d%20print/gripper_3dprint.png) |

Pour le pignon et les crémaillères de la pince, utilisez un remplissage de 100 %.

**Plus de remplissage rigidifie le suiveur.** Avec 100 % de remplissage sur tous les segments et 35 % sur la base, la flèche de la pince sous 300 g est passée de 3.4 mm à 2.34 mm. Le coût est le filament et le temps : environ 720 g et 27 h au lieu de 500 g et 21 h, pince non comprise. Pour le leader, gardez un remplissage faible : il doit seulement être léger et rapide à imprimer.

**L'orientation compte.** Les bras supérieurs s'impriment mieux inclinés : la surface est plus propre et la section fine ne se fissure pas. Placez les pièces longues pour que les couches suivent la longueur.

<a id="part-list"></a>
## Liste des pièces

Les quantités concernent un kit complet : un suiveur et un leader.

<a id="follower-arm"></a>
### Bras suiveur

| Référence | Nom | Qté |
|---|---|:-:|
| SO102.02.010 | Base | 1 |
| SO102.02.020 | Anneau de base | 1 |
| SO102.02.030 | Rondelle de base | 1 |
| SO102.02.040 | Plaque supérieure inférieure | 1 |
| SO102.02.050 | Anneau inférieur | 1 |
| SO102.02.060 | Support inférieur de servo | 1 |
| SO102.02.070 | Bras inférieur gauche | 1 |
| SO102.02.070-01 | Bras inférieur droit | 1 |
| SO102.02.080 | Bras supérieur gauche | 1 |
| SO102.02.080-01 | Bras supérieur droit | 1 |
| SO102.02.090 | Support de poignet | 1 |
| SO102.02.101 | Support de carte | 1 |
| SO102.02.101-01 | Capot de carte | 1 |
| SO102.02.130 | Clip de câble | 1 |
| RB9.01.062.012 | Châssis principal (D6.1) | 1 |
| RB9.01.062.025 | Mâchoire (D6.0, D6.1 ou D6.2) | 2 |
| RB9.01.062.030 | Crémaillère | 2 |
| RB9.01.062.040 | Pignon de la pince | 1 |
| RB9.01.062.050 | Rondelle | 2 |
| RB9.01.062.075 | Support de caméra | 1 |
| RB9.01.062.090 | Entretoise de caméra | 1 |
| RB9.01.062.100 | Goupille | 2 |

`D6.0`, `D6.1` et `D6.2` désignent des alésages de tige de 6.0 mm, 6.1 mm ou 6.2 mm. Choisissez la taille avec la plaque d'essai. Le STL du châssis principal fourni actuellement est D6.1.

<a id="leader-arm"></a>
### Bras leader

| Référence | Nom | Qté |
|---|---|:-:|
| — | Poignée SO102 | 1 |
| — | Gâchette SO102 | 1 |
| — | Rondelle SO102 | 1 |
| — | Rotation de poignet SO102 | 1 |
| SO102.02.010 | Base | 1 |
| SO102.02.020 | Anneau de base | 1 |
| SO102.02.030 | Rondelle de base | 1 |
| SO102.02.040 | Plaque supérieure inférieure | 1 |
| SO102.02.050 | Anneau inférieur | 1 |
| SO102.02.060 | Support inférieur de servo | 1 |
| SO102.02.070 | Bras inférieur gauche | 1 |
| SO102.02.070-01 | Bras inférieur droit | 1 |
| SO102.02.080 | Bras supérieur gauche | 1 |
| SO102.02.080-01 | Bras supérieur droit | 1 |
| SO102.02.090 | Support de poignet | 1 |
| SO102.02.101 | Support de carte | 1 |
| SO102.02.101-01 | Capot de carte | 1 |
| SO102.02.130 | Clip de câble | 1 |

<a id="about-the-stl-files"></a>
## À propos des fichiers STL

Les fichiers STL ont été exportés depuis les sources STEP avec une tolérance de corde de 0.02 mm. Si vous modifiez une pièce, éditez le STEP et exportez un nouveau STL du même nom.
<!-- /translated-content -->
