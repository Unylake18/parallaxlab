"""Quadros-alvo v3 do yt_0081 (v2 + 8 microcorreções da avaliação do preview v2) · FÍSICA II · EP. 09 · Exercícios do módulo: oscilações amortecidas e forçadas.
v2 = correções da avaliação do preview v1. Regras novas: origens/centros em cruzamentos INTEIROS (1 u = 120 px), eixos com
1 unidade de eixo = 1 u (ou 0,5 u), marcas de eixo em cruzamentos, aparelhos ≥ 1 célula, uma só mola (bobina), legenda no lugar
de rótulo flutuante, nenhum rótulo sobre curva, cor por grandeza (F azul, x laranja, v violeta), rolagem da coluna por grupo de equação.
Uso: python3 qa22e1_v3.py <pasta_saida> [prefixo ...]"""
import sys, json
from pathlib import Path
exec(open(Path(__file__).resolve().parent / "base22e1.py").read())
DC = json.load(open(Path(__file__).resolve().parent / "eqs22e1.json"))
HEAT = "#FF5A36"; CIA = "#35D9FF"; MAG = "#EA63FF"; MEL = "#C97A2B"; OLEO = "#F2D16B"; WOOD = "#C9A27A"; ACO = "#C9D3E0"
COR.update({"H": HEAT, "C": CIA, "U": MAG})
ROL = []; AV = []
_col0 = col


def col(ax, linhas, size=24, nome=""):
    """rolagem POR GRUPO DE EQUAÇÃO: continuação ('\\qquad...') nunca abre a coluna; sobem grupos inteiros até caberem 8 linhas."""
    if len(linhas) > 8:
        ini = [i for i, s in enumerate(linhas) if not s.lstrip("#").startswith(("\\qquad", "\\ \\ "))]
        j = next(i for i in ini if len(linhas) - i <= 8)
        ROL.append((nome, len(linhas), j)); linhas = linhas[j:]
    _col0(ax, linhas, size=size, nome=nome)




def eq(k):
    exec(DC[k], globals())


def ck(nome, ox, oy):
    if abs(ox - round(ox)) > 1e-6 or abs(oy - round(oy)) > 1e-6: AV.append((nome, ox, oy))


def eixo(ax, ox, oy, L_, hy, rx="t", ry="«X|x»", hneg=0.0, cor=DIM, nome=""):
    ck(nome, ox, oy)
    ax.plot([ox, ox + L_], [oy, oy], color=cor, lw=1.5, zorder=3); seta(ax, ox + L_ - .05, oy, .22, 0, cor, lw=1.5, hw=.16, hl=.3)
    ax.plot([ox, ox], [oy - hneg, oy + hy], color=cor, lw=1.5, zorder=3); seta(ax, ox, oy + hy - .05, 0, .2, cor, lw=1.5, hw=.16, hl=.3)
    if rx: M(ax, ox + L_ + .34, oy - .12, L(rx), size=20, ha="center")
    if ry: M(ax, ox + .14, oy + hy + .16, L(ry), size=19)


def tr(ax, xs, ys, cor, lw=2.6, ls="-", alpha=1, z=4):
    ax.plot(xs, ys, color=cor, lw=lw, ls=ls, alpha=alpha, zorder=z, solid_capstyle="round")


def marca(ax, x, y, txt, cor=WH, size=14, dx=.1, dy=.18, ha="left"):
    ax.plot([x], [y], "o", color=cor, ms=5, zorder=6); M(ax, x + dx, y + dy, L(txt), size=size, ha=ha, z=7)


def ticks(ax, oy, xs, labs, yl, size=14, h=.08):
    """marcas no eixo (y = oy) e rótulos na base do gráfico (y = yl), fora do alcance das curvas."""
    for x, l in zip(xs, labs):
        ax.plot([x, x], [oy - h, oy + h], color=DIM, lw=1.3, zorder=3); M(ax, x, yl, L(l), size=size, ha="center")
        if abs(yl - oy) > .8: ax.plot([x, x], [oy - h, yl + .25] if yl < oy else [oy + h, yl - .25], color=DIM, lw=.8, ls=(0, (1, 3)), alpha=.45, zorder=2)


def legenda(ax, x, y, itens, dy=.45, size=14):
    """itens: [(cor, ls, texto)] — traço curto + texto, em coluna."""
    for i, (c, ls, t) in enumerate(itens):
        yy = y - dy * i; ax.plot([x, x + .4], [yy, yy], color=c, lw=2.6, ls=ls, zorder=5); M(ax, x + .55, yy - .1, L(t), size=size)


def selo2(ax, x, y, txt, cor=GEO):
    selo(ax, x, y, txt, cor, size=13)


def bobina(ax, x0, x1, y, n=8, r=.3, cor=STEEL, lw=2.4, vertical=False):
    """mola em bobina (projeção de uma hélice): 0,25 u de haste em cada ponta."""
    ln = abs(x1 - x0); s = np.sign(x1 - x0) or 1; lead = .25
    t = np.linspace(0, 1, 40 * n); ph = 2 * np.pi * n * t
    u = lead + (ln - 2 * lead) * t + .12 * np.sin(ph)
    v = r * np.cos(ph)
    uu = np.r_[0, u, ln]; vv = np.r_[0, v, 0]
    if vertical: ax.plot(y + vv, x0 + s * uu, color=cor, lw=lw, solid_joinstyle="round", zorder=3)
    else: ax.plot(x0 + s * uu, y + vv, color=cor, lw=lw, solid_joinstyle="round", zorder=3)


def bloco(ax, cx, cy, w=1.0, rot="«M|m»", size=24, ec=MAS, fc=BLOCO):
    ck("bloco", cx, cy)
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - w / 2), w, w, boxstyle="round,pad=0,rounding_size=.06", fc=fc, ec=ec, lw=2.4, zorder=5))
    if rot: M(ax, cx, cy - .12, L(rot), size=size, ha="center", z=7)


def banc(ax, cy, xb=-4, damp=False, xfim=-1, rot="«M|m»", hach=True, parede=-7, mola_n=8, alt=1.6):
    """bancada: bloco de 1 u com CENTRO (xb, cy) em cruzamento; mola em bobina; amortecedor (cilindro 2 u + êmbolo + óleo)."""
    piso = cy - .5
    ax.add_patch(Rectangle((parede - .18, piso), .18, alt, color=STEEL, zorder=3))
    ax.plot([parede - .18, xfim], [piso, piso], color=STEEL, lw=2.4, zorder=3)
    if hach:
        for xx in np.arange(parede - .18, xfim, .24): ax.plot([xx, xx - .16], [piso, piso - .16], color=STEEL, lw=1.1, zorder=3)
    bobina(ax, parede, xb - .5, cy, n=mola_n, r=.28, cor="#9FB4C8")
    if damp:
        c0, c1 = xb + 1.5, xb + 3.5
        ax.add_patch(Rectangle((c0, cy - .4), c1 - c0, .8, fc="#26394A", ec=ACO, lw=2.4, zorder=3))
        ax.add_patch(Rectangle((c0 + .06, cy - .34), c1 - c0 - .12, .68, fc=OLEO, alpha=.30, zorder=3, lw=0))
        ax.plot([xb + .5, c0 + .9], [cy, cy], color=ACO, lw=4, zorder=4)
        ax.plot([c0 + .9] * 2, [cy - .3, cy + .3], color=ACO, lw=5, zorder=4)
        ax.add_patch(Rectangle((c1, piso), .18, alt, color=STEEL, zorder=3))
    bloco(ax, xb, cy, 1.0, rot)
    return piso


