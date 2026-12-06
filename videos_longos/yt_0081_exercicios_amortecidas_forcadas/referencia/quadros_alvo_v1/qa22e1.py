"""Quadros-alvo v1 do yt_0081 · FÍSICA II · EP. 09 · Exercícios do módulo: oscilações amortecidas e forçadas.
Amostra em matplotlib (posição, tamanho, cor) em unidades do Manim (1 u = 120 px, origem no centro).
Os aparatos (diapasões, bancadas, cubo no recipiente, mão e mola, gotinha, bloco no piso) aqui são desenhados em 2D;
no vídeo vêm da camada Three.js ORTOGRÁFICA por quadro (sem câmera), nas mesmas posições. Setas, rótulos, gráficos e contas = Manim.
Curvas: fórmulas exatas da verificação (verifica_22e1.py, 115/115) e EDO integrada onde há atrito seco.
Uso: python3 qa22e1.py <pasta_saida> [prefixo ...]"""
import sys
from pathlib import Path
exec(open(Path(__file__).resolve().parent / "base22e1.py").read())
HEAT = "#FF5A36"; CIA = "#35D9FF"; MAG = "#EA63FF"; MEL = "#C97A2B"; OLEO = "#F2D16B"; WOOD = "#C9A27A"; ACO = "#C9D3E0"
COR.update({"H": HEAT, "C": CIA, "U": MAG})
_col0 = col
def col(ax, linhas, size=24, nome=""):
    """mais de 8 sublinhas (regra da proposta): na 9ª, a coluna sobe e ficam as 3 últimas (6ª–8ª) nas linhas 1–3;
    o quadro mostra o estado final dessa rolagem."""
    if len(linhas) > 8: ROL.append((nome, len(linhas))); linhas = linhas[5:8] + linhas[8:]
    _col0(ax, linhas, size=size, nome=nome)
ROL = []


def eixo(ax, ox, oy, L_, hy, rx="t", ry="«X|x»", hneg=0.0, cor=DIM):
    ax.plot([ox, ox + L_], [oy, oy], color=cor, lw=1.5, zorder=3); seta(ax, ox + L_ - .05, oy, .22, 0, cor, lw=1.5, hw=.16, hl=.3)
    ax.plot([ox, ox], [oy - hneg, oy + hy], color=cor, lw=1.5, zorder=3); seta(ax, ox, oy + hy - .05, 0, .2, cor, lw=1.5, hw=.16, hl=.3)
    if rx: M(ax, ox + L_ + .34, oy - .12, L(rx), size=20, ha="center")
    if ry: M(ax, ox + .14, oy + hy + .16, L(ry), size=19)


def tr(ax, xs, ys, cor, lw=2.6, ls="-", alpha=1, z=4):
    ax.plot(xs, ys, color=cor, lw=lw, ls=ls, alpha=alpha, zorder=z, solid_capstyle="round")


def marca(ax, x, y, txt, cor=WH, size=14, dx=.1, dy=.18, ha="left"):
    ax.plot([x], [y], "o", color=cor, ms=5, zorder=6); M(ax, x + dx, y + dy, L(txt), size=size, ha=ha, z=7)


def bloco(ax, cx, piso, w=.7, h=.7, rot="«M|m»", size=20):
    ax.add_patch(FancyBboxPatch((cx - w / 2, piso), w, h, boxstyle="round,pad=0,rounding_size=.05", fc=BLOCO, ec=MAS, lw=2.2, zorder=5))
    if rot: M(ax, cx, piso + h / 2 - .1, L(rot), size=size, ha="center", z=7)


def banc(ax, piso, parede, xb, w=.7, damp=False, liq=None, rot="«M|m»", xfim=None, hach=False):
    """bancada horizontal 2D: parede, piso, mola até o bloco (centro xb); damp = pistão num cilindro à direita."""
    xfim = xfim if xfim is not None else xb + 2.0
    ax.add_patch(Rectangle((parede - .16, piso), .16, 1.3, color=STEEL, zorder=3))
    ax.plot([parede, xfim], [piso, piso], color=STEEL, lw=2.2, zorder=3)
    if hach:
        for xx in np.arange(parede, xfim, .22): ax.plot([xx, xx - .16], [piso, piso - .16], color=STEEL, lw=1.1, zorder=3)
    mola(ax, parede, xb - w / 2, piso + w / 2, n=9, amp=.13)
    bloco(ax, xb, piso, w, w, rot)
    if damp:
        c0 = xb + w / 2 + .5
        ax.plot([xb + w / 2, c0 + .6], [piso + w / 2] * 2, color=STEEL, lw=3, zorder=4)
        if liq: ax.add_patch(Rectangle((c0, piso + w / 2 - .25), 1.5, .5, fc=liq, alpha=.35, zorder=3))
        ax.plot([c0, c0 + 1.5, c0 + 1.5, c0], [piso + w / 2 + .25, piso + w / 2 + .25, piso + w / 2 - .25, piso + w / 2 - .25], color=STEEL, lw=2.0, zorder=4)
        ax.plot([c0 + .6] * 2, [piso + w / 2 - .2, piso + w / 2 + .2], color=STEEL, lw=4, zorder=4)
        ax.add_patch(Rectangle((c0 + 1.5, piso), .12, 1.0, color=STEEL, zorder=4))


def diapasao(ax, cx, base, s=1.0, boca=+1, clipe=False, rot=None):
    """caixa de madeira (boca virada para boca=±1) + diapasão de aço."""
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
    if clipe:
        ax.add_patch(Rectangle((cx + g - .1 * s, top + .45 * s + 1.35 * s), .2 * s, .28 * s, fc=GEO, ec=WH, lw=1, zorder=6))
    if rot: T(ax, cx, base - .32 * s, rot, WH, size=17 * s ** .5, ha="center")
    return top + .45 * s + Hh


def ondas(ax, cx, cy, lado, n=3, cor=WH, a=.45):
    for i in range(n):
        r = .35 + .3 * i; th = 0 if lado > 0 else 180
        ax.add_patch(Arc((cx, cy), 2 * r, 2 * r, theta1=th - 35, theta2=th + 35, color=cor, lw=1.3, alpha=a - .1 * i, zorder=4))


def card(ax, x0, y0, x1, y1, a=.92):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0,rounding_size=.15", fc=PANEL, ec=GEO, lw=1.4, alpha=a, zorder=4))


def etiq(ax, x, y, txt, cor=GEO, size=14, fc="#0A1E28", on=True):
    t = T(ax, x, y, txt, WH if on else DIM, size=size, ha="center", z=7)
    r = ax.figure.canvas.get_renderer(); bb = t.get_window_extent(r); inv = ax.transData.inverted()
    (a0, _), (a1, _) = inv.transform([[bb.x0, 0], [bb.x1, 0]]); w = a1 - a0 + .36
    ax.add_patch(FancyBboxPatch((x - w / 2, y - .24), w, .48, boxstyle="round,pad=0,rounding_size=.1", fc=fc, ec=cor, lw=1.2, zorder=6))
    return w


REC = [("ESCREVA A EQUAÇÃO: QUEM É ", "«M|m», «H|b», «K|k» ‹E› «F|F(t)»?"),
       ("COMPARE AS TAXAS: ", "«H|\\gamma» = «H|b»/2«M|m» ‹CONTRA› «V|\\omega_0»  ‹(OU O› Q = «M|m»«V|\\omega_0»/«H|b»‹)›"),
       ("LIVRE OU FORÇADO? ", "‹LIVRE MORRE COMO› «H|e^{-\\gamma t}»‹; FORÇADO = TRANSIENTE + ESTACIONÁRIO›"),
       ("CONFERE: ", "‹ENERGIA, UNIDADE, CASO-LIMITE›")]


def receita(ax, y_top=1.55, dy=1.0, tags=None):
    card(ax, -6.6, -2.6, 6.6, 2.4)
    M(ax, 0, 1.95 - .12, L("«M|m»«X|\\ddot{x}» + «H|b»«X|\\dot{x}» + «K|k»«X|x» = «F|F(t)»"), size=30, ha="center")
    for i, (a_, b_) in enumerate(REC):
        y_ = y_top - .25 - dy * i
        ax.add_patch(Circle((-5.95, y_), .27, fc="#0A1E28", ec=TURQ, lw=1.8, zorder=5)); T(ax, -5.95, y_, "①②③④"[i], TURQ, size=17, ha="center", z=6)
        x1 = -5.45
        t = T(ax, x1, y_, a_, WH, size=18, z=6)
        r = fig.canvas.get_renderer(); bb = t.get_window_extent(r); xe = ax.transData.inverted().transform([[bb.x1, 0]])[0][0]
        M(ax, xe + .08, y_ - .1, L(b_), size=20, z=6)
        if tags:
            xx = -5.3
            for tg in tags[i]:
                w = len(tg) * .088 + .4
                etiq(ax, xx + w / 2, y_ - .5, tg, TURQ, size=12); xx += w + .12


# ════════ 01 H1 · dois diapasões, segunda rodada (clipe) ════════
fig, ax = tela(None)
T(ax, 0, 3.72, "POR QUE O SEGUNDO DIAPASÃO SÓ CANTA SE FOR IGUALZINHO?", WH, size=29, ha="center")
diapasao(ax, -4.0, -1.5, boca=+1, rot="440 Hz"); diapasao(ax, 4.0, -1.5, boca=-1, clipe=True, rot="439 Hz")
ondas(ax, -2.95, -1.15, +1); ondas(ax, -4.0, 1.4, +1, n=2, a=.35)
T(ax, 0, 1.2, "COM UM CLIPE: 439 Hz", ANG, size=24, ha="center")
for ox, f in ((-5.2, lambda t: 1.0 * np.exp(-t / 3.5)), (2.8, lambda t: .215 * (1 - np.exp(-t / .8)))):
    eixo(ax, ox, -3.4, 2.4, 1.2, rx="t", ry="«X|A»")
    t = np.linspace(0, 2.3, 300); tr(ax, ox + t, -3.4 + 1.0 * f(t), X, lw=2.6)
tr(ax, [2.8, 5.1], [-2.4, -2.4], X1, lw=1.4, ls=(0, (4, 3)), alpha=.6)
T(ax, 5.15, -2.4, "1ª RODADA", X1, size=12, bold=False)
T(ax, 5.15, -3.1, "21,5 %", X, size=15)
salvar(fig, "01_H1_clipe.jpg")

# ════════ 02 A1 · bem-vindos ════════
fig, ax = tela(None)
ax.imshow(np.asarray(LOGO), extent=(-2.2, 2.2, 2.4, 2.4 + 4.4 * LOGO.height / LOGO.width), zorder=6)
T(ax, 0, 1.6, "FÍSICA II · EP. 09", TURQ, size=18, ha="center")
T(ax, 0, .85, "EXERCÍCIOS DO MÓDULO: OSCILAÇÕES AMORTECIDAS E FORÇADAS", WH, size=32, ha="center")
T(ax, 0, .0, "NESTE VÍDEO:", DIM, size=18, ha="center")
et = [["OITO CICLOS", "O RATO", "TRÊS VEZES O ATRITO", "Q = 10", "O TRANCO CRÍTICO", "A GOTINHA"],
      ["O CUBO NO FLUIDO", "ATRITO SECO", "A MÃO QUE SACODE", "O EMPURRÃO QUE SE APAGA", "QUEM PAGA A CONTA", "OS DIAPASÕES"]]
