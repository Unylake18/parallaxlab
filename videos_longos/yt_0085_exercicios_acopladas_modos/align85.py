"""yt_0085 · lote P3D: mostruário das primitivas Three.js e alinhamento Manim × Three.js.
1) renderiza o mostruário (todas as primitivas) em 1920×1080 → renders/v1/aparatos/mostruario_1080.png;
2) mede o alinhamento: (a) pontos projetados pelo Three.js (PTS) × conta do Manim (960 + 120x, 540 − 120y);
   (b) centróide do aro rosa medido no PNG (pixel) × centro esperado, para blocos, bolas e contas isolados.
Saída: renders/v1/qa/alinhamento3d_v1.txt (+ custo por quadro de threejs/custo3d.txt)."""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
sys.path.insert(0, str(U))
from k85_3d import (o_bancada3, o_carro_parede, o_contas, o_martelo, o_mol, o_par, o_pend, o_pend_bola,  # noqa: E402
                    o_pendur, o_piano, contas_x)

import os
RODA = os.environ.get("RODADA", "v3")
Q = U / "renders" / RODA / "qa"
A = U / "renders" / RODA / "aparatos"
T = U / "threejs" / "teste"
for d in (Q, A, T):
    d.mkdir(parents=True, exist_ok=True)


def px(x, y):
    return (960 + 120 * x, 540 - 120 * y)


mostr = [
    o_carro_parede(2.4, -7.2, -4.0 + 0.2, -0.6, idx="C"),
    o_par(0.6, -5.6 - 0.2, -2.2 + 0.2, -7.2, -0.6, idx="P"),
    o_bancada3(-2.0, -7.2, -0.6, -5.0, -2.8, d1=0.3, d2=-0.2, idx="B"),
    o_pend(3.0, [1.4, 4.0], [2.2, 2.2], [0.3, -0.2], idx="PD"),
    o_pendur(3.0, 6.6, 1.3, -0.9, idx="PZ"),
    o_contas(0.6, 5.6, -1.2, [0.2, 0.33, 0.33, 0.2], realce=1, idx="K"),
    o_piano(0.6, 5.6, -2.6, [0.35 * math.sin(math.pi * (j + 1) / 41) for j in range(40)], idx="PN"),
    o_mol([[-6.5, -3.2, 0.42], [-5.4, -3.2, 0.34], [-4.3, -3.2, 0.42]], [[0, 1], [1, 2]], idx="M"),
    o_martelo(-2.0, 2.6, -0.5, idx="H"),
]
casos = [("mostruario", mostr, {})]
# casos de alinhamento (um objeto por quadro, centro esperado)
for d in (-0.6, 0.0, 0.45):
    casos.append((f"bancada3 d1={d}", [o_bancada3(1.5, -7.0, -1.0, -5.0, -3.0, d1=d, s=1.0, idx="B")], {"B:b0": px(-5.0 + d, 2.0), "B:b1": px(-3.0, 2.0)}))
for dx in (-0.5, 0.0, 0.35):
    bx, by = o_pend_bola(3.0, -5.0, 1.8, dx)
    casos.append((f"pendulo dx={dx}", [o_pend(3.0, [-5.0, -3.0], [1.8, 1.8], [dx, 0.0], idx="PD")], {"PD:p0": px(bx, by)}))
xs = contas_x(-6.0, -1.0, 4)
casos.append(("contas", [o_contas(-6.0, -1.0, 2.0, [0.3, -0.2, 0.1, 0.0], hp=0.5, idx="K")], {"K:c0": px(xs[0], 2.3), "K:c1": px(xs[1], 1.8)}))
casos.append(("penduradas", [o_pendur(3.0, -4.0, 0.75, -1.25, idx="PZ")], {"PZ:b0": px(-4.0, 0.75), "PZ:b1": px(-4.0, -1.25)}))
casos.append(("molecula", [o_mol([[-6.0, 1.0, 0.42], [-4.0, 1.0, 0.34], [-2.0, 1.0, 0.42]], [[0, 1], [1, 2]], idx="M")],
              {"M:a0": px(-6.0, 1.0), "M:a1": px(-4.0, 1.0), "M:a2": px(-2.0, 1.0)}))

plano = {"w": 1920, "h": 1080, "sempre": True, "pontos": str(T / "pontos.json"),
         "quadros": [{"spec": {"objs": s}, "out": str(T / f"al_{i}.png")} for i, (_, s, _) in enumerate(casos)]}
