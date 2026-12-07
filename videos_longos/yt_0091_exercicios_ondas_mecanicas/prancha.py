"""yt_0091 · prancha das 33 comparações (still 1080p | alvo) em miniatura: renders/v1/qa/prancha_alvos.jpg."""
import os
from pathlib import Path

from PIL import Image, ImageDraw

U = Path(__file__).resolve().parent
R = os.environ.get("RODADA", "v1")
C = U / "renders" / R / "qa" / "comparacao"
fs = sorted(C.glob("[0-3][0-9]_*.jpg"))
W, H, COLS = 960, 278, 3
rows = (len(fs) + COLS - 1) // COLS
img = Image.new("RGB", (W * COLS, (H + 22) * rows), (8, 8, 8))
d = ImageDraw.Draw(img)
for i, f in enumerate(fs):
    a = Image.open(f).convert("RGB").resize((W, H))
    x, y = (i % COLS) * W, (i // COLS) * (H + 22)
    img.paste(a, (x, y + 22))
    d.text((x + 6, y + 4), f.stem, fill=(235, 235, 235))
img.save(U / "renders" / R / "qa" / "prancha_alvos.jpg", quality=85)
print(f"prancha: {len(fs)} comparações")