for j, fila in enumerate(et):
    ws = [len(e) * .125 + .45 for e in fila]; gap = .18; xx = -(sum(ws) + gap * 5) / 2
    for e, w in zip(fila, ws):
        etiq(ax, xx + w / 2, -.85 - .85 * j, e, GEO, size=13); xx += w + gap
seta(ax, -6.5, -2.75, 13.0, 0, GEO, lw=1.4, hw=.15, hl=.3)
salvar(fig, "02_A1_bem_vindos.jpg")

# ════════ 03 H2 · a receita ════════
fig, ax = tela("A RECEITA")
receita(ax)
salvar(fig, "03_H2_receita.jpg")

# ════════ 04 E1-1 ════════
w1 = np.sqrt(250 / 1.35); g1 = 0.146; T1 = 2 * np.pi / w1; sx1 = 4.6 / (8 * T1); sy1 = .2
def painel_e1(ax, env=False):
    eixo(ax, -6, 1, 5.0, 1.4, rx="t", ry="«X|x»", hneg=1.4)
    t = np.linspace(0, 8 * T1, 1600); x = 6.0 * np.exp(-g1 * t) * np.cos(w1 * t)
    tr(ax, -6 + t * sx1, 1 + x * sy1, X, lw=2.2)
    marca(ax, -6, 1 + 6 * sy1, "6{,}0\\,cm", X, dx=.12, dy=.08); marca(ax, -6 + 8 * T1 * sx1, 1 + 3.5 * sy1, "3{,}5\\,cm", X, dx=.1, dy=.12)
    if env:
        te = np.linspace(0, 8.3 * T1, 300)
        for sg in (1, -1): tr(ax, -6 + te * sx1, 1 + sg * 6 * np.exp(-g1 * te) * sy1, HEAT, lw=1.8, ls=(0, (5, 4)))
fig, ax = topo("EXERCÍCIO 1 · OITO CICLOS: QUANTA ENERGIA SUMIU")
painel_e1(ax)
T(ax, -1.6, 2.6, "CICLO 8", VEL, size=15)
banc(ax, -2.05, -6.9, -4.2 + .9, w=.6, rot="«M|m»", xfim=-1.6)
tr(ax, [-4.2, -4.2], [-2.3, -1.15], WH, lw=1.1, ls=(0, (4, 4)), alpha=.7)
dados(ax, ["«M|m»=1{,}35\\,kg\\ \\cdot\\ «K|k»=2{,}5\\,N/cm\\ \\cdot\\ «X|A_0»=6{,}0\\,cm", "‹DEPOIS DE 8 CICLOS: ›«X|A_8»=3{,}5\\,cm"])
col(ax, ["«K|k»=2{,}5\\,N/cm=250\\,N/m",
         "E_0=\\frac{1}{2}«K|k»«X|A_0^2»=\\frac{1}{2}\\cdot250\\cdot(0{,}060)^2=0{,}450\\,J",
         "E_8=\\frac{1}{2}«K|k»«X|A_8^2»=\\frac{1}{2}\\cdot250\\cdot(0{,}035)^2=0{,}153\\,J",
         "#\\Delta{}E=E_0-E_8=0{,}450-0{,}153=0{,}297\\,J\\approx0{,}30\\,J",
         "dE/dt=-«H|b»«V|v^2»\\ \\to\\ ‹CALOR NO AR E NA MOLA›",
         "✓ E_8/E_0=(3{,}5/6{,}0)^2=0{,}34"], nome="04")
salvar(fig, "04_E1-1_energia.jpg")

# ════════ 05 E1-2 ════════
fig, ax = topo("EXERCÍCIO 1 · OITO CICLOS: QUEM É O FREIO")
painel_e1(ax, env=True)
chave_h(ax, -6, -6 + 8 * T1 * sx1, -.65, VEL, cima=False); M(ax, -6 + 4 * T1 * sx1, -1.2, L("8«V|T»"), size=20, ha="center")
banc(ax, -2.05, -6.9, -4.2, w=.6, rot="«M|m»", xfim=-1.6)
col(ax, ["«V|\\omega_0»=\\sqrt{«K|k»/«M|m»}=\\sqrt{250/1{,}35}=13{,}6\\,rad/s",
         "«V|T»=2\\pi/«V|\\omega_0»=0{,}462\\,s\\ \\to\\ 8«V|T»=3{,}69\\,s",
         "«X|A_8»=«X|A_0»«H|e^{-\\gamma\\cdot8T}»\\ \\Rightarrow\\ «H|\\gamma»=\\ln(«X|A_0»/«X|A_8»)/(8«V|T»)",
         "«H|\\gamma»=\\ln(6{,}0/3{,}5)/3{,}69=0{,}539/3{,}69=0{,}146\\,s^{-1}",
         "«H|b»=2«M|m»«H|\\gamma»=2\\cdot1{,}35\\cdot0{,}146=0{,}394\\,kg/s",
         "#Q=«M|m»«V|\\omega_0»/«H|b»=1{,}35\\cdot13{,}6/0{,}394=46{,}6",
         "✓ «H|\\gamma»\\ll«V|\\omega_0»:\\ 0{,}146\\ll13{,}6\\ \\to\\ «V|\\omega_d»\\approx«V|\\omega_0»"], nome="05")
salvar(fig, "05_E1-2_freio.jpg")

# ════════ 06 E2 · o rato ════════
fig, ax = topo("EXERCÍCIO 2 · O RATO")
w02 = np.sqrt(2.5 / .3); g2 = 1.5; wd2 = np.sqrt(w02 ** 2 - g2 ** 2)
eixo(ax, -6, 1, 5.0, 1.4, rx="t", ry="«X|x»", hneg=1.4)
t = np.linspace(0, 5, 800); x = 4 * np.exp(-g2 * t) * (np.cos(wd2 * t) + g2 / wd2 * np.sin(wd2 * t))
tr(ax, -6 + t, 1 + x * .3, X, lw=2.6)
ax.plot([-6, -1.5], [-.75, -.75], color=DIM, lw=1.4, zorder=3)
for f_, c_, txt in ((.459, GEO, "«G|f_0»=0{,}459\\,Hz"), (.393, VEL, "«V|f»=0{,}393\\,Hz")):
    xx = -6 + f_ * 8; ax.plot([xx, xx], [-.85, -.65], color=c_, lw=2.2, zorder=4)
    M(ax, xx + (.15 if c_ == GEO else -.15), -.6 + (.0 if c_ == GEO else -.0), L(txt), size=15, ha="left" if c_ == GEO else "right")
banc(ax, -2.15, -6.9, -4.9, w=1.0, damp=True, rot=None, xfim=-.5)
T(ax, -4.9, -1.85, "RATO", WH, size=12, ha="center", z=8); T(ax, -4.9, -2.0 + .05, "", WH)
M(ax, -4.9, -1.47, L("0{,}300\\,kg"), size=13, ha="center", z=8)
dados(ax, ["«M|m»=0{,}300\\,kg\\ \\cdot\\ «K|k»=2{,}50\\,N/m\\ \\cdot\\ «H|b»=0{,}900\\,kg/s"])
col(ax, ["«V|\\omega_0^2»=«K|k»/«M|m»=2{,}50/0{,}300=8{,}33\\,s^{-2}",
         "«H|\\gamma»=«H|b»/2«M|m»=0{,}900/(2\\cdot0{,}300)=1{,}50\\,s^{-1}\\ \\to\\ «H|\\gamma^2»=2{,}25\\,s^{-2}",
         "«H|\\gamma^2»<«V|\\omega_0^2»\\ \\to\\ ‹SUBCRÍTICO›",
         "«V|\\omega_d»=\\sqrt{«V|\\omega_0^2»-«H|\\gamma^2»}=\\sqrt{8{,}33-2{,}25}=\\sqrt{6{,}08}=2{,}47\\,rad/s",
         "#«V|f»=«V|\\omega_d»/2\\pi=2{,}47/6{,}28=0{,}393\\,Hz",
         "‹CRÍTICO: ›«H|\\gamma»=«V|\\omega_0»\\ \\Leftrightarrow\\ «H|b_c»=2\\sqrt{«K|k»«M|m»}",
         "#«H|b_c»=2\\sqrt{2{,}50\\cdot0{,}300}=2\\sqrt{0{,}750}=1{,}73\\,kg/s",
         "✓ «V|\\omega_d»/«V|\\omega_0»=2{,}47/2{,}89=0{,}85\\ ;\\ \\ Q=«M|m»«V|\\omega_0»/«H|b»=0{,}96"], nome="06")
salvar(fig, "06_E2_rato.jpg")

# ════════ 07 E3-1 · três vezes o atrito ════════
fig, ax = topo("EXERCÍCIO 3 · TRÊS VEZES O ATRITO")
Au = lambda u, Q: 1 / np.sqrt((1 - u ** 2) ** 2 + (u / Q) ** 2)
eixo(ax, -6, -2, 5.0, 2.7, rx="«V|\\omega»", ry="«X|A»")
u = np.linspace(.01, 2.0, 1500); SX, SY = 2.5, .24
for Q, c_, lw in ((5, X, 3.0), (5 / 3, X1, 2.4), (10, X2, 2.4)):
    tr(ax, -6 + u * SX, -2 + Au(u, Q) * SY, c_, lw=lw)
    h = Au(1, Q) * SY / np.sqrt(2); dw = 1 / Q * SX
    ax.plot([-6 + SX - dw / 2, -6 + SX + dw / 2], [-2 + h] * 2, color=VEL, lw=1.6, zorder=5)
M(ax, -3.3, .5, L("«X2|b_1/2»"), size=17); M(ax, -3.2, -.65, L("«X|b_1»"), size=17); M(ax, -2.6, -1.45, L("«X1|3b_1»"), size=17)
tr(ax, [-6 + SX] * 2, [-2.1, .5], GEO, lw=1, ls=(0, (3, 3)), alpha=.6); M(ax, -6 + SX, -2.45, L("«V|\\omega_0»"), size=16, ha="center")
dados(ax, ["‹MESMO ›«K|k»,\\ «M|m»‹ E ›«F|F_{máx}»\\ \\cdot\\ «V|\\omega»=\\sqrt{«K|k»/«M|m»}\\ \\cdot\\ «H|b_1»\\to«X|A_1»"])
col(ax, ["«X|A»(«V|\\omega»)=«F|F_{máx}»/\\sqrt{(«K|k»-«M|m»«V|\\omega^2»)^2+«H|b^2»«V|\\omega^2»}",
         "«V|\\omega»=\\sqrt{«K|k»/«M|m»}\\ \\Rightarrow\\ «K|k»-«M|m»«V|\\omega^2»=0",
         "«X|A»=«F|F_{máx}»/\\sqrt{«H|b^2»«V|\\omega_0^2»}=«F|F_{máx}»/(«H|b»«V|\\omega_0»)\\ \\Rightarrow\\ «X|A»\\propto1/«H|b»",
         "#3«H|b_1»:\\ «X|A»=«X|A_1»/3\\ \\ \\cdot\\ \\ «H|b_1»/2:\\ «X|A»=2«X|A_1»",
         "«V|\\Delta\\omega»=«H|b»/«M|m»:\\ \\ ‹×3  E  ÷2›",
         "«X|A»(«V|\\omega_0»)\\cdot«V|\\Delta\\omega»=(«F|F_{máx}»/«H|b»«V|\\omega_0»)\\cdot(«H|b»/«M|m»)=«F|F_{máx}»/(«M|m»«V|\\omega_0»)",
         "✓ [«F|F_{máx}»/(«M|m»«V|\\omega_0»)]=N/(kg\\cdot s^{-1})=m/s=[«X|A»\\cdot«V|\\Delta\\omega»]"], nome="07")
