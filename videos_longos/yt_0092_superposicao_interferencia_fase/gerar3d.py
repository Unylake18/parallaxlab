"""yt_0092 · camada Three.js da cuba: renderiza os estados únicos pedidos pela passada seca (qa_ped/<LOTE>_quadros.json)
em 960×540 (out_540) e, com --1080, os estados que faltaram nos stills 1080p (qa_ped/<LOTE>_falta1080.json).
Uso: python gerar3d.py PH PS [--1080]. Grava o custo em threejs/cuba/custo3d.txt."""
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

U = Path(__file__).resolve().parent
TJ = U / "threejs" / "cuba"


def chave(spec):
    return hashlib.md5(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:16]


def roda(qs, w, h):
    (TJ / "ped").mkdir(exist_ok=True)
    arq = TJ / "ped" / f"plano_{w}.json"
    arq.write_text(json.dumps({"w": w, "h": h, "quadros": qs, "pontos": str(TJ / f"timeline_{w}.json")}), encoding="utf-8")
    t0 = time.time()
    r = subprocess.run(["node", "r92.js", str(arq)], cwd=TJ, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout[-300:], r.stderr[-600:])
    return time.time() - t0, (r.stdout.strip().splitlines() or ["FALHOU"])[-1]


if __name__ == "__main__":
    hd = "--1080" in sys.argv
    lotes = [a for a in sys.argv[1:] if not a.startswith("--")]
    uniq = {}
    for l in lotes:
        f = U / "qa_ped" / (f"{l}_falta1080.json" if hd else f"{l}_quadros.json")
        if hd and "--tudo" in sys.argv:
            f = U / "qa_ped" / f"{l}_quadros.json"          # todos os estados do seco 1080p (30 fps)
        if not f.exists():
            continue
        specs = json.loads(f.read_text(encoding="utf-8"))
        for s in specs:
            s = s[1] if isinstance(s, list) and len(s) == 2 and isinstance(s[1], dict) else s
            uniq[chave(s)] = s
    w, h = (1920, 1080) if hd else (960, 540)
    d = TJ / ("out_1080" if hd else "out_540")
    qs = [{"spec": s, "out": str(d / f"{k}.png")} for k, s in uniq.items()]
    print(f"{len(qs)} estados únicos ({w}x{h})")
    dt, ult = roda(qs, w, h)
    with open(TJ / "custo3d.txt", "a", encoding="utf-8") as fo:
        fo.write(f"{' '.join(lotes)} {w}x{h}: {len(qs)} estados · {dt:.1f} s · {ult}\n")
    print(ult)
