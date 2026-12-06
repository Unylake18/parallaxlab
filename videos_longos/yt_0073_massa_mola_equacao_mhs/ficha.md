# MASSA–MOLA E A EQUAÇÃO DO MHS

Série pública: **FÍSICA II · EP. 01**

```
id: yt_0073
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II
bloco: 2.1-T1
modulo: 2.1 Movimento harmônico simples
referencia: Moysés, Curso de Física Básica vol. 2 (5ª ed.), cap. 3, §3.1 e §3.2(a)–(d); Sears e Zemansky, Física Universitária vol. 2 (14ª ed.), cap. 13, §13.1, §13.2 e §13.4 (Exemplos 13.2 e 13.4). Livros só na descrição do YouTube
série pública: FÍSICA II · EP. 01 · MASSA–MOLA E A EQUAÇÃO DO MHS
abertura: estreia da Física II (gancho frio + trailer do curso inteiro com 12 vinhetas 2D em três atos + promessa do curso); ponte ensino médio → superior em 3 passos (R1; ✓ no B1-2, B2-2, B3-1; selos no B2-3, B3-2, B4-2)
título: MASSA–MOLA E A EQUAÇÃO DO MHS
pergunta narrativa: três blocos iguais puxados 1, 2 e 3 vezes mais longe chegam juntos ao centro: por que o puxão maior não demora mais?
pergunta_central: que lei de força produz o movimento harmônico simples, qual é a solução da equação e como se relacionam posição, velocidade e aceleração?
pre_requisitos: segunda lei de Newton; derivada de seno e cosseno e regra da cadeia; cosseno da soma
payoff_principal: F = −kx; a = −(k/m)x; d²x/dt² = −ω²x com ω = √(k/m); x = A cos(ωt + φ); T = 2π√(m/k) sem A; v adiantada de π/2 e a em oposição a x
aplicações/exemplos: k = 200 N/m pelo dinamômetro; bloco de 0,50 kg (20 rad/s, 3,18 Hz, 0,314 s; v_max 0,40 m/s, a_max 8,0 m/s²); isocronismo dos três blocos (1,99 s); régua vibrando; mola vertical; suspensão do carro (98 000 N/m, 1,29 Hz)
duracao_alvo: ≈ 20:57 (versão completa, com trailer do curso inteiro; v1.2)
3d_threejs: nenhuma (massa–mola e gráficos são 2D; o 3D da série começa no 2.1-T2)
solido_3d: nenhum do arsenal Blender (bloco, mola, parede e carro são primitivas 2D no Manim)
fundo: fundo oficial da Física II (43 "fio de luz"), parado na câmera; eixos sobre a retícula de 1 u; nada abaixo de y = −3,6 u; CTA sobre o mesmo fundo
física/matemática congelada: x a partir do equilíbrio, positivo à direita; mesa sem atrito; mola ideal; condições iniciais só "solto do repouso" (φ = 0) e "peteleco no centro" (φ = −π/2); mola vertical com y para baixo a partir do novo equilíbrio; g = 9,8 m/s²
hipóteses: sem atrito nem amortecimento; Hooke válida no trecho usado; movimento em 1D
cores: x, A, y laranja #D2823A; v, v₀, ω, T, f violeta #9C8CFF; a, g verde #3FE08B; F azul #5AA2FF; k azul-gelo #9CC7FF; m rosa #FF7EB6; φ âmbar #FFC24D; ΔL cinza #B8C4DA; curvas do isocronismo #F2A65E / #D2823A / #B8692E; corpos aço #7A8696 com borda na cor da grandeza
gancho do próximo: sombra do pino de uma roda girando anda junto com o bloco, "COINCIDÊNCIA?", resposta não dita; cumprir no 2.1-T2 (hélice do tempo)
```

## Arquivos

- `k73.py` (kit: relógio por quadro, âncoras, caneta, glyph map, bancada, setas, eixos, chaves, cartão/selos, fundo da Física II), `cena.py`, `sec_h.py` (PH), `sec_a.py` (PA), `sec_b1.py` … `sec_b5.py` (PB1–PB5), `sec_s.py` (PS).
- `gerar_ancoras.py` → `ancoras.json` (fala estimada a 3 p/s; 115 gatilhos em negrito).
- `render.sh`, `still.sh`, `seco.sh`, `montar.py`, `qa73.py`, `qa_emendas73.py`, `qa_montagem.py`, `gera_comparacao.py`, `compara.py`.

## Estado

| Lote | Âncoras | Render 540p15 | QA |
|---|---|---|---|
| P0 | padrão da Física II (asset + docs + AGENTS) | sem render | retícula do PNG medida: erro 0 px (`renders/v1/qa/p0_diff.txt`) |
| PB1 | B1-1 a B1-4 | 184 s | alvos 06 e 07 conferidos; FLASH 0; MHS 0 px |
| PB2 | B2-1 a B2-3 | 216 s | alvos 08–10 conferidos; sincronia B2-2 0 px |
| PB3 | B3-1 a B3-3 | 163 s | alvos 11–12 conferidos; razões B3-3 exatas |
| PB4 | B4-1 a B4-3 | 130 s | alvos 13–15 conferidos; pausas no quadro exato |
| PB5 | B5-1, B5-2 | 129 s | alvos 16–17 conferidos |
| PH | H1, H2 | 112 s | alvos 01, 02_01–02_12, 03 conferidos |
| PA | A1, R1 | 70 s | alvos 04, 05 |
| PS | S1, S2 | 43 s | alvos 18, 19; sombra × bloco 0 px |

Preview v1 montado em 2026-11-29: `renders/v1/yt_0073_preview_v1_540p15.mp4` (21:09,53, 19 043 quadros); 15 portões em `renders/v1/qa/resumo_portoes_v1.txt`.

Preview v2 montado em 2026-11-29 (handoff v2, narração v1.3): `renders/v2/yt_0073_preview_v2_540p15.mp4` (21:19,53, 19 193 quadros).
Portões em `renders/v2/qa/resumo_portoes_qa73_v2.txt`: todos passam, exceto 2 (um trecho de 52 palavras sem gatilho, vindo da narração v1.3) e
16 (Q-VAZIO: S1 com uma linha por ~10 s e S2 só com a roda entre os palcos #49 e #50, como pedem o alvo 18 e a tabela de palco).
Prancha de 34 pares em `renders/v2/qa/prancha_v2.jpg`.

Preview v3 montado em 2026-11-29 (handoff v3, narração v1.4, alvos v3): `renders/v3/yt_0073_preview_v3_540p15.mp4` (21:19,53, 19 193 quadros).
Portões em `renders/v3/qa/resumo_portoes_qa73_v3.txt`: 20 de 20 passam (inclui os novos Q-MARGEM, Q-TAMANHO, Q-PAREDE e palco vivo).
Prancha de 34 pares em `renders/v3/qa/prancha_v3.jpg`. Trailer H2 (alvo v2) fica fora do piso de 19 pt e da margem 7,0, por ordem do handoff.

FINAL ENTREGUE em 2026-11-29 (handoff final: M1–M4 + voz v1.5 + sincronia + 1080p): voz ElevenLabs v4 `audio/narracao_final.wav` (1286,8 s),
master `renders/yt_0073_master_final_1080p30.mp4` (1287,80 s, 1080p30, CRF 14), `legenda.srt` (357 blocos). Entrega em
`entregas/Vídeos Longos/Física II/Física II - EP 01 - Massa–mola e a equação do MHS - 0073/`. QA em `renders/final/qa/` (24 portões, M1–M4, master, parados).
