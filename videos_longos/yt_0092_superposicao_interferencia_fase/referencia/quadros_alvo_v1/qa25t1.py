"""Quadros-alvo v1 do yt_0092 · FÍSICA II · EP. 20 · Superposição, interferência e diferença de fase.
Amostra em matplotlib (posição, tamanho, cor) em unidades do Manim (1 u = 120 px, origem no centro).
Números pelas fórmulas exatas da proposta §(c) (verifica_25t1.py, 39/39). O quadro 01 é AMOSTRA em mplot3d do que o Three.js faz (campo de altura).
Uso: python3 qa25t1.py <pasta_saida> [prefixo ...]"""
import sys
from pathlib import Path
exec(open(Path(__file__).resolve().parent / "base25.py").read())
from mpl_toolkits.mplot3d import Axes3D, proj3d  # noqa: F401
from matplotlib.colors import LinearSegmentedColormap
LIMA = "#B4F05A"; CIANO = "#35D9FF"; HEAT = "#FF5A36"; CONTA = "#2A3442"
PI = "\\pi"; W = "\\omega"; LA = "\\lambda"; DL = "\\delta"


def nm(s): return s.replace(",", "{,}")


def coluna(ax, linhas, x=COLX, size=24):
    for parts, y in linhas:
        M(ax, x, y - .12, parts, size=size)


def topo(ax, txt, size=24, cor=WH): T(ax, 0, 3.05, txt, cor, size=size, ha="center")
def leg(ax, x, y, txt, size=11, cor=GEO): T(ax, x, y, txt, cor, size=size, bold=False, alpha=.85)


CARD = [[("@CONSTRUTIVA: CRISTA COM CRISTA", WH)], [("\\Delta r = n", GEO), (LA, LIMA)],
        [("@DESTRUTIVA: CRISTA COM VALE", WH)], [("\\Delta r = (n+\\frac{1}{2})", GEO), (LA, LIMA)]]
CARD_S = [[("@CONSTRUTIVA: ", WH), ("\\Delta r = n", GEO), (LA, LIMA)], [("@DESTRUTIVA: ", WH), ("\\Delta r = (n+\\frac{1}{2})", GEO), (LA, LIMA)]]

# ── bancada (u): 1 u = 3,0 cm ──
F1 = (-6.0, -2.8); F2 = (-2.0, -2.8); LAMU = 2.0; KU = 2 * np.pi / LAMU
RECT = (-7.2, -3.4, -0.8, 3.3)
def pos_boia(r1, r2):
    x = (r1 ** 2 - r2 ** 2) / (4 * 6.0); y = np.sqrt(r1 ** 2 - (x + 6) ** 2)
    return -4 + x / 3, -2.8 + y / 3
BOIAS = {"Q": pos_boia(15, 15), "R": pos_boia(15, 17), "P": pos_boia(15, 18)}
IVAL = {"Q": 4, "R": 1, "P": 0}


def campo_I(extra=0.0, nx=640, ny=620):
    xs = np.linspace(RECT[0], RECT[2], nx); ys = np.linspace(RECT[1], RECT[3], ny); XX, YY = np.meshgrid(xs, ys)
    r1 = np.hypot(XX - F1[0], YY - F1[1]); r2 = np.hypot(XX - F2[0], YY - F2[1])
    d = KU * (r2 - r1) + extra
    return XX, YY, r2 - r1, 4 * np.cos(d / 2) ** 2


CMAP = LinearSegmentedColormap.from_list("int", ["#06161F", "#0E3E4C", CIANO])


def cuba(ax, mapa=False, extra=0.0, rect=RECT, fontes=True, hip=False, escala_cor=False, z=1.2):
    x0, y0, x1, y1 = rect
    if mapa:
        XX, YY, DR, I = campo_I(extra)
        ax.imshow(I, extent=(RECT[0], RECT[2], RECT[1], RECT[3]), origin="lower", cmap=CMAP, vmin=0, vmax=4, zorder=z, aspect="auto")
        if hip:
            for lv, ls, al in [(-3, (0, (5, 4)), .9), (3, (0, (5, 4)), .9), (-1, (0, (5, 4)), .9), (1, (0, (5, 4)), .9)]:
                pass
            cs = ax.contour(XX, YY, DR, levels=[-3, -1, 1, 3] if extra == 0 else [], colors=[GEO], linewidths=1.0, linestyles="dashed", alpha=.8, zorder=2)
            ax.contour(XX, YY, DR, levels=[-2, 0, 2], colors=[WH], linewidths=.8, alpha=.35, zorder=2)
        if escala_cor:
            g = np.linspace(0, 1, 100)[None, :]
            ax.imshow(g, extent=(-7.2, -4.4, -3.75, -3.62), cmap=CMAP, zorder=6, aspect="auto")
            T(ax, -7.3, -3.68, "0", GEO, size=11, ha="right"); T(ax, -4.3, -3.68, "4", GEO, size=11, ha="left"); T(ax, -5.8, -3.95 + .02, "I / I₀ (RELATIVA)", GEO, size=10, bold=False)
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec=GEO, lw=1.6, zorder=5))
    if fontes:
        for nome, (fx, fy) in (("F₁", F1), ("F₂", F2)):
            ax.add_patch(Circle((fx, fy), .09, fc=WH, ec=WH, zorder=7)); T(ax, fx, fy - .28, nome, WH, size=14, ha="center", z=8)


def boias(ax, quais=("Q", "R", "P"), valores=None, r=.12, rot=True):
    off = {"Q": (.30, 0), "R": (0, .32), "P": (-.30, 0)}
    for q in quais:
        x, y = BOIAS[q]
        ax.add_patch(Circle((x, y), r, fc=BLOCO, ec=ANG, lw=2.2, zorder=8))
        if rot:
            tx = q if valores is None else f"{q}  {valores[q]}"
            T(ax, x + off[q][0] * (1.9 if valores else 1), y + off[q][1], tx, ANG, size=13, ha="center", z=9)


