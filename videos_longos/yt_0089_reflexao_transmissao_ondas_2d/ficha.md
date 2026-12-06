Série pública: **FÍSICA II · EP. 17**
# REFLEXÃO, TRANSMISSÃO E ONDAS EM 2D
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.4 Ondas mecânicas
modulo: 2.4-T4 (teoria)
referencia: Moysés vol. 2 §5.6 (p. 112–114) e Problemas 11–12 do cap. 5 (p. 121), §6.5–6.8 (p. 138–147); Sears vol. 2 §15.5 (Ex. 15.5), §15.6, Q15.11, §16.6; Feynman vol. 1 §26-2, §29-4/5 (consulta)
3d_threejs: cuba de ondas (campo de altura): B3-1 uma fonte → régua; B3-5 duas fontes (câmera baixa → de cima)
solido_3d: nenhum do arsenal Blender (geometria nova simples: campo de altura)
valores: corda F_T = 2,0 N, μ₁ = 2,0 kg/m, v₁ = 1,0 m/s, Z₁ = 2,0 kg/s; pesada μ₂ = 8,0 (v₂ 0,50, Z₂ 4,0, ρ −1/3, τ 2/3); leve μ₂ = 0,50 (v₂ 2,0, Z₂ 1,0, ρ +1/3, τ 4/3); mão f = 0,50 Hz, A = 5,0 cm; cuba f = 5,0 Hz, v₁ 0,30 m/s, λ₁ 6,0 cm, v₂ 0,15 m/s, λ₂ 3,0 cm, θ₁ 30°, θ₂ ≈ 14°; duas fontes d = 12 cm, P a 15,0/18,0 cm

Números `yt_0089` / EP. 17 provisórios (handoff v2 do preview, 2026-12-05). Kit: `k89.py` + `p89.py` + `p89b.py` + `a89.py`
(cópia do kit do yt_0088: caneta, relógio, gatilhos, glyph map, voo, QA) e `c89.py` (aparato novo: cordas de três espessuras com
emenda, parede/haste/anel e corda de mentira, solução exata de pulso e senoide, mão sem degrau, zooms circulares, cuba vista de
cima, barra de potência, mini-cartão de dois slots, camada Three.js). Lotes em `sec_*.py`; Three.js em `threejs/cuba/`.

## Estado
- PB2 (B2-1…B2-6) · render ~13 min (seco 3,5 + manim 10) · QA ok: emenda exata (pulso e senoide com frente), zoom do nó vivo, painel com rolagem, ρ/τ no slot, faixas congeladas em 0,55 s (1,7/3,3/1,7/6,7 cm exatos), barra 1/9 · 8/9; alvos 07–12.
- PB1 (B1-1, B1-2) · render 2,7 min · QA ok: y = 0 na parede em todo quadro, anel em 10,000 cm = 2A no encontro, corda de mentira = mesma fórmula continuada (sem quina); alvos 05–06.
- PB3 (B3-2…B3-4) · render 4,7 min · QA ok: anéis 1/5 s, folha ciano 1/d² no espaço, pés das cristas casando (0 px), λ₁ 2 u / λ₂ 1 u, θ₂ = 14,48°; alvos 15–18.
- T3D: PT1 (B3-1) 1,6 min + PT5 (B3-5) 2,3 min; cuba Three.js 2 075 estados a 960×540 (50 ms/quadro) + 49 a 1920×1080 (≈100 ms); alinhamento 0,00 px (pontos), crista 0,56 px, hipérboles 0,00 px (fase); alvos 13, 14, 19, 20.
- PH (H1) 2,7 min · PA (A1, R1) 2,0 min · PS (S1, S2) 1,7 min · QA ok; alvos 01–04, 21–22.
- Montagem v1: 18:00,20 (16 203 quadros, 960×540, 15 fps, sem áudio); 102/102 gatilhos (maior atraso 0,07 s); FLASH 0; emendas 0 px. Ver renders/v1/qa/portoes_v1.txt.
- Rodada v2 (avaliação do v1): cuba Three.js refeita (sem buracos, 2×, câmera 35°→90°, régua limpa, mapa de amplitude), rótulos fora da água, B2-2/2-1/1-2/3-2/3-3/3-4/S1/H1 corrigidos, B2-4 com 3 faixas, B2-5 congelado até 5.6, B2-6 trem contínuo; 12/12 portões OK; relatório em `renders/v2/relatorio_v2.md`.
- FINAL (06/12): 10 microcorreções + voz v3 (17:48,64; ElevenLabs eleven_v4) + sync (102/102, atraso 0,00 s) + 1080p30 CRF 14 + entrega em `entregas/Vídeos Longos/Física II/Física II - EP 17 - … - 0089`. Portões 1–15, 17 e 18 OK; 16 falha só em âncoras 2D aprovadas (B3-1 e B3-5 passam). Relatório: `renders/final/relatorio_final.md`.
