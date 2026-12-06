"""Quadros-alvo v1.1 do yt_0078 · FÍSICA II · EP. 06 · Oscilações amortecidas: os três regimes.
Amostra em matplotlib (posição, tamanho, cor). Coordenadas em unidades do Manim: 1 u = 120 px, origem no centro.
O Manim desenha com a caneta e as fontes de sempre; aqui vale a geometria e a cor. Aparatos (bancadas com amortecedor,
carro) aparecem aqui em 2D chapado só como referência de posição; no vídeo são a camada Three.js ortográfica.
A espiral de fase (B5-1) aqui é um esboço em projeção 3D do matplotlib; no vídeo é a cena Three.js.
Uso: python3 qa22t1.py <pasta_saida> [prefixo ...]
"""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from base22 import *
from scipy.integrate import solve_ivp

HEAT = "#FF5A36"; CIA = "#35D9FF"; MAG = "#EA63FF"; FIS = "#5AA2FF"
LIQ = {"ÁGUA": "#6FA8B8", "ÓLEO": "#C9A24A", "MEL": "#D98B2B"}
mM, kK = 0.50, 20.0; W0 = np.sqrt(kK / mM); BC = 2 * np.sqrt(kK * mM)
GAM = {"ÁGUA": 0.40, "ÓLEO": W0, "MEL": 25.0}


def sim(g, x0=0.10, v0=0.0, T=12.0, n=6001):
    s = solve_ivp(lambda t, y: [y[1], -2 * g * y[1] - W0 ** 2 * y[0]], (0, T), [x0, v0], max_step=1e-3, rtol=1e-10, atol=1e-13, dense_output=True)
    t = np.linspace(0, T, n); y = s.sol(t); return t, y[0], y[1]


def col(ax, linhas, x=COLX, ys=LIN, size=26):
    for parts, y in zip(linhas, ys):
        if isinstance(parts, str):
            T(ax, x, y, parts, WH, size=size * .72)
        else:
            M(ax, x, y - .1, parts, size=size)


def amortecedor(ax, piso, bx_dir, s, liq, cil0, cil1, desloc=0.0, rot=None):
    """haste do bloco até o pistão; cilindro fixo (cil0..cil1) com líquido."""
    yc = piso + s / 2; h = s * .9
    ax.add_patch(Rectangle((cil0, yc - h / 2), cil1 - cil0, h, fc=LIQ.get(liq, liq), alpha=.35, ec="none", zorder=2))
    ax.add_patch(Rectangle((cil0, yc - h / 2), cil1 - cil0, h, fill=False, ec=STEEL, lw=2.0, zorder=3))
    ax.plot([cil0, cil0], [yc - h / 2, yc + h / 2], color=STEEL, lw=2.0, zorder=3)
    ax.plot([cil1, cil1 + .25], [yc, yc], color=STEEL, lw=2.4, zorder=3)
    ax.add_patch(Rectangle((cil1 + .25, piso), .14, s * 1.4, color=STEEL, zorder=3))
    xp = cil0 + .45 + desloc
    ax.plot([bx_dir, xp], [yc, yc], color=STEEL, lw=2.6, zorder=3)
    ax.add_patch(Rectangle((xp - .06, yc - h / 2 + .06), .12, h - .12, color="#C8D2E0", zorder=4))
    for yy in (-.22, 0, .22):
        ax.add_patch(Rectangle((xp - .07, yc + yy * s - .03), .14, .06, color=LIQ.get(liq, liq), zorder=5))
    if rot:
        T(ax, (cil0 + cil1) / 2 + .35, yc + h / 2 + .22, rot, WH, size=15, ha="center")


def bancada_a(ax, piso, eq, d=0.0, s=0.8, liq="ÓLEO", parede=-7.4, cil=None, rot_m="m", rot_k="k", rot_b="b", rot_liq=None, lbl_eq=False):
    ax.add_patch(Rectangle((parede - .16, piso), .16, s * 1.6, color=STEEL, zorder=3))
    cil = cil or (eq + 1.1, eq + 2.7)
    ax.plot([parede, cil[1] + .4], [piso, piso], color=STEEL, lw=2.0, zorder=3)
    bx = eq + d - s / 2
    mola(ax, parede, bx, piso + s / 2, n=9, amp=.14 * s / .8)
    ax.add_patch(FancyBboxPatch((bx, piso), s, s, boxstyle="round,pad=0,rounding_size=.06", fc=BLOCO, ec=MAS, lw=2.2, zorder=4))
    amortecedor(ax, piso, bx + s, s, liq, cil[0], cil[1], desloc=d, rot=rot_liq)
    ax.plot([eq, eq], [piso - .2, piso + s + .25], color=WH, lw=1.1, ls=(0, (4, 4)), alpha=.7, zorder=2)
    if rot_m: M(ax, eq + d, piso + s / 2 - .12, [(rot_m, MAS)], size=22 * (s / .8) ** .5, ha="center")
    if rot_k: M(ax, (parede + bx) / 2, piso + s + .2, [(rot_k, KM)], size=22, ha="center")
    if rot_b: M(ax, (cil[0] + cil[1]) / 2, piso - .42, [(rot_b, HEAT)], size=22, ha="center")
    if lbl_eq: M(ax, eq, piso + s + .45, [("x", X), ("=0", WH)], size=18, ha="center")
    return bx


def painel(ax, ox, oy, L, h, f_t, xs, cor=X, sx=1.0, sy=1.0, lw=3.2, ls="-", alpha=1, eix=True, rot="t", roty=(("x", X),), hneg=None):
    if eix:
        ax.plot([ox, ox + L], [oy, oy], color=DIM, lw=1.5, zorder=3)
        seta(ax, ox + L - .05, oy, .25, 0, DIM, lw=1.5, hw=.18, hl=.35)
        ax.plot([ox, ox], [oy - (hneg if hneg is not None else h), oy + h], color=DIM, lw=1.5, zorder=3)
        if roty: M(ax, ox + .12, oy + h + .12, list(roty), size=19)
        if rot: M(ax, ox + L + .4, oy - .12, [(rot, WH)], size=19, ha="center")
    if f_t is not None:
        ax.plot(ox + f_t * sx, oy + xs * sy, color=cor, lw=lw, ls=ls, alpha=alpha, zorder=4, solid_capstyle="round")


def ticks(ax, ox, oy, vals, sx, fmt="{:g}", unit="s", size=14):
    for v in vals:
        x = ox + v * sx; ax.plot([x, x], [oy - .06, oy + .06], color=DIM, lw=1.2, zorder=3)
        T(ax, x, oy - .28, fmt.format(v).replace(".", ","), DIM, size=size, ha="center", bold=False)
    if unit: T(ax, ox + vals[-1] * sx + .25, oy - .28, unit, DIM, size=size, bold=False)


def selo_em(ax):
    selo(ax, 0, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ, size=15)


