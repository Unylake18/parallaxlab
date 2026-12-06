"""yt_0075 · lote P3D: a cena Three.js da torção sozinha (B5-1), dois períodos a 15 fps, com o timeline.json.
θ_disco(t) = 40° cos(2πt/2,0 s) (MHS exato); disco R = 1,5 com centro na tela em (−3,6; −0,6), inclinação 17,5° (alvo 19).
Saídas: renders/v1/torcao/{960x540,1920x1080}/fNNN.png, threejs/timeline_torcao.json, renders/v1/qa/alinhamento3d_v1.txt (parte P3D)."""
import json
import math
import subprocess
import time
from pathlib import Path

from k75_3d import TILT, o_torcao, torcao_pts, u2px

U = Path(__file__).resolve().parent
CX, CY, R = -3.6, -0.6, 1.5
LF = (2.75 - CY) / math.cos(math.radians(TILT))
TH0, TP, FPS = 40.0, 2.0, 15
N = int(2 * TP * FPS) + 1
th = [TH0 * math.cos(2 * math.pi * (k / FPS) / TP) for k in range(N)]
out = U / "renders" / "v1" / "torcao"
lin = [f"P3D · torção Three.js (c75.html, three r128), θ(t) = 40° cos(2πt/2,0 s), {N} quadros a 15 fps (2 períodos)"]
tl = {"fps": FPS, "geometria": {"centro_u": [CX, CY], "R": R, "Lf": LF, "tilt_graus": TILT}, "quadros": []}
for W, H in ((960, 540), (1920, 1080)):
    d = out / f"{W}x{H}"
    d.mkdir(parents=True, exist_ok=True)
    q = [{"spec": {"objs": [o_torcao(CX, CY, R, LF, t, nome="disco")]}, "out": str(d / f"f{k:03d}.png")} for k, t in enumerate(th)]
    pl = d / "plano.json"
    pts = d / "pontos.json"
    pl.write_text(json.dumps({"w": W, "h": H, "quadros": q, "sempre": True, "pontos": str(pts)}), encoding="utf-8")
    t0 = time.time()
    r = subprocess.run(["node", "r75.js", str(pl)], cwd=U / "threejs", capture_output=True, text=True)
    dt = time.time() - t0
    print(r.stdout[-300:], r.stderr[-300:])
    P = json.loads(pts.read_text(encoding="utf-8"))
    err = 0.0
    for k, t in enumerate(th):
        js = P[f"f{k:03d}.png"]["disco"]
        an = {n: u2px(v, W, H) for n, v in torcao_pts(CX, CY, R, LF, t).items()}
        for n in ("centro", "ponta", "fio_meio"):
            e = math.hypot(js[n][0] - an[n][0], js[n][1] - an[n][1]) * (1080 / H)
            err = max(err, e)
        if W == 1920:
            tl["quadros"].append({"q": k, "t": round(k / FPS, 4), "theta_graus": round(t, 4), **{n: js[n] for n in ("centro", "ponta", "fio_meio")}})
    lin.append(f"  {W}×{H}: render {dt:.1f} s = {1000 * dt / N:.0f} ms/quadro (com abertura do Chrome); alinhamento Manim (conta) × Three.js (projeção) "
               f"máx {err:.3f} px a 1080p")
    pl.unlink()
# MHS exato e saída em θ = 0: quadros de θ = 0 em t = T/4 + nT/2 → 0,5 s, 1,5 s (quadro 7,5 não é inteiro → o lote PB5 para no cruzamento exato)
lin.append(f"  MHS: θ(0) = {th[0]:.3f}°, θ(T) = θ(30 q) = {th[30]:.3f}°, θ(T/2) = {th[15]:.3f}° (período 2,0 s = 30 quadros, exato)")
lin.append("  fita: θ(y) = θ_disco·(1 − y/Lf) no c75.html → topo parado (y = Lf: 0), base acompanha o disco (hélice)")
(U / "threejs" / "timeline_torcao.json").write_text(json.dumps(tl, indent=0), encoding="utf-8")
q = U / "renders" / "v1" / "qa"
q.mkdir(parents=True, exist_ok=True)
(q / "alinhamento3d_p3d_v1.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
