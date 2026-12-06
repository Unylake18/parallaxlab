"""Quadros-alvo v3 do yt_0084 · FÍSICA II · EP. 12 · Cadeia de N massas e a corda.
Amostra em matplotlib (posição, tamanho, cor) em unidades do Manim (1 u = 120 px, origem no centro).
Tudo 2D (Manim); sem Three.js. Curvas e posições pelas fórmulas exatas da verificação (104/104) e pela EDO da cadeia.
Uso: python3 qa23t3.py <pasta_saida> [prefixo ...]"""
import sys
from pathlib import Path
from scipy.integrate import solve_ivp
exec(open(Path(__file__).resolve().parent / "base23.py").read())
LIMA = "#B4F05A"; CONTA = "#2A3442"; GRADE = "#1A4A58"
def coluna(ax, linhas, x=COLX, size=27):
    for parts, y in linhas:
        M(ax, x, y - .12, parts, size=size)
def topo(ax, txt, size=24): T(ax, 0, 3.05, txt, WH, size=size, ha="center")
W = "\\omega"; W0 = "\\omega_0"; TH = "\\theta"; PH = "\\varphi"; FT = "F_T"
CARD = [[("f_n", VEL), ("=", WH), ("n\\,", WH), ("v", VEL), ("/\\,2", WH), ("L", GEO)],
        [("v", VEL), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS), ("R>", WH)],
        [("@NÓS NAS PONTAS", X)]]
def slot(ax, ok=None): cartao_em(ax, 5.0, -2.0, CARD, escala=.65, ok=ok)

# ── corda de contas ──
SX0, SX1, YC = -7.0, -1.0, 1.5        # suportes (faces) e altura do fio (B2–B4)
AMP = .72                              # 4 cm reais, altura ampliada 3×
def suportes(ax, x0, x1, y, h=.9):
    for xx, sg in ((x0, -1), (x1, 1)):
        ax.add_patch(Rectangle((xx if sg > 0 else xx - .16, y - h), .16, 2 * h, color=STEEL, zorder=3))
def corda(ax, ys, x0=SX0, x1=SX1, y=YC, r=.13, cor_b=MAS, cont=None, sup=True, lw=2.0, amp_lbl=True):
    """ys: alturas das contas em u (já ampliadas)."""
    N = len(ys); xs = np.linspace(x0, x1, N + 2)
    yy = np.r_[0, ys, 0] + y
    if sup: suportes(ax, x0, x1, y, h=.9 if r >= .13 else .35)
    ax.plot([x0, x1], [y, y], color=WH, lw=1.0, ls=(0, (4, 4)), alpha=.35, zorder=2)
    if cont is not None:
        xc = np.linspace(x0, x1, 400); ax.plot(xc, y + cont(np.linspace(0, 1, 400)), color=X, lw=2.6, zorder=3, alpha=.9)
    ax.plot(xs, yy, color=STEEL, lw=lw, zorder=4)
    rr = r if N < 20 else max(.045, r * 12 / N)
    for xx, y_ in zip(xs[1:-1], yy[1:-1]):
        ax.add_patch(Circle((xx, y_), rr, fc=CONTA, ec=cor_b, lw=1.8 if N < 20 else 1.0, zorder=5))
    if amp_lbl and sup: T(ax, (x0 + x1) / 2, y + 1.05, "ALTURA AMPLIADA 3×", GEO, size=11, ha="center", bold=False, alpha=.8)
    return xs[1:-1], yy[1:-1]
def modo(N, n, fase=1.0, amp=AMP):
    j = np.arange(1, N + 1); return amp * fase * np.sin(j * n * np.pi / (N + 1))
def wn(n, N, w0): return 2 * w0 * np.sin(n * np.pi / (2 * (N + 1)))
def w1fio(n, N): return wn(n, N, N + 1.0)    # fio fixo: L = 1, v = 1 → ω₀ = N + 1

def matriz(ax, x, y, linhas, cor=WH, size=26, dx=1.0, dy=.55, letra=None, cor_l=WH):
    """matriz com colchetes; linhas: listas de strings mathtext (entradas). (x, y) = canto superior esquerdo do colchete."""
    nr, nc = len(linhas), len(linhas[0]); x0 = x
    if letra:
        M(ax, x, y - (nr - 1) * dy / 2 - .12, [(letra, cor_l)], size=size); x0 = x + .55 + .1 * len(letra) / 6
        M(ax, x0 - .05, y - (nr - 1) * dy / 2 - .12, [("=", WH)], size=size); x0 += .45
    w = nc * dx; top, bot = y + .3, y - (nr - 1) * dy - .3
    for xx, sg in ((x0, 1), (x0 + w, -1)):
        ax.plot([xx + sg * .1, xx, xx, xx + sg * .1], [top, top, bot, bot], color=cor, lw=1.8, zorder=6)
    for i, row in enumerate(linhas):
        for jj, e in enumerate(row):
            c = e[1] if isinstance(e, tuple) else WH; tx = e[0] if isinstance(e, tuple) else e
            M(ax, x0 + (jj + .5) * dx, y - i * dy - .12, [(tx, c)], size=size * .9, ha="center")
    return x0 + w

def painel_wn(ax, ox=-7.0, oy=-3.0, nmax=12, wmax=24):
    """painel ω × n: 0,5 u por modo, 1 u = 8 rad/s, grade própria."""
    for i in range(1, nmax + 1): ax.plot([ox + .5 * i] * 2, [oy, oy + wmax / 8], color=GRADE, lw=.9, alpha=.8, zorder=2)
    for i in range(1, int(wmax / 4) + 1): ax.plot([ox, ox + .5 * nmax], [oy + i * .5] * 2, color=GRADE, lw=.9, alpha=.8, zorder=2)
    eixos(ax, ox, oy, .5 * nmax + .1, h=wmax / 8, rot="n", roty=((W, VEL),), baixo=False)
    for i in (2, 4, 6, 8, 10, 12):
        if i <= nmax: T(ax, ox + .5 * i, oy - .25, str(i), DIM, size=12, ha="center", bold=False)
    for v_ in (8, 16, 24):
        if v_ <= wmax: T(ax, ox - .15, oy + v_ / 8, str(v_), DIM, size=12, ha="right", bold=False)
def arco(ax, N, w0, ox=-7.0, oy=-3.0, cor=VEL, pts=True, nmax=12, wmax=24, lw=2.4, alpha=1, rot=None):
    nn = np.linspace(0, min(N + 1, nmax), 400); ww = wn(nn, N, w0); ok = ww <= wmax
    ax.plot(ox + .5 * nn[ok], oy + ww[ok] / 8, color=cor, lw=lw, alpha=alpha, zorder=4)
    if pts:
        for n in range(1, min(N, nmax) + 1):
            w_ = wn(n, N, w0)
            if w_ <= wmax: ax.add_patch(Circle((ox + .5 * n, oy + w_ / 8), .07, color=cor, alpha=alpha, zorder=5))
    if rot: T(ax, ox + .5 * min(N + 1, nmax) + .05, oy + min(wn(min(N + 1, nmax), N, w0), wmax) / 8 + .2, rot, cor, size=13, alpha=alpha)
def reta(ax, ox=-7.0, oy=-3.0, nmax=12, wmax=24):
    n1 = wmax / np.pi; ax.plot([ox, ox + .5 * min(n1, nmax)], [oy, oy + min(n1, nmax) * np.pi / 8], color=VEL, lw=1.8, ls=(0, (5, 4)), zorder=3)