EM = [[("@COM ATRITO, A AMPLITUDE DIMINUI", WH)], [("@A ENERGIA MECÂNICA NÃO SE CONSERVA", WH)], [("@O AMORTECEDOR TIRA O BALANÇO DO CARRO", WH)]]


def cartao_peq(ax, ok):
    w = 3.2; x0, y0 = 4.4, 3.15
    ax.add_patch(FancyBboxPatch((x0, y0 - 1.0), w, 1.0, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=GEO, lw=1.4, zorder=7, alpha=.95))
    T(ax, x0 + .12, y0 - .15, "ENSINO MÉDIO", GEO, size=9, z=8)
    for i, l in enumerate(EM):
        yy = y0 - .4 - .23 * i
        T(ax, x0 + .15, yy, l[0][0][1:], WH, size=8.6, z=8)
        if i == ok: T(ax, x0 + w - .2, yy, "✓", TURQ, size=14, ha="center", z=8)


# ═══════════════ quadros ═══════════════
def q01_02():
    for nome, tt, cong in (("01_H1_soltos.jpg", 0.45, False), ("02_H1_congelado_2s.jpg", 2.1, True)):
        fig, ax = tela(None)
        T(ax, 0, 3.05, "QUAL DELES PARA PRIMEIRO?", WH, size=30, ha="center")
        for piso, liq in ((1.6, "ÁGUA"), (-0.4, "ÓLEO"), (-2.4, "MEL")):
            t, x, v = sim(GAM[liq], T=3.2, n=3201); i = int(tt * 1000)
            d = x[i] * 12                   # 10 cm = 1,2 u
            bancada_a(ax, piso, -2.0, d=d, s=.7, liq=liq, cil=(-0.6, 2.6), rot_m=None, rot_k=None, rot_b=None)
            T(ax, 3.6, piso + .35, liq, WH, size=18)
            j0 = max(0, i - 500)
            ax.plot(-2.0 + x[j0:i + 1] * 12, np.full(i + 1 - j0, piso + .85), color=X, lw=2.2, alpha=.8, zorder=3)
        T(ax, 0, -3.35, "QUAL PARA PRIMEIRO?" if cong else "SÓ MUDA O LÍQUIDO", WH, size=20, ha="center")
        if cong:
            T(ax, 6.6, 3.05, "t = 2,1 s", VEL, size=20, ha="center")
        salvar(fig, nome)


def q03():
    fig, ax = tela(None)
    T(ax, 0, 1.55, "FÍSICA II · EP. 06", TURQ, size=20, ha="center")
    T(ax, 0, .7, "OSCILAÇÕES AMORTECIDAS:", WH, size=40, ha="center")
    T(ax, 0, -.05, "OS TRÊS REGIMES", WH, size=40, ha="center")
    T(ax, 0, -1.0, "NESTE VÍDEO: COMO, E DE QUANTOS JEITOS, UMA OSCILAÇÃO PARA", GEO, size=18, ha="center")
    salvar(fig, "03_A1_titulo.jpg")


def q04():
    fig, ax = tela("COMO VOCÊ VIU NO ENSINO MÉDIO")
    ax.add_patch(FancyBboxPatch((-3.8, -1.5), 7.6, 4.0, boxstyle="round,pad=0,rounding_size=.12", fc="#0A1E28", ec=GEO, lw=1.6, zorder=5, alpha=.95))
    T(ax, -3.5, 2.15, "ENSINO MÉDIO", GEO, size=13, z=6)
    T(ax, 0, 1.65, "COMO VOCÊ VIU NO ENSINO MÉDIO", WH, size=20, ha="center", z=6)
    for i, l in enumerate(EM):
        y = .85 - .8 * i
        T(ax, -2.2, y, l[0][0][1:], WH, size=19, z=6)
    tt = np.linspace(0, 1, 100)
    ax.plot(-3.4 + .9 * tt, .85 + .25 * np.exp(-3 * tt) * np.cos(14 * tt), color=X, lw=2, zorder=6)
    ax.add_patch(Rectangle((-3.3, -.05), .22, .25, color=WH, zorder=6)); ax.add_patch(Rectangle((-2.9, -.05), .22, .12, color=WH, zorder=6))
    ax.add_patch(Circle((-3.0, -.75), .2, fill=False, ec=STEEL, lw=2, zorder=6)); mola(ax, -3.0, -3.0, -.45, n=4, amp=.08, vertical=True)
    selo(ax, 0, -2.3, "ENSINO SUPERIOR: COMO ELA DIMINUI? E POR QUE EXISTEM TRÊS JEITOS DE PARAR?", TURQ, size=15)
    salvar(fig, "04_R1_ensino_medio.jpg")


def q05():
    fig, ax = tela("A FORÇA DO AMORTECEDOR")
    piso = -2.4; s = 1.04; eq = -4.6; d = .25
    bx = bancada_a(ax, piso, eq, d=d, s=s, liq="ÓLEO", cil=(-3.0, -0.6), lbl_eq=False)
    yb = piso + s / 2
    seta(ax, eq + d, piso + s + .6, 1.1, 0, VEL, lw=2.8, hw=.24, hl=.45); M(ax, eq + d + 1.25, piso + s + .5, [("v", VEL)], size=22)
    seta(ax, -2.4, piso + s + .25, -1.0, 0, HEAT, lw=2.8, hw=.24, hl=.45); M(ax, -3.55, piso + s + .15, [("F_b", HEAT)], size=22, ha="right")
    moldura(ax, -6.9, -.6, -2.2, 2.3)
    ax.add_patch(Rectangle((-6.6, -.3), 4.1, 2.2, fc=LIQ["ÓLEO"], alpha=.3, ec=STEEL, lw=2, zorder=3))
    ax.add_patch(Rectangle((-4.75, -.15), .3, 1.9, color="#C8D2E0", zorder=4))
    for yy in (.2, .8, 1.4):
        ax.add_patch(Rectangle((-4.8, yy), .4, .14, color=LIQ["ÓLEO"], zorder=5))
        seta(ax, -4.2, yy + .07, -.95, 0, WH, lw=1.2, hw=.12, hl=.22)
    T(ax, -4.55, 2.05, "PISTÃO COM FURINHOS", GEO, size=14, ha="center")
    col(ax, [[("F_b", HEAT), ("=-", WH), ("b", HEAT), ("\\,v", VEL)], "SINAL: SEMPRE CONTRA A VELOCIDADE",
             [("b", HEAT), ("@: CONSTANTE DE AMORTECIMENTO", WH)], [("[b]=\\mathrm{N/(m/s)}=\\mathrm{kg/s}", WH)],
             "VALE PARA FLUIDO VISCOSO E VELOCIDADE PEQUENA"])
    salvar(fig, "05_B1-1_forca_amortecedor.jpg")