salvar(fig, "07_E3-1_tres_vezes.jpg")

# ════════ 08 E3-2 · longe do pico ════════
fig, ax = topo("EXERCÍCIO 3 · E LONGE DO PICO?")
eixo(ax, -6, -2, 5.2, 4.3, rx="«V|u»", ry="«X|A»/(«F|F_0»/«K|k»)")
u = np.linspace(.01, 2.5, 2000)
for Q, c_, lw in ((10, X, 3.0), (10 / 3, X1, 2.4)):
    tr(ax, -6 + 2 * u, -2 + .4 * Au(u, Q), c_, lw=lw)
for uu, txt in ((.5, "1{,}33"), (1, ""), (2, "0{,}33")):
    tr(ax, [-6 + 2 * uu] * 2, [-2, -2 + (4.1 if uu == 1 else .9)], VEL, lw=1.2, alpha=.8)
    M(ax, -6 + 2 * uu, -2.45, L(f"{uu:g}".replace(".", "{,}")), size=15, ha="center")
M(ax, -3.85, 1.95, L("Q=10"), size=16); M(ax, -3.35, -.95, L("Q=3{,}33"), size=16)
M(ax, -4.95, -1.15, L("1{,}33"), size=14, ha="center"); M(ax, -2.0, -1.3, L("0{,}33"), size=14, ha="center")
for xx, hh in ((-1.35, 1.6), (-.85, 1.1)):
    ax.add_patch(Rectangle((xx - .22, -2), .44, hh, fc="#1A2A3A", ec=GEO, lw=1.4, zorder=4))
T(ax, -1.1, 0.0, "PRÉDIO", GEO, size=11, ha="center")
col(ax, ["«X|A»/(«F|F_0»/«K|k»)=1/\\sqrt{(1-«V|u^2»)^2+(«V|u»/Q)^2},\\ \\ «V|u»=«V|\\omega»/«V|\\omega_0»",
         "«V|u»=1:\\ «X|A»/(«F|F_0»/«K|k»)=Q\\ \\to\\ ‹10 CONTRA 3,33›",
         "«V|u»=2:\\ 1/\\sqrt{9+0{,}04}=0{,}333\\ \\ \\cdot\\ \\ 1/\\sqrt{9+0{,}36}=0{,}327",
         "‹DIFERENÇA: 1,7 %   (EM ›«V|u»=\\frac{1}{2}‹: A MESMA, 1,7 %)›",
         "‹PERTO DO PICO MANDA O ATRITO;›",
         "‹LONGE, A MOLA OU A MASSA›",
         "✓ ‹PRÉDIO: ›«V|\\omega_0»‹ LONGE DO TERREMOTO›",
         "‹E AMORTECIMENTO GRANDE›"], nome="08")
salvar(fig, "08_E3-2_longe.jpg")

# ════════ 09 E4-1 · Q = 10, freio e mola ════════
fig, ax = topo("EXERCÍCIO 4 · FATOR DE QUALIDADE DEZ: O FREIO E A MOLA")
banc(ax, .3, -6.9, -5.0, w=.7, damp=True, rot="«M|m»", xfim=-2.2)
seta(ax, -4.65, 1.35, .9, 0, VEL, lw=2.6, hw=.2, hl=.32); M(ax, -3.6, 1.25, L("«V|v_0»"), size=20)
for xx, fr, nm, c_ in ((-1.6, .85, "E", WH), (-.9, .45, "K", CIA)):
    ax.add_patch(Rectangle((xx - .18, -1.6), .36, 2.2, fill=False, ec=WH, lw=1.3, zorder=5))
    ax.add_patch(Rectangle((xx - .14, -1.56), .28, fr * 2.1, fc=c_, alpha=.85, zorder=4)); M(ax, xx, .75, L(f"«{'W' if nm == 'E' else 'C'}|{nm}»"), size=19, ha="center")
seta(ax, -2.15, .2, 0, -1.8, HEAT, lw=2.4, hw=.18, hl=.3); M(ax, -2.3, -.9, L("«H|dE/dt»"), size=16, ha="right")
dados(ax, ["Q=10\\ \\cdot\\ «X|x_0»=0\\ \\cdot\\ «V|v_0»=5\\,m/s\\ \\cdot\\ dE/dt=-(4\\,s^{-1})\\,«C|K»"])
col(ax, ["dE/dt=-«H|b»«V|v^2»",
         "-«H|b»«V|v^2»=-(4\\,s^{-1})«C|K»=-(4\\,s^{-1})\\cdot\\frac{1}{2}«M|m»«V|v^2»=-(2\\,s^{-1})«M|m»«V|v^2»",
         "«H|b»=(2\\,s^{-1})«M|m»\\ \\Rightarrow\\ «H|b»/«M|m»=2\\,s^{-1}\\ \\Rightarrow\\ «H|\\gamma»=«H|b»/2«M|m»=1\\,s^{-1}",
         "Q=«M|m»«V|\\omega_0»/«H|b»=«V|\\omega_0»/(«H|b»/«M|m»)=«V|\\omega_0»/2",
         "#«V|\\omega_0»/2=10\\ \\Rightarrow\\ «V|\\omega_0»=20\\,rad/s",
         "✓ [«H|b»/«M|m»]=s^{-1}‹: A MASSA NÃO FOI DADA E NÃO FAZ FALTA›"], nome="09")
salvar(fig, "09_E4-1_freio_mola.jpg")

# ════════ 10 E4-2 · Q = 10, a posição ════════
fig, ax = topo("EXERCÍCIO 4 · FATOR DE QUALIDADE DEZ: A POSIÇÃO")
eixo(ax, -6, -1, 5.0, 1.6, rx="t", ry="«X|x»", hneg=1.6)
SXt, SYx = 5 / 3, 5.6
t = np.linspace(0, 3, 3000); tr(ax, -6 + t * SXt, -1 + .25 * np.exp(-t) * np.sin(20 * t) * SYx, X, lw=2.0)
for sg in (1, -1): tr(ax, -6 + t * SXt, -1 + sg * .25 * np.exp(-t) * SYx, HEAT, lw=1.8, ls=(0, (5, 4)))
tc = .55; xc = .25 * np.exp(-tc) * np.sin(20 * tc)
tr(ax, [-6 + tc * SXt] * 2, [-2.6, .6], GEO, lw=1.2, alpha=.7)
ax.plot([-6 + tc * SXt], [-1 + xc * SYx], "o", color=X, ms=8, zorder=7)
ax.plot([-6.6], [-1 + xc * SYx], "o", color=X, ms=12, zorder=7); T(ax, -6.6, .9, "", WH)
M(ax, -6 + 1 * SXt, -1 + .25 * np.exp(-1) * SYx + .1, L("«H|0{,}25e^{-t}»"), size=15)
for tt in (1, 2, 3): ax.plot([-6 + tt * SXt] * 2, [-1.08, -.92], color=DIM, lw=1.3); M(ax, -6 + tt * SXt, -2.95, L(f"{tt}\\,s"), size=13, ha="center")
col(ax, ["«V|\\omega_d»=\\sqrt{«V|\\omega_0^2»-«H|\\gamma^2»}=\\sqrt{400-1}",
         "\\qquad=\\sqrt{399}=19{,}97\\,rad/s\\approx20\\,rad/s",
         "«X|x»=«H|e^{-\\gamma t}»(«X|C_1»\\cos«V|\\omega_d»t+«X|C_2»\\,\\mathrm{sen}\\,«V|\\omega_d»t)",
         "«X|x»(0)=«X|C_1»=0",
         "«X|\\dot{x}»=«X|C_2»«H|e^{-\\gamma t}»(«V|\\omega_d»\\cos«V|\\omega_d»t-«H|\\gamma»\\,\\mathrm{sen}\\,«V|\\omega_d»t)",
         "«X|\\dot{x}»(0)=«X|C_2»«V|\\omega_d»=5\\ \\Rightarrow\\ «X|C_2»=5/19{,}97=0{,}250\\,m",
         "#«X|x»\\approx0{,}25\\,e^{-t}\\,\\mathrm{sen}\\,20t\\ \\ \\ (m,\\ s)",
         "✓ «X|\\dot{x}»(0)=0{,}25\\cdot20=5\\,m/s"], nome="10")
salvar(fig, "10_E4-2_posicao.jpg")

# ════════ 11 E5-1 · tranco crítico ════════
fig, ax = topo("EXERCÍCIO 5 · O TRANCO NO OSCILADOR CRÍTICO")
banc(ax, 2.0, -6.9, -5.6, w=.55, damp=True, liq=OLEO, rot="«M|m»", xfim=-2.4)
eixo(ax, -6, -1.5, 5.0, 3.2, rx="t", ry="«X|x»")
SX5, SY5 = 5 / 6, .75
t = np.linspace(0, 6, 800); tr(ax, -6 + t * SX5, -1.5 + 10 * t * np.exp(-t) * SY5, X, lw=3.0)
marca(ax, -6 + SX5, -1.5 + 3.68 * SY5, "3{,}68\\,m\\ ‹EM› 1\\,s", X, dx=.12, dy=.15)
tr(ax, [-6 + SX5] * 2, [-1.5, -1.5 + 3.68 * SY5], GEO, lw=1, ls=(0, (3, 3)), alpha=.6)
dados(ax, ["‹CRÍTICO ›\\cdot\\ «X|x_0»=0\\ \\cdot\\ «X|x_{máx}»=3{,}68\\,m‹ EM ›t=1\\,s"])
col(ax, ["‹CRÍTICO: ›«X|x»=(«X|x_0»+(«V|v_0»+«H|\\gamma»«X|x_0»)t)\\,«H|e^{-\\gamma t}»",
         "«X|x_0»=0\\ \\Rightarrow\\ «X|x»=«V|v_0»t\\,«H|e^{-\\gamma t}»",
         "«X|\\dot{x}»=«V|v_0»«H|e^{-\\gamma t}»-«H|\\gamma»«V|v_0»t\\,«H|e^{-\\gamma t}»=«V|v_0»«H|e^{-\\gamma t}»(1-«H|\\gamma» t)",
         "«X|\\dot{x}»=0\\ \\Rightarrow\\ t=1/«H|\\gamma»=1\\,s\\ \\Rightarrow\\ «H|\\gamma»=1\\,s^{-1}",
         "«X|x_{máx}»=«V|v_0»\\cdot1\\cdot e^{-1}=«V|v_0»/e=3{,}68\\,m",
         "#«V|v_0»=3{,}68\\cdot e=3{,}68\\cdot2{,}718=10{,}0\\,m/s",
         "✓ [«V|v_0»/«H|\\gamma»]=(m/s)/(s^{-1})=m"], nome="11")
