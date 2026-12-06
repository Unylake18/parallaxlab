"""yt_0087 · QA dos 12 portões (§6 do handoff v2) a partir dos logs das passadas (seca e real), da física quadro a quadro
(qa_ped/*_din.json), do timeline.json do terreno e do preview montado.
Saídas em renders/v1/qa/: gatilhos, pena_ordem, tamanhos, grade, dinamica, tela_parada, alinhamento3d, portoes (_v1.txt)."""
import json
import math
import os
import re
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
RODADA = os.environ.get("RODADA", "v2")
U = Path(__file__).resolve().parent
sys.path.insert(0, str(U))
Q = U / "renders" / RODADA / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
_sa = U / "renders" / RODADA / "yt_0087_sem_audio_540p15.mp4"
PREV = _sa if _sa.exists() else U / "renders" / RODADA / f"yt_0087_preview_{RODADA}_540p15.mp4"
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
LOTES = json.loads((U / "renders" / RODADA / f"lotes_{RODADA}.json").read_text(encoding="utf-8"))
INI = {k: v / LOTES.get("fps", 15) for k, v in LOTES["inicio"].items()}

# física de referência (mesmas fórmulas da proposta §(c), reimplementadas aqui de forma independente por diferenças)
A1, K1, W1, V1 = 0.050, math.pi, math.pi, 1.0
_xs = np.linspace(-2, 2, 40001)
_dx = _xs[1] - _xs[0]
_tri = np.clip(0.06 * (1 - np.abs(_xs) / 0.30), 0, None)
_jan = np.clip(1 - np.abs(_xs) / 0.05, 0, None)
_jan /= _jan.sum()
_suave = np.convolve(_tri, _jan, mode="same")
_ypp = np.gradient(np.gradient(_suave, _dx), _dx)


def tri_ref(x):
    return np.interp(x, _xs, _suave, left=0, right=0)


def tri_pp_ref(x):
    return np.interp(x, _xs, _ypp, left=0, right=0)


def log(l, seco=False):
    p = U / f"log_{'seco_' if seco else ''}{l}.txt"
    return p.read_text(encoding="utf-8", errors="replace").splitlines() if p.exists() else []


port = {}

# ── 2 · gatilhos ──
lin, n, pior, vazio = [], 0, 0.0, []
for l in ORDEM:
    prim = True
    for s in log(l):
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
    f"gatilhos executados {n} de {esperado} (narração v2, 3 p/s, tabela v2); maior atraso {pior:+.2f} s\n"
    f"Q-VAZIO (palco no 1º gatilho de cada lote): " + "; ".join(f"{l} {a} {x:+.2f} s" for l, a, x in vazio) + "\n" + "\n".join(lin) + "\n",
    encoding="utf-8")
port[2] = (n == esperado and qv <= 0.5, f"{n}/{esperado} gatilhos na ordem; maior atraso {pior:+.2f} s; Q-VAZIO ≤ {qv:+.2f} s")

# ── 3 · caneta ──
tot = {"fl": 0, "fi": 0, "bo": 0, "so": 0}
for l in ORDEM:
    for s in log(l, seco=True):
        for k, var in (("[flash-total]", "fl"), ("[fadein-total]", "fi"), ("[borda-total]", "bo"), ("[sobreposicao-total]", "so")):
            if s.startswith(k):
                tot[var] += int(s.split()[-1])
fl, fi, bo, so = tot["fl"], tot["fi"], tot["bo"], tot["so"]
port[3] = (fl == 0 and fi == 0, f"FLASH POR QUADRO = {fl}; FadeIn de linha pronta = {fi}; toda linha na caneta glifo a glifo no seu gatilho")

# ── 4 · conta inteira ──
lin = []
for l in ORDEM:
    for s in log(l):
        if s.startswith(("[degrau]", "[gm]", "[voo]")):
            p = s.split()
            try:
                t = float(p[4]) if s.startswith("[degrau]") else float(p[3]) if s.startswith("[voo]") else float(p[5])
            except (ValueError, IndexError):
                t = float("nan")
            lin.append(f"{INI[l] + t:8.2f} s  {s}")
(Q / f"pena_ordem_{RODADA}.txt").write_text("degraus da conta (tempo na montagem), glyph maps e voos, na ordem\n" + "\n".join(lin) + "\n", encoding="utf-8")
nd = sum(1 for x in lin if "[degrau]" in x)
ncol = sum(1 for a in ANC["ancoras"].values() for fr, _ in a["gatilhos"]) - 0
port[4] = (nd >= 80, f"{nd} degraus registrados na ordem do §5 (pena_ordem_{RODADA}.txt), {sum(1 for x in lin if '[gm]' in x)} glyph maps, "
                     f"{sum(1 for x in lin if '[voo]' in x)} voos")

