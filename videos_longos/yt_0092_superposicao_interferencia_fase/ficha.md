Série pública: **FÍSICA II · EP. 20**
# SUPERPOSIÇÃO, INTERFERÊNCIA E DIFERENÇA DE FASE
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.5 Superposição e interferência
modulo: 2.5-T1 (teoria)
referencia: Moysés vol. 2 §5.3(c), §5.5(a) (p. 106, 109–110), Problema 6 do cap. 5 (p. 120), §6.8 (p. 145–147); Sears vol. 2 §15.6, §16.6 (p. 175–177, Ex. 16.13); Feynman vol. 1 cap. 29 (consulta)
3d_threejs: cuba de ondas (campo de altura) com três boias: H1 (câmera 26° → 34°) e retorno curto no S1 (sobe à vista de cima exata e a água vira o mapa 2D)
solido_3d: nenhum do arsenal Blender (geometria nova simples: campo de altura, reuso do EP. 17)
valores: cuba f = 5,0 Hz, v = 0,30 m/s, λ = 6,0 cm, d = 12 cm = 2λ, A = 4,0 mm; boias Q/R/P a r₁ = 15,0 cm com Δr = 0; 2,0; 3,0 cm ⇒ I/I₀ = 4; 1; 0; escada Δr = 0; 1,0; 1,5; 2,0; 3,0 cm ⇒ δ = 0, π/3, π/2, 2π/3, π; fio de aço (Moysés cap. 5 P6) A_res = 5,3 mm, δ = 71°, I ≈ 9,8 W, razão 9; fone Δt = 20 µs

Números `yt_0092` / EP. 20 provisórios (handoff v2 do preview, 2026-12-06). Kit: `k92.py` (núcleo copiado do kit do EP. 17:
caneta, relógio, gatilhos, glyph map, voo, coluna, Camada3D) + `a92.py` (aparato deste vídeo) + `cuba3d.py` (câmera e projeção
da cuba Three.js). Lotes em `sec_*.py`; Three.js em `threejs/cuba/`. Fundo da série copiado em `fundo92/` porque `assets/fisica2/`
não existe neste checkout (está só no `origin/main`; o `main` local está 74 commits atrás e não foi atualizado para não
sobrescrever arquivos locais não rastreados).

## Estado
(uma linha por lote)
- PB1 (B1-1, B1-2) · seca 4,8 min + render 7,5 min · QA ok: 14/14 gatilhos (0,00 s), tabela Δr → δ na caneta, FLASH 0; alvos 05–06.
- PB2 (B2-1, B2-2, B2-3) · seca 5,0 min + render 9,9 min · QA ok: 25/25 gatilhos, soma → produto por glyph map, mapa Q/R/P = 4/1/0 exato, escada 8,0…0 e 4…0; alvos 07–11.
- PB3 (B3-1, B3-2) · seca 2,6 min + render 4,1 min · QA ok: 14/14 gatilhos (máx. 0,07 s), áreas giram 180° e cobrem exatamente, mapa B3-2 Q/R/P = 0/3/4; alvos 12–13.
- PB4 (B4-1, B4-2) · seca 1,8 min + render 6,1 min · QA ok: 18/18 gatilhos, A_res 5,2915 mm, 70,89°, varredura 6 → 2 mm, fone 1,58 %/138,2 %; alvos 14–15.
- T3D + PH (H1) · Three.js 619 estados 960×540 (163 ms/quadro) · seca 5,3 min + render 5,4 min · réguas 2 : 1 : 0 exato, alinhamento 0,000 px; alvo 01.
- PA (A1, R1) · seca 1,0 min + render 4,4 min · QA ok; alvos 02–04. PS (S1, S2) · Three.js 97 estados · seca 1,3 min + render 3,1 min · troca 3D → mapa 2D na vista de cima exata; alvos 16–17.
- Montagem v1: 17:32,33 (15 785 quadros, 960×540, 15 fps, sem áudio); 98/98 gatilhos (maior atraso 0,07 s); FLASH 0; emendas 0 px; maior trecho parado 1,27 s. Relatório: renders/v1/relatorio_v1.md.
