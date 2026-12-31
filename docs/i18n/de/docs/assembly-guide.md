<!-- translation-navigation -->
[English](../../en/docs/assembly-guide.md) · [Русский](../../ru/docs/assembly-guide.md) · [Español](../../es/docs/assembly-guide.md) · [Français](../../fr/docs/assembly-guide.md) · [Deutsch](assembly-guide.md) · [Português (Brasil)](../../pt-BR/docs/assembly-guide.md) · [简体中文](../../zh-CN/docs/assembly-guide.md) · [日本語](../../ja/docs/assembly-guide.md) · [हिन्दी](../../hi/docs/assembly-guide.md) · [العربية](../../ar/docs/assembly-guide.md)

[Englisches Original](../../../assembly-guide.md)

[Dokumentation](../README.md) · [Drucken](printing.md) · [Stückliste](bom.md) · [Montage](assembly-guide.md) · [Technische Daten](specifications.md) · [Modelle](../models/README.md) · [Mitwirken](../CONTRIBUTING.md) · [Lizenzen](../LICENSING.md) · [Übersetzungen](translations.md)

> Vollständige Übersetzung des Dokuments. Abbildungen und die ursprüngliche PDF-Anleitung werden gemeinsam genutzt. Mit KI übersetzt; noch nicht von Muttersprachlern geprüft.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="assembly-guide"></a>
# Montageanleitung

Diese Anleitung folgt der gedruckten Broschüre [SO-ARM102_assembly_A5_v0.12.pdf](../../../SO-ARM102_assembly_A5_v0.12.pdf) Seite für Seite und druckt die Broschüre auf A5 Querformat aus, wenn Sie Papier bevorzugen.
Der Folgearm hat ein eigenes Heft, [SO-ARM102_Follower_assembly_A5_v0.2.pdf](../../../SO-ARM102_Follower_assembly_A5_v0.2.pdf).
Montagehinweise und bekannte Qualitätsprobleme: [SO-ARM102_Known_issues_v0.1.pdf](../../../SO-ARM102_Known_issues_v0.1.pdf).

Vor dem Beginn:

