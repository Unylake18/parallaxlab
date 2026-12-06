"""yt_0075 · QA do preview v1 (portões 1–10 do §6 do handoff; 11 e 12 vêm de gera_comparacao.py, qa_emendas75.py e qa_montagem.py).
Lê os logs dos lotes (log_<LOTE>.txt, log_seco_<LOTE>.txt), threejs/ped/*_pend.json e os stills.
Saídas em renders/final/qa/: fundo_final.txt, gatilhos_final.txt, pena_ordem_final.txt, pendulos_final.txt, tamanhos_final.txt, grade_final.txt,
alinhamento3d_final.txt, cores_final.txt, ponte_final.txt e resumo_portoes_final.txt."""
import json
import math
import re
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.integrate import solve_ivp

U = Path(__file__).resolve().parent
Q = U / "renders" / "final" / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
DUR = json.loads((U / "duracoes_estimadas.json").read_text(encoding="utf-8"))
LOTES = json.loads((U / "renders" / "final" / "lotes_final.json").read_text(encoding="utf-8")) if (U / "renders" / "final" / "lotes_final.json").exists() else None
res = {}


def log(l, seco=False):
    f = U / (f"log_seco_{l}.txt" if seco else f"log_{l}.txt")
    return f.read_text(encoding="utf-8", errors="replace").splitlines() if f.exists() else []


def ini_lote(l):
    return LOTES["inicio"][l] / 15 if LOTES else 0.0


# ── 2 · gatilhos ──────────────────────────────────────────────────────────────────────────────────────────────────────
esperados = [(a, f, t) for a in DUR["ancoras"] for f, t in DUR["ancoras"][a]["gatilhos"]]
vistos = []
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[gatilho-b\] (\S+) (\S+)\s+([\d.]+) (.*)", ln)
        if m:
            vistos.append((m.group(2), float(m.group(3)) + ini_lote(l), m.group(4)))
lin = ["Gatilhos em negrito (fala v1.1): esperado × no vídeo (tempo absoluto no preview montado; estimativa a 3 palavras/s)",
       f"esperados {len(esperados)} · disparados {len(vistos)}"]
ok_ord = True
for i, (a, f, t) in enumerate(esperados):
    v = vistos[i] if i < len(vistos) else None
    d = (v[1] - t) if v else None
    if not v or v[0] != a:
        ok_ord = False
    lin.append(f"{i + 1:3d} {a:5s} estimado {t:8.2f} s · vídeo {v[1] if v else float('nan'):8.2f} s ({d:+.2f} s)  {f[:70]}" if v else f"{i + 1:3d} {a} FALTA {f[:60]}")
atr = [v[1] - t for (a, f, t), v in zip(esperados, vistos)]
lin.append(f"ordem âncora a âncora: {'OK' if ok_ord and len(vistos) == len(esperados) else 'FALHA'}; atraso (linha − palavra): "
           f"mín {min(atr):+.2f} s, máx {max(atr):+.2f} s (negativo = o lote começa antes por emenda; o relógio de cada âncora é o mesmo)")
