"""Quadros-alvo v3 do yt_0078 · FÍSICA II · EP. 06 · Oscilações amortecidas: os três regimes.
Amostra em matplotlib (posição, tamanho, cor). Coordenadas em unidades do Manim: 1 u = 120 px, origem no centro.
v2 (avaliação do preview v1): origens e centros em cruzamentos INTEIROS da retícula; cores por líquido
(ÁGUA / ÓLEO / MEL) nas cenas com mais de um líquido; degraus de conta que faltavam; vistas de lado e de frente
da espiral como projeções ortográficas exatas (no vídeo: Three.js com câmera ortográfica); carro passando a
lombada; motor puxando o suporte da mola (bancada do 2.2-T2).
Aparatos aparecem aqui em 2D chapado só como referência de posição; no vídeo são a camada Three.js ortográfica.
Uso: python3 qa22t1.py <pasta_saida> [prefixo ...]
"""
import sys
import matplotlib.patheffects as pe
sys.path.insert(0, __import__("os").path.dirname(__file__))
from base22 import *
from scipy.integrate import solve_ivp

HEAT = "#FF5A36"; CIA = "#35D9FF"; MAG = "#EA63FF"; FIS = "#5AA2FF"
LIQ = {"ÁGUA": "#6EC6FF", "ÓLEO": "#F2D16B", "MEL": "#C97A2B"}
mM, kK = 0.50, 20.0; W0 = np.sqrt(kK / mM); BC = 2 * np.sqrt(kK * mM)
GAM = {"ÁGUA": 0.40, "ÓLEO": W0, "MEL": 25.0}


def sim(g, x0=0.10, v0=0.0, T=12.0, n=6001):
    s = solve_ivp(lambda t, y: [y[1], -2 * g * y[1] - W0 ** 2 * y[0]], (0, T), [x0, v0], max_step=1e-3, rtol=1e-10, atol=1e-13, dense_output=True)
    t = np.linspace(0, T, n); y = s.sol(t); return t, y[0], y[1]


def col(ax, linhas, x=COLX, ys=LIN, size=26):
    for parts, y in zip(linhas, ys):
        if isinstance(parts, str):
            T(ax, x, y, parts, WH, size=size * .72)
        elif isinstance(parts, tuple) and parts and parts[0] == "sub":
            T(ax, x, y, parts[1], GEO, size=size * .55)
        else:
            M(ax, x, y - .1, parts, size=size)


def seta2(ax, x0, y0, x1, y1, cor, lw=1.6):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=6,
                arrowprops=dict(arrowstyle="<|-|>,head_width=.18,head_length=.3", color=cor, lw=lw, shrinkA=0, shrinkB=0))


def amortecedor(ax, piso, bx_dir, s, liq, cil0, cil1, desloc=0.0, rot=None):
    """haste do bloco até o pistão; cilindro fixo (cil0..cil1) com líquido."""
    yc = piso + s / 2; h = s * .9
    ax.add_patch(Rectangle((cil0, yc - h / 2), cil1 - cil0, h, fc=LIQ.get(liq, liq), alpha=.35, ec="none", zorder=2))
    ax.add_patch(Rectangle((cil0, yc - h / 2), cil1 - cil0, h, fill=False, ec=STEEL, lw=2.0, zorder=3))
    ax.plot([cil1, cil1 + .25], [yc, yc], color=STEEL, lw=2.4, zorder=3)
    ax.add_patch(Rectangle((cil1 + .25, piso), .14, s * 1.6, color=STEEL, zorder=3))
    xp = cil0 + .45 + desloc
    ax.plot([bx_dir, xp], [yc, yc], color=STEEL, lw=2.6, zorder=3)
    ax.add_patch(Rectangle((xp - .06, yc - h / 2 + .06), .12, h - .12, color="#C8D2E0", zorder=4))
    for yy in (-.22, 0, .22):
        ax.add_patch(Rectangle((xp - .07, yc + yy * s - .03), .14, .06, color=LIQ.get(liq, liq), zorder=5))
    return xp


def bancada_a(ax, piso, eq, d=0.0, s=0.8, liq="ÁGUA", parede=-7.4, cil=None, rot_m="m", rot_k="k", rot_b="b", lbl_eq=False, cor_bloco=None):
    ax.add_patch(Rectangle((parede - .16, piso), .16, s * 1.6, color=STEEL, zorder=3))
    cil = cil or (eq + 1.1, eq + 2.7)
    ax.plot([parede, cil[1] + .4], [piso, piso], color=STEEL, lw=2.0, zorder=3)
    bx = eq + d - s / 2
    mola(ax, parede, bx, piso + s / 2, n=9, amp=.14 * s / .8)
    ax.plot([eq, eq], [piso - .2, piso + s + .25], color=WH, lw=1.1, ls=(0, (4, 4)), alpha=.7, zorder=2)
    ax.add_patch(FancyBboxPatch((bx, piso), s, s, boxstyle="round,pad=0,rounding_size=.06", fc=BLOCO, ec=MAS, lw=2.2, zorder=4))
    xp = amortecedor(ax, piso, bx + s, s, liq, cil[0], cil[1], desloc=d)
    if rot_m: M(ax, eq + d, piso + s / 2 - .12, [(rot_m, MAS)], size=22 * (s / .8) ** .5, ha="center")
    if rot_k: M(ax, (parede + bx) / 2, piso + s + .2, [(rot_k, KM)], size=22, ha="center")
    if rot_b: M(ax, cil[1] + .75, piso + s / 2 - .12, [(rot_b, HEAT)], size=22, ha="center")
    if lbl_eq: M(ax, eq, piso + s + .45, [("x", X), ("=0", WH)], size=18, ha="center")
    return bx, xp


def painel(ax, ox, oy, L, h, f_t, xs, cor=X, sx=1.0, sy=1.0, lw=3.2, ls="-", alpha=1, eix=True, rot="t", roty=(("x", X),), hneg=None, z=4):
    if eix:
        ax.plot([ox, ox + L], [oy, oy], color=DIM, lw=1.5, zorder=3)
        seta(ax, ox + L - .05, oy, .25, 0, DIM, lw=1.5, hw=.18, hl=.35)
        ax.plot([ox, ox], [oy - (hneg if hneg is not None else h), oy + h], color=DIM, lw=1.5, zorder=3)
        if roty: M(ax, ox - .2, oy + h - .1, list(roty), size=19, ha="right")
        if rot: M(ax, ox + L + .4, oy - .12, [(rot, WH)], size=19, ha="center")
    if f_t is not None:
        ax.plot(ox + f_t * sx, oy + xs * sy, color=cor, lw=lw, ls=ls, alpha=alpha, zorder=z, solid_capstyle="round")


def ticks(ax, ox, oy, vals, sx, fmt="{:g}", unit="s", size=14):
    """marcas NO eixo t e números logo abaixo dele (só onde a curva passa por cima)."""
    for v in vals:
        x = ox + v * sx; ax.plot([x, x], [oy - .07, oy + .07], color=DIM, lw=1.3, zorder=3)
        T(ax, x, oy - .27, fmt.format(v).replace(".", ","), DIM, size=size, ha="center", bold=False).set_path_effects([pe.withStroke(linewidth=4, foreground="#081A22")])
    if unit: T(ax, ox + vals[-1] * sx + .27, oy - .27, unit, DIM, size=size, bold=False)


def selo_em(ax):
    selo(ax, 0, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ, size=15)


EM = ["COM ATRITO, A AMPLITUDE DIMINUI", "A ENERGIA MECÂNICA NÃO SE CONSERVA", "O AMORTECEDOR TIRA O BALANÇO DO CARRO"]


def cartao_peq(ax, ok):
    """slot fixo do mini-cartão (v2): x de 4,2 a 7,6, y de 2,0 a 3,2; texto 14 px."""
    x0, y0, w, h = 4.0, 3.2, 3.6, 1.2
    ax.add_patch(FancyBboxPatch((x0, y0 - h), w, h, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=GEO, lw=1.4, zorder=7, alpha=.95))
    T(ax, x0 + .14, y0 - .17, "ENSINO MÉDIO", GEO, size=10, z=8)
    for i, l in enumerate(EM):
        yy = y0 - .47 - .26 * i
        T(ax, x0 + .16, yy, l, WH if i == ok else GEO, size=10, z=8)
        if i == ok: T(ax, x0 + w - .22, yy, "✓", TURQ, size=15, ha="center", z=8)


# bancada única do bloco B1 (B1-1 a B1-3, B3-1): água, piso −3, equilíbrio x = −5
B1 = dict(piso=-3.0, eq=-5.0, s=.8, cil=(-3.6, -1.6), parede=-7.4)