def q06():
    fig, ax = tela("A EQUAÇÃO: DUAS TAXAS")
    piso = -3.0; s = .8; eq = -4.6; d = .6
    bx = bancada_a(ax, piso, eq, d=d, s=s, liq="ÓLEO", cil=(-3.5, -1.6))
    seta(ax, eq + d - .1, piso + .25, -.9, 0, FIS, lw=2.6, hw=.22, hl=.4); M(ax, eq + d - 1.15, piso + .15, [("-kx", FIS)], size=19, ha="right")
    seta(ax, -2.8, piso + s + .25, -.8, 0, HEAT, lw=2.6, hw=.22, hl=.4); M(ax, -3.7, piso + s + .55, [("-b\\dot{x}", HEAT)], size=19, ha="center")
    M(ax, -6.2, -1.1, [("\\omega_0", VEL)], size=26, ha="center"); M(ax, -2.55, -1.1, [("\\gamma", HEAT)], size=26, ha="center")
    ax.plot([-5.6, -3.2], [.9, .9], color=GEO, lw=2); ax.plot([-4.4, -4.4], [.9, .3], color=GEO, lw=2)
    for xx, cc, tx in ((-5.6, VEL, "\\omega_0"), (-3.2, HEAT, "\\gamma")):
        ax.add_patch(Arc((xx, .9), .9, .6, theta1=180, theta2=360, color=GEO, lw=2)); M(ax, xx, .75, [(tx, cc)], size=22, ha="center")
    col(ax, [[("m", MAS), ("\\ddot{x}", ACC), ("=-", WH), ("k", KM), ("x", X), ("-", WH), ("b", HEAT), ("\\dot{x}", VEL)],
             [("\\ddot{x}", ACC), ("+(", WH), ("b", HEAT), ("/", WH), ("m", MAS), (")\\,", WH), ("\\dot{x}", VEL), ("+(", WH), ("k", KM), ("/", WH), ("m", MAS), (")\\,", WH), ("x", X), ("=0", WH)],
             [("\\gamma", HEAT), ("=", WH), ("b", HEAT), ("/2", WH), ("m", MAS)],
             [("\\omega_0^2", VEL), ("=", WH), ("k", KM), ("/", WH), ("m", MAS)],
             [("\\ddot{x}", ACC), ("+2", WH), ("\\gamma", HEAT), ("\\dot{x}", VEL), ("+", WH), ("\\omega_0^2", VEL), ("x", X), ("=0", WH)],
             [("[\\gamma]=[\\omega_0]=1/\\mathrm{s}", WH)]])
    salvar(fig, "06_B1-2_equacao.jpg")


def q07():
    fig, ax = tela("A ENERGIA ESCORRE")
    g = GAM["ÁGUA"]; t, x, v = sim(g, T=3.0, n=3001)
    E = .5 * mM * v ** 2 + .5 * kK * x ** 2
    ox, oy = -7.0, .2; sx = 2.0; sy = 2.0 / .10
    painel(ax, ox, oy, 6.3, 2.2, t, E, cor=WH, sx=sx, sy=sy, roty=(("E", WH),), hneg=.1)
    ticks(ax, ox, oy, [1, 2, 3], sx)
    T(ax, ox - .15, oy + 2.0, "0,10 J", DIM, size=13, ha="right", bold=False)
    iz = [i for i in range(1, len(v) - 1) if v[i - 1] * v[i] <= 0]
    for i in iz: ax.add_patch(Circle((ox + t[i] * sx, oy + E[i] * sy), .06, color=X, zorder=5))
    tc = 1.3; i = int(tc * 1000); ax.plot([ox + tc * sx] * 2, [oy, oy + 2.2], color=GEO, lw=1, ls=":", zorder=3)
    bancada_a(ax, -3.0, -5.0, d=x[i] * 12, s=.64, liq="ÁGUA", cil=(-3.9, -2.4), rot_m=None, rot_k=None, rot_b=None)
    K, U = .5 * mM * v[i] ** 2, .5 * kK * x[i] ** 2
    ax.add_patch(Rectangle((-1.4, -3.0), .4, U * sy, color=MAG, zorder=4)); ax.add_patch(Rectangle((-1.4, -3.0 + U * sy), .4, K * sy, color=CIA, zorder=4))
    ax.add_patch(Rectangle((-1.4, -3.0), .4, 2.0, fill=False, ec=DIM, lw=1, ls=":", zorder=4))
    M(ax, -.9, -2.9, [("U", MAG)], size=17); M(ax, -.9, -3.0 + U * sy + .1, [("K", CIA)], size=17)
    cartao_peq(ax, 1)
    col(ax, [[("E=\\frac{1}{2}", WH), ("m", MAS), ("\\dot{x}^2", VEL), ("+\\frac{1}{2}", WH), ("k", KM), ("x^2", X)],
             [("dE/dt=", WH), ("m", MAS), ("\\dot{x}", VEL), ("\\ddot{x}", ACC), ("+", WH), ("k", KM), ("x", X), ("\\dot{x}", VEL)],
             [("dE/dt=", WH), ("\\dot{x}", VEL), ("(", WH), ("m", MAS), ("\\ddot{x}", ACC), ("+", WH), ("k", KM), ("x", X), (")", WH)],
             [("m", MAS), ("\\ddot{x}", ACC), ("+", WH), ("k", KM), ("x", X), ("=-", WH), ("b", HEAT), ("\\dot{x}", VEL)],
             [("dE/dt=-", WH), ("b", HEAT), ("\\dot{x}^2", VEL), ("=-", WH), ("b", HEAT), ("v^2", VEL), ("\\leq 0", WH)],
             [("@ZERA ONDE ", WH), ("v", VEL), ("=0", WH), ("@: A ESCADA", WH)]], ys=LIN[1:7])
    salvar(fig, "07_B1-3_energia_escada.jpg")


def q08():
    fig, ax = tela("O CHUTE EXPONENCIAL")
    tt = np.linspace(0, 5.5, 400)
    painel(ax, -7, 1.3, 5.6, 1.1, tt, 1.0 * np.exp(-.6 * tt), cor=WH, roty=(("e^{rt}", WH),), hneg=.2)
    T(ax, -4.2, 2.65, "r REAL, NEGATIVO", GEO, size=15, ha="center")
    painel(ax, -7, -1.9, 5.6, 1.1, tt, 1.0 * np.exp(-.35 * tt) * np.cos(4 * tt), cor=X, roty=(("x", X),))
    for sg in (1, -1): ax.plot(-7 + tt, -1.9 + sg * np.exp(-.35 * tt), color=HEAT, lw=1.4, ls=(0, (4, 3)), zorder=3)
    T(ax, -4.2, -.55, "r COM PARTE IMAGINÁRIA", GEO, size=15, ha="center")
    col(ax, [[("x=e^{rt}", WH)], [("\\dot{x}", VEL), ("=re^{rt}\\quad", WH), ("\\ddot{x}", ACC), ("=r^2e^{rt}", WH)],
             [("r^2e^{rt}+2", WH), ("\\gamma", HEAT), ("re^{rt}+", WH), ("\\omega_0^2", VEL), ("e^{rt}=0", WH)],
             [("e^{rt}(r^2+2", WH), ("\\gamma", HEAT), ("r+", WH), ("\\omega_0^2", VEL), (")=0", WH)],
             [("r^2+2", WH), ("\\gamma", HEAT), ("r+", WH), ("\\omega_0^2", VEL), ("=0", WH)],
             "EQUAÇÃO CARACTERÍSTICA"])
    salvar(fig, "08_B2-1_chute_exponencial.jpg")


