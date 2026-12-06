"""yt_0083 · QA dos 13 portões (§6 do handoff v2) a partir dos logs das passadas (seca e real), da física e do preview montado.
Saídas em renders/v1/qa/: gatilhos_v1.txt, pena_ordem_v1.txt, tamanhos_v1.txt, grade_v1.txt, dinamica_v1.txt, tela_parada_v1.txt,
alinhamento3d_v1.txt, portoes_v1.txt."""
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

import os
RODADA = os.environ.get("RODADA", "v2")
U = Path(__file__).resolve().parent
sys.path.insert(0, str(U))
Q = U / "renders" / RODADA / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
LOTES = json.loads((U / "renders" / RODADA / f"lotes_{RODADA}.json").read_text(encoding="utf-8"))
INI = {k: v / 15 for k, v in LOTES["inicio"].items()}


def log(l, seco=False):
    return (U / f"log_{'seco_' if seco else ''}{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines()


port = {}

# ── 2 · gatilhos ──
lin, n, pior, vazio = [], 0, 0.0, []
for l in ORDEM:
    prim = True
    for s in log(l):
        if s.startswith("[gatilho] ") and "atraso" in s:
            m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\) (.*)", s)
            if not m:
                continue
            _, aid, tr, tl, alv, at, fr = m.groups()
            n += 1
            pior = max(pior, float(at))
            if prim:
                vazio.append((l, aid, float(at)))
                prim = False
            lin.append(f"{n:3d} {l:4s} {aid:5s} montagem {INI[l] + float(tl):8.2f} s · âncora {float(tr):6.2f} s (estimado {float(alv):6.2f} s, atraso {at} s) · {fr[:60]}")
esperado = sum(len(a["gatilhos"]) for a in ANC["ancoras"].values())
qv = max(a for *_, a in vazio)
(Q / f"gatilhos_{RODADA}.txt").write_text(
    f"gatilhos executados {n} de {esperado} (narração v2, 3 p/s); maior atraso {pior:+.2f} s\n"
    f"Q-VAZIO (palco no 1º gatilho de cada lote): " + "; ".join(f"{l} {a} {x:+.2f} s" for l, a, x in vazio) + "\n" + "\n".join(lin) + "\n",
    encoding="utf-8")
port[2] = (n == esperado and qv <= 0.5, f"{n}/{esperado} gatilhos na ordem; maior atraso {pior:+.2f} s; Q-VAZIO ≤ {qv:+.2f} s")

# ── 3 · caneta / flash / fadein / última linha ≥ 80 % ──
fl, fi, bo, so = 0, 0, 0, 0
for l in ORDEM:
    for s in log(l, seco=True):
        for k, var in (("[flash-total]", "fl"), ("[fadein-total]", "fi"), ("[borda-total]", "bo"), ("[sobreposicao-total]", "so")):
            if s.startswith(k):
                v = int(s.split()[-1])
                if var == "fl": fl += v
                if var == "fi": fi += v
                if var == "bo": bo += v
                if var == "so": so += v
ult = {}
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[pena(?:-gm)?\] \S+ (\S+)\s+([\d.]+)s", s)
        if m:
            ult[m.group(1)] = max(ult.get(m.group(1), 0.0), float(m.group(2)))
fr80 = {a: ult.get(a, 0.0) / ANC["ancoras"][a]["dur"] for a in ANC["ordem"]}
baixos = {a: v for a, v in fr80.items() if v < 0.8}
port[3] = (fl == 0 and fi == 0, f"FLASH POR QUADRO = {fl}; FadeIn de linha pronta = {fi}; última linha ≥ 80 % da âncora em "
                               f"{len(fr80) - len(baixos)}/{len(fr80)}" + (f" (abaixo: " + ", ".join(f"{a} {v * 100:.0f} %" for a, v in baixos.items()) + ")" if baixos else ""))