salvar(fig, "11_E5-1_tranco.jpg")

# ════════ 12 E5-2 ════════
fig, ax = topo("EXERCÍCIO 5 · E SE ELE JÁ ESTIVESSE FORA DO EQUILÍBRIO?")
eixo(ax, -6, -1.5, 5.0, 4.4, rx="t", ry="«X|x»")
tr(ax, -6 + t * SX5, -1.5 + 10 * t * np.exp(-t) * SY5, X1, lw=2.0, alpha=.7)
tr(ax, -6 + t * SX5, -1.5 + (2 + 12 * t) * np.exp(-t) * SY5, X, lw=3.0)
marca(ax, -6 + 5 / 6 * SX5, -1.5 + 5.215 * SY5, "5{,}2\\,m\\ ‹EM› 0{,}83\\,s", X, dx=.12, dy=.12)
marca(ax, -6, -1.5 + 2 * SY5, "2\\,m", X, dx=-.12, dy=-.08, ha="right")
col(ax, ["«X|x_0»=2\\,m,\\ \\ «V|v_0»=10\\,m/s,\\ \\ «H|\\gamma»=1\\,s^{-1}",
         "«V|v_0»+«H|\\gamma»«X|x_0»=10+1\\cdot2=12\\,m/s",
         "#«X|x»=(2+12t)\\,e^{-t}\\ \\ \\ (m,\\ s)",
         "«X|\\dot{x}»=12e^{-t}-(2+12t)e^{-t}=(10-12t)e^{-t}",
         "«X|\\dot{x}»=0\\ \\Rightarrow\\ t=10/12=5/6\\,s\\approx0{,}83\\,s",
         "«X|x_{máx}»=(2+12\\cdot5/6)\\,e^{-5/6}=12\\cdot0{,}435=5{,}2\\,m",
         "✓ ‹PARA ›t>0,\\ «X|x»>0‹: VOLTA SEM CRUZAR O ZERO›"], nome="12")
salvar(fig, "12_E5-2_fora_equilibrio.jpg")


# ════════ 13 E6-1 · gotinha, horizontal ════════
fig, ax = topo("EXERCÍCIO 6 · A GOTINHA: O FREIO SEM MOLA")
xs_ = np.linspace(-6.8, -1.6, 200); ys_ = 2.5 - .25 * ((xs_ + 6.8) / 5.2) ** 2
tr(ax, xs_, ys_, GEO, lw=1.2, ls=(0, (2, 4)), alpha=.6)
ax.add_patch(Circle((-4.0, 2.5 - .25 * (2.8 / 5.2) ** 2), .16, fc="#8FD3FF", ec="none", zorder=6))
gx, gy = -4.0, 2.5 - .25 * (2.8 / 5.2) ** 2
seta(ax, gx + .2, gy + .05, 1.0, 0, VEL, lw=2.4, hw=.18, hl=.3); M(ax, gx + 1.3, gy - .05, L("«V|v_x»"), size=18)
seta(ax, gx - .2, gy + .05, -.75, 0, HEAT, lw=2.4, hw=.18, hl=.3); M(ax, gx - 1.05, gy - .05, L("-«H|b»«V|v_x»"), size=18, ha="right")
ax.plot([-6.8, -1.0], [1.2, 1.2], color=DIM, lw=1.2, zorder=3); seta(ax, -1.1, 1.2, .2, 0, DIM, lw=1.2, hw=.14, hl=.25); M(ax, -.75, 1.08, L("«X|x»"), size=18)
eixo(ax, -6, -2, 5.0, 2.6, rx="t", ry="«V|v_x»")
t = np.linspace(0, 4.8, 500); tr(ax, -6 + t, -2 + 2.2 * np.exp(-t / 1.0), VEL, lw=3)
marca(ax, -6, -2 + 2.2, "«V|v_0»", VEL, dx=.15, dy=-.05); tr(ax, [-5, -5], [-2, -2 + 2.2 * np.exp(-1)], GEO, lw=1, ls=(0, (3, 3)))
M(ax, -5, -2.45, L("«V|\\tau»"), size=16, ha="center")
dados(ax, ["‹ARRASTO ›-«H|b»«V|v»\\ \\cdot\\ ‹NA HORIZONTAL NÃO HÁ PESO›", "«X|x»(0)=«X|x_0»\\ \\cdot\\ «V|v_x»(0)=«V|v_0»"])
col(ax, ["«M|m»\\,d«V|v_x»/dt=-«H|b»«V|v_x»",
         "\\int_{v_0}^{v_x}d«V|v'»/«V|v'»=-(1/«V|\\tau»)\\int_0^t dt',\\ \\ «V|\\tau»=«M|m»/«H|b»",
         "\\ln(«V|v_x»/«V|v_0»)=-t/«V|\\tau»\\ \\ \\Rightarrow\\ \\ «V|v_x»=«V|v_0»\\,e^{-t/\\tau}",
         "«X|x»=«X|x_0»+\\int_0^t«V|v_0»\\,e^{-t'/\\tau}dt'",
         "\\qquad=«X|x_0»+[-«V|v_0»«V|\\tau»\\,e^{-t'/\\tau}]_0^t",
         "#«X|x»=«X|x_0»+«V|v_0»«V|\\tau»(1-e^{-t/\\tau})",
         "✓ t\\to\\infty:\\ «X|x»\\to«X|x_0»+«V|v_0»«V|\\tau»\\ \\ ‹(PARA A UMA DISTÂNCIA FINITA)›"], nome="13")
salvar(fig, "13_E6-1_gotinha_horizontal.jpg")

# ════════ 14 E6-2 · gotinha, vertical ════════
fig, ax = topo("EXERCÍCIO 6 · A GOTINHA: O PESO ENTRA")
ax.plot([-.45, -.45], [2.9, -1.9], color=DIM, lw=1.2, zorder=3); seta(ax, -.45, -1.8, 0, -.2, DIM, lw=1.2, hw=.14, hl=.25); M(ax, -.3, -2.05, L("«X|z»"), size=18)
gx, gy = -1.0, .9
ax.add_patch(Circle((gx, gy), .16, fc="#8FD3FF", ec="none", zorder=6))
seta(ax, gx, gy - .2, 0, -1.1, FC, lw=2.4, hw=.18, hl=.3); M(ax, gx - .15, gy - 1.2, L("«M|m»«A|g»"), size=17, ha="right")
seta(ax, gx, gy + .2, 0, .95, HEAT, lw=2.4, hw=.18, hl=.3); M(ax, gx - .15, gy + .95, L("-«H|b»«V|v»"), size=17, ha="right")
eixo(ax, -6, -2, 3.9, 4.5, rx="t", ry="«V|v»")
SXm, SYv = .45, .6
t = np.linspace(0, 8, 600); tau = 1.236; v = 1.21 + (6.0 - 1.21) * np.exp(-t / tau)
tr(ax, [-6, -6 + 8 * SXm], [-2 + 1.21 * SYv] * 2, VEL, lw=1.8, ls=(0, (5, 4)))
ax.fill_between(-6 + t * SXm, -2 + 1.21 * SYv, -2 + v * SYv, color=X1, alpha=.18, lw=0, zorder=3)
tr(ax, -6 + t * SXm, -2 + v * SYv, X1, lw=3)
M(ax, -3.3, -2 + 1.21 * SYv + .15, L("«V|v_T»=1{,}21\\,cm/s"), size=14)
marca(ax, -6, -2 + 6 * SYv, "«V|v_0»=6{,}0\\,cm/s", X1, dx=.15, dy=-.05)
T(ax, -4.6, -2 + 2.4 * SYv + .35, "O QUE MORRE", X1, size=12, bold=False); T(ax, -4.6, -2 + .35, "O QUE FICA", VEL, size=12, bold=False)
for tt in (2, 4, 6): ax.plot([-6 + tt * SXm] * 2, [-2.08, -1.92], color=DIM, lw=1.2); M(ax, -6 + tt * SXm, -2.45, L(f"{tt}\\,ms"), size=12, ha="center")
dados(ax, ["«M|m»=4{,}19\\cdot10^{-12}\\,kg\\ \\cdot\\ «H|b»=3{,}39\\cdot10^{-9}\\,kg/s", "«V|v_0»=0{,}060\\,m/s‹ PARA BAIXO ›\\cdot\\ «A|g»=9{,}8\\,m/s^2"])
col(ax, ["«M|m»\\,d«V|v»/dt=«M|m»«A|g»-«H|b»«V|v»",
         "d«V|v»/dt=0\\ \\Rightarrow\\ «V|v_T»=«M|m»«A|g»/«H|b»=«A|g»«V|\\tau»",
         "w=«V|v»-«V|v_T»\\ \\Rightarrow\\ dw/dt=-w/«V|\\tau»\\ \\Rightarrow\\ w=(«V|v_0»-«V|v_T»)\\,e^{-t/\\tau}",
         "«V|v»=«V|v_T»+(«V|v_0»-«V|v_T»)\\,e^{-t/\\tau}\\ \\ ‹(ESTACIONÁRIO + TRANSIENTE)›",
         "#«X|z»=«X|z_0»+«V|v_T»t+(«V|v_0»-«V|v_T»)«V|\\tau»(1-e^{-t/\\tau})",
         "«V|\\tau»=«M|m»/«H|b»=4{,}19\\cdot10^{-12}/3{,}39\\cdot10^{-9}=1{,}236\\cdot10^{-3}\\,s",
         "«V|v_T»=«A|g»«V|\\tau»=9{,}8\\cdot1{,}236\\cdot10^{-3}=1{,}21\\cdot10^{-2}\\,m/s",
         "✓ («V|v_0»-«V|v_T»)«V|\\tau»=(0{,}060-0{,}012)\\cdot1{,}236\\cdot10^{-3}=0{,}059\\,mm"], nome="14")
salvar(fig, "14_E6-2_gotinha_vertical.jpg")

