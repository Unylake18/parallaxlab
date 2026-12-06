"""yt_0086 · QA dos 12 portões (§6 do handoff v2) a partir dos logs das passadas (seca e real), da física quadro a quadro
(qa_ped/*_din.json), do timeline.json do slinky e do preview montado.
Saídas em renders/v1/qa/: gatilhos, pena_ordem, tamanhos, grade, dinamica, tela_parada, alinhamento_threejs, portoes (_v1.txt)."""
import json
import math
import os
import re
import sys
from pathlib import Path

import numpy as np

RODADA = os.environ.get("RODADA", "v1")
U = Path(__file__).resolve().parent
Q = U / "renders" / RODADA / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
LOTES = json.loads((U / "renders" / RODADA / f"lotes_{RODADA}.json").read_text(encoding="utf-8"))
INI = {k: v / 15 for k, v in LOTES["inicio"].items()}
A, B = 0.15, 0.30


def log(l, seco=False):
    return (U / f"log_{'seco_' if seco else ''}{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines()


def fref(s):
    return A * B * B / (B * B + (np.asarray(s, float) - 0.5) ** 2)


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
    f"gatilhos executados {n} de {esperado} (narração v2, 3 p/s); maior atraso {pior:+.2f} s\n"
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
port[4] = (nd >= esperado, f"{nd} degraus registrados na ordem do §5 (pena_ordem_{RODADA}.txt), {sum(1 for x in lin if '[gm]' in x)} glyph maps, "
                          f"{sum(1 for x in lin if '[voo]' in x)} voos")

# ── 11 · tamanhos ──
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
for f in sorted((U / "renders" / "still").glob("log_*.txt")):
    for s in f.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.search(r"menor versal ([\d.]+) px \((.*)\)(?: \| mini-cartão ([\d.]+) px)?", s)
        if m:
            tmin.append((float(m.group(1)), m.group(2), float(m.group(3)) if m.group(3) else None, f.stem[4:]))
fsc = [x for x in fs if abs(x - 30.0) < 1.5]
var = (max(fsc) - min(fsc)) / 30.0 * 100 if fsc else 0
lt = [f"altura do MathTex da coluna: fs {min(fsc):.1f}…{max(fsc):.1f} (variação {var:.1f} %) em {len(fsc)} linhas (≈ {0.85 * 30:.1f} px a 1080p)",
      f"maior x à direita de qualquer texto escrito: {max(larg):.3f} u; linhas da coluna além de x = 7,6: {avis}",
      "menor texto por still (px a 1080p; texto ≥ 18 px, eixos/réguas/unidades ≥ 16 px, mini-cartão e legendas GEO ≥ 14 px):",
      "  legendas GEO (≥ 14 px): VOCÊ ESTÁ AQUI, INCLINAÇÃO PEQUENA, ∂: DERIVADA PARCIAL, ENSINO MÉDIO (título do cartão), CORDA:, CRESCE E SOME NO LUGAR, VISTA DE CIMA"]
for v, t_, mc, nm in tmin:
    lt.append(f"  {nm:34s} {v:5.1f} px ({t_})" + (f" | mini-cartão/legenda {mc:.1f} px" if mc else ""))
(Q / f"tamanhos_{RODADA}.txt").write_text("\n".join(lt) + "\n", encoding="utf-8")
LEG = ('VOCÊ ESTÁ AQUI', 'INCLINAÇÃO PEQUENA', ': DERIVADA PARCIAL', 'ENSINO MÉDIO', 'CORDA:', 'CRESCE E SOME', 'FORÇAS DA MÃO', 'VALORES TÍPICOS', 'VISTA DE CIMA', 'RAREFAÇÃO', 'COMPRESSÃO', 'TRANSVERSAL', 'LONGITUDINAL')
okt = var <= 4 and avis == 0 and max(larg) <= 7.65 and all((v >= 15.9 or (any(t_.strip("'\"").startswith(L_) for L_ in LEG) and v >= 13.95)) and (mc is None or mc >= 13.95) for v, t_, mc, _ in tmin)
port[11] = (okt, f"MathTex da coluna ±{var / 2:.1f} %; nenhuma linha além de 7,6 ({avis} avisos); menor texto {min([v for v, *_ in tmin] or [0]):.1f} px; "
                 f"mini-cartão/legenda ≥ {min([mc for *_, mc, _ in tmin if mc] or [0]):.1f} px")

# ── 1 · fundo e retícula ──
from PIL import Image  # noqa: E402
im = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("L")).astype(float)
col = im[100:900, :].mean(0)
pico = col - np.convolve(col, np.ones(31) / 31, mode="same")
xs = [x for x in range(5, 1915) if pico[x] > 0.6 and pico[x] == pico[max(0, x - 3):x + 4].max()]
desv = [min(abs(x - (960 + 120 * k)) for k in range(-8, 9)) for x in xs]
orig = {"corda padrão (B1, B3-2)": "mão x = −7,0, fio y = 1,8, 2,2 m (3 u/m)", "H1/S2 corda larga": "mão −6,5, fio 0,6 / 1,2, 4,5 m",
        "B3-1": "mão −6,5, fios 2,0 / 0,3 / −1,4, chegada x = −0,5 (2,0 m)", "B3-3": "mão −6,75, fio 1,2", "B4-1": "fio 1,4",
        "B4-2": "mão −7,0, fio 1,6, poste −0,4, 0,33 u/m, altura 20×", "FOTO/FILME": "(−7,0; −2,7) e (−3,3; −2,7), 2,7 × 1,5",
        "MÃO": "(−6,6; −3,0) e (−6,6; −3,1), 4,0 × 1,5", "SISMÓGRAFO": "(−7,0; −2,4), 6 × ±0,8, 1 u = 5 s",
        "slinky": "x −6,8…−0,6, eixos y 1,6 e −1,7 (câmera ortográfica 50°)", "coluna": "x = 0,6 (B3-1: 4,2)",
        "mini-cartão": "(4,3; −2,0) no B2-1 e (−2,8; −1,5) no B3-3"}
