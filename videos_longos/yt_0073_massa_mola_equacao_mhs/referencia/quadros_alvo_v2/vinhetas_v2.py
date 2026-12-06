"""Vinhetas do trailer (H2) do yt_0073 em TELA CHEIA, uma por gatilho. Usa os helpers do qa21.py.
Uso: python3 vinhetas.py <pasta_saida> [nn ...]
Silhuetas 2D limpas (contorno + preenchimento chapado), sem brilho, sombra ou partícula de efeito.
"""
import sys
from pathlib import Path
src = (Path(__file__).parent / "qa21_v2.py").read_text()
exec(src[:src.index("# ════════ 01")])
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch, FancyArrow

AGUA = "#7FC8FF"; QUENTE = "#FF9A4D"; FRIO = "#5AA2FF"; VIDRO = "#163541"; PAPEL = "#0C2630"
SO_V = set(sys.argv[2:])
rng = np.random.default_rng(11)


def chaikin(pts, it=3, fechado=True):
    P = np.asarray(pts, float)
    for _ in range(it):
        Q = []
        n = len(P)
        rng_ = range(n) if fechado else range(n - 1)
        if not fechado:
            Q.append(P[0])
        for i in rng_:
            a, b = P[i], P[(i + 1) % n]
            Q += [.75 * a + .25 * b, .25 * a + .75 * b]
        if not fechado:
            Q.append(P[-1])
        P = np.asarray(Q)
    return P


def forma(ax, pts, fc="none", ec=WH, lw=2.4, it=3, fechado=True, z=4, alpha=1, ls="-"):
    P = chaikin(pts, it, fechado)
    if fechado:
        ax.add_patch(Polygon(P, closed=True, fc=fc, ec=ec, lw=lw, zorder=z, alpha=alpha, joinstyle="round", ls=ls))
    else:
        ax.plot(P[:, 0], P[:, 1], color=ec, lw=lw, zorder=z, alpha=alpha, solid_capstyle="round", ls=ls)
    return P


def vinheta(nn, tag, ato, pergunta):
    fig, ax = tela(None)
    ax.text(-7.68, 4.12, ato, color=TURQ, fontsize=15, va="center", weight="bold")   # sem número de módulo (Kaio)
    T(ax, 0, 3.05, pergunta, WH, size=30, ha="center")
    return fig, ax


def fim(fig, nome):
    if SO_V and nome[:5] not in SO_V and nome[:2] not in SO_V:
        plt.close(fig); return
    fig.savefig(OUT / nome, dpi=100, pil_kwargs={"quality": 93}); plt.close(fig); print("ok", nome)


def moleculas(x0, x1, y0, y1, nx, ny, vel, cor=WH, r=.09, jit=.3, borda=.4):
    """grade nx × ny com sorteio de ±jit, a ≥ borda das paredes; setas curtas sem sair da caixa."""
    pos = []
    gx_ = np.linspace(x0 + borda + jit, x1 - borda - jit, nx); gy_ = np.linspace(y0 + borda + jit, y1 - borda - jit, ny)
    for xg in gx_:
        for yg in gy_:
            for _ in range(200):                                                         # afastamento mínimo de 0,7 u entre moléculas
                p_ = (xg + rng.uniform(-jit, jit), yg + rng.uniform(-jit, jit))
                if all(np.hypot(p_[0] - q[0], p_[1] - q[1]) > .7 for q in pos):
                    break
            pos.append(p_)
    for (x_, y_) in pos:
        a_ = rng.uniform(0, 2 * np.pi); L = min(vel * rng.uniform(.75, 1.15), borda - .05)
        seta(ax, x_, y_, L * np.cos(a_), L * np.sin(a_), cor, lw=1.3, hw=.12, hl=.22, z=5)
        ax.add_patch(Circle((x_, y_), r, color=cor, zorder=6))


def termometro(x, ybase, nivel, cor):
    ax.add_patch(FancyBboxPatch((x - .13, ybase), .26, 3.0, boxstyle="round,pad=0,rounding_size=.13", fc="#0A1E28", ec=GEO, lw=1.6, zorder=4))
    ax.add_patch(Circle((x, ybase), .26, fc=cor, ec=GEO, lw=1.6, zorder=5))
    ax.add_patch(FancyBboxPatch((x - .06, ybase), .12, nivel, boxstyle="round,pad=0,rounding_size=.06", fc=cor, ec="none", zorder=6))
    for k_ in range(1, 6):
        ax.plot([x + .13, x + .25], [ybase + .5 * k_] * 2, color=GEO, lw=1, zorder=4)


