"""Quadros-alvo v2 (corrigido) do yt_0086 · FÍSICA II · EP. 14 · Pulsos e ondas progressivas.
Amostra em matplotlib (posição, tamanho, cor) em unidades do Manim (1 u = 120 px, origem no centro).
Curvas e números pelas fórmulas da verificação (55/55). O slinky do B2-1 é Three.js no vídeo; aqui vai uma amostra 2D.
Uso: python3 qa24t1_v2.py <pasta_saida> [prefixo ...]"""
import sys
from pathlib import Path
exec(open(Path(__file__).resolve().parent / "base24.py").read())
CONTA = "#2A3442"; GRADE = "#1A4A58"; VY = "#C9B8FF"
PT = "\\partial"

def coluna(ax, linhas, x=COLX, size=27):
    for parts, y in linhas:
        M(ax, x, y - .12, parts, size=size)
def topo(ax, txt, size=24): T(ax, 0, 3.05, txt, WH, size=size, ha="center")

# ── a corda (vista de cima, mesa lisa), 3 u por metro ──
ESC = 3.0
A, B, X0 = .15, .30, .5
def fref(s): return A * B**2 / (B**2 + (s - X0)**2)
def mao(ax, xm, y, dy=0.0):
    ax.plot([xm - .2, xm - .2], [y - .7, y + .7], color=GEO, lw=1.4, alpha=.6, zorder=3)        # trilho
    ax.add_patch(FancyBboxPatch((xm - .38, y + dy - .22), .36, .44, boxstyle="round,pad=0,rounding_size=.06",
                                fc="#16303C", ec=GEO, lw=1.6, zorder=6))
def corda(ax, yfun, xm=-7.0, y=1.8, Lm=2.2, passo=.10, hand=True, rot=True, cor_c=WH, marcar=None, r=.07, lw=2.0, esc=ESC, esc_y=None):
    """yfun(x_metros) -> deslocamento em metros. Desenha fio + contas. Retorna função de posição na tela."""
    ey = esc if esc_y is None else esc_y
    xs = np.linspace(0, Lm, 800)
    ax.plot(xm + esc * xs, y + ey * yfun(xs), color=STEEL, lw=lw, zorder=4, solid_capstyle="round")
    ax.plot([xm, xm + esc * Lm], [y, y], color=WH, lw=.8, ls=(0, (4, 4)), alpha=.25, zorder=2)
    for xc in np.arange(passo, Lm + 1e-9, passo):
        ec = TURQ if (marcar is not None and abs(xc - marcar) < 1e-6) else cor_c
        ax.add_patch(Circle((xm + esc * xc, y + ey * yfun(xc)), r, fc=CONTA, ec=ec, lw=1.4 if ec == cor_c else 2.4, zorder=5))
    if hand: mao(ax, xm, y, ey * yfun(0.0))
    if rot: T(ax, xm + .1, y - .95, "VISTA DE CIMA · MESA LISA", GEO, size=11, bold=False, alpha=.8)
    return lambda xmet, ymet=0: (xm + esc * xmet, y + ey * ymet)
def regua(ax, xm, y, Lm, passo=1.0, esc=ESC, sub=""):
    ax.plot([xm, xm + esc * Lm], [y, y], color=GEO, lw=1.0, alpha=.7, zorder=3)
    for k in np.arange(0, Lm + 1e-9, passo):
        ax.plot([xm + esc * k] * 2, [y - .07, y + .07], color=GEO, lw=1.0, alpha=.7)
        T(ax, xm + esc * k, y - .26, f"{k:g}".replace(".", ",") + sub, GEO, size=11, ha="center", bold=False)
def crono(ax, x, y, txt, cor=WH):
    ax.add_patch(Circle((x - .55, y), .17, fill=False, ec=GEO, lw=1.4, zorder=6))
    ax.plot([x - .55, x - .55], [y, y + .12], color=GEO, lw=1.4, zorder=6)
    if txt: M(ax, x - .28, y - .1, [(txt, cor)], size=20)
def painel(ax, ox, oy, w, h, passo=.5):
    for gx in np.arange(ox, ox + w + 1e-6, passo): ax.plot([gx, gx], [oy - .05, oy + h], color=GRADE, lw=.9, alpha=.8, zorder=2)
    for gy in np.arange(oy, oy + h + 1e-6, passo): ax.plot([ox, ox + w], [gy, gy], color=GRADE, lw=.9, alpha=.8, zorder=2)
def slotEM(ax, ok=None, x=4.3, y=-2.0):
    cartao_em(ax, x, y, [[("@ONDA LEVA ENERGIA", WH)], [("@TRANSV. × LONGIT.", WH)],
                          [("v", VEL), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS), ("R>", WH)]], escala=.68, ok=ok)

out = []
# ───────────────────────── H1 ─────────────────────────
fig, ax = tela()
P = corda(ax, lambda x: fref(x - 2.0), xm=-6.5, y=.6, Lm=4.5, rot=False)
T(ax, -6.4, -1.05, "VISTA DE CIMA · MESA LISA", GEO, size=11, bold=False, alpha=.8)
regua(ax, -6.5, -.35, 4.0, sub=" m")
xc, yc = P(2.5, A); seta(ax, xc - .1, yc + .35, .9, 0, VEL, lw=2.2, hw=.2, hl=.4); M(ax, xc + .95, yc + .25, [("v", VEL)], size=22)
crono(ax, 6.0, 2.4, "t = 2{,}0\\ \\mathrm{s}")
T(ax, 0, -2.4, "O PULSO ANDA 4 m EM 4 s", WH, size=24, ha="center")
salvar(fig, "01_H1_pulso.jpg")

fig, ax = tela()
P = corda(ax, lambda x: fref(x - 1.5), xm=-6.5, y=.6, Lm=4.5, marcar=2.0, rot=False)
T(ax, -6.4, -1.05, "VISTA DE CIMA · MESA LISA", GEO, size=11, bold=False, alpha=.8)
regua(ax, -6.5, -.35, 4.0, sub=" m")
x2, _ = P(2.0); ax.plot([x2, x2], [.6, .6 + ESC * A], color=GEO, lw=1.6, ls=(0, (3, 3)), zorder=3)
chave_v(ax, x2 + .32, .6, .6 + ESC * A, X, None, size=18, lado=1)
M(ax, x2 + .55, .6 + ESC * A + .32, [("15\\ \\mathrm{cm}", X)], size=18, ha="left")
crono(ax, 6.0, 2.4, "t = 1{,}5\\ \\mathrm{s}")
topo(ax, "O QUE ANDA, SE NENHUMA CONTA SAI DO LUGAR?")
T(ax, 0, -2.4, "A CONTA SÓ SOBE E DESCE: 15 cm", WH, size=24, ha="center")
salvar(fig, "02_H1_conta.jpg")

