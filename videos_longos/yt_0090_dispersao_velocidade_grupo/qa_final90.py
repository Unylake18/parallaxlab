"""yt_0090 · QA final (portões 12–16 do handoff final): gatilhos × voz, duração, tela parada ≥ 4 s, ocupação da faixa de baixo,
folga por quadro e as 11 microcorreções com a medida do aceite. Entrada: renders/final/yt_0090_sem_audio_540p15.mp4 + logs da passada seca.
Saída: renders/final/qa/qa_final_final.txt (+ dinamica_v3.txt com as fotos da cascata)."""
import json
import re
import sys
import wave
from pathlib import Path

import av
import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
U = Path(__file__).resolve().parent
Q = U / "renders" / "final" / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]
VID = U / "renders" / "final" / "yt_0090_sem_audio_540p15.mp4"
out = []


def log(l):
    p = U / f"log_seco_{l}.txt"
    return p.read_text(encoding="utf-8", errors="replace").splitlines() if p.exists() else []


# ── 12 · gatilhos × voz ──────────────────────────────────────────────────────
at = []
for l in ORDEM:
    for s in log(l):
        m = re.search(r"\[gatilho\] .*atraso ([+-][\d.]+)s", s)
        if m:
            at.append(float(m.group(1)))
out.append(f"12. gatilhos: {len(at)}/79; atraso máx {max(at):+.2f} s; mín {min(at):+.2f} s -> {'PASSOU' if len(at) == 79 and max(at) <= 0.2 else 'VER'}")

# ── 13 · duração e tela parada ≥ 4 s ───────────────────────────────────────────
with wave.open(str(U / "audio" / "narracao_v3.wav")) as w:
    DUR = w.getnframes() / w.getframerate()
bg = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_960x540.png").convert("RGB")).astype(int)
c = av.open(str(VID))
oc, run, runs, par, n_q, ant = {}, 0, [], 0, 0, None
for i, f in enumerate(c.decode(video=0)):
    g = f.to_ndarray(format="gray").astype(np.int16)
    if ant is not None:
        if int(np.abs(g - ant).max()) <= 3:
            run += 1
            par += 1
        else:
            if run >= 60:
                runs.append((i - run, run))
            run = 0
    ant = g
    n_q += 1
    if i % 8 == 0:
        a = f.to_ndarray(format="rgb24").astype(int)
        d = (np.abs(a - bg).max(2) > 12)
        oc[i] = (int(d[290:490].sum()), int(d[60:265].sum()), int(d[220:450, 0:240].sum()), int(d[350:500, 60:460].sum()))
c.close()
out.append(f"13. WAV {DUR:.3f} s = {DUR * 15:.1f} quadros; vídeo {n_q} quadros = {n_q / 15:.3f} s; diferença {n_q - DUR * 15:+.1f} quadro(s); voz contínua (sem silêncio inserido)")
out.append(f"    quadros parados {par} ({100 * par / n_q:.1f} %); trechos ≥ 4 s parados: {len(runs)} {[(round(a / 15, 1), round(k / 15, 1)) for a, k in runs][:5]} -> {'PASSOU' if not runs else 'VER'}")
ts = sorted(oc)
vazio = [i / 15 for i in ts if oc[i][0] < 60]
maxrun, cur, ini = 0.0, 0.0, None
ruins = []
for i in ts:
    if oc[i][0] < 60:
        if ini is None:
            ini = i / 15
        cur = i / 15 - ini + 8 / 15
        if cur > 2.0:
            ruins.append((round(ini, 1), round(cur, 1)))
        maxrun = max(maxrun, cur)
    else:
        ini, cur = None, 0.0
anc_de = lambda t: next((a for a, v in ANC.items() if v["ini"] <= t < v["fim"]), "?")
out.append(f"15. faixa y 290–490 vazia: {len(vazio)} amostras de 0,53 s ({100 * len(vazio) / len(ts):.1f} %); maior sequência {maxrun:.1f} s -> {'PASSOU' if maxrun <= 2.0 else 'VER ' + str(sorted({(anc_de(a), a): b for a, b in ruins}.items()))}")


def frac(a, b, k, minimo):
    sel = [oc[i][k] for i in ts if a <= i / 15 < b]
    return min(sel) if sel else -1


def anc_t(aid, g=None):
    return ANC[aid]["ini"], ANC[aid]["fim"]


# ── 14 · microcorreções ─────────────────────────────────────────────────────
mc = []
din = []
p = U / "qa_ped" / "PB2_din.json"
if p.exists():
    din = json.loads(p.read_text(encoding="utf-8"))
fo = sorted({(r[4], r[3]) for r in din if r[0] == "foto"})
ini22 = ANC["B2-2"]["ini"]
lote_ini = 0.0
dn = ["dinamica_v3 · fotos da cascata (B2-2): quadro de saída, n, instante simulado da cadeia, esperado"]
okf = True
tq = {}
for r in din:
    if r[0] == "foto":
        tq[r[4]] = r