def diapasao(ax, cx, base, s=1.0, boca=+1, clipe=False, rot=None):
    w, h = 2.0 * s, .7 * s
    ax.add_patch(FancyBboxPatch((cx - w / 2, base), w, h, boxstyle="round,pad=0,rounding_size=.04", fc="#3A2A1C", ec=WOOD, lw=2.0, zorder=4))
    bx = cx + boca * (w / 2 - .12 * s)
    ax.add_patch(Rectangle((bx - .1 * s, base + .12 * s), .2 * s, h - .24 * s, fc="#120C08", ec=WOOD, lw=1.2, zorder=5))
    top = base + h
    ax.plot([cx, cx], [top, top + .45 * s], color=ACO, lw=5 * s, zorder=5, solid_capstyle="round")
    g = .16 * s; Hh = 1.9 * s
    for sx_ in (-1, 1):
        ax.add_patch(FancyBboxPatch((cx + sx_ * g - .055 * s, top + .45 * s), .11 * s, Hh, boxstyle="round,pad=0,rounding_size=.04", fc=ACO, ec="none", zorder=5))
    ax.add_patch(Arc((cx, top + .45 * s), 2 * g + .11 * s, .3 * s, theta1=180, theta2=360, color=ACO, lw=5 * s, zorder=5))
    if clipe: ax.add_patch(Rectangle((cx + g - .12 * s, top + .45 * s + 1.3 * s), .24 * s, .34 * s, fc=GEO, ec=WH, lw=1.2, zorder=6))
    if rot: T(ax, cx, base - .3, rot, WH, size=15, ha="center")
    return top + .45 * s + Hh


def ondas(ax, cx, cy, lado, n=3, cor=WH, a=.45):
    for i in range(n):
        r = .35 + .3 * i; th = 0 if lado > 0 else 180
        ax.add_patch(Arc((cx, cy), 2 * r, 2 * r, theta1=th - 35, theta2=th + 35, color=cor, lw=1.3, alpha=a - .1 * i, zorder=4))


def card(ax, x0, y0, x1, y1, a=.92):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0,rounding_size=.15", fc=PANEL, ec=GEO, lw=1.4, alpha=a, zorder=4))


def chip(ax, x0, w, y, txt, cor=GEO, size=13):
    """etiqueta: bordas em múltiplos de 1 u (largura w inteira), altura 0,5 u."""
    ax.add_patch(FancyBboxPatch((x0 + .08, y - .25), w - .16, .5, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=cor, lw=1.2, zorder=6))
    T(ax, x0 + w / 2, y, txt, WH, size=size, ha="center", z=7)


def larg(txt, mn=1): return max(mn, int(np.ceil(len(txt) * .125 + .45)))


def fila(ax, y, itens, cor=GEO, size=13, x0=None):
    ws = [larg(t) for t in itens]; xx = -sum(ws) / 2 if x0 is None else x0
    xx = np.floor(xx)
    for t, w in zip(itens, ws): chip(ax, xx, w, y, t, cor, size); xx += w


REC = [("ESCREVA A EQUAÇÃO: QUEM É ", "«M|m», «H|b», «K|k» ‹E› «F|F(t)»?"),
       ("COMPARE AS TAXAS: ", "«H|\\gamma» = «H|b»/2«M|m» ‹CONTRA› «V|\\omega_0»  ‹(OU O› Q = «M|m»«V|\\omega_0»/«H|b»‹)›"),
       ("LIVRE OU FORÇADO? ", "‹LIVRE MORRE COMO› «H|e^{-\\gamma t}»‹; FORÇADO = TRANSIENTE + ESTACIONÁRIO›"),
       ("CONFERE: ", "‹ENERGIA, UNIDADE, CASO-LIMITE›")]


def receita(ax, tags=None):
    card(ax, -7, -3.2, 7, 3)
    xe_ = -1.5 if tags else 0
    M(ax, xe_, 2.3 - .12, L("«M|m»«X|\\ddot{x}» + «H|b»«X|\\dot{x}» + «K|k»«X|x» = «F|F(t)»"), size=30, ha="center")
    ys = [1.5, .3, -.9, -2.1] if tags else [1.5, .5, -.5, -1.5]
    for i, (a_, b_) in enumerate(REC):
        y_ = ys[i]
        ax.add_patch(Circle((-6.25, y_), .3, fc="#0A1E28", ec=TURQ, lw=1.8, zorder=5)); T(ax, -6.25, y_, "①②③④"[i], TURQ, size=17, ha="center", z=6)
        t = T(ax, -5.7, y_, a_, WH, size=18, z=6)
        r = fig.canvas.get_renderer(); bb = t.get_window_extent(r); xe = ax.transData.inverted().transform([[bb.x1, 0]])[0][0]
        M(ax, xe + .08, y_ - .1, L(b_), size=20, z=6)
        if tags:
            ws = [larg(tg) for tg in tags[i]]; xx = -6.0
            for tg, w in zip(tags[i], ws): chip(ax, xx, w, y_ - .6, tg, TURQ, 12); xx += w
    if tags:
        M(ax, 4.5, 2.3 - .12, L("«V|\\Delta{}f»=«V|f_0»/Q"), size=30, ha="center"); moldura(ax, 3, 1.85, 6, 2.75, cor=TURQ)


SELO = (-2.5, 3.25)

# ════════ 01 H1 · dois diapasões, segunda rodada (clipe) ════════
fig, ax = tela(None)
T(ax, 0, 3.3, "POR QUE O SEGUNDO DIAPASÃO SÓ CANTA SE FOR IGUALZINHO?", WH, size=28, ha="center")
diapasao(ax, -4, -.5, s=1.1, boca=+1, rot="440 Hz"); diapasao(ax, 4, -.5, s=1.1, boca=-1, clipe=True, rot="439 Hz")
ondas(ax, -2.75, -.05, +1); ondas(ax, -4, 1.6, +1, n=2, a=.35)
T(ax, 0, 1.0, "COM UM CLIPE: 439 Hz", ANG, size=24, ha="center"); selo2(ax, 0, .45, "CÂMERA LENTA")
for ox, f in ((-5, lambda t: 1.0 * np.exp(-t / 3.5)), (3, lambda t: .215 * (1 - np.exp(-t / .8)))):
    eixo(ax, ox, -3, 2.6, 1.3, rx="t", ry="«X|A»", nome="H1")
    t = np.linspace(0, 2.4, 300); tr(ax, ox + t, -3 + 1.0 * f(t), X, lw=2.6)
tr(ax, [3, 5.4], [-2, -2], X1, lw=1.4, ls=(0, (4, 3)), alpha=.6); T(ax, 5.5, -2, "1ª RODADA", X1, size=12, bold=False)
T(ax, 5.5, -2.6, "21,5 %", X, size=15)
salvar(fig, "01_H1_clipe.jpg")

