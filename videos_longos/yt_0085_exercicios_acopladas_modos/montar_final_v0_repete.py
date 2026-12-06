"""yt_0085 · emenda os lotes 1080p30 (media1080_<C>) na ordem do vídeo, SEM reencodar (remux H.264) → renders/final/yt_0085_sem_audio_1080p30.mp4.
Cada lote nasce no instante da 1ª âncora dele (ancoras.json, voz real): o fim de cada lote (quadro em branco, estático) é repetido (pacote P sem resíduo) para
absorver a deriva de alguns quadros que cada lote acumula, de modo que o início de cada lote coincida com a fala; o último lote vai até o fim do WAV.
Depois: uv run python ../../videos/montar_master.py renders/final/yt_0085_sem_audio_1080p30.mp4 audio/narracao_v1_2.wav renders/final/yt_0085_master_1080p30.mp4"""
import json
import sys
import wave
from pathlib import Path

import av

U = Path(__file__).resolve().parent
LOTES = ["PH", "PA", "PE1", "PE2", "PE3", "PE4", "PS"]
PRIMEIRA = {"PH": "H1", "PA": "A1", "PE1": "E1", "PE2": "E4-1", "PE3": "E7-1", "PE4": "E10-1", "PS": "S1"}
FPS = 30
anc = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]
with wave.open(str(U / "audio" / "narracao_v1_2.wav")) as w:
    DUR = w.getnframes() / w.getframerate()
alvo_ini = {c: int(round(anc[PRIMEIRA[c]]["ini"] * FPS)) for c in LOTES}
FIM = int(round(DUR * FPS))
(U / "renders" / "final").mkdir(parents=True, exist_ok=True)
saida = U / "renders" / "final" / "yt_0085_sem_audio_1080p30.mp4"
out = av.open(str(saida), "w")
so, pos, nq = None, 0, 0
relat = []
for i, c_ in enumerate(LOTES):
    c = av.open(str(U / f"media1080_{c_}/videos/cena/1080p30/{c_}.mp4"))
    s = c.streams.video[0]
    if so is None:
        so = out.add_stream_from_template(s)
    d = int(round(1 / (FPS * s.time_base)))
    ult = None
    n = 0
    for p in c.demux(s):
        if p.dts is None:
            continue
        p.pts += pos * d
        p.dts += pos * d
        p.stream = so
        ult = (bytes(p), p.pts, p.dts)
        out.mux(p)
        n += 1
    c.close()
    pos += n
    meta = alvo_ini[LOTES[i + 1]] if i + 1 < len(LOTES) else FIM
    falta = meta - pos
    if falta > 0 and ult is not None:                 # repete o último pacote (P sem resíduo) até o início do próximo lote / fim da voz
        for k in range(1, falta + 1):
            q = av.Packet(ult[0])
            q.pts, q.dts, q.duration = ult[1] + k * d, ult[2] + k * d, d
            q.stream = so
            out.mux(q)
        pos += falta
    elif falta < 0:
        print(f"[montar_final] AVISO {c_}: {-falta} quadros além da meta (não cortado)")
    relat.append((c_, n, max(0, falta), pos))
    print(f"[montar_final] {c_}: {n} quadros + {max(0, falta)} repetidos → termina em {pos} ({pos / FPS:.3f} s); meta {meta}")
out.close()
print(pos, "quadros;", round(pos / FPS, 3), "s; WAV", round(DUR, 3), "s")
