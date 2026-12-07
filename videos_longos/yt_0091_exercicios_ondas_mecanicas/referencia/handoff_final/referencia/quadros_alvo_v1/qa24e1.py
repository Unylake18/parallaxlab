"""Quadros-alvo v1 do yt_0091 · FÍSICA II · EP. 19 · Exercícios do módulo: ondas mecânicas (33 âncoras).
Amostra em matplotlib (posição, tamanho, cor) em unidades do Manim (1 u = 120 px, origem no centro).
A coluna (x = +0,6 u) e o cartão DADOS saem da proposta v1.1 (texto simples aqui; no vídeo é MathTex colorido).
Os palcos são esquemas: vale a posição, a escala e a cor, não o traço. Uso: python3 qa24e1.py <pasta_saida> [prefixo ...]"""
import re
from pathlib import Path
exec(open(Path(__file__).resolve().parent / "base24e1.py").read())
PROP = Path(__file__).resolve().parent.parent / "fisica2_24e1_integrador_proposta_v1_2.md"
LIMA = "#B4F05A"; AMB = "#FFC24D"; CIAN = "#4FD8FF"; ROSA = "#FFB3D1"
SEC = PROP.read_text().split("## (b)")[1].split("## (c)")[0]
ANC = {}
for blk in re.split(r"\n### ", SEC)[1:]:
    h = blk.split("\n")[0]; k = h.split(" · ")[0].strip()
    if k == "Convenções": continue
    dados_m = re.search(r"Cartão DADOS[^`]*`([^`]+)`", blk) or re.search(r"painel DADOS: `([^`]+)`", blk)
    col = [(a, (m or "") + t, c, d) for a, m, t, c, d in re.findall(r"^- (\S+) (✓ |⚠ )?`([^`]+)`( \(moldura\))?(?: \[(\w+)\])?", blk, re.M)]
    ANC[k] = dict(titulo=re.sub(r" \((?:Sears|Moysés)[^)]*\)", "", h.split(" · ", 1)[1] if " · " in h else h), dados=dados_m.group(1) if dados_m else None, col=col)


def fit(ax, x, y, s, size, wmax, cor=WH, bold=True):
    while True:
        t = ax.text(x, y, s, color=cor, fontsize=size, va="center", weight="bold" if bold else "normal", zorder=6)
        r = ax.figure.canvas.get_renderer(); bb = t.get_window_extent(r); (a0, _), (a1, _) = ax.transData.inverted().transform([[bb.x0, 0], [bb.x1, 0]])
        if a1 - a0 <= wmax or size <= 9: return t
        t.remove(); size -= 1


def coluna(ax, k):
    L = ANC[k]["col"]; n = len(L)
    if not n: return
    step = min(.75, 5.6 / n); y = 2.6
    for i, (idl, tx, mold, tag) in enumerate(L):
        ok = tx.startswith("✓"); wn = tx.startswith("⚠"); tx2 = tx[1:].strip() if (ok or wn) else tx; x = .6
        if ok: T(ax, x, y, "✓", TURQ, size=22); x += .5
        if wn: T(ax, x, y, "⚠", AMB, size=22); x += .5
        cor = {"ensina": LIMA, "mecânica": WH}.get(tag, WH)
        t = fit(ax, x, y, tx2, 19, 7.0 - (x - .6), cor=cor)
        if mold:
            r = ax.figure.canvas.get_renderer(); bb = t.get_window_extent(r); (a0, b0), (a1, b1) = ax.transData.inverted().transform([[bb.x0, bb.y0], [bb.x1, bb.y1]])
            moldura(ax, a0 - .1, y - .3, a1 + .1, y + .3)
        y -= step


def dados(ax, k, y1=-2.55, x0=-7.4, x1=-.5):
    d = ANC[k]["dados"]
    if not d: return
    words = d.split(" · "); lines = []; cur = ""
    for w in words:
        if len(cur) + len(w) > 52 and cur: lines.append(cur); cur = w
        else: cur = (cur + " · " + w) if cur else w
    lines.append(cur); h = .45 + .36 * len(lines); y0 = y1 - h
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, h, boxstyle="round,pad=0,rounding_size=.08", fc=PANEL, ec=GEO, lw=1.0, alpha=.9, zorder=6))
    T(ax, x0 + .15, y1 - .17, "DADOS", GEO, size=10, z=7)
    for i, l in enumerate(lines): fit(ax, x0 + .2, y1 - .5 - .36 * i, l, 15, x1 - x0 - .4)


def mg(ax, ox, oy, L, h, f=None, cor=X, lbl=("t", "y"), cor_eixo=DIM, t0=0):
    eixos(ax, ox, oy, L, h=h, rot=lbl[0], roty=((lbl[1], X),))
    if f is not None: curva(ax, ox, oy, L, f, cor, t0=t0)


def ondaH(ax, x0, x1, y, A=.3, n=2.0, cor=X, lw=3.0, ph=0):
    xs = np.linspace(x0, x1, 500); ax.plot(xs, y + A * np.sin(2 * np.pi * n * (xs - x0) / (x1 - x0) + ph), color=cor, lw=lw, zorder=4)


def fioh(ax, x0, x1, y, cor=ROSA, lw=3.0, pts=0):
    ax.plot([x0, x1], [y, y], color=cor, lw=lw, zorder=3)


def mao(ax, x, y):
    ax.add_patch(Circle((x, y), .16, fc=GEO, ec=WH, lw=1.2, zorder=6)); seta(ax, x, y + .3, 0, .5, VEL, lw=2.4, hw=.2, hl=.35)


