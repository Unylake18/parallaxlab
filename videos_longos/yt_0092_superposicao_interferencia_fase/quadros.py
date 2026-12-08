"""Extrai quadros de um mp4 de lote nos instantes dados e monta uma prancha 2×N (QA rápido). Uso: python quadros.py LOTE saida.png t1 t2 ..."""
import sys
from pathlib import Path
import av
from PIL import Image
U = Path(__file__).resolve().parent
lote, out, ts = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3:]]
c = av.open(str(U / f"media_{lote}/videos/cena/540p15/{lote}.mp4"))
fr = {}
for i, f in enumerate(c.decode(video=0)):
    t = i / 15
    for tt in ts:
        if tt not in fr and t >= tt - 1e-6:
            fr[tt] = f.to_image()
ims = [fr[t] for t in ts if t in fr]
W, H = 960, 540
cols = 2
o = Image.new("RGB", (W * cols, H * ((len(ims) + 1) // 2)))
for i, im in enumerate(ims):
    o.paste(im, ((i % cols) * W, (i // cols) * H))
o.save(out)
print(out, len(ims))