# ───────────────────────── A1 ─────────────────────────
fig, ax = tela(wm=False)
lg = np.asarray(LOGO); ax.imshow(lg, extent=(-2.6, 2.6, 1.6, 1.6 + 5.2 * LOGO.height / LOGO.width), zorder=6)
T(ax, 0, .55, "FÍSICA II · EP. 14", TURQ, size=20, ha="center")
T(ax, 0, -.25, "PULSOS E ONDAS PROGRESSIVAS", WH, size=44, ha="center")
T(ax, 0, -1.2, "NESTE VÍDEO: A FORMA QUE ANDA", GEO, size=22, ha="center")
salvar(fig, "03_A1_titulo.jpg")

fig, ax = tela("ONDAS MECÂNICAS")
paradas = [("EP. 14", "PULSOS"), ("EP. 15", "EQUAÇÃO DE ONDA"), ("EP. 16", "ENERGIA"),
           ("EP. 17", "REFLEXÃO E 2D"), ("EP. 18", "DISPERSÃO"), ("EP. 19", "EXERCÍCIOS")]
xs_ = np.linspace(-6.0, 6.0, 6); ax.plot([-6.3, 6.3], [.6, .6], color=GEO, lw=1.6, alpha=.7)
for i, (ep, nm) in enumerate(paradas):
    c = TURQ if i == 0 else GEO
    ax.add_patch(Circle((xs_[i], .6), .2 if i == 0 else .13, fc="#081A22", ec=c, lw=2.4 if i == 0 else 1.6, zorder=6))
    T(ax, xs_[i], 1.25, ep, c, size=15, ha="center"); T(ax, xs_[i], -.05, nm, WH if i == 0 else GEO, size=15, ha="center")
# ícones de traço simples
ic = lambda x, f, c=GEO: ax.plot(x + np.linspace(-.5, .5, 120), 2.05 + f(np.linspace(-.5, .5, 120)), color=c, lw=1.8)
ic(xs_[0], lambda s: .25 * .04 / (.04 + s**2), TURQ); ic(xs_[1], lambda s: .2 * np.sin(2 * np.pi * s))
ic(xs_[2], lambda s: .2 * np.sin(2 * np.pi * s) * (1 - abs(s))); ic(xs_[3], lambda s: .25 * np.exp(-((s + .2) / .12)**2) - .12 * np.exp(-((s - .3) / .12)**2))
ic(xs_[4], lambda s: .2 * np.sin(9 * s) * np.exp(-(s / .3)**2)); ic(xs_[5], lambda s: 0 * s)
T(ax, xs_[5], 2.05, "?", GEO, size=22, ha="center")
T(ax, xs_[0], -.6, "VOCÊ ESTÁ AQUI", TURQ, size=12, ha="center")
salvar(fig, "04_A1_mapa_modulo.jpg")

fig, ax = tela("UMA FILA DE CONTAS")
d = lambda x: .5 * np.clip(1 - x / .55, 0, 1) ** 2 / ESC     # a 1ª conta puxada, as vizinhas atrasadas
hs = [1.1, .62, .3, .12, .04, 0, 0, 0]
xsr = np.linspace(-5.5, 2.5, 8); ax.plot(xsr, .6 + np.array(hs), color=STEEL, lw=2, zorder=4)
for xx_, h_ in zip(xsr, hs): ax.add_patch(Circle((xx_, .6 + h_), .16, fc=CONTA, ec=TURQ if xx_ == xsr[0] else WH, lw=2, zorder=5))
seta(ax, xsr[0], .6 + 1.35, 0, .5, FC, lw=2.2, hw=.2, hl=.35)
for k in (1, 2, 3): seta(ax, xsr[k], .6 + hs[k] + .25, 0, .35 * hs[k] / .62 + .1, FC, lw=1.4, hw=.14, hl=.22)
T(ax, 0, -2.6, "CADA CONTA PUXA A VIZINHA", WH, size=24, ha="center")
salvar(fig, "05_A1_retomada.jpg")

# ───────────────────────── R1 ─────────────────────────
fig, ax = tela("COMO VOCÊ VIU NO ENSINO MÉDIO")
ax.add_patch(FancyBboxPatch((-4.6, -2.0), 9.2, 4.6, boxstyle="round,pad=0,rounding_size=.15", fc="#0A1E28", ec=GEO, lw=1.6, zorder=5))
T(ax, -4.3, 2.25, "ENSINO MÉDIO", GEO, size=13, z=7)
for i, (desc, y) in enumerate([("@ONDA LEVA ENERGIA, NÃO MATÉRIA", 1.4), ("@TRANSVERSAL × LONGITUDINAL", .3)]):
    M(ax, -2.6, y - .12, [(desc, WH)], size=26, z=7)
M(ax, -2.6, -.92, [("v", VEL), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS), ("R>", WH)], size=30, z=7)
for k in range(5): ax.add_patch(Circle((-3.9 + .22 * k, 1.35 + .18 * np.exp(-((k - 2) / .8)**2)), .07, fc=GEO, zorder=7))
tm_ = np.linspace(0, 1, 19); ax.plot(-4.1 + 1.0 * tm_, .3 + np.r_[0, [.1 * (-1)**i for i in range(17)], 0], color=GEO, lw=1.6, solid_joinstyle="round", zorder=7); ax.plot([-4.1, -3.1], [-.8, -.8], color=GEO, lw=1.6, zorder=7)
selo(ax, 0, -2.6, "ENSINO SUPERIOR · A ONDA COMO FUNÇÃO DE x E t · DE ONDE SAI A RAIZ", TURQ, size=15)
salvar(fig, "06_R1_ensino_medio.jpg")