# ════════ 02 A1 · bem-vindos ════════
fig, ax = tela(None)
ax.imshow(np.asarray(LOGO), extent=(-2.0, 2.0, 2.55, 2.55 + 4.0 * LOGO.height / LOGO.width), zorder=6)
T(ax, 0, 2.1, "FÍSICA II · EP. 09", TURQ, size=18, ha="center")
T(ax, 0, 1.4, "EXERCÍCIOS DO MÓDULO: OSCILAÇÕES AMORTECIDAS E FORÇADAS", WH, size=30, ha="center")
T(ax, 0, .75, "NESTE VÍDEO:", DIM, size=18, ha="center")
fila(ax, 0, ["OITO CICLOS", "O RATO", "TRÊS VEZES O ATRITO", "Q = 10", "O TRANCO CRÍTICO"])
fila(ax, -1, ["A GOTINHA", "O CUBO NO FLUIDO", "ATRITO SECO", "A MÃO QUE SACODE"])
fila(ax, -2, ["O EMPURRÃO QUE SE APAGA", "QUEM PAGA A CONTA", "OS DIAPASÕES"])
seta(ax, -6, -3, 12, 0, GEO, lw=1.4, hw=.15, hl=.3)
salvar(fig, "02_A1_bem_vindos.jpg")

# ════════ 03 H2 · a receita ════════
fig, ax = tela("A RECEITA"); receita(ax)
salvar(fig, "03_H2_receita.jpg")

# ════════ 04–05 E1 · oito ciclos ════════
w1 = np.sqrt(250 / 1.35); g1 = 0.146; T1 = 2 * np.pi / w1; sx1 = 5 / (8 * T1); sy1 = 1 / 6.0
def painel_e1(ax, env=False):
    eixo(ax, -6, 2, 5.5, 1.3, rx="t", ry="«X|x»", hneg=1.2, nome="E1")
    t = np.linspace(0, 8 * T1, 1600); x = 6.0 * np.exp(-g1 * t) * np.cos(w1 * t)
    tr(ax, -6 + t * sx1, 2 + x * sy1, X, lw=2.2)
    marca(ax, -6, 2 + 6 * sy1, "6{,}0\\,cm", X, dx=-.14, dy=.0, ha="right"); marca(ax, -1, 2 + 3.5 * sy1, "3{,}5\\,cm", X, dx=.14, dy=.0)
    if env:
        te = np.linspace(0, 8.3 * T1, 300)
        for sg in (1, -1): tr(ax, -6 + te * sx1, 2 + sg * 6 * np.exp(-g1 * te) * sy1, HEAT, lw=1.8, ls=(0, (5, 4)))
fig, ax = topo("EXERCÍCIO 1 · OITO CICLOS: QUANTA ENERGIA SUMIU")
painel_e1(ax); T(ax, -2.2, 3.3, "CICLO 8", VEL, size=15)
banc(ax, -1, xb=-4, xfim=-1); tr(ax, [-4, -4], [-2.1, -1.5], WH, lw=1.1, ls=(0, (4, 4)), alpha=.7)
eq("04"); salvar(fig, "04_E1-1_energia.jpg")

fig, ax = topo("EXERCÍCIO 1 · OITO CICLOS: QUEM É O FREIO")
painel_e1(ax, env=True)
chave_h(ax, -6, -1, .6, VEL, cima=False); M(ax, -3.5, .05, L("8«V|T»"), size=20, ha="center")
banc(ax, -1, xb=-4, xfim=-1); eq("05"); salvar(fig, "05_E1-2_freio.jpg")

# ════════ 06 E2 · o rato ════════
fig, ax = topo("EXERCÍCIO 2 · O RATO")
w02 = np.sqrt(2.5 / .3); g2 = 1.5; wd2 = np.sqrt(w02 ** 2 - g2 ** 2)
eixo(ax, -6, 2, 5.5, 1.3, rx="t", ry="«X|x»", hneg=1.2, nome="E2")
t = np.linspace(0, 5, 800); x = 4 * np.exp(-g2 * t) * (np.cos(wd2 * t) + g2 / wd2 * np.sin(wd2 * t))
tr(ax, -6 + t, 2 + x * .25, X, lw=2.6)
ticks(ax, 2, [-5, -4, -3, -2, -1], ["1", "2", "3", "4", "5\\,s"], 1.55)
legenda(ax, -3.4, 3.0, [(GEO, "-", "«G|f_0»=0{,}459\\,Hz\\ ‹(SEM ATRITO)›"), (VEL, "-", "«V|f»=0{,}393\\,Hz\\ ‹(COM ATRITO)›")], dy=.5, size=14)
banc(ax, -1, xb=-4, damp=True, rot=None); M(ax, -4, -1.12, L("0{,}3\\,kg"), size=15, ha="center", z=8)
dados_ = None; eq("06"); salvar(fig, "06_E2_rato.jpg")

# ════════ 07 E3-1 · três vezes o atrito ════════
Au = lambda u, Q: 1 / np.sqrt((1 - u ** 2) ** 2 + (u / Q) ** 2)
fig, ax = topo("EXERCÍCIO 3 · TRÊS VEZES O ATRITO")
eixo(ax, -6, -1, 5.6, 4.0, rx="«V|\\omega»", ry="«X|A»", nome="E3-1")
u = np.linspace(.01, 1.8, 1500); SX, SY = 3, .36
for Q, c_, lw in ((5, X, 3.0), (5 / 3, X2, 2.4), (10, X1, 2.4)):
    tr(ax, -6 + u * SX, -1 + Au(u, Q) * SY, c_, lw=lw)
    h = Au(1, Q) * SY / np.sqrt(2); dw = 1 / Q * SX
    ax.plot([-6 + SX - dw / 2, -6 + SX + dw / 2], [-1 + h] * 2, color=VEL, lw=1.6, zorder=5)
legenda(ax, -2.5, 2.7, [(X1, "-", "«X1|b_1/2»\\ ‹(Q = 10)›"), (X, "-", "«X|b_1»\\ ‹(Q = 5)›"), (X2, "-", "«X2|3b_1»\\ ‹(Q = 5/3)›")], dy=.5, size=14)
tr(ax, [-3, -3], [-1, 2.8], GEO, lw=1, ls=(0, (3, 3)), alpha=.6); ticks(ax, -1, [-3], ["«V|\\omega_0»"], -1.5, size=16)
eq("07"); dados_ = None; salvar(fig, "07_E3-1_tres_vezes.jpg")

# ════════ 08 E3-2 · longe do pico ════════
fig, ax = topo("EXERCÍCIO 3 · E LONGE DO PICO?")
eixo(ax, -6, -1, 4.6, 3.9, rx="«V|u»", ry="«X|A»/(«F|F_0»/«K|k»)", nome="E3-2")
u = np.linspace(.01, 2.2, 2000)
for Q, c_, lw in ((10, X1, 3.0), (10 / 3, X2, 2.4)): tr(ax, -6 + 2 * u, -1 + .35 * Au(u, Q), c_, lw=lw)
for uu in (.5, 1, 2):
    tr(ax, [-6 + 2 * uu] * 2, [-1, -1 + (3.4 if uu == 1 else .9)], VEL, lw=1.2, alpha=.8)