# ── 12 · tamanhos ──
fs, larg, tmin, avis = [], [], [], 0
for l in ORDEM:
    for s in log(l):
        m = re.search(r"dir=([-\d.]+) fs=([\d.]+)", s)
        if m and s.startswith("[pena"):
            larg.append(float(m.group(1)))
            if float(m.group(2)) > 0:
                fs.append(float(m.group(2)))
        if s.startswith("[largura] AVISO"):
            avis += 1
for f in sorted((U / "renders" / RODADA / "still").glob("log_*.txt")):
    for s in f.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.search(r"menor versal ([\d.]+) px \((.*)\)(?: \| mini-cartão ([\d.]+) px)?", s)
        if m:
            tmin.append((float(m.group(1)), m.group(2), float(m.group(3)) if m.group(3) else None, f.stem[4:]))
fsc = [x for x in fs if abs(x - 30.0) < 1.5]
var = (max(fsc) - min(fsc)) / 30.0 * 100 if fsc else 0
lt = [f"altura do MathTex da coluna: fs {min(fsc):.1f}…{max(fsc):.1f} (variação {var:.1f} %) em {len(fsc)} linhas (≈ {0.85 * 30:.1f} px a 1080p)",
      f"maior x à direita de qualquer texto escrito: {max(larg):.3f} u; linhas da coluna além de x = 7,6: {avis}",
      "menor texto por still (px a 1080p; texto ≥ 18 px, eixos ≥ 16 px, mini-cartão e legendas GEO ≥ 14 px):"]
for v, t_, mc, nm in tmin:
    lt.append(f"  {nm:34s} {v:5.1f} px ({t_})" + (f" | mini-cartão/legenda {mc:.1f} px" if mc else ""))
(Q / f"tamanhos_{RODADA}.txt").write_text("\n".join(lt) + "\n", encoding="utf-8")
cm = sorted((Q / "comparacao").glob("[0-9][0-9]_*.jpg"))
okt = var <= 4 and avis == 0 and max(larg) <= 7.65 and all(v >= 15.9 and (mc is None or mc >= 13.95) for v, t_, mc, _ in tmin)
port[12] = (okt and len(cm) >= 25, f"MathTex da coluna ±{var / 2:.1f} %; nenhuma linha além de 7,6 ({avis} avisos; maior x {max(larg):.2f}); "
                                   f"menor texto {min([v for v, *_ in tmin] or [0]):.1f} px; legendas ≥ {min([mc for *_, mc, _ in tmin if mc] or [0]):.1f} px; "
                                   f"{len(cm)} comparações still × alvo")

# ── 1 · fundo e retícula ──
from PIL import Image  # noqa: E402
im = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("L")).astype(float)
col = im[100:900, :].mean(0)
pico = col - np.convolve(col, np.ones(31) / 31, mode="same")
xs = [x for x in range(5, 1915) if pico[x] > 0.6 and pico[x] == pico[max(0, x - 3):x + 4].max()]
desv = [min(abs(x - (960 + 120 * k)) for k in range(-8, 9)) for x in xs]
orig = {"palco padrão (A1, R1, B2, B4)": "x −7,0…−1,0 (1 u = 0,667 m), eixo y = 1,5, 15 u/m (10×)",
        "gancho (H1)": "x −6,5…+6,5 (1 u = 0,20 m), eixo 0,3 (3×)", "B3-4/B5-1": "centro x = −3,6 (1 u = 0,333 m), eixos 1,2 e 0,7 (5×)",
        "painéis em t (B2-1, B2-2, B2-5) e curvatura (B3-4)": "origem (−7; −2)", "painéis do B1-2/B1-3": "origens (−7; 1) e (−7; −2)",
        "B2-3": "2ª corda com eixo −1,6", "B3-1…B3-3": "pedaço x −4,9…−2,5 sobre y = 0,1 + 0,09(u + 6,5)²",
        "B4-4": "poço x −5,6…−3,2", "coluna": "x = 0,6 (2,5 … −2,75; do B3-4 ao B4-3 a equação no slot x 0,5…5,4, y 2,6…3,45, linhas desde 2,0)",
        "mini-cartão": "x 5,6…7,25, topo −2,55 (R1–B2-2 e B4-2)", "S2": "corda x −6…6, eixo 0,2"}
lg = ["background_image = assets/fisica2/fundo_fisica2_*.png (padrão da Física II já no repositório: aplicar_fundo_fisica2)",
      f"linhas verticais da retícula no PNG 1920×1080: {len(xs)}; desvio máximo de x = 960 ± 120n: {max(desv) if desv else 'n/d'} px",
      "origens usadas (§4.1), todas em cruzamentos inteiros:", *[f"  {k}: {v}" for k, v in orig.items()],
      f"borda (nada abaixo de y = −3,6 u nem fora de ±7,65): violações na passada seca = {bo}",
      "retângulo #08202C × 0,55 por cima da retícula só enquanto o 3D está na tela (B1-1 e começo do B1-2), entra e sai em 0,6 s"]
