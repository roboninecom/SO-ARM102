<!-- translation-navigation -->
[English](../../en/models/README.md) · [Русский](../../ru/models/README.md) · [Español](../../es/models/README.md) · [Français](../../fr/models/README.md) · [Deutsch](README.md) · [Português (Brasil)](../../pt-BR/models/README.md) · [简体中文](../../zh-CN/models/README.md) · [日本語](../../ja/models/README.md) · [हिन्दी](../../hi/models/README.md) · [العربية](../../ar/models/README.md)

[Englisches Original](../../../../models/README.md)

[Dokumentation](../README.md) · [Drucken](../docs/printing.md) · [Stückliste](../docs/bom.md) · [Montage](../docs/assembly-guide.md) · [Technische Daten](../docs/specifications.md) · [Modelle](README.md) · [Mitwirken](../CONTRIBUTING.md) · [Lizenzen](../LICENSING.md) · [Übersetzungen](../docs/translations.md)

> Vollständige Übersetzung des Dokuments. Abbildungen und die ursprüngliche PDF-Anleitung werden gemeinsam genutzt. Mit KI übersetzt; noch nicht von Muttersprachlern geprüft.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="3d-models"></a>
# 3D-Modelle

| Ordner | Inhalt |
|---|---|
| `3mf/` | Bambu-Studio-Projekte mit gespeicherten Layouts, Ausrichtung und Stützen |
| `stl/` | Druckfertige Netze, binäres STL, Millimeter |
| `step/` | CAD-Teile und Baugruppen |

Die Ordner `stl/` und `step/` verwenden dieselbe Aufteilung:

- `follower/` — Alle Teile des Follower-Arms.
- `leader/` — Alle Teile des Leader-Arms.

`stl/test/` enthält die Prüfplatte für die Greiferstangen.

<a id="3mf-slicer-projects"></a>
## 3MF-Slicer-Projekte

| Projekt | Inhalt | Gespeichertes Filamentprofil |
|---|---|---|
| [SO102.1.01_Follower_table_arm_links_PET-CF.3mf](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | Follower-Armglieder und Basishalter | Fiberon PET-CF17 |
| [Greifer und Basis D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | Follower-Greifer und Basis, 6.0 mm Bohrungen | Bambu PETG-CF |
| [Greifer und Basis D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | Follower-Greifer und Basis, 6.1 mm Bohrungen | Bambu PETG-CF |
| [Greifer und Basis D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | Follower-Greifer und Basis, 6.2 mm Bohrungen | Bambu PETG-CF |
| [SO102.3.01_Leader_table_PLA+.3mf](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | Vollständiger Leader-Arm | Bambu PLA Basic |
| [aruco_cube.3mf](../../../../models/3mf/aruco_cube.3mf) | Aruco-Würfelteile | Bambu PLA |
| [colored_figures.3mf](../../../../models/3mf/colored_figures.3mf) | Figuren in 3 Farben und 4 Typen | Bambu PLA |

Öffnen Sie diese Dateien als Projekte in **Bambu Studio**, um die Einstellungen zu behalten. Die Armprojekte verwenden das Profil **Bambu Lab A1, 0.4 mm Düse** auf einem Bett von **256 × 256 mm**. Wählen Sie Drucker, Düse und Filament vor dem Slicen. Für ein kleineres Bett verteilen Sie die Teile auf weitere Platten und behalten Ausrichtung und Stützen.

Drucken Sie den Leader aus **PLA+**. Das gespeicherte Leader-Projekt verwendet das Preset **Bambu PLA Basic**; wählen Sie PLA+ im Slicer, wenn Sie dieses Filament laden.

Für einen Leader und einen Follower drucken Sie das Leader-Projekt, das Follower-Armglieder-Projekt und ein Greifer-und-Basis-Projekt.

Gespeicherte Einstellungen, Layouts, Teilenummern, Mengen und Druckdaten stehen in [docs/printing.md](../docs/printing.md).

<a id="test-plate-for-gripper-rods"></a>
## Prüfplatte für Greiferstangen

![Prüfplatte für die Greiferstangen](../../../../assets/images/3d%20print/rod-test-plate.png)

Damit der Follower-Greifer leicht läuft, passen Sie die Klemmbohrung an den Stangendurchmesser an. Drucken Sie die [Prüfplatte](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) mit demselben Material und denselben Einstellungen wie die Klemmbacken (PETG-CF). Stecken Sie eine 6 mm Stange von groß nach klein in die Löcher 6.0–6.2 mm und wählen Sie das Loch mit leichtgängigem Sitz und minimalem Spiel. Drucken Sie danach das passende 3MF für Greifer und Basis **D6.0**, **D6.1** oder **D6.2**.
<!-- /translated-content -->
