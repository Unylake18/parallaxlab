"""yt_0090 · prancha 2 × N de quadros (para conferência rápida). Uso: python prancha.py saida.png q1.png q2.png ..."""
import sys

from PIL import Image, ImageDraw

out, fs = sys.argv[1], sys.argv[2:]
ims = [Image.open(f).convert("RGB") for f in fs]
w, h = ims[0].size
cols = 2
rows = (len(ims) + cols - 1) // cols
P = Image.new("RGB", (cols * w, rows * (h + 22)), (10, 10, 10))
d = ImageDraw.Draw(P)
for i, (im, f) in enumerate(zip(ims, fs)):
    x, y = (i % cols) * w, (i // cols) * (h + 22)
    P.paste(im.resize((w, h)), (x, y + 22))
    d.text((x + 6, y + 4), f.replace("\\", "/").split("/")[-1], fill=(230, 230, 230))
P.save(out)
print(out, P.size)
