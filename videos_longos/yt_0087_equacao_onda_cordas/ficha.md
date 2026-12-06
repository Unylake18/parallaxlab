Série pública: **FÍSICA II · EP. 15**
# EQUAÇÃO DE ONDA EM CORDAS
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.4 Ondas mecânicas
modulo: 2.4-T2 (teoria)
referencia: Moysés vol. 2 §5.2(b)(c), §5.3(a)(b) (p. 100–106); Sears vol. 2 §15.2–15.4 (Ex. 15.2 e 15.3); Feynman vol. 1 §47-4 (consulta)
3d_threejs: nenhum (terreno em cascata oblíqua, Manim)
solido_3d: nenhum do arsenal Blender (geometria nova simples: campo de altura)
valores: corda F_T = 2,0 N (e 8,0 N), μ = 2,0 kg/m, v = 1,0 m/s (2,0 m/s); mão f = 0,50 Hz, A = 5,0 cm, T = 2,0 s, ω = π rad/s, λ = 2,0 m, k = π rad/m; vista de cima, mesa lisa

Números `yt_0087` / EP. 15 provisórios (handoff v2 do preview, 2026-12-03). Kit: `k87.py` + `p87b.py` (cópia do k86/p86b do
yt_0086, que veio do k84) e `p87.py` (aparato novo: corda de contas, pulso do gancho com janela triangular analítica, senoide
que nasce da mão, painéis, cartões). Three.js: `threejs/terreno/` (cena.html + r87.js copiado do r86) e `gerar3d.py`.

## Estado
- PH (H1) · render 102 s · QA ok: bico congelado em x = 0,000 m; a medida −8,00 / +4,00 / 0 nas rampas; alvo 01.
- PA (A1, R1) · render 75 s · QA ok; grava o relógio final da corda do R1 (qa_ped/PA_rel_fim.json) para o PB1 continuar a fase; alvos 02–04.
- PB1 (B1-1…B1-3, Three.js) · render 169 s (+ 243 estados 3D: 34 ms/quadro a 540p, 47 ms a 1080p) · QA ok; alvos 05–08.
- PB2 (B2-1…B2-5) · render 311 s · QA ok: período 2,000 s, λ 2,00 m (4,00 m a 8,0 N), frente sem degrau; alvos 09–13.
- PB3 (B3-1…B3-5) · render 266 s · QA ok; equação no slot do B3-4 ao B4-3; alvos 14–18.
- PB4 (B4-1…B4-4) · render 191 s · QA ok: pulso a 1,000 m/s; alvos 19–22.
- PB5 (B5-1) · render 229 s · QA ok: metades de 2,83 cm, separação total em 0,35 s (bicos se separam em b/v = 0,30 s; as quinas arredondadas pela janela de ±5 cm terminam de se descolar em 0,30 + 0,05); alvo 23.
- PS (S1, S2) · render 90 s · QA ok; alvos 24–25.
- Montagem v1: 17:03,33 (15 350 quadros 960×540/15 fps), 12/12 portões (renders/v1/qa/portoes_v1.txt). Sem voz/1080p (fase de preview).

### Rodada 2 · preview v2 (handoff v3, 2026-12-04)
- Terreno: Three.js descartado (`threejs/terreno_v1_descartado/`); B1-1/B1-2 viram cascata oblíqua no Manim (`Cascata` em `p87.py`, origem (−7,0; −2,5)).
- Layout: palco de corda em y = 0 e 20 u/m (A1-retomada, B4-1…B4-3), coluna com passo 1,0 (B4-3: 0,8), B3-5 e B5-1 reposicionados; mini-cartão só R1, B2-2 e B4-2.
- Lotes v2 · render: PH 90 s · PA 74 s · PB1 96 s · PB2 404 s · PB3 288 s · PB4 282 s · PB5 337 s · PS 115 s. Montagem 17:03,33 (15 350 quadros). QA: 12/12 + N1–N7 (19/19), `renders/v2/qa/portoes_v2.txt`.

### Final · voz, sync, 1080p e entrega (handoff final, 2026-12-05)
- 11 correções aplicadas (ver `renders/final/qa/correcoes_v3.txt` e `correcoes_antes_depois/`); voz ElevenLabs v4 (`qw7jgPZWOKrl10GsjQ82`), 3.437 palavras = 1067,2 s (17:47,2; estimativa 19:06, razão 0,93); alinhamento forçado → `ancoras.json`; gatilhos −0,20…+0,01 s.
- 540p com voz: render por lote (PH 86 s · PA 72 s · PB1 115 s · PB2 306 s · PB3 455 s · PB4 260 s · PB5 294 s · PS 74 s). 1080p30 (CRF 14,0): PH 235 s · PB1 474 s · PB2 1029 s · PA 181 s · PS 227 s · PB4 650 s · PB5 711 s · PB3 1047 s; master 1067,199 s + áudio 1067,200 s.
- QA: 12 portões + N1–N6 + 15, 16, 18 e N1 endurecido passam; N7 informativo (layout final difere dos alvos v3).
