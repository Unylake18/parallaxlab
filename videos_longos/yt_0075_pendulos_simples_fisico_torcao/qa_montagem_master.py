"""yt_0075 · confere a montagem: ordem dos lotes, duração total, nenhum quadro preto e emenda sem salto. Saída: renders/final/qa/montagem_master.txt."""
import json
from pathlib import Path

import av
import numpy as np

U = Path(__file__).resolve().parent
R = U / "renders" / "final"
lotes = json.loads((R / "lotes_final.json").read_text(encoding="utf-8"))
c = av.open(str(R / "master_reduzido_540p15_qa.mp4"))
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
lin = [f"preview: renders/yt_0075_master_final_1080p30.mp4 (reduzido a 540p15 só para o QA)", f"resolução {st.codec_context.width}×{st.codec_context.height}, 15 fps",
       f"quadros {n} = {d:.2f} s = {int(d) // 60}:{d % 60:05.2f} (estimativa da fala 3 p/s: 20:33,3 com as pausas de âncora; handoff ≈ 20:21)",
       "ordem montada: " + " → ".join(sorted(lotes["inicio"], key=lambda k: lotes["inicio"][k])),
       *[f"  {k}: início {v / 15:8.2f} s ({v} quadros), {lotes['quadros_lote'][k]} quadros" for k, v in sorted(lotes["inicio"].items(), key=lambda kv: kv[1])],
       f"quadros pretos: {len(pretos)}",
       *[f"  emenda em {k}: diferença média {m:.3f}/255 entre o quadro anterior e o 1º do lote" for k, m in saltos]]
(R / "qa" / "montagem_master.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