# ── bancada longitudinal do T1 (1 u = 12 cm) ──
mT, kT, kapT = .5, 8.0, 12.0
def bancada2(ax, x1=0.0, x2=0.0, piso=1.5, s=1.0, ox=0.0, rot=True):
    X_ = lambda x: ox + x * s; Y_ = lambda y: piso + y * s
    ax.plot([X_(-7.0), X_(0.0)], [piso, piso], color=STEEL, lw=2.2 * s, zorder=3)
    for xx, sg in ((-7.0, -1), (0.0, 1)):
        ax.add_patch(Rectangle((X_(xx) if sg > 0 else X_(xx) - .16 * s, piso), .16 * s, 1.5 * s, color=STEEL, zorder=3))
    b1, b2 = X_(-5 + x1), X_(-2 + x2); h = .8 * s
    mola(ax, X_(-7.0), b1 - h / 2, Y_(.4), n=8, amp=.13 * s, lw=2.4 * s)
    mola(ax, b1 + h / 2, b2 - h / 2, Y_(.4), n=8, amp=.13 * s, lw=2.4 * s, cor=KM)
    mola(ax, b2 + h / 2, X_(0.0), Y_(.4), n=8, amp=.13 * s, lw=2.4 * s)
    for b, c in ((b1, X1), (b2, X2)):
        ax.add_patch(FancyBboxPatch((b - h / 2, piso), h, h, boxstyle="round,pad=0,rounding_size=.05", fc=BLOCO, ec=MAS, lw=2.2 * s, zorder=5))
        M(ax, b, Y_(.28), [("m", MAS)], size=20 * s, ha="center", z=7)
    for e in (-5, -2): ax.plot([X_(e)] * 2, [Y_(-.2), Y_(1.1)], color=WH, lw=1, ls=(0, (4, 4)), alpha=.6, zorder=2)
    if rot:
        M(ax, X_(-6.2), Y_(.85), [("k", KM)], size=20 * s, ha="center"); M(ax, X_(-3.5), Y_(.85), [("\\kappa", KM)], size=20 * s, ha="center")
        M(ax, X_(-0.8), Y_(.85), [("k", KM)], size=20 * s, ha="center")
    return b1, b2

# ══════════ 01–02 H1 ══════════
def h1_corda(ax, N, fase=1.0):
    return corda(ax, modo(N, 1, fase, amp=.9), x0=-6.5, x1=2.5, y=1.0, amp_lbl=False)
fig, ax = tela(None)
topo(ax, "E SE FOSSEM TRÊS MASSAS? E CEM?")
h1_corda(ax, 7, .8)
T(ax, 4.8, 1.6, "N = 7", WH, size=30, ha="center"); M(ax, 4.8, .75, [("T_1", VEL), ("=2{,}01\\ \\mathrm{s}", VEL)], size=32, ha="center")
hist = [(1, 2.221), (2, 2.094), (3, 2.052), (7, 2.013)]
YB = -1.55
for i, (N_, T_) in enumerate(hist):
    ax.add_patch(Circle((3.6 + .38 * i, YB - (2.25 - T_) * 3), .07, color=VEL, zorder=5))
ax.plot([3.4, 6.0], [YB - .75, YB - .75], color=VEL, lw=1, ls=(0, (3, 3)), alpha=.6); T(ax, 6.1, YB - .75, "2 s", VEL, size=13, bold=False)
T(ax, 4.8, -.6, "MAIS CONTAS: O PERÍODO ENCOSTA EM 2 s", WH, size=17, ha="center")
salvar(fig, "01_H1_trocas.jpg")

fig, ax = tela(None)
topo(ax, "QUANTAS CONTAS FAZEM UMA CORDA?")
h1_corda(ax, 47, .9)
T(ax, 4.8, 1.6, "N = 47", WH, size=30, ha="center"); M(ax, 4.8, .75, [("T_1", VEL), ("=2{,}000\\ \\mathrm{s}", VEL)], size=32, ha="center")
hist = [(1, 2.221), (2, 2.094), (3, 2.052), (7, 2.013), (15, 2.003), (47, 2.000)]
for i, (N_, T_) in enumerate(hist): ax.add_patch(Circle((3.6 + .38 * i, .3 - (2.25 - T_) * 1.2), .06, color=VEL, zorder=5))
ax.plot([3.4, 6.0], [0.0, 0.0], color=VEL, lw=1, ls=(0, (3, 3)), alpha=.6); T(ax, 6.1, 0.0, "2 s", VEL, size=12, bold=False)
for k_i, (N_, ttl, lbl) in enumerate(((3, "3 CONTAS", "2,05 : 1,11 : 0,85"), (47, "47 CONTAS", "2,00 : 1,00 : 0,668"))):
    x0 = -6.6 + k_i * 4.9
    T(ax, x0 + 1.9, -1.25, ttl, GEO, size=15, ha="center")
    for r_, n in enumerate((2, 3)):
        corda(ax, modo(N_, n, 1, amp=.28), x0=x0, x1=x0 + 3.8, y=-1.85 - .9 * r_, r=.09, amp_lbl=False, lw=1.5)
        T(ax, x0 - .25, -1.85 - .9 * r_, f"n = {n}", DIM, size=11, ha="right", bold=False)
    M(ax, x0 + 1.9, -3.4, [("T_1:T_2:T_3", VEL), ("@ = " + lbl, VEL)], size=18, ha="center")
T(ax, 4.8, -.6, "47 CONTAS: 2 : 1 : ⅔, COMO NUM VIOLÃO", WH, size=17, ha="center")
salvar(fig, "02_H1_escada.jpg")

# ══════════ 03 A1 título ══════════
fig, ax = tela(None)
ax.imshow(np.asarray(LOGO), extent=(-2.6, 2.6, 1.3, 1.3 + 5.2 * LOGO.height / LOGO.width), zorder=6)
T(ax, 0, .55, "FÍSICA II · EP. 12", TURQ, size=20, ha="center")
T(ax, 0, -.15, "CADEIA DE N MASSAS E A CORDA", WH, size=38, ha="center")
T(ax, 0, -.85, "NESTE VÍDEO: DE DUAS CONTAS A UMA CORDA", GEO, size=20, ha="center")
salvar(fig, "03_A1_titulo.jpg")

# ══════════ 04 A1 retomada ══════════
fig, ax = tela("RETOMADA")
bancada2(ax, .5, .5, piso=1.0)
seta(ax, -5, 2.15, .5, 0, X1, lw=2.2, hw=.18, hl=.3); seta(ax, -2, 2.15, .5, 0, X2, lw=2.2, hw=.18, hl=.3)
M(ax, -3.5, .2, [(W + "_1", VEL), ("=4{,}0\\ \\mathrm{rad/s}", VEL), ("@  EM FASE", GEO)], size=22, ha="center")
bancada2(ax, .5, -.5, piso=-2.3, s=1.0)
seta(ax, -5, -1.15, .5, 0, X1, lw=2.2, hw=.18, hl=.3); seta(ax, -2, -1.15, -.5, 0, X2, lw=2.2, hw=.18, hl=.3)
M(ax, -3.5, -3.1, [(W + "_2", VEL), ("=8{,}0\\ \\mathrm{rad/s}", VEL), ("@  EM OPOSIÇÃO", GEO)], size=22, ha="center")
T(ax, 3.6, -.3, "DOIS GRAUS DE LIBERDADE, DOIS MODOS", WH, size=22, ha="center")
salvar(fig, "04_A1_retomada.jpg")

# ══════════ 05 R1 ══════════
fig, ax = tela(None)
ax.add_patch(FancyBboxPatch((-4.4, -1.8), 8.8, 4.4, boxstyle="round,pad=0,rounding_size=.15", fc="#0A1E28", ec=GEO, lw=1.8, zorder=5))
selo(ax, -3.0, 2.6, "ENSINO MÉDIO", GEO, size=14)
T(ax, 0, 2.0, "COMO VOCÊ VIU NO ENSINO MÉDIO", WH, size=22, ha="center", z=8)
xs_ = np.linspace(-3.95, -3.05, 100)
for i, n in enumerate((1, 2, 3)): ax.plot(xs_, 1.1 + .12 * np.sin(n * np.pi * (xs_ + 3.95) / .9), color=X, lw=1.8, zorder=8)
ax.plot([-3.95, -3.05], [1.1, 1.1], color=DIM, lw=1, zorder=8)
ax.plot([-3.9, -3.1], [-.0, -.0], color=STEEL, lw=2.4, zorder=8); M(ax, -3.5, .12, [("F_T", FC)], size=14, ha="center", z=8)
ax.add_patch(Ellipse((-3.6, -1.15), .5, .56, fill=False, ec=WH, lw=1.8, zorder=8)); ax.add_patch(Ellipse((-3.6, -.8), .38, .4, fill=False, ec=WH, lw=1.8, zorder=8)); ax.plot([-3.6, -3.25], [-.6, -.25], color=WH, lw=2, zorder=8)
M(ax, -2.8, .95, [("f_n", VEL), ("=", WH), ("n\\,", WH), ("v", VEL), ("/\\,2", WH), ("L", GEO), ("@   (n = 1, 2, 3, …)", GEO)], size=28, z=8)
M(ax, -2.8, -.05, [("v", VEL), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS), ("R>", WH), ("@   DADA PRONTA", GEO)], size=28, z=8)
M(ax, -2.8, -1.05, [("@ONDA ESTACIONÁRIA: NÓS NAS PONTAS", X)], size=24, z=8)
selo(ax, 0, -2.3, "ENSINO SUPERIOR", TURQ, size=14)
T(ax, 0, -2.95, "DE ONDE VEM O n? E A RAIZ?", WH, size=24, ha="center")
salvar(fig, "05_R1_ensino_medio.jpg")

