# HANDOFF v2 · yt_0085 · FÍSICA II · EP. 13 · Exercícios do módulo: oscilações acopladas e modos normais · PREVIEW (rodada de correções)

> Para o **Claude Code** no repositório. Esta é a rodada **v2 do preview silencioso** sobre o preview v1 já renderizado em `videos_longos/yt_0085_exercicios_acopladas_modos/renders/v1/`.
>
> **Fase aberta:** preview 960×540 / 15 fps (+ stills 1920×1080 só para o QA). **Não faça** voz, SRT, 1080p, master, entrega, commit, branch nem push.
>
> **O que vale:** tudo do `referencia/fisica2_23e1_handoff_v1_1.md` continua valendo (física, textos da proposta v1.1, gatilhos, cores, conta inteira, caneta, QA 1–13), **exceto** o que este documento troca. Onde houver conflito, **vale este**. A avaliação que originou tudo está em `referencia/fisica2_23e1_avaliacao_preview_v1.md` (leia o veredito e a tabela de achados).
>
> **Não muda:** os 159 gatilhos, a ordem das âncoras, a fala, a matemática, a duração estimada. Texto de coluna só muda onde §3 diz.
>
> **Saída:** `renders/v2/` com o mesmo conjunto do v1 (preview, stills, QA) e sufixo `_v2` nos relatórios.

---

## 0. Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)

O Kaio acha que as representações 3D estão fracas ("tudo alinhado na grade, sem poluir, bem legível, sem sobreposição"). Dentro dos limites abaixo, **você tem liberdade para melhorar o desenho dos aparatos além dos alvos**.

**Livre (faça):**
- Desenho dos objetos: um **kit único** para o vídeo inteiro (§4). Mola helicoidal de tubo fino, bloco com espessura e chanfro, esfera com Lambert suave, parede e teto com espessura, fio como tubo.
- Curvas, malha, material, easing, fluidez, ajustes finos de até ~0,3 u.
- Ordem e ritmo da caneta, desde que cada degrau da conta continue separado.

**Travado (não mexa):** física e números, os 159 gatilhos, a coluna (x = 0,6) e os textos da proposta v1.1, a paleta, a grade (§1), a conta inteira na caneta, câmera ortográfica fixa. **Proibido** acrescentar efeito: brilho, partícula, sombra projetada, pulso, câmera passeando, 3D com perspectiva forte.

No relatório, liste o que você melhorou além dos alvos.

## 1. Regra de grade (nova, vale para todo o vídeo)

A retícula do fundo tem 1 u = 120 px (x = 960 + 120 x_u; y = 540 − 120 y_u).

1. **Todo objeto estrutural do aparato** (parede, teto, trilho, pivô, borda de cartão, origem e eixos de gráfico, centro de conta, bola, átomo e bloco **no equilíbrio**) fica em **múltiplos de 0,5 u**. **Origens de gráficos, paredes, tetos e trilhos em inteiros** sempre que couber.
2. Posições dinâmicas (corpos oscilando) têm o **equilíbrio** na grade; a amplitude é livre.
3. **Cartão DADOS padronizado:** x de −7,0 a −0,5 (E10-1: a −0,0), topo em **y = −2,5**, altura **1,0 u** (uma ou duas linhas), borda GEO fina. Nada do aparato abaixo de y = −2,5 + folga de 24 px.
4. Palco esquerdo: **x de −7 a −1, y de −2,5 a 3,0**. A coluna fica como está (x = 0,6; linhas em y = 2,5; 1,75; 1,0; …).
5. **Folga mínima de 12 px** entre qualquer texto, seta, aparato e borda (texto × texto, texto × aparato, seta × mola). Seta de força nunca desenha sobre a mola: vai numa faixa própria a 0,6 u do eixo da mola.
6. O QA mede isso (§6, portões 14 e 15). O relatório lista cada coordenada medida.

## 2. Posições novas por cena (substituem as de §4/§4.1 do v1.1)

Todas em u. "alvo v2" = jpg em `referencia/quadros_alvo_v2/` (só as 5 cenas com mudança de desenho foram redesenhadas; nas demais, aplique a regra e esta tabela).

**H1.** Moléculas em y = 1,0: N₂ com átomos em −5,5 e −4,5; O₂ em −0,5 e 0,5; CO₂ com O em 3,0 e 6,0 e C em 4,5; raios 0,4 (N, O) e 0,3 (C); molas com o mesmo modelo do kit. Rótulos `N₂`, `O₂`, `CO₂` em y = 0,0. Onda lima em y = −1,5 (amplitude 0,25 u), `INFRAVERMELHO λ ≈ 4 μm` em (−6,5, −0,75). Linhas H.1–H.3 em y = −2,5. **As setas laranja do CO₂ só aparecem a partir do H.p2** (antes, ele vibra no modo simétrico).