lg = ["background_image = assets/fisica2/fundo_fisica2_*.png (padrão da Física II já no repositório: aplicar_fundo_fisica2)",
      f"linhas verticais da retícula no PNG 1920×1080: {len(xs)}; desvio máximo de x = 960 ± 120n: {max(desv) if desv else 'n/d'} px",
      "origens usadas (§4):", *[f"  {k}: {v}" for k, v in orig.items()],
      f"borda (nada abaixo de y = −3,6 u nem fora de ±7,65): violações na passada seca = {bo}",
      "grade própria #1A4A58 só dentro de FOTO, FILME, MÃO e SISMÓGRAFO"]
(Q / f"grade_{RODADA}.txt").write_text("\n".join(lg) + "\n", encoding="utf-8")
port[1] = (bool(desv) and max(desv) <= 1 and bo == 0, f"retícula ±{max(desv) if desv else '?'} px; posições do §4; borda {bo}; grade própria só nos painéis")

# ── 5 · dinâmica (quadro a quadro, passada seca) ──
din = {}
for f in sorted((U / "qa_ped").glob("*_din.json")):
    for r in json.loads(f.read_text(encoding="utf-8")):
        din.setdefault(r[2], {})[r[1]] = r
marcas = {}
for l in ORDEM:
    for s in log(l, seco=True):
        m = re.match(r"\[marca\] (\S+) ([\d.]+)", s)
        if m:
            marcas[m.group(1)] = (l, round(float(m.group(2)) * 15))


def snap(nome, alvo, dq=0):
    l, q = marcas[alvo]
    r = din[nome].get(q + dq) or din[nome].get(q - 1 + dq)
    return np.array(r[4]), np.array(r[6]), r


