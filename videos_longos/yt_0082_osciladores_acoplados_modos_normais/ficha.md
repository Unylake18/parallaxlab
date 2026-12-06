Série pública: **FÍSICA II · EP. 10**

# DOIS OSCILADORES ACOPLADOS E MODOS NORMAIS

```
id: yt_0082
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II · Oscilações e Ondas
bloco: 2.3 Osciladores acoplados
modulo: 2.3-T1 (teoria)
referencia: Moysés vol. 2 cap. 4 §4.6 (p. 88–94); Sears vol. 2 Exemplo 13.7 (p. 59–60); Feynman vol. 1 §48-7, §49-4, §49-5 (consulta)
3d_threejs: nenhuma (osciladores em linha são 2D; plano de configuração em Manim)
solido_3d: nenhum do arsenal Blender (sistema unidimensional)
valores: m = 0,50 kg; k = 8,0 N/m (paredes); κ = 12 N/m (meio); ω₁ = 4 rad/s (T₁ = 1,571 s); ω₂ = 8 rad/s (T₂ = 0,785 s); amplitudes 6 cm; prévia S2 com κ = 1,0 N/m
notação: q₁ = (x₁ + x₂)/2, q₂ = (x₁ − x₂)/2 (Moysés 4.6.7); κ = mola do meio (o Moysés usa k e K = k/m)
fala: referencia/referencia/fisica2_23t1_narracao_v1_1.md (118 gatilhos); âncoras estimadas a 3 p/s (ancoras.json)
```

## Estado

- Fase aberta: **preview silencioso v1** (960×540 / 15 fps + stills 1920×1080 só para QA). Sem voz, SRT, 1080p, master, entrega.
- Padrão Física II: já existente no repositório (`assets/fisica2/fundo.py`, seção no `docs/padrao_video_longo.md`); nada global criado.
- Kit: `k82.py` portado do k80 (yt_0080) sem a camada Three.js; bancada nova de duas massas e três molas desenhada em Manim (espiras em hélice com frente/costas, paredes hachuradas), integrador RK4 acoplado (h ≤ 1/240 s), painéis em t com cursor e rolagem, plano de configuração, painel ω×κ, mini-cartão no slot 4,3…7,5.
- Lotes (540p15, render final da rodada v1): PH 93 s · PA 139 s · PB1 391 s · PB2 466 s · PB3 405 s · PB4 422 s · PS 121 s (seco + real). Seco: FLASH 0, FadeIn de linha 0, borda 0, sobreposição 0 em todos; 118/118 gatilhos (maior atraso +0,40 s).
- Montagem v1: renders/v1/yt_0082_preview_v1_540p15.mp4 (18:31,73; estimativa 18:32,31); emendas 0 px (6/6).
- QA v1: 12/12 portões (renders/v1/qa/portoes_v1.txt); 25/25 comparações still 1080p × alvo (renders/v1/qa/comparacao, prancha_alvos.jpg); tela parada 11,5 % (5 trechos ≥ 6 s, todos com razão).
- Desvios registrados: mini-cartão fica do ✓ até o fim da âncora (o alvo 14/17 o mostra no instante da última linha); TRAVA SOLTA rola para fora do painel no fim do B1-4 (o painel rola, regra do §0.2.4); "rad/s" do painel ω×κ escrito como "(rad/s)" ao lado do ω (o alvo o punha fora da borda).

## Estado v2 (03/12/2026)

- Rodada de acabamento (handoff v2): preview 960×540 / 15 fps em `renders/v2/yt_0082_preview_v2_540p15.mp4` (18:31,73, 16676 quadros); stills 1920×1080 só para QA. Sem voz, SRT, 1080p, master, entrega, commit.
- Mudanças: molas uniformes (passo ≥ 14 px), blocos com tampa clara e borda rosa, DCL ampliado no B1-2/B1-3 (par ação–reação com o mesmo comprimento), chaves T₁/T₂ crista a crista e janela q congelada no B2-4, três linhas com "+" e "=" e números no B4-2/B4-3, rótulos junto à ponta no B4-4, molécula maior com translação no B4-5, mola fraca em bobina e anéis girando no S2, pulso dos blocos no B1-1.
- QA v2: 12/12 portões, 118/118 gatilhos (maior atraso +0,40 s), 0 trechos ≥ 6 s parados, Q-SOMA, Q-ESPIRA, Q-PAR 0 px, emendas 6/6. Pranchas em `renders/v2/qa/pranchas/`.
- Pendente: painel x(t) 2 s sem rolar (§2.9) e selo "x₂" nas pontas.

## Estado final (03/12/2026)

- Handoff final aplicado: 7 microcorreções (B1-3, B2-4, B4-2, B4-3, B4-4, B4-5, S2), voz ElevenLabs v4 (`audio/narracao_v1.wav`, 17:26,40), sync por âncoras (118/118, maior atraso +0,13 s), 1080p30 CRF 14.
- Master: `renders/final/yt_0082_master_1080p30.mp4` (1046,40 s, `crf=14.0`); legenda separada `renders/final/yt_0082_legenda.srt`.
- Entrega: `entregas/` por `videos/entregar.py yt_0082`. Sem capa, sem limpar_rastro, sem commit.
