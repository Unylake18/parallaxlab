"""Quadros-alvo v2 do yt_0088 · FÍSICA II · EP. 16 · Energia, potência e intensidade de uma onda.
Amostra em matplotlib (posição, tamanho, cor) em unidades do Manim (1 u = 120 px, origem no centro).
As curvas saem das fórmulas exatas da verificação (verifica_24t3.py). Não há camada Three.js.
v2 (auditoria externa filtrada, 2026-12-05): λ das quatro cordas ∝ √F_T; gancho congelado em t = 7,0 s;
S2 com o pulso da bancada a 1,0 m da emenda; 3 algarismos na tela; tudo em múltiplos de 0,25 u;
números, operadores, x e t brancos; coluna sempre em tamanho 24 (linha longa = sublinha).
Uso: python3 qa24t3.py <pasta_saida> [prefixo ...]   (PARALLAX_REPO = raiz do repositório, para fontes e logo)"""
import sys
from pathlib import Path
exec(open(Path(__file__).resolve().parent / "base24t3.py").read())
LIMA = "#B4F05A"; CONTA = "#2A3442"; CI = "#35D9FF"; MAG = "#EA63FF"
W = "\\omega"; TH = "\\theta"; LA = "\\lambda"; MU = "\\mu"; FT = "F_T"; D = "\\partial"
LIN_SLOT = [1.6, .6, -.4, -1.4, -2.4]
CS = 24                                       # tamanho único da coluna


def coluna(ax, linhas, x=COLX, size=CS):
    for parts, y in linhas:
        x0_, w_ = M(ax, x, y - .12, parts, size=size)
        if x0_ + w_ > 7.6:
            print("  ! linha passa de x = 7,6 u:", round(x0_ + w_, 2), "em y =", y)


def leg(ax, x, y, txt): T(ax, x, y, txt, GEO, size=11, bold=False, alpha=.85)
def dyx(p=""): return [(D + " ", WH), ("y", X), ("/" + D + " x" + p, WH)]
def dyt(p=""): return [(D + " y/" + D + " t" + p, VEL)]
def arg(): return [("(", WH), ("k", LIMA), ("x-", WH), (W, VEL), ("t)", WH)]
def sen(q=""): return [("\\,\\mathrm{sen}" + q, WH)] + arg()
PMAX = ("P_{\\mathrm{m\\acute{a}x}}", CI); PMED = ("P_{\\mathrm{m\\acute{e}d}}", CI); UMED = ("u_{\\mathrm{m\\acute{e}d}}", WH)
def slot(ax, parts, size=28, cx=None):
    if cx is None:
        x0, w = M(ax, COLX, 2.8 - .12, parts, size=size); xa = COLX
    else:
        xa, w = M(ax, cx, 2.8 - .12, parts, size=size, ha="center")
    moldura(ax, xa - .2, 2.8 - .38, xa + w + .2, 2.8 + .42)


def mini(ax, ok=None):
    """mini-cartão ENSINO MÉDIO: x de 4,5 a 7,5, topo −2,25, altura 1,25 u (texto ≥ 14 px)."""
    x0, y1, w, h = 4.5, -2.25, 3.0, 1.25
    ax.add_patch(FancyBboxPatch((x0, y1 - h), w, h, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=GEO, lw=1.4, zorder=7, alpha=.95))
    T(ax, x0 + .18, y1 - .22, "ENSINO MÉDIO", GEO, size=11, z=8)
    T(ax, x0 + .2, y1 - .62, "ONDA TRANSPORTA ENERGIA,", WH, size=13, z=8)
    T(ax, x0 + .2, y1 - .98, "NÃO MATÉRIA", WH, size=13, z=8)
    if ok is not None:
        T(ax, x0 + w - .3, y1 - .98, "✓", TURQ, size=20, ha="center", z=8)


# ── bancada ──
FT1, MU1 = 2.0, 2.0; V1 = np.sqrt(FT1 / MU1); F1 = .50; A1 = .050; W1 = 2 * np.pi * F1; K1 = W1 / V1
# Fora do H1 a corda já está em regime. No H1 a mão liga com envelope e(τ) (smoothstep de τ = −0,5 s a 1,5 s, τ = t − x/v).
# Congela no próximo t ímpar ≥ 7,0 s no gatilho H.2 (alvo: t = 7,0 s): corda inteira em regime, cristas em 1,0 e 3,0 m.
REG = {"h1": False}
def env(tau): s = np.clip((tau + .5) / 2.0, 0, 1); return s * s * (3 - 2 * s)
def denv(tau): s = np.clip((tau + .5) / 2.0, 0, 1); return np.where((s > 0) & (s < 1), 6 * s * (1 - s) / 2.0, 0.0)
def seno(xm, t, A=A1, k=K1, w=W1, v=V1):
    xm = np.asarray(xm, float); e = env(t - xm / v) if REG["h1"] else 1.0
    return A * e * np.cos(k * xm - w * t)
def vy(xm, t, A=A1, k=K1, w=W1, v=V1):
    xm = np.asarray(xm, float)
    if REG["h1"]:
        tau = t - xm / v; return A * (denv(tau) * np.cos(k * xm - w * t) + env(tau) * w * np.sin(k * xm - w * t))
    return w * A * np.sin(k * xm - w * t)
def useno(xm, t, **kw): return MU1 * vy(xm, t, **kw) ** 2          # u = μ (∂y/∂t)²  (J/m)
H, B, WQ = .060, .30, .050
_xs = np.linspace(-2, 2, 16001); _dx = _xs[1] - _xs[0]
_tri = np.clip(H * (1 - np.abs(_xs) / B), 0, None)
_jan = np.clip(1 - np.abs(_xs) / WQ, 0, None); _jan /= _jan.sum()
_suave = np.convolve(_tri, _jan, mode="same"); _yp = np.gradient(_suave, _dx)
def tri(xm): return np.interp(xm, _xs, _suave, left=0, right=0)
def tri_p(xm): return np.interp(xm, _xs, _yp, left=0, right=0)


def palco(ax, yfun, x0=-7.0, x1=-1.0, yc=1.5, Lm=4.0, sy=15.0, passo=1 / 6, rot=-3.1, mao=True,
          aneis=(), rot_txt="VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×", rc=.09, lw=2.2, borda=MAS):
    sx = (x1 - x0) / Lm
    xm = np.linspace(0, Lm, 1500); ax.plot(x0 + sx * xm, yc + sy * yfun(xm), color=STEEL, lw=lw, zorder=4)
    ax.plot([x0, x1], [yc, yc], color=WH, lw=1.0, ls=(0, (4, 4)), alpha=.3, zorder=2)
    for xc in np.arange(0, Lm + 1e-9, passo):
        px, py = x0 + sx * xc, yc + sy * yfun(np.array([xc]))[0]
        ax.add_patch(Circle((px, py), rc, fc=CONTA, ec=borda, lw=1.2, zorder=5))
    for xc, c in aneis:
        px, py = x0 + sx * xc, yc + sy * yfun(np.array([xc]))[0]
        ax.add_patch(Circle((px, py), rc + .07, fill=False, ec=c, lw=2.0, zorder=6))
    if mao:
        my = yc + sy * yfun(np.array([0.0]))[0]
        ax.add_patch(FancyBboxPatch((x0 - .67, my - .22), .45, .44, boxstyle="round,pad=0,rounding_size=.12", fc="#13303C", ec=GEO, lw=1.6, zorder=6))
        ax.plot([x0 - .22, x0 - rc], [my, my], color=GEO, lw=1.6, zorder=6)
    if rot is not None:
        leg(ax, x0, rot, rot_txt)
    return sx


