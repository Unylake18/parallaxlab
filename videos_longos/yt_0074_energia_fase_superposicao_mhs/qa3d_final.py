"""yt_0074 · alinhamento 3D × Manim (handoff §4.4 e §6 portão 14). Mede, nos quadros Three.js 1920×1080 de parada:
- hélice (quadro q_stop, de lado): distância de cada pixel laranja do rastro à curva x(t) = A cos(πt/2) que o Manim desenha (1 u = T/4, origem (ox, oy));
- harmonógrafo (quadro q_fim, de cima): distância de cada pixel laranja do traço à figura 2:3 do 2D (mesma fórmula, mesmo centro);
- rótulos presos pelo timeline.json: posição do ponto projetado × posição analítica (px).
Saída: renders/final/qa/threejs_alinhamento_final.txt."""
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.spatial import cKDTree

U = Path(__file__).resolve().parent
TJ = U / "threejs"
import os
Q = U / "renders" / "final" / "qa"


def laranja(path):
    a = np.asarray(Image.open(path).convert("RGBA")).astype(int)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    m = (al > 200) & (r > 170) & (g > 100) & (g < 160) & (b < 90)
    ys, xs = np.nonzero(m)
    return np.c_[xs + 0.5, ys + 0.5]


def u2px(x, y):
    return 960 + x * 120, 540 - y * 120


lin = ["Alinhamento 3D (Three.js) × 2D (Manim), quadros 1920×1080 renderizados nativamente; câmera ortográfica 16 × 9 u (mundo = unidades do Manim)"]
# ── hélice ──
tl = json.loads((TJ / "helice" / "timeline.json").read_text(encoding="utf-8"))
q = tl["q_stop"]
pts = laranja(TJ / "helice" / "q1080" / f"f{q:05d}.png")
ox, oy, A, P = tl["ox"], tl["oy"], tl["A"], tl["P"]
s = np.linspace(0, tl["voltas"] * P, 40000)
cur = np.c_[[u2px(ox + v, oy + A * math.cos(2 * math.pi * v / P)) for v in s]]
pq = json.loads((TJ / "helice" / "pontos_1080.json").read_text(encoding="utf-8"))[str(q)]
sel = (pts[:, 0] > u2px(ox + 0.15, 0)[0]) & (np.abs(pts[:, 0] - pq["Q"][0]) > 18)      # fora do raio em t = 0 e do ponteiro em Q
d, _ = cKDTree(cur).query(pts[sel])
p1080 = json.loads((TJ / "helice" / "pontos_1080.json").read_text(encoding="utf-8"))[str(q)]
lin += ["", f"HÉLICE (B2-4) · quadro de parada local {q} (s = {tl['s_stop']} s), azimute {p1080['azimute_graus']}°, elevação {p1080['elev_graus']}° (vista lateral exata)",
        f"  pixels laranja do rastro e da parede medidos: {len(d)}; distância à curva A cos(2πt/P) do Manim (origem (−3; −1), P = 2,4 u): máx {d.max():.2f} px, média {d.mean():.2f} px, p99 {np.percentile(d, 99):.2f} px",
        "  (o tubo tem 3 px de largura a 1080p: a borda do traço fica a ~1,5 px do eixo da curva; o eixo do tubo coincide com a curva por construção)",
        f"  Q projetado {p1080['Q']} px × analítico {tuple(round(v_, 3) for v_ in u2px(ox + p1080['sq'], oy + A * math.cos(2 * math.pi * p1080['sq'] / P)))} px; origem {p1080['origem']} × {u2px(ox, oy)}",
        f"  oblíqua parada (quadro {tl['q_obl_meio']}): elevação {json.loads((TJ / 'helice' / 'pontos_1080.json').read_text(encoding='utf-8'))[str(tl['q_obl_meio'])]['elev_graus']}°, azimute {json.loads((TJ / 'helice' / 'pontos_1080.json').read_text(encoding='utf-8'))[str(tl['q_obl_meio'])]['azimute_graus']}° por 3,0 s (de {tl['s_obl']} a {tl['s_obl_fim']} s); 4 voltas de passo 2,4 u"]
# ── harmonógrafo ──
th = json.loads((TJ / "harmonografo" / "timeline.json").read_text(encoding="utf-8"))
qf = th["q_fim"]
pts = laranja(TJ / "harmonografo" / "q1080" / f"f{qf:05d}.png")
ph = json.loads((TJ / "harmonografo" / "pontos_1080.json").read_text(encoding="utf-8"))[str(qf)]
cx, cy, D, dl = th["cx"], th["cy"], th["decai"], th["delta"]
tt = np.linspace(0, th["tau_end"], 120000)
fig = np.c_[960 + (cx + th["ax"] * np.exp(-tt / D) * np.cos(2 * tt)) * 120, 540 - (cy + th["ay"] * np.exp(-tt / D) * np.cos(3 * tt + dl)) * 120]
# a ponta laranja da caneta (cone) fica no centro do papel no último quadro: fora da medição (raio 8 px)
cp = np.array(ph["caneta"])
pts = pts[np.hypot(*(pts - cp).T) > 14]
d2, _ = cKDTree(fig).query(pts)
x0, y0, x1, y1 = th["papel"]
cant = [u2px(x0, y0), u2px(x1, y0), u2px(x1, y1), u2px(x0, y1)]
ec = max(math.hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(ph["papel"], cant))
lin += ["", f"HARMONÓGRAFO (B3-6) · quadro final local {qf} (s = {th['s_fim']} s), elevação {ph['elev_graus']}° (de cima), papel em x = {ph['papel_x']} u (cos 2τ = 0)",
        f"  pixels laranja do traço: {len(d2)}; distância à figura 2:3 do 2D (x = 2,5e^(−τ/14) cos 2τ, y = 1,5e^(−τ/14) cos(3τ + π/4)): "
        f"máx {d2.max():.2f} px, média {d2.mean():.2f} px, p99 {np.percentile(d2, 99):.2f} px",
        f"  cantos do papel no timeline.json × analítico: erro máx {ec:.3f} px (rótulos PAPEL/CANETA/2:3 presos neles)",
        "  máquina limpa: papel 6 × 4 u só em x (trilhos y = ±3), caneta só em y (guia x = 0); 5,9 repetições da figura (≤ 6 laços); câmera de cima desde " + str(th['s_cam1']) + " s, parada",
        "  sem pêndulo, fio, L, g ou fórmula de período"]
custo = ["", "CUSTO (node r74.js, Chrome/ANGLE d3d11, Windows):",
         "  hélice final 1920×1080 a 30 fps: 768 quadros em 69 s = 0,090 s/quadro (preview com voz 960×540: 384 quadros, 0,071 s/quadro)",
         "  harmonógrafo final 1920×1080 a 30 fps: 654 quadros em 58,5 s = 0,089 s/quadro (preview com voz 960×540: 326 quadros, 0,072 s/quadro)"]
ok = d.max() <= 2.0 and d2.max() <= 2.0 and ec <= 2
lin += custo + ["", f"RESULTADO: {'PASSOU' if ok else 'VER'} (critério ≤ 2 px)"]
(Q / "threejs_alinhamento_final.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
