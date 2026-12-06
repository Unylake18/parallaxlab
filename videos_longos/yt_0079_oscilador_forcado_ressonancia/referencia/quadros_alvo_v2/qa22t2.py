"""Quadros-alvo v2 (2026-12-02, após a avaliação do preview v1) do yt_0079 · FÍSICA II · EP. 07 · Oscilador forçado, transiente e ressonância.
Amostra em matplotlib (posição, tamanho, cor) em unidades do Manim (1 u = 120 px, origem no centro).
Bancada, balanço, máquina de lavar, ícones e taça: aqui em 2D chapado; no vídeo, camada Three.js
(ortográfica para os aparatos, perspectiva só na taça do B5-2). Curvas x(t): EDO completa integrada (scipy).
Uso: python3 qa22t2.py <pasta_saida> [prefixo ...]"""
import sys
from pathlib import Path
from scipy.integrate import solve_ivp
exec(open(Path(__file__).resolve().parent / "base22.py").read())
HEAT = "#FF5A36"; OLEO = "#FF5A36"

import matplotlib.patheffects as pe
def _larg(parts, size):
    f2 = plt.figure(figsize=(19.2, 10.8), dpi=100); a2 = f2.add_axes([0, 0, 1, 1]); a2.set_xlim(-8, 8); a2.set_ylim(-4.5, 4.5)
    _, tot = M(a2, 0, 0, parts, size=size); plt.close(f2); return tot
def coluna(ax, linhas, x=COLX, size=27, xmax=7.6):
    """v2: cada linha encolhe só o necessário para a borda direita ficar em xmax (margem 0,4 u); abaixo de 20 pt avisa."""
    for parts, y in linhas:
        sz = size; tot = _larg(parts, sz)
        if x + tot > xmax: sz = size * (xmax - x) / tot
        if sz < 20: print("AVISO coluna < 20 pt:", round(sz, 1), y)
        M(ax, x, y - .12, parts, size=sz)