def tabela(ax, cols, nlin=5, x0=.6, ytop=3.28, title=True):
    """cols: lista de 'dr','d','a','I' (cresce de coluna em coluna). 5 linhas fixas."""
    X0 = {"dr": .65, "d": 2.35, "a": 4.0, "I": 5.95}
    cab = {"dr": [("\\Delta r\\ (\\mathrm{cm})", GEO)], "d": [(DL, ANG), ("= k\\Delta r", ANG)], "a": [("2A\\cos\\frac{\\delta}{2}\\ (\\mathrm{mm})", X)], "I": [("I/I_0", CIANO)]}
    drs = ["0", "1,0", "1,5", "2,0", "3,0"]; ds = ["0", PI + "/3", PI + "/2", "2" + PI + "/3", PI]
    am = ["8,0", "6,9", "5,7", "4,0", "0"]; Is = ["4", "3", "2", "1", "0"]
    cor = {"dr": GEO, "d": ANG, "a": X, "I": CIANO}
    dado = {"dr": drs, "d": ds, "a": am, "I": Is}
    ax.add_patch(FancyBboxPatch((x0 - .15, ytop - 3.05), 7.05 - (0 if "I" in cols else 1.55), 3.2, boxstyle="round,pad=0,rounding_size=.1", fc="#07161F", ec=GEO, lw=1.2, zorder=3, alpha=.9))
    for c in cols:
        M(ax, X0[c], ytop - .25, cab[c], size=17)
        for i in range(nlin):
            M(ax, X0[c] + (.2 if c != "dr" else .35), ytop - .75 - .5 * i, [(nm(dado[c][i]), cor[c])], size=22)


def graf_boia(ax, ox, oy, L=6.0, delta=2 * np.pi / 3, soma=False, y2=True, h=1.45, titulo=None, atraso=False):
    """gráfico y(t) da boia: T = 3 u, 1 u = 4 mm."""
    eixos(ax, ox, oy, L, h=h, rot="t", roty=(("y", X),))
    t = np.linspace(0, L, 700); w = 2 * np.pi / 3
    curva(ax, ox, oy, L, lambda t: np.cos(w * t), X1, lw=3, alpha=.95)
    if y2:
        curva(ax, ox, oy, L, lambda t: np.cos(w * t - delta), X2, lw=3, alpha=.95)
    if soma:
        curva(ax, ox, oy, L, lambda t: np.cos(w * t) + np.cos(w * t - delta), X, lw=4.6)
    for k in (-1, 1):
        ax.plot([ox, ox + L], [oy + k, oy + k], color=GEO, lw=.7, ls=(0, (3, 4)), alpha=.35, zorder=2)
    if atraso:
        t1 = 0.75; t2 = t1 + delta / w   # primeiro cruzamento descendente de y1 e y2
        ax.annotate("", xy=(ox + t2, oy), xytext=(ox + t1, oy), arrowprops=dict(arrowstyle="<->", color=ANG, lw=2), zorder=7)
        T(ax, ox + (t1 + t2) / 2, oy - .3, "ATRASO", ANG, size=12, ha="center")
    if titulo:
        T(ax, ox, oy + h + .35, titulo, GEO, size=12, bold=False)


def fasores(ax, cx, cy, delta=2 * np.pi / 3, R=1.2, losango=True, resultante=True):
    ang1 = np.pi / 2 + delta / 2; ang2 = np.pi / 2 - delta / 2
    p1 = np.array([np.cos(ang1), np.sin(ang1)]) * R; p2 = np.array([np.cos(ang2), np.sin(ang2)]) * R
    ax.add_patch(Circle((cx, cy), R, fill=False, ec=GEO, lw=1, ls=(0, (3, 4)), alpha=.5, zorder=2))
    seta(ax, cx, cy, p1[0], p1[1], X1, lw=3.2, hw=.22, hl=.4); seta(ax, cx, cy, p2[0], p2[1], X2, lw=3.2, hw=.22, hl=.4)
    if losango:
        ax.plot([cx + p1[0], cx + p1[0] + p2[0], cx + p2[0]], [cy + p1[1], cy + p1[1] + p2[1], cy + p2[1]], color=GEO, lw=1.3, ls=(0, (4, 3)), zorder=3)
    if resultante:
        s = p1 + p2; seta(ax, cx, cy, s[0], s[1], X, lw=4.6, hw=.28, hl=.5)
    ax.add_patch(Arc((cx, cy), 1.0, 1.0, theta1=np.degrees(ang2), theta2=np.degrees(ang1), color=ANG, lw=2.2, zorder=6))
    M(ax, cx, cy + .78, [(DL, ANG)], size=20, ha="center")