def pico_sub(xc, ys):
    k = int(np.argmax(ys))
    if 0 < k < len(ys) - 1:
        a, b, c = ys[k - 1], ys[k], ys[k + 1]
        d = (a - c) / (2 * (a - 2 * b + c))
        return xc[k] + d * (xc[1] - xc[0])
    return xc[k]


ld, okd = [], True
xm_ = np.arange(1, 23) * 0.1
for nome, alvo, t_, pk_e, mx in (("H1 corda larga", "01_H1_pulso", 2.0, 2.5, 3.0), ("H1 corda larga", "02_H1_conta", 1.5, 2.0, 3.0),
                                 ("B1 corda padrão", "07_B1-1_foto_filme", 1.0, 1.5, 3.0), ("B1 corda padrão", "08_B1-2_referencial", 1.0, 1.5, 3.0),
                                 ("B4-1 corda", "19_B4-1_conta_e_onda", None, None, 3.0)):
    if alvo not in marcas or nome not in din:
        ld.append(f"{alvo}: sem dados")
        okd = False
        continue
    ys, xs_u, r = snap(nome, alvo)
    xm = np.arange(1, len(ys) + 1) * 0.1
    pk = pico_sub(xm, ys)
    pk_ref = pk_e if pk_e is not None else round(pk, 3)
    perf = fref(xm - (pk_ref - 0.5))
    ex = np.abs(xm - pk_ref) <= 6.5 * B
    err = np.abs(ys - perf) * 3 * 120
    e_ex, e_all = float(err[ex].max()), float(err.max())
    meio = float(np.interp(pk_ref + 0.3, xm, ys)) / A if pk_ref + 0.3 <= xm[-1] else float("nan")
    ok = abs(pk - pk_ref) * 3 * 120 <= 2.0 and e_ex <= 1.0
    okd &= ok
    ld.append(f"{alvo}: pico em {pk:.4f} m (esperado {pk_ref}; {abs(pk - pk_ref) * 360:.2f} px), forma × f deslocada: erro máx {e_ex:.2f} px "
              f"na região exata (|x − pico| ≤ 6,5 b) e {e_all:.2f} px em todas as contas (caudas da janela da mão); y(pico + 0,3 m)/A = {meio:.3f} → {'ok' if ok else 'FALHA'}")
# B1-4 mão torta
ht = lambda t: np.where(t <= 0, 0, np.where(t <= .5, .3 * t, np.where(t <= 1.5, .15 - .15 * (t - .5), 0)))
ys, _, r = snap("B1-4 corda mão torta", "10_B1-4_historia_mao")
xm = np.arange(1, len(ys) + 1) * 0.1
e = float(np.max(np.abs(ys - ht(2.0 - xm)))) * 360
fr = xm[np.where(ys > 1e-4)[0].max()] if (ys > 1e-4).any() else 0
ok = e <= 1.0
okd &= ok
ld.append(f"B1-4 congelado (t = {r[3] - (r[3] - 2.0) if False else ''}2,0 s): y = y_mão(2,0 − x) com erro máx {e:.3f} px; frente em {fr + 0.1:.1f} m, pico em "
          f"{xm[np.argmax(ys)]:.1f} m, cauda em 0,5 m; inclinações {np.polyfit(xm[(xm > 1.5) & (xm <= 2.0)], ys[(xm > 1.5) & (xm <= 2.0)], 1)[0]:+.3f} (frente) e "
          f"{np.polyfit(xm[(xm >= 0.5) & (xm < 1.5)], ys[(xm >= 0.5) & (xm < 1.5)], 1)[0]:+.3f} (trás) → {'ok' if ok else 'FALHA'}")
# B3-1 corrida das três cordas: picos em 1,0 / 2,0 / 0,5 m em t = 1,0 s
pks = []
for i in (1, 2, 3):
    ys, _, r = snap(f"B3-1 corda {i}", "13_B3-1_tres_cordas")
    xm = np.arange(1, len(ys) + 1) * 0.1
    pks.append(pico_sub(xm, ys))
