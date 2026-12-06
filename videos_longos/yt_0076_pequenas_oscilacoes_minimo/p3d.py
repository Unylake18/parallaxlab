"""yt_0076 · lote P3D: a tigela torta sozinha (H1 leve, H1 de longe, câmera subindo e Lissajous do B2-5), 15 fps, com timeline.json.
Saídas: renders/v2/tigela/{960x540,1920x1080}/<trecho>_NNN.png, threejs/timeline.json, renders/v2/qa/alinhamento3d_p3d_v2.txt."""
import json
import math
import os
import subprocess
import time
from pathlib import Path

os.environ.setdefault("MEDIA_DIR", "media_p3d")
from k76 import Int1, TX, TY, o_tigela, proj_tig  # noqa: E402

U = Path(__file__).resolve().parent
FPS = 15
EIX = [["#F2A65E", "x"], ["#B8692E", "y"]]
a, b = Int1("arame", 0.02, tmax=8), Int1("arame", 0.30, tmax=12)
liss = lambda t: (0.10 * math.cos(2 * math.pi * t / TX), 0.045 * math.cos(2 * math.pi * t / TY + math.pi / 4))
tr = [[round(v, 5) for v in liss(2 * TX * k / 300)] for k in range(301)]
qs = []
for k in range(45):
    qs.append(("leve", k, (a(k / FPS), 0.0), 0.0, {}))
for k in range(60):
    qs.append(("longe", k, (b(k / FPS), 0.0), 0.0, {}))
for k in range(31):
    u = k / 30
    qs.append(("sobe", k, (0.0, 0.0), u * u * (3 - 2 * u), {}))
for k in range(44):
    qs.append(("liss", k, liss(k / FPS), 1.0, {"eixos": EIX, "traco": tr}))
out = U / "renders/v2/tigela"
lin = [f"P3D · tigela torta (three r160, perspectiva fov 30): {len(qs)} quadros a 15 fps",
       f"  períodos pela equação exata da conta: leve (2 cm) {a.periodo():.4f} s; de longe (+30 cm) {b.periodo():.4f} s; volta em {100 * b.X.min():.2f} cm"]
n = int(round(b.periodo() / b.h))
lin.append(f"  de longe: {100 * float((b.X[:n] < 0).mean()):.1f} % do tempo em x < 0 (lado suave); posição média {100 * float(b.X[:n].mean()):.2f} cm")
tl = {"fps": FPS, "trechos": {}}
for W, H in ((960, 540), (1920, 1080)):
    d = out / f"{W}x{H}"
    d.mkdir(parents=True, exist_ok=True)
    pl, pts = d / "plano.json", d / "pontos.json"
    pl.write_text(json.dumps({"w": W, "h": H, "sempre": True, "pontos": str(pts),
                              "quadros": [{"spec": {"objs": [o_tigela(g, c, eg=(0.04 if n_ == 'liss' else 0.05), **kw)]}, "out": str(d / f"{n_}_{k:03d}.png")} for n_, k, g, c, kw in qs]}), encoding="utf-8")
    t0 = time.time()
    r = subprocess.run(["node", "r76.js", str(pl)], cwd=U / "threejs", capture_output=True, text=True)
    print(r.stdout[-300:], r.stderr[-300:])
    dt = time.time() - t0
    P = json.loads(pts.read_text(encoding="utf-8"))
    err = 0.0
    for n_, k, g, c, kw in qs:
        js = P[f"{n_}_{k:03d}.png"]
        kk = W / 16
        ref = {"gelo": proj_tig(g, c, aresta=(0.04 if n_ == 'liss' else 0.05)), "fundo": proj_tig((0, 0), c), "x1": proj_tig((.46, 0), c), "y1": proj_tig((0, .30), c)}
        for nome, (x, y) in ref.items():
            err = max(err, math.hypot(js[nome][0] - (W / 2 + x * kk), js[nome][1] - (H / 2 - y * kk)) * 1080 / H)
        if W == 1920:
            tl["trechos"].setdefault(n_, []).append({"q": k, "t": round(k / FPS, 4), "gelo_m": [round(v, 5) for v in g], **js})
    lin.append(f"  {W}×{H}: {dt:.1f} s = {1000 * dt / len(qs):.0f} ms/quadro; alinhamento Manim (conta da câmera) × Three.js (projeção): máx {err:.3f} px a 1080p")
    pl.unlink()
lin.append("  o gelo nunca gira em torno de si: a orientação é só a normal local (setFromUnitVectors); sem sombra, brilho ou partícula")
(U / "threejs/timeline.json").write_text(json.dumps(tl), encoding="utf-8")
(U / "renders/v2/qa/alinhamento3d_p3d_v2.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
