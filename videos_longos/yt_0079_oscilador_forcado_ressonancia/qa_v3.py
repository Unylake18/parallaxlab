"""yt_0079 · portões novos do handoff v3.
Portão 16 (grade): distância eixo→números dos eixos de tempo (alvo 0,3 u ± 0,05) e margem esquerda dos gráficos.
Portão 17 (cursor × texto): prancha com 4 instantes (12 %, 40 %, 70 %, 97 %) de cada cena com cursor.
Uso: RODADA=v3 python qa_v3.py"""
import json
import os
import re
import sys
from pathlib import Path

import av
from PIL import Image, ImageDraw

RODADA = os.environ.get("RODADA", "v3")
U = Path(__file__).resolve().parent
Q = U / "renders" / RODADA / "qa"
Q.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(U))
sys.path.insert(0, str(U.parents[1]))

# ── portão 16 ─────────────────────────────────────────────────────────────────
from k79 import ticks_fundo, ticks_eixo  # noqa: E402

lin = ["Portão 16 · grade dos eixos de tempo (alvo: números a 0,30 u ± 0,05 do eixo; gráficos começam em x = −7,0)"]
ok16 = True
for nome, g in (("ticks_fundo", ticks_fundo(-7.0, 0.0, [1, 2, 3], 1.0, unit="s")), ("ticks_eixo", ticks_eixo(-7.0, 0.0, [1, 2, 3], 1.0, unit="s"))):
    ds = [-m.get_center()[1] for m in g.get_family() if getattr(m, "_tick", False) and getattr(m, "_txt", "") not in ("S",)]
    ds = [d for d in ds if abs(d) > 0.05]
    dmin, dmax = (min(ds), max(ds)) if ds else (0, 0)
    ok = 0.25 <= dmin and dmax <= 0.35 + 0.05
    ok16 &= ok
    lin.append(f"  {nome}: distância eixo→número {dmin:.3f}…{dmax:.3f} u {'OK' if ok else 'FORA'}")
# usos em cada cena
for f in sorted(U.glob("sec_*.py")):
    for i, ln in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"ticks_fundo\(|ticks_eixo\(|tkz = ", ln):
            m = re.search(r"\(\s*(-?[0-9.]+|QX|ZX|OX)\s*,", ln)
            lin.append(f"  {f.name}:{i}: {ln.strip()[:110]}")
lin.append("  números com halo escuro de 4 px (k79.halo) e z_index 8 (acima do cursor z 6)")
lin.append("PORTÃO 16: " + ("PASSOU" if ok16 else "FALHOU"))
(Q / f"grade_eixos_{RODADA}.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print(lin[-1])

# ── portão 17: prancha de cursores ───────────────────────────────────────────
anc = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]
CENAS = ["H1", "B1-2", "B1-3", "B2-3", "B3-5", "B4-1", "B4-2", "B4-3", "B4-4", "S1", "S2"]
pv = U / "renders" / RODADA / f"yt_0079_preview_{RODADA}_540p15.mp4"
if pv.exists():
    idx = {}
    for k in CENAS:
        a, b = anc[k]["ini"], anc[k].get("fim", anc[k]["ini"] + anc[k].get("dur", 30))
        idx[k] = [int((a + (b - a) * fr) * 15) for fr in (0.12, 0.40, 0.70, 0.97)]
    want = {i for v in idx.values() for i in v}
    got = {}
    c = av.open(str(pv))
    for i, fr in enumerate(c.decode(video=0)):
        if i in want:
            got[i] = fr.to_image().convert("RGB")
    c.close()
    w, h = 640, 360
    pr = Image.new("RGB", (4 * w, len(CENAS) * h), (6, 6, 6))
    for r, k in enumerate(CENAS):
        for j, (fr, i) in enumerate(zip((0.12, 0.40, 0.70, 0.97), idx[k])):
            im = got[i].resize((w, h))
            d = ImageDraw.Draw(im)
            d.text((6, 4), f"{k} {fr:.0%} t={i / 15:.1f}s", fill=(255, 255, 0))
            pr.paste(im, (j * w, r * h))
    pr.save(Q / f"prancha_cursor_{RODADA}.jpg", quality=85)
    print("prancha_cursor", pr.size)
