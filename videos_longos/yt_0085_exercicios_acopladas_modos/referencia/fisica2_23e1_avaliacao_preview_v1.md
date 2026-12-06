# Avaliação do preview v1 · yt_0085 · FÍSICA II · EP. 13 (2.3-E1)

Base: `yt_0085_preview_v1_540p15.mp4` (29:44,67) e os 25 stills 1920×1080 do QA, todos vistos em resolução cheia, mais amostras de movimento (H1, E6-1, E7-1) e as emendas. Os relatórios do QA foram lidos, mas não são prova: o QA deu 13/13 e a tela tem defeitos visíveis.

## Veredito

**Ainda não vai para a voz.** A matemática, a dinâmica e a ordem da conta estão certas (33/33 degraus na ordem, dinâmica dentro de 1 %, 159 gatilhos, 4,9 % de tela parada, emendas limpas). O que falta é acabamento do desenho: grade, legibilidade e o "3D chapado". É uma rodada v2 de preview, sem mudar texto nem gatilhos.

**Sobre a narração:** o refino da fala pode seguir em paralelo. As correções abaixo são de desenho e não mexem nos 159 gatilhos. Só há 2 ajustes de texto (item 3 e item 13) e a decisão da tangente do H2 (item 16). Os acréscimos de intuição do refino Gemini/GPT ainda não chegaram à proposta (o arquivo não veio): entram quando você trouxer.

## Causa-raiz da queixa "tudo alinhado na grade"

A culpa é do meu handoff, não só da implementação. A tabela §4/§4.1 do HANDOFF v1.1 mandava origens e posições fracionárias: painéis em y = −0,75; −1,3; −1,4; −1,5; −2,15; −2,5; −2,8; plano em (−4,6; −1,15) e (−5,2; 0,9); paredes em x = −7,2 e −0,6; pivôs em −5,2 e −2,6; contas a 1,2 u; fio em y = 1,5; moléculas em y = 1,4 e 1,6/0/−1,6; fios do E7-2 em y = 1,9/0,75/−0,4/−1,55. A implementação seguiu a tabela e o portão 1 do QA só media a retícula do fundo, nunca o aparato. Resultado medido no preview: base do x₂ no E4-2 em y = −1,29; fio do E7-1 em y = 1,5; moléculas do E10-2 espaçadas 1,6 u; contas do E7-1 a 1,2 u.

## Achados por cena (prioridade: A grave, B médio, C polimento)