# ══════════ 06 B1-1 ══════════
fig, ax = tela("AS EQUAÇÕES EM FORMA DE MATRIZ")
b1, b2 = bancada2(ax, .5, .1, piso=1.0)
seta(ax, b1, .55, -.7, 0, FC, lw=2.2, hw=.16, hl=.28); M(ax, b1 - .85, .42, [("-k\\,x_1", FC)], size=17, ha="right")
seta(ax, b1 + .1, .2, -.5, 0, FC, lw=2.2, hw=.16, hl=.28); M(ax, b1 - .55, -.05, [("-\\kappa(x_1-x_2)", FC)], size=17, ha="right")
coluna(ax, [([("m", MAS), ("\\ddot x_1", ACC), ("=-", WH), ("k", KM), ("x_1", X1), ("-", WH), ("\\kappa", KM), ("(", WH), ("x_1", X1), ("-", WH), ("x_2", X2), (")", WH)], 2.5),
            ([("m", MAS), ("\\ddot x_2", ACC), ("=-", WH), ("k", KM), ("x_2", X2), ("-", WH), ("\\kappa", KM), ("(", WH), ("x_2", X2), ("-", WH), ("x_1", X1), (")", WH)], 1.8),
            ([("m", MAS), ("\\ddot x_1", ACC), ("=-(", WH), ("k+\\kappa", KM), (")\\,", WH), ("x_1", X1), ("+", WH), ("\\kappa", KM), ("x_2", X2)], 1.1),
            ([("m", MAS), ("\\ddot x_2", ACC), ("=", WH), ("\\kappa", KM), ("x_1", X1), ("-(", WH), ("k+\\kappa", KM), (")\\,", WH), ("x_2", X2)], .5)], size=24)
M(ax, COLX, -.25, [("\\mathbf{M}", MAS), ("\\ddot{\\mathbf{x}}", ACC), ("=-", WH), ("\\mathbf{K}", KM), ("\\mathbf{x}", X)], size=26)
matriz(ax, COLX, -1.1, [[("m", MAS), "0"], ["0", ("m", MAS)]], cor=MAS, size=22, dx=.75, dy=.5, letra="\\mathbf{M}", cor_l=MAS)
matriz(ax, COLX + 3.0, -1.1, [[("k+\\kappa", KM), ("-\\kappa", KM)], [("-\\kappa", KM), ("k+\\kappa", KM)]], cor=KM, size=22, dx=1.15, dy=.5, letra="\\mathbf{K}", cor_l=KM)
e = matriz(ax, COLX, -2.55, [["20", "-12"], ["-12", "20"]], cor=KM, size=22, dx=.85, dy=.5, letra="\\mathbf{K}", cor_l=KM)
M(ax, e + .2, -2.92, [("\\mathrm{N/m}", WH)], size=20)
salvar(fig, "06_B1-1_matriz.jpg")

# ══════════ 07–08 B1-2 ══════════
Am = np.array([[40, -24], [-24, 40]]); OX, OY = -3.5, -1.5
def plano(ax, ang, diag=None):
    ax.plot([OX - 1.9, OX + 1.9], [OY, OY], color=DIM, lw=1.4); ax.plot([OX, OX], [OY - 1.9, OY + 1.9], color=DIM, lw=1.4)
    M(ax, OX + 2.05, OY - .12, [("x_1", X1)], size=20); M(ax, OX + .1, OY + 2.0, [("x_2", X2)], size=20)
    ax.add_patch(Circle((OX, OY), 1.2, fill=False, ec=WH, lw=.8, ls=(0, (2, 4)), alpha=.4))
    for d, on in (((1, 1), diag in ("11", "ambas")), ((1, -1), diag in ("1-1", "ambas"))):
        d_ = np.array(d) / np.sqrt(2) * 1.9
        ax.plot([OX - d_[0], OX + d_[0]], [OY - d_[1], OY + d_[1]], color=X if on else WH, lw=2.6 if on else .8, alpha=1 if on else .3, ls="-" if on else (0, (3, 4)), zorder=3)
    p = 1.2 * np.array([np.cos(ang), np.sin(ang)]); a_ = -Am @ p / 40 * .65
    ax.plot([OX, OX + p[0]], [OY, OY + p[1]], color=WH, lw=1, ls=(0, (3, 3)), alpha=.7)
    ax.add_patch(Circle((OX + p[0], OY + p[1]), .1, color=X, zorder=6))
    seta(ax, OX + p[0], OY + p[1], a_[0], a_[1], ACC, lw=2.6, hw=.2, hl=.32, z=6)
    M(ax, OX + p[0] + a_[0] * 1.05 + .1, OY + p[1] + a_[1] * 1.05 + .15, [("\\mathbf{a}", ACC)], size=19)
for nome, ang, diag in (("07_B1-2_aceleracao_torta", np.radians(20), None), ("08_B1-2_diagonal", np.radians(-45), "ambas")):
    fig, ax = tela("O QUE É UM MODO")
    bancada2(ax, .3, -.3 if diag else .1, piso=1.6, s=.55, ox=-1.6, rot=False)
    plano(ax, ang, diag)
    if diag:
        M(ax, OX + 1.05, OY + 1.35, [("(1,\\,1)", X)], size=19); M(ax, OX + 1.05, OY - 1.6, [("(1,\\,-1)", X)], size=19)
    coluna(ax, [([("\\mathbf{x}(t)", X), ("=", WH), ("\\mathbf{v}", X), ("\\cos", WH), (W + "\\,t", VEL)], 2.5),
                ([("\\ddot{\\mathbf{x}}", ACC), ("=-", WH), (W + "^2", VEL), ("\\mathbf{v}", X), ("\\cos", WH), (W + "\\,t", VEL)], 1.75),
                ([("-", WH), (W + "^2", VEL), ("\\mathbf{M}", MAS), ("\\mathbf{v}", X), ("=-", WH), ("\\mathbf{K}", KM), ("\\mathbf{v}", X)], 1.0),
                ([("\\mathbf{K}", KM), ("\\mathbf{v}", X), ("=", WH), (W + "^2", VEL), ("\\mathbf{M}", MAS), ("\\mathbf{v}", X)], .25)], size=27)
    moldura(ax, .45, -.15, 3.6, .75, cor=TURQ); T(ax, 2.0, -.55, "AUTOVETOR", TURQ, size=16, ha="center")
    salvar(fig, nome + ".jpg")

# ══════════ 09 B1-3 ══════════
fig, ax = tela("O DETERMINANTE ESCOLHE AS FREQUÊNCIAS")
plano(ax, np.radians(-45), "1-1")
M(ax, 3.4, 3.05 - .1, [("\\mathbf{K}", KM), ("\\mathbf{v}", X), ("=", WH), (W + "^2", VEL), ("\\mathbf{M}", MAS), ("\\mathbf{v}", X)], size=20, ha="center")
coluna(ax, [([("(", WH), ("\\mathbf{K}", KM), ("-", WH), (W + "^2", VEL), ("\\mathbf{M}", MAS), (")", WH), ("\\mathbf{v}", X), ("=0", WH)], 2.5),
            ([("\\det(", WH), ("\\mathbf{K}", KM), ("-", WH), (W + "^2", VEL), ("\\mathbf{M}", MAS), (")=0", WH)], 1.75)], size=26)
