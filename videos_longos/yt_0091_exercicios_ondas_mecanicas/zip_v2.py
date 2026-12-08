"""yt_0091 · zip ENXUTO do preview v1 (≤ 250 MB): mp4, qa/*.txt, pranchas e comparações em JPG, ficha, referência e código.
Sem media_*, cache Tex, PNG de quadro cheio nem mp4 de lote."""
import zipfile
from pathlib import Path

U = Path(__file__).resolve().parent
R = U / "renders" / "v2"
Q = R / "qa"
out = R / "yt_0091_preview_v2_avaliacao.zip"
mp4 = R / "yt_0091_preview_v2_540p15.mp4"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(mp4, mp4.name)
    for f in sorted(Q.glob("*.txt")) + sorted(Q.glob("*.jpg")):
        z.write(f, f"qa/{f.name}")
    for f in sorted((Q / "comparacao").glob("*.jpg")):
        z.write(f, f"qa/comparacao/{f.name}")
    z.write(U / "ficha.md", "ficha.md")
    z.write(U / "ancoras.json", "ancoras.json")
    for f in sorted(U.glob("*.py")):
        z.write(f, f"codigo/{f.name}")
mb = out.stat().st_size / 1e6
print(out, round(mb, 1), "MB", "OK" if mb <= 250 else "ACIMA DE 250 MB")
