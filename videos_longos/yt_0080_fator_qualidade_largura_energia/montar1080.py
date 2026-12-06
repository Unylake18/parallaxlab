"""yt_0080 final · concatena os 7 lotes 1080p30 (CRF 14) sem recompressão e informa quadros/duração.
Saída: renders/final/yt_0080_visual_1080p30.mp4 e renders/final/lotes_1080.json."""
import json
import subprocess
from pathlib import Path

import av

U = Path(__file__).resolve().parent
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
out = U / "renders" / "final"
out.mkdir(parents=True, exist_ok=True)
lista = out / "lista.txt"
quadros, n = {}, 0
linhas = []
for l in ORDEM:
    p = U / f"media1080_{l}/videos/cena/1080p30/{l}.mp4"
    c = av.open(str(p))
    k = c.streams.video[0].frames or sum(1 for _ in c.demux(c.streams.video[0]))
    c.close()
    quadros[l] = k
    n += k
    linhas.append(f"file '{p.as_posix()}'")
    print(f"{l}: {k} quadros = {k / 30:.2f} s")
lista.write_text("\n".join(linhas) + "\n", encoding="utf-8")
dest = out / "yt_0080_visual_1080p30.mp4"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(dest)], check=True)
(out / "lotes_1080.json").write_text(json.dumps({"quadros": n, "duracao_s": round(n / 30, 2), "quadros_lote": quadros}, indent=1), encoding="utf-8")
print(f"total {n} quadros = {n / 30:.2f} s ; voz esperada 1216.98 s")