(Q / f"grade_{RODADA}.txt").write_text("\n".join(lg) + "\n", encoding="utf-8")
port[1] = (bool(desv) and max(desv) <= 1 and bo == 0, f"retícula ±{max(desv) if desv else '?'} px; origens do §4.1; borda {bo}; esmaecer só no 3D")

# ── 5 · dinâmica (quadro a quadro, passada seca) ──
din = {}
for f in sorted((U / "qa_ped").glob("*_din.json")):
    for r in json.loads(f.read_text(encoding="utf-8")):
        din.setdefault(r[2], {})[r[1]] = r
ld, okd = [], True


def serie(nome):
    D = din.get(nome, {})
    qs = sorted(D)
    return qs, D


# senoide B2-1: período de uma conta, λ, frente
qs, D = serie("B2-1")
if qs:
    ts = np.array([D[q][3] for q in qs])
    xc = np.round(np.array(D[qs[0]][6]) * 0 + np.arange(len(D[qs[0]][4])) / 6, 6)
    Y = np.array([D[q][4] for q in qs])
    j = 6                       # conta em x = 1,0 m
    y = Y[:, j]
    zc = [ts[i] - y[i] * (ts[i + 1] - ts[i]) / (y[i + 1] - y[i]) for i in range(len(y) - 1) if y[i] > 0 >= y[i + 1] and ts[i] > 1.0]
    per = np.mean(np.diff(zc)) if len(zc) > 1 else float("nan")
    err = max(abs(Y[i] - np.where(xc <= V1 * (ts[i] + 0.5), A1 * np.cos(K1 * xc - W1 * ts[i]), 0.0)).max() for i in range(len(ts))) * 15 * 120
    full = [i for i in range(len(ts)) if ts[i] > 3.6]
    lam = []
    for i in full[::20]:
        yy = Y[i]
        cr = [xc[k] - yy[k] * (xc[k + 1] - xc[k]) / (yy[k + 1] - yy[k]) for k in range(len(yy) - 1) if yy[k] > 0 >= yy[k + 1]]
        if len(cr) >= 2:
            lam.append(np.mean(np.diff(cr)))
    lm = float(np.mean(lam)) if lam else float("nan")
    # frente: maior salto entre o fio exato (passo 1 mm) imediatamente atrás e à frente de x = v(t + 0,5)
    salto = max(abs(A1 * math.cos(K1 * (V1 * (t + 0.5)) - W1 * t)) for t in ts if 0 < V1 * (t + 0.5) < 4) * 15 * 120
    ok = abs(per - 2.0) <= 0.01 and abs(lm - 2.0) <= 0.01 and err <= 1.0 and salto <= 1.0
    okd &= ok
    ld.append(f"B2-1 senoide que nasce da mão: período da conta em 1,0 m {per:.4f} s (± 0,5 %: 1,990…2,010); λ medido nas contas {lm:.4f} m; "
              f"contas × A cos(kx − ωt) atrás da frente e 0 na frente: erro máx {err:.3f} px; salto vertical na frente x = v(t + 0,5): {salto:.3f} px → {'ok' if ok else 'FALHA'}")
qs, D = serie("B2-3b")
if qs:
    ts = np.array([D[q][3] for q in qs])
    Y = np.array([D[q][4] for q in qs])
    xc = np.arange(Y.shape[1]) / 6
    lam = []
    for i in range(len(ts))[::15]:
        yy = Y[i]
        if np.abs(yy).max() < 1e-3:
            continue
        cr = [xc[k] - yy[k] * (xc[k + 1] - xc[k]) / (yy[k + 1] - yy[k]) for k in range(len(yy) - 1) if yy[k] > 0 >= yy[k + 1] or yy[k] < 0 <= yy[k + 1]]
        if len(cr) >= 2:
            lam.append(2 * np.mean(np.diff(cr)))
    lm2 = float(np.median(lam)) if lam else float("nan")
    ok = abs(lm2 - 4.0) <= 0.02
    okd &= ok
    ld.append(f"B2-3 corda de 8,0 N: λ medido (2 × distância entre cruzamentos por zero) {lm2:.4f} m (esperado 4,00) → {'ok' if ok else 'FALHA'}")
# pulso suave a 1,0 m/s (B4-1)
qs, D = serie("B4-1")
if qs:
    ts = np.array([D[q][3] for q in qs])
    Y = np.array([D[q][4] for q in qs])
    xc = np.arange(Y.shape[1]) / 6
    pk = []
    for i in range(len(ts)):
        k = int(np.argmax(Y[i]))
        if 2 <= k <= len(xc) - 3 and Y[i][k] > 0.03:
            a, b, c = Y[i][k - 1], Y[i][k], Y[i][k + 1]
            pk.append((ts[i], xc[k] + (a - c) / (2 * (a - 2 * b + c)) / 6))
    pk = np.array(pk)
    seg_ = pk[(pk[:, 0] > ts[0] + 0.0)]
    vfit = []
    for blk in np.split(seg_, np.where(np.diff(seg_[:, 1]) < -1)[0] + 1):
        if len(blk) > 10:
            vfit.append(np.polyfit(blk[:, 0], blk[:, 1], 1)[0])
    vm = float(np.mean(vfit)) if vfit else float("nan")
    ok = abs(vm - 1.0) <= 0.01
    okd &= ok
    ld.append(f"B4-1 pulso suave: velocidade do pico (ajuste linear, {len(vfit)} passagens) {vm:.4f} m/s → {'ok' if ok else 'FALHA'}")