# ───────────────────────── B1-1 ─────────────────────────
fig, ax = tela("FOTO E FILME")
P = corda(ax, lambda x: fref(x - 1.0), xm=-7.0, y=1.8, Lm=2.2, marcar=1.0)
crono(ax, -1.2, 2.9, "t = 1{,}0\\ \\mathrm{s}", X)
# painel FOTO: x de 0 a 2 m (1,5 u por metro), y em u = 6×metros
ox, oy = -7.0, -2.7; painel(ax, ox, oy, 2.7, 1.5, passo=.45)
eixos(ax, ox, oy, 2.7, h=1.5, rot="x", roty=(("y", X),), baixo=False)
xx = np.linspace(0, 2.0, 300); ax.plot(ox + 1.35 * xx, oy + 6 * fref(xx - 1.0), color=X, lw=3, zorder=4)
for k in (0, 1, 2): T(ax, ox + 1.35 * k, oy - .24, str(k), DIM, size=11, ha="center", bold=False)
T(ax, ox + 1.35, -.75, "FOTO", WH, size=15, ha="center")
ox2 = -3.3; painel(ax, ox2, oy, 2.7, 1.5, passo=.45)
eixos(ax, ox2, oy, 2.7, h=1.5, rot="t", roty=(("y", X),), baixo=False)
tt = np.linspace(0, 3.0, 300); ax.plot(ox2 + .9 * tt, oy + 6 * fref(1.0 - tt), color=X, lw=3, zorder=4)
for k in (0, 1, 2, 3): T(ax, ox2 + .9 * k, oy - .24, str(k), DIM, size=11, ha="center", bold=False)
T(ax, ox2 + 1.35, -.75, "FILME DE UMA CONTA", WH, size=15, ha="center")
coluna(ax, [([("y", X), ("=", WH), ("y", X), ("(", WH), ("x", GEO), (",\\,", WH), ("t", WH), (")", WH)], 2.5),
            ([("@t FIXO →  FOTO:", GEO), ("y", X), ("(", WH), ("x", GEO), (";\\,1{,}0\\ \\mathrm{s})", WH)], 1.75),
            ([("@x FIXO →  FILME:", GEO), ("y", X), ("(1{,}0\\ \\mathrm{m};\\,", WH), ("t", WH), (")", WH)], 1.0)])
salvar(fig, "07_B1-1_foto_filme.jpg")

# ───────────────────────── B1-2 ─────────────────────────
fig, ax = tela("O REFERENCIAL QUE ANDA JUNTO")
for tt_, al in ((0, .4),):
    xx = np.linspace(0, 2.2, 400); ax.plot(-7.0 + ESC * xx, 1.8 + ESC * fref(xx - tt_), color=GEO, lw=1.2, alpha=al, zorder=3)
P = corda(ax, lambda x: fref(x - 1.0), xm=-7.0, y=1.8, Lm=2.2)
xo, _ = P(1.5); ax.plot([xo, xo], [1.6, 2.6], color=TURQ, lw=1.4); ax.plot([xo - .2, xo + 1.2], [1.8, 1.8], color=TURQ, lw=1.4)
M(ax, xo + .05, 2.68, [("O'", TURQ)], size=18); M(ax, xo + 1.28, 1.50, [("x'", TURQ)], size=18)
chave_h(ax, -7.0 + ESC * .5, xo, 1.2, GEO, cima=False, lbl_parts=[("v", VEL), ("t", WH)], size=20)
coluna(ax, [([("y", X), ("(", WH), ("x", GEO), (",\\,0)=", WH), ("f", X), ("(", WH), ("x", GEO), (")", WH)], 2.5),
            ([("@NO REFERENCIAL QUE ANDA:", GEO), ("y", X), ("=", WH), ("f", X), ("(", WH), ("x'", GEO), (")", WH)], 1.75),
            ([("x'", GEO), ("=", WH), ("x", GEO), ("-", WH), ("v", VEL), ("\\,t", WH)], 1.0),
            ([("y", X), ("(", WH), ("x", GEO), (",\\,", WH), ("t", WH), (")=", WH), ("f", X), ("(", WH), ("x", GEO), ("-", WH), ("v", VEL), ("\\,t", WH), (")", WH)], .25),
            ([("f", X), ("(", WH), ("x", GEO), (")=", WH), ("A", X), ("b^2", GEO), ("/", WH), ("(", WH), ("b^2", GEO), ("+(", WH), ("x", GEO), ("-0{,}5)^2)", WH)], -.5),
            ([("A", X), ("=0{,}15\\ \\mathrm{m}\\quad", WH), ("b", GEO), ("=0{,}30\\ \\mathrm{m}", WH)], -1.1),
            ([("y", X), ("(", WH), ("x", GEO), (",\\,", WH), ("t", WH), (")=", WH), ("A", X), ("b^2", GEO), ("/", WH), ("(", WH), ("b^2", GEO), ("+(", WH), ("x", GEO), ("-0{,}5-1{,}0\\,", WH), ("t", WH), (")^2)", WH)], -1.85),
            ([("@t = 1,0 s:", WH), ("@PICO EM x = 1,5 m  · ", X), ("y", X), ("(1{,}8\\ \\mathrm{m};\\,1{,}0\\ \\mathrm{s})=", WH), ("A", X), ("/2", WH)], -2.6)], size=25)
moldura(ax, .45, -.05, 5.15, .62)
salvar(fig, "08_B1-2_referencial.jpg")

# ───────────────────────── B1-3 ─────────────────────────
fig, ax = tela("PARA QUE LADO ANDA?")
P = corda(ax, lambda x: fref(2.2 - x + .5 - .9), xm=-7.0, y=1.8, Lm=2.2, hand=False)
xc, yc = P(1.3, A); seta(ax, xc + .1, yc + .35, -.9, 0, VEL, lw=2.2, hw=.2, hl=.4); M(ax, xc - 1.1, yc + .25, [("v", VEL)], size=22, ha="right")
# a corcova que pisca (miniatura embaixo)
ox, oy = -6.6, -2.4
for k, al in ((1.0, .9), (.55, .5), (.2, .3)):
    s = np.linspace(-1.6, 1.6, 300); ax.plot(ox + 2.6 + s, oy + 1.6 * k * np.exp(-(s / .5)**2), color=X, lw=2.4, alpha=al)
ax.plot([ox + .8, ox + 4.4], [oy, oy], color=STEEL, lw=1.6); T(ax, ox + 4.8, oy + .6, "✗", GEO, size=28, ha="center")
T(ax, ox + 2.6, oy - .45, "CRESCE E SOME NO LUGAR", GEO, size=13, ha="center", bold=False)
coluna(ax, [([("x", GEO), ("-", WH), ("v", VEL), ("\\,t=c", WH), ("\\ \\rightarrow\\ ", WH), ("x", GEO), ("=c+", WH), ("v", VEL), ("\\,t", WH)], 2.5),
            ([("y", X), ("=", WH), ("g", X), ("(", WH), ("x", GEO), ("+", WH), ("v", VEL), ("\\,t", WH), (")", WH), ("@→ ANDA PARA −x", GEO)], 1.75),
            ([("y", X), ("=", WH), ("A", X), ("\\,e^{-x^2/b^2}\\,e^{-t^2}", WH), ("@: NÃO ANDA", GEO)], 1.0),
            ([("@ONDA PROGRESSIVA: x E t SÓ JUNTOS, EM", WH), ("x", GEO), ("\\mp", WH), ("v", VEL), ("\\,t", WH)], .25)], size=26)
moldura(ax, .45, -.12, 7.6, .6)
salvar(fig, "09_B1-3_sentido.jpg")