(T / "plano_al.json").write_text(json.dumps(plano), encoding="utf-8")
r = subprocess.run(["node", "r85.js", str(T / "plano_al.json")], cwd=U / "threejs", capture_output=True, text=True, timeout=900)
print(r.stdout[-400:], r.stderr[-400:])
pts = json.loads((T / "pontos.json").read_text(encoding="utf-8"))

# mostruário sobre o fundo
fundo = Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGBA")
fundo.alpha_composite(Image.open(T / "al_0.png").convert("RGBA"))
fundo.convert("RGB").save(A / "mostruario_1080.png")


def centro_face(png, cx, cy, raio):
    """blocos oblíquos: centróide da FACE FRONTAL (z = 0), isolada pela cor lisa dela (amostrada no centro esperado), dentro do aro rosa."""
    a = np.asarray(Image.open(png).convert("RGBA")).astype(float)
    x0, x1, y0, y1 = int(cx - raio), int(cx + raio), int(cy - raio), int(cy + raio)
    w = a[y0:y1, x0:x1]
    ref = a[int(cy), int(cx)]
    m = (np.abs(w[..., :3] - ref[:3]).max(2) < 5) & (w[..., 3] > 200)
    if m.sum() < 50:
        return None
    ys, xs_ = np.nonzero(m)
    return x0 + xs_.mean() + 0.5, y0 + ys.mean() + 0.5


def centro_rosa(png, cx, cy, raio=70):
    """centróide dos pixels rosa (#FF7EB6 ± tom) numa janela em volta do centro esperado."""
    a = np.asarray(Image.open(png).convert("RGBA")).astype(float)
    x0, x1 = int(cx - raio), int(cx + raio)
    y0, y1 = int(cy - raio), int(cy + raio)
    w = a[y0:y1, x0:x1]
    rr, gg, bb, al = w[..., 0], w[..., 1], w[..., 2], w[..., 3]
    m = (al > 200) & (rr > 170) & (gg < 175) & (bb > 120) & (rr - gg > 70)
    if m.sum() < 20:
        return None
    ys, xs_ = np.nonzero(m)
    return x0 + xs_.mean() + 0.5, y0 + ys.mean() + 0.5


lin = ["Alinhamento Manim × Three.js (1920×1080; câmera ortográfica fixa, vista 6° de cima, plano z = 0 = quadro do Manim)",
       "(a) ponto projetado pelo Three.js (vector.project) × conta do Manim (960 + 120x, 540 − 120y)",
       "(b) centróide do aro rosa (esferas) ou da face frontal lisa (blocos oblíquos) medido no PNG × centro esperado (pixel real)"]
pior_a = pior_b = 0.0
for i, (nome, _, esp) in enumerate(casos):
    if not esp:
        continue
    p3 = pts.get(f"al_{i}.png", {})
    for k, (ex, ey) in esp.items():
        if k not in p3:
            lin.append(f"  {nome}: ponto {k} ausente")
            continue
        e = math.hypot(p3[k][0] - ex, p3[k][1] - ey)
        pior_a = max(pior_a, e)
        # blocos: só o aro da FACE FRONTAL (z = 0), sem as arestas oblíquas que saem dos cantos (janela = meia face + 2 px)
        raio = 62 if nome.startswith("bancada3") else (38 if nome.startswith("penduradas") else 70)
        c = centro_face(T / f"al_{i}.png", ex, ey, raio - 4) if k.startswith(("B:", "PZ:")) else centro_rosa(T / f"al_{i}.png", ex, ey, raio)
        eb = math.hypot(c[0] - ex, c[1] - ey) if c else float("nan")
        if c:
            pior_b = max(pior_b, eb)
        lin.append(f"  {nome}: {k} (a) {e:.3f} px · (b) aro rosa em ({c[0]:.1f}, {c[1]:.1f}) × ({ex:.1f}, {ey:.1f}) → {eb:.2f} px" if c
                   else f"  {nome}: {k} (a) {e:.3f} px · (b) sem aro visível")
lin.append(f"pior erro (a) projeção: {pior_a:.3f} px · (b) pixel do aro rosa: {pior_b:.2f} px (limite 2 px)")
custo = (U / "threejs" / "custo3d.txt").read_text(encoding="utf-8") if (U / "threejs" / "custo3d.txt").exists() else ""
lin.append("custo por quadro (threejs/custo3d.txt):")
lin += ["  " + ln for ln in custo.strip().splitlines()]
(Q / f"alinhamento3d_{RODA}.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