# ───────── 2.1 · harmonógrafo ─────────
fig, ax = vinheta("02_01", "2.1", "OSCILAÇÕES E ONDAS", "UM PÊNDULO QUE DESENHA")
ax.add_patch(FancyBboxPatch((-4.1, -3.35), 8.2, 5.7, boxstyle="round,pad=0,rounding_size=.12", fc=PAPEL, ec=GEO, lw=1.2, zorder=2))
t = np.linspace(0, 120, 16000); d = np.exp(-np.log(1 / .15) * t / 120)        # termina em 15% da amplitude, perto do centro
xs = 3.3 * d * np.sin(3 * t + np.pi / 4); ys = -.5 + 2.35 * d * np.sin(2 * t)
ax.plot(xs, ys, color=X1, lw=1.0, alpha=.95, zorder=4)
ax.add_patch(Circle((xs[-1], ys[-1]), .11, fc=WH, ec=X1, lw=2, zorder=6))
PIV = (5.0, 2.0)                                                                              # pivô visível, fora do papel e abaixo da pergunta
ax.plot([xs[-1], PIV[0]], [ys[-1], PIV[1]], color=STEEL, lw=2.2, zorder=5)                      # braço da caneta
ax.add_patch(Circle(PIV, .08, fc=STEEL, ec=GEO, lw=1.4, zorder=6))
fim(fig, "02_01_harmonografo.jpg")

# ───────── 2.2 · taça e som ─────────
fig, ax = vinheta("02_02", "2.2", "OSCILAÇÕES E ONDAS", "POR QUE UMA TAÇA QUEBRA COM UM SOM?")
cx = 2.2
def taca(esc=1.0, ec=STEEL, fc=VIDRO, lw=2.6, ls="-", alpha=1, z=4):
    L = [(cx - 1.15 * esc, 1.75), (cx - 1.22 * esc, 1.0), (cx - 1.05 * esc, .1), (cx - .55, -.45), (cx - .1, -.62)]
    R = [(2 * cx - x_, y_) for x_, y_ in L[::-1]]
    forma(ax, L + R, fc=fc, ec=ec, lw=lw, it=4, fechado=False, z=z, alpha=alpha, ls=ls)
    if fc != "none":
        P = chaikin(L + R, 4, False); ax.fill(P[:, 0], P[:, 1], color=fc, zorder=z - 1, alpha=.85)
taca()
taca(1.09, ec=WH, fc="none", lw=1.2, ls=(0, (5, 4)), alpha=.55); taca(.91, ec=WH, fc="none", lw=1.2, ls=(0, (5, 4)), alpha=.55)
ax.add_patch(Ellipse((cx, 1.75), 2.3, .32, fc="#1C4150", ec=STEEL, lw=2.2, zorder=5))
ax.add_patch(Rectangle((cx - .08, -2.55), .16, 1.95, fc=STEEL, ec="none", zorder=4))
ax.add_patch(Ellipse((cx, -2.6), 1.9, .34, fc=VIDRO, ec=STEEL, lw=2.4, zorder=5))
# alto-falante
sx, sy = -5.2, .2
ax.add_patch(FancyBboxPatch((sx - .9, sy - 1.0), .8, 2.0, boxstyle="round,pad=0,rounding_size=.1", fc=BLOCO, ec=STEEL, lw=2.2, zorder=4))
ax.add_patch(Polygon([(sx - .1, sy - .5), (sx + .5, sy - 1.05), (sx + .5, sy + 1.05), (sx - .1, sy + .5)], closed=True, fc="#22303C", ec=STEEL, lw=2.2, zorder=4))
for k_, r in enumerate(np.arange(1.0, 5.0, .65)):                      # param 0,5 u antes da taça
    ax.add_patch(Arc((sx + .5, sy), 2 * r, 2 * r, theta1=-28, theta2=28, color=WH, lw=1.8, alpha=.85 - .1 * k_, zorder=3))
fim(fig, "02_02_taca.jpg")

