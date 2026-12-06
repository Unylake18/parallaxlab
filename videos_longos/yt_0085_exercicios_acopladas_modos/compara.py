"""yt_0085 · still 1920×1080 (esq.) ao lado do alvo v1.1 (dir.).
Uso: python compara.py still.png alvo.jpg saida.jpg [rótulo]"""
import sys
from PIL import Image, ImageDraw, ImageFont

a = Image.open(sys.argv[1]).convert("RGB").resize((1920, 1080))
b = Image.open(sys.argv[2]).convert("RGB").resize((1920, 1080))
o = Image.new("RGB", (3840 + 20, 1080 + 50), (10, 10, 10))
o.paste(a, (0, 50))
o.paste(b, (1940, 50))
d = ImageDraw.Draw(o)
try:
    f = ImageFont.truetype("arial.ttf", 30)
except Exception:
    f = None
rot = sys.argv[4] if len(sys.argv) > 4 else ""
d.text((10, 8), f"STILL MANIM 1920×1080  {rot}", fill=(240, 240, 240), font=f)
d.text((1950, 8), sys.argv[2].split("quadros_alvo_")[-1].split("/")[0].split(chr(92))[0].replace("v1_1", "ALVO v1.1").replace("v2", "ALVO v2"), fill=(240, 240, 240), font=f)
o.save(sys.argv[3], quality=90)