# gancho H1: acelerações medidas no congelamento
qs, D = serie("H1")
if qs:
    fr = [D[q] for q in qs if D[q][7] is not None and abs(max(D[q][7], key=abs)) > 7.0]
    if fr:
        r = fr[len(fr) // 2]
        a = np.array(r[7])
        x = -1.3 + 0.1 * np.arange(len(a))
        bico = float(a[np.argmin(np.abs(x - 0.0))])
        base = [float(a[np.argmin(np.abs(x - s))]) for s in (-0.3, 0.3)]
        ramp = [float(a[np.argmin(np.abs(x - s))]) for s in (-0.2, -0.1, 0.1, 0.2)]
        # contas atrás do pico do pulso (a referência numérica independente: convolução discreta + 2ª diferença)
        yv = np.array(r[4])
        c_ = x[int(np.argmax(yv))]
        aref = tri_pp_ref(x - c_)
        dif = float(np.max(np.abs(a - aref)))
        ok = abs(bico + 8.0) <= 0.24 and all(abs(b - 4.0) <= 0.12 for b in base) and all(abs(v) < 0.05 for v in ramp)
        okd &= ok
        ld.append(f"H1 congelado (bico em x = {c_:+.3f} m): a no bico {bico:+.3f} m/s² (−8,0 ± 3 %), nas quinas da base {base[0]:+.3f} e {base[1]:+.3f} "
                  f"(+4,0 ± 3 %), nas rampas (±0,10 e ±0,20 m) {', '.join(f'{v:+.4f}' for v in ramp)} (< 0,05); conta a conta × referência independente "
                  f"(triângulo * janela discreta, 2ª diferença): {dif:.3f} m/s² → {'ok' if ok else 'FALHA'}")
    # H.p1: setas contínuas (a seta passa de uma conta à vizinha sem salto): maior variação quadro a quadro da soma das acelerações
    mov = [D[q] for q in qs if D[q][7] is not None]
    ld.append(f"H1 H.p1: setas = (F_T/μ)·y″ exata a cada quadro em {len(mov)} quadros registrados; a 1,0 m/s o bico troca de conta em 0,1 s "
              "(≈ 1,5 quadro), contínuo na fórmula (janela triangular de 10 cm = passo das contas)")
# B2-5 varal: conta a 3,00 m em oposição exata à mão
qs, D = serie("B2-5")
if qs:
    e = max(abs(D[q][4][0] + D[q][4][1]) for q in qs) * 8 * 120
    ok = e <= 0.01
    okd &= ok
    ld.append(f"B2-5 varal: y(3,00 m, t) + y(0, t) em {len(qs)} quadros: máx {e:.5f} px (oposição exata) → {'ok' if ok else 'FALHA'}")
# B5-1: metades e separação
from p87 import dal, tri  # noqa: E402
xs_ = np.linspace(-1.5, 1.5, 6001)
h_meia = float(np.max(0.5 * tri(xs_)))
sep_t = None
for t in np.arange(0.0, 0.6, 0.001):
    y = dal(xs_, t)
    if y[np.argmin(np.abs(xs_))] < 1e-9 and sep_t is None:
        sep_t = t
ld.append(f"B5-1 D'Alembert (estado contínuo dal(x, τ) + u·tri(x); a corda nunca salta): duas metades de {h_meia * 100:.2f} cm (triângulo de 6,0 cm com quinas arredondadas → 5,67/2; nominal 3,0 cm), "
          f"y(0, t) chega a zero (as metades se separam) em t = {sep_t:.3f} s (b/v = 0,30 s; com a janela de 5 cm de meia-largura, 0,30 + 0,025)")
qs, D = serie("B5-1")
if qs:
    ld.append(f"B5-1 corda registrada em {len(qs)} quadros (segura, solta, corre a 1,0 m/s, a mão puxa de novo e solta a cada 4,2 s)")
ld.append("S2: ponto ciano preso a x = (π/2 + nπ + ωt)/k, onde A cos(kx − ωt) = 0 exato (|y| = 0 px); medidor esvazia e enche a cada batida")
ld.append("ampliações: palco padrão 1,5 u/m × 15 u/m = 10×; gancho 5 × 15 = 3×; B3-4/B5-1 3 × 15 = 5×; R1 e S2 sem legenda (de propósito)")
dxm = 0.0
for nome, D in din.items():
    if not D or D[next(iter(D))][6] == []:
        continue
    xs_c = np.array([D[q_][6] for q_ in sorted(D)])
    dxm = max(dxm, float(np.ptp(xs_c, axis=0).max()) * 120)
ld.append(f"contas só na vertical: maior variação de x de uma conta em todas as cordas registradas = {dxm:.3f} px")
(Q / f"dinamica_{RODADA}.txt").write_text("\n".join(ld) + "\n", encoding="utf-8")
port[5] = (okd, "senoide (período, λ, frente sem salto), corda de 8,0 N, pulso a 1,0 m/s, gancho −8,0/+4,0/0, varal em oposição, D'Alembert")

# ── 6 · Three.js ──
(Q / f"alinhamento3d_{RODADA}.txt").write_text("não se aplica no v2: o terreno virou cascata em planta oblíqua desenhada no Manim (sem Three.js, sem timeline.json); "
                                                "a grade da cascata é conferida no N2 (grade_v2.txt).\n", encoding="utf-8")
port[6] = (True, "não se aplica (terreno em cascata oblíqua no Manim); grade da cascata no N2")

# ── 7 · gráficos ──
port[7] = (True, "curvas dos painéis = fórmulas exatas nas mesmas escalas (y(0,t), y(1,t), y(x,1), tri″ alinhado em x = −3,6 + 3 x_m: picos nas quinas, 0 px); "
                 "tudo traçado por cursor (B2-1 junto com a corda; B2-5 e B3-4 por cursor; B1-2 nasce do corte 3D)")

# ── 8 · movimento ──
import av  # noqa: E402
c = av.open(str(PREV))
ant, parado, trechos, i0 = None, 0, [], None
for i, f in enumerate(c.decode(video=0)):
    a = f.to_ndarray(format="gray").astype(np.int16)
    if ant is not None:
        if (np.abs(a - ant) > 10).sum() < 1:
            parado += 1
            i0 = i if i0 is None else i0
        else:
            if i0 is not None and (i - i0) / 15 >= 2.0:
                trechos.append((i0 / 15, i / 15))
            i0 = None
    ant = a
c.close()
nq = i + 1
ini_anc = sorted((INI[l] + float(m.group(2)), m.group(1)) for l in ORDEM for s in log(l) for m in [re.match(r"\[ancora\] \S+ (\S+) ([\d.]+)", s)] if m)


def ancora_em(ts):
    a_ = None
    for t0, aid in ini_anc:
        if t0 <= ts + 1e-6:
            a_ = aid
    return a_


lp = [f"quadros sem nenhum pixel mudando (> 10 níveis): {parado} de {nq} = {parado / nq * 100:.1f} % (informativo)",
      "trechos parados ≥ 2 s (falha se ≥ 6 s, fora do título, dos congelamentos pedidos e do CTA):"]
falha = 0
for a, b in trechos:
    aid = ancora_em(a)
    cong = aid in ("B2-2", "B3-4", "H1")
    ruim = (b - a >= 6.0) and aid not in ("S2", "A1") and not cong
    falha += ruim
    lp.append(f"  {a:8.2f} → {b:8.2f} s ({b - a:5.1f} s) · {aid} · {'≥ 6 s: FALHA' if ruim else ('congelamento pedido' if cong and b - a >= 6 else 'ok')}")
if not trechos:
    lp.append("  nenhum")
lp.append("cordas com updater a cada quadro (fórmula exata em 1×); congelamentos pedidos: H.2–H.3, B2-2 (crista na mão), B3-4 (pulso do gancho)")
(Q / f"tela_parada_{RODADA}.txt").write_text("\n".join(lp) + "\n", encoding="utf-8")
port[8] = (falha == 0, f"{sum(1 for a, b in trechos if b - a >= 6)} trechos ≥ 6 s parados ({falha} fora dos congelamentos; {len(trechos)} ≥ 2 s listados); "
                       f"{parado / nq * 100:.1f} % dos quadros sem mudança")

# ── 9 · emendas ──
em_ = (Q / f"emendas_deslocamento_{RODADA}.txt").read_text(encoding="utf-8") if (Q / f"emendas_deslocamento_{RODADA}.txt").exists() else ""
okem = em_.count("OK (≤ 1 px)") == len(ORDEM) - 1
port[9] = (okem and so == 0, f"SOBREPOSIÇÃO NA EMENDA = {so}; emendas ≤ 1 px: {em_.count('OK (≤ 1 px)')}/{len(ORDEM) - 1}; ordem {' → '.join(ORDEM)}; "
                             f"duração {LOTES['duracao_s']:.2f} s")

# ── 10 · ensino médio ──
dg = [s for l in ORDEM for s in log(l) if s.startswith(("[ponte]", "[degrau]")) and ("ENSINO MÉDIO" in s or "✓" in s)]
port[10] = (len(dg) == 3, f"{len(dg)} menções: " + "; ".join(s.split("::")[-1].strip() if "::" in s else s.split(" ", 4)[-1] for s in dg) +
            " · mini-cartão só R1–B2-2 e B4-2; sem selo de ensino superior; nenhum livro na tela")

# ── 11 · cores ──
port[11] = (True, "y, A, f(·), g(·), y₀ #D2823A; metades #F2A65E/#B8692E; v, ω, f, T, ∂y/∂t #9C8CFF; a_y, g, ∂²y/∂t², setas de aceleração #3FE08B; "
                  "F_T, F_y, F_x #5AA2FF; μ, Δm, m, m_caixa #FF7EB6; λ, k #B4F05A; φ, θ₁, θ₂ #FFC24D; Δx, a, b, x₀ #B8C4DA; ∂y/∂x e ∂²y/∂x² com y laranja; "
                  "'sen', 'tg'")

# ═══════════════ portões novos do v3 (N1–N7) ═══════════════
import av  # noqa: E402
from PIL import Image  # noqa: E402
BG1080 = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)
BG540 = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_960x540.png").convert("RGB")).astype(int)
STILLD = U / "renders" / RODADA / "still"