def q09():
    fig, ax = tela("UM DISCRIMINANTE, TRÊS REGIMES"); selo_em(ax)
    moldura(ax, -5.2, 1.25, -2.8, 1.95); M(ax, -4.0, 1.48, [("\\gamma^2", HEAT), ("-", WH), ("\\omega_0^2", VEL)], size=24, ha="center")
    tt = np.linspace(0, 1.8, 300)
    regs = [(-6.4, "< 0", "SUBCRÍTICO", np.exp(-1.2 * tt) * np.cos(9 * tt)), (-4.0, "= 0", "CRÍTICO", (1 + 4 * tt) * np.exp(-4 * tt)),
            (-1.6, "> 0", "SUPERCRÍTICO", np.exp(-1.0 * tt))]
    for xc, sig, nome, f in regs:
        ax.plot([-4.0, xc], [1.25, .1], color=GEO, lw=1.6)
        M(ax, xc, -.25, [(sig, WH)], size=20, ha="center")
        painel(ax, xc - 1.0, -1.9, 2.0, .75, tt, f * .7, cor=X, sx=2.0 / 1.8, rot=None, roty=None, hneg=.6)
        T(ax, xc, -2.95, nome, WH, size=16, ha="center")
    col(ax, [[("r=\\frac{-2\\gamma\\pm\\sqrt{4\\gamma^2-4\\omega_0^2}}{2}", WH)], [("r=-", WH), ("\\gamma", HEAT), ("\\pm", WH), ("<R", WH), ("\\gamma^2", HEAT), ("-", WH), ("\\omega_0^2", VEL), ("R>", WH)],
             [("\\gamma^2-\\omega_0^2", WH), ("@: QUEM GANHA A DISPUTA", WH)], [("\\gamma<\\omega_0\\;\\cdot\\;\\gamma=\\omega_0\\;\\cdot\\;\\gamma>\\omega_0", WH)],
             [("b_c", HEAT), ("=2", WH), ("<R", WH), ("k", KM), ("m", MAS), ("R>", WH)]], ys=[2.3, 1.45, .7, -.05, -.8])
    salvar(fig, "09_B2-2_tres_regimes.jpg")


def q10():
    fig, ax = tela("SUBCRÍTICO: O COSSENO DENTRO DA ENVOLTÓRIA")
    g = GAM["ÁGUA"]; t, x, v = sim(g, T=6, n=6001); ox, oy = -7.0, .6; sy = 1.6 / .10
    painel(ax, ox, oy, 6.2, 1.8, t, x, sx=1.0, sy=sy); ticks(ax, ox, oy - 1.65, [1, 2, 3, 4, 5, 6], 1.0)
    for sg in (1, -1): ax.plot(ox + t, oy + sg * .10 * np.exp(-g * t) * sy, color=HEAT, lw=1.8, ls=(0, (5, 4)), zorder=3)
    M(ax, ox + 1.3, oy + 1.3, [("Ae^{-\\gamma t}", HEAT)], size=19)
    i = int(2.2 * 1000); bancada_a(ax, -3.0, -5.0, d=x[i] * 12, s=.64, liq="ÁGUA", cil=(-3.9, -2.4), rot_m=None, rot_k=None, rot_b=None)
    cartao_peq(ax, 0)
    col(ax, [[("\\gamma", HEAT), ("<", WH), ("\\omega_0", VEL), ("\\Rightarrow", WH), ("\\gamma^2", HEAT), ("-", WH), ("\\omega_0^2", VEL), ("<0", WH)],
             [("r=-", WH), ("\\gamma", HEAT), ("\\pm i", WH), ("\\omega_d", VEL)],
             [("\\omega_d", VEL), ("=", WH), ("<R", WH), ("\\omega_0^2", VEL), ("-", WH), ("\\gamma^2", HEAT), ("R>", WH)],
             [("e^{i\\theta}=\\cos\\theta+i\\,\\mathrm{sen}\\,\\theta", WH)],
             [("x(t)", X), ("=", WH), ("A", X), ("e^{-\\gamma t}\\cos(", WH), ("\\omega_d", VEL), ("t+", WH), ("\\varphi", ANG), (")", WH)],
             [("@ENVOLTÓRIA: ", WH), ("\\pm A", X), ("e^{-\\gamma t}", HEAT)]], ys=LIN[1:7])
    salvar(fig, "10_B3-1_envoltoria.jpg")


def q11():
    fig, ax = tela("A FREQUÊNCIA TAMBÉM CAI"); selo_em(ax)
    cx, cy, R = -6.0, -2.0, 3.2; th = np.linspace(0, np.pi / 2, 200)
    ax.plot(cx + R * np.cos(th), cy + R * np.sin(th), color=VEL, lw=2.4, zorder=4)
    ax.plot([cx, cx + R + .4], [cy, cy], color=DIM, lw=1.5); ax.plot([cx, cx], [cy, cy + R + .4], color=DIM, lw=1.5)
    M(ax, cx + R + .6, cy - .15, [("\\gamma", HEAT)], size=22); M(ax, cx - .1, cy + R + .55, [("\\omega_d", VEL)], size=22, ha="center")
    a = np.radians(55); px, py = cx + R * np.cos(a), cy + R * np.sin(a)
    ax.plot([cx, px], [cy, py], color=VEL, lw=1.8, ls=(0, (4, 3))); ax.plot([px, px], [cy, py], color=VEL, lw=2.6); ax.plot([cx, px], [cy, cy], color=HEAT, lw=3.2)
    ax.add_patch(Circle((px, py), .09, color=WH, zorder=6))
    M(ax, (cx + px) / 2 - .45, (cy + py) / 2 + .2, [("\\omega_0", VEL)], size=20, ha="center")
    for zz, lb in ((.063, "ÁGUA"), (.2, "SEARS 0,2")):
        aa = np.arccos(zz); ax.add_patch(Circle((cx + R * np.cos(aa), cy + R * np.sin(aa)), .06, color=X, zorder=6))
        T(ax, cx + R * np.cos(aa) + .15, cy + R * np.sin(aa) + .05, lb, X, size=13)
    col(ax, [[("\\omega_d", VEL), ("<", WH), ("\\omega_0", VEL)], [("\\omega_d^2", VEL), ("+", WH), ("\\gamma^2", HEAT), ("=", WH), ("\\omega_0^2", VEL)],
             [("@ÁGUA: ", WH), ("\\omega_d", VEL), ("=\\sqrt{40-0{,}16}=6{,}312\\,\\mathrm{rad/s}", WH)],
             [("\\omega_0", VEL), ("=6{,}325\\,\\mathrm{rad/s}", WH), ("@: 0,2 % MAIS LENTO", WH)],
             [("\\gamma", HEAT), ("\\to", WH), ("\\omega_0", VEL), ("\\Rightarrow", WH), ("\\omega_d", VEL), ("\\to 0", WH)]], ys=LIN[1:6])
    salvar(fig, "11_B3-2_quarto_de_circulo.jpg")


