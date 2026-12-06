"""yt_0089 · prancha de quadros de um mp4: python folha.py ARQ.mp4 saida.jpg t1 t2 ... (s)."""
import sys
import av
from PIL import Image, ImageDraw
arq, out = sys.argv[1], sys.argv[2]
ts = [float(x) for x in sys.argv[3:]]
c = av.open(arq)
st = c.streams.video[0]
fr = {}
for f in c.decode(video=0):
    t = float(f.pts * st.time_base)
    for x in ts:
        if x not in fr and t >= x - 1e-3:
            fr[x] = f.to_image()
    if len(fr) == len(ts):
        break
W = 960
n = len(ts)
cols = 2
rows = (n + cols - 1) // cols
im = Image.new("RGB", (W * cols, 540 * rows))
for i, x in enumerate(ts):
    if x in fr:
        im.paste(fr[x].resize((960, 540)), ((i % cols) * W, (i // cols) * 540))
        ImageDraw.Draw(im).text(((i % cols) * W + 8, (i // cols) * 540 + 520), f"{x:.1f}s", fill=(255, 255, 0))
im.save(out, quality=85)
