"""zip para o GPT: preview + 1 quadro por segundo + stills 1080p + comparações + QA."""
import io, zipfile, av
from pathlib import Path
U = Path(__file__).resolve().parent; R = U / "renders/v3"
v = R / "yt_0077_preview_v3_540p15.mp4"
with zipfile.ZipFile(U / "renders/yt_0077_v3_para_gpt.zip", "w", zipfile.ZIP_STORED) as z:
    z.write(v, v.name)
    for p in sorted((R / "qa").rglob("*")):
        if p.is_file(): z.write(p, f"qa/{p.relative_to(R / 'qa')}")
    for p in sorted((U / "renders/still").glob("[0-3][0-9]_*.png")): z.write(p, f"stills_1080p/{p.name}")
    for i, f in enumerate(av.open(str(v)).decode(video=0)):
        if i % 15 == 0:
            b = io.BytesIO(); f.to_image().save(b, "JPEG", quality=88); t = i // 15
            z.writestr(f"quadros_1fps/{t:04d}_{t // 60:02d}m{t % 60:02d}s.jpg", b.getvalue())