xe = COLX + .1
ax.plot([xe, xe], [1.2, .3], color=WH, lw=1.8); ax.plot([xe + 4.3, xe + 4.3], [1.2, .3], color=WH, lw=1.8)
M(ax, xe + .2, .87, [("20-0{,}5", WH), (W + "^2", VEL)], size=22); M(ax, xe + 2.75, .87, [("-12", WH)], size=22)
M(ax, xe + .45, .37, [("-12", WH)], size=22); M(ax, xe + 2.25, .37, [("20-0{,}5", WH), (W + "^2", VEL)], size=22); M(ax, xe + 4.45, .6, [("=0", WH)], size=24)
coluna(ax, [([("(20-0{,}5", WH), (W + "^2", VEL), (")^2-144=0", WH)], -.45),
            ([("20-0{,}5", WH), (W + "^2", VEL), ("=\\pm 12", WH)], -1.13),
            ([("0{,}5", WH), (W + "^2", VEL), ("=8\\quad", WH), ("@ou", GEO), ("\\quad 0{,}5", WH), (W + "^2", VEL), ("=32", WH)], -1.81),
            ([(W + "^2", VEL), ("=16\\ \\Rightarrow\\ ", WH), (W, VEL), ("=4{,}0\\ \\mathrm{rad/s}", WH)], -2.49),
            ([(W + "^2", VEL), ("=64\\ \\Rightarrow\\ ", WH), (W, VEL), ("=8{,}0\\ \\mathrm{rad/s}", WH)], -3.17)], size=23)
for i, (lbl, yy) in enumerate((("4{,}0", -2.95), ("8{,}0", -3.3))): pass
M(ax, -7.4, -3.35, [(W + "_1", VEL), ("=4{,}0", WH), ("@ ✓", TURQ), ("\\quad", WH), (W + "_2", VEL), ("=8{,}0", WH), ("@ ✓", TURQ)], size=17)
salvar(fig, "09_B1-3_determinante.jpg")

# ══════════ 10 B1-4 ══════════
fig, ax = tela("O DETERMINANTE ENTREGA OS PADRÕES")
bancada2(ax, .3, -.3, piso=1.6, s=.55, ox=-1.6, rot=False)
plano(ax, np.radians(-45), "ambas"); M(ax, OX + 1.05, OY + 1.35, [("(1,\\,1)", X)], size=19); M(ax, OX + 1.05, OY - 1.6, [("(1,\\,-1)", X)], size=19)
M(ax, COLX, 2.38, [(W + "^2", VEL), ("=16:", WH)], size=24)
e = matriz(ax, COLX + 2.0, 2.65, [["12", "-12"], ["-12", "12"]], size=22, dx=.85); M(ax, e + .1, 2.26, [("\\mathbf{v}", X), ("=0", WH)], size=24)
M(ax, COLX, 1.1, [("12\\,", WH), ("v_1", X), ("-12\\,", WH), ("v_2", X), ("=0\\ \\rightarrow\\ ", WH), ("\\mathbf{v}=(1,\\,1)", X)], size=24)
M(ax, COLX, .05, [(W + "^2", VEL), ("=64:", WH)], size=24)
e = matriz(ax, COLX + 2.0, .32, [["-12", "-12"], ["-12", "-12"]], size=22, dx=.85); M(ax, e + .1, -.07, [("\\mathbf{v}", X), ("=0", WH)], size=24)
M(ax, COLX, -1.25, [("-12\\,", WH), ("v_1", X), ("-12\\,", WH), ("v_2", X), ("=0\\ \\rightarrow\\ ", WH), ("\\mathbf{v}=(1,\\,-1)", X)], size=24)
T(ax, 3.4, -2.6, "N MASSAS → N × N → N MODOS", WH, size=22, ha="center")
salvar(fig, "10_B1-4_padroes.jpg")

CH11 = (1.68, 2.78)
# ══════════ 11 B2-1 ══════════
fig, ax = tela("CONTAS NUM FIO ESTICADO")
corda(ax, np.array([.25, .55, .1]) * 1.0)
# zoom: conta j e vizinhas
ys_ = np.array([.25, .55, .1]); xs_c = np.linspace(SX0, SX1, 5)[1:-1]
# lupa: a corda de cima CONGELA na foto; círculo em volta da conta j (a do pico) e duas chamadas tracejadas até a caixa
ax.add_patch(Circle((xs_c[1], YC + ys_[1]), .34, fill=False, ec=DIM, lw=1.4, zorder=6))
ax.plot([xs_c[1] - .3, -7.2], [YC + ys_[1] - .17, -.3], color=DIM, lw=1, ls=(0, (3, 3)), alpha=.7, zorder=2)
ax.plot([xs_c[1] + .3, -.6], [YC + ys_[1] - .17, -.3], color=DIM, lw=1, ls=(0, (3, 3)), alpha=.7, zorder=2)
T(ax, xs_c[1] + .55, YC + ys_[1] + .05, "j", WH, size=14, bold=False)
zx, zy = [-6.4, -4.0, -1.6], [-2.5, -.9, -2.1]
ax.add_patch(FancyBboxPatch((-7.2, -3.45), 6.6, 3.15, boxstyle="round,pad=0,rounding_size=.1", fc="#071A22", ec=DIM, lw=1.2, alpha=.85, zorder=3))
ax.plot(zx, zy, color=STEEL, lw=2.2, zorder=4)
for xx, yy, lb in zip(zx, zy, ("j-1", "j", "j+1")):
    ax.add_patch(Circle((xx, yy), .2, fc=CONTA, ec=MAS, lw=2, zorder=5)); T(ax, xx, yy - .45, lb, WH, size=13, ha="center", bold=False)
ax.plot([zx[0], zx[1]], [zy[0], zy[0]], color=GEO, lw=1.4, ls=(0, (3, 3))); M(ax, -5.2, zy[0] - .35, [("a", GEO)], size=19, ha="center")
ax.plot([zx[1], zx[1]], [zy[0], zy[1]], color=X, lw=2); M(ax, zx[1] + .12, -1.85, [("y_j-y_{j-1}", X)], size=17)
d1 = np.array([zx[0] - zx[1], zy[0] - zy[1]]); d1 /= np.linalg.norm(d1); d2 = np.array([zx[2] - zx[1], zy[2] - zy[1]]); d2 /= np.linalg.norm(d2)
seta(ax, zx[1], zy[1], d1[0] * 1.1, d1[1] * 1.1, FC, lw=2.4, hw=.18, hl=.3, z=6); seta(ax, zx[1], zy[1], d2[0] * 1.1, d2[1] * 1.1, FC, lw=2.4, hw=.18, hl=.3, z=6)
M(ax, zx[1] - 1.25, zy[1] - .15, [("F_T", FC)], size=19); M(ax, zx[1] + 1.15, zy[1] - .05, [("F_T", FC)], size=19)
ax.add_patch(Arc((zx[0], zy[0]), 1.2, 1.2, theta1=0, theta2=np.degrees(np.arctan2(zy[1] - zy[0], zx[1] - zx[0])), color=ANG, lw=1.4)); M(ax, zx[0] + .7, zy[0] + .12, [(TH, ANG)], size=17)
coluna(ax, [([("F", FC), ("=-", WH), ("F_T", FC), ("\\,\\mathrm{sen}\\,", WH), (TH, ANG), ("\\approx-", WH), ("F_T", FC), ("\\,\\mathrm{tg}\\,", WH), (TH, ANG)], 2.5),
            ([("\\mathrm{tg}\\,", WH), (TH, ANG), ("=(", WH), ("y_j-y_{j-1}", X), (")/", WH), ("a", GEO)], 1.75),
            ([("F_j", FC), ("=\\frac{F_T}{a}", FC), ("(", WH), ("y_{j+1}-y_j", X), (")-\\frac{F_T}{a}", FC), ("(", WH), ("y_j-y_{j-1}", X), (")", WH)], 1.0),
            ([("F_j", FC), ("=\\frac{F_T}{a}", FC), ("(", WH), ("y_{j+1}-2y_j+y_{j-1}", X), (")", WH)], .25),
            ([("F_j", FC), ("=\\frac{2F_T}{a}", FC), ("\\left[\\frac{y_{j+1}+y_{j-1}}{2}-y_j\\right]", X)], -.6)], size=24)
chave_h(ax, CH11[0], CH11[1], -1.2, X, cima=False); T(ax, sum(CH11) / 2, -1.6, "MÉDIA DAS VIZINHAS", X, size=15, ha="center")
salvar(fig, "11_B2-1_forca_tensao.jpg")