ticks(ax, -1, [-5, -4, -2], ["0{,}5", "1", "2"], -1.5, size=15)
M(ax, -4.9, -.2, L("1{,}33"), size=14, ha="center"); M(ax, -1.9, -.45, L("0{,}33"), size=14, ha="center")
legenda(ax, -3.2, 2.7, [(X1, "-", "Q=10"), (X2, "-", "Q=3{,}33")], dy=.5, size=15)
for xx, hh in ((-.75, 1.0), (-.25, .7)):
    ax.add_patch(Rectangle((xx - .22, -1), .44, hh, fc="#1A2A3A", ec=GEO, lw=1.4, zorder=4))
T(ax, -.5, .0, "PRÉDIO", GEO, size=11, ha="center")
eq("08"); salvar(fig, "08_E3-2_longe.jpg")

# ════════ 09 E4-1 · Q = 10, freio e mola ════════
fig, ax = topo("EXERCÍCIO 4 · FATOR DE QUALIDADE DEZ: O FREIO E A MOLA")
banc(ax, 2, xb=-4, damp=True, xfim=-1); selo2(ax, *SELO, "CÂMERA LENTA ×0,1")
seta(ax, -3.5, 2.85, .9, 0, VEL, lw=2.6, hw=.2, hl=.32); M(ax, -2.5, 2.75, L("«V|v_0»"), size=20)
for xx, fr, nm, c_ in ((-6, .85, "K", CIA), (-3, .45, "E", WH)):
    ax.add_patch(Rectangle((xx - .5, -2), 1.0, 2.5, fill=False, ec=WH, lw=1.4, zorder=5))
    ax.add_patch(Rectangle((xx - .44, -1.94), .88, fr * 2.38, fc=c_, alpha=.85, zorder=4)); M(ax, xx, .8, L(f"«{'W' if nm == 'E' else 'C'}|{nm}»"), size=20, ha="center")
seta(ax, -2.4, -.5, 1.2, 0, HEAT, lw=2.6, hw=.2, hl=.32); M(ax, -1.8, -.2, L("«H|dE/dt»"), size=16, ha="center")
eq("09"); salvar(fig, "09_E4-1_freio_mola.jpg")

# ════════ 10 E4-2 · Q = 10, a posição ════════
fig, ax = topo("EXERCÍCIO 4 · FATOR DE QUALIDADE DEZ: A POSIÇÃO")
banc(ax, 2, xb=-4, damp=True, xfim=-1)
eixo(ax, -7, 0, 6.5, 1.7, rx="t", ry="«X|x»", hneg=1.6, nome="E4-2")
t = np.linspace(0, 3, 3000); tr(ax, -7 + t * 2, .25 * np.exp(-t) * np.sin(20 * t) * 6, X, lw=2.0)
for sg in (1, -1): tr(ax, -7 + t * 2, sg * .25 * np.exp(-t) * 6, HEAT, lw=1.8, ls=(0, (5, 4)))
ticks(ax, 0, [-5, -3, -1], ["1\\,s", "2\\,s", "3\\,s"], -1.95)
M(ax, -4.6, 1.15, L("«H|0{,}25e^{-t}»"), size=15)
eq("10"); salvar(fig, "10_E4-2_posicao.jpg")

# ════════ 11–12 E5 · tranco crítico ════════
SY5 = .6; SY51 = .5
fig, ax = topo("EXERCÍCIO 5 · O TRANCO NO OSCILADOR CRÍTICO")
banc(ax, 2, xb=-4, damp=True, xfim=-1); selo2(ax, *SELO, "ESCALA ×0,2")
eixo(ax, -6, -1, 5.5, 2.0, rx="t", ry="«X|x»", nome="E5-1")
t = np.linspace(0, 5.5, 800); tr(ax, -6 + t, -1 + 10 * t * np.exp(-t) * SY51, X, lw=3.0)
marca(ax, -5, -1 + 3.68 * SY51, "3{,}68\\,m\\ ‹EM› 1\\,s", X, dx=.3, dy=.12)
tr(ax, [-5] * 2, [-1, -1 + 3.68 * SY51], GEO, lw=1, ls=(0, (3, 3)), alpha=.6)
ticks(ax, -1, [-5, -4, -3, -2, -1], ["1", "2", "3", "4", "5\\,s"], -1.5)
eq("11"); salvar(fig, "11_E5-1_tranco.jpg")

fig, ax = topo("EXERCÍCIO 5 · E SE ELE JÁ ESTIVESSE FORA DO EQUILÍBRIO?")
eixo(ax, -6, -1, 5.5, 4.2, rx="t", ry="«X|x»", nome="E5-2")
tr(ax, -6 + t, -1 + 10 * t * np.exp(-t) * SY5, X1, lw=2.0, alpha=.7)
tr(ax, -6 + t, -1 + (2 + 12 * t) * np.exp(-t) * SY5, X, lw=3.0)
marca(ax, -6 + 5 / 6, -1 + 5.215 * SY5, "5{,}2\\,m\\ ‹EM› 0{,}83\\,s", X, dx=.2, dy=.3)
marca(ax, -6, -1 + 2 * SY5, "2\\,m", X, dx=-.14, dy=0, ha="right")
tr(ax, [-6 + 5 / 6] * 2, [-1, -1 + 5.215 * SY5], GEO, lw=1, ls=(0, (3, 3)), alpha=.6)
legenda(ax, -3.5, 2.6, [(X1, "-", "‹SEM POSIÇÃO INICIAL: 3,68 m EM 1 s›")], size=13)
ticks(ax, -1, [-5, -4, -3, -2, -1], ["1", "2", "3", "4", "5\\,s"], -1.5)
eq("12"); salvar(fig, "12_E5-2_fora_equilibrio.jpg")

# ════════ 13 E6-1 · gotinha, horizontal ════════
fig, ax = topo("EXERCÍCIO 6 · A GOTINHA: O FREIO SEM MOLA"); selo2(ax, *SELO, "CÂMERA LENTA")
ax.plot([-7, -1], [2, 2], color=DIM, lw=1.4, zorder=3); seta(ax, -1.1, 2, .22, 0, DIM, lw=1.4, hw=.16, hl=.3); M(ax, -.7, 1.88, L("«X|x»"), size=18)
ax.add_patch(Circle((-4, 2), .25, fc="#8FD3FF", ec=WH, lw=1.2, zorder=6))
seta(ax, -3.65, 2, 1.1, 0, VEL, lw=2.6, hw=.2, hl=.3); M(ax, -2.4, 2.32, L("«V|v_x»"), size=18, ha="center")
seta(ax, -4.35, 2, -1.0, 0, HEAT, lw=2.6, hw=.2, hl=.3); M(ax, -5.0, 2.32, L("-«H|b»«V|v_x»"), size=18, ha="center")
eixo(ax, -6, -1, 5.0, 2.4, rx="t", ry="«V|v_x»", nome="E6-1")
t = np.linspace(0, 4.8, 500); tr(ax, -6 + t, -1 + 2 * np.exp(-t), VEL, lw=3)
marca(ax, -6, 1, "«V|v_0»", VEL, dx=-.14, dy=0, ha="right"); tr(ax, [-5, -5], [-1, -1 + 2 * np.exp(-1)], GEO, lw=1, ls=(0, (3, 3)))
ticks(ax, -1, [-5], ["«V|\\tau»"], -1.5, size=16)
eq("13"); salvar(fig, "13_E6-1_gotinha_horizontal.jpg")