# ═══════════════ quadros ═══════════════
def q01_02():
    for nome, tt, cong in (("01_H1_antes_de_soltar.jpg", 0.0, False), ("02_H1_congelado_2s.jpg", 2.1, True)):
        fig, ax = tela(None)
        for piso, liq in ((2.0, "ÁGUA"), (0.0, "ÓLEO"), (-2.0, "MEL")):
            t, x, v = sim(GAM[liq], T=3.2, n=3201); i = int(round(tt * 1000))
            d = x[i] * 12                   # 10 cm = 1,2 u
            bancada_a(ax, piso, -2.0, d=d, s=.7, liq=liq, cil=(-0.6, 2.6), rot_m=None, rot_k=None, rot_b=None)
            T(ax, 3.6, piso + .35, liq, LIQ[liq], size=18)
            if not cong:
                seta2(ax, -2.0, piso + 1.05, -0.8, piso + 1.05, WH, lw=1.3)
                T(ax, -1.4, piso + 1.3, "10 cm", WH, size=13, ha="center")
        T(ax, 0, -3.2, "QUAL DELES PARA PRIMEIRO?" if cong else "SÓ MUDA O LÍQUIDO", WH, size=22, ha="center")
        T(ax, 6.0, 3.0, "t = 2,1 s" if cong else "t = 0", VEL, size=20, ha="center")
        salvar(fig, nome)


def q03():
    fig, ax = tela(None)
    T(ax, 0, 2.55, "FÍSICA II · EP. 06", TURQ, size=20, ha="center")
    T(ax, 0, 1.75, "OSCILAÇÕES AMORTECIDAS:", WH, size=40, ha="center")
    T(ax, 0, 1.0, "OS TRÊS REGIMES", WH, size=40, ha="center")
    T(ax, 0, .2, "NESTE VÍDEO: COMO, E DE QUANTOS JEITOS, UMA OSCILAÇÃO PARA", GEO, size=18, ha="center")
    bancada_a(ax, -3.0, -2.0, d=.7, s=.7, liq="ÁGUA", parede=-5.4, cil=(-0.6, 2.6), rot_m=None, rot_k=None, rot_b=None)
    M(ax, 4.6, -2.75, [("\\ddot{x}", ACC), ("+", WH), ("\\omega_0^2", VEL), ("x", X), ("=0", WH)], size=24, ha="center")
    salvar(fig, "03_A1_titulo.jpg")


def q04():
    fig, ax = tela("COMO VOCÊ VIU NO ENSINO MÉDIO")
    ax.add_patch(FancyBboxPatch((-4.0, -1.5), 8.0, 4.0, boxstyle="round,pad=0,rounding_size=.12", fc="#0A1E28", ec=GEO, lw=1.6, zorder=5, alpha=.95))
    T(ax, -3.7, 2.15, "ENSINO MÉDIO", GEO, size=13, z=6)
    for i, l in enumerate(EM):
        T(ax, -2.2, 1.3 - .9 * i, l, WH, size=19, z=6)
    tt = np.linspace(0, 1, 100)
    ax.plot(-3.5 + .9 * tt, 1.3 + .25 * np.exp(-3 * tt) * np.cos(14 * tt), color=X, lw=2, zorder=6)
    for j, hh in enumerate((.42, .28, .14)):                       # barrinha K+U que encolhe
        ax.add_patch(Rectangle((-3.45 + .3 * j, .2), .2, hh, color=CIA, zorder=6))
    ax.add_patch(FancyBboxPatch((-3.55, -.6), .95, .25, boxstyle="round,pad=0,rounding_size=.08", fc="#1A2A36", ec=STEEL, lw=1.6, zorder=6))
    ax.add_patch(FancyBboxPatch((-3.35, -.4), .5, .18, boxstyle="round,pad=0,rounding_size=.06", fc="#1A2A36", ec=STEEL, lw=1.6, zorder=6))
    for xr in (-3.35, -2.8): ax.add_patch(Circle((xr, -.67), .1, fc="#0B1820", ec=STEEL, lw=1.6, zorder=7))
    selo(ax, 0, -2.3, "ENSINO SUPERIOR: COMO ELA DIMINUI? E POR QUE EXISTEM TRÊS JEITOS DE PARAR?", TURQ, size=15)
    salvar(fig, "04_R1_ensino_medio.jpg")


def q05():
    fig, ax = tela("A FORÇA DO AMORTECEDOR")
    d = .25; piso, s = B1["piso"], B1["s"]
    bx, xp = bancada_a(ax, piso, B1["eq"], d=d, s=s, liq="ÁGUA", cil=B1["cil"])
    yA = piso + s + .3
    seta(ax, B1["eq"] + d, yA, .9, 0, VEL, lw=2.8, hw=.24, hl=.45); M(ax, B1["eq"] + d + 1.05, yA - .1, [("v", VEL)], size=22)
    seta(ax, -2.4, yA, -.9, 0, HEAT, lw=2.8, hw=.24, hl=.45); M(ax, -2.25, yA - .1, [("F_b", HEAT)], size=22)
    moldura(ax, -4.0, -1.2, 0.0, 1.8)
    ax.plot([-4.0, xp - .1], [-1.2, piso + s * .95], color=MOLD, lw=.9, alpha=.7); ax.plot([0.0, xp + .1], [-1.2, piso + s * .95], color=MOLD, lw=.9, alpha=.7)
    ax.add_patch(Rectangle((-3.7, -.95), 3.4, 2.2, fc=LIQ["ÁGUA"], alpha=.3, ec=STEEL, lw=2, zorder=3))
    ax.add_patch(Rectangle((-2.15, -.8), .3, 1.9, color="#C8D2E0", zorder=4))
    ax.plot([-3.7, -2.15], [.15, .15], color=STEEL, lw=3, zorder=4)
    for yy in (-.45, .15, .75):
        ax.add_patch(Rectangle((-2.2, yy - .07), .4, .14, color=LIQ["ÁGUA"], zorder=5))
        seta(ax, -1.55, yy, -.95, 0, WH, lw=1.2, hw=.12, hl=.22)
    T(ax, -2.0, 1.52, "PISTÃO COM FURINHOS", GEO, size=14, ha="center")
    col(ax, [[("F_b", HEAT), ("=-", WH), ("b", HEAT), ("\\,v", VEL)], "SINAL: SEMPRE CONTRA A VELOCIDADE",
             [("b", HEAT), ("@: CONSTANTE DE AMORTECIMENTO", WH)], [("[b]=\\mathrm{N/(m/s)}=\\mathrm{kg/s}", WH)],
             "VALE PARA FLUIDO VISCOSO E VELOCIDADE PEQUENA"])
    salvar(fig, "05_B1-1_forca_amortecedor.jpg")


