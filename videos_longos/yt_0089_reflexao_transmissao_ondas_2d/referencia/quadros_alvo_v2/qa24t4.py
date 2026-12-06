"""Quadros-alvo v1 do yt_0089 · FÍSICA II · EP. 17 · Reflexão, transmissão e ondas em 2D.
Amostra em matplotlib (posição, tamanho, cor) em unidades do Manim (1 u = 120 px, origem no centro).
Curvas pelas fórmulas exatas da proposta §(c) (verifica_24t4.py, 76/76).
Os quadros 13 e 18 (cuba vista com câmera baixa) são AMOSTRA em mplot3d do que o Three.js faz; 14 e 19 são a vista de cima.
Uso: python3 qa24t4.py <pasta_saida> [prefixo ...]"""
import sys
from pathlib import Path
exec(open(Path(__file__).resolve().parent / "base24.py").read())
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from matplotlib.patches import Wedge
from matplotlib.colors import LinearSegmentedColormap
LIMA = "#B4F05A"; CONTA = "#2A3442"; CIANO = "#35D9FF"; ZC = "#FFB3D1"
W = "\\omega"; LA = "\\lambda"; MU = "\\mu"; D = "\\partial "; TH = "\\theta"; RH = "\\rho"; TA = "\\tau"


def coluna(ax, linhas, x=COLX, size=27):
    for parts, y in linhas:
        M(ax, x, y - .12, parts, size=size)


def topo(ax, txt, size=24, cor=WH): T(ax, 0, 3.05, txt, cor, size=size, ha="center")
def leg(ax, x, y, txt, size=11): T(ax, x, y, txt, GEO, size=size, bold=False, alpha=.85)


def pilula(t): t.set_bbox(dict(boxstyle="round,pad=.3", fc="#06161F", ec="none", alpha=.88)); return t


CARD = [[("@PONTA PRESA: VOLTA INVERTIDO", WH)], [("@PONTA SOLTA: VOLTA DE PÉ", WH)],
        [("@MUDOU DE MEIO: ", WH), ("f", VEL), ("@ FICA, ", WH), (LA, LIMA), ("@ MUDA", WH)]]


def slot(ax, ok=None, x=4.3, y=-1.5):
    cartao_em(ax, x, y, CARD, escala=.8, ok=ok)


# ── bancada ──
FT = 2.0; MU1 = 2.0; V1 = 1.0; Z1 = 2.0; F0 = .50; A0 = .050; W0 = np.pi; K1 = np.pi
CORDAS = {"bancada": dict(lw=2.0, r=.085, eb=1.2), "pesada": dict(lw=3.6, r=.11, eb=2.0), "leve": dict(lw=1.0, r=.06, eb=1.0)}


def gauss(u, larg=.35): return np.exp(-(u / larg) ** 2)


def corda(ax, x0, x1, yc, sx, sy, yfun, xm0, xm1, tipo="bancada", passo=1 / 6, z=4, contas=True):
    """desenha um trecho de corda: metros [xm0, xm1] → tela x = x0 + sx*(xm − xm0)."""
    c = CORDAS[tipo]; xm = np.linspace(xm0, xm1, 900)
    ax.plot(x0 + sx * (xm - xm0), yc + sy * yfun(xm), color=STEEL, lw=c["lw"], zorder=z, solid_capstyle="round")
    if contas:
        for xc in np.arange(xm0, xm1 + 1e-9, passo):
            ax.add_patch(Circle((x0 + sx * (xc - xm0), yc + sy * yfun(np.array([xc]))[0]), c["r"], fc=CONTA, ec=MAS, lw=c["eb"], zorder=z + 1))


def no_emenda(ax, x, y, lbl=True):
    ax.add_patch(Circle((x, y), .07, fc=GEO, ec=GEO, zorder=7))
    if lbl:
        T(ax, x, y - .55, "EMENDA", GEO, size=11, ha="center", bold=False, alpha=.9)


def pulso_emenda(xm, t, Z2, v2, A=A0, larg=.35, lado=None):
    """pulso gaussiano que chega à emenda (x = 0) em t = 0. Retorna y nos pontos xm (metros)."""
    rho = (Z1 - Z2) / (Z1 + Z2); tau = 2 * Z1 / (Z1 + Z2)
    y = np.where(xm < 0, A * gauss(xm - V1 * t, larg) + rho * A * gauss(-xm - V1 * t, larg),
                 tau * A * gauss((V1 / v2) * xm - V1 * t, larg))
    return y


def harm_emenda(xm, t, Z2, v2, A=A0):
    rho = (Z1 - Z2) / (Z1 + Z2); tau = 2 * Z1 / (Z1 + Z2); k2 = W0 / v2
    return np.where(xm < 0, A * (np.cos(K1 * xm - W0 * t) + rho * np.cos(K1 * xm + W0 * t)), tau * A * np.cos(k2 * xm - W0 * t))


# ════════════════════ 01 H1 ════════════════════
fig, ax = tela(None)
SX, SY, YC = 1 / .35, 22.9, .1          # 1 u = 0,35 m ; deslocamento 8× (5,0 cm → 1,14 u)
tf = .70
yl = lambda xm: pulso_emenda(xm, tf, 1.0, 2.0)
corda(ax, -6.5, 0, YC, SX, SY, yl, -6.5 / SX, 0, "bancada", passo=.1)
corda(ax, 0, 6.5, YC, SX, SY, yl, 0, 6.5 / SX, "leve", passo=.1)
no_emenda(ax, 0, YC)
M(ax, -3.6, YC + 2.2, [(MU + "=2{,}0\\ \\mathrm{kg/m}", MAS)], size=20, ha="center")
M(ax, 3.6, YC + 2.2, [(MU + "=0{,}50\\ \\mathrm{kg/m}", MAS)], size=20, ha="center")
seta(ax, -6.5, YC, -.9, 0, FC, lw=2.4, hw=.2, hl=.4); M(ax, -6.95, YC - .55, [("F_T=2{,}0\\,\\mathrm{N}", FC)], size=18, ha="center")
seta(ax, 6.5, YC, .9, 0, FC, lw=2.4, hw=.2, hl=.4); M(ax, 6.95, YC - .55, [("F_T=2{,}0\\,\\mathrm{N}", FC)], size=18, ha="center")
xr, xt = -.70 * SX, 1.40 * SX
for xp, hp, cor, lb, dx_, ha_ in ((xr, SY * A0 / 3, X1, "1{,}7\\ \\mathrm{cm}", 0, "center"), (xt, SY * A0 * 4 / 3, X2, "6{,}7\\ \\mathrm{cm}", .2, "left")):
    ax.plot([xp - 1.1, xp + 1.1], [YC, YC], color=GEO, lw=1, ls=(0, (3, 3)), alpha=.6, zorder=3)
    seta(ax, xp, YC + hp / 2, 0, hp / 2 - .1, cor, lw=1.6, hw=.1, hl=.1); seta(ax, xp, YC + hp / 2, 0, -hp / 2 + .02, cor, lw=1.6, hw=.1, hl=.1)
    if dx_: M(ax, xp + dx_, YC + hp / 2 - .1, [(lb, cor)], size=18, ha=ha_)
    else: M(ax, xp, YC + hp + .3, [(lb, cor)], size=18, ha=ha_)
