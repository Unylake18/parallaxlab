"""Quadros-alvo v3 do yt_0087 · FÍSICA II · EP. 15 · Equação de onda em cordas.
Amostra em matplotlib (posição, tamanho, cor) em unidades do Manim (1 u = 120 px, origem no centro).
As curvas saem das fórmulas exatas da verificação (verifica_24t2.py, 80/80).
O terreno y(x, t) dos quadros 05–06 é uma AMOSTRA em mplot3d: no vídeo ele é a cena Three.js (rótulos no Manim).
Uso: python3 qa24t3.py <pasta_saida> [prefixo ...]"""
import sys
from pathlib import Path
exec(open(Path(__file__).resolve().parent / "base24.py").read())
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
LIMA = "#B4F05A"; CONTA = "#2A3442"; GRADE = "#1A4A58"
W = "\\omega"; PH = "\\varphi"; TH = "\\theta"; LA = "\\lambda"; MU = "\\mu"; FT = "F_T"; D = "\\partial"
def coluna(ax, linhas, x=COLX, size=27):
    for parts, y in linhas:
        M(ax, x, y - .12, parts, size=size)
def topo(ax, txt, size=24): T(ax, 0, 3.05, txt, WH, size=size, ha="center")
CARD = [[("v", VEL), ("=", WH), (LA, LIMA), ("\\,", WH), ("f", VEL)],
        [("v", VEL), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), (MU, MAS), ("R>", WH)]]
def slot(ax, ok=None): cartao_em(ax, 5.6, -2.55, CARD, escala=.5, ok=ok)
# derivadas em x: y laranja, resto branco (v2); ∂y/∂t violeta e ∂²y/∂t² verde ficam inteiras
def dx1(sfx=""): return [(D + " ", WH), ("y", X), ("/" + D + " x" + sfx, WH)]
def dx2(sfx=""): return [(D + "^2 ", WH), ("y", X), ("/" + D + " x^2" + sfx, WH)]
def leg(ax, x, y, txt): T(ax, x, y, txt, GEO, size=11, bold=False, alpha=.85)


# ── bancada: F_T = 2,0 N, μ = 2,0 kg/m, v = 1,0 m/s; mão f = 0,50 Hz, A = 5,0 cm ──
FT1, MU1 = 2.0, 2.0; V1 = np.sqrt(FT1 / MU1); F1 = .50; A1 = .050; W1 = 2 * np.pi * F1; K1 = W1 / V1
def seno(xm, t, A=A1, k=K1, w=W1, ph=0.0): return A * np.cos(k * xm - w * t + ph)
# pulso triangular do gancho (6,0 cm, meia-base 0,30 m, quinas arredondadas por janela TRIANGULAR de 10 cm de base, v2)
H, B, WQ = .060, .30, .050
_xs = np.linspace(-2, 2, 16001); _dx = _xs[1] - _xs[0]
_tri = np.clip(H * (1 - np.abs(_xs) / B), 0, None)
_jan = np.clip(1 - np.abs(_xs) / WQ, 0, None); _jan /= _jan.sum()
_suave = np.convolve(_tri, _jan, mode="same"); _ypp = np.gradient(np.gradient(_suave, _dx), _dx)
def tri(xm, h=1.0): return h * np.interp(xm, _xs, _suave, left=0, right=0)
def tri_pp(xm): return np.interp(xm, _xs, _ypp, left=0, right=0)
def lomb(xm, larg=.35): return .05 * np.exp(-(xm / larg) ** 2)        # pulso suave (retomada)

def palco(ax, ym_fun, x0=-7.0, x1=-1.0, yc=1.5, Lm=4.0, sy=15.0, passo=1 / 6, rot=True, mao=False, mao_y=None,
          aneis=(), cor=X, lw=2.2, contas=True, rot_txt=None, sup_dir=False):
    """corda vista de cima: x em metros de 0 a Lm mapeado em [x0, x1]; deslocamento em m × sy (u/m)."""
    sx = (x1 - x0) / Lm
    xm = np.linspace(0, Lm, 1200); ax.plot(x0 + sx * xm, yc + sy * ym_fun(xm), color=STEEL, lw=lw, zorder=4)
    ax.plot([x0, x1], [yc, yc], color=WH, lw=1.0, ls=(0, (4, 4)), alpha=.3, zorder=2)
    pos = {}
    if contas:
        for xc in np.arange(0, Lm + 1e-9, passo):
            px, py = x0 + sx * xc, yc + sy * ym_fun(np.array([xc]))[0]
            ax.add_patch(Circle((px, py), .085, fc=CONTA, ec=MAS, lw=1.2, zorder=5)); pos[round(xc, 3)] = (px, py)
    for xc, c in aneis:
        px, py = x0 + sx * xc, yc + sy * ym_fun(np.array([xc]))[0]
        ax.add_patch(Circle((px, py), .17, fill=False, ec=c, lw=2.0, zorder=6))
    if mao:
        my = yc + sy * (ym_fun(np.array([0.0]))[0] if mao_y is None else mao_y)
        ax.add_patch(FancyBboxPatch((x0 - .55, my - .22), .45, .44, boxstyle="round,pad=0,rounding_size=.12", fc="#13303C", ec=GEO, lw=1.6, zorder=6))
        ax.plot([x0 - .1, x0], [my, my], color=GEO, lw=1.6, zorder=6)
    if rot:
        T(ax, x0, yc - 1.15 if rot is True else rot, rot_txt or "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×", GEO, size=11, bold=False, alpha=.85)
    return sx, pos

# ════════════════════ H1 ════════════════════
fig, ax = tela(None)
HX0, HSX, HYC, HSY = -6.5, 5.0, .3, 15.0      # gancho: 1 u = 20 cm na horizontal; 6 cm → 0,9 u (ampliado 3×)
xm = np.linspace(-1.3, 1.3, 1500); ax.plot(HSX * xm, HYC + HSY * tri(xm), color=STEEL, lw=2.4, zorder=4)
ax.plot([-6.5, 6.5], [HYC, HYC], color=WH, lw=1, ls=(0, (4, 4)), alpha=.3, zorder=2)
for xc in np.arange(-1.3, 1.3001, .1):
    px, py = HSX * xc, HYC + HSY * tri(np.array([xc]))[0]
    ax.add_patch(Circle((px, py), .1, fc=CONTA, ec=MAS, lw=1.4, zorder=5))
    a = tri_pp(np.array([xc]))[0] * FT1 / MU1
    if abs(a) > .3: seta(ax, px, py, 0, .08 * a, ACC, lw=2.2, hw=.2, hl=.4, z=6)
for xc in (-.2, .2):
    px, py = HSX * xc, HYC + HSY * tri(np.array([xc]))[0]
    ax.add_patch(Circle((px, py), .2, fill=False, ec=ANG, lw=2, zorder=6)); M(ax, px + (.3 if xc > 0 else -.3), py + .1, [("a=0", ACC)], size=20, ha="left" if xc > 0 else "right")