- Drucken Sie alle Teile aus [printing.md](printing.md) und sammeln Sie die Hardware aus [bom.md](bom.md).
- Sie benötigen Sechskantschlüssel 1.5 mm (M2) und 2 mm (M3) sowie einen Phillips-PH1-Schraubendreher für die Hornschrauben.
- Lesen Sie zwei Schritte voraus, bevor Sie etwas festziehen. Zwei Stellen in der aktuellen Reihenfolge sind umständlich, siehe [Bekannte Probleme](../README.md#-known-issues).

> ⚠️ **Der Leader-Arm wird mit 5 V betrieben, der Follower-Arm mit 12 V.** Halten Sie die Netzteile getrennt.

Verwenden Sie eine lösbare, mit dem gedruckten Kunststoff verträgliche Schraubensicherung, z. B. [Vibra-Tite VC-3](https://www.vibra-tite.com/faq/if-vc-3-has-mek-how-can-it-be-plastic-compatible/). VC-3 auf Metallschraubengewinde auftragen und vor der Montage vollständig trocknen lassen (mindestens 30 Minuten laut [Datenblatt](https://www.vibra-tite.com/wp-content/uploads/213_tds.pdf)); nicht nass auf Kunststoff auftragen. Verträglichkeit zuerst an einem Probedruck mit Ihrem Filament prüfen.

![Werkzeug- und Spannungswarnung](../../../../assets/images/assembly/tools-and-voltage.jpg)

<a id="order-of-work"></a>
## Arbeitsreihenfolge

<a id="reading-the-illustrations"></a>
### Lesen der Illustrationen

Gelb markiert ein neues Teil, hellgrau ein bereits montiertes Teil. Die Miniatur und die Menge zeigen, was hinzugefügt wird. Der nummerierte Kreis ist der Montageschritt, die Punkte zeigen den Fortschritt. Teilenummern, Befestigungsgrößen und Servo-IDs sind in allen Sprachen gleich.

<a id="assembly-sequence"></a>
### Montagereihenfolge

1. Montieren Sie die Hörner auf den Servos. Setzen Sie am Leader einen O-Ring zwischen Servo und Horn.
2. Bauen Sie den Folgearm (Schritte 1–14). Schritt 14 montiert den Kamerahalter. Die Schritte 12–13 montieren den Bus Servo Adapter.
3. Bauen Sie den Parallelgreifer (Greiferschritte 1–6).
4. Schließen Sie den Folgearm ab: montieren Sie den Greifer, dann die Kamera (Folgearm-Schritte 15–16).
5. Bauen Sie den Leader-Arm (Schritte 1–13), dann Griff und Abzug (Leader-Schritte 14–15).

<a id="servo-ids"></a>
## Servo-IDs

Stellen Sie die ID jedes Servomotors ein, bevor er in den Roboterarm gelangt. Tools zum Setzen von IDs und Kalibrieren finden Sie unter [lab.robonine.com](https://lab.robonine.com).

![Servo IDs](../../../../assets/images/assembly/servo-ids.jpg)

| ID | Gelenk | Follower-Servo | Leader-Servo |
|:-:|---|---|---|
| 1 | Basisdrehung | STS3235 | STS3215 |
| 2 | Schulterhub | STS3250 | STS3215 |
| 3 | Ellbogenbeugung | STS3250 | STS3215 |
| 4 | Handgelenkbeugung | STS3235 | STS3215 |
| 5 | Handgelenkrotation | STS3215-C049 | STS3215-C066 |
| 6 | Greifer / Abzug | STS3215-C049 | STS3215-C066 |

<a id="0-servo-horns"></a>
## 0. Servohörner

Die Leader-Servos sind STS3215-C066. Beim Folgearm sind ID 1 und ID 4 STS3235, ID 2 und ID 3 STS3250, und ID 5 und ID 6 STS3215-C049.

Befestigen Sie je eine Servohornscheibe mit einer M3 × 6 Schraube aus dem Servopaket an den Servos ID 1, ID 2, ID 3 und ID 4. Die Hornschrauben liegen den Servos bei. In einem Schritt mit „servo kit“ gekennzeichnete Schrauben stammen aus dem Servopaket, nicht aus dem separaten Schraubenbeutel.

Setzen Sie am Leader jetzt einen O-Ring zwischen Servo und Hornscheibe bei ID 1, ID 2, ID 3 und ID 4. ID 5 und ID 6 erhalten ihre Hornscheiben in späteren Schritten; am Leader erhalten diese beiden Servos dann auch einen O-Ring. Eine falsche Reihenfolge kann den Ring zwischen Servogehäuse und Horn einklemmen.

<a id="111-arm-body-follower-and-leader"></a>
<a id="113-arm-body-follower-and-leader"></a>
## 1–13. Armkörper, Roboterarm und Leiterroboterarm

Bauen Sie zuerst den Folgearm und wiederholen Sie diese Schritte dann für den Leader. Die Namen der Druckteile entsprechen [printing.md](printing.md). Beim Leader verwenden die Schritte 3, 6, 7 und 8 Schrauben 2×6 aus dem Servopaket statt M2×6, und Schritt 9 verwendet STS3215-C066 und einen O-Ring. Verwenden Sie die schwarzen kurzen und langen Servokabel aus dem separaten Paket, nicht die bunten Kabel aus den Servopaketen.

| Schritt | Teile | Befestigungsmittel |
|:-:|---|---|
| 1 | SO102.02.060 Servomotorhalter unten, SO102.02.040 Bodenplatte oben | 3 × M3×16, 3 × M3 Mutter |
| 2 | — | 3 × M3×16, 3 × M3 Mutter |
| 3 | Servo ID 1 | Folgearm: 4 × M2×6. Leader: 4 × 2×6 aus dem Servopaket |
| 4 | SO102.02.020 Grundring, Lager 6812, SO102.02.050 Unterer Ring, SO102.02.010 Basis | 6 × M3×16, 6 × M3 Mutter |
| 5 | SO102.02.030 Unterlegscheibe | 4 × M3×10, 6 × M3×16, 6 × M3-Mutter |
| 6 | Servos ID 2 und ID 3, SO102.02.070 Unterarm links, SO102.02.070-01 Unterarm rechts, 2 kurze Servokabel, 1 langes Servokabel | Folgearm: 16 × M2×6. Leader: 16 × 2×6 aus dem Servopaket |
| 7 | Servo ID 4, SO102.02.080-01 Roboterarm oben rechts, 1 kurzes Servokabel | Folgearm: 4 × M2×6. Leader: 4 × 2×6 aus dem Servopaket |
| 8 | SO102.02.080 Oberarm links, Servoscheibe | Folgearm: 4 × M2×6, 8 × M3×10. Leader: 4 × 2×6 aus dem Servopaket, 8 × M3×10 |
| 9 | Servo ID 5, SO102.02.090 Handgelenkhalter, Servohornscheibe. Der Leader erhält außerdem einen O-Ring | 1 × M3×6 (aus dem Servopaket), 4 × 2×6 (aus dem Servopaket) |
| 10 | 1 kurzes Servokabel, Servoscheibe | 8 × M3×10 |
| 11 | Servoscheibe | 8 × M3×10 |
| 12 | SO102.02.101 Platinenhalter, Bus Servo Adapter | 4 × M2-Mutter, 4 × M2×8 |
| 13 | SO102.02.101-01 Platinenabdeckung, 1 × langes Servokabel | — |

| | | |
|:-:|:-:|:-:|
| ![Schritt 1](../../../../assets/images/assembly/steps/shared-01.jpg) | ![Schritt 2](../../../../assets/images/assembly/steps/shared-02.jpg) | ![Schritt 3](../../../../assets/images/assembly/steps/shared-03.jpg) |
| ![Schritt 4](../../../../assets/images/assembly/steps/shared-04.jpg) | ![Schritt 5](../../../../assets/images/assembly/steps/shared-05.jpg) | ![Schritt 6](../../../../assets/images/assembly/steps/shared-06.jpg) |
| ![Schritt 7](../../../../assets/images/assembly/steps/shared-07.jpg) | ![Schritt 8](../../../../assets/images/assembly/steps/shared-08.jpg) | ![Schritt 9](../../../../assets/images/assembly/steps/shared-09.jpg) |
| ![Schritt 10](../../../../assets/images/assembly/steps/shared-10.jpg) | ![Schritt 11](../../../../assets/images/assembly/steps/shared-11.jpg) | ![Schritt 12](../../../../assets/images/assembly/steps/shared-12.jpg) |
| ![Schritt 13](../../../../assets/images/assembly/steps/shared-13.jpg) | | |

Verwenden Sie die schwarzen kurzen und langen Servokabel aus dem separaten Paket. Prüfen Sie, ob jedes Servomotorkabel die nächste Verbindung mit etwas Spiel erreicht, bevor Sie die Verbindung schließen.

<a id="14-camera-holder-follower-only"></a>
## 14. Kamerahalter, nur Folgearm

| Schritt | Teile | Befestigungsmittel |
|:-:|---|---|
| 14 | RB9.01.062.075 Kamerahalter | 5 × M3×10 |

| |
|:-:|
| ![Schritt 14 des Folgarms](../../../../assets/images/assembly/steps/follower-01.jpg) |

<a id="gripper-16-follower-only"></a>
## Greifer 1–6, nur Roboterarm

| Schritt | Teile | Befestigungsmittel |
|:-:|---|---|
| 1 | RB9.01.062.040 Getriebe für Greifer an der Servohornscheibe, Servomotor ID 6 | 4 × M3×4 Stellschraube, 1 × M3×6 (aus dem Servopaket) |
| 2 | 2 × RB9.01.062.025 (D6.1) Klammer, 2 × RB9.01.062.030 Zahnstange, 2 × RB9.01.062.100 Nagel | — |
| 3 | 2 × Stab Ø6 × 125 mm | — |
| 4 | RB9.01.062.012 Hauptrahmen (D6.1), 2 × Lager MF106, 2 × RB9.01.062.050 Unterlegscheibe | 2 × M3×10 |
| 5 | Schnappen Sie die Stangen in den Hauptrahmen | — |
| 6 | Die Klemmen auf ihre äußeren Anschläge schieben, den Servomotor einsetzen | 3 × 2×6 (aus dem Servopaket) |

×2 in Schritt 2 bedeutet eine Backenbaugruppe pro Seite. Die Mengen in der Tabelle sind Gesamtmengen.

Ziehen Sie die Gewindestifte von der Seite des Servohorns in Richtung Zahnrad fest, damit dazwischen kein Spalt entsteht. Stellen Sie vor Schritt 6 den Servo mit ID 6 auf seine Minimalposition, damit der Greifer vollständig schließt und sich auf die vollen 85 mm öffnet. Schieben Sie beide Klemmbacken vor dem Schließen des Gehäuses von Hand entlang der Stangen. Sie müssen sich frei und ohne Verklemmen bewegen.

| | | |
|:-:|:-:|:-:|
| ![Gripper 1](../../../../assets/images/assembly/steps/gripper-01.jpg) | ![Gripper 2](../../../../assets/images/assembly/steps/gripper-02.jpg) | ![Gripper 3](../../../../assets/images/assembly/steps/gripper-03.jpg) |
| ![Gripper 4](../../../../assets/images/assembly/steps/gripper-04.jpg) | ![Gripper 5](../../../../assets/images/assembly/steps/gripper-05.jpg) | ![Gripper 6](../../../../assets/images/assembly/steps/gripper-06.jpg) |

<a id="follower-1516"></a>
## Folgearm 15–16

| Schritt | Teile | Befestigungsmittel |
|:-:|---|---|
| 15 | Greiferbaugruppe auf das Handgelenk setzen | 4 × 2×6 (aus dem Servopaket) |
| 16 | RB9.01.062.090 Kameraabstandhalter, USB-Kamera, SO102.02.130 Kabelclip | 4 × M2×8, 4 × M2 Mutter |

| | |
|:-:|:-:|
| ![Folgearm 15](../../../../assets/images/assembly/steps/follower-02.jpg) | ![Folgearm 16](../../../../assets/images/assembly/steps/follower-03.jpg) |

<a id="leader-1415"></a>
## Leader 14–15

| Schritt | Teile | Befestigungsmittel |
|:-:|---|---|
| 14 | SO102 Handgriff, SO102 Handgelenkdrehung, SO102.02.130 Kabelclip, SO102 Unterlegscheibe, Kunststoffteil | 4 × M3×6 (aus dem Servopaket), 1 × 2×6 (aus dem Servopaket), 1 × M3×10 |
| 15 | SO102 Abzug, Servo ID 6, ein O-Ring, Servohornscheibe | 5 × M3×6 (aus dem Servopaket), 4 × 2×6 (aus dem Servopaket) |

| | |
|:-:|:-:|
| ![Anführer Roboterarm 1](../../../../assets/images/assembly/steps/leader-01.jpg) | ![Anführer Roboterarm 2](../../../../assets/images/assembly/steps/leader-02.jpg) |


<a id="mounting-and-first-start"></a>
## Befestigung und erste Inbetriebnahme

1. Klemmen Sie jede Basis mit zwei C-Klemmen an den Tisch.
2. Schließen Sie die Steuerung des Follower-Arms an das 12 V-Netzteil und die Steuerung des Leader-Arms an das 5 V-Netzteil an.
3. Verbinden Sie beide Controller mit USB-C mit dem Computer.
4. Kalibrieren Sie beide Roboterarme und starten Sie die Teleoperation unter [lab.robonine.com](https://lab.robonine.com) oder mit dem LeRobot SO-101-Workflow.
<!-- /translated-content -->