def q06():
    fig, ax = tela("A EQUAÇÃO: DUAS TAXAS")
    d = .6; piso, s = B1["piso"], B1["s"]
    bancada_a(ax, piso, B1["eq"], d=d, s=s, liq="ÁGUA", cil=B1["cil"])
    yA = piso + s + .3
    seta(ax, B1["eq"] + d, yA, -.9, 0, FIS, lw=2.6, hw=.22, hl=.4); M(ax, B1["eq"] + d - .45, yA + .2, [("-kx", FIS)], size=19, ha="center")
    seta(ax, -2.6, yA, -.9, 0, HEAT, lw=2.6, hw=.22, hl=.4); M(ax, -3.05, yA + .2, [("-b\\dot{x}", HEAT)], size=19, ha="center")
    ax.plot([-5.2, -2.8], [1.0, 1.0], color=GEO, lw=2); ax.plot([-4.0, -4.0], [1.0, 0.0], color=GEO, lw=2); ax.plot([-4.5, -3.5], [0, 0], color=GEO, lw=2)
    for xx, cc, tx in ((-5.2, VEL, "\\omega_0"), (-2.8, HEAT, "\\gamma")):
        ax.add_patch(Arc((xx, 1.0), .9, .6, theta1=180, theta2=360, color=GEO, lw=2)); M(ax, xx, .85, [(tx, cc)], size=22, ha="center")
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
    ox, oy = -7.0, 0.0; sx = 2.0; sy = 2.0 / .10
    tc = 1.3; i = int(tc * 1000)
    painel(ax, ox, oy, 6.3, 2.2, t[:i + 1], E[:i + 1], cor=WH, sx=sx, sy=sy, roty=(("E", WH),), hneg=.1)
    ticks(ax, ox, oy, [1, 2, 3], sx)
    T(ax, ox - .15, oy + 2.0, "0,10 J", DIM, size=13, ha="right", bold=False)
    iz = [j for j in range(1, i) if v[j - 1] * v[j] <= 0]
    for j in iz: ax.add_patch(Circle((ox + t[j] * sx, oy + E[j] * sy), .06, color=X, zorder=5))
    ax.add_patch(Circle((ox + tc * sx, oy + E[i] * sy), .08, color=TURQ, zorder=6))
    bancada_a(ax, B1["piso"], B1["eq"], d=x[i] * 12, s=B1["s"], liq="ÁGUA", cil=B1["cil"], rot_m=None, rot_k=None, rot_b=None)
    K, U = .5 * mM * v[i] ** 2, .5 * kK * x[i] ** 2
    ax.add_patch(Rectangle((-0.9, -3.0), .4, U * sy, color=MAG, zorder=4)); ax.add_patch(Rectangle((-0.9, -3.0 + U * sy), .4, K * sy, color=CIA, zorder=4))
    ax.add_patch(Rectangle((-0.9, -3.0), .4, 2.0, fill=False, ec=DIM, lw=1, ls=":", zorder=4))
    M(ax, -.4, -2.95, [("U", MAG)], size=17); M(ax, -.4, -3.0 + U * sy + K * sy / 2 - .1, [("K", CIA)], size=17)
    cartao_peq(ax, 1)
    col(ax, [[("E=\\frac{1}{2}", WH), ("m", MAS), ("\\dot{x}^2", VEL), ("+\\frac{1}{2}", WH), ("k", KM), ("x^2", X)],
             [("dE/dt=", WH), ("m", MAS), ("\\dot{x}", VEL), ("\\ddot{x}", ACC), ("+", WH), ("k", KM), ("x", X), ("\\dot{x}", VEL)],
             [("dE/dt=", WH), ("\\dot{x}", VEL), ("(", WH), ("m", MAS), ("\\ddot{x}", ACC), ("+", WH), ("k", KM), ("x", X), (")", WH)],
             [("m", MAS), ("\\ddot{x}", ACC), ("+", WH), ("k", KM), ("x", X), ("=-", WH), ("b", HEAT), ("\\dot{x}", VEL)],
             [("dE/dt=-", WH), ("b", HEAT), ("\\dot{x}^2", VEL), ("=-", WH), ("b", HEAT), ("v^2", VEL), ("\\leq 0", WH)],
             [("@ZERA ONDE ", WH), ("v", VEL), ("=0", WH), ("@: A ESCADA", WH)]], ys=[1.5, .75, 0, -.75, -1.5, -2.25])
    salvar(fig, "07_B1-3_energia_escada.jpg")


def q08():
    fig, ax = tela("O CHUTE EXPONENCIAL")
    tt = np.linspace(0, 5.5, 400)
    painel(ax, -7, 1.0, 5.6, 1.1, tt, 1.0 * np.exp(-.6 * tt), cor=WH, roty=(("e^{rt}", WH),), hneg=.2)
    M(ax, -4.6, 2.3, [("r", WH), ("@ REAL, NEGATIVO", GEO)], size=20, ha="center")
    painel(ax, -7, -2.0, 5.6, 1.1, tt, 1.0 * np.exp(-.35 * tt) * np.cos(4 * tt), cor=X, roty=(("x", X),))
    for sg in (1, -1): ax.plot(-7 + tt, -2.0 + sg * np.exp(-.35 * tt), color=HEAT, lw=1.4, ls=(0, (4, 3)), zorder=3)
    M(ax, -4.6, -.7, [("r", WH), ("@ COM PARTE IMAGINÁRIA", GEO)], size=20, ha="center")
    col(ax, [[("x", X), ("=e^{rt}", WH)], [("\\dot{x}", VEL), ("=re^{rt}\\quad", WH), ("\\ddot{x}", ACC), ("=r^2e^{rt}", WH)],
             [("r^2e^{rt}+2", WH), ("\\gamma", HEAT), ("re^{rt}+", WH), ("\\omega_0^2", VEL), ("e^{rt}=0", WH)],
             [("e^{rt}(r^2+2", WH), ("\\gamma", HEAT), ("r+", WH), ("\\omega_0^2", VEL), (")=0", WH)],
             [("r^2+2", WH), ("\\gamma", HEAT), ("r+", WH), ("\\omega_0^2", VEL), ("=0", WH)],
             "EQUAÇÃO CARACTERÍSTICA"])
    salvar(fig, "08_B2-1_chute_exponencial.jpg")


def q09():
    fig, ax = tela("UM DISCRIMINANTE, TRÊS REGIMES"); selo_em(ax)
    moldura(ax, -5.0, 1.0, -3.0, 2.0); M(ax, -4.0, 1.38, [("\\gamma^2", HEAT), ("-", WH), ("\\omega_0^2", VEL)], size=24, ha="center")
    tt = np.linspace(0, 1.8, 300)
    regs = [(-6.0, "< 0", "SUBCRÍTICO", np.exp(-1.2 * tt) * np.cos(9 * tt)), (-3.5, "= 0", "CRÍTICO", (1 + 4 * tt) * np.exp(-4 * tt)),
            (-1.0, "> 0", "SUPERCRÍTICO", np.exp(-1.0 * tt))]
    for xc, sig, nome, f in regs:
        ax.plot([-4.0, xc], [1.0, .1], color=GEO, lw=1.6)
        M(ax, xc, -.35, [(sig, WH)], size=20, ha="center")
        painel(ax, xc - 1.0, -2.0, 1.75, .75, tt, f * .7, cor=X, sx=1.75 / 1.8, rot=None, roty=None, hneg=.6)
        T(ax, xc, -3.1, nome, WH, size=16, ha="center")
    col(ax, [[("r=\\frac{-2\\gamma\\pm\\sqrt{4\\gamma^2-4\\omega_0^2}}{2}", WH)],
             [("\\sqrt{4\\gamma^2-4\\omega_0^2}=2", WH), ("<R", WH), ("\\gamma^2", HEAT), ("-", WH), ("\\omega_0^2", VEL), ("R>", WH)],
             [("r=\\frac{-2\\gamma\\pm2\\sqrt{\\gamma^2-\\omega_0^2}}{2}", WH)],
             [("r=-", WH), ("\\gamma", HEAT), ("\\pm", WH), ("<R", WH), ("\\gamma^2", HEAT), ("-", WH), ("\\omega_0^2", VEL), ("R>", WH)],
             [("\\gamma^2-\\omega_0^2", WH), ("@: QUEM GANHA A DISPUTA", WH)], [("\\gamma<\\omega_0\\;\\cdot\\;\\gamma=\\omega_0\\;\\cdot\\;\\gamma>\\omega_0", WH)],
             [("\\gamma", HEAT), ("=", WH), ("\\omega_0", VEL), ("\\Rightarrow", WH), ("b", HEAT), ("/2", WH), ("m", MAS), ("=\\sqrt{k/m}", WH)],
             [("b_c", HEAT), ("=2", WH), ("m", MAS), ("\\sqrt{k/m}=2", WH), ("<R", WH), ("k", KM), ("m", MAS), ("R>", WH)]],
        ys=[2.3, 1.45, .7, -.1, -.8, -1.5, -2.25, -3.0], size=24)
    salvar(fig, "09_B2-2_tres_regimes.jpg")


def q10():
    fig, ax = tela("SUBCRÍTICO: O COSSENO DENTRO DA ENVOLTÓRIA")
    g = GAM["ÁGUA"]; t, x, v = sim(g, T=6, n=6001); ox, oy = -7.0, 1.0; sy = 1.6 / .10
    painel(ax, ox, oy, 6.2, 1.8, t, x, sx=1.0, sy=sy); ticks(ax, ox, oy, [1, 2, 3, 4, 5, 6], 1.0)
    for sg in (1, -1): ax.plot(ox + t, oy + sg * .10 * np.exp(-g * t) * sy, color=HEAT, lw=1.8, ls=(0, (5, 4)), zorder=3)
    M(ax, ox + 3.6, oy + .95, [("+A", X), ("e^{-\\gamma t}", HEAT)], size=19); M(ax, ox + 3.6, oy - 1.1, [("-A", X), ("e^{-\\gamma t}", HEAT)], size=19)
    i = int(6.0 * 1000); bancada_a(ax, B1["piso"], B1["eq"], d=x[i] * 12, s=B1["s"], liq="ÁGUA", cil=B1["cil"], rot_m=None, rot_k=None, rot_b=None)
    cartao_peq(ax, 0)
    col(ax, [[("\\gamma", HEAT), ("<", WH), ("\\omega_0", VEL), ("\\Rightarrow", WH), ("\\gamma^2", HEAT), ("-", WH), ("\\omega_0^2", VEL), ("<0", WH)],
             [("\\sqrt{\\gamma^2-\\omega_0^2}=\\sqrt{-(\\omega_0^2-\\gamma^2)}=i\\sqrt{\\omega_0^2-\\gamma^2}", WH)],
             [("r=-", WH), ("\\gamma", HEAT), ("\\pm i", WH), ("\\omega_d", VEL)],
             [("\\omega_d", VEL), ("=", WH), ("<R", WH), ("\\omega_0^2", VEL), ("-", WH), ("\\gamma^2", HEAT), ("R>", WH)],
             [("e^{i\\theta}=\\cos\\theta+i\\,\\mathrm{sen}\\,\\theta", WH)],
             [("e^{rt}=e^{-\\gamma t}\\,e^{\\pm i\\omega_d t}", WH)],
             [("x(t)", X), ("=", WH), ("A", X), ("e^{-\\gamma t}\\cos(", WH), ("\\omega_d", VEL), ("t+", WH), ("\\varphi", ANG), (")", WH)],
             [("@ENVOLTÓRIA: ", WH), ("\\pm A", X), ("e^{-\\gamma t}", HEAT)]],
        ys=[1.5, .85, .2, -.45, -1.1, -1.75, -2.4, -3.05], size=23)
    salvar(fig, "10_B3-1_envoltoria.jpg")