def q12():
    fig, ax = tela("CONDIÇÕES INICIAIS")
    g = GAM["ÁGUA"]; ox, oy = -7.0, .6; sx = 2.0; sy = 1.6 / .10
    t, x, v = sim(g, x0=.06, v0=0, T=3.0, n=3001); painel(ax, ox, oy, 6.3, 1.8, t, x, sx=sx, sy=sy)
    t, x2, v2 = sim(g, x0=.06, v0=.40, T=3.0, n=3001); ax.plot(ox + t * sx, oy + x2 * sy, color=X1, lw=3, zorder=4)
    ticks(ax, ox, oy - 1.65, [.5, 1, 1.5, 2, 2.5, 3], sx)
    ax.plot([ox, ox + .35], [oy + .06 * sy, oy + .06 * sy + .40 * .35 / sx * sy], color=WH, lw=1.6, zorder=5)
    ax.plot([ox, ox + .35], [oy + .06 * sy] * 2, color=WH, lw=1.6, zorder=5)
    T(ax, ox + .5, oy + 1.75, "v₀ = 40 cm/s", X1, size=14); T(ax, ox + 1.2, oy + .45, "v₀ = 0", X, size=14)
    col(ax, [[("x=e^{-\\gamma t}[C_1\\cos", WH), ("\\omega_d", VEL), ("t+C_2\\,\\mathrm{sen}", WH), ("\\omega_d", VEL), ("t]", WH)],
             [("x(0)=C_1=", WH), ("x_0", X)], [("\\dot{x}(0)=-", WH), ("\\gamma", HEAT), ("C_1+", WH), ("\\omega_d", VEL), ("C_2=", WH), ("v_0", VEL)],
             [("C_2=(", WH), ("v_0", VEL), ("+", WH), ("\\gamma", HEAT), ("x_0", X), (")/", WH), ("\\omega_d", VEL)],
             [("x(t)=e^{-\\gamma t}[", WH), ("x_0", X), ("\\cos", WH), ("\\omega_d", VEL), ("t", WH)],
             [("+\\frac{v_0+\\gamma x_0}{\\omega_d}\\mathrm{sen}\\,\\omega_d t]", WH)]], ys=LIN[1:7], size=24)
    salvar(fig, "12_B3-3_condicoes_iniciais.jpg")


def q13():
    fig, ax = tela("TEMPO DE DECAIMENTO: AMPLITUDE E ENERGIA")
    g = .40; tt = np.linspace(0, 6, 600); ox = -7.0
    painel(ax, ox, .6, 6.2, 1.8, tt, 1.6 * np.exp(-g * tt), roty=(("A(t)", X),), hneg=.1)
    painel(ax, ox, -2.8, 6.2, 1.8, tt, 1.6 * np.exp(-2 * g * tt), cor=WH, roty=(("\\bar{E}", WH),), hneg=.1)
    t, x, v = sim(g, T=6, n=6001); E = (.5 * mM * v ** 2 + .5 * kK * x ** 2) / .1 * 1.6
    ax.plot(ox + t, -2.8 + E, color=WH, lw=.9, alpha=.45, zorder=3)
    for y0, tc, cor in ((.6, 2.5, X), (-2.8, 1.25, WH)):
        ax.plot([ox + tc] * 2, [y0, y0 + 1.6 / np.e], color=cor, lw=1.4, ls=":"); ax.plot([ox, ox + tc], [y0 + 1.6 / np.e] * 2, color=cor, lw=1.2, ls=":")
        T(ax, ox - .1, y0 + 1.6 / np.e, "1/e", cor, size=13, ha="right", bold=False)
    ax.plot([ox + 2.5] * 2, [-2.8, .6], color=GEO, lw=1, ls=(0, (2, 4)))
    ticks(ax, ox, -2.8, [1, 2, 3, 4, 5, 6], 1.0)
    T(ax, ox + 2.5, 2.7, "τ = 2,5 s", VEL, size=15, ha="center"); T(ax, ox + 1.25, -.75, "1,25 s", VEL, size=15, ha="center")
    col(ax, [[("A(t)=", X), ("A_0", X), ("e^{-\\gamma t}", WH)], [("\\tau", VEL), ("=1/", WH), ("\\gamma", HEAT)],
             [("@ÁGUA: ", WH), ("\\tau", VEL), ("=1/0{,}40=2{,}5\\,\\mathrm{s}", WH)],
             [("\\bar{E}\\approx\\frac{1}{2}", WH), ("k", KM), ("A_0^2", X), ("e^{-2\\gamma t}", WH)],
             [("@ENERGIA: ", WH), ("1/(2", WH), ("\\gamma", HEAT), (")=1{,}25\\,\\mathrm{s}", WH)]], ys=LIN[1:6])
    salvar(fig, "13_B3-4_decaimento.jpg")


def q14():
    fig, ax = tela("DECREMENTO LOGARÍTMICO")
    g = GAM["ÁGUA"]; t, x, v = sim(g, T=6, n=6001); ox, oy = -7.0, -.4; sy = 2.2 / .10
    painel(ax, ox, oy, 6.2, 2.4, t, x, sx=1.0, sy=sy, hneg=2.4); ticks(ax, ox, oy - 2.6, [1, 2, 3, 4, 5, 6], 1.0)
    pk = [i for i in range(1, len(t) - 1) if x[i] > x[i - 1] and x[i] > x[i + 1] and x[i] > 0][:2]
    for i, lb in zip(pk, ("x_n", "x_{n+1}")):
        chave_v(ax, ox + t[i] + .18, oy, oy + x[i] * sy, X, [(lb, X)], size=19, lado=1)
    y_r = oy + x[pk[0]] * sy + .35; ax.plot([ox + t[pk[0]], ox + t[pk[1]]], [y_r, y_r], color=VEL, lw=2)
    M(ax, ox + (t[pk[0]] + t[pk[1]]) / 2, y_r + .15, [("T_d", VEL)], size=19, ha="center")
    T(ax, -4.0, 2.85, "1 · 0,67 · 0,45 · 0,30 …", X, size=17, ha="center")
    col(ax, [[("x_{n+1}", X), ("/", WH), ("x_n", X), ("=e^{-\\gamma T_d}", WH)],
             [("\\delta=\\ln(", WH), ("x_n", X), ("/", WH), ("x_{n+1}", X), (")=", WH), ("\\gamma", HEAT), ("T_d", VEL)],
             [("@ÁGUA: ", WH), ("\\delta=0{,}40\\cdot 0{,}996=0{,}398", WH)], [("e^{-0{,}398}=0{,}67", WH)],
             [("@METADE EM ", WH), ("\\ln 2/\\delta=1{,}7", WH), ("@ OSCILAÇÃO", WH)]], ys=LIN[1:6])
    salvar(fig, "14_B3-5_decremento.jpg")