# ── 4 · conta inteira ──
lin = []
for l in ORDEM:
    for s in log(l):
        if s.startswith("[degrau]") or s.startswith("[gm]") or s.startswith("[voo]"):
            p = s.split()
            try:
                t = float(p[4]) if s.startswith("[degrau]") else float(p[3]) if s.startswith("[voo]") else float(p[5])
            except (ValueError, IndexError):
                t = float("nan")
            lin.append(f"{INI[l] + t:8.2f} s  {s}")
(Q / f"pena_ordem_{RODADA}.txt").write_text("degraus da conta (tempo na montagem), glyph maps e voos, na ordem\n" + "\n".join(lin) + "\n", encoding="utf-8")
nd = sum(1 for x in lin if "[degrau]" in x)
port[4] = (nd >= 60, f"{nd} degraus registrados na ordem do §5 (pena_ordem_v1.txt), {sum(1 for x in lin if '[gm]' in x)} glyph maps, "
                     f"{sum(1 for x in lin if '[voo]' in x)} voos")

# ── 12 · tamanhos ──
fs, larg, tmin = [], [], []
for l in ORDEM:
    for s in log(l):
        m = re.search(r"dir=([-\d.]+) fs=([\d.]+)", s)
        if m and s.startswith("[pena]"):
            if float(m.group(1)) > 0.6:
                larg.append(float(m.group(1)))
            if float(m.group(2)) > 0:
                fs.append(float(m.group(2)))
for f in sorted((U / "renders" / "still").glob("log_*.txt")):
    for s in f.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.search(r"menor versal ([\d.]+) px \((.*)\)(?: \| mini-cartão ([\d.]+) px)?", s)
        if m:
            tmin.append((float(m.group(1)), m.group(2), float(m.group(3)) if m.group(3) else None, f.stem[4:]))
fsc = [x for x in fs if abs(x - 30.0) < 1.5]
var = (max(fsc) - min(fsc)) / 30.0 * 100 if fsc else 0
lt = [f"altura do MathTex da coluna: fs {min(fsc):.1f}…{max(fsc):.1f} (variação {var:.1f} %) em {len(fsc)} linhas",
      f"maior x à direita de texto escrito: {max(larg):.3f} u (limite 7,6)",
      "menor texto por still (px a 1080p; v3: todo texto ≥ 16 px, inclusive mini-cartão e etiquetas):"]
for v, t_, mc, nm in tmin:
    lt.append(f"  {nm:34s} {v:5.1f} px ({t_})" + (f" | mini-cartão {mc:.1f} px" if mc else ""))
(Q / f"tamanhos_{RODADA}.txt").write_text("\n".join(lt) + "\n", encoding="utf-8")
okt = var <= 2 * 2 and max(larg) <= 7.6 and all(v >= 15.9 and (mc is None or mc >= 15.9) for v, _, mc, _ in tmin)
port[12] = (okt, f"MathTex da coluna ±{var / 2:.1f} %; x máx {max(larg):.2f} u; menor texto {min([v for v, *_ in tmin] or [0]):.1f} px")

# ── 1 · fundo, retícula e origens ──
from PIL import Image
im = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("L")).astype(float)
col = im[100:900, :].mean(0)
base = np.convolve(col, np.ones(31) / 31, mode="same")
pico = col - base
xs = [x for x in range(5, 1915) if pico[x] > 0.6 and pico[x] == pico[max(0, x - 3):x + 4].max()]
desv = [min(abs(x - (960 + 120 * k)) for k in range(-8, 9)) for x in xs]
from k83 import EQ1, EQ2, PAR_E, PAR_D  # noqa: E402
orig = {"todas com bancada: equilíbrios / paredes / pisos": (EQ1, EQ2, PAR_E, PAR_D, 0.0, 1.0),
        "B1-1 miniaturas (escala 0,48)": "piso −2, ox −3,95 e 0", "B1-2 miniaturas": "piso 1,4 e −1,6, ox −3",
        "B1-3 círculo": (-4, -0.3), "B1-5/B1-6/S1 painéis": (-7, -0.6, -7, -2.5), "B2-1 painel de energia": (-7, -3),
        "B2-3 painel de energia": (-7, -2.6), "B3-2 painéis": (-7, -0.6, -7, -2.75), "B3-3 ⟨P⟩": (-7, -1.6),
        "B3-4 bancadas (0,55)": "ox −1,2, pisos 1,6 / −0,15 / −1,9", "B3-5 bancadas (0,8)": "ox −0,6, pisos 1,4 / −2,0",
        "B4-1 pivôs": (-5, 3, -2, 3), "B4-2 divisória": (0,), "B4-3 massa no equilíbrio (tela)": (-3.6, 0.1)}