# ════════ 14 E6-2 · gotinha, vertical ════════
fig, ax = topo("EXERCÍCIO 6 · A GOTINHA: O PESO ENTRA"); selo2(ax, -3.5, 3.25, "CÂMERA LENTA")
ax.plot([-1, -1], [3, -1.8], color=DIM, lw=1.4, zorder=3); seta(ax, -1, -1.7, 0, -.2, DIM, lw=1.4, hw=.16, hl=.3); M(ax, -.7, -1.9, L("«X|z»"), size=18)
gx, gy = -1, 1
ax.add_patch(Circle((gx, gy), .25, fc="#8FD3FF", ec=WH, lw=1.2, zorder=6))
seta(ax, gx, gy - .3, 0, -1.0, FC, lw=2.6, hw=.2, hl=.3); M(ax, gx - .2, gy - 1.1, L("«M|m»«A|g»"), size=17, ha="right")
seta(ax, gx, gy + .3, 0, 1.0, HEAT, lw=2.6, hw=.2, hl=.3); M(ax, gx - .2, gy + 1.0, L("-«H|b»«V|v»"), size=17, ha="right")
eixo(ax, -6, -1, 3.6, 3.8, rx="t", ry="«V|v»", nome="E6-2")
SXm, SYv = .5, .5
t = np.linspace(0, 8, 600); tau = 1.236; v = 1.21 + (6.0 - 1.21) * np.exp(-t / tau)
tr(ax, [-6, -6 + 8 * SXm], [-1 + 1.21 * SYv] * 2, VEL, lw=1.8, ls=(0, (5, 4)))
ax.fill_between(-6 + t * SXm, -1 + 1.21 * SYv, -1 + v * SYv, color=X1, alpha=.18, lw=0, zorder=3)
tr(ax, -6 + t * SXm, -1 + v * SYv, X1, lw=3)
M(ax, -2.9, -1 + 1.21 * SYv + .55, L("«V|v_T»=1{,}21\\,cm/s"), size=14)
marca(ax, -6, -1 + 6 * SYv, "«V|v_0»=6{,}0\\,cm/s", X1, dx=.2, dy=.0)
T(ax, -4.9, .55, "O QUE MORRE", X1, size=12, bold=False); T(ax, -4.9, -.75, "O QUE FICA", VEL, size=12, bold=False)
ticks(ax, -1, [-5, -4, -3], ["2\\,ms", "4\\,ms", "6\\,ms"], -1.5, size=13)
eq("14"); salvar(fig, "14_E6-2_gotinha_vertical.jpg")

# ════════ 15–16 E7 · o cubo ════════
def cubo(ax, cx, cy, setas="todas", ghost=False, fx=1.0):
    """recipiente 4 u (x = cx ± 2), teto em y = 3, superfície em y = 1, fundo em y = −2; cubo de 1 u com CENTRO (cx, cy)."""
    ax.plot([cx - 2, cx + 2], [3, 3], color=STEEL, lw=2.4, zorder=4)
    for xx in np.arange(cx - 2, cx + 2, .2): ax.plot([xx, xx + .15], [3, 3.15], color=STEEL, lw=1, zorder=4)
    ax.add_patch(Rectangle((cx - 2, -2), 4, 3, fc=MEL, alpha=.35, zorder=3))
    ax.plot([cx - 2, cx - 2, cx + 2, cx + 2], [1.2, -2, -2, 1.2], color=STEEL, lw=2.2, zorder=4)
    ax.plot([cx - 2, cx + 2], [1, 1], color=OLEO, lw=1.2, alpha=.6, zorder=4)
    bobina(ax, 3, cy + .5, cx, n=11, r=.2, vertical=True, cor="#9FB4C8")
    ax.add_patch(FancyBboxPatch((cx - .5, cy - .5), 1, 1, boxstyle="round,pad=0,rounding_size=.05", fc="#55606E", ec=MAS, lw=2.2, alpha=.92, zorder=5))
    if ghost: ax.add_patch(Rectangle((cx - .5, -1.5), 1, 1, fill=False, ec=MAS, lw=1.2, ls=(0, (4, 3)), alpha=.5, zorder=5))
    if setas == "todas":
        seta(ax, cx - .3, cy, 0, -.95, FC, lw=2.6, hw=.16, hl=.26, z=7); M(ax, cx - .5, cy - .85, L("«M|m»«A|g»"), size=16, ha="right")
        seta(ax, cx + .3, cy, 0, .85, FC, lw=2.6, hw=.16, hl=.26, z=7); M(ax, cx + .5, cy + .7, L("«F|F_{mola}»"), size=15)
        seta(ax, cx + .1, cy, 0, .2, FC, lw=2.2, hw=.12, hl=.2, z=7); M(ax, cx + .6, cy - .1, L("«F|F_E»"), size=15)
    elif setas == "extra":
        seta(ax, cx - .3, cy, 0, .6, FC, lw=2.4, hw=.15, hl=.24, z=7); M(ax, cx - .65, cy + .5, L("-«K|k»«X|u»"), size=15, ha="right")
        seta(ax, cx + .3, cy, 0, -.6, HEAT, lw=2.4, hw=.15, hl=.24, z=7); M(ax, cx + .65, cy - .65, L("-«H|b»«X|\\dot{u}»"), size=15)
fig, ax = topo("EXERCÍCIO 7 · O CUBO NO FLUIDO VISCOSO: ONDE ELE PARA")
cubo(ax, -3, -1)
ax.plot([-6.7, -6.7], [3, -1.8], color=GEO, lw=1.2, zorder=3); seta(ax, -6.7, -1.7, 0, -.2, GEO, lw=1.2, hw=.14, hl=.25); M(ax, -6.45, -1.95, L("«X|z»"), size=18)
chave_v(ax, -5.5, 2.2, 3, GEO, size=16, lado=1); M(ax, -5.8, 2.6, L("«G|L_0»"), size=17, ha="right")
chave_v(ax, -5.5, -.5, 2.2, X, size=16, lado=1); M(ax, -5.8, .85, L("«X|\\Delta»"), size=18, ha="right")
eq("15"); salvar(fig, "15_E7-1_cubo_equilibrio.jpg")

fig, ax = topo("EXERCÍCIO 7 · O CUBO NO FLUIDO VISCOSO: O MOVIMENTO")
selo2(ax, -5.2, 3.25, "DESLOCAMENTO EXAGERADO ×10", ANG)
cubo(ax, -2, -1, setas="extra", ghost=True)
tr(ax, [-3.9, -.1], [-1, -1], GEO, lw=1.2, ls=(0, (4, 3))); M(ax, -3.85, -.75, L("«X|z_{eq}»"), size=15)
eixo(ax, -7, 1, 2.4, 1.6, rx="t", ry="«X|u»", hneg=1.5, nome="E7-2")
t = np.linspace(0, 30, 2000); u_ = np.exp(-.125 * t) * (np.cos(2.23 * t) + .056 * np.sin(2.23 * t))
tr(ax, -7 + t * 2.2 / 30, 1 + 1.3 * u_, X, lw=1.8)
for sg in (1, -1): tr(ax, -7 + t * 2.2 / 30, 1 + sg * 1.3 * np.exp(-.125 * t), HEAT, lw=1.5, ls=(0, (5, 4)))
ticks(ax, 1, [-4.8], ["30\\,s"], .4, size=13)
eq("16"); salvar(fig, "16_E7-2_cubo_movimento.jpg")

