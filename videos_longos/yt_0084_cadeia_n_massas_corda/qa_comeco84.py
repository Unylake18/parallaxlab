"""yt_0084 · QA do começo de âncora (handoff preview v2 §2.1/§5): prancha com os quadros em 0, 1, 2 e 3 s de cada âncora da lista
e a fração de área ocupada por metade (esquerda/direita) da tela. Meta: nenhuma metade totalmente vazia por mais de 2 s
(exceto título e S2). Saídas: renders/v2/qa/comeco_v2.jpg e comeco_v2.txt."""
import json
import os
import re
import sys
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageDraw

RODADA = os.environ.get("RODADA", "v2")
U = Path(__file__).resolve().parent
Q = U / "renders" / RODADA / "qa"
Q.mkdir(parents=True, exist_ok=True)
LOTES = json.loads((U / "renders" / RODADA / f"lotes_{RODADA}.json").read_text(encoding="utf-8"))
INI = {k: v / 15 for k, v in LOTES["inicio"].items()}
LISTA = ["H1", "A1", "B1-1", "B1-2", "B1-3", "B2-1", "B2-2", "B2-3", "B3-2", "B4-3", "B4-4", "S1", "S2"]
ini = {}
for l in INI:
    for s in (U / f"log_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\[ancora\] \S+ (\S+) ([\d.]+)", s)
        if m:
            ini[m.group(1)] = INI[l] + float(m.group(2))
c = av.open(str(U / "renders" / RODADA / f"yt_0084_preview_{RODADA}_540p15.mp4"))
fr = {}
need = {round((t + d) * 15): (a, d) for a, t in ini.items() if a in LISTA for d in (0, 1, 2, 3)}
for i, f in enumerate(c.decode(video=0)):
    if i in need:
        fr[need[i]] = f.to_ndarray(format="rgb24")
c.close()
bg_r = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_960x540.png").convert("L")).astype(np.int16)
bg_s = np.asarray(Image.open(U / "fundo_sem_reticula_960x540.png").convert("L")).astype(np.int16)
lin = ["fração de pixels ≠ fundo (esquerda | direita), região y de −3,6 a 3,4 u, nos instantes 0 / 1 / 2 / 3 s de cada âncora (vazio: < 0,05 % = nenhum objeto)"]
W, H = 480, 270
img = Image.new("RGB", (W * 4, (H + 22) * len(LISTA)), (8, 8, 8))
dr = ImageDraw.Draw(img)
ruins = []
for k, a in enumerate(LISTA):
    row = []
    for d in (0, 1, 2, 3):
        g = fr.get((a, d))
        if g is None:
            row.append("n/d")
            continue
        y = np.asarray(Image.fromarray(g).convert("L")).astype(np.int16)
        nb = (np.abs(y - bg_r) > 18) & (np.abs(y - bg_s) > 18)
        nb = nb[int((4.5 - 3.4) * 60):int((4.5 + 3.6) * 60), :]
        e, dd = nb[:, :480].mean() * 100, nb[:, 480:].mean() * 100
        row.append(f"{e:4.1f}|{dd:4.1f}")
        if d >= 2 and (e < 0.05 or dd < 0.05) and a not in ("S2",):
            ruins.append((a, d, e, dd))
        img.paste(Image.fromarray(g).resize((W, H)), (d * W, k * (H + 22) + 22))
    dr.text((5, k * (H + 22) + 5), f"{a}  t₀ = {ini.get(a, 0):.2f} s", fill=(235, 235, 235))
    lin.append(f"  {a:5s} " + "   ".join(row))
img.save(Q / f"comeco_{RODADA}.jpg", quality=86)
lin.append(f"metades quase vazias em 2 s ou 3 s depois do começo (fora S2): {len(ruins)}")
for a, d, e, dd in ruins:
    lin.append(f"  {a} +{d} s: esquerda {e:.1f} % · direita {dd:.1f} %")
(Q / f"comeco_{RODADA}.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
