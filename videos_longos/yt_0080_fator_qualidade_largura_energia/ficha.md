Série pública: **FÍSICA II · EP. 08**

# FATOR DE QUALIDADE, LARGURA E ENERGIA

```
id: yt_0080
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II · Oscilações e Ondas
bloco: 2.2 Oscilações amortecidas e forçadas
modulo: 2.2-T3 (teoria)
referencia: Moysés vol. 2 cap. 4 (§4.2(a), §4.4(b), §4.5); Sears vol. 2 cap. 13 (§13.7–13.8); Feynman vol. 1 §23-2, §24-1 (consulta). Livros só na descrição do YouTube
3d_threejs: cordilheira ⟨P⟩(ω, b) no B4-2 (ortográfica; frente, lado, cima); bancadas como camada Three.js ortográfica 2D do kit do EP. 07
solido_3d: nenhum do arsenal Blender (superfície de função nova, sem ficha correspondente)
valores: m = 0,50 kg; k = 20 N/m; ω₀ = 6,325 rad/s; água b = 0,40 kg/s (Q = 7,91); ar b = 0,10 kg/s (Q = 31,6); D = 0,5 cm no H1, 2 cm no corpo
fala: referencia/fisica2_22t3_narracao_v1_2.md (= proposta v1.2 §(b)); âncoras estimadas a 3 p/s (ancoras.json)
```

## Estado

- Fase aberta: **preview silencioso v1** (960×540 / 15 fps + stills 1920×1080 só para QA). Sem voz, SRT, 1080p, master, entrega.
- Padrão Física II: já existente no repositório (`assets/fisica2/fundo.py`, seção no `docs/padrao_video_longo.md`).
- Kit: portado do yt_0079 (k79 → k80), bancada com líquido na cor do meio (ÁGUA 35 %, AR 22 %), curso D por bancada, escala reduzida (S1).
- P3D: cordilheira em `threejs/cena.html` (função `cordilheira`, projeção ortográfica idêntica à de `k80_3d.proj_cord`); 3 paradas 1080p + sequência 540p; alinhamento 0,03 px; ~42 ms/quadro a 540p.
- Lotes (540p15, render final da rodada v1): PH 106 s · PA 104 s · PB1 ~11 min (re-render da entrada do B1-1 em curso) · PB2 329 s · PB3 511 s · PB4 415 s · PS 141 s. Seco: FLASH 0, FadeIn de linha 0, sobreposição 0 em todos; 120/120 gatilhos.
- Montagem v1: renders/v1/yt_0080_preview_v1_540p15.mp4 (19:13,27); emendas 0 px; Q-VAZIO 0 trechos > 0,5 s.
- Stills/comparações 1080p prontos para PH, PA, PB2, PB3, PB4, PS; faltam os do PB1 (06–11), a prancha geral e o qa80.py (portões).
- Desvio registrado: B3-2 e S1 com D = 0,5 cm (com 2 cm o ar teria 63 cm e atravessaria o cilindro).
- Rodada final v1 (02/12): varredura do motor (ponto de operação) nos painéis em ω e cursor t no B1-2 → tela parada 18,1 %; QA dos 13 portões: 11 passam, 1 (borda: fichas do B4-4 em x = −7,85 do handoff) e 7 (12 trechos ≥ 6 s, % dentro da meta) com ressalva. Preview 19:13,27; 27/27 comparações; zip em renders/v1/.
- **v2 (02/12):** cordilheira refeita (perfis opacos, teto 0,80 W, marcador em b, 3 vistas); PB4 (B4-1 legenda/minus, B4-3 escala única, B4-4 cartões dentro da borda), PB1 (B1-2 sem lembrete, B1-6 traço lento com ponta), PB2 (seta dupla, rótulos presos, \text em MathTex, envoltória), PB3 (reservatório, A(0), tabela em caneta com marcador andando), PH (régua 10 cm), PA (sem ponto/RETOMADA, chama), PS (S1 cursor, S2 diapasão 5 Hz). Bancada deslocada 0,25 u (SUP_X = −7,15), disco do motor R = 0,36.
- QA v2: 12/13 portões passam (borda por tinta 0 px; gatilho máx +0,87 s); portão 7 falha: 19,7 % parado, 18 trechos ≥ 4 s (B1-6 final, B2-1/2/3 inteiros, B3-3 tempo, CTA). Preview: renders/v2/yt_0080_preview_v2_540p15.mp4 (19:13,27).
- **v3 (02/12):** microcorreções do handoff v3. Cordilheira: eixo b com valores na frente, lado com b 0,1…1,0 (escala de profundidade), de cima com V cortado em b = 1,55, marcador violeta-claro em b, rótulos por fio. 2D: H1 (NO RITMO único), A1 (rótulos e gráfico à esquerda), B2-1 (seta dupla abaixo do eixo), B2-2/2-3/S1 (sem ≈, 6,225/6,425, legenda colorida), B3-1/B3-3, B4-3 (fios, sem ponto), B4-4 (cartões +0,3 u). Ritmo: caneta preenche a âncora (rmax 2,5), 5 % fora desliza em câmera lenta.
- QA v3: 13/13 portões; 11 trechos ≥ 4 s listados com razão em renders/v3/qa/tela_parada_v3.txt (16,6 % informativo). Preview: renders/v3/yt_0080_preview_v3_540p15.mp4 (19:13,27).

- **FINAL (03/12):** voz ElevenLabs v4 (voz qw7jgPZWOKrl10GsjQ82), 1216,98 s; sync real por alinhamento forçado (atraso de gatilho ≤ 0,2 s); master 1080p30 CRF 14.0 em 1216,98 s (vídeo 1216,92 s); legenda.srt 327 blocos; entregue em entregas/Física II - EP 08 - Fator de qualidade, largura e energia - 0080. Capa não feita.