MIX3 = lambda t: .45 * modo(3, 1) * np.cos(wn(1, 3, 4) * t) / AMP + .3 * modo(3, 2) * np.cos(wn(2, 3, 4) * t + 1) / AMP + .15 * modo(3, 3) * np.cos(wn(3, 3, 4) * t + 2) / AMP
# ══════════ 12 B2-2 ══════════
fig, ax = tela("TRÊS CONTAS: A MATRIZ DA CORDA")
corda(ax, MIX3(1.3))
for xx, lb in zip(np.linspace(SX0, SX1, 5)[1:-1], ("1", "2", "3")): T(ax, xx, YC - .85, lb, WH, size=13, ha="center", bold=False)
T(ax, SX0 - .05, YC - 1.15, "y₀ = 0", GEO, size=13, ha="center", bold=False); T(ax, SX1 + .05, YC - 1.15, "y₄ = 0", GEO, size=13, ha="center", bold=False)
M(ax, -6.9, -.5, [("a=0{,}25\\ \\mathrm{m}", GEO), ("\\quad", WH), ("m=0{,}50\\ \\mathrm{kg}", MAS), ("\\quad", WH), ("F_T=2{,}0\\ \\mathrm{N}", FC)], size=19)
coluna(ax, [([("m", MAS), ("\\ddot y_j", ACC), ("=\\frac{F_T}{a}", FC), ("(", WH), ("y_{j+1}-2y_j+y_{j-1}", X), (")", WH)], 2.5)], size=24)
M(ax, COLX, 1.35, [("\\ddot{\\mathbf{y}}", ACC), ("=-", WH), (W0 + "^2", VEL)], size=26)
e = matriz(ax, COLX + 2.05, 1.85, [["2", "-1", "0"], ["-1", "2", "-1"], ["0", "-1", "2"]], size=22, dx=.75, dy=.48); M(ax, e + .12, 1.35, [("\\mathbf{y}", X)], size=26)
coluna(ax, [([(W0 + "^2", VEL), ("=", WH), ("F_T", FC), ("/(", WH), ("m", MAS), ("a", GEO), (")=2{,}0/(0{,}50\\cdot 0{,}25)=16\\ \\mathrm{s^{-2}}", WH)], -.3),
            ([("y_j=A_j\\cos", X), (W + "\\,t", VEL), ("\\ \\Rightarrow\\ (2-", WH), (W + "^2", VEL), ("/", WH), (W0 + "^2", VEL), (")\\,", WH), ("A_j", X), ("-", WH), ("A_{j-1}", X), ("-", WH), ("A_{j+1}", X), ("=0", WH)], -1.1),
            ([("c=2-", WH), (W + "^2", VEL), ("/", WH), (W0 + "^2", VEL)], -1.95)], size=22)
moldura(ax, .45, -2.35, 3.4, -1.55, cor=TURQ)
salvar(fig, "12_B2-2_matriz3.jpg")

# ══════════ 13 B2-3 ══════════
fig, ax = tela("O DETERMINANTE TRÊS POR TRÊS")
corda(ax, MIX3(2.6))
xe = COLX + .1
ax.plot([xe, xe], [2.75, 1.1], color=WH, lw=1.8); ax.plot([xe + 2.4, xe + 2.4], [2.75, 1.1], color=WH, lw=1.8)
ent = [["c", "-1", "0"], ["-1", "c", "-1"], ["0", "-1", "c"]]
for i in range(3):
    for jj in range(3): M(ax, xe + .4 + jj * .8, 2.4 - i * .55 - .1, [(ent[i][jj], WH)], size=22, ha="center")
ax.add_patch(Rectangle((xe + .15, 2.2), .5, .42, fill=False, ec=WH, lw=1.2))
ax.add_patch(Rectangle((xe + .9, 1.15), 1.4, 1.0, fc=GEO, alpha=.15, zorder=2))
M(ax, xe + 2.6, 1.82, [("=0", WH)], size=24)
coluna(ax, [([("c\\cdot(c\\cdot c-1)-(-1)\\cdot((-1)\\cdot c-0)+0=0", WH)], .7),
            ([("c^3-c-c=c^3-2c=c\\,(c^2-2)=0", WH)], .05),
            ([("c=\\sqrt{2}\\ \\cdot\\ c=0\\ \\cdot\\ c=-\\sqrt{2}", WH)], -.6)], size=23)
M(ax, COLX, -1.42, [(W + "^2", VEL), ("=", WH), (W0 + "^2", VEL), ("(2-c)", WH)], size=24)
for i, (a_, b_) in enumerate((("16(2-\\sqrt{2})=9{,}37", "3{,}06"), ("16\\cdot 2=32", "5{,}66"), ("16(2+\\sqrt{2})=54{,}6", "7{,}39"))):
    M(ax, COLX, -2.07 - .6 * i, [(W + f"_{i + 1}^2", VEL), ("=" + a_ + "\\ \\rightarrow\\ ", WH), (W + f"_{i + 1}", VEL), ("=" + b_ + "\\ \\mathrm{rad/s}", WH)], size=21)
salvar(fig, "13_B2-3_det3.jpg")

# ══════════ 14 B2-4 ══════════
fig, ax = tela("OS TRÊS MODOS DE TRÊS CONTAS")
corda(ax, modo(3, 1), cont=None)
M(ax, -4.0, .25, [("\\mathbf{v}_1=(1,\\,\\sqrt{2},\\,1)", X)], size=22, ha="center")
for i, n in enumerate((1, 2, 3)):
    yb = -1.25 - .85 * i
    corda(ax, modo(3, n, amp=.32), x0=-6.6, x1=-3.0, y=yb, r=.09, amp_lbl=False, lw=1.5)
    M(ax, -2.75, yb - .1, [(W + f"_{n}", VEL), ("=" + ("3{,}06", "5{,}66", "7{,}39")[i], VEL)], size=19)
coluna(ax, [([("c=\\sqrt{2}:\\ A_2=c\\,A_1\\ \\rightarrow\\ ", WH), ("\\mathbf{v}_1=(1,\\,\\sqrt{2},\\,1)", X)], 2.5),
            ([("c=0:\\ A_2=0,\\ A_3=-A_1\\ \\rightarrow\\ ", WH), ("\\mathbf{v}_2=(1,\\,0,\\,-1)", X)], 1.75),
            ([("c=-\\sqrt{2}:\\ ", WH), ("\\mathbf{v}_3=(1,\\,-\\sqrt{2},\\,1)", X)], 1.0)], size=22)
T(ax, 3.4, -.1, "MAIS DOBRAS, MAIS FORÇA, MAIS FREQUÊNCIA", WH, size=19, ha="center")
salvar(fig, "14_B2-4_modos3.jpg")

CH15 = (1.5, 3.05)
# ══════════ 15 B2-5 ══════════
fig, ax = tela("PADRÕES PERPENDICULARES: PUXAR O MEIO")
w1, w2, w3 = wn(1, 3, 4), wn(2, 3, 4), wn(3, 3, 4)
def rhs(t, s):
    y = s[:3]; yy = np.r_[0, y, 0]; return np.r_[s[3:], 16 * (yy[2:] - 2 * yy[1:-1] + yy[:-2])]
tt = np.linspace(0, 6, 1200); so = solve_ivp(rhs, (0, 6), [0, AMP, 0, 0, 0, 0], t_eval=tt, rtol=1e-9)
it = np.searchsorted(tt, 3.7)
corda(ax, so.y[:3, it])
# gesto: no t = 0 a conta do meio é puxada 4 cm (fantasma tracejado + seta); em t = 3,7 s a corda já anda
xm = np.linspace(SX0, SX1, 5)[2]
ax.add_patch(Circle((xm, YC + AMP), .13, fill=False, ec=X, lw=1.4, ls=(0, (3, 3)), zorder=5))
seta(ax, xm + .45, YC, 0, AMP - .05, X, lw=2.2, hw=.16, hl=.28); T(ax, xm + .6, YC + AMP / 2, "PUXA 4 cm", X, size=12, bold=False)
for oy, idx, cor, lb in ((-1.5, 1, X, "y_2"), (-3.0, 0, X1, "y_1=y_3")):
    painel_t = eixos(ax, -7, oy, 6.2, h=.75, rot="t", roty=((lb, cor),))
    ax.plot(-7 + tt[:it], oy + so.y[idx, :it], color=cor, lw=2.2, zorder=4)
    ax.plot([-7 + tt[it]] * 2, [oy - .75, oy + .75], color=WH, lw=.8, alpha=.6)