# ───────────────────────── B1-4 ─────────────────────────
def mao_torta(t):    # sobe 0,15 m em 0,5 s, desce em 1,0 s
    t = np.asarray(t, float); return np.where(t <= 0, 0, np.where(t <= .5, .3 * t, np.where(t <= 1.5, .15 - .15 * (t - .5), 0)))
fig, ax = tela("A CORDA GUARDA A HISTÓRIA DA MÃO")
P = corda(ax, lambda x: mao_torta(2.0 - x), xm=-7.0, y=1.8, Lm=2.2)
chave_h(ax, P(1.5)[0], P(2.0)[0], 1.45, GEO, cima=False, lbl_parts=[("0{,}5\\ \\mathrm{m}", WH)], size=18)
chave_h(ax, P(.5)[0], P(1.5)[0], 1.45, GEO, cima=False, lbl_parts=[("1{,}0\\ \\mathrm{m}", WH)], size=18)
ox, oy = -6.6, -3.0; painel(ax, ox, oy, 4.0, 1.5)
eixos(ax, ox, oy, 4.0, h=1.5, rot="t", roty=(("y(0,t)", X),), baixo=False)
tt = np.linspace(0, 2.0, 400); ax.plot(ox + 2 * tt, oy + 8 * mao_torta(tt), color=X, lw=3)
T(ax, ox + 2.0, -.9, "MÃO", WH, size=15, ha="center")
for k in (0.5, 1.0, 1.5, 2.0): T(ax, ox + 2 * k, oy - .25, f"{k:g}".replace(".", ","), DIM, size=11, ha="center", bold=False)
tt1 = np.linspace(0, .5, 50); ax.plot(ox + 2 * tt1, oy + 8 * mao_torta(tt1), color=TURQ, lw=3.4, zorder=5)
xr = np.linspace(1.5, 2.0, 50); ax.plot(-7.0 + ESC * xr, 1.8 + ESC * mao_torta(2.0 - xr), color=TURQ, lw=3.4, zorder=4.5)
T(ax, ox + 1.35, oy + .95, "SUBIDA", TURQ, size=12, ha="left"); T(ax, P(1.75)[0] + .4, 2.65, "FRENTE", TURQ, size=12, ha="center")
coluna(ax, [([("y", X), ("(0,\\,", WH), ("t", WH), (")=", WH), ("f", X), ("(-", WH), ("v", VEL), ("\\,t", WH), (")", WH)], 2.5),
            ([("f", X), ("(", WH), ("x", GEO), ("-", WH), ("v", VEL), ("\\,t", WH), (")=", WH), ("f", X), ("(-", WH), ("v", VEL), ("\\,(", WH), ("t", WH), ("-", WH), ("x", GEO), ("/", WH), ("v", VEL), ("))", WH)], 1.75),
            ([("=", WH), ("y", X), ("(0,\\,", WH), ("t", WH), ("-", WH), ("x", GEO), ("/", WH), ("v", VEL), (")", WH)], 1.15),
            ([("@ATRASO =", WH), ("x", GEO), ("/", WH), ("v", VEL)], .3),
            ([("@SUBIDA: 0,5 s → FRENTE: 0,5 m", WH)], -.45),
            ([("@DESCIDA: 1,0 s → TRÁS: 1,0 m", WH)], -1.05)], size=26)
salvar(fig, "10_B1-4_historia_mao.jpg")

# ───────────────────────── B2-1 (amostra 2D do Three.js) ─────────────────────────
def slinky(ax, desl, x0=-6.8, x1=-.6, y=1.2, n=70, pint=30, longit=False):
    us = np.linspace(0, 1, n)
    for i, u in enumerate(us):
        x = x0 + (x1 - x0) * u; dy = 0
        if longit: x += desl(u)
        else: dy = desl(u)
        c = TURQ if i == pint else STEEL
        ax.add_patch(Ellipse((x, y + dy), .16, .9, fill=False, ec=c, lw=2.4 if i == pint else 1.3, zorder=5 if i == pint else 4))
    ax.add_patch(Polygon([[x0 - .6, y - .7], [x1 + .6, y - .7], [x1 + .3, y - 1.2], [x0 - .3, y - 1.2]], closed=True, fc="#0E2A35", ec=GEO, lw=1, alpha=.5, zorder=2))
    T(ax, x0 - .3, y + 1.25, "THREE.JS · AMOSTRA 2D", GEO, size=10, bold=False, alpha=.7)
fig, ax = tela("TRANSVERSAL E LONGITUDINAL")
slinky(ax, lambda u: .6 * np.exp(-((u - .43) / .07)**2), y=1.6)
seta(ax, -3.6, 1.6, 0, .55, X, lw=2.2, hw=.18, hl=.3); seta(ax, -3.2, 2.75, .9, 0, VEL, lw=2.2, hw=.2, hl=.4); M(ax, -2.2, 2.65, [("v", VEL)], size=22)
slinky(ax, lambda u: .42 * np.exp(-((u - .52) / .07)**2), y=-1.7, longit=True, pint=38)
seta(ax, -3.1, -1.7, .55, 0, X, lw=2.2, hw=.18, hl=.3); seta(ax, -1.95, -.55, .9, 0, VEL, lw=2.2, hw=.2, hl=.4); M(ax, -.95, -.65, [("v", VEL)], size=22)
T(ax, -4.3, -.6, "RAREFAÇÃO", GEO, size=13, ha="center"); T(ax, -2.8, -.6, "COMPRESSÃO", GEO, size=13, ha="center")
coluna(ax, [([("@TRANSVERSAL: DESLOCAMENTO", WH), ("\\perp", WH), ("@PROPAGAÇÃO", WH)], 2.5),
            ([("@LONGITUDINAL: DESLOCAMENTO", WH), ("\\parallel", WH), ("@PROPAGAÇÃO", WH)], 1.75),
            ([("u", X), ("(", WH), ("x", GEO), (",\\,", WH), ("t", WH), (")=", WH), ("f", X), ("(", WH), ("x", GEO), ("-", WH), ("v", VEL), ("\\,t", WH), (")", WH)], 1.0)], size=25)
slotEM(ax, ok=1)
salvar(fig, "11_B2-1_slinky.jpg")