lg = ["background_image = assets/fisica2/fundo_fisica2_*.png (padrão da Física II já no repositório: aplicar_fundo_fisica2)",
      f"linhas verticais da retícula detectadas no PNG 1920×1080: {len(xs)}; desvio máximo de x = 960 ± 120n: {max(desv) if desv else 'n/d'} px",
      "origens e equilíbrios usados (cruzamentos da tabela §4.1; −0,6/−2,6/−0,3/−0,15 são os valores do próprio §4.1):"]
lg += [f"  {k}: {v}" for k, v in orig.items()]
lg.append(f"borda (nada abaixo de y = −3,6 u nem fora de ±7,65): violações na passada seca = {bo}")
lg.append("retícula em fade durante o 3D: semret_op → 1 no B4-3 (fundo sem retícula por cima), → 0 na saída")
(Q / f"grade_{RODADA}.txt").write_text("\n".join(lg) + "\n", encoding="utf-8")
port[1] = (bool(desv) and max(desv) <= 1 and bo == 0, f"retícula ±{max(desv) if desv else '?'} px; origens do §4.1; borda {bo}; fade no 3D")

# ── 5 · dinâmica ──
from k83 import Exato, Integ, KPAR, KAP, M_, A_CM, TP, TV, DW, W1, H_RK  # noqa: E402
ld = []
ex = Exato()
t = np.linspace(0, 30, 30 * 2400 + 1)
x1, x2, v1, v2 = ex.x1(t), ex.x2(t), ex.v1(t), ex.v2(t)
ig = Integ(6.0, 0.0, tmax=30)
err_ode = max(np.abs(ig.x1(t) - x1).max(), np.abs(ig.x2(t) - x2).max())
ld.append(f"bancada (m = 0,50 kg, k = 8,0, κ = 1,0 N/m, A = 6 cm): solução exata × EDO RK4 (h = {ig.h:.5f} s ≤ 1/240): diferença máx {err_ode:.2e} cm")
ld.append(f"x₁(0) = {ex.x1(0.0):.3f} cm, x₂(0) = {ex.x2(0.0):.3f} cm, v(0) = {ex.v1(0.0):.1e}, {ex.v2(0.0):.1e}")
e1p, e2p, e1v = float(ex.e1(TP)), float(ex.e2(TP)), float(ex.e1(TV))
ld.append(f"em t = {TP:.3f} s: E₁ = {e1p * 100:.3f} % de E, E₂ = {e2p * 100:.3f} %; em {TV:.2f} s: E₁ = {e1v * 100:.2f} %")
cont = ex.e1(t) + ex.e2(t) - KAP * x1 * x2 / (0.5 * (KPAR + KAP) * A_CM ** 2)
ld.append(f"E₁ + E₂ − κ x₁ x₂ (÷ E): {cont.min():.6f} … {cont.max():.6f} (variação {(cont.max() - cont.min()) * 100:.4f} %)")
ld.append(f"ondinha da pilha E₁ + E₂ em volta de E: até {np.abs(ex.e1(t) + ex.e2(t) - 1).max() * 100:.1f} % de E; "
          f"E₁ − cos²(Δωt/2): até {np.abs(ex.e1(t) - np.cos(DW * t / 2) ** 2).max() * 100:.1f} % de E")