def q15():
    fig, ax = tela("SUPERCRÍTICO: A LENTA MANDA")
    g = 25.0; b = np.sqrt(g * g - W0 ** 2); C1 = (g + b) * .1 / (2 * b); C2 = -(g - b) * .1 / (2 * b)
    tt = np.linspace(0, 6, 3000); ox, oy = -7.0, -2.6; sy = 3.2 / .10
    painel(ax, ox, oy, 6.2, 3.6, tt, C1 * np.exp((-g + b) * tt) + C2 * np.exp((-g - b) * tt), sy=sy, hneg=.3)
    ax.plot(ox + tt, oy + C1 * np.exp((-g + b) * tt) * sy, color=HEAT, lw=1.6, ls=(0, (5, 4)), alpha=.8, zorder=3)
    tq = np.linspace(0, .12, 200); ax.plot(ox + tq, oy + C2 * np.exp((-g - b) * tq) * sy, color=HEAT, lw=1.6, ls=(0, (2, 2)), zorder=3)
    ticks(ax, ox, oy, [1, 2, 3, 4, 5, 6], 1.0)
    T(ax, ox + 2.0, oy + 1.65, "LENTA: e^(−0,81 t)", HEAT, size=14); T(ax, ox + .3, oy - .7, "RÁPIDA: e^(−49 t)", HEAT, size=14)
    bancada_a(ax, 1.4, -4.5, d=.6, s=.56, liq="MEL", cil=(-3.6, -2.3), rot_m=None, rot_k=None, rot_b=None)
    col(ax, [[("\\gamma", HEAT), ("\\!>\\!", WH), ("\\omega_0", VEL), ("@:  ", WH), ("\\beta", HEAT), ("=\\sqrt{\\gamma^2-\\omega_0^2}<", WH), ("\\gamma", HEAT)],
             [("r_1=-(", WH), ("\\gamma-\\beta", HEAT), (")\\quad r_2=-(", WH), ("\\gamma+\\beta", HEAT), (")", WH)],
             [("x=C_1e^{-(\\gamma-\\beta)t}+C_2e^{-(\\gamma+\\beta)t}", WH)],
             [("@MEL: ", WH), ("\\beta", HEAT), ("=\\sqrt{625-40}=24{,}19\\,\\mathrm{s^{-1}}", WH)],
             [("r_1=-0{,}81\\,\\mathrm{s^{-1}}\\quad r_2=-49{,}2\\,\\mathrm{s^{-1}}", WH)],
             [("\\gamma", HEAT), ("\\gg", WH), ("\\omega_0", VEL), ("@: ", WH), ("\\gamma-\\beta\\approx", HEAT), ("\\omega_0^2", VEL), ("/2", WH), ("\\gamma", HEAT)]], ys=LIN[1:7], size=24)
    salvar(fig, "15_B4-1_supercritico.jpg")


def q16():
    fig, ax = tela("CRÍTICO: A RAIZ DUPLA")
    tt = np.linspace(0, 3, 1500); ox, oy = -7.0, -2.6; sx = 2.0; sy = 3.2 / .10
    reta = .1 * (1 + W0 * tt); ex = np.exp(-W0 * tt)
    painel(ax, ox, oy, 6.3, 3.6, tt, reta * ex, sx=sx, sy=sy, hneg=.3)
    m = reta * sy < 3.4; ax.plot(ox + tt[m] * sx, oy + reta[m] * sy, color=WH, lw=1.4, ls=(0, (5, 4)), zorder=3)
    ax.plot(ox + tt * sx, oy + ex * 3.2, color=HEAT, lw=1.6, ls=(0, (5, 4)), zorder=3)
    ticks(ax, ox, oy, [.5, 1, 1.5, 2, 2.5, 3], sx)
    T(ax, ox + .55, oy + 3.05, "0,10 (1 + 6,32 t)", WH, size=14); T(ax, ox + 1.4, oy + .75, "e^(−6,32 t)", HEAT, size=14)
    bancada_a(ax, 1.4, -4.5, d=.0, s=.56, liq="ÓLEO", cil=(-3.6, -2.3), rot_m=None, rot_k=None, rot_b=None)
    col(ax, [[("\\gamma", HEAT), ("=", WH), ("\\omega_0", VEL), ("\\Rightarrow", WH), ("\\beta", HEAT), ("=0\\Rightarrow r=-", WH), ("\\gamma", HEAT), ("@ (DUPLA)", WH)],
             [("(e^{\\beta t}-e^{-\\beta t})/2\\beta\\to t", WH)], [("x=(C_1+C_2\\,t)e^{-\\gamma t}", WH)],
             [("x(t)=(", WH), ("x_0", X), ("+(", WH), ("v_0", VEL), ("+", WH), ("\\gamma", HEAT), ("x_0", X), (")t)e^{-\\gamma t}", WH)],
             [("@ÓLEO: ", WH), ("x=0{,}10(1+6{,}32t)e^{-6{,}32t}", WH)]], ys=LIN[1:6], size=24)
    salvar(fig, "16_B4-2_critico.jpg")


def lupa(ax, ox, oy, sx, sy, cx=-2.3, cy=1.55, Rl=1.15):
    from matplotlib.patches import Circle as Ci
    circ = Ci((cx, cy), Rl, fc="#081A22", ec=GEO, lw=1.6, zorder=6); ax.add_patch(circ)
    t0, t1 = .4, 1.4; kx, ky = 2.0, 0.2 / .001          # 1 s → 2 u; 1 mm → 0,2 u (×10)
    ax.add_patch(Rectangle((cx - Rl, cy - .2), 2 * Rl, .4, color=GEO, alpha=.25, zorder=6.1, clip_path=circ))
    ax.plot([cx - Rl, cx + Rl], [cy, cy], color=DIM, lw=1, zorder=6.1, clip_path=circ)
    for g, cor, lw in ((W0, X, 2.6), (.826 * W0, TURQ, 2.0)):
        t, x, v = sim(g, T=1.6, n=4001); m = (t >= t0 - .2) & (t <= t1 + .2)
        ln, = ax.plot(cx + (t[m] - .9) * kx, cy + x[m] * ky, color=cor, lw=lw, zorder=6.2); ln.set_clip_path(circ)
    T(ax, cx, cy - Rl - .2, "LUPA ×10 · FAIXA ±1 mm", GEO, size=12, ha="center", z=7)
    xa, xb = ox + t0 * sx, ox + t1 * sx
    ax.plot([xa, cx - Rl * .7], [oy + .05, cy - Rl * .7], color=GEO, lw=.9, zorder=5); ax.plot([xb, cx + Rl * .7], [oy + .05, cy - Rl * .7], color=GEO, lw=.9, zorder=5)