# ───────────────────────── B2-2 ─────────────────────────
fig, ax = tela("TERREMOTO: DUAS ONDAS, DUAS VELOCIDADES")
ex, sx, yy = -6.6, -1.0, 1.9
T(ax, ex, yy, "✶", GEO, size=26, ha="center"); ax.add_patch(Polygon([[sx - .18, yy - .15], [sx + .18, yy - .15], [sx, yy + .2]], fc=GEO))
chave_h(ax, ex, sx, yy - .45, GEO, cima=False, lbl_parts=[("d", GEO), ("=84\\ \\mathrm{km}", WH)], size=19)
xp = ex + (sx - ex) * .85; xs2 = ex + (sx - ex) * .5
for k in range(6): ax.plot([xp - .12 * k] * 2, [yy + .45, yy + .85], color=VEL, lw=1.6)
s = np.linspace(xs2 - .7, xs2, 100); ax.plot(s, yy + .65 + .18 * np.sin(30 * s), color=VEL, lw=1.6, ls=(0, (3, 2)))
M(ax, xp + .2, yy + .55, [("P", VEL)], size=20); M(ax, xs2 + .2, yy + .55, [("S", VEL)], size=20)
T(ax, (ex + sx) / 2, 3.05, "VALORES TÍPICOS DA CROSTA", GEO, size=11, ha="center", bold=False)
ox, oy = -7.0, -2.4; painel(ax, ox, oy - .8, 6.0, 1.6)
ax.plot([ox, ox + 6.0], [oy, oy], color=DIM, lw=1.4); T(ax, ox + 3.0, -.4, "SISMÓGRAFO", WH, size=15, ha="center")
tt = np.linspace(0, 30, 3000); sig = .15 * np.sin(9 * tt) * (tt > 14) * np.exp(-(tt - 14) / 6) + .6 * np.sin(5 * tt) * (tt > 24) * np.exp(-(tt - 24) / 3)
ax.plot(ox + tt / 5, oy + sig, color=X, lw=1.4)
for k in (0, 10, 14, 20, 24, 30): T(ax, ox + k / 5, oy - 1.05, str(k), DIM, size=11, ha="center", bold=False)
T(ax, ox + 6.35, oy - 1.05, "t (s)", DIM, size=11, ha="left", bold=False)
chave_h(ax, ox + 14 / 5, ox + 24 / 5, oy + .75, GEO, lbl_parts=[("\\Delta t=10\\ \\mathrm{s}", WH)], size=17)
coluna(ax, [([("@ONDA P (LONGIT.):", WH), ("v_P", VEL), ("\\approx 6{,}0\\ \\mathrm{km/s}", WH)], 2.5),
            ([("@ONDA S (TRANSV.):", WH), ("v_S", VEL), ("\\approx 3{,}5\\ \\mathrm{km/s}", WH)], 1.95),
            ([("\\Delta t=", WH), ("d", GEO), ("/", WH), ("v_S", VEL), ("-", WH), ("d", GEO), ("/", WH), ("v_P", VEL)], 1.2),
            ([("d", GEO), ("=\\Delta t\\,/\\,(1/", WH), ("v_S", VEL), ("-1/", WH), ("v_P", VEL), (")", WH)], .45),
            ([("d=10\\,/\\,(0{,}286-0{,}167)=10\\,/\\,0{,}119\\approx 84\\ \\mathrm{km}", WH)], -.3),
            ([("84/3{,}5-84/6{,}0=24-14=10\\ \\mathrm{s}", WH), ("@✓", TURQ)], -1.05)], size=25)
salvar(fig, "12_B2-2_terremoto.jpg")

# ───────────────────────── B3-1 ─────────────────────────
fig, ax = tela("A VELOCIDADE É DO MEIO")
for y0, lbl, tc, fx in ((2.0, [("F_T", FC), ("=2{,}0\\ \\mathrm{N}\\quad", WH), ("\\mu", MAS), ("=2{,}0\\ \\mathrm{kg/m}", WH)], "2{,}0\\ \\mathrm{s}", lambda x: fref(x - 1.5)),
                        (.3, [("F_T", FC), ("=8{,}0\\ \\mathrm{N}", WH)], "1{,}0\\ \\mathrm{s}", lambda x: fref(x - 1.5)),
                        (-1.4, [("\\mu", MAS), ("=8{,}0\\ \\mathrm{kg/m}", WH)], "4{,}0\\ \\mathrm{s}", lambda x: fref(x - 1.5))):
    P = corda(ax, fx, xm=-6.5, y=y0, Lm=2.6, rot=(y0 < -1), r=.07 if y0 > -1 else .1)
    M(ax, -6.5, y0 + .75, lbl, size=17); crono(ax, 2.6, y0 + .1, tc)
    xl = P(2.0)[0]; ax.plot([xl, xl], [y0 - .3, y0 + .6], color=GEO, lw=1.2, ls=(0, (3, 3)))
T(ax, P(2.0)[0], 2.95, "2,0 m", GEO, size=12, ha="center", bold=False)
M(ax, 4.2, 2.5 - .12, [("@FORMA E TAMANHO: MESMA", WH), ("v", VEL)], size=22)
for txt, y in (([("4\\times", WH), ("F_T", FC), ("\\rightarrow 2\\times", WH), ("v", VEL)], 1.75), ([("4\\times", WH), ("\\mu", MAS), ("\\rightarrow", WH), ("v", VEL), ("/2", WH)], 1.0)):
    M(ax, 4.2, y - .12, txt, size=26)
salvar(fig, "13_B3-1_tres_cordas.jpg")

# ───────────────────────── B3-2 ─────────────────────────
fig, ax = tela("O PALPITE DAS UNIDADES")
P = corda(ax, lambda x: fref(x - 1.0), xm=-7.0, y=1.8, Lm=2.2)
coluna(ax, [([("[", WH), ("F_T", FC), ("]=\\mathrm{kg\\cdot m/s^2}\\qquad[", WH), ("\\mu", MAS), ("]=\\mathrm{kg/m}", WH)], 2.5),
            ([("[", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS), ("]=(\\mathrm{kg\\cdot m/s^2})\\,/\\,(\\mathrm{kg/m})=\\mathrm{m^2/s^2}", WH)], 1.75),
            ([("v", VEL), ("=C\\,", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS), ("R>", WH)], 1.0),
            ([("3\\times\\,", WH), ("t", WH), ("\\ \\rightarrow\\ ", WH), ("v", VEL), ("/3\\ \\rightarrow\\ ", WH), ("F_T", FC), ("/9", WH)], .25)], size=26)
salvar(fig, "14_B3-2_unidades.jpg")

