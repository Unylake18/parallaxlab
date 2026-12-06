"""yt_0081 · alinhamento Manim × Three.js: renderiza specs dos aparatos em 1920×1080 e compara os pontos que o
Three.js projeta (PTS: bloco, cubo, gota, mão, massa, braço do diapasão) com a conta do Manim (960 + 120x, 540 − 120y).
Saída: renders/v1/qa/alinhamento3d_v3.txt."""
import json
import math
import subprocess
import sys
from pathlib import Path

U = Path(__file__).resolve().parent
sys.path.insert(0, str(U))
from k81_3d import o_banc, o_diap, o_gota, o_mao, o_recip  # noqa: E402

Q = U / "renders" / "v3" / "qa"
Q.mkdir(parents=True, exist_ok=True)
T = U / "threejs" / "teste"
T.mkdir(parents=True, exist_ok=True)


def px(x, y):
    return (960 + 120 * x, 540 - 120 * y)


casos = []
for d in (-0.9, 0.0, 0.37, 0.6):
    casos.append(("bloco E1 d=%.2f" % d, o_banc(-1.5, -4.0, d=d, s=1.0, parede=-7.0, xfim=-1.0), {"bloco": px(-4.0 + d, -1.0)}))
casos.append(("bloco E8 d=1.0", o_banc(-1.5, -4.0, d=1.0, s=1.0, parede=-7.0, xfim=-1.0, hach=True), {"bloco": px(-3.0, -1.0)}))
for zc in (-1.0, -1.12):
    casos.append(("cubo zc=%.2f" % zc, o_recip(zc, cx=-2.0), {"cubo": px(-2.0, zc)}))
for gx, gy in ((-6.5, 2.0), (-3.66, 2.0), (-1.0, -1.3)):
    casos.append((f"gota ({gx},{gy})", o_gota(gx, gy), {"gota": px(gx, gy)}))
for hy, my in ((2.0, -1.0), (1.5, -1.6)):
    casos.append((f"mão hy={hy} my={my}", o_mao(hy, my), {"mao": px(-6.0, hy), "massa": px(-6.0, my)}))
for a_ in (0.0, 0.08):
    casos.append((f"diapasão a={a_}", o_diap(-4.0, -0.5, s=0.9, boca=1, a=a_), {"braco_e": px(-4.0 + 0.16 * 0.9 + a_, -0.5 + 0.7 * 0.9 + 0.45 * 0.9 + 0.12 * 0.9 + 1.9 * 0.9)}))

plano = {"w": 1920, "h": 1080, "sempre": True, "pontos": str(T / "pontos.json"),
         "quadros": [{"spec": {"objs": [s]}, "out": str(T / f"al_{i}.png")} for i, (_, s, _) in enumerate(casos)]}
(T / "plano_al.json").write_text(json.dumps(plano), encoding="utf-8")
r = subprocess.run(["node", "r81.js", str(T / "plano_al.json")], cwd=U / "threejs", capture_output=True, text=True, timeout=600)
print(r.stdout[-300:], r.stderr[-300:])
pts = json.loads((T / "pontos.json").read_text(encoding="utf-8"))
lin = ["Alinhamento Manim × Three.js (1920×1080; câmera ortográfica frontal 16 × 9 u, 1 u = 120 px)",
       "ponto preso: px do Three.js (vector.project) × px da conta do Manim (960 + 120x, 540 − 120y)"]
pior = 0.0
for i, (nome, _, esp) in enumerate(casos):
    p3 = pts.get(f"al_{i}.png", {})
    for k, (ex, ey) in esp.items():
        if k not in p3:
            lin.append(f"  {nome}: ponto {k} ausente")
            continue
        dx, dy = p3[k][0] - ex, p3[k][1] - ey
        e = math.hypot(dx, dy)
        pior = max(pior, e)
        lin.append(f"  {nome}: {k} Three.js ({p3[k][0]:.2f}, {p3[k][1]:.2f}) × Manim ({ex:.2f}, {ey:.2f}) → erro {e:.3f} px")
lin.append(f"pior erro (todos os pontos): {pior:.3f} px")
custo = (U / "threejs" / "custo3d.txt").read_text(encoding="utf-8") if (U / "threejs" / "custo3d.txt").exists() else ""
lin.append("custo por quadro (threejs/custo3d.txt):")
lin += ["  " + ln for ln in custo.strip().splitlines()]
(Q / "alinhamento3d_v3.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin[-6:]))
