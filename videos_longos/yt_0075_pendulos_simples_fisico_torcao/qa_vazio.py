"""yt_0075 · Q-VAZIO (handoff v2 §QA): trechos em que o palco fica vazio (sem aparato nem conta) por mais de 0,5 s.
Palco = quadro inteiro menos o cabeçalho (y > 3,45 u) e a marca d'água. Um quadro é "vazio" quando menos de MIN_PX pixels
diferem do fundo oficial (ou do fundo sem retícula) em mais de 40/255.
uso: python qa_vazio.py [preview.mp4] [rodada]   saída: renders/<rodada>/qa/vazio_<rodada>.txt"""
import json
import sys
from pathlib import Path

import av
import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
ROD = sys.argv[2] if len(sys.argv) > 2 else "v3"
ARQ = Path(sys.argv[1]) if len(sys.argv) > 1 else U / "renders" / ROD / f"yt_0075_preview_{ROD}_540p15.mp4"
F1 = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_960x540.png").convert("L")).astype(np.int16)
F2 = np.asarray(Image.open(U / "fundo_sem_reticula_960x540.png").convert("L")).astype(np.int16)
Y0 = int(270 - 3.45 * 60)          # abaixo do cabeçalho
MIN_PX, LIM = 400, 0.5
lotes = json.loads((U / "renders" / ROD / f"lotes_{ROD}.json").read_text(encoding="utf-8")) if (U / "renders" / ROD / f"lotes_{ROD}.json").exists() else None
anc = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]

c = av.open(str(ARQ))
vaz = []
for i, fr in enumerate(c.decode(video=0)):
    a = fr.to_ndarray(format="gray").astype(np.int16)[Y0:, :]
    d = np.minimum(np.abs(a - F1[Y0:]), np.abs(a - F2[Y0:]))
    d[:int(0.9 * 60), int(960 - 2.5 * 60):] = 0                  # marca d'água
    vaz.append(int((d > 40).sum()) < MIN_PX)
c.close()
trechos, ini = [], None
for i, v in enumerate(vaz + [False]):
    if v and ini is None:
        ini = i
    if not v and ini is not None:
        if (i - ini) / 15 > LIM:
            trechos.append((ini / 15, i / 15))
        ini = None


def onde(t):
    a = max((k for k in anc if anc[k]["ini"] <= t + 1e-6), key=lambda k: anc[k]["ini"])
    return f"{a} +{t - anc[a]['ini']:.2f} s"


lin = [f"Q-VAZIO · {ARQ.name}: {len(vaz)} quadros; trechos com palco vazio > {LIM} s: {len(trechos)}"]
lin += [f"  {a:8.2f} → {b:8.2f} s ({b - a:5.2f} s)  [{onde(a)}]" for a, b in trechos]
out = U / "renders" / ROD / "qa"
out.mkdir(parents=True, exist_ok=True)
(out / f"vazio_{ROD}.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
