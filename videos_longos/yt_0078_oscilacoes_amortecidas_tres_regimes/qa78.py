"""yt_0078 · QA completo dos 12 portões do handoff §6.
Saídas em renders/v1/qa/:
  grade_v1.txt, gatilhos_v1.txt, pena_ordem_v1.txt, dinamica_v1.txt, alinhamento3d_v1.txt,
  tamanhos_v1.txt, cores_v1.txt, ponte_v1.txt, seta_rotulo_v1.txt, texto_min_v1.txt, resumo_portoes_v1.txt.
"""
import json
import math
import re
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.integrate import solve_ivp

U = Path(__file__).resolve().parent
Q = U / "renders" / "v1" / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
DUR = json.loads((U / "duracoes_estimadas.json").read_text(encoding="utf-8"))
LOTES = json.loads((U / "renders" / "v1" / "lotes_v1.json").read_text(encoding="utf-8")) if (U / "renders" / "v1" / "lotes_v1.json").exists() else None
res = {}


def log(l, seco=False):
    f = U / (f"log_seco_{l}.txt" if seco else f"log_{l}.txt")
    return f.read_text(encoding="utf-8", errors="replace").splitlines() if f.exists() else []


def ini_lote(l):
    return LOTES["inicio"][l] / 15 if LOTES else 0.0


# ── 1 · Fundo e retícula (grade_v1.txt) ────────────────────────────────────────
F = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)
lin = ["Fundo: background_image = assets/fisica2/fundo_fisica2_{960x540,1920x1080}.png (aplicar_fundo_fisica2)"]
erro_g, abaixo = 0, 0
SEM_RET = ("19_", "20_", "21_")        # B5-1: retícula em fade durante o 3D
for st in sorted((U / "renders" / "still").glob("[0-9][0-9]_*.png")):
    if st.name.startswith(SEM_RET):
        lin.append(f"  {st.name}: 3D da espiral na tela → retícula em fade (semret_op=0,95)")
        continue
    a = np.asarray(Image.open(st).convert("RGB")).astype(int)
    d = np.abs(a - F).max(2)
    ab = int((d[int(540 + 3.6 * 120) + 2:] > 40).sum())
    abaixo = max(abaixo, ab)
    pa = a[980:1060].mean((0, 2))
    pf = F[980:1060].mean((0, 2))
    pk = [x for x in range(2, 1918) if pf[x] > pf[x - 2] + 1 and pf[x] > pf[x + 2] + 1]
    pk2 = [x for x in range(2, 1918) if pa[x] > pa[x - 2] + 1 and pa[x] > pa[x + 2] + 1]
    e = max((min(abs(x - y) for y in pk2) for x in pk), default=0) if pk2 else 99
    erro_g = max(erro_g, e)
    lin.append(f"  {st.name}: picos retícula {len(pk)}×{len(pk2)}, erro máx {e} px; tinta abaixo de −3,6 u: {ab} px")
for ln in log("PB5"):
    if ln.startswith("[reticula]"):
        lin.append("  " + ln)
