"""yt_0075 · emendas entre lotes: último quadro do lote i × primeiro do lote i+1 (diferença de pixels e deslocamento medido).
Saídas: renders/final/qa/emendas_1080.jpg e emendas_deslocamento_1080.txt."""
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageDraw

U = Path(__file__).resolve().parent
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
Q = U / "renders" / "final" / "qa"
Q.mkdir(parents=True, exist_ok=True)


def quadros(lote):
    c = av.open(str(U / f"media1080_{lote}/videos/cena/1080p30/{lote}.mp4"))
    p = u = None
    for f in c.decode(video=0):          # 1080p: guarda só o 1º e o último quadro (memória)
        if p is None:
            p = f.to_ndarray(format="rgb24")
        u = f
    c.close()
    return p, u.to_ndarray(format="rgb24")


def desloc(a, b):
    """melhor translação inteira (±3 px) que alinha a máscara de tinta de a em b; e o resíduo médio."""
    ga, gb = a.astype(float).mean(2), b.astype(float).mean(2)
    best = (1e9, 0, 0)
    for dy in range(-3, 4):
        for dx in range(-3, 4):
            r = np.abs(np.roll(np.roll(ga, dy, 0), dx, 1) - gb)[5:-5, 5:-5].mean()
            if r < best[0]:
                best = (r, dx, dy)
    return best


lin, pares = [], []
prim = {l: quadros(l) for l in ORDEM}
for a, b in zip(ORDEM, ORDEM[1:]):
    fa, fb = prim[a][1], prim[b][0]
    d = np.abs(fa.astype(int) - fb.astype(int))
    r, dx, dy = desloc(fa, fb)
    ok = max(abs(dx), abs(dy)) <= 1 * 0.5 + 0.5 and d.max() <= 48
    lin.append(f"{a} → {b}: dif. máx {d.max():3d}/255, média {d.mean():.3f}; deslocamento ótimo dx={dx} dy={dy} px (540p) "
               f"= {abs(dx) * 2}, {abs(dy) * 2} px a 1080p; px com dif > 24: {(d.max(2) > 24).sum()}  -> {'OK (≤ 1 px)' if (dx, dy) == (0, 0) else 'VER'}")
    pares.append((a, b, fa, fb))
(Q / "emendas_deslocamento_1080.txt").write_text("Emendas entre lotes (último quadro × primeiro quadro do seguinte), 1080p30\n" + "\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
W, H = 480, 270
img = Image.new("RGB", (W * 2 + 30, (H + 30) * len(pares)), (8, 8, 8))
dr = ImageDraw.Draw(img)
for i, (a, b, fa, fb) in enumerate(pares):
    y = i * (H + 30)
    dr.text((5, y + 5), f"{a} (último) | {b} (primeiro)", fill=(230, 230, 230))
    img.paste(Image.fromarray(fa).resize((W, H)), (0, y + 25))
    img.paste(Image.fromarray(fb).resize((W, H)), (W + 30, y + 25))
img.save(Q / "emendas_1080.jpg", quality=88)
