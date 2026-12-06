"""yt_0073 final §3.5 (PARADOS, só medir): trechos com a tela parada (nenhum pixel muda mais que o limiar entre quadros consecutivos) de 8 s ou mais,
no vídeo montado; cada trecho com o início, a duração e a âncora (pelas âncoras da voz real: o tempo do vídeo é o tempo do WAV).
uso: python qa_parados.py VIDEO SAIDA.txt   (ex.: renders/voz/yt_0073_preview_voz_540p15.mp4 renders/voz/qa/parados_voz.txt)"""
import json
import sys
from pathlib import Path

import av
import numpy as np

U = Path(__file__).resolve().parent
V, OUT = Path(sys.argv[1]), Path(sys.argv[2])
A = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
ordem, anc = A["ordem"], A["ancoras"]


def ancora(t):
    for a in reversed(ordem):
        if t >= anc[a]["ini"] - 1e-6:
            return a
    return ordem[0]


c = av.open(str(V))
fps = float(c.streams.video[0].average_rate)
ant, run0, runs, n = None, None, [], 0
for fr in c.decode(video=0):
    g = fr.to_ndarray(format="gray").astype(np.int16)
    if ant is not None:
        muda = int(np.sum(np.abs(g - ant) > 12)) > 100           # > 100 pixels mudando mais de 12 níveis = movimento (o ruído de quadro-chave do H.264 muda 20–70)
        if not muda and run0 is None:
            run0 = n - 1
        elif muda and run0 is not None:
            runs.append((run0, n - 1))
            run0 = None
    ant, n = g, n + 1
if run0 is not None:
    runs.append((run0, n - 1))
c.close()
lst = [((a / fps), (b - a) / fps) for a, b in runs if (b - a) / fps >= 8.0]
L = [f"PARADOS (§3.5): trechos sem mudança visível ≥ 8 s em {V.name} ({n} quadros a {fps:g} fps)",
     f"total ≥ 8 s: {len(lst)} · > 15 s: {sum(1 for _, d in lst if d > 15)} · maior: {max((d for _, d in lst), default=0):.1f} s", "",
     "Mais de 15 s (para o Kaio decidir):"]
L += [f"  {t0:7.1f}–{t0 + d:7.1f} s  ({d:5.1f} s)  âncora {ancora(t0 + 0.5)}" for t0, d in lst if d > 15] or ["  nenhum"]
L += ["", "Todos os ≥ 8 s:"] + [f"  {t0:7.1f}–{t0 + d:7.1f} s  ({d:5.1f} s)  âncora {ancora(t0 + 0.5)}" for t0, d in lst]
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("\n".join(L), encoding="utf-8")
print("\n".join(L[:4 + sum(1 for _, d in lst if d > 15) + 1]))
