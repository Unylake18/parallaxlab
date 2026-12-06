"""Quadros-alvo v1.1 do yt_0082 · FÍSICA II · EP. 10 · Dois osciladores acoplados e modos normais.
Amostra em matplotlib (posição, tamanho, cor) em unidades do Manim (1 u = 120 px, origem no centro).
Tudo 2D (Manim): bancada do módulo, painéis, plano de configuração. Curvas pelas fórmulas exatas da verificação
(sympy + scipy 48/48) e, onde não há fórmula fechada (B1-4 depois da trava, prévia do S2), pela EDO integrada.
Uso: python3 qa23t1.py <pasta_saida> [prefixo ...]"""
import sys, re
from pathlib import Path
from scipy.integrate import solve_ivp
exec(open(Path(__file__).resolve().parent / "base23.py").read())
HEAT = "#FF5A36"; CIA = "#35D9FF"; POT = "#EA63FF"
C = {"1": X1, "2": X2, "Q": X, "A": ACC, "K": KM, "M": MAS, "F": FC, "W": VEL, "P": ANG, "T": TURQ, "G": GEO, "D": DIM, "H": WH, "R": MOLD}


UNI = ["rad/s", "N/m", "cm", "kg", "Hz"]


def romano(tex):
    for u in UNI:
        tex = tex.replace("\\ " + u, "\\ \\mathrm{" + u + "}")
    tex = re.sub(r"\\ s(?![a-zA-Z])", r"\\ \\mathrm{s}", tex)
    return tex.replace("Ar_2", "\\mathrm{Ar}_2")


def P(s, base=WH):
    """mini-sintaxe: {c:tex} = tex na cor c; @TEXTO@ = palavra em Space Grotesk; « » = raiz com conteúdo colorido;
    resto = mathtext branco. Unidades (cm, kg, N/m, rad/s, Hz, s) e Ar₂ saem em romano."""
    out = []
    for tok in re.split(r"(\{[^{}:]+:(?:[^{}]|\{[^{}]*\})*\}|@[^@]*@|«|»)", s):
        if not tok:
            continue
        if tok == "«":
            out.append(("<R", base))
        elif tok == "»":
            out.append(("R>", base))
        elif tok.startswith("@"):
            out.append(("@" + tok[1:-1], base))
        elif tok.startswith("{") and ":" in tok:
            k, tex = tok[1:-1].split(":", 1)
            out.append((romano(tex), C[k]))
        elif tok.strip():
            out.append((romano(tok), base))
    return out


def coluna(ax, linhas, x=COLX, size=27):
    for s, y in linhas:
        M(ax, x, y - .12, P(s) if isinstance(s, str) else s, size=size)


def selo_em(ax, x=-4.0):
    selo(ax, x, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ, size=15)


# ── física ──
m_, k_, K_ = .50, 8.0, 12.0
w1, w2 = 4.0, 8.0
U_ = 12.0           # cm por unidade na bancada
SY = 1 / 4          # painéis: 1 u = 4 cm
ST = 2.0            # painéis: 1 u = 0,5 s


def edo(y0, T, kap=K_, trava=False, n=4000):
    def f(_, y):
        a1 = (-k_ * y[0] + kap * (y[1] - y[0])) / m_
        a2 = 0.0 if trava else (-k_ * y[1] - kap * (y[1] - y[0])) / m_
        return [y[2], y[3], a1, a2]
    t = np.linspace(0, T, n)
    r = solve_ivp(f, (0, T), y0, t_eval=t, rtol=1e-10, atol=1e-12)
    return t, r.y


def mola_h(ax, x0, x1, y, n=8, amp=.14, cor=STEEL, lw=2.6, z=3):
    mola(ax, x0, x1, y, n=n, amp=amp, cor=cor, lw=lw)