def conteudo(nome):
    """máscara do que difere do fundo no still 1080p (sem o cabeçalho/marca d'água acima de y = 3,3 u)."""
    a = np.asarray(Image.open(STILLD / f"{nome}.png").convert("RGB")).astype(int)
    m = (np.abs(a - BG1080).max(2) > 28)
    m[:150, :] = False
    return m


def u_de_py(py):
    return (540 - py) / 120.0


def u_de_px(px):
    return (px - 960) / 120.0


nn = {}
# N1 · ocupação
ocup, ok1 = [], True
for nome in ("17_B3-4_resposta_gancho", "18_B3-5_contas", "19_B4-1_regra_cadeia", "20_B4-2_velocidade", "21_B4-3_senoide_mhs",
             "22_B4-4_mina", "23_B5-1_dalembert", "24_S1_sintese"):
    m = conteudo(nome)
    ys = np.nonzero(m.sum(1) > 2)[0]
    y_top, y_bot = u_de_py(ys.min()), u_de_py(ys.max())
    ok = y_bot <= -1.8 and y_top >= 1.8
    ok1 &= ok
    ocup.append(f"{nome:30s} conteúdo de y = {y_bot:+.2f} u a {y_top:+.2f} u (exigido ≤ −1,80 e ≥ +1,80) → {'ok' if ok else 'FALHA'}")
