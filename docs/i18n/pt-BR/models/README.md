<!-- translation-navigation -->
[English](../../en/models/README.md) · [Русский](../../ru/models/README.md) · [Español](../../es/models/README.md) · [Français](../../fr/models/README.md) · [Deutsch](../../de/models/README.md) · [Português (Brasil)](README.md) · [简体中文](../../zh-CN/models/README.md) · [日本語](../../ja/models/README.md) · [हिन्दी](../../hi/models/README.md) · [العربية](../../ar/models/README.md)

[Original em inglês](../../../../models/README.md)

[Documentação](../README.md) · [Impressão](../docs/printing.md) · [Materiais](../docs/bom.md) · [Montagem](../docs/assembly-guide.md) · [Especificações](../docs/specifications.md) · [Modelos](README.md) · [Contribuir](../CONTRIBUTING.md) · [Licenças](../LICENSING.md) · [Traduções](../docs/translations.md)

> Tradução completa do documento. As ilustrações e o manual PDF original são compartilhados entre os idiomas. Tradução feita com auxílio de IA; ainda não revisada por falantes nativos.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="3d-models"></a>
# Modelos 3D

| Pasta | Conteúdo |
|---|---|
| `3mf/` | Projetos do Bambu Studio com layouts, orientação e suportes salvos |
| `stl/` | Malhas prontas para impressão, STL binário, milímetros |
| `step/` | Peças e montagens CAD |

As pastas `stl/` e `step/` usam a mesma divisão:

- `follower/` — Todas as peças do braço seguidor.
- `leader/` — Todas as peças do braço líder.

`stl/test/` contém a placa de teste das hastes da garra.

<a id="3mf-slicer-projects"></a>
## Projetos de slicer 3MF

| Projeto | Conteúdo | Perfil de filamento salvo |
|---|---|---|
| [SO102.1.01_Follower_table_arm_links_PET-CF.3mf](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | Elos do seguidor e suporte da base | Fiberon PET-CF17 |
| [Garra e base D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | Garra e base do seguidor, furos de 6.0 mm | Bambu PETG-CF |
| [Garra e base D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | Garra e base do seguidor, furos de 6.1 mm | Bambu PETG-CF |
| [Garra e base D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | Garra e base do seguidor, furos de 6.2 mm | Bambu PETG-CF |
| [SO102.3.01_Leader_table_PLA+.3mf](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | Braço líder completo | Bambu PLA Basic |
| [aruco_cube.3mf](../../../../models/3mf/aruco_cube.3mf) | Peças do cubo Aruco | Bambu PLA |
| [colored_figures.3mf](../../../../models/3mf/colored_figures.3mf) | Figuras de 3 cores e 4 tipos | Bambu PLA |

Abra estes arquivos como projetos no **Bambu Studio** para manter as configurações. Os projetos dos braços usam o perfil **Bambu Lab A1, bico 0.4 mm** em uma mesa de **256 × 256 mm**. Selecione impressora, bico e filamento antes de fatiar. Para uma mesa menor, divida as peças em mesas extras preservando orientação e suportes.

Imprima o braço líder em **PLA+**. O projeto salvo do líder usa o preset **Bambu PLA Basic**; selecione PLA+ no slicer se esse for o filamento carregado.

Para um líder e um seguidor, imprima o projeto do líder, o projeto dos elos do seguidor e um projeto de garra e base.

Configurações salvas, layouts, números de peça, quantidades e impressão estão em [docs/printing.md](../docs/printing.md).

<a id="test-plate-for-gripper-rods"></a>
## Placa de teste das hastes da garra

![Placa de teste das hastes da garra](../../../../assets/images/3d%20print/rod-test-plate.png)

Para a garra do seguidor se mover com suavidade, ajuste o furo das garras ao diâmetro da haste. Imprima a [placa de teste](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) com o mesmo material e configurações das garras (PETG-CF). Insira uma haste de 6 mm nos furos de 6.0–6.2 mm do maior para o menor e escolha o furo com movimento suave e folga mínima. Depois imprima o 3MF correspondente de garra e base **D6.0**, **D6.1** ou **D6.2**.
<!-- /translated-content -->