# ───────────────────────── 01 · H1 (amostra do Three.js)
def q01():
    fig, ax = tela(); topo(ax, "DUAS ONDAS · QUANTO A ÁGUA SOBE?", size=26)
    f3 = plt.figure(figsize=(14, 6.4), dpi=100); a3 = f3.add_subplot(projection="3d"); f3.patch.set_alpha(0); a3.set_facecolor((0, 0, 0, 0))
    gx, gy = np.meshgrid(np.linspace(-22, 22, 150), np.linspace(-4, 28, 130))
    lam = 6.0; k = 2 * np.pi / lam; ph = 0.0
    z = lambda x, y, t: 4 * (np.cos(k * np.hypot(x + 6, y) - t) + np.cos(k * np.hypot(x - 6, y) - t)) * np.exp(-np.hypot(x, y) / 60)
    Z = z(gx, gy, ph)
    a3.plot_surface(gx, gy, Z, cmap=LinearSegmentedColormap.from_list("w", ["#0A3A4C", "#157C96", "#7FE7F5"]), linewidth=0, antialiased=True, alpha=.92, rstride=1, cstride=1)
    a3.set_box_aspect((44, 32, 8), zoom=1.55); a3.view_init(elev=24, azim=-90); a3.set_axis_off(); a3.set_zlim(-14, 14)
    f3.subplots_adjust(0, 0, 1, 1)
    pts = {"Q": (0.0, 15.0 * 0 + 13.75), "R": (-2.667, 14.625), "P": (-4.125, 14.882)}
    amps = {"Q": 8, "R": 4, "P": 0}
    f3.canvas.draw()
    sc = {}
    for q, (px, py) in pts.items():
        zz = z(px, py, ph) if q == "P" else 0
        zz = amps[q] * np.sign(np.cos(0)) * (1 if q != "P" else 0) * 0.5 + 0
        X2d, Y2d, _ = proj3d.proj_transform(px, py, zz + 1, a3.get_proj())
        pix = a3.transData.transform((X2d, Y2d)); sc[q] = pix
    f3.canvas.draw(); buf = np.asarray(f3.canvas.buffer_rgba()).copy(); plt.close(f3)
    h, w = buf.shape[:2]
    ext = (-7.6, 7.6, -3.55, 3.55 - .0)
    ax.imshow(buf, extent=(-8, 8, -4.5 + .6, 4.5 - .6 - 0), zorder=2, aspect="auto")
    for q, (pix) in sc.items():
        mx = -8 + 16 * pix[0] / w; my = (-4.5 + .6) + (9 - 1.2) * (pix[1] / h)
        ax.add_patch(Circle((mx, my + .12), .13, fc=BLOCO, ec=ANG, lw=2.2, zorder=9)); T(ax, mx, my + .55, q, ANG, size=14, ha="center", z=9)
        val = {"Q": "8,0 mm", "R": "4,0 mm", "P": "0"}[q]
        T(ax, mx + (.9 if q == "Q" else 0) + (-.9 if q == "P" else 0), my + (.95 if q == "R" else 0.1), val, ANG, size=13, ha="center", z=9)
    leg(ax, 0, -3.62, "AMOSTRA em mplot3d do campo de altura (Three.js, aparelho do EP. 17): câmera baixa, três boias no arco de 5,0 u", size=11)
    salvar(fig, "01_H1_tres_boias.jpg")


# ───────────────────────── 02 · A1 título
def q02():
    fig, ax = tela()
    T(ax, 0, 1.6, "SUPERPOSIÇÃO, INTERFERÊNCIA", WH, size=44, ha="center"); T(ax, 0, .8, "E DIFERENÇA DE FASE", WH, size=44, ha="center")
    ax.plot([-3.2, 3.2], [.2, .2], color=TURQ, lw=2)
    T(ax, -3.4, -.55, "NESTE VÍDEO", GEO, size=16)
    for i, tx in enumerate(["1 · DE ONDE VEM A DIFERENÇA DE FASE", "2 · QUANTO A ÁGUA SOBE E COM QUE INTENSIDADE", "3 · PARA ONDE VAI A ENERGIA"]):
        T(ax, -3.4, -1.2 - .6 * i, tx, WH, size=22)
    salvar(fig, "02_A1_titulo.jpg")


# ───────────────────────── 03 · A1 retomada
def q03():
    fig, ax = tela("RETOMADA")
    eixos(ax, -7.0, 1.7, 6.0, h=1.2, rot="t", roty=(("y", X),)); curva(ax, -7.0, 1.7, 6.0, lambda t: .7 * np.cos(2 * np.pi * t / 3), X1, lw=3); curva(ax, -7.0, 1.7, 6.0, lambda t: .7 * np.cos(2 * np.pi * t / 3 - 1.2), X2, lw=3)
    curva(ax, -7.0, 1.7, 6.0, lambda t: .7 * (np.cos(2 * np.pi * t / 3) + np.cos(2 * np.pi * t / 3 - 1.2)), X, lw=4.4)
    eixos(ax, -7.0, -1.35, 0, h=0, rot=None, roty=None)
    fasores(ax, -4.6, -1.7, delta=1.2, R=1.15, losango=False)
    coluna(ax, [([("y = y_1 + y_2", X)], 2.5), ([("@SOMAR OSCILAÇÕES = SOMAR PONTEIROS", WH)], 1.25), ([("I", CIANO), ("\\propto", WH), ("A", X), ("^2", WH)], 0.0)])
    leg(ax, 0.6, -1.3, "O ângulo entre os ponteiros é a diferença de fase: de onde ele vem?", size=13)
    salvar(fig, "03_A1_retomada.jpg")


# ───────────────────────── 04 · R1
def q04():
    fig, ax = tela("COMO VOCÊ VIU NO ENSINO MÉDIO")
    cartao_em(ax, -6.6, 2.6, CARD, escala=1.35)
    # duas fontes e frentes
    for fx in (-1.0, 2.6):
        ax.add_patch(Circle((fx, -1.4), .09, fc=WH, ec=WH, zorder=7))
    th = np.linspace(0, np.pi, 100)
    for fx in (-1.0, 2.6):
        for r in (.9, 1.8, 2.7, 3.6):
            ax.plot(fx + r * np.cos(th), -1.4 + r * np.sin(th), color=X, lw=1.6, alpha=.7, zorder=2)
    T(ax, 1.3, 2.9, "E ENTRE OS DOIS EXTREMOS?", ANG, size=28, ha="center")
    salvar(fig, "04_R1_ensino_medio.jpg")


# ───────────────────────── 05 · B1-1
def q05():
    fig, ax = tela("UMA BOIA, DUAS ONDAS")
    r = (-7.2, 0.9, -0.8, 3.3); cuba(ax, rect=r, fontes=False)
    f1 = (-6.0, 1.15); f2 = (-2.0, 1.15); bx = (-3.6, 2.95)
    for f, n in ((f1, "F₁"), (f2, "F₂")):
        ax.add_patch(Circle(f, .09, fc=WH, ec=WH, zorder=7)); T(ax, f[0], f[1] - .25, n, WH, size=13, ha="center")
    ax.plot([f1[0], bx[0]], [f1[1], bx[1]], color=GEO, lw=1.6, zorder=4); ax.plot([f2[0], bx[0]], [f2[1], bx[1]], color=GEO, lw=1.6, zorder=4)
    M(ax, (f1[0] + bx[0]) / 2 - .35, 2.2, [("r", GEO), ("_1", GEO)], size=19); M(ax, (f2[0] + bx[0]) / 2 + .35, 2.05, [("r", GEO), ("_2", GEO)], size=19)
    ax.add_patch(Circle(bx, .12, fc=BLOCO, ec=ANG, lw=2.2, zorder=8)); T(ax, bx[0] + .3, bx[1] + .05, "X", ANG, size=13, ha="center")
    graf_boia(ax, -7.0, -1.55, soma=False, atraso=True, titulo="O QUE A BOIA FAZ COM CADA FONTE SOZINHA")
    coluna(ax, [([("@UMA BOIA, DUAS ONDAS", WH)], 2.5), ([("y_1(t)=A\\cos(", X1), (W, VEL), ("t-", X1), ("k", LIMA), ("r_1", GEO), (")", X1)], 1.6),
                ([("y_2(t)=A\\cos(", X2), (W, VEL), ("t-", X2), ("k", LIMA), ("r_2", GEO), (")", X2)], .7),
                ([("@MESMA ", WH), ("A", X), ("@ · MESMA ", WH), (W, VEL), ("@ · CAMINHOS DIFERENTES", WH)], -.4)])
    T(ax, .6, -1.3, "k r = fase gasta na viagem", LIMA, size=16)
    salvar(fig, "05_B1-1_uma_boia_duas_ondas.jpg")