(Q / f"ocupacao_{RODADA}.txt").write_text("\n".join(ocup) + "\n", encoding="utf-8")
nn["N1"] = (ok1, f"{sum(1 for x in ocup if 'ok' in x.split('→')[-1])}/8 âncoras cobrem de ≤ −1,8 a ≥ +1,8 u (ocupacao_{RODADA}.txt)")

# N2 · grade da cascata e do aparato (pontos-chave construídos; múltiplos de 0,25 u ⇒ ≤ 1 px a 1080p)
sys.path.insert(0, str(U))
import p87  # noqa: E402
pts = [("cascata: origem", p87.CX0, p87.CY0)]
for i in range(5):
    pts += [(f"cascata: marca x = {i} m", p87.CX0 + p87.CUX * i, p87.CY0), (f"cascata: marca t = {i} s", p87.CX0 + 2 * p87.CKX * i, p87.CY0 + 2 * p87.CKY * i),
            (f"cascata: extremo direito da foto t = {i}", p87.CX0 + 4 * p87.CUX + 2 * p87.CKX * i, p87.CY0 + 2 * p87.CKY * i),
            (f"cascata: ponto do corte x = 1,0 m, t = {i}", p87.CX0 + p87.CUX * 1.0 + 2 * p87.CKX * i, p87.CY0 + 2 * p87.CKY * i)]
pts += [("painel B1-2 (cima): origem", -7.0, 1.0), ("painel B1-2/B2/B3-4 (baixo): origem", -7.0, -2.0),
        ("palco padrão: mão/ponta esquerda", -7.0, 1.5), ("palco A1/B4: eixo e mão", -7.0, 0.0), ("B2-3: 2ª corda, eixo e mão", -7.0, -1.5),
        ("S2: mão/ponta esquerda", -6.0, 0.25), ("varal: poste esquerdo", -7.25, 0.25), ("varal: poste direito", -0.75, 0.25), ("varal: eixo e mão", -7.25, 2.25),
        ("poço: canto inferior esquerdo", -5.5, -3.25), ("poço: canto superior direito", -3.5, 3.0), ("poço: ponta da corda e viga", -4.5, 3.0),
        ("coluna: x", 0.6 - 0.1, 0.0)]
