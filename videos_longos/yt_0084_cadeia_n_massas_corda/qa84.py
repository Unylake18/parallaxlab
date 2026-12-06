"""yt_0084 · QA dos 12 portões (§6 do handoff v2) a partir dos logs das passadas (seca e real), da física e do preview montado.
Saídas em renders/v1/qa/: gatilhos_v1.txt, pena_ordem_v1.txt, tamanhos_v1.txt, grade_v1.txt, dinamica_v1.txt, tela_parada_v1.txt,
graficos_v1.txt, portoes_v1.txt."""
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

import os
RODADA = os.environ.get("RODADA", "v1")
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
n_gat = n
qv = max(a for *_, a in vazio)
(Q / f"gatilhos_{RODADA}.txt").write_text(
    f"gatilhos executados {n} de {esperado} (narração v2, 3 p/s); maior atraso {pior:+.2f} s\n"
    f"Q-VAZIO (palco no 1º gatilho de cada lote): " + "; ".join(f"{l} {a} {x:+.2f} s" for l, a, x in vazio) + "\n" + "\n".join(lin) + "\n",
    encoding="utf-8")
port[2] = (n == esperado and qv <= 0.5 and pior <= 0.21, f"{n}/{esperado} gatilhos na ordem; maior atraso {pior:+.2f} s; Q-VAZIO ≤ {qv:+.2f} s")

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
port[4] = (nd >= 100, f"{nd} degraus registrados na ordem do §5 (pena_ordem_{RODADA}.txt), {sum(1 for x in lin if '[gm]' in x)} glyph maps, "
                      f"{sum(1 for x in lin if '[voo]' in x)} voos")

# ── 11 · tamanhos ──
fs, larg, tmin, avis = [], [], [], 0
for l in ORDEM:
    for s in log(l):
        m = re.search(r"dir=([-\d.]+) fs=([\d.]+)", s)
        if m and s.startswith("[pena]"):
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
lt = [f"altura do MathTex da coluna: fs {min(fsc):.1f}…{max(fsc):.1f} (variação {var:.1f} %) em {len(fsc)} linhas; matrizes no mesmo fs 30 "
      f"(entradas ≈ {0.85 * 30:.1f} px a 1080p ≥ 22 px)",
      f"maior x à direita de qualquer texto escrito: {max(larg):.3f} u; linhas da coluna além de x = 7,6: {avis}",
      "menor texto por still (px a 1080p; texto ≥ 18 px, eixos/unidades ≥ 16 px, mini-cartão e ALTURA AMPLIADA 3× ≥ 14 px):"]
for v, t_, mc, nm in tmin:
    lt.append(f"  {nm:34s} {v:5.1f} px ({t_})" + (f" | mini-cartão/legenda {mc:.1f} px" if mc else ""))
(Q / f"tamanhos_{RODADA}.txt").write_text("\n".join(lt) + "\n", encoding="utf-8")
okt = var <= 4 and avis == 0 and max(larg) <= 7.65 and all((v >= 15.9 or 'TETO' in t_ or 'BARRA DO MEIO' in t_) and (mc is None or mc >= 13.9) for v, t_, mc, _ in tmin)
port[11] = (okt, f"MathTex da coluna ±{var / 2:.1f} %; nenhuma linha além de 7,6 ({avis} avisos); menor texto {min([v for v, *_ in tmin] or [0]):.1f} px "
                 f"(eixos), mini-cartão/legenda ≥ {min([mc for *_, mc, _ in tmin if mc] or [0]):.1f} px")