coluna(ax, [([("\\mathbf{v}_1\\cdot\\mathbf{v}_2=0\\quad \\mathbf{v}_1\\cdot\\mathbf{v}_3=1-2+1=0\\quad \\mathbf{v}_2\\cdot\\mathbf{v}_3=0", X)], 2.5),
            ([("\\mathbf{y}(0)=(0,1,0)=", X), ("\\alpha_1", WH), ("\\mathbf{v}_1+", X), ("\\alpha_2", WH), ("\\mathbf{v}_2+", X), ("\\alpha_3", WH), ("\\mathbf{v}_3", X)], 1.75),
            ([("\\alpha_n=", WH), ("(\\mathbf{y}(0)\\cdot\\mathbf{v}_n)/(\\mathbf{v}_n\\cdot\\mathbf{v}_n)", X)], 1.0),
            ([("\\alpha_1=\\sqrt{2}/4\\quad \\alpha_2=0\\quad \\alpha_3=-\\sqrt{2}/4", WH)], .25),
            ([(W + "_3/" + W + "_1", VEL), ("=1+\\sqrt{2}=2{,}41", WH)], -.5)], size=21)
chave_h(ax, CH15[0], CH15[1], -.95, WH, cima=False); T(ax, sum(CH15) / 2, -1.35, "NÃO É INTEIRO", WH, size=15, ha="center")
moldura(ax, 3.9, -3.55, 7.3, -1.75, cor=DIM)
for i, (cc, lb) in enumerate(((.354, "α₁"), (0, "α₂"), (-.354, "α₃"))):
    x_ = 4.6 + i * 1.1; ax.plot([x_ - .35, x_ + .35], [-2.65, -2.65], color=DIM, lw=1)
    if cc: ax.add_patch(Rectangle((x_ - .2, -2.65 if cc > 0 else -2.65 + cc * 1.6), .4, abs(cc) * 1.6, color=X, alpha=.9))
    else: ax.add_patch(Rectangle((x_ - .2, -2.67), .4, .04, fill=False, ec=X))
    T(ax, x_, -3.35, lb, WH, size=15, ha="center")
salvar(fig, "15_B2-5_meio_puxado.jpg")

# ══════════ 16 B3-1 ══════════
fig, ax = tela("OS MODOS SÃO SENOS AMOSTRADOS")
selo(ax, 3.4, 3.05, "N CONTAS", TURQ, size=14)
corda(ax, modo(3, 1), cont=lambda s: AMP * np.sin(np.pi * s))
for xx, ang, val in zip(np.linspace(SX0, SX1, 5)[1:-1], ("45°", "90°", "135°"), ("0,71", "1", "0,71")):
    T(ax, xx, .35, "sen " + ang, ANG, size=15, ha="center"); T(ax, xx, -.05, val, X, size=15, ha="center")
for i, n in enumerate((2, 3)):
    corda(ax, modo(3, n, amp=.4), x0=-6.6, x1=-3.0, y=-1.4 - 1.2 * i, r=.09, amp_lbl=False, lw=1.5, cont=lambda s, n=n: .4 * np.sin(n * np.pi * s))
coluna(ax, [([("(1,\\sqrt{2},1)", X), ("\\propto", WH), ("(\\mathrm{sen}\\,45^{\\circ},\\ \\mathrm{sen}\\,90^{\\circ},\\ \\mathrm{sen}\\,135^{\\circ})", X)], 2.25),
            ([("(1,0,-1)", X), ("\\propto", WH), ("(\\mathrm{sen}\\,90^{\\circ},\\ \\mathrm{sen}\\,180^{\\circ},\\ \\mathrm{sen}\\,270^{\\circ})", X)], 1.5),
            ([("(1,-\\sqrt{2},1)", X), ("\\propto", WH), ("(\\mathrm{sen}\\,135^{\\circ},\\ \\mathrm{sen}\\,270^{\\circ},\\ \\mathrm{sen}\\,405^{\\circ})", X)], .75),
            ([("@PALPITE:  ", WH), ("A_j", X), ("=\\mathrm{sen}(j\\,", WH), (PH, ANG), (")", WH)], -.0),
            ([("c\\,", WH), ("A_j", X), ("-", WH), ("A_{j-1}", X), ("-", WH), ("A_{j+1}", X), ("=0", WH)], -.75)], size=21)
salvar(fig, "16_B3-1_senos_amostrados.jpg")

# ══════════ 17 B3-2 ══════════
fig, ax = tela("O SENO PASSA NO TESTE")
xx_ = np.linspace(-7, -1, 400); th_ = .42; jth = 1.55
ax.plot([-7, -1], [-1.0, -1.0], color=DIM, lw=1.2)
ax.plot(xx_, -1 + 1.2 * np.sin((xx_ + 7) / 6 * 2.6), color=X, lw=2.6)
for k_, (dd, lb) in enumerate(((-th_, "(j-1)φ"), (0, "jφ"), (th_, "(j+1)φ"))):
    ang = jth + dd; xp = -7 + ang / 2.6 * 6; yp = -1 + 1.2 * np.sin(ang)
    ax.plot([xp, xp], [-1, yp], color=X1 if dd else X, lw=2.2); ax.add_patch(Circle((xp, yp), .1, color=X, zorder=5))
    T(ax, xp, -1.55, lb, ANG, size=13, ha="center", bold=False, z=9)
    ax.add_patch(Rectangle((xp - .55, -1.75), 1.1, .4, fc="#071A22", ec="none", alpha=.9, zorder=8))
xs_ = -7 + jth / 2.6 * 6 + .35; hs_ = 2 * np.cos(th_) * 1.2 * np.sin(jth)
ax.plot([xs_, xs_], [-1, -1 + hs_], color=X1, lw=3, ls=(0, (4, 2)), zorder=4); T(ax, xs_ + .15, -1 + hs_ + .15, "SOMA DAS VIZINHAS", X1, size=11, ha="left", bold=False)
T(ax, -4.0, 2.3, "sen(jφ+φ) + sen(jφ−φ)  =  2 cos φ × sen(jφ)", WH, size=17, ha="center")
coluna(ax, [([("\\mathrm{sen}((j+1)", WH), (PH, ANG), (")+\\mathrm{sen}((j-1)", WH), (PH, ANG), (")=2\\,\\mathrm{sen}(j", WH), (PH, ANG), (")\\cos", WH), (PH, ANG)], 2.5),
            ([("c\\,\\mathrm{sen}(j", WH), (PH, ANG), (")-2\\,\\mathrm{sen}(j", WH), (PH, ANG), (")\\cos", WH), (PH, ANG), ("=0", WH)], 1.75),
            ([("c=2\\cos", WH), (PH, ANG)], 1.0),
            ([(W + "^2/" + W0 + "^2", VEL), ("=2-2\\cos", WH), (PH, ANG), ("=4\\,\\mathrm{sen}^2(", WH), (PH, ANG), ("/2)", WH)], .25),
            ([(W, VEL), ("=2", WH), (W0, VEL), ("\\,\\mathrm{sen}(", WH), (PH, ANG), ("/2)", WH)], -.5)], size=23)
moldura(ax, .45, .65, 3.0, 1.35, cor=TURQ)
salvar(fig, "17_B3-2_teste_seno.jpg")

# ══════════ 18 B3-3 ══════════
fig, ax = tela("AS PONTAS ESCOLHEM OS ÂNGULOS")
corda(ax, modo(3, 3))
for i, (n, lb) in enumerate(((4, "n = 4: TUDO ZERO"), (5, "n = 5: REPETE O 3 INVERTIDO"))):
    oy = -1.2 - 1.45 * i; x0, x1 = -6.6, -2.6
    ax.plot([x0, x1], [oy, oy], color=DIM, lw=1.1)
    for xx in (x0, x1): ax.plot([xx, xx], [oy - .5, oy + .5], color=STEEL, lw=3)
    s_ = np.linspace(0, 1, 400); ax.plot(x0 + (x1 - x0) * s_, oy + .5 * np.sin(n * np.pi * s_), color=X, lw=1.8, alpha=.8)
    for jj in (1, 2, 3):
        ax.add_patch(Circle((x0 + (x1 - x0) * jj / 4, oy + .5 * np.sin(n * np.pi * jj / 4)), .09, fc=CONTA, ec=MAS, lw=1.6, zorder=5))
    T(ax, x1 + .15, oy, lb, WH, size=14)
