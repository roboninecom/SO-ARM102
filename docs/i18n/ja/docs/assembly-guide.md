<!-- translation-navigation -->
[English](../../en/docs/assembly-guide.md) · [Русский](../../ru/docs/assembly-guide.md) · [Español](../../es/docs/assembly-guide.md) · [Français](../../fr/docs/assembly-guide.md) · [Deutsch](../../de/docs/assembly-guide.md) · [Português (Brasil)](../../pt-BR/docs/assembly-guide.md) · [简体中文](../../zh-CN/docs/assembly-guide.md) · [日本語](assembly-guide.md) · [हिन्दी](../../hi/docs/assembly-guide.md) · [العربية](../../ar/docs/assembly-guide.md)

[英語原文](../../../assembly-guide.md)

[ドキュメント](../README.md) · [印刷](printing.md) · [部品表](bom.md) · [組立](assembly-guide.md) · [仕様](specifications.md) · [モデル](../models/README.md) · [貢献方法](../CONTRIBUTING.md) · [ライセンス](../LICENSING.md) · [翻訳](translations.md)

> この文書の全文翻訳です。図と元のPDF冊子は各言語で共用します。AIを使用した翻訳であり、母語話者による確認は未実施です。
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="assembly-guide"></a>
# 組立ガイド

このガイドは、印刷されたブックレット [SO-ARM102_assembly_A5_v0.12.pdf](../../../SO-ARM102_assembly_A5_v0.12.pdf) をページごとに追従します。紙が好きな場合は、ブックレットを A5横長で印刷してください。
フォロワーアームには専用の冊子 [SO-ARM102_Follower_assembly_A5_v0.1.pdf](../../../SO-ARM102_Follower_assembly_A5_v0.1.pdf) があります。
組立の補足と既知の品質問題: [SO-ARM102_Known_issues_v0.1.pdf](../../../SO-ARM102_Known_issues_v0.1.pdf)。

作業を始める前に：