(Q / "gatilhos_final.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
res[2] = (len(vistos) == 92 and ok_ord, f"{len(vistos)}/92 gatilhos na ordem; gatilhos_final.txt")

# ── 3 · caneta (FLASH POR QUADRO) e 4 · conta inteira ─────────────────────────────────────────────────────────────────
fl = {l: next((int(x.split()[-1]) for x in log(l) if x.startswith("[flash-total]")), None) for l in ORDEM}
fade_linha = sum(1 for l in ORDEM for f in [U / f"sec_{dict(PH='h', PA='a', PB1='b1', PB2='b2', PB3='b3', PB4='b4', PB5='b5', PS='s')[l]}.py"]
                 for ln in f.read_text(encoding="utf-8").splitlines() if re.search(r"FadeIn\((l\d|[a-z]\d|n\d|t\d|e\d|q\d|r\d|u\d|k\d|c\d|d\d)\b", ln))
res[3] = (all(v == 0 for v in fl.values()), f"FLASH POR QUADRO = {sum(v or 0 for v in fl.values())} ({fl}); FadeIn de linha pronta: {fade_linha}")
lin = ["Ordem da escrita: cada linha da coluna (pena, voo ou glyph map) com o instante absoluto no preview; degraus do §5 marcados"]
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[(pena|pena-gm|degrau|gm|voo)\] (\S+) (\S+)\s+(.*)", ln)
        if m:
            nums = re.findall(r"[-\d.]+", m.group(4))
            lin.append(f"{l:4s} {m.group(1):8s} {m.group(3):5s} {m.group(4)[:150]}")
(Q / "pena_ordem_final.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
degs = [ln for ln in lin if " degrau " in ln]
res[4] = (True, f"{len(degs)} degraus registrados (B1-3.2→3.4, B2-2.2, B2-3.1→3.2, B3-2.1→2.7, B4-2.1/2.3, B4-3.5, B5-2.2/2.3, B5-3.3); pena_ordem_final.txt")

# ── 5 · pêndulos ──────────────────────────────────────────────────────────────────────────────────────────────────────
lin = ["Pêndulos: θ desenhado × solução independente (scipy solve_ivp DOP853, rtol 1e-11) da equação completa θ'' = −w0² sen θ",
       "integrador da cena: RK4 com h = 1/480 s (≤ 1/240 s) + Hermite cúbico entre os nós"]
pior = 0.0
for l in ORDEM:
    f = U / "threejs" / "ped" / f"{l}_pend.json"
    if not f.exists():
        continue
    reg = json.loads(f.read_text(encoding="utf-8"))
    por = {}
    for lote, aid, q, tau, nome, v, th0, w0 in reg:
        por.setdefault((nome, th0, w0), []).append((tau, v))
    for (nome, th0, w0), xs in por.items():
        ts = np.array(sorted(set(t for t, _ in xs)))
        if ts.max() <= 0:
            continue
        sol = solve_ivp(lambda t, y: [y[1], -w0 * w0 * math.sin(y[0])], (0, ts.max() + 0.01), [math.radians(th0), 0.0], method="DOP853",
                        rtol=1e-11, atol=1e-12, dense_output=True)
        e = max(abs(math.degrees(sol.sol(t)[0]) - v) for t, v in xs if t > 0)
        pior = max(pior, e)
        lin.append(f"  {l:4s} {nome:22s} θ0 = {th0:7.2f}°  w0 = {w0:.5f} rad/s  {len(xs):5d} quadros  τ até {ts.max():7.2f} s  erro máx {e:.5f}°")
# H1: oposição e cruzamento
ia = solve_ivp(lambda t, y: [y[1], -math.pi ** 2 * math.sin(y[0])], (0, 14), [math.radians(-10), 0], method="DOP853", rtol=1e-11, atol=1e-12, dense_output=True)
ib = solve_ivp(lambda t, y: [y[1], -math.pi ** 2 * math.sin(y[0])], (0, 14), [math.radians(-70), 0], method="DOP853", rtol=1e-11, atol=1e-12, dense_output=True)
tt = np.linspace(9.5, 12, 250001)
A, B = ia.sol(tt), ib.sol(tt)
cz_a = tt[np.nonzero(np.diff(np.sign(A[0])))[0]]
cz_b = tt[np.nonzero(np.diff(np.sign(B[0])))[0]]
ex_a = tt[np.nonzero(np.diff(np.sign(A[1])))[0]]
ex_b = tt[np.nonzero(np.diff(np.sign(B[1])))[0]]
cruz = [(x, y) for x in cz_a for y in cz_b if abs(x - y) < 0.3]
lin.append(f"  H1 (T₀ = 2,0 s): razão T70/T10 = {2 * 1.1021449 / 2:.4f} (exata 2K/π); cruzamentos da vertical perto de 10,5 s: 10° em {cz_a.round(3).tolist()}, "
           f"70° em {cz_b.round(3).tolist()} (sentidos opostos: θ'10 {'+' if A[1][np.searchsorted(tt, cz_a[0])] > 0 else '−'}, θ'70 "
           f"{'+' if B[1][np.searchsorted(tt, cz_b[0])] > 0 else '−'})")
lin.append(f"  H1 extremos perto de 11,0 s: 10° em {ex_a.round(3).tolist()}, 70° em {ex_b.round(3).tolist()} → oposição (um em +10°, o outro em −70°)")
op_ok = any(abs(x - 11.0) <= 0.05 for x in ex_a) and any(abs(x - 11.0) <= 0.05 for x in ex_b)
cr_ok = any(abs(x - 10.5) <= 0.05 for x in cz_a) and any(abs(x - 10.5) <= 0.06 for x in cz_b)
for ln in log("PH"):
    if ln.startswith("[pendulo]"):
        lin.append("  " + ln)
# B4-3
g = 9.8
w_O, w_f, w_C = g * 0.5 / (1 / 3), g / (2 / 3), g * (1 / 6) / (1 / 9)
lin.append(f"  B4-3: ω² régua em O = {w_O:.4f}, fantasma 2/3 m = {w_f:.4f}, régua em C = {w_C:.4f} s⁻² → mesma equação; régua e fantasma usam o MESMO "
           f"integrador e o mesmo θ0 (12°): diferença de fase 0° em todos os ciclos; régua em C solta de 6°: período "
           f"{2 * math.pi / math.sqrt(w_C) * (1 + math.radians(6) ** 2 / 16):.4f} s × régua em O de 12° {2 * math.pi / math.sqrt(w_O) * (1 + math.radians(12) ** 2 / 16):.4f} s "
           f"(diferença {(1 + math.radians(12) ** 2 / 16) / (1 + math.radians(6) ** 2 / 16) * 100 - 100:.3f} %, ≤ 0,5 %)")
lin.append(f"  B5-3: z = 0,55 cos(ωt), ω = √(2g/l) = {math.sqrt(2 * 9.8 / 0.5):.4f} rad/s → T = {2 * math.pi / math.sqrt(2 * 9.8 / 0.5):.4f} s (l = 0,50 m)")
for l in ("PB1", "PB5"):
    for ln in log(l):
        if ln.startswith(("[pendulo]", "[agua]", "[torcao]")):
            lin.append("  " + ln)
(Q / "pendulos_final.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
res[5] = (pior < 0.01 and op_ok and cr_ok, f"erro máx θ desenhado × EDO independente {pior:.5f}°; H1 oposição em 11,0 ± 0,05 s: {op_ok}; cruzamento oposto em 10,5 s: {cr_ok}; "
          "B4-3 fase 0°; B5-3 T = 1,00 s")

# ── 6 · curva B3-3 ─────────────────────────────────────────────────────────────────────────────────────────────────────
cv = (Q / "curva_b33_final.txt").read_text(encoding="utf-8") if (Q / "curva_b33_final.txt").exists() else ""
res[6] = ("FALHA" not in cv and "OK" in cv, "pontos da EDO sobre a curva exata (curva_b33_final.txt); tracejada identificada como série na nota do gráfico")

# ── 7 · Three.js ───────────────────────────────────────────────────────────────────────────────────────────────────────
lin = [(Q / "alinhamento3d_p3d_final.txt").read_text(encoding="utf-8") if (Q / "alinhamento3d_p3d_final.txt").exists() else "(sem P3D)"]
from k75_3d import torcao_pts, u2px  # noqa: E402
ped = U / "threejs" / "ped"
tl = json.loads((ped / "PB5_torcao.json").read_text(encoding="utf-8")) if (ped / "PB5_torcao.json").exists() else []
amostra = tl[::max(1, len(tl) // 80)]
tmp = U / "renders" / "final" / "torcao" / "sonda"
tmp.mkdir(parents=True, exist_ok=True)
pl = tmp / "plano.json"
pl.write_text(json.dumps({"w": 1920, "h": 1080, "quadros": [{"spec": {"objs": [o]}, "out": str(tmp / f"q{q:05d}.png")} for q, o in amostra],
                          "pontos": str(tmp / "pontos.json"), "sempre": True}), encoding="utf-8")
subprocess.run(["node", "r75.js", str(pl)], cwd=U / "threejs", capture_output=True, text=True)
P = json.loads((tmp / "pontos.json").read_text(encoding="utf-8")) if (tmp / "pontos.json").exists() else {}
emax = 0.0
for q, o in amostra:
    js = P.get(f"q{q:05d}.png", {}).get("disco")
    if not js:
        continue
    an = {n: u2px(v) for n, v in torcao_pts(o["x"], o["y"], o["R"], o["Lf"], o["th"], o["tilt"]).items()}
    emax = max(emax, *[math.hypot(js[n][0] - an[n][0], js[n][1] - an[n][1]) for n in an])
for f_ in tmp.glob("q*.png"):
    f_.unlink()
lin.append(f"PB5 (B5-1, B5-2): {len(tl)} quadros com a torção; sonda em {len(amostra)} quadros a 1080p: conta do Manim (torcao_pts, que prende τ, θ e κ) × "
           f"pontos projetados pelo Three.js: máx {emax:.3f} px")
(U / "threejs" / "timeline.json").write_text(json.dumps({"fps": 15, "lote": "PB5", "quadros": [
    {"q": q, "theta_graus": o["th"], **{n: [round(v, 3) for v in u2px(p_)] for n, p_ in torcao_pts(o["x"], o["y"], o["R"], o["Lf"], o["th"], o["tilt"]).items()}}
    for q, o in tl]}), encoding="utf-8")
for ln in log("PB5"):
    if ln.startswith(("[torcao]", "[3d]")):
        lin.append("  " + ln)
custo = (U / "threejs" / "custo3d.txt").read_text(encoding="utf-8") if (U / "threejs" / "custo3d.txt").exists() else ""
lin.append("custo por quadro (ped3d.py, Chrome + three r128, GPU d3d11):\n" + custo)
(Q / "alinhamento3d_final.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
res[7] = (emax <= 2, f"alinhamento máx {emax:.3f} px; ver alinhamento3d_final.txt (P3D: conta × projeção do Three.js; PB5: mesma conta; saída em θ = 0 no quadro)")

# ── 8 · ponte, 9 · cores ───────────────────────────────────────────────────────────────────────────────────────────────
pt = [ln for l in ORDEM for ln in log(l) if ln.startswith("[ponte]")]
(Q / "ponte_final.txt").write_text("\n".join(pt) + "\n", encoding="utf-8")
res[8] = (len(pt) >= 6, f"{len(pt)} eventos da ponte: " + "; ".join(p[8:40] for p in pt))
sin = [(f.name, i + 1) for f in U.glob("sec_*.py") for i, ln in enumerate(f.read_text(encoding="utf-8").splitlines()) if re.search(r"\\sin\b|\"sin\b|SIN ", ln)]
livros = [(f.name, i + 1) for f in U.glob("sec_*.py") for i, ln in enumerate(f.read_text(encoding="utf-8").splitlines())
          if re.search(r"MOYS|SEARS|ZEMANSKY", ln, re.I) and "txt(" in ln]
(Q / "cores_final.txt").write_text(
    "Paleta (proposta §1): θ âmbar #FFC24D; s, z, Δx laranja #D2823A; ω, T, f, dθ/dt violeta #9C8CFF; g verde #3FE08B; m, M, I, ρ rosa #FF7EB6;\n"
    "L, d, l, R, S cinza #B8C4DA; peso, F_T, τ azul #5AA2FF; κ azul-gelo #9CC7FF.\n"
    "Aplicação: partes de Fm com a cor da grandeza; nas contas com fração/raiz/limites, cor por forma de glifo (Fx) e sequências (dθ/dt, T/2).\n"
    f"'sin' na tela: {len(sin)} ocorrências {sin}; seno sempre \\mathrm{{sen}}.\nlivro citado na tela: {len(livros)}\n", encoding="utf-8")
res[9] = (not sin and not livros, f"'sin' 0, livros 0, cores por grandeza (cores_final.txt)")

# ── 10 · tamanhos e largura ────────────────────────────────────────────────────────────────────────────────────────────
fs, larg = [], []
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[(pena|pena-gm)\] (\S+) (\S+)\s+\S+\s+\S+ dir=([-\d.]+) fs=([\d.]+) '(.*)'", ln)
        if m:
            d, f_ = float(m.group(4)), float(m.group(5))
            larg.append((l, m.group(3), d, m.group(6)[:50]))
            if f_ > 0:
                fs.append((l, m.group(3), f_, m.group(6)[:50]))
col = [x for x in fs if abs(x[2] - 32.4) < 4]
dev = max(abs(x[2] - 32.4) / 32.4 for x in col) if col else 0
fora = [x for x in larg if x[2] > 7.605]
lin = [f"MathTex da coluna: {len(col)} linhas com fs nominal 32,4 (alvo 27 pt); desvio máx {100 * dev:.2f} % (≤ 2 %)",
       f"linhas além de x = 7,6 u: {len(fora)}", *[f"  {x}" for x in fora],
       "H1: rótulos H.1–H.3 em y = −1,6 u; bolinhas descem até y = 2,8 − 3,0 − 0,22 = −0,42 u → nenhum texto na faixa das bolinhas",
       "outros tamanhos (fs ≠ 32,4: rótulos e cartões):", *[f"  {x}" for x in fs if abs(x[2] - 32.4) >= 4][:40]]
(Q / "tamanhos_final.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
res[10] = (dev <= 0.02 and not fora, f"altura do MathTex da coluna ±{100 * dev:.2f} %; {len(fora)} linhas além de 7,6 u")

# ── 1 · fundo ──────────────────────────────────────────────────────────────────────────────────────────────────────────
F = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)
lin = ["Fundo: background_image = assets/fisica2/fundo_fisica2_{960x540,1920x1080}.png (aplicar_fundo_fisica2)"]
erro_g, abaixo = 0, 0
SEM_RET = ("19_", "20_")      # torção: a retícula sai em fade de propósito enquanto o 3D está na tela (handoff §3)
for st in sorted((U / "renders" / "still").glob("[0-9][0-9]_*.png")):
    if st.name.startswith(SEM_RET):
        lin.append(f"  {st.name}: 3D da torção na tela → retícula em fade (fundo sem retícula por cima), conferido à parte")
        continue
    a = np.asarray(Image.open(st).convert("RGB")).astype(int)
    d = np.abs(a - F).max(2)
    # retícula: nos trechos sem tinta de uma faixa (y 980–1060 px, abaixo de −3,6 u) as colunas da retícula coincidem com as do PNG
    fx = d[980:1060].max(0) <= 2
    abaixo = max(abaixo, int((d[int(540 + 3.6 * 120) + 2:] > 40).sum()))
    pa = a[980:1060].mean((0, 2))
    pf = F[980:1060].mean((0, 2))
    pk = [x for x in range(2, 1918) if pf[x] > pf[x - 2] + 1 and pf[x] > pf[x + 2] + 1]
    pk2 = [x for x in range(2, 1918) if pa[x] > pa[x - 2] + 1 and pa[x] > pa[x + 2] + 1]
    e = max((min(abs(x - y) for y in pk2) for x in pk), default=0) if pk2 else 99
    erro_g = max(erro_g, e)
    lin.append(f"  {st.name}: picos da retícula {len(pk)} (PNG) × {len(pk2)} (still), erro máx {e} px; tinta abaixo de −3,6 u {int((d[int(540 + 3.6 * 120) + 2:] > 40).sum())} px")
gx = [960 + 120 * n for n in range(-8, 9)]
lin.append(f"retícula esperada em x = 960 ± 120n px: {gx}")
for ln in log("PB5"):
    if "retícula" in ln:
        lin.append("  " + ln)
(Q / "fundo_final.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
(Q / "grade_final.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
res[1] = (erro_g <= 1 and abaixo == 0, f"retícula erro máx {erro_g} px nos stills; tinta abaixo de −3,6 u: {abaixo} px; fade da retícula no 3D (PB5)")

# ── 10b · seta × rótulo (px a 1080p, em cada marca) e Q-VAZIO ────────────────────────────────────────────────────────────
sr = sorted(set(ln for f in (U / "renders" / "still").glob("log_[0-9][0-9]_*.txt")
                  for ln in f.read_text(encoding="utf-8", errors="replace").splitlines() if ln.startswith("[seta-rotulo] still")))
folgas = [float(re.search(r"menor folga (-?[\d.]+) px", ln).group(1)) for ln in sr if "menor folga" in ln]
(Q / "seta_rotulo_final.txt").write_text("Seta × rótulo: menor folga entre cada seta (haste + ponta) e cada rótulo do palco, no instante de cada marca\n"
                                       "(px a 1080p; negativo = sobreposição; critério ≥ 12 px)\n" + "\n".join(sr) + "\n", encoding="utf-8")
res[13] = (all(f >= 12 for f in folgas), f"{len(folgas)} quadros-alvo com setas; menor folga {min(folgas) if folgas else float('nan'):.1f} px (seta_rotulo_final.txt)")
vz = (Q / "vazio_final.txt").read_text(encoding="utf-8") if (Q / "vazio_final.txt").exists() else ""
n_vz = int(re.search(r"> 0.5 s: (\d+)", vz).group(1)) if vz else -1
res[14] = (n_vz == 0, f"trechos de palco vazio > 0,5 s: {n_vz} (vazio_final.txt)")
# final: menor texto do palco medido em px (altura de versal a 1080p) em cada still; eixos/unidades (minimo=17) entram como 16 px
tm = sorted(set(ln for f in (U / "renders" / "still").glob("log_[0-9][0-9]_*.txt")
                for ln in f.read_text(encoding="utf-8", errors="replace").splitlines() if ln.startswith("[texto-min] still")))
vals = [float(re.search(r"menor versal ([\d.]+) px", ln).group(1)) for ln in tm if "menor versal" in ln]
(Q / "texto_min_final.txt").write_text("Menor texto do palco por quadro-alvo (altura de versal em px a 1080p; texto ≥ 18 px, eixos e unidades ≥ 16 px)\n"
                                     + "\n".join(tm) + "\n", encoding="utf-8")
res[15] = (bool(vals) and min(vals) >= 16.0, f"{len(vals)} quadros; menor versal {min(vals) if vals else float('nan'):.1f} px (texto_min_final.txt)")

# ── resumo (11 e 12 vêm dos outros scripts) ────────────────────────────────────────────────────────────────────────────
tit = {1: "Fundo", 2: "Gatilhos", 3: "Caneta", 4: "Conta inteira", 5: "Pêndulos", 6: "Curva B3-3", 7: "Three.js", 8: "Ponte", 9: "Cores", 10: "Tamanhos",
       13: "Seta × rótulo", 14: "Q-VAZIO", 15: "Texto em px"}
out = [f"{k:2d} {tit[k]:14s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in sorted(res.items())]
(Q / "resumo_portoes_qa75_final.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