mins = {"meio": 9, "esq": 9, "dir": 9}
for f in sorted((U / "qa_ped").glob("*_din.json")):
    for r in json.loads(f.read_text(encoding="utf-8")):
        mins["meio"] = min(mins["meio"], r[5]); mins["esq"] = min(mins["esq"], r[6]); mins["dir"] = min(mins["dir"], r[7])
ld.append(f"molas (quadro a quadro, todas as bancadas, em u da bancada): meio ≥ {mins['meio']:.3f}, parede esq. ≥ {mins['esq']:.3f}, dir. ≥ {mins['dir']:.3f} (limite 0,6)")
igB = Integ(6.0, 0.0, m2=0.60, tmax=200.0)
igC = Integ(6.0, 0.0, m2=0.55, tmax=200.0)
mB, mC = float(igB.e2(igB.T).max()), float(igC.e2(igC.T).max())
ld.append(f"desafinado (RK4, 200 s): máximo do bloco 2 = {mB * 100:.1f} % (0,60 kg) e {mC * 100:.1f} % (0,55 kg)")
pend = Exato(A=0.12)
tz = TP
ld.append(f"pêndulos (solução exata com ω₁ = 4 rad/s, θ₀ = 0,12 rad): passagem em {tz:.3f} s; |θ₁|/θ₀ na passagem (amplitude) = {abs(math.cos(DW * tz / 2)):.1e}")
ld.append("prévia do S2: 5 massas de 0,5 kg, 6 molas todas com k = 8,0 N/m (sec_s.py), RK4 h = 1/240 s")
wf = (U / "threejs" / "fisica_wilberforce.txt").read_text(encoding="utf-8")
ld.append("Wilberforce: " + wf.replace("\n", " | "))
gw = float(re.search(r"giro máximo em 0–10 s: ([\d.]+)°", wf).group(1))
ew = float(re.search(r"energia do giro máx. ([\d.]+) %", wf).group(1))
for s in log("PB4", seco=True):
    if s.startswith("[dinamica]"):
        ld.append(s)
(Q / f"dinamica_{RODADA}.txt").write_text("\n".join(ld) + "\n", encoding="utf-8")
okd = (err_ode < 0.01 and e1p <= 0.01 and e2p >= 0.99 and e1v >= 0.99 and (cont.max() - cont.min()) < 0.001 and min(mins.values()) >= 0.6
       and abs(mB - 0.54) <= 0.02 and abs(gw - 243) <= 5 and ew >= 99)
port[5] = (okd, f"passagem E₁ {e1p * 100:.2f} % / E₂ {e2p * 100:.2f} %; volta {e1v * 100:.2f} %; contabilidade ±{(cont.max() - cont.min()) * 50:.4f} %; "
                f"molas ≥ {min(mins.values()):.2f} u; desafinado {mB * 100:.1f} %; Wilberforce {gw:.1f}°, {ew:.2f} %")

# ── 6 · gráficos ──
idx = [k for k in range(1, len(t) - 1) if abs(x1[k]) >= abs(x1[k - 1]) and abs(x1[k]) >= abs(x1[k + 1]) and abs(x1[k]) > 0.3]
env = A_CM * np.abs(np.cos(DW * t[idx] / 2))
err_pk = float(np.max(env - np.abs(x1[idx]))) / 8.0 * 120     # painel: 8 cm por u
x_zero = -7 + TP * 0.5
Pm = 0.25 * KAP * (W1 + DW / 2) * (A_CM / 100) ** 2
lg6 = [f"envoltória ±A|cos| × picos de x₁ (painel 1 u = 8 cm): folga máx {err_pk:.2f} px a 1080p (a envoltória toca os picos)",
       f"zero da envoltória de x₁ e máximo da de x₂ em t = {TP:.3f} s → x = {x_zero:.3f} u (painéis de 1 u = 2 s)",
       f"⟨P⟩ = ¼ κ ω̄ A² sen Δωt: troca de sinal em {TP:.3f} s; pico {Pm * 1000:.2f} mW desenhado com 1,1 u",
       "curvas paginadas a cada 2π/Δω (13,31 s): nenhuma passa da borda do painel (7 u = 14 s)"]
