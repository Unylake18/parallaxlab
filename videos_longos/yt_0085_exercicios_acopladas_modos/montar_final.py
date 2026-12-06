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
so = None
relat = []
# cada lote nasce exatamente no instante da 1ª âncora dele (voz real) e termina onde o seguinte começa. Cada lote tem de 1 a 4 quadros
# além do previsto (arredondamento dos play() do Manim); em vez de deixar a deriva acumular (até 0,3 s no fim), os carimbos de tempo do lote
# são reescalados por D/n (D = quadros que a voz reserva ao lote, n = quadros do lote): vídeo H.264 intocado (sem recodificar), cada quadro
# dura 512 ou 511 ticks de 1/15360 s (diferença de 0,2 %), invisível.
starts = [0] + [alvo_ini[c] for c in LOTES[1:]]
for i, c_ in enumerate(LOTES):
    c = av.open(str(U / f"media1080_{c_}/videos/cena/1080p30/{c_}.mp4"))
    s = c.streams.video[0]
    if so is None:
        so = out.add_stream_from_template(s)
    d = int(round(1 / (FPS * s.time_base)))
    meta = starts[i + 1] if i + 1 < len(LOTES) else FIM
    D = meta - starts[i]
    pk = [p for p in c.demux(s) if p.dts is not None]
    n = len(pk)
    S = D / n
    for p in pk:
        pl, dl = p.pts, p.dts
        p.pts = starts[i] * d + int(round(pl * S))
        p.dts = starts[i] * d + int(round(dl * S))
        p.duration = int(round(d * S))
        p.stream = so
        out.mux(p)
    c.close()
    relat.append((c_, n, D, S))
    print(f"[montar_final] {c_}: {n} quadros em {D} (escala {S:.6f}, {(D - n) / FPS:+.3f} s) → começa em {starts[i]} ({starts[i] / FPS:.3f} s)")
out.close()
print(FIM, "quadros;", round(FIM / FPS, 3), "s; WAV", round(DUR, 3), "s")
