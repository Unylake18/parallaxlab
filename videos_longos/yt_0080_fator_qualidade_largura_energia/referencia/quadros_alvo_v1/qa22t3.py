"""Quadros-alvo v1 do yt_0080 · FÍSICA II · EP. 08 · Fator de qualidade, largura e energia.
Amostra em matplotlib (posição, tamanho, cor) em unidades do Manim (1 u = 120 px, origem no centro).
Bancadas e ícones: 2D (Manim). A cordilheira do B4-2 é a única camada Three.js (ortográfica); aqui ela é
projetada em matplotlib com a mesma câmera descrita no handoff. Curvas: fórmulas exatas da verificação (sympy 69/69)
e EDO completa integrada (scipy) onde há regime livre.
Uso: python3 qa22t3.py <pasta_saida> [prefixo ...]"""
import sys
from pathlib import Path
from scipy.integrate import solve_ivp
from matplotlib.collections import PolyCollection
exec(open(Path(__file__).resolve().parent / "base22.py").read())
HEAT = "#FF5A36"; CIA = "#35D9FF"; AGUA = "#6EC6FF"; AR = "#C9D6E3"; POT = "#EA63FF"
def coluna(ax, linhas, x=COLX, size=27):
    for parts, y in linhas:
        M(ax, x, y - .12, parts, size=size)
