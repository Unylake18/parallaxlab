"""yt_0078 · renderiza os pedidos 3D de uma passada (threejs/ped/<TAG>_<W>x<H>.json) com o r78.js.
Uso: python ped3d.py TAG WxH"""
import json
import subprocess
import sys
import time
from pathlib import Path

U = Path(__file__).resolve().parent
tag, res = sys.argv[1], sys.argv[2]
w, h = map(int, res.split("x"))
f = U / "threejs" / "ped" / f"{tag}_{res}.json"
ped = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
q = [
    {"spec": s, "out": str(U / "threejs" / "q" / res / f"{k}.png")}
    for k, s in ped.items()
    if not (U / "threejs" / "q" / res / f"{k}.png").exists()
]
print(f"[ped3d] {tag} {res}: {len(q)} quadros a renderizar")
if q:
    pl = U / "threejs" / "ped" / f"plano_{tag}_{res}.json"
    pl.write_text(json.dumps({"w": w, "h": h, "quadros": q}), encoding="utf-8")
    t0 = time.time()
    r = subprocess.run(["node", "r78.js", str(pl)], cwd=U / "threejs", capture_output=True, text=True, timeout=7200)
    if r.stdout:
        print(r.stdout[-800:])
    if r.stderr:
        print(r.stderr[-800:])
    if r.returncode != 0:
        sys.exit(r.returncode)
    dt = time.time() - t0
    with open(U / "threejs" / "custo3d.txt", "a", encoding="utf-8") as fo:
        fo.write(f"{tag} {res}: {len(q)} quadros em {dt:.1f} s = {1000 * dt / len(q):.1f} ms/quadro (inclui abrir o Chrome)\n")
    pl.unlink(missing_ok=True)