def bancada(ax, piso=1.0, d1=0.0, d2=0.0, rot=True, km=KM, meio_cor=None, meio_n=12, meio_lw=2.6, fraca=False,
            trava=False, pino=False, metades=False, ponto_media=False, eq=True, eq_lbl=False, s=1.0, ox=0.0):
    """Bancada do módulo 2.3: paredes com face em −7 e 0, blocos 0,8 u com equilíbrio em −5 e −2. d1, d2 em cm."""
    X_ = lambda x: ox + x * s
    Y_ = lambda y: piso + y * s
    ax.plot([X_(-7.0), X_(0.0)], [piso, piso], color=STEEL, lw=2.2 * s, zorder=3)
    for xw, sg in ((-7.0, -1), (0.0, 1)):
        ax.add_patch(Rectangle((X_(xw) if sg > 0 else X_(xw) - .3 * s, piso), .3 * s, 1.4 * s, color=STEEL, zorder=3))
    b1 = X_(-5 + d1 / U_); b2 = X_(-2 + d2 / U_); h = .4 * s
    yc = Y_(.4)
    mola_h(ax, X_(-7.0), b1 - h, yc, n=7, amp=.14 * s, lw=2.6 * s)
    mola_h(ax, b2 + h, X_(0.0), yc, n=7, amp=.14 * s, lw=2.6 * s)
    mc = meio_cor or STEEL
    if metades:
        xm = (b1 + h + b2 - h) / 2
        mola_h(ax, b1 + h, xm, yc, n=meio_n // 2, amp=.14 * s, cor=KM, lw=3.2 * s)
        mola_h(ax, xm, b2 - h, yc, n=meio_n // 2, amp=.14 * s, cor=KM, lw=3.2 * s)
    else:
        mola_h(ax, b1 + h, b2 - h, yc, n=(4 if fraca else meio_n), amp=(.10 if fraca else .14) * s, cor=mc,
               lw=(1.4 if fraca else meio_lw) * s)
    for bx in (b1, b2):
        ax.add_patch(FancyBboxPatch((bx - h, piso), .8 * s, .8 * s, boxstyle="round,pad=0,rounding_size=.05", fc=BLOCO, ec=MAS, lw=2.4 * s, zorder=5))
    if rot:
        M(ax, b1, Y_(.28), [("m", MAS)], size=22 * s, ha="center", z=7)
        M(ax, b2, Y_(.28), [("m", MAS)], size=22 * s, ha="center", z=7)
        M(ax, (X_(-7) + b1 - h) / 2, Y_(1.0), [("k", km)], size=22 * s, ha="center")
        M(ax, (b2 + h + X_(0)) / 2, Y_(1.0), [("k", km)], size=22 * s, ha="center")
        if not metades:
            M(ax, (b1 + b2) / 2, Y_(1.0), [("\\kappa", km)] if not fraca else P("{K:\\kappa}@ FRACA@"), size=22 * s, ha="center")
    if eq:
        for xe in (-5, -2):
            ax.plot([X_(xe)] * 2, [Y_(-.25), Y_(1.2)], color=WH, lw=1.1, ls=(0, (4, 4)), alpha=.6, zorder=2)
    if eq_lbl:
        M(ax, X_(-5), Y_(-.42), P("{1:x_1}=0"), size=18, ha="center")
        M(ax, X_(-2), Y_(-.42), P("{2:x_2}=0"), size=18, ha="center")
    if trava:
        for sg in (-1, 1):
            ax.add_patch(Rectangle((b2 + sg * .48 - .06, piso + .05), .12, .7, color="#AAB4C4", zorder=6))
        ax.plot([b2 - .48, b2 + .48], [Y_(.95)] * 2, color="#AAB4C4", lw=3, zorder=6)
        T(ax, b2, Y_(1.25), "TRAVA", GEO, size=14, ha="center")
    if pino:
        xm = (b1 + b2) / 2
        ax.plot([xm, xm], [Y_(-.2), Y_(1.15)], color=WH, lw=1.2, ls=(0, (3, 3)), zorder=6)
        ax.add_patch(Circle((xm, yc), .07, color=WH, zorder=8))
    if ponto_media:
        xm = X_(-3.5 + (d1 + d2) / 2 / U_)
        ax.plot([xm, xm], [Y_(1.3), Y_(1.55)], color=X, lw=1.2, zorder=6)
        ax.add_patch(Circle((xm, Y_(1.55)), .09, color=X, zorder=8))
    return b1, b2


def seta_x(ax, x0, dx, y, cor, lbl, size=19):
    if abs(dx) > .02:
        seta(ax, x0, y, dx, 0, cor, lw=2.6, hw=.22, hl=.42)
    M(ax, x0 + dx + (.12 if dx >= 0 else -.12), y - .1, P(lbl), size=size, ha="left" if dx >= 0 else "right")


def painel(ax, ox, oy, L, hy, rx="t", ry="{Q:x}", hneg=None, cor=DIM):
    ax.plot([ox, ox + L], [oy, oy], color=cor, lw=1.5, zorder=3)
    seta(ax, ox + L - .05, oy, .22, 0, cor, lw=1.5, hw=.16, hl=.3)
    ax.plot([ox, ox], [oy - (hneg if hneg is not None else hy), oy + hy], color=cor, lw=1.5, zorder=3)
    if rx:
        M(ax, ox + L + .35, oy - .12, P(rx), size=20, ha="center")
    if ry:
        M(ax, ox + .12, oy + hy + .1, P(ry), size=20)


def marca_y(ax, ox, oy, v, txt, sy=SY):
    ax.plot([ox - .08, ox + .08], [oy + v * sy] * 2, color=DIM, lw=1.3, zorder=3)
    T(ax, ox - .14, oy + v * sy, txt, DIM, size=13, ha="right", bold=False)


def traco(ax, ox, oy, t, x, cor, lw=2.6, ls="-", alpha=1, z=4, st=ST, sy=SY):
    ax.plot(ox + t * st, oy + x * sy, color=cor, lw=lw, ls=ls, alpha=alpha, zorder=z, solid_capstyle="round")


def cursor(ax, ox, oy, tc, h=1.6, st=ST):
    ax.plot([ox + tc * st] * 2, [oy - h, oy + h], color=VEL, lw=1.0, alpha=.7, zorder=3)


def painel_x(ax, t, x1, x2, tc=None, ox=-7, oy=-2, dash2=False, st=ST, rot=True):
    painel(ax, ox, oy, 6, 1.6, ry="{Q:x}")
    for v, s_ in ((4, "4 cm"), (-4, "−4")):
        marca_y(ax, ox, oy, v, s_)
    msk = t <= (tc if tc is not None else t[-1])
    traco(ax, ox, oy, t[msk], x1[msk], X1, lw=2.8, st=st)
    traco(ax, ox, oy, t[msk], x2[msk], X2, lw=2.2 if dash2 else 2.8, ls=(0, (5, 4)) if dash2 else "-", z=5, st=st)
    if tc is not None:
        cursor(ax, ox, oy, tc, st=st)
    if rot:
        for j, (cc, lab) in enumerate(((X1, "{1:x_1}"), (X2, "{2:x_2}"))):
            yy = oy + 1.3 - .4 * j
            ax.plot([ox + 6.45, ox + 6.8], [yy, yy], color=cc, lw=2.8); M(ax, ox + 6.9, yy - .1, P(lab), size=18)


def mini_em(ax, ok):
    """slot fixo no canto inferior direito: x de 4,3 a 7,5, topo em y = −2,3; ✓ numa coluna própria à esquerda."""
    x0, y0, w = 4.3, -2.3, 3.2
    linhas = [P("@UM BLOCO: @{W:T}=2\\pi«{M:m}/{K:k}»"), P("@T NÃO DEPENDE DA AMPLITUDE@"), P("@DOIS BLOCOS? NÃO APARECE@")]
    h = .42 + .36 * len(linhas)
    ax.add_patch(FancyBboxPatch((x0, y0 - h), w, h, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=GEO, lw=1.4, zorder=7, alpha=.95))
    T(ax, x0 + .15, y0 - .19, "ENSINO MÉDIO", GEO, size=11, z=8)
    oks = ok if isinstance(ok, (list, tuple)) else [ok]
    for i, parts in enumerate(linhas):
        yy = y0 - .52 - .36 * i
        if i in oks:
            T(ax, x0 + .2, yy, "✓", TURQ, size=14, ha="center", z=8)
        M(ax, x0 + .42, yy - .07, parts, size=13.5, z=8)


def plano(ax, cx, cy, R, esc_txt, marca_cm, ucm):
    ax.plot([cx - R, cx + R], [cy, cy], color=DIM, lw=1.5, zorder=3)
    seta(ax, cx + R - .05, cy, .22, 0, DIM, lw=1.5, hw=.16, hl=.3)
    ax.plot([cx, cx], [cy - R, cy + R], color=DIM, lw=1.5, zorder=3)
    seta(ax, cx, cy + R - .05, 0, .22, DIM, lw=1.5, hw=.16, hl=.3)
    M(ax, cx + R + .3, cy - .12, P("{1:x_1}"), size=20, ha="left")
    M(ax, cx + .12, cy + R + .2, P("{2:x_2}"), size=20)
    for v in marca_cm:
        u = v / ucm
        ax.plot([cx + u] * 2, [cy - .07, cy + .07], color=DIM, lw=1.2); ax.plot([cx - .07, cx + .07], [cy + u] * 2, color=DIM, lw=1.2)
        if v > 0:
            T(ax, cx + u, cy - .28, f"{v:g}", DIM, size=12, ha="center", bold=False)
    dd = R * .95
    ax.plot([cx - dd, cx + dd], [cy - dd, cy + dd], color=GEO, lw=1.1, ls=(0, (5, 5)), alpha=.7, zorder=2)
    ax.plot([cx - dd, cx + dd], [cy + dd, cy - dd], color=GEO, lw=1.1, ls=(0, (5, 5)), alpha=.7, zorder=2)
    T(ax, cx + R + .1, cy - .5, esc_txt, DIM, size=12, bold=False)


# ═════════════════════════ H1 ═════════════════════════
def h1(tempo):
    fig, ax = tela()
    tt = 2.9
    if tempo == 1:
        f1 = lambda t: 6 * np.cos(4 * t); f2 = f1; mostr = ("EM FASE", "1,57 s POR VOLTA"); lin = "JUNTOS: UM VAIVÉM PERFEITO"
    elif tempo == 2:
        f1 = lambda t: 6 * np.cos(8 * t); f2 = lambda t: -6 * np.cos(8 * t); mostr = ("EM ESPELHO", "0,785 s POR VOLTA"); lin = "EM ESPELHO: O RITMO DOBRA"
    else:
        f1 = lambda t: 4 * np.cos(4 * t) + 2 * np.cos(8 * t); f2 = lambda t: 4 * np.cos(4 * t) - 2 * np.cos(8 * t)
        mostr = ("UM JEITO QUALQUER", "6 cm E 2 cm"); lin = "UM JEITO QUALQUER: BAGUNÇA"; tt = 2.62
    t = np.linspace(0, 3, 1200)
    bancada(ax, 1.0, f1(tt), f2(tt), rot=False)
    painel_x(ax, t, f1(t), f2(t), tc=tt, dash2=(tempo == 1))
    ax.add_patch(FancyBboxPatch((3, 1), 3, 1.2, boxstyle="round,pad=0,rounding_size=.1", fc="#081A22", ec=GEO, lw=1.4, zorder=5))
    T(ax, 4.5, 1.85, mostr[0], WH, size=19, ha="center", z=7)
    if tempo == 3:
        M(ax, 4.5, 1.25, P("{1:6\\ cm}@ E @{2:2\\ cm}"), size=21, ha="center", z=7)
    else:
        T(ax, 4.5, 1.35, mostr[1], VEL, size=17, ha="center", z=7)
    T(ax, 3.5, -.8, lin, WH, size=22, ha="center")
    if tempo == 3:
        T(ax, 0, 3.05, "QUANTOS RITMOS ESSE SISTEMA TEM?", WH, size=26, ha="center")
    salvar(fig, {1: "01_H1_em_fase.jpg", 2: "02_H1_espelho.jpg", 3: "03_H1_bagunca_pergunta.jpg"}[tempo])


# ═════════════════════════ A1, R1 ═════════════════════════
def a1():
    fig, ax = tela("UM BLOCO VIRA DOIS")
    bancada(ax, 1.0, 0, 0, rot=True)
    t = np.linspace(0, 3, 900)
    painel(ax, -7, -2, 6, 1.6, ry="{Q:x}")
    traco(ax, -7, -2, t, 6 * np.cos(4 * t), X1, lw=2.8)
    coluna(ax, [("@UM BLOCO, UMA MOLA, UM RITMO: @{W:\\omega}=«{K:k}/{M:m}»", 1.0),
                ("@DOIS BLOCOS PRESOS: OSCILADORES ACOPLADOS@", .25)], size=24)
    salvar(fig, "04_A1_retomada.jpg")


def r1():
    fig, ax = tela()
    ax.add_patch(FancyBboxPatch((-4.6, -1.5), 9.2, 4.1, boxstyle="round,pad=0,rounding_size=.15", fc="#0A1E28", ec=GEO, lw=1.8, zorder=4))
    T(ax, 0, 2.15, "COMO VOCÊ VIU NO ENSINO MÉDIO", GEO, size=20, ha="center", z=6)
    ys = [1.3, .45, -.4]
    # ícones
    ax.add_patch(Rectangle((-4.1, 1.12), .35, .35, fc=BLOCO, ec=MAS, lw=1.6, zorder=6)); mola(ax, -4.4, -4.1, 1.3, n=3, amp=.06, lw=1.4)
    seta(ax, -4.45, .55, .45, 0, X1, lw=2); seta(ax, -4.45, .32, .22, 0, X1, lw=2)
    ax.add_patch(Circle((-3.65, .45), .2, fill=False, ec=VEL, lw=1.6, zorder=6))
    ax.plot([-3.65, -3.65], [.45, .6], color=VEL, lw=1.5, zorder=6); ax.plot([-3.65, -3.55], [.45, .45], color=VEL, lw=1.5, zorder=6)
    for xx in (-4.3, -3.95):
        ax.add_patch(Rectangle((xx, -.55), .25, .25, fc=BLOCO, ec=MAS, lw=1.4, zorder=6))
    T(ax, -3.5, -.42, "?", TURQ, size=18, z=7)
    linhas = [P("@UM BLOCO NUMA MOLA: @{W:T}=2\\pi«{M:m}/{K:k}»"), P("@O PERÍODO NÃO DEPENDE DA AMPLITUDE@"), P("@DOIS BLOCOS PRESOS UM NO OUTRO? NÃO APARECE@")]
    for parts, y in zip(linhas, ys):
        M(ax, -3.1, y - .12, parts, size=25, z=6)
    selo(ax, 0, -2.3, "ENSINO SUPERIOR", TURQ, size=15)
    T(ax, 0, -2.95, "DOIS BLOCOS, TRÊS MOLAS: QUANTOS RITMOS?", WH, size=22, ha="center")
    salvar(fig, "05_R1_ensino_medio.jpg")


# ═════════════════════════ B1 ═════════════════════════
def valores(ax, y=-.4, x=-3.5, size=22):
    M(ax, x, y - .1, P("{M:m}=0{,}50\\ kg@  · @{K:k}=8{,}0\\ N/m@  · @{K:\\kappa}=12\\ N/m"), size=size, ha="center")


def b1_1():
    fig, ax = tela("A MONTAGEM: DUAS COORDENADAS")
    bancada(ax, 1.0, 3, 6, eq_lbl=True)
    seta_x(ax, -5, 3 / U_, 2.55, X1, "{1:x_1}"); seta_x(ax, -2, 6 / U_, 2.55, X2, "{2:x_2}")
    valores(ax)
    coluna(ax, [("{1:x_1},\\ {2:x_2}@: DESLOCAMENTOS A PARTIR DO EQUILÍBRIO@", 2.5),
                ("@NO EQUILÍBRIO, AS TRÊS MOLAS RELAXADAS@", 1.75),
                ("@2 COORDENADAS = 2 GRAUS DE LIBERDADE@", 1.0)], size=23)
    salvar(fig, "06_B1-1_montagem.jpg")


def chave_meio(ax, b1, b2, y, txt):
    chave_h(ax, b1 + .4, b2 - .4, y, KM, lbl_parts=P(txt), size=18)


def b1_2():
    fig, ax = tela("AS FORÇAS NO BLOCO DA ESQUERDA")
    b1, b2 = bancada(ax, 1.0, 3, 6)
    chave_meio(ax, b1, b2, 2.2, "{2:x_2}-{1:x_1}=3\\ cm")
    seta_x(ax, b1, -.8, .45, FC, "-{K:k}{1:x_1}")
    seta_x(ax, b1, 1.2, -.05, FC, "+{K:\\kappa}({2:x_2}-{1:x_1})")
    T(ax, -6.9, -.75, "SETAS: 1 u = 0,3 N", DIM, size=13, bold=False)
    coluna(ax, [("{F:F_{esq}}=-{K:k}\\,{1:x_1}", 2.5),
                ("@ALONGAMENTO DO MEIO = @{2:x_2}-{1:x_1}", 1.75),
                ("{F:F_{meio}}=+{K:\\kappa}\\,({2:x_2}-{1:x_1})", 1.0),
                ("{M:m}\\,{A:\\ddot{x}_1}=-{K:k}\\,{1:x_1}+{K:\\kappa}\\,({2:x_2}-{1:x_1})", .25)])
    M(ax, 1.0, -.55, P("{A:\\ddot{x}_1}@: ACELERAÇÃO DO BLOCO 1@"), size=17)
    salvar(fig, "07_B1-2_forcas_bloco1.jpg")


def b1_3():
    fig, ax = tela("AS FORÇAS NO BLOCO DA DIREITA")
    b1, b2 = bancada(ax, 1.0, 3, 6)
    chave_meio(ax, b1, b2, 2.2, "{2:x_2}-{1:x_1}=3\\ cm")
    seta_x(ax, b2, -1.2, .45, FC, "-{K:\\kappa}({2:x_2}-{1:x_1})")
    seta_x(ax, b2, -1.6, -.05, FC, "-{K:k}{2:x_2}")
    coluna(ax, [("{F:F_{meio}}=-{K:\\kappa}\\,({2:x_2}-{1:x_1})", 2.5),
                ("{F:F_{dir}}=-{K:k}\\,{2:x_2}", 1.75),
                ("{M:m}\\,{A:\\ddot{x}_2}=-{K:k}\\,{2:x_2}-{K:\\kappa}\\,({2:x_2}-{1:x_1})", 1.0)])
    T(ax, -6.9, -.75, "SETAS: 1 u = 0,3 N", DIM, size=13, bold=False)
    ax.text(.68, -.875, "{", color=WH, fontsize=64, ha="center", va="center", family="DejaVu Sans", weight="light", zorder=6)
    coluna(ax, [("{M:m}\\,{A:\\ddot{x}_1}=-{K:k}\\,{1:x_1}+{K:\\kappa}\\,({2:x_2}-{1:x_1})", -.5),
                ("{M:m}\\,{A:\\ddot{x}_2}=-{K:k}\\,{2:x_2}-{K:\\kappa}\\,({2:x_2}-{1:x_1})", -1.25)], x=.95)
    salvar(fig, "08_B1-3_sistema.jpg")


def b1_4():
    fig, ax = tela("ACOPLADAS: UM BLOCO SOZINHO NÃO FUNCIONA")
    w_ = np.sqrt(40)
    t1 = np.linspace(0, 2 * np.pi / w_ * 2, 600); x1a = 6 * np.cos(w_ * t1)
    tl, Y = edo([x1a[-1], 0, 0, 0], 3 - t1[-1], n=1200)
    t = np.r_[t1, t1[-1] + tl]; x1 = np.r_[x1a, Y[0]]; x2 = np.r_[np.zeros_like(t1), Y[1]]
    tc = 2.75; i = np.searchsorted(t, tc)
    bancada(ax, 1.0, x1[i], x2[i])
    painel(ax, -7, -2, 6, 1.6, ry="{Q:x}")
    for v, s_ in ((4, "4 cm"), (-4, "−4")):
        marca_y(ax, -7, -2, v, s_)
    msk = t <= tc
    traco(ax, -7, -2, t[msk], x1[msk], X1, lw=2.8); traco(ax, -7, -2, t[(t >= t1[-1]) & msk], x2[(t >= t1[-1]) & msk], X2, lw=2.8)
    ax.plot([-7 + t1[-1] * ST] * 2, [-3.6, -.4], color=GEO, lw=1.1, ls=(0, (3, 3)))
    T(ax, -7 + t1[-1] * ST - .1, -.25, "TRAVA SOLTA", GEO, size=13, ha="right", bold=False)
    cursor(ax, -7, -2, tc)
    coluna(ax, [("{1:\\ddot{x}_1}@ DEPENDE DE @{2:x_2}@: EQUAÇÕES ACOPLADAS@".replace("{1:\\ddot{x}_1}", "{A:\\ddot{x}_1}"), 2.5),
                ("@TRAVANDO O BLOCO 2: @{M:m}\\,{A:\\ddot{x}_1}=-({K:k}+{K:\\kappa})\\,{1:x_1}", 1.75),
                ("{W:\\omega}=«({K:k}+{K:\\kappa})/{M:m}»", 1.0),
                ("\\ \\ =«(8{,}0+12)/0{,}50»=«20/0{,}50»", .3),
                ("\\ \\ =«40»\\approx 6{,}3\\ rad/s", -.4),
                ("@MAS O BLOCO 2 NÃO FICA PARADO@", -1.15),
                ("@4 CONSTANTES: 2 POSIÇÕES + 2 VELOCIDADES INICIAIS@", -1.9)], size=24)
    salvar(fig, "09_B1-4_acopladas.jpg")


# ═════════════════════════ B2 ═════════════════════════
f1g = lambda t: 4 * np.cos(4 * t) + 2 * np.cos(8 * t)
f2g = lambda t: 4 * np.cos(4 * t) - 2 * np.cos(8 * t)


def topo_sistema(ax):
    M(ax, .6, 3.2, P("{M:m}{A:\\ddot{x}_1}=-{K:k}{1:x_1}+{K:\\kappa}({2:x_2}-{1:x_1})"), size=17)
    M(ax, .6, 2.78, P("{M:m}{A:\\ddot{x}_2}=-{K:k}{2:x_2}-{K:\\kappa}({2:x_2}-{1:x_1})"), size=17)


def b2_1():
    fig, ax = tela("A SOMA: A MOLA DO MEIO SOME")
    tc = 2.62; t = np.linspace(0, 3, 1200)
    bancada(ax, 1.0, f1g(tc), f2g(tc), ponto_media=True)
    painel_x(ax, t, f1g(t), f2g(t), tc=tc)
    topo_sistema(ax)
    coluna(ax, [("{M:m}{A:\\ddot{x}_1}+{M:m}{A:\\ddot{x}_2}=-{K:k}{1:x_1}+{K:\\kappa}({2:x_2}-{1:x_1})", 1.85),
                ("\\qquad\\qquad -{K:k}{2:x_2}-{K:\\kappa}({2:x_2}-{1:x_1})", 1.15),
                ("{M:m}({A:\\ddot{x}_1}+{A:\\ddot{x}_2})=-{K:k}\\,({1:x_1}+{2:x_2})", .25),
                ("@A MOLA DO MEIO SUMIU@", -.5)], size=25)
    # riscos dos termos κ (glyph map)
    for (x0, x1_, y) in ((3.1, 4.6, 1.78), (2.8, 4.1, 1.1)):
        ax.plot([x0, x1_], [y - .1, y + .12], color=TURQ, lw=2.0, zorder=8)
    salvar(fig, "10_B2-1_soma.jpg")


def b2_2():
    fig, ax = tela("A DIFERENÇA: A MOLA DO MEIO CONTA EM DOBRO")
    tc = 2.62; t = np.linspace(0, 3, 1200)
    b1, b2 = bancada(ax, 1.0, f1g(tc), f2g(tc), ponto_media=True, meio_cor=X)
    M(ax, -3.5, 2.95, P("{1:x_1}-{2:x_2}=" + f"{f1g(tc) - f2g(tc):+.1f}".replace(".", "{,}").replace("+", "+") + "\\ cm"), size=19, ha="center")
    painel_x(ax, t, f1g(t), f2g(t), tc=tc)
    topo_sistema(ax)
    coluna(ax, [("{M:m}{A:\\ddot{x}_1}-{M:m}{A:\\ddot{x}_2}=-{K:k}{1:x_1}+{K:\\kappa}({2:x_2}-{1:x_1})", 1.85),
                ("\\qquad\\qquad +{K:k}{2:x_2}+{K:\\kappa}({2:x_2}-{1:x_1})", 1.15),
                ("{M:m}({A:\\ddot{x}_1}-{A:\\ddot{x}_2})=-{K:k}({1:x_1}-{2:x_2})+2{K:\\kappa}({2:x_2}-{1:x_1})", .4),
                ("2{K:\\kappa}({2:x_2}-{1:x_1})=-2{K:\\kappa}({1:x_1}-{2:x_2})", -.35),
                ("{M:m}({A:\\ddot{x}_1}-{A:\\ddot{x}_2})=-({K:k}+2{K:\\kappa})({1:x_1}-{2:x_2})", -1.1)], size=25)
    salvar(fig, "11_B2-2_diferenca.jpg")


def paineis_q(ax, tc, rot_T=False):
    t = np.linspace(0, 3, 1200); msk = t <= tc
    painel(ax, -7, -1, 6, 1.2, ry=None); painel(ax, -7, -3, 6, .6, ry=None)
    M(ax, -7.45, .2, P("{Q:q_1}"), size=20, ha="center"); M(ax, -7.45, -2.42, P("{Q:q_2}"), size=20, ha="center")
    marca_y(ax, -7, -1, 4, "4 cm"); marca_y(ax, -7, -3, 2, "2 cm")
    traco(ax, -7, -1, t[msk], 4 * np.cos(4 * t[msk]), X, lw=3.0)
    traco(ax, -7, -3, t[msk], 2 * np.cos(8 * t[msk]), X, lw=3.0)
    cursor(ax, -7, -1, tc, h=1.2); cursor(ax, -7, -3, tc, h=.6)
    if rot_T:
        T1 = np.pi / 2; T2 = np.pi / 4
        chave_h(ax, -7, -7 + T1 * ST, .25, VEL, lbl_parts=P("{W:T_1}\\approx 1{,}57\\ s"), size=17)
        chave_h(ax, -7, -7 + T2 * ST, -2.3, VEL, lbl_parts=P("{W:T_2}\\approx 0{,}785\\ s"), size=17)


def b2_3():
    fig, ax = tela("AS COORDENADAS NORMAIS")
    tc = 2.62
    bancada(ax, 1.0, f1g(tc), f2g(tc), ponto_media=True)
    paineis_q(ax, tc)
    M(ax, -3.5, 2.95, P("{Q:q_2}=" + f"{(f1g(tc) - f2g(tc)) / 2:+.1f}".replace(".", "{,}") + "\\ cm"), size=19, ha="center")
    coluna(ax, [("{Q:q_1}=({1:x_1}+{2:x_2})/2", 2.5), ("{Q:q_2}=({1:x_1}-{2:x_2})/2", 1.6),
                ("{M:m}\\,{A:\\ddot{q}_1}=-{K:k}\\,{Q:q_1}", .7), ("{M:m}\\,{A:\\ddot{q}_2}=-({K:k}+2{K:\\kappa})\\,{Q:q_2}", -.05),
                ("@DOIS MHS, CADA UM SOZINHO@", -.8)], size=26)
    T(ax, 3.9, 2.42, "MÉDIA: CENTRO DE MASSA", TURQ, size=14); T(ax, 3.9, 1.52, "METADE DA DIFERENÇA", TURQ, size=14)
    salvar(fig, "12_B2-3_coordenadas_normais.jpg")


def b2_4():
    fig, ax = tela("OS DOIS RITMOS")
    tc = 2.95
    bancada(ax, 1.0, f1g(tc), f2g(tc), ponto_media=True)
    paineis_q(ax, tc, rot_T=True)
    valores(ax, y=3.0, size=17)
    coluna(ax, [("{W:\\omega_1}=«{K:k}/{M:m}»=«8{,}0/0{,}50»=«16»=4\\ rad/s", 2.5),
                ("{W:T_1}=2\\pi/{W:\\omega_1}=2\\pi/4\\approx 1{,}57\\ s", 1.75),
                ("{W:\\omega_2}=«({K:k}+2{K:\\kappa})/{M:m}»", 1.0), ("\\ \\ =«(8{,}0+2\\cdot 12)/0{,}50»=«32/0{,}50»", .3),
                ("\\ \\ =«64»=8\\ rad/s", -.4),
                ("{W:T_2}=2\\pi/8\\approx 0{,}785\\ s", -1.15), ("{W:\\omega_2}=2\\,{W:\\omega_1}", -1.9)], size=24)
    salvar(fig, "13_B2-4_dois_ritmos.jpg")


# ═════════════════════════ B3 ═════════════════════════
def b3_1():
    fig, ax = tela("O PRIMEIRO MODO NORMAL: EM FASE")
    tc = 2.75; t = np.linspace(0, 3, 1200); f = lambda s: 6 * np.cos(4 * s)
    b1, b2 = bancada(ax, 1.0, f(tc), f(tc), ponto_media=True)
    T(ax, (b1 + b2) / 2, .7, "NÃO DEFORMA", TURQ, size=14, ha="center", bold=False)
    painel_x(ax, t, f(t), f(t), tc=tc, dash2=True)
    coluna(ax, [("{Q:q_2}=0\\ \\Rightarrow\\ {1:x_1}={2:x_2}={Q:q_1}", 2.5),
                ("{1:x_1}={2:x_2}={Q:A_1}\\cos({W:\\omega_1}t+{P:\\varphi_1})", 1.75),
                ("{2:x_2}-{1:x_1}=0@: A MOLA DO MEIO NÃO FAZ FORÇA@", 1.0),
                ("{W:\\omega_1}=«{K:k}/{M:m}»@: O RITMO DE UM BLOCO SOZINHO@", .25),
                ("@COMEÇA ASSIM: @{1:x_{10}}={2:x_{20}}@ E @{W:v_{10}}={W:v_{20}}", -.5)], size=23)
    mini_em(ax, 0)
    salvar(fig, "14_B3-1_modo_em_fase.jpg")


def b3_2():
    fig, ax = tela("O SEGUNDO MODO NORMAL: EM OPOSIÇÃO")
    tc = 2.68; t = np.linspace(0, 3, 1200); f = lambda s: 6 * np.cos(8 * s)
    b1, b2 = bancada(ax, 1.0, f(tc), -f(tc), ponto_media=True, pino=True, metades=True)
    xm = (b1 + b2) / 2
    M(ax, (b1 + .4 + xm) / 2, 2.3, P("2{K:\\kappa}"), size=19, ha="center"); M(ax, (xm + b2 - .4) / 2, 2.3, P("2{K:\\kappa}"), size=19, ha="center")
    painel_x(ax, t, f(t), -f(t), tc=tc)
    coluna(ax, [("{Q:q_1}=0\\ \\Rightarrow\\ {1:x_1}={Q:q_2},\\ {2:x_2}=-{Q:q_2}", 2.5),
                ("{1:x_1}=-{2:x_2}={Q:A_2}\\cos({W:\\omega_2}t+{P:\\varphi_2})", 1.75),
                ("@O MEIO DA MOLA DO MEIO FICA PARADO@", 1.0),
                ("@MEIA MOLA: CONSTANTE @2{K:\\kappa}", .25),
                ("{F:F_1}=-{K:k}{1:x_1}-2{K:\\kappa}{1:x_1}=-({K:k}+2{K:\\kappa})\\,{1:x_1}", -.5),
                ("@COMEÇA ASSIM: @{1:x_{10}}=-{2:x_{20}}@ E @{W:v_{10}}=-{W:v_{20}}", -1.25)], size=23)
    salvar(fig, "15_B3-2_modo_em_oposicao.jpg")


def b3_3(fase):
    fig, ax = tela("O QUE É UM MODO NORMAL")
    tc = 2.6; cx, cy, uc = -4, -2, 4.0
    if fase == 1:
        f1 = f2 = lambda s: 6 * np.cos(4 * s)
    else:
        f1 = lambda s: 6 * np.cos(8 * s); f2 = lambda s: -6 * np.cos(8 * s)
    bancada(ax, 1.0, f1(tc), f2(tc), rot=False)
    plano(ax, cx, cy, 1.6, "1 u = 4 cm", [4], uc)
    s = np.linspace(tc - .12, tc, 30)
    ax.plot(cx + f1(s) / uc, cy + f2(s) / uc, color=WH, lw=2.4, alpha=.5, zorder=6)
    ax.add_patch(Circle((cx + f1(tc) / uc, cy + f2(tc) / uc), .08, color=WH, zorder=8))
    if fase == 2:   # rastro da diagonal anterior, apagado
        ax.plot([cx - 1.5, cx + 1.5], [cy - 1.5, cy + 1.5], color=X, lw=2.0, alpha=.35, zorder=5)
    ax.plot(*([[cx - 1.5, cx + 1.5], [cy - 1.5, cy + 1.5]] if fase == 1 else [[cx - 1.5, cx + 1.5], [cy + 1.5, cy - 1.5]]), color=X, lw=2.4, alpha=.8, zorder=5)
    M(ax, -2.2, -.6 - .12, P("@MODO 1 · @(1,\\ 1)"), size=17, ha="left") if True else None
    if fase == 2:
        M(ax, -2.2, -3.3 - .12, P("@MODO 2 · @(1,\\ -1)"), size=17, ha="left")
    lin = [("@MODO NORMAL: TODAS AS PARTES NO MESMO RITMO@", 2.5), ("@EM FASE OU EM OPOSIÇÃO, PROPORÇÃO FIXA@", 1.75),
           ("@MODO 1: @({1:x_1},{2:x_2})\\ \\propto\\ (1,\\ 1)", 1.0)]
    if fase == 2:
        lin += [("@MODO 2: @({1:x_1},{2:x_2})\\ \\propto\\ (1,\\ -1)", .25), ("@2 GRAUS DE LIBERDADE ⇒ 2 MODOS@", -.5)]
    coluna(ax, lin, size=23)
    if fase == 2:
        mini_em(ax, [0, 1])
    salvar(fig, "16_B3-3_plano_modo1.jpg" if fase == 1 else "17_B3-3_plano_modo2.jpg")


def b3_4():
    fig, ax = tela("POR QUE O SEGUNDO É MAIS RÁPIDO")
    ox, oy = -7, -3; sk, sw = 1 / 4, 1 / 3
    painel(ax, ox, oy, 6, 4, rx="{K:\\kappa}", ry="{W:\\omega}", hneg=0)
    for v in (12, 24):
        ax.plot([ox + v * sk] * 2, [oy - .07, oy + .07], color=DIM, lw=1.2); T(ax, ox + v * sk, oy - .3, f"{v}", DIM, size=13, ha="center", bold=False)
    for v in (4, 8):
        marca_y(ax, ox, oy, v, f"{v}", sy=sw)
    T(ax, ox + 6.6, oy - .32, "(N/m)", DIM, size=12, bold=False); T(ax, ox - .05, oy + 4.45, "rad/s", DIM, size=12, bold=False)
    kk = np.linspace(0, 24, 300)
    ax.plot(ox + kk * sk, oy + 4 * sw + 0 * kk, color=VEL, lw=2.4, alpha=.55, zorder=4)
    ax.plot(ox + kk * sk, oy + np.sqrt((8 + 2 * kk) / .5) * sw, color=VEL, lw=3.0, zorder=4)
    M(ax, ox + 6.05, oy + 4 * sw - .1, P("{W:\\omega_1}@ · EM FASE@"), size=16)
    M(ax, ox + 5.2, oy + np.sqrt(112) * sw + .12, P("{W:\\omega_2}@ · OPOSIÇÃO@"), size=16)
    ax.add_patch(Circle((ox + 12 * sk, oy + 8 * sw), .08, color=WH, zorder=6)); T(ax, ox + 12 * sk + .2, oy + 8 * sw - .3, "NOSSA BANCADA", WH, size=13)
    ax.add_patch(Circle((ox, oy + 4 * sw), .07, color=WH, zorder=6)); M(ax, ox + .15, oy + 4 * sw - .45, P("{K:\\kappa}=0@: IGUAIS@"), size=15)
    coluna(ax, [("{W:\\omega_2^2}={W:\\omega_1^2}+2{K:\\kappa}/{M:m}", 2.5), ("{K:\\kappa}\\to 0:\\ {W:\\omega_2}\\to{W:\\omega_1}", 1.75),
                ("{K:\\kappa}\\to\\infty@: O MODO 2 TRAVA; O MODO 1 NÃO MUDA@", 1.0),
                ("{W:\\omega_2}>{W:\\omega_1}@: A MOLA DO MEIO SÓ SOMA FORÇA@", .25)], size=23)
    salvar(fig, "18_B3-4_extremos.jpg")


# ═════════════════════════ B4 ═════════════════════════
def b4_1():
    fig, ax = tela("O MOVIMENTO GERAL: SOMA DOS MODOS")
    tc = 2.62; t = np.linspace(0, 3, 1200)
    bancada(ax, 1.0, f1g(tc), f2g(tc), ponto_media=True)
    painel_x(ax, t, f1g(t), f2g(t), tc=tc)
    coluna(ax, [("@EQUAÇÕES LINEARES: SOMA DE SOLUÇÕES É SOLUÇÃO@", 2.5),
                ("{1:x_1}={Q:q_1}+{Q:q_2}", 1.75), ("{2:x_2}={Q:q_1}-{Q:q_2}", -.35),
                ("@4 CONSTANTES ↔ 4 CONDIÇÕES INICIAIS@", -2.6)], size=23)
    for y, sg in ((1.05, "+"), (-1.05, "-")):
        x = COLX
        _, w0 = M(ax, x, y - .12, P("\\ \\ ="), size=23); x += w0 + .06
        _, w1 = M(ax, x, y - .12, P("{Q:A_1}\\cos({W:\\omega_1}t+{P:\\varphi_1})"), size=23)
        chave_h(ax, x, x + w1, y - .38, X, lbl_parts=P("@MODO 1@"), cima=False, size=15); x += w1 + .06
        _, w2 = M(ax, x, y - .12, P(sg), size=23); x += w2 + .06
        _, w3 = M(ax, x, y - .12, P("{Q:A_2}\\cos({W:\\omega_2}t+{P:\\varphi_2})"), size=23)
        chave_h(ax, x, x + w3, y - .38, X, lbl_parts=P("@MODO 2@"), cima=False, size=15)
    salvar(fig, "19_B4-1_solucao_geral.jpg")


def b4_2():
    fig, ax = tela("DESMONTANDO A BAGUNÇA DO COMEÇO")
    bancada(ax, 1.0, 6, 2)
    seta_x(ax, -5, .5, 2.55, X1, "{1:x_{10}}=6\\ cm", size=17); seta_x(ax, -2, 2 / U_, 2.55, X2, "{2:x_{20}}=2\\ cm", size=17)
    coluna(ax, [("{1:x_{10}}=6\\ cm,\\ {2:x_{20}}=2\\ cm@, SOLTOS DO REPOUSO@", 2.5),
                ("{Q:q_1}(0)=(6+2)/2=4\\ cm", 1.75), ("{Q:q_2}(0)=(6-2)/2=2\\ cm", 1.0),
                ("@DO REPOUSO, COM @{Q:q_1}(0),\\ {Q:q_2}(0)>0", .25), ("\\ \\ \\Rightarrow\\ {P:\\varphi_1}={P:\\varphi_2}=0", -.45),
                ("{1:x_1}=4\\cos 4t+2\\cos 8t", -1.2), ("{2:x_2}=4\\cos 4t-2\\cos 8t", -1.95)], size=25)
    salvar(fig, "20_B4-2_condicoes_iniciais.jpg")


def b4_3():
    fig, ax = tela("MODO 1 + MODO 2 = A BANCADA DE VERDADE")
    tc = 2.62
    rows = [(1.0, 4 * np.cos(4 * tc), 4 * np.cos(4 * tc), "MODO 1 · 4 cm · EM FASE"),
            (-1.0, 2 * np.cos(8 * tc), -2 * np.cos(8 * tc), "MODO 2 · 2 cm · EM OPOSIÇÃO"),
            (-3.0, f1g(tc), f2g(tc), "SOMA · A BANCADA DE VERDADE")]
    for piso, d1, d2, tit in rows:
        bancada(ax, piso, d1, d2, rot=False, eq=False)
        T(ax, -7.0, piso + 1.15 + .5, tit, WH if piso > -3 else TURQ, size=15)
        for xe, d, cor in ((-5, d1, X1), (-2, d2, X2)):
            if abs(d) > .1:
                seta(ax, xe, piso + 1.1, d / U_, 0, cor, lw=2.0, hw=.15, hl=.25)
    for xe in (-5, -2):
        ax.plot([xe, xe], [-3.25, 2.4], color=WH, lw=1.0, ls=(0, (4, 4)), alpha=.5, zorder=2)
    coluna(ax, [("@MODO 1: 4 cm EM FASE, @{W:T_1}\\approx 1{,}57\\ s", 2.5), ("@MODO 2: 2 cm EM OPOSIÇÃO, @{W:T_2}\\approx 0{,}785\\ s", 1.75),
                ("@SOMA: CADA BLOCO = CIMA + MEIO@", 1.0), ("{1:x_1}@ VAI DE −3 A 6 cm; @{2:x_2}@, DE −6 A 3 cm@", .25)], size=23)
    salvar(fig, "21_B4-3_tres_bancadas.jpg")


def b4_4():
    fig, ax = tela("A BAGUNÇA NO PLANO: SOMA DE DUAS SETAS")
    cx, cy, uc = -4, -1, 3.0
    plano(ax, cx, cy, 2.3, "1 u = 3 cm", [3, 6], uc)
    tc = 0.62; s = np.linspace(0, tc, 300)
    ax.plot(cx + f1g(s) / uc, cy + f2g(s) / uc, color=X, lw=2.2, alpha=.85, zorder=5)
    q1, q2 = 4 * np.cos(4 * tc), 2 * np.cos(8 * tc)
    seta(ax, cx, cy, q1 / uc, q1 / uc, X, lw=2.6, hw=.2, hl=.35, z=7)
    ax.annotate("", xy=(cx + (q1 + q2) / uc, cy + (q1 - q2) / uc), xytext=(cx + q1 / uc, cy + q1 / uc), zorder=7,
                arrowprops=dict(arrowstyle="-|>,head_width=.2,head_length=.35", color=X, lw=2.4, ls=(0, (4, 3)), shrinkA=0, shrinkB=0))
    ax.add_patch(Circle((cx + f1g(tc) / uc, cy + f2g(tc) / uc), .08, color=WH, zorder=9))
    M(ax, cx + q1 / uc / 2 + .22, cy + q1 / uc / 2 - .3, P("{Q:q_1}(1,1)"), size=15)
    M(ax, cx + (q1 + q2 / 2) / uc + .15, cy + (q1 - q2 / 2) / uc - .3, P("{Q:q_2}(1,-1)"), size=15)
    coluna(ax, [("({1:x_1},{2:x_2})={Q:q_1}(1,\\ 1)+{Q:q_2}(1,\\ -1)", 2.5), ("{Q:q_1}=4\\cos 4t;\\ \\ {Q:q_2}=2\\cos 8t", 1.75),
                ("\\cos 8t=2\\cos^2 4t-1", 1.0), ("\\Rightarrow\\ {Q:q_2}=2(2\\cos^2 4t-1)", .3),
                ("\\cos 4t={Q:q_1}/4", -.45), ("\\Rightarrow\\ {Q:q_2}=2(2({Q:q_1}/4)^2-1)", -1.15), ("\\ \\ ={Q:q_1^2}/4-2@: PARÁBOLA@", -1.85)], size=25)
    salvar(fig, "22_B4-4_parabola.jpg")


def b4_5():
    fig, ax = tela("APLICAÇÃO: A MOLÉCULA DE DOIS ÁTOMOS")
    selo_em(ax)
    d = .3
    xa, xb = -5 + d, -2 - d
    mola(ax, xa + .4, xb - .4, 1.0, n=10, amp=.13, cor=KM, lw=2.6)
    for xx in (xa, xb):
        ax.add_patch(Circle((xx, 1.0), .4, fc=BLOCO, ec=MAS, lw=2.4, zorder=5)); T(ax, xx, 1.0, "Ar", WH, size=17, ha="center", z=7)
    M(ax, -3.5, 1.65, P("{K:\\kappa}@: LIGAÇÃO@"), size=18, ha="center")
    ax.plot([-3.5, -3.5], [.3, 1.6], color=WH, lw=1.1, ls=(0, (3, 3)))
    ax.add_patch(Circle((-3.5, 1.0), .06, color=WH, zorder=8))
    seta(ax, xa, .35, -.45, 0, X1, lw=2); seta(ax, xb, .35, .45, 0, X2, lw=2)
    T(ax, -3.5, -.4, "FORA DE ESCALA", GEO, size=13, ha="center", bold=False)
    coluna(ax, [("@SEM PAREDES: @{K:k}=0", 2.25), ("{W:\\omega_1}=0@: A MOLÉCULA ANDA INTEIRA@", 1.5), ("{W:\\omega_2}=«2{K:\\kappa}/{M:m}»", .75),
                ("Ar_2:\\ {K:\\kappa}\\approx 0{,}83\\ N/m,\\ {M:m}\\approx 6{,}6\\times10^{-26}\\ kg", .0),
                ("{W:f}={W:\\omega_2}/2\\pi\\approx 8{,}0\\times 10^{11}\\ Hz", -.75),
                ("@UM ÁTOMO PRESO: @{W:f_p}=«{K:\\kappa}/{M:m}»/2\\pi\\approx 5{,}6\\times 10^{11}\\ Hz", -1.5),
                ("{W:f}=«2»\\,{W:f_p}", -2.25)], size=23)
    salvar(fig, "23_B4-5_molecula.jpg")


# ═════════════════════════ S1, S2 ═════════════════════════
def s1():
    fig, ax = tela("SÍNTESE")
    tc = 2.62
    bancada(ax, 1.0, f1g(tc), f2g(tc), ponto_media=True)
    paineis_q(ax, tc)
    coluna(ax, [("{Q:q_1}=({1:x_1}+{2:x_2})/2\\ \\cdot\\ {Q:q_2}=({1:x_1}-{2:x_2})/2", 2.5),
                ("{W:\\omega_1}=«{K:k}/{M:m}»\\ \\cdot\\ {W:\\omega_2}=«({K:k}+2{K:\\kappa})/{M:m}»", 1.75),
                ("@QUALQUER MOVIMENTO = MODO 1 + MODO 2@", 1.0)], size=23)
    T(ax, 3.9, -2.75, "DOIS RITMOS. O RESTO É SOMA.", TURQ, size=26, ha="center")
    salvar(fig, "24_S1_sintese.jpg")


def s2():
    fig, ax = tela()
    T(ax, 3.5, 2.6, "NO PRÓXIMO VÍDEO", TURQ, size=16, ha="center")
    tt, Y = edo([6, 0, 0, 0], 7.5, kap=1.0, n=3000)
    tc = 6.65; i = np.searchsorted(tt, tc)
    bancada(ax, 1.0, Y[0][i], Y[1][i], fraca=True)
    st = 6 / 7.5
    painel_x(ax, tt, Y[0], Y[1], tc=tc, st=st)
    T(ax, -6.9, -3.55, "1 u = 1,25 s", DIM, size=12, bold=False)
    T(ax, 3.5, .9, "PARA ONDE FOI O MOVIMENTO", WH, size=24, ha="center"); T(ax, 3.5, .3, "DO PRIMEIRO BLOCO?", WH, size=24, ha="center")
    salvar(fig, "25_S2_previa.jpg")


for f in (lambda: h1(1), lambda: h1(2), lambda: h1(3), a1, r1, b1_1, b1_2, b1_3, b1_4, b2_1, b2_2, b2_3, b2_4,
          b3_1, b3_2, lambda: b3_3(1), lambda: b3_3(2), b3_4, b4_1, b4_2, b4_3, b4_4, b4_5, s1, s2):
    f()

# folha de contato
ims = [p for p in sorted(OUT.glob("[0-9][0-9]_*.jpg")) if not p.name.startswith("00_")]
if ims and not SO:
    th = [Image.open(p).resize((480, 270)) for p in ims]
    cols = 5; rows = (len(th) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 480, rows * 270), (5, 18, 26))
    for j, im in enumerate(th):
        sheet.paste(im, ((j % cols) * 480, (j // cols) * 270))
    sheet.save(OUT / "00_folha_contato_v1_1.jpg", quality=90)
    print("ok folha", len(th))
