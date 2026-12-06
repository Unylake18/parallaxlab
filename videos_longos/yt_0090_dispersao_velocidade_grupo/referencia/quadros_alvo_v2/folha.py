"""Folha de contato dos alvos (ignora 00_*). Uso: python folha.py <pasta> <saida.jpg>"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
d = Path(sys.argv[1]); fs = sorted(f for f in d.glob("[0-9][0-9]_*.jpg") if not f.name.startswith("00_"))
c, w, h = 4, 480, 270; r = (len(fs) + c - 1) // c
F = Image.new("RGB", (c * w, r * (h + 24)), (5, 18, 26)); D = ImageDraw.Draw(F)
for i, f in enumerate(fs):
    x, y = (i % c) * w, (i // c) * (h + 24)
    F.paste(Image.open(f).resize((w, h)), (x, y)); D.text((x + 6, y + h + 4), f.stem, fill=(200, 210, 230))
F.save(sys.argv[2], quality=90); print(len(fs), "quadros")
