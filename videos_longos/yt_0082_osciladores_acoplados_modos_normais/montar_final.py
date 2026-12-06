"""yt_0082 · emenda os lotes 1080p30 (media1080_<C>) na ordem do vídeo, SEM reencodar (remux H.264) → renders/final/yt_0082_sem_audio_1080p30.mp4.
Depois: uv run python ../../videos/montar_master.py renders/final/yt_0082_sem_audio_1080p30.mp4 audio/narracao_v1.wav renders/final/yt_0082_master_1080p30.mp4"""
import sys
from pathlib import Path

import av

U = Path(__file__).resolve().parent
LOTES = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
LIM = 31392                       # round(1046,40 s · 30): a cena passa alguns quadros do fim da voz; o master = voz ± 0,1 s
(U / "renders" / "final").mkdir(parents=True, exist_ok=True)
out = av.open(str(U / "renders" / "final" / "yt_0082_sem_audio_1080p30.mp4"), "w")
so, off, nq = None, 0, 0
for c_ in LOTES:
    c = av.open(str(U / f"media1080_{c_}/videos/cena/1080p30/{c_}.mp4"))
    s = c.streams.video[0]
    if so is None:
        so = out.add_stream_from_template(s)
    d = int(round(1 / (30 * s.time_base)))
    for p in c.demux(s):
        if p.dts is None:
            continue
        p.pts += off
        p.dts += off
        if p.pts >= LIM * d:
            continue
        p.stream = so
        out.mux(p)
    off += s.frames * d
    nq += s.frames
    print(f"[montar_final] {c_}: {s.frames} quadros")
    c.close()
out.close()
print(nq, "quadros;", round(nq / 30, 2), "s")