coluna(ax, [([("y_0=\\mathrm{sen}(0)=0", X), ("@  ✓", TURQ)], 2.5),
            ([("y_{N+1}=\\mathrm{sen}((N+1)\\,", X), (PH, ANG), (")=0", X)], 1.75),
            ([(PH + "_n", ANG), ("=n\\,\\pi/(N+1)", WH)], 1.0),
            ([("n=1,\\,2,\\,\\ldots,\\,N", WH)], .25)], size=25)
chave_h(ax, .7, 3.6, -.25, TURQ, cima=False); T(ax, 2.15, -.65, "N CONTAS, N MODOS", TURQ, size=16, ha="center")
salvar(fig, "18_B3-3_pontas.jpg")

# ══════════ 19 B3-4 ══════════
fig, ax = tela("A FÓRMULA DE TODOS OS MODOS E O TETO")
corda(ax, modo(10, 10, amp=.5))
painel_wn(ax); arco(ax, 3, 4, cor=VEL, alpha=.45); arco(ax, 10, 4, cor=VEL)
T(ax, -6.85, -1.8, "N = 3", VEL, size=13, alpha=.6); T(ax, -3.0, -1.72, "N = 10", VEL, size=13, ha="center")
ax.plot([-7, -1], [-3 + 1, -3 + 1], color=WH, lw=1.2, ls=(0, (4, 3))); M(ax, -.85, -2.12, [("2", WH), (W0, VEL), ("=8", WH)], size=15)
coluna(ax, [([(W + "_n", VEL), ("=2", WH), (W0, VEL), ("\\,\\mathrm{sen}\\left(\\frac{n\\pi}{2(N+1)}\\right)", WH)], 2.4),
            ([("N=3:\\ ", WH), ("3{,}06\\ \\cdot\\ 5{,}66\\ \\cdot\\ 7{,}39\\ \\mathrm{rad/s}", WH)], 1.35),
            ([(W + "_n", VEL), ("<2", WH), (W0, VEL)], .6),
            ([("@n = N: VIZINHAS EM OPOSIÇÃO", WH)], -.6)], size=25)
chave_h(ax, .65, 2.45, .2, WH, cima=False); T(ax, 1.55, -.18, "TETO", WH, size=14, ha="center")
moldura(ax, .45, 1.95, 3.5, 3.05, cor=TURQ)
salvar(fig, "19_B3-4_formula_teto.jpg")

# ══════════ 20 B4-1 ══════════
fig, ax = tela("ENCHER A CORDA DE CONTAS")
corda(ax, modo(47, 1, amp=.6))
T(ax, -.4, 2.6, "N = 47", WH, size=15); T(ax, -.4, 2.25, "a = 2,1 cm", GEO, size=13, bold=False); T(ax, -.4, 1.95, "m = 42 g", MAS, size=13, bold=False)
painel_wn(ax)
for N_, al in ((3, .3), (7, .45), (15, .65), (47, 1)): arco(ax, N_, N_ + 1.0, alpha=al, rot=None, pts=(N_ == 47))
reta(ax); M(ax, -2.6, -.65, [(W, VEL), ("=n\\pi", WH), ("v", VEL), ("/", WH), ("L", GEO)], size=16)
coluna(ax, [([("a", GEO), ("=", WH), ("L", GEO), ("/(N+1)\\quad", WH), ("m", MAS), ("=", WH), ("\\mu", MAS), ("a", GEO)], 2.5),
            ([("m", MAS), ("a", GEO), ("=", WH), ("\\mu", MAS), ("a^2", GEO), ("=", WH), ("\\mu", MAS), ("L^2", GEO), ("/(N+1)^2", WH)], 1.75),
            ([(W0, VEL), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("m", MAS), ("a", GEO), ("R>", WH), ("=(N+1)", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS), ("L^2", GEO), ("R>", WH), ("=(N+1)\\cdot 1{,}0\\ \\mathrm{rad/s}", WH)], 1.0)], size=21)
M(ax, COLX, .1, [(W + "_1", VEL), ("@ (rad/s):", GEO)], size=20)
for k_, (N_, v_) in enumerate(((3, "3{,}06"), (7, "3{,}12"), (15, "3{,}137"), (47, "3{,}141"))):
    xk = 3.0 + 1.25 * k_
    M(ax, xk, .1, [(v_, WH)], size=22, ha="center"); T(ax, xk, -.45, f"N = {N_}", DIM, size=13, ha="center", bold=False)
ax.add_patch(Circle((-7 + .5, -3 + wn(1, 47, 48.0) / 8), .16, fill=False, ec=TURQ, lw=1.6, zorder=6)); T(ax, -6.95, -2.3, "ω₁", VEL, size=13, bold=False)
M(ax, COLX, -1.2, [("\\rightarrow\\ ", WH), ("\\pi", VEL), ("=3{,}1416", WH)], size=24)
salvar(fig, "20_B4-1_encher.jpg")

# ══════════ 21 B4-2 ══════════
fig, ax = tela("A CONTA DO LIMITE")
corda(ax, modo(47, 2, amp=.6), cont=lambda s: .6 * np.sin(2 * np.pi * s))
painel_wn(ax); arco(ax, 47, 48.0); reta(ax)
coluna(ax, [([("n\\ll N:\\ \\mathrm{sen}\\,u\\approx u", WH), ("@   u EM RADIANOS", GEO)], 2.5),
            ([(W + "_n", VEL), ("\\approx 2", WH), (W0, VEL), ("\\cdot\\frac{n\\pi}{2(N+1)}=", WH), (W0, VEL), ("a", GEO), ("\\cdot n\\pi/", WH), ("L", GEO)], 1.75),
            ([(W0, VEL), ("a", GEO), ("=", WH), ("<R", WH), ("F_T", FC), ("a", GEO), ("/", WH), ("m", MAS), ("R>", WH), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS), ("R>", WH)], 1.0),
            ([(W + "_n", VEL), ("=\\frac{n\\pi}{L}", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS), ("R>", WH)], .1),
            ([("\\mathrm{sen}(j\\,", WH), (PH + "_n", ANG), (")=\\mathrm{sen}(n\\pi", WH), ("x_j", X), ("/", WH), ("L", GEO), (")", WH)], -.8)], size=24)
moldura(ax, .45, -.35, 4.3, .65, cor=TURQ)
salvar(fig, "21_B4-2_limite.jpg")

# ══════════ 22 B4-3 ══════════
fig, ax = tela("A FÓRMULA DO ENSINO MÉDIO, DEDUZIDA")
cartao_em(ax, -7.2, 3.2, CARD, escala=1.0, ok=[0, 1, 2])
# contrabaixo (traço simples, menor; base acima de y = −3,3)
cx, cy, sc = -5.2, -2.0, .8
ax.add_patch(Ellipse((cx, cy - .55 * sc), 1.7 * sc, 1.45 * sc, fill=False, ec=WH, lw=2))
ax.add_patch(Ellipse((cx, cy + .55 * sc), 1.3 * sc, 1.05 * sc, fill=False, ec=WH, lw=2))
ax.add_patch(Rectangle((cx - .09, cy + 1.05 * sc), .18, 1.9 * sc, fill=False, ec=WH, lw=2))
ax.add_patch(Circle((cx, cy + 3.05 * sc), .12, fill=False, ec=WH, lw=2))
ax.plot([cx - .2, cx + .2], [cy - .95 * sc] * 2, color=WH, lw=2)
ax.plot([cx, cx], [cy - .95 * sc, cy + 2.95 * sc], color=GEO, lw=1.3)
T(ax, cx - .35, cy + 3.3 * sc, "L = 5,00 m", GEO, size=15, ha="right")
ax.plot([cx + .09, cx + 1.2], [cy + 2.4 * sc, cy + .95], color=DIM, lw=.9, ls=(0, (3, 3)))
M(ax, cx + 1.25, cy + .85, [("\\mu", MAS), ("=40{,}0\\ \\mathrm{g/m}", WH)], size=17)
M(ax, cx + 1.25, cy + .3, [("F_T", FC), ("=1.600\\ \\mathrm{N}", WH)], size=17)
coluna(ax, [([("f_n", VEL), ("=", WH), ("\\dfrac{\\omega_n}{2\\pi}", VEL), ("=", WH), ("\\dfrac{n}{2L}", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS), ("R>", WH)], 2.5),
            ([("v", VEL), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS), ("R>", WH), ("\\ \\rightarrow\\ ", WH), ("f_n", VEL), ("=", WH), ("\\dfrac{n\\,v}{2L}", VEL), ("@  ✓ ✓", TURQ)], 1.6),
            ([("\\lambda_n", LIMA), ("=", WH), ("\\dfrac{v}{f_n}", VEL), ("=", WH), ("\\dfrac{2L}{n}", WH), ("@  ✓", TURQ)], .7),
            ([("\\mu", MAS), ("=40{,}0\\ \\mathrm{g/m}=0{,}0400\\ \\mathrm{kg/m}", WH)], -.1),
            ([("v", VEL), ("=", WH), ("<R", WH), ("1600/0{,}0400", WH), ("R>", WH), ("=", WH), ("<R", WH), ("40000", WH), ("R>", WH), ("=200\\ \\mathrm{m/s}", WH)], -.8),
            ([("f_1", VEL), ("=", WH), ("\\dfrac{200}{2\\cdot 5{,}00}", WH), ("=20{,}0\\ \\mathrm{Hz}", WH)], -1.6),
            ([("f_2", VEL), ("=40{,}0\\ \\mathrm{Hz}\\quad", WH), ("f_3", VEL), ("=60{,}0\\ \\mathrm{Hz}", WH)], -2.4)], size=23)
