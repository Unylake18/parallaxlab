"""yt_0081 · zip temporário para o GPT avaliar: todos os quadros do preview (JPG, nome com índice, tempo e âncora),
o MP4, a prancha dos alvos, as emendas, o resumo dos portões e o código das cenas. Não vai para entregas/."""
import io
import json
import zipfile
from pathlib import Path

import av

U = Path(__file__).resolve().parent
R = U / "renders" / "v3"
pv = R / "yt_0081_preview_v3_540p15.mp4"
anc = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]
ords = sorted(anc, key=lambda k: anc[k]["ini"])


def onde(t):
    a = [k for k in ords if anc[k]["ini"] <= t + 1e-6]
    return a[-1] if a else ords[0]


out = R / "yt_0081_preview_v3_para_gpt.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(pv, pv.name)
    for f in [R / "qa" / "prancha_alvos.jpg", R / "qa" / "emendas_v3.jpg", R / "qa" / "resumo_portoes_v3.txt",
              R / "qa" / "tela_parada_v3.txt", R / "qa" / "dinamica_v3.txt", R / "qa" / "alinhamento3d_v3.txt", U / "ficha.md"]:
        if f.exists():
            z.write(f, f"qa/{f.name}")
    for f in sorted(U.glob("sec_*.py")) + [U / "k81.py", U / "k81_3d.py", U / "u81.py", U / "fis81.py", U / "cena.py", U / "threejs" / "cena.html"]:
        z.write(f, f"codigo/{f.name}")
    c = av.open(str(pv))
    for i, fr in enumerate(c.decode(video=0)):
        t = i / 15
        b = io.BytesIO()
        fr.to_image().save(b, "JPEG", quality=82)
        z.writestr(f"quadros/{i:05d}_t{t:07.2f}s_{onde(t)}.jpg", b.getvalue(), compress_type=zipfile.ZIP_STORED)
    c.close()
print(out, round(out.stat().st_size / 1e6, 1), "MB")
