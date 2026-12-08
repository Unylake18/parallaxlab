"""yt_0092 · emendas entre lotes: último quadro do lote i × primeiro do lote i+1 (diferença de pixels e deslocamento medido).
Saídas: renders/v1/qa/emendas_{RODADA}.jpg e emendas_deslocamento_{RODADA}.txt."""
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageDraw

import os
U = Path(__file__).resolve().parent
RODADA = os.environ.get("RODADA", "v1")
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
Q = U / "renders" / RODADA / "qa"
Q.mkdir(parents=True, exist_ok=True)


def quadros(lote):
    """1º, 8º, último e 8º antes do fim, sem guardar o lote inteiro na memória."""
    from collections import deque
    c = av.open(str(U / f"media_{lote}/videos/cena/540p15/{lote}.mp4"))
    ini, cauda = [], deque(maxlen=8)
    for f in c.decode(video=0):
        a = f.to_ndarray(format="rgb24")
        if len(ini) < 8:
            ini.append(a)
        cauda.append(a)
    c.close()
    return ini[0], cauda[-1], ini[7], cauda[0]


def desloc(a, b):
    ga, gb = a.astype(float).mean(2), b.astype(float).mean(2)
    best = (1e9, 0, 0)
    for dy in range(-3, 4):
        for dx in range(-3, 4):
            r = np.abs(np.roll(np.roll(ga, dy, 0), dx, 1) - gb)[5:-5, 5:-5].mean()
            if r < best[0]:
                best = (r, dx, dy)
    return best


if __name__ == "__main__":
    lin, pares = [], []
    prim = {l: quadros(l) for l in ORDEM}
    for a, b in zip(ORDEM, ORDEM[1:]):
        fa, fb = prim[a][1], prim[b][0]
        d = np.abs(fa.astype(int) - fb.astype(int))
        r, dx, dy = desloc(fa, fb)
        lin.append(
            f"{a} → {b}: dif. máx {d.max():3d}/255, média {d.mean():.3f}; deslocamento ótimo dx={dx} dy={dy} px (540p) "
            f"= {abs(dx) * 2}, {abs(dy) * 2} px a 1080p; px com dif > 24: {(d.max(2) > 24).sum()}  -> "
            f"{'OK (≤ 1 px)' if (dx, dy) == (0, 0) else 'VER'}"
        )
        pares.append((a, b, fa, fb))
    (Q / f"emendas_deslocamento_{RODADA}.txt").write_text(
        "Emendas entre lotes (último quadro × primeiro quadro do seguinte), preview 960×540\n" + "\n".join(lin) + "\n",
        encoding="utf-8",
    )
    print("\n".join(lin))
    W, H = 480, 270
    img = Image.new("RGB", (W * 4 + 60, (H + 30) * len(pares)), (8, 8, 8))
    dr = ImageDraw.Draw(img)
    for i, (a, b, fa, fb) in enumerate(pares):
        y = i * (H + 30)
        dr.text((5, y + 5), f"{a} −0,5 s | {a} último | {b} primeiro | {b} +0,5 s", fill=(230, 230, 230))
        for j, fr in enumerate((prim[a][3], fa, fb, prim[b][2])):
            img.paste(Image.fromarray(fr).resize((W, H)), (j * (W + 20), y + 25))
    img.save(Q / f"emendas_{RODADA}.jpg", quality=88)
