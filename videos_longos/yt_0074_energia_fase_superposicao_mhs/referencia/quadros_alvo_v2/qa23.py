"""Quadros-alvo v2 do yt_0074 · FÍSICA II · EP. 02 · Energia, fase e superposição de MHS.
Amostra em matplotlib (posição, tamanho, cor). Coordenadas em unidades do Manim: 1 u = 120 px, origem no centro.
O Manim desenha com a caneta e as fontes de sempre; aqui vale a geometria e a cor.
Uso: python3 qa22.py <pasta_saida> [chave ...]
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Arc, Polygon, Ellipse, FancyArrowPatch

REPO = Path("/home/user/parallaxlab")
FUNDO = Path("/mnt/project-files/pautas/fisica2_padrao/fundo_oficial/fundo_fisica2_1920x1080.png")
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SO = set(sys.argv[2:])
for f in (REPO / "assets/fonts/space_grotesk").glob("*.ttf"):
    fm.fontManager.addfont(str(f))
plt.rcParams.update({"font.family": ["Space Grotesk", "DejaVu Sans"], "mathtext.fontset": "cm"})

# ── paleta (padrão Física II §2) ───────────────────────────────
X = "#D2823A"; X1 = "#F2A65E"; X2 = "#B8692E"
VEL = "#9C8CFF"; ACC = "#3FE08B"; FC = "#5AA2FF"; KM = "#9CC7FF"
MAS = "#FF7EB6"; ANG = "#FFC24D"; GEO = "#B8C4DA"; DIM = "#8FA3C4"; WH = "#F5F7FF"
STEEL = "#7A8696"; BLOCO = "#2A3442"; TURQ = "#2EE6D0"; PANEL = "#0B2A36"; MOLD = "#8CFFD2"
CEU = np.asarray(Image.open(FUNDO).convert("RGB"))
WM = Image.open(REPO / "assets/branding/overlays/parallax_lab_watermark.png").convert("RGBA")
LOGO = Image.open(REPO / "assets/branding/overlays/parallax_lab_logo_horizontal.png").convert("RGBA")
LOGO = LOGO.crop(LOGO.split()[3].point(lambda a: 255 if a > 120 else 0).getbbox())
TOPO = "OSCILAÇÕES E ONDAS · ENERGIA, FASE E SUPERPOSIÇÃO DE MHS"
COLX = 0.6                                   # coluna da conta (x = 1032 px)
LIN = [2.5, 1.75, 1.0, 0.25, -0.5, -1.25, -2.0, -2.75]


def tela(cena=None, wm=True):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(-8, 8); ax.set_ylim(-4.5, 4.5); ax.axis("off")
    ax.imshow(CEU, extent=(-8, 8, -4.5, 4.5), zorder=-10)
    if cena:
        ax.text(-7.68, 4.12, TOPO, color=DIM, fontsize=15, alpha=.8, va="center")
        ax.text(-7.68, 3.75, cena, color=WH, fontsize=24, weight="bold", va="center")
    if wm:
        w = WM.copy(); w.putalpha(Image.eval(w.split()[3], lambda a: int(a * .45)))
        ax.imshow(np.asarray(w), extent=(5.7, 7.6, 3.6, 3.6 + 1.9 * WM.height / WM.width), zorder=5)
    return fig, ax


def M(ax, x, y, parts, size=30, ha="left", z=6):
    """parts: [(tex, cor)]; tex começando com '@' = texto em Space Grotesk (palavra); senão mathtext.
    Raiz colorida: ('<R', cor) abre e ('R>', cor) fecha (o radical é desenhado à mão)."""
    r = ax.figure.canvas.get_renderer(); ts = []
    for tex, cor in parts:
        if tex in ("<R", "R>"):
            ts.append(None)
        elif tex.startswith("@"):
            ts.append(ax.text(0, y, tex[1:], color=cor, fontsize=size * .78, va="baseline", weight="bold", zorder=z))
        else:
            ts.append(ax.text(0, y, f"${tex}$", color=cor, fontsize=size, va="baseline", zorder=z))
    inv = ax.transData.inverted(); ws = []
    for t, (tex, _) in zip(ts, parts):
        if t is None:
            ws.append(.36 if tex == "<R" else .04); continue
        bb = t.get_window_extent(r); (a0, _), (a1, _) = inv.transform([[bb.x0, 0], [bb.x1, 0]]); ws.append(a1 - a0)
    gaps = [(.09 if (a[0].startswith("@") or b[0].startswith("@")) else .02) * size / 30 for a, b in zip(parts, parts[1:])] + [0]
    tot = sum(ws) + sum(gaps[:-1])
    cx = x - tot / 2 if ha == "center" else (x - tot if ha == "right" else x)
    k = size / 30; pos = []
    for t, w_, g in zip(ts, ws, gaps):
        if t is not None:
            t.set_x(cx)
        pos.append(cx); cx += w_ + g
    st = None
    for (tex, cor), p0, w_ in zip(parts, pos, ws):
        if tex == "<R":
            st = (p0, cor)
        elif tex == "R>" and st:
            x0, c = st; top = y + .40 * k
            ax.plot([x0 + .02, x0 + .1, x0 + .2, x0 + .3, p0 + .02], [y + .13 * k, y + .17 * k, y - .09 * k, top, top],
                    color=c, lw=1.6 * k, zorder=z, solid_joinstyle="miter")
            st = None
    return x if ha == "left" else x - tot / 2, tot


def T(ax, x, y, s, cor=WH, size=20, ha="left", bold=True, z=6, alpha=1):
    return ax.text(x, y, s, color=cor, fontsize=size, ha=ha, va="center", weight="bold" if bold else "normal", zorder=z, alpha=alpha)


def seta(ax, x0, y0, dx, dy, cor, lw=3.0, z=4, hw=.32, hl=.6):
    ax.annotate("", xy=(x0 + dx, y0 + dy), xytext=(x0, y0), zorder=z,
                arrowprops=dict(arrowstyle=f"-|>,head_width={hw},head_length={hl}", color=cor, lw=lw, shrinkA=0, shrinkB=0))


def mola(ax, x0, x1, y, n=10, amp=.17, cor=STEEL, lw=2.6, vertical=False):
    t = np.linspace(0, 1, 2 * n + 3)
    off = np.r_[0, [amp * (-1) ** i for i in range(2 * n + 1)], 0]
    if vertical:
        ax.plot(y + off, x0 + (x1 - x0) * t, color=cor, lw=lw, solid_joinstyle="round", zorder=3)
    else:
        ax.plot(x0 + (x1 - x0) * t, y + off, color=cor, lw=lw, solid_joinstyle="round", zorder=3)


def bancada(ax, piso, parede, eq, d=0.0, s=1.0, rot_m="m", rot_k="k", xfim=None, eq_lbl=True, ghost=None, kcor=KM, borda=2.4):
    xfim = xfim if xfim is not None else eq + 2.4
    ax.add_patch(Rectangle((parede - .16, piso), .16, s * 1.8, color=STEEL, zorder=3))
    ax.plot([parede, xfim], [piso, piso], color=STEEL, lw=2.2, zorder=3)
    bx = eq + d - s / 2
    mola(ax, parede, bx, piso + s / 2, amp=.15 * s / 1)
    if ghost is not None:
        ax.add_patch(Rectangle((eq + ghost - s / 2, piso), s, s, fill=False, ec=MAS, lw=1.4, ls=(0, (4, 3)), alpha=.45, zorder=3))
    ax.add_patch(FancyBboxPatch((bx, piso), s, s, boxstyle="round,pad=0,rounding_size=.06", fc=BLOCO, ec=MAS, lw=borda, zorder=4))
    if rot_m:
        M(ax, eq + d, piso + s / 2 - .12, [(rot_m, MAS)], size=26 * s ** .5, ha="center")
    if rot_k:
        M(ax, (parede + bx) / 2, piso + s + .22, [(rot_k, kcor)], size=24, ha="center")
    ax.plot([eq, eq], [piso - .25, piso + s + .3], color=WH, lw=1.2, ls=(0, (4, 4)), alpha=.75, zorder=2)
    if eq_lbl:
        M(ax, eq, piso + s + .5, [("x", X), ("=0", WH)], size=19, ha="center")
    return bx


def vet(ax, x0, y, dx, cor, lbl, lado=None, size=20, lw=2.8):
    """vetor horizontal com rótulo além da ponta (padrão Física II: x em piso+2.0, a +2.25, v +2.5, F piso−0.5)."""
    if abs(dx) > 1e-6:
        seta(ax, x0, y, dx, 0, cor, lw=lw, hw=.26, hl=.5)
    tip = x0 + dx; sg = np.sign(dx) or 1
    M(ax, tip + sg * .14, y - .1, lbl, size=size, ha="left" if sg > 0 else "right")


def eixos(ax, ox, oy, L, h=1.25, rot="t", cor=DIM, roty=(("x", X),)):
    ax.plot([ox, ox + L], [oy, oy], color=cor, lw=1.6, zorder=3)
    seta(ax, ox + L - .05, oy, .25, 0, cor, lw=1.6, hw=.18, hl=.35)
    ax.plot([ox, ox], [oy - h, oy + h], color=cor, lw=1.6, zorder=3)
    if roty:
        M(ax, ox + .12, oy + h + .12, list(roty), size=19)
    if rot:
        M(ax, ox + L + .38, oy - .12, [(rot, WH)], size=20, ha="center")


def curva(ax, ox, oy, L, f, cor, lw=3.4, ls="-", alpha=1, t0=0):
    t = np.linspace(t0, L, 600)
    ax.plot(ox + t, oy + f(t), color=cor, lw=lw, ls=ls, alpha=alpha, zorder=4, solid_capstyle="round")


def chave_h(ax, x0, x1, y, cor, lbl=None, lbl_parts=None, cima=True, size=22):
    d = .14 if cima else -.14
    ax.plot([x0, x0, x1, x1], [y - d, y, y, y - d], color=cor, lw=1.8, zorder=5)
    ax.plot([(x0 + x1) / 2] * 2, [y, y + d * .8], color=cor, lw=1.8, zorder=5)
    if lbl_parts:
        M(ax, (x0 + x1) / 2, y + (.3 if cima else -.55), lbl_parts, size=size, ha="center")


def chave_v(ax, x, y0, y1, cor, lbl_parts=None, size=22, lado=-1):
    d = .14 * lado
    ax.plot([x - d, x, x, x - d], [y0, y0, y1, y1], color=cor, lw=1.8, zorder=5)
    ax.plot([x, x + d * .8], [(y0 + y1) / 2] * 2, color=cor, lw=1.8, zorder=5)
    if lbl_parts:
        M(ax, x + .45 * lado, (y0 + y1) / 2 - .12, lbl_parts, size=size, ha="center")


def moldura(ax, x0, y0, x1, y1, cor=MOLD):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0,rounding_size=.1", fill=False, ec=cor, lw=1.8, zorder=5))


def selo(ax, x, y, txt, borda, size=15, w=None):
    t = T(ax, x, y, txt, WH, size=size, ha="center", z=8)
    r = ax.figure.canvas.get_renderer(); bb = t.get_window_extent(r); inv = ax.transData.inverted()
    (a0, b0), (a1, b1) = inv.transform([[bb.x0, bb.y0], [bb.x1, bb.y1]])
    w = w or (a1 - a0) + .5
    ax.add_patch(FancyBboxPatch((x - w / 2, y - .24), w, .48, boxstyle="round,pad=0,rounding_size=.1", fc="#081A22", ec=borda, lw=1.8, zorder=7))


def cartao_em(ax, x, y, linhas, escala=1.0, ok=None):
    """cartão ENSINO MÉDIO pequeno no canto (passo 2 da ponte). ok = índice da linha que ganha ✓."""
    w, h = 3.3 * escala, (0.62 + .55 * len(linhas)) * escala
    ax.add_patch(FancyBboxPatch((x, y - h), w, h, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=GEO, lw=1.4, zorder=7, alpha=.95))
    T(ax, x + .18, y - .26 * escala, "ENSINO MÉDIO", GEO, size=11 * escala, z=8)
    for i, parts in enumerate(linhas):
        yy = y - (.75 + .55 * i) * escala
        M(ax, x + .25, yy - .1, parts, size=20 * escala, z=8)
        if ok is not None and i in (ok if isinstance(ok, (list, tuple)) else [ok]):
            T(ax, x + w - .32, yy, "✓", TURQ, size=20 * escala, ha="center", z=8)


def salvar(fig, nome):
    if SO and nome.split("_")[0] not in SO:
        plt.close(fig); return
    fig.savefig(OUT / nome, dpi=100, pil_kwargs={"quality": 93}); plt.close(fig); print("ok", nome)


cosq = lambda t: np.cos(np.pi * t / 2)        # 1 u no eixo t = T/4
senq = lambda t: np.sin(np.pi * t / 2)


CYA = "#35D9FF"; MAG = "#EA63FF"
LARG = []
def C(ax, i, parts, size=28, x=None):
    x0, tot = M(ax, COLX if x is None else x, LIN[i], parts, size=size)
    if x0 + tot > 7.6: LARG.append((ax.figure._nome if hasattr(ax.figure, "_nome") else "?", i, round(x0 + tot, 2)))
    return x0 + tot

def barra(ax, x, y0, h, fk, w=.42, rot=True):
    ax.add_patch(Rectangle((x - w / 2, y0), w, h * fk, color=CYA, zorder=4))
    ax.add_patch(Rectangle((x - w / 2, y0 + h * fk), w, h * (1 - fk), color=MAG, zorder=4))
    ax.add_patch(Rectangle((x - w / 2, y0), w, h, fill=False, ec=WH, lw=1.6, zorder=5))
    if rot:
        M(ax, x, y0 + h + .18, [("E", WH)], size=20, ha="center")
        if fk > .12: M(ax, x + w / 2 + .12, y0 + h * fk / 2 - .1, [("K", CYA)], size=18)
        if fk < .88: M(ax, x + w / 2 + .12, y0 + h * (1 + fk) / 2 - .1, [("U", MAG)], size=18)

def ponteiro(ax, cx, cy, r, th, cor=X, lw=3.2, circ=True, ls="-", arco=True, rot=None):
    if circ: ax.add_patch(Circle((cx, cy), r, fill=False, ec=cor, lw=1.2, ls=(0, (4, 4)), alpha=.7, zorder=3))
    px, py = cx + r * np.cos(th), cy + r * np.sin(th)
    seta(ax, cx, cy, px - cx, py - cy, cor, lw=lw, hw=.22, hl=.42)
    if arco: ax.add_patch(Arc((cx, cy), .9, .9, theta1=min(0, np.degrees(th)), theta2=max(0, np.degrees(th)), color=ANG, lw=1.8, zorder=4))
    if rot: M(ax, px + .12, py + .05, rot, size=20)
    return px, py

def nome(fig, n): fig._nome = n

sel_no = lambda ax: selo(ax, 3.4, 3.3, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ, size=14, w=5.4)

# ════════ 01 H1 · a roda, o bloco e o desenho (v2: tudo em cruzamentos) ════════
fig, ax = tela(None); nome(fig, "01")
rx, ry, R = -4, 1, 1.5; th = np.radians(35)
for xx in (rx - 1, rx, rx + 1): seta(ax, xx, 3.7, 0, -.8, "#FFF3C4", lw=2.2, hw=.2, hl=.38)
T(ax, rx + 1.4, 3.3, "LUZ", "#FFF3C4", size=20, bold=False)
ax.add_patch(Circle((rx, ry), R, fill=False, ec=STEEL, lw=3.4)); ax.plot([rx], [ry], "o", color=STEEL)
px, py = rx + R * np.cos(th), ry + R * np.sin(th)
ax.plot([rx, px], [ry, py], color=STEEL, lw=2); ax.add_patch(Circle((px, py), .13, color=ANG, zorder=6))
ax.plot([rx - 2, rx + 2], [-1, -1], color=STEEL, lw=2.4)                      # anteparo
ax.plot([px - .02, px + .02], [-1, -1], color=ANG, lw=9, solid_capstyle="round", zorder=6)   # sombra: ponto grosso na régua
ax.plot([px, px], [py - .14, -.95], color=ANG, lw=1.3, ls=":", alpha=.75)
bancada(ax, -3, -7, rx, d=R * np.cos(th), s=1.0, rot_m=None, rot_k=None, eq_lbl=False, xfim=-1.5, borda=2.4)
ax.plot([px, px], [-1.05, -1.95], color=WH, lw=1.2, ls=(0, (3, 3)), alpha=.7)
ax.add_patch(Rectangle((1, -2), 4, 4, fill=False, ec=GEO, lw=1.6, zorder=3))        # painel 4x4 u, cantos em inteiros
tt = np.linspace(0, 1.55 * np.pi, 900); cx_, cy_ = 3, 0
ax.plot(cx_ + 1.7 * np.cos(2 * tt), cy_ + 1.7 * np.cos(3 * tt + np.pi / 4), color=X, lw=2.8, zorder=4)
ax.add_patch(Circle((cx_ + 1.7 * np.cos(2 * tt[-1]), cy_ + 1.7 * np.cos(3 * tt[-1] + np.pi / 4)), .1, color=WH, zorder=6))
T(ax, COLX, 2.9, "COINCIDÊNCIA?", WH, size=34)
salvar(fig, "01_H1_roda_bloco_desenho.jpg")

# ════════ 02 A1 · bem-vindos ════════
fig, ax = tela(None, wm=False); nome(fig, "02")
lg = np.asarray(LOGO); ax.imshow(lg, extent=(-2.0, 2.0, 2.2, 2.2 + 4.0 * LOGO.height / LOGO.width), zorder=6)
T(ax, 0, 1.35, "FÍSICA II · EP. 02", TURQ, size=20, ha="center")
T(ax, 0, .55, "ENERGIA, FASE E SUPERPOSIÇÃO DE MHS", WH, size=40, ha="center")
T(ax, 0, -.15, "NESTE VÍDEO: O CÍRCULO POR TRÁS DO MHS", DIM, size=20, ha="center")
M(ax, 0, -1.6, [("a", ACC), ("=-", WH), ("\\omega^2", VEL), ("x", X), ("\\quad\\Rightarrow\\quad", WH), ("x", X), ("=", WH), ("A", X), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)], size=34, ha="center")
salvar(fig, "02_A1_bem_vindos.jpg")

# ════════ 03 R1 · ensino médio ════════
fig, ax = tela("O QUE VOCÊ JÁ SABE"); nome(fig, "03")
ax.add_patch(FancyBboxPatch((-5.6, -2.75), 8.4, 5.8, boxstyle="round,pad=0,rounding_size=.15", fc="#0A1E28", ec=GEO, lw=2, zorder=5, alpha=.96))
selo(ax, -4.05, 2.68, "ENSINO MÉDIO", GEO, size=15, w=2.6)
T(ax, -1.4, 1.95, "COMO VOCÊ VIU NO ENSINO MÉDIO", WH, size=22, ha="center", z=8)
M(ax, -1.4, .95, [("E_c", CYA), ("=", WH), ("m", MAS), ("\\,v^2", VEL), ("/2", WH)], size=40, ha="center", z=8)
M(ax, -1.4, -.05, [("E_{el}", MAG), ("=", WH), ("k", KM), ("\\,x^2", X), ("/2", WH)], size=40, ha="center", z=8)
M(ax, -1.4, -1.05, [("E_m", WH), ("=", WH), ("k", KM), ("\\,A^2", X), ("/2=", WH), ("@CONSTANTE", WH)], size=40, ha="center", z=8)
T(ax, -1.4, -1.95, "MHS = PROJEÇÃO DO MCU", WH, size=28, ha="center", z=8)
selo(ax, 5.2, .25, "ENSINO SUPERIOR", TURQ, size=16, w=3.3)
T(ax, 5.2, -.55, "DE ONDE ISSO VEM?", WH, size=26, ha="center")
salvar(fig, "03_R1_ensino_medio.jpg")

# ════════ 04 B1-1 · energia guardada na mola ════════
fig, ax = tela("A ENERGIA GUARDADA NA MOLA"); nome(fig, "04")
bancada(ax, .4, -6.8, -3.5, d=1.5)
vet(ax, -3.5, 2.4, 1.5, X, [("x", X)], lw=2.6)
vet(ax, -2.0, -.1, -1.5, FC, [("F", FC)], lw=3)
ox, oy = -4.0, -1.0
ax.plot([ox, ox + 2.3], [oy, oy], color=DIM, lw=1.6); seta(ax, ox + 2.25, oy, .2, 0, DIM, lw=1.6, hw=.16, hl=.3)
ax.plot([ox, ox], [oy + .3, oy - 2.0], color=DIM, lw=1.6)
M(ax, ox + 2.65, oy - .12, [("x", X)], size=20, ha="center"); M(ax, ox - .3, oy - 2.05, [("F", FC)], size=20, ha="center")
xs = np.linspace(0, 1.9, 10); ax.plot(ox + xs, oy - xs, color=FC, lw=2.4)
ax.add_patch(Polygon([(ox, oy), (ox + 1.5, oy), (ox + 1.5, oy - 1.5)], closed=True, fc=MAG, alpha=.38, ec=MAG, lw=1.4, zorder=3))
M(ax, ox + 1.0, oy - .62, [("U", MAG)], size=22, ha="center")
M(ax, ox + 1.9, oy - 1.85, [("-k", KM), ("\\,x", X)], size=18)
ax.plot([ox + 1.5] * 2, [oy + .1, oy - .1], color=X, lw=1.4); M(ax, ox + 1.5, oy + .2, [("x", X)], size=16, ha="center")
C(ax, 0, [("W_{mola}", FC), ("=\\int_0^{x}", WH), ("F", FC), ("\\,ds", WH)], size=22)
C(ax, 1, [("W_{mola}", FC), ("=\\int_0^{x}(-", WH), ("k", KM), ("\\,s", X), (")\\,ds", WH)], size=22)
C(ax, 2, [("W_{mola}", FC), ("=-", WH), ("k", KM), ("\\,[s^2/2]_0^{x}=-", WH), ("k", KM), ("\\,(", WH), ("x^2", X), ("/2-0)", WH)], size=26)
C(ax, 3, [("U", MAG), ("=-", WH), ("W_{mola}", FC)])
moldura(ax, COLX - .25, LIN[4] - .35, 2.9, LIN[4] + .5)
C(ax, 4, [("U", MAG), ("=\\frac{1}{2}", WH), ("k", KM), ("\\,x^2", X)])
C(ax, 5, [("U", MAG), ("@= ÁREA DO TRIÂNGULO:", WH), ("\\frac{1}{2}\\cdot", WH), ("x", X), ("\\cdot", WH), ("k", KM), ("\\,x", X)], size=26)
cartao_em(ax, 4.3, 3.45, [[("E_{el}", MAG), ("=", WH), ("k", KM), ("\\,x^2", X), ("/2", WH)]], escala=.85, ok=0)
salvar(fig, "04_B1-1_energia_mola.jpg")

# ════════ 05 B1-2 · energia total (v2: cartão fora das contas, bancada centrada e em cruzamentos) ════════
fig, ax = tela("A ENERGIA TOTAL NÃO MUDA"); nome(fig, "05")
bancada(ax, -1, -7, -4, d=1, xfim=-1.5)
vet(ax, -4, 1.0, 1, X, [("x", X)], lw=2.6); vet(ax, -3, 1.6, -1.2, VEL, [("v", VEL)], lw=2.6)
barra(ax, -1, -1, 2.4, 1 - .36)
C(ax, 0, [("E", WH), ("=", WH), ("K", CYA), ("+", WH), ("U", MAG), ("=\\frac{1}{2}", WH), ("m", MAS), ("\\,v^2", VEL), ("+\\frac{1}{2}", WH), ("k", KM), ("\\,x^2", X)], size=26)
C(ax, 1, [("x", X), ("=", WH), ("A", X), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), ("),\\ ", WH), ("v", VEL), ("=-", WH), ("A", X), ("\\omega", VEL), ("\\,\\mathrm{sen}(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)], size=24)
C(ax, 2, [("K", CYA), ("=\\frac{1}{2}", WH), ("m", MAS), ("\\,A^2", X), ("\\omega^2", VEL), ("\\,\\mathrm{sen}^2(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)], size=26)
C(ax, 3, [("m", MAS), ("\\,\\omega^2", VEL), ("=", WH), ("k", KM), ("\\ \\Rightarrow\\ ", WH), ("K", CYA), ("=\\frac{1}{2}", WH), ("k", KM), ("\\,A^2", X), ("\\,\\mathrm{sen}^2(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)], size=24)
C(ax, 4, [("U", MAG), ("=\\frac{1}{2}", WH), ("k", KM), ("\\,A^2", X), ("\\cos^2(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)], size=26)
C(ax, 5, [("E", WH), ("=\\frac{1}{2}", WH), ("k", KM), ("\\,A^2", X), ("(\\mathrm{sen}^2+\\cos^2)", WH)], size=26)
moldura(ax, COLX - .25, LIN[6] - .4, 3.6, LIN[6] + .55)
C(ax, 6, [("E", WH), ("=\\frac{1}{2}", WH), ("k", KM), ("\\,A^2", X)])
cartao_em(ax, -7.5, 3.1, [[("E_m", WH), ("=", WH), ("k", KM), ("\\,A^2", X), ("/2", WH)]], escala=.85, ok=0)   # sobre o desenho, longe das contas
salvar(fig, "05_B1-2_energia_total.jpg")

# ════════ 06 B1-3 · dE/dt = 0 ════════
fig, ax = tela("A CONSERVAÇÃO SAI DA EQUAÇÃO"); nome(fig, "06")
bancada(ax, .4, -6.8, -3.5, d=.6, xfim=-1.3)
barra(ax, -.9, .4, 2.4, .64)
sel_no(ax)
C(ax, 0, [("dE", WH), ("/dt=d/dt\\,(\\frac{1}{2}", WH), ("m", MAS), ("\\,v^2", VEL), ("+\\frac{1}{2}", WH), ("k", KM), ("\\,x^2", X), (")", WH)], size=26)
C(ax, 1, [("=", WH), ("m", MAS), ("\\,v", VEL), ("\\,(d", WH), ("v", VEL), ("/dt)+", WH), ("k", KM), ("\\,x", X), ("\\,(d", WH), ("x", X), ("/dt)", WH)])
C(ax, 2, [("=", WH), ("m", MAS), ("\\,v", VEL), ("\\,a", ACC), ("+", WH), ("k", KM), ("\\,x", X), ("\\,v", VEL)])
C(ax, 3, [("=", WH), ("v", VEL), ("\\,(", WH), ("m", MAS), ("\\,a", ACC), ("+", WH), ("k", KM), ("\\,x", X), (")", WH)])
C(ax, 4, [("m", MAS), ("\\,a", ACC), ("=-", WH), ("k", KM), ("\\,x", X), ("\\ \\Rightarrow\\ ", WH), ("m", MAS), ("\\,a", ACC), ("+", WH), ("k", KM), ("\\,x", X), ("=0", WH)])
moldura(ax, COLX - .25, LIN[5] - .4, 3.4, LIN[5] + .55)
C(ax, 5, [("dE", WH), ("/dt=0", WH)])
salvar(fig, "06_B1-3_conservacao.jpg")

# ════════ 07 B1-4 · gráfico de energia ════════
fig, ax = tela("O GRÁFICO DA ENERGIA"); nome(fig, "07")
bancada(ax, .6, -6.8, -3.5, d=.6, xfim=-1.3, eq_lbl=False)
ox, oy = -3.5, -3.2
ax.plot([ox - 2.7, ox + 2.7], [oy, oy], color=DIM, lw=1.6); seta(ax, ox + 2.65, oy, .2, 0, DIM, lw=1.6, hw=.16, hl=.3)
ax.plot([ox, ox], [oy, oy + 3.45], color=DIM, lw=1.6)
M(ax, ox + 3.05, oy - .12, [("x", X)], size=20, ha="center"); M(ax, ox + .12, oy + 3.55, [("@ENERGIA", DIM)], size=14)
xs = np.linspace(-2.05, 2.05, 300)
ax.plot(ox + xs, oy + .8 * xs ** 2, color=MAG, lw=2.8); xk = np.linspace(-2, 2, 200); ax.plot(ox + xk, oy + 3.2 - .8 * xk ** 2, color=CYA, lw=2.0, alpha=.85)
ax.plot([ox - 2.5, ox + 2.5], [oy + 3.2] * 2, color=WH, lw=2.2); M(ax, ox + 2.55, oy + 3.08, [("E", WH)], size=20)
xm = 1.2; ax.plot([ox + xm] * 2, [oy, oy + .8 * xm ** 2], color=MAG, lw=4.5); ax.plot([ox + xm] * 2, [oy + .8 * xm ** 2, oy + 3.2], color=CYA, lw=4.5)
M(ax, ox + xm + .15, oy + .4, [("U", MAG)], size=20); M(ax, ox + xm + .15, oy + 2.2, [("K", CYA)], size=20)
for s_ in (-2, 2):
    ax.add_patch(Circle((ox + s_, oy + 3.2), .08, color=WH, zorder=6)); ax.plot([ox + s_] * 2, [oy, oy + 3.2], color=WH, lw=1, ls=":")
M(ax, ox - 2.3, oy + .12, [("-A", X)], size=18, ha="center"); M(ax, ox + 2.3, oy + .12, [("+A", X)], size=18, ha="center")
T(ax, ox - 2.0, oy + 3.5, "RETORNO", DIM, size=11, ha="center", bold=False); T(ax, ox + 2.0, oy + 3.5, "RETORNO", DIM, size=11, ha="center", bold=False)
C(ax, 0, [("U", MAG), ("(", WH), ("x", X), (")=\\frac{1}{2}", WH), ("k", KM), ("\\,x^2", X), ("@:  PARÁBOLA", WH)])
C(ax, 1, [("K", CYA), ("=", WH), ("E", WH), ("-", WH), ("U", MAG)])
C(ax, 2, [("K", CYA), ("=0\\ \\Rightarrow\\ \\frac{1}{2}", WH), ("k", KM), ("\\,x^2", X), ("=\\frac{1}{2}", WH), ("k", KM), ("\\,A^2", X), ("\\ \\Rightarrow\\ ", WH), ("x", X), ("=\\pm", WH), ("A", X)], size=26)
C(ax, 3, [("\\frac{1}{2}", WH), ("m", MAS), ("\\,v^2", VEL), ("=\\frac{1}{2}", WH), ("k", KM), ("\\,A^2", X), ("-\\frac{1}{2}", WH), ("k", KM), ("\\,x^2", X)])
C(ax, 4, [("v^2", VEL), ("=(", WH), ("k", KM), ("/", WH), ("m", MAS), (")(", WH), ("A^2", X), ("-", WH), ("x^2", X), (")=", WH), ("\\omega^2", VEL), ("(", WH), ("A^2", X), ("-", WH), ("x^2", X), (")", WH)], size=26)
moldura(ax, COLX - .25, LIN[5] - .45, 5.0, LIN[5] + .6)
C(ax, 5, [("v", VEL), ("=\\pm", WH), ("\\omega", VEL), ("<R", WH), ("A^2", X), ("-", WH), ("x^2", X), ("R>", WH)])
salvar(fig, "07_B1-4_grafico_energia.jpg")

# ════════ 08 B1-5 · K e U com 2ω ════════
fig, ax = tela("A ENERGIA TROCA DE MÃOS"); nome(fig, "08")
bancada(ax, .4, -6.8, -3.5, d=.7 * np.cos(np.pi / 4), xfim=-1.3, eq_lbl=False)
sel_no(ax)
eixos(ax, -6.8, -.55, 6.0, h=.75, roty=(("x", X),))
curva(ax, -6.8, -.55, 6.0, lambda t: .65 * cosq(t), X)
eixos(ax, -6.8, -3.3, 6.0, h=0, roty=None)
ax.plot([-6.8, -6.8], [-3.3, -1.6], color=DIM, lw=1.6); M(ax, -6.68, -1.65, [("K", CYA), (",", WH), ("U", MAG)], size=19)
curva(ax, -6.8, -3.3, 6.0, lambda t: 1.5 * senq(t) ** 2, CYA, lw=2.8)
curva(ax, -6.8, -3.3, 6.0, lambda t: 1.5 * cosq(t) ** 2, MAG, lw=2.8)
ax.plot([-6.8, -.8], [-2.55, -2.55], color=WH, lw=1.2, ls=(0, (5, 4)), alpha=.8); M(ax, -.7, -2.65, [("E", WH), ("/2", WH)], size=16)
for tk in (.5, 1.5, 2.5, 3.5, 4.5, 5.5): ax.add_patch(Circle((-6.8 + tk, -2.55), .06, color=WH, zorder=6))
C(ax, 0, [("\\mathrm{sen}^2", WH), ("\\theta", ANG), ("=(1-\\cos 2", WH), ("\\theta", ANG), (")/2,\\ \\ \\cos^2", WH), ("\\theta", ANG), ("=(1+\\cos 2", WH), ("\\theta", ANG), (")/2", WH)], size=24)
C(ax, 1, [("K", CYA), ("=(", WH), ("E", WH), ("/2)(1-\\cos 2", WH), ("\\theta", ANG), (")", WH)])
C(ax, 2, [("U", MAG), ("=(", WH), ("E", WH), ("/2)(1+\\cos 2", WH), ("\\theta", ANG), (")", WH)])
C(ax, 3, [("2", WH), ("\\theta", ANG), ("=2", WH), ("\\omega", VEL), ("t+2", WH), ("\\phi", ANG), ("@:  FREQUÊNCIA", WH), ("\\ 2", WH), ("\\omega", VEL)])
C(ax, 4, [("@MÉDIA:", WH), ("\\bar K", CYA), ("=", WH), ("\\bar U", MAG), ("=", WH), ("E", WH), ("/2", WH)])
salvar(fig, "08_B1-5_K_U_2omega.jpg")

# ════════ 09 B1-6 · números ════════
fig, ax = tela("NÚMEROS NA BANCADA"); nome(fig, "09")
bancada(ax, .6, -6.8, -3.5, d=.5, xfim=-1.3)
T(ax, -6.6, -.05, "k = 200 N/m    m = 0,50 kg    A = 2,0 cm", WH, size=15)
for xb, fk, lb in [(-3.5, 1.0, [("x", X), ("=0", WH)]), (-3.0, .75, [("x", X), ("=", WH), ("A", X), ("/2", WH)]), (-2.5, 0.0, [("x", X), ("=", WH), ("A", X)])]:
    barra(ax, xb - 2.3 + (xb + 3.5) * 2.6, -2.6, 1.6, fk, w=.5, rot=False)
    M(ax, xb - 2.3 + (xb + 3.5) * 2.6, -3.1, lb, size=16, ha="center")
ax.add_patch(Rectangle((-1.2, -.95), .25, .25, color=CYA)); M(ax, -.85, -.95, [("K", CYA)], size=18); ax.add_patch(Rectangle((-1.2, -1.45), .25, .25, color=MAG)); M(ax, -.85, -1.45, [("U", MAG)], size=18)
C(ax, 0, [("E", WH), ("=\\frac{1}{2}\\cdot 200\\cdot(0{,}020)^2", WH)])
C(ax, 1, [("E", WH), ("=100\\cdot 0{,}000400=0{,}040\\ \\mathrm{J}", WH)])
C(ax, 2, [("v_{max}", VEL), ("=\\sqrt{2E/m}=\\sqrt{0{,}080/0{,}50}=\\sqrt{0{,}16}=", WH), ("0{,}40\\ \\mathrm{m/s}", VEL)], size=24)
C(ax, 3, [("x", X), ("=1{,}0\\ \\mathrm{cm}:\\ ", WH), ("U", MAG), ("=\\frac{1}{2}\\cdot 200\\cdot(0{,}010)^2=0{,}010\\ \\mathrm{J}", WH)], size=24)
C(ax, 4, [("K", CYA), ("=0{,}040-0{,}010=0{,}030\\ \\mathrm{J}", WH)])
C(ax, 5, [("v", VEL), ("=\\sqrt{2\\cdot 0{,}030/0{,}50}=\\sqrt{0{,}12}\\approx 0{,}35\\ \\mathrm{m/s}", WH)], size=26)
C(ax, 6, [("K", CYA), ("=", WH), ("U", MAG), ("\\ \\Rightarrow\\ ", WH), ("x", X), ("=", WH), ("A", X), ("/\\sqrt{2}\\approx 1{,}41\\ \\mathrm{cm}", WH)])
salvar(fig, "09_B1-6_numeros.jpg")

# ════════ 10 B1-7 · pequenas oscilações ════════
fig, ax = tela("POR QUE PEQUENAS OSCILAÇÕES"); nome(fig, "10")
ox, oy = -3.5, -3.0
ax.add_patch(Rectangle((ox - 1.0, oy), 2.0, 5.2, color=TURQ, alpha=.09, zorder=1))
ax.plot([ox - 3.2, ox + 3.2], [oy, oy], color=DIM, lw=1.6); ax.plot([ox, ox], [oy, oy + 5.3], color=DIM, lw=1.6)
M(ax, ox + 3.45, oy - .12, [("x", X)], size=20, ha="center")
xs = np.linspace(-2.45, 2.45, 300); ax.plot(ox + xs, oy + .65 * xs ** 2, color=MAG, lw=2.8)
xr = np.linspace(-1.75, 1.75, 300); ax.plot(ox + xr, oy + .65 * xr ** 2 + .2 * xr ** 4, color=GEO, lw=2.2, ls=(0, (6, 3)))
ax.plot([ox - 1.0, ox + 1.0], [oy + .65] * 2, color=WH, lw=2.2); M(ax, ox + 1.15, oy + .55, [("E", WH)], size=18)
M(ax, ox + 2.0, oy + 4.25, [("U", MAG), ("=\\frac{1}{2}", WH), ("k", KM), ("x^2", X)], size=20)
T(ax, ox - 2.9, oy + 4.3, "MOLA REAL", GEO, size=13, bold=False, ha="center")
T(ax, ox, oy + 5.5, "PEQUENAS OSCILAÇÕES", TURQ, size=15, ha="center")
C(ax, 0, [("@HOOKE: VÁLIDA PARA DEFORMAÇÃO PEQUENA", WH)])
C(ax, 1, [("@AMPLITUDE PEQUENA", WH), ("\\ \\Rightarrow\\ ", WH), ("U", MAG), ("\\approx\\frac{1}{2}", WH), ("k", KM), ("\\,x^2", X), ("\\ \\Rightarrow\\ ", WH), ("@MHS", WH)], size=26)
salvar(fig, "10_B1-7_pequenas.jpg")

def sen(t): return "\\,\\mathrm{sen}" + t
# ════════ 11 B2-1 · amplitude a partir da largada ════════
fig, ax = tela("O CASO GERAL: AMPLITUDE PELA LARGADA"); nome(fig, "11")
bancada(ax, 1.3, -6.8, -3.5, d=.75, xfim=-1.0)
vet(ax, -2.75, 2.85, .9, VEL, [("v_0", VEL)], lw=2.6); vet(ax, -3.5, 3.3, .75, X, [("x_0", X)], lw=2.4)
tx, ty = -5.0, -.3
ax.plot([tx, tx + 1.5], [ty, ty], color=X, lw=3); ax.plot([tx + 1.5, tx + 1.5], [ty, ty - 2.0], color=X, lw=3)
ax.plot([tx, tx + 1.5], [ty, ty - 2.0], color=X, lw=4.2)
ax.add_patch(Rectangle((tx + 1.3, ty - .2), .2, .2, fill=False, ec=WH, lw=1))
M(ax, tx + .75, ty + .18, [("x_0", X), ("=1{,}5", WH)], size=18, ha="center")
M(ax, tx + 1.65, ty - 1.1, [("v_0", VEL), ("/", WH), ("\\omega", VEL), ("=2{,}0", WH)], size=18)
M(ax, tx + .25, ty - 1.4, [("A", X), ("=2{,}5", WH)], size=18, ha="right")
T(ax, tx + .75, ty - 2.55, "1 u = 1 cm", DIM, size=12, ha="center", bold=False)
C(ax, 0, [("x", X), ("(0)=", WH), ("x_0", X), (",\\ \\ ", WH), ("v", VEL), ("(0)=", WH), ("v_0", VEL)])
C(ax, 1, [("\\frac{1}{2}", WH), ("k", KM), ("\\,x_0^2", X), ("+\\frac{1}{2}", WH), ("m", MAS), ("\\,v_0^2", VEL), ("=\\frac{1}{2}", WH), ("k", KM), ("\\,A^2", X)], size=26)
C(ax, 2, [("A^2", X), ("=", WH), ("x_0^2", X), ("+(", WH), ("m", MAS), ("/", WH), ("k", KM), (")\\,", WH), ("v_0^2", VEL)], size=26)
moldura(ax, COLX - .25, LIN[3] - .45, 4.1, LIN[3] + .6)
C(ax, 3, [("A", X), ("=", WH), ("<R", WH), ("x_0^2", X), ("+", WH), ("v_0^2", VEL), ("/", WH), ("\\omega^2", VEL), ("R>", WH)], size=26)
C(ax, 4, [("x_0", X), ("=0{,}015\\ \\mathrm{m},\\ \\ ", WH), ("v_0", VEL), ("/", WH), ("\\omega", VEL), ("=0{,}40/20=0{,}020\\ \\mathrm{m}", WH)], size=24)
C(ax, 5, [("A^2", X), ("=0{,}000225+0{,}000400=0{,}000625", WH)], size=24)
C(ax, 6, [("A", X), ("=0{,}025\\ \\mathrm{m}=2{,}5\\ \\mathrm{cm}", WH)], size=26)
C(ax, 7, [("x", X), ("(t)=", WH), ("x_0", X), ("\\cos", WH), ("\\omega", VEL), ("t+(", WH), ("v_0", VEL), ("/", WH), ("\\omega", VEL), (")", WH), (sen(""), WH), ("\\,\\omega", VEL), ("t", WH)], size=24)
salvar(fig, "11_B2-1_amplitude_largada.jpg")

# ════════ 12 B2-2 · fase pelo quadrante (v2: origem em cruzamento, fantasma discreto) ════════
fig, ax = tela("A FASE PELO QUADRANTE"); nome(fig, "12")
sel_no(ax)
ox, oy = -5, -1
ax.plot([ox - 2, ox + 2], [oy, oy], color=DIM, lw=1.4); ax.plot([ox, ox], [oy + 2, oy - 2.2], color=DIM, lw=1.4)
ax.plot([ox, ox + 1.5], [oy, oy], color=X, lw=3); ax.plot([ox + 1.5] * 2, [oy, oy - 2.0], color=X, lw=3); ax.plot([ox, ox + 1.5], [oy, oy - 2.0], color=X, lw=4.2)
ax.add_patch(Arc((ox, oy), 1.1, 1.1, theta1=-53.13, theta2=0, color=ANG, lw=2.4)); M(ax, ox + .75, oy - .45, [("\\phi", ANG)], size=22)
ax.plot([ox, ox - 1.5], [oy, oy + 2.0], color=X, lw=2.2, ls=(0, (4, 3)), alpha=.4)      # fantasma: 2º quadrante
T(ax, ox - 1.5, oy + 2.0 + .3, "✗", "#FF5A5A", size=22, ha="center")
T(ax, ox - 1.5, oy + 2.0 + .75, "NÃO: cos φ > 0", DIM, size=13, ha="center", bold=False)
T(ax, ox + 1.75, oy + .35, "I", DIM, size=20, ha="center"); T(ax, ox + 1.75, oy - .35, "IV", DIM, size=20, ha="center")
T(ax, ox - 1.75, oy + .35, "II", DIM, size=20, ha="center"); T(ax, ox - 1.75, oy - .35, "III", DIM, size=20, ha="center")
ax.add_patch(FancyBboxPatch((-7.5, 2.0), 4.6, .7, boxstyle="round,pad=0,rounding_size=.1", fc="#1C2630", ec=STEEL, lw=1.6))
T(ax, -5.2, 2.35, "tan⁻¹(−4/3) = −53,1°", WH, size=18, ha="center", bold=False)
C(ax, 0, [("x_0", X), ("=", WH), ("A", X), ("\\cos", WH), ("\\phi", ANG), (",\\ \\ ", WH), ("v_0", VEL), ("=-", WH), ("A", X), ("\\,\\omega", VEL), (sen(""), WH), ("\\,\\phi", ANG)], size=26)
C(ax, 1, [("\\cos", WH), ("\\phi", ANG), ("=", WH), ("x_0", X), ("/", WH), ("A", X), ("=0{,}015/0{,}025=0{,}6", WH)], size=26)
C(ax, 2, [(sen(""), WH), ("\\phi", ANG), ("=-", WH), ("v_0", VEL), ("/(", WH), ("A", X), ("\\omega", VEL), (")=-0{,}020/0{,}025=-0{,}8", WH)], size=26)
C(ax, 3, [("\\cos", WH), ("\\phi", ANG), (">0,\\ ", WH), (sen(""), WH), ("\\phi", ANG), ("<0\\ \\Rightarrow\\ ", WH), ("@4º QUADRANTE", WH)], size=26)
C(ax, 4, [("\\phi", ANG), ("\\approx -0{,}927\\ \\mathrm{rad}\\approx -53{,}1^{\\circ}", WH)], size=26)
C(ax, 5, [("\\tan", WH), ("\\phi", ANG), ("=-", WH), ("v_0", VEL), ("/(", WH), ("\\omega", VEL), ("x_0", X), (")=-4/3", WH), ("@:  SÓ A TANGENTE NÃO DECIDE", WH)], size=22)
moldura(ax, COLX - .25, LIN[6] - .4, 5.0, LIN[6] + .55)
C(ax, 6, [("x", X), ("(t)=0{,}025\\cos(20t-0{,}927)", WH)], size=26)
salvar(fig, "12_B2-2_fase_quadrante.jpg")

# ════════ 13 B2-3 · círculo de referência ════════
fig, ax = tela("O CÍRCULO DE REFERÊNCIA"); nome(fig, "13")
cx, cy, R = -3.5, .8, 1.6; th = np.radians(40)
ax.add_patch(Circle((cx, cy), R, fill=False, ec=X, lw=1.4, ls=(0, (4, 4)), alpha=.8))
qx, qy = cx + R * np.cos(th), cy + R * np.sin(th)
seta(ax, cx, cy, qx - cx, qy - cy, X, lw=3, hw=.2, hl=.4); ax.add_patch(Circle((qx, qy), .09, color=WH, zorder=6)); M(ax, qx + .15, qy + .08, [("Q", WH)], size=20)
ax.add_patch(Arc((cx, cy), .9, .9, theta1=0, theta2=40, color=ANG, lw=2)); M(ax, cx + .55, cy + .12, [("\\theta", ANG)], size=20)
ax.plot([cx - 2.2, cx + 2.2], [cy, cy], color=DIM, lw=1.2, alpha=.7)
yr = -1.2; ax.plot([cx - 2.2, cx + 2.2], [yr, yr], color=STEEL, lw=2); ax.plot([qx, qx], [qy, -2.1], color=WH, lw=1, ls=(0, (3, 3)), alpha=.75)
ax.add_patch(Circle((qx, yr), .1, color=X, zorder=6)); M(ax, qx + .12, yr - .45, [("P", X)], size=18)
tv = np.array([-np.sin(th), np.cos(th)]) * 1.0
seta(ax, qx, qy, tv[0], tv[1], VEL, lw=2.4, hw=.18, hl=.34); M(ax, qx + tv[0] - .5, qy + tv[1] + .05, [("v_Q", VEL)], size=18)
seta(ax, qx, yr + .18, tv[0], 0, VEL, lw=2.4, hw=.16, hl=.3)
ac = np.array([cx - qx, cy - qy]) / R * .8
seta(ax, qx, qy, ac[0], ac[1], ACC, lw=2.4, hw=.18, hl=.34); seta(ax, qx, yr - .18, ac[0], 0, ACC, lw=2.4, hw=.16, hl=.3)
bancada(ax, -3.3, -6.8, cx, d=R * np.cos(th) * .5 / .5 * 1, s=.6, rot_m=None, rot_k=None, eq_lbl=False, xfim=-.9)
C(ax, 0, [("Q", WH), ("@: MCU DE RAIO", WH), ("\\ A", X), (",\\ \\ ", WH), ("\\theta", ANG), ("=", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG)], size=26)
C(ax, 1, [("Q", WH), ("=(", WH), ("A", X), ("\\cos", WH), ("\\theta", ANG), (",\\ ", WH), ("A", X), (sen(""), WH), ("\\,\\theta", ANG), (")", WH)], size=26)
C(ax, 2, [("@SOMBRA:", WH), ("x", X), ("=", WH), ("A", X), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)], size=26)
C(ax, 3, [("|v_Q|=", VEL), ("\\omega", VEL), ("A", X), ("@, TANGENTE", WH), ("\\Rightarrow", WH), ("@SOMBRA:", WH), ("-", WH), ("\\omega", VEL), ("A", X), (sen("(") , WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")=", WH), ("v", VEL)], size=20)
C(ax, 4, [("|a_Q|=", ACC), ("\\omega^2", VEL), ("A", X), ("@, PARA O CENTRO", WH)], size=26)
C(ax, 5, [("@SOMBRA:", WH), ("-", WH), ("\\omega^2", VEL), ("A", X), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")=-", WH), ("\\omega^2", VEL), ("x", X), ("=", WH), ("a", ACC)], size=24)
moldura(ax, COLX - .25, LIN[6] - .4, 7.6, LIN[6] + .55)
C(ax, 6, [("@MHS = SOMBRA DO MCU;", WH), ("\\ \\phi", ANG), ("@= ÂNGULO EM", WH), ("\\ t=0", WH)], size=24)
cartao_em(ax, -7.5, 3.3, [[("@MHS = PROJEÇÃO DO MCU", WH)]], escala=.85, ok=0)
salvar(fig, "13_B2-3_circulo_referencia.jpg")

# ════════ 14 B2-4 · hélice do tempo (v2: câmera oblíqua parada, parede com o cosseno) ════════
fig, ax = tela("A HÉLICE DO TEMPO"); nome(fig, "14")
T(ax, 0, 3.3, "MOCK 2D DO QUADRO THREE.JS · CÂMERA OBLÍQUA (ELEVAÇÃO 25°, AZIMUTE 35°) PARADA 2,5 s", DIM, size=12, ha="center", bold=False)
ox0, oy0, Rr, P = -3, -1, 1.2, 2.4
bx, cz = .5, .3                                     # oblíqua: X += bx*z ; Y -= cz*z (o que está atrás sobe)
def proj(t, y, z): return ox0 + t + bx * z, oy0 + y - cz * z
zw = -Rr - 2.5                                      # parede de fundo
tt = np.linspace(0, 4 * P, 600)
wx, wy = proj(tt, Rr * np.cos(2 * np.pi * tt / P), zw)
ax.add_patch(Polygon([proj(0, -Rr - .3, zw), proj(4 * P, -Rr - .3, zw), proj(4 * P, Rr + .3, zw), proj(0, Rr + .3, zw)], closed=True, fc=GEO, alpha=.07, ec=GEO, lw=1))
ax.plot(wx, wy, color=X, lw=2.4, alpha=.9)
a0 = proj(0, 0, zw); a1 = proj(4 * P, 0, zw); ax.plot([a0[0], a1[0]], [a0[1], a1[1]], color=DIM, lw=1.2)
ph = np.linspace(0, 8 * np.pi, 2600); t_ = P * ph / (2 * np.pi); yy = Rr * np.cos(ph); zz = Rr * np.sin(ph)
hx, hy = proj(t_, yy, zz); fr = zz >= 0
ax.plot(np.where(~fr, hx, np.nan), np.where(~fr, hy, np.nan), color=X, lw=1.8, alpha=.45, ls=(0, (3, 3)))
ax.plot(np.where(fr, hx, np.nan), np.where(fr, hy, np.nan), color=X, lw=3.4)
cc = np.linspace(0, 2 * np.pi, 200); ex, ey = proj(0 * cc, Rr * np.cos(cc), Rr * np.sin(cc))
ax.plot(ex, ey, color=GEO, lw=1.2, ls=(0, (4, 4)), alpha=.7)
tx0, ty0 = proj(0, 0, 0); tx1, ty1 = proj(4 * P + .5, 0, 0)
seta(ax, tx0, ty0, tx1 - tx0, ty1 - ty0, DIM, lw=1.6, hw=.16, hl=.3); M(ax, tx1 + .2, ty1 - .1, [("t", WH)], size=20)
ax.plot([tx0, tx0], [ty0 - 1.7, ty0 + 1.7], color=DIM, lw=1.2); M(ax, tx0 + .12, ty0 + 1.75, [("x", X)], size=20)
seta(ax, tx0, ty0, 0, Rr, X, lw=3, hw=.2, hl=.4); M(ax, tx0 - .45, ty0 + .5, [("A", X)], size=20)
tq = 6.6; phq = 2 * np.pi * tq / P; qx, qy = proj(tq, Rr * np.cos(phq), Rr * np.sin(phq)); wqx, wqy = proj(tq, Rr * np.cos(phq), zw)
ax.add_patch(Circle((qx, qy), .11, color=WH, zorder=7)); M(ax, qx + .15, qy + .1, [("Q", WH)], size=19)
ax.plot([qx, wqx], [qy, wqy], color=WH, lw=1.1, ls=(0, (3, 3)), alpha=.7); ax.add_patch(Circle((wqx, wqy), .1, color=WH, zorder=7))
wp0 = proj(0, -Rr - .3, zw); wp1 = proj(P, -Rr - .3, zw)
chave_h(ax, wp0[0], wp1[0], wp0[1] - .12, ANG, cima=False)
M(ax, (wp0[0] + wp1[0]) / 2, wp0[1] - .7, [("T", VEL)], size=22, ha="center")
T(ax, -7.5, -3.3, "UMA VOLTA DO PONTEIRO = UM PERÍODO", WH, size=18)
salvar(fig, "14_B2-4_helice_threejs_mock.jpg")

# ════════ 15 B2-5 · plano de fase (v2: origem em cruzamento, bloco sobre o ponto) ════════
fig, ax = tela("O PLANO DE FASE"); nome(fig, "15")
sel_no(ax)
ox, oy, Ra = -4, -1, 2
ax.plot([ox - 2.6, ox + 2.6], [oy, oy], color=X, lw=1.6); seta(ax, ox + 2.55, oy, .2, 0, X, lw=1.6, hw=.16, hl=.3)
ax.plot([ox, ox], [oy - 2.4, oy + 2.4], color=VEL, lw=1.6); seta(ax, ox, oy + 2.35, 0, .2, VEL, lw=1.6, hw=.16, hl=.3)
M(ax, ox + 2.95, oy - .12, [("x", X)], size=20, ha="center"); M(ax, ox + .18, oy + 2.55, [("v", VEL), ("/", WH), ("\\omega", VEL)], size=20)
ax.add_patch(Circle((ox, oy), 1, fill=False, ec=WH, lw=1.2, ls=(0, (4, 4)), alpha=.55))
ax.add_patch(Circle((ox, oy), Ra, fill=False, ec=X, lw=2.8))
th = np.radians(-30); px, py = ox + Ra * np.cos(th), oy + Ra * np.sin(th)
seta(ax, ox, oy, px - ox, py - oy, X, lw=2.4, hw=.18, hl=.34); ax.add_patch(Circle((px, py), .1, color=WH, zorder=6))
M(ax, ox + .87 - .38, oy - 1.0 - .55, [("@RAIO", WH)], size=16, ha="center")
ax.add_patch(FancyArrowPatch((ox + 2.3 * np.cos(np.radians(75)), oy + 2.3 * np.sin(np.radians(75))), (ox + 2.3 * np.cos(np.radians(30)), oy + 2.3 * np.sin(np.radians(30))), connectionstyle="arc3,rad=-0.15", arrowstyle="-|>,head_width=4,head_length=8", color=ANG, lw=2, zorder=6))
T(ax, ox + 2.55, oy + 2.0, "HORÁRIO", ANG, size=12, ha="left")
bancada(ax, 2, -7, ox, d=px - ox, s=.5, rot_m=None, rot_k=None, eq_lbl=False, xfim=-1.5)
ax.plot([px, px], [py + .12, 2.0], color=WH, lw=1.1, ls=(0, (3, 3)), alpha=.7)
C(ax, 0, [("x", X), ("=", WH), ("A", X), ("\\cos", WH), ("\\theta", ANG), (",\\ \\ ", WH), ("v", VEL), ("/", WH), ("\\omega", VEL), ("=-", WH), ("A", X), (sen(""), WH), ("\\,\\theta", ANG)], size=26)
C(ax, 1, [("x^2", X), ("+(", WH), ("v", VEL), ("/", WH), ("\\omega", VEL), (")^2=", WH), ("A^2", X), ("(\\cos^2", WH), ("\\theta", ANG), ("+", WH), (sen("^2"), WH), ("\\theta", ANG), (")=", WH), ("A^2", X)], size=24)
C(ax, 2, [("@CÍRCULO DE RAIO", WH), ("\\ A", X), ("@, SENTIDO HORÁRIO", WH)], size=26)
C(ax, 3, [("E", WH), ("=\\frac{1}{2}", WH), ("k", KM), ("x^2", X), ("+\\frac{1}{2}", WH), ("m", MAS), ("v^2", VEL), ("=\\frac{1}{2}", WH), ("k", KM), ("[", WH), ("x^2", X), ("+(", WH), ("v", VEL), ("/", WH), ("\\omega", VEL), (")^2]", WH)], size=24)
moldura(ax, COLX - .25, LIN[4] - .4, 4.3, LIN[4] + .55)
C(ax, 4, [("E", WH), ("=\\frac{1}{2}", WH), ("k", KM), ("@(RAIO)²", WH)], size=28)
C(ax, 5, [("@NO PLANO (", WH), ("x", X), (",", WH), ("v", VEL), ("@): ELIPSE DE SEMIEIXOS", WH), ("\\ A", X), ("@E", WH), ("\\omega", VEL), ("A", X)], size=22)
salvar(fig, "15_B2-5_plano_fase.jpg")

# ════════ 16 B2-6 · diferença de fase ════════
fig, ax = tela("DIFERENÇA DE FASE"); nome(fig, "16")
d1 = .6
for yb, cor, dd in [(1.6, X1, d1), (.2, X2, 0.0)]:
    ax.add_patch(Rectangle((-7.0, yb), .1, 1.0, color=STEEL)); ax.plot([-7.0, -3.4], [yb, yb], color=STEEL, lw=2)
    mola(ax, -7.0, -5.3 + dd - .3, yb + .3, n=8, amp=.1)
    ax.add_patch(FancyBboxPatch((-5.3 + dd - .3, yb), .6, .6, boxstyle="round,pad=0,rounding_size=.05", fc=BLOCO, ec=cor, lw=2.2, zorder=4))
    ax.plot([-5.3, -5.3], [yb - .15, yb + .8], color=WH, lw=1, ls=(0, (3, 3)), alpha=.7)
cx, cy, R = -1.9, 1.3, 1.0
ax.add_patch(Circle((cx, cy), R, fill=False, ec=DIM, lw=1.2, ls=(0, (4, 4))))
a1 = np.radians(0); a2 = a1 + np.pi / 2
seta(ax, cx, cy, R * np.cos(a1), R * np.sin(a1), X1, lw=2.6, hw=.16, hl=.3); seta(ax, cx, cy, R * np.cos(a2), R * np.sin(a2), X2, lw=2.6, hw=.16, hl=.3)
ax.add_patch(Arc((cx, cy), .7, .7, theta1=0, theta2=90, color=ANG, lw=2)); M(ax, cx + .35, cy + .35, [("\\Delta\\phi", ANG)], size=18)
eixos(ax, -7.0, -2.0, 6.2, h=1.0, roty=(("x_1", X1), (",", WH), ("x_2", X2)))
curva(ax, -7.0, -2.0, 6.2, lambda t: .85 * cosq(t), X1, lw=2.6)
curva(ax, -7.0, -2.0, 6.2, lambda t: .85 * cosq(t + 1), X2, lw=2.6)
chave_h(ax, -7.0 + 3.0, -7.0 + 4.0, -.85, ANG, lbl_parts=[("T", WH), ("/4", WH)], size=16)
for i, (tx_, ok_) in enumerate([("Δφ = 0", False), ("Δφ = π/2", True), ("Δφ = π", False)]):
    selo(ax, -6.3 + i * 1.9, 3.2, tx_, ANG if ok_ else STEEL, size=13, w=1.7)
C(ax, 0, [("x_1", X1), ("=", WH), ("A", X), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi_1", ANG), ("),\\ ", WH), ("x_2", X2), ("=", WH), ("A", X), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi_2", ANG), (")", WH)], size=24)
C(ax, 1, [("\\Delta\\phi", ANG), ("=", WH), ("\\phi_2", ANG), ("-", WH), ("\\phi_1", ANG), ("@= CONSTANTE", WH)], size=26)
C(ax, 2, [("\\Delta\\phi", ANG), ("=0", WH), ("@: EM FASE", WH)], size=26)
C(ax, 3, [("\\Delta\\phi", ANG), ("=\\pi/2", WH), ("@: QUADRATURA (", WH), ("T", WH), ("/4)", WH)], size=26)
C(ax, 4, [("\\Delta\\phi", ANG), ("=\\pi", WH), ("@: OPOSIÇÃO,", WH), ("\\ x_2", X2), ("=-", WH), ("x_1", X1)], size=26)
salvar(fig, "16_B2-6_diferenca_fase.jpg")

# ════════ 17 B3-1 · soma de ponteiros ════════
fig, ax = tela("SUPERPOSIÇÃO: SOMA DE PONTEIROS"); nome(fig, "17")
ox, oy = -4.6, 1.0
a1, r1, a2, r2 = np.radians(20), 1.3, np.radians(85), 1.0
p1 = np.array([ox + r1 * np.cos(a1), oy + r1 * np.sin(a1)]); p2 = p1 + [r2 * np.cos(a2), r2 * np.sin(a2)]
ax.plot([ox - 2.2, ox + 2.6], [oy, oy], color=DIM, lw=1.2); ax.plot([ox, ox], [oy - 1.6, oy + 2.4], color=DIM, lw=1.2)
seta(ax, ox, oy, p1[0] - ox, p1[1] - oy, X1, lw=2.6, hw=.16, hl=.3); seta(ax, p1[0], p1[1], p2[0] - p1[0], p2[1] - p1[1], X2, lw=2.6, hw=.16, hl=.3)
seta(ax, ox, oy, p2[0] - ox, p2[1] - oy, X, lw=4, hw=.22, hl=.4)
M(ax, (ox + p1[0]) / 2 + .05, (oy + p1[1]) / 2 - .4, [("A_1", X1)], size=18); M(ax, p1[0] + .25, (p1[1] + p2[1]) / 2, [("A_2", X2)], size=18); M(ax, (ox + p2[0]) / 2 - .6, (oy + p2[1]) / 2 + .1, [("A", X)], size=20)
for xx, c in [(p1[0], X1), (p2[0], X)]: ax.plot([xx, xx], [oy, p2[1] if c == X else p1[1]], color=c, lw=1, ls=(0, (3, 3)), alpha=.7)
ax.add_patch(FancyArrowPatch((ox + 2.3, oy + .9), (ox + 1.4, oy + 2.0), connectionstyle="arc3,rad=0.25", arrowstyle="-|>,head_width=4,head_length=8", color=DIM, lw=1.6, zorder=6)); T(ax, ox + 2.5, oy + 1.9, "GIRA RÍGIDO", DIM, size=11, bold=False)
eixos(ax, -7.0, -2.2, 6.4, h=1.2, roty=(("x", X),))
curva(ax, -7.0, -2.2, 6.4, lambda t: .45 * np.cos(np.pi * t / 2 + a1), X1, lw=1.8)
curva(ax, -7.0, -2.2, 6.4, lambda t: .35 * np.cos(np.pi * t / 2 + a2), X2, lw=1.8)
curva(ax, -7.0, -2.2, 6.4, lambda t: .45 * np.cos(np.pi * t / 2 + a1) + .35 * np.cos(np.pi * t / 2 + a2), X, lw=3)
C(ax, 0, [("x_1''", X1), ("=-", WH), ("\\omega^2", VEL), ("x_1", X1), (",\\ \\ ", WH), ("x_2''", X2), ("=-", WH), ("\\omega^2", VEL), ("x_2", X2)])
C(ax, 1, [("(", WH), ("x_1", X1), ("+", WH), ("x_2", X2), (")''=-", WH), ("\\omega^2", VEL), ("(", WH), ("x_1", X1), ("+", WH), ("x_2", X2), (")", WH)])
moldura(ax, COLX - .25, LIN[2] - .4, 6.4, LIN[2] + .55)
C(ax, 2, [("@SOMA DE MHS = SOMA DE PONTEIROS", WH)], size=28)
salvar(fig, "17_B3-1_soma_ponteiros.jpg")

def fasor(ax, ox, oy, a1, r1, a2, r2, sc=1.0, lw=2.6, rot=True, eixo=True):
    p1 = np.array([ox + r1 * np.cos(a1), oy + r1 * np.sin(a1)]); p2 = p1 + [r2 * np.cos(a2), r2 * np.sin(a2)]
    if eixo:
        ax.plot([ox - .3, ox + max(p2[0] - ox, r1) + .5], [oy, oy], color=DIM, lw=1.1)
    seta(ax, ox, oy, *(p1 - [ox, oy]), X1, lw=lw, hw=.14 * sc, hl=.26 * sc)
    seta(ax, p1[0], p1[1], *(p2 - p1), X2, lw=lw, hw=.14 * sc, hl=.26 * sc)
    if np.hypot(*(p2 - [ox, oy])) > .05: seta(ax, ox, oy, *(p2 - [ox, oy]), X, lw=lw * 1.5, hw=.18 * sc, hl=.32 * sc)
    return p1, p2

# ════════ 18 B3-2 · lei dos cossenos ════════
fig, ax = tela("A AMPLITUDE DA SOMA"); nome(fig, "18")
sel_no(ax)
ox, oy = -6.4, .2; a1, r1, a2, r2 = np.radians(15), 2.0, np.radians(80), 1.6
p1, p2 = fasor(ax, ox, oy, a1, r1, a2, r2)
ax.plot([p2[0], p2[0]], [oy, p2[1]], color=X, lw=1.2, ls=(0, (4, 3))); M(ax, p2[0] + .12, (oy + p2[1]) / 2, [("Y", X)], size=20)
M(ax, (ox + p2[0]) / 2, oy - .45, [("X", X)], size=20, ha="center")
ax.plot([p1[0], p1[0] + .9 * np.cos(a1)], [p1[1], p1[1] + .9 * np.sin(a1)], color=X1, lw=1, ls=":", alpha=.8)
ax.add_patch(Arc(p1, .8, .8, theta1=15, theta2=80, color=ANG, lw=2)); M(ax, p1[0] + .45, p1[1] + .32, [("\\Delta\\phi", ANG)], size=17)
M(ax, (ox + p1[0]) / 2 + .1, (oy + p1[1]) / 2 - .4, [("A_1", X1)], size=18); M(ax, p1[0] - .45, (p1[1] + p2[1]) / 2, [("A_2", X2)], size=18); M(ax, (ox + p2[0]) / 2 - .5, (oy + p2[1]) / 2 + .2, [("A", X)], size=20)
for i, (dp, val) in enumerate([(0, "7"), (np.pi / 2, "5"), (np.pi, "1")]):
    bx = -7.0 + i * 2.15; by = -2.5
    ax.add_patch(FancyBboxPatch((bx, by - .95), 2.0, 1.75, boxstyle="round,pad=0,rounding_size=.08", fill=False, ec=STEEL, lw=1.2))
    fasor(ax, bx + [.45, .7, 1.25][i], by - .2, 0, .45, dp, .6, sc=.6, lw=1.8, eixo=False)
    M(ax, bx + 1.0, by - .8, [("\\Delta\\phi", ANG), ("=" + ["0", "\\pi/2", "\\pi"][i], WH), ("\\to", WH), (val, X)], size=15, ha="center")
C(ax, 0, [("x_1", X1), ("+", WH), ("x_2", X2), ("=", WH), ("A_1", X1), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi_1", ANG), (")+", WH), ("A_2", X2), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi_2", ANG), (")", WH)], size=22)
C(ax, 1, [("=(", WH), ("A_1", X1), ("\\cos", WH), ("\\phi_1", ANG), ("+", WH), ("A_2", X2), ("\\cos", WH), ("\\phi_2", ANG), (")\\cos", WH), ("\\omega", VEL), ("t-(", WH), ("A_1", X1), (sen(""), WH), ("\\phi_1", ANG), ("+", WH), ("A_2", X2), (sen(""), WH), ("\\phi_2", ANG), (")", WH), (sen(""), WH), ("\\omega", VEL), ("t", WH)], size=17)
C(ax, 2, [("=", WH), ("X", X), ("\\cos", WH), ("\\omega", VEL), ("t-", WH), ("Y", X), (sen(""), WH), ("\\omega", VEL), ("t=", WH), ("A", X), ("\\cos", WH), ("\\phi", ANG), ("\\cos", WH), ("\\omega", VEL), ("t-", WH), ("A", X), (sen(""), WH), ("\\phi", ANG), (sen(""), WH), ("\\omega", VEL), ("t", WH)], size=20)
C(ax, 3, [("A", X), ("\\cos", WH), ("\\phi", ANG), ("=", WH), ("X", X), (",\\ ", WH), ("A", X), (sen(""), WH), ("\\phi", ANG), ("=", WH), ("Y", X), ("\\Rightarrow", WH), ("A^2", X), ("=", WH), ("X^2", X), ("+", WH), ("Y^2", X), (",\\ \\tan", WH), ("\\phi", ANG), ("=", WH), ("Y", X), ("/", WH), ("X", X)], size=20)
C(ax, 4, [("A^2", X), ("=", WH), ("A_1^2", X1), ("+", WH), ("A_2^2", X2), ("+2", WH), ("A_1", X1), ("A_2", X2), ("(\\cos", WH), ("\\phi_1", ANG), ("\\cos", WH), ("\\phi_2", ANG), ("+", WH), (sen(""), WH), ("\\phi_1", ANG), (sen(""), WH), ("\\phi_2", ANG), (")", WH)], size=20)
moldura(ax, COLX - .25, LIN[5] - .4, 6.0, LIN[5] + .55)
C(ax, 5, [("A^2", X), ("=", WH), ("A_1^2", X1), ("+", WH), ("A_2^2", X2), ("+2", WH), ("A_1", X1), ("A_2", X2), ("\\cos(", WH), ("\\phi_2", ANG), ("-", WH), ("\\phi_1", ANG), (")", WH)], size=26)
C(ax, 6, [("@3 E 4 CM:", WH), ("\\ \\Delta\\phi", ANG), ("=0\\to 7;\\ \\ ", WH), ("\\Delta\\phi", ANG), ("=\\pi/2\\to 5;\\ \\ ", WH), ("\\Delta\\phi", ANG), ("=\\pi\\to 1", WH)], size=22)
salvar(fig, "18_B3-2_lei_cossenos.jpg")

# ════════ 19 B3-3 · batimentos ════════
fig, ax = tela("FREQUÊNCIAS PRÓXIMAS: BATIMENTOS"); nome(fig, "19")
p1, p2 = fasor(ax, -5.6, 1.2, np.radians(10), 1.0, np.radians(70), 1.0)
T(ax, -3.3, 2.4, "O ESCURO ULTRAPASSA DEVAGAR", DIM, size=11, bold=False)
for xx in (-1.6, -1.2):
    ax.plot([xx, xx], [.4, 1.5], color=STEEL, lw=4); ax.plot([xx + .1, xx + .1], [.4, 1.5], color=STEEL, lw=4)
    ax.plot([xx + .05, xx + .05], [-.2, .4], color=STEEL, lw=3)
yb = -2.2; ax.plot([-7, 7], [yb, yb], color=DIM, lw=1.2)
tt = np.linspace(0, 14, 3000); w1, w2 = 2 * np.pi * 9.5, 2 * np.pi * 10.5
y1 = .5 * np.cos(w1 * tt / 14); y2 = .5 * np.cos(w2 * tt / 14)
ax.plot(-7 + tt, yb - .1 + y1, color=X1, lw=.9, alpha=.45); ax.plot(-7 + tt, yb - .1 + y2, color=X2, lw=.9, alpha=.45)
env = np.abs(np.cos((w2 - w1) * tt / 28))
ax.plot(-7 + tt, yb + y1 + y2 - .1, color=X, lw=2)
ax.plot(-7 + tt, yb - .1 + env, color=X2, lw=1.6, ls=(0, (5, 3))); ax.plot(-7 + tt, yb - .1 - env, color=X2, lw=1.6, ls=(0, (5, 3)))
chave_h(ax, -7, 7, -.9, WH, lbl_parts=[("1\\ \\mathrm{s}", WH)], cima=True, size=16)
C(ax, 0, [("x", X), ("=", WH), ("A", X), ("\\cos", WH), ("\\omega_1", VEL), ("t+", WH), ("A", X), ("\\cos", WH), ("\\omega_2", VEL), ("t", WH)])
C(ax, 1, [("\\cos", WH), ("\\alpha", ANG), ("+\\cos", WH), ("\\beta", ANG), ("=2\\cos((", WH), ("\\alpha", ANG), ("-", WH), ("\\beta", ANG), (")/2)\\cos((", WH), ("\\alpha", ANG), ("+", WH), ("\\beta", ANG), (")/2)", WH)], size=22)
C(ax, 2, [("x", X), ("=2", WH), ("A", X), ("\\cos(\\Delta", WH), ("\\omega", VEL), ("t/2)\\cdot\\cos(", WH), ("\\bar\\omega", VEL), ("t),\\ ", WH), ("\\bar\\omega", VEL), ("=(", WH), ("\\omega_1", VEL), ("+", WH), ("\\omega_2", VEL), (")/2", WH)], size=22)
C(ax, 3, [("f_{bat}", VEL), ("=|", WH), ("f_1", VEL), ("-", WH), ("f_2", VEL), ("|", WH)])
C(ax, 4, [("@439 HZ E 441 HZ:", WH), ("\\ \\bar\\omega", VEL), ("\\to 440\\ \\mathrm{Hz},\\ ", WH), ("f_{bat}", VEL), ("=2\\ \\mathrm{Hz}", WH)], size=24)
salvar(fig, "19_B3-3_batimentos.jpg")

def plano_xy(ax, ox, oy, A, B, d=1.0):
    ax.plot([ox - A - .6, ox + A + .7], [oy, oy], color=X, lw=1.4, alpha=.8); ax.plot([ox, ox], [oy - B - .6, oy + B + .7], color=X, lw=1.4, alpha=.8)
    M(ax, ox + A + .95, oy - .12, [("x", X)], size=19, ha="center"); M(ax, ox + .12, oy + B + .75, [("y", X)], size=19)

# ════════ 20 B3-4 · elipse ════════
fig, ax = tela("DIREÇÕES PERPENDICULARES: A ELIPSE"); nome(fig, "20")
ox, oy, A, B, dl = -3.5, .1, 1.6, 1.2, np.pi / 4
plano_xy(ax, ox, oy, A, B)
tt = np.linspace(0, 2 * np.pi, 400); ax.plot(ox + A * np.cos(tt), oy + B * np.cos(tt + dl), color=X, lw=2.6)
# círculo de referência do x (acima) e do y (à esquerda)
cxx, cxy = ox, oy + B + 1.3; ax.add_patch(Circle((cxx, cxy), A * .4, fill=False, ec=DIM, lw=1, ls=(0, (3, 3))))
cyx, cyy = ox - A - 1.4, oy; ax.add_patch(Circle((cyx, cyy), B * .7, fill=False, ec=DIM, lw=1, ls=(0, (3, 3))))
for n in range(8):
    a = n * np.pi / 4; px, py = ox + A * np.cos(a), oy + B * np.cos(a + dl)
    ax.add_patch(Circle((px, py), .06, color=WH, zorder=6)); T(ax, px + .12, py + .13, str(n), WH, size=10, bold=False)
    ax.plot([px, px], [py, cxy - .7], color=DIM, lw=.6, ls=(0, (2, 3)), alpha=.5)
    ax.plot([px, cyx + .9], [py, py], color=DIM, lw=.6, ls=(0, (2, 3)), alpha=.5)
seta(ax, cxx, cxy, A * .4, 0, X, lw=2, hw=.12, hl=.22); seta(ax, cyx, cyy, 0, B * .7, X, lw=2, hw=.12, hl=.22)
M(ax, ox + A + .2, oy + B + .5, [("\\delta", ANG), ("=\\pi/4", WH)], size=20)
ax.add_patch(Rectangle((ox + A * np.cos(.6) - .2, oy - B - .55), .4, .3, fc=BLOCO, ec=MAS, lw=1.4))
ax.add_patch(Rectangle((ox - A - .55, oy + B * np.cos(.6 + dl) - .2), .3, .4, fc=BLOCO, ec=MAS, lw=1.4))
C(ax, 0, [("x", X), ("=", WH), ("A", X), ("\\cos", WH), ("\\omega", VEL), ("t,\\ \\ ", WH), ("y", X), ("=", WH), ("B", X), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\delta", ANG), (")", WH)])
C(ax, 1, [("y", X), ("/", WH), ("B", X), ("=\\cos", WH), ("\\omega", VEL), ("t\\cos", WH), ("\\delta", ANG), ("-", WH), (sen(""), WH), ("\\omega", VEL), ("t", WH), (sen(""), WH), ("\\delta", ANG)])
C(ax, 2, [("y", X), ("/", WH), ("B", X), ("-(", WH), ("x", X), ("/", WH), ("A", X), (")\\cos", WH), ("\\delta", ANG), ("=-", WH), (sen(""), WH), ("\\omega", VEL), ("t", WH), (sen(""), WH), ("\\delta", ANG)])
C(ax, 3, [("(", WH), ("y", X), ("/", WH), ("B", X), ("-(", WH), ("x", X), ("/", WH), ("A", X), (")\\cos", WH), ("\\delta", ANG), (")^2=(1-", WH), ("x^2", X), ("/", WH), ("A^2", X), (")", WH), (sen("^2"), WH), ("\\delta", ANG)], size=26)
moldura(ax, COLX - .25, LIN[4] - .45, 6.6, LIN[4] + .6)
C(ax, 4, [("x^2", X), ("/", WH), ("A^2", X), ("+", WH), ("y^2", X), ("/", WH), ("B^2", X), ("-2", WH), ("x", X), ("y", X), ("\\cos", WH), ("\\delta", ANG), ("/(", WH), ("A", X), ("B", X), (")=", WH), (sen("^2"), WH), ("\\delta", ANG)], size=26)
C(ax, 5, [("\\delta", ANG), ("=0", WH), ("@: RETA;", WH), ("\\ \\delta", ANG), ("=\\pi/2", WH), ("@: ELIPSE NOS EIXOS;", WH), ("\\ \\delta", ANG), ("=\\pi", WH), ("@: RETA", WH)], size=22)
salvar(fig, "20_B3-4_elipse.jpg")

# ════════ 21 B3-5 · círculo = dois MHS ════════
fig, ax = tela("O CÍRCULO É A SOMA DE DOIS MHS"); nome(fig, "21")
ox, oy, A = -3.5, .1, 1.6
plano_xy(ax, ox, oy, A, A)
ax.add_patch(Circle((ox, oy), A, fill=False, ec=X, lw=2.8))
ax.add_patch(Circle((ox, oy), A, fill=False, ec=WH, lw=1.2, ls=(0, (4, 4)), alpha=.7))
th = np.radians(50); seta(ax, ox, oy, A * np.cos(th), A * np.sin(th), WH, lw=1.8, hw=.14, hl=.26)
ax.add_patch(FancyArrowPatch((ox + A + .3, oy + .2), (ox + .8, oy + A + .35), connectionstyle="arc3,rad=0.35", arrowstyle="-|>,head_width=4,head_length=8", color=ANG, lw=2))
T(ax, ox + A + .7, oy + 1.4, "ANTI-HORÁRIO", ANG, size=12)
M(ax, ox - A - .2, oy + A + .5, [("\\delta", ANG), ("=-\\pi/2", WH)], size=20, ha="center")
C(ax, 0, [("A", X), ("=", WH), ("B", X), (",\\ \\ ", WH), ("\\delta", ANG), ("=-\\pi/2:\\ \\ ", WH), ("y", X), ("=", WH), ("A", X), (sen(""), WH), ("\\,\\omega", VEL), ("t", WH)])
moldura(ax, COLX - .25, LIN[1] - .45, 7.5, LIN[1] + .6)
C(ax, 1, [("x^2", X), ("+", WH), ("y^2", X), ("=", WH), ("A^2", X), ("@:  MCU = DOIS MHS EM QUADRATURA", WH)], size=26)
salvar(fig, "21_B3-5_circulo_dois_mhs.jpg")

# ════════ 22 B3-6 · grade de Lissajous ════════
fig, ax = tela("LISSAJOUS"); nome(fig, "22")
rat = [(1, 1), (1, 2), (2, 3)]; dls = [(0, "0"), (np.pi / 4, "\\pi/4"), (np.pi / 2, "\\pi/2")]
for i, (p, q) in enumerate(rat):
    for j, (dl, dlt) in enumerate(dls):
        cx, cy = -5.9 + j * 2.35, 2.05 - i * 2.05; a = .72
        tt = np.linspace(0, 2 * np.pi, 800); ax.plot(cx + a * np.cos(p * tt), cy + a * np.cos(q * tt + dl), color=X, lw=2)
        if i == 0: M(ax, cx, 3.05, [("\\delta", ANG), ("=" + dlt, WH)], size=17, ha="center")
        if j == 0: M(ax, cx - 1.15, cy - .1, [(f"{p}:{q}", VEL)], size=18, ha="center")
        if (i, j) == (1, 2):
            for (mx, my) in [(cx - .5 * a * 1.414, cy + a), (cx + .5 * a * 1.414, cy + a), (cx - a, cy), (cx + a, cy)]:
                ax.add_patch(Circle((mx, my), .07, color=WH, zorder=6))
            ax.add_patch(Rectangle((cx - a - .15, cy - a - .15), 2 * a + .3, 2 * a + .3, fill=False, ec=WH, lw=1, ls=(0, (3, 3)), alpha=.6))
C(ax, 0, [("x", X), ("=", WH), ("A", X), ("\\cos(", WH), ("\\omega_1", VEL), ("t),\\ \\ ", WH), ("y", X), ("=", WH), ("B", X), ("\\cos(", WH), ("\\omega_2", VEL), ("t+", WH), ("\\delta", ANG), (")", WH)])
C(ax, 1, [("\\omega_1", VEL), ("/", WH), ("\\omega_2", VEL), ("@RACIONAL", WH), ("\\Rightarrow", WH), ("@A FIGURA FECHA", WH)])
C(ax, 2, [("@TOQUES NAS BORDAS:", WH), ("\\ \\omega_2", VEL), ("/", WH), ("\\omega_1", VEL), ("=2/1", WH)])
salvar(fig, "22_B3-6_lissajous_grade.jpg")

# ════════ 23 B3-6 · harmonógrafo (v2: máquina limpa, ≤ 6 laços, rótulos colados) ════════
fig, ax = tela("O HARMONÓGRAFO"); nome(fig, "23")
T(ax, 0, 3.3, "MOCK 2D DO QUADRO FINAL THREE.JS · CÂMERA DE CIMA, ALINHADA COM O 2D", DIM, size=12, ha="center", bold=False)
for yy in (-3, 3): ax.plot([-5, 5], [yy, yy], color=STEEL, lw=2.4, zorder=2)            # trilhos do papel (←→)
ax.add_patch(Rectangle((-3, -2), 6, 4, fc="#E8E4D8", alpha=.16, ec="#CFC8B4", lw=1.6, zorder=2))   # papel/prancheta
ax.plot([0, 0], [-3.4, 3.4], color=STEEL, lw=2.4, zorder=3)                                # guia da caneta (↕)
tt = np.linspace(0, 12 * np.pi, 3600); dec = np.exp(-tt / 14)
trx, try_ = 2.5 * dec * np.cos(2 * tt), 1.5 * dec * np.cos(3 * tt + np.pi / 4)
ax.plot(trx, try_, color=X, lw=1.5, zorder=4); ax.add_patch(Circle((trx[-1], try_[-1]), .1, color=WH, zorder=6))
ax.add_patch(Circle((0, 1.5 * np.cos(np.pi / 4)), .12, color=STEEL, zorder=6))
seta(ax, -3.7, 0, .6, 0, STEEL, lw=2, hw=.2, hl=.35); seta(ax, -3.7, 0, -.6, 0, STEEL, lw=2, hw=.2, hl=.35); T(ax, -3.7, .4, "PAPEL", STEEL, size=15, ha="center")
seta(ax, .4, 2.7, 0, .4, STEEL, lw=2, hw=.2, hl=.35); seta(ax, .4, 2.7, 0, -.4, STEEL, lw=2, hw=.2, hl=.35); T(ax, .7, 2.7, "CANETA", STEEL, size=15, ha="left")
M(ax, 4.6, -.3, [("2:3", VEL)], size=26, ha="center")
salvar(fig, "23_B3-6_harmonografo_threejs_mock.jpg")

# ════════ 24 S1 · síntese ════════
fig, ax = tela(None); nome(fig, "24")
M(ax, 0, 1.8, [("@ENERGIA:", WH), ("\\ E", WH), ("=\\frac{1}{2}", WH), ("k", KM), ("A^2", X), ("@, CONSTANTE", WH)], size=32, ha="center")
M(ax, 0, .8, [("@FASE:", WH), ("\\ \\omega", VEL), ("t+", WH), ("\\phi", ANG), ("@= ÂNGULO DO PONTEIRO", WH)], size=32, ha="center")
M(ax, 0, -.2, [("@MHS = SOMBRA DO MCU", WH)], size=32, ha="center")
M(ax, 0, -1.2, [("@SUPERPOSIÇÃO = SOMA DE PONTEIROS", WH)], size=32, ha="center")
salvar(fig, "24_S1_sintese.jpg")

# ════════ 25 S2 · CTA e gancho (v2: bloco na mola × massa em fio) ════════
fig, ax = tela(None, wm=False); nome(fig, "25")
T(ax, 0, 3.1, "COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?", WH, size=30, ha="center")
bancada(ax, -1, -7, -5, d=.5, s=1.0, rot_m="m", rot_k="k", eq_lbl=False, xfim=-2)
pvx, pvy, Ls = 3, 1, 3; ang = np.radians(25); mx, my = pvx - Ls * np.sin(ang), pvy - Ls * np.cos(ang)
ax.plot([pvx - .8, pvx + .8], [pvy, pvy], color=STEEL, lw=3); ax.plot([pvx, mx], [pvy, my], color=STEEL, lw=2.2)
ax.plot([pvx, pvx], [pvy, pvy - Ls], color=WH, lw=1.2, ls=(0, (4, 4)), alpha=.6)
ax.add_patch(Circle((mx, my), .38, fc=BLOCO, ec=MAS, lw=2.4, zorder=4)); M(ax, mx, my - .12, [("m", MAS)], size=22, ha="center")
seta(ax, mx, my - .38, 0, -1.0, FC, lw=3.0, hw=.22, hl=.4); M(ax, mx + .25, my - 1.0, [("F", FC)], size=24)
T(ax, mx, my - 1.75, "GRAVIDADE", FC, size=15, ha="center")
selo(ax, -4, -3.2, "PRÓXIMO VÍDEO: PÊNDULOS", TURQ, size=18, w=5.2)
salvar(fig, "25_S2_gancho_pendulos.jpg")

# ════════ folha de contato ════════
import glob as _g
if not SO:
    fs = sorted(_g.glob(str(OUT / "[0-9][0-9]_*.jpg")))
    W, H, C_ = 640, 360, 4; L_ = (len(fs) + C_ - 1) // C_
    sh = Image.new("RGB", (W * C_, H * L_), (5, 18, 26))
    for i, f in enumerate(fs): sh.paste(Image.open(f).resize((W, H), Image.LANCZOS), ((i % C_) * W, (i // C_) * H))
    sh.save(OUT / "00_folha_contato_v2.jpg", quality=90); print("ok folha", len(fs))
print("LINHAS ALÉM DE x = 7,6:", LARG)