**A1.** Sem mudança de posição. **Novo:** cada etiqueta acende no instante em que a voz a cita (gatilhos já existentes), com uma varredura suave da fileira; entre gatilhos o fundo "fio de luz" continua. Meta: nenhum trecho parado ≥ 6 s mesmo em A1.

**H2.** Tangente no ponto de **maior descida** de x(t) (cruzamento descendente por zero), segmento de ±0,45 u, com o triângulo de catetos Δt e Δx desenhado fino; ponto sobre a curva. Arco de curvatura dentro do vale, como no v1.1.

**E1.** Paredes em x = −7,0 (largura 0,2). Trilhos (superfície) em y = 1,5 e y = −1,0. Carrinho da parede com centro em x = −4,0 e mola de −6,8 até a face do carrinho. Par com equilíbrios em x = −5,0 e −3,0; CM no meio; setas de forma em y = −2,0 (acima do cartão); `v_CM` em y = −1,75.

**E2-1 / E3-1.** Bancada com paredes em x = −7 e x = −1, equilíbrios em −5 e −3, trilho em y = 1,5. E2-1: plano em (−5, −1). E3-1: painel x(t) com origem **(−7, −1)**, amplitude ±0,8 u.

**E2-2.** Bancada principal como E2-1. Miniaturas em y = −0,5 (trilhos), a 1ª de x = −7 a −4,5 e a 2ª de −3,5 a −1,0. Barras de energia (3,2 / 6,4 / 3,2 mJ, 0,1 u por mJ) em x = −5,5; −4,0; −2,5, **base em y = −2,0**, na cor de energia do padrão (nunca branco), rótulos ao lado ou acima, folga ≥ 24 px do cartão e do trilho.

**E3-2 / E4 / E5 / E9 (pêndulos).** Teto em y = 3,0 de x = −6,5 a −2,5 (largura 4); pivôs em x = −5,0 e −3,0 (**um** par de pivôs para todos os exercícios com pêndulo); hastes 1,8 u; bolas em equilíbrio em y = 1,2. Mola κ na altura das bolas, com `κ` acima dela.
- **E3-2:** painel com origem (−7, −1), amplitude ±0,8 u.
- **E4-1 e E4-2:** painéis com origens **(−7, 0)** e **(−7, −1,5)**, 40 s em 4,5 u, **amplitude ±0,5 u** (o x₁ não pode tocar o eixo do x₂). No E4-2: barras E₁ e E₂ em x = −2,0 e −1,5, base em y = −2,0; o rótulo `t` fica fora da faixa das barras; a chave `π/Δω` tem 24 px de folga do cartão.
- **E5-1:** plano de configuração (quadrado de 2,5 u) centrado em (−5, −1,0), eixos nas linhas; mostre **só a cauda** da trilha (últimos ~1,5 período), sem acumular. O comprimento a mais do pêndulo 2 aparece como **chave GEO entre as duas bolas** (`+4,4 cm`), ligada às duas, nunca um traço solto.
- **E5-2:** plano em (−5, 1,0); painel x₂(t) com origem (−7, −1), amplitude ±0,8 u; trilha só com a cauda.
- **E9-1:** painel |A|(ω) com origem **(−7, −2)**, altura 2,0 u, ω 0–20 em 6 u. Curvas cortadas no topo terminam com **seta pequena ↑** na cor da curva (o corte passa a ser explícito). Rótulo `|x₁|` e `|x₂|` **na ponta de cada curva** e cada curva com traço próprio (x₁ cheio, x₂ tracejado fino). `ω = 7 rad/s` fica **ao lado dos dois pontos** na curva. Seta `F₀ cos ωt` numa faixa **0,6 u acima da bola 2**, saindo do eixo vertical da bola para a direita (cos > 0) ou esquerda (cos < 0), comprimento ∝ |cos ωt|; rótulo **colado** à seta.
- **E9-2:** painel |A|(ω) com origem **(−7, −2)**, altura 1,6 u; ponto turquesa em 10,94 e `10,9`; setas `F` (faixa 0,6 u **acima** da bola 2) e `κ(x₁ − x₂)` (faixa 0,6 u **abaixo**), mesmo comprimento, sentidos opostos, rótulos colados; `PARADO` turquesa à direita da bola 2. Rótulos das curvas na ponta, como no E9-1.