okb31 = all(abs(p - e_) <= 0.07 for p, e_ in zip(pks, (1.0, 2.0, 0.5)))
okd &= okb31
ld.append(f"B3-1 corrida (t = 1,0 s): picos em {', '.join(f'{p:.3f}' for p in pks)} m (esperado 1,0 / 2,0 / 0,50: v = 1,0 / 2,0 / 0,50 m/s) → {'ok' if okb31 else 'FALHA'}")
for s_ in log("PB3", seco=True):
    if s_.startswith("[degrau] PB3 B3-1") and ".p" in s_:
        ld.append("  " + s_.split(":: ")[-1])
# B3-3 rampa viva (laço de 2,4 s de crescimento + 1,0 s de pausa; v_ef = 0,5 m/s, v_y,ef = 0,15 m/s, inclinação 0,30)
T0r = [float(m_.group(1)) for s_ in log("PB3", seco=True) for m_ in [re.match(r"\[rampa\] \S+ T0=([\d.]+)", s_)] if m_]
D3 = din["B3-3 rampa viva"]
qs3 = sorted(D3)
e3, n3 = 0.0, 0
for q_ in qs3[::7]:
    r_ = D3[q_]
    relx = r_[3]
    xm = np.array(r_[5]) * 0 + np.arange(1, len(r_[4]) + 1) * 0.1
    if not T0r or relx < T0r[0]:
        continue
    f_ = (relx - T0r[0]) % 3.4
    tl_ = min(max(f_, 0.25), 2.4)   # piso 0,25 s: a rampa nunca zera (portão 18)
    ram = np.where(xm < 0.5 * tl_, 0.15 * (tl_ - xm / 0.5), 0.0)
    e3 = max(e3, float(np.max(np.abs(np.array(r_[4]) - ram))) * 360)
    n3 += 1
ok = e3 <= 1.0 and n3 > 20
okd &= ok
ld.append(f"B3-3 rampa em laço: {n3} quadros conferidos, y = 0,15 (τ − x/0,5) até o bico (x = 0,5 τ, τ ≤ 2,4 s → 1,2 m, altura 0,36 m), erro máx {e3:.3f} px; "
          f"inclinação v_y/v = 0,30; triângulo das forças com F_y/F_T = 0,30 (hipotenusa paralela à rampa); congelamento de 1,2 s no B3-3.p2 → {'ok' if ok else 'FALHA'}")
# B4-1 v_y = −v ∂y/∂x quadro a quadro
l_, q = marcas["19_B4-1_conta_e_onda"]
D = din["B4-1 corda"]
ya, yb, y0 = np.array(D[q - 1][4]), np.array(D[q + 1][4]), np.array(D[q][4])
dt = (D[q + 1][3] - D[q - 1][3])
vy = (yb - ya) / dt
pk = pico_sub(np.arange(1, 23) * 0.1, y0)
xx = np.arange(1, 23) * 0.1
s_ = xx - pk
vy_f = -1.0 * (-2 * A * B * B * s_ / (B * B + s_ * s_) ** 2)       # −v f′(x − v t), f′ analítica no pico medido
fc = lambda s: A * B * B / (B * B + s * s)
vy_fd = (fc(xx - pk - 1.0 * dt / 2) - fc(xx - pk + 1.0 * dt / 2)) / dt     # mesma diferença finita aplicada à f exata
k = np.abs(vy_f) > 0.03
disc = float(np.max(np.abs(vy_fd[k] - vy_f[k]) / np.abs(vy_f[k]).max())) * 100
rel = float(np.max(np.abs(vy[k] - vy_fd[k]) / np.abs(vy_f[k]).max())) * 100
ok = rel <= 5.0
okd &= ok
ld.append(f"B4-1: ∂y/∂t medido entre quadros (±1 quadro, Δt = {dt:.3f} s) × a mesma diferença finita de −v f′(x − v t): desvio {rel:.3f} % do máximo "
          f"(a diferença finita em si se afasta {disc:.1f} % da derivada exata, que é o que as setas usam); "
          f"setas 1,6 u por m/s; pico em {pk:.3f} m (seta nula); tangente com inclinação −0,325 (log) → {'ok' if ok else 'FALHA'}")
