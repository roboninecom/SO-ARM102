<!-- translation-navigation -->
[English](../../en/models/README.md) · [Русский](../../ru/models/README.md) · [Español](../../es/models/README.md) · [Français](../../fr/models/README.md) · [Deutsch](../../de/models/README.md) · [Português (Brasil)](../../pt-BR/models/README.md) · [简体中文](../../zh-CN/models/README.md) · [日本語](README.md) · [हिन्दी](../../hi/models/README.md) · [العربية](../../ar/models/README.md)

[英語原文](../../../../models/README.md)

[ドキュメント](../README.md) · [印刷](../docs/printing.md) · [部品表](../docs/bom.md) · [組立](../docs/assembly-guide.md) · [仕様](../docs/specifications.md) · [モデル](README.md) · [貢献方法](../CONTRIBUTING.md) · [ライセンス](../LICENSING.md) · [翻訳](../docs/translations.md)

> この文書の全文翻訳です。図と元のPDF冊子は各言語で共用します。AIを使用した翻訳であり、母語話者による確認は未実施です。
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="3d-models"></a>
# 3D モデル

| フォルダー | 内容 |
|---|---|
| `3mf/` | プレート配置、向き、サポート設定を保存した Bambu Studio プロジェクト |
| `stl/` | 印刷用メッシュ、バイナリ STL、ミリメートル |
| `step/` | CAD 部品とアセンブリ |

`stl/` と `step/` フォルダーは同じ分割です:

- `follower/` — フォロワーアームの全部品。
- `leader/` — リーダーアームの全部品。

`stl/test/` にグリッパーロッドのはめあいテスト板があります。

<a id="3mf-slicer-projects"></a>
## 3MF スライサープロジェクト

| プロジェクト | 内容 | 保存済みフィラメントプロファイル |
|---|---|---|
| [SO102.1.01_Follower_table_arm_links_PET-CF.3mf](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | フォロワーアームリンクとベースホルダー | Fiberon PET-CF17 |
| [グリッパーとベース D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | フォロワーのグリッパーとベース、6.0 mm ロッド穴 | Bambu PETG-CF |
| [グリッパーとベース D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | フォロワーのグリッパーとベース、6.1 mm ロッド穴 | Bambu PETG-CF |
| [グリッパーとベース D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | フォロワーのグリッパーとベース、6.2 mm ロッド穴 | Bambu PETG-CF |
| [SO102.3.01_Leader_table_PLA+.3mf](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | リーダーアーム一式 | Bambu PLA Basic |
| [aruco_cube.3mf](../../../../models/3mf/aruco_cube.3mf) | Aruco キューブ部品 | Bambu PLA |
| [colored_figures.3mf](../../../../models/3mf/colored_figures.3mf) | 3 色 4 種類の図形 | Bambu PLA |

設定を残すため、これらのファイルは **Bambu Studio** でプロジェクトとして開いてください。アームのプロジェクトは **Bambu Lab A1、0.4 mm ノズル**プロファイルと **256 × 256 mm** ベッドを使います。スライス前にプリンター、ノズル、フィラメントを選んでください。小さいベッドでは向きとサポートを保ったまま部品を追加プレートへ分けます。

リーダーは **PLA+** で印刷してください。保存済みリーダープロジェクトは **Bambu PLA Basic** プリセットです。PLA+ を装填する場合はスライサーで PLA+ を選んでください。

リーダー 1 台とフォロワー 1 台では、リーダープロジェクト、フォロワーアームリンクのプロジェクト、グリッパーとベースのプロジェクトを 1 つ印刷します。

保存設定、配置プレビュー、部品番号、数量、印刷設定は [docs/printing.md](../docs/printing.md) にあります。

<a id="test-plate-for-gripper-rods"></a>
## グリッパーロッドのテスト板

![グリッパーロッドのはめあいテスト板](../../../../assets/images/3d%20print/rod-test-plate.png)

フォロワーグリッパーを滑らかに動かすには、クランプ穴をロッド径に合わせます。クランプと同じ材料と設定（PETG-CF）で[テスト板](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL)を印刷します。6 mm ロッドを 6.0–6.2 mm の穴へ大きい順に入れ、滑らかでがたつきが最小の穴を選びます。その後、対応するグリッパーとベースの 3MF、**D6.0**、**D6.1**、**D6.2** のいずれかを印刷します。
<!-- /translated-content -->
