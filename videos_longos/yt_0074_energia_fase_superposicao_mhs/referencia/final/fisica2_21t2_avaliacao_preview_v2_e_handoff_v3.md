# yt_0074 · FÍSICA II · EP. 02 — Avaliação do preview v2 e HANDOFF v3 (microcorreções, só preview 960×540 / 15 fps)

## 1. Veredito
**Preview v2 aprovado visualmente, com 7 microcorreções (v3).** Todas as correções do v1 entraram: origens e equilíbrios em cruzamentos (grade_v2: 0 fora), 99 folgas medidas sem violação, hélice agora com câmera oblíqua parada 3 s e a lateral sem tela parada, harmonógrafo limpo com papel só em x e caneta só em y, S2 com massa em fio e sem tela vazia, 5/5 emendas sem salto, 22:20. Conferi frame a frame H1, B1-2, B2-4 (808–856 s), B3-4 (1148–1200 s), Lissajous e harmonógrafo (1236–1290 s), CTA/S2 (1314–1336 s) e os 25 quadros nativos: concordo com os 18 portões do Claude Code. O que sobra é acabamento.
**Narração:** pode seguir para o refino Gemini/GPT já (a fala não muda com o v3). Voz, sincronização e 1080p só no HANDOFF FINAL, depois do refino.

## 2. Microcorreções do v3 (tempo no preview v2 → mudança → aceite)
M1. **Harmonógrafo (1266–1290 s):** a mesa é um retângulo escuro pesado e o papel saiu cinza-azulado. → mesa só em contorno fino (≈ 1,6 px, sem preenchimento ou com alfa ≤ 0,08) e papel claro translúcido como no alvo v2 (`quadros_alvo_v2/23_…`). Aceite: nenhum retângulo preenchido opaco.
M2. **Harmonógrafo, hastes laterais (1274–1282 s):** as duas hastes verticais da ponte que andam com o papel parecem uma 2ª guia de caneta. → remover as hastes (ou dar a elas a cor do trilho e sem cabeçote). Aceite: só UMA vertical no quadro, a guia da caneta em x = 0.
M3. **B3-4 e B3-5, rótulo "x" (1148–1210 s):** o "x" do eixo toca a parede da mola vertical (≈ 0 px). → deslocar o rótulo 0,3 u para dentro do eixo, folga ≥ 12 px. Aceite: medido em `sobreposicao`.
M4. **B2-4, linhas de legenda (827–850 s):** "DE FRENTE: CÍRCULO · DE LADO: COSSENO" e "UMA VOLTA DO PONTEIRO = UM PERÍODO" estão ≈ 15 px. → ≥ 20 px, mesma cor e posição.
M5. **B3-3, triângulo de fasores:** pequeno e solto (≈ 80 px). → ×1,5 com a base no eixo horizontal em cruzamento. Aceite: lados ≥ 120 px.
M6. **Metade de baixo vazia (B1-3 ≈ 284–340 s e B1-6):** bancada e barras ocupam só o terço superior. → descer o conjunto 1 u (equilíbrio em x inteiro mantido), sem mexer nas contas. Aceite: nenhuma folga < 12 px após o deslocamento.
M7. **Estáticas > 8 s (paradas_v2):** 56, 141,5, 153,6, 173,3, 290,3, 585,5, 600, 622,4, 638, 652,7 e 1316,7 s (esta é o CTA, ok). Não é portão: só confirmar que a fala do trecho (narração v1.1) cobre o que está na tela; nenhuma tela vazia.

## 3. O que NÃO mexer
Hélice (câmera, parada, parede), H1, S2, cartão ENSINO MÉDIO/✓, cores, caneta, ordem PH → PA → PB1 → PB2 → PB3 → PS, alinhamento 3D × Manim ≤ 2 px (hélice 1,21 px, harmonógrafo 1,38 px).

## 4. Entrega do v3
Re-renderizar só PB1 (M6), PB2 (M4), PB3 (M1, M2, M3, M5) e remontar. Relatório curto: antes/depois das 7 itens, folgas medidas, alinhamento 3D reconferido (M1/M2 mexem no harmonógrafo). Parar no preview; sem voz, SRT, 1080p ou entrega.