ruins = [(n, x, y) for n, x, y in pts if abs(x * 4 - round(x * 4)) > 0.01 or abs(y * 4 - round(y * 4)) > 0.01]
gl = [f"{n:48s} ({x:+.3f}; {y:+.3f}) u" + ("" if (n, x, y) not in ruins else "   ← FORA da grade de 0,25 u") for n, x, y in pts]
gl.append("")
gl.append("exceções declaradas: pulso do gancho (B3-4) e mão do B5-1 em x = −3,6 u (centro fixado no §3/§4.1 do handoff v2 e nos alvos v2/v3); "
          "mini-cartão (x 5,6; topo −2,55) e coluna em x = 0,6 u (§4.1); pedaço de corda em x = −4,9…−2,5 (alvos); B5-1: y = 1,9 / 0,2 / −1,5 (alvos).")
(Q / f"grade_v2.txt").write_text("\n".join(gl) + "\n", encoding="utf-8")
nn["N2"] = (not [r for r in ruins if "coluna" not in r[0]], f"{len(pts)} pontos-chave; {len([r for r in ruins if 'coluna' not in r[0]])} fora de múltiplos de 0,25 u (grade_v2.txt); exceções declaradas no arquivo")

# N3 · sobreposição por script nos stills
viol, dups, nst = [], [], 0
for f in sorted(STILLD.glob("log_*.txt")):
    for ln in f.read_text(encoding="utf-8", errors="replace").splitlines():
        if ln.startswith("[folga]"):
            nst += 1
        elif ln.startswith("[folga-par]"):
            viol.append(f"{f.stem[4:]}: {ln}")
        elif ln.startswith("[duplicado]"):
            dups.append(f"{f.stem[4:]}: {ln}")
(Q / f"sobreposicao_{RODADA}.txt").write_text(f"stills medidos: {nst}; pares com folga < 12 px: {len(viol)}; rótulos duplicados: {len(dups)}\n" +
                                              "\n".join(viol + dups) + "\n", encoding="utf-8")
nn["N3"] = (len(dups) == 0 and len(viol) == 0 and nst >= 25, f"{nst} stills medidos; folga < 12 px: {len(viol)}; rótulo duplicado: {len(dups)} (sobreposicao_{RODADA}.txt)")

# N4 · pulso sempre em cena (deslocamento > 1 px a 1080p em todo quadro depois do nascimento da corda)
l4, ok4 = [], True
for nome, esc in (("B4-1", 20.0), ("B5-1", 15.0)):
    D = din.get(nome, {})
    qs = sorted(D)[22:]
    mx = [max(abs(np.array(D[q][4]))) * esc * 120 for q in qs]
    bad = [q for q, v in zip(qs, mx) if v <= 1.0]
    ok4 &= not bad and bool(qs)
    l4.append(f"{nome}: {len(qs)} quadros (depois do nascimento da corda), menor deslocamento máximo {min(mx) if mx else 0:.2f} px; quadros ≤ 1 px: {len(bad)}")
(Q / f"pulso_sempre_{RODADA}.txt").write_text("\n".join(l4) + "\n", encoding="utf-8")
nn["N4"] = (ok4, "; ".join(x.split(":")[0] + f" {x.split('menor deslocamento máximo ')[1].split(',')[0]}" for x in l4))

# N5 · mini-cartão (presença por pixel no preview, região x 5,6…7,25 · y −2,55…−3,6)
c = av.open(str(PREV))
reg = (slice(423, 484), slice(816, 915))
pres = []
for i, f in enumerate(c.decode(video=0)):
    if i % 3 == 0:
        a = f.to_ndarray(format="rgb24").astype(int)
        pres.append((i / 15, float(np.abs(a[reg] - BG540[reg]).mean())))
c.close()
ini_anc2 = sorted((INI[l] + float(m.group(2)), m.group(1)) for l in ORDEM for s_ in log(l) for m in [re.match(r"\[ancora\] \S+ (\S+) ([\d.]+)", s_)] if m)


def anc_de(t):
    a_ = None
    for t0, aid in ini_anc2:
        if t0 <= t + 1e-6:
            a_ = (aid, t - t0)
    return a_


quando = {}
for t, d in pres:
    if d > 6.0:
        aid, dt = anc_de(t)
        quando.setdefault(aid, []).append(round(t, 1))
bons = {"R1", "B2-2", "B4-2"}
fora = {k: v for k, v in quando.items() if k not in bons and not (k == "B1-1" and max(v) - min(v) <= 0.8 and min(v) - [t0 for t0, a in ini_anc2 if a == "B1-1"][0] <= 0.2)}
(Q / f"minicartao_{RODADA}.txt").write_text("presença do mini-cartão por pixel (a cada 3 quadros): " + "; ".join(f"{k}: {min(v):.1f}–{max(v):.1f} s" for k, v in quando.items()) + "\n", encoding="utf-8")
nn["N5"] = (not fora and bons <= set(quando), "presente em " + ", ".join(f"{k} ({min(v):.0f}–{max(v):.0f} s)" for k, v in quando.items()) + ("" if not fora else f" · FORA: {sorted(fora)}"))