**E6-1 e E6-2 (alvos 13 e 14 v2).** Teto em y = 3,0 (E6-1: x de −5 a −3, coluna em x = −4; E6-2: colunas em x = −5 e −2, teto de largura 2). **Física:** mola de cima (segura as duas massas) com **2,0 u** (y 3,0 → 1,0) e de baixo com **1,5 u** (y 0,5 → −1,0); L₀ = 1,0 u, esticamentos 0,5 u e 1,0 u. Blocos 0,5 u: o 1 de 1,0 a 0,5 e o 2 de −1,0 a −1,5 (o **topo** de cada bloco no equilíbrio fica em y = 1,0 e −1,0, em inteiros). Tracejados e setas `z₁`, `z₂` saem desses dois níveis (curtos, x de −3,75 a −3,0). Rótulos `LENTO` e `RÁPIDO` em y = −2,35. No E6-2 as setas de forma são **proporcionais** (1 : Φ no lento e 1 : −1/Φ no rápido), com `1`, `Φ`, `−1/Φ` **brancos** ao lado, sem tocar tracejado. `DADOS` do E6-1 em duas linhas.

**E7-1 (alvo 15 v2).** Contas com **a = 1,0 u**: paredes em x = −6 e −1, fio em **y = 2,0**, contas em −5; −4; −3; −2 (equilíbrio). Paredes de y = 1,5 a 2,5. `F_T` azul nas duas pontas (0,6 u, para fora), rótulo `F_T` abaixo de cada seta (−6,45; 1,65) e (−0,55; 1,65). Chave `a` sob a 1ª célula em y = 0,75. Selo da pergunta em (−3,5; 3,0). `ALTURA AMPLIADA 3×` em y = 1,25.
- **Determinante:** matriz 4×4 de verdade. O destaque do 1º elemento e do menor 3×3 é feito com **linha tracejada fina na linha e na coluna riscadas**, e uma moldura **única** em volta do menor 3×3 com 6 px de folga **fora** dos dígitos. Nenhuma caixa atravessa algarismo.

**E7-2 (alvo 16 v2).** Quatro fios com **a = 1,0 u**: paredes em x = −7 e −2, linhas em y = 2,5; 1,0; −0,5; −2,0 (amplitude 0,4 u; folga ≥ 24 px do cartão). `n = N` em x = −1,75 e a frequência violeta em x = −1,0 (nunca sobre a parede). Mini massas penduradas em x = 0,0: teto em y₀ + 0,5, molas de 0,5 u, blocos de 0,25 u; a de cima (ao lado de n = 1) no modo **lento (1; Φ), em fase, 3,09 rad/s**, rotulada `E6 LENTO` turquesa; a de baixo (ao lado de n = 3) no modo **rápido (1; −1/Φ), em oposição, 8,09 rad/s**, rotulada `E6 RÁPIDO` âmbar. Mesmo modelo de mola do kit.

**E8-1.** Apoios em x = −7 e −1, corda em y = 1,0; `F_T` azul **nas duas pontas**, para fora. Comb de harmônicos com origem (−7, −1,0), 6 u para 0–10 kHz.

**E8-2.** Fio de 6 contas com paredes em x = −7 e −1, y = 2,0; painel de erro com origem **(−7, −2)**, altura 2,0 u (grade interna a cada 1 u).

**E10-1.** Molécula em y = 1,0: O em −6,0 e −2,0, C em −4,0. Chaves `u` e `w` em y = −0,5; setas `x₁`, `x₂`, `x₃` em y = 0,25. 8 sublinhas na coluna (v1.1 §4.1 item 9).