# ════════ 17–18 E8 · atrito seco ════════
def seco(n_meio):
    xs, ts = [], []; x_ = .245; t0 = 0
    for n in range(n_meio):
        c = .0245 * (-1) ** n; tt = np.linspace(0, 1, 120)
        xs.append(c + (x_ - c) * np.cos(np.pi * tt)); ts.append(t0 + tt); x_ = 2 * c - x_; t0 += 1
    return np.concatenate(ts), np.concatenate(xs)
SYs = 4.5 / .245 * .245 / .245 * 1.0
SYs = 4.5
def painel_seco(ax, n, extra=False):
    eixo(ax, -6, 2, 5.5, 1.3, rx="t", ry="«X|x»", hneg=1.2, nome="E8")
    t, x = seco(n); tr(ax, -6 + t, 2 + x * SYs, X, lw=2.6)
    tr(ax, [-6, -6 + n], [2 + .0245 * SYs] * 2, GEO, lw=1, ls=(0, (3, 3)), alpha=.7)
    ticks(ax, 2, [-5, -4, -3, -2, -1], ["T/2", "T", "3T/2", "2T", "5T/2"], .55, size=13)
    if extra:
        tt = np.linspace(0, 5, 600)
        for sg in (1, -1): tr(ax, -6 + tt, 2 + sg * np.clip(.245 - .049 * tt, 0, None) * SYs, HEAT, lw=1.6, ls=(0, (5, 4)))
        g = .710; wd = np.sqrt(100 - g ** 2); xv = .245 * np.exp(-g * tt * np.pi / 10) * (np.cos(wd * tt * np.pi / 10) + g / wd * np.sin(wd * tt * np.pi / 10))
        tr(ax, -6 + tt, 2 + xv * SYs, X1, lw=1.6, alpha=.8)
        legenda(ax, -3.1, .1, [(HEAT, (0, (5, 4)), "«H|RETA»‹ (ATRITO SECO)›"), (X1, "-", "«X1|EXPONENCIAL»‹ (VISCOSO)›")], dy=.45, size=13)
def piso_seco(ax, xm, setas=True):
    banc(ax, -1, xb=-4 + xm * SYs, xfim=-1, hach=True)
    tr(ax, [-4, -4], [-2.15, -1.5], WH, lw=1, ls=(0, (4, 4)), alpha=.6); tr(ax, [-4 + .0245 * SYs] * 2, [-2.15, -1.5], GEO, lw=1, ls=(0, (3, 3)), alpha=.8)
    if setas:
        bx = -4 + xm * SYs
        seta(ax, bx + .55, -.7, .7, 0, FC, lw=2.4, hw=.15, hl=.25); M(ax, bx + 1.35, -.82, L("-«K|k»«X|x»"), size=14)
        seta(ax, bx + .55, -1.35, .45, 0, HEAT, lw=2.4, hw=.15, hl=.25); M(ax, bx + 1.15, -1.45, L("«H|f»"), size=15)
fig, ax = topo("EXERCÍCIO 8 · ATRITO SECO: O PRIMEIRO MEIO PERÍODO"); selo2(ax, *SELO, "CÂMERA LENTA ×0,25")
painel_seco(ax, 1); piso_seco(ax, -.0673)
eq("17"); salvar(fig, "17_E8-1_meio_periodo.jpg")

fig, ax = topo("EXERCÍCIO 8 · ATRITO SECO: A ESCADA ATÉ PARAR"); selo2(ax, *SELO, "CÂMERA LENTA ×0,25")
painel_seco(ax, 5, extra=True); piso_seco(ax, 0.0, setas=False)
eq("18"); salvar(fig, "18_E8-2_escada.jpg")

# ════════ 19–20 E9 · a mão ════════
def mao(ax, zA=0.0, zm=0.0, F=False):
    """garra/punho limpo em (−6, 2); mola em bobina; bloco de 1 u com centro (−6, −1)."""
    hy = 2 - zA
    ax.add_patch(FancyBboxPatch((-6.35, hy - .1), .7, .4, boxstyle="round,pad=0,rounding_size=.12", fc="#D9DEE8", ec=GEO, lw=1.6, zorder=5))
    ax.add_patch(Rectangle((-6.08, hy + .3), .16, .5, fc="#D9DEE8", ec=GEO, lw=1.2, zorder=5))
    my = -1 - zm
    bobina(ax, hy - .1, my + .5, -6, n=9, r=.26, vertical=True, cor="#9FB4C8")
    bloco(ax, -6, my, 1.0, "«M|m»", size=22)
    seta(ax, -6.9, hy + .3, 0, -.5, X1, lw=2.0, hw=.14, hl=.24); M(ax, -7.05, hy + .05, L("«X1|z_A»"), size=15, ha="right")
    if F: seta(ax, -5.4, hy - .1, 0, -.8, FC, lw=2.6, hw=.16, hl=.26); M(ax, -5.2, hy - .55, L("«F|F»"), size=17)
fig, ax = topo("EXERCÍCIO 9 · A MÃO QUE SACODE A MOLA")
mao(ax, .03, .05)
eixo(ax, -4, 1, 3.4, 1.6, rx="t", ry="«X|z»", hneg=1.6, nome="E9-1")
t = np.linspace(0, 3, 1200); w9, w09, a9 = 2 * np.pi, np.sqrt(160), .0664
tr(ax, -4 + t, 1 + 15 * .05 * np.sin(w9 * t), X1, lw=1.6, alpha=.85)
tr(ax, -4 + t, 1 + 15 * a9 * (np.sin(w9 * t) - w9 / w09 * np.sin(w09 * t)), X, lw=2.6)
legenda(ax, -3.4, 3.15, [(X1, "-", "«X1|z_A»‹ (MÃO)›"), (X, "-", "«X|z»‹ (BLOCO)›")], dy=.45, size=14)
eq("19"); salvar(fig, "19_E9-1_mao.jpg")

fig, ax = topo("EXERCÍCIO 9 · A FORÇA NA MÃO, E O QUE O ATRITO FARIA")
mao(ax, .03, .05, F=True)
eixo(ax, -4, -1, 3.4, 4.1, rx="t", ry="«F|F»", nome="E9-2")
Ft = 4.9 + 1.31 * np.sin(w9 * t) - 2.64 * np.sin(w09 * t)
tr(ax, [-4, -1], [-1 + 4.9 * .35] * 2, FC, lw=1.4, ls=(0, (5, 4)), alpha=.7); M(ax, -.85, -1 + 4.9 * .35 - .1, L("«M|m»«A|g»"), size=14)
tr(ax, -4 + t, -1 + Ft * .35, FC, lw=2.6)
eq("20"); salvar(fig, "20_E9-2_forca_mao.jpg")