# ───────────────────────── 06 · B1-2
def q06():
    fig, ax = tela("A DIFERENÇA DE FASE TEM ENDEREÇO")
    cx, cy = -5.0, 0.35
    ax.add_patch(Circle((cx, cy), 1.25, fill=False, ec=LIMA, lw=2.2, zorder=3))
    T(ax, cx, cy + 1.7, "1 λ = 1 VOLTA", LIMA, size=15, ha="center")
    ax.add_patch(Arc((cx, cy), 2.5, 2.5, theta1=0, theta2=180, color=ANG, lw=5, zorder=4)); T(ax, cx, cy - 1.7, "½ λ = ½ VOLTA = π", ANG, size=15, ha="center")
    ax.add_patch(Arc((cx, cy), 1.5, 1.5, theta1=0, theta2=60, color=X, lw=4, zorder=5)); T(ax, cx + 1.1, cy + .55, "1 cm = π/3", X, size=12)
    ax.plot([cx, cx + 1.25], [cy, cy], color=GEO, lw=1.4)
    leg(ax, -7.3, -2.35, "Δr = 3,0 cm = ½ λ: atraso de 0,10 s = meia volta", size=13, cor=GEO)
    tabela(ax, ["dr", "d"])
    coluna(ax, [([(DL, ANG), ("=k\\Delta r=2", ANG), (PI, ANG), ("\\,\\Delta r/", ANG), (LA, LIMA)], -.35),
                ([("\\Delta t=\\Delta r/v=0{,}030/0{,}30=0{,}10\\ \\mathrm{s}", GEO)], -1.15),
                ([(W, VEL), ("\\Delta t=10", VEL), (PI, VEL), ("\\cdot0{,}10=", VEL), (PI, ANG)], -1.95)], size=24)
    salvar(fig, "06_B1-2_delta_tem_endereco.jpg")


# ───────────────────────── 07 · B2-1
def q07():
    fig, ax = tela("A SOMA EM CADA PONTO")
    fasores(ax, -5.2, 1.7, delta=2 * np.pi / 3, R=1.3)
    T(ax, -3.2, 2.5, "2A cos(δ/2)", X, size=15, ha="left"); T(ax, -3.15, 1.6, "A", X1, size=14); T(ax, -6.9, 1.6, "A", X2, size=14)
    graf_boia(ax, -7.0, -1.75, soma=True, h=1.1)
    tabela(ax, ["dr", "d", "a"])
    coluna(ax, [([("y=A[\\cos(", X), (W, VEL), ("t-kr_1)+\\cos(", X), (W, VEL), ("t-kr_2)]", X)], -.5),
                ([("\\cos a+\\cos b=2\\cos\\frac{a-b}{2}\\cos\\frac{a+b}{2}", WH)], -1.3),
                ([("y=2A\\cos\\frac{\\delta}{2}\\cdot\\cos(", X), (W, VEL), ("t-k\\bar r)", X)], -2.2)], size=22)
    moldura(ax, .45, -2.65, 6.9, -1.8)
    T(ax, .6, -3.15, "AMPLITUDE: 2A |cos(δ/2)|", X, size=16)
    salvar(fig, "07_B2-1_soma_produto.jpg")


# ───────────────────────── 08 · B2-1.p8 fileira de boias
def q08():
    fig, ax = tela("UMA ONDA QUE ANDA, COM ALTURA DE PONTO A PONTO")
    ox, oy = -6.8, 0.2; L = 13.4
    xs = np.linspace(0, L, 900); dl = np.linspace(0, 2 * np.pi, 900); env = 2 * np.abs(np.cos(dl / 2)) * .9
    ax.plot(ox + xs, oy + env, color=X2, lw=1.6, ls=(0, (6, 4)), zorder=3); ax.plot(ox + xs, oy - env, color=X2, lw=1.6, ls=(0, (6, 4)), zorder=3)
    ax.plot(ox + xs, oy + env * np.cos(2 * np.pi * xs / 1.9 - 0.3), color=X, lw=4.2, zorder=4)
    ax.plot([ox, ox + L], [oy, oy], color=DIM, lw=1.2)
    for j in range(5):
        xj = L * (j + .5) / 5; dj = 2 * np.pi * (j + .5) / 5; a = .9 * 2 * np.cos(dj / 2)
        ax.add_patch(Circle((ox + xj, oy + a * np.cos(-0.3 + 2 * np.pi * xj / 1.9)), .13, fc=BLOCO, ec=ANG, lw=2.2, zorder=8))
        ax.plot([ox + xj] * 2, [oy - abs(a), oy + abs(a)], color=ANG, lw=2, zorder=6, alpha=.8)
    T(ax, ox + .1, oy + 2.15, "ENVELOPE 2A |cos(δ/2)|  (δ cresce ao longo da fileira)", X2, size=15)
    T(ax, 0, -2.2, "A SOMA CONTINUA SENDO UMA ONDA QUE ANDA; A ALTURA É O MÓDULO DO COSSENO", WH, size=17, ha="center")
    salvar(fig, "08_B2-1_fileira_de_boias.jpg")