# ════════ 15–16 E7 · o cubo ════════
def cubo(ax, zc=-.9, setas="todas", ghost=False):
    ax.plot([-3.2, -.8], [3.1, 3.1], color=STEEL, lw=2.4, zorder=4)
    for xx in np.arange(-3.2, -.8, .2): ax.plot([xx, xx + .15], [3.1, 3.25], color=STEEL, lw=1, zorder=4)
    ax.add_patch(Rectangle((-3.0, -2.35), 2.0, 2.9, fc=MEL, alpha=.35, zorder=3))
    ax.plot([-3.0, -3.0, -1.0, -1.0], [.75, -2.35, -2.35, .75], color=STEEL, lw=2.2, zorder=4)
    mola(ax, 3.1, zc + .4, -2.0, n=11, amp=.14, vertical=True)
    ax.add_patch(FancyBboxPatch((-2.4, zc - .4), .8, .8, boxstyle="round,pad=0,rounding_size=.04", fc="#55606E", ec=MAS, lw=2.0, zorder=5))
    if ghost: ax.add_patch(Rectangle((-2.4, -.9 - .4), .8, .8, fill=False, ec=MAS, lw=1.2, ls=(0, (4, 3)), alpha=.5, zorder=5))
    if setas == "todas":
        seta(ax, -2.15, zc, 0, -1.25, FC, lw=2.4, hw=.16, hl=.28); M(ax, -2.25, zc - 1.25, L("«M|m»«A|g»"), size=16, ha="right")
        seta(ax, -1.85, zc, 0, .3, FC, lw=2.2, hw=.14, hl=.24); M(ax, -1.75, zc + .05, L("«F|F_E»"), size=15)
        seta(ax, -2.0, zc + .42, 0, .95, FC, lw=2.2, hw=.14, hl=.24); M(ax, -1.85, zc + 1.2, L("«F|F_{mola}»"), size=15)
    elif setas == "extra":
        seta(ax, -2.15, zc + .42, 0, .55, FC, lw=2.2, hw=.14, hl=.24); M(ax, -2.3, zc + .8, L("-«K|k»«X|u»"), size=15, ha="right")
        seta(ax, -1.85, zc - .42, 0, -.45, HEAT, lw=2.2, hw=.14, hl=.24); M(ax, -1.7, zc - .75, L("-«H|b»«X|\\dot{u}»"), size=15)
fig, ax = topo("EXERCÍCIO 7 · O CUBO NO FLUIDO VISCOSO: ONDE ELE PARA")
cubo(ax)
ax.plot([-4.2, -4.2], [3.1, -2.2], color=GEO, lw=1.2, zorder=3); seta(ax, -4.2, -2.1, 0, -.2, GEO, lw=1.2, hw=.14, hl=.25); M(ax, -4.35, -2.4, L("«X|z»"), size=18, ha="right")
chave_v(ax, -2.75, 2.3, 3.1, GEO, size=16, lado=-1); M(ax, -3.05, 2.6, L("«G|L_0»"), size=17, ha="right")
chave_v(ax, -2.75, -.5, 2.3, X, size=16, lado=-1); M(ax, -3.05, .8, L("«X|\\Delta»"), size=18, ha="right")
dados(ax, ["«G|\\ell»=10\\,cm\\ \\cdot\\ «M|\\rho_c»=8\\,g/cm^3\\ \\cdot\\ «K|k»=40\\,N/m\\ \\cdot\\ «G|L_0»=0{,}5\\,m",
           "«M|\\rho_f»=1{,}25\\,g/cm^3\\ \\cdot\\ «H|b»=2\\,N\\cdot s/m\\ \\cdot\\ ‹1 cm PARA BAIXO, DO REPOUSO›"])
col(ax, ["«M|m»=«M|\\rho_c»«G|\\ell^3»=8000\\cdot(0{,}10)^3=8{,}0\\,kg",
         "«M|m»«A|g»=8{,}0\\cdot9{,}8=78{,}4\\,N",
         "«F|F_E»=«M|\\rho_f»«G|\\ell^3»«A|g»=1250\\cdot(0{,}10)^3\\cdot9{,}8=12{,}25\\,N",
         "«K|k»«X|\\Delta»=«M|m»«A|g»-«F|F_E»\\ \\Rightarrow\\ «X|\\Delta»=(78{,}4-12{,}25)/40",
         "\\qquad=66{,}15/40=1{,}654\\,m",
         "#«X|z_{eq}»=«G|L_0»+«X|\\Delta»=0{,}5+1{,}654=2{,}15\\,m",
         "✓ ‹CUBO TODO SUBMERSO: EMPUXO CONSTANTE,›",
         "‹SÓ MUDA O EQUILÍBRIO›"], nome="15")
salvar(fig, "15_E7-1_cubo_equilibrio.jpg")

fig, ax = topo("EXERCÍCIO 7 · O CUBO NO FLUIDO VISCOSO: O MOVIMENTO")
cubo(ax, zc=-1.0, setas="extra", ghost=True)
tr(ax, [-3.3, -.7], [-.9, -.9], GEO, lw=1.2, ls=(0, (4, 3))); M(ax, -.6, -1.0, L("«X|z_{eq}»"), size=15)
T(ax, -2.0, -2.65, "DESLOCAMENTO EXAGERADO ×10", ANG, size=12, ha="center", bold=False)
eixo(ax, -7, 0, 3.5, 1.3, rx="t", ry="«X|u»", hneg=1.3)
t = np.linspace(0, 30, 2000); u_ = np.exp(-.125 * t) * (np.cos(2.23 * t) + .056 * np.sin(2.23 * t))
tr(ax, -7 + t * 3.3 / 30, 1.1 * u_, X, lw=1.8)
for sg in (1, -1): tr(ax, -7 + t * 3.3 / 30, sg * 1.1 * np.exp(-.125 * t), HEAT, lw=1.5, ls=(0, (5, 4)))
ax.plot([-3.7, -3.7], [-.08, .08], color=DIM, lw=1.2); M(ax, -3.7, -.45, L("30\\,s"), size=12, ha="center")
col(ax, ["«M|m»«X|\\ddot{z}»=«M|m»«A|g»-«F|F_E»-«K|k»(«X|z»-«G|L_0»)-«H|b»«X|\\dot{z}»",
         "«X|u»=«X|z»-«X|z_{eq}»\\ \\Rightarrow\\ «M|m»«X|\\ddot{u}»+«H|b»«X|\\dot{u}»+«K|k»«X|u»=0",
         "«H|\\gamma»=«H|b»/2«M|m»=2/16=0{,}125\\,s^{-1}",
         "\\qquad\\ \\ «V|\\omega_0^2»=«K|k»/«M|m»=40/8{,}0=5\\,s^{-2}",
         "«V|\\omega_d»=\\sqrt{5-0{,}0156}=\\sqrt{4{,}984}=2{,}23\\,rad/s",
         "«X|u»=«H|e^{-\\gamma t}»(«X|C_1»\\cos«V|\\omega_d»t+«X|C_2»\\,\\mathrm{sen}\\,«V|\\omega_d»t);\\ \\ «X|u»(0)=«X|C_1»=0{,}01\\,m",
         "«X|\\dot{u}»(0)=-«H|\\gamma»«X|C_1»+«V|\\omega_d»«X|C_2»=0",
         "\\qquad\\ \\Rightarrow\\ «X|C_2»=«H|\\gamma»«X|C_1»/«V|\\omega_d»=0{,}056\\cdot0{,}01\\,m",
         "#«X|z»=2{,}15+0{,}01\\,e^{-0{,}125t}[\\cos2{,}23t+0{,}056\\,\\mathrm{sen}\\,2{,}23t]\\ \\ (m)",
         "✓ Q=«M|m»«V|\\omega_0»/«H|b»=8{,}0\\cdot\\sqrt{5}/2=8{,}9",
         "\\qquad\\ ‹METADE EM ›\\ln2/«H|\\gamma»=5{,}5\\,s"], nome="16")
salvar(fig, "16_E7-2_cubo_movimento.jpg")

# ════════ 17–18 E8 · atrito seco ════════
def seco(n_meio):
    xs, ts = [], []; x_ = .245; t0 = 0
    for n in range(n_meio):
        c = .0245 * (-1) ** n; tt = np.linspace(0, np.pi / 10, 120)
        xs.append(c + (x_ - c) * np.cos(10 * tt)); ts.append(t0 + tt); x_ = 2 * c - x_; t0 += np.pi / 10
    return np.concatenate(ts), np.concatenate(xs)
SXs, SYs = 5 / 1.6, 6.0
def painel_seco(ax, n, extra=False):
    eixo(ax, -6, 1, 5.0, 1.6, rx="t", ry="«X|x»", hneg=1.6)
    t, x = seco(n); tr(ax, -6 + t * SXs, 1 + x * SYs, X, lw=2.6)
    tr(ax, [-6, -6 + (n * np.pi / 10) * SXs], [1 + .0245 * SYs] * 2, GEO, lw=1, ls=(0, (3, 3)), alpha=.7)
    if extra:
        tt = np.linspace(0, 1.6, 600)
        for sg in (1, -1): tr(ax, -6 + tt * SXs, 1 + sg * np.clip(.245 - .049 * tt / (np.pi / 10), 0, None) * SYs, HEAT, lw=1.6, ls=(0, (5, 4)))
        g = .710; wd = np.sqrt(100 - g ** 2); xv = .245 * np.exp(-g * tt) * (np.cos(wd * tt) + g / wd * np.sin(wd * tt))
        tr(ax, -6 + tt * SXs, 1 + xv * SYs, X1, lw=1.6, alpha=.8)
        T(ax, -3.1, 2.75, "RETA", HEAT, size=13); T(ax, -1.9, 2.0, "EXPONENCIAL", X1, size=13)
def piso_seco(ax, xm, setas=True):
    banc(ax, -1.9, -6.9, -4.0 + xm * SYs, w=.7, rot="«M|m»", xfim=-.6, hach=True)
    tr(ax, [-4.0, -4.0], [-2.1, -.9], WH, lw=1, ls=(0, (4, 4)), alpha=.6); tr(ax, [-4.0 + .0245 * SYs] * 2, [-2.1, -.9], GEO, lw=1, ls=(0, (3, 3)), alpha=.8)
    if setas:
        bx = -4.0 + xm * SYs
        seta(ax, bx + .35, -1.35, .7, 0, FC, lw=2.2, hw=.15, hl=.25); M(ax, bx + 1.1, -1.45, L("-«K|k»«X|x»"), size=14)
        seta(ax, bx + .35, -1.8, .45, 0, HEAT, lw=2.2, hw=.15, hl=.25); M(ax, bx + .9, -1.9, L("«H|f»"), size=15)
fig, ax = topo("EXERCÍCIO 8 · ATRITO SECO: O PRIMEIRO MEIO PERÍODO")
painel_seco(ax, 1); piso_seco(ax, -.0673)
dados(ax, ["«M|m»=1\\,kg\\ \\cdot\\ «K|k»=100\\,N/m\\ \\cdot\\ \\mu=0{,}25\\ ‹(ESTÁTICO E CINÉTICO)›", "«X|x_0»=24{,}5\\,cm\\ \\cdot\\ ‹DO REPOUSO›"])
col(ax, ["«H|f»=\\mu«M|m»«A|g»=0{,}25\\cdot1\\cdot9{,}8=2{,}45\\,N\\ \\ ‹(CONTRA A VELOCIDADE)›",
         "‹INDO PARA A ESQUERDA: ›«M|m»«X|\\ddot{x}»=-«K|k»«X|x»+«H|f»=-«K|k»(«X|x»-«G|d»)",
         "\\qquad\\ «G|d»=«H|f»/«K|k»",
         "«G|d»=2{,}45/100=0{,}0245\\,m=2{,}45\\,cm",
         "‹MHS EM TORNO DE ›«X|x»=+«G|d»",
         "\\qquad\\ \\ «V|\\omega_0»=\\sqrt{«K|k»/«M|m»}=\\sqrt{100}=10\\,rad/s",
         "‹AMPLITUDE: ›24{,}5-2{,}45=22{,}05\\,cm",
         "\\qquad\\ \\to\\ ‹PARA EM ›2{,}45-22{,}05=-19{,}6\\,cm",
         "‹EM MEIO PERÍODO: ›\\pi/«V|\\omega_0»=0{,}314\\,s",
         "✓ ‹PERDEU ›2«G|d»=4{,}9\\,cm‹ EM MEIO PERÍODO›"], nome="17")
