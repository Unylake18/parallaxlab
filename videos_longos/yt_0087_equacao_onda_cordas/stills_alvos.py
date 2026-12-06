"""yt_0087 · stills nativos 1920×1080 no instante de self.marca de cada alvo, comparação lado a lado e prancha.
Uso: python stills_alvos.py [LOTE ...]   (sem argumento: todos)  — 3 renders em paralelo."""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import os
RODADA = os.environ.get("RODADA", "v1")
U = Path(__file__).resolve().parent
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
ALVOS2 = U / "referencia" / "referencia" / "quadros_alvo_v2"
ALVOS3 = U / "referencia" / "referencia" / "quadros_alvo_v3"
CMP = U / "renders" / RODADA / "qa" / "comparacao"
CMP.mkdir(parents=True, exist_ok=True)
pedidos = sys.argv[1:] or ORDEM

marcas = []
for l in pedidos:
    for s in (U / f"log_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\[marca\] (\S+) ([\d.]+)", s)
        if m:
            marcas.append((l, m.group(1), float(m.group(2))))


def um(item):
    l, nome, t = item
    r = subprocess.run([sys.executable, "still.py", l, f"{t:.3f}", nome], cwd=U, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return nome, r.returncode, (r.stdout + r.stderr)[-300:]


with ThreadPoolExecutor(int(os.environ.get("NPAR", "2"))) as ex:
    for nome, rc, out in ex.map(um, marcas):
        print(nome, "ok" if rc == 0 else "FALHOU " + out)

try:
    f = ImageFont.truetype("arial.ttf", 30)
except Exception:
    f = None
for _, nome, _ in marcas:
    st = U / "renders" / RODADA / "still" / f"{nome}.png"
    alvo = ALVOS3 / f"{nome}.jpg"
    rot_alvo = "ALVO v3"
    if not alvo.exists():
        alvo, rot_alvo = ALVOS2 / f"{nome}.jpg", "ALVO v2"
    if not st.exists() or not alvo.exists():
        print("sem par:", nome)
        continue
    a = Image.open(st).convert("RGB")
    b = Image.open(alvo).convert("RGB").resize((1920, 1080))
    o = Image.new("RGB", (3860, 1130), (10, 10, 10))
    o.paste(a, (0, 50))
    o.paste(b, (1940, 50))
    d = ImageDraw.Draw(o)
    d.text((10, 8), f"STILL MANIM 1920×1080 · {nome}", fill=(240, 240, 240), font=f)
    d.text((1950, 8), rot_alvo, fill=(240, 240, 240), font=f)
    o.save(CMP / f"{nome}.jpg", quality=90)

# prancha geral: still (esq.) e alvo (dir.) reduzidos
cs = sorted(CMP.glob("[0-9][0-9]*_*.jpg"))
if cs:
    W, H = 960, 283
    pr = Image.new("RGB", (W * 2, H * ((len(cs) + 1) // 2)), (8, 8, 8))
    for i, c in enumerate(cs):
        pr.paste(Image.open(c).resize((W, H)), ((i % 2) * W, (i // 2) * H))
    pr.save(U / "renders" / RODADA / "qa" / "prancha_alvos.jpg", quality=86)
    print("prancha", len(cs))
