"""yt_0079 · zip temporário para o GPT avaliar: todos os quadros do preview (JPG, nome com índice, tempo e âncora),
o MP4, a prancha dos alvos, as emendas, o resumo dos portões e o código das cenas. Não vai para entregas/."""
import os
RODADA = os.environ.get("RODADA", "v1")
import io
import json
import zipfile
from pathlib import Path

import av

U = Path(__file__).resolve().parent
R = U / "renders" / RODADA
pv = R / f"yt_0079_preview_{RODADA}_540p15.mp4"
anc = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]
ords = sorted(anc, key=lambda k: anc[k]["ini"])


def onde(t):
    a = [k for k in ords if anc[k]["ini"] <= t + 1e-6]
    return a[-1] if a else ords[0]


out = R / f"yt_0079_preview_{RODADA}_para_gpt.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(pv, pv.name)
    for f in [R / "qa" / "prancha_alvos.jpg", R / "qa" / f"emendas_{RODADA}.jpg", R / "qa" / f"resumo_portoes_{RODADA}.txt",
              R / "qa" / f"tela_parada_{RODADA}.txt", R / "qa" / "tela_parada_justificativa_v2.txt", R / "qa" / f"dinamica_{RODADA}.txt", R / "qa" / f"alinhamento3d_{RODADA}.txt", U / "ficha.md"]:
        if f.exists():
            z.write(f, f"qa/{f.name}")
    for f in sorted(U.glob("sec_*.py")) + [U / "k79.py", U / "k79_3d.py", U / "fis79.py", U / "cena.py", U / "threejs" / "cena.html"]:
        z.write(f, f"codigo/{f.name}")
    c = av.open(str(pv))
    for i, fr in enumerate(c.decode(video=0)):
        t = i / 15
        b = io.BytesIO()
        fr.to_image().save(b, "JPEG", quality=82)
        z.writestr(f"quadros/{i:05d}_t{t:07.2f}s_{onde(t)}.jpg", b.getvalue(), compress_type=zipfile.ZIP_STORED)
    c.close()
print(out, round(out.stat().st_size / 1e6, 1), "MB")