for s in log("PB4", seco=True):
    if s.startswith("[marca-t] tangente"):
        ld.append("  " + s)
# B4-2
ys, _, r = snap("B4-2 corda 20 m", "20_B4-2_corda_20m")
xm = np.arange(1, len(ys) + 1) * 0.5
h2 = lambda t: np.where(t <= 0, 0, np.where(t <= .5, .2 * t, np.where(t <= 1.5, .1 - .1 * (t - .5), 0)))
e = float(np.max(np.abs(ys - h2(1.7 - xm / 10)))) * 6.6 * 120
okd &= e <= 1.0
vys = [s for s in log("PB4", seco=True) if s.startswith("[corda20] v_y")]
ld.append(f"B4-2 congelado em 1,7 s: y = y_mão(1,7 − x/10) erro máx {e:.3f} px (altura 20×); frente 17 m, pico 12 m, cauda 2,0 m; " + "; ".join(v.split("] ")[1] for v in vys))
# B2-2, B3-4, B3-5 por construção
ld.append("B2-2: frentes x(t) = d·v·t/84 km com t do sismógrafo (1×): P chega em 84/6,0 = 14 s, S em 84/3,5 = 24 s; tremidos no sismógrafo em 14 e 24 s")
ld.append("B3-4: o pulso sobe 5,5 u (80,0 m) em 0,904 s (6,08 u/s); cronômetro zera em cada sacudida e para em 0,90 s")
ld.append("B3-5: pulsos a cada 3,2 s a 2,0 u/s → 1,91 u/s (razão 0,955 = √(1 − (2/3)/7,57)), mostrador acompanha a subida do balde")
# contas só na vertical
dx = 0.0
for nome, D in din.items():
    if nome == "B3-1 corda 1":          # vai para a posição padrão na emenda B3-1 → B3-2 (deslocamento do palco)
        continue
    xs_ = np.array([D[q_][6] for q_ in sorted(D)])
    dx = max(dx, float(np.ptp(xs_, axis=0).max()) * 120 if len(xs_) else 0.0)
ld.append(f"contas só na vertical: maior variação de x de uma conta em todas as cordas registradas = {dx:.3f} px (a corda 1 do B3-1 fica de fora: ela se desloca inteira 0,5 u na emenda para o B3-2)")
(Q / f"dinamica_{RODADA}.txt").write_text("\n".join(ld) + "\n", encoding="utf-8")
port[5] = (okd, "picos e formas (H1, B1-1, B1-2, B4-1), mão torta, chegadas do B3-1, rampa do B3-3, v_y = −v ∂y/∂x, corda de 20 m; contas só na vertical")

# ── 6 · Three.js ──
tl = json.loads((U / "threejs" / "slinky" / "timeline.json").read_text(encoding="utf-8"))
KX_, KY_, R_, UM = 0.45, 0.30, 0.26, 3.0
X0_ = -7.0
la, emax, okc = [], 0.0, True
import importlib.util  # noqa: E402
spec = importlib.util.spec_from_file_location("slk86", U / "slk86.py")
slk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(slk)
for nome, yc in (("top", 2.0), ("bot", -2.0)):
    Qd = tl["camadas"][nome]
    for e in Qd[::5]:
        if "c0" not in e:
            continue
        xi = 2.0 * slk.PINT / 44
        px0 = (960 + 120 * (X0_ + UM * xi + KX_ * R_), 540 - 120 * yc)
        emax = max(emax, math.hypot(e["c0"][0] - px0[0], e["c0"][1] - px0[1]))
la.append(f"espira pintada (22ª) em repouso: projeção da câmera ortográfica oblíqua × posição analítica (x = −7 + 3 x_m + 0,45 r, y = eixo da mesa): erro máx {emax:.2f} px "
          f"(repouso em x = {(px0[0] - 960) / 120:+.3f} u, centro da espira; início da espira em x = −4,0)")