# ───────────────────────── B3-3 ─────────────────────────
def b33(final):
    fig, ax = tela("O EMPURRÃO DA MÃO")
    vy, v, t = .30, 1.0, 1.2        # m/s, m/s, s (desenho)
    rampa = lambda x: np.where(x < v * t, vy * t * (1 - x / (v * t)), 0)
    P = corda(ax, rampa, xm=-6.75, y=1.2, Lm=2.2, cor_c=WH, rot=False)
    T(ax, -6.75, 2.9, "VISTA DE CIMA · MESA LISA", GEO, size=11, bold=False, alpha=.8)
    xm_, ym_ = P(0, vy * t); xp, yp = P(v * t)
    for xx in np.arange(.1, v * t, .2):
        a, b = P(xx, rampa(xx)); seta(ax, a, b + .1, 0, .3, VY, lw=1.4, hw=.12, hl=.2)
    M(ax, xp + .1, yp - .45, [("P", WH)], size=18)
    seta(ax, xp + .2, yp + .3, .7, 0, VEL, lw=2, hw=.16, hl=.3); M(ax, xp + .95, yp + .2, [("v", VEL)], size=20)
    # triângulo da corda
    ax.add_patch(Polygon([[xm_, ym_], [xm_, yp], [xp, yp]], closed=True, fc=X, alpha=.22, ec=X, lw=1.4, zorder=3))
    chave_v(ax, xm_ - .35, yp, ym_, X, [("v_y\\,t", VY)], size=18, lado=-1)
    chave_h(ax, xm_, xp, yp - .35, GEO, cima=False, lbl_parts=[("v", VEL), ("\\,t", WH)], size=18)
    # triângulo das forças (ampliado, à parte)
    fx0, fy0 = -6.0, -2.6
    ax.add_patch(Polygon([[fx0, fy0], [fx0 + 2.6, fy0], [fx0, fy0 + .55]], closed=True, fc=FC, alpha=.12, ec=FC, lw=1.2))
    seta(ax, fx0 + 2.6, fy0, -2.6, 0, FC, lw=2.2, hw=.18, hl=.32); seta(ax, fx0, fy0, 0, .55, FC, lw=2.2, hw=.18, hl=.32)
    M(ax, fx0 + 1.3, fy0 - .5, [("F_T", FC)], size=20, ha="center"); M(ax, fx0 - .45, fy0 + .15, [("F_y", FC)], size=20, ha="right")
    T(ax, fx0 + 1.3, fy0 + 1.05, "FORÇAS DA MÃO NA CORDA", GEO, size=12, ha="center", bold=False)
    M(ax, -6.9, -.75, [("@INCLINAÇÃO PEQUENA: TENSÃO", GEO), ("\\approx", GEO), ("F_T", FC)], size=15)
    L = [([("F_y", FC), ("/", WH), ("F_T", FC), ("=", WH), ("v_y", VY), ("\\,t\\,/\\,", WH), ("v", VEL), ("\\,t", WH)], 2.5),
         ([("F_y", FC), ("=", WH), ("F_T", FC), ("\\,", WH), ("v_y", VY), ("/", WH), ("v", VEL)], 1.75),
         ([("@IMPULSO:", GEO), ("F_y", FC), ("\\,t=", WH), ("F_T", FC), ("\\,(", WH), ("v_y", VY), ("/", WH), ("v", VEL), (")\\,t", WH)], 1.0),
         ([("@MOMENTO:", GEO), ("(", WH), ("\\mu", MAS), ("\\,", WH), ("v", VEL), ("\\,t)\\,", WH), ("v_y", VY)], .25)]
    if final:
        L += [([("F_T", FC), ("\\,(", WH), ("v_y", VY), ("/", WH), ("v", VEL), (")\\,t=", WH), ("\\mu", MAS), ("\\,", WH), ("v", VEL), ("\\,t\\,", WH), ("v_y", VY)], -.5),
              ([("v^2", VEL), ("=", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS)], -1.25),
              ([("v", VEL), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS), ("R>", WH), ("\\ \\rightarrow\\ C=1", WH), ("@✓", TURQ)], -2.0),
              ([("<R", WH), ("2{,}0/2{,}0", WH), ("R>", WH), ("=1{,}0\\ \\mathrm{m/s}\\qquad", WH), ("<R", WH), ("8{,}0/2{,}0", WH), ("R>", WH), ("=2{,}0\\ \\mathrm{m/s}", WH)], -2.75)]
    coluna(ax, L, size=25)
    if final:
        moldura(ax, .45, -2.38, 4.6, -1.62); slotEM(ax, ok=[1, 2], x=-2.8, y=-1.5)
    salvar(fig, "16_B3-3_raiz.jpg" if final else "15_B3-3_triangulos.jpg")
b33(False); b33(True)

# ───────────────────────── B3-4 ─────────────────────────
fig, ax = tela("O SINAL NO POÇO DA MINA")
for xw in (-5.2, -2.8): ax.plot([xw, xw], [-3.3, 2.9], color=GEO, lw=1.6, alpha=.7)
ax.plot([-5.8, -2.2], [2.9, 2.9], color=GEO, lw=2)
yy = np.linspace(-2.6, 2.9, 300); ax.plot(-4.0 + .25 * np.exp(-((yy - 1.0) / .3)**2), yy, color=STEEL, lw=2)
ax.add_patch(FancyBboxPatch((-4.4, -3.3), .8, .7, boxstyle="round,pad=0,rounding_size=.05", fc=BLOCO, ec=MAS, lw=2))
M(ax, -6.9, -3.05, [("m", MAS), ("=20{,}0\\ \\mathrm{kg}", WH)], size=18)
chave_v(ax, -2.4, -2.6, 2.9, GEO, [("80{,}0\\ \\mathrm{m}", WH)], size=17, lado=1)
seta(ax, -3.55, .6, 0, .8, VEL, lw=2, hw=.16, hl=.3); M(ax, -3.4, 1.0, [("v", VEL)], size=20)
M(ax, -6.9, 2.2, [("@CORDA: ", GEO), ("2{,}00\\ \\mathrm{kg}", MAS)], size=18)
crono(ax, -1.2, 2.6, "0{,}90\\ \\mathrm{s}")
coluna(ax, [([("F_T", FC), ("=", WH), ("m", MAS), ("g=20{,}0\\cdot 9{,}80=196\\ \\mathrm{N}", WH)], 2.5),
            ([("\\mu", MAS), ("=2{,}00/80{,}0=0{,}0250\\ \\mathrm{kg/m}", WH)], 1.75),
            ([("v", VEL), ("=", WH), ("<R", WH), ("196/0{,}0250", WH), ("R>", WH), ("=", WH), ("<R", WH), ("7840", WH), ("R>", WH), ("=88{,}5\\ \\mathrm{m/s}", WH)], 1.0),
            ([("t", WH), ("=80{,}0/88{,}5=0{,}904\\ \\mathrm{s}", WH)], .25)], size=26)
salvar(fig, "17_B3-4_mina.jpg")