salvar(fig, "17_E8-1_meio_periodo.jpg")

fig, ax = topo("EXERCÍCIO 8 · ATRITO SECO: A ESCADA ATÉ PARAR")
painel_seco(ax, 5, extra=True); piso_seco(ax, 0.0, setas=False)
col(ax, ["‹VOLTANDO: CENTRO EM ›-«G|d»‹;  CADA MEIO PERÍODO TIRA 4,9 cm›",
         "24{,}5\\to19{,}6\\to14{,}7\\to9{,}8\\to4{,}9\\to0\\ \\ ‹(EXTREMOS)›",
         "‹EM 4,9 cm: ›«K|k»«X|x»=100\\cdot0{,}049=4{,}9\\,N>2{,}45\\,N\\to‹ AINDA ANDA›",
         "‹EM 0: ›«K|k»«X|x»=0\\leq\\mu«M|m»«A|g»\\ \\to\\ ‹PARA DE VEZ›",
         "#t=5\\cdot\\pi/«V|\\omega_0»=5\\cdot0{,}314=1{,}57\\,s",
         "⚠ ‹SECO: CAI EM LINHA RETA E PARA;›",
         "‹VISCOSO: CAI EM EXPONENCIAL E NUNCA PARA›",
         "✓ 24{,}5=5\\cdot4{,}9‹: O ÚLTIMO MEIO PERÍODO TERMINA NO CENTRO›"], nome="18")
salvar(fig, "18_E8-2_escada.jpg")

# ════════ 19–20 E9 · a mão ════════
def mao(ax, zA=0.0, zm=0.0, F=False):
    hy = 2.7 - zA
    ax.add_patch(FancyBboxPatch((-6.75, hy - .05), .9, .45, boxstyle="round,pad=0,rounding_size=.18", fill=False, ec=GEO, lw=1.8, zorder=5))
    for i in range(4): ax.plot([-6.65 + .2 * i, -6.65 + .2 * i], [hy + .4, hy + .6], color=GEO, lw=1.6, zorder=5)
    T(ax, -7.1, hy + .2, "A", GEO, size=12, ha="center")
    my = .2 - zm
    mola(ax, hy - .05, my + .35, -6.3, n=10, amp=.13, vertical=True)
    ax.add_patch(FancyBboxPatch((-6.65, my - .35), .7, .7, boxstyle="round,pad=0,rounding_size=.05", fc=BLOCO, ec=MAS, lw=2.0, zorder=5))
    M(ax, -6.3, my - .1, L("«M|m»"), size=18, ha="center", z=7); T(ax, -7.1, my + .35, "B", GEO, size=12, ha="center")
    seta(ax, -5.65, hy + .45, 0, -.45, X1, lw=2.0, hw=.13, hl=.22); M(ax, -5.55, hy + .05, L("«X1|z_A»"), size=15)
    if F: seta(ax, -6.3, hy + .7, 0, .0, FC, lw=1); seta(ax, -5.95, hy - .05, 0, -.75, FC, lw=2.4, hw=.15, hl=.25); M(ax, -5.8, hy - .75, L("«F|F»"), size=17)
fig, ax = topo("EXERCÍCIO 9 · A MÃO QUE SACODE A MOLA")
mao(ax, .03, .05)
eixo(ax, -5, .5, 4.2, 1.2, rx="t", ry="«X|z»", hneg=1.2)
t = np.linspace(0, 3, 1200); w9, w09, a9 = 2 * np.pi, np.sqrt(160), .0664
tr(ax, -5 + t * 1.35, .5 + 10 * .05 * np.sin(w9 * t), X1, lw=1.6, alpha=.85)
tr(ax, -5 + t * 1.35, .5 + 10 * a9 * (np.sin(w9 * t) - w9 / w09 * np.sin(w09 * t)), X, lw=2.6)
M(ax, -1.4, 1.6, L("«X|z»"), size=16); M(ax, -1.0, .95, L("«X1|z_A»"), size=15)
dados(ax, ["«K|k»=80\\,N/m\\ \\cdot\\ «M|m»=0{,}5\\,kg\\ \\cdot\\ «X|A»=5\\,cm\\ \\cdot\\ ‹PERÍODO 1 s›", "‹PARTE DO EQUILÍBRIO EM REPOUSO · SEM ATRITO›"])
col(ax, ["«X1|z_A»=«X|A»\\,\\mathrm{sen}\\,«V|\\omega»t,\\ \\ «V|\\omega»=2\\pi/(1\\,s)=6{,}28\\,rad/s",
         "«M|m»«X|\\ddot{z}»=-«K|k»(«X|z»-«X1|z_A»)",
         "\\qquad\\ \\Rightarrow\\ «X|\\ddot{z}»+«V|\\omega_0^2»«X|z»=«V|\\omega_0^2»«X|A»\\,\\mathrm{sen}\\,«V|\\omega»t",
         "«V|\\omega_0^2»=«K|k»/«M|m»=160\\,s^{-2}",
         "\\qquad\\ \\ «X|z_p»=«X|a»\\,\\mathrm{sen}\\,«V|\\omega»t\\ \\Rightarrow\\ -«V|\\omega^2»«X|a»+«V|\\omega_0^2»«X|a»=«V|\\omega_0^2»«X|A»",
         "«X|a»=«V|\\omega_0^2»«X|A»/(«V|\\omega_0^2»-«V|\\omega^2»)",
         "\\qquad=160\\cdot0{,}05/(160-39{,}5)=8/120{,}5=0{,}0664\\,m",
         "«X|z»=«X|a»\\,\\mathrm{sen}\\,«V|\\omega»t+«X|C»\\,\\mathrm{sen}\\,«V|\\omega_0»t+«X|D»\\cos«V|\\omega_0»t",
         "\\qquad\\ \\ «X|z»(0)=«X|D»=0",
         "«X|\\dot{z}»(0)=«X|a»«V|\\omega»+«X|C»«V|\\omega_0»=0\\ \\Rightarrow\\ «X|C»=-«X|a»«V|\\omega»/«V|\\omega_0»=-0{,}497«X|a»",
         "#«X|z»=0{,}0664[\\mathrm{sen}\\,6{,}28t-0{,}497\\,\\mathrm{sen}\\,12{,}6t]\\ \\ (m)"], nome="19")
salvar(fig, "19_E9-1_mao.jpg")

fig, ax = topo("EXERCÍCIO 9 · A FORÇA NA MÃO, E O QUE O ATRITO FARIA")
mao(ax, .03, .05, F=True)
eixo(ax, -5, -1, 4.2, 2.9, rx="t", ry="«F|F»")
Ft = 4.9 + 1.31 * np.sin(w9 * t) - 2.64 * np.sin(w09 * t)
tr(ax, [-5, -1], [-1 + 4.9 * .3] * 2, FC, lw=1.4, ls=(0, (5, 4)), alpha=.7); M(ax, -.95, -1 + 4.9 * .3 - .05, L("«M|m»«A|g»"), size=14)
tr(ax, -5 + t * 1.35, -1 + Ft * .3, FC, lw=2.6)
col(ax, ["«F|F»=‹(TRAÇÃO NA PONTA A)›=«M|m»«A|g»+«K|k»(«X|z»-«X1|z_A»)",
         "«X|z»-«X1|z_A»=(«X|a»-«X|A»)\\,\\mathrm{sen}\\,«V|\\omega»t-«X|a»(«V|\\omega»/«V|\\omega_0»)\\,\\mathrm{sen}\\,«V|\\omega_0»t",
         "«F|F»=4{,}9+80\\cdot0{,}0164\\,\\mathrm{sen}\\,6{,}28t-80\\cdot0{,}0664\\cdot0{,}497\\,\\mathrm{sen}\\,12{,}6t",
         "#«F|F»=4{,}9+1{,}31\\,\\mathrm{sen}\\,6{,}28t-2{,}64\\,\\mathrm{sen}\\,12{,}6t\\ \\ (N)",
         "‹COM ATRITO: O TERMO EM ›«V|\\omega_0»‹ MORRE COMO ›«H|e^{-\\gamma t}»",
         "‹FICA ›«X|z»=0{,}0664\\,\\mathrm{sen}\\,6{,}28t‹: EM FASE COM A MÃO (›«V|\\omega»<«V|\\omega_0»‹)›",
         "✓ «V|\\omega»\\to0:\\ «X|a»\\to«X|A»\\ \\ ‹(O BLOCO COPIA A MÃO)›"], nome="20")
salvar(fig, "20_E9-2_forca_mao.jpg")

# ════════ 21–22 E10 · empurrão que se apaga ════════
w10 = 2 * np.pi; b10 = w10
xe = lambda t, b=b10: (np.exp(-b * t) - np.cos(w10 * t) + b / w10 * np.sin(w10 * t)) / (1 + (b / w10) ** 2)
fig, ax = topo("EXERCÍCIO 10 · O EMPURRÃO QUE SE APAGA")
banc(ax, 1.75, -6.9, -5.1, w=.55, rot="«M|m»", xfim=-3.0)
seta(ax, -4.8, 2.02, .55, 0, FC, lw=2.4, hw=.16, hl=.26); M(ax, -4.15, 1.92, L("«F|F»"), size=17)
eixo(ax, -3, 1.6, 2.4, .9, rx="t", ry="«F|F»")
t = np.linspace(0, 2.3, 400); tr(ax, -3 + t, 1.6 + .8 * np.exp(-b10 * t / 2.2), FC, lw=2.2)
eixo(ax, -6, -1, 5.0, 1.2, rx="t", ry="«X|x»", hneg=1.2)
t = np.linspace(0, 2.5, 800); tr(ax, -6 + t * 2, -1 + xe(t) * 1.4, X, lw=2.6)
dados(ax, ["‹SEM ATRITO ›\\cdot\\ «M|m»,\\ «V|\\omega_0»\\ \\cdot\\ «F|F»=«F|F_0»e^{-\\beta t}", "‹PARTE DO REPOUSO NO EQUILÍBRIO›"])
col(ax, ["«M|m»«X|\\ddot{x}»+«K|k»«X|x»=«F|F_0»e^{-\\beta t};\\ \\ «X|x»(0)=0,\\ «X|\\dot{x}»(0)=0",
         "«X|x_p»=«X|C»e^{-\\beta t}\\ \\Rightarrow\\ «M|m»«F|\\beta^2»«X|C»+«K|k»«X|C»=«F|F_0»",
         "«X|C»=«F|F_0»/(«M|m»«F|\\beta^2»+«K|k»)=«F|F_0»/(«M|m»(«F|\\beta^2»+«V|\\omega_0^2»))",
         "«X|x»=«X|C»e^{-\\beta t}+«X|D_1»\\cos«V|\\omega_0»t+«X|D_2»\\,\\mathrm{sen}\\,«V|\\omega_0»t",
         "«X|x»(0)=«X|C»+«X|D_1»=0\\ \\Rightarrow\\ «X|D_1»=-«X|C»",
         "«X|\\dot{x}»(0)=-«F|\\beta»«X|C»+«V|\\omega_0»«X|D_2»=0\\ \\Rightarrow\\ «X|D_2»=«F|\\beta»«X|C»/«V|\\omega_0»",
         "#«X|x»=«F|F_0»/(«M|m»(«V|\\omega_0^2»+«F|\\beta^2»))\\cdot[e^{-\\beta t}-\\cos«V|\\omega_0»t+(«F|\\beta»/«V|\\omega_0»)\\,\\mathrm{sen}\\,«V|\\omega_0»t]"], nome="21")