# ───────── 2.3 · pêndulos acoplados ─────────
fig, ax = vinheta("02_03", "2.3", "OSCILAÇÕES E ONDAS", "DOIS PÊNDULOS QUE PASSAM A BOLA")
ax.add_patch(Rectangle((-4.2, 2.05), 8.4, .18, fc=STEEL, ec="none", zorder=4))
for xh in np.arange(-4.1, 4.2, .35):
    ax.plot([xh, xh + .22], [2.23, 2.45], color=STEEL, lw=1.2, zorder=3)
Lp = 4.0; piv = [(-1.9, 2.05), (1.9, 2.05)]; ang = [np.radians(20), np.radians(3)]
bobs = []
for (px_, py_), a_, amp in zip(piv, ang, (20, 3)):
    bx_, by_ = px_ + Lp * np.sin(a_), py_ - Lp * np.cos(a_)
    th = np.radians(np.linspace(-amp, amp, 60))
    ax.plot(px_ + Lp * np.sin(th), py_ - Lp * np.cos(th), color=WH, lw=1.2, ls=(0, (4, 4)), alpha=.5, zorder=2)
    ax.plot([px_, bx_], [py_, by_], color=GEO, lw=1.8, zorder=4)
    ax.add_patch(Circle((px_, py_), .07, color=STEEL, zorder=5))
    ax.add_patch(Circle((bx_, by_), .38, fc=BLOCO, ec=MAS, lw=2.6, zorder=6)); bobs.append((bx_, by_))
f_ = .5
a1 = (piv[0][0] + f_ * (bobs[0][0] - piv[0][0]), piv[0][1] + f_ * (bobs[0][1] - piv[0][1]))
a2 = (piv[1][0] + f_ * (bobs[1][0] - piv[1][0]), piv[1][1] + f_ * (bobs[1][1] - piv[1][1]))
tt_ = np.linspace(0, 1, 31); off_ = np.r_[0, 0, [.11 * (-1) ** i for i in range(27)], 0, 0]
dxs, dys = a2[0] - a1[0], a2[1] - a1[1]; nrm = np.hypot(dxs, dys)
ax.plot(a1[0] + dxs * tt_ - dys / nrm * off_, a1[1] + dys * tt_ + dxs / nrm * off_, color=STEEL, lw=1.8, zorder=5)
ax.add_patch(FancyArrowPatch((bobs[0][0] + .2, bobs[0][1] - .7), (bobs[1][0] - .2, bobs[1][1] - .7), connectionstyle="arc3,rad=0.2",
             arrowstyle="-|>,head_width=.2,head_length=.4", mutation_scale=22, color=ANG, lw=2.2, zorder=5))
T(ax, 0, -3.05, "ENERGIA", ANG, size=16, ha="center")                       # 0,25 u abaixo da seta curva
fim(fig, "02_03_pendulos.jpg")

# ───────── 2.4 · pulso na corda ─────────
fig, ax = vinheta("02_04", "2.4", "OSCILAÇÕES E ONDAS", "A ONDA ANDA. A CORDA NÃO.")
for xp in (-6.9, 6.9):
    ax.add_patch(Rectangle((xp - .09, -2.6), .18, 2.2, fc=STEEL, zorder=4))
xs = np.linspace(-6.8, 6.8, 49); f = lambda x: -1.4 + 1.6 * np.exp(-((x - 1.0) / 1.05) ** 2)
xx = np.linspace(-6.8, 6.8, 600); ax.plot(xx, f(xx), color=GEO, lw=1.4, zorder=3)
ia = np.argmin(abs(xs - (-.1)))
ax.annotate("", xy=(xs[ia], .25), xytext=(xs[ia], -1.45), arrowprops=dict(arrowstyle="<|-|>,head_width=.18,head_length=.35", color=ANG, lw=1.8), zorder=5)
for k_, x_ in enumerate(xs):
    ax.add_patch(Circle((x_, f(x_)), .15 if k_ == ia else .1, fc=ANG if k_ == ia else WH, ec="none", zorder=6))
seta(ax, 2.6, .55, 1.8, 0, WH, lw=2.4, hw=.22, hl=.45)
T(ax, 3.5, .95, "A FORMA ANDA", DIM, size=14, ha="center", bold=False)
T(ax, xs[ia], -2.0, "A CONTA SÓ SOBE E DESCE", ANG, size=14, ha="center", bold=False)
fim(fig, "02_04_corda.jpg")

