Série pública: **FÍSICA II · EP. 16**
# ENERGIA, POTÊNCIA E INTENSIDADE DE UMA ONDA
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.4 Ondas mecânicas
modulo: 2.4-T3 (teoria)
referencia: Moysés vol. 2 §5.4 (p. 107–108); Sears vol. 2 §15.5 (p. 129–132; Ex. 15.4 e Teste da Seção 15.5)
3d_threejs: nenhum (corda vista de cima e gráficos 2D explicam melhor)
solido_3d: nenhum do arsenal Blender
valores: corda F_T = 2,0 N (e 8,0 N), μ = 2,0 kg/m, v = 1,0 m/s (2,0 m/s); mão f = 0,50 Hz, A = 5,0 cm, T = 2,0 s, ω = π rad/s, λ = 2,0 m, k = π rad/m; P_máx = 0,0493 W, P_méd = 0,0247 W, u_méd = 0,0247 J/m; vista de cima, mesa lisa

Números `yt_0088` / EP. 16 provisórios (handoff v2 do preview, 2026-12-05). Kit: `k88.py` + `p88.py` + `p88b.py` (cópia do k87/p87/p87b do
yt_0087; `Corda`, `Relogio`, `Painel`, caneta, glyph map) e `a88.py` (aparato novo: física exata em regime, envelope do gancho,
`BarrasU` com varredura, `Medidor`, `CurvaX` que anda com a onda, `Coluna` com rolagem e anexos, `esp()`, slot de cima, cartões).
Lotes em `sec_h.py` (PH), `sec_a.py` (PA), `sec_b1…b5.py`, `sec_s.py` (PS). Sem Three.js e sem Blender.

## Estado
- Preview v2 aprovado com 14 microcorreções (handoff final, 05/12): todas aplicadas e medidas (`renders/final/qa/correcoes_final.txt`).
- Voz v3 (Dioke, eleven_v4, 4 blocos): 981,84 s = 16:21,84 (estimativa 17:32 → razão 0,93); sync por alinhamento forçado, 80 gatilhos com desvio ≤ 0,20 s.
- Master 1080p30 CRF 14,0 (`renders/final/yt_0088_master_1080p30.mp4`, 981,832 s); legenda `.srt` separada (270 blocos). Custo do 1080p ≈ 90 ms por quadro (2 647 s para 29 447 quadros).
- QA final: portões 1–10, N1–N10, 15–18 sem FALHA (`renders/final/qa/portoes_final.txt`). Entregue em `entregas/Vídeos Longos/Física II/`. `limpar_rastro.py --apagar` só depois da aprovação do Kaio.
