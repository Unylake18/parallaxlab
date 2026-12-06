# Avaliação do preview v1 · yt_0082 · FÍSICA II · EP. 10 · Dois osciladores acoplados e modos normais

Arquivo avaliado: `renders/v1/yt_0082_preview_v1_zip_gpt.zip` (540p/15 fps, 18:31,7; 118 gatilhos; 25 stills em 1080p; pranchas de ±0,5 s nas emendas e nos trechos de movimento).

## Veredito

**Ainda não está pronto para a narração/voz.** A física, a conta, a ordem das âncoras e os 118 gatilhos estão certos, e os 12 portões automáticos passaram. Mas o desenho precisa de uma rodada v2 de acabamento, como você pediu: aproveitar a tela (hoje 35–45 % da altura está vazia em várias cenas), tirar sobreposições, e fazer a animação ensinar em vez de ficar parada. Com a v2 aprovada, o refino da narração segue e depois vem o HANDOFF FINAL (voz + 1080p + entrega).

Sobre "o 3D": este vídeo não tem cena Three.js (decisão da proposta: `3d_threejs: nenhuma`). O que você viu como "3D" é a bancada (blocos e molas desenhados em 2D com sombra). As correções abaixo valem para ela e para os painéis.

## O que está certo (não mexer)

- Física e números: ω₁ = 4, ω₂ = 8 rad/s, T₁ ≈ 1,57 s, T₂ ≈ 0,785 s, x₁ = 4cos4t + 2cos8t, x₂ = 4cos4t − 2cos8t, parábola q₂ = q₁²/4 − 2, Ar₂ com f ≈ 8,0×10¹¹ Hz.
- Retícula, origens inteiras, paleta (x₁ âmbar, x₂ marrom, q laranja, ẍ verde, k/κ azul-claro, m rosa, t branco), unidades em romano, título do canto.
- Escada da conta completa (ω₂: √((k+2κ)/m) → √((8,0+2·12)/0,50) → √(32/0,50) → √64 → 8 rad/s).
- Ordem e tempo das âncoras; caneta glifo a glifo; curvas nascem do cursor; nenhum papel vazio > 0,5 s.

## Problemas encontrados (do mais pesado ao mais leve)

### A. Tela parada e vazia (didática + animação)
1. **B1-2 (186–200 s, 13,5 s)** e **B1-3 (242–250 s e 269–279 s, 7,5 s e 10,5 s)**: bancada congelada com as duas setas pequenas; 45 % inferior vazio. É o trecho em que a voz explica a mola do meio e a 3ª lei, justamente onde a imagem deveria trabalhar.
2. **B4-5 (983–990 s, 6,3 s)**: molécula Ar–Ar pequena, parada, com 55 % da tela vazia; as setas de translação/oposição são minúsculas.
3. **S2 (1083–1093 s, 10,1 s)**: só o CTA com anéis quase imperceptíveis, e a "mola fraca" desenhada como arco chato, num estilo diferente da bobina do resto.
4. **B4-2/B4-3 (851–929 s)**: bancada em 3 linhas apertadas, setas de modo de ≈ 40 px, sem "+" e "=" entre as linhas, 40 % inferior vazio.

### B. Sobreposições e colisões
5. **B2-4 (≈ 520–566 s)**: a janela de x(t) rola, mas as chaves de T₁ e T₂ ficam paradas e **não ficam de crista a crista** (a de T₁ começa no meio de uma subida; a de T₂ encosta no eixo do painel). O rótulo "T₂ ≈ 0,785 s" encosta na curva de q₁ no painel de cima. Ou a chave rola junto com a curva, ou ela nasce já na posição em que as cristas estão e a rolagem para.
6. **B4-4**: rótulos "q₁ (1, 1)" e "q₂ (1, −1)" longe das setas a que se referem (≈ 200 px).
7. **B1-4 (trava de √40)** e **B3-x**: setas e valores próximos da mola ficam colados no limite de 12 px de separação em 2 instantes (conferir com `qa82.py`, regra Q-SOBRE-SETA ≥ 12 px).

### C. Desenho/acabamento
8. Molas com laços "cacheados": passo irregular; mola comprimida vira mancha densa (B2-1, B3-3). Passo mínimo de 14 px, espiras uniformes, nunca mais de 12 espiras por mola de 2,3 u.
9. Blocos chapados: sem a leve tampa/sombra do bloco da Física II (o padrão do T1 massa–mola) e a borda rosa fina demais no 540p.
10. x₂ (#B8692E) tem pouco contraste sobre o fundo azul: usar #C97A3A só se mantiver a diferença para x₁; senão engrossar para 3,5 px e pôr o selo "x₂" nas duas pontas.
11. Painel x(t) com janela rolante: o instante inicial (6 cm / 2 cm) some logo; a curva começa no meio da fase. Primeiros 2 s sem rolar (curva nasce da esquerda), depois rola.
12. A legenda "SETAS: 1 u = 0,3 N" flutua no vazio; deve ficar junto das setas.

## Correções da v2 (o que o Claude Code deve fazer; detalhe no HANDOFF v2)

| # | Cena | Correção |
|---|------|----------|
| 1 | B1-2 | Diagrama de corpo livre AMPLIADO embaixo (bloco m grande, y ≈ −1,5, com −kx₁ e +κ(x₂−x₁) em escala 1 u = 0,15 N e rótulos), nascendo junto com cada gatilho; a bancada em cima solta e o bloco 1 desliza até o instante x₁ = 3 cm, x₂ = 6 cm quando a fala chega nele |
| 2 | B1-3 | Mesmo DCL do bloco 2 ao lado do DCL do bloco 1 (par ação-reação alinhados, mesma escala); no trecho final (sistema escrito) a bancada solta e oscila uma volta, com as setas acompanhando |
| 3 | B2-4 | Chaves de T₁ e T₂ de crista a crista, fixas no instante em que a rolagem para; rótulo T₂ fora da curva |
| 4 | B4-2/B4-3 | 3 linhas mantendo os pisos inteiros 1 / −1 / −3, com "+" e "=" entre as linhas (em x = 0,3, y = 0 e y = −2), rótulo numérico "4 cm", "2 cm", "6 cm" ao lado de cada seta |
| 5 | B4-4 | Rótulos q₁(1, 1) e q₂(1, −1) junto à ponta de cada seta |
| 6 | B4-5 | Molécula maior (átomos de raio 0,55 u), setas de 1,0 u; translação já começa no 1º segundo (átomos andam juntos desde o início); depois a vibração |
| 7 | S2 | Mola fraca em bobina (mesmo estilo), κ = 1,0 N/m legível; CTA com anéis girando visivelmente |
| 8 | Todas | Molas uniformes, bloco com tampa/sombra do T1 (acabamento), legenda de escala junto das setas, x₂ mais legível |

## Medições (script)

- Parados ≥ 6 s: 5 trechos (186,3–199,8; 242,5–250,0; 268,7–279,3; 983,5–989,8; 1082,7–1092,8), 48,0 s no total ≈ 4,3 % do vídeo. Nenhum conta como erro pelo QA, mas todos são trechos de fala longa onde a imagem deveria agir.
- Saltos entre âncoras: nenhum acima do limiar; emendas sem sobreposição.
- Grade: todas as origens em cruzamentos inteiros (grade_v1 sem divergência).
