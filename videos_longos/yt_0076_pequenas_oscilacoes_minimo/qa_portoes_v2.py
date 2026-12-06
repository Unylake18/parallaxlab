"""yt_0076 · portões novos do handoff v2: (a) borda, (b) tela vazia, (c) cubo visível em todo quadro do H1, (d) texto mínimo,
(e) FadeIn de linha pronta (medido em execução), (f) alinhamento 3D × Manim, e sobreposição rótulo × curva × rótulo.
Saída: renders/v2/qa/portoes_novos_v2.txt"""
import json
import re
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
Q = U / "renders/v2/qa"
L = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
log = {l: (U / f"log_seco_{l}.txt").read_text(encoding="utf-8", errors="replace") for l in L}
tot = lambda k: {l: int(re.search(rf"\[{k}\] {l} (\d+)", log[l]).group(1)) for l in L}
out = []
b, f = tot("borda-total"), tot("fadein-total")
out.append(f"(a) nada cortado pela borda ([−7,4; 7,4] × [−3,6; 4,0], medido ao fim de cada play em todo o vídeo): {'PASSOU' if not sum(b.values()) else 'FALHOU'} {b}")
vz = (Q / "vazio_v2.txt").read_text(encoding="utf-8").splitlines()[0]
out.append(f"(b) tela vazia > 0,5 s: {'PASSOU' if vz.endswith(': 0') else 'FALHOU'} {vz}")
# (c) o mesmo quadro com e sem o cubo: pixels que mudam = cubo visível
reg = json.loads((U / "threejs/ped/PH_tigela.json").read_text(encoding="utf-8"))
uni = {}
for q, o in reg:
    if o.get("alpha", 1) > 0.5:
        uni.setdefault(json.dumps(o["gelo"]), (q, o))
tmp = U / "renders/v2/tigela/cubo"
tmp.mkdir(parents=True, exist_ok=True)
qs = []
for i, (q, o) in enumerate(uni.values()):
    qs.append({"spec": {"objs": [o]}, "out": str(tmp / f"c{i:04d}.png")})
o0 = {k: v for k, v in next(iter(uni.values()))[1].items() if k != "gelo"}
qs.append({"spec": {"objs": [o0]}, "out": str(tmp / "sem.png")})
(tmp / "plano.json").write_text(json.dumps({"w": 960, "h": 540, "sempre": True, "quadros": qs}), encoding="utf-8")
subprocess.run(["node", "r76.js", str(tmp / "plano.json")], cwd=U / "threejs", capture_output=True, text=True)
s = np.asarray(Image.open(tmp / "sem.png").convert("RGB")).astype(int)
vis = []
for i, (q, o) in enumerate(uni.values()):
    p = tmp / f"c{i:04d}.png"
    vis.append((int((np.abs(np.asarray(Image.open(p).convert("RGB")).astype(int) - s).max(2) > 12).sum()), q, o["gelo"][0]))
    p.unlink()
mn = min(vis)
out.append(f"(c) cubo visível em todo quadro do H1: {'PASSOU' if mn[0] >= 0.6 * np.median([v[0] for v in vis]) else 'FALHOU'} · {len(reg)} quadros, {len(vis)} posições distintas; "
           f"área visível mín {mn[0]} px (540p, quadro {mn[1]}, x = {100 * mn[2]:.1f} cm), mediana {np.median([v[0] for v in vis]):.0f} px")
tm = [x for p in sorted((U / "renders/still").glob("log_[0-9][0-9]_*.txt")) for x in p.read_text(encoding="utf-8", errors="replace").splitlines()]
mv = sorted({float(m.group(1)) for x in tm if (m := re.search(r"\[texto-min\] still .*menor versal ([\d.]+)", x))})
out.append(f"(d) tamanho mínimo de texto (versal a 1080p): {'PASSOU' if mv[0] >= 20 else 'FALHOU'} · menor {mv[0]} px nos 25 stills")
out.append(f"(e) FadeIn de linha pronta (todo FadeIn com texto/fórmula, medido em execução): {'PASSOU' if not sum(f.values()) else 'FALHOU'} {f}; FLASH por quadro {tot('flash-total')}")
al = re.search(r"sonda: (\d+) pontos.*máx ([\d.]+) px", (Q / "alinhamento3d_v2.txt").read_text(encoding="utf-8"))
out.append(f"(f) alinhamento 3D × Manim: {'PASSOU' if float(al.group(2)) <= 2 else 'FALHOU'} · {al.group(1)} pontos, máx {al.group(2)} px")
so = sorted({x for x in tm if x.startswith("[sobrepoe]")})
out.append(f"(regra 3) rótulo × curva × rótulo < 8 px nos 25 stills: {'PASSOU' if not so else 'FALHOU'} · {len(so)}")
out += ["   " + x for x in so]
(Q / "portoes_novos_v2.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