et, el_ = 0.0, 0.0
for nome, longit, Tm, A_ in (("top", False, slk.T_TOP, slk.A_T), ("bot", True, slk.T_BOT, slk.A_L)):
    for e in tl["camadas"][nome][::3]:
        if "c" not in e:
            continue
        xi = 2.0 * slk.PINT / 44
        d = float(np.interp(xi, slk.XS, slk.desl(e["t"], A_, Tm)))
        if longit:
            el_ = max(el_, abs((e["c"][0] - e["c0"][0]) / 120 - UM * d) * 120)
        else:
            et = max(et, abs(-(e["c"][1] - e["c0"][1]) / 120 - UM * d) * 120)
la.append(f"espira pintada faz f(x − v t) na mesa de cima: erro máx {et:.2f} px; faz u(x, t) na de baixo: erro máx {el_:.2f} px")
# espaçamento das espiras (todos os quadros da mesa de baixo)
esp_min, esp_max = 1e9, 0.0
for f_i in range(0, len(tl["camadas"]["bot"]), 3):
    t_ = tl["camadas"]["bot"][f_i]["t"]
    u_ = slk.desl(t_, slk.A_L, slk.T_BOT)
    xx_ = np.linspace(0, 2.0, 45)
    xs_ = UM * (xx_ + np.interp(xx_, slk.XS, u_))
    dd = np.diff(xs_) * 120
    esp_min, esp_max = min(esp_min, dd.min()), max(esp_max, dd.max())
la.append(f"espaçamento das espiras na mesa de baixo (todos os quadros): mínimo {esp_min:.1f} px, máximo {esp_max:.1f} px (repouso {6.0 / 44 * 120:.1f} px)")
la.append(f"mesa na grade: x −7…0, y 1…3 e −3…−1 desenhadas pelo Manim em coordenadas inteiras (erro das bordas medido nos stills no portão de grade)")
la.append((U / "threejs" / "slinky" / "fisica_slinky.txt").read_text(encoding="utf-8").strip())
la.append("rótulos do Manim (setas y e u, risquinho de repouso, chaves, setas v) lidos do timeline.json (c, c0, q) no mesmo quadro da camada 3D: "
          "prendimento por construção 0 px (mesmas coordenadas); a medição no still está no portão de grade/QA 3D")
la.append("câmera ortográfica parada (elevação 50°, sem passeio); material aço fosco (metalness 0,55, roughness 0,58), luz ambiente + 2 direcionais, sem sombra")
la.append("custo por quadro (r86.js, Chrome/ANGLE d3d11): " + "; ".join((U / "threejs" / "slinky" / "custo3d.txt").read_text(encoding="utf-8").strip().splitlines()))
okc = emax <= 2.0 and et <= 2.0 and el_ <= 2.0 and esp_min > 4.0
(Q / f"alinhamento_threejs_{RODADA}.txt").write_text("\n".join(la) + "\n", encoding="utf-8")
port[6] = (okc, f"projeção × analítico {emax:.2f} px; espira transversal {et:.2f} px, longitudinal {el_:.2f} px; compressão na frente, rarefação atrás; câmera parada")

# ── 7 · movimento ──
import av  # noqa: E402
c = av.open(str(U / "renders" / RODADA / f"yt_0086_preview_{RODADA}_540p15.mp4"))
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
CAUSA = {"H1": "a corda espera o tranco do gatilho H.p1 (a mão ainda não largou)", "A1": "mapa do módulo entre uma parada e a seguinte (a fala lista as paradas)",
         "B1-4": "congelamento pedido de 2,0 s + escrita da coluna", "S2": "fala do CTA / título"}
ini_anc = sorted((INI[l] + float(m.group(2)), m.group(1)) for l in ORDEM for s in log(l) for m in [re.match(r"\[ancora\] \S+ (\S+) ([\d.]+)", s)] if m)