def q11():
    fig, ax = tela("A FREQUÊNCIA TAMBÉM CAI"); selo_em(ax)
    cx, cy, R = -6.0, -2.0, 3.0; th = np.linspace(0, np.pi / 2, 200)
    ax.plot(cx + R * np.cos(th), cy + R * np.sin(th), color=VEL, lw=2.4, zorder=4)
    ax.plot([cx, cx + R + .5], [cy, cy], color=DIM, lw=1.5); ax.plot([cx, cx], [cy, cy + R + .5], color=DIM, lw=1.5)
    M(ax, cx + R + .7, cy - .15, [("\\gamma", HEAT)], size=22); M(ax, cx, cy + R + .65, [("\\omega_d", VEL)], size=22, ha="center")
    a = np.radians(55); px, py = cx + R * np.cos(a), cy + R * np.sin(a)
    ax.plot([cx, px], [cy, py], color=VEL, lw=1.8, ls=(0, (4, 3))); ax.plot([px, px], [cy, py], color=VEL, lw=2.6); ax.plot([cx, px], [cy, cy], color=HEAT, lw=3.2)
    ax.add_patch(Circle((px, py), .09, color=WH, zorder=6))
    M(ax, (cx + px) / 2 - .35, (cy + py) / 2 + .1, [("\\omega_0", VEL)], size=20, ha="center")
    M(ax, (cx + px) / 2, cy - .45, [("\\gamma", HEAT)], size=20, ha="center"); M(ax, px + .3, (cy + py) / 2 - .1, [("\\omega_d", VEL)], size=20)
    for zz, lb in ((.063, "ÁGUA"), (.2, "0,2 ω₀")):
        aa = np.arccos(zz); ax.add_patch(Circle((cx + R * np.cos(aa), cy + R * np.sin(aa)), .06, color=LIQ["ÁGUA"] if lb == "ÁGUA" else WH, zorder=6))
        T(ax, cx + R * np.cos(aa) + .12, cy + R * np.sin(aa) + .22, lb, LIQ["ÁGUA"] if lb == "ÁGUA" else WH, size=13)
    col(ax, [[("\\omega_d", VEL), ("<", WH), ("\\omega_0", VEL)], [("\\omega_d^2", VEL), ("+", WH), ("\\gamma^2", HEAT), ("=", WH), ("\\omega_0^2", VEL)],
             [("\\omega_0^2", VEL), ("=", WH), ("k", KM), ("/", WH), ("m", MAS), ("=20/0{,}50=40", WH)],
             [("\\gamma", HEAT), ("=", WH), ("b", HEAT), ("/2", WH), ("m", MAS), ("=0{,}40/1{,}0=0{,}40\\Rightarrow", WH), ("\\gamma^2", HEAT), ("=0{,}16", WH)],
             [("@ÁGUA: ", WH), ("\\omega_d", VEL), ("=\\sqrt{40-0{,}16}=6{,}312\\,\\mathrm{rad/s}", WH)],
             [("\\omega_0", VEL), ("=6{,}325\\,\\mathrm{rad/s}", WH), ("@: 0,2 % MAIS LENTO", WH)],
             [("\\gamma", HEAT), ("\\to", WH), ("\\omega_0", VEL), ("\\Rightarrow", WH), ("\\omega_d", VEL), ("\\to 0", WH)]],
        ys=[2.25, 1.5, .75, 0, -.75, -1.5, -2.25], size=24)
    salvar(fig, "11_B3-2_quarto_de_circulo.jpg")


def q12():
    fig, ax = tela("CONDIÇÕES INICIAIS")
    g = GAM["ÁGUA"]; ox, oy = -7.0, 1.0; sx = 2.0; sy = 1.6 / .10
    t, x, v = sim(g, x0=.06, v0=0, T=3.0, n=3001); painel(ax, ox, oy, 6.3, 1.8, t, x, sx=sx, sy=sy)
    t, x2, v2 = sim(g, x0=.06, v0=.40, T=3.0, n=3001); ax.plot(ox + t * sx, oy + x2 * sy, color=X1, lw=3, ls=(0, (6, 3)), zorder=4)
    ticks(ax, ox, oy, [1, 2, 3], sx)
    ax.plot([ox, ox + .3], [oy + .06 * sy, oy + .06 * sy + .40 * .3 / sx * sy], color=WH, lw=1.6, zorder=5)
    ax.plot([ox, ox + .35], [oy + .06 * sy] * 2, color=WH, lw=1.6, zorder=5)
    M(ax, ox + t[-1] * sx + .15, oy + x[-1] * sy - .45, [("v_0=0", X)], size=17)
    M(ax, ox + t[-1] * sx + .15, oy + x2[-1] * sy + .25, [("v_0=40\\,\\mathrm{cm/s}", X1)], size=17)
    bancada_a(ax, B1["piso"], B1["eq"], d=.72, s=B1["s"], liq="ÁGUA", cil=B1["cil"], rot_m=None, rot_k=None, rot_b=None)
    T(ax, -4.2, -3.45, "A MESMA BANCADA, SOLTA DE DOIS JEITOS", GEO, size=14, ha="center")
    col(ax, [[("x=e^{-\\gamma t}[C_1\\cos", WH), ("\\omega_d", VEL), ("t+C_2\\,\\mathrm{sen}", WH), ("\\omega_d", VEL), ("t]", WH)],
             [("x(0)=C_1=", WH), ("x_0", X)], [("\\dot{x}(0)=-", WH), ("\\gamma", HEAT), ("C_1+", WH), ("\\omega_d", VEL), ("C_2=", WH), ("v_0", VEL)],
             [("C_2=(", WH), ("v_0", VEL), ("+", WH), ("\\gamma", HEAT), ("x_0", X), (")/", WH), ("\\omega_d", VEL)],
             [("x(t)=e^{-\\gamma t}[", WH), ("x_0", X), ("\\cos", WH), ("\\omega_d", VEL), ("t", WH)],
             [("+\\frac{v_0+\\gamma x_0}{\\omega_d}\\mathrm{sen}\\,\\omega_d t]", WH)]], ys=LIN[1:7], size=24)
    salvar(fig, "12_B3-3_condicoes_iniciais.jpg")


def q13():
    fig, ax = tela("TEMPO DE DECAIMENTO: AMPLITUDE E ENERGIA")
    g = .40; tt = np.linspace(0, 6, 600); ox = -7.0
    painel(ax, ox, 1.0, 6.2, 1.8, tt, 1.6 * np.exp(-g * tt), roty=(("A(t)", X),), hneg=.1)
    painel(ax, ox, -3.0, 6.2, 1.8, tt, 1.6 * np.exp(-2 * g * tt), cor=WH, roty=(("\\bar{E}", WH),), hneg=.1)
    t, x, v = sim(g, T=6, n=6001); E = (.5 * mM * v ** 2 + .5 * kK * x ** 2) / .1 * 1.6
    ax.plot(ox + t, -3.0 + E, color=WH, lw=1.1, alpha=.45, zorder=3)
    for y0, tc, cor, lb in ((1.0, 2.5, X, "A_0/e"), (-3.0, 1.25, WH, "E_0/e")):
        ax.plot([ox + tc] * 2, [y0, y0 + 1.6 / np.e], color=cor, lw=1.4, ls=":"); ax.plot([ox, ox + tc], [y0 + 1.6 / np.e] * 2, color=cor, lw=1.2, ls=":")
        M(ax, ox - .12, y0 + 1.6 / np.e - .1, [(lb, cor)], size=16, ha="right")
    ax.plot([ox + 2.5] * 2, [-3.0, 1.0], color=GEO, lw=1, ls=(0, (2, 4)))
    ticks(ax, ox, -3.0, [1, 2, 3, 4, 5, 6], 1.0)
    M(ax, ox + 2.5, 2.85, [("\\tau=2{,}5\\,\\mathrm{s}", VEL)], size=19, ha="center"); M(ax, ox + 1.25, -1.05, [("\\tau_E=1{,}25\\,\\mathrm{s}", VEL)], size=19, ha="center")
    col(ax, [[("A(t)=", X), ("A_0", X), ("e^{-\\gamma t}", WH)], [("\\tau", VEL), ("=1/", WH), ("\\gamma", HEAT)],
             [("@ÁGUA: ", WH), ("\\tau", VEL), ("=1/0{,}40=2{,}5\\,\\mathrm{s}", WH)],
             [("\\bar{E}\\approx\\frac{1}{2}", WH), ("k", KM), ("A_0^2", X), ("e^{-2\\gamma t}", WH)],
             [("@ENERGIA: ", WH), ("\\tau_E", VEL), ("=1/(2", WH), ("\\gamma", HEAT), (")=1/0{,}80=1{,}25\\,\\mathrm{s}", WH)]], ys=LIN[1:6])
    salvar(fig, "13_B3-4_decaimento.jpg")