def selo_em(ax, x=-4.0):
    selo(ax, x, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", GEO, size=17)
HALO = [pe.withStroke(linewidth=5, foreground="#071A24")]
def ticks_t(ax, ox, oy, sx, vals, L, unit="s", dy=.34, size=17):
    """v2: marcas do eixo t: traço de 0,14 u + número ACIMA da curva (halo escuro), unidade sob a seta."""
    for v in vals:
        ax.plot([ox + v * sx] * 2, [oy - .07, oy + .07], color=DIM, lw=1.4, zorder=7)
        t = T(ax, ox + v * sx, oy - dy, f"{v:g}".replace(".", ","), DIM, size=size, ha="center", bold=False, z=8); t.set_path_effects(HALO)
    if unit: T(ax, ox + L + .32, oy - .42, unit, DIM, size=size, ha="center", bold=False, z=8)
def cartao_em(ax, x, y, linhas, escala=1.0, ok=None):
    """v2: cartão ENSINO MÉDIO legível (linhas ≥ 17 pt, etiqueta 14 pt): largura 3,6 u por escala."""
    w, h = 3.6 * escala, (0.62 + .55 * len(linhas)) * escala
    ax.add_patch(FancyBboxPatch((x, y - h), w, h, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=GEO, lw=1.4, zorder=7, alpha=.95))
    T(ax, x + .18, y - .26 * escala, "ENSINO MÉDIO", GEO, size=14 * escala + 1, z=8)
    for i, parts in enumerate(linhas):
        yy = y - (.75 + .55 * i) * escala
        M(ax, x + .25, yy - .1, parts, size=20 * escala, z=8)
        if ok is not None and i in (ok if isinstance(ok, (list, tuple)) else [ok]):
            T(ax, x + w - .32, yy, "✓", TURQ, size=20 * escala, ha="center", z=8)
W = "\\omega"; W0 = "\\omega_0"; WD = "\\omega_d"; DL = "\\delta"; GM = "\\gamma"
# ── física da bancada ──
m_, k_, b_, D_ = .50, 20.0, .40, .020
F0_ = k_ * D_; w0_ = np.sqrt(k_ / m_)
def Aw(w, b=b_): return F0_ / np.sqrt((k_ - m_ * w ** 2) ** 2 + (b * w) ** 2)
def dw(w, b=b_): return np.arctan2(b * w, k_ - m_ * w ** 2)
def sim(w, T, y0=(0, 0), b=b_, n=4000):
    s = solve_ivp(lambda t, y: [y[1], (F0_ * np.cos(w * t) - b * y[1] - k_ * y[0]) / m_], (0, T), y0, rtol=1e-9, atol=1e-11, dense_output=True)
    t = np.linspace(0, T, n) ; return t, s.sol(t)[0]

U_ = .12   # 1 u = 12 cm na bancada (v1.1)
def bancada22(ax, ox=0.5, piso=0.0, xb=0.0, xs=0.0, motor=True, damp=True, s=1.0, dalpha=1.0, eq=True):
    """v2 (ox = +0,5: face do suporte em −6,9, equilíbrio −4,5, cilindro −2,5..0,5, motor com centro em −7,0 e borda a 0,6 u do quadro): placa do suporte com face direita em −7,4; bloco 0,8 u com equilíbrio em −5; haste até o pistão em −1,5;
    cilindro de −3 a 0 preso ao chão. xb e xs em unidades da tela (metros / 0,12)."""
    X = lambda x: ox + x
    ax.plot([X(-8.0), X(.3)], [piso, piso], color=STEEL, lw=2.2, zorder=3)
    sx = X(-7.4 + xs)
    ax.add_patch(Rectangle((sx - .2, piso + .05), .2, 1.4, color=STEEL, zorder=4))
    ax.plot([X(-7.9), X(-6.9)], [piso + 1.6, piso + 1.6], color=STEEL, lw=1.4, ls=(0, (3, 3)), zorder=2)  # trilho
    if motor:
        cx, cy = X(-7.5), piso - .85
        ax.add_patch(Circle((cx, cy), .4, fc="#1A1640", ec=VEL, lw=2.2, zorder=4))
        ang = np.arccos(np.clip(xs / .4, -1, 1)) ; px, py = cx + .4 * np.cos(ang), cy + .4 * np.sin(ang)
        ax.add_patch(Circle((px, py), .06, color=WH, zorder=5))
        ax.plot([px, sx - .1], [py, piso + .25], color=STEEL, lw=2.4, zorder=4)
        ax.add_patch(Circle((cx, cy), .05, color=VEL, zorder=5))
    bx = X(-5 + xb)
    mola(ax, sx, bx - .4, piso + .4, n=9, amp=.14)
    ax.add_patch(FancyBboxPatch((bx - .4, piso), .8, .8, boxstyle="round,pad=0,rounding_size=.05", fc=BLOCO, ec=MAS, lw=2.4, zorder=5))
    M(ax, bx, piso + .28, [("m", MAS)], size=22, ha="center", z=7)
    if eq:
        ax.plot([X(-5)] * 2, [piso - .25, piso + 1.15], color=WH, lw=1.1, ls=(0, (4, 4)), alpha=.7, zorder=2)
    if damp:
        a = dalpha; pz = X(-1.5 + xb)
        ax.plot([bx + .4, pz], [piso + .4] * 2, color=STEEL, lw=3, zorder=4, alpha=a)       # haste
        ax.add_patch(Rectangle((X(-3.0), piso + .12), 3.0, .56, fc=OLEO, alpha=.20 * a, zorder=3))
        ax.plot([X(-3.0), X(0), X(0), X(-3.0)], [piso + .68, piso + .68, piso + .12, piso + .12], color=STEEL, lw=2.2, alpha=a, zorder=4)
        ax.plot([pz] * 2, [piso + .2, piso + .6], color=STEEL, lw=4, alpha=a, zorder=4)  # pistão
        ax.add_patch(Rectangle((X(0), piso), .12, .8, color=STEEL, alpha=a, zorder=4))
    return bx

def painel(ax, ox, oy, L, hy, rx=("t", WH), ry=("x", X), cor=DIM, neg=True):
    ax.plot([ox, ox + L], [oy, oy], color=cor, lw=1.5, zorder=3) ; seta(ax, ox + L - .05, oy, .22, 0, cor, lw=1.5, hw=.16, hl=.3)
    ax.plot([ox, ox], [oy - (hy if neg else 0), oy + hy], color=cor, lw=1.5, zorder=3)
    if rx: M(ax, ox + L + .32, oy - .12, [rx], size=20, ha="center")
    if ry: M(ax, ox + .12, oy + hy + .12, [ry], size=20)

def traco(ax, ox, oy, t, x, sx, sy, cor, lw=2.6, ls="-", alpha=1, z=4):
    ax.plot(ox + t * sx, oy + x * sy, color=cor, lw=lw, ls=ls, alpha=alpha, zorder=z, solid_capstyle="round")

def topo(ax, txt): T(ax, 0, 3.05, txt, WH, size=24, ha="center")

# ══════════ 01–02 H1 ══════════
def x_est(w, t): return Aw(w) * np.cos(w * t - dw(w))
for nome, w, rot, lin in (("01_H1_no_ritmo.jpg", w0_, "NO RITMO", [("@NO RITMO: SETE VEZES O CURSO DA MÃO", WH)]),
                          ("02_H1_rapido.jpg", 15.0, "RÁPIDO", [("@RÁPIDO: QUASE PARADO, AO CONTRÁRIO", WH)])):
    fig, ax = tela(None)
    topo(ax, "POR QUE SÓ UM RITMO FAZ O BLOCO ENLOUQUECER?")
    if w == w0_:
        T_ = 10; t, x = sim(w, T_)
    else:
        T_ = 3; t = np.linspace(0, T_, 4000); x = x_est(w, t)
    xb = x[-1] / U_; xs = D_ * np.cos(w * t[-1]) / U_
    bancada22(ax, piso=1, xb=xb, xs=xs, damp=True, dalpha=.3)
    T(ax, 5.0, 2.45, rot, VEL, size=22, ha="center") ; ax.add_patch(Circle((5.0, 1.55), .45, fill=False, ec=VEL, lw=2))
    ax.plot([5.0, 5.0 + .4 * np.cos(1.2 if w > 7 else 2.0)], [1.55, 1.55 + .4 * np.sin(1.2 if w > 7 else 2.0)], color=VEL, lw=2.4)
    if w == w0_:   # régua de amplitude: a partir do equilíbrio (−4,5)
        a0 = -4.5; ax.plot([a0, a0 + Aw(w) / U_], [2.25] * 2, color=X, lw=2) ; ax.plot([a0 + Aw(w) / U_] * 2, [2.15, 2.35], color=X, lw=2) ; T(ax, a0 + Aw(w) / U_ / 2, 2.55, "15,8 cm", X, size=19, ha="center")
    ox, oy = -7.0, -2.0; tw = t[t > T_ - 4.5]; tt = tw - tw[0]
    painel(ax, ox, oy, 13.8, 1.0)
    sy = 1 / .16
    traco(ax, ox, oy, tt, D_ * np.cos(w * tw), 3.0, sy, FC, lw=1.8)
    traco(ax, ox, oy, tt, x[t > T_ - 4.5], 3.0, sy, X, lw=3)
    M(ax, -6.8, -.55, [("@BLOCO", X)], size=20) ; M(ax, -4.8, -.55, [("@MÃO", FC)], size=20)
    M(ax, 3.0, .4, lin, size=22, ha="center")
    salvar(fig, nome)

# ══════════ 03 A1 ══════════
fig, ax = tela(None)
T(ax, 0, 2.2, "FÍSICA II · EP. 07", TURQ, size=22, ha="center")
T(ax, 0, 1.4, "OSCILADOR FORÇADO, TRANSIENTE E RESSONÂNCIA", WH, size=38, ha="center")
T(ax, 0, .55, "NESTE VÍDEO: QUEM MANDA NO RITMO É O MOTOR", GEO, size=22, ha="center")
t = np.linspace(0, 6, 800) ; ox, oy = -3, -2.0
painel(ax, ox, oy, 6.5, 1.0)
traco(ax, ox, oy, t, np.exp(-.4 * t) * np.cos(6.3 * t), 1, 1, X)
traco(ax, ox, oy, t, np.exp(-.4 * t), 1, 1, HEAT, lw=1.6, ls=(0, (5, 4))) ; traco(ax, ox, oy, t, -np.exp(-.4 * t), 1, 1, HEAT, lw=1.6, ls=(0, (5, 4)))
M(ax, 4.2, -1.4, [("e^{-\\gamma t}", HEAT)], size=24)
T(ax, 0, -3.3, "SOZINHO, COM ATRITO: MORRE", WH, size=20, ha="center")
salvar(fig, "03_A1_titulo_retomada.jpg")

# ══════════ 04 R1 ══════════
fig, ax = tela(None)
ax.add_patch(FancyBboxPatch((-3.9, -1.7), 7.8, 4.3, boxstyle="round,pad=0,rounding_size=.15", fc="#0A1E28", ec=GEO, lw=1.8, zorder=5))
selo(ax, -2.6, 2.6, "ENSINO MÉDIO", GEO, size=14)
T(ax, 0, 2.0, "COMO VOCÊ VIU NO ENSINO MÉDIO", WH, size=22, ha="center", z=8)
M(ax, -3.3, 1.1, [("@RESSONÂNCIA: FREQUÊNCIA DA FORÇA", WH)], size=24, z=8)
M(ax, -3.3, .55, [("@= FREQUÊNCIA NATURAL", WH)], size=24, z=8)
M(ax, -3.3, -.25, [("@A AMPLITUDE FICA MÁXIMA", X)], size=24, z=8)
M(ax, -3.3, -1.05, [("@TAÇA QUE QUEBRA, BALANÇO, PONTE", WH)], size=24, z=8)
selo(ax, 0, -2.4, "ENSINO SUPERIOR", TURQ, size=14)
T(ax, 0, -3.0, "QUANTO CRESCE? COM QUE ATRASO? E ATÉ CRESCER?", WH, size=22, ha="center")
salvar(fig, "04_R1_ensino_medio.jpg")

# ══════════ 05 B1-1 ══════════
fig, ax = tela("A BANCADA COM MOTOR")
bancada22(ax, piso=0, xs=.17, xb=.1)
seta(ax, -7.0, 1.95, .45, 0, X, lw=2.4, hw=.2, hl=.3) ; M(ax, -6.8, 2.35, [("D\\cos\\omega t", X)], size=21, ha="center")
M(ax, -5.7, 1.0, [("k", KM)], size=23, ha="center") ; M(ax, -0.9, 1.0, [("b", HEAT)], size=23, ha="center")
seta(ax, -4.4, 1.25, .9, 0, KM, lw=2.6, hw=.2, hl=.32) ; M(ax, -3.35, 1.13, [("k(D\\cos\\omega t-x)", KM)], size=19)
seta(ax, -4.1, 1.75, -.7, 0, HEAT, lw=2.6, hw=.2, hl=.32) ; M(ax, -3.5, 1.63, [("-b\\dot{x}", HEAT)], size=19)
coluna(ax, [([("@MOLA: ", WH), ("k\\,(D\\cos\\omega t - x)", KM)], 2.5),
            ([("@AMORTECEDOR: ", WH), ("-b\\,\\dot{x}", HEAT)], 1.75),
            ([("m\\ddot{x}", MAS), ("=", WH), ("kD\\cos\\omega t", FC), ("-kx", KM), ("-b\\dot{x}", HEAT)], 1.0),
            ([("m\\ddot{x}", MAS), ("+", WH), ("b\\dot{x}", HEAT), ("+", WH), ("kx", KM), ("=", WH), ("F_0\\cos\\omega t", FC)], .25),
            ([("F_0", FC), ("=", WH), ("k", KM), ("D", X)], -.5)], x=1.0)
salvar(fig, "05_B1-1_bancada_equacao.jpg")

# ══════════ 06 B1-3 ══════════
fig, ax = tela("DOIS RITMOS")
t = np.linspace(0, 6, 900)
painel(ax, -7, 1.0, 6.5, .9, ry=("x_h", X1)) ; painel(ax, -7, -2.0, 6.5, .9, ry=("x_p", X2))
traco(ax, -7, 1.0, t, .8 * np.exp(-.4 * t * 1.2) * np.cos(6.3 * t), 1, 1, X1, ls=(0, (6, 3)))
traco(ax, -7, 1.0, t, .8 * np.exp(-.48 * t), 1, 1, HEAT, lw=1.4, ls=(0, (3, 3)))
traco(ax, -7, -2.0, t, .6 * np.cos(4 * t), 1, 1, X2)
M(ax, -3.4, 2.1, [("@RITMO PRÓPRIO: ", VEL), (WD, VEL)], size=18) ; M(ax, -3.4, -.9, [("@RITMO DO MOTOR: ", VEL), (W, VEL)], size=18)
coluna(ax, [([("x_h", X1), ("=", WH), ("B\\,e^{-\\gamma t}", HEAT), ("\\cos(", WH), ("\\omega_d t", VEL), ("+", WH), ("\\varphi_0", ANG), (")", WH)], 2.25),
            ([("@TRANSIENTE: MORRE", X1)], 1.5), ([("x_p", X2), ("@: ESTACIONÁRIO, FICA", WH)], .75),
            ([("x", X), ("=", WH), ("x_h", X1), ("+", WH), ("x_p", X2)], -.5)])
moldura(ax, .45, -.85, 3.4, -.05)
salvar(fig, "06_B1-3_dois_ritmos.jpg")

# ══════════ 07 B2-1 ══════════
fig, ax = tela("SEM ATRITO: A TENTATIVA")
bancada22(ax, piso=0, xs=.17, xb=.2, damp=True, dalpha=.18)
T(ax, -4.5, -.7, "SEM ATRITO, POR ENQUANTO", GEO, size=18, ha="center", bold=False)
coluna(ax, [([("b", HEAT), ("=0:\\;", WH), ("m\\ddot{x}", MAS), ("+", WH), ("kx", KM), ("=", WH), ("F_0\\cos\\omega t", FC)], 2.5),
            ([("x_p", X), ("=", WH), ("C", X), ("\\cos\\omega t", WH)], 1.75),
            ([("\\ddot{x}_p", X), ("=-", WH), ("\\omega^2", VEL), ("C", X), ("\\cos\\omega t", WH)], 1.0),
            ([("(k", KM), ("-", WH), ("m", MAS), ("\\omega^2", VEL), (")\\,", WH), ("C", X), ("\\cos\\omega t=", WH), ("F_0", FC), ("\\cos\\omega t", WH)], .25),
            ([("C", X), ("=", WH), ("F_0", FC), ("/\\,(", WH), ("k", KM), ("-", WH), ("m", MAS), ("\\omega^2", VEL), (")", WH)], -.5),
            ([("C", X), ("=", WH), ("(F_0/m)", FC), ("/\\,(", WH), ("\\omega_0^2", VEL), ("-", WH), ("\\omega^2", VEL), (")", WH)], -1.25)], x=1.0)
M(ax, 1.0, -2.1, [("k/m", KM), ("=", WH), ("\\omega_0^2", VEL)], size=22)
salvar(fig, "07_B2-1_tentativa.jpg")

# ══════════ 08 B2-2 ══════════
fig, ax = tela("DEVAGAR, RÁPIDO, NO RITMO")
ox, oy = -7, 0; sx = 3 / w0_
painel(ax, ox, oy, 6.4, 2.5, rx=("\\omega", VEL), ry=("C/D", X))
for seg in (np.linspace(.01, w0_ * .93, 300), np.linspace(w0_ * 1.07, 6.3 / sx, 300)):
    cc = k_ / (k_ - m_ * seg ** 2); ok_ = (cc < 2.5) & (cc > -2.5)
    traco(ax, ox, oy, seg[ok_], cc[ok_], sx, 1, X, lw=3)
ax.plot([ox + 3] * 2, [oy - 2.5, oy + 2.5], color=VEL, lw=1.4, ls=(0, (5, 4))) ; M(ax, ox + 3.35, oy - 2.6, [(W0, VEL)], size=20, ha="center")
for wv, nm in ((2.0, "DEVAGAR"), (15.0, "RÁPIDO")):
    xx, yy = ox + wv * sx, oy + k_ / (k_ - m_ * wv ** 2) if wv * sx < 6.4 else None
    if wv * sx > 6.3: xx, yy = ox + 6.0, oy + k_ / (k_ - m_ * (6.0 / sx) ** 2)
    ax.add_patch(Circle((xx, yy), .1, color=WH, zorder=6)) ; T(ax, xx, yy + (.45 if yy > oy else -.45), nm, WH, size=15, ha="center")
coluna(ax, [([("\\omega\\ll\\omega_0:\\;", VEL), ("C", X), ("\\approx", WH), ("F_0/k", FC), ("=", WH), ("D", X)], 2.5),
            ([("@JUNTO COM A FORÇA", WH)], 1.75),
            ([("\\omega\\gg\\omega_0:\\;", VEL), ("C", X), ("\\approx-", WH), ("F_0", FC), ("/(", WH), ("m", MAS), ("\\omega^2", VEL), (")", WH)], 1.0),
            ([("@AO CONTRÁRIO, E PEQUENO", WH)], .25),
            ([("\\omega\\to\\omega_0:\\;", VEL), ("|C|", X), ("\\to\\infty", WH)], -.5)])
salvar(fig, "08_B2-2_tres_limites.jpg")

# ══════════ 09 B2-3 ══════════
fig, ax = tela("RESSONÂNCIA SEM ATRITO")
ox, oy = -7, -1; t = np.linspace(0, 6.5, 1500) ; sy = 1 / .20          # 1 u = 1 s; 1 u = 20 cm
x = F0_ / (2 * m_ * w0_) * t * np.sin(w0_ * t)
painel(ax, ox, oy, 7.0, 2.3)
traco(ax, ox, oy, t, x, 1, sy, X, lw=2.6)
for sg in (1, -1): traco(ax, ox, oy, t, sg * F0_ / (2 * m_ * w0_) * t, 1, sy, WH, lw=1.4, ls=(0, (5, 4)))
ticks_t(ax, ox, oy, 1.0, [1, 2, 3, 4, 5, 6], 7.0)
T(ax, -5.4, 1.45, "1 u = 20 cm", GEO, size=16, bold=False)
coluna(ax, [([("x(0)=0,\\;\\dot{x}(0)=0", X)], 2.5),
            ([("x", X), ("=", WH), ("\\frac{F_0/m}{\\omega_0^2-\\omega^2}", FC), ("(\\cos\\omega t-\\cos\\omega_0 t)", WH)], 1.75),
            ([("\\omega\\to\\omega_0:\\;", VEL), ("\\frac{F_0}{m}", FC), ("\\cdot\\frac{-t\\,\\mathrm{sen}\\,\\omega_0 t}{-2\\omega_0}", WH)], 1.0),
            ([("x", X), ("=", WH), ("\\frac{F_0}{2m\\omega_0}", FC), ("\\,t\\,\\mathrm{sen}\\,\\omega_0 t", WH)], .25),
            ([("\\frac{F_0}{2m\\omega_0}", FC), ("=\\frac{0{,}40}{2\\cdot 0{,}50\\cdot 6{,}32}", WH)], -.5),
            ([("=0{,}063\\;\\mathrm{m/s}", WH), ("=6{,}3\\;\\mathrm{cm/s}", X)], -1.25)], size=25)
moldura(ax, .45, -.05, 4.6, .75)
salvar(fig, "09_B2-3_cresce_linear.jpg")

# ══════════ 10 B3-1 ponteiros ══════════
fig, ax = tela("COM ATRITO: OS PONTEIROS")
bancada22(ax, piso=1, xs=.1, xb=.1, motor=False)
wv = .9 * w0_; A_ = Aw(wv); E = 4.6 / (k_ * A_)
O = np.array([-7.0, -1.0]); u = lambda a: np.array([np.cos(a), np.sin(a)])
pk = k_ * A_ * E; pb = b_ * wv * A_ * E; pm = m_ * wv ** 2 * A_ * E
seta(ax, *O, *(u(0) * pk), KM, lw=3.2, hw=.22, hl=.4); M(ax, O[0] + pk * .5, O[1] + .2, [("kA", KM)], size=22, ha="center")
P1 = O + u(0) * pk
seta(ax, P1[0], P1[1] - .12, *(u(np.pi) * pm), MAS, lw=3.2, hw=.22, hl=.4); M(ax, O[0] + (pk - pm) - .2, O[1] - .62, [("m\\omega^2A", MAS)], size=22, ha="right")
P2 = O + u(0) * (pk - pm)
seta(ax, *P2, 0, pb, HEAT, lw=3, hw=.18, hl=.3); P3 = P2 + np.array([0, pb])
seta(ax, *O, *(P3 - O), FC, lw=2.6, hw=.2, hl=.35)
seta(ax, *O, *(u(0) * 1.0), X, lw=2.0, hw=.16, hl=.3); M(ax, O[0] + .2, O[1] - .55, [("x", X)], size=20)
# ampliação ×4 do triângulo
Z = 4.0; C0 = np.array([-5.0, -3.0])
ax.add_patch(Rectangle((O[0] - .1, O[1] - .15), (pk - pm) + .4, pb + .35, fill=False, ec=GEO, lw=1.1, ls=(0, (3, 3))))
ax.plot([O[0] + (pk - pm) + .3, C0[0] + Z * (pk - pm)], [O[1] - .15, C0[1] + Z * pb + .2], color=GEO, lw=.9, ls=(0, (3, 3)))
seta(ax, *C0, Z * (pk - pm), 0, KM, lw=3, hw=.2, hl=.35); M(ax, C0[0] + Z * (pk - pm) / 2, C0[1] - .45, [("(k-m\\omega^2)A", KM)], size=20, ha="center")
seta(ax, C0[0] + Z * (pk - pm), C0[1], 0, Z * pb, HEAT, lw=3, hw=.2, hl=.35); M(ax, C0[0] + Z * (pk - pm) + .2, C0[1] + Z * pb / 2, [("b\\omega A", HEAT)], size=20)
seta(ax, *C0, Z * (pk - pm), Z * pb, FC, lw=3.2, hw=.22, hl=.38); M(ax, C0[0] + Z * (pk - pm) * .3 - .2, C0[1] + Z * pb * .3 + .25, [("F_0", FC)], size=22, ha="right")
ang = np.degrees(np.arctan2(pb, pk - pm)); ax.add_patch(Arc(C0, 1.4, 1.4, theta1=0, theta2=ang, color=ANG, lw=2))
M(ax, C0[0] + .95, C0[1] + .12, [(DL, ANG)], size=20)
T(ax, C0[0] - .6, C0[1] + .25, "×4", GEO, size=15, bold=False)
coluna(ax, [([("x_p", X), ("=", WH), ("A", X), ("\\cos(\\omega t-", WH), (DL, ANG), (")", WH)], 2.5),
            ([("\\dot{x}_p", VEL), ("=", WH), ("\\omega A", X), ("\\cos(\\omega t-", WH), (DL, ANG), ("+\\pi/2)", WH)], 1.75),
            ([("\\ddot{x}_p", ACC), ("=", WH), ("\\omega^2 A", X), ("\\cos(\\omega t-", WH), (DL, ANG), ("+\\pi)", WH)], 1.0),
            ([("F_0^2", FC), ("=", WH), ("(k-m\\omega^2)^2", KM), ("A^2", X), ("+", WH), ("(b\\omega)^2", HEAT), ("A^2", X)], .25),
            ([("A", X), ("=", WH), ("F_0", FC), ("/", WH), ("\\sqrt{(k-m\\omega^2)^2+(b\\omega)^2}", WH)], -.5),
            ([("\\mathrm{tg}\\,", WH), (DL, ANG), ("=", WH), ("b\\omega", HEAT), ("/\\,(", WH), ("k-m\\omega^2", KM), (")", WH)], -1.25)], size=25, x=1.0)
salvar(fig, "10_B3-1_ponteiros.jpg")

# ══════════ 11 B3-2 família ══════════
fam = [(.2, .35), (.4, .5), (.7, .65), (1.0, .8), (2.0, .95)]
def painelA(ax, ox=-7, oy=-3, bancada=True, famil=True, sy=.5):
    painel(ax, ox, oy, 6.4, 4.0, rx=("\\omega", VEL), ry=("A/D", X), neg=False)
    ws = np.linspace(.01, 2 * w0_, 800) ; sx = 3 / w0_
    if famil:
        for bb, al in fam: traco(ax, ox, oy, ws, Aw(ws, bb * np.sqrt(k_ * m_)) / D_, sx, sy, X, lw=2.2, alpha=1 - al * .8)
    if bancada: traco(ax, ox, oy, ws, Aw(ws) / D_, sx, sy, X, lw=3.2)
    ax.plot([ox + 3] * 2, [oy, oy + 4.0], color=VEL, lw=1.3, ls=(0, (5, 4))) ; M(ax, ox + 3, oy - .42, [(W0, VEL)], size=20, ha="center")
    for v in (2, 4, 6, 8): M(ax, ox - .15, oy + v * sy - .1, [(f"{v}", DIM)], size=15, ha="right")
fig, ax = tela("O PICO TEM ALTURA")
painelA(ax)
coluna(ax, [([("\\omega\\to 0:\\;", VEL), ("A", X), ("\\to", WH), ("F_0/k", FC)], 2.5),
            ([("\\omega\\to\\infty:\\;", VEL), ("A", X), ("\\to 0", WH)], 1.75),
            ([("\\omega=\\omega_0:\\;", VEL), ("k-m\\omega_0^2", KM), ("=0", WH)], 1.0),
            ([("A(\\omega_0)", X), ("=", WH), ("F_0", FC), ("/(", WH), ("b", HEAT), ("\\omega_0", VEL), (")", WH)], .25),
            ([("A(\\omega_0)", X), ("=\\frac{0{,}40}{0{,}40\\cdot 6{,}32}", WH)], -.5),
            ([("=0{,}158\\;\\mathrm{m}", WH), ("=15{,}8\\;\\mathrm{cm}", X)], -1.25)])
cartao_em(ax, -7.0, 3.4, [[("@FREQ. FORÇA = NATURAL", WH)], [("@AMPLITUDE MÁXIMA", X)], [("@TAÇA, BALANÇO, PONTE", WH)]], escala=.9, ok=1)
salvar(fig, "11_B3-2_familia_A.jpg")

# ══════════ 12 B3-3 atraso ══════════
fig, ax = tela("O ATRASO")
selo_em(ax)
ox, oy = -7, -3; ws = np.linspace(.01, 2 * w0_, 800) ; sx = 3 / w0_
painel(ax, ox, oy, 6.4, 3.3, rx=("\\omega", VEL), ry=(DL, ANG), neg=False)
for bb, al in fam: traco(ax, ox, oy, ws, dw(ws, bb * np.sqrt(k_ * m_)), sx, 3 / np.pi, ANG, lw=2.2, alpha=1 - al * .8)
traco(ax, ox, oy, ws, dw(ws), sx, 3 / np.pi, ANG, lw=3.2)
for v, lb in ((1.5, "\\pi/2"), (3, "\\pi")):
    ax.plot([ox, ox + 6.4], [oy + v] * 2, color=ANG, lw=1, ls=(0, (2, 4)), alpha=.6) ; M(ax, ox - .15, oy + v - .1, [(lb, ANG)], size=18, ha="right")
ax.plot([ox + 3] * 2, [oy, oy + 3.3], color=VEL, lw=1.3, ls=(0, (5, 4))) ; M(ax, ox + 3, oy - .42, [(W0, VEL)], size=20, ha="center")
for cx, d_ in ((-6.0, .05), (-4.0, np.pi / 2), (-2.0, np.pi * .97)):
    c = np.array([cx, 1.0]) ; seta(ax, *c, .75, 0, FC, lw=2.6, hw=.2, hl=.32) ; seta(ax, *c, .75 * np.cos(-d_), .75 * np.sin(-d_), X, lw=2.6, hw=.2, hl=.32)
coluna(ax, [([("@DEVAGAR: ", WH), (DL, ANG), ("\\approx 0", WH), ("@ (JUNTO)", WH)], 2.25),
            ([("@RÁPIDO: ", WH), (DL, ANG), ("\\approx\\pi", WH), ("@ (MEIA VOLTA)", WH)], 1.5),
            ([("\\omega=\\omega_0:\\;\\mathrm{tg}\\,", WH), (DL, ANG), ("\\to\\infty\\Rightarrow", WH), (DL, ANG), ("=\\pi/2", WH)], .75),
            ([("@UM QUARTO DE VOLTA, PARA QUALQUER ATRITO", WH)], 0.0)], size=25)
M(ax, -2.6, -2.55, [("k-m\\omega^2<0", GEO)], size=18, ha="center")
salvar(fig, "12_B3-3_atraso.jpg")

# ══════════ 13 B3-4 força com a velocidade ══════════
fig, ax = tela("POR QUE EMPURRA A FAVOR")
selo_em(ax)
bancada22(ax, piso=1, xb=-.7, xs=.17, motor=True)
seta(ax, -4.9, 2.05, -.9, 0, VEL, lw=2.6, hw=.2, hl=.35) ; M(ax, -5.95, 1.95, [("v", VEL)], size=21, ha="right")
seta(ax, -4.9, 2.5, -.9, 0, FC, lw=2.6, hw=.2, hl=.35) ; M(ax, -5.95, 2.4, [("F", FC)], size=21, ha="right")
ox, oy = -7, -2.0; t = np.linspace(0, 1.6, 500)
painel(ax, ox, oy, 6.6, .9)
traco(ax, ox, oy, t, .7 * np.sin(2 * np.pi * t), 4, 1, X, lw=2.4)
traco(ax, ox, oy, t, .75 * np.cos(2 * np.pi * t), 4, 1, VEL, lw=2.4)
traco(ax, ox, oy, t, .85 * np.cos(2 * np.pi * t), 4, 1, FC, lw=1.8, ls=(0, (5, 3)))
M(ax, -6.2, -.62, [("v", VEL)], size=20); M(ax, -5.5, -.62, [("F", FC)], size=20)
coluna(ax, [([("x", X), ("=", WH), ("A", X), ("\\,\\mathrm{sen}\\,\\omega_0 t", WH)], 2.25),
            ([("v", VEL), ("=", WH), ("\\omega_0 A", VEL), ("\\cos\\omega_0 t", WH)], 1.5),
            ([("F", FC), ("=", WH), ("F_0\\cos\\omega_0 t", FC), ("@: JUNTO COM ", WH), ("v", VEL)], .75),
            ([("@O MOTOR SÓ DÁ ENERGIA", WH)], 0.0)], x=1.0)
# balanço 2D (A-frame de dois pés, assento, criança e a mão que empurra a favor da velocidade)
px, py = 4.6, -.4; L_ = 1.9; a = np.radians(25)
for sg in (-1, 1): ax.plot([px, px + sg * 2.1], [py, -3.5], color=STEEL, lw=3, zorder=3)
ax.plot([px - 1.9, px + 1.9], [-3.5, -3.5], color=STEEL, lw=2, zorder=3)
ax.plot([px - .9, px + .9], [py, py], color=STEEL, lw=3.4, zorder=3)
bx_, by_ = px + L_ * np.sin(a), py - L_ * np.cos(a)
ax.plot([px, bx_], [py, by_], color=STEEL, lw=1.6, zorder=3) ; ax.add_patch(Rectangle((bx_ - .35, by_ - .08), .7, .13, color=WOOD, zorder=4))
ax.add_patch(Circle((bx_, by_ + .42), .24, fc=BLOCO, ec=MAS, lw=1.8, zorder=4)); ax.plot([bx_, bx_], [by_ + .05, by_ + .18], color=MAS, lw=3, zorder=4)
ax.add_patch(FancyBboxPatch((bx_ - 1.35, by_ + .12), .5, .42, boxstyle="round,pad=0,rounding_size=.08", fc="#3A6E8F", ec=FC, lw=1.6, zorder=4))
seta(ax, bx_ - .8, by_ + .33, .55, 0, FC, lw=2.6, hw=.2, hl=.32) ; M(ax, bx_ - 1.1, by_ + .85, [("F", FC)], size=20, ha="center")
seta(ax, bx_ + .4, by_ - .45, .75, .1, VEL, lw=2.4, hw=.18, hl=.3) ; M(ax, bx_ + 1.3, by_ - .5, [("v", VEL)], size=20)
salvar(fig, "13_B3-4_balanco.jpg")

# ══════════ 14 B3-5 pico exato ══════════
fig, ax = tela("ONDE FICA O PICO")
ox, oy = -7, -3; z_ = .35; r = np.linspace(.6, 1.2, 800)      # b = 0,7√(km): ζ = 0,35
A_r = 1 / np.sqrt((1 - r ** 2) ** 2 + (2 * z_ * r) ** 2); V_r = r * A_r
X_ = lambda rr: ox + (rr - .6) / .1 ; Y_ = lambda a: oy + (a - .8) / .2
painel(ax, ox, oy, 6.4, 4.0, rx=("\\omega/\\omega_0", VEL), ry=("A/D", X), neg=False)
ok_ = V_r >= .8
ax.plot(X_(r), Y_(A_r), color=X, lw=3, zorder=4) ; ax.plot(X_(r[ok_]), Y_(V_r[ok_]), color=VEL, lw=2.6, ls=(0, (6, 3)), zorder=4)
rp = np.sqrt(1 - 2 * z_ ** 2)
ax.plot([X_(rp)] * 2, [oy, Y_(A_r.max())], color=ANG, lw=1.4, ls=(0, (3, 3))) ; ax.plot([X_(1)] * 2, [oy, oy + 4.0], color=VEL, lw=1.3, ls=(0, (5, 4)))
M(ax, X_(rp), oy - .42, [("\\omega_{pico}", ANG)], size=19, ha="center") ; M(ax, X_(1) + .1, oy - .42, [(W0, VEL)], size=19, ha="left")
for v in (1.0, 1.2, 1.4, 1.6): M(ax, ox - .15, Y_(v) - .1, [(f"{v:.1f}".replace(".", "{,}"), DIM)], size=15, ha="right")
for v in (.6, .8, 1.0, 1.2): M(ax, X_(v), oy - .85, [(f"{v:.1f}".replace(".", "{,}"), DIM)], size=14, ha="center")
M(ax, X_(1.12), Y_(1.38), [("\\omega A/\\omega_0", VEL)], size=18) ; M(ax, X_(.62), Y_(1.43), [("A", X)], size=18)
T(ax, -1.4, 1.45, "ATRITO EXAGERADO PARA ENXERGAR", GEO, size=17, ha="center", bold=False)
coluna(ax, [([("g(\\omega)=", WH), ("(k-m\\omega^2)^2", KM), ("+", WH), ("b^2\\omega^2", HEAT)], 2.5),
            ([("\\frac{dg}{d\\omega}=2(k-m\\omega^2)(-2m\\omega)+2b^2\\omega=0", WH)], 1.75),
            ([("k-m\\omega^2", KM), ("=", WH), ("b^2/2m", HEAT)], 1.0),
            ([("\\omega_{pico}", ANG), ("=", WH), ("\\sqrt{k/m-b^2/2m^2}", WH)], .25),
            ([("\\;\\;\\;=\\sqrt{\\omega_0^2-2\\gamma^2}", WH)], -.45),
            ([("@BANCADA: 6,299 × 6,325 rad/s", WH)], -1.25),
            ([("@VELOCIDADE: PICO EXATO EM ", WH), (W0, VEL)], -2.0)], size=25)
M(ax, 4.7, -.57, [("\\omega_d=\\sqrt{\\omega_0^2-\\gamma^2}", GEO)], size=19)
moldura(ax, .45, -.85, 4.45, .75)
cartao_em(ax, -7.0, 3.4, [[("@FREQ. FORÇA = NATURAL", WH)], [("@AMPLITUDE MÁXIMA", X)], [("@TAÇA, BALANÇO, PONTE", WH)]], escala=.9, ok=[0, 1])
salvar(fig, "14_B3-5_pico_exato.jpg")

# ══════════ 15 B4-1 soma ══════════
fig, ax = tela("A SOLUÇÃO COMPLETA")
selo_em(ax)
T_ = 13; t, x = sim(4.0, T_) ; dd = dw(4.0) ; xp = Aw(4.0) * np.cos(4 * t - dd) ; xh = x - xp; sy = .8 / .1; sx = 6.5 / T_
for oyy, yv, cor, ls, lb in ((2.0, xh, X1, (0, (6, 3)), "x_h"), (0.0, xp, X2, "-", "x_p"), (-2.0, x, X, "-", "x")):
    painel(ax, -7, oyy, 6.6, .8, ry=None) ; traco(ax, -7, oyy, t, yv, sx, sy, cor, ls=ls) ; M(ax, -7.5, oyy - .1, [(lb, cor)], size=20, ha="right")
T(ax, -7.5, .95, "+", WH, size=26, ha="center") ; T(ax, -7.5, -1.05, "=", WH, size=26, ha="center")
coluna(ax, [([("x", X), ("=", WH), ("B\\,e^{-\\gamma t}", HEAT), ("\\cos(", WH), ("\\omega_d t", VEL), ("+", WH), ("\\varphi_0", ANG), (")", WH)], 2.25),
            ([("\\quad +\\,", WH), ("A", X), ("\\cos(\\omega t-", WH), (DL, ANG), (")", WH)], 1.6),
            ([("B,\\,", X), ("\\varphi_0", ANG), ("@: CONDIÇÕES INICIAIS", WH)], .75),
            ([("A,\\,", X), (DL, ANG), ("@: SÓ O MOTOR E O OSCILADOR", WH)], 0.0)], size=25)
salvar(fig, "15_B4-1_solucao_completa.jpg")

# ══════════ 16 B4-2 memória ══════════
fig, ax = tela("O MOTOR APAGA A MEMÓRIA")
ox, oy = -7, 0; T_ = 25; sx = 12.5 / T_; sy = 2 / .12
painel(ax, ox, oy, 13.3, 2.2)
for y0, cor, lb in (((0, 0), X, "REPOUSO"), ((.10, 0), TURQ, "10 cm"), ((-.05, .5), GEO, "−5 cm")):
    t, x = sim(4.0, T_, y0) ; traco(ax, ox, oy, t, x, sx, sy, cor, lw=2.2)
    T(ax, ox - .15, oy + x[0] * sy - .08, lb, cor, size=14, ha="right")
for i, pc_ in enumerate(("37 %", "14 %", "5 %", "2 %")):
    xx = ox + (i + 1) * 2.5 * sx; T(ax, xx, oy - 3.0, pc_, HEAT, size=17, ha="center")
ticks_t(ax, ox, oy, sx, [5, 10, 15, 20, 25], 13.3, dy=2.5)
M(ax, 0, -3.65, [("e^{-\\gamma t}", HEAT), ("@: 37 % EM 2,5 s · 2 % EM 10 s  —  DEPOIS, SÓ O ESTACIONÁRIO", WH)], size=24, ha="center")
salvar(fig, "16_B4-2_memoria.jpg")

# ══════════ 17 B4-3 satura ══════════
fig, ax = tela("NO RITMO, DO REPOUSO")
selo_em(ax)
ox, oy = -7, 0; T_ = 12.5; t, x = sim(w0_, T_) ; sy = 1 / .08; Am = Aw(w0_)
painel(ax, ox, oy, 13.3, 2.2)
traco(ax, ox, oy, t, x, 1, sy, X, lw=2.2)
for sg in (1, -1): traco(ax, ox, oy, t, sg * Am * (1 - np.exp(-.4 * t)), 1, sy, WH, lw=1.4, ls=(0, (5, 4)))
tl = t[t < 2.4]; traco(ax, ox, oy, tl, F0_ / (2 * m_ * w0_) * tl, 1, sy, GEO, lw=1.4, ls=(0, (2, 3)))
ax.plot([ox, ox + 12.5], [oy + Am * sy] * 2, color=X, lw=1.2, ls=(0, (6, 4)), alpha=.8) ; M(ax, ox + 11.0, oy + Am * sy + .3, [("15{,}8\\;\\mathrm{cm}", X)], size=20)
ticks_t(ax, ox, oy, 1.0, [2, 4, 6, 8, 10, 12], 13.3)
M(ax, 0, -2.75, [("@ENVELOPE: ", WH), ("(F_0/b\\omega_0)", FC), ("(1-", WH), ("e^{-\\gamma t}", HEAT), (")", WH)], size=24, ha="center")
M(ax, 0, -3.4, [("@COMEÇO: ", GEO), ("6{,}3\\;\\mathrm{cm/s}", X), ("@, COMO SEM ATRITO", GEO)], size=24, ha="center")
salvar(fig, "17_B4-3_cresce_satura.jpg")

# ══════════ 18 B4-4 batimento (v2: duas curvas em dois painéis; cada rótulo na cor da sua curva) ══════════
fig, ax = tela("FORA DO RITMO: BATIMENTO")
selo_em(ax)
ox = -7; T_ = 25; sx = 12.5 / T_; sy = 1 / .15; L = 13.3
oy1, oy2 = 1, -1
painel(ax, ox, oy1, L, .85, ry=None) ; painel(ax, ox, oy2, L, .85, ry=None)
t0 = np.linspace(0, T_, 4000) ; xs0 = F0_ / (m_ * (w0_ ** 2 - 25)) * (np.cos(5 * t0) - np.cos(w0_ * t0))
traco(ax, ox, oy1, t0, xs0, sx, sy, X1, lw=2.2)
t, x = sim(5.0, T_) ; traco(ax, ox, oy2, t, x, sx, sy, X, lw=2.4)
for sg in (1, -1): ax.plot([ox, ox + 12.5], [oy2 + sg * Aw(5.0) * sy] * 2, color=GEO, lw=1.2, ls=(0, (5, 4)), alpha=.8, zorder=3)
M(ax, ox + .15, oy1 + .98, [("@SEM ATRITO", X1)], size=20) ; M(ax, ox + .15, oy2 + .98, [("@COM ATRITO", X)], size=20)
M(ax, ox + 9.4, oy2 + .98, [("@ESTACIONÁRIO", GEO)], size=18)
ticks_t(ax, ox, oy2, sx, [5, 10, 15, 20, 25], L, dy=.55)
M(ax, 0, -3.15, [("@TRANSIENTE + ESTACIONÁRIO = BATIMENTO", WH)], size=24, ha="center")
M(ax, 0, -3.75, [("@O ATRITO MATA O BATIMENTO", HEAT)], size=24, ha="center")
salvar(fig, "18_B4-4_batimento.jpg")

# ══════════ 19 B5-1 máquina ══════════
fig, ax = tela("A MÁQUINA DE LAVAR")
ax.add_patch(FancyBboxPatch((-7.0, -2.7), 4.0, 4.2, boxstyle="round,pad=0,rounding_size=.18", fc="#1C2A36", ec=STEEL, lw=2.4))
ax.plot([-7.0, -3.0], [.6, .6], color=STEEL, lw=1.6) ; ax.add_patch(Circle((-3.6, 1.05), .22, fc="#0E1A24", ec=GEO, lw=1.6)) ; ax.add_patch(Rectangle((-6.6, .95), 1.2, .2, fc="#0E1A24", ec=GEO, lw=1.2))
ax.add_patch(Circle((-5, -1), 1.25, fc="#0E1A24", ec=STEEL, lw=2.4)) ; ax.add_patch(Circle((-5, -1), .95, fill=False, ec=GEO, lw=1.2))
ax.add_patch(Ellipse((-4.5, -1.55), .8, .5, fc="#3A6E8F", ec="none"))
ax.plot([-7.4, -2.6], [-3.3, -3.3], color=STEEL, lw=2.2)
for xx in (-6.4, -3.6): mola(ax, -2.7, -3.3, xx, n=4, amp=.13, vertical=True)
ox, oy = 1, -3; ws = np.linspace(0, 6.2, 600)
painel(ax, ox, oy, 6.4, 2.2, rx=("\\omega", VEL), ry=("A", X), neg=False)
rr = ws / 1.6; traco(ax, ox, oy, ws, .36 * rr ** 2 / np.sqrt((1 - rr ** 2) ** 2 + (.2 * rr) ** 2), 1, 1, X, lw=2.8)
rr6 = 6.0 / 1.6; ax.add_patch(Circle((ox + 6.0, oy + .36 * rr6 ** 2 / np.sqrt((1 - rr6 ** 2) ** 2 + (.2 * rr6) ** 2)), .1, color=VEL)) ; T(ax, ox + 6.0, oy + .85, "1.200 rpm", VEL, size=18, ha="center")
ax.plot([ox + 1.6] * 2, [oy, oy + 1.85], color=VEL, lw=1.3, ls=(0, (5, 4))) ; M(ax, ox + 1.6, oy - .42, [(W0, VEL)], size=20, ha="center")
ax.plot([ox, ox + 6.4], [oy + .36] * 2, color=GEO, lw=1, ls=(0, (2, 4)), alpha=.7) ; T(ax, ox + 3.9, oy + 1.9, "CURVA ESQUEMÁTICA", GEO, size=16, ha="center", bold=False)
coluna(ax, [([("@SUSPENSÃO: ALGUNS Hz", WH)], 2.5), ([("@CENTRIFUGAÇÃO: ", WH), ("@1.200 rpm = 20 Hz", VEL)], 1.75),
            ([("\\omega\\gg\\omega_0", VEL), ("@: INÉRCIA MANDA, CALMA", WH)], 1.0)], size=25)
salvar(fig, "19_B5-1_maquina_lavar.jpg")

# ══════════ 20 B5-2 taça (mock 2D; no vídeo, Three.js com câmera 90° → 35°) ══════════
fig, ax = tela("A TAÇA DE CRISTAL")
GX = -4.0                                   # eixo da taça
yb = np.linspace(-3.0, 1.0, 80)
prof = lambda y: np.where(y < -2.9, 1.1, np.where(y < -.9, .07, .07 + 1.25 * np.sqrt(np.clip((y + .9) / 1.9, 0, 1))))
for sg in (1, -1): ax.plot(GX + sg * prof(yb), yb, color="#CFE6F0", lw=2.2, alpha=.9, zorder=4)
ph = np.linspace(0, 2 * np.pi, 300)
ax.plot(GX + 1.32 * np.cos(ph), 1.0 + .38 * np.sin(ph), color="#CFE6F0", lw=2.2, zorder=4)           # borda
ax.plot(GX + 1.1 * np.cos(ph), -3.0 + .28 * np.sin(ph), color="#CFE6F0", lw=2.0, zorder=4)           # pé
for r_ in (.6, 1.0, 1.4): ax.add_patch(Arc((-7.0, .5), 2 * r_, 2 * r_, theta1=-35, theta2=35, color=FC, lw=1.6, alpha=.8))   # som
T(ax, GX, -3.75, "DEFORMAÇÃO EXAGERADA · CÂMERA LENTA", GEO, size=16, ha="center", bold=False)
# vista de cima, fixa: borda em repouso (tracejada) e borda deformada (modo de 2 lóbulos)
CX_, CY_, R_ = 0.0, 1.0, 1.0
ax.plot(CX_ + R_ * np.cos(ph), CY_ + R_ * np.sin(ph), color=GEO, lw=1.8, ls=(0, (4, 3)), zorder=4)
ax.plot(CX_ + R_ * (1 + .14 * np.cos(2 * ph)) * np.cos(ph), CY_ + R_ * (1 + .14 * np.cos(2 * ph)) * np.sin(ph), color=TURQ, lw=2.8, zorder=5)
ax.add_patch(Circle((CX_ + R_ * 1.14, CY_), .09, color=VEL, zorder=6))
T(ax, CX_, CY_ - 1.55, "VISTA DE CIMA", GEO, size=16, ha="center", bold=False)
coluna(ax, [([("@MODO DA BORDA:", WH)], 2.7), ([("@ALGUMAS CENTENAS DE Hz", WH)], 2.15), ([("@POUCO ATRITO: PICO ALTO", X)], 1.35),
            ([("@MUITO GRANDE:", HEAT)], .6), ([("@HOOKE DEIXA DE VALER", HEAT)], .05)], x=2.0, size=24)
ox, oy = 2, -3; ws = np.linspace(.5, 1.5, 500)
painel(ax, ox, oy, 4.8, 2.1, rx=("\\omega", VEL), ry=("A", X), neg=False)
traco(ax, ox, oy, ws - .5, .08 / np.sqrt((1 - ws ** 2) ** 2 + (ws * .04) ** 2), 4.4, 1, X, lw=2.6)
ax.add_patch(Circle((ox + 2.2, oy + 1.95), .09, color=VEL, zorder=6))
M(ax, ox + 2.2, oy - .42, [(W0, VEL)], size=20, ha="center")
salvar(fig, "20_B5-2_taca.jpg")

# ══════════ 21 B5-3 ══════════
fig, ax = tela("A RESSONÂNCIA EM TODO CANTO")
for cx, nome, cor, lin in ((-6, "CARRO", MAS, "VIBRA NUMA ROTAÇÃO"), (-2, "ALTO-FALANTE", FC, "ZUMBE NUMA NOTA"), (2, "RÁDIO", VEL, "ESCOLHE A ESTAÇÃO"), (6, "PONTE", TURQ, "QUEBRA O PASSO")):
    ax.add_patch(FancyBboxPatch((cx - 1.4, .3), 2.8, 2.0, boxstyle="round,pad=0,rounding_size=.12", fill=False, ec=STEEL, lw=1.6, ls=(0, (3, 3))))
    T(ax, cx, 1.3, "ÍCONE", GEO, size=14, ha="center", bold=False)
    T(ax, cx, -.1, nome, cor, size=22, ha="center")
    T(ax, cx, -.7, lin, WH, size=19, ha="center")
cartao_em(ax, -2.0, -1.35, [[("@FREQ. FORÇA = NATURAL", WH)], [("@AMPLITUDE MÁXIMA", X)], [("@TAÇA, BALANÇO, PONTE", WH)]], escala=1.0, ok=[0, 1, 2])
salvar(fig, "21_B5-3_aplicacoes.jpg")

# ══════════ 22 S1 ══════════
fig, ax = tela("SÍNTESE")
painelA(ax, oy=-1, famil=False, sy=.4)
ox, oy = -7, -3; ws = np.linspace(.01, 2 * w0_, 600)
ax.plot([ox, ox + 6.4], [oy, oy], color=DIM, lw=1.4) ; ax.plot([ox, ox], [oy, oy + 1.5], color=DIM, lw=1.4)
traco(ax, ox, oy, ws, dw(ws), 3 / w0_, 1.5 / np.pi, ANG, lw=2.6) ; M(ax, ox + .15, oy + 1.55, [(DL, ANG)], size=18)
coluna(ax, [([("x", X), ("=", WH), ("x_h", X1), ("+", WH), ("x_p", X2)], 2.0),
            ([("A", X), ("=", WH), ("F_0", FC), ("/", WH), ("\\sqrt{(k-m\\omega^2)^2+(b\\omega)^2}", WH)], 1.0),
            ([("@DEVAGAR: JUNTO · RÁPIDO: OPOSTO", WH)], 0.0), ([("@NO RITMO: ¼ DE VOLTA", ANG)], -.6)], size=26)
salvar(fig, "22_S1_sintese.jpg")

# ══════════ 23 S2 ══════════
fig, ax = tela(None)
T(ax, 0, 3.0, "POR QUE MENOS ATRITO DEIXA O PICO MAIS FINO?", WH, size=26, ha="center")
ox, oy = -3, -2; ws = np.linspace(.01, 2 * w0_, 800) ; sx = 3 / w0_
painel(ax, ox, oy, 6.6, 3.8, rx=("\\omega", VEL), ry=("A", X), neg=False)
ax.plot([ox + 3] * 2, [oy, oy + 3.6], color=VEL, lw=1.3, ls=(0, (5, 4))) ; M(ax, ox + 3, oy - .42, [(W0, VEL)], size=20, ha="center")
for bb, al, lw in ((.2, 1, 3.2), (.4, .55, 2.4), (.7, .3, 2.2)):
    A_ = Aw(ws, bb * np.sqrt(k_ * m_)) / D_ * .7; traco(ax, ox, oy, ws, A_, sx, 1, X, lw=lw, alpha=al)
    i = np.argmax(A_) ; h = A_[i] / 2; L_ = ws[:i][np.argmin(abs(A_[:i] - h))]; R_ = ws[i:][np.argmin(abs(A_[i:] - h))]
    if al > .5: ax.annotate("", xy=(ox + R_ * sx, oy + h), xytext=(ox + L_ * sx, oy + h), arrowprops=dict(arrowstyle="<->", color=WH, lw=1.4))
selo(ax, 0, -3.3, "PRÓXIMO VÍDEO: FATOR DE QUALIDADE, LARGURA E ENERGIA", TURQ, size=18)
salvar(fig, "23_S2_gancho.jpg")


# ── folha de contato ──
fs = sorted(f for f in OUT.glob("[0-9][0-9]_*.jpg") if not f.name.startswith("00_"))
if fs and not SO:
    th = [Image.open(f).resize((480, 270)) for f in fs]; cols = 4; rows = (len(th) + cols - 1) // cols
    folha = Image.new("RGB", (cols * 480, rows * 270), "#05121A")
    for i, im in enumerate(th): folha.paste(im, ((i % cols) * 480, (i // cols) * 270))
    folha.save(OUT / "00_folha_contato_v2.jpg", quality=90) ; print("ok folha")
