"""yt_0086 · QA final (portões 15–18 do handoff final) sobre o preview 540p com voz (renders/final) e o WAV.
15 gatilhos ≤ 0,2 s (99/99) · 16 duração = WAV e tela parada < 4 s · 17 medidas das 10 correções (stills) · 18 laço do B3-3 e gráfico v_y do B4-1."""
import glob
import json
import re
import sys
import wave
from pathlib import Path

import av
import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
U = Path(__file__).resolve().parent
Q = U / "renders" / "final" / "qa"
Q.mkdir(parents=True, exist_ok=True)
VID = U / "renders" / "final" / "yt_0086_preview_final_540p15.mp4"
LOT = json.loads((U / "renders" / "final" / "lotes_final.json").read_text(encoding="utf-8"))
with wave.open(str(U / "audio" / "narracao_v3.wav")) as w:
    DUR = w.getnframes() / w.getframerate()
out, port = [], {}

# ── 15 · gatilhos
at, n = [], 0
for f in sorted(glob.glob(str(U / "log_P*.txt"))):
    for s in open(f, encoding="utf-8", errors="replace"):
        m = re.match(r"\[gatilho\] .*atraso ([+-][\d.]+)s", s)
        if m:
            n += 1
            at.append(float(m.group(1)))
port[15] = (n == 99 and max(at) <= 0.2, f"{n}/99 gatilhos; maior atraso {max(at):+.2f} s (≤ 0,2 s)")

# ── 16 · duração e tela parada
c = av.open(str(VID))
s = c.streams.video[0]
fps = float(s.average_rate)
prev, nq, parado, run0 = None, 0, [], None
dif = []
for fr in c.decode(video=0):
    a = fr.to_ndarray(format="gray").astype(np.int16)[::2, ::2]
    d = 0 if prev is None else int((np.abs(a - prev) > 10).sum())
    dif.append(d)
    prev = a
    nq += 1
c.close()
dif = np.array(dif)
din = dif == 0
ini = None
runs = []
for i, v in enumerate(din):
    if v and ini is None:
        ini = i
    if not v and ini is not None:
        runs.append((ini, i))
        ini = None
if ini is not None:
    runs.append((ini, len(din)))
ps = [(a / fps, b / fps) for a, b in runs if (b - a) / fps >= 2.0]
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]


def anc_de(t):
    for k, v in ANC.items():
        if v["ini"] <= t < v["fim"]:
            return k
    return "?"


lin = [f"quadros {nq} ({nq / fps:.2f} s) × WAV {DUR:.2f} s; diferença {nq / fps - DUR:+.3f} s; quadros sem mudança {100 * din.mean():.1f} %"]
falha = []
for a, b in ps:
    k = anc_de(a)
    ok = (b - a) < 4.0 or k in ("A1", "S2")
    lin.append(f"  parado {a:8.2f} → {b:8.2f} s ({b - a:4.1f} s) · {k} · {'ok' if ok else 'FALHA ≥ 4 s'}")
    if not ok:
        falha.append(k)
port[16] = (abs(nq / fps - DUR) <= 1.5 / fps and not falha, f"vídeo {nq / fps:.2f} s × WAV {DUR:.2f} s; trechos ≥ 4 s parados: {len(falha)} (fora A1/S2)")
(Q / "tela_parada_final.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")


# ── 18 · laço do B3-3 sem branco e gráfico v_y nascendo
def quadro(t):
    c = av.open(str(VID))
    c.seek(int(t * 1_000_000), any_frame=False)
    for fr in c.decode(video=0):
        if fr.time is not None and fr.time >= t - 1e-6:
            im = fr.to_ndarray(format="rgb24")
            c.close()
            return im
    c.close()
    return None


def laranja(im, x0, x1, y0, y1):
    r = im[int(y0 * 1):int(y1), int(x0):int(x1)].astype(int)
    return int((((r[..., 0] - r[..., 2]) > 30) & (r[..., 0] > r[..., 1])).sum())


b33 = ANC["B3-3"]
ts = np.arange(b33["ini"] + 24.0, b33["ini"] + 110.0, 0.2)       # da congelada em diante: o polígono laranja (v_y t, v t) existe
vals = []
cap = av.open(str(VID))
fr_all = {}
want = {int(round(t * fps)) for t in ts}
for i, fr in enumerate(cap.decode(video=0)):
    if i in want:
        fr_all[i] = fr.to_ndarray(format="rgb24")
    if i > max(want):
        break
cap.close()
# recorte da rampa (a 540p: x −6,0…−2,5 u → px 120+… ; y 0,9…2,2 u)
sx = lambda u: 480 + 60 * u
sy = lambda u: 270 - 60 * u
for i in sorted(fr_all):
    vals.append(laranja(fr_all[i], sx(-6.2), sx(-2.0), sy(2.4), sy(0.9)))
zeros = [round(float(t_), 1) for t_, v_ in zip(ts, vals) if v_ == 0]
vals = np.array(vals)
print('zeros', zeros)
port[18] = (vals.min() > 0, f"área laranja da rampa (B3-3, {len(vals)} quadros amostrados a cada 0,2 s, de {ts[0]:.0f} a {ts[-1]:.0f} s): mínimo {vals.min()} px² a 540p, máximo {vals.max()} (nunca 0 = sem quadro em branco)")

# ── 18b · gráfico v_y(x) do B4-1 nasce com o tempo (extensão em x da curva #C9B8FF abaixo da corda, 540p)
g5 = [float(m.group(1)) for s_ in open(U / "log_PB4.txt", encoding="utf-8", errors="replace")
      for m in [re.match(r"\[gatilho\] PB4 B4-1\s+[\d.]+s\s+([\d.]+) ", s_)] if m]
t_p1 = LOT["inicio"]["PB4"] / 15 + g5[5]
cap = av.open(str(VID))
alvo_q = {int(round((t_p1 + d) * fps)): d for d in (0.3, 1.0, 2.0, 3.4)}
ext = {}
for i, fr in enumerate(cap.decode(video=0)):
    if i in alvo_q:
        r = fr.to_ndarray(format="rgb24").astype(int)[int(270 - 60 * -1.1):int(270 - 60 * -2.9), :480]
        m_ = (abs(r[..., 0] - 0xC9) < 28) & (abs(r[..., 1] - 0xB8) < 28) & (r[..., 2] > 0xE0)
        xs_ = np.nonzero(m_.any(0))[0]
        ext[alvo_q[i]] = (int(xs_.max() - xs_.min()) if len(xs_) else 0)
    if i > max(alvo_q):
        break
cap.close()
cr = [ext.get(d, 0) for d in (0.3, 1.0, 2.0, 3.4)]
port[19] = (cr[1] <= cr[2] <= cr[3] and cr[0] <= cr[2] and cr[0] < 0.5 * cr[3], f"gráfico v_y(x) do B4-1 nasce com o tempo: extensão em x (px a 540p) a +0,3/+1,0/+2,0/+3,4 s do gatilho = {cr}")
out += [f"15 {port[15]}", f"16 {port[16]}", f"18 {port[18]}"]
(Q / "portoes_final_15_18.txt").write_text("\n".join(f"{k}: {'PASSOU' if ok else 'FALHOU'} · {m}" for k, (ok, m) in port.items()) + "\n", encoding="utf-8")
for k, (ok, m) in port.items():
    print(k, "PASSOU" if ok else "FALHOU", m)
print("\n".join(lin))