def poste(ax, x, y):
    ax.add_patch(Rectangle((x, y - .6), .16, 1.2, color=STEEL, zorder=3))


def suporte(ax, x, y, lado=1):
    ax.add_patch(Rectangle((x if lado > 0 else x - .16, y - .6), .16, 1.2, color=STEEL, zorder=3))
    for yy in np.arange(y - .6, y + .6, .2): ax.plot([x, x - lado * .18], [yy, yy + .12], color=STEEL, lw=1.1, zorder=3)


def teto(ax, x, y, w=1.6):
    ax.plot([x - w / 2, x + w / 2], [y, y], color=STEEL, lw=2.6, zorder=3)
    for xx in np.arange(x - w / 2, x + w / 2, .2): ax.plot([xx, xx + .12], [y, y + .14], color=STEEL, lw=1.1, zorder=3)


def pend_corda(ax, x, ytop, ybot, bloco=None, cor=ROSA, n=0):
    teto(ax, x, ytop); ax.plot([x, x], [ytop, ybot], color=cor, lw=3.2, zorder=3)
    if n:
        for yy in np.linspace(ytop, ybot, n): ax.add_patch(Circle((x, yy), .05, fc=MAS, ec="none", zorder=4))
    if bloco:
        ax.add_patch(FancyBboxPatch((x - .3, ybot - .5), .6, .5, boxstyle="round,pad=0,rounding_size=.05", fc=BLOCO, ec=MAS, lw=2.0, zorder=5))
        T(ax, x, ybot - .25, bloco, MAS, size=14, ha="center", z=7)


def modo(ax, x0, x1, y, n, A=.4, fixo_esq=True, fixo_dir=True, cor=X, impar=False):
    xs = np.linspace(x0, x1, 400); L = x1 - x0
    kk = (n + .5) * np.pi / L if impar else n * np.pi / L
    ax.plot(xs, y + A * np.sin(kk * (xs - x0)), color=cor, lw=3, zorder=4); ax.plot(xs, y - A * np.sin(kk * (xs - x0)), color=cor, lw=1.2, alpha=.4, zorder=3)
    for i in range(0, n + 1):
        xn = x0 + i * L / n if not impar else x0 + (i * 2) * L / (2 * n + 1)
        if xn <= x1 + 1e-6: ax.add_patch(Circle((xn, y), .06, fc=GEO, ec="none", zorder=5))


def cuba(ax, x0, x1, y0, y1, fronteira):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc="#0E3A4A", ec=GEO, lw=1.6, alpha=.75, zorder=2))
    ax.add_patch(Rectangle((fronteira, y0), x1 - fronteira, y1 - y0, fc="#1B6A7C", ec="none", alpha=.5, zorder=2))
    ax.plot([fronteira] * 2, [y0, y1], color=GEO, lw=1.6, zorder=3)


def titulo_frame(k):
    return ANC[k]["titulo"].upper() if len(ANC[k]["titulo"]) < 46 else ANC[k]["titulo"].upper()[:46]


# ── palcos por âncora ──────────────────────────────────────────
def H1(ax):
    pend_corda(ax, -4.5, 3.2, -3.2, n=7)
    for i, t in enumerate(["0,64 s", "0,90 s", "1,11 s", "1,28 s", "1,43 s", "1,56 s"]):
        yy = -3.2 + (i + 1) * 6.0 / 7 * .98
        ax.plot([-4.62, -4.38], [yy, yy], color=GEO, lw=1.6, zorder=4); T(ax, -4.2, yy, t, GEO, size=12)
    ax.add_patch(Circle((-4.5, -2.2), .12, fc=X, ec=WH, lw=1, zorder=6)); seta(ax, -4.5, -2.0, 0, .6, X, lw=2.4, hw=.2, hl=.35)
    ox, oy = 1.0, -3.0; eixos(ax, ox, oy, 5.6, h=0, rot="t (s)", roty=(("s (m)", X),), baixo=False)
    ax.plot([ox, ox], [oy, oy + 5.9], color=DIM, lw=1.6, zorder=3)
    tt = np.linspace(0, 1.56, 80); ax.plot(ox + 3.5 * tt, oy + 6.0 * (tt / 1.56) ** 2 * .97, color=X, lw=3.2, zorder=4)
    T(ax, 1.0, 3.55, "A ONDA ACELERA SOZINHA NUMA CORDA PENDURADA?", WH, size=22)
    T(ax, 1.15, -2.55, "0", DIM, size=12)


def A1(ax):
    T(ax, 0, 2.35, "FÍSICA II · EP. 19", TURQ, size=16, ha="center"); T(ax, 0, 1.75, "EXERCÍCIOS DO MÓDULO: ONDAS MECÂNICAS", WH, size=33, ha="center")
    T(ax, 0, 1.0, "NESTE VÍDEO:", GEO, size=14, ha="center")
    r1 = ["LER A ONDA", "O TSUNAMI", "A CORDA DE 20 m", "O FIO DE AÇO", "A CORDA PENDURADA", "TRÊS FIOS EM SÉRIE", "AS PAREDES"]
    r2 = ["A POTÊNCIA", "A FORMIGA", "A CUBA", "OS MODOS", "O PIANO", "A DISPERSÃO"]
    for r, ys in ((r1, .35), (r2, -.45)):
        w = [len(s) * .105 + .45 for s in r]; xs = -sum(w) / 2 - .06 * (len(r) - 1) / 2; x = xs
        for s, ww in zip(r, w):
            ax.add_patch(FancyBboxPatch((x, ys - .22), ww, .44, boxstyle="round,pad=0,rounding_size=.08", fc="#081A22", ec=GEO, lw=1.2, zorder=5)); T(ax, x + ww / 2, ys, s, WH, size=12, ha="center"); x += ww + .06
    mods = ["MHS", "AMORTECIDAS E FORÇADAS", "ACOPLADAS", "ONDAS MECÂNICAS"]
    x = -6.4
    for i, s in enumerate(mods):
        w = len(s) * .1 + .6; ax.add_patch(FancyBboxPatch((x, -2.15), w, .5, boxstyle="round,pad=0,rounding_size=.08", fc="#081A22", ec=TURQ if i < 3 else AMB, lw=1.6, zorder=5))
        T(ax, x + w / 2, -1.9, s + (" ✓" if i < 3 else ""), TURQ if i < 3 else AMB, size=12, ha="center"); x += w + .2
    T(ax, 4.2, -1.9, "→ SUPERPOSIÇÃO", GEO, size=12); T(ax, 4.2, -2.4, "E ONDAS ESTACIONÁRIAS", GEO, size=12)
    ax.add_patch(Rectangle((-8, -4.5), 16, .0, fc="none"))