def q14():
    fig, ax = tela("DECREMENTO LOGARÍTMICO")
    g = GAM["ÁGUA"]; t, x, v = sim(g, T=6, n=6001); ox, oy = -7.0, 0.0; sy = 2.2 / .10
    painel(ax, ox, oy, 6.2, 2.4, t, x, sx=1.0, sy=sy, hneg=2.4); ticks(ax, ox, oy, [1, 2, 3, 4, 5, 6], 1.0)
    pk = [i for i in range(1, len(t) - 1) if x[i] > x[i - 1] and x[i] > x[i + 1] and x[i] > 0][:2]
    for i, lb in zip(pk, ("x_n", "x_{n+1}")):
        xs = ox + t[i] + .16; seta2(ax, xs, oy + .02, xs, oy + x[i] * sy, X, lw=1.4)
        M(ax, xs + .12, oy + x[i] * sy * .5 - .1, [(lb, X)], size=19)
    y_r = oy + x[pk[0]] * sy + .35; ax.plot([ox + t[pk[0]], ox + t[pk[1]]], [y_r, y_r], color=VEL, lw=2)
    M(ax, ox + (t[pk[0]] + t[pk[1]]) / 2, y_r + .15, [("T_d", VEL)], size=19, ha="center")
    T(ax, -4.0, 2.85, "1 · 0,67 · 0,45 · 0,30 …", X, size=17, ha="center")
    col(ax, [[("x_{n+1}", X), ("/", WH), ("x_n", X), ("=e^{-\\gamma T_d}", WH)],
             [("\\delta=\\ln(", WH), ("x_n", X), ("/", WH), ("x_{n+1}", X), (")=", WH), ("\\gamma", HEAT), ("T_d", VEL)],
             [("T_d", VEL), ("=2\\pi/", WH), ("\\omega_d", VEL), ("=2\\pi/6{,}312=0{,}996\\,\\mathrm{s}", WH)],
             [("@ÁGUA: ", WH), ("\\delta=0{,}40\\cdot 0{,}996=0{,}398", WH)], [("e^{-0{,}398}=0{,}67", WH)],
             [("\\ln 2/\\delta=0{,}693/0{,}398=1{,}7", WH)], "METADE EM 1,7 OSCILAÇÕES"], ys=LIN[1:8])
    salvar(fig, "14_B3-5_decremento.jpg")


def q15():
    fig, ax = tela("SUPERCRÍTICO: A LENTA MANDA")
    g = 25.0; b = np.sqrt(g * g - W0 ** 2); C1 = (g + b) * .1 / (2 * b); C2 = -(g - b) * .1 / (2 * b)
    tt = np.linspace(0, 6, 3000); ox, oy = -7.0, -3.0; sy = 3.0 / .10
    painel(ax, ox, oy, 6.2, 3.4, tt, C1 * np.exp((-g + b) * tt) + C2 * np.exp((-g - b) * tt), sy=sy, hneg=.3, cor=X)
    ax.plot(ox + tt, oy + C1 * np.exp((-g + b) * tt) * sy, color=HEAT, lw=1.6, ls=(0, (5, 4)), alpha=.8, zorder=5)
    ticks(ax, ox, oy, [1, 2, 3, 4, 5, 6], 1.0)
    M(ax, ox + 2.6, oy + .9, [("@LENTA: ", HEAT), ("C_1e^{-0{,}81t}", HEAT)], size=19)
    # janela "PRIMEIROS 0,1 s": t de 0 a 0,1 s, x de 9,0 a 10,2 cm (curvas recortadas na janela)
    wx, wy, ww, wh = -4.0, -1.2, 3.0, 1.4
    win = FancyBboxPatch((wx, wy), ww, wh, boxstyle="round,pad=0,rounding_size=.08", fc="#081A22", ec=GEO, lw=1.4, zorder=6); ax.add_patch(win)
    tq = np.linspace(0, .1, 400); k_t = ww / .1; k_x = wh / .012
    for f, cor, ls in ((C1 * np.exp((-g + b) * tq), HEAT, (0, (5, 4))), (C1 * np.exp((-g + b) * tq) + C2 * np.exp((-g - b) * tq), X, "-")):
        ln, = ax.plot(wx + tq * k_t, wy + (f - .090) * k_x, color=cor, lw=2.4 if ls == "-" else 1.6, ls=ls, zorder=7); ln.set_clip_path(win)
    M(ax, wx + ww / 2, wy + wh + .15, [("@PRIMEIROS ", GEO), ("0{,}1\\,\\mathrm{s}", GEO)], size=13, ha="center")
    M(ax, wx, wy - .42, [("@RÁPIDA: ", HEAT), ("C_2e^{-49t}", HEAT), ("@ SÓ ARREDONDA A LARGADA", GEO)], size=14)
    bancada_a(ax, 1.0, -5.0, d=.6, s=.56, liq="MEL", parede=-7.4, cil=(-3.6, -2.3), rot_m=None, rot_k=None, rot_b=None)
    col(ax, [[("\\gamma", HEAT), ("\\!>\\!", WH), ("\\omega_0", VEL), ("@:  ", WH), ("\\beta", HEAT), ("=\\sqrt{\\gamma^2-\\omega_0^2}<", WH), ("\\gamma", HEAT)],
             [("r_1=-(", WH), ("\\gamma-\\beta", HEAT), (")\\quad r_2=-(", WH), ("\\gamma+\\beta", HEAT), (")", WH)],
             [("x=C_1e^{-(\\gamma-\\beta)t}+C_2e^{-(\\gamma+\\beta)t}", WH)],
             [("@MEL: ", WH), ("\\gamma", HEAT), ("=", WH), ("b", HEAT), ("/2", WH), ("m", MAS), ("=25/1{,}0=25\\,\\mathrm{s^{-1}}", WH)],
             [("\\beta", HEAT), ("=\\sqrt{625-40}=24{,}19\\,\\mathrm{s^{-1}}", WH)],
             [("r_1=-(25-24{,}19)=-0{,}81\\,\\mathrm{s^{-1}}", WH)],
             [("r_2=-(25+24{,}19)=-49{,}2\\,\\mathrm{s^{-1}}", WH)],
             [("\\gamma", HEAT), ("\\gg", WH), ("\\omega_0", VEL), ("@: ", WH), ("\\gamma-\\beta\\approx", HEAT), ("\\omega_0^2", VEL), ("/2", WH), ("\\gamma", HEAT)],
             [("40/50=0{,}80\\,\\mathrm{s^{-1}}\\approx 0{,}81", WH)]],
        ys=[2.6, 1.92, 1.24, .56, -.12, -.8, -1.48, -2.16, -2.84], size=22)
    salvar(fig, "15_B4-1_supercritico.jpg")


