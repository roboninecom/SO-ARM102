<!-- translation-navigation -->
[English](../../en/docs/printing.md) · [Русский](../../ru/docs/printing.md) · [Español](../../es/docs/printing.md) · [Français](../../fr/docs/printing.md) · [Deutsch](printing.md) · [Português (Brasil)](../../pt-BR/docs/printing.md) · [简体中文](../../zh-CN/docs/printing.md) · [日本語](../../ja/docs/printing.md) · [हिन्दी](../../hi/docs/printing.md) · [العربية](../../ar/docs/printing.md)

[Englisches Original](../../../printing.md)

[Dokumentation](../README.md) · [Drucken](printing.md) · [Stückliste](bom.md) · [Montage](assembly-guide.md) · [Technische Daten](specifications.md) · [Modelle](../models/README.md) · [Mitwirken](../CONTRIBUTING.md) · [Lizenzen](../LICENSING.md) · [Übersetzungen](translations.md)

> Vollständige Übersetzung des Dokuments. Abbildungen und die ursprüngliche PDF-Anleitung werden gemeinsam genutzt. Mit KI übersetzt; noch nicht von Muttersprachlern geprüft.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="printing-the-parts"></a>
# Teile drucken

Alle gedruckten Teile des SO-ARM 102-Bausatzes liegen in [`../models/stl/`](../../../../models/stl/).
Die bearbeitbaren CAD-Quellen mit denselben Namen liegen in [`../models/step/`](../../../../models/step/).

- `follower/` — Alle Teile des Follower-Arms.
- `leader/` — Alle Teile des Leader-Arms.
- `test/` — Prüfplatte für die Greiferstangen.

Alle Teile passen auf ein 180 × 180 mm Bett. Das größte Teil, die Basis, misst 160 × 112.5 mm.

![Alle gedruckten Teile des Bausatzes](../../../../assets/images/assembly/printed-parts.jpg)

<a id="material"></a>
## Material

| Einsatzort | Material | Grund |
|---|---|---|
| Glieder des Follower-Arms und Servohalter | PET-CF, wenn möglich geglüht | Steifste und hitzebeständigste getestete Option nahe warmer Servos |
| Greifer und Basis des Followers | PETG-CF | Widerstandsfähiger gegen Stöße |
| Leader | PLA+ | Optimales günstiges Material |

