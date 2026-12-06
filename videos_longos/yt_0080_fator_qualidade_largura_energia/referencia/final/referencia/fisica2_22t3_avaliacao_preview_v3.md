# yt_0080 · avaliação do preview v3 (2026-12-02)
Veredito: o visual está quase pronto. Faltam 8 microcorreções (abaixo), que entram no HANDOFF FINAL junto com voz, sync, 1080p e entrega. Antes da voz, falta o refino Gemini/GPT da narração v1.2 (regra do fluxo).

Portões: 13/13 (o de movimento passa pela política do v3: 16,6 % parado, 11 trechos ≥ 4 s, todos com razão: conta no fim da âncora, gráfico pronto ou CTA). Resolvido da v2: V do 3D fora do cartão, valores do eixo b na frente, lado com b 0,1–1,0, ω₋/ω₊ do ar, ≈ órfãos, MOTOR do B3-1, ponto órfão do B4-3, cartões do B4-4 dentro da borda, Δω do B2-3 em legenda colorida, curvas do A1 rotuladas, H1 sem "NO RITMO" repetido.

## Microcorreções finais (cada uma com aceite)
1. **B4-2 de lado, sobreposição real:** `b = 0,40 (água)` (x ≈ 590–765, y ≈ 620) está **em cima** de `CRISTA ∝ 1/b` (x ≈ 670–850, y ≈ 638), durante toda a vista. Mover `CRISTA ∝ 1/b` para o vazio à direita (x ≈ 880, y ≈ 700) ou subir o rótulo da água ≥ 0,4 u. Aceite: nenhum texto sobre outro texto, medido por pixel nos stills 22 e nos quadros de 955 s.
2. **B4-2 de lado, `b = 1,12`:** o rótulo do marcador flutua 0,4 u acima do ponto (825,793 vs 790,842). Colar ao ponto (≤ 0,3 u) e acompanhar o ponto enquanto ele anda.
3. **B4-2 de frente, eixos coincidentes:** com elevação de 32° o eixo ⟨P⟩ (altura 3 u) e o eixo b (profundidade, 5 u) caem quase na mesma vertical na tela (x = 240 px), e o `⟨P⟩` e o `b` ficam no topo da mesma linha. Separar: girar o azimute 12° (profundidade desloca para a direita; o eixo b vira uma diagonal com os ticks) **ou** desenhar os ticks de b numa régua vertical à direita (x ≈ 1000 px) e deixar ⟨P⟩ sozinho à esquerda, com o rótulo `⟨P⟩` e a marca `0,80 W`. Manter alinhamento 3D × Manim ≤ 2 px.
4. **B4-2 giro (950 s):** durante a transição de câmera, o rótulo `b = 0,11 · ⟨P⟩ = 0,73 W` fica parado e sobre o rótulo `⟨P⟩`. Esconder os rótulos do marcador durante o giro (fade 0,3 s antes, volta 0,3 s depois da parada), ou prendê-los ao ponto pelo `timeline.json` a cada quadro.
5. **A1 (04):** `MAIS ATRITO` aponta para a curva mais baixa por um fio que cruza a curva do meio, e a do meio fica sem nome. Rotular as três por fios que não cruzam outra curva: `MENOS ATRITO` (alta), `ATRITO MÉDIO` ou `MAIS ATRITO` (meio) e, só se a fala nomear, a baixa (`MUITO ATRITO`). O gráfico fica no quadrante esquerdo com o lado direito vazio: dar uma segunda função ao espaço só se o roteiro mandar; senão, centralizar o gráfico no eixo x = 0 como na v2 (o vazio simétrico lê melhor que o assimétrico).
6. **B4-4 (25):** as pequenas formas de onda dos cartões encostam no rótulo de baixo (`OSCILA ALGUMAS VEZES`, `TOCA MILHARES DE VOLTAS`) e são minúsculas (≈ 40 px de altura). Aumentar a área da onda para ≥ 0,7 u de altura, ≥ 0,25 u de folga do rótulo.
7. **B2-1 (12):** a seta dupla de Δω mede ≈ 45 px; aumentar a cabeça das setas (≥ 8 px) e o traço (≥ 2 px) para ler em celular; `ω₀` não pode ficar colado ao pontilhado (≥ 0,15 u).
8. **Tela parada:** os trechos 485→490, 500→505, 605→614, 989→1020 são fim de conta ou gráfico pronto. Sem novo efeito; só conferir que, na voz real, a caneta ocupa a âncora (o sync cuida).

## Não mexer
Matemática, valores, gatilhos, 3D de cima (aprovado: V fora do cartão, marcador à esquerda do eixo), B2-2, B2-3, B3-1…B3-4, B4-1, B4-3, S1, S2, H1.