# ───────────────────────── B3-5 ─────────────────────────
fig, ax = tela("O BLOCO DE FERRO")
ax.add_patch(Rectangle((-7.2, 1.0), .16, 1.6, color=STEEL)); ax.plot([-7.04, -2.2], [1.8, 1.8], color=STEEL, lw=2)
for xc in np.arange(-6.7, -2.3, .4): ax.add_patch(Circle((xc, 1.8), .06, fc=CONTA, ec=WH, lw=1))
ax.add_patch(Circle((-1.95, 1.55), .25, fill=False, ec=GEO, lw=1.8)); ax.plot([-1.7, -1.7], [1.55, -.6], color=STEEL, lw=2)
ax.add_patch(Rectangle((-2.15, -1.8), .9, 1.2, fc=BLOCO, ec=MAS, lw=2, zorder=5)); M(ax, -1.7, -1.3, [("\\rho", MAS)], size=22, ha="center", z=6)
ax.add_patch(Rectangle((-2.8, -3.3), 2.2, 2.3, fc=FC, alpha=.18, ec=GEO, lw=1.4, zorder=4))
ax.plot([-2.8, -.6], [-1.0, -1.0], color=FC, lw=1.4, zorder=4); M(ax, -.45, -2.4, [("\\rho_{\\mathrm{água}}", MAS)], size=18)
chave_v(ax, -1.05, -1.8, -1.0, GEO, [("@2/3", WH)], size=14, lado=1)
seta(ax, -1.7, -1.8, 0, -.95, FC, lw=2.0, z=7, hw=.15, hl=.26); M(ax, -1.55, -2.65, [("P", FC)], size=17)
seta(ax, -1.7, -.6, 0, .75, FC, lw=2.0, z=7, hw=.15, hl=.26); M(ax, -1.5, -.1, [("F_T'", FC)], size=17)
seta(ax, -2.05, -1.65, 0, .45, FC, lw=2.0, z=7, hw=.15, hl=.26); M(ax, -2.35, -1.45, [("E", FC)], size=17, ha="right")
T(ax, -4.6, 2.5, "v: 100 % → 95,5 %", VEL, size=17, ha="center")
coluna(ax, [([("v'", VEL), ("/", WH), ("v", VEL), ("=", WH), ("<R", WH), ("F_T'", FC), ("/", WH), ("F_T", FC), ("R>", WH), ("=0{,}955", WH)], 2.5),
            ([("F_T", FC), ("=", WH), ("\\rho", MAS), ("\\,V\\,g", WH)], 1.8),
            ([("F_T'", FC), ("=", WH), ("\\rho", MAS), ("\\,V\\,g-", WH), ("\\rho_{\\mathrm{água}}", MAS), ("\\,(2/3)\\,V\\,g", WH)], 1.2),
            ([("F_T'", FC), ("/", WH), ("F_T", FC), ("=1-(2/3)\\,", WH), ("\\rho_{\\mathrm{água}}", MAS), ("/", WH), ("\\rho", MAS), ("=0{,}955^2=0{,}912", WH)], .45),
            ([("(2/3)\\,", WH), ("\\rho_{\\mathrm{água}}", MAS), ("/", WH), ("\\rho", MAS), ("=0{,}088\\ \\rightarrow\\ ", WH), ("\\rho", MAS), ("=7{,}6\\,", WH), ("\\rho_{\\mathrm{água}}", MAS)], -.3),
            ([("\\rho", MAS), ("\\approx 7{,}6\\ \\mathrm{g/cm^3}", WH), ("@: FERRO", WH)], -1.05)], size=25)
moldura(ax, .45, -1.4, 5.3, -.62)
salvar(fig, "18_B3-5_bloco.jpg")

# ───────────────────────── B4-1 ─────────────────────────
fig, ax = tela("A CONTA E A ONDA")
P = corda(ax, lambda x: fref(x - .6), xm=-7.0, y=1.4, Lm=2.2)
s_ = sp_ = None
for xc in np.arange(.1, 2.2 + 1e-9, .1):
    sl = -2 * A * B**2 * (xc - 1.1) / (B**2 + (xc - 1.1)**2) ** 2; vyc = -1.0 * sl
    a, b = P(xc, fref(xc - .6))
    if abs(vyc) > .03: seta(ax, a, b + np.sign(vyc) * .1, 0, 1.6 * vyc, VY, lw=1.5, hw=.12, hl=.18)
xt = 1.1 + B / np.sqrt(3); a, b = P(xt, fref(xt - .6)); slp = -2 * A * B**2 * (xt - 1.1) / (B**2 + (xt - 1.1)**2) ** 2
ax.plot([a - .9, a + .9], [b - .9 * slp, b + .9 * slp], color=WH, lw=1.4, zorder=6)
M(ax, a + .75, b - .75, [(f"{PT} y/{PT} x", WH)], size=17)
seta(ax, P(1.1)[0] + .4, 2.65, .8, 0, VEL, lw=2, hw=.16, hl=.3); M(ax, P(1.1)[0] + 1.3, 2.55, [("v", VEL)], size=20)
T(ax, -3.7, -.6, "∂: DERIVADA PARCIAL (O OUTRO FICA PARADO)", GEO, size=12, ha="center", bold=False)
coluna(ax, [([("v_y", VY), ("=", WH), (f"{PT} y/{PT} t", WH)], 2.5),
            ([("y", X), ("=", WH), ("f", X), ("(s)\\qquad s=", WH), ("x", GEO), ("-", WH), ("v", VEL), ("\\,t", WH)], 1.75),
            ([(f"{PT} y/{PT} t=", WH), ("f'", X), ("(s)\\cdot {PT} s/{PT} t=-".replace("{PT}", PT), WH), ("v", VEL), ("\\,", WH), ("f'", X), ("(s)", WH)], 1.0),
            ([(f"{PT} y/{PT} x=", WH), ("f'", X), (f"(s)\\cdot {PT} s/{PT} x=", WH), ("f'", X), ("(s)", WH)], .25),
            ([("v_y", VY), ("=-", WH), ("v", VEL), (f"\\,{PT} y/{PT} x", WH)], -.5),
            ([("@MÁXIMO:", GEO), ("1{,}0\\ \\mathrm{m/s}\\cdot 0{,}325=0{,}33\\ \\mathrm{m/s}", WH)], -1.25)], size=26)
moldura(ax, .45, -.85, 3.6, -.1)
salvar(fig, "19_B4-1_conta_e_onda.jpg")

# ───────────────────────── B4-2 ─────────────────────────
def mao2(t):
    t = np.asarray(t, float); return np.where(t <= 0, 0, np.where(t <= .5, .2 * t, np.where(t <= 1.5, .1 - .1 * (t - .5), 0)))
