"""yt_0088 · emenda os lotes 1080p30 (media1080_<C>) na ordem do vídeo, SEM reencodar (remux H.264) → renders/final/yt_0088_sem_audio_1080p30.mp4.
Cada lote nasce no instante da 1ª âncora dele (ancoras.json, voz real): o fim de cada lote (quadro em branco, estático) é repetido (pacote P sem resíduo) para
absorver a deriva de alguns quadros que cada lote acumula, de modo que o início de cada lote coincida com a fala; o último lote vai até o fim do WAV.
Depois: uv run python ../../videos/montar_master.py renders/final/yt_0088_sem_audio_1080p30.mp4 audio/narracao_v3.wav renders/final/yt_0088_master_1080p30.mp4"""
import json
import sys
import wave
from pathlib import Path

import av

U = Path(__file__).resolve().parent
LOTES = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
PRIMEIRA = {"PH": "H1", "PA": "A1", "PB1": "B1-1", "PB2": "B2-1", "PB3": "B3-1", "PB4": "B4-1", "PB5": "B5-1", "PS": "S1"}
RES = sys.argv[1] if len(sys.argv) > 1 else "1080"
FPS = 30 if RES == "1080" else 15
PASTA = (lambda c: f"media1080_{c}/videos/cena/1080p30/{c}.mp4") if RES == "1080" else (lambda c: f"media_{c}/videos/cena/540p15/{c}.mp4")
anc = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]
with wave.open(str(U / "audio" / "narracao_v3.wav")) as w:
    DUR = w.getnframes() / w.getframerate()
alvo_ini = {c: int(round(anc[PRIMEIRA[c]]["ini"] * FPS)) for c in LOTES}
FIM = int(round(DUR * FPS))
(U / "renders" / "final").mkdir(parents=True, exist_ok=True)
saida = U / "renders" / "final" / (f"yt_0088_sem_audio_1080p30.mp4" if RES == "1080" else "yt_0088_sem_audio_540p15.mp4")
out = av.open(str(saida), "w")
so, pos, nq = None, 0, 0
relat = []
for i, c_ in enumerate(LOTES):
    c = av.open(str(U / PASTA(c_)))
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
import json as _j
(U / "renders" / "final" / ("lotes_final.json" if RES != "1080" else "lotes_final_1080.json")).write_text(_j.dumps({"quadros": pos, "duracao_s": round(pos / FPS, 2), "fps": FPS, "res": RES,
    "inicio": {c: alvo_ini[c] for c in LOTES}, "quadros_lote": {r[0]: r[1] for r in relat}}, indent=1), encoding="utf-8")
