Série pública: **FÍSICA II · EP. 14**
# PULSOS E ONDAS PROGRESSIVAS

```
id: yt_0086
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.4 Ondas mecânicas
modulo: 2.4-T1 (teoria)
referencia: Moysés vol. 2 §5.1–5.2 (p. 98–103), cap. 5 Problemas 2(a) e 3 (p. 120); Sears vol. 2 §15.1, §15.2, §15.4 (1º método, Ex. 15.3), Q15.2; Feynman vol. 1 §47-1 (consulta)
3d_threejs: slinky (B2-1): pulso transversal e longitudinal na mesma mola, câmera 3/4 parada — threejs/slinky/cena.html, timeline.json
solido_3d: nenhum do arsenal Blender (slinky modelado em Three.js na unidade)
valores: corda F_T = 2,0 N, μ = 2,0 kg/m (v = 1,0 m/s); corda 2 F_T = 8,0 N (v = 2,0 m/s); corda 3 μ = 8,0 kg/m (v = 0,50 m/s); pulso A = 0,15 m, b = 0,30 m
fala: referencia/referencia/fisica2_24t1_narracao_v2.md (99 gatilhos, 3.385 palavras); âncoras estimadas a 3 p/s (ancoras.json, 18:57,34)
kit: k86.py (cópia do k84) + p86b.py (helpers do p84) + p86.py (corda de contas viva, relógio físico com congelamento, fonte de pulsos da mão, cronômetro, painéis com grade e cursor, mini-cartão)
```

## Estado

- Fase aberta: **preview silencioso v1** (960×540 / 15 fps + stills 1920×1080 só para QA). Sem voz, SRT, 1080p, master, entrega.
- Padrão Física II: já existente no repositório (`assets/fisica2/fundo.py`); nada global criado. Corda de contas desenhada aqui (o yt_0084 tem corda vertical ampliada 3× com suportes; esta é a mesa vista de cima, 3 u/m nas duas direções). Kit Three.js copiado do yt_0083 (`r83.js` → `threejs/slinky/r86.js`).
- PB1 (B1-1…B1-4): seco 119 s · manim 709 s; QA limpo (flash 0, FadeIn 0, borda 0, sobreposição 0); alvos 07–10.
- PB3 (B3-1…B3-5): seco 255 s · manim 1080 s; QA limpo; alvos 13–18.
- PB4 (B4-1, B4-2): QA limpo; alvos 19–20 (re-render com marcas da corda de 20 m abaixo de ALTURA AMPLIADA).
- PB2 (B2-1, B2-2): slinky Three.js 960 (≈ 33 ms/quadro) e 1920 (≈ 47 ms/quadro); seco 45 s · manim 349 s; QA limpo; alvos 11–12.
- PH · PA · PS: QA limpo; alvos 01–06, 21, 22 (PH re-renderizado: seta v acima do rótulo 15 cm).
- Montagem v1 (04/12): `renders/v1/yt_0086_preview_v1_540p15.mp4` (18:57,33; estimativa 18:57,34); emendas 0 px (6/6); PB1 re-renderizado com o cabeçalho do R1 na emenda PA → PB1.
- QA v1 (`renders/v1/qa/portoes_v1.txt`): 11/12. Portão 7 falha por um trecho: fim do B2-2 (7,5 s parado com o sismograma completo). Trechos parados do B3-3 (até 15 s) estão dentro do congelamento pedido no B3-3.p2.
- 22 comparações still × alvo em `renders/v1/qa/comparacao/` + `prancha_alvos.jpg`; zip para o GPT em `renders/v1/yt_0086_preview_v1_zip_gpt.zip`.

### Preview v2 (04/12) — rodada de correções do `handoff_preview_v2` (alvos v3)
- Lotes re-renderizados: todos. Tempo de render (seco + manim): PB2 320 s (244) · PB4 446 s (350) · PB3 868 s (710) · PB1 654 s (537) · PH 185 s (120) · PA 138 s (123) · PS 129 s (107).
- Slinky (B2-1) refeito em planta oblíqua (X = x + 0,45 z, Y = y + 0,30 z): mesas na grade desenhadas pelo Manim, 44 espiras, pulsos de 0,20 m (transversal) e 0,25 m (longitudinal) a cada 2,4 s; custo ≈ 22 ms/quadro a 1920×1080 e ≈ 13 ms a 960×540.
- Montagem v2: `renders/v2/yt_0086_preview_v2_540p15.mp4` (18:57,33); emendas entre lotes 0 px (6/6). QA v2: 17/17 portões (`renders/v2/qa/portoes_v2.txt`; 1–12 do handoff v2 + 13 grade medida, 14 sobreposição em pixel, 15 conta inteira, 16 títulos, 17 recibo do 3D).
- Zip para o Kaio: `renders/v2/yt_0086_preview_v2_zip_kaio.zip` (fora de `entregas/`).