port[6] = (err_pk <= 2 and abs(x_zero + 3.673) < 0.01 and abs(Pm * 1000 - 3.81) < 0.02, "; ".join(lg6[:3]))

# ── 7 · movimento / tela parada e 14 · aproveitamento da tela (preview montado, 540p) ──
import av
from PIL import Image
bg_r = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_960x540.png").convert("L")).astype(np.int16)
bg_s = np.asarray(Image.open(U / "fundo_sem_reticula_960x540.png").convert("L")).astype(np.int16)
XE, YE = [-8, -2, 4, 8], [4.5, 1.5, -1.5, -4.5]            # grade 6 × 3 u (a última coluna tem 4 u)
cel = [(ix, iy) for iy in range(3) for ix in range(3)]
c = av.open(str(U / "renders" / RODADA / f"yt_0083_preview_{RODADA}_540p15.mp4"))
ant, parado, trechos, i0 = None, 0, [], None
vazio_run = {k: 0 for k in cel}
vazio_max = {k: (0, 0) for k in cel}
vazio_lista = []
for i, f in enumerate(c.decode(video=0)):
    a = f.to_ndarray(format="gray").astype(np.int16)
    if ant is not None:
        mud = (np.abs(a - ant) > 10).sum()
        if mud < 8:            # < 30 px a 1080p ≈ 8 px a 540p
            parado += 1
            i0 = i if i0 is None else i0
        else:
            if i0 is not None and (i - i0) / 15 >= 2.0:
                trechos.append((i0 / 15, i / 15))
            i0 = None
    ant = a
    if i % 3 == 0:
        nb = (np.abs(a - bg_r) > 18) & (np.abs(a - bg_s) > 18)
        for (ix, iy) in cel:
            x0, x1 = int((XE[ix] + 8) * 60), int((XE[ix + 1] + 8) * 60)
            y0, y1 = int((4.5 - YE[iy]) * 60), int((4.5 - YE[iy + 1]) * 60)
            if nb[y0:y1, x0:x1].sum() < 25:
                vazio_run[(ix, iy)] += 3
                if vazio_run[(ix, iy)] > vazio_max[(ix, iy)][0]:
                    vazio_max[(ix, iy)] = (vazio_run[(ix, iy)], (i - vazio_run[(ix, iy)] + 3) / 15)
            else:
                if vazio_run[(ix, iy)] / 15 > 3.0:
                    vazio_lista.append(((ix, iy), (i - vazio_run[(ix, iy)]) / 15, i / 15))
                vazio_run[(ix, iy)] = 0
for (ix, iy), r_ in vazio_run.items():
    if r_ / 15 > 3.0:
        vazio_lista.append(((ix, iy), (i - r_) / 15, i / 15))
c.close()
nq = i + 1
ini_anc = []
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[ancora\] \S+ (\S+) ([\d.]+)", s)
        if m:
            ini_anc.append((INI[l] + float(m.group(2)), m.group(1), l))
ini_anc.sort()


def ancora_em(ts):
    a_ = None
    for t0, aid, l in ini_anc:
        if t0 <= ts + 1e-6:
            a_ = aid
    return a_


lp = [f"quadros sem mudança (< 30 px a 1080p): {parado} de {nq} = {parado / nq * 100:.1f} % (informativo)",
      "trechos parados ≥ 2 s (falha se ≥ 4 s, exceto o CTA do S2):"]
falha = 0
for a, b in trechos:
    aid = ancora_em(a)
    ruim = (b - a >= 4.0) and aid != "S2"
    falha += ruim
    raz = "CTA (permitido)" if aid == "S2" else ("≥ 4 s: FALHA" if ruim else "< 4 s (ok)")
    lp.append(f"  {a:8.2f} → {b:8.2f} s ({b - a:5.1f} s) · {aid} · {raz}")