# ───────────────────────── 09 · B2-2
def q09():
    fig, ax = tela("INTENSIDADE: QUATRO, TRÊS, DOIS, UM, ZERO")
    cartao_em(ax, -7.2, 3.1, CARD_S, escala=.8, ok=[0, 1])
    T(ax, -7.1, .9, "É A MESMA REGRA, AGORA COM A CONTA INTEIRA", TURQ, size=12)
    ox, oy = -6.9, -3.0
    ax.plot([ox, ox + 5.2], [oy, oy], color=DIM, lw=1.5)
    for i, (v, lab) in enumerate(zip([4, 3, 2, 1, 0], ["0", "1,0", "1,5", "2,0", "3,0"])):
        xx = ox + .5 + 1.0 * i
        ax.add_patch(Rectangle((xx - .3, oy), .6, .45 * v + .02, fc=CIANO, ec=CIANO, alpha=.85, zorder=4))
        T(ax, xx, oy - .28, nm(lab).replace("{,}", ","), GEO, size=11, ha="center"); T(ax, xx, oy + .45 * v + .22, str(v), CIANO, size=15, ha="center")
    T(ax, ox, oy + 2.4 + .0, "I/I₀ PARA Δr (cm)", GEO, size=12)
    tabela(ax, ["dr", "d", "a", "I"])
    coluna(ax, [([("I=I_0\\cdot4\\cos^2\\frac{\\delta}{2}", CIANO)], -.32),
                ([("0:\\ 4\\cdot1=4", CIANO)], -.9), ([(PI + "/3:\\ 4(\\frac{\\sqrt{3}}{2})^2=4\\cdot\\frac{3}{4}=3", CIANO)], -1.45),
                ([(PI + "/2:\\ 4\\cdot\\frac{1}{2}=2", CIANO), ("\\quad2" + PI + "/3:\\ 4\\cdot\\frac{1}{4}=1", CIANO)], -2.05), ([(PI + ":\\ 4\\cdot0=0", CIANO)], -2.65)], size=21)
    salvar(fig, "09_B2-2_intensidade_escada.jpg")


# ───────────────────────── 10 · B2-3 mapa
def q10():
    fig, ax = tela("O MAPA DA CUBA INTEIRA")
    cuba(ax, mapa=True, hip=True, escala_cor=True); boias(ax, valores={"Q": "4", "R": "1", "P": "0"})
    coluna(ax, [([("@Δr = CONST → HIPÉRBOLE → MESMA FASE → MESMA INTENSIDADE", WH)], 2.5)], size=22)
    ax.text(.6, 1.6, "Q  Δr = 0 → 4 I₀", color=ANG, fontsize=22, weight="bold", va="center"); ax.text(.6, .9, "R  Δr = 2,0 cm → I₀", color=ANG, fontsize=22, weight="bold", va="center"); ax.text(.6, .2, "P  Δr = 3,0 cm → 0", color=ANG, fontsize=22, weight="bold", va="center")
    leg(ax, .6, -.9, "tracejadas GEO: Δr = ±3,0 e ±9,0 cm (zeros) · finas brancas: Δr = 0 e ±6,0 cm (máximos)", size=12)
    # alto-falantes (opcional 8 s)
    ax.add_patch(FancyBboxPatch((.55, -3.2), 6.4, 1.6, boxstyle="round,pad=0,rounding_size=.1", fc="#07161F", ec=GEO, lw=1.2, zorder=3, alpha=.9))
    T(ax, .8, -1.95, "DOIS ALTO-FALANTES, MESMA NOTA, d = 0,35 m DE DIFERENÇA", GEO, size=11); T(ax, .8, -2.5, "500 Hz: SOMBRA   ·   1000 Hz: FORTE", WH, size=18)
    salvar(fig, "10_B2-3_mapa_da_cuba.jpg")


# ───────────────────────── 11 · B2-3 longe
def q11():
    fig, ax = tela("LONGE DAS FONTES: Δr ≈ d sen θ")
    cx, cy = -4.0, -2.9; R = 4.7
    for sg in (-1, 1):
        ax.add_patch(Circle((cx + sg * .0, cy), .0001))
    ax.add_patch(Arc((cx, cy), 2 * R, 2 * R, theta1=0, theta2=180, color=GEO, lw=1.6, zorder=3))
    for deg, mx in [(0, 1), (30, 1), (14.5, 0), (48.6, 0)]:
        for sg in (-1, 1):
            a = np.radians(90 + sg * deg)
            ax.plot([cx, cx + R * np.cos(a)], [cy, cy + R * np.sin(a)], color=(CIANO if mx else GEO), lw=(3 if mx else 1.6), ls=("-" if mx else (0, (5, 4))), zorder=4)
        T(ax, cx + (R + .35) * np.cos(np.radians(90 - deg)), cy + (R + .35) * np.sin(np.radians(90 - deg)), f"{deg}°".replace(".", ","), (CIANO if mx else GEO), size=13, ha="center")
    for fx in (-6.0 + 2.0, -2.0 - 2.0):
        pass
    ax.add_patch(Circle((cx - 2, cy), .09, fc=WH, zorder=7)); ax.add_patch(Circle((cx + 2, cy), .09, fc=WH, zorder=7))
    chave_h(ax, cx - 2, cx + 2, cy - .45, GEO, lbl_parts=[("d=12\\ \\mathrm{cm}=2", GEO), (LA, LIMA)], cima=False, size=16)
    coluna(ax, [([("d\\sin\\theta=n", GEO), (LA, LIMA), ("\\Rightarrow\\sin\\theta=n/2\\Rightarrow0^\\circ,\\ 30^\\circ", CIANO)], 2.2),
                ([("d\\sin\\theta=(n+\\frac{1}{2})", GEO), (LA, LIMA), ("\\Rightarrow\\sin\\theta=\\frac{1}{4},\\frac{3}{4}", GEO)], 1.2),
                ([("\\Rightarrow14{,}5^\\circ,\\ 48{,}6^\\circ", GEO)], .45)], size=21)
    T(ax, .6, -.7, "THOMAS YOUNG, 1802: FAIXAS CLARAS E ESCURAS", WH, size=17); T(ax, .6, -1.25, "→ A LUZ É UMA ONDA", ANG, size=17)
    leg(ax, .6, -1.9, "máximos em ciano · zeros tracejados (as 4 linhas paradas do vídeo anterior)", size=12)
    salvar(fig, "11_B2-3_longe_das_fontes.jpg")


