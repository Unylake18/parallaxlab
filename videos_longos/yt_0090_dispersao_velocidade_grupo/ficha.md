Série pública: **FÍSICA II · EP. 18**
# DISPERSÃO E VELOCIDADE DE GRUPO
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.4 Ondas mecânicas
modulo: 2.4-T5 (teoria, complemento)
referencia: Moysés vol. 2 §5.5(c) (p. 111–112) e Problema 5 do cap. 5; §4.6 (p. 92–94); Sears vol. 2 §15.2–15.3; Feynman vol. 1 §48-4 e §51-4 (consulta)
3d_threejs: nenhuma (cascata de fotos 2D no B2-2)
solido_3d: nenhum do arsenal Blender (tudo 2D)
valores: cadeia F_T = 2,0 N, a = 0,10 m, m = 0,20 kg (μ = 2,0 kg/m), ω₀ = 10 rad/s, v = 1,0 m/s, teto 20 rad/s (3,18 Hz), λ_mín = 0,20 m; onda-vitrine λ = 0,40 m: ω = 14,1 rad/s, v_φ = 0,90 m/s, v_g = 0,71 m/s; duas ondas 0,38/0,42 m; água λ = 1,0 m: v_φ = 1,25, v_g = 0,62 m/s; vista de cima, mesa lisa

Kit: copiado do yt_0087 (EP. 15): `k90.py` (base de cena, caneta, glyph map, voo, QA de borda/folga/sobreposição), `p90b.py`
(helpers de lote), `p90.py` (novo: palcos, cadeia viva pelo motor exato, `FilaMao`, pontos âmbar/ciano, painel ω × k com
grade própria, cartão/mini-cartão ENSINO MÉDIO). Motor: `cadeia_modos.py` v2 (do pacote, sem alteração).
Padrão da Física II: `assets/fisica2/` do repositório (não precisou da cópia em `referencia/padrao_fisica2/`).

## Estado
(uma linha por lote; preview silencioso 960×540 / 15 fps, rodada v1)
- 05/12 · PH (H1): 61,5 s · QA ok (FLASH 0, borda 0, sobreposição 0); alvo 01
- 05/12 · PA (A1, R1): 90,0 s · QA ok; alvos 02–04; relógio da corda gravado para o PB1
- 05/12 · PB1 (B1-1…B1-4): 311,3 s · QA ok; alvos 05–08
- 05/12 · PB2 (B2-1…B2-3): 161,5 s · QA ok; alvos 09–11 (cascata 2D)
- 05/12 · PB3 (B3-1…B3-3): 169,8 s · QA ok; alvos 12–14 (ziguezague em ciclos de 12 s)
- 05/12 · PB4 (B4-1, B4-2): 107,0 s · QA ok; alvos 15–16
- 05/12 · PB5 (B5-1, B5-2): 109,0 s · QA ok; alvos 17–18
- 05/12 · PS (S1, S2): 81,7 s · QA ok; alvos 19–20
- 05/12 · montagem: renders/v1/yt_0090_preview_v1_540p15.mp4 (18:11,80); 11 portões em renders/v1/qa/qa_portoes_v1.txt
- 05/12 · rodada v2 (avaliação do preview v1, C1–C12): todos os lotes re-renderizados exceto PA; 18:11,80; 11 portões ok; faixa de baixo vazia 70 s → 48 s; renders/v2/