# ───────── 2.5 · harmônicos ─────────
fig, ax = vinheta("02_05", "2.5", "OSCILAÇÕES E ONDAS", "POR QUE O VIOLÃO SÓ TOCA CERTAS NOTAS?")
xL, xR = -5.4, 5.8
for n_, yc in ((1, 1.45), (2, -.35), (3, -2.15)):
    xx = np.linspace(xL, xR, 500); env = .62 * np.sin(n_ * np.pi * (xx - xL) / (xR - xL))
    ax.fill_between(xx, yc - abs(env), yc + abs(env), color=X, alpha=.10, lw=0, zorder=2)
    ax.plot(xx, yc + env, color=X, lw=2.6, zorder=4); ax.plot(xx, yc - env, color=X, lw=1.4, alpha=.45, zorder=4)
    for k_ in range(n_ + 1):
        ax.add_patch(Circle((xL + k_ * (xR - xL) / n_, yc), .08, color=WH, zorder=6))
    for xp in (xL, xR):
        ax.add_patch(Rectangle((xp - .07, yc - .4), .14, .8, fc=STEEL, zorder=5))
    T(ax, xL - .5, yc, f"{n_}º", DIM, size=20, ha="right")
T(ax, (xL + xR) / 2, -3.2, "PONTOS BRANCOS: OS NÓS, ONDE A CORDA NÃO SE MEXE", DIM, size=13, ha="center", bold=False)
fim(fig, "02_05_harmonicos.jpg")

# ───────── 2.6 · cone de Mach ─────────
fig, ax = vinheta("02_06", "2.6", "OSCILAÇÕES E ONDAS", "O ESTRONDO DO AVIÃO SUPERSÔNICO")
tip, gy = 4.2, -.4; vs, vf = .42, .95
for k_ in range(1, 8):
    c_ = Circle((tip - vf * k_, gy), vs * k_, fill=False, ec=WH, lw=1.3, alpha=max(.25, .85 - .065 * k_), zorder=3); ax.add_patch(c_)
    c_.set_clip_path(Rectangle((-7.6, -3.5), 15.2, 6.1, transform=ax.transData))
mu = np.arcsin(vs / vf); dx = 6.6
for sg in (1, -1):
    dx_ = min(dx, (2.6 if sg > 0 else 2.6) / np.tan(mu))
    ax.plot([tip, tip - dx_], [gy, gy + sg * dx_ * np.tan(mu)], color=FC, lw=2.6, zorder=4)
pl = [(.75, 0), (.45, .07), (.0, .1), (-.15, .62), (-.35, .62), (-.3, .1), (-.75, .09), (-.85, .3), (-.95, .3), (-.92, .07), (-1.0, 0)]
pl = pl + [(x_, -y_) for x_, y_ in pl[::-1][1:-1]]
ax.add_patch(Polygon([(tip - .5 + x_ * .675, gy + y_ * .675) for x_, y_ in pl], closed=True, fc=GEO, ec=WH, lw=1.4, zorder=6))
rk = vs * 7; ck = tip - vf * 7; ang_ = np.radians(-60); pk = (ck + rk * np.cos(ang_), gy + rk * np.sin(ang_))
seta(ax, pk[0] + .9, pk[1] - .35, -.8, .3, DIM, lw=1.2, hw=.1, hl=.2, z=6)
T(ax, pk[0] + 1.0, pk[1] - .4, "FRENTES DE SOM DEIXADAS PARA TRÁS", DIM, size=13, bold=False)
fim(fig, "02_06_mach.jpg")

# ───────── 2.7 · navio ─────────
fig, ax = vinheta("02_07", "2.7", "FLUIDOS", "COMO UM NAVIO DE AÇO FLUTUA?")
xw = np.linspace(-8, 8, 600); yw = .05 * np.sin(3 * xw)
ax.fill_between(xw, -3.55, yw, color=AGUA, alpha=.08, lw=0, zorder=1)                   # água de borda a borda
casco = [(-2.6, 1.0), (-2.45, -.4), (-2.0, -1.45), (-1.0, -1.85), (1.0, -1.85), (2.0, -1.45), (2.45, -.4), (2.6, 1.0)]
P = forma(ax, casco, fc=BLOCO, ec=STEEL, lw=2.6, it=3, fechado=True, z=4)
xc_ = max(abs(x_) for x_, y_ in P if abs(y_) < .08) + .04                               # linha d'água em dois trechos, fora do casco
for msk in (xw < -xc_, xw > xc_):
    ax.plot(xw[msk], yw[msk], color=AGUA, lw=2.0, zorder=5)