def H2(ax):
    ax.add_patch(FancyBboxPatch((-6.6, -2.8), 13.2, 5.4, boxstyle="round,pad=0,rounding_size=.12", fc=PANEL, ec=GEO, lw=1.4, zorder=4))
    T(ax, -3.9, 2.2, "O MEIO MANDA NA VELOCIDADE", VEL, size=17, ha="center"); T(ax, 3.9, 2.2, "A FONTE MANDA NA FREQUÊNCIA", "#CBBFFF", size=17, ha="center")
    ondaH(ax, -1.0, 1.0, 2.2, A=.18, n=1.5, cor=ROSA, lw=2.5); mao(ax, -1.1, 2.2)
    ps = [("① LEIA: QUEM É O MEIO, QUEM É A FONTE", ""), ("② ESCOLHA A FERRAMENTA", "v = √(F_T/μ) · v = λf · y = A cos(kx − ωt + φ) · ∂²y/∂t² = v²∂²y/∂x² · P̄ = ½μvω²A²"),
          ("③ FAÇA A CONTA INTEIRA", ""), ("④ CONFERE: UNIDADE, CASO-LIMITE, kA ≪ 1", "")]
    for i, (a, b) in enumerate(ps):
        yy = 1.2 - i * .85; ax.add_patch(Circle((-6.0, yy), .22, fc="none", ec=TURQ, lw=1.6, zorder=5)); T(ax, -6.0, yy, str(i + 1), TURQ, size=14, ha="center")
        T(ax, -5.55, yy, a[2:], WH, size=19)
        if b: fit(ax, -5.55, yy - .42, b, 15, 11.8, cor=AMB)


def E1_1(ax):
    mg(ax, -6.8, 1.6, 4.0, 1.0, lambda t: .8 * np.cos(2 * np.pi * t / 2.0), lbl=("x", "y")); chave_h(ax, -6.8, -4.8, 2.9, LIMA, [("\\lambda", LIMA)])
    T(ax, -6.5, 3.2, "y(x) em t = 0", GEO, size=13)
    mg(ax, -6.8, -.4, 4.0, 1.0, lambda t: .8 * np.cos(2 * np.pi * t / 2.0), lbl=("t", "y")); chave_h(ax, -6.8, -4.8, .65, VEL, [("T", VEL)])
    T(ax, -6.5, .95, "y(t) em x = 0", GEO, size=13)


def E1_2(ax):
    mg(ax, -6.8, 1.0, 5.5, 1.3, lambda t: .9 * np.cos(2 * np.pi * t / 3.0), lbl=("x", "y"))
    x0 = -6.8 + 1.0; yv = 1.0 + .9 * np.cos(2 * np.pi * 1.0 / 3.0); sl = -.9 * 2 * np.pi / 3 * np.sin(2 * np.pi * 1.0 / 3.0)
    ax.plot([x0 - .9, x0 + .9], [yv - sl * .9, yv + sl * .9], color=WH, lw=2.0, zorder=5); T(ax, x0 + 1.0, yv + .5, "∂y/∂x", WH, size=15)
    T(ax, -6.8, -1.2, "curvatura ∂²y/∂x²", X, size=15)


def E2_1(ax):
    ox = -7.0; xs = np.linspace(ox, -.8, 500); ax.plot(xs, 1.8 + .6 * np.cos(2 * np.pi * (xs - ox) / 6.2), color=FC, lw=3.4, zorder=4)
    chave_h(ax, ox, -.8, 2.9, LIMA, [("\\lambda", LIMA), ("=800\\,\\mathrm{km}", WH)])
    ax.add_patch(Ellipse((-4.0, -.2), .8, .3, fc=BLOCO, ec=MAS, lw=2, zorder=5)); T(ax, -4.0, -.7, "BOIA (ESCALA EXAGERADA)", GEO, size=12, ha="center")
    ax.plot([-4.0, -4.0], [-.5, .9], color=DIM, lw=1.2, ls=(0, (3, 3)), zorder=2)


def E2_2(ax):
    E2_1(ax); seta(ax, -4.0, -.2, 0, .8, VEL, lw=2.6); T(ax, -3.7, .35, "v_y,máx", VEL, size=14)
    mg(ax, -2.4, -1.2, 1.9, .9, lambda t: .7 * -np.sin(2 * np.pi * t / 1.9), lbl=("x", "∂y/∂x"))