def selo_em(ax, x=-4.0):
    selo(ax, x, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", GEO, size=15)
def topo(ax, txt): T(ax, 0, 3.05, txt, WH, size=24, ha="center")
W = "\\omega"; W0 = "\\omega_0"; DW = "\\Delta\\omega"; PM = "\\langle P\\rangle"; TE = "\\tau_E"

# ── física da bancada ──
m_, k_ = .50, 20.0; w0_ = np.sqrt(k_ / m_)
BA, BR = .40, .10                     # água, ar (kg/s)
def F0(D): return k_ * D
def Aw(w, b, D=.02): return F0(D) / np.sqrt((k_ - m_ * w ** 2) ** 2 + (b * w) ** 2)
def dw(w, b): return np.arctan2(b * w, k_ - m_ * w ** 2)
def Pm(w, b, D=.02): return .5 * b * w ** 2 * Aw(w, b, D) ** 2
def livre(x0, b, t):
    g = b / (2 * m_); wd = np.sqrt(w0_ ** 2 - g ** 2)
    return x0 * np.exp(-g * t) * (np.cos(wd * t) + g / wd * np.sin(wd * t))
U_ = .12   # 1 u = 12 cm na bancada (padrão do EP. 07)

def bancada(ax, ox=0.0, piso=0.0, xb=0.0, xs=0.0, motor=True, s=1.0, liq=AGUA, liq_a=.25, eq=True, damp=True, crank=None):
    """Bancada do EP. 07 com o líquido na cor do meio e escala s (âncora: ponto (ox, piso)).
    Suporte com face em −7,4; bloco 0,8 u com equilíbrio em −5; pistão em −1,5; cilindro de −3 a 0."""
    X = lambda x: ox + x * s; Y = lambda y: piso + y * s
    ax.plot([X(-8.0), X(.3)], [piso, piso], color=STEEL, lw=2.2 * s, zorder=3)
    sx = X(-7.4 + xs)
    ax.add_patch(Rectangle((sx - .2 * s, Y(.05)), .2 * s, 1.4 * s, color=STEEL, zorder=4))
    ax.plot([X(-7.9), X(-6.9)], [Y(1.6)] * 2, color=STEEL, lw=1.4 * s, ls=(0, (3, 3)), zorder=2)
    if motor:
        cx, cy = X(-7.5), Y(-.85)
        ax.add_patch(Circle((cx, cy), .4 * s, fc="#1A1640", ec=VEL, lw=2.2 * s, zorder=4))
        ang = np.arccos(np.clip(xs / .4, -1, 1)) if crank is None else crank
        px, py = cx + .4 * s * np.cos(ang), cy + .4 * s * np.sin(ang)
        ax.add_patch(Circle((px, py), .06 * s, color=WH, zorder=5))
        ax.plot([px, sx - .1 * s], [py, Y(.25)], color=STEEL, lw=2.4 * s, zorder=4)
        ax.add_patch(Circle((cx, cy), .05 * s, color=VEL, zorder=5))
    bx = X(-5 + xb)
    mola(ax, sx, bx - .4 * s, Y(.4), n=9, amp=.14 * s, lw=2.6 * s)
    ax.add_patch(FancyBboxPatch((bx - .4 * s, piso), .8 * s, .8 * s, boxstyle="round,pad=0,rounding_size=.05", fc=BLOCO, ec=MAS, lw=2.4 * s, zorder=5))
    M(ax, bx, Y(.28), [("m", MAS)], size=22 * s, ha="center", z=7)
    if eq:
        ax.plot([X(-5)] * 2, [Y(-.25), Y(1.15)], color=WH, lw=1.1, ls=(0, (4, 4)), alpha=.7, zorder=2)
    if damp:
        pz = X(-1.5 + xb)
        ax.plot([bx + .4 * s, pz], [Y(.4)] * 2, color=STEEL, lw=3 * s, zorder=4)
        ax.add_patch(Rectangle((X(-3.0), Y(.12)), 3.0 * s, .56 * s, fc=liq, alpha=liq_a, zorder=3))
        ax.plot([X(-3.0), X(0), X(0), X(-3.0)], [Y(.68), Y(.68), Y(.12), Y(.12)], color=STEEL, lw=2.2 * s, zorder=4)
        ax.plot([pz] * 2, [Y(.2), Y(.6)], color=STEEL, lw=4 * s, zorder=4)
        ax.add_patch(Rectangle((X(0), piso), .12 * s, .8 * s, color=STEEL, zorder=4))
    return bx

def regua(ax, piso, A_cm, txt=None, cor=X, extra=None):
    """régua laranja do pico atual, sobre o bloco (y = piso + 1,05), do equilíbrio (−5) para a direita"""
    x1 = -5 + A_cm / 100 / U_; y = piso + 1.05
    ax.plot([-5, x1], [y, y], color=cor, lw=2.4, zorder=6, solid_capstyle="butt")
    for xx in (-5, x1): ax.plot([xx, xx], [y - .1, y + .1], color=cor, lw=2, zorder=6)
    if txt: T(ax, x1 + .15, y, txt, cor, size=16, z=7, bold=False)
    if extra: T(ax, x1 + .15 + .14 * len(txt), y, extra, WH, size=16, z=7)

def painel(ax, ox, oy, L, hy, rx=("t", WH), ry=("x", X), cor=DIM, neg=True, hneg=None):
    ax.plot([ox, ox + L], [oy, oy], color=cor, lw=1.5, zorder=3) ; seta(ax, ox + L - .05, oy, .22, 0, cor, lw=1.5, hw=.16, hl=.3)
    ax.plot([ox, ox], [oy - ((hneg if hneg is not None else hy) if neg else 0), oy + hy], color=cor, lw=1.5, zorder=3)
    if rx: M(ax, ox + L + .32, oy - .12, [rx], size=20, ha="center")
    if ry: M(ax, ox + .12, oy + hy + .12, [ry], size=20)

def traco(ax, ox, oy, t, x, sx, sy, cor, lw=2.6, ls="-", alpha=1, z=4):
    ax.plot(ox + t * sx, oy + x * sy, color=cor, lw=lw, ls=ls, alpha=alpha, zorder=z, solid_capstyle="round")

def tracejado(ax, x0, y0, x1, y1, cor=WH, lw=1.3, alpha=.9, z=3):
    ax.plot([x0, x1], [y0, y1], color=cor, lw=lw, ls=(0, (5, 4)), alpha=alpha, zorder=z)

def barra_E(ax, x, y0, h, partes, w=.36, rot="E", z=6):
    """medidor de energia: contorno branco de altura h; partes = [(fração, cor), ...] empilhadas"""
    ax.add_patch(Rectangle((x - w / 2, y0), w, h, fill=False, ec=WH, lw=1.4, zorder=z))
    yy = y0
    for fr, cor in partes:
        ax.add_patch(Rectangle((x - w / 2 + .04, yy), w - .08, fr * h, fc=cor, ec="none", alpha=.9, zorder=z - 1)); yy += fr * h
    if rot: M(ax, x, y0 + h + .12, [(rot, WH)], size=20, ha="center")

CARD = [[("@AMPLITUDE MÁXIMA", X)], [("@ATRITO VIRA CALOR", HEAT)], [("@RÁDIO: UMA FREQUÊNCIA", WH)]]
def slot(ax, ok): cartao_em(ax, 5.3, -2.3, CARD, escala=.5, ok=ok)   # slot fixo do mini-cartão (canto inferior direito)

# painel de potência padrão: origem (−7, −2); ω de 0 a 2ω₀ em 6 u; ⟨P⟩ de 0 a 0,25 W em 4 u
PO = (-7.0, -2.0); PSX = 3 / w0_; PSY = 16.0
def painelP(ax, rotulo=True):
    painel(ax, *PO, 6.4, 4.0, rx=(W, VEL), ry=(PM, CIA), neg=False)
    if rotulo:
        for v, s_ in ((.1, "0,10"), (.2, "0,20")):
            ax.plot([PO[0] - .08, PO[0] + .08], [PO[1] + v * PSY] * 2, color=DIM, lw=1.4)
            T(ax, PO[0] - .15, PO[1] + v * PSY, s_, DIM, size=13, ha="right", bold=False)
        T(ax, PO[0] - .15, PO[1] + 4.0, "W", DIM, size=13, ha="right", bold=False)
def curvaP(ax, b, cor=CIA, lw=3.0, norm=None, wmax=None, alpha=1, ls="-"):
    ws = np.linspace(.02, wmax or 2.1 * w0_, 1500); P = Pm(ws, b)
    if norm: P = P / P.max() * norm
    traco(ax, PO[0], PO[1], ws, P, PSX, PSY, cor, lw=lw, alpha=alpha, ls=ls)

# painel com zoom (B2-2 em diante): ω de 4,825 a 7,825 rad/s em 6 u, ω₀ fica em x = −4
ZW0 = w0_ - 1.5; ZSX = 2.0
def zx(w): return -7 + (w - ZW0) * ZSX
def curvaZ(ax, b, oy, sy, cor, lw=3.0, alpha=1, norm=None):
    ws = np.linspace(ZW0, ZW0 + 3.05, 1500); P = Pm(ws, b)
    if norm is not None: P = P / Pm(w0_, b) * norm
    ax.plot(zx(ws), oy + P * sy, color=cor, lw=lw, alpha=alpha, zorder=4, solid_capstyle="round")
def wpm(b): r = np.sqrt(b ** 2 + 4 * m_ * k_); return (-b + r) / (2 * m_), (b + r) / (2 * m_)

def chave_baixo(ax, x0, x1, y, cor, parts, size=22):
    h = .14
    ax.plot([x0, x0, (x0 + x1) / 2 - .06, (x0 + x1) / 2, (x0 + x1) / 2 + .06, x1, x1],
            [y + h, y, y, y - h, y, y, y + h], color=cor, lw=1.8, zorder=6)
    M(ax, (x0 + x1) / 2, y - h - .42, parts, size=size, ha="center")

# ══════════ 01–03 H1 ══════════
def h1(nome, modo):
    fig, ax = tela(None)
    topo(ax, "POR QUE QUEM DEMORA A PARAR É EXIGENTE COM O RITMO?" if modo == "fora" else "POR QUE MENOS ATRITO DEIXA O PICO MAIS FINO?")
    D = .005
    for piso, b, liq, nm in ((1.0, BA, AGUA, "ÁGUA"), (-2.0, BR, AR, "AR")):
        if modo == "soltas":
            T_ = 8 * 2 * np.pi / np.sqrt(w0_ ** 2 - (b / 2 / m_) ** 2); A_ = 10 * livre(1, b, T_)
            xb = A_ / 100 / U_; xs = 0; txt = f"{A_:.1f} cm".replace(".", ",")
            bancada(ax, piso=piso, xb=xb, xs=0, liq=liq, liq_a=.35 if liq == AGUA else .22, crank=np.pi / 2)
            regua(ax, piso, A_, txt)
        else:
            w = w0_ if modo == "ritmo" else .95 * w0_
            A_ = Aw(w, b, D) * 100; xb = A_ / 100 / U_ * np.cos(.3); xs = D / U_ * np.cos(.3 + dw(w, b))
            bancada(ax, piso=piso, xb=xb, xs=xs, liq=liq, liq_a=.35 if liq == AGUA else .22)
            pct = {"fora": f"  {A_ / (Aw(w0_, b, D) * 100) * 100:.0f} %"}.get(modo, "")
            regua(ax, piso, A_, f"{A_:.2f} cm".replace(".", ",") + pct)
        T(ax, -1.5, piso + 1.0, nm, liq, size=18, ha="center")
    mostr = {"soltas": ("SOLTAS DE 10 cm", "8 IDAS E VOLTAS"), "ritmo": ("NO RITMO", "CURSO 0,5 cm"), "fora": ("5 % FORA DO RITMO", "ω = 0,95 ω₀")}[modo]
    ax.add_patch(FancyBboxPatch((3.0, 1.0), 3.0, 1.2, boxstyle="round,pad=0,rounding_size=.12", fc="#081A22", ec=GEO, lw=1.6, zorder=6))
    T(ax, 4.5, 1.85, mostr[0], WH, size=20, ha="center", z=7) ; T(ax, 4.5, 1.32, mostr[1], VEL if modo != "ritmo" else X, size=18, ha="center", z=7, bold=False)
    lin = {"soltas": "SOLTAS: A ÁGUA PARA EM 8 IDAS E VOLTAS", "ritmo": "NO RITMO: O AR BALANÇA 4 VEZES MAIS", "fora": "5 % FORA: O AR PERDE DOIS TERÇOS"}[modo]
    T(ax, 3.5, -.8, lin, WH, size=22, ha="center")
    salvar(fig, nome)
h1("01_H1_soltas.jpg", "soltas"); h1("02_H1_no_ritmo.jpg", "ritmo"); h1("03_H1_fora_pergunta.jpg", "fora")

# ══════════ 04 A1 ══════════
fig, ax = tela("RETOMADA")
T(ax, 0, 2.9, "FÍSICA II · EP. 08", TURQ, size=20, ha="center")
T(ax, 0, 2.3, "FATOR DE QUALIDADE, LARGURA E ENERGIA", WH, size=34, ha="center")
T(ax, 0, 1.75, "NESTE VÍDEO: UM NÚMERO PARA O TEMPO E PARA A LARGURA", GEO, size=20, ha="center")
ox, oy = -3.0, -2.0; ws = np.linspace(.02, 2 * w0_, 900); sx = 3 / w0_
painel(ax, ox, oy, 6.6, 3.3, rx=(W, VEL), ry=("A", X), neg=False)
for bb, al, lw in ((.2, 1, 3.2), (.4, .6, 2.6), (1.0, .35, 2.2)):
    A_ = Aw(ws, bb * np.sqrt(k_ * m_)) / .02 * .6; traco(ax, ox, oy, ws, A_, sx, 1, X, lw=lw, alpha=al)
T(ax, 0, -3.0, "MENOS ATRITO: MAIS ALTO E MAIS FINO", WH, size=22, ha="center")
salvar(fig, "04_A1_titulo_retomada.jpg")

# ══════════ 05 R1 ══════════
fig, ax = tela(None)
ax.add_patch(FancyBboxPatch((-4.4, -1.5), 8.8, 4.1, boxstyle="round,pad=0,rounding_size=.15", fc="#0A1E28", ec=GEO, lw=1.8, zorder=5))
selo(ax, -3.0, 2.6, "ENSINO MÉDIO", GEO, size=14)
T(ax, 0, 2.0, "COMO VOCÊ VIU NO ENSINO MÉDIO", WH, size=22, ha="center", z=8)
xs_ = np.linspace(-3.9, -3.1, 80); ax.plot(xs_, 1.0 + .45 * np.exp(-((xs_ + 3.5) / .12) ** 2), color=X, lw=2.2, zorder=8)   # pico
ax.plot([-3.9, -3.1], [1.0, 1.0], color=DIM, lw=1.2, zorder=8)
fl = np.array([[-3.5, .55], [-3.75, .0], [-3.6, -.15], [-3.4, -.15], [-3.25, .0]]); ax.add_patch(Polygon(fl - [0, .1], closed=True, fc=HEAT, ec="none", alpha=.85, zorder=8))  # chama
ax.add_patch(Circle((-3.5, -.95), .28, fill=False, ec=WH, lw=2, zorder=8)); ax.plot([-3.5, -3.32], [-.95, -.75], color=WH, lw=2, zorder=8)  # botão de rádio
M(ax, -2.8, .95, [("@RESSONÂNCIA: A AMPLITUDE FICA MÁXIMA", X)], size=24, z=8)
M(ax, -2.8, -.05, [("@O ATRITO TRANSFORMA ENERGIA EM CALOR", HEAT)], size=24, z=8)
M(ax, -2.8, -1.05, [("@SINTONIZAR O RÁDIO É ESCOLHER UMA FREQUÊNCIA", WH)], size=24, z=8)
selo(ax, 0, -2.3, "ENSINO SUPERIOR", TURQ, size=14)
T(ax, 0, -2.95, "QUÃO ALTO? QUÃO LARGO? QUANTA ENERGIA?", WH, size=24, ha="center")
salvar(fig, "05_R1_ensino_medio.jpg")

# ══════════ 06 B1-1 ══════════
fig, ax = tela("PARA ONDE VAI A ENERGIA")
w = w0_; A_ = Aw(w, BA); ph = 2.2
xb = A_ / U_ * np.cos(ph); xs = .02 / U_ * np.cos(ph + dw(w, BA))
bx = bancada(ax, piso=0, xb=xb, xs=xs, liq=AGUA, liq_a=.35)
T(ax, -1.5, -.35, "ÁGUA", AGUA, size=16, ha="center")
v = -w * A_ * np.sin(ph)
seta(ax, bx, 1.15, .9, 0, FC, lw=2.6, hw=.2, hl=.32) ; M(ax, bx + 1.1, 1.03, [("F", FC)], size=22)
seta(ax, bx, 1.65, .7 if v < 0 else -.7, 0, HEAT, lw=2.6, hw=.2, hl=.32) ; M(ax, bx + (.9 if v < 0 else -1.4), 1.53, [("-b\\,v", HEAT)], size=20)
barra_E(ax, -1.2, 1.0, 1.6, [(.85, WH)], rot="E")
M(ax, 4.0, 3.05 - .1, [("m\\,", MAS), ("a", ACC), ("+", WH), ("b\\,", HEAT), ("v", VEL), ("+", WH), ("k\\,", KM), ("x", X), ("=", WH), ("F", FC)], size=22, ha="center")
coluna(ax, [([("E", WH), ("=\\frac{1}{2}", WH), ("m", MAS), ("v^2", VEL), ("+\\frac{1}{2}", WH), ("k", KM), ("x^2", X)], 2.5),
            ([("dE/dt", WH), ("=", WH), ("m", MAS), ("v", VEL), ("a", ACC), ("+", WH), ("k", KM), ("x", X), ("v", VEL)], 1.75),
            ([("dE/dt", WH), ("=", WH), ("v", VEL), ("\\,(", WH), ("m", MAS), ("a", ACC), ("+", WH), ("k", KM), ("x", X), (")", WH)], 1.0),
            ([("m", MAS), ("a", ACC), ("+", WH), ("k", KM), ("x", X), ("=", WH), ("F", FC), ("-", WH), ("b", HEAT), ("v", VEL)], .25),
            ([("dE/dt", WH), ("=", WH), ("F\\,v", CIA), ("-", WH), ("b\\,v^2", HEAT)], -.5)])
chave_baixo(ax, 2.6, 3.35, -.95, CIA, [("@MOTOR", CIA)], size=16)
chave_baixo(ax, 3.75, 4.6, -.95, HEAT, [("@AMORTECEDOR", HEAT)], size=16)
salvar(fig, "06_B1-1_balanco_energia.jpg")

# ══════════ 07 B1-2 ══════════
fig, ax = tela("A MÉDIA DE UM CICLO")
t = np.linspace(0, 4 * np.pi, 900); sx = 6 / (4 * np.pi)
painel(ax, -7, 0, 6.4, 2.2, rx=("t", WH), ry=None, neg=False)
c2, s2 = np.cos(t) ** 2, np.sin(t) ** 2
ax.fill_between(-7 + t * sx, 1.0, 2 * c2, where=c2 > .5, color=VEL, alpha=.22, lw=0, zorder=3)
ax.fill_between(-7 + t * sx, 2 * c2, 1.0, where=c2 < .5, color=VEL, alpha=.10, lw=0, zorder=3, hatch=None)
traco(ax, -7, 0, t, c2, sx, 2, VEL) ; traco(ax, -7, 0, t, s2, sx, 2, ANG, lw=2.2, alpha=.85)
tracejado(ax, -7, 1.0, -.8, 1.0)
M(ax, -.6, .88, [("\\frac{1}{2}", WH)], size=20)
M(ax, -6.9, 2.35, [("\\cos^2\\omega t", VEL)], size=20) ; M(ax, -4.4, 2.35, [("\\mathrm{sen}^2\\omega t", ANG)], size=20)
painel(ax, -7, -2, 6.4, 1.2, rx=("t", WH), ry=None)
pr = np.sin(t) * np.cos(t)
ax.fill_between(-7 + t * sx, -2, -2 + 2 * pr, color=HEAT, alpha=.20, lw=0, zorder=3)
traco(ax, -7, -2, t, pr, sx, 2, HEAT, lw=2.4)
M(ax, -6.9, -.65, [("\\mathrm{sen}\\,\\omega t\\,\\cos\\omega t", HEAT)], size=20)
T(ax, -6.0, -1.55, "+", WH, size=18, ha="center") ; T(ax, -5.25, -2.45, "−", WH, size=18, ha="center")
coluna(ax, [([("\\cos^2\\omega t+\\mathrm{sen}^2\\omega t=1", WH)], 2.5),
            ([("\\langle\\cos^2\\omega t\\rangle=\\langle\\mathrm{sen}^2\\omega t\\rangle=\\frac{1}{2}", WH)], 1.75),
            ([("\\mathrm{sen}\\,\\omega t\\,\\cos\\omega t=\\frac{1}{2}\\mathrm{sen}\\,2\\omega t", WH)], 1.0),
            ([("\\langle\\mathrm{sen}\\,\\omega t\\,\\cos\\omega t\\rangle=0", WH)], .25)])
salvar(fig, "07_B1-2_medias.jpg")

# ══════════ 08 B1-3 ══════════
fig, ax = tela("QUANTO O AMORTECEDOR QUEIMA")
w = w0_; A_ = Aw(w, BA); ph = 1.0
bancada(ax, piso=1, xb=A_ / U_ * np.cos(ph), xs=.02 / U_ * np.cos(ph + dw(w, BA)), liq=AGUA, liq_a=.35)
ax.add_patch(Rectangle((-3.0, 1.12), 3.0, .56, fc=HEAT, alpha=.18, zorder=3))
T(ax, -1.5, 2.0, "ÁGUA ESQUENTANDO", AGUA, size=15, ha="center", bold=False)
T2_ = 2 * 2 * np.pi / w; t = np.linspace(0, T2_, 900); sx = 6 / T2_
bv2 = BA * (w * A_ * np.sin(w * t - dw(w, BA))) ** 2
painel(ax, -7, -3, 6.4, 2.1, rx=("t", WH), ry=("b\\,v^2", HEAT), neg=False)
traco(ax, -7, -3, t, bv2, sx, 5, HEAT)
tracejado(ax, -7, -3 + bv2.mean() * 5, -.8, -3 + bv2.mean() * 5)
M(ax, -.7, -3 + bv2.mean() * 5 - .12, [("\\frac{1}{2}b\\omega^2A^2", HEAT)], size=18)
M(ax, -5.6, -.85, [("@SEMPRE ≥ 0", WH)], size=16)
coluna(ax, [([("x", X), ("=", WH), ("A", X), ("\\cos(", WH), ("\\omega t", VEL), ("-", WH), ("\\delta", ANG), (")", WH)], 2.5),
            ([("v", VEL), ("=-", WH), ("\\omega", VEL), ("A", X), ("\\,\\mathrm{sen}(", WH), ("\\omega t", VEL), ("-", WH), ("\\delta", ANG), (")", WH)], 1.75),
            ([("b\\,v^2", HEAT), ("=", WH), ("b", HEAT), ("\\omega^2", VEL), ("A^2", X), ("\\mathrm{sen}^2(", WH), ("\\omega t", VEL), ("-", WH), ("\\delta", ANG), (")", WH)], 1.0),
            ([("\\langle b\\,v^2\\rangle", HEAT), ("=", WH), ("\\frac{1}{2}", WH), ("b", HEAT), ("\\omega^2", VEL), ("A^2", X)], .25)])
moldura(ax, .45, -.25, 3.5, .65)
salvar(fig, "08_B1-3_amortecedor.jpg")

# ══════════ 09 B1-4 ══════════
fig, ax = tela("QUANTO O MOTOR DEPOSITA")
w = .95 * w0_; A_ = Aw(w, BA); d_ = dw(w, BA)
L = 3.0; O = np.array([-7.0, -1.0]); hx, vy = L * np.cos(d_), L * np.sin(d_)
ax.plot([O[0], O[0] + hx], [O[1]] * 2, color=KM, lw=3, zorder=5)
ax.plot([O[0] + hx] * 2, [O[1], O[1] + vy], color=HEAT, lw=3, zorder=5)
ax.plot([O[0], O[0] + hx], [O[1], O[1] + vy], color=FC, lw=3.4, zorder=5)
ax.add_patch(Arc(O, 1.4, 1.4, theta1=0, theta2=np.degrees(d_), color=ANG, lw=2, zorder=6)); M(ax, O[0] + .85, O[1] + .2, [("\\delta", ANG)], size=22)
M(ax, O[0] + hx / 2, O[1] - .45, [("(k-m\\omega^2)A", KM)], size=18, ha="center")
M(ax, O[0] + hx + .15, O[1] + vy / 2 - .1, [("b\\omega A", HEAT)], size=20)
M(ax, O[0] + hx / 2 - .55, O[1] + vy / 2 + .25, [("F_0", FC)], size=22, ha="center")
T(ax, -7.0, 1.7, "FORA DO RITMO: ω = 0,95 ω₀", VEL, size=15, bold=False)
T_ = 2 * np.pi / w; t = np.linspace(0, 2 * T_, 700); sx = 3 / (2 * T_)
Fv = F0(.02) * np.cos(w * t) * (-w * A_ * np.sin(w * t - d_)); bv2 = BA * (w * A_ * np.sin(w * t - d_)) ** 2
for ox, y, nm, cor in ((-7.0, Fv, "F\\,v", CIA), (-3.0, bv2, "b\\,v^2", HEAT)):
    painel(ax, ox, -3, 2.7, 1.1, rx=None, ry=(nm, cor), neg=True, hneg=.4)
    traco(ax, ox, -3, t, y, sx * 2.6 / 3, 3.0, cor, lw=2.4)
    tracejado(ax, ox, -3 + y.mean() * 3, ox + 2.6, -3 + y.mean() * 3, cor=WH)
T(ax, -3.6, -2.4, "MESMA", WH, size=14, ha="center", bold=False) ; T(ax, -3.6, -2.7, "MÉDIA", WH, size=14, ha="center", bold=False)
coluna(ax, [([("F\\,v", CIA), ("=-", WH), ("F_0", FC), ("\\omega", VEL), ("A", X), ("\\cos\\omega t\\cdot\\mathrm{sen}(\\omega t-", WH), ("\\delta", ANG), (")", WH)], 2.5),
            ([("=-", WH), ("F_0", FC), ("\\omega", VEL), ("A", X), ("\\,[\\cos\\omega t\\,\\mathrm{sen}\\,\\omega t\\cdot\\cos", WH), ("\\delta", ANG)], 1.75),
            ([("\\quad-\\cos^2\\omega t\\cdot\\mathrm{sen}", WH), ("\\delta", ANG), ("]", WH)], 1.0),
            ([("\\langle F\\,v\\rangle", CIA), ("=-", WH), ("F_0", FC), ("\\omega", VEL), ("A", X), ("\\,[0\\cdot\\cos", WH), ("\\delta", ANG), ("-\\frac{1}{2}\\cdot\\mathrm{sen}", WH), ("\\delta", ANG), ("]", WH)], .25),
            ([("\\langle F\\,v\\rangle", CIA), ("=\\frac{1}{2}", WH), ("F_0", FC), ("\\omega", VEL), ("A", X), ("\\,\\mathrm{sen}", WH), ("\\delta", ANG)], -.5),
            ([("\\mathrm{sen}", WH), ("\\delta", ANG), ("=", WH), ("b\\omega A", HEAT), ("/", WH), ("F_0", FC)], -1.25),
            ([("\\langle F\\,v\\rangle", CIA), ("=\\frac{1}{2}", WH), ("b", HEAT), ("\\omega^2", VEL), ("A^2", X), ("=", WH), ("\\langle b\\,v^2\\rangle", HEAT)], -2.0)], size=25)
moldura(ax, .45, -2.45, 5.0, -1.55)
slot(ax, 1)
salvar(fig, "09_B1-4_motor_igual.jpg")

# ══════════ 10 B1-5 ══════════
fig, ax = tela("NA RESSONÂNCIA, INSTANTE A INSTANTE")
selo_em(ax)
t = np.linspace(0, 3, 900); sx = 2.0           # 1 u = 0,5 s
w = w0_; A_ = Aw(w, BA); v = w * A_ * np.cos(w * t)
Fv = F0(.02) * np.cos(w * t) * v; bv2 = BA * v ** 2
painel(ax, -7, 0, 5.6, 2.1, rx=("t", WH), ry=None, neg=False)
t = np.linspace(0, 2.75, 900); v = w * A_ * np.cos(w * t); Fv = F0(.02) * np.cos(w * t) * v; bv2 = BA * v ** 2
traco(ax, -7, 0, t, Fv, sx, 5, CIA, lw=5) ; traco(ax, -7, 0, t, bv2, sx, 5, HEAT, lw=2)
M(ax, -6.9, 2.3, [("@NO RITMO  ", WH), ("F\\,v", CIA), ("=", WH), ("b\\,v^2", HEAT)], size=18)
E1 = .5 * m_ * v ** 2; Ep = .5 * k_ * (A_ * np.sin(w * t)) ** 2; i = 150; Et = E1[i] + Ep[i]
barra_E(ax, -.1, 0, 1.8, [(E1[i] / Et, CIA), (Ep[i] / Et, POT)], rot="E")
w2 = .5 * w0_; A2 = Aw(w2, BA); d2 = dw(w2, BA); v2 = -w2 * A2 * np.sin(w2 * t - d2)
Fv2 = F0(.02) * np.cos(w2 * t) * v2
painel(ax, -7, -2, 5.6, 1.1, rx=("t", WH), ry=None)
ax.fill_between(-7 + t * sx, -2, -2 + Fv2 * 25, where=Fv2 < 0, color=CIA, alpha=.25, lw=0, zorder=3)
traco(ax, -7, -2, t, Fv2, sx, 25, CIA, lw=2.4)
M(ax, -6.9, -.75, [("@DEVAGAR  ", WH), ("\\omega=0{,}5\\,\\omega_0", VEL)], size=18)
T(ax, -3.2, -3.35, "O MOTOR PEGA DE VOLTA", CIA, size=15, ha="center")
E2 = .5 * m_ * v2 ** 2 + .5 * k_ * (A2 * np.cos(w2 * t - d2)) ** 2; j = 400
barra_E(ax, -.1, -3.2, 1.8 * E2[j] / E2.max(), [(1, WH)], rot=None) ; ax.add_patch(Rectangle((-.28, -3.2), .36, 1.8, fill=False, ec=WH, lw=1.0, ls=(0, (3, 3)), zorder=6))
coluna(ax, [([("\\omega=\\omega_0:\\;", VEL), ("x", X), ("=", WH), ("A", X), ("\\,\\mathrm{sen}\\,\\omega_0 t", WH)], 2.25),
            ([("v", VEL), ("=", WH), ("\\omega_0", VEL), ("A", X), ("\\cos\\omega_0 t", WH)], 1.5),
            ([("F\\,v", CIA), ("=", WH), ("F_0", FC), ("\\omega_0", VEL), ("A", X), ("\\cos^2\\omega_0 t", WH)], .75),
            ([("F_0", FC), ("=", WH), ("b", HEAT), ("\\omega_0", VEL), ("A", X), ("\\;\\Rightarrow\\;", WH), ("F\\,v", CIA), ("=", WH), ("b\\,v^2", HEAT)], 0),
            ([("E", WH), ("=\\frac{1}{2}", WH), ("m", MAS), ("\\omega_0^2", VEL), ("A^2", X), ("\\cos^2\\omega_0 t", WH), ("+\\frac{1}{2}", WH), ("k", KM), ("A^2", X), ("\\mathrm{sen}^2\\omega_0 t", WH)], -.75),
            ([("=\\frac{1}{2}", WH), ("k", KM), ("A^2", X), ("(\\cos^2\\omega_0 t+\\mathrm{sen}^2\\omega_0 t)=\\frac{1}{2}", WH), ("k", KM), ("A^2", X)], -1.5)], size=25)
salvar(fig, "10_B1-5_instante_a_instante.jpg")

# ══════════ 11 B1-6 ══════════
fig, ax = tela("A CURVA DA POTÊNCIA")
painelP(ax)
ws = np.linspace(.02, 2.1 * w0_, 900); Aa = Aw(ws, BA); traco(ax, PO[0], PO[1], ws, Aa / Aa.max() * 3.0, PSX, 1, X, lw=1.6, alpha=.55)
curvaP(ax, BA)
tracejado(ax, -4, -2, -4, 1.4, cor=VEL) ; M(ax, -4, -2.55, [(W0, VEL)], size=20, ha="center")
ax.add_patch(Circle((-4, -2 + .2 * PSY), .09, color=WH, zorder=7)); T(ax, -3.8, 1.45, "0,20 W", CIA, size=17)
iA = np.argmax(Aa); T(ax, PO[0] + ws[iA] * PSX - .35, .55, "PICO DA AMPLITUDE", X, size=13, ha="right", bold=False)
coluna(ax, [([(PM, CIA), ("=\\frac{1}{2}", WH), ("b", HEAT), ("\\omega^2", VEL), ("A^2", X)], 2.5),
            ([("A^2", X), ("=", WH), ("F_0^2", FC), ("/\\,[(", WH), ("k", KM), ("-", WH), ("m", MAS), ("\\omega^2", VEL), (")^2+(", WH), ("b", HEAT), ("\\omega", VEL), (")^2]", WH)], 1.75),
            ([(PM, CIA), ("=", WH), ("F_0^2", FC), ("b", HEAT), ("\\omega^2", VEL), ("/\\,2[(", WH), ("k", KM), ("-", WH), ("m", MAS), ("\\omega^2", VEL), (")^2+(", WH), ("b", HEAT), ("\\omega", VEL), (")^2]", WH)], 1.0),
            ([(PM, CIA), ("=", WH), ("F_0^2", FC), ("b", HEAT), ("/\\,2[(", WH), ("k", KM), ("/\\omega", VEL), ("-", WH), ("m", MAS), ("\\omega", VEL), (")^2+", WH), ("b^2", HEAT), ("]", WH)], .25),
            ([("k", KM), ("/\\omega", VEL), ("=", WH), ("m", MAS), ("\\omega", VEL), ("\\;\\Rightarrow\\;", WH), ("\\omega=\\omega_0", VEL)], -.5),
            ([("P_{\\mathrm{máx}}", CIA), ("=", WH), ("F_0^2", FC), ("/\\,2", WH), ("b", HEAT)], -1.25),
            ([("=0{,}40^2/(2\\cdot 0{,}40)=", WH), ("0{,}20\\;\\mathrm{W}", CIA)], -2.0)], size=25)
moldura(ax, .45, -.95, 3.95, -.05)
salvar(fig, "11_B1-6_curva_potencia.jpg")

# ══════════ 12 B2-1 ══════════
fig, ax = tela("A LARGURA DA RESSONÂNCIA")
painelP(ax); curvaP(ax, BA)
yh = PO[1] + .1 * PSY; wm_, wp_ = wpm(BA)
tracejado(ax, PO[0], yh, -.8, yh, cor=WH) ; M(ax, -.7, yh - .12, [("P_{\\mathrm{máx}}/2", CIA)], size=18)
for wv in (wm_, wp_):
    xx = PO[0] + wv * PSX; ax.add_patch(Circle((xx, yh), .07, color=VEL, zorder=7)); tracejado(ax, xx, yh, xx, PO[1], cor=VEL, lw=1.4)
chave_baixo(ax, PO[0] + wm_ * PSX, PO[0] + wp_ * PSX, -2.2, VEL, [(DW, VEL)], size=20)
M(ax, PO[0] + wm_ * PSX - .3, yh + .25, [("\\omega_-", VEL)], size=18, ha="center") ; M(ax, PO[0] + wp_ * PSX + .3, yh + .25, [("\\omega_+", VEL)], size=18, ha="center")
ax.add_patch(Circle((-4, 1.2), .08, color=WH, zorder=7))
coluna(ax, [([(PM, CIA), ("=", WH), ("P_{\\mathrm{máx}}/2", CIA)], 2.5),
            ([("2[(", WH), ("m", MAS), ("\\omega", VEL), ("-", WH), ("k", KM), ("/\\omega", VEL), (")^2+", WH), ("b^2", HEAT), ("]=4", WH), ("b^2", HEAT)], 1.75),
            ([("(", WH), ("m", MAS), ("\\omega", VEL), ("-", WH), ("k", KM), ("/\\omega", VEL), (")^2=", WH), ("b^2", HEAT), ("\\;\\Rightarrow\\;", WH), ("m", MAS), ("\\omega", VEL), ("-", WH), ("k", KM), ("/\\omega", VEL), ("=\\pm", WH), ("b", HEAT)], 1.0),
            ([("m", MAS), ("\\omega^2", VEL), ("\\mp", WH), ("b", HEAT), ("\\omega", VEL), ("-", WH), ("k", KM), ("=0", WH)], .25),
            ([("\\omega_\\pm", VEL), ("=(\\pm", WH), ("b", HEAT), ("+\\sqrt{b^2+4mk}", WH), (")\\,/\\,2", WH), ("m", MAS)], -.5),
            ([(DW, VEL), ("=", WH), ("\\omega_+-\\omega_-", VEL), ("=2", WH), ("b", HEAT), ("/2", WH), ("m", MAS), ("=", WH), ("b", HEAT), ("/", WH), ("m", MAS)], -1.25)], size=25)
moldura(ax, .45, -1.75, 5.2, -.85)
salvar(fig, "12_B2-1_meia_potencia.jpg")

# ══════════ 13 B2-2 ══════════
def eixoZ(ax, oy, h, ry=(PM, CIA), lbls=True):
    painel(ax, -7, oy, 6.4, h, rx=(W, VEL), ry=ry, neg=False)
    T(ax, -6.85, oy, "≈", DIM, size=16, ha="center", z=7)
    tracejado(ax, -4, oy, -4, oy + h * .92, cor=VEL, lw=1.1, alpha=.6)
    if lbls: M(ax, -4, oy - .5, [(W0, VEL)], size=18, ha="center")
fig, ax = tela("ÁGUA E AR NA MESMA RÉGUA")
eixoZ(ax, -2, 4.0, lbls=False)
curvaZ(ax, BA, -2, 1, CIA, norm=3.2); curvaZ(ax, BR, -2, 1, AR, norm=3.2, lw=2.6)
for b, cor, y0 in ((BA, CIA, -2.45), (BR, AR, None)):
    a_, c_ = wpm(b)
    for wv in (a_, c_): tracejado(ax, zx(wv), -2 + 1.6, zx(wv), -2, cor=VEL, lw=1.3)
M(ax, zx(wpm(BA)[0]) - .1, -2.5, [("5{,}94", VEL)], size=17, ha="right") ; M(ax, zx(wpm(BA)[1]) + .1, -2.5, [("6{,}74", VEL)], size=17)
M(ax, -4, -2.5, [(W0, VEL)], size=18, ha="center")
tracejado(ax, -7, -.4, -.8, -.4, cor=WH, lw=1.1, alpha=.7)
xf = zx(.95 * w0_); tracejado(ax, xf, -2, xf, 1.6, cor=ANG, lw=1.6, alpha=1); T(ax, xf - .1, 1.75, "5 % FORA", ANG, size=15, ha="right")
T(ax, -5.6, -.05, "ÁGUA", CIA, size=16, ha="center") ; T(ax, -3.35, .9, "AR", AR, size=16)
T(ax, -1.5, 2.15, "CADA UMA NA PRÓPRIA ALTURA", GEO, size=14, ha="center", bold=False)
coluna(ax, [([("\\omega_+\\cdot\\omega_-", VEL), ("=[(", WH), ("b^2", HEAT), ("+4", WH), ("m", MAS), ("k", KM), (")-", WH), ("b^2", HEAT), ("]\\,/\\,4", WH), ("m^2", MAS), ("=", WH), ("k", KM), ("/", WH), ("m", MAS), ("=", WH), ("\\omega_0^2", VEL)], 2.5),
            ([("@ÁGUA: ", AGUA), (DW, VEL), ("=0{,}40/0{,}50=", WH), ("0{,}80\\;\\mathrm{rad/s}", VEL)], 1.75),
            ([("\\omega_-=5{,}94\\;\\mathrm{rad/s}\\;\\cdot\\;\\omega_+=6{,}74\\;\\mathrm{rad/s}", VEL)], 1.0),
            ([("@AR: ", AR), (DW, VEL), ("=0{,}10/0{,}50=", WH), ("0{,}20\\;\\mathrm{rad/s}", VEL)], .25),
            ([("v_{\\mathrm{máx}}", VEL), ("=", WH), ("\\omega", VEL), ("A", X), ("\\;\\Rightarrow\\;", WH), ("@NA MEIA POTÊNCIA:", WH)], -.5),
            ([("v_{\\mathrm{máx}}", VEL), ("=", WH), ("(v_{\\mathrm{máx}}\\,\\mathrm{no\\;pico})", VEL), ("/\\sqrt{2}\\approx 71\\,\\%", WH)], -1.25)], size=25)
salvar(fig, "13_B2-2_agua_ar.jpg")

# ══════════ 14 B2-3 ══════════
fig, ax = tela("LARGURA VEZES TEMPO")
selo_em(ax)
t = np.linspace(0, 5.6, 3000)
painel(ax, -7, 0, 6.0, 2.1, rx=("t", WH), ry=("E", WH), neg=False)
for b, cor in ((BA, AGUA), (BR, AR)):
    x = livre(1, b, t); v = np.gradient(x, t); E = (.5 * m_ * v ** 2 + .5 * k_ * x ** 2) / (.5 * k_)
    traco(ax, -7, 0, t, E, 1, 1.8, cor, lw=2.0)
    traco(ax, -7, 0, t, np.exp(-b / m_ * t), 1, 1.8, WH, lw=1.1, ls=(0, (4, 3)), alpha=.8)
    tE = m_ / b; ax.add_patch(Circle((-7 + tE, 1.8 * np.exp(-1)), .07, color=VEL, zorder=7)); tracejado(ax, -7 + tE, 1.8 * np.exp(-1), -7 + tE, 0, cor=VEL, lw=1.3)
M(ax, -7 + 1.25, -.42, [("\\tau_E=1{,}25\\;\\mathrm{s}", VEL)], size=17, ha="center") ; M(ax, -7 + 5.0, -.42, [("\\tau_E=5{,}0\\;\\mathrm{s}", VEL)], size=17, ha="center")
T(ax, -5.6, .82, "37 %", WH, size=14, bold=False) ; T(ax, -1.85, .82, "37 %", WH, size=14, bold=False) ; T(ax, -6.6, 2.25, "MOTOR DESLIGADO", GEO, size=14, bold=False)
T(ax, -5.95, .25, "ÁGUA", AGUA, size=13, bold=False) ; T(ax, -3.0, .9, "AR", AR, size=13, bold=False)
eixoZ(ax, -3.0, 2.1, lbls=False)
curvaZ(ax, BA, -3.0, 1, CIA, norm=1.8); curvaZ(ax, BR, -3.0, 1, AR, norm=1.8, lw=2.2)
for b, cor in ((BA, CIA), (BR, AR)):
    for wv in wpm(b): tracejado(ax, zx(wv), -3 + .9, zx(wv), -3, cor=VEL, lw=1.2)
M(ax, zx(wpm(BA)[0]) - .3, -2.75, [("\\Delta\\omega=0{,}80", VEL)], size=16, ha="right") ; M(ax, -3.65, -1.0, [("\\Delta\\omega=0{,}20", VEL)], size=16)
coluna(ax, [([("@LIVRE: AMPLITUDE ", WH), ("\\propto e^{-\\gamma t}", HEAT), (",\\;", WH), ("\\gamma", HEAT), ("=", WH), ("b", HEAT), ("/2", WH), ("m", MAS)], 2.25),
            ([("E", WH), ("\\propto", WH), ("@AMPLITUDE²", X), ("\\propto e^{-2\\gamma t}=e^{-(b/m)t}", HEAT)], 1.5),
            ([("\\tau_E", VEL), ("=", WH), ("m", MAS), ("/", WH), ("b", HEAT), ("@   ÁGUA 1,25 s · AR 5,0 s", GEO)], .75),
            ([(DW, VEL), ("\\cdot", WH), ("\\tau_E", VEL), ("=(", WH), ("b", HEAT), ("/", WH), ("m", MAS), (")\\cdot(", WH), ("m", MAS), ("/", WH), ("b", HEAT), (")=1", WH)], 0)], size=25)
moldura(ax, .45, -.5, 4.6, .4)
salvar(fig, "14_B2-3_largura_tempo.jpg")

# ══════════ 15 B3-1 ══════════
fig, ax = tela("O FATOR DE QUALIDADE")
w = w0_; A_ = Aw(w, BA); ph = .4
bancada(ax, piso=1, xb=A_ / U_ * np.cos(ph), xs=.02 / U_ * np.cos(ph + dw(w, BA)), liq=AGUA, liq_a=.35)
ax.add_patch(Rectangle((-4.5, -3.4), 1.0, 2.2, fill=False, ec=WH, lw=1.8, zorder=6))
ax.add_patch(Rectangle((-4.45, -3.35), .9, 1.9, fc=WH, alpha=.85, ec="none", zorder=5))
T(ax, -4.0, -.95, "GUARDADA 0,25 J", WH, size=15, ha="center")
ax.add_patch(Rectangle((-6.4, -3.3), .5, 1.52, fc=CIA, alpha=.8, ec="none", zorder=5)); seta(ax, -5.8, -2.5, .9, 0, CIA, lw=2, hw=.16, hl=.25)
T(ax, -6.15, -1.55, "MOTOR", CIA, size=14, ha="center")
ax.add_patch(Rectangle((-2.3, -3.3), .5, 1.52, fc=HEAT, alpha=.8, ec="none", zorder=5)); seta(ax, -3.4, -2.5, .9, 0, HEAT, lw=2, hw=.16, hl=.25)
T(ax, -2.05, -1.55, "AMORTECEDOR", HEAT, size=14, ha="center")
T(ax, -4.0, -3.55, "0,20 J POR VOLTA ENTRA E SAI", GEO, size=13, ha="center", bold=False)
T(ax, -.6, -2.55, "VOLTA 3", VEL, size=16, ha="center")
coluna(ax, [([("Q", WH), ("=2\\pi\\times", WH), ("@ ENERGIA GUARDADA", WH)], 2.5),
            ([("\\div", WH), ("@ ENERGIA PERDIDA POR CICLO", HEAT)], 1.75),
            ([("E", WH), ("=\\frac{1}{2}", WH), ("k", KM), ("A^2", X)], 1.0),
            ([("@PERDA = ", HEAT), (PM, CIA), ("\\cdot", WH), ("T", VEL), ("=\\frac{1}{2}", WH), ("b", HEAT), ("\\omega_0^2", VEL), ("A^2", X), ("\\cdot 2\\pi/", WH), ("\\omega_0", VEL)], .25),
            ([("=\\pi", WH), ("b", HEAT), ("\\omega_0", VEL), ("A^2", X)], -.5),
            ([("@ÁGUA: ", AGUA), ("E", WH), ("=\\frac{1}{2}\\cdot 20\\cdot 0{,}158^2=0{,}25\\;\\mathrm{J}", WH)], -1.25),
            ([("@ÁGUA: PERDA = ", HEAT), ("0{,}20\\;\\mathrm{W}", CIA), ("\\cdot", WH), ("0{,}99\\;\\mathrm{s}", VEL), ("=0{,}20\\;\\mathrm{J}", HEAT)], -2.0)], size=25)
salvar(fig, "15_B3-1_definicao_Q.jpg")

# ══════════ 16 B3-2 ══════════
fig, ax = tela("A CONTA DO Q")
for piso, b, liq, nm, q in ((1.0, BA, AGUA, "ÁGUA", "Q = 7,9"), (-2.0, BR, AR, "AR", "Q = 31,6")):
    A_ = Aw(w0_, b, .005); bancada(ax, piso=piso, xb=A_ / U_ * .6, xs=.005 / U_ * np.cos(.93 + np.pi / 2), liq=liq, liq_a=.35 if liq == AGUA else .22)
    T(ax, -1.5, piso + 1.0, nm, liq, size=16, ha="center")
    T(ax, -4.0, piso + 1.35, q, WH, size=20, ha="center", z=8); moldura(ax, -4.9, piso + 1.07, -3.1, piso + 1.63, cor=TURQ)
coluna(ax, [([("Q", WH), ("=2\\pi\\cdot\\frac{1}{2}", WH), ("k", KM), ("A^2", X), ("/\\,(\\pi", WH), ("b", HEAT), ("\\omega_0", VEL), ("A^2", X), (")", WH)], 2.5),
            ([("Q", WH), ("=", WH), ("k", KM), ("/\\,(", WH), ("b", HEAT), ("\\omega_0", VEL), (")", WH)], 1.75),
            ([("k", KM), ("=", WH), ("m", MAS), ("\\omega_0^2", VEL), ("\\;\\Rightarrow\\;", WH), ("Q", WH), ("=", WH), ("m", MAS), ("\\omega_0", VEL), ("/", WH), ("b", HEAT)], 1.0),
            ([("Q", WH), ("=", WH), ("\\sqrt{km}", WH), ("/", WH), ("b", HEAT)], .25),
            ([("@ÁGUA: ", AGUA), ("Q=\\sqrt{20\\cdot 0{,}50}/0{,}40=\\sqrt{10}/0{,}40=7{,}9", WH)], -.5),
            ([("@AR: ", AR), ("Q=\\sqrt{10}/0{,}10=31{,}6", WH)], -1.25)], size=25)
moldura(ax, .45, -.2, 2.9, .7, cor=TURQ)
salvar(fig, "16_B3-2_conta_Q.jpg")

# ══════════ 17–18 B3-3 ══════════
def mini(ax, cx, cy, tipo):
    ax.add_patch(Rectangle((cx - .5, cy - .5), 1, 1, fill=False, ec=DIM, lw=1.2, zorder=6))
    ww = np.linspace(.3 * w0_, 1.7 * w0_, 200); xx = cx - .45 + (ww - .3 * w0_) / (1.4 * w0_) * .9
    if tipo == "A": yy = Aw(ww, BA); ax.plot(xx, cy - .4 + yy / yy.max() * .75, color=X, lw=1.4, zorder=7)
    else: yy = Pm(ww, BA); ax.plot(xx, cy - .4 + yy / yy.max() * .75, color=CIA, lw=1.4, zorder=7)
    T(ax, cx, cy + .65, {"A": "ALTURA", "P": "LARGURA"}[tipo], GEO, size=11, ha="center", bold=False)
def rotulo_cara(ax, x, y, txt):
    T(ax, x, y, txt, WH, size=20, ha="center"); T(ax, x, y - .55, "Q", WH, size=22, ha="center"); moldura(ax, x - .35, y - .85, x + .35, y - .25, cor=TURQ)
fig, ax = tela("AS TRÊS CARAS DO Q")
ox, oy = -6, -3; ws = np.linspace(.02, 2 * w0_, 900); sx = 2.5 / w0_; sy = 5 / 16
painel(ax, ox, oy, 5.6, 5.0, rx=(W, VEL), ry=("A", X), neg=False)
traco(ax, ox, oy, ws, Aw(ws, BA) * 100, sx, sy, X, lw=3)
for v, s_ in ((2.0, "A(0) = 2 cm"), (15.81, "A(ω₀) = 15,8 cm")):
    tracejado(ax, ox, oy + v * sy, ox + (0 if v < 3 else 2.5), oy + v * sy, cor=X, lw=1.1)
T(ax, ox + .2, oy + 2 * sy + .5, "A(0) = 2 cm", X, size=15, bold=False) ; T(ax, ox + 2.75, oy + 15.81 * sy, "A(ω₀) = 15,8 cm", X, size=15, bold=False)
M(ax, ox + 2.5, oy - .5, [(W0, VEL)], size=18, ha="center")
rotulo_cara(ax, -1.2, .4, "ALTURA")
coluna(ax, [([("Q", WH), ("=", WH), ("A(\\omega_0)/A(0)", X), ("=(", WH), ("F_0", FC), ("/", WH), ("b", HEAT), ("\\omega_0", VEL), (")\\,/\\,(", WH), ("F_0", FC), ("/", WH), ("k", KM), (")", WH)], 2.5),
            ([("=", WH), ("k", KM), ("/\\,(", WH), ("b", HEAT), ("\\omega_0", VEL), (")", WH)], 1.75),
            ([("@ÁGUA: ", AGUA), ("15{,}8\\;\\mathrm{cm}\\,/\\,2\\;\\mathrm{cm}=7{,}9", X)], 1.0)], size=25)
slot(ax, [0, 1])
salvar(fig, "17_B3-3_cara_altura.jpg")

fig, ax = tela("AS TRÊS CARAS DO Q")
mini(ax, -7.0, -3.0, "A"); mini(ax, -7.0, -1.0, "P")
n = np.linspace(0, 36, 6000); sx = .15
for oy, b, cor, nm in ((1.0, BA, AGUA, "ÁGUA  Q = 7,9"), (-2.0, BR, AR, "AR  Q = 31,6")):
    Q = m_ * w0_ / b; env = np.exp(-np.pi * n / Q)
    painel(ax, -6, oy, 5.7, 1.15, rx=None, ry=None)
    traco(ax, -6, oy, n, env * np.cos(2 * np.pi * n), sx, 1.05, cor, lw=1.4)
    traco(ax, -6, oy, n, env, sx, 1.05, WH, lw=1.0, ls=(0, (4, 3)), alpha=.8)
    xq = -6 + Q * sx; tracejado(ax, xq, oy - 1.1, xq, oy + 1.1, cor=VEL, lw=1.4)
    T(ax, xq + .1, oy + .35, "4 %", WH, size=14, bold=False) ; T(ax, -5.9, oy + 1.3, nm, cor, size=15)
T(ax, -.2, -2.35, "IDAS E VOLTAS", WH, size=13, ha="right", bold=False)
rotulo_cara(ax, -1.0, 2.75, "TEMPO")
coluna(ax, [([("Q", WH), ("=", WH), ("A(\\omega_0)/A(0)", X), ("=(", WH), ("F_0", FC), ("/", WH), ("b", HEAT), ("\\omega_0", VEL), (")\\,/\\,(", WH), ("F_0", FC), ("/", WH), ("k", KM), (")", WH)], 2.5),
            ([("=", WH), ("k", KM), ("/\\,(", WH), ("b", HEAT), ("\\omega_0", VEL), (")", WH)], 1.75),
            ([("@ÁGUA: ", AGUA), ("15{,}8\\;\\mathrm{cm}\\,/\\,2\\;\\mathrm{cm}=7{,}9", X)], 1.0),
            ([("Q", WH), ("=", WH), ("\\omega_0", VEL), ("/", WH), (DW, VEL), ("=", WH), ("\\omega_0", VEL), ("/\\,(", WH), ("b", HEAT), ("/", WH), ("m", MAS), (")=", WH), ("m", MAS), ("\\omega_0", VEL), ("/", WH), ("b", HEAT)], .25),
            ([("@ÁGUA: ", AGUA), ("6{,}32/0{,}80=7{,}9", VEL)], -.5),
            ([("\\gamma", HEAT), ("\\cdot", WH), ("Q", WH), ("T_0", VEL), ("=(", WH), ("\\omega_0", VEL), ("/2", WH), ("Q", WH), (")\\cdot(", WH), ("Q", WH), ("\\cdot 2\\pi/", WH), ("\\omega_0", VEL), (")=\\pi", WH)], -1.25),
            ([("@EM Q IDAS E VOLTAS: AMPLITUDE ", WH), ("\\times e^{-\\pi}\\approx 4\\,\\%", HEAT)], -2.0)], size=25)
slot(ax, [0, 1])
salvar(fig, "18_B3-3_cara_tempo.jpg")

# ══════════ 19 B3-4 ══════════
fig, ax = tela("QUANDO APROPRIADO")
selo_em(ax)
cols = (-7.2, -5.5, -3.4, -1.5); hdr = ("Q", "PERDA NO 1º CICLO", "2π / Q", "ω PICO / ω₀")
for x0, h in zip(cols, hdr): T(ax, x0, 2.15, h, GEO, size=14, ha="center")
ax.plot([-7.7, -.5], [1.9, 1.9], color=DIM, lw=1)
rows = (("100", "6,1 %", "6,3 %", "1,000"), ("31,6", "18 %", "20 %", "1,000"), ("7,9", "55 %", "79 %", "0,996"), ("1", "100 %", "628 %", "0,71"))
for i, r in enumerate(rows):
    y = 1.45 - .6 * i
    for x0, c in zip(cols, r): T(ax, x0, y, c, WH, size=19, ha="center", bold=False)
moldura(ax, -7.75, 1.45 - 1.2 - .25, -.45, 1.45 - 1.2 + .25, cor=TURQ)
lq = lambda q: -7 + (np.log10(q) - np.log10(.3)) / (2 - np.log10(.3)) * 6
ax.plot([-7, -1], [-2.0, -2.0], color=DIM, lw=1.6)
ax.add_patch(Rectangle((lq(10), -2.08), lq(100) - lq(10), .16, fc=TURQ, alpha=.55, ec="none", zorder=4))
T(ax, (lq(10) + lq(100)) / 2, -1.6, "Q GRANDE: TUDO BATE", TURQ, size=13, ha="center")
for q, nm, cor, up in ((.5, "½ CRÍTICO", WH, False), (.707, "0,71 SEM PICO", WH, True), (7.9, "ÁGUA 7,9", AGUA, False), (31.6, "AR 31,6", AR, False)):
    ax.plot([lq(q)] * 2, [-2.15, -1.85], color=cor, lw=2, zorder=5)
    T(ax, lq(q), -1.6 if up else -2.45, nm, cor, size=13, ha="center", bold=False)
for q in (1, 10, 100): T(ax, lq(q), -2.85, str(q), DIM, size=12, ha="center", bold=False)
T(ax, -4, -3.3, "RÉGUA DE Q (ESCALA LOG)", GEO, size=12, ha="center", bold=False)
coluna(ax, [([("\\gamma", HEAT), ("/", WH), ("\\omega_0", VEL), ("=(", WH), ("b", HEAT), ("/2", WH), ("m", MAS), (")/", WH), ("\\omega_0", VEL), ("=1/(2", WH), ("Q", WH), (")", WH)], 2.25),
            ([("\\omega_d", VEL), ("=", WH), ("\\omega_0", VEL), ("\\sqrt{1-1/4Q^2}", WH)], 1.5),
            ([("\\omega_{\\mathrm{pico}}", VEL), ("=", WH), ("\\omega_0", VEL), ("\\sqrt{1-1/2Q^2}", WH)], .75),
            ([("@CRÍTICO: Q = ½ · SEM PICO: Q ≤ 1/√2 ≈ 0,71", WH)], 0),
            ([("@LARGURA: ", WH), (DW, VEL), ("=", WH), ("\\omega_0", VEL), ("/", WH), ("Q", WH), ("@  VALE SEMPRE", TURQ)], -.75)], size=25)
salvar(fig, "19_B3-4_quando_apropriado.jpg")

# ══════════ 20 B4-1 ══════════
fig, ax = tela("PERTO DO PICO, A MESMA FORMA")
oy = -2; sxl = 5.0
painel(ax, -7, oy, 6.4, 3.6, rx=None, ry=(PM, CIA), neg=False) ; M(ax, -.45, oy - .12, [("\\omega-\\omega_0", VEL)], size=20)
dws = np.linspace(-.6, .6, 1200); Pe = Pm(w0_ + dws, BR); Pe /= Pm(w0_, BR); g = BR / (2 * m_); Lz = g ** 2 / (dws ** 2 + g ** 2)
ax.plot(-4 + dws * sxl, oy + Pe * 3, color=CIA, lw=3.4, zorder=4) ; ax.plot(-4 + dws * sxl, oy + Lz * 3, color=WH, lw=1.8, ls=(0, (5, 3)), zorder=5)
tracejado(ax, -4, oy, -4, oy + 3.2, cor=VEL, lw=1.1, alpha=.6)
for x0, s_ in ((-7, "−0,6"), (-4, "0"), (-1, "+0,6")): T(ax, x0, oy - .35, s_, DIM, size=13, ha="center", bold=False)
for sg in (-1, 1): tracejado(ax, -4 + sg * g * sxl, oy, -4 + sg * g * sxl, oy + 1.5, cor=VEL, lw=1.3)
T(ax, -2.6, 1.5, "AR · Q = 31,6", AR, size=15) ; T(ax, -2.6, 1.1, "EXATA", CIA, size=14) ; T(ax, -2.6, .7, "LORENTZIANA", WH, size=14, bold=False)
T(ax, -4, -3.2, "ERRO NA MEIA POTÊNCIA: AR 0,8 % · ÁGUA 3,2 %", GEO, size=14, ha="center", bold=False)
coluna(ax, [([("k", KM), ("/\\omega", VEL), ("-", WH), ("m", MAS), ("\\omega", VEL), ("=", WH), ("m", MAS), ("(\\omega_0^2-\\omega^2)/\\omega", VEL)], 2.5),
            ([("=", WH), ("m", MAS), ("(\\omega_0-\\omega)(\\omega_0+\\omega)/\\omega", VEL)], 1.75),
            ([("\\omega\\approx\\omega_0:\\;\\approx 2", VEL), ("m", MAS), ("(\\omega_0-\\omega)", VEL)], 1.0),
            ([(PM, CIA), ("\\approx", WH), ("P_{\\mathrm{máx}}", CIA), ("\\cdot(", WH), ("b", HEAT), ("/2", WH), ("m", MAS), (")^2/[(\\omega-\\omega_0)^2+(", WH), ("b", HEAT), ("/2", WH), ("m", MAS), (")^2]", WH)], .25),
            ([("@MEIA POTÊNCIA: ", WH), ("\\omega_0\\pm", VEL), ("b", HEAT), ("/2", WH), ("m", MAS)], -.5)], size=25)
salvar(fig, "20_B4-1_lorentziana.jpg")

# ══════════ 21–23 B4-2 cordilheira (Three.js) ══════════
def proj(X, Y, Z, az, el):
    x1 = X * np.cos(az) + Z * np.sin(az); z1 = -X * np.sin(az) + Z * np.cos(az)
    return x1, Y * np.cos(el) + z1 * np.sin(el), z1 * np.cos(el) - Y * np.sin(el)
PTOP = .25   # teto da régua 3D = 0,25 W (o mesmo do painel 2D); picos com b < 0,32 kg/s ficam cortados no teto
def mundo(wr, b): return (wr - 1) * 7.5, np.minimum(Pm(wr * w0_, b), PTOP) / PTOP * 3, (b - .1) / 1.9 * 4
def cordilheira(ax, az, el, cx, cy, s, topo_=False):
    wr = np.linspace(.6, 1.4, 81); bb = np.linspace(.1, 2.0, 39); WR, BB = np.meshgrid(wr, bb)
    Xw, Yw, Zw = mundo(WR, BB); u, v, d = proj(Xw, Yw, Zw, az, el); u = cx + s * u; v = cy + s * v
    polys, dep, hh = [], [], []
    for i in range(len(bb) - 1):
        for j in range(len(wr) - 1):
            idx = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
            polys.append([(u[a], v[a]) for a in idx]); dep.append(np.mean([d[a] for a in idx])); hh.append(np.mean([Yw[a] for a in idx]))
    o = np.argsort(dep)[::-1]; polys = [polys[k] for k in o]; hh = np.array(hh)[o]
    if topo_:
        fc = [(53 / 255, 217 / 255, 1, .08 + .55 * h / 3) for h in hh]
        ax.add_collection(PolyCollection(polys, facecolors=fc, edgecolors=(53 / 255, 217 / 255, 1, .18), linewidths=.3, zorder=3))
    else:
        ax.add_collection(PolyCollection(polys, facecolors=(53 / 255, 217 / 255, 1, .22), edgecolors=(53 / 255, 217 / 255, 1, .45), linewidths=.35, zorder=3))
    bl = np.linspace(.1, 2.0, 200); r = np.sqrt(bl ** 2 + 4 * m_ * k_)
    for wv in ((-bl + r) / (2 * m_), (bl + r) / (2 * m_)):
        Xh, _, Zh = mundo(wv / w0_, bl); ph_ = Pm(w0_, bl) / 2; Yh = np.where(ph_ <= PTOP, ph_ / PTOP * 3, np.nan)
        a_, b_, _ = proj(Xh, Yh, Zh, az, el); ax.plot(cx + s * a_, cy + s * b_, color=VEL, lw=2.6, zorder=6)
    Xc, Yc, Zc = mundo(np.ones_like(bl), bl); a_, b_, _ = proj(Xc, Yc, Zc, az, el); ax.plot(cx + s * a_, cy + s * b_, color=WH, lw=1.3, zorder=6)
    for P0, P1, lab in (((-3, 0, 0), (3.4, 0, 0), "\\omega/\\omega_0"), ((-3, 0, 0), (-3, 0, 4.4), "b"), ((-3, 0, 0), (-3, 3.4, 0), PM)):
        a0, b0, _ = proj(*map(np.float64, P0), az, el); a1, b1, _ = proj(*map(np.float64, P1), az, el)
        if np.hypot(a1 - a0, b1 - b0) < .3: continue
        ax.plot([cx + s * a0, cx + s * a1], [cy + s * b0, cy + s * b1], color=DIM, lw=1.4, zorder=5)
        M(ax, cx + s * a1 + .1, cy + s * b1 + .05, [(lab, VEL if lab != PM else CIA)], size=18)
    return lambda X, Y, Z: tuple(c + s * q for c, q in zip((cx, cy), proj(np.float64(X), np.float64(Y), np.float64(Z), az, el)[:2]))
B42 = [([("\\omega_\\pm", VEL), ("=\\sqrt{\\omega_0^2+(b/2m)^2}", WH), ("\\pm", WH), ("b", HEAT), ("/2", WH), ("m", MAS)], 2.5),
       ([("\\omega_+-\\omega_-", VEL), ("=", WH), ("b", HEAT), ("/", WH), ("m", MAS)], 1.75)]
fig, ax = tela("A CORDILHEIRA DA RESSONÂNCIA")
cordilheira(ax, 0, .35, -3.6, -2.9, 1.0)
T(ax, -6.8, 3.05, "DE FRENTE", GEO, size=15) ; T(ax, -1.2, -.4, "b PEQUENO: ALTO E FINO", CIA, size=13, ha="center", bold=False)
coluna(ax, B42[:1], size=25)
salvar(fig, "21_B4-2_frente.jpg")
fig, ax = tela("A CORDILHEIRA DA RESSONÂNCIA")
cordilheira(ax, np.pi / 2, .3, -6.3, -2.4, 1.15)
T(ax, -6.8, 3.05, "DE LADO", GEO, size=15) ; T(ax, -3.2, 1.0, "CRISTA ∝ 1/b", WH, size=15, bold=False)
coluna(ax, B42[:1], size=25)
salvar(fig, "22_B4-2_lado.jpg")
fig, ax = tela("A CORDILHEIRA DA RESSONÂNCIA")
P = cordilheira(ax, 0, np.pi / 2 - 1e-6, -3.6, -2.6, 1.0, topo_=True)
for bq in (1.5, .6):
    a_, c_ = wpm(bq); (x0, y0), (x1, y1) = P(mundo(a_ / w0_, bq)[0], 0, mundo(1, bq)[2]), P(mundo(c_ / w0_, bq)[0], 0, mundo(1, bq)[2])
    ax.annotate("", xy=(x1, y0), xytext=(x0, y0), arrowprops=dict(arrowstyle="<->", color=WH, lw=1.6), zorder=8)
    M(ax, x1 + .25, y0 - .12, [("\\Delta\\omega=", VEL), (f"{bq / m_:.1f}".replace(".", "{,}"), VEL), ("\\;\\mathrm{rad/s}", VEL)], size=15, z=9)
T(ax, -6.8, 3.05, "DE CIMA", GEO, size=15)
coluna(ax, B42, size=25)
moldura(ax, .45, 1.3, 3.6, 2.15)
salvar(fig, "23_B4-2_de_cima.jpg")

# ══════════ 24 B4-3 ══════════
fig, ax = tela("RÁDIO: SELETIVIDADE")
f = np.linspace(900, 1100, 2000); fx = lambda q: -7 + (q - 900) * .03
ax.plot([-7, -1], [0, 0], color=DIM, lw=1.6, zorder=3)
for st in range(900, 1101, 10): ax.plot([fx(st)] * 2, [-.12, .12], color=TURQ, lw=1.6, zorder=4)
for st, s_ in ((900, "900"), (1000, "1.000"), (1100, "1.100 kHz")): T(ax, fx(st), -.45, s_, DIM, size=13, ha="center", bold=False)
for Q, cor, lw, al in ((50, CIA, 2.0, .55), (200, CIA, 3.2, 1)):
    P = 1 / (1 + Q ** 2 * (f / 1000 - 1000 / f) ** 2); ax.plot(fx(f), 2.4 * P, color=cor, lw=lw, alpha=al, zorder=5)
    for nb in (990, 1010):
        pv = 1 / (1 + Q ** 2 * (nb / 1000 - 1000 / nb) ** 2); ax.add_patch(Circle((fx(nb), 2.4 * pv), .07, color=WH, zorder=6))
T(ax, fx(1018), 1.35, "Q = 50: VIZINHAS COM 50 %", CIA, size=14, alpha=.8, bold=False) ; T(ax, fx(1006), 2.3, "Q = 200: VIZINHAS COM 6 %", CIA, size=14)
for cx, a_, b_ in ((-6.0, "m", "L"), (-4.0, "b", "R"), (-2.0, "k", "1/C")):
    M(ax, cx - .5, -1.75, [(a_, {"m": MAS, "b": HEAT, "k": KM}[a_])], size=24, ha="center"); seta(ax, cx - .2, -1.65, .5, 0, WH, lw=1.4, hw=.12, hl=.18)
    M(ax, cx + .65, -1.75, [(b_, WH)], size=24, ha="center")
yb = -2.85
xs_ = np.linspace(-6.7, -5.3, 200); ax.plot(xs_, yb + .18 * np.sin((xs_ + 6.7) / 1.4 * 2 * np.pi * 4), color=WH, lw=1.8)            # bobina
zz = np.array([[-4.7, 0], [-4.55, .18], [-4.35, -.18], [-4.15, .18], [-3.95, -.18], [-3.75, .18], [-3.6, 0]]); ax.plot(zz[:, 0] - .1, yb + zz[:, 1], color=WH, lw=1.8)  # resistor
ax.plot([-2.75, -2.1], [yb, yb], color=WH, lw=1.8); ax.plot([-1.9, -1.25], [yb, yb], color=WH, lw=1.8)
for x0 in (-2.1, -1.9): ax.plot([x0, x0], [yb - .25, yb + .25], color=WH, lw=2.2)                                             # capacitor
coluna(ax, [([("Q", WH), ("=", WH), ("f_0/\\Delta f", VEL)], 2.5),
            ([("@AM: ", WH), ("1.000\\;\\mathrm{kHz}/10\\;\\mathrm{kHz}\\;\\Rightarrow\\;Q\\gtrsim 100", WH)], 1.75),
            ([("m", MAS), ("\\to L\\;\\cdot\\;", WH), ("b", HEAT), ("\\to R\\;\\cdot\\;", WH), ("k", KM), ("\\to 1/C", WH)], 1.0),
            ([("Q", WH), ("=", WH), ("\\sqrt{km}", WH), ("/", WH), ("b", HEAT), ("\\;\\to\\;Q=(1/R)\\sqrt{L/C}", WH)], .25)], size=25)
slot(ax, [0, 1, 2])
salvar(fig, "24_B4-3_radio.jpg")

# ══════════ 25 B4-4 ══════════
fig, ax = tela("O PREÇO DA SELETIVIDADE")
selo_em(ax)
lg = lambda q, x0: x0 + .2 + (np.log10(q) + 1) / 6 * 2.1     # régua 0,1 a 100.000
fichas = ((-7.85, "SUSPENSÃO", "Q ≈ ½", .5, "sus"), (-5.15, "BANCADA COM ÁGUA", "Q = 7,9", 7.9, "ban"), (-2.45, "QUARTZO 32.768 Hz", "Q ~ DEZENAS DE MILHARES", 3e4, "qz"))
for x0, nm, qt, q, tp in fichas:
    ax.add_patch(FancyBboxPatch((x0, -2.35), 2.5, 4.55, boxstyle="round,pad=0,rounding_size=.12", fc="#081A22", ec=GEO, lw=1.4, zorder=3, alpha=.9))
    cx = x0 + 1.25; T(ax, cx, 1.9, nm, WH, size=13, ha="center", z=6)
    if tp == "sus":
        ax.add_patch(Circle((cx, .65), .38, fill=False, ec=STEEL, lw=2.4, zorder=6)); mola(ax, cx, cx, 1.05, n=5, amp=.1, vertical=True) if False else None
        ax.plot([cx] * 2, [1.03, 1.5], color=STEEL, lw=2, zorder=6); ax.add_patch(Rectangle((cx - .5, 1.5), 1.0, .12, color=STEEL, zorder=6))
    elif tp == "ban":
        ax.add_patch(FancyBboxPatch((cx - .3, .45), .6, .6, boxstyle="round,pad=0,rounding_size=.04", fc=BLOCO, ec=MAS, lw=2, zorder=6)); mola(ax, cx - 1.0, cx - .3, .75, n=5, amp=.1, lw=1.6)
        ax.add_patch(Rectangle((cx + .3, .62), .7, .26, fc=AGUA, alpha=.35, zorder=5))
    else:
        for dx in (-.18, .18): ax.add_patch(Rectangle((cx + dx - .07, .6), .14, .9, color=GEO, zorder=6))
        ax.add_patch(Rectangle((cx - .25, .45), .5, .15, color=GEO, zorder=6)); ax.plot([cx] * 2, [.2, .45], color=GEO, lw=3, zorder=6)
    T(ax, cx, -.05, qt, WH, size=12 if tp == "qz" else 15, ha="center", z=6, bold=tp != "qz")
    ax.plot([x0 + .2, x0 + 2.3], [-.5, -.5], color=DIM, lw=1.3, zorder=6)
    for e in range(-1, 6, 2): ax.plot([lg(10 ** e, x0)] * 2, [-.57, -.43], color=DIM, lw=1, zorder=6)
    ax.plot([lg(q, x0)] * 2, [-.65, -.35], color=TURQ, lw=2.6, zorder=7)
    tt = np.linspace(0, 1, 600); ax.plot([x0 + .2, x0 + 2.3], [-1.55] * 2, color=DIM, lw=1, zorder=6)
    if tp == "sus": yy = (1 + 12 * tt) * np.exp(-12 * tt)
    elif tp == "ban": yy = np.exp(-np.pi * 8 * tt / 7.9) * np.cos(2 * np.pi * 8 * tt)
    else: yy = np.cos(2 * np.pi * 40 * tt)
    ax.plot(x0 + .2 + 2.1 * tt, -1.55 + .45 * yy, color=X, lw=1.2 if tp == "qz" else 1.8, zorder=7)
T(ax, -7.65, -.82, "0,1", DIM, size=10, bold=False) ; T(ax, -5.55, -.82, "10⁵", DIM, size=10, ha="right", bold=False)
T(ax, -1.2, -2.15, "TOCA POR MILHARES DE VOLTAS", GEO, size=10, ha="center", bold=False) ; T(ax, -6.6, -2.15, "VOLTA DE UMA VEZ", GEO, size=10, ha="center", bold=False)
T(ax, 0, -3.0, "PICO FINO ⇔ DEMORA PARA RESPONDER E PARA PARAR", WH, size=22, ha="center")
coluna(ax, [([(DW, VEL), ("\\cdot", WH), ("\\tau_E", VEL), ("=1", WH)], 2.25),
            ([("@QUARTZO: 32.768 Hz = ", WH), ("2^{15}", WH)], 1.5),
            ([("@SUSPENSÃO: ", WH), ("Q\\approx 1/2", WH)], .75)], size=25)
salvar(fig, "25_B4-4_preco_seletividade.jpg")

# ══════════ 26 S1 ══════════
fig, ax = tela("SÍNTESE")
for piso, b, liq, nm, q in ((2.0, BA, AGUA, "ÁGUA", "Q = 7,9"), (0.0, BR, AR, "AR", "Q = 31,6")):
    bancada(ax, ox=-2.5, piso=piso, s=.5, xb=.6, xs=.02, liq=liq, liq_a=.35 if liq == AGUA else .22)
    T(ax, -1.2, piso + .4, q, WH, size=17, ha="center", z=8); moldura(ax, -2.0, piso + .14, -.4, piso + .66, cor=TURQ)
    T(ax, -3.25, piso + .62, nm, liq, size=12, ha="center", bold=False)
eixoZ(ax, -3.0, 2.3, ry=None, lbls=False) ; M(ax, -6.3, -.95, [(PM, CIA)], size=20)
curvaZ(ax, BA, -3.0, 1, CIA, norm=2.0); curvaZ(ax, BR, -3.0, 1, AR, norm=2.0, lw=2.2)
for wv in wpm(BA): tracejado(ax, zx(wv), -2.0, zx(wv), -3.0, cor=VEL, lw=1.2)
chave_baixo(ax, zx(wpm(BA)[0]), zx(wpm(BA)[1]), -3.15, VEL, [], size=16) ; M(ax, zx(wpm(BA)[1]) + .3, -3.45, [(DW, VEL)], size=18)
coluna(ax, [([("\\langle F\\,v\\rangle", CIA), ("=", WH), ("\\langle b\\,v^2\\rangle", HEAT), ("=\\frac{1}{2}", WH), ("b", HEAT), ("\\omega^2", VEL), ("A^2", X)], 2.5),
            ([(DW, VEL), ("=", WH), ("b", HEAT), ("/", WH), ("m", MAS), ("\\quad", WH), (DW, VEL), ("\\cdot", WH), ("\\tau_E", VEL), ("=1", WH)], 1.75),
            ([("Q", WH), ("=", WH), ("m", MAS), ("\\omega_0", VEL), ("/", WH), ("b", HEAT), ("=", WH), ("A(\\omega_0)/A(0)", X), ("=", WH), ("\\omega_0", VEL), ("/", WH), (DW, VEL)], 1.0)], size=25)
moldura(ax, .45, .6, 6.2, 1.4, cor=TURQ)
salvar(fig, "26_S1_sintese.jpg")

# ══════════ 27 S2 prévia ══════════
fig, ax = tela(None)
for dx in (-.32, .32): ax.add_patch(FancyBboxPatch((-5 + dx - .11, -.2), .22, 2.4, boxstyle="round,pad=0,rounding_size=.08", color=GEO, zorder=5))
ax.add_patch(Rectangle((-5.43, -.35), .86, .25, color=GEO, zorder=5)); ax.plot([-5, -5], [-1.4, -.35], color=GEO, lw=5, zorder=5)
for r in (.5, .8, 1.1): ax.add_patch(Arc((-5, 2.2), 2 * r, 2 * r, theta1=30, theta2=150, color=WH, lw=1.2, alpha=.5))
T(ax, -5, -1.85, "440 Hz · Q = 1.000", WH, size=20, ha="center")
painel(ax, -2, -1, 6.4, 1.5, rx=("t", WH), ry=None)
tt = np.linspace(0, 6, 3000); traco(ax, -2, -1, tt, 1.3 * np.exp(-tt / 3) * np.cos(2 * np.pi * 7 * tt), 1, 1, X, lw=1.3)
traco(ax, -2, -1, tt, 1.3 * np.exp(-tt / 3), 1, 1, WH, lw=1.2, ls=(0, (4, 3)))
T(ax, 0, 2.6, "QUANTAS IDAS E VOLTAS ATÉ A ENERGIA CAIR A 37 %?", WH, size=26, ha="center")
T(ax, 0, 2.0, "E EM QUANTO TEMPO?", WH, size=26, ha="center")
T(ax, 0, -3.0, "RESPONDA NOS COMENTÁRIOS", TURQ, size=22, ha="center")
salvar(fig, "27_S2_desafio.jpg")

# ── folha de contato ──
fs = sorted(f for f in OUT.glob("[0-9][0-9]_*.jpg") if not f.name.startswith("00_"))
if fs and not SO:
    th = [Image.open(f).resize((480, 270)) for f in fs]; cols = 4; rows = (len(th) + cols - 1) // cols
    folha = Image.new("RGB", (cols * 480, rows * 270), "#05121A")
    for i, im in enumerate(th): folha.paste(im, ((i % cols) * 480, (i // cols) * 270))
    folha.save(OUT / "00_folha_contato_v1.jpg", quality=90) ; print("ok folha")