ax.add_patch(Rectangle((-1.3, 1.0), 2.6, .75, fc="#24313E", ec=STEEL, lw=2.0, zorder=4))
ax.add_patch(Rectangle((-.7, 1.75), 1.4, .45, fc="#24313E", ec=STEEL, lw=2.0, zorder=4))
for xj in (-1.0, -.5, 0, .5, 1.0):
    ax.add_patch(Rectangle((xj - .12, 1.25), .24, .22, fc="#4D6A7A", ec="none", zorder=5))
ax.plot([0, 0], [2.2, 2.55], color=STEEL, lw=2, zorder=4)
for t_ in np.linspace(.08, .92, 13):
    i_ = int(t_ * (len(P) - 1)); x_, y_ = P[i_]
    if y_ > -.05 or abs(x_) > 2.7:
        continue
    j_ = min(i_ + 1, len(P) - 1); tx, ty = P[j_] - P[i_]; n_ = np.hypot(tx, ty); nx, ny = ty / n_, -tx / n_   # normal para fora
    if nx * x_ + ny * (y_ + .6) < 0:
        nx, ny = -nx, -ny
    L = .25 + .3 * (-y_)
    seta(ax, x_ + nx * (L + .08), y_ + ny * (L + .08), -nx * L, -ny * L, FC, lw=2.0, hw=.14, hl=.26, z=6)
seta(ax, 0, -1.4, 0, 1.9, FC, lw=4.4, hw=.34, hl=.6, z=7)
T(ax, .3, -.6, "EMPUXO", FC, size=15, z=8)
T(ax, 0, -3.15, "A ÁGUA EMPURRA MAIS ONDE É MAIS FUNDO", DIM, size=14, ha="center", bold=False)
fim(fig, "02_07_navio.jpg")

# ───────── 2.8 · filete da torneira ─────────
fig, ax = vinheta("02_08", "2.8", "FLUIDOS", "POR QUE O FILETE DA TORNEIRA AFINA?")
ax.add_patch(Rectangle((-4.6, 1.55), .25, 1.1, fc=STEEL, zorder=4))
cano = [(-4.35, 2.25), (-1.0, 2.25), (-.25, 2.2), (.2, 1.85), (.25, 1.45), (-.25, 1.45), (-.3, 1.7), (-.6, 1.85), (-1.0, 1.9), (-4.35, 1.9)]
forma(ax, cano, fc="#2A3A48", ec=STEEL, lw=2.2, it=2, z=5)
ax.add_patch(Rectangle((-2.1, 2.25), .14, .3, fc=STEEL, zorder=5)); ax.add_patch(FancyBboxPatch((-2.55, 2.52), 1.05, .14, boxstyle="round,pad=0,rounding_size=.07", fc=STEEL, ec="none", zorder=5))
y0 = 1.45; yy = np.linspace(y0, -3.0, 300); vv = np.sqrt(1 + 5.0 * (y0 - yy)); ww = .5 / np.sqrt(vv)
ax.fill_betweenx(yy, -ww / 2, ww / 2, color=AGUA, alpha=.9, lw=0, zorder=4)
for yf in (.52, -2.5):
    k_ = np.argmin(abs(yy - yf)); ax.add_patch(Ellipse((0, yf), ww[k_] + .1, .12, fill=False, ec=WH, lw=1.6, zorder=6))
    T(ax, -(ww[k_] + .1) / 2 - .2, yf, "ÁREA", DIM, size=11, ha="right", bold=False)          # a 0,2 u da elipse
yt = y0 - .2; vt = .45
for k_ in range(6):                                                                     # pontinhos no próprio filete, mesmo intervalo de tempo
    ax.add_patch(Circle((0, yt), .055, color=WH, zorder=7)); yt -= vt; vt += .1
T(ax, .45, -.4, "UM PONTO A CADA MESMO INTERVALO DE TEMPO", DIM, size=12, bold=False)
ax.plot([-1.6, 1.6], [-3.0, -3.0], color=STEEL, lw=2.6, zorder=5)                       # fundo da pia
for sg in (-1, 1):
    ax.add_patch(Arc((sg * .32, -3.0), .5, .4, theta1=0 if sg > 0 else 90, theta2=90 if sg > 0 else 180, color=AGUA, lw=1.6, zorder=6))