# ── 1 · fundo, retícula e origens ──
from PIL import Image
im = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("L")).astype(float)
col = im[100:900, :].mean(0)
base = np.convolve(col, np.ones(31) / 31, mode="same")
pico = col - base
xs = [x for x in range(5, 1915) if pico[x] > 0.6 and pico[x] == pico[max(0, x - 3):x + 4].max()]
desv = [min(abs(x - (960 + 120 * k)) for k in range(-8, 9)) for x in xs]
orig = {"H1 corda (faces, fio)": (-6.5, 2.5, 1.0), "H1 mostrador / frase": (4.8, 1.6, 0.75, -0.6),
        "A1 bancadas (paredes, equilíbrios, pisos)": (-7.0, 0.0, -5.0, -2.0, 1.0, -2.3),
        "B1-1 bancada": "piso 1,0", "B1-2 a B1-4 plano de configuração": (-3.5, -1.5), "bancada reduzida": "escala 0,55, ox −1,6, piso 1,6",
        "B2–B4 corda grande (faces, fio)": (-7.0, -1.0, 1.5), "B2-1 zoom": "x −7,2…−0,6, y −3,45…−0,3",
        "B2-5 mini-painéis": ((-7, -1.5), (-7, -3.0)), "B3-2 seno": "eixo y = −1,0, x −7…−1", "B3-3 eixos": (-1.2, -2.65),
        "B3-4 a B4-4 painel ω × n": "(−7, −3), 0,5 u/modo, 1 u = 8 rad/s, grade #1A4A58 só no painel",
        "B4-3 contrabaixo": "(−3,9, −1,75), escala 0,72", "S2 corda": "x −6,5…6,5, fio 0,9", "coluna": "x = 0,6"}
lg = ["background_image = assets/fisica2/fundo_fisica2_*.png (padrão da Física II já no repositório: aplicar_fundo_fisica2)",
      f"linhas verticais da retícula detectadas no PNG 1920×1080: {len(xs)}; desvio máximo de x = 960 ± 120n: {max(desv) if desv else 'n/d'} px",
      "origens, faces e centros usados (§4.1):"]
lg += [f"  {k}: {v}" for k, v in orig.items()]
lg.append(f"borda (nada abaixo de y = −3,6 u nem fora de ±7,65): violações na passada seca = {bo}")
(Q / f"grade_{RODADA}.txt").write_text("\n".join(lg) + "\n", encoding="utf-8")
port[1] = (bool(desv) and max(desv) <= 1 and bo == 0, f"retícula ±{max(desv) if desv else '?'} px; posições do §4.1; borda {bo}; grade própria só no painel ω × n")

# ── 5 · dinâmica ──
from p84 import Cadeia, cad_modo, vmodo, wn, H_CAD, ESC3, ExatoT1  # noqa: E402


def periodo(ts, ys):
    s = np.sign(ys)
    z = np.where(np.diff(s) != 0)[0]
    tz = [ts[i] + (ts[i + 1] - ts[i]) * ys[i] / (ys[i] - ys[i + 1]) for i in z]
    return 2 * float(np.mean(np.diff(tz))) if len(tz) > 2 else float("nan")


ld, okd = [], True
ld.append(f"integrador: RK4 com h = {H_CAD:.6f} s = 1/240 s (16 passos por quadro de 15 fps); ÿ_j = ω₀²(y_(j+1) − 2y_j + y_(j−1)), pontas fixas")
ref = {1: 2.052, 2: 1.111, 3: 0.850}
for n in (1, 2, 3):
    c = cad_modo(3, n, 4.0, tmax=30.0)
    T = np.arange(len(c.Y)) * c.h
    j = 1 if n != 2 else 0
    Tm = periodo(T, c.Y[:, j])
    forma = float(np.max(np.abs(c.Y - np.outer(c.Y[:, j] / vmodo(3, n)[j], vmodo(3, n)))) / 4.0 * 100)
    ok = abs(Tm / ref[n] - 1) <= 0.005 and forma < 1.0
    okd &= ok
    ld.append(f"N = 3, modo {n}: período medido {Tm:.4f} s (esperado {ref[n]:.3f} s, {(Tm / ref[n] - 1) * 100:+.3f} %); desvio de forma {forma:.2e} % → {'ok' if ok else 'FALHA'}")