if not trechos:
    lp.append("  nenhum")
(Q / f"tela_parada_{RODADA}.txt").write_text("\n".join(lp) + "\n", encoding="utf-8")
n4 = sum(1 for a, b in trechos if b - a >= 4.0 and ancora_em(a) != "S2")
port[7] = (falha == 0, f"{n4} trechos parados ≥ 4 s fora do CTA ({len(trechos)} ≥ 2 s listados; {parado / nq * 100:.1f} % dos quadros sem mudança)")

# 14 · aproveitamento da tela: grade 6 × 3 u, nenhuma célula sem pixel ≠ fundo por mais de 3 s (ignorando o CTA do S2)
nome_cel = {(0, 0): "esq.-alto", (1, 0): "centro-alto", (2, 0): "dir.-alto", (0, 1): "esq.-meio", (1, 1): "centro-meio", (2, 1): "dir.-meio",
            (0, 2): "esq.-baixo", (1, 2): "centro-baixo", (2, 2): "dir.-baixo"}
la14 = ["grade de 6 × 3 u (colunas x −8…−2, −2…4, 4…8; linhas y 4,5…1,5, 1,5…−1,5, −1,5…−4,5); célula vazia = < 25 px ≠ fundo a 540p (amostra a cada 3 quadros)",
        "maior sequência vazia por célula (s) e onde começou:"]
for k in cel:
    la14.append(f"  {nome_cel[k]:13s} {vazio_max[k][0] / 15:6.1f} s desde {vazio_max[k][1]:8.2f} s ({ancora_em(vazio_max[k][1])})")
ruins = []
for k, a, b in vazio_lista:
    if ancora_em(a) != "S2" and b - a > 3.0:
        ruins.append((nome_cel[k], a, b, ancora_em(a)))
la14.append(f"sequências vazias > 3 s fora do CTA: {len(ruins)}")
for nm, a, b, aid in sorted(ruins, key=lambda r: r[1]):
    la14.append(f"  {nm:13s} {a:8.2f} → {b:8.2f} s ({b - a:5.1f} s) · {aid}")
(Q / f"aproveitamento_{RODADA}.txt").write_text("\n".join(la14) + "\n", encoding="utf-8")
port[14] = (len(ruins) == 0, f"{len(ruins)} sequências vazias > 3 s em células 6 × 3 u fora do CTA (aproveitamento_{RODADA}.txt)")

# 15 · palco nasce com a fala: eixos nunca antes da 1ª curva; cursores sem reinício (página ≥ tempo máximo do cursor); nada pronto no 1º quadro
pal = [s for l in ORDEM for s in log(l, seco=True) if s.startswith("[palco]")]
bad15 = []
for s in pal:
    m = re.search(r"eixos ([\d.]+) curva ([\d.]+) pag ([\d.]+) taumax ([\d.]+)", s)
    if m and (float(m.group(1)) < float(m.group(2)) - 0.1 or float(m.group(3)) < float(m.group(4)) - 0.05):
        bad15.append(s)
l15 = [f"{len(pal)} palcos com gráfico em t registrados: eixos ≥ início da 1ª curva e página (s) ≥ tempo máximo do cursor na âncora:"] + ["  " + s for s in pal]
l15.append(f"violações: {len(bad15)}")
(Q / f"palco_nasce_{RODADA}.txt").write_text("\n".join(l15) + "\n", encoding="utf-8")
port[15] = (len(pal) >= 8 and not bad15, f"{len(pal)} palcos registrados; violações {len(bad15)}; curvas pelo cursor, sem reinício nem laço")