fim(fig, "02_08_filete.jpg")

# ───────── 2.9 · temperatura ─────────
fig, ax = vinheta("02_09", "2.9", "CALOR E TERMODINÂMICA", "O QUE É TEMPERATURA, LÁ NO FUNDO?")
for x0, cor, vel, niv in ((-6.6, FRIO, .32, .8), (.6, QUENTE, .8, 2.4)):
    ax.add_patch(FancyBboxPatch((x0, -2.9), 4.6, 4.9, boxstyle="round,pad=0,rounding_size=.18", fc="#0A1E28", ec=cor, lw=2.4, zorder=3))
    moleculas(x0, x0 + 4.6, -2.9, 2.0, 4, 3, vel * 1.4, jit=.3, borda=.55)
    termometro(x0 + 5.3, -2.55, niv, cor)
T(ax, -4.3, -3.3, "FRIO: DEVAGAR", FRIO, size=14, ha="center"); T(ax, 2.9, -3.3, "QUENTE: RÁPIDO", QUENTE, size=14, ha="center")
fim(fig, "02_09_temperatura.jpg")

# ───────── 2.10–2.11 · bomba de bicicleta ─────────
fig, ax = vinheta("02_10", "2.10–2.11", "CALOR E TERMODINÂMICA", "POR QUE A BOMBA DE BICICLETA ESQUENTA?")
bx0, bx1, yb, yt_ = -5.2, -3.6, -3.0, 1.2
ax.add_patch(FancyBboxPatch((bx0, yb), bx1 - bx0, yt_ - yb, boxstyle="round,pad=0,rounding_size=.12", fc="#0A1E28", ec=STEEL, lw=2.6, zorder=3))
yp = -.5
ax.add_patch(FancyBboxPatch((bx0, yb), bx1 - bx0, yp - yb, boxstyle="round,pad=0,rounding_size=.1", fc=QUENTE, ec="none", alpha=.16, zorder=3))
ax.add_patch(Rectangle((bx0 + .05, yp), bx1 - bx0 - .1, .18, fc=STEEL, zorder=5))
ax.add_patch(Rectangle(((bx0 + bx1) / 2 - .07, yp + .18), .14, 2.2, fc=STEEL, zorder=4))
ax.add_patch(FancyBboxPatch((bx0 - .5, 1.85), bx1 - bx0 + 1.0, .28, boxstyle="round,pad=0,rounding_size=.14", fc=STEEL, ec="none", zorder=5))
seta(ax, bx1 + .55, 2.3, 0, -1.2, WH, lw=2.6, hw=.22, hl=.42)
moleculas(bx0, bx1, yb, yp, 2, 3, .3, jit=.08, borda=.42)
tx_, ty_ = -1.2, -1.5
mang = [(bx1, -2.7), (-2.7, -2.8), (-2.1, -2.55), (tx_ - .55, ty_ - .62)]
forma(ax, mang, ec=STEEL, lw=3.4, it=3, fechado=False, z=3)
ax.add_patch(Circle((tx_, ty_), .95, fill=False, ec="#3A4652", lw=12, zorder=3))
ax.add_patch(Circle((tx_, ty_), .72, fill=False, ec=STEEL, lw=1.6, zorder=4))
for a_ in range(0, 360, 30):
    ax.plot([tx_, tx_ + .7 * np.cos(np.radians(a_))], [ty_, ty_ + .7 * np.sin(np.radians(a_))], color=STEEL, lw=.8, alpha=.7, zorder=3)