salvar(fig, "22_B4-3_ponte.jpg")

# ══════════ 23 B4-4 ══════════
fig, ax = tela("O QUE A CORDA GANHA, O QUE A CADEIA GUARDA")
painel_wn(ax, oy=-3.0); arco(ax, 47, 48.0); reta(ax)
T(ax, -1.0, .12, "↑ TETO: 96 rad/s, FORA DO GRÁFICO", GEO, size=12, ha="center", bold=False)
ax.add_patch(FancyBboxPatch((-7.2, .8), 3.1, 1.85, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=GEO, lw=1.2))
T(ax, -5.65, 2.4, "CORDA DE AÇO, 65 cm", WH, size=14, ha="center")
for i in range(26): ax.add_patch(Circle((-6.9 + i * .1, 1.75), .035, color=WH, alpha=.85))
T(ax, -5.65, 1.1, "≈ 2,6 BILHÕES DE ÁTOMOS", GEO, size=12, ha="center")
ax.add_patch(FancyBboxPatch((-3.8, .8), 3.1, 1.85, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=GEO, lw=1.2))
T(ax, -2.25, 2.4, "CRISTAL", WH, size=14, ha="center")
for i in range(5):
    for jj in range(3):
        xx, yy = -3.3 + i * .5, 1.45 + jj * .27
        ax.add_patch(Circle((xx, yy), .06, color=WH, zorder=5))
        if i < 4: mola(ax, xx, xx + .5, yy, n=3, amp=.04, lw=.8)
M(ax, -2.25, .95, [("f_{\\mathrm{máx}}", VEL), ("\\approx 5\\times10^{12}\\ \\mathrm{Hz}", WH)], size=15, ha="center")
selo(ax, -4.0, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", GEO, size=14)
coluna(ax, [([("@ERRO DO 1º MODO ≈ ", WH), ("\\dfrac{\\pi^2}{24(N+1)^2}", WH)], 2.25),
            ([("@CORDA: INFINITOS MODOS, ESCADA EXATA, SEM TETO", WH)], .5),
            ([("@CRISTAL: CADEIA DE ÁTOMOS COM TETO", WH)], -.25),
            ([("@A CORDA É A CADEIA VISTA DE LONGE", TURQ)], -1.25)], size=22)
M(ax, COLX + .3, 1.55, [("@N = 3: 2,6 %     N = 47: 0,02 %", GEO)], size=15)
M(ax, COLX + .3, 1.12, [("\\mathrm{sen}\\,u\\approx u-u^3/6\\ \\rightarrow\\ \\mathrm{erro}\\approx u^2/6", GEO)], size=15)
moldura(ax, .45, -1.65, 6.3, -.85, cor=TURQ)
slot(ax, ok=[0, 1, 2])
salvar(fig, "23_B4-4_corda_cristal.jpg")

# ══════════ 24 S1 ══════════
fig, ax = tela("SÍNTESE")
coluna(ax, [([("@MODO NORMAL = AUTOVETOR:  ", WH), ("\\mathbf{K}", KM), ("\\mathbf{v}", X), ("=", WH), (W + "^2", VEL), ("\\mathbf{M}", MAS), ("\\mathbf{v}", X)], 2.4),
            ([("@N CONTAS: SENOS AMOSTRADOS,  ", WH), (W + "_n", VEL), ("=2", WH), (W0, VEL), ("\\,\\mathrm{sen}(n\\pi/2(N+1))", WH)], .75),
            ([("@QUANDO ", WH), ("\\lambda", LIMA), ("\\gg", WH), ("a", GEO), ("@:  ", WH), ("f_n", VEL), ("=n\\,", WH), ("v", VEL), ("/\\,2", WH), ("L", GEO)], -.9)], x=-4.6, size=25)
OXs, OYs = -6.2, 2.4
ax.plot([OXs - .4, OXs + .4], [OYs, OYs], color=DIM, lw=1); ax.plot([OXs, OXs], [OYs - .4, OYs + .4], color=DIM, lw=1); ax.plot([OXs - .35, OXs + .35], [OYs - .35, OYs + .35], color=X, lw=2); ax.plot([OXs - .35, OXs + .35], [OYs + .35, OYs - .35], color=X, lw=2)
corda(ax, modo(3, 1, amp=.3), x0=-6.9, x1=-5.3, y=.75, r=.07, amp_lbl=False, lw=1.2, cont=lambda s: .3 * np.sin(np.pi * s))
corda(ax, modo(20, 1, amp=.3), x0=-6.9, x1=-5.3, y=-.9, r=.05, amp_lbl=False, lw=1.2, cont=lambda s: .3 * np.sin(np.pi * s))
T(ax, 0, -2.5, "QUANTAS CONTAS FAZEM UMA CORDA? TANTAS QUE A ONDULAÇÃO NÃO ENXERGA O ESPAÇO ENTRE ELAS", GEO, size=19, ha="center")
salvar(fig, "24_S1_sintese.jpg")

# ══════════ 25 S2 ══════════
fig, ax = tela(None)
T(ax, 0, 3.05, "PRÓXIMO VÍDEO · EXERCÍCIOS DO MÓDULO", TURQ, size=20, ha="center")
def rhsN(t, s, N=47, w0=48.0):
    y = s[:N]; yy = np.r_[0, y, 0]; return np.r_[s[N:], w0 ** 2 * (yy[2:] - 2 * yy[1:-1] + yy[:-2])]
y0 = np.zeros(94); jj = np.arange(1, 48); y0[:47] = .7 * np.exp(-((jj - 8) / 2.5) ** 2)
so = solve_ivp(rhsN, (0, .35), y0, t_eval=[.35], rtol=1e-8)
corda(ax, so.y[:47, -1] * 1.0, x0=-6.5, x1=6.5, y=.9, amp_lbl=False)
T(ax, 0, -.75, "E COM 4 CONTAS?", WH, size=30, ha="center")
M(ax, 0, -1.7, [("@QUAL É O ", WH), (W + "_1", VEL), ("@ DO MODO MAIS GRAVE?", WH)], size=28, ha="center")
T(ax, 0, -2.9, "RESPONDA NOS COMENTÁRIOS", TURQ, size=22, ha="center")
salvar(fig, "25_S2_cta.jpg")

# ── folha de contato ──
fs = sorted(f for f in OUT.glob("[0-9][0-9]_*.jpg") if not f.name.startswith("00_"))
if fs and not SO:
    th = [Image.open(f).resize((480, 270)) for f in fs]; cols = 5; rows = (len(th) + cols - 1) // cols
    folha = Image.new("RGB", (cols * 480, rows * 270), "#05121A")
    for i, im in enumerate(th): folha.paste(im, ((i % cols) * 480, (i // cols) * 270))
    folha.save(OUT / "00_folha_contato_v3.jpg", quality=90); print("ok folha")