def corda_mesa(ax, x0, x1, y, A=.35, n=2.2, ph=0, mao_=True, poste_=True, cor=ROSA):
    fioh(ax, x0, x1, y, cor=GEO, lw=1.2)
    ondaH(ax, x0, x1 - .2, y, A=A, n=n, ph=ph, cor=cor, lw=3.2)
    if mao_: mao(ax, x0 - .1, y)
    if poste_: poste(ax, x1, y)


def E3_1(ax):
    corda_mesa(ax, -7.0, -.6, 1.4); T(ax, -7.0, 2.6, "1 u = 3 m (20 m = 6,6 u)", GEO, size=12)
    chave_h(ax, -7.0, -2.6, 2.0, LIMA, [("\\lambda=2{,}0\\,\\mathrm{m}", LIMA)])


def E3_2(ax):
    corda_mesa(ax, -7.0, -.6, 2.2, A=.28); mg(ax, -6.4, -.5, 3.6, 1.1, lambda t: .8 * np.cos(2 * np.pi * t / 2.4 + 1.047), lbl=("t", "y"))
    ax.add_patch(Circle((-6.4, -.5 + .8 * np.cos(1.047)), .07, fc=WH, ec="none", zorder=6)); T(ax, -6.2, .2, "(0 ; 1,5 cm)", WH, size=13)


def E4_1(ax):
    pend_corda(ax, -5.0, 3.2, -1.0, bloco="54,0 kg", cor=STEEL); T(ax, -4.6, .9, "L = 3,80 m", GEO, size=14)
    ax.add_patch(Circle((-5.0, -.7), .1, fc=X, ec=WH, lw=1, zorder=6)); seta(ax, -5.0, -.5, 0, .5, X, lw=2.2, hw=.18, hl=.32)
    ax.add_patch(FancyBboxPatch((-3.6, 1.0), 1.7, .6, boxstyle="round,pad=0,rounding_size=.08", fc="#081A22", ec=TURQ, lw=1.6, zorder=5)); T(ax, -2.75, 1.3, "0,0492 s", TURQ, size=17, ha="center")


def E4_2(ax):
    E4_1(ax); xs = [(-2.0, "ΔM = ±0,3 kg (0,5 %)", FC), (-.2, "", 0)]
    ax.plot([-3.2, -.6], [-.4, -.4], color=GEO, lw=2.0, zorder=4)
    for xx in (-3.2, -.6): ax.plot([xx, xx], [-.55, -.25], color=GEO, lw=2.0, zorder=4)
    T(ax, -1.9, -.75, "régua de incerteza", GEO, size=13, ha="center")


def E5_1(ax):
    pend_corda(ax, -5.2, 3.2, -1.6, bloco="0,500 kg", cor=ROSA, n=8)
    ax.plot([-6.0, -6.0], [-1.6, 3.2], color=DIM, lw=1.2); T(ax, -6.3, 3.0, "s", X, size=15, ha="center")
    for s, F, lab in ((0, 4.9, "4,9 N"), (3.0, 19.6, "19,6 N"), (6.0, 34.3, "34,3 N")):
        yy = -2.0 + s * .9 * (5.4 / 5.4) if s < 6 else 3.4
        yy = -1.6 + s / 6 * 4.8; seta(ax, -5.2, yy, 0, .1 * F * .5, FC, lw=2.6, hw=.2, hl=.4); T(ax, -4.7, yy + .25, lab, FC, size=13)
    T(ax, -6.3, -1.6, "0", DIM, size=11)


def E5_2(ax):
    E5_1(ax); ox, oy = -3.7, -1.6; ax.plot([ox, ox + 2.9], [oy, oy], color=DIM, lw=1.6); ax.plot([ox, ox], [oy, oy + 4.8], color=DIM, lw=1.6)
    T(ax, ox + 3.0, oy - .3, "t (s)", WH, size=14); T(ax, ox - .1, oy + 5.0, "s (m)", X, size=14)
    tt = np.linspace(0, 1.56, 80); ax.plot(ox + 1.75 * tt, oy + 4.8 * (tt / 1.56) ** 2 * .97, color=X, lw=3.2, zorder=4)
    pend_corda(ax, -.8, 1.4, -.2, cor=ROSA); T(ax, -.8, 1.7, "s₀ = 0", GEO, size=11, ha="center")


def tres_fios(ax, y=1.6, pulso=False):
    xs = [-7.0, -4.8, -2.6, -.4]; lw = [2.0, 5.0, 1.2]
    for i in range(3):
        ax.plot(xs[i:i + 2], [y, y], color=ROSA, lw=lw[i], zorder=3, solid_capstyle="butt")
        T(ax, (xs[i] + xs[i + 1]) / 2, y + .5, ["μ₁", "4μ₁", "μ₁/4"][i], MAS, size=17, ha="center")
    for xx in xs[1:3]: ax.add_patch(Circle((xx, y), .09, fc=GEO, ec="none", zorder=6))
    for xx, nm in zip(xs, ["", "emenda 1", "emenda 2", ""]):
        if nm: T(ax, xx, y - .5, nm, GEO, size=11, ha="center")


def E6_1(ax):
    tres_fios(ax)
    for i, (a, b) in enumerate(((-7.0, -4.8), (-4.8, -2.6), (-2.6, -.4))): chave_h(ax, a + .05, b - .05, 2.55, GEO, [("L", GEO)], size=16)
    T(ax, -7.0, -.2, "v₁          v₂ = v₁/2          v₃ = 2v₁", VEL, size=16)