# ───────────────────────── 12 · B3-1
def q12():
    fig, ax = tela("PARA ONDE VAI A ENERGIA")
    ox, oy = -7.0, -3.1; sx = 6.2 / (4 * np.pi); sy = 1.0
    d = np.linspace(0, 4 * np.pi, 800); I = 4 * np.cos(d / 2) ** 2
    ax.plot([ox, ox + 6.5], [oy, oy], color=DIM, lw=1.6); ax.plot([ox, ox], [oy, oy + 4.3], color=DIM, lw=1.6)
    for k in range(5):
        ax.plot([ox + k * np.pi * sx] * 2, [oy - .06, oy + .06], color=DIM, lw=1.4); T(ax, ox + k * np.pi * sx, oy - .3, "0" if k == 0 else (f"{k}π" if k > 1 else "π"), GEO, size=11, ha="center")
    ax.fill_between(ox + d * sx, oy + 2 * sy, oy + I * sy, where=(I > 2), color=CIANO, alpha=.35, zorder=3); ax.fill_between(ox + d * sx, oy + I * sy, oy + 2 * sy, where=(I < 2), color=MAS, alpha=.35, zorder=3)
    ax.plot(ox + d * sx, oy + I * sy, color=CIANO, lw=3.6, zorder=5)
    ax.plot([ox, ox + 6.4], [oy + 2 * sy] * 2, color=WH, lw=1.8, ls=(0, (6, 4)), zorder=6); T(ax, ox + 6.5, oy + 2 * sy, "2 I₀ = I₁ + I₂", WH, size=13)
    for v in (4,):
        T(ax, ox - .15, oy + v * sy, "4", CIANO, size=13, ha="right")
    T(ax, ox - .15, oy + 2, "2", WH, size=13, ha="right"); T(ax, ox + .1, oy + 4.55, "I/I₀", CIANO, size=15); T(ax, ox + 6.8, oy - .3, "δ", ANG, size=15)
    T(ax, ox + .1, oy - .7, "MÉDIA AO LONGO DE VÁRIAS FRANJAS", GEO, size=11, bold=False)
    coluna(ax, [([("\\langle I\\rangle=\\frac{1}{2\\pi}\\int_0^{2\\pi}4I_0\\cos^2\\frac{\\delta}{2}\\,d\\delta", CIANO)], 2.4),
                ([("=\\frac{1}{2\\pi}\\int_0^{2\\pi}2I_0(1+\\cos\\delta)\\,d\\delta", CIANO)], 1.45),
                ([("=\\frac{1}{2\\pi}[2I_0\\delta+2I_0\\sin\\delta]_0^{2\\pi}=2I_0", CIANO)], .5)], size=21)
    moldura(ax, .45, -.55, 4.2, .25, cor=CIANO); M(ax, .6, -.22, [("\\langle I\\rangle=I_1+I_2", CIANO)], size=26)
    T(ax, .6, -1.35, "A INTERFERÊNCIA NÃO CRIA NEM DESTRÓI ENERGIA:", WH, size=15); T(ax, .6, -1.8, "DECIDE PARA ONDE ELA VAI", WH, size=15)
    # cuba mini com fluxo
    r = (4.6, -3.5, 7.4, -2.2)
    XX, YY, DR, I2 = campo_I(0)
    ax.add_patch(Rectangle((r[0], r[1]), r[2] - r[0], r[3] - r[1], fc="#06161F", ec=GEO, lw=1.2, zorder=3))
    xs = np.linspace(r[0] + .1, r[2] - .1, 7)
    for xx in xs[[0, 3, 6]]:
        seta(ax, xx, r[1] + .2, 0, .8, CIANO, lw=1.6, hw=.12, hl=.22)
    leg(ax, 4.6, -3.7, "setas só nas faixas claras", size=10)
    salvar(fig, "12_B3-1_energia_media.jpg")


# ───────────────────────── 13 · B3-2
def q13():
    fig, ax = tela("E SE AS FONTES NÃO BATEM JUNTAS?")
    cuba(ax, mapa=True, extra=np.pi, hip=False)
    boias(ax, valores={"Q": "0", "R": "3", "P": "4"}); T(ax, F2[0], F2[1] - .6, "F₂ ATRASADA ½ T", ANG, size=12, ha="center")
    coluna(ax, [([(DL, ANG), ("=k\\Delta r+\\Delta\\varphi_{\\mathrm{fontes}}", ANG)], 2.5),
                ([("\\Delta\\varphi=\\pi:\\ Q\\to\\delta=0+\\pi=\\pi\\Rightarrow I=0", CIANO)], 1.5),
                ([("P\\to\\delta=\\pi+\\pi=2\\pi\\Rightarrow I=4I_0", CIANO)], .6),
                ([("R\\to\\frac{2\\pi}{3}+\\pi=\\frac{5\\pi}{3}\\Rightarrow4\\cos^2\\frac{5\\pi}{6}=3I_0", CIANO)], -.4)], size=21)
    T(ax, .6, -1.5, "O MAPA TROCA DE LUGAR: ONDE ERA CLARO, ESCURO", WH, size=15)
    T(ax, .6, -2.3, "→ A ANTIRRUÍDO DO FONE É ISSO: FONTE INVERTIDA", GEO, size=13)
    salvar(fig, "13_B3-2_fontes_defasadas.jpg")