def q17():
    fig, ax = tela("A CORRIDA: QUEM PARA PRIMEIRO"); selo_em(ax)
    ox, oy = -7.0, -.6; sx = .55; sy = 2.0 / .10
    cores = {"ÁGUA": X1, "ÓLEO": X, "MEL": X2}
    painel(ax, ox, oy, 12 * sx + .2, 2.2, None, None, hneg=2.2)
    ax.add_patch(Rectangle((ox, oy - .02), 12 * sx, .04, color=GEO, alpha=.5, zorder=3))
    for liq, g in GAM.items():
        t, x, v = sim(g, T=12, n=12001); ax.plot(ox + t * sx, oy + x * sy, color=cores[liq], lw=2.8, zorder=4)
    t, x, v = sim(.826 * W0, T=12, n=12001); ax.plot(ox + t * sx, oy + x * sy, color=TURQ, lw=1.6, zorder=5)
    ticks(ax, ox, oy - 2.4, [2, 4, 6, 8, 10, 12], sx)
    for i, (lb, cc) in enumerate((("ÓLEO 1,05 s", X), ("MEL 5,7 s", X2), ("ÁGUA 11,5 s", X1), ("83 % DO CRÍTICO: 0,66 s", TURQ))):
        T(ax, -.5, 1.4 - .45 * i, lb, cc, size=15)
    col(ax, ["\"PAROU\" = DE VEZ A MENOS DE 1 mm",
             [("(1+", WH), ("\\omega_0", VEL), ("t)e^{-\\omega_0 t}=0{,}01\\Rightarrow t=1{,}05\\,\\mathrm{s}", WH)],
             "SOLTO PARADO: O CRÍTICO É O MAIS RÁPIDO SEM PASSAR"], x=1.9, ys=[-1.6, -2.35, -3.1], size=22)
    lupa(ax, ox, oy, sx, sy)
    salvar(fig, "17_B4-3_corrida.jpg")


def carro(ax, x0, y0, dy=0.0):
    y = y0 + dy
    ax.add_patch(FancyBboxPatch((x0, y), 4.6, .75, boxstyle="round,pad=0,rounding_size=.2", fc="#1A2A36", ec=STEEL, lw=2, zorder=4))
    ax.add_patch(FancyBboxPatch((x0 + 1.0, y + .7), 2.4, .55, boxstyle="round,pad=0,rounding_size=.2", fc="#1A2A36", ec=STEEL, lw=2, zorder=4))
    for xr in (x0 + .9, x0 + 3.7):
        ax.add_patch(Circle((xr, y0 - .75), .38, fc="#0B1820", ec=STEEL, lw=2.2, zorder=5))
        mola(ax, y0 - .7, y, xr - .12, n=4, amp=.08, cor=KM, lw=1.8, vertical=True)
        ax.add_patch(Rectangle((xr + .08, y0 - .7), .12, (y - (y0 - .7)) * .6, color=HEAT, alpha=.8, zorder=4))


def q18():
    fig, ax = tela("O CARRO: CRÍTICO DE PROPÓSITO")
    ax.plot([-7.4, -.4], [-2.0, -2.0], color=STEEL, lw=2)
    ax.add_patch(Arc((-3.5, -2.0), 1.0, .5, theta1=0, theta2=180, color=STEEL, lw=2))
    carro(ax, -6.2, -.4, dy=.12)
    tt = np.linspace(0, 3, 400); z = [(.6, "GASTO", np.exp(-.5 * tt) * np.cos(5.6 * tt)), (2.8, "NO PONTO", (1 + 5.6 * tt) * np.exp(-5.6 * tt)), (5.0, "DURO DEMAIS", np.exp(-1.2 * tt))]
    for xx, lb, f in z:
        painel(ax, xx, -2.55, 2.0, .65, tt, f * .55, sx=2 / 3, rot=None, roty=None, hneg=.65)
        T(ax, xx + 1.0, -3.45, lb, WH, size=14, ha="center")
    cartao_peq(ax, 2)
    col(ax, [[("@CARRO + PESSOA: ", WH), ("m", MAS), ("=1100\\,\\mathrm{kg},\\;", WH), ("k", KM), ("=3{,}5\\cdot10^4\\,\\mathrm{N/m}", WH)],
             [("\\omega_0", VEL), ("=\\sqrt{3{,}5\\cdot10^4/1100}=5{,}64\\,\\mathrm{rad/s}", WH)],
             [("b_c", HEAT), ("=2\\sqrt{3{,}5\\cdot10^4\\cdot1100}=1{,}24\\cdot10^4\\,\\mathrm{kg/s}", WH)],
             "GASTO: QUICA · DURO: NÃO VOLTA A TEMPO", "PROJETO: CRÍTICO OU UM POUCO ABAIXO"], ys=LIN[1:6], size=22)
    salvar(fig, "18_B4-4_carro.jpg")


def espiral(nome, elev, azim, todos=False, leg=None):
    fig, ax = tela("ESPIRAL DE FASE (THREE.JS)")
    a3 = fig.add_axes([.08, .1, .84, .74], projection="3d"); a3.set_facecolor((0, 0, 0, 0)); a3.patch.set_alpha(0)
    a3.set_axis_off(); a3.view_init(elev=elev, azim=azim)
    T8 = 8.0
    def tubo(g, cor, lw, al=1, v0=0):
        t, x, v = sim(g, x0=.10, v0=v0, T=T8, n=4001); a3.plot(t, x, v / W0, color=cor, lw=lw, alpha=al)
    tubo(.15 * W0, X, 2.6)
    if todos:
        tubo(W0, X1, 2.2); tubo(2.0 * W0, X2, 2.2)
        tt = np.linspace(0, T8, 2000); a3.plot(tt, .10 * np.cos(W0 * tt), -.10 * np.sin(W0 * tt), color=GEO, lw=1, alpha=.3)
    for (p, q, cor) in (([0, T8 + .5], [0, 0], WH),):
        a3.plot(p, [0, 0], [0, 0], color=WH, lw=1.2)
    a3.plot([0, 0], [-.12, .12], [0, 0], color=X, lw=1.2); a3.plot([0, 0], [0, 0], [-.12, .12], color=VEL, lw=1.2)
    a3.set_xlim(0, T8); a3.set_ylim(-.11, .11); a3.set_zlim(-.11, .11); a3.set_box_aspect((2.2, 1, 1))
    if leg: T(ax, 0, -3.35, leg, WH, size=20, ha="center")
    T(ax, 6.4, 2.9, "γ = 0,15 ω₀", HEAT, size=15, ha="center")
    salvar(fig, nome)


