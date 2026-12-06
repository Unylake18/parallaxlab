"""yt_0086 · compõe still 1920×1080 × alvo v2 (renders/v1/qa/comparacao/NN_*.jpg) e a prancha. Uso: python compara.py [nomes...]"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
U = Path(__file__).resolve().parent
CMP = U / "renders" / "v2" / "qa" / "comparacao"
CMP.mkdir(parents=True, exist_ok=True)
f = ImageFont.truetype("arial.ttf", 30)
nomes = sys.argv[1:] or [p.stem for p in sorted((U / "renders" / "still").glob("[0-9][0-9]_*.png"))]
for n in nomes:
    a = Image.open(U / "renders" / "still" / f"{n}.png").convert("RGB")
    b = Image.open(U / "referencia" / "quadros_alvo_v3" / f"{n}.jpg").convert("RGB").resize((1920, 1080))
    o = Image.new("RGB", (3860, 1130), (10, 10, 10)); o.paste(a, (0, 50)); o.paste(b, (1940, 50))
    d = ImageDraw.Draw(o); d.text((10, 8), f"STILL MANIM 1920×1080 · {n}", fill=(240, 240, 240), font=f); d.text((1950, 8), "ALVO v2", fill=(240, 240, 240), font=f)
    o.save(CMP / f"{n}.jpg", quality=90)
cs = sorted(CMP.glob("[0-9][0-9]_*.jpg")); W, H = 960, 283
pr = Image.new("RGB", (W * 2, H * ((len(cs) + 1) // 2)), (8, 8, 8))
for i, c in enumerate(cs):
    pr.paste(Image.open(c).resize((W, H)), ((i % 2) * W, (i // 2) * H))
pr.save(U / "renders" / "v2" / "qa" / "prancha_alvos.jpg", quality=86)
print("comparações", len(cs))
