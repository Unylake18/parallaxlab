# Avaliação do preview v1 · Física II · EP. 03 (yt_0075) · Pêndulos

Veredito: o vídeo ainda NÃO está pronto para a voz. A matemática e a ordem didática estão certas (92/92 gatilhos dentro de −0,14…−0,18 s, 18 500 quadros = 20:33), mas o preview precisa de uma rodada v2 de tela. A narração pode seguir ao refino Gemini/GPT em paralelo.

## Problemas de tela (vídeo)
1. Telas vazias além de 0,5 s: início dos lotes (PH, PA, PB1…PB5, PS) sem título nem aparato; B4-1 ~9 s, B4-4 ~8 s, S1 ~10,5 s, B3-3 ~4,25 s. Regra: palco novo no 1º gatilho.
2. H1: resto de fio (stub) a partir de t ≈ 14 s.
3. B2-2: falta o marcador que liga o pêndulo à cossenoide θ–t; B2-3 deixa a onda do lote anterior na tela.
4. T. rex (B4-4): perna solta e pernas sobrepostas; trocar por oscilação de perna (±40°) com corpo único; rótulos colidem durante o balanço.
5. Fantasma do pêndulo (B3-2) com esfera 3D translúcida e artefato: usar anel e fio tracejados.
6. Arco τ da torção cruza o fio (B5-1).
7. Texto miúdo (7–11 px) em legendas e eixos: mínimo 15 px (rótulos de eixo 16–18 px).
8. Alinhamento: objetos 3D e eixos fora da retícula (1 u = 120 px). Regra v2: origens dos eixos, pivôs e réguas em u inteiros.

## Correções já refletidas nos quadros-alvo v2
Grade inteira (PX,PY = −3, 3), θ pequeno com rótulo fora do fio, decomposição de forças com retângulo tracejado, F_T no meio da seta, 12 com MHS × REAL na mesma vertical, 14 com ticks de 15° e legenda legível, 16/17 pivôs em inteiros, fantasma em anel, T. rex novo em Three.js (corpo contínuo, passada ±40,2°, Δx = pé a pé = 5,16 u = 2L·sen α).
