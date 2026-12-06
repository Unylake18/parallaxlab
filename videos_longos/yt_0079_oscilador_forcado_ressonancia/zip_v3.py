"""yt_0079 · zip ENXUTO do preview v3 (≤ 250 MB): mp4, qa/*.txt, pranchas e comparações em JPG, relatório e código.
Sem media_*, cache Tex, PNG de quadro cheio, .npy nem mp4 de lote."""
import hashlib
import zipfile
from pathlib import Path

U = Path(__file__).resolve().parent
R = U / "renders" / "v3"
Q = R / "qa"
out = R / "yt_0079_preview_v3_para_gpt.zip"
mp4 = R / "yt_0079_preview_v3_540p15.mp4"


def md5(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(mp4, mp4.name)
    for f in sorted(Q.glob("*.txt")) + sorted(Q.glob("*.jpg")) + sorted(Q.glob("*.md")):
        z.write(f, f"qa/{f.name}")
    for f in sorted((Q / "comparacao").glob("*.jpg")):
        z.write(f, f"qa/comparacao/{f.name}")
    z.write(U / "ficha.md", "ficha.md")
    for f in sorted(U.glob("sec_*.py")) + [U / "k79.py", U / "k79_3d.py", U / "fis79.py", U / "cena.py", U / "qa79.py", U / "qa_v3.py", U / "threejs" / "cena.html"]:
        z.write(f, f"codigo/{f.name}")
mb = out.stat().st_size / 1e6
print(out, round(mb, 1), "MB", "OK" if mb <= 250 else "ACIMA DE 250 MB")
for v in ("v1", "v2", "v3"):
    p = U / "renders" / v / f"yt_0079_preview_{v}_540p15.mp4"
    print(v, md5(p) if p.exists() else "(ausente)")
