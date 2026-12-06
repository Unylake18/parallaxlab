"""Folha de quadros de um lote 540p (QA rápido de trabalho). Uso: python folha.py LOTE t1 t2 ... saida.jpg"""
import sys
import av
from PIL import Image
lote, ts, out = sys.argv[1], [float(x) for x in sys.argv[2:-1]], sys.argv[-1]
c = av.open(f"media_{lote}/videos/cena/540p15/{lote}.mp4")
fr = {}
for i, f in enumerate(c.decode(video=0)):
    for x in ts:
        if x not in fr and i >= round(x * 15):
            fr[x] = f.to_image()
W, H = 960, 540
sh = Image.new("RGB", (W * 2, H * ((len(ts) + 1) // 2)))
for j, x in enumerate(ts):
    sh.paste(fr.get(x, Image.new("RGB", (W, H))), ((j % 2) * W, (j // 2) * H))
sh.save(out, quality=85)