salvar(fig, "21_E10-1_empurrao.jpg")

fig, ax = topo("EXERCÍCIO 10 · O QUE SOBRA DEPOIS DO EMPURRÃO")
eixo(ax, -6, 1, 5.0, 1.2, rx="t", ry="«X|x»", hneg=1.2)
t = np.linspace(0, 4.8, 1500); tr(ax, -6 + t, 1 + xe(t) * 1.4, X, lw=2.4)
Ar = 1 / np.sqrt(2) * 1.4; chave_v(ax, -1.4, 1, 1 + Ar, X, size=14, lado=1); M(ax, -.95, 1 + Ar / 2 - .1, L("«X|A_{sobra}»"), size=14)
for i, (nm, b) in enumerate((("«F|\\beta»\\to0", 1e-4), ("«F|\\beta»=«V|\\omega_0»", w10), ("«F|\\beta»\\to\\infty", 60.0))):
    ox = -7.0 + 2.25 * i
    eixo(ax, ox, -2.4, 1.9, 1.25, rx=None, ry=None)
    tt = np.linspace(0, 1.85, 400)
    if b > 50: f_ = np.where(tt < .05, 1.2, 0); x_ = .55 * np.sin(w10 * tt)
    else: f_ = .5 * np.exp(-b * tt); x_ = .5 * xe(tt, b) if b > 1 else .5 * (1 - np.cos(w10 * tt))
    tr(ax, ox + tt, -2.4 + f_, FC, lw=1.6, alpha=.8); tr(ax, ox + tt, -2.4 + x_, X, lw=2.0)
    M(ax, ox + .95, -.95, L(nm), size=15, ha="center")
col(ax, ["t\\to\\infty:\\ e^{-\\beta t}\\to0,\\ ‹SOBRA ›«X|C»[-\\cos«V|\\omega_0»t+(«F|\\beta»/«V|\\omega_0»)\\,\\mathrm{sen}\\,«V|\\omega_0»t]",
         "‹AMPLITUDE QUE SOBRA: ›«X|C»\\sqrt{1+«F|\\beta^2»/«V|\\omega_0^2»}",
         "\\qquad=«F|F_0»/(«M|m»«V|\\omega_0»\\sqrt{«V|\\omega_0^2»+«F|\\beta^2»})",
         "«F|\\beta»\\to0:\\ «X|x»=(«F|F_0»/«K|k»)(1-\\cos«V|\\omega_0»t),\\ ‹VAI ATÉ ›2«F|F_0»/«K|k»",
         "«F|\\beta»\\to\\infty‹ COM ›«F|F_0»/«F|\\beta»=«F|J»:\\ «X|x»=(«F|J»/«M|m»«V|\\omega_0»)\\,\\mathrm{sen}\\,«V|\\omega_0»t",
         "«F|\\beta»=«V|\\omega_0»:\\ ‹SOBRA ›«F|F_0»/(\\sqrt{2}«K|k»)=71\\,\\%‹ DE ›«F|F_0»/«K|k»",
         "✓ ‹SEM ATRITO, O QUE SOBRA NUNCA MORRE:›",
         "‹É UM TRANSIENTE SEM FREIO›"], nome="22")
salvar(fig, "22_E10-2_sobra.jpg")

# ════════ 23–24 E11 · quem paga a conta ════════
m11, k11, b11, F11 = .2, 80., .4, .5; w11 = 18.0
A11 = F11 / np.sqrt((k11 - m11 * w11 ** 2) ** 2 + (b11 * w11) ** 2); d11 = np.arctan2(b11 * w11, k11 - m11 * w11 ** 2)
C11, S11 = A11 * np.cos(d11), A11 * np.sin(d11)
fig, ax = topo("EXERCÍCIO 11 · QUEM PAGA A CONTA: SÓ A PARTE EM QUADRATURA")
t = np.linspace(0, 2 * 2 * np.pi / w11, 600); sxt = 2.8 / t[-1]; sk = 1.0 / A11
eixo(ax, -7, 1, 2.8, 1.5, rx="t", ry="«X|x»", hneg=1.3)
tr(ax, -7 + t * sxt, 1 + .45 * np.cos(w11 * t) * 2, FC, lw=1.2, alpha=.7)
tr(ax, -7 + t * sxt, 1 + C11 * np.cos(w11 * t) * sk, X1, lw=1.8); tr(ax, -7 + t * sxt, 1 + S11 * np.sin(w11 * t) * sk, X2, lw=1.8)
tr(ax, -7 + t * sxt, 1 + A11 * np.cos(w11 * t - d11) * sk, X, lw=2.6)
eixo(ax, -3.4, .4, 2.8, 2.0, rx="t", ry="«C|P»", hneg=.6)
Pc = -C11 * w11 * F11 * np.sin(w11 * t) * np.cos(w11 * t); Ps = S11 * w11 * F11 * np.cos(w11 * t) ** 2; sP = 1.6 / Ps.max()
tr(ax, -3.4 + t * sxt, .4 + Pc * sP, X1, lw=1.4, alpha=.8); tr(ax, -3.4 + t * sxt, .4 + Ps * sP, CIA, lw=2.4)
tr(ax, [-3.4, -.6], [.4 + Ps.mean() * sP] * 2, CIA, lw=1.4, ls=(0, (5, 4))); M(ax, -.55, .4 + Ps.mean() * sP - .05, L("«C|\\langle P\\rangle»"), size=15)
O = np.array([-6.8, -1.9]); Lh = 1.6; hx, vy = Lh * np.cos(d11), Lh * np.sin(d11)
ax.plot([O[0], O[0] + hx], [O[1]] * 2, color=KM, lw=2.2); ax.plot([O[0] + hx] * 2, [O[1], O[1] + vy], color=HEAT, lw=2.2); ax.plot([O[0], O[0] + hx], [O[1], O[1] + vy], color=FC, lw=2.6)
ax.add_patch(Arc(O, .8, .8, theta1=0, theta2=np.degrees(d11), color=ANG, lw=1.6)); M(ax, O[0] + .5, O[1] + .05, L("«P|\\delta»"), size=15)
M(ax, O[0] + hx + .1, O[1] + vy / 2 - .1, L("«H|b»«V|\\omega»«X|A»"), size=14); M(ax, O[0] + .2, O[1] + vy / 2 + .15, L("«F|F_0»"), size=14)
dados(ax, ["«M|m»=0{,}20\\,kg\\ \\cdot\\ «K|k»=80\\,N/m\\ \\cdot\\ «H|b»=0{,}40\\,kg/s\\ \\cdot\\ «F|F_0»=0{,}50\\,N"], y1=-2.55)
col(ax, ["«X|x»=«X1|C»\\cos«V|\\omega»t+«X2|S»\\,\\mathrm{sen}\\,«V|\\omega»t,\\ \\ «F|F»=«F|F_0»\\cos«V|\\omega»t",
         "«C|P»=«F|F»«X|\\dot{x}»=«F|F_0»\\cos«V|\\omega»t\\cdot(-«X1|C»«V|\\omega»\\,\\mathrm{sen}\\,«V|\\omega»t+«X2|S»«V|\\omega»\\cos«V|\\omega»t)",
         "«C|P»=-«X1|C»«V|\\omega»«F|F_0»\\,\\mathrm{sen}\\,«V|\\omega»t\\cos«V|\\omega»t+«X2|S»«V|\\omega»«F|F_0»\\cos^2«V|\\omega»t",
         "\\langle\\mathrm{sen}\\,«V|\\omega»t\\cos«V|\\omega»t\\rangle=0,\\ \\ \\langle\\cos^2«V|\\omega»t\\rangle=\\frac{1}{2}",
         "#«C|\\langle P\\rangle»=\\frac{1}{2}«V|\\omega»«F|F_0»«X2|S»",
         "«X2|S»=«X|A»\\,\\mathrm{sen}\\,«P|\\delta»=«X|A»\\cdot«H|b»«V|\\omega»«X|A»/«F|F_0»=«H|b»«V|\\omega»«X|A^2»/«F|F_0»",
         "«C|\\langle P\\rangle»=\\frac{1}{2}«V|\\omega»«F|F_0»\\cdot«H|b»«V|\\omega»«X|A^2»/«F|F_0»=\\frac{1}{2}«H|b»«V|\\omega^2»«X|A^2»=\\langle«H|b»«V|v^2»\\rangle",
         "✓ «V|\\omega_0»:\\ «C|\\langle P\\rangle»=«F|F_0^2»/2«H|b»=0{,}50^2/(2\\cdot0{,}40)=0{,}31\\,W",
         "\\qquad\\ \\ «V|\\omega»=40:\\ 1{,}4\\,mW"], nome="23")
salvar(fig, "23_E11-1_quadratura.jpg")

fig, ax = topo("EXERCÍCIO 11 · O FATOR DE QUALIDADE FORA DO RITMO")
eixo(ax, -6, -2, 5.0, 4.2, rx="«V|\\omega»", ry="Q")
w_ = np.linspace(3.2, 60, 800); Qw = (w_ ** 2 + 400) / (4 * w_); sQ = 4.0 / 30
tr(ax, -6 + w_ / 12, -2 + np.minimum(Qw, 30) * sQ, WH, lw=3)
for ww, qq, txt in ((20, 10, "Q=10"), (40, 12.5, "12{,}5")):
    marca(ax, -6 + ww / 12, -2 + qq * sQ, txt, WH, dx=-.1, dy=.25, ha="center"); tr(ax, [-6 + ww / 12] * 2, [-2, -2 + qq * sQ], GEO, lw=1, ls=(0, (3, 3)), alpha=.6)
    M(ax, -6 + ww / 12, -2.45, L(f"{ww}"), size=13, ha="center")