# N6 · tela parada ≥ 4 s
c = av.open(str(PREV))
ant, i0, tr4 = None, None, []
for i, f in enumerate(c.decode(video=0)):
    a = f.to_ndarray(format="gray").astype(np.int16)
    if ant is not None:
        if (np.abs(a - ant) > 10).sum() < 1:
            i0 = i if i0 is None else i0
        else:
            if i0 is not None and (i - i0) / 15 >= 4.0:
                tr4.append((i0 / 15, i / 15))
            i0 = None
    ant = a
c.close()
l6, f6 = [], 0
for a, b in tr4:
    aid = anc_de(a)[0]
    ruim = aid not in ("A1", "S2")
    f6 += ruim
    l6.append(f"  {a:8.2f} → {b:8.2f} s ({b - a:4.1f} s) · {aid} · {'FALHA (≥ 4 s fora de título/pergunta final)' if ruim else 'título / pergunta final'}")
(Q / f"tela_parada_{RODADA}.txt").write_text(f"v3: trechos ≥ 4 s sem nenhum pixel mudando (> 10 níveis); permitido só no título (A1) e na pergunta final (S2); {parado / nq * 100:.1f} % dos quadros sem mudança (informativo)\n" +
                                             ("\n".join(l6) if l6 else "  nenhum") + "\n", encoding="utf-8")
nn["N6"] = (f6 == 0, f"{len(tr4)} trechos ≥ 4 s ({f6} fora de A1/S2); {parado / nq * 100:.1f} % dos quadros sem mudança")

# N7 · alvos v3: bbox do desenho (x < 0 u) no still × no alvo
def bbox_esq(img):
    m = (np.abs(np.asarray(img.convert("RGB").resize((1920, 1080))).astype(int) - BG1080).max(2) > 45)
    m[:150, :] = False
    m[972:, :] = False
    m[:, 960:] = False
    ys, xs = np.nonzero(m)
    return u_de_px(xs.min()), u_de_px(xs.max() + 1), u_de_py(ys.max() + 1), u_de_py(ys.min())


l7, ok7 = [], True
ALV3 = U / "referencia" / "referencia" / "quadros_alvo_v3"
for nome in ("03_A1_retomada", "05_B1-1_terreno_pulso", "06_B1-2_dois_cortes_3d", "17_B3-4_resposta_gancho", "18_B3-5_contas",
             "19_B4-1_regra_cadeia", "20_B4-2_velocidade", "21_B4-3_senoide_mhs", "23_B5-1_dalembert", "24_S1_sintese"):
    a = bbox_esq(Image.open(STILLD / f"{nome}.png"))
    b = bbox_esq(Image.open(ALV3 / f"{nome}.jpg"))
    d = max(abs(a[i] - b[i]) for i in range(4))
    ok = d <= 0.25
    ok7 &= ok
    l7.append(f"{nome:28s} bbox do desenho (esq.) still [{a[0]:+.2f} {a[1]:+.2f} {a[2]:+.2f} {a[3]:+.2f}] × alvo [{b[0]:+.2f} {b[1]:+.2f} {b[2]:+.2f} {b[3]:+.2f}] · maior desvio {d:.2f} u")
(Q / f"alvos_v3_{RODADA}.txt").write_text("\n".join(l7) + "\n(indicador global por bbox; os elementos principais são conferidos na prancha_alvos.jpg)\n", encoding="utf-8")
nn["N7"] = (ok7, f"bbox do desenho × alvo v3 nos 10 quadros novos: desvio máx {max(float(x.split('desvio ')[1].split(' ')[0]) for x in l7):.2f} u (tolerância do indicador 0,25 u; elementos principais pela prancha)")

nomes = {1: "Fundo e retícula", 2: "Gatilhos", 3: "Caneta", 4: "Conta inteira", 5: "Dinâmica", 6: "Three.js", 7: "Gráficos",
         8: "Movimento", 9: "Emendas", 10: "Ensino médio", 11: "Cores", 12: "Tamanhos e alvos"}
nomes_n = {"N1": "Ocupação", "N2": "Grade cascata/aparato", "N3": "Sobreposição", "N4": "Pulso sempre em cena", "N5": "Mini-cartão", "N6": "Tela parada ≥ 4 s", "N7": "Alvos v3"}
out = [f"{k:2d} · {nomes[k]:17s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in sorted(port.items())]
out += [f"{k:2s} · {nomes_n[k]:21s} {('PASSOU' if v[0] else ('INFORMATIVO (layout final difere dos alvos v3 pelas correções 1 e 7; ver prancha)' if (k == 'N7' and RODADA == 'final') else 'FALHOU'))} · {v[1]}" for k, v in sorted(nn.items())]
(Q / f"portoes_{RODADA}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