ax.add_patch(Circle((tx_, ty_), .1, fc=STEEL, zorder=5))
ox_, oy_ = 1.3, -2.9
ax.plot([ox_, ox_ + 5.6], [oy_, oy_], color=DIM, lw=1.6); ax.plot([ox_, ox_], [oy_, oy_ + 5.0], color=DIM, lw=1.6)
seta(ax, ox_ + 5.5, oy_, .2, 0, DIM, lw=1.6, hw=.15, hl=.3); seta(ax, ox_, oy_ + 4.9, 0, .2, DIM, lw=1.6, hw=.15, hl=.3)
M(ax, ox_ - .15, oy_ + 4.85, [("P", WH)], size=24, ha="right"); M(ax, ox_ + 5.65, oy_ - .45, [("V", WH)], size=24)
Vv = np.linspace(5.0, 1.25, 200); Pp = .55 * (5.0 / Vv) ** 1.4
ax.plot(ox_ + Vv, oy_ + Pp, color=QUENTE, lw=3.0, zorder=4)
Pi = .55 * 5.0 / Vv; ax.plot(ox_ + Vv, oy_ + Pi, color=WH, lw=1.2, ls=(0, (4, 4)), alpha=.5, zorder=3)
seta(ax, ox_ + Vv[-12], oy_ + Pp[-12], Vv[-1] - Vv[-12], Pp[-1] - Pp[-12], QUENTE, lw=3.0, hw=.2, hl=.4, z=5)
T(ax, ox_ + 3.4, oy_ + 2.4, "APERTANDO RÁPIDO:\nO GÁS ESQUENTA", QUENTE, size=14, ha="center")
T(ax, ox_ + 1.5, oy_ + .75, "SEM ESQUENTAR (TRACEJADA)", DIM, size=11, bold=False)
fim(fig, "02_10_bomba.jpg")

# ───────── 2.12 · nenhum motor a 100 % ─────────
fig, ax = vinheta("02_11", "2.12", "CALOR E TERMODINÂMICA", "POR QUE NENHUM MOTOR CHEGA A 100%?")
ox_, oy_ = -6.8, -2.9
ax.plot([ox_, ox_ + 5.3], [oy_, oy_], color=DIM, lw=1.6); ax.plot([ox_, ox_], [oy_, oy_ + 5.0], color=DIM, lw=1.6)
seta(ax, ox_ + 5.2, oy_, .2, 0, DIM, lw=1.6, hw=.15, hl=.3); seta(ax, ox_, oy_ + 4.9, 0, .2, DIM, lw=1.6, hw=.15, hl=.3)
M(ax, ox_ - .15, oy_ + 4.85, [("P", WH)], size=24, ha="right"); M(ax, ox_ + 5.35, oy_ - .45, [("V", WH)], size=24)
PA_, PB_, PC_, PD_ = (.8, 4.2), (3.2, 3.3), (4.7, .8), (2.0, 1.25)
def lado(p0, p1, sag):
    t_ = np.linspace(0, 1, 80); x_ = p0[0] + (p1[0] - p0[0]) * t_; y_ = p0[1] + (p1[1] - p0[1]) * t_
    nx, ny = -(p1[1] - p0[1]), p1[0] - p0[0]; n_ = np.hypot(nx, ny); return x_ + sag * np.sin(np.pi * t_) * nx / n_, y_ + sag * np.sin(np.pi * t_) * ny / n_
for (p0, p1, sag, c_) in ((PA_, PB_, -.35, QUENTE), (PB_, PC_, -.2, WH), (PC_, PD_, -.35, FRIO), (PD_, PA_, -.2, WH)):
    x_, y_ = lado(p0, p1, sag); ax.plot(ox_ + x_, oy_ + y_, color=c_, lw=3.0, zorder=4)
    m_ = 40; seta(ax, ox_ + x_[m_ - 1], oy_ + y_[m_ - 1], x_[m_ + 1] - x_[m_ - 1], y_[m_ + 1] - y_[m_ - 1], c_, lw=3.0, hw=.2, hl=.4, z=5)
ax.add_patch(Circle((ox_ + PA_[0], oy_ + PA_[1]), .11, color=ANG, zorder=7))
hx, hy = 3.6, 1.9
ax.add_patch(FancyBboxPatch((hx - 1.9, hy - .45), 3.8, .9, boxstyle="round,pad=0,rounding_size=.15", fc=QUENTE, alpha=.22, ec=QUENTE, lw=2.2, zorder=3))
T(ax, hx, hy, "FONTE QUENTE", QUENTE, size=16, ha="center")
ax.add_patch(FancyBboxPatch((hx - 1.9, -3.05), 3.8, .9, boxstyle="round,pad=0,rounding_size=.15", fc=FRIO, alpha=.22, ec=FRIO, lw=2.2, zorder=3))
T(ax, hx, -2.6, "FONTE FRIA", FRIO, size=16, ha="center")
ax.add_patch(Circle((hx, -.35), .62, fc=BLOCO, ec=STEEL, lw=2.6, zorder=5))
for a_ in range(0, 360, 45):
    ax.plot([hx + .25 * np.cos(np.radians(a_)), hx + .5 * np.cos(np.radians(a_))], [-.35 + .25 * np.sin(np.radians(a_)), -.35 + .5 * np.sin(np.radians(a_))], color=STEEL, lw=2.2, zorder=6)