Der Prototyp wurde aus **Fiberon PET-CF17** gedruckt. In unseren Filamenttests senkte Glühen die PET-CF17-Durchbiegung nach einer Stunde bei 65–70 °C von 3.4 mm auf 0.3 mm. Glühen macht das Teil auch spröder; glühen Sie daher keine Teile, die Stöße aufnehmen. Details: [Filament für Roboterarme wählen](https://robonine.com/choosing-filament-for-robotic-arm-applications/).

<a id="3mf-slicer-projects"></a>
## 3MF-Slicer-Projekte

Die [3MF-Projekte](../models/README.md#3mf-slicer-projects) enthalten gespeicherte Ausrichtung, Plattenlayouts und Stützen. Öffnen Sie sie als Projekte in **Bambu Studio**, wählen Sie Drucker und Filament, slicen Sie und prüfen Sie die Stützenvorschau.

| Projekt | Gespeichertes Filamentprofil | Schichthöhe | Wände | Obere / untere Schichten | Füllung | Gewicht | Dauer |
|---|---|---|:-:|:-:|---|:-:|:-:|
| [Follower-Armglieder](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | Fiberon PET-CF17 | 0.20 mm | 6 | 6 / 6 | 30 % Kubik | 394 gr | 15,5 h |
| [Greifer und Basis des Followers D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % Kubik | 287 gr | 14 h |
| [Greifer und Basis des Followers D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % Kubik | 287 gr | 14 h |
| [Greifer und Basis des Followers D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % Kubik | 287 gr | 14 h |
| [Leader](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | Bambu PLA Basic | 0.20 mm | 3 | 5 / 4 | 15 % Gyroid | 457 gr | 23 h |

Drucken Sie den Leader aus **PLA+**. Das gespeicherte Leader-Projekt verwendet das Preset **Bambu PLA Basic**; wählen Sie PLA+ im Slicer, wenn Sie dieses Filament laden.

Drucken Sie die [Prüfplatte für die Stangen](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) aus PETG-CF mit denselben Einstellungen wie die Klemmbacken. Stecken Sie eine 6 mm Stange von groß nach klein in die Löcher 6.0, 6.1 und 6.2 mm und wählen Sie das Loch mit leichtgängigem Sitz und minimalem Spiel. Drucken Sie danach das passende Greifer-und-Basis-Projekt **D6.0**, **D6.1** oder **D6.2**.

Die Armprojekte speichern ein Profil **Bambu Lab A1, 0.4 mm Düse** auf einem Bett von **256 × 256 mm**. Einzelteile passen auf 180 × 180 mm, die Layouts müssen dafür aber auf mehr Platten verteilt werden. Automatische Baumstützen sind Standard; einige Teile haben Überschreibungen, manuelle Stützen oder Sperren.

| Leader-Layout | Follower-Armglieder | Greifer und Basis des Followers |
|:-:|:-:|:-:|
| ![Leader-Layout im Slicer](../../../../assets/images/3d%20print/leader_3dprint_layout.png) | ![Follower-Armglieder](../../../../assets/images/3d%20print/follower_3dprint_layout.png) | ![Greifer und Basis des Followers](../../../../assets/images/3d%20print/gripper_3dprint.png) |

Für Greiferzahnrad und Zahnstangen 100 % Füllung verwenden.

**Mehr Füllung macht den Follower steifer.** Mit 100 % Füllung in allen Gliedern und 35 % in der Basis sank die Greiferdurchbiegung unter 300 g von 3.4 mm auf 2.34 mm. Der Preis sind Filament und Zeit: etwa 720 g und 27 h statt 500 g und 21 h, ohne Greifer. Beim Leader die Füllung niedrig halten: er muss nur leicht und schnell druckbar sein.

**Die Ausrichtung zählt.** Obere Arme drucken am besten geneigt: die Oberfläche wird sauber und der dünne Querschnitt reißt nicht. Legen Sie lange Teile so, dass die Schichten entlang der Länge verlaufen.

<a id="part-list"></a>
## Teileliste

Die Mengen gelten für einen kompletten Bausatz: ein Follower und ein Leader.

<a id="follower-arm"></a>
### Follower-Arm

| Teilenummer | Name | Anz. |
|---|---|:-:|
| SO102.02.010 | Basis | 1 |
| SO102.02.020 | Basisring | 1 |
| SO102.02.030 | Basisscheibe | 1 |
| SO102.02.040 | Untere Deckplatte | 1 |
| SO102.02.050 | Unterer Ring | 1 |
| SO102.02.060 | Unterer Servohalter | 1 |
| SO102.02.070 | Unterarm links | 1 |
| SO102.02.070-01 | Unterarm rechts | 1 |
| SO102.02.080 | Oberarm links | 1 |
| SO102.02.080-01 | Oberarm rechts | 1 |
| SO102.02.090 | Handgelenkhalter | 1 |
| SO102.02.101 | Platinenhalter | 1 |
| SO102.02.101-01 | Platinenabdeckung | 1 |
| SO102.02.130 | Kabelclip | 1 |
| RB9.01.062.012 | Hauptrahmen (D6.1) | 1 |
| RB9.01.062.025 | Klemmbacke (D6.0, D6.1 oder D6.2) | 2 |
| RB9.01.062.030 | Zahnstange | 2 |
| RB9.01.062.040 | Greiferzahnrad | 1 |
| RB9.01.062.050 | Scheibe | 2 |
| RB9.01.062.075 | Kamerahalter | 1 |
| RB9.01.062.090 | Kameraabstandhalter | 1 |
| RB9.01.062.100 | Stift | 2 |

`D6.0`, `D6.1` und `D6.2` bedeuten Stangenbohrungen von 6.0 mm, 6.1 mm oder 6.2 mm. Wählen Sie die Größe mit der Prüfplatte. Das derzeit gelieferte Hauptrahmen-STL ist D6.1.

<a id="leader-arm"></a>
### Leader-Arm

| Teilenummer | Name | Anz. |
|---|---|:-:|
| — | SO102 Griff | 1 |
| — | SO102 Abzug | 1 |
| — | SO102 Scheibe | 1 |
| — | SO102 Handgelenkrolle | 1 |
| SO102.02.010 | Basis | 1 |
| SO102.02.020 | Basisring | 1 |
| SO102.02.030 | Basisscheibe | 1 |
| SO102.02.040 | Untere Deckplatte | 1 |
| SO102.02.050 | Unterer Ring | 1 |
| SO102.02.060 | Unterer Servohalter | 1 |
| SO102.02.070 | Unterarm links | 1 |
| SO102.02.070-01 | Unterarm rechts | 1 |
| SO102.02.080 | Oberarm links | 1 |
| SO102.02.080-01 | Oberarm rechts | 1 |
| SO102.02.090 | Handgelenkhalter | 1 |
| SO102.02.101 | Platinenhalter | 1 |
| SO102.02.101-01 | Platinenabdeckung | 1 |
| SO102.02.130 | Kabelclip | 1 |

<a id="about-the-stl-files"></a>
## Zu den STL-Dateien

Die STL-Dateien wurden aus den STEP-Quellen mit einer Sehentoleranz von 0.02 mm exportiert. Wenn Sie ein Teil ändern, bearbeiten Sie das STEP und exportieren Sie ein neues STL mit demselben Namen.
<!-- /translated-content -->