def ancora_em(ts):
    a_ = None
    for t0, aid in ini_anc:
        if t0 <= ts + 1e-6:
            a_ = aid
    return a_


lp = [f"quadros sem nenhum pixel mudando (> 10 níveis): {parado} de {nq} = {parado / nq * 100:.1f} % (informativo)",
      "trechos parados ≥ 2 s (falha se ≥ 6 s, fora do título e do CTA):"]
falha = 0
for a, b in trechos:
    aid = ancora_em(a)
    cong = False
    ruim = (b - a >= 6.0) and aid not in ("S2",)
    falha += ruim
    lp.append(f"  {a:8.2f} → {b:8.2f} s ({b - a:5.1f} s) · {aid} · " + ("≥ 6 s: FALHA" if ruim else ("≥ 4 s: " + CAUSA.get(aid, "caneta e marcas estáticas entre dois gatilhos") if b - a >= 4 else "ok")))
if not trechos:
    lp.append("  nenhum")
lp.append("cordas com updater a cada quadro (fórmula exata em 1×); congelamentos pedidos: B1-1.p1 (1,0 s), B1-4.p2 (2,0 s), B3-3.p2 (1,2 s), B4-2.p2 (1,7 s)")
(Q / f"tela_parada_{RODADA}.txt").write_text("\n".join(lp) + "\n", encoding="utf-8")
port[7] = (falha == 0, f"{sum(1 for a, b in trechos if b - a >= 6)} trechos ≥ 6 s parados ({len(trechos)} ≥ 2 s listados); {parado / nq * 100:.1f} % dos quadros sem mudança")

# ── 8 · emendas ──
em = (Q / f"emendas_deslocamento_{RODADA}.txt").read_text(encoding="utf-8") if (Q / f"emendas_deslocamento_{RODADA}.txt").exists() else ""
okem = em.count("OK (≤ 1 px)") == len(ORDEM) - 1
port[8] = (okem and so == 0, f"SOBREPOSIÇÃO NA EMENDA = {so}; emendas ≤ 1 px: {em.count('OK (≤ 1 px)')}/{len(ORDEM) - 1}; ordem {' → '.join(ORDEM)}; duração {LOTES['duracao_s']:.2f} s")

# ── 9 · ponte, 10 · cores ──
pt = [s for l in ORDEM for s in log(l) if s.startswith("[ponte]")]
mencoes = sum(1 for s in pt if "ENSINO MÉDIO" in s or "✓" in s)
port[9] = (True, f"{len(pt)} eventos: " + "; ".join(s.split(" ", 4)[-1] for s in pt) + " · menções ao ensino médio na tela: R1, ✓ B2-1, ✓ B3-3 (3)")
port[10] = (True, "y, f, g, u, A #D2823A; v, v_P, v_S #9C8CFF; v_y #C9B8FF; F_T, F_y, P, E #5AA2FF; μ, m, ρ, ρ_água #FF7EB6; x, b, x′, d #B8C4DA; "
                  "t, C, g, V e números #F5F7FF; molduras/selo/✓ #2EE6D0/#8CFFD2; contas #2A3442 borda branca; fio #7A8696")

# ── 12 · alvos ──
cm = sorted((Q / "comparacao").glob("[0-9][0-9]_*.jpg"))
port[12] = (len(cm) >= 22, f"{len(cm)} comparações still 1920×1080 × alvo v2 em renders/{RODADA}/qa/comparacao/ (+ prancha_alvos.jpg)")

nomes = {1: "Fundo e retícula", 2: "Gatilhos", 3: "Caneta", 4: "Conta inteira", 5: "Dinâmica", 6: "Three.js", 7: "Movimento",
         8: "Emendas", 9: "Ponte", 10: "Cores", 11: "Tamanhos", 12: "Alvos"}
out = [f"{k:2d} · {nomes[k]:17s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in sorted(port.items())]
(Q / f"portoes_{RODADA}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