# ───────────────────────── 14 · B4-1
def q14():
    fig, ax = tela("QUANDO AS AMPLITUDES SÃO DIFERENTES")
    yc = 2.5
    ax.plot([-7.2, -.8], [yc, yc], color=STEEL, lw=2.4, zorder=3)
    for xx in np.arange(-7.0, -.8, .25):
        ax.add_patch(Circle((xx, yc + .35 * np.cos(2.0 * xx) * .5 + .25 * np.cos(2.0 * xx - 1.05) * 0.5 * 2), .06, fc=CONTA, ec=MAS, lw=1, zorder=4))
    for x0, nm_, c in ((-7.2, "GERADOR 1", X1), (-7.2, "GERADOR 2", X2)):
        pass
    ax.add_patch(Rectangle((-7.45, yc - .9), .5, .6, fc=BLOCO, ec=X1, lw=2, zorder=4)); ax.add_patch(Rectangle((-7.45, yc + .3), .5, .6, fc=BLOCO, ec=X2, lw=2, zorder=4))
    T(ax, -7.4, yc - 1.15, "GERADOR 1 · A", X1, size=11); T(ax, -7.4, yc + 1.15, "GERADOR 2 · 2A", X2, size=11)
    T(ax, -4.0, yc + .85, "FIO DE AÇO · Ø 1 mm · F_T = 500 N · f = 100 Hz", GEO, size=11, ha="center")
    fasores_t(ax, -5.2, -1.3)
    coluna(ax, [([("\\sin(\\omega t-kx)=\\cos(kx-\\omega t+\\frac{\\pi}{2});\\ \\delta_{12}=\\frac{\\pi}{2}-\\frac{\\pi}{6}=\\frac{\\pi}{3}", WH)], 2.35),
                ([("A_{res}^2=A^2+(2A)^2+2A\\cdot2A\\cos\\frac{\\pi}{3}=7A^2", X)], 1.5), ([("A_{res}=\\sqrt{7}\\cdot2\\ \\mathrm{mm}=5{,}3\\ \\mathrm{mm}", X)], .75),
                ([("\\tan\\delta=\\frac{1/2+2}{\\sqrt{3}/2}=\\frac{5}{\\sqrt{3}}\\Rightarrow71^\\circ", ANG)], -.1),
                ([("\\mu=\\rho\\pi d^2/4=6{,}3\\ \\mathrm{g/m};\\ v=\\sqrt{F_T/\\mu}=282\\ \\mathrm{m/s}", MAS)], -1.0),
                ([("I=\\frac{1}{2}\\mu v\\omega^2A_{res}^2\\approx9{,}8\\ \\mathrm{W}", CIANO)], -1.8),
                ([("I_{\\max}/I_{\\min}=(\\frac{3A}{A})^2=9", CIANO)], -2.55)], size=20)
    T(ax, .6, -3.2, "AMPLITUDES DIFERENTES ⇒ O MÍNIMO NÃO É ZERO", WH, size=16)
    salvar(fig, "14_B4-1_fio_de_aco_amplitudes_diferentes.jpg")


def fasores_t(ax, cx, cy):
    """triângulo de fasores do Problema 6: A (π/6), 2A (π/2): resultante √7 A."""
    k = .55; a1 = np.array([np.cos(np.pi / 6), np.sin(np.pi / 6)]) * 2 * k * 1.0; a2 = np.array([0.0, 1.0]) * 4 * k
    seta(ax, cx, cy, a1[0], a1[1], X1, lw=3.4, hw=.2, hl=.38); seta(ax, cx + a1[0], cy + a1[1], a2[0], a2[1], X2, lw=3.4, hw=.2, hl=.38)
    s = a1 + a2; seta(ax, cx, cy, s[0], s[1], X, lw=4.8, hw=.26, hl=.46)
    T(ax, cx + a1[0] / 2 + .1, cy + a1[1] / 2 - .35, "A", X1, size=14); T(ax, cx + a1[0] + .3, cy + a1[1] + a2[1] / 2, "2A", X2, size=14); T(ax, cx + s[0] / 2 - .75, cy + s[1] / 2, "√7·A", X, size=14)
    ax.add_patch(Arc((cx + a1[0], cy + a1[1]), .8, .8, theta1=90, theta2=90 + 60 + 0, color=ANG, lw=2)); T(ax, cx + a1[0] - .2, cy + a1[1] + .55, "π/3", ANG, size=11, ha="center")


