"""yt_0088 · confere a montagem: ordem dos lotes, duração total, nenhum quadro preto, emenda sem salto.
Saída: renders/v1/qa/montagem_v1.txt."""
import json
from pathlib import Path

import av
import numpy as np

import os
RODADA = os.environ.get("RODADA", "v1")
U = Path(__file__).resolve().parent
R = U / "renders" / RODADA
lotes = json.loads((R / f"lotes_{RODADA}.json").read_text(encoding="utf-8"))
c = av.open(str(R / (f"yt_0088_preview_{RODADA}_540p15_voz.mp4" if RODADA == "final" else f"yt_0088_preview_{RODADA}_540p15.mp4")))
st = c.streams.video[0]
n, pretos, ant, saltos = 0, [], None, []
ini = {v: k for k, v in lotes["inicio"].items()}
for f in c.decode(video=0):
    a = f.to_ndarray(format="rgb24")
    if a.mean() < 3:
        pretos.append(n)
    if ant is not None and n in ini:
        saltos.append((ini[n], float(np.abs(a.astype(int) - ant.astype(int)).mean())))
    ant = a
    n += 1
c.close()
d = n / 15
anc = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
est = anc["ancoras"][anc["ordem"][-1]]["fim"]
lin = [
    f"preview (540p com voz): renders/{RODADA}/" + (f"yt_0088_preview_{RODADA}_540p15_voz.mp4" if RODADA == "final" else f"yt_0088_preview_{RODADA}_540p15.mp4"),
    f"resolução {st.codec_context.width}×{st.codec_context.height}, 15 fps",
    f"quadros {n} = {d:.2f} s = {int(d) // 60}:{d % 60:05.2f} (estimativa da narração v2 a 3 p/s: {int(est) // 60}:{est % 60:05.2f})",
    "ordem montada: " + " → ".join(sorted(lotes["inicio"], key=lambda k: lotes["inicio"][k])),
    *[f"  {k}: início {v / 15:8.2f} s ({v} quadros), {lotes['quadros_lote'][k]} quadros" for k, v in sorted(lotes["inicio"].items(), key=lambda kv: kv[1])],
    f"quadros pretos: {len(pretos)}",
    *[f"  emenda em {k}: diferença média {m:.3f}/255 entre o quadro anterior e o 1º do lote" for k, m in saltos],
]
if RODADA == "final":
    import re, wave
    mp = R / "yt_0088_master_1080p30.mp4"
    mc = av.open(str(mp))
    ms = mc.streams.video[0]
    cabeca = b"".join(bytes(p) for _, p in zip(range(4), mc.demux(ms)))
    crf = re.search(rb"crf=([0-9.]+)", cabeca)
    with wave.open(str(U / "audio" / "narracao_v3.wav")) as w:
        dw = w.getnframes() / w.getframerate()
    lin += ["", f"master: renders/final/yt_0088_master_1080p30.mp4 · {ms.codec_context.width}×{ms.codec_context.height} · {float(ms.average_rate):.0f} fps · {float(mc.duration) / 1e6:.3f} s · crf={crf.group(1).decode() if crf else '?'}",
            f"WAV: audio/narracao_v3.wav · {dw:.3f} s · diferença vídeo − voz {float(mc.duration) / 1e6 - dw:+.3f} s (1 quadro a 30 fps = 0,033 s)"]
    mc.close()
(R / "qa").mkdir(parents=True, exist_ok=True)
(R / "qa" / f"montagem_{RODADA}.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
