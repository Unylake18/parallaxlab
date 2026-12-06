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

- **Final (03/12): voz, sync, 1080p30 e master prontos; entrega em `entregas/`.** Handoff final: 22 correções do preview v2 + voz ElevenLabs v4 (voz `qw7jgPZWOKrl10GsjQ82`) + alinhamento forçado + render 1080p nativo + master.
- Voz: `audio/narracao_final.wav` (= `narracao_v3.wav`, 19:46,48, mono 44,1 kHz, uma tomada contínua); tomada curta de teste de "milijoules", "milivatts", "Wilberforce", "ômega", "pi" conferida por transcrição.
- Sync: `alinhamento_palavras.json` (3.722 palavras alinhadas), `ancoras.json` pela voz real; 113/113 gatilhos, maior atraso +0,07 s.
- Render: 1080p30 por lote (`media1080_*`); Three.js 1920×1080 a 30 fps (≈ 22–25 ms/quadro); master `renders/final/yt_0083_master_1080p30.mp4` (H.264 yuv420p CRF 14,0 + AAC), 35.594 quadros = 1186,47 s; legenda `legenda.srt` (328 blocos).
- QA (`renders/v3/qa/portoes_v3.txt`): 17 de 19 portões passam; 14 (aproveitamento 6 × 3 u, colunas esquerda e centro) e 15 (palco nasce: P₂(t) do B3-1 nasce em zero) falham, ver o relatório.
- Wilberforce: massa duplicada era o `Wil3D` trocando `ImageMobject` a cada quadro (o quadro 0 ficava parado no render em vídeo); agora um único `ImageMobject` com `pixel_array` trocado; arco de 1,4 u sem cabeça, atrás da mola; eixo 0,43 u acima das legendas; painel de E(t) no canto.
- Divergência de física registrada: o alvo 21c pede "modo 1 só sobe e desce / modo 2 só gira"; os modos normais são hélices e a narração diz "duas hélices": feitos como hélices.