# ───────────────────────── 15 · B4-2
def q15():
    fig, ax = tela("O FONE DE CANCELAMENTO DE RUÍDO")
    ox, oy = -7.0, 2.0; L = 6.0
    ax.plot([ox, ox + L], [oy, oy], color=DIM, lw=1.4)
    curva(ax, ox, oy, L, lambda t: .75 * np.cos(2 * np.pi * t / 1.6), X2, lw=3); curva(ax, ox, oy, L, lambda t: -.75 * np.cos(2 * np.pi * t / 1.6) * .9, X1, lw=3)
    curva(ax, ox, oy, L, lambda t: .75 * np.cos(2 * np.pi * t / 1.6) * .1, X, lw=4.4)
    T(ax, ox, oy + 1.2, "RUÍDO (laranja-escuro) · ANTIRRUÍDO a 90 % (claro) · RESTO (cheio)", GEO, size=11)
    ox2, oy2 = -6.8, -3.05; sxf = 6.0 / 25.0; sy2 = .9
    ax.plot([ox2, ox2 + 6.3], [oy2, oy2], color=DIM, lw=1.6); ax.plot([ox2, ox2], [oy2, oy2 + 3.9], color=DIM, lw=1.6)
    f = np.linspace(0, 25, 800); R2 = 4 * np.sin(np.pi * f * 1e3 * 20e-6) ** 2
    ax.fill_between(ox2 + f * sxf, oy2, oy2 + np.minimum(R2, 1) * sy2, color=CIANO, alpha=.3, zorder=3); ax.fill_between(ox2 + f * sxf, oy2 + sy2, oy2 + np.maximum(R2, 1) * sy2, where=(R2 > 1), color=HEAT, alpha=.35, zorder=3)
    ax.plot(ox2 + f * sxf, oy2 + R2 * sy2, color=WH, lw=3.2, zorder=5); ax.plot([ox2, ox2 + 6.2], [oy2 + sy2] * 2, color=GEO, lw=1.4, ls=(0, (5, 4)))
    T(ax, ox2 + 6.3, oy2 + sy2, "SEM FONE", GEO, size=10)
    for fk, lab, yv in ((1, "1 kHz: 1,6 %", .0158), (10, "10 kHz: 138 %", 1.382)):
        ax.add_patch(Circle((ox2 + fk * sxf, oy2 + 4 * np.sin(np.pi * fk * 1e3 * 20e-6) ** 2 * sy2), .1, fc=BLOCO, ec=ANG, lw=2, zorder=8)); T(ax, ox2 + fk * sxf + .15, oy2 + 4 * np.sin(np.pi * fk * 1e3 * 20e-6) ** 2 * sy2 + .35, lab, ANG, size=12)
    for k5 in (0, 5, 10, 15, 20, 25):
        T(ax, ox2 + k5 * sxf, oy2 - .25, str(k5), GEO, size=10, ha="center")
    T(ax, ox2 + 6.3, oy2 - .25, "f (kHz)", GEO, size=11); T(ax, ox2, oy2 + 4.15, "I_resto / I_ruído = 4 sen²(π f Δt),  Δt = 20 µs", CIANO, size=12)
    T(ax, ox2 + 1.3, oy2 + .5 + 0.0, "AJUDA", CIANO, size=12, ha="center"); T(ax, ox2 + 3.9, oy2 + 3.0, "PIORA", HEAT, size=12, ha="center")
    coluna(ax, [([("@ANTIRRUÍDO: ", WH), (DL, ANG), ("=", WH), (PI, ANG), ("\\Rightarrow\\mathrm{soma}=0", WH)], 2.5),
                ([("@AMPLITUDE 90 %: ", WH), ("1-0{,}9=0{,}10\\,A\\Rightarrow I=1\\%", CIANO)], 1.6),
                ([("@ATRASO ", WH), ("\\Delta t=20\\,\\mu\\mathrm{s}\\Rightarrow\\varepsilon=", ANG), (W, VEL), ("\\Delta t", ANG)], .7),
                ([("1\\ \\mathrm{kHz}:\\ \\varepsilon=0{,}13\\ \\mathrm{rad}\\Rightarrow2A\\sin\\frac{\\varepsilon}{2}=0{,}13A", ANG)], -.2),
                ([("10\\ \\mathrm{kHz}:\\ \\varepsilon=1{,}26\\ \\mathrm{rad}\\Rightarrow1{,}18A", ANG)], -1.1)], size=19)
    T(ax, .6, -2.0, "10 kHz: RESTA 138 % → O FONE PIORA O RUÍDO", HEAT, size=15)
    T(ax, .6, -2.65, "GRAVE: AJUDA · AGUDO: A ESPUMA DA CONCHA", GEO, size=13)
    salvar(fig, "15_B4-2_fone_cancelamento.jpg")


# ───────────────────────── 16 · S1
def q16():
    fig, ax = tela("SÍNTESE")
    cuba(ax, mapa=True, hip=False); boias(ax, valores={"Q": "4", "R": "1", "P": "0"})
    coluna(ax, [([(DL, ANG), ("=2", ANG), (PI, ANG), ("\\,\\Delta r/", ANG), (LA, LIMA)], 2.5), ([("A_{res}=2A\\left|\\cos\\frac{\\delta}{2}\\right|", X)], 1.55),
                ([("I=4I_0\\cos^2\\frac{\\delta}{2}", CIANO)], .6), ([("\\langle I\\rangle=I_1+I_2", CIANO)], -.35)], size=26)
    for i, tx in enumerate(["Q: Δr = 0 ⇒ 4", "R: Δr = 2,0 cm ⇒ 1", "P: Δr = 3,0 cm ⇒ 0"]):
        T(ax, .6, -1.35 - .5 * i, tx, ANG, size=18)
    T(ax, .6, -3.1, "QUEM MANDA É A DIFERENÇA DE FASE", WH, size=16)
    salvar(fig, "16_S1_sintese.jpg")


# ───────────────────────── 17 · S2
def q17():
    fig, ax = tela("PRÓXIMO VÍDEO")
    cuba(ax, rect=(-7.2, .2, -.8, 3.3), fontes=False)
    for fx, n in ((-6.0, "F₁ · f"), (-2.0, "F₂ · f + Δf")):
        ax.add_patch(Circle((fx, .45), .09, fc=WH, zorder=7)); T(ax, fx, .2 + .55 - .02, n, WH, size=12, ha="center")
    ox, oy = -7.0, -1.6; L = 6.2; t = np.linspace(0, L, 900)
    ax.plot([ox, ox + L], [oy, oy], color=DIM, lw=1.4)
    env = 1.05 * np.abs(np.cos(np.pi * t / L * 1.0)); ax.plot(ox + t, oy + 1.05 * np.cos(np.pi * t / L), color=X2, lw=1.4, ls=(0, (6, 4)), alpha=.0)
    ax.plot(ox + t, oy + env, color=X2, lw=1.6, ls=(0, (6, 4))); ax.plot(ox + t, oy - env, color=X2, lw=1.6, ls=(0, (6, 4)))
    ax.plot(ox + t, oy + env * np.cos(2 * np.pi * t / .5), color=X, lw=2.6)
    T(ax, ox, oy + 1.6, "A BOIA SOBE E DESCE, E O TAMANHO DA SUBIDA PULSA", GEO, size=12)
    ax.add_patch(FancyBboxPatch((.6, -.6), 6.4, 2.6, boxstyle="round,pad=0,rounding_size=.15", fc="#0A1E28", ec=TURQ, lw=2, zorder=3))
    T(ax, 3.8, 1.5, "PRÓXIMO VÍDEO", TURQ, size=16, ha="center"); T(ax, 3.8, .7, "BATIMENTOS", WH, size=38, ha="center"); T(ax, 3.8, -.2, "A DIFERENÇA DE FASE CRESCE COM O TEMPO", GEO, size=11, ha="center")
    T(ax, 3.8, -2.0, "CURTA · COMPARTILHE · INSCREVA-SE", WH, size=18, ha="center")
    salvar(fig, "17_S2_cta_batimentos.jpg")


for f in (q01, q02, q03, q04, q05, q06, q07, q08, q09, q10, q11, q12, q13, q14, q15, q16, q17):
    try:
        f()
    except Exception as e:
        import traceback; print("ERRO", f.__name__, e); traceback.print_exc(limit=3)