def E6_2(ax):
    tres_fios(ax, y=1.6)
    ondaH(ax, -7.0, -6.0, 1.6, A=.28, n=1, cor=X); ax.plot([-4.8, -4.8], [1.6, 1.6], color=GEO)
    for xx, h, c, lab in ((-5.6, .6, X, "ρ"), (-3.8, .35, X, "τ"), (-3.4, .5, X, "ρ'"), (-1.5, .5, X, "τ'")):
        T(ax, xx, 2.2 + (.1 if lab in ("ρ", "ρ'") else 0), lab, AMB, size=17, ha="center")
    T(ax, -7.0, .3, "ρ₁₂ = −1/3 · τ₁₂ = 2/3 · ρ₂₃ = 3/5 · τ₂₃ = 8/5", GEO, size=14)


def E7_1(ax):
    corda_mesa(ax, -7.2, -.4, 1.6, A=.0); poste(ax, -.4, 1.6)
    xs = np.linspace(-6.2, -3.2, 100); ax.plot(xs, 1.6 + np.interp(xs, [-6.2, -5.7, -3.2], [0, .32, 0]), color=X, lw=3, zorder=4)
    T(ax, -7.2, 2.7, "1 u = 3 m", GEO, size=12)
    mg(ax, -6.6, -1.0, 2.6, .8, lambda t: np.interp(t, [0, .5, 1.5, 2.6], [0, .45, 0, 0]), lbl=("t", "y_mão"))
    mg(ax, -2.9, -1.0, 2.4, .8, lambda t: np.interp(t, [0, .8, 1.6, 2.4], [0, .5, -.3, 0]), lbl=("x", "y"))


def E7_2(ax):
    suporte(ax, -7.0, 1.6, lado=-1); T(ax, -7.0, 2.4, "FIXA", GEO, size=12, ha="center")
    ax.plot([-.9, -.9], [1.0, 2.2], color=STEEL, lw=3, zorder=3); ax.add_patch(Circle((-.9, 1.6), .1, fc=GEO, ec="none", zorder=5)); T(ax, -.9, 2.5, "LIVRE", GEO, size=12, ha="center")
    fioh(ax, -7.0, -.9, 1.6, cor=GEO, lw=1.2); xs = np.linspace(-5.2, -3.4, 100); ax.plot(xs, 1.6 + np.interp(xs, [-5.2, -4.3, -3.4], [0, .5, 0]), color=X, lw=3, zorder=4)
    ox = -6.8; ax.plot([ox, ox + 6.0], [-.2, -.2], color=DIM, lw=1.6)
    for i, lab in enumerate(["0", "2l/v", "4l/v"]):
        xx = ox + i * 2.8 + .1; ax.plot([xx, xx], [-.3, -.1], color=DIM, lw=1.6); T(ax, xx, -.55, lab, WH, size=14, ha="center")
        xs = np.linspace(xx - .9, xx + .9, 80); sg = [1, -1, 1][i]; ax.plot(xs, .5 + np.interp(xs, [xx - .9, xx, xx + .9], [0, sg * .4, 0]) , color=X, lw=2.4, zorder=4)


def E8_1(ax):
    ondaH(ax, -7.0, -4.0, 2.0, A=.14, n=7, cor=ROSA, lw=2.4); T(ax, -5.5, 2.55, "L = 0,800 m", GEO, size=13, ha="center")
    mg(ax, -6.8, -.6, 5.0, 1.0, lambda t: .9 * np.sin(2 * np.pi * t / 1.6) ** 2, cor=X, lbl=("t", "P"))
    ax.plot([-6.8, -1.8], [-.6 + .45] * 2, color=AMB, lw=2.0, ls=(0, (6, 4)), zorder=4); T(ax, -1.6, -.15, "P̄", AMB, size=16)


def E8_2(ax):
    xs = np.linspace(-6.8, -2.6, 400); A = .6; k = 2 * np.pi / 2.2; ax.plot(xs, 1.2 + A * np.sin(k * (xs + 6.8)), color=X, lw=3.2, zorder=4)
    ax.plot([-6.8, -.8], [1.2, 1.2], color=GEO, lw=1.0, ls=(0, (4, 4))); xt = -6.8 + 1.1 * .0; ax.plot([-6.9, -5.8], [1.2 - A * k * .55, 1.2 + A * k * .55], color=AMB, lw=2.0, zorder=5)
    T(ax, -5.6, 2.3, "inclinação máxima = kA", AMB, size=14)
    T(ax, -6.8, -.4, "P̄ = 50,0 W   ·   v → 2v (mesmo λ)  ⇒  P̄ = ?", GEO, size=15)


def E9_1(ax):
    xs = np.linspace(-7.0, -1.4, 500); k = 2 * np.pi / 3.0; A = .7; ax.plot(xs, 1.4 + A * np.cos(k * (xs + 7.0)), color=ROSA, lw=3.0, zorder=3)
    xc = -7.0 + 3.0; yc = 1.4 + A; ax.add_patch(Circle((xc, yc + .14), .13, fc="#2A1A10", ec=ANG, lw=1.6, zorder=6))
    for a in np.linspace(0, np.pi, 3): ax.plot([xc - .22 * np.cos(a), xc + .22 * np.cos(a)], [yc + .14 - .2 * np.sin(a) * 0 - .22 * np.sin(a) * .0, yc + .14 - .2], color=ANG, lw=1, zorder=5)
    seta(ax, xc, yc + .14, 0, -.9, FC, lw=2.6, hw=.2, hl=.4); T(ax, xc + .25, yc - .3, "mg", FC, size=15)
    seta(ax, xc + .5, yc + .14, 0, -.9, ACC, lw=2.6, hw=.2, hl=.4); T(ax, xc + .75, yc - .3, "a", ACC, size=15)
    T(ax, -7.0, 2.8, "ω²A = g", AMB, size=18)


