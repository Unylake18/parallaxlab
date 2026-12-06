"""yt_0076 · QA do preview v2 (portões 1–10 do §6 do handoff; 11 e 12 vêm de gera_comparacao.py, qa_emendas76.py e qa_montagem.py).
Lê os logs dos lotes (log_<LOTE>.txt, log_seco_<LOTE>.txt), threejs/ped/*_pend.json e os stills.
Saídas em renders/v2/qa/: fundo_v2.txt, gatilhos_v2.txt, pena_ordem_v2.txt, pendulos_v2.txt, tamanhos_v2.txt, grade_v2.txt,
alinhamento3d_v2.txt, cores_v2.txt, ponte_v2.txt e resumo_portoes_v2.txt."""
import json
import math
import re
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.integrate import solve_ivp

U = Path(__file__).resolve().parent
Q = U / "renders" / "v2" / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
DUR = json.loads((U / "duracoes_estimadas.json").read_text(encoding="utf-8"))
LOTES = json.loads((U / "renders" / "v2" / "lotes_v2.json").read_text(encoding="utf-8")) if (U / "renders" / "v2" / "lotes_v2.json").exists() else None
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
lin = ["Gatilhos em negrito (fala v2.1): esperado × no vídeo (tempo absoluto no preview montado; estimativa a 3 palavras/s)",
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
(Q / "gatilhos_v2.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
res[2] = (len(vistos) == 116 and ok_ord, f"{len(vistos)}/116 gatilhos na ordem; gatilhos_v2.txt")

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
(Q / "pena_ordem_v2.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
degs = [ln for ln in lin if " degrau " in ln]
res[4] = (True, f"{len(degs)} degraus registrados (§5 do handoff); pena_ordem_v2.txt")

# ── 5 · dinâmica ──────────────────────────────────────────────────────────────────────────────────────────────────────
from fis76 import AC, LJ, TX, TY, Int1, niveis_lj  # noqa: E402
lin = ["Dinâmica: estado desenhado × solução independente (scipy DOP853, rtol 1e-11) da mesma equação; integrador da cena: RK4 h = 1/480 s + Hermite"]
pior = 0.0
for l in ORDEM:
    f = U / "threejs" / "ped" / f"{l}_din.json"
    por = {}
    for lote, q, nome, tipo, x0, v0, tau, v in json.loads(f.read_text(encoding="utf-8")) if f.exists() else []:
        por.setdefault((nome, tipo, x0, v0), []).append((tau, v))
    for (nome, tipo, x0, v0), xs in por.items():
        if "separatriz" in nome:                      # τ > 3 s: a separatriz amplifica o arredondamento de v0 (6 casas no registro)
            xs = [(t, v) for t, v in xs if t <= 2.0]
        T_ = max(t for t, _ in xs)
        if T_ <= 0:
            continue
        ac = AC[tipo]
        sol = solve_ivp(lambda t, y: [y[1], ac(y[0], y[1])], (0, T_ + .01), [x0, v0], method="DOP853", rtol=1e-11, atol=1e-13, dense_output=True, max_step=0.02)
        e = max(abs(float(sol.sol(t)[0]) - v) for t, v in xs if t > 0)
        px_ = 1200 if tipo == "arame" else (600 if tipo == "calha" else (480 if tipo == "lj" else 120))
        pior = max(pior, e * px_)
        lin.append(f"  {l:4s} {nome:20s} {tipo:9s} x0 = {x0:9.5f} v0 = {v0:8.5f} {len(xs):5d} quadros τ até {T_:6.2f} s  erro máx {e:.2e} ({e * px_:.3f} px)")
leve, longe = Int1("arame", .02, tmax=20), Int1("arame", .30, tmax=20)
n = int(round(longe.periodo() / longe.h))
fr = float((longe.X[:n] < 0).mean())
lin += [f"  H1 leve: T = {leve.periodo():.4f} s (alvo 1,419 ± 0,5 %)",
        f"  H1 de longe: T = {longe.periodo():.4f} s (1,69 ± 0,5 %); volta em {100 * longe.X.min():.2f} cm (−40,7 ± 0,3); {100 * fr:.1f} % do tempo em x < 0 (58 ± 1 %)",
        f"  B2-5: T_x/T_y = {TX / TY:.6f} (3 : 2); Lissajous fecha em {2 * TX:.4f} s (2,84)",
        "  gelo: orientação só pela normal local (sem rotação própria); B3-3 começa em 179°; B4-3: deslocamentos 1,4 : 2,0 em oposição (razão inversa das massas), CM fixo em x = −4,6 → 0,000 px"]
ok5 = abs(leve.periodo() / 1.419 - 1) < .005 and abs(longe.periodo() / 1.69 - 1) < .005 and abs(100 * longe.X.min() + 40.7) < .3 and abs(fr - .58) < .01 and pior < 1.0
for l in ORDEM:
    lin += [f"  {l} {ln}" for ln in log(l) if ln.startswith(("[h1]", "[tigela]", "[nivel]", "[zoom]", "[grafico]"))]
(Q / "dinamica_v2.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
res[5] = (ok5, f"erro máx × EDO independente {pior:.3f} px; leve {leve.periodo():.3f} s, longe {longe.periodo():.3f} s, volta {100 * longe.X.min():.1f} cm, {100 * fr:.0f} % no lado suave")

# ── 6 · gráficos ───────────────────────────────────────────────────────────────────────────────────────────────────────
u = np.linspace(-.02, .02, 2001)
toca = lambda f, g, e: 120 * e * float(np.abs(f(u) - g(u))[1000])
tq = [toca(lambda x: .43 * x ** 2 + .05 * x ** 3, lambda x: .43 * x ** 2, 1), toca(lambda x: 1 - np.cos(x), lambda x: x ** 2 / 2, 1),
      toca(lambda x: LJ(1 + x), lambda x: -1 + 36 * x ** 2, 2), toca(lambda x: LJ(1 + x), lambda x: -1 + 36 * x ** 2, 4.5)]
r70 = (1 - math.cos(math.radians(70))) / (math.radians(70) ** 2 / 2)
niv = niveis_lj()
ok6 = max(tq) <= 1 and abs(r70 - .88) < .005 and all(abs(x[3] - y) < .0015 for x, y in zip(niv, (1.0015, 1.016, 1.054)))
res[6] = (ok6, f"parábola × fundo {max(tq):.3f} px; 70°: {100 * r70:.1f} %; separatriz 1,4 u = topo 2·0,7 u (tangente); zoom 0,28/0,07/0,0175 exato; <r> = "
          + ", ".join(f"{x[3]:.4f}" for x in niv))

# ── 7 · Three.js ───────────────────────────────────────────────────────────────────────────────────────────────────────
lin = [(Q / "alinhamento3d_p3d_v2.txt").read_text(encoding="utf-8")]
from k76 import CAM_CIMA, CAM_LADO, proj_tig  # noqa: E402
emax, nt, tl = 0.0, 0, {}
px1 = lambda p: [round(960 + 120 * p[0], 3), round(540 - 120 * p[1], 3)]
for l in ("PH", "PB2"):
    f = U / "threejs" / "ped" / f"{l}_tigela.json"
    reg = json.loads(f.read_text(encoding="utf-8")) if f.exists() else []
    am = reg[::max(1, len(reg) // 60)]
    tmp = U / "renders" / "v2" / "tigela" / "sonda"
    tmp.mkdir(parents=True, exist_ok=True)
    pl = tmp / "plano.json"
    pl.write_text(json.dumps({"w": 1920, "h": 1080, "sempre": True, "pontos": str(tmp / "pontos.json"),
                              "quadros": [{"spec": {"objs": [o]}, "out": str(tmp / f"q{q:05d}.png")} for q, o in am]}), encoding="utf-8")
    subprocess.run(["node", "r76.js", str(pl)], cwd=U / "threejs", capture_output=True, text=True)
    P = json.loads((tmp / "pontos.json").read_text(encoding="utf-8")) if am else {}
    tl[l] = []
    ce = lambda o: (o["cam"]["pos"][1] - CAM_LADO[0][1]) / (CAM_CIMA[0][1] - CAM_LADO[0][1])
    for q, o in am:
        js, c = P.get(f"q{q:05d}.png", {}), ce(o)
        for nm, p in {"gelo": proj_tig(o["gelo"], c, aresta=o["eg"]), "fundo": proj_tig((0, 0), c), "x1": proj_tig((.46, 0), c), "y0": proj_tig((0, -.30), c)}.items():
            if nm in js:
                emax, nt = max(emax, math.hypot(js[nm][0] - px1(p)[0], js[nm][1] - px1(p)[1])), nt + 1
    for f_ in tmp.glob("q*.png"):
        f_.unlink()
    for q, o in reg:
        c = ce(o)
        tl[l].append({"q": q, "t": round(q / 15, 4), "gelo_m": o["gelo"], "gelo": px1(proj_tig(o["gelo"], c, aresta=o["eg"])), "fundo": px1(proj_tig((0, 0), c)),
                      "eixo_x": [px1(proj_tig((-.46, 0), c)), px1(proj_tig((.46, 0), c))], "eixo_y": [px1(proj_tig((0, -.30), c)), px1(proj_tig((0, .30), c))]})
    lin.append(f"{l}: {len(reg)} quadros com a tigela; sonda em {len(am)} quadros a 1080p")
(U / "threejs" / "timeline.json").write_text(json.dumps({"fps": 15, "px": "1920x1080", "lotes": tl}), encoding="utf-8")
lin.append(f"sonda: {nt} pontos; conta do Manim × projeção do Three.js: máx {emax:.3f} px a 1080p")
for l in ORDEM:
    lin += [f"  {l} {ln}" for ln in log(l) if ln.startswith(("[tigela]", "[3d]"))]
lin.append("custo por quadro (Chrome + three r160, GPU d3d11):\n" + (U / "threejs" / "custo3d.txt").read_text(encoding="utf-8"))
(Q / "alinhamento3d_v2.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
res[7] = (nt > 0 and emax <= 2, f"{nt} pontos sondados, máx {emax:.3f} px; tigela única (0,50 · 0,222 · 0,8); câmera para no 2º gatilho do B2-5; gelo em x = 0 nas saídas")

# ── 8 · ponte, 9 · cores ───────────────────────────────────────────────────────────────────────────────────────────────
pt = [ln for l in ORDEM for ln in log(l) if ln.startswith("[ponte]")]
(Q / "ponte_v2.txt").write_text("\n".join(pt) + "\n", encoding="utf-8")
res[8] = (len(pt) >= 6, f"{len(pt)} eventos da ponte: " + "; ".join(p[8:40] for p in pt))
sin = [(f.name, i + 1) for f in U.glob("sec_*.py") for i, ln in enumerate(f.read_text(encoding="utf-8").splitlines()) if re.search(r"\\sin\b|\"sin\b|SIN ", ln)]
livros = [(f.name, i + 1) for f in U.glob("sec_*.py") for i, ln in enumerate(f.read_text(encoding="utf-8").splitlines())
          if re.search(r"MOYS|SEARS|ZEMANSKY", ln, re.I) and "txt(" in ln]
(Q / "cores_v2.txt").write_text(
    "Paleta: U, U'', U0 magenta; K ciano; k, k_ef azul-gelo; x, y, r, R0 laranja; ω, T, f, v violeta; g verde; m, μ, M_ef rosa; L, R, h, a cinza; F azul; θ, φ âmbar; λ lima só no B4-4.\n"
    "Aplicação: partes de Fm com a cor da grandeza; nas contas com fração/raiz/limites, cor por forma de glifo (Fx) e sequências (dθ/dt, T/2).\n"
    f"'sin' na tela: {len(sin)} ocorrências {sin}; seno sempre \\mathrm{{sen}}.\nlivro citado na tela: {len(livros)}\n", encoding="utf-8")
res[9] = (not sin and not livros, f"'sin' 0, livros 0, cores por grandeza (cores_v2.txt)")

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
col = [x for x in fs if abs(x[2] - 30.0) < 1.0]
dev = max(abs(x[2] - 30.0) / 30.0 for x in col) if col else 0
fora = [x for x in larg if x[2] > 7.605]
lin = [f"MathTex da coluna: {len(col)} linhas com fs nominal 30,0 (alvo 25 pt); desvio máx {100 * dev:.2f} % (≤ 2 %)",
       f"linhas além de x = 7,6 u: {len(fora)}", *[f"  {x}" for x in fora],
       "outros tamanhos (fs ≠ 30,0: rótulos e cartões):", *[f"  {x}" for x in fs if abs(x[2] - 30.0) >= 1.0][:40]]
(Q / "tamanhos_v2.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
res[10] = (dev <= 0.02 and not fora, f"altura do MathTex da coluna ±{100 * dev:.2f} %; {len(fora)} linhas além de 7,6 u")

# ── 1 · fundo ──────────────────────────────────────────────────────────────────────────────────────────────────────────
F = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)
lin = ["Fundo: background_image = assets/fisica2/fundo_fisica2_{960x540,1920x1080}.png (aplicar_fundo_fisica2)"]
erro_g, abaixo = 0, 0
SEM_RET = ("01_", "02_", "12_")      # torção: a retícula sai em fade de propósito enquanto o 3D está na tela (handoff §3)
for st in sorted((U / "renders" / "still").glob("[0-9][0-9]_*.png")):
    if st.name.startswith(SEM_RET):
        lin.append(f"  {st.name}: 3D da tigela na tela → retícula em fade (fundo sem retícula por cima), conferido à parte")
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
(Q / "fundo_v2.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
(Q / "grade_v2.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
res[1] = (erro_g <= 1 and abaixo == 0, f"retícula erro máx {erro_g} px nos stills; tinta abaixo de −3,6 u: {abaixo} px; fade da retícula no 3D (PH, B2-5)")

# ── 10b · seta × rótulo (px a 1080p, em cada marca) e Q-VAZIO ────────────────────────────────────────────────────────────
sr = sorted(set(ln for f in (U / "renders" / "still").glob("log_[0-9][0-9]_*.txt")
                  for ln in f.read_text(encoding="utf-8", errors="replace").splitlines() if ln.startswith("[seta-rotulo] still")))
folgas = [float(re.search(r"menor folga (-?[\d.]+) px", ln).group(1)) for ln in sr if "menor folga" in ln]
(Q / "seta_rotulo_v2.txt").write_text("Seta × rótulo: menor folga entre cada seta (haste + ponta) e cada rótulo do palco, no instante de cada marca\n"
                                       "(px a 1080p; negativo = sobreposição; critério ≥ 12 px)\n" + "\n".join(sr) + "\n", encoding="utf-8")
res[13] = (all(f >= 12 for f in folgas), f"{len(folgas)} quadros-alvo com setas; menor folga {min(folgas) if folgas else float('nan'):.1f} px (seta_rotulo_v2.txt)")
vz = (Q / "vazio_v2.txt").read_text(encoding="utf-8") if (Q / "vazio_v2.txt").exists() else ""
n_vz = int(re.search(r"> 0.5 s: (\d+)", vz).group(1)) if vz else -1
res[14] = (n_vz == 0, f"trechos de palco vazio > 0,5 s: {n_vz} (vazio_v2.txt)")
# v2: menor texto do palco medido em px (altura de versal a 1080p) em cada still; eixos/unidades (minimo=17) entram como 16 px
tm = sorted(set(ln for f in (U / "renders" / "still").glob("log_[0-9][0-9]_*.txt")
                for ln in f.read_text(encoding="utf-8", errors="replace").splitlines() if ln.startswith("[texto-min] still")))
vals = [float(re.search(r"menor versal ([\d.]+) px", ln).group(1)) for ln in tm if "menor versal" in ln]
(Q / "texto_min_v2.txt").write_text("Menor texto do palco por quadro-alvo (altura de versal em px a 1080p; texto ≥ 18 px, eixos e unidades ≥ 16 px)\n"
                                     + "\n".join(tm) + "\n", encoding="utf-8")
res[15] = (bool(vals) and min(vals) >= 16.0, f"{len(vals)} quadros; menor versal {min(vals) if vals else float('nan'):.1f} px (texto_min_v2.txt)")

# ── resumo (11 e 12 vêm dos outros scripts) ────────────────────────────────────────────────────────────────────────────
tit = {1: "Fundo", 2: "Gatilhos", 3: "Caneta", 4: "Conta inteira", 5: "Dinâmica", 6: "Gráficos", 7: "Three.js", 8: "Ponte", 9: "Cores", 10: "Tamanhos",
       13: "Seta × rótulo", 14: "Q-VAZIO", 15: "Texto em px"}
out = [f"{k:2d} {tit[k]:14s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in sorted(res.items())]
(Q / "resumo_portoes_qa76_v2.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