seta(ax, xr + .5, YC - .55, -1.0, 0, VEL, lw=2, hw=.18, hl=.35); M(ax, xr - .65, YC - .7, [("1{,}0\\ \\mathrm{m/s}", VEL)], size=16, ha="right")
seta(ax, xt - .8, YC - .55, 1.6, 0, VEL, lw=2, hw=.18, hl=.35); M(ax, xt + 1.0, YC - .7, [("2{,}0\\ \\mathrm{m/s}", VEL)], size=16)
leg(ax, -6.5, -1.45, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 8×")
M(ax, 0, -2.52, [("@ENTROU 5,0 cm E SAIU 6,7 cm?", WH)], size=30, ha="center")   # H.3
salvar(fig, "01_H1_saiu_maior.jpg")

# ════════════════════ 02 A1 título ════════════════════
fig, ax = tela(None, wm=False)
ax.imshow(np.asarray(LOGO), extent=(-2.4, 2.4, 2.0, 2.0 + 4.8 * LOGO.height / LOGO.width), zorder=5)
T(ax, 0, .95, "FÍSICA II · EP. 17", TURQ, size=22, ha="center")
T(ax, 0, .1, "REFLEXÃO, TRANSMISSÃO E ONDAS EM 2D", WH, size=40, ha="center")
T(ax, 0, -.85, "NESTE VÍDEO: O QUE A ONDA FAZ QUANDO O MEIO MUDA", DIM, size=20, ha="center")
salvar(fig, "02_A1_titulo.jpg")

# ════════════════════ 03 A1 retomada ════════════════════
fig, ax = tela("RETOMADA: O QUE A GENTE JÁ TEM")
sx = 6 / 4.0; yp = lambda xm: .05 * gauss(xm - 2.15) - .03 * gauss(xm - 1.85, .3)
corda(ax, -7, -1, 1.5, sx, 15, yp, 0, 4.0)
xs = np.linspace(0, 4, 600)
ax.plot(-7 + sx * xs, 1.5 + 15 * .05 * gauss(xs - 2.15), color=X1, lw=1.6, ls=(0, (4, 3)), zorder=3)
ax.plot(-7 + sx * xs, 1.5 - 15 * .03 * gauss(xs - 1.85, .3), color=X2, lw=1.6, ls=(0, (4, 3)), zorder=3)
seta(ax, -7 + sx * 2.15 + .3, 2.55, .8, 0, VEL, lw=2, hw=.18, hl=.35); seta(ax, -7 + sx * 1.85 - .3, .7, -.8, 0, VEL, lw=2, hw=.18, hl=.35)
leg(ax, -7, .35, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×")
coluna(ax, [([("v", VEL), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), (MU, MAS), ("R>", WH)], LIN[0]),
            ([("y(x,t)", X), ("=", WH), ("f", X), ("(x-", WH), ("v", VEL), ("t)+", WH), ("g", X), ("(x+", WH), ("v", VEL), ("t)", WH)], LIN[1]),
            ([("F_T", FC), ("=2{,}0\\,\\mathrm{N}\\ \\cdot\\ ", WH), (MU + "_1", MAS), ("=2{,}0\\,\\mathrm{kg/m}\\ \\cdot\\ ", WH), ("v_1", VEL), ("=1{,}0\\,\\mathrm{m/s}", WH)], LIN[2])], size=25)
salvar(fig, "03_A1_retomada.jpg")

# ════════════════════ 04 R1 ════════════════════
fig, ax = tela("O QUE O ENSINO MÉDIO JÁ DIZ")
cartao_em(ax, .6, 2.0, CARD, escala=1.3)
yw = lambda xm: -.04 * gauss(xm - 2.4, .3)
corda(ax, -7, -2.5, 1.5, 1.5, 15, yw, 0, 3.0)
ax.add_patch(Rectangle((-2.5, .6), .14, 1.8, color=GEO, alpha=.8, zorder=4))
seta(ax, -7 + 1.5 * 2.4 - .3, .55, -.8, 0, VEL, lw=2, hw=.18, hl=.35)
salvar(fig, "04_R1_ensino_medio.jpg")

# ════════════════════ 05 B1-1 ════════════════════
fig, ax = tela("PONTA PRESA: A CORDA DE MENTIRA")
sx = 1.5; t5 = 1.0
yf = lambda xm: .05 * gauss(xm - t5) * 0 - .05 * gauss(-xm - t5)        # x em metros, parede em x = 0 (real: x < 0)
xm = np.linspace(-3, 0, 700)
corda(ax, -7, -2.5, 1.5, sx, 15, lambda u: .05 * gauss(u - t5) - .05 * gauss(-u - t5), -3, 0)
xf = np.linspace(0, 1.667, 300)
ax.plot(-2.5 + sx * xf, 1.5 + 15 * .05 * gauss(xf - t5), color=GEO, lw=1.6, ls=(0, (4, 3)), alpha=.6, zorder=3)
ax.plot(-2.5 + sx * xf, 1.5 + 0 * xf, color=GEO, lw=1, ls=(0, (2, 4)), alpha=.4, zorder=2)
ax.add_patch(Rectangle((-2.5, .55), .12, 1.9, color=GEO, alpha=.85, zorder=6))
for yy in np.arange(.6, 2.45, .2): ax.plot([-2.38, -2.22], [yy, yy + .12], color=GEO, lw=1, alpha=.7, zorder=6)
T(ax, -2.45, .3, "x = 0", GEO, size=13, ha="center", bold=False)
T(ax, -1.2, 2.6, "CORDA DE MENTIRA", GEO, size=12, ha="center", bold=False, alpha=.8)
seta(ax, -7 + sx * 2.0 - .3, .55, -.8, 0, VEL, lw=2, hw=.18, hl=.35)
leg(ax, -7, .1, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×")
coluna(ax, [([("@PONTA PRESA: ", WH), ("y", X), ("(0,t)=0", WH)], LIN[0]),
            ([("y", X), ("=", WH), ("f", X), ("(x-", WH), ("v", VEL), ("t)+", WH), ("g", X), ("(x+", WH), ("v", VEL), ("t)", WH)], LIN[1]),
            ([("y", X), ("(0,t)=", WH), ("f", X), ("(-", WH), ("v", VEL), ("t)+", WH), ("g", X), ("(", WH), ("v", VEL), ("t)=0", WH)], LIN[2]),
            ([("g", X), ("(", WH), ("v", VEL), ("t)=-", WH), ("f", X), ("(-", WH), ("v", VEL), ("t)", WH)], LIN[3]),
            ([("u=", WH), ("v", VEL), ("t:\\ \\ ", WH), ("g", X), ("(u)=-", WH), ("f", X), ("(-u)", WH)], LIN[4]),
            ([("y", X), ("=", WH), ("f", X), ("(x-", WH), ("v", VEL), ("t)-", WH), ("f", X), ("(-x-", WH), ("v", VEL), ("t)", WH)], LIN[5]),
            ([("@ESPELHADO E DE CABEÇA PARA BAIXO", WH)], LIN[6])], size=25)
slot(ax, ok=[0], x=-7.3, y=-1.75)
salvar(fig, "05_B1-1_corda_de_mentira.jpg")

# ════════════════════ 06 B1-2 ════════════════════
fig, ax = tela("PONTA SOLTA: O ANEL NA HASTE")
t6 = 0.0
ysol = lambda u: .05 * gauss(u - t6) + .05 * gauss(-u - t6)          # solução da ponta solta (x = 0 na haste)
corda(ax, -7, -2.5, 1.5, sx, 15, ysol, -3, 0)
xf = np.linspace(0, 1.667, 300)
ax.plot(-2.5 + sx * xf, 1.5 + 15 * ysol(-xf), color=GEO, lw=1.6, ls=(0, (4, 3)), alpha=.55, zorder=3)   # corda de mentira = espelho, contínua no anel
y_an = 1.5 + 15 * ysol(np.array([0.0]))[0]
ax.plot([-2.5, -2.5], [.3, 3.3], color=GEO, lw=3, zorder=5)
ax.add_patch(Circle((-2.5, y_an), .13, fill=False, ec=GEO, lw=2.2, zorder=7))
seta(ax, -2.65, y_an, -.9, 0, FC, lw=2.2, hw=.18, hl=.35); M(ax, -3.7, y_an + .2, [("F_T", FC)], size=19, ha="right")
ax.plot([-2.3, -.15], [y_an, y_an], color=GEO, lw=1, ls=(0, (2, 3)), alpha=.6, zorder=3)
seta(ax, -.35, 1.5 + (y_an - 1.5) / 2, 0, (y_an - 1.5) / 2 - .02, X, lw=1.6, hw=.1, hl=.1); seta(ax, -.35, 1.5 + (y_an - 1.5) / 2, 0, -(y_an - 1.5) / 2 + .02, X, lw=1.6, hw=.1, hl=.1)
M(ax, -.15, 1.5 + (y_an - 1.5) / 2 - .1, [("2A", X)], size=20)
T(ax, -1.25, .75, "CORDA DE MENTIRA", GEO, size=12, ha="center", bold=False, alpha=.8)
# zoom da tangente horizontal no anel
cz = (-1.65, -2.25); Rz = .9
ax.add_patch(Circle(cz, Rz, fc="#0A1E28", ec=GEO, lw=1.4, zorder=6, alpha=.95))
uz = np.linspace(-.75, 0, 80); ax.plot(cz[0] + uz, cz[1] - 1.1 * uz ** 2, color=STEEL, lw=2.4, zorder=7)
ax.plot([cz[0], cz[0]], [cz[1] - .75, cz[1] + .75], color=GEO, lw=2.2, zorder=7)
ax.add_patch(Circle(cz, .09, fill=False, ec=GEO, lw=1.8, zorder=8))
ax.plot([cz[0] - .55, cz[0] + .02], [cz[1], cz[1]], color=ANG, lw=2.0, zorder=8)
T(ax, cz[0], cz[1] - Rz - .25, "A CORDA CHEGA DEITADA", GEO, size=11, ha="center", bold=False)
leg(ax, -7, .1, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×")
coluna(ax, [([("@ANEL SEM MASSA: ", WH), ("F_y", FC), ("=0", WH)], LIN[0]),
            ([("F_y", FC), ("=-", WH), ("F_T", FC), (D + " ", WH), ("y", X), ("/" + D + "x\\,(0,t)=0", WH)], LIN[1]),
            ([("\\Rightarrow\\ " + D + " ", WH), ("y", X), ("/" + D + "x\\,(0,t)=0", WH)], LIN[2]),
            ([("f", X), ("'(-", WH), ("v", VEL), ("t)+", WH), ("g", X), ("'(", WH), ("v", VEL), ("t)=0", WH)], LIN[3]),
            ([("g", X), ("'(u)=-", WH), ("f", X), ("'(-u)", WH)], LIN[4]),
            ([("\\Rightarrow\\ ", WH), ("g", X), ("(u)=+", WH), ("f", X), ("(-u)", WH)], LIN[5]),
            ([("@ESPELHADO E DE PÉ", WH)], LIN[6])], size=25)
slot(ax, ok=[0, 1], x=-7.3, y=-1.75)
salvar(fig, "06_B1-2_anel_na_haste.jpg")

# ════════════════════ 07 B2-1 ════════════════════
fig, ax = tela("A EMENDA: DUAS CONDIÇÕES")
sx = 1.5; t7 = 2.2
yh = lambda u: harm_emenda(u, t7, 4.0, .5)
corda(ax, -7, -4, 1.5, sx, 15, yh, -2, 0, "bancada")
corda(ax, -4, -1, 1.5, sx, 15, yh, 0, 2, "pesada")
no_emenda(ax, -4, 1.5 + 15 * yh(np.array([0.0]))[0])
M(ax, -5.5, 2.75, [(MU + "_1=2{,}0\\ \\mathrm{kg/m}", MAS)], size=19, ha="center"); M(ax, -2.5, 2.75, [(MU + "_2=8{,}0\\ \\mathrm{kg/m}", MAS)], size=19, ha="center")
# zoom do nó
cz = (-4.0, -1.4); R = 1.1
ax.add_patch(Circle(cz, R, fc="#0A1E28", ec=GEO, lw=1.4, zorder=6, alpha=.95))
ang = np.deg2rad(18); dx, dy = np.cos(ang), np.sin(ang)
ax.plot([cz[0] - .95 * dx, cz[0]], [cz[1] - .95 * dy, cz[1]], color=STEEL, lw=2.0, zorder=7)
ax.plot([cz[0], cz[0] + .95 * dx], [cz[1], cz[1] + .95 * dy], color=STEEL, lw=3.6, zorder=7)
ax.add_patch(Circle(cz, .06, fc=GEO, zorder=8))
seta(ax, cz[0], cz[1], -.8 * dx, -.8 * dy, FC, lw=2, hw=.16, hl=.3, z=9); seta(ax, cz[0], cz[1], .8 * dx, .8 * dy, FC, lw=2, hw=.16, hl=.3, z=9)
ax.plot([cz[0] - .8 * dx] * 2, [cz[1] - .8 * dy, cz[1]], color=FC, lw=1.4, ls=(0, (3, 2)), zorder=8); ax.plot([cz[0] + .8 * dx] * 2, [cz[1], cz[1] + .8 * dy], color=FC, lw=1.4, ls=(0, (3, 2)), zorder=8)
M(ax, cz[0] - .95, cz[1] - .05, [("F_T", FC)], size=16, ha="right"); M(ax, cz[0] + .95, cz[1] + .3, [("F_T", FC)], size=16)
leg(ax, -7, .2, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×")
coluna(ax, [([("@x = 0: A EMENDA", WH)], LIN[0]),
            ([("@1) NÃO RASGA: ", WH), ("y_1", X), ("(0,t)=", WH), ("y_2", X), ("(0,t)", WH)], LIN[1]),
            ([("@2) NÓ SEM MASSA:", WH)], LIN[2]),
            ([("-", WH), ("F_T", FC), (D, WH), ("y_1", X), ("/" + D + "x+", WH), ("F_T", FC), (D, WH), ("y_2", X), ("/" + D + "x=0", WH)], LIN[3]),
            ([(D, WH), ("y_1", X), ("/" + D + "x\\,(0,t)=" + D, WH), ("y_2", X), ("/" + D + "x\\,(0,t)", WH)], LIN[4]),
            ([("@CORDA INTEIRA E SEM BICO NA EMENDA", WH)], LIN[5])], size=25)
salvar(fig, "07_B2-1_emenda_duas_condicoes.jpg")

# ════════════════════ 08 B2-2 ════════════════════
fig, ax = tela("IMPEDÂNCIA: QUANTO A CORDA EMPURRA DE VOLTA")
t8 = 3.3; yg = lambda u: A0 * np.where(u <= V1 * t8, np.sin(W0 * (t8 - u / V1)), 0)     # frente em u = v t, y = 0 ali (sem degrau)
XM = -6.4
corda(ax, XM, -1, 1.5, 1.5, 15, yg, 0, 3.6)
my = 1.5 + 15 * yg(np.array([0.0]))[0]
ax.add_patch(FancyBboxPatch((XM - .45, my - .22), .45, .44, boxstyle="round,pad=0,rounding_size=.12", fc="#13303C", ec=GEO, lw=1.6, zorder=6))
vyv = A0 * W0 * np.cos(W0 * t8)
seta(ax, XM - .62, my, 0, 5 * vyv, VEL, lw=2.4, hw=.18, hl=.32); seta(ax, XM - .9, my, 0, 5 * vyv, FC, lw=2.4, hw=.18, hl=.32)
M(ax, XM - 1.0, my + 5 * vyv + (.25 if vyv > 0 else -.35), [("F_{\\mathrm{mão}}", FC)], size=17, ha="right"); M(ax, XM - .5, my + 5 * vyv + (.25 if vyv > 0 else -.35), [("v_y", VEL)], size=17)
eixos(ax, -7, -2, 6.0, h=1.0, rot="t", roty=(("F_{\\mathrm{mão}}", FC), ("\\ \\ \\ v_y", VEL)))
tt = np.linspace(0, t8, 400); ax.plot(-7 + tt, -2 + .9 * np.cos(W0 * tt), color=VEL, lw=4, zorder=4)
ax.plot(-7 + tt, -2 + .9 * np.cos(W0 * tt), color=FC, lw=1.6, ls=(0, (4, 3)), zorder=5)
for i in range(1, 6): T(ax, -7 + i, -2.25, str(i), DIM, size=13, ha="center", bold=False)
leg(ax, -3.2, -.75, "IGUAL A UM AMORTECEDOR: F ∝ v", size=13)
coluna(ax, [([("F_{\\mathrm{mão}}", FC), ("=-", WH), ("F_T", FC), (D, WH), ("y", X), ("/" + D + "x\\,(0,t)", WH)], LIN[0]),
            ([("y", X), ("=", WH), ("f", X), ("(x-", WH), ("v", VEL), ("t):\\ " + D, WH), ("y/" + D + "t", VEL), ("=-", WH), ("v", VEL), ("f", X), ("'\\ \\cdot\\ " + D, WH), ("y", X), ("/" + D + "x=", WH), ("f", X), ("'", WH)], LIN[1]),
            ([(D, WH), ("y", X), ("/" + D + "x=-(1/", WH), ("v", VEL), (")\\," + D, WH), ("y/" + D + "t", VEL)], LIN[2]),
            ([("F_{\\mathrm{mão}}", FC), ("=(", WH), ("F_T", FC), ("/", WH), ("v", VEL), (")\\,", WH), ("v_y", VEL), ("=", WH), ("Z", ZC), ("v_y", VEL)], LIN[3]),
            ([("Z", ZC), ("=", WH), ("F_T", FC), ("/", WH), ("v", VEL), ("=", WH), ("F_T", FC), ("/", WH), ("<R", WH), ("F_T", FC), ("/", WH), (MU, MAS), ("R>", WH), ("=", WH), ("<R", WH), ("F_T", FC), (MU, MAS), ("R>", WH)], LIN[4]),
            ([("[", WH), ("Z", ZC), ("]=\\mathrm{N/(m/s)=kg/s}", WH)], LIN[5]),
            ([("Z_1", ZC), ("=\\sqrt{2{,}0\\cdot2{,}0}=2{,}0\\,\\mathrm{kg/s}", WH)], LIN[6]),
            ([("Z_2", ZC), ("=\\sqrt{2{,}0\\cdot8{,}0}=4{,}0\\,\\mathrm{kg/s}", WH)], LIN[7])], size=24)
salvar(fig, "08_B2-2_impedancia.jpg")

# ════════════════════ 09 B2-3 ════════════════════
fig, ax = tela("A FREQUÊNCIA FICA, O COMPRIMENTO DE ONDA MUDA")
t9 = 4.0; yh = lambda u: harm_emenda(u, t9, 4.0, .5)
corda(ax, -7, -4, 1.5, 1.5, 15, yh, -2, 0, "bancada"); corda(ax, -4, -1, 1.5, 1.5, 15, yh, 0, 2, "pesada")
y0 = 1.5 + 15 * yh(np.array([0.0]))[0]; no_emenda(ax, -4, y0, lbl=False); ax.add_patch(Circle((-4, y0), .2, fill=False, ec=ANG, lw=2, zorder=7))
chave_h(ax, -7, -4, 2.85, LIMA, lbl_parts=[(LA + "_1=2{,}0\\ \\mathrm{m}", LIMA)], size=19)
chave_h(ax, -4, -2.5, 2.85, LIMA, lbl_parts=[(LA + "_2=1{,}0\\ \\mathrm{m}", LIMA)], size=19)
leg(ax, -7.6, 3.35 - 3.0, "← VEM DA MÃO, 0,50 Hz", size=12)
leg(ax, -7, .1, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×")
coluna(ax, [([("@O NÓ SOBE E DESCE COM UM SÓ ", WH), (W, VEL)], LIN[0]),
            ([(W + "_1", VEL), ("=", WH), (W + "_2", VEL), ("=", WH), (W, VEL), ("=\\pi\\ \\mathrm{rad/s}", WH)], LIN[1]),
            ([("v_2", VEL), ("=\\sqrt{2{,}0/8{,}0}=\\sqrt{0{,}25}=0{,}50\\ \\mathrm{m/s}", WH)], LIN[2]),
            ([(LA + "_2", LIMA), ("=", WH), ("v_2", VEL), ("/", WH), ("f", VEL), ("=0{,}50/0{,}50=1{,}0\\,\\mathrm{m}", WH)], LIN[3]),
            ([(LA + "_1", LIMA), ("=2{,}0\\ \\mathrm{m}", WH)], LIN[4]),
            ([("k", LIMA), ("=", WH), (W, VEL), ("/", WH), ("v", VEL), (":\\ ", WH), ("k_1", LIMA), ("=\\pi\\ \\mathrm{rad/m}\\ \\cdot\\ ", WH), ("k_2", LIMA), ("=2\\pi\\ \\mathrm{rad/m}", WH)], LIN[5])], size=24)
slot(ax, ok=[0, 1, 2], x=-7.3, y=-1.75)
salvar(fig, "09_B2-3_frequencia_fica.jpg")

# ════════════════════ 10 B2-4 ════════════════════
fig, ax = tela("QUANTO VOLTA, QUANTO PASSA")
t10 = 4.0; yh = lambda u: harm_emenda(u, t10, 4.0, .5)
corda(ax, -7, -4, 1.5, 1.5, 15, yh, -2, 0, "bancada"); corda(ax, -4, -1, 1.5, 1.5, 15, yh, 0, 2, "pesada"); no_emenda(ax, -4, 1.5 + 15 * yh(np.array([0.0]))[0])
xl = np.linspace(-2, 0, 300); xr2 = np.linspace(0, 2, 300)
ax.plot(-4 + 1.5 * xl, 1.5 + 15 * A0 * np.cos(K1 * xl - W0 * t10), color=X, lw=1.4, ls=(0, (4, 3)), zorder=3)
ax.plot(-4 + 1.5 * xl, 1.5 - 15 * A0 / 3 * np.cos(K1 * xl + W0 * t10), color=X1, lw=1.4, ls=(0, (4, 3)), zorder=3)
ax.plot(-4 + 1.5 * xr2, 1.5 + 15 * A0 * 2 / 3 * np.cos(2 * np.pi * xr2 - W0 * t10), color=X2, lw=1.4, ls=(0, (4, 3)), zorder=3)
M(ax, -6.6, 2.65, [("y_i", X), ("\\ \\ ", WH), ("y_r", X1)], size=19); M(ax, -2.0, 2.65, [("y_t", X2)], size=19)
leg(ax, -7, .1, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×")
L4 = [2.5, 1.75, 1.0, .1, -.75]
coluna(ax, [([("\\times\\,", WH), ("F_T", FC), ("/", WH), (W, VEL), (":\\ \\ ", WH), ("Z_1", ZC), ("(", WH), ("A_i", X), ("-", WH), ("A_r", X1), (")=", WH), ("Z_2", ZC), ("A_t", X2)], L4[0]),
            ([("Z_1", ZC), ("A_i", X), ("-", WH), ("Z_1", ZC), ("A_r", X1), ("=", WH), ("Z_2", ZC), ("A_i", X), ("+", WH), ("Z_2", ZC), ("A_r", X1)], L4[1]),
            ([("A_i", X), ("(", WH), ("Z_1", ZC), ("-", WH), ("Z_2", ZC), (")=", WH), ("A_r", X1), ("(", WH), ("Z_1", ZC), ("+", WH), ("Z_2", ZC), (")", WH)], L4[2]),
            ([(RH, WH), ("=", WH), ("A_r", X1), ("/", WH), ("A_i", X), ("=(", WH), ("Z_1", ZC), ("-", WH), ("Z_2", ZC), (")/(", WH), ("Z_1", ZC), ("+", WH), ("Z_2", ZC), (")", WH)], L4[3]),
            ([(TA, WH), ("=", WH), ("A_t", X2), ("/", WH), ("A_i", X), ("=1+" + RH + "=2", WH), ("Z_1", ZC), ("/(", WH), ("Z_1", ZC), ("+", WH), ("Z_2", ZC), (")", WH)], L4[4])], size=25)
moldura(ax, .4, L4[4] - .5, 7.45, L4[3] + .42)
salvar(fig, "10_B2-4_coeficientes.jpg")

# ════════════════════ 11 B2-5 ════════════════════
fig, ax = tela("OS NÚMEROS E OS EXTREMOS")
sx5 = 2.3; t11 = .55
for yc, Z2, v2, tipo, lbl in ((2.0, 4.0, .5, "pesada", "PESADA"), (-.6, 1.0, 2.0, "leve", "LEVE")):
    yp = lambda u, Z2=Z2, v2=v2: pulso_emenda(u, t11, Z2, v2)
    corda(ax, -6.76, -4, yc, sx5, 11.5, yp, -1.2, 0, "bancada", passo=.1); corda(ax, -4, -.32, yc, sx5, 11.5, yp, 0, 1.6, tipo, passo=.1)
    no_emenda(ax, -4, yc, lbl=False); T(ax, -7.6, yc + .75, lbl, GEO, size=12, bold=False)
M(ax, -5.27, 2.0 - .2 - .55, [("-1{,}7\\,\\mathrm{cm}", X1)], size=15, ha="center"); M(ax, -3.37, 2.0 + .4 + .25, [("3{,}3\\,\\mathrm{cm}", X2)], size=15, ha="center")
M(ax, -5.27, -.6 + .2 + .25, [("1{,}7\\,\\mathrm{cm}", X1)], size=15, ha="center"); M(ax, -1.47, -.6 + .8 + .25, [("6{,}7\\,\\mathrm{cm}", X2)], size=15, ha="center")
leg(ax, -7.3, -1.35, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 5×")
M(ax, .6, 3.0, [(RH, WH), ("=(", WH), ("Z_1", ZC), ("-", WH), ("Z_2", ZC), (")/(", WH), ("Z_1", ZC), ("+", WH), ("Z_2", ZC), (")\\quad", WH), (TA, WH), ("=2", WH), ("Z_1", ZC), ("/(", WH), ("Z_1", ZC), ("+", WH), ("Z_2", ZC), (")", WH)], size=23)
moldura(ax, .45, 2.65, 6.9, 3.5)
L2 = [2.0, 1.25, .5, -.25, -1.0, -1.75, -2.5]
coluna(ax, [([("@PESADA: ", WH), (RH, WH), ("=(2{,}0-4{,}0)/6{,}0=-1/3", WH)], L2[0]),
            ([(TA, WH), ("=(2\\cdot2{,}0)/6{,}0=2/3", WH)], L2[1]),
            ([("@LEVE: ", WH), ("Z_2", ZC), ("=\\sqrt{2{,}0\\cdot0{,}50}=1{,}0\\,\\mathrm{kg/s}", WH)], L2[2]),
            ([(RH, WH), ("=+1/3\\ \\cdot\\ ", WH), (TA, WH), ("=4/3", WH)], L2[3]),
            ([("A_t", X2), ("=(4/3)(5{,}0)\\approx6{,}7\\,\\mathrm{cm}", WH)], L2[4]),
            ([("Z_2", ZC), ("\\to\\infty:\\ " + RH + "\\to-1,\\ " + TA + "\\to0", WH), ("@  PAREDE", GEO)], L2[5]),
            ([("Z_2", ZC), ("\\to0:\\ " + RH + "\\to+1,\\ " + TA + "\\to2", WH), ("@  ANEL", GEO)], L2[6])], size=22)
slot(ax, ok=[0, 1], x=-7.3, y=-1.75)
salvar(fig, "11_B2-5_numeros_extremos.jpg")

# ════════════════════ 12 B2-6 ════════════════════
fig, ax = tela("A ENERGIA CONFERE")
t12 = 3.3; yg = lambda u: A0 * np.sin(W0 * (t12 - u / V1))
corda(ax, -7, -1, 2.0, 1.5, 12, yg, 0, 4.0)
ax.add_patch(FancyBboxPatch((-7.55, 2.0 + 12 * yg(np.array([0.]))[0] - .22), .45, .44, boxstyle="round,pad=0,rounding_size=.12", fc="#13303C", ec=GEO, lw=1.6, zorder=6))
lvl = np.cos(W0 * t12) ** 2
ax.add_patch(Rectangle((-7.75, .4), .25, .9, fill=False, ec=CIANO, lw=1.4, zorder=6)); ax.add_patch(Rectangle((-7.75, .4), .25, .9 * lvl, color=CIANO, alpha=.8, zorder=6))
M(ax, -7.35, .7, [("P", CIANO)], size=18)
yp = lambda u: pulso_emenda(u, .55, 1.0, 2.0)
corda(ax, -6.76, -4, -.9, 2.3, 11.5, yp, -1.2, 0, "bancada", passo=.1); corda(ax, -4, -.32, -.9, 2.3, 11.5, yp, 0, 1.6, "leve", passo=.1); no_emenda(ax, -4, -.9, lbl=False)
for i in range(9):
    xx = -4.45 + .1 * i if i == 0 else -3.6 + .27 * (i - 1)
    ax.add_patch(Rectangle((-6.6 if i == 0 else xx, -2.35), .24, .3, color=CIANO, alpha=.85, zorder=6))
M(ax, -6.48, -2.95, [("1/9", CIANO)], size=18, ha="center"); M(ax, -2.6, -2.95, [("8/9", CIANO)], size=18, ha="center")
seta(ax, -6.75, -2.2, -.5, 0, CIANO, lw=1.6, hw=.14, hl=.25); seta(ax, -1.4, -2.2, .5, 0, CIANO, lw=1.6, hw=.14, hl=.25)
M(ax, .6, 3.0, [(RH, WH), ("=(", WH), ("Z_1", ZC), ("-", WH), ("Z_2", ZC), (")/(", WH), ("Z_1", ZC), ("+", WH), ("Z_2", ZC), (")\\quad", WH), (TA, WH), ("=2", WH), ("Z_1", ZC), ("/(", WH), ("Z_1", ZC), ("+", WH), ("Z_2", ZC), (")", WH)], size=23)
moldura(ax, .45, 2.65, 6.9, 3.5)
L3 = [2.0, 1.25, .5, -.25, -1.0, -1.75, -2.5]
coluna(ax, [([("P", CIANO), ("=", WH), ("F_{\\mathrm{mão}}", FC), ("v_y", VEL), ("=", WH), ("Z", ZC), ("v_y^2", VEL)], L2[0]),
            ([("\\bar P", CIANO), ("=", WH), ("Z", ZC), (W + "^2", VEL), ("A^2", X), ("\\langle\\mathrm{sen}^2\\rangle=\\frac{1}{2}", WH), ("Z", ZC), (W + "^2", VEL), ("A^2", X)], L2[1]),
            ([("\\bar P", CIANO), ("=\\frac{1}{2}(2{,}0)(\\pi)^2(0{,}050)^2\\approx0{,}025\\,\\mathrm{W}", WH)], L3[2]),
            ([("@LEVE:  ", WH), ("P_r/P_i", CIANO), ("=(1/3)^2=1/9", WH)], L3[3]),
            ([("P_t/P_i", CIANO), ("=(1{,}0/2{,}0)(4/3)^2=(1/2)(16/9)=8/9", WH)], L3[4]),
            ([("P_r/P_i", CIANO), ("+", WH), ("P_t/P_i", CIANO), ("=1/9+8/9=1", WH)], L3[5]),
            ([("@SEMPRE: ", WH), (RH + "^2+(", WH), ("Z_2", ZC), ("/", WH), ("Z_1", ZC), (")" + TA + "^2=[(", WH), ("Z_1", ZC), ("-", WH), ("Z_2", ZC), (")^2+4", WH), ("Z_1", ZC), ("Z_2", ZC), ("]/(", WH), ("Z_1", ZC), ("+", WH), ("Z_2", ZC), (")^2=1", WH)], L3[6])], size=22)
leg(ax, -7, -3.35, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 5× (CORDA DE BAIXO)")
salvar(fig, "12_B2-6_energia_confere.jpg")

# ════════════════ cuba: campo de altura ════════════════
LAMC = .060; KC = 2 * np.pi / LAMC
def campo_fonte(X_, Z_, fontes, t=0.25, rmin=.004):
    h = np.zeros_like(X_)
    for (fx, fz) in fontes:
        r = np.hypot(X_ - fx, Z_ - fz)
        h += np.cos(KC * r - 2 * np.pi * 5 * t) / np.sqrt(np.maximum(r, rmin) / .05)
    return h
CMAP = LinearSegmentedColormap.from_list("agua", ["#3A1E0E", "#7A4320", X, "#F6C089"])


def cuba3d(ax0, fontes, elev, azim, rect):
    a3 = ax0.figure.add_axes(rect, projection="3d"); a3.set_facecolor((0, 0, 0, 0))
    xs = np.linspace(-.30, .30, 220); zs = np.linspace(-.20, .20, 150); Xg, Zg = np.meshgrid(xs, zs)
    H = campo_fonte(Xg, Zg, fontes) * .003 * 4
    a3.plot_surface(Xg, Zg, H, cmap=CMAP, rstride=1, cstride=1, linewidth=0, antialiased=True, alpha=.95, vmin=-.02, vmax=.02)
    a3.set_box_aspect((1.5, 1, .25)); a3.view_init(elev=elev, azim=azim); a3.axis("off")
    for (fx, fz) in fontes: a3.plot([fx, fx], [fz, fz], [0, .03], color=GEO, lw=2)
    return a3


# ════════════════════ 13 B3-1 câmera baixa ════════════════════
fig, ax = tela("DA CORDA PARA A ÁGUA: FRENTES DE ONDA")
ax.add_patch(Rectangle((-8, -4.5), 16, 9, color="#08202C", alpha=.55, zorder=0))
cuba3d(ax, [(0, 0)], 22, -60, [.02, .12, .56, .7])
T(ax, -7.6, -3.3, "AMOSTRA mplot3d · NO VÍDEO: THREE.JS (CUBA)", GEO, size=11, bold=False, alpha=.7)
leg(ax, -7.6, -2.9, "ALTURA AMPLIADA 4× · CÂMERA LENTA 10×", size=12)
coluna(ax, [([("y", X), ("(x,z,t)", WH), ("@: A ÁGUA SOBE E DESCE", WH)], LIN[0])], size=25)
salvar(fig, "13_B3-1_cuba_camera_baixa.jpg")

# ════════════════════ 14 B3-1 de cima ════════════════════
fig, ax = tela("DA CORDA PARA A ÁGUA: FRENTES DE ONDA")
S = 1 / .06   # 1 u = 6,0 cm (λ1 = 1 u)
cx, cz = -4.2, .4
xs = np.linspace(-7.6, -.8, 500); zs = np.linspace(-2.9, 3.3, 450); Xg, Zg = np.meshgrid(xs, zs)
r = np.hypot(Xg - cx, Zg - cz) / S
H = np.cos(KC * r) / np.sqrt(np.maximum(r, .004) / .06) * np.clip((.22 - r) / .02, 0, 1)
ax.imshow(H, extent=(xs[0], xs[-1], zs[0], zs[-1]), origin="lower", cmap=CMAP, vmin=-1.6, vmax=1.6, alpha=.85, zorder=1)
ax.add_patch(Rectangle((xs[0], zs[0]), xs[-1] - xs[0], zs[-1] - zs[0], fill=False, ec=GEO, lw=1.6, zorder=3))
for n in range(1, 2):
    pass
rc = 2 * LAMC * S * 1.0 / 2 * 2 / 2      # crista destacada: r = 2λ = 4 u? (λ = 2 u)
ax.add_patch(Circle((cx, cz), 2.0, fill=False, ec=X, lw=3.2, zorder=4))
pilula(T(ax, cx + 1.9, cz + 1.75, "FRENTE DE ONDA", X, size=13, ha="center"))
for a in (20, 140, 260):
    aa = np.deg2rad(a); seta(ax, cx + .3 * np.cos(aa), cz + .3 * np.sin(aa), 2.6 * np.cos(aa), 2.6 * np.sin(aa), LIMA, lw=1.8, hw=.15, hl=.28, z=5)
ax.add_patch(Circle((cx, cz), .08, fc=WH, zorder=6))
chave_h(ax, cx - 4.0 * 0 + 0, cx + 2.0, cz - 3.0, LIMA, lbl_parts=[(LA + "_1=6{,}0\\,\\mathrm{cm}", LIMA)], size=17) if False else None
chave_h(ax, cx + 2.0, cx + 3.0, cz + .12, LIMA, lbl_parts=[(LA + "_1", LIMA)], size=18)
leg(ax, -7.5, -3.25, "VISTA DE CIMA · CUBA DE ONDAS · 1 u = 6,0 cm · CÂMERA LENTA 10×", size=12)
coluna(ax, [([("y", X), ("(x,z,t)", WH), ("@: A ÁGUA SOBE E DESCE", WH)], LIN[0]),
            ([("@FRENTE DE ONDA: A CRISTA INTEIRA", WH)], LIN[1]), ([("@(FASE CONSTANTE)", GEO)], LIN[2]),
            ([("@RAIO: PERPENDICULAR À FRENTE", LIMA)], LIN[3]),
            ([("f", VEL), ("=5{,}0\\,\\mathrm{Hz}\\ \\cdot\\ ", WH), ("v_1", VEL), ("=0{,}30\\,\\mathrm{m/s}", WH)], LIN[4]),
            ([(LA + "_1", LIMA), ("=", WH), ("v_1", VEL), ("/", WH), ("f", VEL), ("=0{,}30/5{,}0=0{,}060\\,\\mathrm{m}=6{,}0\\,\\mathrm{cm}", WH)], LIN[5])], size=24)
salvar(fig, "14_B3-1_frentes_de_cima.jpg")

# ════════════════════ 15 B3-2 setor ════════════════════
fig, ax = tela("A ENERGIA SE ESPALHA")
cx, cz = -4.6, .1
for rr in np.arange(.4, 2.9, .4):
    ax.add_patch(Circle((cx, cz), rr, fill=False, ec=X, lw=1.6 if rr % 1 else 2.2, alpha=.75, zorder=3))
ax.add_patch(Wedge((cx, cz), 2.9, -15, 15, color=CIANO, alpha=.12, zorder=2))
for rr, lb in ((1.2, "r"), (2.4, "2r")):
    th = np.deg2rad(np.linspace(-15, 15, 50)); ax.plot(cx + rr * np.cos(th), cz + rr * np.sin(th), color=CIANO, lw=5, zorder=5)
    T(ax, cx + rr - .05, cz - 1.05 - (rr - 2) * .25, lb, GEO, size=16, ha="center")
ax.add_patch(Circle((cx, cz), .08, fc=WH, zorder=6))
for dy in (-.25, 0, .25): seta(ax, cx + 3.0, cz + dy, .8, dy * .45, CIANO, lw=1.4, hw=.12, hl=.22)
leg(ax, -7.6, -3.3, "VISTA DE CIMA · CUBA (ESQUEMA)", size=12)
coluna(ax, [([("@NO PLANO: ", WH), ("P", CIANO), ("=", WH), ("I", CIANO), ("\\cdot2\\pi", WH), ("r", GEO)], LIN[0]),
            ([("I", CIANO), ("=", WH), ("P", CIANO), ("/(2\\pi", WH), ("r", GEO), (")\\propto1/", WH), ("r", GEO), ("\\ \\Rightarrow\\ ", WH), ("A", X), ("\\propto1/", WH), ("<R", WH), ("r", GEO), ("R>", WH)], LIN[1])], size=25)
salvar(fig, "15_B3-2_plano_setor.jpg")

# ════════════════════ 16 B3-2 espaço ════════════════════
fig, ax = tela("A ENERGIA SE ESPALHA")
ob = lambda x, y, z: (x + .45 * z, y + .30 * z)
src = (-6.8, .2)
def quad(d, s, cor, n):
    xc = src[0] + d
    pts = [(xc, src[1] - s / 2, -s / 2), (xc, src[1] + s / 2, -s / 2), (xc, src[1] + s / 2, s / 2), (xc, src[1] - s / 2, s / 2)]
    P_ = [ob(*p) for p in pts]; ax.add_patch(Polygon(P_, closed=True, fc=GEO, alpha=.12, ec=GEO, lw=1.5, zorder=3))
    for i in range(1, n):
        a, b = ob(xc, src[1] - s / 2 + s * i / n, -s / 2), ob(xc, src[1] - s / 2 + s * i / n, s / 2); ax.plot([a[0], b[0]], [a[1], b[1]], color=GEO, lw=1, alpha=.6, zorder=3)
        a, b = ob(xc, src[1] - s / 2, -s / 2 + s * i / n), ob(xc, src[1] + s / 2, -s / 2 + s * i / n); ax.plot([a[0], b[0]], [a[1], b[1]], color=GEO, lw=1, alpha=.6, zorder=3)
    return P_
q1 = quad(2.2, 1.0, GEO, 1); q2 = quad(4.4, 2.0, GEO, 2)
for c in q2: ax.plot([src[0], c[0]], [src[1], c[1]], color=LIMA, lw=1.4, alpha=.9, zorder=4)
ax.add_patch(Circle(src, .09, fc=WH, zorder=6))
T(ax, ob(src[0] + 2.2, 0, 0)[0], -1.1, "r", GEO, size=16, ha="center"); T(ax, ob(src[0] + 4.4, 0, 0)[0], -1.75, "2r", GEO, size=16, ha="center")
T(ax, -2.3, 2.15, "ÁREA ×4", GEO, size=15, ha="center")
coluna(ax, [([("@NO PLANO: ", WH), ("P", CIANO), ("=", WH), ("I", CIANO), ("\\cdot2\\pi", WH), ("r", GEO)], LIN[0]),
            ([("I", CIANO), ("=", WH), ("P", CIANO), ("/(2\\pi", WH), ("r", GEO), (")\\propto1/", WH), ("r", GEO), ("\\ \\Rightarrow\\ ", WH), ("A", X), ("\\propto1/", WH), ("<R", WH), ("r", GEO), ("R>", WH)], LIN[1]),
            ([("@NO ESPAÇO: ", WH), ("P", CIANO), ("=", WH), ("I", CIANO), ("\\cdot4\\pi", WH), ("r^2", GEO)], LIN[2]),
            ([("4\\pi", WH), ("r_1^2", GEO), ("I_1", CIANO), ("=4\\pi", WH), ("r_2^2", GEO), ("I_2", CIANO), ("\\Rightarrow", WH), ("I_1/I_2", CIANO), ("=", WH), ("r_2^2/r_1^2", GEO)], LIN[3]),
            ([("r_2", GEO), ("=", WH), ("r_1", GEO), ("\\sqrt{I_1/I_2}", CIANO), ("=15{,}0\\cdot\\sqrt{0{,}250/0{,}010}", WH)], LIN[4]),
            ([("r_2", GEO), ("=15{,}0\\cdot\\sqrt{25}=75{,}0\\,\\mathrm{m}", WH)], LIN[5]),
            ([("I", CIANO), ("\\propto", WH), ("A^2", X), ("\\ \\Rightarrow\\ ", WH), ("A", X), ("\\propto1/", WH), ("r", GEO)], LIN[6])], size=24)
salvar(fig, "16_B3-2_espaco_quadrado.jpg")


# ════════════════ vista de cima: frentes retas ════════════════
def frentes(ax, ang_raio_deg, lam, y0, y1, x0, x1, cor, fase=0.0, lw=2.4, alpha=1, cort=None):
    """cristas retas perpendiculares ao raio (ângulo do raio em graus, medido do eixo x)."""
    a = np.deg2rad(ang_raio_deg); n_ = np.array([np.cos(a), np.sin(a)]); tdir = np.array([-n_[1], n_[0]])
    for m in range(-30, 30):
        s = m * lam + fase; p0 = s * n_
        pts = np.array([p0 + q * tdir for q in np.linspace(-20, 20, 400)])
        msk = (pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)
        if cort is not None: msk &= cort(pts)
        if msk.sum() > 2:
            ax.plot(pts[msk, 0], pts[msk, 1], color=cor, lw=lw, alpha=alpha, zorder=4)


def arco(ax, c, r_, a0, a1, cor=ANG, lw=1.8):
    th = np.deg2rad(np.linspace(a0, a1, 50)); ax.plot(c[0] + r_ * np.cos(th), c[1] + r_ * np.sin(th), color=cor, lw=lw, zorder=6)


# ════════════════════ 17 B3-3 reflexão ════════════════════
fig, ax = tela("REFLEXÃO NUMA PAREDE: AS CRISTAS CASAM")
yw = -2.2; lam = 2.0
ax.plot([-7.4, -.6], [yw, yw], color=GEO, lw=4, zorder=5)
for xx in np.arange(-7.3, -.6, .3): ax.plot([xx, xx - .18], [yw - .02, yw - .25], color=GEO, lw=1, alpha=.7, zorder=5)
# incidente: raio para baixo-direita a 30° da normal → direção (sen30, −cos30) → ângulo −60°
frentes(ax, -60, lam, yw, 3.2, -7.4, -.6, X, fase=.3)
S60 = np.sin(np.deg2rad(60))
frentes(ax, 60, lam, yw, 3.2, -7.4, -.6, X1, fase=.3 + 2 * yw * S60, lw=1.6, alpha=.6)   # pés casam: fase_r = fase_i + 2·yw·sen60
pes = [(m * lam + .3 + yw * S60) / .5 for m in range(-4, 4)]; pes = [p for p in pes if -7.4 <= p <= -.6]
for p in pes: ax.add_patch(Circle((p, yw), .09, fc=X, ec=WH, lw=.8, zorder=8))
xo = -4.0
ax.plot([xo, xo], [yw, yw + 3.6], color=GEO, lw=1.3, ls=(0, (4, 3)), zorder=5)
seta(ax, xo - 2.6 * np.sin(np.deg2rad(30)), yw + 2.6 * np.cos(np.deg2rad(30)), 2.5 * np.sin(np.deg2rad(30)), -2.5 * np.cos(np.deg2rad(30)), LIMA, lw=2, hw=.16, hl=.3, z=7)
seta(ax, xo + .05 * np.sin(np.deg2rad(30)), yw + .05, 2.5 * np.sin(np.deg2rad(30)), 2.5 * np.cos(np.deg2rad(30)), LIMA, lw=2, hw=.16, hl=.3, z=7)
arco(ax, (xo, yw), 1.0, 90, 120); arco(ax, (xo, yw), 1.0, 60, 90)
M(ax, xo - .55, yw + 1.25, [(TH + "_1", ANG)], size=20, ha="center"); M(ax, xo + .55, yw + 1.25, [(TH + "'_1", ANG)], size=20, ha="center")
s_ = lam / np.sin(np.deg2rad(30))
for k_ in range(-2, 2):
    ax.add_patch(Circle((xo - 1.2 + k_ * s_ * .5 + 0, yw), .07, fc=X, zorder=7)) if False else None
chave_h(ax, pes[0], pes[1], yw - .55, GEO, cima=False, lbl_parts=[(LA, LIMA), ("/\\mathrm{sen}\\," + TH, WH)], size=18)
leg(ax, -7.4, 3.35 - 0.05, "VISTA DE CIMA · CUBA · 1 u = 3,0 cm", size=12)
coluna(ax, [([(TH, ANG), ("@: DO RAIO ATÉ A NORMAL", WH)], LIN[0]),
            ([("@NA PAREDE, UM PÉ DE CRISTA A CADA ", WH), (LA, LIMA), ("/\\mathrm{sen}\\," + TH, WH)], LIN[1]),
            ([("@A REFLETIDA NASCE DOS MESMOS PÉS,", WH)], LIN[2]), ([("@COM O MESMO ", WH), (LA, LIMA)], LIN[3]),
            ([(LA, LIMA), ("/\\mathrm{sen}\\," + TH + "_1=", WH), (LA, LIMA), ("/\\mathrm{sen}\\," + TH + "'_1\\ \\Rightarrow\\ ", WH), (TH + "'_1", ANG), ("=", WH), (TH + "_1", ANG)], LIN[4])], size=24)
salvar(fig, "17_B3-3_reflexao_parede.jpg")

# ════════════════════ 18 B3-4 refração ════════════════════
fig, ax = tela("REFRAÇÃO: A FAIXA RASA")
yb = -.4; th1 = 30; th2 = np.degrees(np.arcsin(.25))
ax.add_patch(Rectangle((-7.4, -3.4), 6.8, yb + 3.4, color=GEO, alpha=.10, zorder=1))
ax.plot([-7.4, -.6], [yb, yb], color=GEO, lw=1.4, ls=(0, (5, 3)), zorder=5)
pilula(T(ax, -7.25, -3.15, "PLACA DE VIDRO: ÁGUA RASA", GEO, size=12, bold=False))
x00 = -4.0
# cristas: de cima com λ1 = 2 u, raio a −(90−30)°; embaixo λ2 = 1 u, raio a −(90−θ2)°; casando na fronteira (passo 4 u)
a1 = np.deg2rad(th1); a2 = np.deg2rad(th2); q = np.linspace(0, 12, 300)
for m in range(-6, 6):
    xb = x00 + m * 4.0 + .8                        # pés das cristas na fronteira: passo λ1/sen θ1 = λ2/sen θ2 = 4 u = 12 cm
    P1 = np.c_[xb + q * np.cos(a1), yb + q * np.sin(a1)]    # frente de cima ⟂ raio (sen θ1, −cos θ1)
    msk = (P1[:, 0] > -7.4) & (P1[:, 0] < -.6) & (P1[:, 1] < 3.2); ax.plot(P1[msk, 0], P1[msk, 1], color=X, lw=2.4, zorder=4)
    P2 = np.c_[xb - q * np.cos(a2), yb - q * np.sin(a2)]    # frente de baixo ⟂ raio (sen θ2, −cos θ2)
    msk = (P2[:, 0] > -7.4) & (P2[:, 0] < -.6) & (P2[:, 1] > -3.4); ax.plot(P2[msk, 0], P2[msk, 1], color=X, lw=2.0, zorder=4)
    P3 = np.c_[xb - q * np.cos(a1), yb + q * np.sin(a1)]    # refletida fraca: mesmos pés, raio (sen θ1, +cos θ1)
    msk = (P3[:, 0] > -7.4) & (P3[:, 0] < -.6) & (P3[:, 1] < 3.2); ax.plot(P3[msk, 0], P3[msk, 1], color=X1, lw=1.4, alpha=.3, zorder=3)
xo = -3.2
ax.plot([xo, xo], [yb - 2.6, yb + 3.0], color=GEO, lw=1.2, ls=(0, (4, 3)), zorder=5)
L1 = 2.8; seta(ax, xo - L1 * np.sin(np.deg2rad(th1)), yb + L1 * np.cos(np.deg2rad(th1)), L1 * np.sin(np.deg2rad(th1)), -L1 * np.cos(np.deg2rad(th1)), LIMA, lw=2, hw=.16, hl=.3, z=7)
seta(ax, xo, yb, 2.4 * np.sin(np.deg2rad(th2)), -2.4 * np.cos(np.deg2rad(th2)), LIMA, lw=2, hw=.16, hl=.3, z=7)
arco(ax, (xo, yb), 1.1, 90, 120); arco(ax, (xo, yb), 1.1, -90, -90 + th2)
M(ax, xo - .55, yb + 1.35, [(TH + "_1", ANG)], size=19, ha="center"); M(ax, xo + .55, yb - 1.55, [(TH + "_2", ANG)], size=19, ha="center")
chave_h(ax, -7.2, -3.2, yb + .18, GEO, cima=True, lbl_parts=[("12\\,\\mathrm{cm}", GEO)], size=16)
leg(ax, -7.4, 3.35, "VISTA DE CIMA · CUBA · 1 u = 3,0 cm", size=12)
coluna(ax, [([("@ÁGUA RASA: ", WH), ("v_2", VEL), ("=0{,}15\\,\\mathrm{m/s}", WH)], LIN[0]),
            ([("@MESMO ", WH), ("f", VEL), ("@: ", WH), (LA + "_2", LIMA), ("=", WH), ("v_2", VEL), ("/", WH), ("f", VEL), ("=0{,}15/5{,}0=0{,}030\\,\\mathrm{m}=3{,}0\\,\\mathrm{cm}", WH)], LIN[1]),
            ([("@CASAR: ", WH), (LA + "_1", LIMA), ("/\\mathrm{sen}\\,", WH), (TH + "_1", ANG), ("=", WH), (LA + "_2", LIMA), ("/\\mathrm{sen}\\,", WH), (TH + "_2", ANG)], LIN[2]),
            ([("\\mathrm{sen}\\,", WH), (TH + "_1", ANG), ("/\\mathrm{sen}\\,", WH), (TH + "_2", ANG), ("=", WH), (LA + "_1/" + LA + "_2", LIMA), ("=(", WH), ("v_1", VEL), ("/", WH), ("f", VEL), (")/(", WH), ("v_2", VEL), ("/", WH), ("f", VEL), (")=", WH), ("v_1/v_2", VEL)], LIN[3]),
            ([("\\mathrm{sen}\\,", WH), (TH + "_2", ANG), ("=(0{,}15/0{,}30)\\cdot \\mathrm{sen}\\,30\\degree=0{,}50\\cdot0{,}50=0{,}25", WH)], LIN[4]),
            ([(TH + "_2", ANG), ("=\\mathrm{arcsen}\\,0{,}25\\approx14\\degree", WH)], LIN[5])], size=24)
slot(ax, ok=[0, 1, 2])
salvar(fig, "18_B3-4_refracao_faixa_rasa.jpg")

# ════════════════════ 19 B3-5 câmera baixa ════════════════════
fig, ax = tela("DUAS FONTES: ONDE A ÁGUA FICA PARADA")
ax.add_patch(Rectangle((-8, -4.5), 16, 9, color="#08202C", alpha=.55, zorder=0))
cuba3d(ax, [(-.06, -.12), (.06, -.12)], 18, -90, [.0, .1, .6, .75])
T(ax, -7.6, -3.3, "AMOSTRA mplot3d · NO VÍDEO: THREE.JS (CUBA)", GEO, size=11, bold=False, alpha=.7)
coluna(ax, [([("@DUAS FONTES EM FASE · ", WH), ("d", GEO), ("=12\\,\\mathrm{cm}=2", WH), (LA, LIMA)], LIN[0])], size=25)
salvar(fig, "19_B3-5_duas_fontes_baixa.jpg")

# ════════════════════ 20 B3-5 de cima ════════════════════
fig, ax = tela("DUAS FONTES: ONDE A ÁGUA FICA PARADA")
S = 1 / .04    # 1 u = 4,0 cm
f1, f2 = np.array([-5.5, -2.2]), np.array([-2.5, -2.2])     # d = 3 u = 12 cm
xs = np.linspace(-7.6, -.4, 520); zs = np.linspace(-3.0, 3.3, 460); Xg, Zg = np.meshgrid(xs, zs)
r1 = np.hypot(Xg - f1[0], Zg - f1[1]) / S; r2 = np.hypot(Xg - f2[0], Zg - f2[1]) / S
H = np.cos(KC * r1) + np.cos(KC * r2)
H[Zg < -2.2] = np.nan
ax.imshow(H, extent=(xs[0], xs[-1], zs[0], zs[-1]), origin="lower", cmap=CMAP, vmin=-2.2, vmax=2.2, alpha=.85, zorder=1)
ax.add_patch(Rectangle((xs[0], zs[0]), xs[-1] - xs[0], zs[-1] - zs[0], fill=False, ec=GEO, lw=1.6, zorder=3))
CLIP = lambda xx, zz: (zz < 3.3) & (xx > xs[0]) & (xx < xs[-1])
cmid = (f1 + f2) / 2; c = 1.5
for dr in (3.0, 9.0):
    a_ = dr / 2 / 4.0; b_ = np.sqrt(c ** 2 - a_ ** 2); tt = np.linspace(0, 2.2, 200)
    for sg in (-1, 1):
        xx = cmid[0] + sg * a_ * np.cosh(tt); zz = cmid[1] + b_ * np.sinh(tt)
        m_ = CLIP(xx, zz); ax.plot(xx[m_], zz[m_], color=GEO, lw=2.0, ls=(0, (5, 3)), zorder=5)
for dr in (0.0, 6.0):
    a_ = dr / 2 / 4.0
    if a_ == 0:
        ax.plot([cmid[0], cmid[0]], [cmid[1], 3.3], color=X, lw=1.3, alpha=.5, zorder=4)
    else:
        b_ = np.sqrt(c ** 2 - a_ ** 2); tt = np.linspace(0, 2.2, 200)
        for sg in (-1, 1):
            xx = cmid[0] + sg * a_ * np.cosh(tt); zz = cmid[1] + b_ * np.sinh(tt); m_ = CLIP(xx, zz); ax.plot(xx[m_], zz[m_], color=WH, lw=1.0, alpha=.5, zorder=4)
for f_, lb in ((f1, "F_1"), (f2, "F_2")):
    ax.add_patch(Circle(f_, .09, fc=WH, zorder=7))
M(ax, f1[0] - .25, f1[1] - .12, [("F_1", WH)], size=18, ha="right"); M(ax, f2[0] + .25, f2[1] - .12, [("F_2", WH)], size=18)
chave_h(ax, f1[0], f2[0], -2.42, GEO, cima=False); M(ax, -4.0, -2.85, [("d", GEO), ("=12\\,\\mathrm{cm}", WH)], size=16, ha="center")
# P: r1 = 30 cm, r2 = 33 cm → em unidades: 7,5 u e 8,25 u (fora do quadro). Mostrado numa escala reduzida: P na hipérbole Δr = 3 cm, perto.
P_ = np.array([-5.03, 1.52])   # r1 = 15,0 cm = 3,75 u · r2 = 18,0 cm = 4,50 u (hipérbole Δr = 3,0 cm)
ax.plot([f1[0], P_[0]], [f1[1], P_[1]], color=GEO, lw=1.6, zorder=6); ax.plot([f2[0], P_[0]], [f2[1], P_[1]], color=GEO, lw=1.6, zorder=6)
ax.add_patch(Circle(P_, .18, fill=False, ec=ANG, lw=2.2, zorder=7)); M(ax, P_[0] - .35, P_[1] + .2, [("P", ANG)], size=20, ha="right")
M(ax, (f1[0] + P_[0]) / 2 - .35, (f1[1] + P_[1]) / 2, [("r_1", GEO)], size=18, ha="right"); M(ax, (f2[0] + P_[0]) / 2 + .55, (f2[1] + P_[1]) / 2 + .35, [("r_2", GEO)], size=18)
leg(ax, -7.5, -3.3, "VISTA DE CIMA · CUBA · 1 u = 4,0 cm", size=12)
coluna(ax, [([("@DUAS FONTES EM FASE · ", WH), ("d", GEO), ("=12\\,\\mathrm{cm}=2", WH), (LA, LIMA)], LIN[0]),
            ([("\\Delta r", GEO), ("=", WH), ("r_2", GEO), ("-", WH), ("r_1", GEO)], LIN[1]),
            ([("\\Delta r", GEO), ("=n", WH), (LA, LIMA), ("@: CRISTA COM CRISTA", WH)], LIN[2]),
            ([("\\Delta r", GEO), ("=(n+\\frac{1}{2})", WH), (LA, LIMA), ("@: CRISTA COM VALE → PARADA", WH)], LIN[3]),
            ([("P:\\ ", ANG), ("\\Delta r", GEO), ("=18{,}0-15{,}0=3{,}0\\,\\mathrm{cm}=", WH), (LA, LIMA), ("/2", WH)], LIN[4]),
            ([("|\\Delta r|\\leq d:\\ (n+\\frac{1}{2})\\cdot6{,}0<12\\Rightarrow n=0,1", WH)], LIN[5]),
            ([("\\Delta r", GEO), ("=\\pm3{,}0,\\ \\pm9{,}0\\,\\mathrm{cm}", WH), ("@ → 4 LINHAS", WH)], LIN[6])], size=23)
salvar(fig, "20_B3-5_duas_fontes_de_cima.jpg")

# ════════════════════ 21 S1 ════════════════════
fig, ax = tela("SÍNTESE")
topo(ax, "A FRONTEIRA: CASAR E CONSERVAR", cor=TURQ)
yp = lambda u: pulso_emenda(u, .8, 1.0, 2.0)
corda(ax, -6.6, -4.9, 1.0, 1.7, 9, yp, -1.0, 0, "bancada", contas=False); corda(ax, -4.9, -3.2, 1.0, 1.7, 9, yp, 0, 1.0, "leve", contas=False)
ax.plot([-6.6, -3.2], [-.05, -.05], color=GEO, lw=1.2, ls=(0, (4, 3)))
for m in range(4): ax.plot([-6.4 + .45 * m, -6.0 + .45 * m], [.6, -.05], color=X, lw=1.6); ax.plot([-4.6 + .25 * m, -4.45 + .25 * m], [-.05, -.6], color=X, lw=1.6)
for rr in (.3, .6, .9): ax.add_patch(Circle((-5.9, -1.2), rr, fill=False, ec=X, lw=1.4, alpha=.8))
ax.add_patch(Wedge((-5.9, -1.2), 1.0, -15, 15, color=CIANO, alpha=.3))
tt = np.linspace(0, 1.5, 50); ax.plot(-4.2 - .25 * np.cosh(tt), -1.6 + .6 * np.sinh(tt), color=GEO, lw=1.4, ls=(0, (3, 2)))
ax.add_patch(Circle((-4.5, -1.6), .05, fc=WH)); ax.add_patch(Circle((-3.9, -1.6), .05, fc=WH))
coluna(ax, [([(RH, WH), ("=(", WH), ("Z_1", ZC), ("-", WH), ("Z_2", ZC), (")/(", WH), ("Z_1", ZC), ("+", WH), ("Z_2", ZC), (")\\ \\cdot\\ " + TA + "=2", WH), ("Z_1", ZC), ("/(", WH), ("Z_1", ZC), ("+", WH), ("Z_2", ZC), (")", WH)], .95),
            ([(TH + "'_1", ANG), ("=", WH), (TH + "_1", ANG), ("\\ \\cdot\\ \\mathrm{sen}\\,", WH), (TH + "_1", ANG), ("/\\mathrm{sen}\\,", WH), (TH + "_2", ANG), ("=", WH), ("v_1/v_2", VEL)], -.1),
            ([("I", CIANO), ("\\propto1/", WH), ("r^2", GEO), ("\\ \\cdot\\ ", WH), ("\\Delta r", GEO), ("=(n+\\frac{1}{2})", WH), (LA, LIMA), ("@: PARADA", WH)], -1.15)], x=-2.6, size=25)
salvar(fig, "21_S1_sintese.jpg")

# ════════════════════ 22 S2 ════════════════════
fig, ax = tela(None)
T(ax, 0, 2.6, "PRÓXIMO VÍDEO · DISPERSÃO E VELOCIDADE DE GRUPO", TURQ, size=26, ha="center")
xs = np.linspace(-6.5, 6.5, 1400); env = np.exp(-((xs - .5) / 2.2) ** 2)
ax.plot(xs, .2 + 1.0 * env * np.cos(3.2 * xs), color=X, lw=2.6, zorder=4)
ax.plot(xs, .2 + 1.0 * env, color=GEO, lw=1.2, ls=(0, (4, 3)), alpha=.8); ax.plot(xs, .2 - 1.0 * env, color=GEO, lw=1.2, ls=(0, (4, 3)), alpha=.8)
xc_ = 2 * np.pi / 3.2; yc_ = .2 + np.exp(-((xc_ - .5) / 2.2) ** 2)          # crista em x = 2π/3,2
ax.add_patch(Circle((xc_, yc_), .07, fc=ANG, zorder=6))
seta(ax, xc_, yc_ + .3, 1.4, 0, ANG, lw=2, hw=.16, hl=.3)                  # crista: seta longa
seta(ax, .5 - .35, 1.5, .7, 0, CIANO, lw=2, hw=.16, hl=.3)                # grupo: seta curta
T(ax, 0, -2.0, "A ONDA TEM DUAS VELOCIDADES?", WH, size=28, ha="center")
salvar(fig, "22_S2_cta.jpg")

if not SO:
    ims = sorted(p for p in OUT.glob("[0-9][0-9]_*.jpg") if not p.name.startswith("00_")); th = [Image.open(p).resize((480, 270)) for p in ims]
    cols = 4; rows = (len(th) + cols - 1) // cols; sheet = Image.new("RGB", (cols * 480, rows * 270), (5, 18, 26))
    for i, im in enumerate(th): sheet.paste(im, ((i % cols) * 480, (i // cols) * 270))
    sheet.save(OUT / "00_folha_contato_v2.jpg", quality=90); print("ok folha")
