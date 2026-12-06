"""yt_0074 final §3b: janelas de 1,0 s do vídeo sem nenhum movimento (menos de 30 px mudando entre quadros consecutivos, em escala 960×540).
Agrupa as janelas paradas em trechos, diz a âncora e o que a fala diz no trecho.
uso: python qa_paradas_final.py VIDEO SAIDA.txt"""
import json
import sys
from pathlib import Path

import av
import numpy as np

U = Path(__file__).resolve().parent
video, saida = sys.argv[1], Path(sys.argv[2])
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
c = av.open(video)
fps = float(c.streams.video[0].average_rate)
mov, ant = [], None
passo = 2 if fps > 20 else 1          # a 30 fps compara quadros a cada 1/15 s (mesmo critério do preview 15 fps)
for i_, fr in enumerate(c.decode(video=0)):
    if i_ % passo:
        continue
    a = fr.to_ndarray(format="gray")
    if a.shape[1] != 960:
        a = a[::2, ::2]
    a = a.astype(np.int16)
    mov.append(0 if ant is None else int((np.abs(a - ant) > 6).sum()))
    ant = a
c.close()
mov = np.array(mov)
fps = fps / passo
n1 = int(round(fps))
paradas = [i for i in range(0, len(mov) - n1, n1) if mov[i + 1:i + n1 + 1].max() < 30]
trechos = []
for i in paradas:
    t = i / fps
    if trechos and abs(t - trechos[-1][1]) < 1e-6:
        trechos[-1][1] = t + 1
    else:
        trechos.append([t, t + 1])


def ancora(t):
    for a in ANC["ordem"]:
        x = ANC["ancoras"][a]
        if x["ini"] <= t < x["fim"]:
            ws = x["fala"].split()
            fala = " ".join(ws[i] for i in range(len(ws)) if t <= x["ini"] + x["t"][i] < t + 6)
            return a, fala
    return "—", ""


lin = [f"Janelas de 1 s sem movimento (< 30 px mudando por quadro, 960×540): {len(paradas)} de {len(mov) // n1} ({100 * len(paradas) / max(1, len(mov) // n1):.1f} %)",
       f"trechos: {len(trechos)}; o maior: {max((b - a for a, b in trechos), default=0):.0f} s", ""]
for a, b in trechos:
    an, fala = ancora(a)
    lin.append(f"  {a:8.1f}–{b:8.1f} s ({b - a:4.0f} s)  {an:5s}  fala: «{fala[:110]}»")
saida.parent.mkdir(parents=True, exist_ok=True)
saida.write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin[:3]))
