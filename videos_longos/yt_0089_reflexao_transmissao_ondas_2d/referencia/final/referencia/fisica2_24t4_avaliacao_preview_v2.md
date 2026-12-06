# Avaliação do preview v2 · yt_0089 · FÍSICA II · EP. 17

Preview: `yt_0089_preview_v2_540p15.mp4` (18:00,2). Vi o vídeo em ~55 instantes (3D, todas as âncoras, loops do H1) e o still 1080p do B3-5 e do B2-4, e li o relatório do Claude Code.

## Veredito
**Quase pronto. Podemos seguir para o refino da narração.** Os 19 itens da avaliação v1 foram atendidos; o 3D saiu de "reprovado" para "bom". Sobram 10 microcorreções, que entram no HANDOFF FINAL junto com voz, 1080p e entrega (fluxo "quase pronto").

## Confirmado nos quadros (v1 → v2)
- Buracos na água: sumiram (altura 2×, água opaca). Cuba com a mesma moldura nas duas vistas, sem laje marrom nem "pés".
- Régua: o campo circular apaga em 0,6 s e a onda plana ocupa a cuba toda; sem elipses nas bordas.
- B3-5: o instantâneo dissolve no mapa de amplitude e as quatro linhas paradas caem sobre ele; pinos finos nas marcas.
- B2-2: `∝` certo; `F_mão v_y` só junto da mão; painel com janela fixa. B2-4 ganhou as três parcelas `y_i`, `y_r`, `y_t` (preenche o vazio e ensina). B2-5 e B2-6 sem tela parada (tela parada 1,1 %, antes 2,8 %).
- H1 com `5,0 cm` no incidente; B3-2, B3-3, B3-4, B1-2 e B2-1 sem rótulo atravessado.

## Microcorreções (para o HANDOFF FINAL)
1. **`EMENDA` fora do nó** em B2-1, B2-3 e B2-4: o rótulo está ~0,5 u à esquerda do nó (x 365 contra 480 no still do B2-4). Centralizar sob o nó.
2. **B3-5, mapa de amplitude sem legenda:** falta dizer o que claro e escuro significam. Legenda GEO: `CLARO = A ÁGUA SOBE E DESCE MUITO · ESCURO = FICA PARADA`. (O relatório diz "claro = nó"; o quadro mostra o contrário, claro = ventre: corrigir o texto do relatório/handoff.) As quatro linhas tracejadas ficam finas e pálidas sobre o mapa: engrossar para ~2,4 px a 80–90 % de branco; o anel âmbar do P quase some no bege (usar anel mais grosso com pílula escura atrás). As linhas-guia de `r₁`/`r₂` são longas e cruzam a água e a faixa marrom: encurtar (rótulo logo abaixo da cuba, fio só até o segmento).
3. **Câmera baixa (B3-1 668–690 s; B3-5 925–935 s):** a cuba fica no terço esquerdo, mais alta que o centro, com o terço de baixo vazio. Descer e ampliar para ocupar a moldura x −7,6…−0,8 (y −2,9…3,3), como a vista de cima.
4. **Zoom do B3-3 ilegível:** o círculo mostra só dois traços minúsculos. Desenhar o triângulo (λ, λ/sen θ, a parede) como no B3-4, com rótulos ≥ 14 px.
5. **Zoom do B3-4:** `λ₁`, `λ₂` e `12 cm` ficam com ~10 px; subir para ≥ 14 px (a 1080p) e afastar `λ₂` do tracejado vertical.
6. **B3-4, mini-cartão (885–915 s):** a linha `sen θ₂ = (0,15/0,30)…` termina a ~14 px do topo do cartão. Abrir 0,3 u (cartão 0,3 u mais baixo ou linha mais curta).
7. **S1:** os três mini-desenhos ainda têm ~240 px (25 % da largura) e o terceiro é dois pontos e dois tracejados, ilegível. Ampliar para ~440 px e usar no terceiro a mesma imagem do mapa de amplitude em miniatura.
8. **B2-4 (490 s), transição da linha de agrupamento:** os glifos do agrupamento nascem sobre a linha de cima (colisão de ~0,1 u durante a caneta). Abrir 0,15 u de fato (o `0,07` do v2 não bastou).
9. **H1:** a corda visível vai só de −2,3 a +2,3 u e o pulso nasce cortado na ponta esquerda (50–56 s). Estender a corda até a borda das setas (±6,5 u) ou manter o corte mas esmaecer a ponta.
10. **B2-2:** o painel ficou sem números (só marcas). Pôr `0 … 5 s` nas marcas, pequenos, para a janela fixa ter leitura.

## O que não mexer
Física, pés da reflexão e refração (0 px), pena e degraus, mini-cartão, 102 gatilhos, emendas a 0 px, cuba do Manim (B3-3/B3-4), CTA, o 3D no geral.

## Próximo passo
Narração v2 + `prompt_refino_narracao` para o Gemini/GPT; eu filtro frase a frase e entrego o HANDOFF FINAL (10 correções + voz + 1080p + entrega).