fig, ax = tela("A CORDA DE VINTE METROS")
E2 = 6.6 / 20; EY = E2 * 20
P = corda(ax, lambda x: mao2(1.7 - x / 10), xm=-7.0, y=1.6, Lm=20, passo=.5, esc=E2, esc_y=EY, r=.05, rot=False)
ax.add_patch(Rectangle((-.4, 1.0), .14, 1.4, color=STEEL)); T(ax, -.33, 2.65, "POSTE", GEO, size=10, ha="center", bold=False)
T(ax, -3.7, 3.0, "ALTURA AMPLIADA 20×", GEO, size=11, ha="center", bold=False, alpha=.8)
regua(ax, -7.0, .95, 20, passo=5, esc=E2, sub=" m")
for xm_ in (2, 12, 17): ax.plot([P(xm_)[0]] * 2, [1.05, 1.6 + EY * mao2(1.7 - xm_ / 10) + .1], color=GEO, lw=1, ls=(0, (3, 3)))
for xm_ in (13, 14.5, 16): a, b = P(xm_, mao2(1.7 - xm_ / 10)); seta(ax, a, b + .08, 0, .4, VY, lw=1.4, hw=.11, hl=.17)
for xm_ in (4, 7, 10): a, b = P(xm_, mao2(1.7 - xm_ / 10)); seta(ax, a, b - .08, 0, -.2, VY, lw=1.4, hw=.11, hl=.17)
for xm_, lb in ((2, "2"), (12, "12"), (17, "17")): T(ax, P(xm_)[0], 2.85, lb + " m", WH, size=12, ha="center")
ox, oy = -6.6, -3.1; painel(ax, ox, oy, 4.0, 1.5)
eixos(ax, ox, oy, 4.0, h=1.5, rot="t", roty=(("y(0,t)", X),), baixo=False)
tt = np.linspace(0, 2.0, 400); ax.plot(ox + 2 * tt, oy + 12 * mao2(tt), color=X, lw=3)
for k in (.5, 1.0, 1.5, 2.0): T(ax, ox + 2 * k, oy - .25, f"{k:g}".replace(".", ","), DIM, size=11, ha="center", bold=False)
T(ax, ox + 2.0, -1.1, "MÃO", WH, size=15, ha="center")
coluna(ax, [([("\\mu", MAS), ("=2/20=0{,}100\\ \\mathrm{kg/m}", WH)], 2.5),
            ([("v", VEL), ("=", WH), ("<R", WH), ("10/0{,}100", WH), ("R>", WH), ("=", WH), ("<R", WH), ("100", WH), ("R>", WH), ("=10{,}0\\ \\mathrm{m/s}", WH)], 1.95),
            ([("@MÃO: SOBE A 0,20 m/s POR 0,5 s · DESCE A 0,10 m/s POR 1,0 s", WH)], 1.3),
            ([("@FRENTE:", GEO), ("x=10{,}0\\cdot 1{,}7=17\\ \\mathrm{m}", WH)], .65),
            ([("@PICO:", GEO), ("10{,}0\\cdot(1{,}7-0{,}5)=12\\ \\mathrm{m}", WH), ("@CAUDA:", GEO), ("10{,}0\\cdot(1{,}7-1{,}5)=2{,}0\\ \\mathrm{m}", WH)], 0.0),
            ([("@FRENTE:", GEO), ("\\partial y/\\partial x=-0{,}10/5=-0{,}020\\ \\rightarrow\\ ", WH), ("v_y", VY), ("=+0{,}20\\ \\mathrm{m/s}", WH), ("@✓", TURQ)], -.7),
            ([("@TRÁS:", GEO), ("\\partial y/\\partial x=+0{,}10/10=+0{,}010\\ \\rightarrow\\ ", WH), ("v_y", VY), ("=-0{,}10\\ \\mathrm{m/s}", WH), ("@✓", TURQ)], -1.4)], size=21)
salvar(fig, "20_B4-2_corda_20m.jpg")

# ───────────────────────── S1 ─────────────────────────
fig, ax = tela("SÍNTESE")
linhas = [([("@ONDA = FORMA QUE ANDA:", WH), ("y", X), ("=", WH), ("f", X), ("(", WH), ("x", GEO), ("-", WH), ("v", VEL), ("\\,t", WH), (")", WH)], 1.6),
          ([("@v É DO MEIO:", WH), ("v", VEL), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("\\mu", MAS), ("R>", WH)], .4),
          ([("@A CONTA SÓ SOBE E DESCE:", WH), ("v_y", VY), ("=-", WH), ("v", VEL), (f"\\,{PT} y/{PT} x", WH)], -.8)]
for parts, y in linhas: M(ax, -3.2, y - .12, parts, size=28)
s = np.linspace(-.5, .5, 100)
ax.plot(-5.2 + s, 1.6 + .35 * .04 / (.04 + s**2), color=X, lw=2.2); ax.plot([-5.0, -5.0], [1.4, 2.1], color=TURQ, lw=1.2)
ax.plot([-5.7, -4.7], [.4, .4], color=GEO, lw=1.2); crono(ax, -4.6, .75, "", WH)
ax.add_patch(Circle((-5.2, -.8), .1, fc=CONTA, ec=TURQ, lw=2)); seta(ax, -5.2, -.65, 0, .45, VY, lw=1.6, hw=.12, hl=.18)
T(ax, 0, -2.4, "O QUE ANDA?  ANDA A FORMA", TURQ, size=26, ha="center")
salvar(fig, "21_S1_sintese.jpg")

# ───────────────────────── S2 ─────────────────────────
fig, ax = tela(wm=True)
P = corda(ax, lambda x: .12 * np.sin(2 * np.pi * (x - 0.0) / 1.0) * (x < 2.8), xm=-6.5, y=1.2, Lm=4.5, rot=False)
T(ax, 0, -.6, "PRÓXIMO VÍDEO · EQUAÇÃO DE ONDA EM CORDAS", TURQ, size=20, ha="center")
T(ax, 0, -1.6, "UMA CORDA PENDURADA NO TETO:", WH, size=28, ha="center")
T(ax, 0, -2.3, "O PULSO QUE SOBE ACELERA OU FREIA?", WH, size=28, ha="center")
salvar(fig, "22_S2_cta.jpg")

# folha de contato
if not SO:
    ims = sorted(p for p in OUT.glob("[0-9][0-9]_*.jpg") if not p.name.startswith("00_")); n = len(ims); cols = 4; rows = (n + cols - 1) // cols
    W_, H_ = 480, 270; sheet = Image.new("RGB", (cols * W_, rows * H_), (5, 18, 26))
    for i, p in enumerate(ims):
        sheet.paste(Image.open(p).resize((W_, H_)), ((i % cols) * W_, (i // cols) * H_))
    sheet.save(OUT / "00_folha_contato_v2.jpg", quality=90); print("ok folha", n)