def q16():
    fig, ax = tela("CRÍTICO: A RAIZ DUPLA")
    tt = np.linspace(0, 3, 1500); ox, oy = -7.0, -3.0; sx = 2.0; sy = 3.0 / .10
    reta = .1 * (1 + W0 * tt); ex = np.exp(-W0 * tt)
    painel(ax, ox, oy, 6.3, 3.4, tt, reta * ex, sx=sx, sy=sy, hneg=.3)
    m = reta * sy < 3.3; ax.plot(ox + tt[m] * sx, oy + reta[m] * sy, color=WH, lw=1.4, ls=(0, (5, 4)), zorder=3)
    ax.plot(ox + tt * sx, oy + ex * 3.0, color=HEAT, lw=1.6, ls=(0, (5, 4)), zorder=3)
    ticks(ax, ox, oy, [.5, 1, 1.5, 2, 2.5, 3], sx)
    M(ax, ox + 1.05, oy + 3.1, [("0{,}10(1+6{,}32t)", WH)], size=17); M(ax, ox + 1.3, oy + .55, [("e^{-6{,}32t}", HEAT)], size=17)
    bancada_a(ax, 1.0, -5.0, d=.0, s=.56, liq="ÓLEO", parede=-7.4, cil=(-3.6, -2.3), rot_m=None, rot_k=None, rot_b=None)
    col(ax, [[("\\gamma", HEAT), ("=", WH), ("\\omega_0", VEL), ("\\Rightarrow", WH), ("\\beta", HEAT), ("=0\\Rightarrow r=-", WH), ("\\gamma", HEAT), ("@ (DUPLA)", WH)],
             [("\\beta\\to 0:\\;(e^{\\beta t}-e^{-\\beta t})/2\\beta\\to t", WH)], ("sub", "EQUAÇÃO LINEAR: COMBINAÇÃO DE SOLUÇÕES É SOLUÇÃO"),
             [("x=(C_1+C_2\\,t)e^{-\\gamma t}", WH)],
             [("x(t)=(", WH), ("x_0", X), ("+(", WH), ("v_0", VEL), ("+", WH), ("\\gamma", HEAT), ("x_0", X), (")t)e^{-\\gamma t}", WH)],
             [("@ÓLEO: ", WH), ("x_0", X), ("=0{,}10\\,\\mathrm{m},\\;", WH), ("v_0", VEL), ("=0,\\;", WH), ("\\gamma", HEAT), ("=6{,}32\\,\\mathrm{s^{-1}}", WH)],
             [("x=(0{,}10+0{,}632t)e^{-6{,}32t}", WH)],
             [("x=0{,}10(1+6{,}32t)e^{-6{,}32t}", WH)]],
        ys=[2.5, 1.75, 1.3, .65, -.1, -.85, -1.6, -2.35], size=23)
    salvar(fig, "16_B4-2_critico.jpg")


def mini_bancadas(ax, tt):
    for piso, liq in ((2.35, "ÁGUA"), (1.9, "ÓLEO"), (1.45, "MEL")):
        t, x, v = sim(GAM[liq], T=12, n=12001); i = int(round(tt * 1000))
        bancada_a(ax, piso, -5.6, d=x[i] * 6, s=.34, liq=liq, parede=-7.2, cil=(-5.0, -3.6), rot_m=None, rot_k=None, rot_b=None)
        T(ax, -2.9, piso + .17, liq, LIQ[liq], size=12)


def lupa(ax, ox, oy, sx, sy, cx=-2.0, cy=.55, Rl=.95):
    from matplotlib.patches import Circle as Ci
    circ = Ci((cx, cy), Rl, fc="#081A22", ec=GEO, lw=1.6, zorder=6); ax.add_patch(circ)
    t0, t1 = .4, 1.4; kx, ky = 1.6, 0.2 / .001          # 1 s → 1,6 u; 1 mm → 0,2 u (×10)
    ax.add_patch(Rectangle((cx - Rl, cy - .2), 2 * Rl, .4, color=GEO, alpha=.25, zorder=6.1, clip_path=circ))
    ax.plot([cx - Rl, cx + Rl], [cy, cy], color=DIM, lw=1, zorder=6.1, clip_path=circ)
    for g, cor, lw in ((W0, LIQ["ÓLEO"], 2.6), (.826 * W0, TURQ, 2.0)):
        t, x, v = sim(g, T=1.6, n=4001); m = (t >= t0 - .2) & (t <= t1 + .2)
        ln, = ax.plot(cx + (t[m] - .9) * kx, cy + x[m] * ky, color=cor, lw=lw, zorder=6.2); ln.set_clip_path(circ)
    T(ax, cx, cy - Rl - .22, "LUPA ×10 · FAIXA ±1 mm", GEO, size=12, ha="center", z=7)
    xa, xb = ox + t0 * sx, ox + t1 * sx
    ax.add_patch(Rectangle((xa, oy - .1), xb - xa, .2, fill=False, ec=GEO, lw=1.1, zorder=5))
    ax.plot([xa, cx - Rl * .6], [oy + .1, cy + Rl * .8], color=GEO, lw=.9, zorder=5); ax.plot([xb, cx - Rl * .2], [oy + .1, cy - Rl * .98], color=GEO, lw=.9, zorder=5)


def q17():
    fig, ax = tela("A CORRIDA: QUEM PARA PRIMEIRO"); selo_em(ax)
    ox, oy = -7.0, -1.0; sx = .55; sy = 2.0 / .10
    mini_bancadas(ax, 12.0)
    painel(ax, ox, oy, 12 * sx + .2, 2.2, None, None, hneg=2.2)
    ax.add_patch(Rectangle((ox, oy - .02), 12 * sx, .04, color=GEO, alpha=.5, zorder=3))
    for liq, g in GAM.items():
        t, x, v = sim(g, T=12, n=12001); ax.plot(ox + t * sx, oy + x * sy, color=LIQ[liq], lw=2.8, zorder=4)
    t, x, v = sim(.826 * W0, T=12, n=12001); ax.plot(ox + t * sx, oy + x * sy, color=TURQ, lw=1.6, zorder=5)
    ticks(ax, ox, oy, [2, 4, 6, 8, 10, 12], sx)
    for tc, cor in ((.66, TURQ), (1.05, LIQ["ÓLEO"]), (5.7, LIQ["MEL"]), (11.5, LIQ["ÁGUA"])):
        ax.add_patch(Polygon([[ox + tc * sx, oy - .02], [ox + tc * sx - .08, oy - .17], [ox + tc * sx + .08, oy - .17]], color=cor, zorder=6))
    for i, (lb, cc) in enumerate((("ÓLEO 1,05 s", LIQ["ÓLEO"]), ("MEL 5,7 s", LIQ["MEL"]), ("ÁGUA 11,5 s", LIQ["ÁGUA"]), ("83 % DO CRÍTICO: 0,66 s", TURQ))):
        T(ax, .6, 2.2 - .5 * i, lb, cc, size=16)
    col(ax, ["“PAROU” = DE VEZ A MENOS DE 1 mm",
             [("(1+", WH), ("\\omega_0", VEL), ("t)e^{-\\omega_0 t}=0{,}01\\Rightarrow t=1{,}05\\,\\mathrm{s}", WH)],
             "SOLTO PARADO: O CRÍTICO É", "O MAIS RÁPIDO SEM PASSAR"], x=.6, ys=[-.4, -1.15, -1.9, -2.45], size=22)
    lupa(ax, ox, oy, sx, sy)
    salvar(fig, "17_B4-3_corrida.jpg")


def carro(ax, xc, estrada, dy=0.0, bump=None):
    """carroceria com as rodas DENTRO dos para-lamas (no vídeo: camada Three.js; mola+amortecedor só no corte do B4-4)."""
    rr = .36; xw = (xc - 1.45, xc + 1.45)
    yw = []
    for x_ in xw:
        h = 0.0
        if bump is not None and abs(x_ - bump[0]) < bump[1]: h = bump[2] * np.cos(np.pi / 2 * (x_ - bump[0]) / bump[1]) ** 2
        yw.append(estrada + h + rr)
    yb = estrada + rr + .05 + dy                      # base da carroceria na altura do cubo da roda
    body = Polygon([[xc - 2.3, yb], [xc - 2.3, yb + .55], [xc - 1.3, yb + .62], [xc - .8, yb + 1.08], [xc + .7, yb + 1.08], [xc + 1.3, yb + .62],
                    [xc + 2.3, yb + .5], [xc + 2.3, yb]], closed=True, fc="#1A2A36", ec=STEEL, lw=2, zorder=4)
    ax.add_patch(body)
    for x_, y_ in zip(xw, yw):
        ax.add_patch(Ellipse((x_, yb), 2 * rr + .24, 2 * rr + .3, fc="#081A22", ec="none", zorder=4.1))
        ax.add_patch(Arc((x_, yb), 2 * rr + .24, 2 * rr + .3, theta1=0, theta2=180, color=STEEL, lw=2, zorder=4.2))
        ax.add_patch(Circle((x_, y_), rr, fc="#0B1820", ec=STEEL, lw=2.2, zorder=4.5))
        ax.add_patch(Circle((x_, y_), .12, fc=STEEL, zorder=4.6))
    ax.add_patch(Polygon([[xc - .7, yb + .67], [xc - .45, yb + .98], [xc + .55, yb + .98], [xc + .95, yb + .67]], color="#0B1820", zorder=4.3))