def E9_2(ax):
    E9_1(ax); ox = -7.0
    ax.add_patch(Rectangle((ox, -.1), 2.8 * 24.8 / 70, .4, fc=X, ec="none")); T(ax, ox + 1.2, .1, "24,8 µm", X, size=14)
    ax.add_patch(Rectangle((ox, -.8), 2.8, .4, fc=GEO, ec="none")); T(ax, ox + 3.0, -.6, "1 fio de cabelo (~70 µm)", GEO, size=13)


def E10_1(ax):
    cuba(ax, -7.2, -.6, -1.6, 3.2, -3.8); T(ax, -5.6, 3.5, "ÁGUA FUNDA", GEO, size=13, ha="center"); T(ax, -2.2, 3.5, "SOBRE O VIDRO", GEO, size=13, ha="center")
    px, py = -3.8, .8; ax.plot([px, px], [-.8, 2.4], color=AMB, lw=1.4, ls=(0, (5, 4)))
    th1, th2 = np.radians(45), np.radians(20.7)
    ax.plot([px - 2.4 * np.sin(th1), px], [py + 2.4 * np.cos(th1), py], color=LIMA, lw=2.4, zorder=5)
    ax.plot([px, px + 2.0 * np.sin(th2)], [py, py - 2.0 * np.cos(th2) * -1], color=LIMA, lw=2.4, zorder=5)
    for d in (.5, 1.1, 1.7):
        cx, cy = px - d * np.sin(th1) * 1.0, py + d * np.cos(th1) * 1.0
        ax.plot([cx - .5 * np.cos(th1), cx + .5 * np.cos(th1)], [cy + .5 * np.sin(th1), cy - .5 * np.sin(th1)], color=X, lw=2.2, zorder=4)
    for d in (.5, 1.0):
        cx, cy = px + d * np.sin(th2), py + d * np.cos(th2)
        ax.plot([cx - .3 * np.cos(th2), cx + .3 * np.cos(th2)], [cy + .3 * np.sin(th2), cy - .3 * np.sin(th2)], color=X, lw=2.2, zorder=4)
    T(ax, px - .95, py + .35, "45°", WH, size=13); T(ax, px + .75, py + .35, "20,7°", WH, size=13); T(ax, -7.0, -1.9, "1 u = 3,0 cm", GEO, size=12)


def E10_2(ax):
    y = 1.4; xs = [-6.4, -4.0 + 0, 0]; A, B, O = -6.4, -0.7, -4.6
    ax.plot([A, B], [y, y], color=GEO, lw=1.2, zorder=2)
    for xx, nm in ((A, "A"), (B, "B")): ax.add_patch(Circle((xx, y), .15, fc=FC, ec=WH, lw=1.2, zorder=5)); T(ax, xx, y - .5, nm, WH, size=17, ha="center")
    ax.add_patch(Circle((O, y), .1, fc=ACC, ec="none", zorder=5)); T(ax, O, y - .5, "O", ACC, size=15, ha="center")
    chave_h(ax, A, O, y + .4, GEO, [("d", GEO)], size=16); chave_h(ax, O, B, y + .4, GEO, [("2d", GEO)], size=16)
    ax.plot([O, O], [-1.3, 3.0], color=AMB, lw=1.4, ls=(0, (4, 4))); seta(ax, O, 2.9, 0, .3, DIM, lw=1.4); T(ax, O + .3, 3.0, "x", X, size=15)
    for yy, nm in ((.5, "máx"), (-.2, "mín")): ax.plot([O - .15, O + .15], [yy, yy], color=DIM, lw=1.2)
    T(ax, -7.0, 3.2, "ESCALA DE x AMPLIADA 50×", GEO, size=12)


def E10_3(ax):
    O = -5.2; y = 1.6
    seta(ax, O, y, 1.2, .0, FC, lw=3.0); T(ax, O + .6, y + .35, "a/d", FC, size=14, ha="center")
    seta(ax, O, y - .5, .6, 0, CIAN, lw=3.0); T(ax, O + .3, y - .85, "a/2d", CIAN, size=14, ha="center")
    ox = -6.4; mg(ax, ox, -.8, 2.4, 1.0, lambda t: .9 / (1 + t * .9) ** 2 * 1.2, cor=X, lbl=("r", "I"), t0=.1)
    ax.add_patch(Circle((-6.0, -1.0), .0, fc="none"))
    ax.add_patch(Circle((-2.0, -.4), 0.8, fc="none", ec=AMB, lw=1.8, zorder=4)); T(ax, -2.0, -.4, "fonte", AMB, size=13, ha="center"); T(ax, -2.0, -1.5, "R = 7,5 m", GEO, size=13, ha="center")


def corda_presa(ax, x0, x1, y, n, impar=False, rot=None, A=.4):
    suporte(ax, x0, y, lado=-1); suporte(ax, x1, y, lado=1) if not impar else ax.plot([x1, x1], [y - .5, y + .5], color=STEEL, lw=3)
    modo(ax, x0, x1, y, n, A=A, impar=impar);
    if rot: T(ax, x1 + .3, y, rot, GEO, size=13)


def E11_1(ax):
    for i, (n, y) in enumerate(((1, 2.6), (4, 1.2), (5, -.2))): corda_presa(ax, -6.6, -2.4, y, n, rot=f"n = {n}", A=.4 if n == 1 else .3)
    T(ax, -6.6, 3.45, "L = 0,800 m", GEO, size=13)


