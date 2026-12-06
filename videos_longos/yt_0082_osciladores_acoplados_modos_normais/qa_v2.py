"""yt_0082 · QA extra da rodada v2 (handoff v2 §3): Q-PARADO, Q-CRISTA, Q-PAR, Q-SOMA, Q-ESPIRA, Q-SOBRE-SETA.
Saída: renders/v2/qa/qa_v2.txt (e imprime). Uso: python qa_v2.py"""
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
U = Path(__file__).resolve().parent
sys.path.insert(0, str(U))
R = U / "renders" / "v2"
Q = R / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
LOTES = json.loads((R / "lotes_v2.json").read_text(encoding="utf-8"))
INI = {k: v / 15 for k, v in LOTES["inicio"].items()}
MP4 = R / "yt_0082_preview_v2_540p15.mp4"
out = []


def log(l):
    return (U / f"log_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines()


# ── Q-PARADO: trechos ≥ 6 s sem pixel mudando (preview montado) ──
import av
c = av.open(str(MP4))
ant, i0, trechos, frames_alvo = None, None, [], {}
marcas = {}
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[marca\] (\S+) ([\d.]+)", s)
        if m:
            marcas[m.group(1)] = INI[l] + float(m.group(2))
quer = {int(round(t * 15)): n for n, t in marcas.items() if n.startswith(("13_", "21_", "08_"))}
for i, f in enumerate(c.decode(video=0)):
    a = f.to_ndarray(format="gray").astype(np.int16)
    if i in quer:
        frames_alvo[quer[i]] = f.to_ndarray(format="rgb24")
    if ant is not None:
        mud = (np.abs(a - ant) > 10).sum()
        if mud < 6:
            i0 = i if i0 is None else i0
        else:
            if i0 is not None and (i - i0) / 15 >= 4.0:
                trechos.append((i0 / 15, i / 15))
            i0 = None
    ant = a
c.close()
out.append("Q-PARADO · trechos ≥ 4 s sem nenhum pixel mudando (> 10/255 em ≥ 6 px); critério: nenhum ≥ 6 s, exceto leitura de álgebra ≤ 4 s e o CTA")
for a, b in trechos:
    out.append(f"  {a:8.2f} → {b:8.2f} s ({b - a:5.1f} s)" + ("  ← ≥ 6 s" if b - a >= 6.0 else ""))
if not trechos:
    out.append("  nenhum")
n6 = sum(1 for a, b in trechos if b - a >= 6.0)
out.append(f"  RESULTADO: {n6} trecho(s) ≥ 6 s")

# ── Q-SOMA: modo 1 + modo 2 = bancada de verdade, a cada 0,25 s (px a 1080p; 1 u = 12 cm = 120 px) ──
from k82 import Integ, U_CM  # noqa: E402
a_ = Integ(4, 4, tmax=40)
b_ = Integ(2, -2, tmax=40)
s_ = Integ(6, 2, tmax=40)
ts = np.arange(0, 20.0001, 0.25)
d1 = np.abs(a_.x1(ts) + b_.x1(ts) - s_.x1(ts)) / U_CM * 120
d2 = np.abs(a_.x2(ts) + b_.x2(ts) - s_.x2(ts)) / U_CM * 120
out.append(f"Q-SOMA · |modo1 + modo2 − soma| a cada 0,25 s (0–20 s): x₁ máx {d1.max():.2e} px, x₂ máx {d2.max():.2e} px (limite 1 px) → {'OK' if max(d1.max(), d2.max()) <= 1 else 'FALHOU'}")
x1f = 4 * np.cos(4 * ts) + 2 * np.cos(8 * ts)
out.append(f"       soma vs fórmula 4cos4t + 2cos8t: {np.abs(s_.x1(ts) - x1f).max():.2e} cm")

# ── Q-ESPIRA: passo ≥ 14 px (1080p) em todos os quadros com mola ──
mins = {"meio": 9.0, "esq": 9.0, "dir": 9.0}
for f in sorted((U / "qa_ped").glob("*_din.json")):
    for r in json.loads(f.read_text(encoding="utf-8")):
        mins["meio"] = min(mins["meio"], r[5]); mins["esq"] = min(mins["esq"], r[6]); mins["dir"] = min(mins["dir"], r[7])
LEAD = 0.05
pas = {"meio": (mins["meio"] - 2 * LEAD) / 8 * 120, "esq": (mins["esq"] - 2 * LEAD) / 6 * 120, "dir": (mins["dir"] - 2 * LEAD) / 6 * 120}
mol_B45 = (1.9 - 0.7 - 2 * LEAD) / 8 * 120
out.append(f"Q-ESPIRA · comprimento mínimo das molas (u): meio {mins['meio']:.3f}, esq {mins['esq']:.3f}, dir {mins['dir']:.3f}; "
           f"passo mínimo (px): meio {pas['meio']:.1f} (8 espiras), esq {pas['esq']:.1f}, dir {pas['dir']:.1f} (6 espiras), molécula {mol_B45:.1f} (8 espiras) → "
           f"{'OK' if min(list(pas.values()) + [mol_B45]) >= 14 else 'FALHOU'}")
out.append("         espiras: meio 8 (≤ 12), pontas 6 (≤ 6), S2 κ fraca 8")

# ── Q-CRISTA (B2-4): crista de q₁ nos dois extremos da chave de T₁ (px a 540p) ──
for l in ORDEM:
    for s in log(l):
        if s.startswith("[congela]"):
            out.append("Q-CRISTA · " + s)
fr = frames_alvo.get("13_B2-4_dois_ritmos")
if fr is not None:
    # subpixel: ajuste de parábola no topo da curva de q (laranja #D2823A) em torno de cada crista (540p)
    alvo = np.array([0xD2, 0x82, 0x3A])
    dd = np.abs(fr.astype(int) - alvo).sum(2)
    x_ini = 480 + (-7.0) * 60
    xs_end = x_ini + math.pi * 60

    def crista(x0, x1, y0, y1, th=110):
        xs_, ys_ = [], []
        for x in range(int(x0), int(x1)):
            col = np.where(dd[y0:y1, x] < th)[0]
            if len(col):
                xs_.append(x)
                ys_.append(col.mean() + y0)
        xs_, ys_ = np.array(xs_), np.array(ys_)
        k = ys_.argmin()
        sl = slice(max(0, k - 9), k + 10)
        p_ = np.polyfit(xs_[sl], ys_[sl], 2)
        return float(-p_[1] / (2 * p_[0]))

    cx0 = crista(x_ini, x_ini + 40, 255, 330)
    cx1 = crista(xs_end - 45, xs_end + 45, 255, 330)
    out.append(f"       q₁ (540p, ajuste subpixel): 1ª crista em x = {cx0:.2f} px (chave começa em {x_ini:.1f}); 2ª crista em x = {cx1:.2f} px (chave termina em {xs_end:.1f}) → "
               f"erros {abs(cx0 - x_ini):.2f} e {abs(cx1 - xs_end):.2f} px a 540p = {2 * abs(cx0 - x_ini):.1f} e {2 * abs(cx1 - xs_end):.1f} px a 1080p (limite 3 px) → "
               f"{'OK' if max(abs(cx0 - x_ini), abs(cx1 - xs_end)) * 2 <= 3 else 'FALHOU'}")
    # q₂: dois períodos
    xs_end2 = x_ini + math.pi / 2 * 60
    out.append(f"       q₂: a chave de T₂ termina em {xs_end2:.1f} px (π/4 s · 2 u/s · 60 px/u); mesma janela (t₀ = n·π/2 − tb), crista de q₂ em t₀ + k·π/4")

# ── Q-PAR (B1-3): comprimento das duas setas do par ação–reação no still 1080p ──
st = U / "renders" / "still" / "08_B1-3_sistema.png"
if st.exists():
    from PIL import Image
    im = np.asarray(Image.open(st).convert("RGB")).astype(int)
    azul = np.abs(im - np.array([0x5A, 0xA2, 0xFF])).sum(2) < 50
    medidas = []
    for y_u in (-1.5 + 0.15, -1.5 - 0.15):
        row = int(round(540 - y_u * 120))
        faixa = azul[row - 2:row + 3, :].any(0)
        xs = np.where(faixa)[0]
        medidas.append((xs.min(), xs.max(), xs.max() - xs.min()))
    out.append(f"Q-PAR · setas do par no still 1080p (linhas y = −1,35 e −1,65): extensões {medidas[0][:2]} e {medidas[1][:2]} → comprimentos {medidas[0][2]} e {medidas[1][2]} px "
               f"(diferença {abs(medidas[0][2] - medidas[1][2])} px; limite 1 px)")
else:
    out.append("Q-PAR · still 08_B1-3_sistema.png ausente")

# ── Q-SOBRE-SETA: menor folga seta × rótulo nos stills ──
folgas = []
for f in sorted((U / "renders" / "still").glob("log_*.txt")):
    for s in f.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\[seta-rotulo\] (.*) setas=(\d+) rótulos=(\d+) menor folga ([-\d.]+) px \((.*)\)", s)
        if m:
            folgas.append((float(m.group(4)), f.stem[4:], m.group(5)))
folgas.sort()
out.append("Q-SOBRE-SETA · menor folga seta × rótulo por still (px a 1080p; limite 12):")
for v, nm, rt in folgas[:12]:
    out.append(f"  {v:6.1f} px  {nm}  ({rt[:40]!r})" + ("  ← < 12" if v < 12 else ""))
out.append(f"  RESULTADO: {sum(1 for v, *_ in folgas if v < 12)} ocorrência(s) < 12 px em {len(folgas)} stills")

txt = "\n".join(out) + "\n"
(Q / "qa_v2.txt").write_text(txt, encoding="utf-8")
print(txt)
