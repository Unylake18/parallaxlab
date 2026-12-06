"""Quadros-alvo v1 do yt_0073 · FÍSICA II · EP. 01 · Massa–mola e a equação do MHS.
Amostra em matplotlib (posição, tamanho, cor). Coordenadas em unidades do Manim: 1 u = 120 px, origem no centro.
O Manim desenha com a caneta e as fontes de sempre; aqui vale a geometria e a cor.
Uso: python3 qa21.py <pasta_saida> [chave ...]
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
TOPO = "OSCILAÇÕES E ONDAS · MASSA–MOLA E A EQUAÇÃO DO MHS"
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

# ════════ 01 H1 · gancho frio (instante: os três cruzam o centro juntos) ════════
fig, ax = tela(None)
T(ax, 0, 3.0, "QUEM CHEGA PRIMEIRO?", WH, size=30, ha="center")   # H.1–H.3 trocam no mesmo lugar, uma por vez
for piso, A, cor, nome in [(1.25, .5, X1, "PUXÃO 1"), (-.5, 1.0, X, "PUXÃO 2"), (-2.25, 1.5, X2, "PUXÃO 3")]:
    bancada(ax, piso, -6.2, 0.0, d=0.0, ghost=A, rot_k=None, eq_lbl=False, xfim=2.6, rot_m="m")
    vet(ax, -.5, piso + 1.2, -.7 * A, VEL, [("v", VEL)], size=18, lw=2.6)     # v ∝ A no centro
    chave_h(ax, 0, A, piso - .22, cor, cima=False)
    T(ax, 3.2, piso + .5, nome, cor, size=17)
T(ax, 0, -3.35, "CÂMERA LENTA: OS TRÊS CRUZAM A LINHA NO MESMO QUADRO", DIM, size=14, ha="center", bold=False)
salvar(fig, "01_H1_tres_blocos.jpg")

# ════════ 02 H2 · trailer (folha das seis vinhetas; cada uma ocupa a tela inteira no vídeo) ════════
fig, ax = tela(None)
T(ax, 0, 3.95, "TRAILER · ATO 1: OSCILAÇÕES E ONDAS (CADA VINHETA EM TELA CHEIA, ~6 s, CORTE SECO)", DIM, size=14, ha="center", bold=False)
cel = [(-5.3, 1.75), (0, 1.75), (5.3, 1.75), (-5.3, -1.6), (0, -1.6), (5.3, -1.6)]
tit = ["UM PÊNDULO QUE DESENHA", "POR QUE UMA TAÇA QUEBRA\nCOM UM SOM?", "DOIS PÊNDULOS QUE\nPASSAM A BOLA",
       "A ONDA ANDA. A CORDA NÃO.", "POR QUE O VIOLÃO SÓ TOCA\nCERTAS NOTAS?", "O ESTRONDO DO AVIÃO\nSUPERSÔNICO"]
for i, ((cx, cy), tt) in enumerate(zip(cel, tit)):
    ax.add_patch(FancyBboxPatch((cx - 2.5, cy - 1.55), 5.0, 3.1, boxstyle="round,pad=0,rounding_size=.08", fill=False, ec="#1A4A58", lw=1.2))
    T(ax, cx - 2.35, cy + 1.32, f"2.{i + 1}  ·  OSCILAÇÕES E ONDAS", TURQ, size=10)
    T(ax, cx, cy + 1.05, tt, WH, size=13, ha="center")
    gx, gy = cx, cy - .35
    if i == 0:      # Lissajous 3:2 desenhada pela caneta
        t = np.linspace(0, 2 * np.pi * .92, 900); ax.plot(gx + 1.1 * np.sin(3 * t + .5), gy + .85 * np.sin(2 * t), color=X1, lw=1.8)
        ax.add_patch(Circle((gx + 1.1 * np.sin(3 * t[-1] + .5), gy + .85 * np.sin(2 * t[-1])), .06, color=WH, zorder=6))
    elif i == 1:    # taça: borda em elipse (modo 2) + arcos de som
        ax.add_patch(Ellipse((gx, gy + .55), 1.25, .42, fill=False, ec=STEEL, lw=2.2))
        ax.add_patch(Ellipse((gx, gy + .55), 1.05, .62, fill=False, ec=WH, lw=1.2, ls="--", alpha=.6))
        ax.plot([gx - .62, gx - .1, gx - .06, gx - .06], [gy + .55, gy - .25, gy - .35, gy - .95], color=STEEL, lw=2.2)
        ax.plot([gx + .62, gx + .1, gx + .06, gx + .06], [gy + .55, gy - .25, gy - .35, gy - .95], color=STEEL, lw=2.2)
        ax.plot([gx - .45, gx + .45], [gy - .95, gy - .95], color=STEEL, lw=2.2)
        for r in (.35, .6, .85):
            ax.add_patch(Arc((gx - 2.0, gy + .5), r * 2, r * 2, theta1=-35, theta2=35, color=WH, lw=1.2, alpha=.7))
    elif i == 2:    # dois pêndulos + molinha
        ax.plot([gx - 1.4, gx + 1.4], [gy + .95, gy + .95], color=STEEL, lw=2.2)
        p1 = (gx - .6 + .05, gy - .55); p2 = (gx + .6 + .55, gy - .45)
        for (sx, (bx, by)) in [(gx - .6, p1), (gx + .6, p2)]:
            ax.plot([sx, bx], [gy + .95, by], color=GEO, lw=1.6); ax.add_patch(Circle((bx, by), .17, fc=BLOCO, ec=MAS, lw=2))
        f_ = .62; a1 = (gx - .6 + f_ * (p1[0] - gx + .6), gy + .95 + f_ * (p1[1] - gy - .95)); a2 = (gx + .6 + f_ * (p2[0] - gx - .6), gy + .95 + f_ * (p2[1] - gy - .95))
        tt_ = np.linspace(0, 1, 13); off_ = np.r_[0, [.07 * (-1) ** i for i in range(11)], 0]
        dxs, dys = a2[0] - a1[0], a2[1] - a1[1]; nrm = np.hypot(dxs, dys)
        ax.plot(a1[0] + dxs * tt_ - dys / nrm * off_, a1[1] + dys * tt_ + dxs / nrm * off_, color=STEEL, lw=1.6)
    elif i == 3:    # corda de contas, pulso, uma conta âmbar
        xs = np.linspace(gx - 2.1, gx + 2.1, 25); ys = gy + .75 * np.exp(-((xs - (gx + .4)) / .45) ** 2)
        ax.plot(xs, ys, color=GEO, lw=1.2, alpha=.7)
        for k_, (a_, b_) in enumerate(zip(xs, ys)):
            ax.add_patch(Circle((a_, b_), .055, color=ANG if k_ == 14 else WH, zorder=6))
        seta(ax, gx + 1.0, gy + .95, .7, 0, WH, lw=1.4, hw=.15, hl=.3)
        ax.annotate("", xy=(xs[14], gy + .95), xytext=(xs[14], gy - .2), arrowprops=dict(arrowstyle="<|-|>,head_width=.12,head_length=.25", color=ANG, lw=1.2))
    elif i == 4:    # corda presa: 1º, 2º e 3º harmônicos
        xs = np.linspace(-1.9, 1.9, 200)
        for n_, dy in [(1, .55), (2, -.15), (3, -.85)]:
            for sg in (1, -1):
                ax.plot(gx + xs, gy + dy + sg * .22 * np.sin(n_ * np.pi * (xs + 1.9) / 3.8), color=X, lw=1.6, alpha=1 if sg > 0 else .45)
            ax.add_patch(Circle((gx - 1.9, gy + dy), .05, color=STEEL)); ax.add_patch(Circle((gx + 1.9, gy + dy), .05, color=STEEL))
    else:           # Mach 2D
        tip = gx + 1.5; vs, vf = .19, .42                       # Mach = vf/vs ≈ 2,2: cone tangente às frentes
        for k_ in range(1, 7):
            ax.add_patch(Circle((tip - vf * k_, gy), vs * k_, fill=False, ec=WH, lw=1.0, alpha=.75))
        mu = np.arcsin(vs / vf); dx = 2.3
        for sg in (1, -1):
            ax.plot([tip, tip - dx], [gy, gy + sg * dx * np.tan(mu)], color=FC, lw=1.8)
        ax.add_patch(Circle((tip, gy), .07, color=ANG, zorder=7))
plt.close(fig)   # substituído pelas vinhetas em tela cheia (vinhetas.py)

# ════════ 02b H2 · trailer, atos 2 e 3 (fluidos; calor e termodinâmica) ════════
fig, ax = tela(None)
T(ax, 0, 3.95, "TRAILER · ATOS 2 E 3: FLUIDOS · CALOR E TERMODINÂMICA (TELA CHEIA, ~6 s, CORTE SECO)", DIM, size=14, ha="center", bold=False)
AGUA = "#7FC8FF"; QUENTE = "#FF9A4D"; FRIO = "#5AA2FF"
tit2 = [("2.7", "FLUIDOS", "COMO UM NAVIO DE AÇO FLUTUA?"), ("2.8", "FLUIDOS", "POR QUE O FILETE DA\nTORNEIRA AFINA?"),
        ("2.9", "CALOR E TERMODINÂMICA", "O QUE É TEMPERATURA,\nLÁ NO FUNDO?"), ("2.10–2.11", "CALOR E TERMODINÂMICA", "POR QUE A BOMBA DE\nBICICLETA ESQUENTA?"),
        ("2.12", "CALOR E TERMODINÂMICA", "POR QUE NENHUM MOTOR\nCHEGA A 100%?"), ("2.13", "CALOR E TERMODINÂMICA", "POR QUE O METAL PARECE\nMAIS FRIO QUE A MADEIRA?")]
rng = np.random.default_rng(7)
def bolinhas(x0, x1, y0, y1, n, vel, cor=WH):
    for _ in range(n):
        x_, y_ = rng.uniform(x0 + .12, x1 - .12), rng.uniform(y0 + .12, y1 - .12); a_ = rng.uniform(0, 2 * np.pi)
        ax.add_patch(Circle((x_, y_), .05, color=cor, zorder=6))
        seta(ax, x_, y_, vel * np.cos(a_), vel * np.sin(a_), cor, lw=1.0, hw=.08, hl=.16, z=5)
for i, ((cx, cy), (tag, ato, tt)) in enumerate(zip(cel, tit2)):
    ax.add_patch(FancyBboxPatch((cx - 2.5, cy - 1.55), 5.0, 3.1, boxstyle="round,pad=0,rounding_size=.08", fill=False, ec="#1A4A58", lw=1.2))
    T(ax, cx - 2.35, cy + 1.32, f"{tag}  ·  {ato}", TURQ, size=10)
    T(ax, cx, cy + 1.0 if "\n" in tt else cy + 1.05, tt, WH, size=13, ha="center")
    gx, gy = cx, cy - .45
    if i == 0:      # navio em corte: pressão cresce com a profundidade, soma = empuxo
        ax.add_patch(Rectangle((gx - 2.3, gy - 1.05), 4.6, 1.35, color=AGUA, alpha=.10, lw=0))
        ax.plot([gx - 2.3, gx + 2.3], [gy + .3] * 2, color=AGUA, lw=1.6)
        ax.add_patch(Polygon([(gx - 1.3, gy + .75), (gx + 1.3, gy + .75), (gx + .95, gy - .6), (gx - .95, gy - .6)], closed=True, fc=BLOCO, ec=STEEL, lw=2.2, zorder=4))
        for xb in (-.6, 0, .6):
            seta(ax, gx + xb, gy - 1.0, 0, .36, FC, lw=1.6, hw=.1, hl=.2)
        for d_, yy in ((.25, gy + .05), (.5, gy - .35)):
            seta(ax, gx - 1.18 - d_ - .05, yy, d_, 0, FC, lw=1.6, hw=.1, hl=.2); seta(ax, gx + 1.18 + d_ + .05, yy, -d_, 0, FC, lw=1.6, hw=.1, hl=.2)
        seta(ax, gx, gy - .3, 0, .95, FC, lw=3.2, hw=.2, hl=.38, z=6)
    elif i == 1:    # filete: A·v constante, afina enquanto acelera
        ax.add_patch(Rectangle((gx - 1.0, gy + .85), 1.0, .18, color=STEEL)); ax.add_patch(Rectangle((gx - .2, gy + .6), .2, .27, color=STEEL))
        yy = np.linspace(gy + .6, gy - 1.15, 60); vv = np.sqrt(1 + 6 * (gy + .6 - yy)); ww = .2 / np.sqrt(vv)
        ax.fill_betweenx(yy, gx - .1 - ww / 2 * 1.0, gx - .1 + ww / 2 * 1.0, color=AGUA, alpha=.85, lw=0)
        for yf in (gy + .35, gy - .9):
            k_ = np.argmin(abs(yy - yf)); ax.add_patch(Ellipse((gx - .1, yf), ww[k_] + .06, .07, fill=False, ec=WH, lw=1.2, zorder=6))
        tk = gy + .6
        for k_ in range(6):
            tk -= .1 + .07 * k_; ax.plot([gx + .25, gx + .42], [tk] * 2, color=WH, lw=1.2)
        T(ax, gx + .55, gy - .2, "MESMO TEMPO\nENTRE MARCAS", DIM, size=8, bold=False)
    elif i == 2:    # temperatura = agitação
        for x0, cor, vel in ((gx - 2.0, FRIO, .14), (gx + .2, QUENTE, .32)):
            ax.add_patch(Rectangle((x0, gy - .9), 1.8, 1.45, fill=False, ec=cor, lw=2.0))
            bolinhas(x0 + .1, x0 + 1.7, gy - .8, gy + .45, 9, vel)
        seta(ax, gx - .15, gy - .25, .3, 0, WH, lw=1.4, hw=.12, hl=.24)
    elif i == 3:    # bomba: compressão no P × V
        ax.add_patch(Rectangle((gx - 2.0, gy - 1.0), 1.1, 1.4, fill=False, ec=STEEL, lw=2.2))
        ax.add_patch(Rectangle((gx - 2.0, gy - .1), 1.1, .1, color=STEEL)); ax.plot([gx - 1.45] * 2, [gy, gy + .75], color=STEEL, lw=2.2)
        seta(ax, gx - .75, gy + .55, 0, -.45, WH, lw=1.6, hw=.12, hl=.24)
        ax.add_patch(Rectangle((gx - 2.0, gy - 1.0), 1.1, .9, color=QUENTE, alpha=.12, lw=0)); bolinhas(gx - 1.95, gx - .95, gy - .95, gy - .15, 7, .2)
        ox_, oy_ = gx + .05, gy - 1.1
        ax.plot([ox_, ox_ + 2.1], [oy_, oy_], color=DIM, lw=1.3); ax.plot([ox_, ox_], [oy_, oy_ + 1.7], color=DIM, lw=1.3)
        M(ax, ox_ - .05, oy_ + 1.75, [("P", WH)], size=15, ha="right"); M(ax, ox_ + 2.15, oy_ - .1, [("V", WH)], size=15)
        Vv = np.linspace(1.8, .55, 100); Pp = .45 * (1.8 / Vv) ** 1.4 * .55
        ax.plot(ox_ + Vv, oy_ + Pp, color=QUENTE, lw=2.4); seta(ax, ox_ + Vv[-8], oy_ + Pp[-8], Vv[-1] - Vv[-8], Pp[-1] - Pp[-8], QUENTE, lw=2.4, hw=.12, hl=.24)
    elif i == 4:    # ciclo de Carnot + esquema do motor
        ox_, oy_, sc = gx - 2.15, gy - .95, 1.0
        ax.plot([ox_, ox_ + 2.1], [oy_, oy_], color=DIM, lw=1.3); ax.plot([ox_, ox_], [oy_, oy_ + 1.75], color=DIM, lw=1.3)
        M(ax, ox_ - .05, oy_ + 1.8, [("P", WH)], size=15, ha="right"); M(ax, ox_ + 2.15, oy_ - .1, [("V", WH)], size=15)
        # ciclo ESQUEMÁTICO (formato de Carnot exagerado para leitura): quente em cima, frio embaixo
        PA_, PB_, PC_, PD_ = (.3, 1.35), (1.25, 1.1), (1.75, .3), (.7, .5)
        def lado(p0, p1, sag):
            t_ = np.linspace(0, 1, 50); x_ = p0[0] + (p1[0] - p0[0]) * t_; y_ = p0[1] + (p1[1] - p0[1]) * t_
            nx, ny = -(p1[1] - p0[1]), p1[0] - p0[0]; n_ = np.hypot(nx, ny); return x_ + sag * np.sin(np.pi * t_) * nx / n_, y_ + sag * np.sin(np.pi * t_) * ny / n_
        for (p0, p1, sag, c_) in ((PA_, PB_, -.1, QUENTE), (PB_, PC_, -.06, WH), (PC_, PD_, -.1, FRIO), (PD_, PA_, -.06, WH)):
            x_, y_ = lado(p0, p1, sag); ax.plot(ox_ + x_, oy_ + y_, color=c_, lw=2.4)
            m_ = 25; seta(ax, ox_ + x_[m_ - 1], oy_ + y_[m_ - 1], x_[m_ + 1] - x_[m_ - 1], y_[m_ + 1] - y_[m_ - 1], c_, lw=2.4, hw=.13, hl=.26)
        sc = 1.0
        ax.add_patch(Circle((ox_ + .3, oy_ + 1.35), .07, color=ANG, zorder=7))
        mx, my = gx + 1.35, gy - .1
        ax.add_patch(Circle((mx, my), .32, fc=BLOCO, ec=STEEL, lw=2.2, zorder=5))
        seta(ax, mx, my + .95, 0, -.58, QUENTE, lw=6, hw=.3, hl=.4); T(ax, mx + .22, my + .8, "QUENTE", QUENTE, size=8)
        seta(ax, mx, my - .34, 0, -.5, FRIO, lw=4, hw=.25, hl=.35); T(ax, mx + .22, my - .7, "FRIO", FRIO, size=8)
        seta(ax, mx + .34, my, .6, 0, WH, lw=2.2, hw=.16, hl=.3); T(ax, mx + .45, my + .22, "TRABALHO", WH, size=8)
    else:           # metal × madeira na mesma temperatura
        for x0, fc_, nome, nset in ((gx - 2.0, "#4E5866", "AÇO", 3), (gx + .2, "#6B4A2E", "MADEIRA", 1)):
            ax.add_patch(Rectangle((x0, gy - 1.05), 1.8, .38, fc=fc_, ec=GEO, lw=1.4, zorder=4))
            T(ax, x0 + .9, gy - 1.25, nome, DIM, size=9, ha="center", bold=False)
            ax.add_patch(FancyBboxPatch((x0 + .65, gy - .62), .5, 1.25, boxstyle="round,pad=0,rounding_size=.22", fill=False, ec=WH, lw=1.6, zorder=5))
            for k_ in range(nset):
                xx = x0 + .9 + (k_ - (nset - 1) / 2) * .16
                seta(ax, xx, gy - .5, 0, -.36 if nset == 3 else -.2, QUENTE, lw=2.2 if nset == 3 else 1.4, hw=.1, hl=.18, z=6)
        T(ax, gx, gy + .55, "MESMA TEMPERATURA", DIM, size=9, ha="center", bold=False)
plt.close(fig)   # substituído pelas vinhetas em tela cheia (vinhetas.py)

# ════════ 03 H2 · cartão final do trailer ════════
fig, ax = tela(None)
T(ax, 0, 1.35, "FÍSICA II", WH, size=66, ha="center")
T(ax, 0, .45, "OSCILAÇÕES · ONDAS · FLUIDOS · TERMODINÂMICA", WH, size=26, ha="center")
T(ax, 0, -.3, "DO BLOCO NA MOLA AO MOTOR TÉRMICO", TURQ, size=26, ha="center")
T(ax, 0, -.95, "13 MÓDULOS · TEORIA E EXERCÍCIOS", DIM, size=16, ha="center", bold=False)
bancada(ax, -2.6, -2.2, 0.3, d=.6, s=.55, rot_m=None, rot_k=None, eq_lbl=False, xfim=1.6, borda=1.8)
salvar(fig, "03_H2_cartao_curso.jpg")

# ════════ 04 A1 · bem-vindos, EP. 01, jeito do curso ════════
fig, ax = tela(None, wm=False)
lg = np.asarray(LOGO); ax.imshow(lg, extent=(-2.0, 2.0, 2.2, 2.2 + 4.0 * LOGO.height / LOGO.width), zorder=6)
T(ax, 0, 1.35, "FÍSICA II · EP. 01", TURQ, size=20, ha="center")
T(ax, 0, .55, "MASSA–MOLA E A EQUAÇÃO DO MHS", WH, size=44, ha="center")
T(ax, 0, -.15, "NESTE VÍDEO: A FORÇA QUE PUXA DE VOLTA", DIM, size=20, ha="center")
selo(ax, -2.2, -1.35, "ENSINO MÉDIO", GEO, size=17, w=3.0)
seta(ax, -.55, -1.35, 1.0, 0, WH, lw=2, hw=.2, hl=.4)
selo(ax, 2.35, -1.35, "ENSINO SUPERIOR", TURQ, size=17, w=3.4)
T(ax, -2.2, -2.35, "A CONTA INTEIRA NA TELA", WH, size=17, ha="center")
T(ax, 2.35, -2.35, "EXERCÍCIOS EM TODO MÓDULO", WH, size=17, ha="center")
salvar(fig, "04_A1_bem_vindos.jpg")

# ════════ 05 R1 · como você viu no ensino médio ════════
fig, ax = tela("O QUE VOCÊ JÁ SABE")
ax.add_patch(FancyBboxPatch((-5.2, -2.55), 7.6, 5.6, boxstyle="round,pad=0,rounding_size=.15", fc="#0A1E28", ec=GEO, lw=2, zorder=5, alpha=.96))
selo(ax, -3.65, 2.68, "ENSINO MÉDIO", GEO, size=15, w=2.6)
T(ax, -1.4, 1.95, "COMO VOCÊ VIU NO ENSINO MÉDIO", WH, size=22, ha="center", z=8)
M(ax, -1.4, .75, [("F", FC), ("=", WH), ("k", KM), ("\\,x", X)], size=44, ha="center", z=8)
M(ax, -1.4, -.45, [("x", X), ("=", WH), ("A", X), ("\\cos(", WH), ("\\omega", VEL), ("t", WH), ("+", WH), ("\\phi", ANG), (")", WH)], size=44, ha="center", z=8)
M(ax, -1.4, -1.75, [("T", VEL), ("=2\\pi", WH), ("<R", WH), ("m", MAS), ("/", WH), ("k", KM), ("R>", WH)], size=44, ha="center", z=8)
selo(ax, 5.0, .25, "ENSINO SUPERIOR", TURQ, size=16, w=3.3)
T(ax, 5.0, -.55, "DE ONDE ISSO VEM?", WH, size=26, ha="center")
salvar(fig, "05_R1_ensino_medio.jpg")

# ════════ 06 B1-2 · lei de Hooke ════════
fig, ax = tela("A LEI DE HOOKE")
bx = bancada(ax, .4, -6.8, -3.5, d=1.0)
vet(ax, -3.5, 2.4, 1.0, X, [("x", X), (">0", WH)], size=20)
vet(ax, -3.0, -.1, -1.0, FC, [("F", FC)], size=22, lw=3.2)
# dinamômetro (pequeno, à direita do bloco)
ax.add_patch(FancyBboxPatch((-1.4, .65), .75, .5, boxstyle="round,pad=0,rounding_size=.06", fc="#14232E", ec=STEEL, lw=1.6, zorder=4))
ax.plot([-2.0, -1.4], [.9, .9], color=STEEL, lw=1.6, zorder=4); T(ax, -1.02, .9, "6,0 N", WH, size=11, ha="center", z=6)
# régua da deformação
for k_ in range(5):
    ax.plot([-3.5 + .25 * k_] * 2, [-1.25, -1.1], color=X, lw=1.2)
ax.plot([-3.5, -2.5], [-1.25, -1.25], color=X, lw=1.4); T(ax, -3.0, -1.55, "0,030 m", X, size=13, ha="center")
M(ax, COLX, LIN[0], [("F", FC), ("=-", WH), ("k", KM), ("\\,x", X)])
M(ax, COLX, LIN[1], [("x", X), (">0\\Rightarrow", WH), ("F", FC), ("<0;\\quad", WH), ("x", X), ("<0\\Rightarrow", WH), ("F", FC), (">0", WH)])
M(ax, COLX, LIN[2], [("k", KM), ("=|", WH), ("F", FC), ("|\\,/\\,|", WH), ("x", X), ("|", WH)])
M(ax, COLX, LIN[3], [("k", KM), ("=6{,}0\\ \\mathrm{N}\\,/\\,0{,}030\\ \\mathrm{m}", WH)])
M(ax, COLX, LIN[4], [("k", KM), ("=200\\ \\mathrm{N/m}", WH)])
M(ax, COLX, LIN[5], [("k", KM), ("@: NEWTONS POR METRO DE DEFORMAÇÃO", WH)])
cartao_em(ax, 4.3, 3.45, [[("F", FC), ("=-", WH), ("k", KM), ("\\,x", X)]], escala=.85, ok=0)
salvar(fig, "06_B1-2_hooke.jpg")

# ════════ 07 B1-3 · Newton e a definição de MHS ════════
fig, ax = tela("A DEFINIÇÃO DE MHS")
bancada(ax, .4, -6.8, -3.5, d=.75)
vet(ax, -2.75, -.1, -.75, FC, [("F", FC)], lw=3)
vet(ax, -2.75, 2.65, -.56, ACC, [("a", ACC)], lw=2.6)
vet(ax, -3.5, 2.4, .75, X, [("x", X)], lw=2.6)
ox, oy = -3.5, -2.2
ax.plot([ox - 2.2, ox + 2.2], [oy, oy], color=DIM, lw=1.6); ax.plot([ox, ox], [oy - 1.3, oy + 1.3], color=DIM, lw=1.6)
M(ax, ox + 2.45, oy - .12, [("x", X)], size=20, ha="center"); M(ax, ox + .3, oy + 1.4, [("a", ACC)], size=20, ha="center")
xs = np.linspace(-1.75, 1.75, 10); ax.plot(ox + xs, oy - .75 * xs, color=ACC, lw=2.2)
ax.add_patch(Circle((ox + .75, oy - .5625), .09, color=WH, zorder=6))
ax.plot([ox + .75] * 2, [oy, oy - .5625], color=WH, lw=1, ls=":"); ax.plot([ox, ox + .75], [oy - .5625] * 2, color=WH, lw=1, ls=":")
T(ax, ox + 1.15, oy + .95, "INCLINAÇÃO", DIM, size=12, bold=False); M(ax, ox + 1.15, oy + .45, [("-", WH), ("k", KM), ("/", WH), ("m", MAS)], size=20)
M(ax, COLX, LIN[0], [("\\Sigma F", FC), ("=", WH), ("m", MAS), ("\\,a", ACC)])
M(ax, COLX, LIN[1], [("-", WH), ("k", KM), ("\\,x", X), ("=", WH), ("m", MAS), ("\\,a", ACC)])
M(ax, COLX, LIN[2], [("a", ACC), ("=-(", WH), ("k", KM), ("/", WH), ("m", MAS), (")\\,", WH), ("x", X)])
moldura(ax, COLX - .25, -.45, 7.4, .55)
M(ax, COLX, -.1, [("@MHS:", MOLD), ("a", ACC), ("=-(", WH), ("@CONSTANTE", WH), (")\\cdot", WH), ("x", X)])
salvar(fig, "07_B1-3_definicao_mhs.jpg")

# ════════ 08 B2-1 · a roda das derivadas ════════
fig, ax = tela("QUEM RESOLVE A EQUAÇÃO?")
cx, cy = -3.6, -.2
pos = [(cx, cy + 1.9, "\\cos", lambda t: np.cos(t)), (cx + 2.3, cy, "-\\mathrm{sen}", lambda t: -np.sin(t)),
       (cx, cy - 1.9, "-\\cos", lambda t: -np.cos(t)), (cx - 2.3, cy, "\\mathrm{sen}", lambda t: np.sin(t))]
for k_, (px, py, nome, f) in enumerate(pos):
    ax.add_patch(FancyBboxPatch((px - 1.0, py - .6), 2.0, 1.2, boxstyle="round,pad=0,rounding_size=.08", fc="#0A1E28", ec="#1A4A58", lw=1.2, zorder=3))
    t = np.linspace(0, 2 * np.pi, 200); ax.plot(px - .85 + 1.7 * t / (2 * np.pi), py + .35 * f(t), color=X if k_ != 2 else X, lw=2.2, zorder=4)
    ax.plot([px - .85, px + .85], [py, py], color=DIM, lw=.8, zorder=4)
    M(ax, px, py + .72 if k_ != 2 else py - 1.0, [(nome, WH)], size=20, ha="center")
from matplotlib.patches import FancyArrowPatch
for a1_, a2_, lit in [(78, 12, True), (-12, -78, True), (-102, -168, False), (168, 102, False)]:
    p1 = (cx + 1.7 * np.cos(np.radians(a1_)), cy + 1.7 * np.sin(np.radians(a1_))); p2 = (cx + 1.7 * np.cos(np.radians(a2_)), cy + 1.7 * np.sin(np.radians(a2_)))
    ax.add_patch(FancyArrowPatch(p1, p2, connectionstyle="arc3,rad=-0.38", arrowstyle="-|>,head_width=.18,head_length=.35", mutation_scale=20,
                                 color=TURQ if lit else DIM, lw=2.4 if lit else 1.4, zorder=5))
    am = np.radians((a1_ + a2_) / 2); M(ax, cx + 2.35 * np.cos(am), cy + 2.35 * np.sin(am) - .08, [("d/dt", TURQ if lit else DIM)], size=16, ha="center")
T(ax, cx, cy + .15, "DUAS DERIVADAS", TURQ, size=13, ha="center"); T(ax, cx, cy - .2, "= MEIA VOLTA", TURQ, size=13, ha="center")
M(ax, COLX, LIN[0], [("@QUEM, DERIVADO DUAS VEZES, VOLTA COM", WH), ("-\\omega^2", VEL), ("?", WH)], size=26)
M(ax, COLX, LIN[1], [("x", X), ("=\\cos(", WH), ("\\omega", VEL), ("t)", WH)])
M(ax, COLX, LIN[2], [("dx/dt", VEL), ("=-", WH), ("\\omega", VEL), ("\\,\\mathrm{sen}(", WH), ("\\omega", VEL), ("t)", WH)])
M(ax, COLX, LIN[3], [("d^2x/dt^2", ACC), ("=-", WH), ("\\omega", VEL), ("\\cdot", WH), ("\\omega", VEL), ("\\,\\cos(", WH), ("\\omega", VEL), ("t)", WH)])
M(ax, COLX, LIN[4], [("=-", WH), ("\\omega^2", VEL), ("\\cos(", WH), ("\\omega", VEL), ("t)=-", WH), ("\\omega^2", VEL), ("x", X), ("\\ \\checkmark", TURQ)])
M(ax, COLX, LIN[5], [("x", X), ("=\\mathrm{sen}(", WH), ("\\omega", VEL), ("t):\\ ", WH), ("d^2x/dt^2", ACC), ("=-", WH), ("\\omega^2", VEL), ("\\mathrm{sen}(", WH), ("\\omega", VEL), ("t)\\ \\checkmark", WH)], size=27)
salvar(fig, "08_B2-1_roda_derivadas.jpg")

# ════════ 09 B2-2 · a solução geral ════════
fig, ax = tela("A SOLUÇÃO GERAL")
bancada(ax, .4, -6.8, -3.5, d=.7)
ox, oy, L = -6.8, -2.2, 6.0
eixos(ax, ox, oy, L)
curva(ax, ox, oy, L, lambda t: np.cos(np.pi * t / 2 + .9), X, lw=1.6, ls=(0, (5, 4)), alpha=.0)
curva(ax, ox, oy, L, cosq, X, lw=1.6, ls=(0, (5, 4)), alpha=.5)              # fantasma φ = 0
fph = lambda t: np.cos(np.pi * t / 2 - .55)
curva(ax, ox, oy, L, fph, X, lw=3.4)
tp = .55 / (np.pi / 2)
ax.plot([ox + tp] * 2, [oy, oy + 1], color=X, lw=1, ls=":")
chave_v(ax, ox - .18, oy, oy + 1, X, [("A", X)], lado=-1)
ax.plot([ox - .18, ox + tp], [oy + 1] * 2, color=X, lw=.8, ls=":")
ax.add_patch(Circle((ox + .856, oy + .7), .09, color=WH, zorder=6))      # instante do bloco (x = 0,7)
ax.annotate("", xy=(ox + tp, oy + 1.22), xytext=(ox, oy + 1.22), arrowprops=dict(arrowstyle="-|>,head_width=.15,head_length=.3", color=ANG, lw=2))
M(ax, ox + tp / 2, oy + 1.4, [("\\phi", ANG)], size=20, ha="center")
T(ax, ox + 2.6, oy + 1.45, "TRACEJADA: φ = 0", DIM, size=11, bold=False)
M(ax, COLX, LIN[0], [("x(t)", X), ("=", WH), ("A", X), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)])
M(ax, COLX, LIN[1], [("dx/dt", VEL), ("=-", WH), ("A", X), ("\\omega", VEL), ("\\mathrm{sen}(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)])
M(ax, COLX, LIN[2], [("d^2x/dt^2", ACC), ("=-", WH), ("A", X), ("\\omega^2", VEL), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)])
M(ax, COLX, LIN[3], [("=-", WH), ("\\omega^2", VEL), ("\\cdot", WH), ("A", X), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")=-", WH), ("\\omega^2", VEL), ("x", X), ("\\ \\checkmark", TURQ)])
M(ax, COLX, LIN[4], [("A", X), ("@: AMPLITUDE (m)", WH)], size=27)
M(ax, COLX, LIN[5], [("\\omega", VEL), ("=", WH), ("<R", WH), ("k", KM), ("/", WH), ("m", MAS), ("R>", WH), ("@: FREQUÊNCIA ANGULAR (rad/s)", WH)], size=27)
M(ax, COLX, LIN[6], [("\\phi", ANG), ("@: CONSTANTE DE FASE (rad)", WH)], size=27)
cartao_em(ax, 4.3, 3.45, [[("x", X), ("=", WH), ("A", X), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)]], escala=.85, ok=0)
salvar(fig, "09_B2-2_solucao_geral.jpg")

# ════════ 10 B2-3 · duas constantes ════════
fig, ax = tela("POR QUE DUAS CONSTANTES")
selo(ax, 3.4, 3.3, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ, size=13, w=5.2)
for piso, d, tipo in [(1.55, 1.0, 0), (-1.3, 0.0, 1)]:
    s_ = .75
    bancada(ax, piso, -7.2, -5.6, d=d * .6 if tipo == 0 else 0, s=s_, rot_k=None, eq_lbl=False, xfim=-3.7)
    gx, gy = -3.3, piso + .45
    ax.plot([gx, gx + 3.4], [gy, gy], color=DIM, lw=1.2); ax.plot([gx, gx], [gy - .75, gy + .75], color=DIM, lw=1.2)
    tt = np.linspace(0, 3.2, 300)
    ax.plot(gx + tt, gy + .6 * (np.cos(np.pi * tt / 1.6) if tipo == 0 else np.sin(np.pi * tt / 1.6)), color=X, lw=2.6)
    if tipo == 1:
        seta(ax, -5.6 + .45, piso + .95, .55, 0, VEL, lw=2.4); M(ax, -4.75, piso + 1.25, [("v_0", VEL)], size=18, ha="center")
    T(ax, gx + 1.7, piso + 1.55, "SOLTO DO REPOUSO" if tipo == 0 else "PETELECO NO CENTRO", DIM, size=12, ha="center")
s27 = 25
M(ax, COLX, LIN[0], [("@SOLTO DO REPOUSO EM", WH), ("x", X), ("=", WH), ("A", X), ("@:", WH)], size=s27)
M(ax, COLX, LIN[1], [("x(0)", X), ("=", WH), ("A", X), ("\\cos", WH), ("\\phi", ANG), ("=", WH), ("A", X), ("\\Rightarrow\\cos", WH), ("\\phi", ANG), ("=1\\Rightarrow", WH), ("\\phi", ANG), ("=0", WH)], size=s27)
M(ax, COLX, LIN[2], [("v(0)", VEL), ("=-", WH), ("A", X), ("\\omega", VEL), ("\\mathrm{sen}\\, 0=0\\ \\checkmark\\ \\Rightarrow\\ ", WH), ("x", X), ("=", WH), ("A", X), ("\\cos(", WH), ("\\omega", VEL), ("t)", WH)], size=s27)
M(ax, COLX, LIN[3], [("@PETELECO NO CENTRO,", WH), ("v_0", VEL), (">0", WH), ("@:", WH)], size=s27)
M(ax, COLX, LIN[4], [("x(0)", X), ("=", WH), ("A", X), ("\\cos", WH), ("\\phi", ANG), ("=0\\Rightarrow", WH), ("\\phi", ANG), ("=\\pm\\pi/2", WH)], size=s27)
M(ax, COLX, LIN[5], [("v(0)", VEL), ("=-", WH), ("A", X), ("\\omega", VEL), ("\\mathrm{sen}", WH), ("\\phi", ANG), ("=", WH), ("v_0", VEL), (">0\\Rightarrow\\mathrm{sen}\\,", WH), ("\\phi", ANG), ("<0\\Rightarrow", WH), ("\\phi", ANG), ("=-\\pi/2", WH)], size=23)
M(ax, COLX, LIN[6], [("A", X), ("\\omega", VEL), ("=", WH), ("v_0", VEL), ("\\Rightarrow", WH), ("A", X), ("=", WH), ("v_0", VEL), ("/", WH), ("\\omega", VEL)], size=s27)
M(ax, COLX, LIN[7], [("x", X), ("=(", WH), ("v_0", VEL), ("/", WH), ("\\omega", VEL), (")\\cos(", WH), ("\\omega", VEL), ("t-\\pi/2)=(", WH), ("v_0", VEL), ("/", WH), ("\\omega", VEL), (")\\mathrm{sen}(", WH), ("\\omega", VEL), ("t)", WH)], size=s27)
salvar(fig, "10_B2-3_duas_constantes.jpg")

# ════════ 11 B3-1 · período ════════
fig, ax = tela("PERÍODO E FREQUÊNCIA")
bancada(ax, .4, -6.8, -3.5, d=1.0)
ox, oy, L = -6.8, -2.2, 6.0
eixos(ax, ox, oy, L); curva(ax, ox, oy, L, cosq, X)
chave_h(ax, ox, ox + 4, oy + 1.3, VEL, lbl_parts=[("T", VEL), ("@= 4 QUADRADINHOS", DIM)], size=20)
ax.add_patch(Circle((ox, oy + 1), .09, color=WH, zorder=6)); ax.add_patch(Circle((ox + 4, oy + 1), .09, color=WH, zorder=6))
M(ax, COLX, LIN[0], [("@O", WH), ("\\cos", WH), ("@SE REPETE A CADA", WH), ("2\\pi", WH)])
M(ax, COLX, LIN[1], [("\\omega", VEL), ("(t+", WH), ("T", VEL), (")+", WH), ("\\phi", ANG), ("=", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), ("+2\\pi", WH)])
M(ax, COLX, LIN[2], [("\\omega", VEL), ("T", VEL), ("=2\\pi\\Rightarrow", WH), ("T", VEL), ("=2\\pi/", WH), ("\\omega", VEL)])
M(ax, COLX, LIN[3], [("T", VEL), ("=2\\pi", WH), ("<R", WH), ("m", MAS), ("/", WH), ("k", KM), ("R>", WH)])
M(ax, COLX, LIN[4], [("f", VEL), ("=1/", WH), ("T", VEL), ("=", WH), ("\\omega", VEL), ("/2\\pi\\qquad[", WH), ("f", VEL), ("]=1/\\mathrm{s}=\\mathrm{Hz}", WH)])
M(ax, COLX, LIN[5], [("\\omega", VEL), ("=2\\pi", WH), ("f", VEL)])
cartao_em(ax, 4.3, 3.45, [[("T", VEL), ("=2\\pi", WH), ("<R", WH), ("m", MAS), ("/", WH), ("k", KM), ("R>", WH)]], escala=.85, ok=0)
salvar(fig, "11_B3-1_periodo.jpg")

# ════════ 12 B3-2 · isocronismo ════════
fig, ax = tela("O PUXÃO NÃO IMPORTA")
for piso, A, cor in [(2.2, .5, X1), (1.1, 1.0, X), (0.0, 1.5, X2)]:
    bancada(ax, piso, -7.2, -4.6, d=A * .5, s=.6, rot_m=None, rot_k=None, eq_lbl=False, xfim=-2.6, borda=1.8)
ox, oy, L = -6.8, -2.0, 6.0
eixos(ax, ox, oy, L, h=1.55)
for A, cor in [(.5, X1), (1.0, X), (1.5, X2)]:
    curva(ax, ox, oy, L, lambda t, A=A: A * cosq(t), cor, lw=2.8)
for k_ in (1, 3, 5):
    ax.add_patch(Circle((ox + k_, oy), .09, color=WH, zorder=7))
T(ax, ox + 3.6, oy + 1.72, "MESMOS ZEROS, A CADA 2 QUADRADINHOS", DIM, size=12, ha="center", bold=False)
selo(ax, 3.4, 3.3, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ, size=13, w=5.2)
M(ax, COLX, LIN[0], [("T", VEL), ("=2\\pi", WH), ("<R", WH), ("m", MAS), ("/", WH), ("k", KM), ("R>", WH), ("@: CADÊ O", WH), ("A", X), ("?", WH)])
M(ax, COLX, LIN[1], [("@PUXÃO ×2 ⇒", WH), ("F", FC), ("\\times 2\\Rightarrow", WH), ("a", ACC), ("\\times 2", WH)])
M(ax, COLX, LIN[2], [("@CAMINHO ×2 COM ACELERAÇÃO ×2 ⇒ MESMO TEMPO", WH)], size=26)
M(ax, COLX, LIN[3], [("d^2(2", WH), ("x", X), (")/dt^2=2(-", WH), ("\\omega^2", VEL), ("x", X), (")=-", WH), ("\\omega^2", VEL), ("(2", WH), ("x", X), (")\\ \\checkmark", TURQ)])
moldura(ax, COLX - .25, -1.15, 7.4, -.15)
M(ax, COLX, -.8, [("@ISOCRONISMO:", MOLD), ("T", VEL), ("@NÃO DEPENDE DE", WH), ("A", X)], size=28)
M(ax, COLX, LIN[6], [("m", MAS), ("=1{,}0\\,\\mathrm{kg},\\ ", WH), ("k", KM), ("=10\\,\\mathrm{N/m}\\Rightarrow", WH), ("T", VEL), ("=2\\pi\\sqrt{1{,}0/10}\\approx 1{,}99\\,\\mathrm{s}", WH)], size=24)
salvar(fig, "12_B3-2_isocronismo.jpg")

# ════════ 13 B4-1 · x, v, a ════════
fig, ax = tela("RELAÇÃO ENTRE x, v E a")
bancada(ax, .4, -6.8, -3.5, d=0.0)
vet(ax, -3.5, 2.9, -1.0, VEL, [("v", VEL), ("_{max}", VEL)])
T(ax, -6.8 + 1.12, -.75, "CENTRO: a = 0, |v| MÁXIMA", DIM, size=12, bold=False)
ox, oy, L = -6.8, -2.2, 6.0
eixos(ax, ox, oy, L, roty=None)
curva(ax, ox, oy, L, cosq, X); curva(ax, ox, oy, L, lambda t: -senq(t), VEL, lw=2.6); curva(ax, ox, oy, L, lambda t: -cosq(t), ACC, lw=2.6)
ax.plot([ox + 1, ox + 1], [oy - 1.25, oy + 1.25], color=WH, lw=1.4, zorder=6)
for yy, cc in [(0, X), (-1, VEL), (0, ACC)]:
    ax.add_patch(Circle((ox + 1, oy + yy), .08, color=cc, zorder=7))
M(ax, ox + 3.3, oy + 1.55, [("x", X), ("\\quad", WH), ("v", VEL), ("\\quad", WH), ("a", ACC)], size=22)
T(ax, ox + .1, oy - 1.55, "PICOS: A, Aω, Aω² (ESCALAS NORMALIZADAS)", DIM, size=11, bold=False)
M(ax, COLX, LIN[0], [("x(t)", X), ("=", WH), ("A", X), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)])
M(ax, COLX, LIN[1], [("v(t)", VEL), ("=-", WH), ("A", X), ("\\omega", VEL), ("\\mathrm{sen}(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)])
M(ax, COLX, LIN[2], [("a(t)", ACC), ("=-", WH), ("A", X), ("\\omega^2", VEL), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")=-", WH), ("\\omega^2", VEL), ("x(t)", X)])
M(ax, COLX, LIN[3], [("@NA PONTA (", WH), ("x", X), ("=\\pm", WH), ("A", X), ("@):", WH), ("v", VEL), ("=0,\\ |", WH), ("a", ACC), ("|=", WH), ("A", X), ("\\omega^2", VEL)], size=27)
M(ax, COLX, LIN[4], [("@NO CENTRO (", WH), ("x", X), ("=0", WH), ("@):", WH), ("|", WH), ("v", VEL), ("|=", WH), ("A", X), ("\\omega", VEL), (",\\ ", WH), ("a", ACC), ("=0", WH)], size=27)
salvar(fig, "13_B4-1_x_v_a.jpg")

# ════════ 14 B4-2 · defasagens ════════
fig, ax = tela("QUEM VEM ANTES DE QUEM")
selo(ax, 3.4, 3.3, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ, size=13, w=5.2)
ox, oy, L = -7.2, 0.0, 6.4
eixos(ax, ox, oy, L, h=1.5, roty=None)
M(ax, ox + .3, oy + 1.75, [("x", X), ("\\quad", WH), ("v", VEL), ("\\quad", WH), ("a", ACC)], size=22)
curva(ax, ox, oy, L, lambda t: 1.2 * cosq(t), X); curva(ax, ox, oy, L, lambda t: -1.2 * senq(t), VEL, lw=2.6); curva(ax, ox, oy, L, lambda t: -1.2 * cosq(t), ACC, lw=2.6)
chave_h(ax, ox + 3, ox + 4, oy + 1.45, WH, lbl_parts=[("T/4=\\pi/2", WH)], size=20)
ax.plot([ox + 3] * 2, [oy, oy + 1.2], color=VEL, lw=1, ls=":"); ax.plot([ox + 4] * 2, [oy, oy + 1.2], color=X, lw=1, ls=":")
chave_h(ax, ox + 4, ox + 6, oy - 1.45, WH, lbl_parts=[("T/2=\\pi", WH)], cima=False, size=20)
ax.plot([ox + 4] * 2, [oy, oy - 1.2], color=X, lw=1, ls=":"); ax.plot([ox + 6] * 2, [oy, oy - 1.2], color=ACC, lw=1, ls=":")
T(ax, ox + .1, -2.4, "PICO DE v → 1 QUADRADINHO → PICO DE x; x E a SEMPRE OPOSTOS", DIM, size=12, bold=False)
M(ax, COLX, LIN[0], [("\\cos(\\theta+\\pi/2)=\\cos\\theta\\,\\cos(\\pi/2)-\\mathrm{sen}\\,\\theta\\,\\mathrm{sen}(\\pi/2)", WH)], size=27)
M(ax, COLX, LIN[1], [("=\\cos\\theta\\cdot 0-\\mathrm{sen}\\,\\theta\\cdot 1=-\\mathrm{sen}\\,\\theta", WH)], size=27)
M(ax, COLX, LIN[2], [("v(t)", VEL), ("=", WH), ("A", X), ("\\omega", VEL), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), ("+\\pi/2)", WH)])
M(ax, COLX, LIN[3], [("-\\cos\\theta=\\cos(\\theta+\\pi)", WH)])
M(ax, COLX, LIN[4], [("a(t)", ACC), ("=", WH), ("A", X), ("\\omega^2", VEL), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), ("+\\pi)", WH)])
moldura(ax, COLX - .25, -1.95, 7.6, -1.0)
M(ax, COLX, -1.62, [("v", VEL), ("@ADIANTADA DE", WH), ("\\pi/2\\ (T/4)", WH), ("@;", WH), ("a", ACC), ("@EM OPOSIÇÃO A", WH), ("x", X), ("\\ (\\pi)", WH)], size=25)
salvar(fig, "14_B4-2_defasagens.jpg")

# ════════ 15 B4-3 · números ════════
fig, ax = tela("QUASE UMA GRAVIDADE")
bancada(ax, .4, -6.8, -3.5, d=1.0, rot_m="m", rot_k="k=200\\,\\mathrm{N/m}")
M(ax, -1.85, .75, [("m", MAS), ("=0{,}50\\,\\mathrm{kg}", WH)], size=18)
T(ax, -3.0, -.25, "0,020 m (AMPLIADO)", X, size=12, ha="center", bold=False)
vet(ax, -3.5, 2.4, 1.0, X, [("A", X)]); vet(ax, -2.5, 2.9, -1.3, ACC, [("a_{max}", ACC)])
M(ax, -3.15, 3.25, [("8{,}0\\,\\mathrm{m/s^2}", ACC)], size=18, ha="center")
seta(ax, -.2, 2.0, 0, -1.6, ACC, lw=3.6); M(ax, -.0, 1.1, [("g", ACC)], size=22)
T(ax, -.2, 2.3, "PARA COMPARAR", DIM, size=11, ha="center", bold=False)
M(ax, COLX, LIN[0], [("A", X), ("=0{,}020\\,\\mathrm{m},\\ ", WH), ("\\omega", VEL), ("=20\\,\\mathrm{rad/s}", WH)])
M(ax, COLX, LIN[1], [("v_{max}", VEL), ("=", WH), ("A", X), ("\\omega", VEL), ("=0{,}020\\cdot 20=0{,}40\\,\\mathrm{m/s}", WH)])
M(ax, COLX, LIN[2], [("a_{max}", ACC), ("=", WH), ("A", X), ("\\omega^2", VEL), ("=0{,}020\\cdot 400=8{,}0\\,\\mathrm{m/s^2}", WH)])
M(ax, COLX, LIN[3], [("8{,}0/9{,}8\\approx 0{,}82\\,", WH), ("g", ACC)])
M(ax, COLX, LIN[4], [("F_{max}", FC), ("=", WH), ("k", KM), ("A", X), ("=200\\cdot 0{,}020=4{,}0\\,\\mathrm{N}", WH)])
M(ax, COLX, LIN[5], [("=", WH), ("m", MAS), ("\\,a_{max}", ACC), ("=0{,}50\\cdot 8{,}0=4{,}0\\,\\mathrm{N}\\ \\checkmark", WH)])
salvar(fig, "15_B4-3_numeros.jpg")

# ════════ 16 B5-1 · mola pendurada ════════
fig, ax = tela("E SE A MOLA ESTIVER PENDURADA?")
ax.add_patch(Rectangle((-6.7, 2.8), 4.9, .16, color=STEEL))
XS = (-6.0, -4.3, -2.6); TOPO_M = 2.8; LR = 1.5; DL = .8; YV = .5; S5 = .7
for xc, est in zip(XS, (0, 1, 2)):
    fim = TOPO_M - LR - (DL if est else 0) - (YV if est == 2 else 0)
    mola(ax, TOPO_M, fim, xc, n=8, amp=.14, vertical=True)
    if est:
        ax.add_patch(FancyBboxPatch((xc - S5 / 2, fim - S5), S5, S5, boxstyle="round,pad=0,rounding_size=.05", fc=BLOCO, ec=MAS, lw=2.2, zorder=4))
        M(ax, xc, fim - S5 / 2 - .1, [("m", MAS)], size=20, ha="center")
yr, ye = TOPO_M - LR, TOPO_M - LR - DL
ax.plot([-6.45, -3.9], [yr] * 2, color=GEO, lw=1.2, ls=(0, (3, 3)))             # ponta da mola relaxada
ax.plot([-4.75, -1.7], [ye] * 2, color=WH, lw=1.2, ls=(0, (4, 4)), alpha=.8)     # equilíbrio (topo do bloco)
chave_v(ax, -3.72, ye, yr, GEO, [("\\Delta L", GEO)], lado=1)
seta(ax, -4.0, ye, 0, .85, FC, lw=2.6, hw=.22, hl=.45); M(ax, -4.5, ye + .78, [("k", KM), ("\\Delta L", GEO)], size=18, ha="right")
seta(ax, -4.3, ye - S5, 0, -.85, FC, lw=2.6, hw=.22, hl=.45); M(ax, -4.05, ye - S5 - .75, [("m", MAS), ("g", ACC)], size=18)
chave_v(ax, -2.0, ye - YV, ye, X, [("y", X)], lado=1)
for xc, nome in zip(XS, ("RELAXADA", "EQUILÍBRIO", "OSCILANDO")):
    T(ax, xc, -2.25, nome, DIM, size=12, ha="center", bold=False)
M(ax, COLX, LIN[0], [("@EQUILÍBRIO:", WH), ("k", KM), ("\\Delta L", GEO), ("=", WH), ("m", MAS), ("g", ACC), ("\\Rightarrow", WH), ("\\Delta L", GEO), ("=", WH), ("m", MAS), ("g", ACC), ("/", WH), ("k", KM)], size=27)
M(ax, COLX, LIN[1], [("y", X), ("@PARA BAIXO, A PARTIR DO EQUILÍBRIO", WH)], size=27)
M(ax, COLX, LIN[2], [("\\Sigma F", FC), ("=", WH), ("m", MAS), ("g", ACC), ("-", WH), ("k", KM), ("(", WH), ("\\Delta L", GEO), ("+", WH), ("y", X), (")", WH)])
M(ax, COLX, LIN[3], [("=", WH), ("m", MAS), ("g", ACC), ("-", WH), ("k", KM), ("\\Delta L", GEO), ("-", WH), ("k", KM), ("y", X)])
M(ax, COLX, LIN[4], [("=-", WH), ("k", KM), ("y", X), ("\\qquad(", WH), ("m", MAS), ("g", ACC), ("-", WH), ("k", KM), ("\\Delta L", GEO), ("=0)", WH)])
moldura(ax, COLX - .25, -1.95, 7.6, -1.0)
M(ax, COLX, -1.62, [("@MESMO", WH), ("\\omega", VEL), ("=", WH), ("<R", WH), ("k", KM), ("/", WH), ("m", MAS), ("R>", WH), ("@: A GRAVIDADE SÓ MUDA O CENTRO", WH)], size=25)
salvar(fig, "16_B5-1_mola_vertical.jpg")

# ════════ 17 B5-2 · suspensão do carro ════════
fig, ax = tela("A SUSPENSÃO DO CARRO")
def chaikin_(pts, it=2):
    P = np.asarray(pts, float)
    for _ in range(it):
        Q = []
        for a, b in zip(P, np.roll(P, -1, 0)):
            Q += [.75 * a + .25 * b, .25 * a + .75 * b]
        P = np.asarray(Q)
    return P
ax.plot([-7.5, -.3], [-.4, -.4], color=STEEL, lw=2.2)
W1, W2, RW, YW = -5.55, -2.25, .5, .1
def arco(cx_, r_=.66, yb=.42):
    t0 = np.arcsin((yb - YW) / r_); th = np.linspace(t0, np.pi - t0, 14)
    return [(cx_ + r_ * np.cos(a_), YW + r_ * np.sin(a_)) for a_ in th]
def carro(dy=0.0):
    topo = [(-6.95, .45), (-7.0, 1.05), (-6.8, 1.3), (-5.9, 1.36), (-5.25, 1.42), (-4.7, 1.98), (-4.4, 2.06), (-3.05, 2.06), (-2.75, 1.98), (-2.1, 1.45), (-1.15, 1.3), (-.82, 1.12), (-.78, .62), (-.92, .42)]
    base = arco(W2)[::1] + arco(W1)
    pts = topo + [(-1.6, .42)] + base[:14] + [(-4.85, .42)] + base[14:] + [(-6.3, .42)]
    return [(x_, y_ + dy) for x_, y_ in pts]
fant = chaikin_(carro(.3), 1); ax.add_patch(Polygon(fant, closed=True, fill=False, ec=MAS, lw=1.2, ls=(0, (4, 4)), alpha=.45, zorder=3))
corpo = chaikin_(carro(), 1); ax.add_patch(Polygon(corpo, closed=True, fc=BLOCO, ec=MAS, lw=2.4, zorder=4, joinstyle="round"))
for jan in ([(-5.05, 1.5), (-4.6, 1.92), (-3.98, 1.94), (-3.98, 1.5)], [(-3.8, 1.5), (-3.8, 1.94), (-3.0, 1.92), (-2.42, 1.5)]):
    ax.add_patch(Polygon(chaikin_(jan, 1), closed=True, fc="#16303C", ec=GEO, lw=1.3, zorder=5))
for hx_ in (-4.75, -4.3, -3.45, -3.0):
    ax.add_patch(Circle((hx_, 1.7), .13, color=GEO, zorder=6)); ax.add_patch(FancyBboxPatch((hx_ - .17, 1.5), .34, .12, boxstyle="round,pad=0,rounding_size=.06", color=GEO, zorder=6))
ax.plot([-3.89, -3.89], [.55, 1.5], color=GEO, lw=1.0, alpha=.7, zorder=5)
for xh_ in (-4.45, -3.2):
    ax.add_patch(FancyBboxPatch((xh_, 1.18), .3, .07, boxstyle="round,pad=0,rounding_size=.03", color=GEO, zorder=5))
ax.add_patch(FancyBboxPatch((-1.0, .95), .2, .16, boxstyle="round,pad=0,rounding_size=.05", color=WH, zorder=5))
ax.add_patch(FancyBboxPatch((-6.98, .95), .14, .2, boxstyle="round,pad=0,rounding_size=.05", color=MAS, zorder=5))
for wx in (W1, W2):
    ax.add_patch(Circle((wx, YW), RW, fc="#141A22", ec=STEEL, lw=2.6, zorder=5))
    ax.add_patch(Circle((wx, YW), .27, fc="none", ec=GEO, lw=1.6, zorder=6))
    for a_ in range(0, 360, 72):
        ax.plot([wx, wx + .25 * np.cos(np.radians(a_))], [YW, YW + .25 * np.sin(np.radians(a_))], color=GEO, lw=1.0, zorder=6)
    ax.add_patch(Circle((wx, YW), .06, color=GEO, zorder=7))
    mola(ax, YW + .08, .72, wx + .0, n=5, amp=.1, vertical=True, lw=2.0); ax.lines[-1].set_zorder(8)
chave_v(ax, -.45, .42, .72, GEO, None, lado=1)
T(ax, -.2, .57, "3,0 cm", GEO, size=13)
T(ax, -.2, .25, "(AMPLIADO)", DIM, size=9, bold=False)
M(ax, COLX, LIN[0], [("@+300 kg ⇒ O CARRO DESCE 3,0 cm", WH)], size=27)
M(ax, COLX, LIN[1], [("k", KM), ("=", WH), ("m", MAS), ("g", ACC), ("/", WH), ("\\Delta L", GEO), ("=300\\cdot 9{,}8/0{,}030", WH)])
M(ax, COLX, LIN[2], [("=2940/0{,}030=98\\,000\\ \\mathrm{N/m}", WH)])
M(ax, COLX, LIN[3], [("@MASSA SOBRE AS MOLAS:", WH), ("1200+300=1500\\ \\mathrm{kg}", MAS)], size=27)
M(ax, COLX, LIN[4], [("\\omega", VEL), ("=\\sqrt{98\\,000/1500}=\\sqrt{65{,}3}\\approx 8{,}08\\ \\mathrm{rad/s}", WH)])
M(ax, COLX, LIN[5], [("f", VEL), ("=8{,}08/2\\pi\\approx 1{,}29\\ \\mathrm{Hz};\\quad", WH), ("T", VEL), ("\\approx 0{,}78\\ \\mathrm{s}", WH)])
salvar(fig, "17_B5-2_carro.jpg")

# ════════ 18 S1 · síntese ════════
fig, ax = tela("SÍNTESE")
T(ax, -6.5, 1.5, "FORÇA QUE PUXA DE VOLTA", DIM, size=17)
M(ax, .6, 1.38, [("a", ACC), ("=-", WH), ("\\omega^2", VEL), ("x", X)], size=38)
T(ax, -6.5, .25, "RESPOSTA", DIM, size=17)
M(ax, .6, .13, [("x", X), ("=", WH), ("A", X), ("\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), ("),\\quad", WH), ("\\omega", VEL), ("=", WH), ("<R", WH), ("k", KM), ("/", WH), ("m", MAS), ("R>", WH)], size=38)
T(ax, -6.5, -1.0, "RITMO, SEM A AMPLITUDE", DIM, size=17)
M(ax, .6, -1.12, [("T", VEL), ("=2\\pi", WH), ("<R", WH), ("m", MAS), ("/", WH), ("k", KM), ("R>", WH)], size=38)
salvar(fig, "18_S1_sintese.jpg")

# ════════ 19 S2 · gancho (prévia, depois do CTA) ════════
fig, ax = tela(None)
rx, ry, R = -4.6, .9, 1.2
for xx in (rx - 1.0, rx, rx + 1.0):
    seta(ax, xx, 3.35, 0, -.55, "#FFF3C4", lw=1.4, hw=.14, hl=.28)
T(ax, rx + 1.45, 3.1, "LUZ", "#FFF3C4", size=12, bold=False)
ax.add_patch(FancyArrowPatch((rx + 1.5 * np.cos(np.radians(-20)), ry + 1.5 * np.sin(np.radians(-20))), (rx + 1.5 * np.cos(np.radians(60)), ry + 1.5 * np.sin(np.radians(60))),
             connectionstyle="arc3,rad=0.42", arrowstyle="-|>,head_width=.15,head_length=.3", mutation_scale=20, color=WH, lw=1.4, alpha=.8))
T(ax, rx + R * np.cos(np.radians(35)) + .3, -1.3, "SOMBRA", DIM, size=11, bold=False)
ax.add_patch(Circle((rx, ry), R, fill=False, ec=STEEL, lw=3)); ax.plot([rx], [ry], "o", color=STEEL)
th = np.radians(35); px, py = rx + R * np.cos(th), ry + R * np.sin(th)
ax.plot([rx, px], [ry, py], color=STEEL, lw=1.6); ax.add_patch(Circle((px, py), .11, color=ANG, zorder=6))
ax.plot([rx - 1.6, rx + 1.6], [-1.0, -1.0], color=STEEL, lw=2)
ax.plot([px, px], [py - .12, -.95], color=ANG, lw=1, ls=":", alpha=.6)
ax.add_patch(Ellipse((px, -1.0), .3, .1, color="#0A0F14", zorder=5))
bancada(ax, -2.6, -6.4, rx, d=R * np.cos(th), s=.6, rot_m=None, rot_k=None, eq_lbl=False, xfim=-2.6, borda=1.8)
ax.plot([px, px], [-1.1, -1.95], color=WH, lw=1, ls=(0, (3, 3)), alpha=.6)
T(ax, 3.0, .9, "COINCIDÊNCIA?", WH, size=40, ha="center")
ax.add_patch(FancyBboxPatch((-.4, -2.35), 6.8, 1.0, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=TURQ, lw=1.6))
T(ax, 3.0, -1.6, "PRÓXIMO VÍDEO", TURQ, size=13, ha="center")
T(ax, 3.0, -2.0, "ENERGIA, FASE E O CÍRCULO POR TRÁS DO MHS", WH, size=17, ha="center")
salvar(fig, "19_S2_gancho_roda.jpg")

# ── folha de contato ──
fs = sorted(p for p in OUT.glob("[0-9][0-9]_*.jpg") if not p.name.startswith(("00_", "02_00")))
if fs and not SO:
    th_w, th_h = 640, 360; cols = 4; rows = (len(fs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * th_w, rows * th_h), (5, 18, 26))
    for i, f in enumerate(fs):
        im = Image.open(f).resize((th_w, th_h)); sheet.paste(im, ((i % cols) * th_w, (i // cols) * th_h))
    sheet.save(OUT / "00_folha_contato_v1.jpg", quality=90); print("ok folha")
