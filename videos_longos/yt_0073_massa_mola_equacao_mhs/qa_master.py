"""yt_0073 final §1.7: QA medido no MASTER 1080p30 → renders/final/qa/master_final.txt.
Quadros pretos; telas vazias (só papel > 0,5 s, fora do CTA; a tag fixa do canto e a logo não contam, o título da cena conta);
emendas entre lotes (correlação de fase entre o último quadro de um lote e o primeiro do seguinte, px de 1080p); duração e áudio."""
import re
from pathlib import Path

import av
import numpy as np

U = Path(__file__).resolve().parent
V = U / "renders" / "yt_0073_master_final_1080p30.mp4"
LOTES = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
ini, n0 = {}, 0
for L in LOTES:
    ini[L] = n0
    c = av.open(str(U / f"media1080_{L}/videos/cena/1080p30/{L}.mp4"))
    n0 += c.streams.video[0].frames
    c.close()
lps = (U / "log1080_PS.txt").read_text(encoding="utf-8", errors="replace")
t_cta = float(re.search(r"\[cta\] PS ([\d.]+)", lps).group(1))
q_cta = ini["PS"] + int((t_cta - 1.0) * 30)
emq = {q for L in LOTES[1:] for q in (ini[L] - 1, ini[L])}
c = av.open(str(V))
fps = float(c.streams.video[0].average_rate)
aud = len(c.streams.audio)
pretos, vaz, run, ims, n = [], [], None, {}, 0
for fr in c.decode(video=0):
    if n % 8 == 0 or n in emq:
        a = fr.to_ndarray(format="rgb24")
        if n in emq:
            ims[n] = a[::2, ::2].mean(axis=2)
        if n % 8 == 0:
            if a.mean() < 8:
                pretos.append(n)
            corpo = a[88:].copy()
            corpo[:40, 1640:] = 0
            ink = int(np.sum((corpo[:, :, 0] > 65) | (corpo[:, :, 1] > 58) | (corpo[:, :, 2] > 110)))
            if ink < 240 and n < q_cta:
                run = [n, n] if run is None else [run[0], n]
            else:
                if run and (run[1] - run[0]) / fps > 0.5:
                    vaz.append((round(run[0] / fps, 2), round((run[1] - run[0]) / fps, 2)))
                run = None
    n += 1
c.close()
out = [f"QA do master {V.name}: {n} quadros = {n / fps:.2f} s, {fps:g} fps, trilhas de áudio {aud}",
       f"quadros pretos: {len(pretos)}", f"telas vazias (só papel > 0,5 s, fora do CTA): {len(vaz)} {vaz}", "", "EMENDAS (px de 1080p):"]
for L in LOTES[1:]:
    q = ini[L]
    a, b = ims[q - 1], ims[q]
    F = np.fft.fft2(a - a.mean()) * np.conj(np.fft.fft2(b - b.mean()))
    r = np.fft.ifft2(F / (np.abs(F) + 1e-9)).real
    dy, dx = np.unravel_index(np.argmax(r), r.shape)
    dy = dy - r.shape[0] if dy > r.shape[0] // 2 else dy
    dx = dx - r.shape[1] if dx > r.shape[1] // 2 else dx
    out.append(f"  {L:4s} quadro {q}: deslocamento ({2 * dx:+d}, {2 * dy:+d}) px · diferença média {np.abs(a - b).mean():.2f}")
d = U / "renders" / "final" / "qa"
d.mkdir(parents=True, exist_ok=True)
(d / "master_final.txt").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))