def q18():
    fig, ax = tela("O CARRO: CRÍTICO DE PROPÓSITO")
    estrada = -2.0; bump = (-3.5, .5, .25)
    ax.plot([-7.6, -.2], [estrada, estrada], color=STEEL, lw=2)
    xs = np.linspace(bump[0] - bump[1], bump[0] + bump[1], 60)
    ax.fill_between(xs, estrada, estrada + bump[2] * np.cos(np.pi / 2 * (xs - bump[0]) / bump[1]) ** 2, color=STEEL, alpha=.8)
    carro(ax, -3.5 - 1.45, estrada, dy=.14, bump=bump)
    seta(ax, -6.9, -.15, .9, 0, GEO, lw=1.6, hw=.16, hl=.3)
    cx_, cy_, Rc = -4.6, 1.5, 1.0                       # corte da suspensão (mola + amortecedor)
    ax.add_patch(Circle((cx_, cy_), Rc, fc="#081A22", ec=GEO, lw=1.6, zorder=6))
    ax.plot([-3.5, cx_ + .55], [-1.05, cy_ - .85], color=GEO, lw=.9, zorder=5); ax.plot([-3.2, cx_ + .85], [-1.0, cy_ - .55], color=GEO, lw=.9, zorder=5)
    mola(ax, cy_ - .65, cy_ + .65, cx_ - .35, n=6, amp=.12, cor=KM, lw=2.2, vertical=True, z=7)
    ax.add_patch(Rectangle((cx_ + .2, cy_ - .65), .26, .8, fc=HEAT, alpha=.55, ec=STEEL, lw=1.6, zorder=7))
    ax.plot([cx_ + .33] * 2, [cy_ + .15, cy_ + .65], color=STEEL, lw=2.4, zorder=7)
    M(ax, cx_ - .62, cy_ - .85, [("k", KM)], size=16, ha="center"); M(ax, cx_ + .33, cy_ - .85, [("b", HEAT)], size=16, ha="center")
    T(ax, cx_, cy_ + Rc + .22, "SUSPENSÃO", GEO, size=13, ha="center")
    tt = np.linspace(0, 3, 400); z = [(.6, "GASTO", np.exp(-.5 * tt) * np.cos(5.6 * tt)), (3.0, "DURO DEMAIS", np.exp(-1.2 * tt)), (5.4, "NO PONTO", (1 + 5.6 * tt) * np.exp(-5.6 * tt))]
    for xx, lb, f in z:
        painel(ax, xx, -2.55, 1.75, .65, tt, f * .55, sx=1.75 / 3, rot=None, roty=None, hneg=.65)
        T(ax, xx + .9, -3.45, lb, WH, size=14, ha="center")
    cartao_peq(ax, 2)
    col(ax, [[("@CARRO + PESSOA: ", WH), ("m", MAS), ("=1100\\,\\mathrm{kg},\\;", WH), ("k", KM), ("=3{,}5\\cdot10^4\\,\\mathrm{N/m}", WH)],
             [("\\omega_0", VEL), ("=\\sqrt{3{,}5\\cdot10^4/1100}=5{,}64\\,\\mathrm{rad/s}", WH)],
             [("b_c", HEAT), ("=2\\sqrt{3{,}5\\cdot10^4\\cdot1100}=1{,}24\\cdot10^4\\,\\mathrm{kg/s}", WH)],
             "GASTO: QUICA · DURO: NÃO VOLTA A TEMPO", "PROJETO: CRÍTICO OU UM POUCO ABAIXO"], ys=[1.5, .75, 0, -.75, -1.4], size=22)
    salvar(fig, "18_B4-4_carro.jpg")


ESP_T = 6.0                                    # s mostrados na espiral
ESP = (("ÁGUA", GAM["ÁGUA"], "0,063\\,\\omega_0"), ("ÓLEO", GAM["ÓLEO"], "\\omega_0"), ("MEL", GAM["MEL"], "3{,}95\\,\\omega_0"))


def esp_leg(ax, quais):
    for i, (liq, g, txt) in enumerate(ESP):
        if liq in quais:
            M(ax, 4.4, 2.6 - .5 * i, [("@" + liq + ": ", LIQ[liq]), ("\\gamma=" + txt, HEAT)], size=19)


def q19():
    fig, ax = tela("A ESPIRAL DE FASE")
    ox, oy, sx, sy = -5.0, 0.0, 1.5, 2.0 / .10
    t, x, v = sim(GAM["ÁGUA"], T=ESP_T, n=6001)
    painel(ax, ox, oy, ESP_T * sx + .3, 2.3, t, x, cor=LIQ["ÁGUA"], sx=sx, sy=sy, hneg=2.3)
    ticks(ax, ox, oy, [1, 2, 3, 4, 5, 6], sx)
    esp_leg(ax, ("ÁGUA",))
    M(ax, 0, -3.3, [("@DE LADO: ", WH), ("x(t)", X)], size=26, ha="center")
    salvar(fig, "19_B5-1_de_lado.jpg")


def q20():
    fig, ax = tela("A ESPIRAL DE FASE")
    s = 2.0 / .10
    ax.plot([-2.6, 2.6], [0, 0], color=VEL, lw=1.5); seta(ax, 2.5, 0, .25, 0, VEL, lw=1.5, hw=.18, hl=.35)
    ax.plot([0, 0], [-2.6, 2.6], color=X, lw=1.5); seta(ax, 0, 2.5, 0, .25, X, lw=1.5, hw=.18, hl=.35)
    M(ax, 3.1, -.12, [("v/\\omega_0", VEL)], size=20); M(ax, .2, 2.75, [("x", X)], size=20)
    for liq, g, _ in ESP:
        t, x, v = sim(g, T=ESP_T, n=12001)
        ax.plot(v / W0 * s, x * s, color=LIQ[liq], lw=3.0 if liq == "ÁGUA" else 2.6, zorder=4)
    T(ax, -2.45, 1.2, "ÁGUA", LIQ["ÁGUA"], size=15, ha="right"); T(ax, -.75, 1.45, "ÓLEO", LIQ["ÓLEO"], size=15, ha="right")
    T(ax, .15, 1.6, "MEL", LIQ["MEL"], size=15)
    esp_leg(ax, ("ÁGUA", "ÓLEO", "MEL"))
    T(ax, 0, -3.3, "DE FRENTE: CRÍTICO E SUPERCRÍTICO VÃO DIRETO PARA O CENTRO", WH, size=19, ha="center")
    salvar(fig, "20_B5-1_de_frente.jpg")


def q21():
    fig, ax = tela("A ESPIRAL DE FASE")
    a3 = fig.add_axes([.05, .12, .9, .72], projection="3d", proj_type="ortho"); a3.set_facecolor((0, 0, 0, 0)); a3.patch.set_alpha(0)
    a3.set_axis_off(); a3.view_init(elev=18, azim=-58)
    for liq, g, _ in ESP:
        t, x, v = sim(g, T=ESP_T, n=6001); a3.plot(t, v / W0, x, color=LIQ[liq], lw=3.0 if liq == "ÁGUA" else 2.4)
    tt = np.linspace(0, 3.0, 1500); a3.plot(tt, -.10 * np.sin(W0 * tt), .10 * np.cos(W0 * tt), color=GEO, lw=1, alpha=.12)
    a3.plot([0, ESP_T + .4], [0, 0], [0, 0], color=WH, lw=1.2)
    a3.plot([0, 0], [-.12, .12], [0, 0], color=VEL, lw=1.2); a3.plot([0, 0], [0, 0], [-.12, .12], color=X, lw=1.2)
    a3.text(ESP_T + .6, 0, 0, "t", color=WH, fontsize=16); a3.text(0, -.16, -.1, "v/ω₀", color=VEL, fontsize=14); a3.text(0, 0, .14, "x", color=X, fontsize=16)
    a3.set_xlim(0, ESP_T); a3.set_ylim(-.11, .11); a3.set_zlim(-.11, .11); a3.set_box_aspect((2.4, 1, 1))
    esp_leg(ax, ("ÁGUA", "ÓLEO", "MEL"))
    T(ax, 0, -3.3, "O FUNIL: A HÉLICE QUE ENCOLHE", WH, size=20, ha="center")
    salvar(fig, "21_B5-1_funil.jpg")