def painel_u(ax, x0=-7.0, x1=-1.0, y0=-1.5, rot="u\\ (\\mathrm{J/m})", h=1.4):
    ax.plot([x0, x1 + .05], [y0, y0], color=DIM, lw=1.5, zorder=3); seta(ax, x1, y0, .25, 0, DIM, lw=1.5, hw=.15, hl=.3)
    ax.plot([x0, x0], [y0, y0 + h], color=DIM, lw=1.5, zorder=3)
    M(ax, x0 + .12, y0 + h + .05, [(rot, WH)], size=17)
    M(ax, x1 + .45, y0 - .12, [("x", WH)], size=18, ha="center")


def medidor(ax, x, y0, h, frac, rot=("ENTREGUE", "PELA MÃO"), cima=False):
    ax.add_patch(Rectangle((x - .09, y0), .18, h, fill=False, ec=GEO, lw=1.2, zorder=6))
    ax.add_patch(Rectangle((x - .07, y0 + .02), .14, (h - .04) * frac, color=CI, zorder=6))
    yl = y0 + h + .42 if cima else y0 - .25
    for i, s in enumerate(rot):
        T(ax, x, yl - .2 * i, s, GEO, size=11, ha="center", bold=False)


def barras(ax, ufun, x0, sx, Lm, base, esc, passo=1 / 6, larg=.16):
    for xc in np.arange(0, Lm + 1e-9, passo):
        u = ufun(np.array([xc]))[0]; px = x0 + sx * xc; hh = esc * u
        if hh > .004:
            ax.add_patch(Rectangle((px - larg / 2, base), larg, hh / 2, color=CI, zorder=4))
            ax.add_patch(Rectangle((px - larg / 2, base + hh / 2), larg, hh / 2, color=MAG, zorder=4))
    ax.plot([x0 - .2, x0 + sx * Lm + .2], [base, base], color=DIM, lw=1.2, zorder=3)


def painel_P(ax, ox=-7.0, oy=-2.25, L=6.0, h=1.5, rot="P\\ (\\mathrm{W})", tlab=True):
    ax.plot([ox, ox + L], [oy, oy], color=DIM, lw=1.5, zorder=3); seta(ax, ox + L - .05, oy, .25, 0, DIM, lw=1.5, hw=.15, hl=.3)
    ax.plot([ox, ox], [oy, oy + h], color=DIM, lw=1.5, zorder=3)
    M(ax, ox + .12, oy + h + .05, [(rot, CI)], size=17)
    if tlab:
        M(ax, ox + L + .45, oy - .12, [("t", WH)], size=18, ha="center")
        for i in range(1, int(L) + 1):
            ax.plot([ox + i] * 2, [oy - .06, oy + .06], color=DIM, lw=1.1); T(ax, ox + i, oy - .28, str(i), DIM, size=10, ha="center", bold=False)