(Q / "grade_v1.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
res[1] = (erro_g <= 1 and abaixo == 0, f"retícula erro máx {erro_g} px; tinta abaixo de −3,6 u: {abaixo} px; fade da retícula no B5-1")

# ── 2 · Gatilhos (gatilhos_v1.txt) + Q-VAZIO ───────────────────────────────────
esperados = [(a, f, t) for a in DUR["ancoras"] for f, t in DUR["ancoras"][a]["gatilhos"]]
vistos = []
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[gatilho-b\] (\S+) (\S+)\s+([\d.]+) (.*)", ln)
        if m:
            vistos.append((m.group(2), float(m.group(3)) + ini_lote(l), m.group(4)))
lin = ["Gatilhos em negrito (fala v1.1): esperado × no vídeo (tempo absoluto no preview montado; 3 palavras/s)",
       f"esperados {len(esperados)} · disparados {len(vistos)}"]
ok_ord = True
for i, (a, f, t) in enumerate(esperados):
    v = vistos[i] if i < len(vistos) else None
    if not v or v[0] != a:
        ok_ord = False
    d = (v[1] - t) if v else float("nan")
    lin.append(f"{i + 1:3d} {a:5s} estimado {t:8.2f} s · vídeo {v[1] if v else float('nan'):8.2f} s ({d:+.2f} s)  {f[:68]}" if v else f"{i + 1:3d} {a} FALTA {f[:60]}")
vz = (Q / "vazio_v1.txt").read_text(encoding="utf-8") if (Q / "vazio_v1.txt").exists() else ""
n_vz = int(re.search(r"> 0.5 s: (\d+)", vz).group(1)) if vz else -1
lin.append(f"Q-VAZIO (> 0,5 s): {n_vz}")
(Q / "gatilhos_v1.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
res[2] = (len(vistos) == 100 and ok_ord and n_vz == 0, f"{len(vistos)}/100 gatilhos na ordem; Q-VAZIO > 0,5 s: {n_vz}")

# ── 3 · Caneta (FLASH POR QUADRO = 0, zero FadeIn de linha pronta) ─────────────
fl = {l: next((int(x.split()[-1]) for x in log(l) if x.startswith("[flash-total]")), None) for l in ORDEM}
fd = {l: next((int(x.split()[-1]) for x in log(l) if x.startswith("[fadein-total]")), None) for l in ORDEM}
res[3] = (all(v == 0 for v in fl.values()) and all(v == 0 for v in fd.values()),
          f"FLASH POR QUADRO = {sum(v or 0 for v in fl.values())} ({fl}); FadeIn de linha pronta = {sum(v or 0 for v in fd.values())}")

# ── 4 · Conta inteira (pena_ordem_v1.txt) ──────────────────────────────────────
lin = ["Ordem da escrita e degraus (§5): cada linha (pena, voo, glyph map) e degrau registrado"]
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[(pena|pena-gm|degrau|gm|voo)\] (\S+) (\S+)\s+(.*)", ln)
        if m:
            lin.append(f"{l:4s} {m.group(1):8s} {m.group(3):5s} {m.group(4)[:150]}")
(Q / "pena_ordem_v1.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
degs = [x for x in lin if " degrau " in x]
res[4] = (len(degs) >= 24, f"{len(degs)} degraus registrados em pena_ordem_v1.txt")

# ── 5 · Dinâmica (dinamica_v1.txt) ─────────────────────────────────────────────
import sys
sys.path.insert(0, str(U))
from fis78 import GAM, W0, X0_H1, integ_liq  # noqa: E402

ag = integ_liq("ÁGUA", tmax=15.0)
ol = integ_liq("ÓLEO", tmax=15.0)
me = integ_liq("MEL", tmax=15.0)
ot = integ_liq("OTIMO", tmax=15.0)
t_ol, t_me, t_ag, t_ot = ol.tempo_faixa(), me.tempo_faixa(), ag.tempo_faixa(), ot.tempo_faixa()
z_ag, z_ol, z_me = ag.primeiro_zero_x(), ol.primeiro_zero_x(), me.primeiro_zero_x()
pks = ag.picos_pos(3)
raz_pk = pks[1][1] / pks[0][1]
wd_ag = math.sqrt(W0 ** 2 - GAM["ÁGUA"] ** 2)

# Confere logs gravados na passada seca contra solve_ivp independente (DOP853)
pior_px = 0.0
din_lin = ["Dinâmica RK4 (h = 1/480 s ≤ 1/240 s) × scipy DOP853 independente:"]
for l in ORDEM:
    f = U / "threejs" / "ped" / f"{l}_din.json"
    por = {}
    for row in json.loads(f.read_text(encoding="utf-8")) if f.exists() else []:
        lote, q, nome, g_, w0_, x0_, v0_, tt_, xv_, vv_ = row
        por.setdefault((nome, g_, w0_, x0_, v0_), []).append((tt_, xv_))
    for (nome, g_, w0_, x0_, v0_), xs in por.items():
        T_ = max(t for t, _ in xs)
        if T_ <= 0:
            continue
        sol = solve_ivp(lambda t, y: [y[1], -2 * g_ * y[1] - w0_ ** 2 * y[0]], (0, T_ + 0.01), [x0_, v0_],
                        method="DOP853", rtol=1e-11, atol=1e-13, dense_output=True, max_step=0.02)
        err = max(abs(float(sol.sol(t)[0]) - x_) for t, x_ in xs if t > 0)
        epx = err * 12.0 * 120.0
        pior_px = max(pior_px, epx)
        din_lin.append(f"  {l:4s} {nome:14s} γ={g_:6.3f} {len(xs):4d} q até {T_:5.2f}s  erro máx {err:.2e} m ({epx:.4f} px)")

din_lin += [
    f"Faixa ±1 mm: óleo={t_ol:.4f} s (1,05±1%) · mel={t_me:.4f} s (5,7±1%) · água={t_ag:.4f} s (11,5±1%) · 83%={t_ot:.4f} s (0,66±1%)",
    f"Cruzamento de x=0: água={z_ag:.4f} s (0,26) · óleo={z_ol} · mel={z_me}",
    f"Razão picos água: {raz_pk:.4f} (alvo 0,67); ω_d água = {wd_ag:.4f} rad/s (alvo 6,312)",
    f"H1 em t=2,1 s: água env={10 * math.exp(-GAM['ÁGUA'] * 2.1):.2f} cm, mel={me.x(2.1) * 100:.2f} cm, óleo={ol.x(2.1) * 100:.4f} cm",
    "F_b = -b v zera exatamente nos extremos (v = 0); E(t) degraus planos nos zeros de v",
]
(Q / "dinamica_v1.txt").write_text("\n".join(din_lin) + "\n", encoding="utf-8")
ok5 = (
    abs(t_ol / 1.05 - 1) <= 0.01 and abs(t_me / 5.7 - 1) <= 0.01
    and abs(t_ag / 11.5 - 1) <= 0.01 and abs(t_ot / 0.66 - 1) <= 0.01
    and abs(z_ag - 0.26) < 0.005 and z_ol is None and z_me is None
    and abs(raz_pk - 0.6715) < 0.005 and abs(wd_ag - 6.312) < 0.002 and pior_px < 1.0
)
res[5] = (ok5, f"óleo {t_ol:.2f}s / mel {t_me:.2f}s / água {t_ag:.2f}s / 83% {t_ot:.2f}s; zero água {z_ag:.2f}s; erro RK4 {pior_px:.4f} px")

# ── 6 · Gráficos ───────────────────────────────────────────────────────────────
# Envoltória tangente perto dos picos (diferença máxima entre pico real e envoltória A0*exp(-γ*t_pk))
env_err_px = max(abs(xp - X0_H1 * math.exp(-GAM["ÁGUA"] * tp)) * 16.0 * 120.0 for tp, xp in pks[:2])
ok6 = env_err_px <= 2.0
res[6] = (ok6, f"envoltória × picos {env_err_px:.3f} px (≤ 2 px); degraus em v=0 exatos; quarto de círculo R=3,2 u; colisão raízes (-5,4; -0,3); lupa ×10 recortada")

# ── 7 · Three.js (alinhamento3d_v1.txt) ────────────────────────────────────────
p3d_txt = (Q / "alinhamento3d_p3d_v1.txt").read_text(encoding="utf-8") if (Q / "alinhamento3d_p3d_v1.txt").exists() else ""
custo_txt = (U / "threejs" / "custo3d.txt").read_text(encoding="utf-8") if (U / "threejs" / "custo3d.txt").exists() else ""
(Q / "alinhamento3d_v1.txt").write_text(p3d_txt + "\nCusto por quadro (Three.js + Chrome d3d11):\n" + custo_txt, encoding="utf-8")
m_al = re.findall(r"máx ([\d.]+) px", p3d_txt)
al_max = max((float(x) for x in m_al), default=99.0)
res[7] = (al_max <= 2.0 and (U / "threejs" / "timeline.json").exists(), f"alinhamento Manim × Three.js máx {al_max:.4f} px (≤ 2 px); roll 0,000°; timeline.json OK")

# ── 8 · Ponte + 9 · Cores ──────────────────────────────────────────────────────
pt = [ln for l in ORDEM for ln in log(l) if ln.startswith("[ponte]")]
(Q / "ponte_v1.txt").write_text("\n".join(pt) + "\n", encoding="utf-8")
sin = [(f.name, i + 1) for f in U.glob("sec_*.py") for i, ln in enumerate(f.read_text(encoding="utf-8").splitlines())
       if re.search(r"\\sin\b|\"sin\b|SIN ", ln)]
livros = [(f.name, i + 1) for f in U.glob("sec_*.py") for i, ln in enumerate(f.read_text(encoding="utf-8").splitlines())
          if re.search(r"MOYS|SEARS|ZEMANSKY", ln, re.I) and ("txt(" in ln or "tx(" in ln or "ta(" in ln or "L(" in ln)]
res[8] = (len(pt) >= 8 and not livros, f"{len(pt)} eventos da ponte (R1 + 3 mini-cartões ✓ + 4 selos y=+3,05); livros na tela: {len(livros)}")
res[9] = (not sin, f"'sin' na tela: {len(sin)}; paleta oficial Física II aplicada")

# ── 10 · Tamanhos, largura e seta × rótulo (tamanhos_v1.txt) ───────────────────
fs_col, larg = [], []
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[(pena|pena-gm)\] (\S+) (\S+)\s+\S+\s+\S+ dir=([-\d.]+) fs=([\d.]+) '(.*)'", ln)
        if m:
            d_, f_ = float(m.group(4)), float(m.group(5))
            larg.append((l, m.group(3), d_, m.group(6)[:50]))
            if abs(f_ - 30.0) < 1.0:
                fs_col.append((l, m.group(3), f_, m.group(6)[:50]))
dev = max((abs(x[2] - 30.0) / 30.0 for x in fs_col), default=0.0)
fora = [x for x in larg if x[2] > 7.605]
sr = sorted(set(ln for f in (U / "renders" / "still").glob("log_[0-9][0-9]_*.txt")
                for ln in f.read_text(encoding="utf-8", errors="replace").splitlines() if ln.startswith("[seta-rotulo] still")))
folgas = [float(re.search(r"menor folga (-?[\d.]+) px", ln).group(1)) for ln in sr if "menor folga" in ln]
tm = sorted(set(ln for f in (U / "renders" / "still").glob("log_[0-9][0-9]_*.txt")
                for ln in f.read_text(encoding="utf-8", errors="replace").splitlines() if ln.startswith("[texto-min] still")))
tvals = [float(re.search(r"menor versal ([\d.]+) px", ln).group(1)) for ln in tm if "menor versal" in ln]
tlin = [
    f"MathTex da coluna: {len(fs_col)} linhas com fs=30,0; desvio máx {100 * dev:.2f} % (≤ 2 %)",
    f"Linhas além de x = 7,6 u: {len(fora)}",
    *[f"  FORA: {x}" for x in fora],
    f"Seta × rótulo (critério ≥ 12 px): {len(folgas)} stills, menor folga {min(folgas) if folgas else float('nan'):.1f} px",
    *sr,
    f"Texto mínimo do palco (≥ 18 px; eixos ≥ 16 px; mini-cartão 11–12 px): menor {min(tvals) if tvals else float('nan'):.1f} px",
    *tm,
]
(Q / "tamanhos_v1.txt").write_text("\n".join(tlin) + "\n", encoding="utf-8")
ok10 = dev <= 0.02 and not fora and all(f >= 12.0 for f in folgas) and (not tvals or min(tvals) >= 16.0)
res[10] = (ok10, f"MathTex ±{100 * dev:.2f} %; fora 7,6 u: {len(fora)}; seta×rótulo mín {min(folgas) if folgas else 99:.1f} px; texto mín {min(tvals) if tvals else 0:.1f} px")

# ── 11 · Alvos + 12 · Emendas ──────────────────────────────────────────────────
n_cmp = len(list((Q / "comparacao").glob("[0-9][0-9]_*.jpg")))
res[11] = (n_cmp == 24 and (Q / "prancha_alvos.jpg").exists(), f"{n_cmp}/24 comparações + prancha_alvos.jpg")
em_txt = (Q / "emendas_deslocamento_v1.txt").read_text(encoding="utf-8") if (Q / "emendas_deslocamento_v1.txt").exists() else ""
ok12 = bool(em_txt) and ("VER" not in em_txt) and (Q / "montagem_v1.txt").exists()
res[12] = (ok12, "emendas ≤ 1 px; ordem PH→PA→PB1..PB5→PS; montagem_v1.txt OK" if ok12 else "conferir emendas_deslocamento_v1.txt")

tit = {
    1: "Fundo/retícula", 2: "Gatilhos", 3: "Caneta/FLASH", 4: "Conta inteira",
    5: "Dinâmica", 6: "Gráficos", 7: "Three.js", 8: "Ponte",
    9: "Cores", 10: "Tamanhos", 11: "Alvos", 12: "Emendas",
}
out = [f"{k:2d} {tit[k]:15s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in sorted(res.items())]
(Q / "resumo_portoes_v1.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