dados(ax, ["«M|m»=0{,}20\\,kg\\ \\cdot\\ «K|k»=80\\,N/m\\ \\cdot\\ «H|b»=0{,}40\\,kg/s\\ \\cdot\\ «F|F_0»=0{,}50\\,N"])
col(ax, ["\\langle E\\rangle=\\langle\\frac{1}{2}«M|m»«X|\\dot{x}^2»\\rangle+\\langle\\frac{1}{2}«K|k»«X|x^2»\\rangle=\\frac{1}{4}«M|m»«V|\\omega^2»«X|A^2»+\\frac{1}{4}«K|k»«X|A^2»",
         "\\qquad=\\frac{1}{4}«M|m»(«V|\\omega^2»+«V|\\omega_0^2»)«X|A^2»",
         "‹PERDA POR CICLO = ›«C|\\langle P\\rangle»«V|T»=\\frac{1}{2}«H|b»«V|\\omega^2»«X|A^2»\\cdot2\\pi/«V|\\omega»=\\pi«H|b»«V|\\omega»«X|A^2»",
         "Q(«V|\\omega»)=2\\pi\\langle E\\rangle/‹(PERDA POR CICLO)›",
         "\\qquad=2\\pi\\cdot\\frac{1}{4}«M|m»(«V|\\omega^2»+«V|\\omega_0^2»)«X|A^2»/(\\pi«H|b»«V|\\omega»«X|A^2»)",
         "#Q(«V|\\omega»)=«M|m»(«V|\\omega^2»+«V|\\omega_0^2»)/(2«H|b»«V|\\omega»)",
         "«V|\\omega»=«V|\\omega_0»:\\ Q=«M|m»\\cdot2«V|\\omega_0^2»/(2«H|b»«V|\\omega_0»)=«M|m»«V|\\omega_0»/«H|b»",
         "«V|\\omega»=40:\\ Q=0{,}20\\cdot(1600+400)/(2\\cdot0{,}40\\cdot40)",
         "\\qquad=400/32=12{,}5",
         "✓ Q(«V|\\omega»)=\\frac{1}{2}(«V|\\omega»/«V|\\omega_0»+«V|\\omega_0»/«V|\\omega»)\\cdot«M|m»«V|\\omega_0»/«H|b»\\geq«M|m»«V|\\omega_0»/«H|b»"], nome="24")
salvar(fig, "24_E11-2_Q_fora.jpg")

# ════════ 25–26 E12 · diapasão ════════
fig, ax = topo("EXERCÍCIO 12 · O DIAPASÃO: O DESAFIO")
diapasao(ax, -4.6, .9, s=.7, boca=+1); T(ax, -2.6, 2.0, "440 Hz · Q = 1.000", WH, size=16)
eixo(ax, -6, -2, 4.4, 3.0, rx="t", ry="E")
t = np.linspace(0, 6, 600); sxE = 4.0 / 6
tr(ax, -6 + t * sxE, -2 + 2.6 * np.exp(-t / .362), WH, lw=2.6)
tr(ax, [-6 + .362 * sxE] * 2, [-2, -2 + 2.6 * np.exp(-1)], GEO, lw=1, ls=(0, (3, 3))); marca(ax, -6 + .362 * sxE, -2 + 2.6 * np.exp(-1), "37\\,\\%", WH, dx=.12, dy=.1)
M(ax, -6 + .362 * sxE, -2.45, L("«V|\\tau_E»"), size=15, ha="center"); M(ax, -6 + 5 * sxE, -2.45, L("5{,}0\\,s"), size=13, ha="center")
ax.add_patch(Rectangle((-1.15, -2.0), .3, 3.0, fill=False, ec=WH, lw=1.2, zorder=5))
for db, txt in ((0, "0\\,dB"), (-4.3, "-4{,}3"), (-60, "-60\\,dB")):
    yy = 1.0 + 3.0 * db / 60; ax.plot([-1.2, -.8], [yy, yy], color=WH, lw=1.3); M(ax, -.7, yy - .08, L(txt), size=12)
yc = 1.0 + 3.0 * (-10 * np.log10(np.e) * 2.0 / .362) / 60; ax.add_patch(Polygon([[-1.2, yc], [-1.42, yc + .1], [-1.42, yc - .1]], closed=True, fc=TURQ, zorder=6)); T(ax, -1.5, yc, "t = 2 s", TURQ, size=11, ha="right", bold=False)
col(ax, ["«V|f_0»=440\\,Hz\\ \\Rightarrow\\ «V|\\omega_0»=2\\pi\\cdot440=2.765\\,rad/s",
         "E=E_0\\,e^{-t/\\tau_E},\\ \\ «V|\\tau_E»=«M|m»/«H|b»=Q/«V|\\omega_0»",
         "#«V|\\tau_E»=1000/2.765=0{,}362\\,s",
         "#‹IDAS E VOLTAS: ›«V|f_0»«V|\\tau_E»=440\\cdot0{,}362=159",
         "60\\,dB:\\ e^{-t/\\tau_E}=10^{-6}",
         "\\qquad\\ \\Rightarrow\\ t=«V|\\tau_E»\\ln10^6=0{,}362\\cdot13{,}8=5{,}0\\,s",
         "✓ ‹OUTRO CAMINHO: ›Q/2\\pi=1000/6{,}28=159"], nome="25")
salvar(fig, "25_E12-1_desafio.jpg")

fig, ax = topo("EXERCÍCIO 12 · O DIAPASÃO: POR QUE O SEGUNDO SÓ CANTA SE FOR IGUALZINHO")
diapasao(ax, -4.4, 1.5, s=.55, boca=+1, rot="440 Hz"); diapasao(ax, -1.5, 1.5, s=.55, boca=-1, clipe=True, rot="439 Hz")
T(ax, -.75, 2.3, "21,5 %", X, size=16)
eixo(ax, -6, -2, 5.0, 3.0, rx="«V|f»", ry="«X|A»/«X|A(f_0)»")
f = np.linspace(438, 442, 4000); u = f / 440
Ar = lambda u, Q: (1 / Q) / np.sqrt((1 - u ** 2) ** 2 + (u / Q) ** 2)
tr(ax, -6 + (f - 438) * 1.2, -2 + Ar(u, 1000) * 2.6, X, lw=2.6)
tr(ax, -6 + (f - 438) * 1.2, -2 + np.minimum(Ar(u, 10), 1.02) * 2.6, X1, lw=1.6, ls=(0, (2, 3)))
hh = -2 + 2.6 / np.sqrt(2); ax.plot([-6 + 1.78 * 1.2, -6 + 2.22 * 1.2], [hh, hh], color=VEL, lw=2); M(ax, -6 + 2.6 * 1.2, hh - .05, L("«V|\\Delta{}f»=0{,}44\\,Hz"), size=14)
marca(ax, -6 + 1 * 1.2, -2 + Ar(439 / 440, 1000) * 2.6, "0{,}215", X, dx=-.1, dy=.15, ha="right")
for ff in (439, 440, 441): ax.plot([-6 + (ff - 438) * 1.2] * 2, [-2.08, -1.92], color=DIM, lw=1.2); M(ax, -6 + (ff - 438) * 1.2, -2.45, L(str(ff)), size=13, ha="center")
T(ax, -1.3, .75, "Q = 10", X1, size=12, bold=False)
col(ax, ["«V|\\Delta{}f»=«V|f_0»/Q=440/1000=0{,}44\\,Hz",
         "\\qquad\\ \\ «V|\\Delta\\omega»\\cdot«V|\\tau_E»=(«V|\\omega_0»/Q)\\cdot(Q/«V|\\omega_0»)=1",
         "«X|A»/«X|A(f_0)»=(1/Q)/\\sqrt{(1-«V|u^2»)^2+(«V|u»/Q)^2},\\ \\ «V|u»=«V|f»/«V|f_0»",
         "439\\,Hz:\\ «V|u»=0{,}99773",
         "\\qquad\\ \\ 1-«V|u^2»=0{,}00454;\\ \\ («V|u»/Q)^2=0{,}00000100",
         "\\sqrt{0{,}0000206+0{,}0000010}=\\sqrt{0{,}0000216}=0{,}00465",
         "#«X|A»/«X|A(f_0)»=0{,}001/0{,}00465=0{,}215=21{,}5\\,\\%",
         "‹ENERGIA: ›0{,}215^2=0{,}046\\ \\to\\ ‹MENOS DE 5 %›",
         "⚠ Q=10:\\ ‹O MESMO 1 Hz DÁ 100,1 %›",
         "‹(O PICO DE A FICA UM POUCO ABAIXO DE ›«V|f_0»‹)›",
         "✓ 1/\\sqrt{1+(2(«V|f»-«V|f_0»)/«V|\\Delta{}f»)^2}",
         "\\qquad=1/\\sqrt{1+(2\\cdot1/0{,}44)^2}=1/\\sqrt{1+4{,}55^2}=0{,}215"], nome="26")
salvar(fig, "26_E12-2_igualzinho.jpg")

# ════════ 27 S1 ════════
fig, ax = tela("A RECEITA, DE VOLTA")
receita(ax, y_top=1.55, dy=1.0, tags=[["RATO", "Q = 10", "CUBO", "ATRITO SECO", "MÃO"], ["OITO CICLOS", "RATO", "TRÊS VEZES O ATRITO", "TRANCO CRÍTICO", "CUBO"],
                                        ["GOTINHA", "MÃO", "EMPURRÃO"], ["OITO CICLOS", "Q = 10", "QUEM PAGA A CONTA", "DIAPASÕES"]])
M(ax, 0, -3.28, L("«V|\\Delta{}f»=«V|f_0»/Q"), size=32, ha="center"); moldura(ax, -1.6, -3.5, 1.6, -2.8, cor=TURQ)
salvar(fig, "27_S1_receita_volta.jpg")

# ════════ 28 S2 prévia ════════
fig, ax = tela(None)
T(ax, 0, 2.6, "E SE DOIS OSCILADORES ESTIVEREM LIGADOS?", WH, size=30, ha="center")
ax.plot([-3.2, 3.2], [1.9, 1.9], color=STEEL, lw=3)
for px, th in ((-1.6, 18), (1.6, -3)):
    a = np.radians(th); bx, by = px + 2.6 * np.sin(a), 1.9 - 2.6 * np.cos(a)
    ax.plot([px, bx], [1.9, by], color=GEO, lw=2); ax.add_patch(Circle((bx, by), .3, fc=BLOCO, ec=MAS, lw=2.2, zorder=5))
    if px < 0: ml = (px + 1.4 * np.sin(a), 1.9 - 1.4 * np.cos(a))
    else: mr = (px + 1.4 * np.sin(a), 1.9 - 1.4 * np.cos(a))
mola(ax, ml[0], mr[0], (ml[1] + mr[1]) / 2, n=8, amp=.1, cor=KM, lw=2)
ax.add_patch(FancyBboxPatch((-4.6, -3.0), 9.2, .75, boxstyle="round,pad=0,rounding_size=.12", fc=PANEL, ec=TURQ, lw=1.6, zorder=5))
T(ax, 0, -2.62, "VAMOS VER NO MÓDULO DE OSCILADORES ACOPLADOS", WH, size=22, ha="center", z=6)
salvar(fig, "28_S2_previa_acoplados.jpg")

fs = sorted(f for f in OUT.glob("[0-9][0-9]_*.jpg") if not f.name.startswith("00_"))
if fs and not SO:
    th = [Image.open(f).resize((480, 270)) for f in fs]; cols = 4; rows = (len(th) + cols - 1) // cols
    folha = Image.new("RGB", (cols * 480, rows * 270), "#05121A")
    for i, im in enumerate(th): folha.paste(im, ((i % cols) * 480, (i // cols) * 270))
    folha.save(OUT / "00_folha_contato_v1.jpg", quality=90); print("ok folha")
print("LARGAS (passam de x = 7,6):", LARG); print("ROLAGEM:", ROL)