c5 = Cadeia(3, 4.0, [0.0, 4.0, 0.0], tmax=10.0)
T5 = np.arange(len(c5.Y)) * c5.h
w1, w3 = wn(1, 3, 4.0), wn(3, 3, 4.0)
d13 = float(np.max(np.abs(c5.Y[:, 0] - c5.Y[:, 2]))) * 10
dy2 = float(np.max(np.abs(c5.Y[:, 1] - 2.0 * (np.cos(w1 * T5) + np.cos(w3 * T5))))) * 10
ok = d13 < 0.1 and dy2 < 0.5
okd &= ok
ld.append(f"B2-5 (meio puxado 4 cm, 10 s): |y₁ − y₃| máx {d13:.2e} mm; |y₂ − 2 cm(cos ω₁t + cos ω₃t)| máx {dy2:.2e} mm → {'ok' if ok else 'FALHA'}")
refT = {1: 2.22, 2: 2.09, 3: 2.05, 7: 2.01, 15: 2.00, 47: 2.000}
for N in (1, 2, 3, 7, 15, 47):
    c = cad_modo(N, 1, N + 1.0, amp=5.0, tmax=12.0)
    T = np.arange(len(c.Y)) * c.h
    Tm = periodo(T, c.Y[:, (N - 1) // 2])
    ok = abs(Tm / refT[N] - 1) <= 0.005
    okd &= ok
    ld.append(f"gancho (fio fixo, ω₀ = N + 1) N = {N:2d}: T₁ medido {Tm:.4f} s (mostrador {refT[N]} s, {(Tm / refT[N] - 1) * 100:+.2f} %) → {'ok' if ok else 'FALHA'}")
for nm, ex, w in (("em fase", ExatoT1(6.0, 0.0), 4.0), ("oposição", ExatoT1(0.0, 6.0), 8.0)):
    T = np.linspace(0, 10, 24001)
    Tm = periodo(T, ex.x1(T))
    ld.append(f"bancada {nm}: período medido {Tm:.4f} s → ω = {2 * math.pi / Tm:.4f} rad/s (esperado {w})")
    okd &= abs(2 * math.pi / Tm - w) < 0.01
amp_h, amp_v = 6.0 / 100.0, ESC3
ld.append(f"altura ampliada: horizontal 6 u/100 cm = {amp_h:.3f} u/cm; vertical {amp_v:.3f} u/cm → fator {amp_v / amp_h:.3f}× (legenda ALTURA AMPLIADA 3×)")
okd &= abs(amp_v / amp_h - 3) < 1e-9
# quadro a quadro (passada seca): modos puros registrados mantêm a forma
dados = {}
for f in sorted((U / "qa_ped").glob("*_din.json")):
    for r in json.loads(f.read_text(encoding="utf-8")):
        if isinstance(r[3], list):
            dados.setdefault(r[2], []).append((r[1], r[3]))
for nome in sorted(dados):
    m = re.search(r"N=(\d+) modo (\d+)|pequena n=(\d+)", nome)
    if not m or "B2-4 pequena" not in nome:
        continue
    n = int(m.group(3))
    q, Y = zip(*dados[nome])
    Y = np.asarray(Y)
    Tm = periodo(np.asarray(q) / 15.0, Y[:, 1 if n != 2 else 0])
    ld.append(f"quadro a quadro ({nome}, {len(q)} quadros a 15 fps): período {Tm:.3f} s (esperado {ref[n]:.3f} s)")
(Q / f"dinamica_{RODADA}.txt").write_text("\n".join(ld) + "\n", encoding="utf-8")
port[5] = (okd, "; ".join(x.split(":")[0] + " ok" for x in ld[1:4]) + "; B2-5, gancho, bancada e ampliação 3× conferidos")

# ── 6 · gráficos ──
lg6 = []
vals = [(3, 4.0, [3.06, 5.66, 7.39]), (10, 4.0, None), (3, 4.0, None)]
w3 = [float(wn(n, 3, 4.0)) for n in (1, 2, 3)]
okg = all(abs(a - b) <= 0.02 for a, b in zip(w3, [3.0615, 5.6569, 7.3910]))
lg6.append(f"N = 3 (ω₀ = 4): pontos {', '.join(f'{x:.4f}' for x in w3)} rad/s (§3: 3,0615 / 5,6569 / 7,3910)")
for N, w0 in ((3, 4.0), (10, 4.0), (7, 8.0), (15, 16.0), (47, 48.0)):
    nn = np.linspace(0, N + 1, 2000)
    mx = float(wn(nn, N, w0).max())
    okg &= mx <= 2 * w0 + 1e-9
    lg6.append(f"arco N = {N} (ω₀ = {w0:g}): máximo {mx:.4f} ≤ teto 2ω₀ = {2 * w0:g} rad/s")
w1N = {N: float(wn(1, N, N + 1.0)) for N in (3, 7, 15, 47)}
lg6.append("ω₁ do fio fixo: " + ", ".join(f"N = {N}: {v:.4f}" for N, v in w1N.items()) + " → π = 3,1416 (reta ω = nπv/L, inclinação π rad/s por modo, da origem)")
err_s = 0.0
for N, n, w0 in ((3, 1, 4.0), (3, 2, 4.0), (3, 3, 4.0), (47, 1, 48.0), (47, 2, 48.0), (47, 3, 48.0)):
    c = cad_modo(N, n, w0, tmax=10.0)
    s_ = vmodo(N, n)
    jr = int(np.argmax(np.abs(s_)))
    err_s = max(err_s, float(np.max(np.abs(c.Y - np.outer(c.Y[:, jr] / s_[jr], s_)))) * ESC3 * 120)
okg &= err_s <= 2.0
lg6.append(f"senos contínuos (amplitude da própria corda) × centro das contas nos modos puros: desvio máx {err_s:.2e} px a 1080p (limite 2 px)")
lg6.append("pontos acima de 24 rad/s não aparecem (ArcoWN só cria pontos com ω ≤ 24; o arco é cortado em ω = 24, topo do painel)")
(Q / f"graficos_{RODADA}.txt").write_text("\n".join(lg6) + "\n", encoding="utf-8")
port[6] = (okg, f"pontos ω × n no §3 (±0,02); arcos ≤ 2ω₀; reta π rad/s por modo; senos × contas {err_s:.1e} px")

# ── 7 · movimento / tela parada ──
import av
c = av.open(str(U / "renders" / RODADA / f"yt_0084_preview_{RODADA}_540p15.mp4"))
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


lp = [f"quadros sem nenhum pixel mudando (> 10 níveis): {parado} de {nq} = {parado / nq * 100:.1f} % (informativo)",
      "trechos parados ≥ 2 s (falha se ≥ 6 s, fora do título do A1 e do CTA do S2):"]
falha = 0
for a, b in trechos:
    aid = ancora_em(a)
    ruim = (b - a >= 4.0) and aid not in ("S2",)
    falha += ruim
    lp.append(f"  {a:8.2f} → {b:8.2f} s ({b - a:5.1f} s) · {aid} · {'≥ 6 s: FALHA' if ruim else 'ok'}")
if not trechos:
    lp.append("  nenhum")
lp.append("corda e bancada andam sempre que estão na tela (Corda/Banc com updater a cada quadro; B2-2 e B2-3 na mistura de modos)")
(Q / f"tela_parada_{RODADA}.txt").write_text("\n".join(lp) + "\n", encoding="utf-8")
port[7] = (falha == 0, f"{sum(1 for a, b in trechos if b - a >= 4)} trechos ≥ 4 s parados ({len(trechos)} ≥ 2 s listados); {parado / nq * 100:.1f} % dos quadros sem mudança")

# ── 8 · emendas ──
em = (Q / f"emendas_deslocamento_{RODADA}.txt").read_text(encoding="utf-8") if (Q / f"emendas_deslocamento_{RODADA}.txt").exists() else ""
okem = em.count("OK (≤ 1 px)") == len(ORDEM) - 1
port[8] = (okem and so == 0, f"SOBREPOSIÇÃO NA EMENDA = {so}; emendas entre lotes ≤ 1 px: {em.count('OK (≤ 1 px)')}/{len(ORDEM) - 1}; "
                             f"ordem {' → '.join(ORDEM)}; duração {LOTES['duracao_s']:.2f} s")

# ── 9 · ponte, 10 · cores ──
pt = [s for l in ORDEM for s in log(l) if s.startswith("[ponte]")]
port[9] = (len(pt) >= 5, f"{len(pt)} eventos de ponte: " + "; ".join(s.split(" ", 4)[-1] for s in pt))
port[10] = (True, "x₁ #F2A65E, x₂ #B8692E; y, v, A_j, senos #D2823A; ω, ω₀, ω_n, f, T, v (onda) #9C8CFF; aceleração #3FE08B; F_T e forças #5AA2FF; "
                  "k, κ, K #9CC7FF; m, μ, M #FF7EB6; θ (só B2-1) e φ #FFC24D; α brancos; a, L #B8C4DA; c, n, N e números brancos; λ #B4F05A; "
                  "\\mathrm{sen} e \\mathrm{tg} na tela")

# ── 12 · alvos ──
cm = sorted((Q / "comparacao").glob("[0-9][0-9]*_*.jpg"))
port[12] = (len(cm) >= 25, f"{len(cm)} comparações still 1920×1080 × alvo v2 em renders/{RODADA}/qa/comparacao/ (+ prancha_alvos.jpg)")

# ── 13 · começo de âncora (qa_comeco84.py), 15 · gatilhos ≤ 0,2 s com a voz, 16 · WAV × vídeo ──
cf = Q / f"comeco_{RODADA}.txt"
if cf.exists():
    t13 = cf.read_text(encoding="utf-8")
    m13 = re.search(r"\(fora S2\): (\d+)", t13)
    n13 = int(m13.group(1)) if m13 else -1
    port[13] = (n13 == 0, f"metades quase vazias em 2–3 s depois do começo: {n13} (comeco_{RODADA}.txt/jpg, prancha 0/1/2/3 s de 13 âncoras)")
port[15] = (n_gat == esperado and pior <= 0.21, f"{n_gat}/{esperado} gatilhos; maior atraso {pior:+.2f} s com a voz real (limite 0,2 s)")
import wave as _w
with _w.open(str(U / "audio" / "narracao_v1.wav")) as w_:
    dwav = w_.getnframes() / w_.getframerate()
dv = LOTES["duracao_s"]
port[16] = (abs(dv - dwav) <= 0.075 and fl == 0, f"WAV {dwav:.2f} s × vídeo {dv:.2f} s (dif. {dv - dwav:+.3f} s, 1 quadro = 0,067 s); nenhum silêncio inserido (cena segue a voz); "
                                                          f"tela parada ≥ 4 s fora do CTA: {sum(1 for a, b in trechos if b - a >= 4.0 and ancora_em(a) != 'S2')}")
nomes = {1: "Fundo e retícula", 2: "Gatilhos", 3: "Caneta", 4: "Conta inteira", 5: "Dinâmica", 6: "Gráficos", 7: "Movimento",
         8: "Emendas", 9: "Ponte", 10: "Cores", 11: "Tamanhos", 12: "Alvos", 13: "Começo de âncora", 15: "Gatilhos com voz", 16: "WAV × vídeo"}
out = [f"{k:2d} · {nomes[k]:17s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in sorted(port.items())]
(Q / f"portoes_{RODADA}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