def q22():
    fig, ax = tela("O MAPA DAS RAÍZES"); selo_em(ax)
    ox, oy, R = -3.0, 0.0, 2.0
    ax.plot([-7.2, -.6], [oy, oy], color=DIM, lw=1.5); ax.plot([ox, ox], [-2.5, 2.5], color=DIM, lw=1.5)
    seta(ax, -.9, oy, .35, 0, DIM, lw=1.5, hw=.18, hl=.35); seta(ax, ox, 2.45, 0, .25, DIM, lw=1.5, hw=.18, hl=.35)
    seta(ax, -7.2, oy, -.01, 0, DIM, lw=1.5, hw=.18, hl=.35)
    T(ax, -7.25, oy + .85, "← MEL (rápida): −49 s⁻¹", LIQ["MEL"], size=13)
    M(ax, -7.2, oy - .5, [("@PARTE REAL ", HEAT), ("=-\\gamma", HEAT), ("@: APAGA", HEAT)], size=17)
    M(ax, ox + .15, 2.3, [("@PARTE IMAGINÁRIA ", VEL), ("=\\pm\\omega_d", VEL), ("@: OSCILA", VEL)], size=17)
    th = np.linspace(np.pi / 2, 3 * np.pi / 2, 200); ax.plot(ox + R * np.cos(th), oy + R * np.sin(th), color=VEL, lw=1.6, ls=(0, (5, 4)))
    z = .75; aa = np.pi - np.arccos(z); px, py = ox + R * np.cos(aa), oy + R * np.sin(aa)
    th2 = np.linspace(np.pi / 2, aa, 80)
    for sg in (1, -1): ax.plot(ox + R * np.cos(th2), oy + sg * R * np.sin(th2), color=WH, lw=3, alpha=.5)
    for sg in (1, -1): ax.add_patch(Circle((px, sg * py), .1, color=WH, zorder=6))
    ax.plot([ox, px], [oy, oy], color=HEAT, lw=3.2, zorder=5); ax.plot([px, px], [oy, py], color=VEL, lw=2.2, ls=(0, (4, 3)), zorder=5)
    M(ax, (ox + px) / 2, oy - .42, [("\\gamma", HEAT)], size=20, ha="center"); M(ax, px - .15, py / 2 - .1, [("\\omega_d", VEL)], size=20, ha="right")
    for zz, lb in ((.063, "ÁGUA"), (1.0, "ÓLEO")):
        a2 = np.pi - np.arccos(zz); qx, qy = ox + R * np.cos(a2), oy + R * np.sin(a2)
        ax.add_patch(Circle((qx, qy), .07, color=LIQ[lb], zorder=6))
        T(ax, qx - .18, qy + .25, lb, LIQ[lb], size=13, ha="right")
    rmel = -(25 - np.sqrt(625 - 40)) / W0 * R
    ax.add_patch(Circle((ox + rmel, oy), .07, color=LIQ["MEL"], zorder=6)); T(ax, ox + rmel, oy + .25, "MEL", LIQ["MEL"], size=13, ha="center")
    M(ax, ox - R - .1, oy - 1.0, [("-\\omega_0", VEL)], size=18, ha="right")
    bx0, bL = -7.0, 6.0
    ax.add_patch(Rectangle((bx0, -3.06), bL, .12, color=HEAT, alpha=.35)); ax.add_patch(Rectangle((bx0, -3.06), z / 4 * bL, .12, color=HEAT))
    M(ax, bx0 - .2, -3.12, [("\\gamma", HEAT)], size=20, ha="right")
    for zz, lb in ((.063, "ÁGUA"), (1.0, "ÓLEO"), (3.95, "MEL")):
        xx = bx0 + zz / 4 * bL; ax.plot([xx, xx], [-3.18, -2.82], color=LIQ[lb], lw=2); T(ax, xx, -3.42, lb, LIQ[lb], size=11, ha="center")
    col(ax, [[("r=-", WH), ("\\gamma", HEAT), ("\\pm i", WH), ("\\omega_d", VEL)], [("|r|^2=", WH), ("\\gamma^2", HEAT), ("+", WH), ("\\omega_d^2", VEL), ("=", WH), ("\\omega_0^2", VEL)],
             [("\\gamma", HEAT), ("=", WH), ("\\omega_0", VEL), ("@: AS RAÍZES COLIDEM", WH)], [("r_1\\cdot r_2=", WH), ("\\omega_0^2", VEL)],
             "UMA VAI PARA 0: MAIS FREIO, MAIS LENTO"], ys=LIN[1:6])
    salvar(fig, "22_B5-2_mapa_raizes.jpg")


def q23():
    fig, ax = tela("SÍNTESE")
    tt = np.linspace(0, 3, 400)
    for xc, nome, liq, f in ((-5, "SUBCRÍTICO", "ÁGUA", np.exp(-.8 * tt) * np.cos(7 * tt)), (0, "CRÍTICO", "ÓLEO", (1 + 4 * tt) * np.exp(-4 * tt)),
                             (5, "SUPERCRÍTICO", "MEL", np.exp(-.9 * tt))):
        painel(ax, xc - 2.0, 1.0, 3.6, .9, tt, f * .85, cor=LIQ[liq], sx=1.2, rot=None, roty=None, hneg=.9)
        T(ax, xc, -.2, nome, WH, size=16, ha="center"); T(ax, xc, -.6, liq, LIQ[liq], size=13, ha="center")
    M(ax, 0, -1.75, [("\\ddot{x}", ACC), ("+2", WH), ("\\gamma", HEAT), ("\\dot{x}", VEL), ("+", WH), ("\\omega_0^2", VEL), ("x", X), ("=0", WH)], size=28, ha="center")
    M(ax, 0, -2.5, [("r=-", WH), ("\\gamma", HEAT), ("\\pm", WH), ("<R", WH), ("\\gamma^2", HEAT), ("-", WH), ("\\omega_0^2", VEL), ("R>", WH)], size=28, ha="center")
    M(ax, 0, -3.25, [("\\gamma", HEAT), ("<", WH), ("\\omega_0", VEL), ("@ OSCILA · ", WH), ("\\gamma", HEAT), ("=", WH), ("\\omega_0", VEL), ("@ VOLTA MAIS RÁPIDO · ", WH),
                     ("\\gamma", HEAT), (">", WH), ("\\omega_0", VEL), ("@ ESCORRE", WH)], size=24, ha="center")
    salvar(fig, "23_S1_sintese.jpg")


def q24():
    fig, ax = tela(None)
    T(ax, 0, 2.6, "E SE ALGUÉM EMPURRAR?", WH, size=32, ha="center")
    piso, s, eq, d = -1.0, .8, -1.0, .3
    ax.plot([-5.6, 2.4], [piso, piso], color=STEEL, lw=2.0, zorder=3)
    xs_ = -5.2 + .25                                            # suporte móvel (a "mão")
    ax.add_patch(Rectangle((xs_ - .16, piso + .06), .16, s * 1.5, color=STEEL, zorder=3))
    for xr in (xs_ - .12, xs_ - .02): ax.add_patch(Circle((xr, piso + .05), .05, color=STEEL, zorder=3))
    bx = eq + d - s / 2; mola(ax, xs_, bx, piso + s / 2, n=9, amp=.14)
    ax.add_patch(FancyBboxPatch((bx, piso), s, s, boxstyle="round,pad=0,rounding_size=.06", fc=BLOCO, ec=MAS, lw=2.2, zorder=4))
    amortecedor(ax, piso, bx + s, s, "ÓLEO", .3, 1.9, desloc=d)
    cx, cy, Rm = -6.6, piso + s / 2, .55
    ax.add_patch(Circle((cx, cy), Rm, fc="#1A1640", ec=VEL, lw=2.2, zorder=4)); ax.add_patch(Circle((cx, cy), .07, color=VEL, zorder=5))
    pa = np.radians(40); pxn, pyn = cx + Rm * .8 * np.cos(pa), cy + Rm * .8 * np.sin(pa)
    ax.add_patch(Circle((pxn, pyn), .07, color=WH, zorder=6)); ax.plot([pxn, xs_ - .16], [pyn, cy], color=STEEL, lw=2.6, zorder=5)
    ax.add_patch(Rectangle((cx - .5, piso - .45), 1.0, .2, color=STEEL, zorder=3)); ax.plot([cx, cx], [piso - .25, cy], color=STEEL, lw=3, zorder=3)
    T(ax, cx, cy + .85, "MOTOR", GEO, size=14, ha="center")
    selo(ax, 0, -2.6, "PRÓXIMO VÍDEO: OSCILADOR FORÇADO", TURQ, size=17)
    salvar(fig, "24_S2_gancho_forcado.jpg")


def folha():
    fs = sorted(p for p in OUT.glob("[0-9][0-9]_*.jpg") if not p.name.startswith("00_"))
    ims = [Image.open(p).resize((480, 270)) for p in fs]; c = 5; r = (len(ims) + c - 1) // c
    S = Image.new("RGB", (c * 490 + 10, r * 300 + 10), (8, 20, 28))
    from PIL import ImageDraw
    d = ImageDraw.Draw(S)
    for i, (im, p) in enumerate(zip(ims, fs)):
        x, y = 10 + (i % c) * 490, 10 + (i // c) * 300; S.paste(im, (x, y)); d.text((x, y + 272), p.stem, fill=(200, 210, 225))
    S.save(OUT / "00_folha_contato_v3.jpg", quality=90); print("ok folha")


if __name__ == "__main__":
    q01_02(); q03(); q04(); q05(); q06(); q07(); q08(); q09(); q10(); q11(); q12(); q13(); q14(); q15(); q16(); q17(); q18()
    q19(); q20(); q21(); q22(); q23(); q24(); folha()