- [printing.md](printing.md)からすべての部品を印刷し、[bom.md](bom.md)からハードウェアを集める。
- 1.5 mm（M2）と 2 mm（M3）の六角レンチ、およびサーボホーンねじ用のプラス PH1 ドライバーが必要です。
- 何かを締め付ける前に2段階先読みしてください。現在の順序で2つの場所が不都合です。[既知の問題](../README.md#-known-issues)を参照してください。

> ⚠️ **リーダーアームは 5 V、フォロワーアームは 12 V で動作します。** それぞれの電源を分けて管理してください。

印刷した樹脂に適合する取り外し可能なねじロック剤（例：[Vibra-Tite VC-3](https://www.vibra-tite.com/faq/if-vc-3-has-mek-how-can-it-be-plastic-compatible/)）を使用してください。VC-3 は金属ねじのねじ部に塗布し、組立前に完全に乾燥させます（[技術資料](https://www.vibra-tite.com/wp-content/uploads/213_tds.pdf)では最低 30 分）。未乾燥の状態で樹脂に塗布しないでください。まず同じフィラメントの試作品で適合性を確認してください。

![ツールと電圧警告](../../../../assets/images/assembly/tools-and-voltage.jpg)

<a id="order-of-work"></a>
## 作業順序

<a id="reading-the-illustrations"></a>
### 絵を読む

黄色は新しい部品、薄いグレーはすでに組み立てた部品です。サムネイルと数量は追加する部品を示します。番号の円は組み立て手順、点は進捗です。部品番号、締結部品のサイズ、サーボ ID はどの言語でも同じです。

<a id="assembly-sequence"></a>
### 組み立てシーケンス

1. サーボにホーンを取り付けます。リーダーでは、サーボとホーンの間に O リングを1個入れます。
2. フォロワーアームを組み立てます（手順 1–14）。手順 14 でカメラホルダーを取り付けます。手順 12–13 で Bus Servo Adapter を取り付けます。
3. 平行グリッパーを組み立てます（グリッパー手順 1–6）。
4. フォロワーを仕上げます。グリッパーを付け、次にカメラを付けます（フォロワー手順 15–16）。
5. リーダーアームを組み立て（手順 1–13）、ハンドルとトリガーを付けます（リーダー手順 14–15）。

<a id="servo-ids"></a>
## サーボID

ロボットアームに入る前に各サーボモーターの ID を設定します。ID の設定とキャリブレーションツールは [lab.robonine.com](https://lab.robonine.com)で利用できます。

![サーボ ID の割り当て](../../../../assets/images/assembly/servo-ids.jpg)

| ID | 関節 | フォロワーのサーボ | リーダーのサーボ |
|:-:|---|---|---|
| 1 | ベース回転 | STS3235 | STS3215 |
| 2 | 肩の上下動 | STS3250 | STS3215 |
| 3 | 肘の屈曲 | STS3250 | STS3215 |
| 4 | 手首の屈曲 | STS3235 | STS3215 |
| 5 | 手首の回転 | STS3215-C049 | STS3215-C066 |
| 6 | グリッパー / トリガー | STS3215-C049 | STS3215-C066 |

<a id="0-servo-horns"></a>
## 0. サーボホーン

リーダーのサーボは STS3215-C066 です。フォロワーでは ID 1 と ID 4 が STS3235、ID 2 と ID 3 が STS3250、ID 5 と ID 6 が STS3215-C049 です。

サーボ ID 1、ID 2、ID 3、ID 4 に、サーボ付属の M3 × 6 ねじでホーンディスクを一つずつ取り付けます。ホーン用ねじはサーボに付属しています。手順で「servo kit」と表示されたねじは、別袋の締結部品ではなくサーボの包装から取り出してください。

リーダーでは、ID 1、ID 2、ID 3、ID 4 のサーボとホーンディスクの間に、今 O リングを1個入れます。ID 5 と ID 6 のホーンディスクは後の手順で取り付けます。リーダーではそのとき、この2つのサーボにも O リングを入れます。順序を誤ると、リングがサーボ筐体とホーンの間に挟まります。

<a id="111-arm-body-follower-and-leader"></a>
<a id="113-arm-body-follower-and-leader"></a>
## 1–13アームボディ，フォロワーロボットアーム，リーダロボットアームについて述べた。

先にフォロワーを組み立て、そのあとリーダーで同じ手順を繰り返します。印刷部品の名前は [printing.md](printing.md) と一致します。リーダーの手順 3、6、7、8 では M2×6 の代わりにサーボ付属の 2×6 ねじを使い、手順 9 では STS3215-C066 と O リングを1個使います。サーボ付属の色付きケーブルではなく、別包装の黒い短いケーブルと長いケーブルを使ってください。

| 手順 | 部品 | 締結部品 |
|:-:|---|---|
| 1 | SO102.02.060 下サーボモーターホルダー,SO102.02.040 下トッププレート | 3 × M3×16, 3 × M3 ナット |
| 2 | — | 3 × M3×16, 3 × M3 ナット |
| 3 | サーバ ID 1 | フォロワー: 4 × M2×6。リーダー: 4 × 2×6 (サーボ付属) |
| 4 | SO102.02.020 ベースリング、ベアリング 6812、SO102.02.050 ボトムリング、SO102.02.010 ベース | 6 × M3×16, 6 × M3 ナット |
| 5 | SO102.02.030 ベースワッシャー | 4 × M3×10, 6 × M3×16, 6 × M3 ナット |
| 6 | サーボID 2 と ID 3、SO102.02.070 下腕 左、SO102.02.070-01 下腕 右、短いサーボケーブル2本、長いサーボケーブル1本 | フォロワー: 16 × M2×6。リーダー: 16 × 2×6 (サーボ付属) |
| 7 | サーボID 4、SO102.02.080-01上部ロボットアーム右、短いサーボケーブル1本 | フォロワー: 4 × M2×6。リーダー: 4 × 2×6 (サーボ付属) |
| 8 | SO102.02.080 左上腕、サーボディスク | フォロワー: 4 × M2×6, 8 × M3×10。リーダー: 4 × 2×6 (サーボ付属), 8 × M3×10 |
| 9 | サーボ ID 5、SO102.02.090 手首ホルダー、サーボホーンディスク。リーダーでは O リングも1個入れる | 1 × M3×6 (サーボ付属), 4 × 2×6 (サーボ付属) |
| 10 | 短いサーボケーブル1本、サーボディスク | 8 × M3×10 |
| 11 | サーボディスク | 8 × M3×10 |
| 12 | SO102.02.101 基板ホルダー, Bus Servo Adapter | 4 × M2 ナット, 4 × M2×8 |
| 13 | SO102.02.101-01 基板カバー, 1 × 長いサーボケーブル | — |

| | | |
|:-:|:-:|:-:|
| ![手順 1](../../../../assets/images/assembly/steps/shared-01.jpg) | ![手順 2](../../../../assets/images/assembly/steps/shared-02.jpg) | ![手順 3](../../../../assets/images/assembly/steps/shared-03.jpg) |
| ![手順 4](../../../../assets/images/assembly/steps/shared-04.jpg) | ![手順 5](../../../../assets/images/assembly/steps/shared-05.jpg) | ![手順 6](../../../../assets/images/assembly/steps/shared-06.jpg) |
| ![手順 7](../../../../assets/images/assembly/steps/shared-07.jpg) | ![手順 8](../../../../assets/images/assembly/steps/shared-08.jpg) | ![手順 9](../../../../assets/images/assembly/steps/shared-09.jpg) |
| ![手順 10](../../../../assets/images/assembly/steps/shared-10.jpg) | ![手順 11](../../../../assets/images/assembly/steps/shared-11.jpg) | ![手順 12](../../../../assets/images/assembly/steps/shared-12.jpg) |
| ![手順 13](../../../../assets/images/assembly/steps/shared-13.jpg) | | |

別包装の黒い短いケーブルと長いケーブルを使ってください。サーボモータのケーブルが次のジョイントに到達する前に，ジョイントを閉じる前に少しずつゆるみを持って確認した。

<a id="14-camera-holder-follower-only"></a>
## 14. カメラホルダー、フォロワーのみ

| 手順 | 部品 | 締結部品 |
|:-:|---|---|
| 14 | RB9.01.062.075 カメラホルダー | 5 × M3×10 |

| |
|:-:|
| ![フォロワー手順 14](../../../../assets/images/assembly/steps/follower-01.jpg) |

<a id="gripper-16-follower-only"></a>
## グリップ 1-6、フォローロボットアームのみ

| 手順 | 部品 | 締結部品 |
|:-:|---|---|
| 1 | RB9.01.062.040 サーボホーンディスク上のグリッパー用ギヤ、サーボモータID6 | 4 × M3×4 セットネジ、1 × M3×6 (サーボ付属) |
| 2 | 2 × RB9.01.062.025 (D6.1) クランプ、2 × RB9.01.062.030 ギアラック、2 × RB9.01.062.100 釘 | — |
| 3 | 2 × 棒 Ø6 × 125 mm | — |
| 4 | RB9.01.062.012 メインフレーム (D6.1), 2 × ベアリング MF106, 2 × RB9.01.062.050 ワッシャー | 2 × M3×10 |
| 5 | ロッドをメインフレームにスナップ | — |
| 6 | クランプを外側の止め具に押し込み サーボモーターを挿入 | 3 × 2×6 (サーボ付属) |

手順 2 の ×2 は、左右にそれぞれ一組のジョーを組み立てることを示します。表の数量は合計です。

ホーン側からギアに向かって止めねじを締め、両者の間に隙間ができないようにします。手順 6 の前に、ID 6 のサーボを最小位置に動かし、グリッパーが完全に閉じて最大 85 mm まで開くようにします。組み付けを閉じる前に、両方のクランプを手でロッドに沿って動かしてください。引っ掛かりなく自由に動くことを確認します。

| | | |
|:-:|:-:|:-:|
| ![グリッパーの手順 1](../../../../assets/images/assembly/steps/gripper-01.jpg) | ![グリッパーの手順 2](../../../../assets/images/assembly/steps/gripper-02.jpg) | ![グリッパーの手順 3](../../../../assets/images/assembly/steps/gripper-03.jpg) |
| ![グリッパーの手順 4](../../../../assets/images/assembly/steps/gripper-04.jpg) | ![グリッパーの手順 5](../../../../assets/images/assembly/steps/gripper-05.jpg) | ![グリッパーの手順 6](../../../../assets/images/assembly/steps/gripper-06.jpg) |

<a id="follower-1516"></a>
## フォロワー 15–16

| 手順 | 部品 | 締結部品 |
|:-:|---|---|
| 15 | グリッパー組立を手首に取り付ける | 4 × 2×6 (サーボ付属) |
| 16 | RB9.01.062.090 カメラスペーサー、USB カメラ、SO102.02.130 ケーブルクリップ | 4 × M2×8, 4 × M2 ナット |

| | |
|:-:|:-:|
| ![フォロワー 15](../../../../assets/images/assembly/steps/follower-02.jpg) | ![フォロワー 16](../../../../assets/images/assembly/steps/follower-03.jpg) |

<a id="leader-1415"></a>
## リーダー 14–15

| 手順 | 部品 | 締結部品 |
|:-:|---|---|
| 14 | SO102 ハンドル、SO102 手首回転部、SO102.02.130 ケーブルクリップ、SO102 ワッシャー、プラスチック部品 | 4 × M3×6 (サーボ付属), 1 × 2×6 (サーボ付属), 1 × M3×10 |
| 15 | SO102 トリガー、サーボ ID 6、O リング1個、サーボホーンディスク | 5 × M3×6 (サーボ付属), 4 × 2×6 (サーボ付属) |

| | |
|:-:|:-:|
| ![リーダーの手順 1](../../../../assets/images/assembly/steps/leader-01.jpg) | ![リーダーの手順 2](../../../../assets/images/assembly/steps/leader-02.jpg) |


<a id="mounting-and-first-start"></a>
## 固定と初回起動

1. 2つのCクランプでテーブルに固定する
2. フォロワー側のコントローラーを 12 V 電源に、リーダー側のコントローラーを 5 V 電源に接続してください。
3. USB-Cで両方のコントローラをコンピュータに接続します。
4. 両方のロボットアームを調整し 遠隔操作を開始 [lab.robonine.com](https://lab.robonine.com)あるいは LeRobot SO-101 workflow.
<!-- /translated-content -->