# ════════ 21–22 E10 · empurrão que se apaga ════════
w10 = 2 * np.pi; b10 = w10
xe = lambda t, b=b10: (np.exp(-b * t) - np.cos(w10 * t) + b / w10 * np.sin(w10 * t)) / (1 + (b / w10) ** 2)
fig, ax = topo("EXERCÍCIO 10 · O EMPURRÃO QUE SE APAGA")
banc(ax, 2, xb=-5, xfim=-3.4, rot="«M|m»", mola_n=6)
seta(ax, -4.4, 2, .8, 0, FC, lw=2.6, hw=.18, hl=.28); M(ax, -3.45, 1.88, L("«F|F»"), size=17)
eixo(ax, -3, 1, 2.0, 1.8, rx="t", ry="«F|F»", nome="E10-1a")
t = np.linspace(0, 1.8, 400); tr(ax, -3 + t, 1 + 1.5 * np.exp(-b10 * t / 2.2), FC, lw=2.2)
eixo(ax, -6, -1, 5.0, 2.0, rx="t", ry="«X|x»", hneg=1.0, nome="E10-1b")
t = np.linspace(0, 2.5, 800); tr(ax, -6 + t * 2, -1 + xe(t) * 1.4, X, lw=2.6)
eq("21"); salvar(fig, "21_E10-1_empurrao.jpg")

fig, ax = topo("EXERCÍCIO 10 · O QUE SOBRA DEPOIS DO EMPURRÃO")
eixo(ax, -6, 2, 5.4, 1.3, rx="t", ry="«X|x»", hneg=1.0, nome="E10-2")
t = np.linspace(0, 4.8, 1500); tr(ax, -6 + t, 2 + xe(t) * 1.0, X, lw=2.4)
Ar = 1 / np.sqrt(2) * 1.0; chave_v(ax, -.8, 2, 2 + Ar, X, size=14, lado=1); M(ax, -.45, 2 + Ar / 2 - .1, L("«X|A_{sobra}»"), size=14)
for i, (nm, b) in enumerate((("«F|\\beta»\\to0", 1e-4), ("«F|\\beta»=«V|\\omega_0»", w10), ("«F|\\beta»\\to\\infty", 60.0))):
    ox = -6 + 2 * i
    eixo(ax, ox, -2, 1.6, 1.4, rx=None, ry=None, hneg=1.0, nome="E10-2m")
    tt = np.linspace(0, 1.45, 400)
    if b > 50: f_ = np.where(tt < .06, 1.0, 0); x_ = .8 * np.sin(w10 * tt)
    else: f_ = .8 * np.exp(-b * tt); x_ = .8 * xe(tt, b) if b > 1 else .8 * (1 - np.cos(w10 * tt))
    tr(ax, ox + tt, -2 + f_, FC, lw=1.8, alpha=.85); tr(ax, ox + tt, -2 + x_, X, lw=2.2)
    M(ax, ox + .9, -.3, L(nm), size=15, ha="center")
eq("22"); salvar(fig, "22_E10-2_sobra.jpg")

# ════════ 23–24 E11 · quem paga a conta ════════
m11, k11, b11, F11 = .2, 80., .4, .5; w11 = 18.0
A11 = F11 / np.sqrt((k11 - m11 * w11 ** 2) ** 2 + (b11 * w11) ** 2); d11 = np.arctan2(b11 * w11, k11 - m11 * w11 ** 2)
C11, S11 = A11 * np.cos(d11), A11 * np.sin(d11)
fig, ax = topo("EXERCÍCIO 11 · QUEM PAGA A CONTA: SÓ A PARTE EM QUADRATURA")
t = np.linspace(0, 2 * 2 * np.pi / w11, 600); sxt = 2.4 / t[-1]; sk = 1.0 / A11
eixo(ax, -7, 2, 2.8, 1.0, rx="t", ry="", hneg=1.0, nome="E11-1a")
tr(ax, -7 + t * sxt, 2 + np.cos(w11 * t) * .9, FC, lw=1.8)
tr(ax, -7 + t * sxt, 2 + np.cos(w11 * t - d11) * .9, X, lw=2.6)
tr(ax, -7 + t * sxt, 2 - np.sin(w11 * t - d11) * .9, VEL, lw=1.8)
legenda(ax, -7, 3.15, [(FC, "-", "«F|F»")], size=13); legenda(ax, -6.1, 3.15, [(X, "-", "«X|x»")], size=13); legenda(ax, -5.2, 3.15, [(VEL, "-", "«V|v»")], size=13)
eixo(ax, -3, 2, 2.4, 1.0, rx="t", ry="«C|P»", hneg=1.0, nome="E11-1b")
Pt = F11 * np.cos(w11 * t) * (-A11 * w11 * np.sin(w11 * t - d11)); sP = 1.0 / (Pt.max())
tr(ax, -3 + t * sxt * 1.0, 2 + Pt * sP * .95, CIA, lw=2.6)
tr(ax, [-3, -.6], [2 + Pt.mean() * sP * .95] * 2, CIA, lw=1.4, ls=(0, (5, 4))); M(ax, -.55, 2 + Pt.mean() * sP * .95 - .1, L("«C|\\langle P\\rangle»"), size=15)
O = np.array([-6, -1]); Lh = 2.7; hx, vy = Lh * np.cos(d11), Lh * np.sin(d11)
ax.plot([O[0], O[0] + hx], [O[1]] * 2, color=KM, lw=2.4); ax.plot([O[0] + hx] * 2, [O[1], O[1] + vy], color=HEAT, lw=2.4); ax.plot([O[0], O[0] + hx], [O[1], O[1] + vy], color=FC, lw=2.8)
ax.add_patch(Arc(O, 1.2, 1.2, theta1=0, theta2=np.degrees(d11), color=ANG, lw=1.8)); M(ax, O[0] + .75, O[1] + .08, L("«P|\\delta»"), size=15)
M(ax, O[0] + hx + .15, O[1] + vy / 2 - .1, L("«H|b»«V|\\omega»«X|A»"), size=15); M(ax, O[0] + hx / 2 - .2, O[1] + vy / 2 + .45, L("«F|F_0»"), size=15, ha="right")
M(ax, O[0] + hx / 2, O[1] - .5, L("(«K|k»-«M|m»«V|\\omega^2»)«X|A»"), size=14, ha="center")
M(ax, -4.65, -2.05, L("«V|\\omega»=18\\,rad/s"), size=16, ha="center")
eq("23"); salvar(fig, "23_E11-1_quadratura.jpg")

fig, ax = topo("EXERCÍCIO 11 · O FATOR DE QUALIDADE FORA DO RITMO")
eixo(ax, -6, -1, 5.4, 3.9, rx="«V|\\omega»", ry="Q", nome="E11-2")
w_ = np.linspace(3.2, 55, 800); Qw = (w_ ** 2 + 400) / (4 * w_)
sel = Qw <= 24; tr(ax, -6 + w_[sel] / 10, -1 + Qw[sel] * .15, WH, lw=3)
for ww, qq, txt in ((20, 10, "Q=10"), (40, 12.5, "12{,}5")):
    marca(ax, -6 + ww / 10, -1 + qq * .15, txt, WH, dx=0, dy=.4, ha="center"); tr(ax, [-6 + ww / 10] * 2, [-1, -1 + qq * .15], GEO, lw=1, ls=(0, (3, 3)), alpha=.6)
