<!-- translation-navigation -->
[English](../../en/docs/assembly-guide.md) · [Русский](../../ru/docs/assembly-guide.md) · [Español](../../es/docs/assembly-guide.md) · [Français](../../fr/docs/assembly-guide.md) · [Deutsch](../../de/docs/assembly-guide.md) · [Português (Brasil)](assembly-guide.md) · [简体中文](../../zh-CN/docs/assembly-guide.md) · [日本語](../../ja/docs/assembly-guide.md) · [हिन्दी](../../hi/docs/assembly-guide.md) · [العربية](../../ar/docs/assembly-guide.md)

[Original em inglês](../../../assembly-guide.md)

[Documentação](../README.md) · [Impressão](printing.md) · [Materiais](bom.md) · [Montagem](assembly-guide.md) · [Especificações](specifications.md) · [Modelos](../models/README.md) · [Contribuir](../CONTRIBUTING.md) · [Licenças](../LICENSING.md) · [Traduções](translations.md)

> Tradução completa do documento. As ilustrações e o manual PDF original são compartilhados entre os idiomas. Tradução feita com auxílio de IA; ainda não revisada por falantes nativos.
<!-- /translation-navigation -->

<!-- translated-content -->
<a id="assembly-guide"></a>
# Guia de montagem

Este guia segue o livreto impresso [SO-ARM102_assembly_A5_v0.12.pdf](../../../SO-ARM102_assembly_A5_v0.12.pdf) página por página.Imprima o livreto em A5 horizontal se preferir papel.
O braço seguidor tem um livreto próprio, [SO-ARM102_Follower_assembly_A5_v0.1.pdf](../../../SO-ARM102_Follower_assembly_A5_v0.1.pdf).
Esclarecimentos de montagem e problemas de qualidade conhecidos: [SO-ARM102_Known_issues_v0.1.pdf](../../../SO-ARM102_Known_issues_v0.1.pdf).

Antes de começar:

- Imprima todas as peças de [printing.md](printing.md) e colete o hardware de [bom.md](bom.md).
- Você precisa de chaves hexagonais 1.5 mm (M2) e 2 mm (M3) e de uma chave Phillips PH1 para os parafusos das buzinas.
- Dois lugares na ordem atual são estranhos, veja [Problemas conhecidos](Dois lugares na ordem atual são estranhos, veja [Problemas conhecidos](../README.md#-known-issues).

> ⚠️ **O braço líder funciona com 5 V, e o braço seguidor com 12 V.** Mantenha as fontes de alimentação separadas.

Use um trava-roscas removível compatível com o plástico impresso, como [Vibra-Tite VC-3](https://www.vibra-tite.com/faq/if-vc-3-has-mek-how-can-it-be-plastic-compatible/). Aplique VC-3 na rosca do parafuso metálico e deixe secar completamente antes da montagem (pelo menos 30 minutos conforme a [ficha técnica](https://www.vibra-tite.com/wp-content/uploads/213_tds.pdf)); não aplique o produto úmido no plástico. Teste primeiro a compatibilidade com seu filamento em uma peça de teste.

![Ferramentas e aviso de tensão](../../../../assets/images/assembly/tools-and-voltage.jpg)

<a id="order-of-work"></a>
## Ordem de trabalho

<a id="reading-the-illustrations"></a>
### Lendo as ilustrações

O amarelo marca uma peça nova; o cinza-claro marca uma peça já montada. A miniatura e a quantidade mostram o que adicionar. O círculo numerado é a etapa de montagem; os pontos mostram o progresso. Números de peça, tamanhos de fixadores e IDs dos servos são iguais em todos os idiomas.

<a id="assembly-sequence"></a>
### Sequência de montagem

1. Monte as buzinas nos servos. No líder, coloque um anel entre o servo e a buzina.
2. Monte o braço seguidor (etapas 1–14). A etapa 14 coloca o suporte da câmera. As etapas 12–13 colocam o Bus Servo Adapter.
3. Monte a pinça paralela (etapas da pinça 1–6).
4. Finalize o seguidor: monte a pinça e depois a câmera (etapas 15–16 do seguidor).
5. Monte o braço líder (etapas 1–13) e depois a alça e o gatilho (etapas 14–15 do líder).

<a id="servo-ids"></a>
## IDs dos servos

Configure o ID de cada servomotor antes que ele entre no braço do robô. Ferramentas para configurar IDs e calibração estão em [lab.robonine.com](https://lab.robonine.com).

![Servo IDs](../../../../assets/images/assembly/servo-ids.jpg)

| ID | Junta | Servo do seguidor | Servo do líder |
|:-:|---|---|---|
| 1 | Rotação da base | STS3235 | STS3215 |
| 2 | Elevação do ombro | STS3250 | STS3215 |
| 3 | Flexão do cotovelo | STS3250 | STS3215 |
| 4 | Flexão do punho | STS3235 | STS3215 |
| 5 | Rotação do punho | STS3215-C049 | STS3215-C066 |
| 6 | Garra / gatilho | STS3215-C049 | STS3215-C066 |

<a id="0-servo-horns"></a>
## 0. Servo chifres

Os servos do líder são STS3215-C066. No seguidor, ID 1 e ID 4 são STS3235, ID 2 e ID 3 são STS3250, e ID 5 e ID 6 são STS3215-C049.

Monte um disco de buzina com um parafuso M3 × 6 do kit do servo nos servos ID 1, ID 2, ID 3 e ID 4. Os parafusos das buzinas acompanham os servos. Os parafusos marcados como “servo kit” em uma etapa vêm da embalagem do servo, não do saco separado de fixadores.

No líder, coloque agora um anel entre o servo e o disco de buzina nos ID 1, ID 2, ID 3 e ID 4. ID 5 e ID 6 recebem os discos de buzina em etapas posteriores; no líder esses dois servos também recebem então um anel. A ordem errada pode prender o anel entre a carcaça do servo e a buzina.

<a id="111-arm-body-follower-and-leader"></a>
<a id="113-arm-body-follower-and-leader"></a>
## 1–13. Corpo do braço: seguidor e líder

Monte primeiro o seguidor e depois repita estas etapas para o líder. Os nomes das peças impressas correspondem a [printing.md](printing.md). No líder, as etapas 3, 6, 7 e 8 usam parafusos 2×6 do kit do servo em vez de M2×6, e a etapa 9 usa STS3215-C066 e um anel. Use os cabos pretos curtos e longos do pacote separado, não os cabos multicoloridos que acompanham os servos.

| Etapa | Peças | Fixadores |
|:-:|---|---|
| 1 | SO102.02.060 Suporte inferior do servomotor, SO102.02.040 Placa superior inferior | Porca 3 × M3×16, 3 × M3 |
| 2 | — | Porca 3 × M3×16, 3 × M3 |
| 3 | ID do Serviço 1 | Seguidor: 4 × M2×6. Líder: 4 × 2×6 do kit do servo |
| 4 | SO102.02.020 anel de base, rolamento 6812, SO102.02.050 anel inferior, SO102.02.010 Base | Porca 6 × M3×16, 6 × M3 |
| 5 | SO102.02.030 Arruela de base | 4 × M3×10, 6 × M3×16, 6 × porca M3 |
| 6 | Servos ID 2 e ID 3, SO102.02.070 Braço inferior esquerdo, SO102.02.070-01 Braço inferior direito, 2 cabos curtos de servo, 1 cabo longo de servo | Seguidor: 16 × M2×6. Líder: 16 × 2×6 do kit do servo |
| 7 | Servo ID 4, SO102.02.080-01 braço superior direito do robô, 1 cabo curto de servo | Seguidor: 4 × M2×6. Líder: 4 × 2×6 do kit do servo |
| 8 | SO102.02.080 Braço superior esquerdo, disco de servo | Seguidor: 4 × M2×6, 8 × M3×10. Líder: 4 × 2×6 do kit do servo, 8 × M3×10 |
| 9 | Servo ID 5, SO102.02.090 Suporte do punho, disco de buzina. O líder também leva um anel | 1 × M3×6 (do kit do servo), 4 × 2×6 (do kit do servo) |
| 10 | 1 cabo curto de servo, disco de servo | 8 × M3×10 |
| 11 | Disco de servo | 8 × M3×10 |
| 12 | SO102.02.101 Suporte da placa, Bus Servo Adapter | 4 × porca M2, 4 × M2×8 |
| 13 | SO102.02.101-01 Tampa da placa, 1 × cabo longo de servo | — |

| | | |
|:-:|:-:|:-:|
| ![Passo 1](../../../../assets/images/assembly/steps/shared-01.jpg) | ![Passo 2](../../../../assets/images/assembly/steps/shared-02.jpg) | ![Passo 3](../../../../assets/images/assembly/steps/shared-03.jpg) |
| ![Passo 4](../../../../assets/images/assembly/steps/shared-04.jpg) | ![Passo 5](../../../../assets/images/assembly/steps/shared-05.jpg) | ![Passo 6](../../../../assets/images/assembly/steps/shared-06.jpg) |
| ![Passo 7](../../../../assets/images/assembly/steps/shared-07.jpg) | ![Passo 8](../../../../assets/images/assembly/steps/shared-08.jpg) | ![Passo 9](../../../../assets/images/assembly/steps/shared-09.jpg) |
| ![Passo 10](../../../../assets/images/assembly/steps/shared-10.jpg) | ![Passo 11](../../../../assets/images/assembly/steps/shared-11.jpg) | ![Passo 12](../../../../assets/images/assembly/steps/shared-12.jpg) |
| ![Passo 13](../../../../assets/images/assembly/steps/shared-13.jpg) | | |

Use os cabos pretos curtos e longos do pacote separado. Verifique se cada cabo do servomotor atinge a próxima junta com alguma folga antes de fechar a junta.

<a id="14-camera-holder-follower-only"></a>
## 14. Suporte da câmera, somente braço seguidor

| Etapa | Peças | Fixadores |
|:-:|---|---|
| 14 | RB9.01.062.075 Suporte da câmera | 5 × M3×10 |

| |
|:-:|
| ![Etapa 14 do seguidor](../../../../assets/images/assembly/steps/follower-01.jpg) |

<a id="gripper-16-follower-only"></a>
## Pinça 1–6, braço de robô seguidor apenas

| Etapa | Peças | Fixadores |
|:-:|---|---|
| 1 | RB9.01.062.040 Engrenagem para garra no disco de buzina, ID do servomotor 6 | 4 × M3×4 parafuso de fixação, 1 × M3×6 (do kit do servo) |
| 2 | 2 × RB9.01.062.025 (D6.1) braçadeira, 2 × RB9.01.062.030 cremalheira de engrenagem, 2 × RB9.01.062.100 prego | — |
| 3 | 2 × haste Ø6 × 125 mm | — |
| 4 | RB9.01.062.012 Quadro principal (D6.1), 2 × rolamento MF106, 2 × RB9.01.062.050 Arruela | 2 × M3×10 |
| 5 | Encaixe as hastes no quadro principal | — |
| 6 | Empurre as braçadeiras para suas paradas exteriores, introduza o servomotor | 3 × 2×6 (do kit do servo) |

O ×2 na etapa 2 indica um conjunto de mandíbula para cada lado. As quantidades na tabela são os totais.

Aperte os parafusos de fixação do lado do braço do servo em direção à engrenagem, sem deixar folga entre eles. Antes da etapa 6, mova o servo de ID 6 para a posição mínima, para que a garra feche completamente e abra até os 85 mm. Antes de fechar o conjunto, deslize manualmente as duas garras ao longo das hastes. Elas devem se mover livremente, sem travar.

| | | |
|:-:|:-:|:-:|
| ![Gripper 1](../../../../assets/images/assembly/steps/gripper-01.jpg) | ![Gripper 2](../../../../assets/images/assembly/steps/gripper-02.jpg) | ![Gripper 3](../../../../assets/images/assembly/steps/gripper-03.jpg) |
| ![Gripper 4](../../../../assets/images/assembly/steps/gripper-04.jpg) | ![Gripper 5](../../../../assets/images/assembly/steps/gripper-05.jpg) | ![Gripper 6](../../../../assets/images/assembly/steps/gripper-06.jpg) |

<a id="follower-1516"></a>
## Seguidor 15–16

| Etapa | Peças | Fixadores |
|:-:|---|---|
| 15 | Monte a pinça no punho | 4 × 2×6 (do kit do servo) |
| 16 | RB9.01.062.090 Espaçador da câmera, câmera USB, SO102.02.130 Presilha do cabo | Porca 4 × M2×8, 4 × M2 |

| | |
|:-:|:-:|
| ![Seguidor 15](../../../../assets/images/assembly/steps/follower-02.jpg) | ![Seguidor 16](../../../../assets/images/assembly/steps/follower-03.jpg) |

<a id="leader-1415"></a>
## Líder 14–15

| Etapa | Peças | Fixadores |
|:-:|---|---|
| 14 | SO102 Punho, SO102 Rotação do pulso, SO102.02.130 Clipe de cabo, SO102 Arruela, peça plástica | 4 × M3×6 (do kit do servo), 1 × 2×6 (do kit do servo), 1 × M3×10 |
| 15 | Gatilho SO102, servo ID 6, um anel, disco de buzina | 5 × M3×6 (do kit do servo), 4 × 2×6 (do kit do servo) |

| | |
|:-:|:-:|
| ![Braço robótico líder 1](../../../../assets/images/assembly/steps/leader-01.jpg) | ![Braço robótico líder 2](../../../../assets/images/assembly/steps/leader-02.jpg) |


<a id="mounting-and-first-start"></a>
## Fixação e primeira inicialização

1. Prenda cada base à mesa com dois grampos em C.
2. Conecte o controlador do braço seguidor à fonte de 12 V e o controlador do braço líder à fonte de 5 V.
3. Conecte ambos os controles ao computador com USB-C.
4. Calibre ambos os braços do robô e inicie a teleoperação em [lab.robonine.com](https://lab.robonine.com), ou com o fluxo de trabalho LeRobot SO-101.
<!-- /translated-content -->