def q22():
    fig, ax = tela("O MAPA DAS RAÍZES"); selo_em(ax)
    ox, oy, R = -3.2, -0.3, 2.2
    ax.plot([-7.2, -1.0], [oy, oy], color=DIM, lw=1.5); ax.plot([ox, ox], [-2.7, 2.1], color=DIM, lw=1.5)
    T(ax, ox + .15, oy - .35, "PARTE REAL: APAGA", HEAT, size=13); T(ax, ox + .15, -2.55, "PARTE IMAGINÁRIA: OSCILA", VEL, size=13)
    th = np.linspace(np.pi / 2, 3 * np.pi / 2, 200); ax.plot(ox + R * np.cos(th), oy + R * np.sin(th), color=VEL, lw=1.6, ls=(0, (5, 4)))
    th2 = np.linspace(np.pi / 2, .78 * np.pi, 80)
    for sg in (1, -1): ax.plot(ox + R * np.cos(th2), oy + sg * R * np.sin(th2), color=WH, lw=3, alpha=.5)
    for sg in (1, -1): ax.add_patch(Circle((ox + R * np.cos(.78 * np.pi), oy + sg * R * np.sin(.78 * np.pi)), .1, color=WH, zorder=6))
    for z, lb in ((.063, "ÁGUA"), (1.0, "ÓLEO")):
        aa = np.pi - np.arccos(z); px, py = ox + R * np.cos(aa), oy + R * np.sin(aa)
        ax.add_patch(Circle((px, py), .06, color=X, zorder=6)); T(ax, px - .2, py + .25, lb, X, size=13, ha="right")
    g = 25 / W0 * R; rmel = -(25 - np.sqrt(625 - 40)) / W0 * R
    ax.add_patch(Circle((ox + rmel, oy), .06, color=X2, zorder=6)); T(ax, ox + rmel - .1, oy - .32, "MEL", X2, size=13, ha="right")
    M(ax, ox - R + .35, oy - .5, [("-\\omega_0", VEL)], size=18, ha="center")
    ax.add_patch(Rectangle((-7, -3.25), 5.8, .12, color=HEAT, alpha=.35)); ax.add_patch(Rectangle((-7, -3.25), 2.2, .12, color=HEAT))
    M(ax, -7.2, -3.32, [("\\gamma", HEAT)], size=20, ha="right")
    col(ax, [[("r=-", WH), ("\\gamma", HEAT), ("\\pm i", WH), ("\\omega_d", VEL)], [("|r|^2=", WH), ("\\gamma^2", HEAT), ("+", WH), ("\\omega_d^2", VEL), ("=", WH), ("\\omega_0^2", VEL)],
             [("\\gamma", HEAT), ("=", WH), ("\\omega_0", VEL), ("@: AS RAÍZES COLIDEM", WH)], [("r_1\\cdot r_2=", WH), ("\\omega_0^2", VEL)],
             "UMA VAI PARA 0: MAIS FREIO, MAIS LENTO"], ys=LIN[1:6])
    salvar(fig, "22_B5-2_mapa_raizes.jpg")


def q23():
    fig, ax = tela("SÍNTESE")
    tt = np.linspace(0, 3, 400)
    for xc, nome, f in ((-5, "SUBCRÍTICO", np.exp(-.8 * tt) * np.cos(7 * tt)), (0, "CRÍTICO", (1 + 4 * tt) * np.exp(-4 * tt)), (5, "SUPERCRÍTICO", np.exp(-.9 * tt))):
        painel(ax, xc - 1.8, 1.2, 3.6, .9, tt, f * .85, sx=1.2, rot=None, roty=None, hneg=.9)
        T(ax, xc, -.05, nome, WH, size=16, ha="center")
    M(ax, 0, -.95, [("\\ddot{x}", ACC), ("+2", WH), ("\\gamma", HEAT), ("\\dot{x}", VEL), ("+", WH), ("\\omega_0^2", VEL), ("x", X), ("=0", WH)], size=28, ha="center")
    M(ax, 0, -1.7, [("r=-", WH), ("\\gamma", HEAT), ("\\pm", WH), ("<R", WH), ("\\gamma^2", HEAT), ("-", WH), ("\\omega_0^2", VEL), ("R>", WH)], size=28, ha="center")
    T(ax, 0, -2.4, "γ < ω₀ OSCILA · γ = ω₀ VOLTA MAIS RÁPIDO · γ > ω₀ ESCORRE", WH, size=19, ha="center")
    salvar(fig, "23_S1_sintese.jpg")


def q24():
    fig, ax = tela(None)
    T(ax, 0, 2.6, "E SE ALGUÉM EMPURRAR?", WH, size=32, ha="center")
    bancada_a(ax, -1.0, -2.0, d=.3, s=.8, liq="ÓLEO", cil=(-.9, .9), rot_m=None, rot_k=None, rot_b=None)
    ax.add_patch(Circle((3.6, -.6), .55, fill=False, ec=STEEL, lw=2.2, zorder=4)); ax.add_patch(Circle((3.6, -.6), .08, color=STEEL, zorder=5))
    ax.plot([3.6 + .55 * np.cos(2.2), 1.5], [-.6 + .55 * np.sin(2.2), -.6], color=STEEL, lw=2.4, zorder=4)
    ax.plot([1.3, 1.5], [-.6, -.6], color=STEEL, lw=2.4)
    T(ax, 3.6, .25, "MOTOR", GEO, size=14, ha="center")
    selo(ax, 0, -2.6, "PRÓXIMO VÍDEO: OSCILADOR FORÇADO", TURQ, size=17)
    salvar(fig, "24_S2_gancho_forcado.jpg")


def folha():
    fs = sorted(p for p in OUT.glob("[0-9][0-9]_*.jpg"))
    ims = [Image.open(p).resize((480, 270)) for p in fs]; c = 5; r = (len(ims) + c - 1) // c
    S = Image.new("RGB", (c * 490 + 10, r * 300 + 10), (8, 20, 28))
    from PIL import ImageDraw
    d = ImageDraw.Draw(S)
    for i, (im, p) in enumerate(zip(ims, fs)):
        x, y = 10 + (i % c) * 490, 10 + (i // c) * 300; S.paste(im, (x, y)); d.text((x, y + 272), p.stem, fill=(200, 210, 225))
    S.save(OUT / "00_folha_contato_v1_1.jpg", quality=90); print("ok folha")


if __name__ == "__main__":
    q01_02(); q03(); q04(); q05(); q06(); q07(); q08(); q09(); q10(); q11(); q12(); q13(); q14(); q15(); q16(); q17(); q18()
    espiral("19_B5-1_de_lado.jpg", 0, -90, leg="DE LADO: x(t)")
    espiral("20_B5-1_de_frente.jpg", 0, 0, todos=True, leg="DE FRENTE: O PLANO (x, v)")
    espiral("21_B5-1_funil.jpg", 22, -55, todos=True, leg="O FUNIL: A HÉLICE QUE ENCOLHE")
    q22(); q23(); q24(); folha()
