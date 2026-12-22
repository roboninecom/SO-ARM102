<!-- translation-navigation -->
[English](../../en/docs/printing.md) · [Русский](../../ru/docs/printing.md) · [Español](../../es/docs/printing.md) · [Français](../../fr/docs/printing.md) · [Deutsch](../../de/docs/printing.md) · [Português (Brasil)](printing.md) · [简体中文](../../zh-CN/docs/printing.md) · [日本語](../../ja/docs/printing.md) · [हिन्दी](../../hi/docs/printing.md) · [العربية](../../ar/docs/printing.md)

[Original em inglês](../../../printing.md)

[Documentação](../README.md) · [Impressão](printing.md) · [Materiais](bom.md) · [Montagem](assembly-guide.md) · [Especificações](specifications.md) · [Modelos](../models/README.md) · [Contribuir](../CONTRIBUTING.md) · [Licenças](../LICENSING.md) · [Traduções](translations.md)

> Tradução completa do documento. As ilustrações e o manual PDF original são compartilhados entre os idiomas. Tradução feita com auxílio de IA; ainda não revisada por falantes nativos.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="printing-the-parts"></a>
# Impressão das peças

Todas as peças impressas do kit SO-ARM 102 estão em [`../models/stl/`](../../../../models/stl/).
As fontes CAD editáveis com os mesmos nomes estão em [`../models/step/`](../../../../models/step/).

- `follower/` — Todas as peças do braço seguidor.
- `leader/` — Todas as peças do braço líder.
- `test/` — Placa de teste das hastes da garra.

Todas as peças cabem em uma mesa de 180 × 180 mm. A maior peça, a base, mede 160 × 112.5 mm.

![Todas as peças impressas do kit](../../../../assets/images/assembly/printed-parts.jpg)

<a id="material"></a>
## Material

| Local | Material | Motivo |
|---|---|---|
| Elos do braço seguidor e suportes de servo | PET-CF, recozido se possível | Opção mais rígida e resistente ao calor testada perto de servos quentes |
| Garra e base do seguidor | PETG-CF | Mais resistente a impactos |
| Braço líder | PLA+ | Material barato ideal |

