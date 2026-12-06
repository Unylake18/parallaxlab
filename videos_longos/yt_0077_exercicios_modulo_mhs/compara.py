"""yt_0077 · still 1920×1080 (esq.) ao lado do alvo v2 (dir.). uso: python compara.py still.png alvo.jpg saida.jpg [rótulo]"""
import sys
from PIL import Image, ImageDraw, ImageFont

a = Image.open(sys.argv[1]).convert("RGB").resize((1920, 1080))
b = Image.open(sys.argv[2]).convert("RGB").resize((1920, 1080))
o = Image.new("RGB", (3840 + 20, 1080 + 50), (10, 10, 10))
o.paste(a, (0, 50)); o.paste(b, (1940, 50))
d = ImageDraw.Draw(o)
try:
    f = ImageFont.truetype("arial.ttf", 30)
except Exception:
    f = None
rot = sys.argv[4] if len(sys.argv) > 4 else ""
d.text((10, 8), f"STILL MANIM 1920×1080  {rot}", fill=(240, 240, 240), font=f)
d.text((1950, 8), ("ALVO v3" if "alvo_v3" in sys.argv[2] else "ALVO v2"), fill=(240, 240, 240), font=f)
o.save(sys.argv[3], quality=90)