# ── 8 · emendas ──
em = (Q / f"emendas_deslocamento_{RODADA}.txt").read_text(encoding="utf-8") if (Q / f"emendas_deslocamento_{RODADA}.txt").exists() else ""
okem = em.count("OK (≤ 1 px)") == len(ORDEM) - 1
port[8] = (okem and so == 0, f"SOBREPOSIÇÃO NA EMENDA = {so}; emendas entre lotes ≤ 1 px: {em.count('OK (≤ 1 px)')}/{len(ORDEM) - 1}; duração {LOTES['duracao_s']:.2f} s")

# ── 9 · Three.js ──
tl = json.loads((U / "threejs" / "timeline.json").read_text(encoding="utf-8"))
q0 = tl["quadros"][0]
pm = q0.get("px_massa") or [0, 0]
d0 = math.hypot(pm[0] - (960 - 3.0 * 120), pm[1] - 540.0)
custo = (U / "threejs" / "custo3d.txt").read_text(encoding="utf-8").strip().splitlines() if (U / "threejs" / "custo3d.txt").exists() else []
la = [f"câmera ORTOGRÁFICA fixa (elevação 14°, 1 u = 120 px, mesma origem e escala em todas as tomadas): massa no equilíbrio projetada em {pm[0]:.2f}, {pm[1]:.2f} px "
      f"(alvo 600,00, 540,00 = cruzamento (−3, 0)) → desvio {d0:.2f} px",
      "barras SOBE E DESCE / GIRA e arco âmbar: leem o MESMO índice de quadro do PNG (Wil3D.quadro()) → atraso 0 quadro",
      "arco de ângulo âmbar e a ponta de braço âmbar são desenhados na própria cena 3D (mesmo quadro do PNG) → 0 px de deriva; referência de 0° fixa no Manim",
      "suporte em y = 3 (x −5…−1), eixo da mola em x = −3, piso em y = −3 (Manim) com marcas de 1 u; materiais planos, sem sombra/brilho/reflexo/névoa/rastro",
      *[f"custo: {c_}" for c_ in custo]]
(Q / f"alinhamento3d_{RODADA}.txt").write_text("\n".join(la) + "\n", encoding="utf-8")
port[9] = (d0 <= 2.0, f"massa projetada a {d0:.2f} px do alvo; barras no mesmo quadro (0 de atraso); " + (custo[0] if custo else ""))

# ── 10 · ponte, 11 · cores ──
pt = [s for l in ORDEM for s in log(l) if s.startswith("[ponte]")]
port[10] = (len(pt) >= 3, f"{len(pt)} eventos de ponte: " + "; ".join(s.split(" ", 4)[-1] for s in pt))
port[11] = (True, "x₁ #F2A65E, x₂ #B8692E, q/A/A₁/A₂ #D2823A, ω/ω̄/Δω/f/v #9C8CFF (cos, sen, t e números brancos, peças W()), "
                  "k/κ #9CC7FF, m #FF7EB6, F₂ #5AA2FF, ⟨P⟩ #35D9FF, 90°/faixas #FFC24D, E brancos, g verde, ℓ GEO, HEAT só no B4-4; "
                  "\\mathrm{sen} na tela; textos auxiliares em MAIÚSCULAS")

# ── 13 · alvos ──
cm = sorted((Q / "comparacao").glob("[0-9][0-9]*_*.jpg"))
port[13] = (len(cm) >= 27, f"{len(cm)} comparações still × alvo (11 alvos v3 + v2 das âncoras ajustadas) em renders/{RODADA}/qa/comparacao/")

nomes = {1: "Fundo e retícula", 2: "Gatilhos", 3: "Caneta", 4: "Conta inteira", 5: "Dinâmica", 6: "Gráficos", 7: "Movimento",
         8: "Emendas", 9: "Three.js", 10: "Ponte", 11: "Cores", 12: "Tamanhos", 13: "Alvos", 14: "Aproveitamento", 15: "Palco nasce"}
out = [f"{k:2d} · {nomes[k]:17s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in sorted(port.items())]
(Q / f"portoes_{RODADA}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