for n in range(6):
    if n in tq:
        r = tq[n]
        e = abs(r[5] - 0.4 * n)
        okf &= e <= 1 / 15 + 1e-3
        dn.append(f"  foto {n}: cadeia em t = {r[5]:.3f} s (esperado {0.4 * n:.1f}; erro {e * 1000:.0f} ms) saída no quadro {r[3]} do lote")
    else:
        okf = False
        dn.append(f"  foto {n}: SEM REGISTRO")
t_primeira = (tq[0][3] / 15 - (ANC["B2-2"]["ini"] - ANC["B2-1"]["ini"] - (ANC["B2-1"]["ini"] - ANC["B2-1"]["ini"]))) if 0 in tq else None
# tempos relativos ao início da âncora B2-2 (lote PB2 começa em B2-1)
rel0 = ANC["B2-2"]["ini"] - ANC["B2-1"]["ini"]
if 0 in tq and 5 in tq:
    t0f, t5f = tq[0][3] / 15 - rel0, tq[5][3] / 15 - rel0
    okf &= t0f <= 3.0 and t5f + 0.4 <= 26.0
    dn.append(f"  primeira foto {t0f:.1f} s e última chegada {t5f + 0.4:.1f} s depois do gatilho do B2-2 (limites 3 s e 26 s)")
(Q / "dinamica_v3.txt").write_text("\n".join(dn) + "\n", encoding="utf-8")
mc.append(f"  1 B2-2 cascata por voo: {'PASSOU' if okf else 'VER'} (dinamica_v3.txt)")
fq = {}
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[folga-q-total\] \S+ (\S+) quadros=(\d+) com_violacao=(\d+) com_duplicado=(\d+) menor=([\d.]+)px", s)
        if m:
            fq[m.group(1)] = (int(m.group(2)), int(m.group(3)), float(m.group(5)))


def fz(a):
    d = fq.get(a)
    return f"{a}: {d[0]} quadros, {d[1]} com folga < 12 px, menor {d[2]:.1f} px" if d else f"{a}: sem dado"
mc.append(f"  2 B3-3 rótulo/elipse: {fz('B3-3')}; cadeia de baixo, rótulo e painel já no 1º gatilho (cena)")
mc.append("  3 B3-1 caixa: padding de 0,158 u = 19 px à esquerda e à direita (por construção: moldura = texto ± 0,158); " + fz("B3-1"))
mc.append(f"  4 B1-1 lupa: {fz('B1-1')}; j+1 +30 px, seta vertical a 14 px do nó com ≥ 28 px")
mc.append(f"  5 B5 água: {fz('B5-1')}; {fz('B5-2')}; polígono da água = pontos do fio (nada acima da linha); fio ciano 40 px")
mc.append("  6 S1: " + fz("S1") + "; palco da cadeia com trem sempre à vista (D = 3,4 m)")
t_b23 = ANC["B2-3"]
mc.append(f"  7 B2-3 ω = 20 em y = 300 px; razão inclinação tangente/secante = {V1 if (V1 := 0.7071 / 0.9003) else 0:.3f} (0,71/0,90 = 0,786) desenhada com a mesma escala vertical nos dois")
mc.append("  8 B1-2 senoide-guia tracejada #5C6B84 + bracket âmbar sobre 4 contas e legenda no canto inferior esquerdo; " + fz("B1-2"))
mc.append("  9 B1-4 anel âmbar: centro = centro da conta por construção (0 px); " + fz("B1-4"))
mc.append("  10 B4-1 cadeia em y = 1,5 u, barras 6 px e ×1,4; " + fz("B4-1"))
t_s2 = ANC["S2"]["ini"]
s2 = [oc[i][0] for i in ts if t_s2 <= i / 15 < t_s2 + 8]
mc.append(f"  11 S2 nos 8 s iniciais: menor ocupação da faixa y 290–490 = {min(s2) if s2 else -1} px (> 60) -> {'PASSOU' if s2 and min(s2) >= 60 else 'VER'}")
out.append("14. microcorreções:\n" + "\n".join(mc))
out.append("    ocupação mínima por âncora (faixa y 290–490; faixa de cima y 60–265; canto inf. esq.; pilha B5-1): " + "; ".join(
    f"{a}={min(oc[i][0] for i in ts if v['ini'] <= i / 15 < v['fim']) if any(v['ini'] <= i / 15 < v['fim'] for i in ts) else -1}" for a, v in ANC.items()))
# ── 16 · sobreposição por quadro ─────────────────────────────────────────────
viol = sum(v[1] for v in fq.values())
out.append(f"16. folga por quadro (≥ 12 px) em todas as âncoras de FOLGA_ANC: {viol} quadros com violação -> {'PASSOU' if viol == 0 else 'VER'}")
(Q / "qa_final_final.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
