"""yt_0081 · extrai quadros de um lote 540p em instantes dados e monta prancha 2 colunas. Uso: python quadros.py LOTE saida.png t1 t2 ..."""
import sys
from pathlib import Path
import av
from PIL import Image, ImageDraw
U = Path(__file__).resolve().parent
lote, out, ts = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3:]]
c = av.open(str(U / f"media_{lote}/videos/cena/540p15/{lote}.mp4"))
fr = {}
alvo = {round(t * 15): t for t in ts}
for i, f in enumerate(c.decode(video=0)):
    if i in alvo:
        fr[alvo[i]] = f.to_image()
    if i > max(alvo):
        break
n = len(ts); cols = 2; rows = (n + 1) // 2
o = Image.new("RGB", (960 * cols, 540 * rows), "black")
d = ImageDraw.Draw(o)
for k, t in enumerate(ts):
    if t in fr:
        o.paste(fr[t], ((k % cols) * 960, (k // cols) * 540))
        d.text(((k % cols) * 960 + 8, (k // cols) * 540 + 520), f"{lote} t={t:.1f}", fill="yellow")
o.save(out)