| # | Cena | Sev. | Achado | Correção |
|---|---|---|---|---|
| 1 | todas | A | Aparato fora da grade (acima). | Regra de grade do HANDOFF v2 §1 e tabela por cena §2. |
| 2 | E7-1 | A | As duas molduras do determinante (turquesa na 1ª linha, laranja no menor 3×3) atravessam os números `−1 0 0`. | Moldura só em volta de elementos, com folga de 6 px; cofator por linha e coluna riscadas em tracejado fino, sem caixa sobre dígito. |
| 3 | E9-1 | A | `q₂ = −F₀ cos ωt/2m(ω₂² − ω²)` sem colchetes: lê-se (F₀cos ωt/2m)·(ω₂² − ω²), errado. | `q₂ = −F₀ cos ωt / [2m(ω₂² − ω²)]`, igual à proposta. |
| 4 | E9-1, E9-2 | A | Quando cos ωt < 0 a seta `F₀ cos ωt` desenha por cima da mola. Rótulo a ~60 px da seta; `ω = 7 rad/s` flutuando longe dos pontos; legenda `|x₁|`, `|x₂|` solta à direita (duas curvas laranja quase iguais, não dá para saber qual é qual). | Seta numa faixa 0,6 u acima da bola 2, fora da mola; rótulo colado; `ω = 7 rad/s` ao lado dos pontos; rótulo de cada curva na ponta da própria curva; curvas distinguidas também por traço (cheio × tracejado). |
| 5 | S1 | A | Fantasma de pêndulos dentro do cartão (≈ 12 % de opacidade): a camada Three.js do E9 vaza. | Limpar a camada de aparatos na troca de âncora; QA portão 16. |
| 6 | E6-1, E6-2 | A | Física do equilíbrio invertida: a mola de cima (segura as duas massas) aparece mais curta que a de baixo. As duas molas têm desenhos diferentes (espiral densa × zigue-zague). | Mola de cima 2,0 u e de baixo 1,5 u (L₀ = 1,0 u; esticamento 0,5 u e 1,0 u); um só modelo de mola em todo o vídeo. |
| 7 | E7-2 | B | `n = 1…4` invade a parede direita; mini massas minúsculas, sem rótulo, molas viram bolha. | Layout v2 (alvo 16 v2): rótulos fora da parede; mini massas com `E6 LENTO` / `E6 RÁPIDO`. |
| 8 | E10-2 | B | No cartão MEDIDO o `70,4` colide com o título; as barras estão quase invisíveis (azul-marinho). `8/3` solto. | Alvo 22 v2: barras violeta cheias, rótulos acima das barras, `8/3` ao lado da seta longa. |
| 9 | E10-3 | B | O selo `AMPLITUDE AMPLIADA` toca o `−` do O direito do CO₂ simétrico. | Selo no canto, folga ≥ 24 px. |
| 10 | E2-2 | B | Barras de energia brancas e chapadas; a de 6,4 mJ encosta no trilho da miniatura; rótulos a ~20 px do DADOS. | Barras na cor de energia do padrão, base mais alta, folga ≥ 24 px. |
| 11 | E4-1, E4-2 | B | Os dois painéis quase se tocam (x₁ termina em y = 685 px, o eixo de x₂ começa em 700); ~29 ciclos viram papel de parede; no E4-2 o `t` encosta na barra E₁. | Origens (−7, 0) e (−7, −1,5), amplitude ±0,5 u, `t` fora da área das barras. |
| 12 | E5-1, E5-2 | B | Plano de configuração com a trilha acumulada (rede de elipses translúcidas); `\| +4,4 cm` solto no E5-1, sem referência. | Só a cauda dos últimos ~1,5 período; o `+4,4 cm` vira chave entre os dois comprimentos, ligada aos pêndulos. |
| 13 | E8-1 | B | `F_T` só na ponta direita; `sen(nπ/2(N+1))` ambíguo. | `F_T` nas duas pontas; `sen[nπ/(2(N+1))]`. |
| 14 | H1 | B | Moléculas pequenas, metade de cima vazia; N₂ e O₂ quase idênticos; setas do CO₂ paradas desde 16 s, antes de ele "crescer". | Moléculas maiores e na grade (§2); setas só a partir do H.p2. |
| 15 | A1 | B | 33 s de tela parada na abertura (56–66 s, 71–82 s, 86–100 s). O QA aceita por exceção, mas é onde você mais perde o aluno. | Cada etiqueta acende no instante em que a voz a cita (já há gatilhos), com varredura suave da fileira. |
| 16 | H2 | C | A tangente cai no pico, onde a velocidade é ≈ 0: não ensina "velocidade". | Tangente no ponto de maior descida, com triângulo Δx/Δt. |
| 17 | E6-1 | C | Linha do DADOS encosta na borda do cartão (`s⁻²`). | Quebrar em duas linhas. |
| 18 | E6-2 | C | `−1/Φ` colide com o tracejado; `LENTO` encostava no bloco (alvo). | Alvo 14 v2. |
| 19 | E1 | C | Bom. Só alinhar trilhos e paredes à grade. | §2. |

## O "3D chapado"

Hoje o aparato é aro rosa + traço fino: lê-se como 2D, e cada cena desenha a mola de um jeito. Sem acrescentar efeito (nada de brilho, sombra, partícula), dá para ficar muito mais sólido:
- **Um kit único** para o vídeo todo: mola helicoidal de tubo fino com número fixo de voltas, passo proporcional ao comprimento (horizontal e vertical iguais); bloco `m` como caixa com espessura e chanfro (face frontal com o aro rosa); esfera de pêndulo com Lambert suave; parede e teto com espessura; fio como tubo.
- Câmera ortográfica fixa como já está (alinhamento medido de 0,58 px é ótimo); a grade vem do Manim por cima.
- Eixo da cena sempre no mesmo plano z = 0 da grade, para o desenho "sentar" nela.

## O que está bom (não mexer)

Conta inteira degrau a degrau, caneta, cores das grandezas, coluna em x = 0,6 sem estourar a margem, dinâmica correta (E1 meio da mola parado; E2 fecha em 1,571 s; E4 zero da envoltória em 17,7 s; E5 50 %; E9 zero em 10,94), selos honestos, S2 (pulso na cadeia) e a movimentação das molas verticais do E6-1. As emendas estão limpas.

## QA: o que faltou

O QA passou tudo porque nunca mediu o aparato nem as caixas de texto. O HANDOFF v2 acrescenta os portões 14 a 17 (grade do aparato, sobreposição por caixa, fantasma da camada 3D, contraste das barras).