ticks(ax, -1, [-4, -2], ["20", "40"], -1.5, size=14)
eq("24"); salvar(fig, "24_E11-2_Q_fora.jpg")

# ════════ 25–26 E12 · diapasão ════════
fig, ax = topo("EXERCÍCIO 12 · O DIAPASÃO: O DESAFIO")
diapasao(ax, -6, 0, s=.8, boca=+1); T(ax, -6, 2.85, "440 Hz · Q = 1000", WH, size=15, ha="center")
eixo(ax, -4, 0, 3.4, 3.0, rx="t", ry="E", nome="E12-1")
t = np.linspace(0, 3, 600); tr(ax, -4 + t, 2.6 * np.exp(-t), WH, lw=2.6)
marca(ax, -3, 2.6 * np.exp(-1), "37\\,\\%", WH, dx=.15, dy=.3); tr(ax, [-3, -3], [0, 2.6 * np.exp(-1)], GEO, lw=1, ls=(0, (3, 3)))
ticks(ax, 0, [-3, -2, -1], ["«V|\\tau_E»", "2«V|\\tau_E»", "3«V|\\tau_E»"], -.5, size=15)
ax.add_patch(Rectangle((-7, -2.2), 6, 1, fill=False, ec=WH, lw=1.3, zorder=5)); ax.add_patch(Rectangle((-7, -2.2), 6, 1, fc=CIA, alpha=.10, lw=0, zorder=4))
ax.add_patch(Rectangle((-7, -2.2), 2.4, 1, fc=CIA, alpha=.35, lw=0, zorder=4))  # nível em t = 2 s: -24 dB
for db, txt, yl in ((0, "0\\,dB", -2.65), (-4.3, "-4{,}3", -3.1), (-60, "-60\\,dB", -2.65)):
    xx = -7 - 6 * db / 60; ax.plot([xx, xx], [-2.25, -2.15], color=WH, lw=1.3); M(ax, xx, yl, L(txt), size=13, ha="center")
    if yl < -3: ax.plot([xx, xx], [-2.3, yl + .25], color=DIM, lw=.8, ls=(0, (1, 3)), alpha=.6, zorder=2)
ax.add_patch(Polygon([[-4.6, -1.15], [-4.48, -.9], [-4.72, -.9]], closed=True, fc=TURQ, zorder=6)); T(ax, -4.6, -.65, "t = 2,0 s", TURQ, size=12, ha="center", bold=False)
eq("25"); salvar(fig, "25_E12-1_desafio.jpg")

fig, ax = topo("EXERCÍCIO 12 · O DIAPASÃO: POR QUE O SEGUNDO SÓ CANTA SE FOR IGUALZINHO")
selo2(ax, -.8, 3.25, "CÂMERA LENTA")
diapasao(ax, -5, 1.95, s=.45, boca=+1); diapasao(ax, -2, 1.95, s=.45, boca=-1, clipe=True)
T(ax, -4.4, 2.3, "440 Hz", WH, size=14); T(ax, -1.4, 2.3, "439 Hz", WH, size=14)
eixo(ax, -7, -1, 6.5, 2.9, rx="«V|f»", ry="«X|A»/«X|A(f_0)»", nome="E12-2")
f = np.linspace(438, 441.25, 4000); u = f / 440
Ar = lambda u, Q: (1 / Q) / np.sqrt((1 - u ** 2) ** 2 + (u / Q) ** 2)
sf = 2.0
tr(ax, -7 + (f - 438) * sf, -1 + Ar(u, 1000) * 2.6, X, lw=2.6)
tr(ax, -7 + (f - 438) * sf, -1 + np.minimum(Ar(u, 10), 1.02) * 2.6, X1, lw=1.6, ls=(0, (2, 3)))
hh = -1 + 2.6 / np.sqrt(2); ax.plot([-3 - .44, -3 + .44], [hh, hh], color=VEL, lw=2); M(ax, -2.35, hh - .1, L("«V|\\Delta{}f»=0{,}44\\,Hz"), size=14)
marca(ax, -5, -1 + Ar(439 / 440, 1000) * 2.6, "0{,}215", X, dx=-.15, dy=.25, ha="right")
ticks(ax, -1, [-5, -3, -1], ["439", "440", "441"], -1.5, size=14)
legenda(ax, -2.3, 2.9 - 1.5, [(X1, (0, (2, 3)), "Q = 10")], size=13)
eq("26"); salvar(fig, "26_E12-2_igualzinho.jpg")

# ════════ 27 S1 ════════
fig, ax = tela("A RECEITA, DE VOLTA")
receita(ax, tags=[["RATO", "Q = 10", "CUBO", "ATRITO SECO", "MÃO"], ["OITO CICLOS", "RATO", "TRÊS VEZES O ATRITO", "TRANCO CRÍTICO", "CUBO"],
                  ["GOTINHA", "MÃO", "EMPURRÃO"], ["OITO CICLOS", "Q = 10", "QUEM PAGA A CONTA", "DIAPASÕES"]])
salvar(fig, "27_S1_receita_volta.jpg")

# ════════ 28 S2 prévia ════════
fig, ax = tela(None)
T(ax, 0, 3.3, "E SE DOIS OSCILADORES ESTIVEREM LIGADOS?", WH, size=30, ha="center")
ax.plot([-3, 3], [2, 2], color=STEEL, lw=3)
for px, th in ((-2, 18), (2, -3)):
    a = np.radians(th); bx, by = px + 3 * np.sin(a), 2 - 3 * np.cos(a)
    ax.plot([px, bx], [2, by], color=GEO, lw=2); ax.add_patch(Circle((bx, by), .35, fc=BLOCO, ec=MAS, lw=2.2, zorder=5))
    p_ = (px + 1.6 * np.sin(a), 2 - 1.6 * np.cos(a))
    if px < 0: ml = p_
    else: mr = p_
bobina(ax, ml[0], mr[0], (ml[1] + mr[1]) / 2, n=8, r=.14, cor=KM, lw=2)
ax.add_patch(FancyBboxPatch((-5, -3.5), 10, 1, boxstyle="round,pad=0,rounding_size=.12", fc=PANEL, ec=TURQ, lw=1.6, zorder=5))
T(ax, 0, -3.02, "VAMOS VER NO MÓDULO DE OSCILADORES ACOPLADOS", WH, size=22, ha="center", z=6)
salvar(fig, "28_S2_previa_acoplados.jpg")

fs = sorted(f for f in OUT.glob("[0-9][0-9]_*.jpg") if not f.name.startswith("00_"))
if fs and not SO:
    th = [Image.open(f).resize((480, 270)) for f in fs]; cols = 4; rows = (len(th) + cols - 1) // cols
    folha = Image.new("RGB", (cols * 480, rows * 270), "#05121A")
    for i, im in enumerate(th): folha.paste(im, ((i % cols) * 480, (i // cols) * 270))
    folha.save(OUT / "00_folha_contato_v2.jpg", quality=90); print("ok folha")
print("LARGAS (passam de x = 7,6):", LARG); print("ROLAGEM:", ROL); print("FORA DA RETÍCULA:", AV)