**E10-2 (alvo 22 v2).** Três moléculas em y = 1,5; 0,0; −1,5, com **O em −6,0 e −3,0 e C em −4,5** (equilíbrio, tudo em múltiplos de 0,5). Cartão MEDIDO: x de −2,0 a −0,5, y de −3,5 a −0,5; barras violeta **cheias** (#9C8CFF) com base em y = −3,3, altura 0,9 (40,2) e 1,575 (70,4); rótulos `40,2` e `70,4` **acima** de cada barra, o título `MEDIDO (THz)` no topo do cartão (sem colisão). `8/3` laranja ao lado da seta longa, acima dela.

**E10-3.** Mesmas posições do v1.1 §4 com y e x levados à grade (múltiplos de 0,5); selo `CÂMERA LENTA / AMPLITUDE AMPLIADA` no canto superior direito do palco, folga ≥ 24 px de qualquer sinal `−`/`+`. Dobra: C no vértice, O nas pontas, sinais `−`, `+`, `−`.

**S1.** **Limpar a camada Three.js** na troca de âncora: nenhum PNG de aparato pode aparecer atrás do cartão da receita (bug: fantasma de pêndulos a ~12 %).

**S2.** Paredes em x = −6,5 e 6,5 (ou −7 e 7), fio em y = 1,0, mesmo kit.

## 3. Textos que mudam (os únicos)

- **E9-1.3/E9-1.4:** `q₁ = F₀ cos ωt / [2m(ω₁² − ω²)] ;  q₂ = −F₀ cos ωt / [2m(ω₂² − ω²)]` (colchetes visíveis; a leitura "F₀ cos ωt dividido por 2m vezes…" estava errada).
- **E8-2 (última linha):** `ω_n = 2ω₀ sen[nπ/(2(N+1))] → nπv/L`.
- **E6-2.6:** `… = (1/Φ²)(1; Φ)   A MATRIZ SÓ ESCALA (NÃO GIRA)` com a sublinha quebrada (a frase não pode passar de x = 7,6 u).

## 4. Kit único de aparatos (camada Three.js ortográfica)

- **Mola:** hélice de tubo fino, número de voltas **fixo** por mola (8), passo proporcional ao comprimento; cor STEEL; **o mesmo modelo** na horizontal e na vertical e em todas as cenas. Nada de espiral densa numa e zigue-zague noutra.
- **Bloco `m`:** caixa de espessura pequena com chanfro leve; face frontal em #0B2A36 com aro rosa (#FF7EB6); rótulo `m` do Manim por cima.
- **Esfera (pêndulo, conta, átomo):** Lambert suave, aro rosa; raios do §2.
- **Parede, teto, trilho:** barra com espessura, STEEL escuro; hachura do teto do Manim.
- **Fio e haste:** tubo fino claro.
- Câmera ortográfica fixa; plano z = 0 = quadro do Manim; **sem** sombra projetada, brilho ou reflexo. Alinhamento Manim × 3D ≤ 2 px (já em 0,58 px).

## 5. Alvos v2

`referencia/quadros_alvo_v2/`: `13_E6-1`, `14_E6-2`, `15_E7-1`, `16_E7-2`, `22_E10-2` (jpg 1920×1080) + `qa23e1.py` e `base23e1.py`. **Cinco** cenas foram redesenhadas; as outras 20 do v1.1 (`quadros_alvo_v1_1/`) seguem como referência de conteúdo e a tabela do §2 prevalece sobre as posições delas. Nos alvos o aparato está em 2D e no vídeo vem do kit §4.

## 6. QA (portões 1–13 do v1.1, mais os novos)

| # | Portão | Critério |
|---|---|---|
| 14 | **Grade do aparato** | Script lista as coordenadas (u) de todo objeto estrutural e de todo equilíbrio; resto de divisão por 0,5 ≤ 1 px. Origens de gráficos, paredes, tetos e trilhos em inteiros. `grade_aparato_v2.txt`. |
| 15 | **Sobreposição por caixa** | Em cada still e em 1 quadro por segundo: caixas dos textos, setas e aparatos sem interseção, folga ≥ 12 px (seta × mola incluída). Zero violações. `sobreposicao_v2.txt`. |
| 16 | **Fantasma da camada 3D** | Em cada troca de âncora, a camada de aparatos fica vazia entre cenas; no S1 e no S2, diferença com o fundo limpo fora do cartão e do fio = 0. |
| 17 | **Contraste** | Barras, curvas e rótulos com contraste ≥ 3 : 1 sobre o fundo/cartão (as barras do MEDIDO eram quase invisíveis). |
| 18 | **Movimento em A1** | Nenhum trecho parado ≥ 6 s no preview inteiro (A1 incluso). |

Reporte também: 25 comparações still × alvo (as 5 redesenhadas e as demais pela tabela §2), prancha de emendas e `tela_parada_v2.txt`.

## 7. Relatório (no fim, uma vez)

Arquivos alterados; saída do `git status --short` do começo; renders e resultados de cada portão (1–18); o que melhorou além dos alvos (§0); alinhamento 3D (px); custo por quadro; pendências reais. Caminho do preview v2. **Pare** sem iniciar voz nem nova fase.

## 8. O que não fazer

Não mude texto, gatilhos ou ordem fora do §3; não acrescente efeito (§0); não crie voz, SRT, 1080p, master; não altere `template/`, `assets/`, `docs/` nem outras unidades; não faça commit, branch ou push.