ax.add_patch(Circle((hx, -.35), .2, fc=STEEL, zorder=6))
def larga(x, y, dx, dy, w, cor):
    ax.add_patch(FancyArrow(x, y, dx, dy, width=w, head_width=w * 1.7, head_length=.32, length_includes_head=True, fc=cor, ec="none", zorder=4))
larga(hx, hy - .47, 0, -1.08, .6, QUENTE)                    # Q quente = W + Q frio: 0,6 = 0,25 + 0,35
larga(hx, -1.0, 0, -1.12, .35, FRIO)
larga(hx + .65, -.35, 1.7, 0, .25, WH); T(ax, hx + 1.45, .02, "TRABALHO", WH, size=14, ha="center")
T(ax, hx + .45, -1.55, "SEMPRE SOBRA CALOR PERDIDO", FRIO, size=12, bold=False)
fim(fig, "02_11_motor.jpg")

# ───────── 2.13 · metal × madeira ─────────
fig, ax = vinheta("02_12", "2.13", "CALOR E TERMODINÂMICA", "POR QUE O METAL PARECE MAIS FRIO QUE A MADEIRA?")
for x0, nome, tipo in ((-6.2, "AÇO", 0), (1.0, "MADEIRA", 1)):
    ax.add_patch(FancyBboxPatch((x0, -2.5), 5.2, .9, boxstyle="round,pad=0,rounding_size=.08", fc="#4E5866" if tipo == 0 else "#6B4A2E", ec=GEO, lw=1.6, zorder=3))
    if tipo == 0:
        for yl in np.linspace(-2.35, -1.75, 6):
            ax.plot([x0 + .15, x0 + 5.05], [yl] * 2, color="#7A8696", lw=.8, alpha=.6, zorder=4)
    else:
        xx = np.linspace(x0 + .1, x0 + 5.1, 200)
        for k_, yl in enumerate(np.linspace(-2.32, -1.78, 5)):
            ax.plot(xx, yl + .05 * np.sin(1.6 * xx + k_), color="#8C6640", lw=1.0, zorder=4)
    T(ax, x0 + 2.6, -2.95, nome, DIM, size=15, ha="center")
    fx = x0 + 2.6
    dedo = [(fx - .42, 2.0), (fx - .42, -1.0), (fx - .3, -1.45), (fx, -1.58), (fx + .3, -1.45), (fx + .42, -1.0), (fx + .42, 2.0)]
    forma(ax, dedo, fc="#0E2530", ec=WH, lw=2.0, it=3, fechado=False, z=5)
    P = chaikin(dedo, 3, False); ax.fill(P[:, 0], P[:, 1], color="#0E2530", zorder=4)
    ax.add_patch(FancyBboxPatch((fx - .22, 1.0), .44, .55, boxstyle="round,pad=0,rounding_size=.15", fill=False, ec=WH, lw=1.2, alpha=.6, zorder=6))
    for k_ in ((-1, 0, 1) if tipo == 0 else (0,)):
        seta(ax, fx + .28 * k_, -1.55 if k_ == 0 else -1.35, 0, -.75 if tipo == 0 else -.4, QUENTE, lw=3.4 if tipo == 0 else 1.8, hw=.22, hl=.36, z=6)
    T(ax, fx + 1.3, -.6, "O CALOR\nFOGE RÁPIDO" if tipo == 0 else "O CALOR\nFOGE DEVAGAR", QUENTE, size=13, bold=False)
T(ax, 0, -3.1, "OS DOIS NA MESMA TEMPERATURA", DIM, size=15, ha="center")
fim(fig, "02_12_metal_madeira.jpg")

# ── folha do trailer ──
fs = sorted(OUT.glob("02_[0-9][0-9]_*.jpg"))
if fs and not SO_V:
    w_, h_ = 640, 360; cols = 4; rows = (len(fs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w_, rows * h_), (5, 18, 26))
    for i, f_ in enumerate(fs):
        sheet.paste(Image.open(f_).resize((w_, h_)), ((i % cols) * w_, (i // cols) * h_))
    sheet.save(OUT / "02_00_folha_trailer.jpg", quality=90); print("ok folha trailer")
