"""yt_0087 · camada Three.js do terreno y(x,t): calibração (timeline.json com os pontos projetados) e render dos estados
únicos pedidos pela passada seca do PB1 (qa_ped/PB1_quadros.json) em 960×540 e 1920×1080.
Uso: python gerar3d.py calib  |  python gerar3d.py [960] [1920]"""
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

U = Path(__file__).resolve().parent
TJ = U / "threejs" / "terreno"


def chave(spec):
    return hashlib.md5(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:14]


def roda(qs, w, h, pontos=None, sempre=False):
    ped = TJ / "ped"
    ped.mkdir(exist_ok=True)
    arq = ped / f"plano_{w}.json"
    arq.write_text(json.dumps({"w": w, "h": h, "quadros": qs, "pontos": pontos, "sempre": sempre}), encoding="utf-8")
    t0 = time.time()
    r = subprocess.run(["node", "r87.js", str(arq)], cwd=TJ, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout[-400:], r.stderr[-800:])
    return time.time() - t0, r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "FALHOU"


if __name__ == "__main__":
    if sys.argv[1:2] == ["calib"]:
        qs = [{"spec": {"bl": b, "tmax": 4}, "out": str(TJ / "ped" / f"calib_{b}.png")} for b in (0, 1)]
        roda(qs, 1920, 1080, pontos=str(TJ / "ped" / "pts_calib.json"), sempre=True)
        q9 = [{"spec": {"bl": 0, "tmax": 4}, "out": str(TJ / "ped" / "calib_0.png")}]
        roda(q9, 960, 540, pontos=str(TJ / "ped" / "pts_calib_960.json"), sempre=True)
        roda(qs, 1920, 1080, pontos=str(TJ / "ped" / "pts_calib.json"), sempre=True)
        pts = json.loads((TJ / "ped" / "pts_calib.json").read_text(encoding="utf-8"))
        tl = {"px": "1920x1080", "pulso": pts["calib_0.png"]["terreno"], "seno": pts["calib_1.png"]["terreno"],
              "camera": "perspectiva fov 24°, elevação 28°, azimute 28° (frente-direita), parada"}
        (TJ / "timeline.json").write_text(json.dumps(tl), encoding="utf-8")
        print("timeline ok")
        sys.exit(0)
    specs = json.loads((U / "qa_ped" / "PB1_quadros.json").read_text(encoding="utf-8"))
    uniq = {}
    for s in specs:
        uniq[chave(s)] = s
    print(f"{len(specs)} pedidos, {len(uniq)} estados únicos")
    res = [int(a) for a in sys.argv[1:]] or [960, 1920]
    log = []
    for w in res:
        h = w * 9 // 16
        d = TJ / ("out_540" if w == 960 else "out_1080")
        qs = [{"spec": s, "out": str(d / f"{k}.png")} for k, s in uniq.items()]
        dt, ult = roda(qs, w, h)
        log.append(f"{w}x{h}: {len(qs)} estados · {ult}")
    with open(TJ / "custo3d.txt", "a", encoding="utf-8") as f:
        f.write("\n".join(log) + "\n")
    print("\n".join(log))
