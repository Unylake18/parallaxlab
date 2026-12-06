Série pública: **FÍSICA II · EP. 11**

# BATIMENTO COMO TROCA DE ENERGIA

```
id: yt_0083
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II · Oscilações e Ondas
bloco: 2.3 Osciladores acoplados
modulo: 2.3-T2 (teoria)
referencia: Moysés vol. 2 cap. 4 §4.6 (p. 88–94, em especial (4.6.18)–(4.6.24) e p. 91–92); Sears vol. 2 §16.7 (batimentos); Feynman vol. 1 §48-7 e §49-4 (consulta)
3d_threejs: pêndulo de Wilberforce no B4-3 (sobe-desce ↔ giro; dois modos em hélice) — threejs/cena.html, timeline.json
solido_3d: nenhum do arsenal Blender (mola helicoidal com massa e braços, geometria nova)
valores: m = 0,50 kg; k = 8,0 N/m; κ = 1,0 N/m (mola do meio fraca); A = 6 cm; ω₁ = 4,00 rad/s; ω₂ = √20 = 4,472 rad/s; ω̄ = 4,236 rad/s; Δω = 0,4721 rad/s; passagem π/Δω = 6,654 s; ida e volta 13,31 s; E = 16,2 mJ
fala: referencia/referencia/fisica2_23t2_narracao_v2.md (113 gatilhos); âncoras estimadas a 3 p/s (ancoras.json)
kit: k83.py / p83.py portados do k82 (yt_0082 · EP. 10)
```

## Estado

- Fase aberta: **preview silencioso v1** (960×540 / 15 fps + stills 1920×1080 só para QA). Sem voz, SRT, 1080p, master, entrega.
- Padrão Física II: já existente no repositório (`assets/fisica2/fundo.py`, seção no `docs/padrao_video_longo.md`); nada global criado.
- P3D (Wilberforce, Three.js): RK4 h = 1/240 s; giro máximo 243,1° em 6,69 s; sobe-desce volta a 99,96 % em 13,3 s; 511 + 301 quadros a 960×540 (10–20 ms/quadro) e 1920×1080 (≈ 34 ms/quadro); massa projetada em (528, 528) px (0 px de desvio).
- PH · PA · PB1 · PB2 · PB3 · PB4 · PS: render 540p15 (seco + real) por lote em `log_*.txt` / `rl_*.txt`; seco com FLASH 0, FadeIn de linha 0, borda 0, sobreposição 0 em todos.
- Montagem v1: `renders/v1/yt_0083_preview_v1_540p15.mp4` (19:40,67; estimativa 19:40,85); emendas 0 px (6/6).
- Render final (540p15, seco + manim): PH 130 s · PA 191 s · PB1 711 s · PB2 342 s · PB3 643 s · PB4 351 s · PS 172 s.
- QA v1 (03/12): `renders/v1/qa/portoes_v1.txt` — 12/13 portões passam; o 12 (tamanhos) falha só por textos pequenos fixados no handoff/alvos (E A VOLTA 12 px, (COMPRIMENTOS) e SIMULAÇÃO 13,7 px, cartão ENSINO MÉDIO 13,7 px, mini-cartão 14,2 px). Tela parada 10,5 % (11 trechos ≥ 4 s, nenhum ≥ 6 s antes da última linha). 24/24 comparações still 1080p × alvo (`renders/v1/qa/comparacao`, `prancha_alvos.jpg`).
