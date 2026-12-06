"""Quadros-alvo v1 do yt_0079 · FÍSICA II · EP. 07 · Oscilador forçado, transiente e ressonância (helpers herdados do qa24.py do EP. 04).
Amostra em matplotlib (posição, tamanho, cor). Coordenadas em unidades do Manim: 1 u = 120 px, origem no centro.
O Manim desenha com a caneta e as fontes de sempre; aqui vale a geometria e a cor.
Aparatos (tigela 3D com gelo, arame e conta, pêndulo de haste, átomos e molas, massa entre molas, ponta do microscópio,
calhas do S2, ícones da retomada) vêm da camada Three.js (three/cena.html + three/render3d.js): câmera ortográfica = quadro
do Manim, ou perspectiva só na tigela (H1, B2-5); fundo transparente, sem sombra nem brilho. Gráficos, setas, rótulos e contas aqui.
Uso: TRES_RUN=<pasta com node_modules/three@0.160.0> python3 qa24.py <pasta_saida> [chave ...]
"""
import sys, os, json, shutil, subprocess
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
OUT = Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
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
TOPO = "OSCILAÇÕES E ONDAS · OSCILADOR FORÇADO, TRANSIENTE E RESSONÂNCIA"
COLX = 0.6                                   # coluna da conta (x = 1032 px)
LIN = [2.5, 1.75, 1.0, 0.25, -0.5, -1.25, -2.0, -2.75]


TRES = Path(__file__).resolve().parent / "three"
TRES_RUN = Path(os.environ.get("TRES_RUN", TRES))
CUR, FALTA = [], []
CAM = {}


def o3d(**kw):
    """Objeto da camada Three.js (unidades do Manim)."""
    CUR.append({k: (v.tolist() if hasattr(v, "tolist") else v) for k, v in kw.items()})


def tela(cena=None, wm=True):
    CUR.clear(); CAM.clear()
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
    if CUR:
        key = nome.rsplit(".", 1)[0]; sd = OUT / "three_specs"; pd = OUT / "three_png"; sd.mkdir(exist_ok=True); pd.mkdir(exist_ok=True)
        js = json.dumps({"objs": CUR, **({"cam": dict(CAM)} if CAM else {})}, sort_keys=True); f = sd / f"{key}.json"; png = pd / f"{key}.png"
        if not f.exists() or f.read_text() != js:
            f.write_text(js); png.unlink(missing_ok=True)
        if png.exists():
            fig.axes[0].imshow(np.asarray(Image.open(png).convert("RGBA")), extent=(-8, 8, -4.5, 4.5), zorder=1.5)
        else:
            FALTA.append(key); plt.close(fig); return
    fig.savefig(OUT / nome, dpi=100, pil_kwargs={"quality": 93}); plt.close(fig); print("ok", nome)


def menor_texto():
    pass


cosq = lambda t: np.cos(np.pi * t / 2)        # 1 u no eixo t = T/4
senq = lambda t: np.sin(np.pi * t / 2)


# ════════════════ helpers do pêndulo ════════════════
TH = "\\theta"; W2 = "\\omega^2"; WO = "\\omega"; PI = "\\pi"
WOOD = "#C9A27A"; AGUA = "#6FA8B8"
PX, PY, LP = -3.0, 3.0, 3.0            # pivô e fio padrão (B1–B3)


def suporte(ax, px, py, w=.9, z=0):
    o3d(t="suporte", x=px, y=py, w=w, z=z)