M(ax, 0, HYC + .9 + .3, [("a=-8{,}0\\ \\mathrm{m/s^2}", ACC)], size=19, ha="center")
M(ax, 1.5 + .1, HYC - .55, [("+4{,}0", ACC)], size=17); M(ax, -1.5 - .1, HYC - .55, [("+4{,}0", ACC)], size=17, ha="right")
seta(ax, 3.2, HYC + 1.3, 1.2, 0, VEL, lw=2.2, hw=.2, hl=.4); M(ax, 4.55, HYC + 1.2, [("v=1{,}0\\ \\mathrm{m/s}", VEL)], size=20)
M(ax, 0, -2.52, [("@NAS RAMPAS: ", WH), ("a=0", ACC)], size=30, ha="center")   # H.3 (a pergunta só sobe no H.4)
T(ax, -6.5, -1.35, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 3×", GEO, size=11, bold=False, alpha=.85)
salvar(fig, "01_H1_quem_acelera.jpg")

# ════════════════════ A1 ════════════════════
fig, ax = tela(None)
lw_ = 5.2; ax.imshow(np.asarray(LOGO), extent=(-lw_ / 2, lw_ / 2, 1.3, 1.3 + lw_ * LOGO.height / LOGO.width), zorder=6)
T(ax, 0, .55, "BEM-VINDOS AO PARALLAX LAB", WH, size=20, ha="center")
T(ax, 0, -.35, "FÍSICA II · EP. 15", TURQ, size=18, ha="center")
T(ax, 0, -1.05, "EQUAÇÃO DE ONDA EM CORDAS", WH, size=40, ha="center")
T(ax, 0, -1.8, "NESTE VÍDEO: DA FORÇA NUM PEDAÇO DE CORDA À EQUAÇÃO DE ONDA", GEO, size=17, ha="center")
salvar(fig, "02_A1_titulo.jpg")

fig, ax = tela("UMA FORMA QUE ANDA")
sx, pos = palco(ax, lambda x: lomb(x - 2.2), aneis=[(1.0, ANG)], yc=0.0, sy=20.0, rot=-2.6)
seta(ax, -7 + sx * 2.2 + .5, 1.0 + .3, .9, 0, VEL, lw=2.2, hw=.2, hl=.4)
ax.add_patch(Circle((-7 + sx * 2.2, 1.0), .07, color=VEL, zorder=7))
seta(ax, -7 + sx * 1.0 + .3, -.6, 0, .85, ANG, lw=1.6, hw=.15, hl=.3); seta(ax, -7 + sx * 1.0 + .3, .75, 0, -.55, ANG, lw=1.6, hw=.15, hl=.3)
coluna(ax, [([("y", X), ("(x,t)", WH), ("=", WH), ("f", X), ("(x-", WH), ("v", VEL), ("t)", WH)], 2.5),
            ([(FT, FC), ("=2{,}0\\ \\mathrm{N}\\ \\cdot\\ ", WH), (MU, MAS), ("=2{,}0\\ \\mathrm{kg/m}", WH)], 1.75),
            ([("v", VEL), ("=1{,}0\\ \\mathrm{m/s}", WH)], 1.0)])
salvar(fig, "03_A1_retomada.jpg")

# ════════════════════ R1 ════════════════════
fig, ax = tela("AS DUAS FÓRMULAS PRONTAS")
cartao_em(ax, 1.6, 1.9, CARD, escala=1.15)
T(ax, 3.5, -1.0, "DE ONDE ELAS VÊM?", GEO, size=20, ha="center")
sx, _ = palco(ax, lambda x: seno(x, 0), rot=False)
salvar(fig, "04_R1_formulas_prontas.jpg")

# ════════════════════ B1-1 / B1-2 terreno em CASCATA (v3: planta oblíqua no Manim, sem Three.js) ════════════════════
# x: 1 m = 1,25 u; cada foto (t = 0,1,2,3,4 s) avança (+0,50; +0,75) u por 1 s; origem (-7,0; -2,5) em cruzamento da grade; deslocamento 7 u/m
CX0, CY0, CUX, CKX, CKY, CSY = -7.0, -2.5, 1.25, .25, .375, 7.0
def cproj(x, t, y=0.0): return CX0 + CUX * x + 2 * CKX * t, CY0 + 2 * CKY * t + CSY * y
def cascata(ax, fun, realce_t=None, corte_x=None, crista=False, dim_outras=False):
    xg = np.linspace(0, 4, 400)
    for tt in np.arange(4.0, -.01, -1.0):
        X_, Y_ = cproj(xg, tt, fun(xg, tt))
        B_ = np.full_like(X_, CY0 + 2 * CKY * tt)
        ax.fill_between(X_, B_ - (.12 if tt == 0 else .75), Y_, color="#0B2733", zorder=2 + (4 - tt) * .1, lw=0)
        ax.plot(X_, Y_, color=GEO, lw=1.3, alpha=.9 if not dim_outras else .45, zorder=2.05 + (4 - tt) * .1)
        ax.plot([X_[0], X_[-1]], [B_[0], B_[-1]], color=DIM, lw=.6, alpha=.35, zorder=2.02 + (4 - tt) * .1)
    if realce_t is not None:
        X_, Y_ = cproj(xg, realce_t, fun(xg, realce_t)); ax.plot(X_, Y_, color=X1, lw=3.6, zorder=2.05 + (4 - realce_t) * .1 + .03)
    if corte_x is not None:
        tg = np.arange(0, 4.001, .5); tf = np.linspace(0, 4, 400)
        X_, Y_ = cproj(corte_x, tf, fun(corte_x, tf)); ax.plot(X_, Y_, color=VEL, lw=3.0, zorder=6)
        for ti in range(5):
            px, py = cproj(corte_x, ti, fun(corte_x, ti)); ax.add_patch(Circle((px, py), .07, color=VEL, zorder=7))
    if crista:
        xs_ = np.array([.5, 4.0]); X_, Y_ = cproj(xs_, xs_ - .5); ax.plot(X_, Y_, color=VEL, lw=2.6, ls=(0, (5, 4)), zorder=6)
    # eixos: x na frente (ticks 0..4 m), t na lateral direita (ticks 0..4 s)
    ax.plot([CX0, CX0 + 4 * CUX], [CY0 - .12, CY0 - .12], color=DIM, lw=1.6, zorder=7)
    for xi in range(5):
        ax.plot([CX0 + CUX * xi] * 2, [CY0 - .18, CY0 - .06], color=DIM, lw=1.2, zorder=7); T(ax, CX0 + CUX * xi, CY0 - .42, str(xi), DIM, size=11, ha="center", bold=False)
    M(ax, CX0 + 2 * CUX, CY0 - .85, [("x\\,(\\mathrm{m})", WH)], size=15, ha="center")
    ex, ey = cproj(0, 0); fx, fy = cproj(0, 4)
    ax.plot([ex - .2, fx - .2], [ey, fy], color=DIM, lw=1.6, zorder=7)
    for ti in range(5):
        px, py = cproj(0, ti)
        ax.plot([px - .3, px - .2], [py, py], color=DIM, lw=1.2, zorder=7); T(ax, px - .42, py, str(ti), DIM, size=11, ha="right", bold=False)
    M(ax, fx - .2, fy + .45, [("t\\,(\\mathrm{s})", WH)], size=15, ha="center")

fig, ax = tela("A ONDA É UM TERRENO")
cascata(ax, lambda x, t: .08 * np.exp(-((x - .5 - t) / .3) ** 2), crista=True)
coluna(ax, [([("y", X), ("(x,t)", WH), ("@  DUAS VARIÁVEIS", WH)], 2.5),
            ([("@CADA ", WH), ("t", WH), ("@: UMA FOTO DA CORDA", WH)], 1.75),
            ([("@CRISTA NO CHÃO: ", WH), ("x", WH), ("=", WH), ("x_0", GEO), ("+", WH), ("v", VEL), ("t", WH)], 1.0)])
M(ax, .6, -.5, [("@INCLINAÇÃO = ", VEL), ("v", VEL)], size=22)
salvar(fig, "05_B1-1_terreno_pulso.jpg")

fig, ax = tela("A ONDA É UM TERRENO")
cascata(ax, lambda x, t: seno(x, t) * 1.0, realce_t=1.0, corte_x=1.0)
coluna(ax, [(dx1() + [("@: ", WH), ("t", WH), ("@ PARADO → INCLINAÇÃO DA CORDA", WH)], 2.5),
            ([(D + " y/" + D + " t", VEL), ("@: ", WH), ("x", WH), ("@ PARADO → VELOCIDADE DA CONTA", WH)], 1.5)], size=25)
T(ax, -1.2, -1.75, "FOTO t = 1,0 s", X1, size=13, ha="left"); T(ax, -3.75, 1.25, "CONTA x = 1,0 m", VEL, size=13, ha="center")
salvar(fig, "06_B1-2_dois_cortes_3d.jpg")

# ════════════════════ B1-2 / B1-3 painéis 2D ════════════════════
def painel(ax, ox, oy, L, h, fun, cor, rot_x, rot_y, titulo, n=600, escala=1.0, marcas=None):
    eixos(ax, ox, oy, L, h=h, rot=rot_x, roty=rot_y)
    t = np.linspace(0, L, n); ax.plot(ox + t, oy + escala * fun(t), color=cor, lw=3, zorder=4)
    T(ax, ox + .9, oy + h + .25, titulo, GEO, size=12)
    for u, lb in (marcas or []):
        ax.plot([ox + u] * 2, [oy - .06, oy + .06], color=DIM, lw=1.2); T(ax, ox + u, oy - .3, lb, DIM, size=11, ha="center", bold=False)
    return t
MK = [(1.5 * i, str(i)) for i in range(1, 5)]   # 1 m (ou 1 s) = 1,5 u nos painéis do B1
SC = 12.0   # 5 cm → 0,6 u nos painéis
fig, ax = tela("DUAS DERIVADAS PARCIAIS")
painel(ax, -7.0, 1.0, 6.0, .9, lambda u: SC * seno(u * 2 / 3, 1.0), X1, "x", (("y", X),), "FOTO EM t = 1,0 s", marcas=MK)
x0t = 1.5; xx = x0t * 1.5; sl = SC * (-K1 * A1 * np.sin(K1 * x0t - W1 * 1.0)) * (2 / 3)
yy0 = 1.0 + SC * seno(x0t, 1.0); ax.plot([-7.0 + xx - .5, -7.0 + xx + .5], [yy0 - .5 * sl, yy0 + .5 * sl], color=ANG, lw=2, zorder=5)
ax.add_patch(Circle((-7.0 + xx, yy0), .07, color=ANG, zorder=6))
painel(ax, -7.0, -2.0, 6.0, .9, lambda u: SC * seno(1.0, u * 2 / 3 * 1.0), VEL, "t", (("y", X),), "UMA CONTA EM x = 1,0 m", marcas=MK)
tc = 1.25; uc = tc * 1.5; yc_ = -2.0 + SC * seno(1.0, tc); slc = SC * (W1 * A1 * np.sin(K1 * 1.0 - W1 * tc)) * (2 / 3)
ax.plot([-7.0 + uc - .7, -7.0 + uc + .7], [yc_ - .7 * slc, yc_ + .7 * slc], color=VEL, lw=2, alpha=.8, zorder=5); ax.add_patch(Circle((-7.0 + uc, yc_), .08, color=VEL, zorder=6))
coluna(ax, [(dx1() + [("@: ", WH), ("t", WH), ("@ PARADO → INCLINAÇÃO DA CORDA", WH)], 2.5),
            ([(D + " y/" + D + " t", VEL), ("@: ", WH), ("x", WH), ("@ PARADO → VELOCIDADE DA CONTA", WH)], 1.75),
            ([(D, WH), ("@ = SÓ ESTA VARIÁVEL MEXE", WH)], 1.0)], size=25)
salvar(fig, "07_B1-2_derivadas_parciais.jpg")

fig, ax = tela("ACELERAÇÃO E CURVATURA")
painel(ax, -7.0, 1.0, 6.0, .9, lambda u: SC * lomb(u * 2 / 3 - 2.0, .45) / .05 * .05, X1, "x", (("y", X),), "FOTO DA CORDA", marcas=MK)
for xu, sg in ((3.0, -1), (1.75, 1), (4.25, 1)):
    yy0 = 1.0 + SC * lomb(xu * 2 / 3 - 2.0, .45)
    seta(ax, -7.0 + xu, yy0 + .12 * sg, 0, .5 * sg, ACC, lw=2, hw=.18, hl=.35)
T(ax, -7.0 + .6, 1.35, "≈ 0", ACC, size=16, ha="center")
painel(ax, -7.0, -2.0, 6.0, .9, lambda u: SC * seno(1.0, u * 2 / 3), VEL, "t", (("y", X),), "UMA CONTA: ACELERAÇÃO", marcas=MK)
for tu in (1.5, 3.0):   # extremos t = 1,0 s e 2,0 s (v2: em 0,75/2,25 o y era zero e a seta sumia)
    yy0 = -2.0 + SC * seno(1.0, tu * 2 / 3); seta(ax, -7.0 + tu, yy0, 0, -.6 * np.sign(yy0 + 2.0), ACC, lw=2, hw=.18, hl=.35)
coluna(ax, [([(D + "^2 y/" + D + " t^2", ACC), ("=", WH), ("a_y", ACC), ("@: ACELERAÇÃO DA CONTA", WH)], 2.5),
            (dx2() + [("@: CURVATURA DA CORDA", WH)], 1.75),
            ([("@RETA → ", WH)] + dx2("=0"), 1.0)], size=25)
salvar(fig, "08_B1-3_curvatura.jpg")

# ════════════════════ B2-1 ════════════════════
fig, ax = tela("A MÃO DESENHA UMA SENOIDE")
tq = 3.5   # v2: a mão começou em t = −0,5 s, saindo do meio; frente em x = v(t + 0,5) sem degrau
sx, _ = palco(ax, lambda x: np.where(x <= V1 * (tq + .5), seno(x, tq), 0.0), mao=True, aneis=[(0.0, ANG), (1.0, VEL)])
ox, oy = -7.0, -2.0
eixos(ax, ox, oy, 6.0, h=.9, rot="t", roty=(("y", X),))
tt = np.linspace(-.5, tq, 400); ax.plot(ox + tt, oy + 12 * A1 * np.cos(W1 * tt), color=ANG, lw=2.6, zorder=4)
tt2 = np.linspace(.5, tq, 300); ax.plot(ox + tt2, oy + 12 * A1 * np.cos(W1 * (tt2 - 1.0)), color=VEL, lw=2.6, zorder=4)
ax.plot(ox + np.linspace(-.5, .5, 50), np.full(50, oy), color=VEL, lw=2.6, zorder=3)
for i in range(1, 7): T(ax, ox + i, oy - .3, str(i), DIM, size=11, ha="center", bold=False)
chave_h(ax, ox + 2.0, ox + 3.0, oy + .78, GEO, lbl_parts=[("x/", GEO), ("v", VEL), ("=1{,}0\\ \\mathrm{s}", WH)], size=18)
T(ax, ox + 4.6, oy + 1.15, "MÃO (x = 0)", ANG, size=11); T(ax, ox + 4.6, oy + .85, "CONTA EM x = 1,0 m", VEL, size=11)
coluna(ax, [([("y", X), ("(0,t)=", WH), ("A", X), ("\\cos(", WH), (W, VEL), ("t)", WH)], 2.5),
            ([("@ATRASO: ", WH), ("x/", GEO), ("v", VEL)], 1.75),
            ([("y", X), ("(x,t)=", WH), ("A", X), ("\\cos[", WH), (W, VEL), ("(t-x/", WH), ("v", VEL), (")]", WH)], 1.0),
            ([("=", WH), ("A", X), ("\\cos(", WH), (W, VEL), ("t-(", WH), (W, VEL), ("/", WH), ("v", VEL), (")x)", WH)], .25),
            ([("k", LIMA), ("=", WH), (W, VEL), ("/", WH), ("v", VEL), ("\\quad", WH), ("y", X), ("=", WH), ("A", X), ("\\cos(", WH), ("k", LIMA), ("x-", WH), (W, VEL), ("t)", WH)], -.5)])
T(ax, COLX, -1.15, "cos(−u) = cos u", GEO, size=13, bold=False)
salvar(fig, "09_B2-1_mao_atraso.jpg")

# ════════════════════ B2-2 ════════════════════
fig, ax = tela("COMPRIMENTO DE ONDA E PERÍODO")
sx, _ = palco(ax, lambda x: seno(x, 0), mao=True)
chave_h(ax, -7 + sx * 0.0, -7 + sx * 2.0, 1.5 + .75 + .25, LIMA, lbl_parts=[(LA, LIMA), ("=2{,}0\\ \\mathrm{m}", WH)], size=20)
ox, oy = -7.0, -2.0; eixos(ax, ox, oy, 6.0, h=.9, rot="t", roty=(("y", X),))
tt = np.linspace(0, 6, 500); ax.plot(ox + tt, oy + 12 * A1 * np.cos(W1 * tt), color=ANG, lw=2.6, zorder=4)
for i in range(1, 7): T(ax, ox + i, oy - .3, str(i), DIM, size=11, ha="center", bold=False)
chave_h(ax, ox, ox + 2.0, oy + .78, VEL, lbl_parts=[("T", VEL), ("=2{,}0\\ \\mathrm{s}", WH)], size=20)
coluna(ax, [([("k", LIMA), ("(x+", WH), (LA, LIMA), (")=", WH), ("k", LIMA), ("x+2\\pi\\ \\Rightarrow\\ ", WH), (LA, LIMA), ("=2\\pi/", WH), ("k", LIMA)], 2.5),
            ([(W, VEL), ("(t+", WH), ("T", VEL), (")=", WH), (W, VEL), ("t+2\\pi\\ \\Rightarrow\\ ", WH), ("T", VEL), ("=2\\pi/", WH), (W, VEL), ("=1/", WH), ("f", VEL)], 1.75),
            ([("v", VEL), ("=", WH), (W, VEL), ("/", WH), ("k", LIMA), ("=(2\\pi/", WH), ("T", VEL), (")/(2\\pi/", WH), (LA, LIMA), (")=", WH), (LA, LIMA), ("/", WH), ("T", VEL)], 1.0),
            ([("v", VEL), ("=", WH), (LA, LIMA), ("\\,", WH), ("f", VEL)], .25),
            ([("f", VEL), ("=0{,}50\\,\\mathrm{Hz}\\ \\ ", WH), ("T", VEL), ("=2{,}0\\,\\mathrm{s}\\ \\ ", WH), (W, VEL), ("=\\pi\\,\\mathrm{rad/s}", WH)], -.5),
            ([(LA, LIMA), ("=1{,}0/0{,}50=2{,}0\\,\\mathrm{m}\\ \\ ", WH), ("k", LIMA), ("=\\pi\\,\\mathrm{rad/m}", WH)], -1.25)], size=25)
T(ax, COLX + 1.9, .25, "✓", TURQ, size=24)
slot(ax, ok=0)
salvar(fig, "10_B2-2_lambda_T.jpg")

# ════════════════════ B2-3 ════════════════════
fig, ax = tela("QUEM ESCOLHE O QUÊ: FONTE × MEIO")
sx, _ = palco(ax, lambda x: seno(x, 0), mao=True, rot=False)
chave_h(ax, -7, -7 + sx * 2.0, 2.5, LIMA, lbl_parts=[(LA, LIMA), ("=2{,}0\\ \\mathrm{m}", WH)], size=19)
M(ax, -.8, 1.4, [(FT, FC), ("=2{,}0\\,\\mathrm{N}", WH)], size=18)
sx, _ = palco(ax, lambda x: seno(x, 0, k=K1 / 2), yc=-1.6, mao=True, rot=False)
chave_h(ax, -7, -7 + sx * 4.0, -.6, LIMA, lbl_parts=[(LA, LIMA), ("=4{,}0\\ \\mathrm{m}", WH)], size=19)
M(ax, -.8, -1.7, [(FT, FC), ("=8{,}0\\,\\mathrm{N}", WH)], size=18)
T(ax, -7, -3.0, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10× · MESMA MÃO: 0,50 Hz", GEO, size=11, bold=False, alpha=.85)
coluna(ax, [([(FT, FC), ("=8{,}0\\,\\mathrm{N}:\\ ", WH), ("v", VEL), ("=", WH), ("<R", WH), ("8{,}0/2{,}0", WH), ("R>", WH), ("=2{,}0\\,\\mathrm{m/s}", WH)], 2.5),
            ([("f", VEL), ("=0{,}50\\,\\mathrm{Hz}", WH), ("@ (A MÃO)", GEO)], 1.75),
            ([(LA, LIMA), ("=2{,}0/0{,}50=4{,}0\\,\\mathrm{m}", WH)], 1.0),
            ([("f", VEL), ("@: DA FONTE · ", WH), ("v", VEL), ("@: DO MEIO · ", WH), (LA, LIMA), ("=", WH), ("v", VEL), ("/", WH), ("f", VEL)], .25)], size=25)
salvar(fig, "11_B2-3_fonte_meio.jpg")

# ════════════════════ B2-4 ════════════════════
fig, ax = tela("A FASE")
tq = .25
sx, _ = palco(ax, lambda x: seno(x, tq), mao=True, aneis=[(1.0, ANG), (2.0, ANG), (3.0, ANG)], rot=-2.6)
xcr = V1 * tq   # crista em kx − ωt = 0
ax.add_patch(Circle((-7 + sx * xcr, 1.5 + .75 + .25), .08, color=ANG, zorder=7)); seta(ax, -7 + sx * xcr + .15, 1.5 + .75 + .25, .7, 0, ANG, lw=1.8, hw=.16, hl=.32)
chave_h(ax, -7 + sx * 1.0, -7 + sx * 2.0, .35, GEO, cima=False, lbl_parts=[("\\Delta x=", GEO), (LA, LIMA), ("/2\\to\\pi", WH)], size=17)
chave_h(ax, -7 + sx * 1.0, -7 + sx * 3.0, -.45, GEO, cima=False, lbl_parts=[("\\Delta x=", GEO), (LA, LIMA), ("\\to 2\\pi", WH)], size=17)
coluna(ax, [([(PH, ANG), ("(x,t)=", WH), ("k", LIMA), ("x-", WH), (W, VEL), ("t+", WH), (PH + "_0", ANG)], 2.5),
            ([(PH, ANG), ("@ = CONST.: ", WH), ("k", LIMA), ("\\,dx-", WH), (W, VEL), ("\\,dt=0", WH)], 1.75),
            ([("dx/dt=", WH), (W, VEL), ("/", WH), ("k", LIMA), ("=", WH), ("v", VEL), ("@  VELOCIDADE DE FASE", GEO)], 1.0),
            ([("\\Delta", WH), (PH, ANG), ("=", WH), ("k", LIMA), ("\\,\\Delta x", GEO)], .25),
            ([("\\Delta x=0{,}50\\,\\mathrm{m}:\\ ", GEO), ("\\Delta", WH), (PH, ANG), ("=\\pi\\cdot 0{,}50=\\pi/2", WH)], -.5)], size=25)
salvar(fig, "12_B2-4_fase.jpg")

# ════════════════════ B2-5 ════════════════════
fig, ax = tela("EXEMPLO: O VARAL")
for xx in (-7.2, -.6): ax.plot([xx, xx], [-.2, 2.6], color=GEO, lw=3, zorder=3)
xm = np.linspace(0, 9.0, 600); sxv = 6.6 / 9.0
ax.plot(-7.2 + sxv * xm, 2.2 + 8 * .075 * np.cos(1.047 * xm), color=STEEL, lw=2.2, zorder=4)
ax.add_patch(FancyBboxPatch((-7.2 - .5, 2.2 + .6 - .2), .42, .4, boxstyle="round,pad=0,rounding_size=.12", fc="#13303C", ec=GEO, lw=1.6, zorder=6))
ax.add_patch(Circle((-7.2 + sxv * 3.0, 2.2 + 8 * .075 * np.cos(np.pi)), .17, fill=False, ec=VEL, lw=2, zorder=6))
M(ax, -7.0, .3, [("f", VEL), ("=2{,}00\\,\\mathrm{Hz}\\quad ", WH), ("A", X), ("=7{,}5\\,\\mathrm{cm}\\quad ", WH), ("v", VEL), ("=12{,}0\\,\\mathrm{m/s}", WH)], size=19)
chave_h(ax, -7.2, -7.2 + sxv * 3.0, 1.2, GEO, cima=False, lbl_parts=[("x=3{,}00\\,\\mathrm{m}", GEO)], size=17)
ox, oy = -7.0, -2.0; eixos(ax, ox, oy, 6.0, h=.8, rot="t", roty=(("y", X),))
tt = np.linspace(0, 6, 500); ax.plot(ox + tt, oy + .6 * np.cos(2 * np.pi * tt / 2), color=ANG, lw=2.4); ax.plot(ox + tt, oy - .6 * np.cos(2 * np.pi * tt / 2), color=VEL, lw=2.4)
T(ax, ox + 4.5, oy + 1.05, "MÃO", ANG, size=11); T(ax, ox + 5.2, oy + 1.05, "x = 3,00 m", VEL, size=11)
for u, lb in ((1, "T/2"), (2, "T"), (3, "3T/2"), (4, "2T"), (5, "5T/2")):
    ax.plot([ox + u] * 2, [oy - .06, oy + .06], color=DIM, lw=1.2); T(ax, ox + u, oy - .3, lb, DIM, size=11, ha="center", bold=False)
coluna(ax, [([(LA, LIMA), ("=", WH), ("v", VEL), ("/", WH), ("f", VEL), ("=12{,}0/2{,}00=6{,}00\\,\\mathrm{m}", WH)], 2.5),
            ([("k", LIMA), ("=2\\pi/6{,}00=1{,}05\\,\\mathrm{rad/m}", WH)], 1.75),
            ([(W, VEL), ("=2\\pi\\cdot 2{,}00=12{,}6\\,\\mathrm{rad/s}", WH)], 1.0),
            ([("y", X), ("=0{,}075\\cos(1{,}05\\,x-12{,}6\\,t)", WH)], .25),
            ([("x=3{,}00\\,\\mathrm{m}=", WH), (LA, LIMA), ("/2\\ \\Rightarrow\\ ", WH), ("k", LIMA), ("x=(2\\pi/6{,}00)\\cdot 3{,}00=\\pi", WH)], -.5),
            ([("y", X), ("=0{,}075\\cos(\\pi-12{,}6\\,t)", WH)], -1.25),
            ([("\\ \\ =-0{,}075\\cos(12{,}6\\,t)", WH)], -2.0)], size=25)
salvar(fig, "13_B2-5_varal.jpg")

# ════════════════════ B3-1 / B3-2 / B3-3 pedaço de corda ════════════════════
def pedaco(ax, comp=True, tri_=True, vert=False, dxu=2.4):
    f = lambda u: .1 + .09 * (u + 6.5) ** 2   # trecho curvo (zoom, sem escala): inclinação cresce de x para x + Δx
    fp = lambda u: .18 * (u + 6.5)
    uu = np.linspace(-7.0, -1.4, 400); ax.plot(uu, f(uu), color=STEEL, lw=2.4, zorder=3)
    xa, xb = -4.9, -4.9 + dxu; us = np.linspace(xa, xb, 200)
    ax.plot(us, f(us), color=MAS, lw=6, zorder=4, solid_capstyle="round")
    chave_h(ax, xa, xb, -.55, GEO, cima=False, lbl_parts=[("\\Delta x", GEO)], size=20)
    ax.plot([xa, xa], [-.45, f(xa)], color=GEO, lw=1, ls=(0, (3, 3)), alpha=.6); ax.plot([xb, xb], [-.45, f(xb)], color=GEO, lw=1, ls=(0, (3, 3)), alpha=.6)
    T(ax, xa - .1, -1.35, "x", GEO, size=15, ha="center", bold=False); T(ax, xb + .1, -1.35, "x + Δx", GEO, size=15, ha="center", bold=False)
    M(ax, (xa + xb) / 2 - .2, f((xa + xb) / 2) + .55, [("\\Delta m=", MAS), (MU, MAS), ("\\Delta x", GEO)], size=20, ha="center")
    for x_, sg, thl in ((xa, -1, TH + "_1"), (xb, 1, TH + "_2")):
        s = fp(x_); n = np.hypot(1, s); L = 1.6
        if not vert:
            seta(ax, x_, f(x_), sg * L / n, sg * L * s / n, FC, lw=2.2, hw=.2, hl=.4, z=6)
            M(ax, x_ + sg * L / n + sg * .1, f(x_) + sg * L * s / n - .1, [(FT, FC)], size=19, ha="left" if sg > 0 else "right")
        else:
            seta(ax, x_, f(x_), 0, sg * L * s / n * 1.0, FC, lw=2.2, hw=.2, hl=.4, z=6)
        if tri_:
            c = 1.0; x2 = x_ + sg * c; y2 = f(x_) + sg * c * s
            ax.plot([x_, x2, x2], [f(x_), f(x_), y2], color=GEO, lw=1.3, zorder=5)
            ax.plot([x2, x2], [f(x_), y2], color=X, lw=2, zorder=5)
            ax.add_patch(Arc((x_, f(x_)), .7, .7, theta1=0 if sg > 0 else 180 + 0, theta2=np.degrees(np.arctan(s)) if sg > 0 else 180 + np.degrees(np.arctan(s)), color=ANG, lw=1.8, zorder=6))
            M(ax, x_ + sg * .5, f(x_) + sg * .08 - (.32 if sg > 0 else -.05), [(thl, ANG)], size=17, ha="center")
    T(ax, -7.0, -2.2, "PESO FORA (MESA LISA) · INCLINAÇÕES PEQUENAS · TRECHO AMPLIADO", GEO, size=11, bold=False, alpha=.85)
    return f, fp, xa, xb

fig, ax = tela("UM PEDAÇO DE CORDA")
pedaco(ax)
coluna(ax, [([("\\Delta m=", MAS), (MU, MAS), ("\\Delta x", GEO)], 2.5),
            ([("|", WH), (FT, FC), ("|\\approx", WH), ("@ CONSTANTE (INCLINAÇÕES PEQUENAS)", WH)], 1.75),
            ([("F_y", FC), ("=", WH), (FT, FC), ("\\,\\mathrm{sen}\\,", WH), (TH, ANG), ("\\approx", WH), (FT, FC), ("\\,\\mathrm{tg}\\,", WH), (TH, ANG), ("=", WH), (FT, FC), ("\\,", WH)] + dx1(), 1.0),
            ([("F_x", FC), ("=", WH), (FT, FC), ("\\cos", WH), (TH, ANG), ("\\approx", WH), (FT, FC), ("@  (CANCELAM)", GEO)], .25),
            ([("\\mathrm{tg}\\,", WH), (TH, ANG), ("=0{,}20:\\ \\mathrm{sen}\\,", WH), (TH, ANG), ("=0{,}196\\ (2\\%)\\ \\ \\cos", WH), (TH, ANG), ("=0{,}981", WH)], -.5)], size=25)
salvar(fig, "14_B3-1_pedaco_forcas.jpg")

fig, ax = tela("A FORÇA VERTICAL")
pedaco(ax, tri_=False, vert=True)
coluna(ax, [([("@ESQUERDA: ", WH), ("-", WH), (FT, FC), ("\\,", WH)] + dx1("\\,|_x"), 2.5),
            ([("@DIREITA: ", WH), ("+", WH), (FT, FC), ("\\,", WH)] + dx1("\\,|_{x+\\Delta x}"), 1.75),
            ([("F_y", FC), ("=", WH), (FT, FC), ("\\,[\\," + D + " y/" + D + " x\\,|_{x+\\Delta x}-" + D + " y/" + D + " x\\,|_x\\,]", WH)], 1.0)], size=25)
salvar(fig, "15_B3-2_diferenca_inclinacoes.jpg")

fig, ax = tela("NASCE A EQUAÇÃO DE ONDA")
pedaco(ax, tri_=False, dxu=.6)
seta(ax, -3.2, -.95, -.5, 0, GEO, lw=1.4, hw=.14, hl=.28); T(ax, -2.6, -.95, "Δx → 0", GEO, size=13)
br = "[\\," + D + " y/" + D + " x\\,|_{x+\\Delta x}-" + D + " y/" + D + " x\\,|_x\\,]"
coluna(ax, [([(MU, MAS), ("\\Delta x", GEO), ("\\," + D + "^2 y/" + D + " t^2", ACC), ("=", WH), (FT, FC), ("\\," + br, WH)], 2.5),
            ([("@÷ Δx:  ", GEO), (MU, MAS), ("\\," + D + "^2 y/" + D + " t^2", ACC), ("=", WH), (FT, FC), ("\\," + br + "/\\Delta x", WH)], 1.75),
            ([("\\Delta x\\to 0:\\ ", GEO), (br + "/\\Delta x\\to " + D + "^2 y/" + D + " x^2", WH)], 1.0),
            ([(MU, MAS), ("\\," + D + "^2 y/" + D + " t^2", ACC), ("=", WH), (FT, FC), ("\\," + D + "^2 y/" + D + " x^2", WH)], .25),
            ([(D + "^2 y/" + D + " t^2", ACC), ("=", WH), ("(", WH), (FT, FC), ("/", WH), (MU, MAS), (")\\," + D + "^2 y/" + D + " x^2", WH)], -.65),
            ([("[", WH), (FT, FC), ("/", WH), (MU, MAS), ("]=\\mathrm{N/(kg/m)=(kg\\cdot m/s^2)/(kg/m)=m^2/s^2}", WH)], -1.6)], size=21)
moldura(ax, COLX - .2, -1.1, COLX + 5.4, -.05)
salvar(fig, "16_B3-3_equacao_de_onda.jpg")

EQ = [(D + "^2 y/" + D + " t^2", ACC), ("=", WH), ("(", WH), (FT, FC), ("/", WH), (MU, MAS), (")\\,", WH)] + dx2()
def eqslot(ax):   # equação de onda parada no slot de cima, do B3-4 ao B4-3 (v2)
    M(ax, COLX + .1, 2.95, EQ, size=21); moldura(ax, COLX - .1, 2.6, COLX + 4.8, 3.45)
# ════════════════════ B3-4 ════════════════════
fig, ax = tela("QUEM ACELERA É QUEM ESTÁ NA CURVA")
xm = np.linspace(-1.2, 1.2, 1500); HS = 3.0      # 1 u = 0,333 m na horizontal aqui
ax.plot(-3.6 + HS * xm, 1.2 + HSY * tri(xm), color=STEEL, lw=2.4, zorder=4)
for xc in np.arange(-1.2, 1.2001, .1):
    px, py = -3.6 + HS * xc, 1.2 + HSY * tri(np.array([xc]))[0]
    ax.add_patch(Circle((px, py), .08, fc=CONTA, ec=MAS, lw=1.2, zorder=5))
    a = tri_pp(np.array([xc]))[0]
    if abs(a) > .3: seta(ax, px, py, 0, .08 * a, ACC, lw=2.2, hw=.2, hl=.4, z=6)
ox, oy = -7.0, -2.0; eixos(ax, ox, oy, 7.0, h=.9, rot="x", roty=tuple(dx2()))
for yv, lb in ((-.8, "−8,0"), (.4, "+4,0")):
    ax.plot([ox - .06, ox + .06], [oy + yv] * 2, color=DIM, lw=1.2); T(ax, ox - .12, oy + yv, lb, WH, size=12, ha="right", bold=False)
chave_h(ax, -3.6 - .15, -3.6 + .15, 1.2 + HSY * .06 + .2, GEO, lbl_parts=[("0{,}050\\,\\mathrm{m}", GEO)], size=13)
ax.plot(-3.6 + HS * xm, oy + .1 * tri_pp(xm), color=WH, lw=2.2, zorder=4)
for xq in (-B, 0, B): ax.plot([-3.6 + HS * xq] * 2, [oy + .1 * tri_pp(np.array([xq]))[0], 1.2 + HSY * tri(np.array([xq]))[0]], color=GEO, lw=1, ls=(0, (2, 3)), alpha=.6)
eqslot(ax)
coluna(ax, [([("@RAMPA: ", WH)] + dx2("=0\\ \\Rightarrow\\ ") + [("a_y", ACC), ("=0", WH)], 2.0),
            ([("@BICO: ", WH)] + dx2("\\approx (-0{,}20-0{,}20)/0{,}050", ), 1.0),
            ([("\\ \\ =-0{,}40/0{,}050=-8{,}0\\,\\mathrm{m^{-1}}", WH)], 0.0),
            ([("a_y", ACC), ("=(2{,}0/2{,}0)(-8{,}0)=-8{,}0\\,\\mathrm{m/s^2}", WH)], -1.0),
            ([("@BASE: ", WH), ("a_y", ACC), ("\\approx +4{,}0\\,\\mathrm{m/s^2}", WH)], -2.0)], size=24)
T(ax, -3.6, 3.05, "QUEM ACELERA NUMA ONDA?", WH, size=20, ha="center")
leg(ax, -7.0, -3.35, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 5×")
salvar(fig, "17_B3-4_resposta_gancho.jpg")

# ════════════════════ B3-5 ════════════════════
fig, ax = tela("A MESMA EQUAÇÃO, CONTA POR CONTA")
xs = np.array([-6.0, -4.0, -2.0]); ys = np.array([-.4, .8, .3])
ax.plot([-7.2, *xs, -.8], [-.8, *ys, 0.0], color=STEEL, lw=2, zorder=3)
for x_, y_, n in zip(xs, ys, ("j-1", "j", "j+1")):
    ax.add_patch(Circle((x_, y_), .2, fc=CONTA, ec=MAS, lw=1.8, zorder=5)); M(ax, x_, y_ - .65, [("y_{" + n + "}", X)], size=20, ha="center")
for xb_, yb_ in ((-6.0, -.4), (-2.0, .3)):
    d = np.array([xb_ - (-4.0), yb_ - .8]); d = 1.5 * d / np.hypot(*d); seta(ax, -4.0, .8, d[0], d[1], FC, lw=2, hw=.2, hl=.4, z=6)
chave_h(ax, -6.0, -4.0, -2.0, GEO, cima=False, lbl_parts=[("a", GEO)], size=20); chave_h(ax, -4.0, -2.0, -2.0, GEO, cima=False, lbl_parts=[("a", GEO)], size=20)
eqslot(ax)
coluna(ax, [([("m\\,", MAS), ("\\ddot y_j", ACC), ("=(", WH), (FT, FC), ("/", WH), ("a", GEO), (")(", WH), ("y_{j+1}-y_j", X), (")", WH)], 2.0),
            ([("\\ \\ \\ \\ -(", WH), (FT, FC), ("/", WH), ("a", GEO), (")(", WH), ("y_j-y_{j-1}", X), (")", WH)], 1.0),
            ([("m=", MAS), (MU, MAS), ("a", GEO), (":\\ ", WH), ("\\ddot y_j", ACC), ("=(", WH), (FT, FC), ("/", WH), (MU, MAS), (")\\,(", WH), ("y_{j+1}-2y_j+y_{j-1}", X), (")/", WH), ("a^2", GEO)], 0.0),
            ([("a", GEO), ("\\to 0:\\ (", WH), ("y_{j+1}-2y_j+y_{j-1}", X), (")/", WH), ("a^2", GEO), ("\\to ", WH)] + dx2(), -1.0)], size=23)
salvar(fig, "18_B3-5_contas.jpg")

# ════════════════════ B4-1 / B4-2 ════════════════════
fig, ax = tela("QUALQUER FORMA QUE ANDA?")
sx, _ = palco(ax, lambda x: lomb(x - 1.6), yc=0.0, sy=20.0, rot=-2.6)
seta(ax, -7 + sx * 1.6 + .4, 1.0 + .25, .9, 0, VEL, lw=2, hw=.18, hl=.35)
eqslot(ax)
coluna(ax, [([("y", X), ("=", WH), ("f", X), ("(u),\\ \\ u=x-", WH), ("v", VEL), ("t", WH)], 2.0),
            ([(D + " u/" + D + " t=-", WH), ("v", VEL), ("\\quad " + D + " u/" + D + " x=1", WH)], 1.0),
            ([(D + " y/" + D + " t=", WH), ("f'", X), ("(u)(-", WH), ("v", VEL), (")\\quad " + D + "^2 y/" + D + " t^2=", WH), ("v^2", VEL), ("f''", X), ("(u)", WH)], 0.0),
            (dx1("=") + [("f'", X), ("(u)\\quad ", WH)] + dx2("=") + [("f''", X), ("(u)", WH)], -1.0),
            ([("v^2", VEL), ("f''", X), ("=(", WH), (FT, FC), ("/", WH), (MU, MAS), (")\\,", WH), ("f''", X)], -2.0)], size=24)
salvar(fig, "19_B4-1_regra_cadeia.jpg")

fig, ax = tela("A VELOCIDADE SAI DA EQUAÇÃO")
sx, _ = palco(ax, lambda x: lomb(x - 1.2) + lomb(x - 3.0, .25) * -.8, yc=0.0, sy=20.0, rot=-2.6)
seta(ax, -7 + sx * 1.2 + .4, 1.25, .8, 0, VEL, lw=2, hw=.18, hl=.35); seta(ax, -7 + sx * 3.0 - .4, -1.15, -.8, 0, VEL, lw=2, hw=.18, hl=.35)
eqslot(ax)
M(ax, -7 + sx * 1.2, 1.55, [("f", X), ("(x-", WH), ("v", VEL), ("t)", WH)], size=18, ha="center"); M(ax, -7 + sx * 3.0, -1.5, [("g", X), ("(x+", WH), ("v", VEL), ("t)", WH)], size=18, ha="center")
coluna(ax, [([("v^2", VEL), ("f''", X), ("=(", WH), (FT, FC), ("/", WH), (MU, MAS), (")\\,", WH), ("f''", X)], 2.0),
            ([("v^2", VEL), ("=", WH), (FT, FC), ("/", WH), (MU, MAS), ("\\ \\Rightarrow\\ ", WH), ("v", VEL), ("=", WH), ("<R", WH), (FT, FC), ("/", WH), (MU, MAS), ("R>", WH)], 1.0),
            ([("<R", WH), ("2{,}0/2{,}0", WH), ("R>", WH), ("=1{,}0\\,\\mathrm{m/s}", WH)], 0.0),
            ([("g", X), ("(x+", WH), ("v", VEL), ("t)", WH), ("@: MESMO ", WH), ("v^2", VEL)], -1.0),
            ([("@QUALQUER FORMA, NOS DOIS SENTIDOS", WH)], -2.0)], size=25)
ax.plot([COLX + .36, COLX + .7], [1.98, 2.32], color=WH, lw=1.6, zorder=7); ax.plot([COLX + 1.98, COLX + 2.32], [1.98, 2.32], color=WH, lw=1.6, zorder=7)   # f'' riscado em par
T(ax, COLX + 4.6, 1.0, "✓", TURQ, size=26)
slot(ax, ok=[0, 1])
salvar(fig, "20_B4-2_velocidade.jpg")

# ════════════════════ B4-3 ════════════════════
fig, ax = tela("A SENOIDE: CADA CONTA FAZ UM MHS")
tq = 3.3
sx, pos = palco(ax, lambda x: seno(x, tq), mao=True, aneis=[(1.0, ANG)], yc=0.0, sy=20.0, rot=-2.6)
eqslot(ax)
for xc in np.arange(0, 4.001, 1 / 6):
    yv = seno(np.array([xc]), tq)[0]; a = -W1 ** 2 * yv
    px, py = -7 + sx * xc, 20 * yv
    if abs(a) > .05: seta(ax, px, py, 0, 1.4 * a, ACC, lw=1.8, hw=.16, hl=.3, z=6)
coluna(ax, [([("y", X), ("=", WH), ("A", X), ("\\cos(", WH), ("k", LIMA), ("x-", WH), (W, VEL), ("t+", WH), (PH + "_0", ANG), (")", WH)], 2.0),
            ([(D + "^2 y/" + D + " t^2", ACC), ("=-", WH), (W + "^2", VEL), ("y", X)], 1.2),
            (dx2("=-") + [("k^2", LIMA), ("y", X)], .4),
            ([("-", WH), (W + "^2", VEL), ("y", X), ("=(", WH), (FT, FC), ("/", WH), (MU, MAS), (")(-", WH), ("k^2", LIMA), ("y", X), (")", WH)], -.4),
            ([(W + "^2", VEL), ("/", WH), ("k^2", LIMA), ("=", WH), (FT, FC), ("/", WH), (MU, MAS), ("\\Rightarrow ", WH), (W, VEL), ("/", WH), ("k", LIMA), ("=", WH), ("<R", WH), (FT, FC), ("/", WH), (MU, MAS), ("R>", WH), ("=", WH), ("v", VEL)], -1.2),
            ([("v_{y,\\mathrm{máx}}", VEL), ("=", WH), (W, VEL), ("A", X), ("=\\pi\\cdot 0{,}050=0{,}16\\,\\mathrm{m/s}\\ll ", WH), ("v", VEL), ("=1{,}0\\,\\mathrm{m/s}", WH)], -2.0)], size=24)
T(ax, COLX, -2.7, "VELOCIDADE DA CONTA ≠ VELOCIDADE DA ONDA", GEO, size=12, bold=False)
salvar(fig, "21_B4-3_senoide_mhs.jpg")

# ════════════════════ B4-4 ════════════════════
fig, ax = tela("EXEMPLO: O SINAL NO POÇO DA MINA")
ax.add_patch(Rectangle((-5.6, -3.3), 2.4, 6.2, fc="#0A1A22", ec=GEO, lw=1.6, zorder=2))
ax.plot([-6.2, -2.6], [2.9, 2.9], color=GEO, lw=3, zorder=3)
yy = np.linspace(2.9, -2.3, 400); ax.plot(-4.4 + .35 * np.sin(2 * np.pi * (2.9 - yy) / (5.2 / 1.81)), yy, color=STEEL, lw=2.2, zorder=4)
ax.add_patch(Rectangle((-4.85, -3.1), .9, .8, fc=BLOCO, ec=MAS, lw=2, zorder=5)); M(ax, -4.4, -2.8, [("20{,}0\\,\\mathrm{kg}", MAS)], size=15, ha="center")
chave_v(ax, -5.9, -2.3, 2.9, GEO, lbl_parts=[("80{,}0\\,\\mathrm{m}", GEO)], size=17)
chave_v(ax, -2.9, 2.9, 2.9 - 5.2 / 1.81, LIMA, size=17, lado=1); M(ax, -2.55, 2.9 - 5.2 / 1.81 / 2 - .12, [(LA, LIMA), ("=44{,}3\\,\\mathrm{m}", WH)], size=17)
ax.add_patch(FancyBboxPatch((-4.4 + .45, -2.3 - .05), .42, .4, boxstyle="round,pad=0,rounding_size=.12", fc="#13303C", ec=GEO, lw=1.6, zorder=6)); ax.plot([-4.4 + .05, -4.4 + .45], [-2.15, -2.15], color=GEO, lw=1.6, zorder=6)
M(ax, -2.6, -.6, [("m_{corda}=2{,}00\\,\\mathrm{kg}", MAS)], size=17); M(ax, -2.6, -1.3, [("f", VEL), ("=2{,}00\\,\\mathrm{Hz}", WH)], size=17)
coluna(ax, [([(FT, FC), ("=", WH), ("m_{caixa}", MAS), ("\\,", WH), ("g", ACC), ("=20{,}0\\cdot 9{,}80=196\\,\\mathrm{N}", WH)], 2.5),
            ([(MU, MAS), ("=2{,}00/80{,}0=0{,}0250\\,\\mathrm{kg/m}", WH)], 1.75),
            ([("v", VEL), ("=", WH), ("<R", WH), ("196/0{,}0250", WH), ("R>", WH), ("=", WH), ("<R", WH), ("7840", WH), ("R>", WH), ("=88{,}5\\,\\mathrm{m/s}", WH)], 1.0),
            ([(LA, LIMA), ("=", WH), ("v", VEL), ("/", WH), ("f", VEL), ("=88{,}5/2{,}00=44{,}3\\,\\mathrm{m}", WH)], .25),
            ([("80{,}0/44{,}3=1{,}81", WH), ("@  COMPRIMENTOS DE ONDA", WH)], -.5)], size=24)
salvar(fig, "22_B4-4_mina.jpg")

# ════════════════════ B5-1 ════════════════════
fig, ax = tela("A CORDA SOLTA SE DIVIDE EM DOIS")
def dal(xm, t): return .5 * (tri(xm - V1 * t) + tri(xm + V1 * t))
for t_, yc, rot_ in ((0.0, 1.9, "t = 0"), (.15, .2, "t = 0,15 s"), (.6, -1.5, "t = 0,60 s")):
    xm = np.linspace(-1.2, 1.2, 1500); ax.plot(-3.6 + 3.0 * xm, yc + HSY * dal(xm, t_), color=STEEL, lw=2.4, zorder=4)
    ax.plot([-7.2, -.4], [yc, yc], color=WH, lw=1, ls=(0, (4, 4)), alpha=.3)
    for xc in np.arange(-1.2, 1.2001, .1):
        ax.add_patch(Circle((-3.6 + 3.0 * xc, yc + HSY * dal(np.array([xc]), t_)[0]), .07, fc=CONTA, ec=MAS, lw=1.1, zorder=5))
    if t_ > 0:
        for sg, c in ((1, X1), (-1, X2)):
            ax.plot(-3.6 + 3.0 * xm, yc + HSY * .5 * tri(xm - sg * V1 * t_), color=c, lw=1.6, ls=(0, (4, 3)), zorder=3)
    T(ax, -7.4, yc + .35, rot_, GEO, size=13)
seta(ax, -3.6 + 3.0 * .6 + .3, -1.5 + .6, .7, 0, VEL, lw=1.8, hw=.16, hl=.3); seta(ax, -3.6 - 3.0 * .6 - .3, -1.5 + .6, -.7, 0, VEL, lw=1.8, hw=.16, hl=.3)
chave_h(ax, -3.6, -3.6 + 3.0 * B, 1.9 - .3, GEO, cima=False); M(ax, -3.6 + 3.0 * B + .35, 1.9 - .55, [("b=0{,}30\\,\\mathrm{m}", GEO)], size=15)
ax.add_patch(FancyBboxPatch((-3.6 - .25, 1.9 + .9 + .05), .5, .35, boxstyle="round,pad=0,rounding_size=.1", fc="#13303C", ec=GEO, lw=1.4, zorder=6))
T(ax, -7.4, -2.7, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 5×", GEO, size=11, bold=False, alpha=.85)
coluna(ax, [([("@SOLTA DO REPOUSO: ", WH), ("y", X), ("(x,0)=", WH), ("y_0", X), ("(x)", WH)], 2.5),
            ([(D + " y/" + D + " t\\,(x,0)=0", VEL)], 1.6),
            ([("y", X), ("=\\frac{1}{2}[", WH), ("y_0", X), ("(x-", WH), ("v", VEL), ("t)+", WH), ("y_0", X), ("(x+", WH), ("v", VEL), ("t)]", WH)], .7),
            ([(D + " y/" + D + " t\\,(x,0)=\\frac{1}{2}[-", WH), ("v", VEL), ("y_0'", X), ("+", WH), ("v", VEL), ("y_0'", X), ("]=0", WH)], -.2),
            ([("@SEPARAM EM ", WH), ("t=", WH), ("b", GEO), ("/", WH), ("v", VEL), ("=0{,}30\\,\\mathrm{m}/1{,}0\\,\\mathrm{m/s}=0{,}30\\,\\mathrm{s}", WH)], -1.1)], size=24)
salvar(fig, "23_B5-1_dalembert.jpg")

# ════════════════════ S1 / S2 ════════════════════
fig, ax = tela("SÍNTESE")
M(ax, 0, 2.3, EQ, size=34, ha="center"); moldura(ax, -3.6, 1.95, 3.6, 3.05)
coluna(ax, [([("y", X), ("(x,t):\\ ", WH), (D + "/" + D + " t", VEL), ("@ É A CONTA, ", WH), (D + "/" + D + " x", WH), ("@ É A FOTO", WH)], .8),
            ([("@ACELERAÇÃO = ", ACC), ("(", WH), (FT, FC), ("/", WH), (MU, MAS), (")", WH), ("@ × CURVATURA", WH)], -.4),
            ([("v", VEL), ("=", WH), ("<R", WH), (FT, FC), ("/", WH), (MU, MAS), ("R>", WH), ("\\quad ", WH), ("v", VEL), ("=", WH), (LA, LIMA), ("f", VEL), ("=", WH), (W, VEL), ("/", WH), ("k", LIMA)], -1.6)], x=-2.6, size=27)
for yy_, kind in ((.8, 0), (-.4, 1), (-1.6, 2)):
    cx, cy = -4.6, yy_ + .05
    if kind == 0:   # terreno: cristas paralelas inclinadas + os dois cortes
        for k_ in range(3): ax.plot([cx - .9 + .5 * k_, cx - .5 + .5 * k_], [cy - .35, cy + .35], color=X, lw=2.2)
        ax.plot([cx - 1.0, cx + .9], [cy - .05, cy - .05], color=X1, lw=1.6, ls=(0, (3, 2))); ax.plot([cx + .15, cx + .15], [cy - .42, cy + .42], color=VEL, lw=1.6, ls=(0, (3, 2)))
    elif kind == 1:   # pedaço Δx com as duas forças
        uu = np.linspace(cx - .9, cx + .9, 50); g_ = lambda u: cy - .3 + .45 * ((u - cx + .9) / 1.8) ** 2
        ax.plot(uu, g_(uu), color=STEEL, lw=2); us = np.linspace(cx - .35, cx + .35, 20); ax.plot(us, g_(us), color=MAS, lw=4)
        seta(ax, cx - .35, g_(cx - .35), -.45, -.08, FC, lw=1.6, hw=.12, hl=.22); seta(ax, cx + .35, g_(cx + .35), .45, .2, FC, lw=1.6, hw=.12, hl=.22)
    else:   # senoide com λ
        uu = np.linspace(cx - .9, cx + .9, 60); ax.plot(uu, cy + .22 * np.cos(np.pi * (uu - cx + .9) / .9), color=STEEL, lw=2)
        chave_h(ax, cx - .9, cx + .9, cy - .32, LIMA, cima=False); M(ax, cx, cy - .72, [(LA, LIMA)], size=15, ha="center")
salvar(fig, "24_S1_sintese.jpg")

fig, ax = tela(None)
sx, _ = palco(ax, lambda x: seno(x, 0.6), x0=-6.0, x1=6.0, yc=.2, Lm=8.0, mao=True, rot=False)
ax.add_patch(Rectangle((-7.1, 1.2), .3, 1.0, fc="#0A1E28", ec="#35D9FF", lw=1.4, zorder=6)); ax.add_patch(Rectangle((-7.1, 1.2), .3, .45, color="#35D9FF", zorder=7))
ax.add_patch(Circle((-6 + 1.5 * 3.1, .2 + 15 * seno(np.array([3.1]), .6)[0] + .35), .09, color="#35D9FF", zorder=8))
T(ax, 0, 2.6, "PRÓXIMO VÍDEO · ENERGIA E POTÊNCIA DE UMA ONDA", TURQ, size=16, ha="center")
T(ax, 0, -2.0, "SE NENHUMA CONTA SAI DO LUGAR, QUEM LEVA A ENERGIA?", WH, size=26, ha="center")
salvar(fig, "25_S2_cta.jpg")

# folha de contato
ims = sorted(p for p in OUT.glob("[0-2]*.jpg") if p.name[0].isdigit() and not p.name.startswith("00"))
if ims:
    th = [Image.open(p).resize((480, 270)) for p in ims]; cols = 5; rows = (len(th) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 480, rows * 270), (5, 18, 26))
    for i, im in enumerate(th): sheet.paste(im, ((i % cols) * 480, (i // cols) * 270))
    sheet.save(OUT / "00_folha_contato_v2.jpg", quality=90)