def E11_2(ax):
    for i, (n, y, lab) in enumerate(((0, 2.4, "l = λ/4"), (1, 1.0, "l = 3λ/4"), (2, -.4, "l = 5λ/4"))):
        suporte(ax, -6.6, y, lado=-1); ax.plot([-1.6, -1.6], [y - .5, y + .5], color=STEEL, lw=3, zorder=3)
        xs = np.linspace(-6.6, -1.6, 300); kk = (2 * n + 1) * np.pi / (2 * 5.0); ax.plot(xs, y + .4 * np.sin(kk * (xs + 6.6)), color=X, lw=3, zorder=4); T(ax, -1.2, y, lab, GEO, size=13)


def E11_3(ax):
    corda_presa(ax, -6.6, -2.4, 1.6, 1, A=.7); seta(ax, -4.5, 1.6, 0, 1.1, VEL, lw=3.0); T(ax, -4.2, 2.5, "v_y,máx = 9,00 m/s", VEL, size=14)
    ax.plot([-4.5, -4.5], [1.6 - .7, 1.6 + .7], color=GEO, lw=1.0, ls=(0, (3, 3)), zorder=2); T(ax, -4.5, 3.2, "L = 2,20 m", GEO, size=13, ha="center")
    seta(ax, -4.5, 1.6 - .7, 0, -.8, ACC, lw=2.6, hw=.2, hl=.35); T(ax, -4.2, .5, "a_máx", ACC, size=14)


def E12_1(ax):
    ondaH(ax, -7.0, -4.2, 2.8, A=.12, n=8, cor=ROSA, lw=2.2); T(ax, -5.6, 3.3, "L = 0,400 m", GEO, size=13, ha="center")
    ox, oy = -6.8, -.6; ax.plot([ox, ox + 6.2], [oy, oy], color=DIM, lw=1.6); ax.plot([ox, ox], [oy, oy + 2.8], color=DIM, lw=1.6)
    for n in range(1, 25): ax.add_patch(Rectangle((ox + .2 + n * .22, oy), .12, 2.0 * (1.0 / n ** .35) * .7, fc=X if n * 408 <= 10000 else GEO, ec="none", zorder=4))
    xl = ox + .2 + 24.5 * .22 + .06; ax.plot([xl, xl], [oy, oy + 2.8], color=GEO, lw=1.6, ls=(0, (5, 4)), zorder=5); T(ax, xl + .1, oy + 2.9, "10 kHz", GEO, size=13, ha="center")
    T(ax, ox + 3.0, oy - .45, "f (Hz)  ·  múltiplos de 408", WH, size=13, ha="center")


def E12_2(ax):
    ax.add_patch(Rectangle((-6.9, 2.0), .15, .9, fc=STEEL, ec="none")); T(ax, -6.4, 2.45, "440 Hz", GEO, size=14); ondaH(ax, -4.8, -2.2, 2.45, A=.12, n=9, cor=ROSA, lw=2.2); T(ax, -3.5, 3.0, "corda do piano", GEO, size=12, ha="center")
    ox, oy = -6.8, .0; mg(ax, ox, oy, 6.0, 1.0, lambda t: .8 * np.cos(2 * np.pi * t / 3.0) * np.cos(2 * np.pi * 14 * t / 3.0), cor=X, lbl=("t", "y"))
    ts = np.linspace(0, 6, 600); ax.plot(ox + ts, oy + .8 * np.abs(np.cos(2 * np.pi * ts / 6.0 * 1.0)), color=AMB, lw=1.4, ls=(0, (5, 3)), zorder=5)
    chave_h(ax, ox + 1.5, ox + 4.5, 1.25, AMB, [("0{,}5\\,\\mathrm{s}", AMB)], size=15)


def E13_1(ax):
    xs = np.linspace(-7.0, -2.0, 11)
    for x_ in xs: ax.add_patch(Circle((x_, 2.6), .16, fc=BLOCO, ec=MAS, lw=1.6, zorder=5))
    ax.plot([xs[0], xs[-1]], [2.6, 2.6], color=KM, lw=1.2, zorder=3); chave_h(ax, xs[0], xs[1], 3.1, GEO, [("a", GEO)], size=16)
    ox, oy = -6.5, -1.2; ax.plot([ox, ox + 5.0], [oy, oy], color=DIM, lw=1.6); ax.plot([ox, ox], [oy, oy + 3.4], color=DIM, lw=1.6)
    T(ax, ox + 5.1, oy - .3, "k", WH, size=14); T(ax, ox - .15, oy + 3.6, "ω", X, size=14)
    kk = np.linspace(0, 4.8, 200); ax.plot(ox + kk, oy + 2.8 * np.sin(kk / 4.8 * np.pi / 1.0 * .5 * 2 / 1.0), color=X, lw=3.2, zorder=4)
    ax.plot([ox, ox + 4.8], [oy + 2.8, oy + 2.8], color=GEO, lw=1.2, ls=(0, (4, 4))); T(ax, ox + 4.9, oy + 2.8, "2ω₀", GEO, size=13)
    kp = 4.8 * (2 / 3) / 1.0 * 1.0; ax.plot([ox, ox + 2.2], [oy, oy + 2.2 * 2.8 * np.pi / 4.8 * .5 * 2], color=VEL, lw=1.6, alpha=.7);
    xp = ox + 4.8 * (2 / 3) * .5 * 2 * .5; ax.add_patch(Circle((xp, oy + 2.8 * np.sin(xp - ox) / 1.0 * 0 + 2.8 * np.sin((xp - ox) / 4.8 * np.pi)), .07, fc=AMB, ec="none", zorder=6))