# palco largo do gancho (H1 e B2-3.p2)
HX0, HSX, HYC = -6.0, 3.0, 1.0
def gancho(ax, t0):
    xm = np.linspace(0, 4, 1500)
    ax.plot(HX0 + HSX * xm, HYC + 15 * seno(xm, t0), color=STEEL, lw=2.4, zorder=4)
    ax.plot([-6, 6], [HYC, HYC], color=WH, lw=1, ls=(0, (4, 4)), alpha=.3, zorder=2)
    for xc in np.arange(0, 4.0001, 1 / 6):
        ax.add_patch(Circle((HX0 + HSX * xc, HYC + 15 * seno(np.array([xc]), t0)[0]), .1, fc=CONTA, ec=MAS, lw=1.4, zorder=5))
    my = HYC + 15 * seno(np.array([0.]), t0)[0]
    ax.add_patch(FancyBboxPatch((HX0 - .72, my - .24), .48, .48, boxstyle="round,pad=0,rounding_size=.12", fc="#13303C", ec=GEO, lw=1.6, zorder=6))
    ax.plot([HX0 - .24, HX0 - .1], [my, my], color=GEO, lw=1.6, zorder=6)
    barras(ax, lambda x: useno(x, t0), HX0, HSX, 4.0, -1.5, 25.3, larg=.22)
    for xc in (1.0, 1.5):
        ax.add_patch(Circle((HX0 + HSX * xc, HYC + 15 * seno(np.array([xc]), t0)[0]), .2, fill=False, ec=ANG, lw=2, zorder=6))
    M(ax, HX0 + HSX * 1.0, HYC + 15 * A1 + .38, [("u=0", WH)], size=20, ha="center")
    M(ax, HX0 + HSX * 1.5 + .35, HYC + .25, [("u", WH)], size=20); T(ax, HX0 + HSX * 1.5 + .62, HYC + .32, "MÁXIMO", WH, size=14)
    leg(ax, -6.0, -3.1, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 5× · BARRAS: ENERGIA DE CADA PEDAÇO")


# ════════════════════ H1 (congelado em t = 7,0 s) ════════════════════
REG["h1"] = True
fig, ax = tela(None)
gancho(ax, 7.0)
medidor(ax, -7.0, -1.5, 2.0, .62, rot=("ENTREGUE", "PELA MÃO"))
M(ax, 0, -2.6, [("@NO TOPO DA CRISTA: ", WH), ("u=0", WH)], size=30, ha="center")
salvar(fig, "01_H1_quem_leva.jpg")
REG["h1"] = False

# ════════════════════ A1 ════════════════════
fig, ax = tela(None)
lw_ = 5.2; ax.imshow(np.asarray(LOGO), extent=(-lw_ / 2, lw_ / 2, 1.3, 1.3 + lw_ * LOGO.height / LOGO.width), zorder=6)
T(ax, 0, .55, "BEM-VINDOS AO PARALLAX LAB", WH, size=20, ha="center")
T(ax, 0, -.35, "FÍSICA II · EP. 16", TURQ, size=18, ha="center")
T(ax, 0, -1.05, "ENERGIA, POTÊNCIA E INTENSIDADE DE UMA ONDA", WH, size=36, ha="center")
T(ax, 0, -1.8, "NESTE VÍDEO: DE ONDE VEM A ENERGIA QUE A ONDA CARREGA, E QUANTA ELA CARREGA", GEO, size=16, ha="center")
salvar(fig, "02_A1_titulo.jpg")

fig, ax = tela("A CORDA DA BANCADA")
t0 = 3.4; sx = palco(ax, lambda x: seno(x, t0), aneis=[(1.0, ANG)])
px = -7 + sx * 1.0; py = 1.5 + 15 * seno(np.array([1.0]), t0)[0]
seta(ax, px - .32, py, 0, .45, ANG, lw=1.6, hw=.15, hl=.3); seta(ax, px - .32, py, 0, -.45, ANG, lw=1.6, hw=.15, hl=.3)
seta(ax, -3.25, 2.75, 1.25, 0, VEL, lw=2.2, hw=.2, hl=.4); M(ax, -1.75, 2.65, [("v", VEL)], size=22)
coluna(ax, [([("y", X), ("(x,t)=", WH), ("A", X), ("\\cos", WH)] + arg(), 2.0),
            ([(FT, FC), ("=2{,}0\\,\\mathrm{N}\\ \\cdot\\ ", WH), (MU, MAS), ("=2{,}0\\,\\mathrm{kg/m}", WH)], 1.0),
            ([("v", VEL), ("=1{,}0\\,\\mathrm{m/s}\\ \\cdot\\ ", WH), ("f", VEL), ("=0{,}50\\,\\mathrm{Hz}", WH)], 0.0),
            ([("A", X), ("=5{,}0\\,\\mathrm{cm}\\ \\cdot\\ ", WH), (LA, LIMA), ("=2{,}0\\,\\mathrm{m}", WH)], -1.0)])
salvar(fig, "03_A1_retomada.jpg")

# ════════════════════ R1 ════════════════════
fig, ax = tela("O QUE VEM PRONTO")
t0 = 3.6; palco(ax, lambda x: seno(x, t0))
ax.add_patch(FancyBboxPatch((1.0, -.3), 5.0, 1.6, boxstyle="round,pad=0,rounding_size=.12", fc="#0A1E28", ec=GEO, lw=1.6, zorder=7))
T(ax, 1.25, 1.0, "ENSINO MÉDIO", GEO, size=13, z=8)
T(ax, 3.5, .5, "ONDA TRANSPORTA ENERGIA,", WH, size=22, ha="center", z=8); T(ax, 3.5, .0, "NÃO MATÉRIA", WH, size=22, ha="center", z=8)
T(ax, 3.5, -1.0, "QUANTA? POR ONDE? EM QUE RITMO?", GEO, size=19, ha="center")
salvar(fig, "04_R1_cartao.jpg")

# ════════════════════ B1-1 ════════════════════
fig, ax = tela("O LADO ESQUERDO PUXA O DIREITO")
u = np.linspace(-7.0, -1.5, 400); par = lambda uu: .1 + .09 * (uu + 6.5) ** 2 - 1.0     # y = 0,09(u + 6,5)² − 0,9 (unidades da tela)
ax.plot(u[u <= -4], par(u[u <= -4]), color=STEEL, lw=3, alpha=.5, zorder=4); ax.plot(u[u >= -4], par(u[u >= -4]), color=STEEL, lw=3, zorder=4)
x0p = -4.0; y0p = par(x0p); sl = .18 * (x0p + 6.5); ang = np.arctan(sl)
ax.plot([x0p, x0p], [-2.5, 2.25], color=GEO, lw=1.2, ls=(0, (4, 4)), alpha=.8, zorder=3)
M(ax, x0p, 2.45, [("@PONTO ", GEO), ("x", WH)], size=18, ha="center")
ax.add_patch(Circle((x0p, y0p), .09, fc=CONTA, ec=MAS, lw=1.4, zorder=6))
L = 1.6; fx, fy = -L * np.cos(ang), -L * np.sin(ang)
seta(ax, x0p, y0p, fx, fy, FC, lw=2.6, hw=.2, hl=.4, z=7); M(ax, x0p + fx - .2, y0p + fy - .25, [(FT, FC)], size=22, ha="right")
seta(ax, x0p, y0p, fx, 0, FC, lw=1.6, hw=.13, hl=.26, z=6); ax.plot([x0p + fx, x0p + fx], [y0p, y0p + fy], color=FC, lw=1.2, ls=(0, (4, 3)), alpha=.7, zorder=6)
seta(ax, x0p, y0p, 0, fy, FC, lw=2.0, hw=.16, hl=.32, z=7); M(ax, x0p + .15, y0p + fy / 2 - .1, [("F_y", FC)], size=20)
M(ax, x0p + fx / 2, y0p + .18, [("F_x", FC)], size=18, ha="center")
tx, ty = x0p + .25, y0p
ax.plot([tx, tx + 1.0], [ty, ty], color=GEO, lw=1.8, zorder=5); ax.plot([tx + 1.0, tx + 1.0], [ty, ty + sl], color=X, lw=2.2, zorder=5)
ax.plot([tx, tx + 1.0], [ty, ty + sl], color=WH, lw=1.0, ls=(0, (3, 3)), zorder=5)
ax.add_patch(Arc((tx, ty), .9, .9, theta1=0, theta2=np.degrees(ang), color=ANG, lw=1.8, zorder=6)); M(ax, tx + .52, ty + .08, [(TH, ANG)], size=18)
M(ax, tx + 1.2, ty + sl / 2 - .1, [("\\mathrm{tg}\\,", WH), (TH, ANG), ("=", WH)] + dyx(), size=18)
coluna(ax, [([("F_y", FC), ("=-", WH), (FT, FC), ("\\,\\mathrm{sen}\\,", WH), (TH, ANG)], 2.0),
            ([("\\mathrm{sen}\\,", WH), (TH, ANG), ("\\approx\\mathrm{tg}\\,", WH), (TH, ANG), ("=", WH)] + dyx(), 1.0),
            ([("F_y", FC), ("=-", WH), (FT, FC), ("\\,", WH)] + dyx(), 0.0),
            (dyx() + [("=0{,}20:\\ \\mathrm{sen}\\,", WH), (TH, ANG), ("=0{,}196\\ \\ (2\\%)", WH)], -1.0)])
leg(ax, -7.0, -3.1, "TRECHO AMPLIADO, SEM ESCALA")
salvar(fig, "05_B1-1_forca_transversal.jpg")

# ════════════════════ B1-2 ════════════════════
fig, ax = tela("POTÊNCIA = FORÇA × VELOCIDADE")
t0 = 3.75; sx = palco(ax, lambda x: seno(x, t0), aneis=[(1.5, ANG)])
px = -7 + sx * 1.5; py = 1.5 + 15 * seno(np.array([1.5]), t0)[0]
vyv = vy(np.array([1.5]), t0)[0]; slp = -K1 * A1 * np.sin(K1 * 1.5 - W1 * t0); Fy = -FT1 * slp
ax.plot([px, px], [.25, 2.5], color=GEO, lw=1.1, ls=(0, (4, 4)), alpha=.7, zorder=3)
seta(ax, px - .15, py, 0, 1.4 * Fy, FC, lw=2.2, hw=.15, hl=.3, z=7); M(ax, px - .25, py + 1.4 * Fy / 2, [("F_y", FC)], size=18, ha="right")
seta(ax, px + .15, py, 0, 4.0 * vyv, VEL, lw=2.2, hw=.15, hl=.3, z=7); M(ax, px + .15, py + 4.0 * vyv - .45, dyt(), size=18, ha="center")
seta(ax, px + .25, 2.5, .9, 0, CI, lw=2.4, hw=.18, hl=.35, z=7); M(ax, px + 1.3, 2.4, [("P", CI)], size=20)
painel_P(ax, h=1.4)
tt = np.linspace(0, t0, 400); Pt = MU1 * V1 * vy(1.5, tt) ** 2
ax.plot(-7 + tt, -2.25 + 25 * Pt, color=CI, lw=2.6, zorder=5); ax.add_patch(Circle((-7 + t0, -2.25 + 25 * Pt[-1]), .06, color=CI, zorder=6))
slot(ax, [("P", CI), ("(x,t)=-", WH), (FT, FC), ("\\,(", WH)] + dyx(")") + [("(", WH)] + dyt(")"))
coluna(ax, [([("P", CI), ("=", WH), ("F_y", FC), ("\\,", WH), ("v_y", VEL)], 1.6), ([("v_y", VEL), ("=", WH)] + dyt(), .6),
            ([("P", CI), ("=0", WH), ("@ ONDE ", WH)] + dyx() + [("=0", WH), ("@ OU ", WH)] + dyt() + [("=0", WH)], -.4)])
leg(ax, -7.0, -3.1, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10× · P NO PONTO x = 1,5 m")
salvar(fig, "06_B1-2_potencia.jpg")

# ════════════════════ B1-3 ════════════════════
fig, ax = tela("A ENERGIA SÓ VAI PARA A FRENTE")
t0 = 1.85; xc0 = .3 + V1 * t0   # bico em x = 2,15 m: o ponto x = 2,0 m está na rampa de trás. Sem mão: o pulso entra pela esquerda.
sx = palco(ax, lambda x: tri(x - xc0), aneis=[(2.0, ANG)], mao=False)
seta(ax, -7 + sx * xc0 + .6, 1.5 + 15 * H + .25, 1.0, 0, VEL, lw=2.2, hw=.18, hl=.35); M(ax, -7 + sx * xc0 + 1.75, 1.5 + 15 * H + .15, [("v", VEL)], size=20)
painel_P(ax, h=1.4)
tt = np.linspace(0, t0, 600); Pp = FT1 * V1 * tri_p(2.0 - (.3 + V1 * tt)) ** 2
ax.plot(-7 + tt, -2.25 + 12.5 * Pp, color=CI, lw=2.6, zorder=5)                    # B1-3: 12,5 u/W (0,080 W = 1,0 u)
M(ax, -7 + 1.8, -2.25 + 1.0 + .12, [("0{,}080\\,\\mathrm{W}", WH)], size=17, ha="center")
slot(ax, [("P", CI), ("(x,t)=-", WH), (FT, FC), ("\\,(", WH)] + dyx(")") + [("(", WH)] + dyt(")"), size=24)
coluna(ax, [(dyt() + [("=-", WH), ("v", VEL), ("\\,", WH)] + dyx(), 1.6),
            ([("P", CI), ("=-", WH), (FT, FC), ("\\,(", WH)] + dyx(")") + [("(-", WH), ("v", VEL), ("\\,", WH)] + dyx(")"), .6),
            ([("\\ \\ =", WH), (FT, FC), ("\\,", WH), ("v", VEL), ("\\,(", WH)] + dyx(")^2") + [("\\geq 0", WH)], -.4),
            ([("@RAMPA: ", WH), ("P", CI), ("=2{,}0\\cdot 1{,}0\\cdot (0{,}20)^2=0{,}080\\,\\mathrm{W}", WH)], -1.4)])
leg(ax, -7.0, -3.1, "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10× · P NO PONTO x = 2,0 m")
salvar(fig, "07_B1-3_pulso_P.jpg")

# ════════════════════ B2-1 ════════════════════
fig, ax = tela("A ENERGIA DE MOVIMENTO")
t0 = 3.75; sx = palco(ax, lambda x: seno(x, t0))
xa, xb = 1.5, 1.5 + 1 / 6; xx = np.linspace(xa, xb, 30)
ax.plot(-7 + sx * xx, 1.5 + 15 * seno(xx, t0), color=MAS, lw=5, zorder=6)
chave_h(ax, -7 + sx * xa, -7 + sx * xb, 2.5, GEO, lbl_parts=[("\\Delta x", GEO)], cima=True, size=18)
M(ax, -7 + sx * xb + .35, 2.73, [("\\Delta m", MAS), ("=", WH), (MU, MAS), ("\\,\\Delta x", GEO)], size=18)
painel_u(ax)
xx = np.linspace(0, 4.0, 500); ax.plot(-7 + sx * xx, -1.5 + 25 * .5 * useno(xx, t0), color=CI, lw=2.6, zorder=5)
M(ax, -1.25, -1.5 + 25 * .5 * MU1 * (W1 * A1) ** 2 + .1, [("u_K", CI)], size=20)
coluna(ax, [([("\\Delta m", MAS), ("=", WH), (MU, MAS), ("\\,\\Delta x", GEO)], 2.0),
            ([("\\Delta K", CI), ("=\\frac{1}{2}\\,", WH), ("\\Delta m", MAS), ("\\,(", WH)] + dyt(")^2"), 1.0),
            ([("u_K", CI), ("=", WH), ("\\Delta K", CI), ("/", WH), ("\\Delta x", GEO), ("=\\frac{1}{2}\\,", WH), (MU, MAS), ("\\,(", WH)] + dyt(")^2"), 0.0)])
salvar(fig, "08_B2-1_cinetica.jpg")

# ════════════════════ B2-2 ════════════════════
fig, ax = tela("A ENERGIA GUARDADA: A CORDA ESTICA")
ox, oy = -6.0, -.25; dx_, dy_ = 4.0, 1.5          # centro do desenho em (−4,0; 0,5)
ax.plot([ox, ox + dx_], [oy - .75, oy - .75], color=GEO, lw=2.0, ls=(0, (5, 4)), zorder=4)
M(ax, ox + dx_ / 2, oy - 1.25, [("@EM REPOUSO: ", GEO), ("\\Delta x", GEO)], size=18, ha="center")
ax.plot([ox, ox + dx_], [oy, oy], color=GEO, lw=1.6, zorder=4); ax.plot([ox + dx_] * 2, [oy, oy + dy_], color=X, lw=2.4, zorder=4)
ax.plot([ox, ox + dx_], [oy, oy + dy_], color=MAS, lw=4.5, zorder=5, solid_capstyle="round")
for p in ((ox, oy), (ox + dx_, oy + dy_)):
    ax.add_patch(Circle(p, .1, fc=CONTA, ec=MAS, lw=1.4, zorder=6))
a_ = np.arctan(dy_ / dx_)
seta(ax, ox, oy, -.9 * np.cos(a_), -.9 * np.sin(a_), FC, lw=2, hw=.15, hl=.3, z=7); M(ax, ox - .95, oy - .2, [(FT, FC)], size=18, ha="right")
seta(ax, ox + dx_, oy + dy_, .9 * np.cos(a_), .9 * np.sin(a_), FC, lw=2, hw=.15, hl=.3, z=7); M(ax, ox + dx_ + .95, oy + dy_ + .25, [(FT, FC)], size=18)
M(ax, ox + dx_ + .15, oy + dy_ / 2 - .1, [("\\Delta y", X)], size=18)
M(ax, ox + dx_ / 2 - .45, oy + dy_ / 2 + .15, [("\\Delta s", GEO)], size=20, ha="center")
coluna(ax, [([("=", WH), ("\\Delta x", GEO), ("<R", WH), ("1+(", WH)] + dyx(")^2") + [("R>", WH)], 2.0),
            ([("\\approx", WH), ("\\Delta x", GEO), ("\\,[1+\\frac{1}{2}(", WH)] + dyx(")^2]"), 1.0),
            ([("\\Delta U", MAG), ("=", WH), (FT, FC), ("(", WH), ("\\Delta s", GEO), ("-", WH), ("\\Delta x", GEO), (")", WH)], 0.0),
            ([("u_U", MAG), ("=\\frac{1}{2}\\,", WH), (FT, FC), ("\\,(", WH)] + dyx(")^2"), -1.0),
            (dyx() + [("=0{,}20:\\ \\sqrt{1{,}04}=1{,}0198\\approx 1{,}02", WH)], -2.0)])
M(ax, 4.75, .88, [("\\sqrt{1+\\varepsilon}\\approx 1+\\varepsilon/2", GEO)], size=16)
leg(ax, -7.0, -3.1, "TRECHO AMPLIADO, SEM ESCALA")
salvar(fig, "09_B2-2_potencial.jpg")

# ════════════════════ B2-3 ════════════════════
fig, ax = tela("A ENERGIA ANDA COM A ONDA")
t0 = 3.75; sx = palco(ax, lambda x: seno(x, t0)); painel_u(ax)
xx = np.linspace(0, 4.0, 500); uu = useno(xx, t0)
ax.plot(-7 + sx * xx, -1.5 + 25 * .5 * uu, color=CI, lw=3.0, zorder=5)
ax.plot(-7 + sx * xx, -1.5 + 25 * .5 * uu, color=MAG, lw=2.0, ls=(0, (5, 4)), zorder=6)
ax.plot(-7 + sx * xx, -1.5 + 25 * uu, color=WH, lw=2.6, zorder=6)
M(ax, -.9, -1.05, [("u_K", CI), ("=", WH), ("u_U", MAG)], size=16)
M(ax, -.95, -1.5 + 25 * MU1 * (W1 * A1) ** 2 - .05, [("u", WH)], size=20)
slot(ax, [("P", CI), ("=", WH), ("v", VEL), ("\\cdot u", WH)])
coluna(ax, [([("u_U", MAG), ("=\\frac{1}{2}", WH), (MU, MAS), ("(", WH)] + dyt(")^2") + [("=", WH), ("u_K", CI)], 1.6),
            ([("u=", WH), ("u_K", CI), ("+", WH), ("u_U", MAG), ("=", WH), (MU, MAS), ("\\,(", WH)] + dyt(")^2"), .6),
            ([("P", CI), ("=", WH), (FT, FC), ("\\,", WH), ("v", VEL), ("\\,(", WH)] + dyx(")^2"), -.4),
            ([("\\ \\ =", WH), (MU, MAS), ("\\,", WH), ("v", VEL), ("\\,(", WH)] + dyt(")^2") + [("=", WH), ("v", VEL), ("\\cdot u", WH)], -1.4)])
mini(ax, ok=True)
salvar(fig, "10_B2-3_energia_anda.jpg")

# ════════════════════ B2-3.p2 gancho resolvido ════════════════════
REG["h1"] = True
fig, ax = tela("A ENERGIA ANDA COM A ONDA")
gancho(ax, 7.0)
slot(ax, [("P", CI), ("=", WH), ("v", VEL), ("\\cdot u", WH)], cx=0.0)
T(ax, -1.0, -2.6, "NA CRISTA: CONTA PARADA E CORDA DEITADA", WH, size=20, ha="center")
mini(ax, ok=True)
salvar(fig, "11_B2-3_gancho_resolvido.jpg")
REG["h1"] = False

# ════════════════════ B2-4 ════════════════════
fig, ax = tela("O BALANÇO DE UM PEDAÇO")
t0 = 3.85; sx = palco(ax, lambda x: seno(x, t0))
xa, xb = 1.0, 1.5; xx = np.linspace(xa, xb, 50); ax.plot(-7 + sx * xx, 1.5 + 15 * seno(xx, t0), color=MAS, lw=5, zorder=6)
Pa = MU1 * V1 * vy(np.array([xa]), t0)[0] ** 2; Pb = MU1 * V1 * vy(np.array([xb]), t0)[0] ** 2
ax_ = -7 + sx * xa; bx_ = -7 + sx * xb
seta(ax, ax_ - .2 - 25 * Pa, .25, 25 * Pa, 0, CI, lw=2.4, hw=.16, hl=.3); M(ax, ax_ - .2 - 25 * Pa, -.25, [("P", CI), ("(x)", WH)], size=17)
seta(ax, bx_ + .2, .25, max(25 * Pb, .12), 0, CI, lw=2.4, hw=.16, hl=.3); M(ax, bx_ + .2, -.25, [("P", CI), ("(x+\\Delta x)", WH)], size=17)
for xv, lb in ((xa, [("x", WH)]), (xb, [("x+", WH), ("\\Delta x", GEO)])):
    ax.plot([-7 + sx * xv] * 2, [.5, 2.4], color=GEO, lw=1.0, ls=(0, (3, 3)), alpha=.7)
    M(ax, -7 + sx * xv, 2.55, lb, size=17, ha="center")
ax.add_patch(Rectangle((-2.25, -2.25), .25, 1.5, fill=False, ec=GEO, lw=1.2)); ax.add_patch(Rectangle((-2.22, -2.23), .19, .95, color=WH, alpha=.9))
T(ax, -2.125, -2.5, "ENERGIA DO PEDAÇO", GEO, size=11, ha="center", bold=False)
slot(ax, [("P", CI), ("=", WH), ("v", VEL), ("\\cdot u", WH)])
coluna(ax, [([("[", WH), ("P", CI), ("(x)-", WH), ("P", CI), ("(x+\\Delta x)]\\,\\Delta t=\\Delta u\\cdot\\Delta x", WH)], 1.6),
            ([("\\div\\,\\Delta x\\,\\Delta t,\\ \\ \\Delta\\to 0:", WH)], .6),
            ([("\\partial u/\\partial t=-\\partial ", WH), ("P", CI), ("/\\partial x", WH)], -.4),
            ([("u=u(x-", WH), ("v", VEL), ("t),\\ \\ ", WH), ("P", CI), ("=", WH), ("v", VEL), ("\\cdot u", WH)], -1.4),
            ([("\\Rightarrow\\ \\partial u/\\partial t=-", WH), ("v", VEL), ("\\,u'=-\\partial ", WH), ("P", CI), ("/\\partial x\\ \\checkmark", WH)], -2.4)])
salvar(fig, "12_B2-4_balanco.jpg")

# ════════════════════ B3-1 ════════════════════
fig, ax = tela("A POTÊNCIA DA SENOIDE")
t0 = 4.1; palco(ax, lambda x: seno(x, t0)); painel_P(ax, h=1.4)
coluna(ax, [(dyt() + [("=", WH), (W, VEL), ("A", X)] + sen(), 2.0),
            ([("P", CI), ("=-", WH), (FT, FC), ("(-", WH), ("k", LIMA), ("A", X), ("\\,\\mathrm{sen})(", WH), (W, VEL), ("A", X), ("\\,\\mathrm{sen})", WH)], 1.0),
            ([("\\ \\ =", WH), (FT, FC), ("\\,", WH), ("k", LIMA), (W, VEL), ("A", X), ("^2", WH)] + sen("^2"), 0.0),
            ([(FT, FC), ("\\,", WH), ("k", LIMA), ("=", WH), (MU, MAS), ("v", VEL), ("^2\\cdot", WH), (W, VEL), ("/", WH), ("v", VEL), ("=", WH), (MU, MAS), ("\\,", WH), ("v", VEL), (W, VEL)], -1.0),
            ([("P", CI), ("(x,t)=", WH), (MU, MAS), ("\\,", WH), ("v", VEL), ("\\,", WH), (W, VEL), ("^2", WH), ("A", X), ("^2", WH)] + sen("^2"), -2.0)])
x0_, w_ = M(ax, -50, -50, [("P", CI), ("(x,t)=", WH), (MU, MAS), ("\\,", WH), ("v", VEL), ("\\,", WH), (W, VEL), ("^2", WH), ("A", X), ("^2", WH)] + sen("^2"), size=CS)
moldura(ax, COLX - .2, -2.4, COLX + w_ + .2, -1.6)
salvar(fig, "13_B3-1_senoide.jpg")

# ════════════════════ B3-2 ════════════════════
fig, ax = tela("A MÉDIA DO SENO AO QUADRADO")
palco(ax, lambda x: seno(x, 6.0), yc=2.0, rot=-3.1, aneis=[(0.0, CI)])
OY = -2.5; painel_P(ax, oy=OY, h=2.5, rot="P/P_{\\mathrm{m\\acute{a}x}}")
tt = np.linspace(0, 6, 800); hh = 2.0
ax.plot(-7 + tt, OY + hh * np.sin(W1 * tt) ** 2, color=CI, lw=2.8, zorder=5)
ax.plot(-7 + tt, OY + hh * np.cos(W1 * tt) ** 2, color=GEO, lw=2.0, ls=(0, (5, 4)), zorder=5)
ax.plot([-7, -1], [OY + hh, OY + hh], color=WH, lw=1.0, alpha=.8); M(ax, -.85, OY + hh - .1, [("1", WH)], size=17)
ax.plot([-7, -1], [OY + hh / 2, OY + hh / 2], color=WH, lw=1.6, ls=(0, (6, 4))); M(ax, -.85, OY + hh / 2 - .12, [("\\frac{1}{2}", WH)], size=18)
chave_h(ax, -7 + .5, -7 + 2.5, OY + hh + .3, VEL, lbl_parts=[("T", VEL), ("=2{,}0\\,\\mathrm{s}", WH)], size=17)
M(ax, -6.25, .95, [("P", CI), ("@ NA MÃO", WH), ("\\ (x=0)", WH)], size=16)
slot(ax, [PMED, ("=\\frac{1}{2}\\,", WH), (MU, MAS), ("\\,", WH), ("v", VEL), ("\\,", WH), (W, VEL), ("^2", WH), ("A", X), ("^2", WH)])
coluna(ax, [([("P", CI), ("(0,t)=", WH), PMAX, ("\\,\\mathrm{sen}^2(", WH), (W, VEL), ("t)\\geq 0", WH)], 1.6),
            ([PMAX, ("=", WH), (MU, MAS), ("\\,", WH), ("v", VEL), ("\\,", WH), (W, VEL), ("^2", WH), ("A", X), ("^2", WH)], .6),
            ([("\\mathrm{sen}^2+\\cos^2=1\\Rightarrow\\langle\\mathrm{sen}^2\\rangle+\\langle\\cos^2\\rangle=1", WH)], -.4),
            ([("\\langle\\mathrm{sen}^2\\rangle=\\langle\\cos^2\\rangle\\Rightarrow\\langle\\mathrm{sen}^2\\rangle=\\frac{1}{2}", WH)], -1.4)])
salvar(fig, "14_B3-2_media.jpg")

# ════════════════════ B3-3 ════════════════════
fig, ax = tela("OS NÚMEROS DA BANCADA")
t0 = 4.5; sx = palco(ax, lambda x: seno(x, t0)); painel_u(ax)
xx = np.linspace(0, 4.0, 500); ax.plot(-7 + sx * xx, -1.5 + 25 * useno(xx, t0), color=WH, lw=2.4, zorder=5)
xa = .5; xl = np.linspace(xa, xa + 2.0, 300)
ax.fill_between(-7 + sx * xl, -1.5, -1.5 + 25 * useno(xl, t0), color=WH, alpha=.15, zorder=4)
M(ax, -7 + sx * (xa + 1.0), -2.05, [("0{,}0493\\,\\mathrm{J}", WH)], size=18, ha="center")
chave_h(ax, -7 + sx * xa, -7 + sx * (xa + 2.0), 2.5, LIMA, lbl_parts=[(LA, LIMA), ("=2{,}0\\,\\mathrm{m}", WH)], size=18)
MX = 0.0; medidor(ax, MX, -1.5, 2.0, .5, cima=True)
y_a, y_b = -1.5 + .02 + 1.96 * .25, -1.5 + .02 + 1.96 * .50
for yy_ in (y_a, y_b):
    ax.plot([MX - .16, MX + .16], [yy_, yy_], color=WH, lw=1.4, zorder=7)
chave_v(ax, MX - .22, y_a, y_b, WH, lado=-1)
M(ax, MX - .42, (y_a + y_b) / 2 - .1, [("0{,}0493\\,\\mathrm{J}", WH)], size=15, ha="right")
slot(ax, [PMED, ("=\\frac{1}{2}\\,", WH), (MU, MAS), ("\\,", WH), ("v", VEL), ("\\,", WH), (W, VEL), ("^2", WH), ("A", X), ("^2", WH)], size=24)
coluna(ax, [([PMAX, ("=2{,}0\\cdot 0{,}0247=0{,}0493\\,\\mathrm{W}", WH)], 1.6),
            ([PMED, ("=0{,}0247\\,\\mathrm{W}", WH)], .6),
            ([UMED, ("=\\frac{1}{2}", WH), (MU, MAS), (W, VEL), ("^2", WH), ("A", X), ("^2=0{,}0247\\,\\mathrm{J/m}", WH)], -.4),
            ([("@UMA BATIDA: ", WH), PMED, ("\\cdot", WH), ("T", VEL), ("=0{,}0493\\,\\mathrm{J}", WH)], -1.4),
            ([("\\ \\ =", WH), UMED, ("\\cdot", WH), (LA, LIMA)], -2.4)])
salvar(fig, "15_B3-3_bancada.jpg")

# ════════════════════ B3-4 alavancas (corda de 8,0 N) ════════════════════
fig, ax = tela("AS ALAVANCAS DA POTÊNCIA")
t0 = 4.5; V2 = 2.0
palco(ax, lambda x: seno(x, t0, k=W1 / V2, v=V2), rot_txt="VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×")
M(ax, -6.25, 2.65, [(FT, FC), ("=8{,}0\\,\\mathrm{N}", WH)], size=20)
M(ax, -3.25, 2.65, [("u_{\\mathrm{m\\acute{e}d}}", WH), ("@ IGUAL · ANDA 2× MAIS RÁPIDO", GEO)], size=18)
# painel de barras P_méd (cresce a cada momento): original · 2A · 2f · 4F_T
BB = -2.5; ESC = .35
ax.plot([-6.75, -1.25], [BB, BB], color=DIM, lw=1.2)
M(ax, -6.75, BB + 2.0, [PMED, ("@ (EM UNIDADES DO ORIGINAL)", GEO)], size=16)
for i, (lab, r) in enumerate(((["@ORIGINAL"], 1), ([("2", WH), ("A", X)], 4), ([("2", WH), ("f", VEL)], 4), ([("4", WH), (FT, FC)], 2))):
    xb_ = -6.0 + 1.5 * i
    if i == 0:
        ax.add_patch(Rectangle((xb_ - .25, BB), .5, ESC * r, fill=False, ec=CI, lw=1.4, ls=(0, (3, 3))))
    else:
        ax.add_patch(Rectangle((xb_ - .25, BB), .5, ESC * r, color=CI))
    M(ax, xb_, BB + ESC * r + .12, [("\\times %d" % r, WH)], size=16, ha="center")
    M(ax, xb_, BB - .38, [(lab[0], GEO)] if i == 0 else lab, size=15, ha="center")
slot(ax, [PMED, ("=\\frac{1}{2}", WH), ("<R", WH), (MU, MAS), (FT, FC), ("R>", WH), (W, VEL), ("^2", WH), ("A", X), ("^2", WH)])
coluna(ax, [([(MU, MAS), ("\\,", WH), ("v", VEL), ("=", WH), ("<R", WH), (MU, MAS), (FT, FC), ("R>", WH)], 1.6),
            ([("2", WH), ("A", X), ("\\to\\times 4\\ \\ \\cdot\\ \\ 2", WH), ("f", VEL), ("\\to\\times 4", WH)], .6),
            ([("4", WH), (FT, FC), ("\\to", WH), ("v", VEL), ("\\times 2\\to\\times 2", WH)], -.4)])
salvar(fig, "16_B3-4_alavancas.jpg")

fig, ax = tela("AS ALAVANCAS DA POTÊNCIA")
dados = [("(i)", "10 N", "1,0 mm", 10, 1.0, "1×"), ("(ii)", "40 N", "1,0 mm", 40, 1.0, "2×"),
         ("(iii)", "10 N", "4,0 mm", 10, 4.0, "16×"), ("(iv)", "20 N", "2,0 mm", 20, 2.0, "5,7×")]
T(ax, -4.5, 2.6, "QUATRO CORDAS IGUAIS · 10 Hz", GEO, size=16, ha="center")
for i, (n, F, Am, Fv, Av, rl) in enumerate(dados):
    yy = 1.5 - 1.15 * i; xs_ = np.linspace(-6.5, -2.75, 400); lam = .9 * np.sqrt(Fv / 10)     # λ ∝ v ∝ √F_T (mesma f e μ)
    ax.plot(xs_, yy + .1 * Av * np.cos(2 * np.pi * (xs_ + 6.5) / lam), color=STEEL, lw=2.0)
    M(ax, -7.25, yy - .1, [("\\mathrm{" + n + "}", WH)], size=18)
    T(ax, -2.5, yy + .18, F, FC, size=13); T(ax, -2.5, yy - .18, Am, X, size=13)
    r = np.sqrt(Fv) * Av ** 2 / np.sqrt(10); ax.add_patch(Rectangle((-1.25, yy - .14), .075 * r, .28, color=CI))
    T(ax, -1.25 + .075 * r + .1, yy, rl, WH, size=13)
slot(ax, [PMED, ("=\\frac{1}{2}", WH), ("<R", WH), (MU, MAS), (FT, FC), ("R>", WH), (W, VEL), ("^2", WH), ("A", X), ("^2", WH)])
coluna(ax, [([("<R", WH), (FT, FC), ("R>", WH), ("\\cdot", WH), ("A", X), ("^2:\\ 1\\ \\cdot\\ 2\\ \\cdot\\ 16\\ \\cdot\\ 4\\sqrt{2}\\approx 5{,}7", WH)], .6),
            ([("\\mathrm{(iii)}>\\mathrm{(iv)}>\\mathrm{(ii)}>\\mathrm{(i)}", WH)], -.4)])
leg(ax, -7.0, -3.1, "AMPLITUDES EM ESCALA · COMPRIMENTO DE ONDA PROPORCIONAL À RAIZ DA TENSÃO")
salvar(fig, "17_B3-4_quatro_cordas.jpg")

# ════════════════════ B4-1 varal ════════════════════
fig, ax = tela("UM VARAL")
for xp in (-7.0, -1.0):
    ax.plot([xp, xp], [-2.5, 1.75], color=STEEL, lw=5, solid_capstyle="round")
V3, W3, A3 = 12.0, 4 * np.pi, .075; xx = np.linspace(0, 9.0, 800); sxv = 6.0 / 9.0; syv = 10 * sxv     # AMPLIADO 10×
tv = .9; A_ = A3 / 10          # still depois do B4-1.p2: amplitude já caiu para um décimo
ax.plot(-7.0 + sxv * xx, 1.0 + syv * A3 * np.cos(W3 / V3 * xx - W3 * tv), color=STEEL, lw=1.4, alpha=.35, ls=(0, (4, 3)))
ax.plot(-7.0 + sxv * xx, 1.0 + syv * A_ * np.cos(W3 / V3 * xx - W3 * tv), color=STEEL, lw=2.2)
ax.add_patch(FancyBboxPatch((-7.67, 1.0 + syv * A_ * np.cos(-W3 * tv) - .22), .45, .44, boxstyle="round,pad=0,rounding_size=.12", fc="#13303C", ec=GEO, lw=1.6, zorder=6))
M(ax, -6.5, -.25, [(MU, MAS), ("=0{,}250\\,\\mathrm{kg/m}\\ \\cdot\\ ", WH), (FT, FC), ("=36{,}0\\,\\mathrm{N}", WH)], size=18)
M(ax, -6.5, -1.0, [("f", VEL), ("=2{,}00\\,\\mathrm{Hz}\\ \\cdot\\ ", WH), ("A", X), ("=7{,}5\\,\\mathrm{cm}", WH)], size=18)
# medidor P_méd ao lado do poste da direita: era 1,33 W, caiu para 13,3 mW
MX = -.5; ax.add_patch(Rectangle((MX - .09, -2.5), .18, 2.0, fill=False, ec=GEO, lw=1.2))
ax.plot([MX - .16, MX + .16], [-2.48 + 1.96, -2.48 + 1.96], color=CI, lw=1.2, ls=(0, (3, 2)))
ax.add_patch(Rectangle((MX - .07, -2.48), .14, 1.96 / 100 + .015, color=CI))
M(ax, MX, -2.85, [PMED], size=16, ha="center")
coluna(ax, [([(MU, MAS), ("\\,", WH), ("v", VEL), ("=0{,}250\\cdot 12{,}0=3{,}00\\,\\mathrm{kg/s}", WH)], 2.0),
            ([PMAX, ("=3{,}00\\cdot(4\\pi)^2\\cdot(0{,}075)^2", WH)], 1.0),
            ([("\\ \\ =3{,}00\\cdot 157{,}9\\cdot 0{,}005625=2{,}66\\,\\mathrm{W}", WH)], 0.0),
            ([PMED, ("=\\frac{1}{2}\\cdot 2{,}66=1{,}33\\,\\mathrm{W}", WH)], -1.0),
            ([("A", X), ("\\div 10\\to", WH), ("P", CI), ("\\div 100=13{,}3\\,\\mathrm{mW}", WH)], -2.0)])
leg(ax, -7.0, -3.1, "VARAL LONGO (9 m À MOSTRA) · DESLOCAMENTO AMPLIADO 10×")
salvar(fig, "18_B4-1_varal.jpg")

# ════════════════════ B5-1 tubo ════════════════════
fig, ax = tela("DA POTÊNCIA PARA A INTENSIDADE")
sx2 = 4.0 / 2.67
xm2 = np.linspace(0, 2.67, 600); ax.plot(-7 + sx2 * xm2, 1.5 + 15 * seno(xm2, 4.0), color=STEEL, lw=2.0)
for xc in np.arange(0, 2.67, 1 / 6):
    ax.add_patch(Circle((-7 + sx2 * xc, 1.5 + 15 * seno(np.array([xc]), 4.0)[0]), .08, fc=CONTA, ec=MAS, lw=1.1, zorder=5))
ax.add_patch(Circle((-7 + sx2 * 1.5, 1.5 + 15 * seno(np.array([1.5]), 4.0)[0]), .15, fill=False, ec=ANG, lw=2, zorder=6))
seta(ax, -7 + sx2 * 1.5 - .5, 2.55, 1.0, 0, CI, lw=2.4, hw=.18, hl=.35); M(ax, -7 + sx2 * 1.5 + .6, 2.45, [PMED], size=18)
# tubo: seções e frentes planas como elipses paralelas (vista lateral levemente oblíqua)
x0t, x1t, yb, yt_ = -6.5, -2.5, -2.5, -1.0; yc_ = (yb + yt_) / 2; R_ = (yt_ - yb) / 2
ax.plot([x0t, x1t], [yb, yb], color=GEO, lw=1.6); ax.plot([x0t, x1t], [yt_, yt_], color=GEO, lw=1.6)
from matplotlib.patches import Ellipse as _E
ax.add_patch(_E((x1t, yc_), .7, yt_ - yb, fill=False, ec=GEO, lw=1.6))
ax.add_patch(_E((x0t, yc_), .7, yt_ - yb, fill=False, ec=GEO, lw=1.2, ls=(0, (4, 3))))
for xf in np.arange(x0t + .5, x1t - .2, .5):                      # frentes planas: elipses paralelas à seção S
    ax.add_patch(_E((xf, yc_), .7, yt_ - yb - .12, fill=False, ec=WH, lw=1.0, alpha=.55))
ax.add_patch(_E((-3.5, yc_), .7, yt_ - yb, fc=GEO, alpha=.2, ec=GEO, lw=1.6)); M(ax, -3.5, yt_ + .2, [("S", GEO)], size=20, ha="center")
seta(ax, -4.25, yc_, 1.5, 0, CI, lw=2.4, hw=.18, hl=.35); M(ax, -2.6, yc_ + .2, [("I", CI)], size=20)
coluna(ax, [([("@CORDA: ", WH), PMED, ("@ ATRAVESSA UM PONTO", WH)], 2.0),
            ([("@3D: ", WH), ("I", CI), ("=", WH), PMED, ("/", WH), ("S", GEO), ("\\ \\ (\\mathrm{W/m^2})", WH)], 1.0),
            ([PMED, ("=1{,}0\\,\\mathrm{mW}\\ \\cdot\\ ", WH), ("S", GEO), ("=2{,}0\\,\\mathrm{cm^2}", WH)], 0.0),
            ([("I", CI), ("=1{,}0\\cdot 10^{-3}/2{,}0\\cdot 10^{-4}=5{,}0\\,\\mathrm{W/m^2}", WH)], -1.0),
            ([("@ONDAS MECÂNICAS: ", WH), ("I", CI), ("\\propto", WH), ("A", X), ("^2", WH), (W, VEL), ("^2", WH)], -2.0)])
leg(ax, -7.0, -3.1, "TUBO: FRENTES PLANAS, ÁREA CONSTANTE")
salvar(fig, "19_B5-1_intensidade.jpg")

# ════════════════════ S1 ════════════════════
fig, ax = tela("SÍNTESE")
coluna(ax, [([("P", CI), ("=-", WH), (FT, FC), ("(", WH)] + dyx(")") + [("(", WH)] + dyt(")") + [("@:  FORÇA × VELOCIDADE", WH)], 1.5),
            ([("u_K", CI), ("=", WH), ("u_U", MAG), ("\\ \\cdot\\ u=", WH), (MU, MAS), ("(", WH)] + dyt(")^2") + [("\\ \\cdot\\ ", WH), ("P", CI), ("=", WH), ("v", VEL), ("\\cdot u", WH)], 0.0),
            ([PMED, ("=\\frac{1}{2}\\,", WH), (MU, MAS), ("v", VEL), (W, VEL), ("^2", WH), ("A", X), ("^2\\ \\cdot\\ ", WH), ("I", CI), ("=", WH), PMED, ("/", WH), ("S", GEO)], -1.5)], x=-2.75, size=26)
# 1: ponto da corda com F_y e ∂y/∂t
xs_ = np.linspace(-6.25, -3.75, 200); ax.plot(xs_, 1.5 + .35 * np.cos(2.5 * (xs_ + 5)), color=STEEL, lw=2)
pxs = -5.0 + np.pi / 2 / 2.5;   # cruzamento descendente: F_y e ∂y/∂t para cima, P > 0
pys = 1.5 + .35 * np.cos(2.5 * (pxs + 5))
ax.add_patch(Circle((pxs, pys), .1, fc=CONTA, ec=MAS, lw=1.2, zorder=5)); seta(ax, pxs - .15, pys, 0, .6, FC, lw=1.8, hw=.12, hl=.24); seta(ax, pxs + .15, pys, 0, .6, VEL, lw=1.8, hw=.12, hl=.24)
# 2: u_K e u_U coincidindo
ax.plot([-6.25, -3.75], [-.5, -.5], color=DIM, lw=1.0)
ax.plot(xs_, -.5 + .9 * np.sin(2.5 * (xs_ + 5)) ** 2, color=CI, lw=2.2); ax.plot(xs_, -.5 + .9 * np.sin(2.5 * (xs_ + 5)) ** 2, color=MAG, lw=1.4, ls=(0, (4, 3)))
# 3: corda com chave λ e o medidor da mão
ax.plot(xs_, -1.75 + .3 * np.cos(2.5 * (xs_ + 6.25)), color=STEEL, lw=2); chave_h(ax, -6.25, -6.25 + 2 * np.pi / 2.5, -1.25, LIMA, size=12)
ax.add_patch(FancyBboxPatch((-6.85, -1.75 + .3 - .17), .34, .34, boxstyle="round,pad=0,rounding_size=.1", fc="#13303C", ec=GEO, lw=1.3))
ax.add_patch(Rectangle((-7.34, -2.5), .14, 1.0, fill=False, ec=GEO, lw=1.1)); ax.add_patch(Rectangle((-7.32, -2.48), .1, .6, color=CI))
salvar(fig, "20_S1_sintese.jpg")

# ════════════════════ S2 ════════════════════
fig, ax = tela(None)
XC = -3.0            # bico do pulso da bancada a 1,0 m da emenda (3 u/m), sobre uma conta
xm_ = np.linspace(-2.0, 0, 800)                      # metros: emenda em 0
ax.plot(3 * xm_, 1.0 + 15 * tri(xm_ - XC / 3), color=STEEL, lw=1.8)
ax.plot([0, 6], [1.0, 1.0], color=STEEL, lw=4.0)
for xc in np.arange(-6, 0.001, .5):
    ax.add_patch(Circle((xc, 1.0 + 15 * tri(np.array([xc / 3 - XC / 3]))[0]), .09, fc=CONTA, ec=MAS, lw=1.2, zorder=5))
for xc in np.arange(.5, 6.001, .5):
    ax.add_patch(Circle((xc, 1.0), .14, fc=CONTA, ec=MAS, lw=2.2, zorder=5))
seta(ax, XC + .75, 2.25, 1.0, 0, VEL, lw=2.2, hw=.18, hl=.35)
for xc in np.arange(-6, 0.001, .5):
    uv = MU1 * V1 ** 2 * tri_p(np.array([xc / 3 - XC / 3]))[0] ** 2; hh = 12.5 * uv
    if hh > .004:
        ax.add_patch(Rectangle((xc - .1, -1.5), .2, hh / 2, color=CI)); ax.add_patch(Rectangle((xc - .1, -1.5 + hh / 2), .2, hh / 2, color=MAG))
ax.plot([-6.25, 6.25], [-1.5, -1.5], color=DIM, lw=1.2)
ax.plot([0, 0], [.5, 1.5], color=GEO, lw=1.0, ls=(0, (3, 3)), alpha=.7)
T(ax, 0, 2.75, "PRÓXIMO VÍDEO · REFLEXÃO, TRANSMISSÃO E ONDAS EM 2D", TURQ, size=16, ha="center")
T(ax, 0, -2.4, "QUANDO A CORDA MUDA, PARA ONDE VAI A ENERGIA?", WH, size=26, ha="center")
salvar(fig, "21_S2_cta.jpg")

if FALTA:
    print("faltam:", FALTA)
