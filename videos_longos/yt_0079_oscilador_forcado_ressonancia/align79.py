"""yt_0079 · timeline.json da taça (B5-2) e alinhamento Three.js × Manim.
Lê threejs/ped/PB5_esp.json (quadro, elevação, k, ε, trinca), projeta em Python (proj_taca: a mesma conta que prende a
seta dupla do Manim) o centro da borda e os pontos φ = 0 e φ = 90°, e confere 40 quadros contra a projeção do próprio
Three.js (r79.js com 'pontos'). Saídas: threejs/timeline.json e renders/v1/qa/alinhamento3d_v1.txt."""
import os
RODADA = os.environ.get("RODADA", "v1")
import json
import math
import subprocess
import sys
from pathlib import Path

U = Path(__file__).resolve().parent
sys.path.insert(0, str(U))
from k79_3d import TACA_Y_BORDA, o_taca, proj_taca, taca_pt  # noqa: E402

log = json.loads((U / "threejs" / "ped" / "PB5_esp.json").read_text(encoding="utf-8"))
tl = []
for q, el, k, e, tr in log:
    cam = o_taca(el, k)["cam"]
    tl.append({"q": q, "elev": el, "k": k, "eps": e, "trinca": tr,
               "centro": [round(v, 3) for v in proj_taca((0, TACA_Y_BORDA, 0), cam)[1]],
               "phi0": [round(v, 3) for v in proj_taca(taca_pt(0, TACA_Y_BORDA, k), cam)[1]],
               "phi90": [round(v, 3) for v in proj_taca(taca_pt(math.pi / 2, TACA_Y_BORDA, k), cam)[1]]})
(U / "threejs" / "timeline.json").write_text(json.dumps({"px": "1920x1080", "quadros": tl}, indent=0), encoding="utf-8")
amostra = tl[:: max(1, len(tl) // 40)]
tmp = U / "threejs" / "ped" / "align"
tmp.mkdir(parents=True, exist_ok=True)
pl = {"w": 1920, "h": 1080, "sempre": True, "pontos": str(tmp / "pts.json"),
      "quadros": [{"spec": {"objs": [o_taca(r["elev"], r["k"])]}, "out": str(tmp / f"{i:03d}.png")} for i, r in enumerate(amostra)]}
(tmp / "plano.json").write_text(json.dumps(pl), encoding="utf-8")
r = subprocess.run(["node", "r79.js", str(tmp / "plano.json")], cwd=U / "threejs", capture_output=True, text=True)
pts = json.loads((tmp / "pts.json").read_text(encoding="utf-8"))
lin, emax = [], 0.0
for i, rr in enumerate(amostra):
    p = pts.get(f"{i:03d}.png", {})
    for kk in ("centro", "phi0", "phi90"):
        e = math.hypot(p[kk][0] - rr[kk][0], p[kk][1] - rr[kk][1])
        emax = max(emax, e)
    lin.append(f"  q={rr['q']:5d} elev {rr['elev']:6.2f}° k {rr['k']:+.4f}: φ0 Py {rr['phi0']} × JS {p['phi0']}")
cab = [f"Alinhamento Three.js × Manim (taça, B5-2): {len(amostra)} quadros de {len(tl)}; erro máx {emax:.3f} px a 1080p",
       r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ""]
(U / "renders" / RODADA / "qa").mkdir(parents=True, exist_ok=True)
(U / "renders" / RODADA / "qa" / f"alinhamento3d_{RODADA}.txt").write_text("\n".join(cab + lin) + "\n", encoding="utf-8")
print("\n".join(cab))
