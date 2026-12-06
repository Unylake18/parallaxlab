Série pública: **FÍSICA II · EP. 09**

# EXERCÍCIOS DO MÓDULO: OSCILAÇÕES AMORTECIDAS E FORÇADAS

```
id: yt_0081
formato: longo_horizontal
natureza: exercicios_integradores
disciplina: Física II · Oscilações e Ondas
bloco: 2.2 Oscilações amortecidas e forçadas
modulo: 2.2-E1 (exercícios integradores)
referencia: Moysés vol. 2 cap. 4, problemas 1–13; Sears vol. 2 cap. 13, 13.59–13.63, Testes 13.7–13.8, Q13.19; Feynman vol. 1 §23-2, §24-1 (consulta). Livros só na descrição, nunca na tela nem na fala.
3d_threejs: camada ortográfica por quadro dos aparatos (diapasões, bancadas, cubo no mel, mão e mola, gotinha, piso, prédio, pêndulos acoplados, martelinho); nenhuma cena com câmera
solido_3d: nenhum do arsenal Blender (primitivas simples)
fala: referencia/fisica2_22e1_narracao_v1_1.md (= proposta v1.1 §(b)); âncoras estimadas a 3 p/s (ancoras.json): 28 âncoras, 197 gatilhos, 5.961 palavras, 33:21,02
```

## Convenções registradas
- Moysés usa γ_Moysés = b/m; na tela γ = b/2m. No P.13 a letra b do coeficiente do seno vira S (e C para o do cosseno).
- Números só de desenho (não aparecem): Q₁ = 5 no E3-1; ω₀ = 2π e β = ω₀ no E10; ω = 18 rad/s no E11-1 (com rótulo GEO).

## Estado

- Fase aberta: **preview silencioso v1** (960×540 / 15 fps + stills 1920×1080 só para QA). Sem voz, SRT, 1080p, master, entrega.
- Padrão Física II: já existente no repositório (`assets/fisica2/fundo.py`, seção no `docs/padrao_video_longo.md`).
- Kit: portado do yt_0080 (k80 → k81, u80 → u81, k80_3d → k81_3d, render_lote/ped3d/r80.js); marcação dos alvos («C|tex», ‹TEXTO›) convertida direto em MathTex com `\color` no LaTeX (cada símbolo na sua cor, também no expoente); coluna com rolagem na 9ª sublinha; cartão DADOS.
- P3D: `threejs/cena.html` com primitivas diapasao, bancada_a (+ amortecedor, hachura, hpar), martelo, recipiente (mel), mao, gota, predio, pendulos; alinhamento medido 0,000 px (align81.py); ~39 ms/quadro a 540p.
- Lotes (540p15, render final v1; seco · 3D · Manim): PH 141 s · PA 335 s · PE1 1020 s · PE2 1103 s · PE3 1235 s · PE4 1073 s · PS 206 s. Seco de todos: FLASH 0, FadeIn de linha 0, borda 0, sobreposição 0.
- Montagem v1: renders/v1/yt_0081_preview_v1_540p15.mp4 (30.022 quadros = 33:21,47); emendas 6/6 sem deslocamento; Q-VAZIO 0.
- QA (qa81.py): 13/13 portões; tela parada 13,2 %, único trecho ≥ 6 s é o CTA sozinho (exceção do handoff); 28/28 comparações em renders/v1/qa/comparacao + prancha_alvos.jpg.
- Desvios registrados: E6-2 o arrasto −bv DIMINUI até empatar (v₀ = 6 cm/s > v_T = 1,21 cm/s; o handoff dizia "cresce"); E8 em câmera lenta ×0,25 com selo (meio período de 0,31 s); mão do E9 0,2 u abaixo (y = 2,5) para não invadir o cabeçalho; E3-2 leituras 1,33/0,33 ao lado das verticais.

