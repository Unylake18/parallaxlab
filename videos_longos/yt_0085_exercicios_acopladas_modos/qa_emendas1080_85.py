"""yt_0085 · emendas entre lotes no 1080p30: último quadro do lote i × primeiro do lote i+1 (diferença de pixels e deslocamento medido a 540p).
Lê media1080_<L>/videos/cena/1080p30/<L>.mp4. Saídas: renders/<RODADA>/qa/emendas_deslocamento_<RODADA>.txt e emendas_<RODADA>.jpg.
Uso: RODADA=v3 python qa_emendas1080_85.py"""
import os
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageDraw

U = Path(__file__).resolve().parent
RODADA = os.environ.get("RODADA", "v3")
ORDEM = ["PH", "PA", "PE1", "PE2", "PE3", "PE4", "PS"]
Q = U / "renders" / RODADA / "qa"
Q.mkdir(parents=True, exist_ok=True)


def quadros(lote):
    c = av.open(str(U / f"media1080_{lote}/videos/cena/1080p30/{lote}.mp4"))
    c.streams.video[0].thread_type = "AUTO"
    pri = ult = None
    n = 0
    for f in c.decode(video=0):
        if pri is None:
            pri = f.to_ndarray(format="rgb24")
        ult = f
        n += 1
    ult = ult.to_ndarray(format="rgb24")
    c.close()
    return pri, ult, n


def pequeno(a):
    return np.asarray(Image.fromarray(a).resize((960, 540), Image.BILINEAR))


def desloc(a, b):
    ga, gb = pequeno(a).astype(float).mean(2), pequeno(b).astype(float).mean(2)
    best = (1e9, 0, 0)
    for dy in range(-3, 4):
        for dx in range(-3, 4):
            r = np.abs(np.roll(np.roll(ga, dy, 0), dx, 1) - gb)[5:-5, 5:-5].mean()
            if r < best[0]:
                best = (r, dx, dy)
    return best


if __name__ == "__main__":
    lin, pares, ok_tudo = [], [], True
    prim = {}
    for l in ORDEM:
        prim[l] = quadros(l)
        print(l, prim[l][2], "quadros", flush=True)
    for a, b in zip(ORDEM, ORDEM[1:]):
        fa, fb = prim[a][1], prim[b][0]
        d = np.abs(fa.astype(int) - fb.astype(int))
        r, dx, dy = desloc(fa, fb)
        ok = (dx, dy) == (0, 0)
        ok_tudo &= ok
        lin.append(f"{a} → {b}: dif. máx {d.max():3d}/255, média {d.mean():.3f}; deslocamento ótimo dx={dx} dy={dy} px (540p) → {'OK (sem deslocamento)' if ok else 'VER'}; "
                   f"px com dif > 24: {(d.max(2) > 24).sum()}")
        pares.append((a, b, fa, fb))
    lin.append("quadros por lote: " + ", ".join(f"{l} {prim[l][2]}" for l in ORDEM))
    lin.append(f"emendas sem deslocamento: {sum(1 for x in lin if 'OK (sem' in x)}/{len(pares)}")
    (Q / f"emendas_deslocamento_{RODADA}.txt").write_text("Emendas entre lotes (último quadro × primeiro do seguinte), 1080p30\n" + "\n".join(lin) + "\n", encoding="utf-8")
    print("\n".join(lin))
    W, H = 480, 270
    img = Image.new("RGB", (W * 2 + 30, (H + 30) * len(pares)), (8, 8, 8))
    dr = ImageDraw.Draw(img)
    for i, (a, b, fa, fb) in enumerate(pares):
        y = i * (H + 30)
        dr.text((5, y + 5), f"{a} (último) | {b} (primeiro)", fill=(230, 230, 230))
        img.paste(Image.fromarray(fa).resize((W, H)), (0, y + 25))
        img.paste(Image.fromarray(fb).resize((W, H)), (W + 30, y + 25))
    img.save(Q / f"emendas_{RODADA}.jpg", quality=88)