O protótipo foi impresso em **Fiberon PET-CF17**. Nos nossos testes de filamento, o recozimento reduziu a deflexão do PET-CF17 após uma hora a 65–70 °C de 3.4 mm para 0.3 mm. O recozimento também deixa a peça mais frágil; não recoza peças que recebem impacto. Detalhes: [Escolher um filamento para braços robóticos](https://robonine.com/choosing-filament-for-robotic-arm-applications/).

<a id="3mf-slicer-projects"></a>
## Projetos de slicer 3MF

Os [projetos 3MF](../models/README.md#3mf-slicer-projects) incluem orientação, layout de mesa e suportes salvos. Abra-os como projetos no **Bambu Studio**, selecione impressora e filamento, fatie e revise a prévia dos suportes.

| Projeto | Perfil de filamento salvo | Altura de camada | Paredes | Camadas superiores / inferiores | Preenchimento | Peso | Tempo |
|---|---|---|:-:|:-:|---|:-:|:-:|
| [Elos do braço seguidor](../../../../models/3mf/SO102.1.01_Follower_table_arm_links_PET-CF.3mf) | Fiberon PET-CF17 | 0.20 mm | 6 | 6 / 6 | 30 % cúbico | 394 gr | 15,5 h |
| [Garra e base do seguidor D6.0](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.0%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % cúbico | 287 gr | 14 h |
| [Garra e base do seguidor D6.1](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.1%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % cúbico | 287 gr | 14 h |
| [Garra e base do seguidor D6.2](../../../../models/3mf/SO102.2.01_Follower_table_base_PETG-CF_%28D6.2%29.3mf) | Bambu PETG-CF | 0.20 mm | 6 | 6 / 6 | 30 % cúbico | 287 gr | 14 h |
| [Braço líder](../../../../models/3mf/SO102.3.01_Leader_table_PLA+.3mf) | Bambu PLA Basic | 0.20 mm | 3 | 5 / 4 | 15 % giroide | 457 gr | 23 h |

Imprima o braço líder em **PLA+**. O projeto salvo do líder usa o preset **Bambu PLA Basic**; selecione PLA+ no slicer se esse for o filamento carregado.

Imprima a [placa de teste das hastes](../../../../models/stl/test/Gripper%20rods%20test%20plate%20D6.0-D6.2.STL) em PETG-CF com as mesmas configurações das garras. Insira uma haste de 6 mm nos furos de 6.0, 6.1 e 6.2 mm do maior para o menor e escolha o furo com movimento suave e folga mínima. Depois imprima o projeto correspondente de garra e base **D6.0**, **D6.1** ou **D6.2**.

Os projetos dos braços salvam um perfil **Bambu Lab A1, bico 0.4 mm** em uma mesa de **256 × 256 mm**. Peças individuais cabem em 180 × 180 mm, mas os layouts precisam ser divididos em mais mesas. Suportes em árvore automáticos são o padrão; algumas peças têm substituições, suportes manuais ou bloqueadores.

| Layout do líder | Elos do seguidor | Garra e base do seguidor |
|:-:|:-:|:-:|
| ![Layout do líder no slicer](../../../../assets/images/3d%20print/leader_3dprint_layout.png) | ![Elos do seguidor](../../../../assets/images/3d%20print/follower_3dprint_layout.png) | ![Garra e base do seguidor](../../../../assets/images/3d%20print/gripper_3dprint.png) |

Para a engrenagem e as cremalheiras da garra use 100 % de preenchimento.

**Mais preenchimento deixa o seguidor mais rígido.** Com 100 % de preenchimento em todos os elos e 35 % na base, a deflexão da garra sob 300 g caiu de 3.4 mm para 2.34 mm. O custo é filamento e tempo: cerca de 720 g e 27 h em vez de 500 g e 21 h, sem a garra. No líder, mantenha o preenchimento baixo: ele só precisa ser leve e rápido de imprimir.

**A orientação importa.** Os braços superiores imprimem melhor inclinados: a superfície sai limpa e a seção fina não racha. Disponha peças longas para que as camadas sigam o comprimento.

<a id="part-list"></a>
## Lista de peças

As quantidades são para um kit completo: um seguidor e um líder.

<a id="follower-arm"></a>
### Braço seguidor

| Número da peça | Nome | Qtd. |
|---|---|:-:|
| SO102.02.010 | Base | 1 |
| SO102.02.020 | Anel da base | 1 |
| SO102.02.030 | Arruela da base | 1 |
| SO102.02.040 | Placa superior inferior | 1 |
| SO102.02.050 | Anel inferior | 1 |
| SO102.02.060 | Suporte inferior do servo | 1 |
| SO102.02.070 | Braço inferior esquerdo | 1 |
| SO102.02.070-01 | Braço inferior direito | 1 |
| SO102.02.080 | Braço superior esquerdo | 1 |
| SO102.02.080-01 | Braço superior direito | 1 |
| SO102.02.090 | Suporte do punho | 1 |
| SO102.02.101 | Suporte da placa | 1 |
| SO102.02.101-01 | Tampa da placa | 1 |
| SO102.02.130 | Presilha de cabo | 1 |
| RB9.01.062.012 | Estrutura principal (D6.1) | 1 |
| RB9.01.062.025 | Garra (D6.0, D6.1 ou D6.2) | 2 |
| RB9.01.062.030 | Cremalheira | 2 |
| RB9.01.062.040 | Engrenagem da garra | 1 |
| RB9.01.062.050 | Arruela | 2 |
| RB9.01.062.075 | Suporte da câmera | 1 |
| RB9.01.062.090 | Espaçador da câmera | 1 |
| RB9.01.062.100 | Pino | 2 |

`D6.0`, `D6.1` e `D6.2` significam furos de haste de 6.0 mm, 6.1 mm ou 6.2 mm. Escolha o tamanho com a placa de teste. O STL da estrutura principal fornecido agora é D6.1.

<a id="leader-arm"></a>
### Braço líder

| Número da peça | Nome | Qtd. |
|---|---|:-:|
| — | Punho SO102 | 1 |
| — | Gatilho SO102 | 1 |
| — | Arruela SO102 | 1 |
| — | Rotação do punho SO102 | 1 |
| SO102.02.010 | Base | 1 |
| SO102.02.020 | Anel da base | 1 |
| SO102.02.030 | Arruela da base | 1 |
| SO102.02.040 | Placa superior inferior | 1 |
| SO102.02.050 | Anel inferior | 1 |
| SO102.02.060 | Suporte inferior do servo | 1 |
| SO102.02.070 | Braço inferior esquerdo | 1 |
| SO102.02.070-01 | Braço inferior direito | 1 |
| SO102.02.080 | Braço superior esquerdo | 1 |
| SO102.02.080-01 | Braço superior direito | 1 |
| SO102.02.090 | Suporte do punho | 1 |
| SO102.02.101 | Suporte da placa | 1 |
| SO102.02.101-01 | Tampa da placa | 1 |
| SO102.02.130 | Presilha de cabo | 1 |

<a id="about-the-stl-files"></a>
## Sobre os arquivos STL

Os arquivos STL foram exportados das fontes STEP com tolerância de corda de 0.02 mm. Se alterar uma peça, edite o STEP e exporte um novo STL com o mesmo nome.
<!-- /translated-content -->