## Estado · rodada 2 (preview v2, handoff v2)
- Fase aberta: preview silencioso v2 (960×540 / 15 fps + stills 1080p só para QA). v1 preservado em `renders/v1/` (lotes em `renders/v1/lotes/`).
- Alvos v2 (`referencia/quadros_alvo_v2/`) seguidos: origens e escalas em cruzamentos inteiros, bobina única (raio 0,28 · 0,2 · 0,26), bloco/cubo de 1 u, bancada padrão (parede x = −7, piso com hachura, amortecedor de 2 u), legendas no lugar de rótulos flutuantes, F azul/x laranja/v violeta no E11-1, rolagem da coluna por grupo de equação, DADOS alinhado (x −7…0, y −3,5…−2,5).
- Ritmo: coluna escrita no ritmo da fala do gatilho (154/157 gatilhos em ±25 %); gestos de espera (rato puxado, bloco do atrito seco, setas do cubo, eixos com calma); curva do E4-2 só no E4-2.6 e a do E12-1 só no E12-1.2.
- Render v2 (540p15; seco · 3D · Manim): PH 138 s · PA 219 s · PE1 892 s · PE2 833 s · PE3 1059 s · PE4 951 s · PS 184 s. Montagem: renders/v2/yt_0081_preview_v2_540p15.mp4 (30.022 quadros = 33:21,47).
- QA v2 (qa81.py): 17/17 portões; tela parada 10,9 % (único trecho ≥ 8 s é o CTA, exceção do handoff; maior outro 7,7 s no H2); 28/28 comparações em renders/v2/qa/comparacao + prancha_alvos.jpg; alinhamento 3D 0,000 px.
- Desvios v2: E6-2 arrasto −bv diminui até empatar (v₀ > v_T) com mg = 0,4 u (não 1,0 u); mão do E9 com antebraço 0,34 u; prédio do E3-2 em x = −0,35 e 0,15 (o rótulo `u` ocupava −0,95); legenda do E5-2 em y = 2,95; label `0,215`/`Δf`/`440 Hz` do E12-2 deslocados ≤ 0,3 u para não tocar curva; E8 em câmera lenta ×0,25 (selo).

## Estado · final (handoff final) — ENTREGUE 03/12/2026
- Preview v3 (540p15, alvos v3): 17/19 portões no fechamento do preview; gatilho e tela parada ajustados no código depois (E3-1 com cartão de dados e ω₀ escalonados; título do E11-1 em 0,5 s; título curto quando o 1º gatilho é logo no início).
- Voz v1.2 (ElevenLabs eleven_v4, voz qw7jgPZWOKrl10GsjQ82, 9 blocos): `audio/narracao_final.wav` = 2108,40 s (35:08; 64 s a menos que os 36:12 estimados). Amostra de 3 trechos conferida por STT (gama/ômega zero, 3,68 e 2,15, 439 hertz).
- Sincronia: 197 gatilhos, atrasos entre +0,00 e +0,10 s no render final; estouros 0; FLASH 0.
- Render final 1080p30 (CRF 14): PH 634 s · PA 1206 s · PE1 4565 s · PE2 4892 s · PE3 5292 s · PE4 (fila C) · PS; master `renders/yt_0081_master_final_1080p30.mp4` = 2108,40 s de vídeo (últimos 9 quadros do fecho cortados para igualar a voz) e de áudio, `crf=14.0`.
- QA final (`qa_final81.py` → `qa_final.log`): gatilhos, FLASH, debug, crf, Q-VAZIO (0), abaixo de −3,6 u (0), borda (0), duração, áudio (pico 0,924; sem silêncio > 1,2 s): tudo PASSOU.
- Entrega: `entregas/Física II - EP 09 - Exercícios do módulo oscilações amortecidas e forçadas - 0081/` (master, legenda .srt com 565 blocos, áudio, texto, manifesto). Sem capa; `limpar_rastro.py` não rodado.
- Armadilhas: MemoryError no 1080p quando outra sessão renderiza junto (fila com repetição `fila1080r.sh`); monitores de 30 min expiram: usar `until` + re-armar; qa_final precisa rodar sem `timeout` curto (decodifica 63 mil quadros).
