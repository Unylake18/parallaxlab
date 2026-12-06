"""yt_0074 · confere a montagem: ordem dos lotes, duração total, nenhum quadro preto e emenda sem salto. Saída: renders/v3/qa/montagem_v3.txt."""
import json
from pathlib import Path

import av
import numpy as np

U = Path(__file__).resolve().parent
R = U / "renders" / "v3"
lotes = json.loads((R / "lotes_v3.json").read_text(encoding="utf-8"))
c = av.open(str(R / "yt_0074_preview_v3_540p15.mp4"))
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
lin = [f"preview: renders/v3/yt_0074_preview_v3_540p15.mp4", f"resolução {st.codec_context.width}×{st.codec_context.height}, 15 fps",
       f"quadros {n} = {d:.2f} s = {int(d) // 60}:{d % 60:05.2f} (estimativa da fala 3 p/s com as pausas de âncora: 22:20,4; handoff ≈ 22:07 de fala)",
       "ordem montada: " + " → ".join(sorted(lotes["inicio"], key=lambda k: lotes["inicio"][k])),
       *[f"  {k}: início {v / 15:8.2f} s ({v} quadros), {lotes['quadros_lote'][k]} quadros" for k, v in sorted(lotes["inicio"].items(), key=lambda kv: kv[1])],
       f"quadros pretos: {len(pretos)}",
       *[f"  emenda em {k}: diferença média {m:.3f}/255 entre o quadro anterior e o 1º do lote" for k, m in saltos]]
(R / "qa" / "montagem_v3.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