def E13_2(ax):
    ax.add_patch(Ellipse((-6.2, 1.5), 1.6, .9, fc="#3A2A5A", ec=VEL, lw=1.6, alpha=.8)); T(ax, -6.2, 1.5, "TEMPESTADE", WH, size=11, ha="center")
    ax.add_patch(Rectangle((-1.8, 1.0), 1.2, 1.0, fc="#2A4A3A", ec="none", alpha=.9)); T(ax, -1.2, 1.5, "PRAIA", WH, size=11, ha="center")
    chave_h(ax, -5.4, -1.8, 2.3, GEO, [("3\\,000\\,\\mathrm{km}", GEO)], size=16)
    xs = np.linspace(-5.2, -2.4, 400); ax.plot(xs, 1.5 + .28 * np.sin(2 * np.pi * (xs + 5.2) / .55) * np.exp(-((xs + 3.8) / 1.0) ** 2), color=FC, lw=2.6, zorder=4)
    chave_h(ax, -4.3, -3.75, .85, LIMA, [("\\lambda=100\\,\\mathrm{m}", LIMA)], size=13)


def S1(ax):
    ax.add_patch(FancyBboxPatch((-6.6, -2.8), 13.2, 5.4, boxstyle="round,pad=0,rounding_size=.12", fc=PANEL, ec=GEO, lw=1.4, zorder=4))
    rows = [("LER A ONDA", "y = A cos(kx − ωt + φ)"), ("O TSUNAMI", "v = λf"), ("A CORDA DE 20 m", "v = √(F_T/μ)"), ("O FIO DE AÇO", "∂²y/∂t² = v²∂²y/∂x²"), ("A CORDA PENDURADA", "v = √(g s)"), ("TRÊS FIOS EM SÉRIE", "ρ , τ"), ("AS PAREDES", "ρ = ±1"),
            ("A POTÊNCIA", "P̄ = ½μvω²A²"), ("A FORMIGA", "ω²A = g"), ("A CUBA", "Δr , θ"), ("OS MODOS", "fₙ = n v/2L"), ("O PIANO", "f = n v/2L"), ("A DISPERSÃO", "v_g = dω/dk")]
    for i, (a, b) in enumerate(rows):
        cx = -6.2 + (i // 7) * 6.6; yy = 2.1 - (i % 7) * .55
        T(ax, cx, yy, "✓", TURQ, size=15); T(ax, cx + .4, yy, a, WH, size=13); T(ax, cx + 3.3, yy, b, AMB, size=13)
    T(ax, 0, -2.35, "O MEIO MANDA NA VELOCIDADE · A FONTE MANDA NA FREQUÊNCIA", "#CBBFFF", size=17, ha="center")


def S2(ax):
    T(ax, 0, 2.7, "PRÓXIMO VÍDEO", TURQ, size=16, ha="center"); ax.add_patch(FancyBboxPatch((-4.3, 1.4), 8.6, 1.0, boxstyle="round,pad=0,rounding_size=.1", fc=PANEL, ec=GEO, lw=1.4, zorder=4)); T(ax, 0, 1.9, "SUPERPOSIÇÃO E ONDAS ESTACIONÁRIAS", WH, size=22, ha="center")
    xs = np.linspace(-6.5, -.8, 300); ax.plot(xs, .4 + .5 * np.exp(-((xs + 4.6) / .5) ** 2), color=X, lw=2.8, zorder=4); ax.plot(xs, .4 - .5 * np.exp(-((xs + 2.7) / .5) ** 2), color=VEL, lw=2.8, zorder=4)
    xs2 = np.linspace(1.0, 6.5, 300); ax.plot(xs2, .4 + .5 * np.sin(2 * np.pi * (xs2 - 1.0) / 2.2), color=ROSA, lw=2.4, zorder=4); poste(ax, 6.5, .4)
    ax.add_patch(FancyBboxPatch((-3.2, -1.6), 6.4, .6, boxstyle="round,pad=0,rounding_size=.1", fc="#081A22", ec=AMB, lw=1.6, zorder=5)); T(ax, 0, -1.3, "INSCREVA-SE · SINO", AMB, size=16, ha="center")
    T(ax, 0, -2.4, "DESAFIO: E SE OS DOIS PULSOS FOREM IGUAIS E PARA O MESMO LADO?", GEO, size=13, ha="center")


PAL = dict(zip(["H1", "A1", "H2", "E1-1", "E1-2", "E2-1", "E2-2", "E3-1", "E3-2", "E4-1", "E4-2", "E5-1", "E5-2", "E6-1", "E6-2", "E7-1", "E7-2", "E8-1", "E8-2", "E9-1", "E9-2",
                "E10-1", "E10-2", "E10-3", "E11-1", "E11-2", "E11-3", "E12-1", "E12-2", "E13-1", "E13-2", "S1", "S2"],
               [H1, A1, H2, E1_1, E1_2, E2_1, E2_2, E3_1, E3_2, E4_1, E4_2, E5_1, E5_2, E6_1, E6_2, E7_1, E7_2, E8_1, E8_2, E9_1, E9_2,
                E10_1, E10_2, E10_3, E11_1, E11_2, E11_3, E12_1, E12_2, E13_1, E13_2, S1, S2]))
NOMES = {k: f"{i + 1:02d}_{k}" for i, k in enumerate(PAL)}
SEM_CAB = {"H1", "A1", "S2"}
for k, fn in PAL.items():
    fig, ax = tela(None if k in SEM_CAB else ANC[k]["titulo"].upper()[:48])
    fn(ax)
    if k not in ("H1", "A1", "H2", "S1", "S2"): coluna(ax, k); dados(ax, k)
    salvar(fig, NOMES[k] + ".jpg")
