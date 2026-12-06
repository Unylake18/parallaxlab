"""Quadros-alvo v1 do yt_0075 · FÍSICA II · EP. 03 · Pêndulos: simples, físico e de torção.
Amostra em matplotlib (posição, tamanho, cor). Coordenadas em unidades do Manim: 1 u = 120 px, origem no centro.
O Manim desenha com a caneta e as fontes de sempre; aqui vale a geometria e a cor.
Os aparatos (pêndulos, placa, régua, T. rex, disco de torção, relógio, tubo em U, tigela) vêm de uma camada Three.js
(three/cena.html + three/render3d.js, câmera ortográfica = quadro do Manim, fundo transparente, sem sombra nem brilho);
setas, rótulos, arcos e contas continuam aqui por cima, como o Manim fará.
Uso: python3 qa23.py <pasta_saida> [chave ...]   (Node + three@0.160.0 + playwright; TRES_RUN = pasta com node_modules)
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
TOPO = "OSCILAÇÕES E ONDAS · PÊNDULOS: SIMPLES, FÍSICO E DE TORÇÃO"
COLX = 0.6                                   # coluna da conta (x = 1032 px)
LIN = [2.5, 1.75, 1.0, 0.25, -0.5, -1.25, -2.0, -2.75]


TRES = Path(__file__).resolve().parent / "three"
TRES_RUN = Path(os.environ.get("TRES_RUN", TRES))
CUR, FALTA = [], []


def o3d(**kw):
    """Objeto da camada Three.js (unidades do Manim)."""
    CUR.append({k: (v.tolist() if hasattr(v, "tolist") else v) for k, v in kw.items()})


def tela(cena=None, wm=True):
    CUR.clear()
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
        js = json.dumps({"objs": CUR}, sort_keys=True); f = sd / f"{key}.json"; png = pd / f"{key}.png"
        if not f.exists() or f.read_text() != js:
            f.write_text(js); png.unlink(missing_ok=True)
        if png.exists():
            fig.axes[0].imshow(np.asarray(Image.open(png).convert("RGBA")), extent=(-8, 8, -4.5, 4.5), zorder=1.5)
        else:
            FALTA.append(key); plt.close(fig); return
    fig.savefig(OUT / nome, dpi=100, pil_kwargs={"quality": 93}); plt.close(fig); print("ok", nome)


cosq = lambda t: np.cos(np.pi * t / 2)        # 1 u no eixo t = T/4
senq = lambda t: np.sin(np.pi * t / 2)


# ════════════════ helpers do pêndulo ════════════════
TH = "\\theta"; W2 = "\\omega^2"; WO = "\\omega"; PI = "\\pi"
WOOD = "#C9A27A"; AGUA = "#6FA8B8"
PX, PY, LP = -3.0, 3.0, 3.0            # pivô e fio padrão (B1–B3)


def suporte(ax, px, py, w=.9, z=0):
    o3d(t="suporte", x=px, y=py, w=w, z=z)


def pend(ax, px, py, L, thg, r=.22, fc=BLOCO, ec=MAS, vert=True, lw_fio=2.0, alpha=1, sup=True, mat="bola", ghost=False):
    th = np.radians(thg); bx, by = px + L * np.sin(th), py - L * np.cos(th)
    if ghost:                                        # posição de partida: fio e anel tracejados, sem esfera 3D
        ax.plot([px, bx], [py, by], color=GEO, lw=1.4, ls=(0, (4, 4)), alpha=.55, zorder=2)
        ax.add_patch(Circle((bx, by), r, fill=False, ec=MAS, lw=1.4, ls=(0, (3, 3)), alpha=.7, zorder=3)); return bx, by
    if sup:
        suporte(ax, px, py)
    if vert:
        ax.plot([px, px], [py, py - L - .45], color=WH, lw=1.1, ls=(0, (4, 4)), alpha=.6, zorder=1.2)
    o3d(t="pendulo", x=px, y=py, L=L, th=thg, r=r, mat=mat, alpha=alpha, sup=False, fio=.02 if r > .12 else .012)
    if ec == MAS:                                   # contorno fino rosa = massa (paleta)
        ax.add_patch(Circle((bx, by), r + .02, fill=False, ec=MAS, lw=1.4, zorder=4, alpha=alpha))
    return bx, by


def arco_th(ax, px, py, thg, r=.9, lbl=True, size=22, cor=ANG):
    a0, a1 = sorted((-90, -90 + thg))
    ax.add_patch(Arc((px, py), 2 * r, 2 * r, theta1=a0, theta2=a1, color=cor, lw=2.0, zorder=4))
    if lbl:
        mid = np.radians(-90 + thg / 2)
        if abs(thg) < 18:                           # ângulo pequeno: rótulo do outro lado da vertical, longe do fio
            M(ax, px - np.sign(thg) * .38, py - r - .05, [(TH, cor)], size=size, ha="center")
        else:
            M(ax, px + (r + .3) * np.cos(mid), py + (r + .3) * np.sin(mid) - .1, [(TH, cor)], size=size, ha="center")


def coluna(ax, linhas, y0=0):
    """linhas: [(parts, y)] em x = COLX."""
    for parts, y in linhas:
        M(ax, COLX, y - .12, parts, size=27)


def eixo2(ax, ox, oy, x0, x1, y0, y1, rx, ry, cor=DIM):
    ax.plot([ox + x0, ox + x1], [oy, oy], color=cor, lw=1.6, zorder=3); seta(ax, ox + x1 - .05, oy, .22, 0, cor, lw=1.6, hw=.16, hl=.3)
    ax.plot([ox, ox], [oy + y0, oy + y1], color=cor, lw=1.6, zorder=3); seta(ax, ox, oy + y1 - .05, 0, .22, cor, lw=1.6, hw=.16, hl=.3)
    if rx: M(ax, ox + x1 + .35, oy - .12, rx, size=20, ha="center")
    if ry: M(ax, ox + .15, oy + y1 + .15, ry, size=19)


# ════════ 01 H1 · 10° × 70° em oposição (t ≈ 11,0 s) ════════
fig, ax = tela(None)
T(ax, 0, 3.72, "COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?", WH, size=28, ha="center")
pend(ax, -3.0, 3.0, 3.0, 10, vert=True)
pend(ax, 3.0, 3.0, 3.0, -70, vert=True)
arco_th(ax, -3.0, 3.0, 10, r=1.1, lbl=False); T(ax, -3.0, 1.45, "10°", ANG, size=17)
arco_th(ax, 3.0, 3.0, -70, r=1.1, lbl=False); T(ax, 3.0, -1.0, "θ₀ = 70°", ANG, size=18, ha="center")
ax.add_patch(Circle((-3.0 + 3 * np.sin(np.radians(-10)), 3.0 - 3 * np.cos(np.radians(10))), .22, fill=False, ec=MAS, lw=1.2, ls=(0, (3, 3)), alpha=.4))
ax.add_patch(Circle((3.0 + 3 * np.sin(np.radians(70)), 3.0 - 3 * np.cos(np.radians(70))), .22, fill=False, ec=MAS, lw=1.2, ls=(0, (3, 3)), alpha=.4))
T(ax, 0, -1.6, "DESCOMPASSAM", WH, size=30, ha="center")      # H.1–H.3 trocam aqui, uma por vez (y = −1,6)
T(ax, 0, -2.4, "t ≈ 11 s: 5 OSCILAÇÕES DO DE 70° = 5,5 DO DE 10° · OPOSIÇÃO EXATA", DIM, size=14, ha="center", bold=False)
salvar(fig, "01_H1_10x70.jpg")

# ════════ 02 H1 · aço × madeira ════════
fig, ax = tela(None)
T(ax, 0, 3.72, "COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?", WH, size=28, ha="center")
pend(ax, -3.0, 3.0, 3.0, 8, r=.3, ec=STEEL, mat="bola")
pend(ax, 3.0, 3.0, 3.0, 8, r=.3, ec=WOOD, mat="madeira")
T(ax, -3.0 + .42, -.6, "AÇO", GEO, size=17, ha="center"); T(ax, 3.0 + .42, -.6, "MADEIRA", GEO, size=17, ha="center")
T(ax, 0, -1.6, "AÇO × MADEIRA: JUNTOS", WH, size=30, ha="center")
salvar(fig, "02_H1_aco_madeira.jpg")

# ════════ 03 A1 · bem-vindos (retomada) ════════
fig, ax = tela(None)
lg = np.asarray(LOGO); hlg = 2.2 * LOGO.height / LOGO.width
ax.imshow(lg, extent=(-1.1 - 2.2, -1.1 + 2.2 + 2.2, 2.4, 2.4 + hlg * 2), zorder=6) if False else ax.imshow(lg, extent=(-2.2, 2.2, 2.3, 2.3 + 4.4 * LOGO.height / LOGO.width), zorder=6)
T(ax, 0, 1.55, "FÍSICA II · EP. 03", TURQ, size=18, ha="center")
T(ax, 0, .8, "PÊNDULOS: SIMPLES, FÍSICO E DE TORÇÃO", WH, size=40, ha="center")
T(ax, 0, .05, "NESTE VÍDEO: QUEM FAZ O PAPEL DA MOLA", DIM, size=20, ha="center")
o3d(t="mola2d", x0=-4.6, x1=-2.45, y=-2.25, s=.7, ext=1.7)
ax.add_patch(FancyBboxPatch((-2.45, -2.6), .7, .7, boxstyle="round,pad=0,rounding_size=.04", fill=False, ec=MAS, lw=1.4, zorder=4))
M(ax, -2.1, -2.37, [("m", MAS)], size=22, ha="center"); M(ax, -3.52, -1.68, [("k", KM)], size=24, ha="center")
M(ax, .6, -2.25, [("a", ACC), ("=-", WH), (W2, VEL), ("x", X)], size=32)
T(ax, .6, -3.05, "RETOMADA (4 s)", DIM, size=12, bold=False)
salvar(fig, "03_A1_bem_vindos.jpg")

# ════════ 04 R1 · ensino médio ════════
fig, ax = tela("COMO VOCÊ VIU NO ENSINO MÉDIO")
ax.add_patch(FancyBboxPatch((-4.2, -2.1), 8.4, 4.6, boxstyle="round,pad=0,rounding_size=.15", fc="#0A1E28", ec=GEO, lw=1.6, zorder=4))
selo(ax, -2.9, 2.5, "ENSINO MÉDIO", GEO)
M(ax, 0, 1.15, [("T", VEL), ("=2\\pi", WH), ("<R", WH), ("L", GEO), ("/", WH), ("g", ACC), ("R>", WH)], size=40, ha="center")
T(ax, 0, .05, "NÃO DEPENDE DA MASSA", WH, size=24, ha="center")
T(ax, 0, -.85, "NÃO DEPENDE DA AMPLITUDE", WH, size=24, ha="center")
selo(ax, 2.2, -2.1, "ENSINO SUPERIOR", TURQ)
T(ax, 0, -2.85, "DE ONDE ISSO VEM? E ATÉ ONDE VALE?", TURQ, size=22, ha="center")
salvar(fig, "04_R1_ensino_medio.jpg")

# ════════ 05 B1-1 · o pêndulo ideal ════════
fig, ax = tela("O PÊNDULO IDEAL")
bx, by = pend(ax, PX, PY, LP, 25)
arco_th(ax, PX, PY, 25)
ax.add_patch(Arc((PX, PY), 2 * LP, 2 * LP, theta1=-165, theta2=-15, color=GEO, lw=1.0, ls=(0, (3, 4)), alpha=.5, zorder=2))
ax.add_patch(Arc((PX, PY), 2 * LP + .5, 2 * LP + .5, theta1=-90, theta2=-65, color=X, lw=2.4, zorder=4))
M(ax, PX + .55, PY - LP - .55, [("s", X)], size=22, ha="center")
nx, ny = -np.cos(np.radians(25)), -np.sin(np.radians(25))       # chave L ao lado do fio
M(ax, PX + 1.5 * np.sin(np.radians(25)) + .35, PY - 1.5 * np.cos(np.radians(25)) + .05, [("L", GEO)], size=22)
T(ax, -6.9, -1.8, "FIO SEM MASSA, NÃO ESTICA · BOLINHA PONTUAL · SEM AR, SEM ATRITO NO PIVÔ", DIM, size=11, bold=False)
coluna(ax, [([("@θ: ÂNGULO COM A VERTICAL (EM RADIANOS)", WH)], 2.5), ([("s", X), ("=", WH), ("L", GEO), (TH, ANG)], 1.75),
            ([("@FIO SEM MASSA; BOLINHA PONTUAL; SEM ATRITO", WH)], 1.0)])
salvar(fig, "05_B1-1_pendulo_ideal.jpg")

# ════════ 06 B1-2 · forças ════════
fig, ax = tela("AS FORÇAS")
th = np.radians(25); bx, by = pend(ax, PX, PY, LP, 25)
arco_th(ax, PX, PY, 25, r=.8)
seta(ax, bx, by, 0, -1.6, FC, lw=3); M(ax, bx + .12, by - 1.75, [("m", MAS), ("g", ACC)], size=22)
u = np.array([-np.sin(th), np.cos(th)])          # para o pivô
seta(ax, bx, by, *(1.25 * u), FC, lw=3); M(ax, bx + .625 * u[0] - .12, by + .625 * u[1] - .02, [("F_T", FC)], size=24, ha="right")
tg = np.array([-np.cos(th), -np.sin(th)])        # tangente, sentido de θ decrescente
comp = 1.6 * np.sin(th); seta(ax, bx, by, *(comp * tg), FC, lw=2.4); Te = np.array([bx, by]) + comp * tg
M(ax, Te[0] - .1, Te[1] - .3, [("mg\\,\\mathrm{sen}\\,", FC), (TH, ANG)], size=20, ha="right")
rad = 1.6 * np.cos(th); Re = np.array([bx, by]) - rad * u; seta(ax, bx, by, *(-rad * u), FC, lw=2.4); tip = np.array([bx, by - 1.6])
for P_ in (Te, Re): ax.plot([P_[0], tip[0]], [P_[1], tip[1]], color=FC, lw=1.3, ls=(0, (4, 3)), alpha=.75, zorder=3)   # fecha o retângulo da decomposição
M(ax, Re[0] + .15, Re[1] - .12, [("mg\\,\\cos", FC), (TH, ANG)], size=20)
p = np.array([bx, by]) + .28 * u; ax.plot(*np.c_[p + .2 * tg, p + .2 * tg + .2 * u, p + .2 * u], color=WH, lw=1.2)
coluna(ax, [([("F_T", FC), ("@ PERPENDICULAR À TRAJETÓRIA", WH)], 2.5), ([("@PESO: ", WH), ("mg\\,\\cos", FC), (TH, ANG), ("@ (AO LONGO DO FIO)", WH)], 1.75),
            ([("F_{tan}", FC), ("=-mg\\,\\mathrm{sen}\\,", FC), (TH, ANG)], 1.0)])
salvar(fig, "06_B1-2_forcas.jpg")

# ════════ 07 B1-3 · Newton na tangente ════════
fig, ax = tela("NEWTON NA TANGENTE")
pend(ax, PX, PY, LP, 18); arco_th(ax, PX, PY, 18, r=.8)
coluna(ax, [([("m", MAS), ("a_{tan}", ACC), ("=", WH), ("F_{tan}", FC)], 2.5),
            ([("a_{tan}", ACC), ("=\\frac{d^2 s}{dt^2}=", WH), ("L", GEO), ("d^2", WH), (TH, ANG), ("/dt^2", WH)], 1.75),
            ([("m", MAS), ("L", GEO), ("d^2", WH), (TH, ANG), ("/dt^2=-", WH), ("m", MAS), ("g", ACC), ("\\,\\mathrm{sen}\\,", WH), (TH, ANG)], 1.0),
            ([("d^2", WH), (TH, ANG), ("/dt^2=-", WH), ("g", ACC), ("/", WH), ("L", GEO), ("\\,\\mathrm{sen}\\,", WH), (TH, ANG)], .25),
            ([("@✓ A MASSA CANCELA", TURQ)], -.5)])
moldura(ax, .45, -.05, 5.3, .75)
cartao_em(ax, 4.2, -1.3, [[("@NÃO DEPENDE DA MASSA", WH)]], escala=.9, ok=0)
salvar(fig, "07_B1-3_newton.jpg")

# ════════ 08 B1-4 · tração embaixo ════════
fig, ax = tela("A TRAÇÃO NO FIO")
bx, by = pend(ax, PX, PY, LP, 0)
seta(ax, bx, by, 0, -1.2, FC, lw=3); M(ax, bx + .15, by - 1.3, [("m", MAS), ("g", ACC)], size=22)
seta(ax, bx, by, 0, 1.75, FC, lw=3); M(ax, bx + .2, by + 1.6, [("F_T", FC)], size=22)
seta(ax, bx - .45, by, 0, .7, ACC, lw=2); M(ax, bx - .55, by + .55, [("a_c", ACC)], size=18, ha="right")
seta(ax, bx + .3, by, .9, 0, VEL, lw=2.4); M(ax, bx + 1.3, by - .12, [("v", VEL)], size=22)
coluna(ax, [([("F_T", FC), ("-mg\\,\\cos", WH), (TH, ANG), ("=", WH), ("m", MAS), ("L", GEO), ("(d", WH), (TH, ANG), ("/dt)^2", VEL)], 1.75),
            ([("@EMBAIXO: ", WH), ("F_T", FC), (">", WH), ("m", MAS), ("g", ACC)], 1.0)])
salvar(fig, "08_B1-4_tracao.jpg")

# ════════ 09 B2-1 · sen θ × θ ════════
fig, ax = tela("NÃO É MHS: O SENO E A RETA")
ox, oy, k = -4.0, 0.0, 2.0       # 1 u = 0,5 rad
ax.add_patch(Rectangle((ox - .2618 * k, oy - 3.0), 2 * .2618 * k, 5.6, color=TURQ, alpha=.08, lw=0, zorder=1))
eixo2(ax, ox, oy, -3.2, 3.2, -2.9, 2.6, [(TH, ANG)], [("F", FC)])
tt = np.linspace(-1.35, 1.3, 300); ax.plot(ox + k * tt, oy + k * tt, color=WH, lw=2.2, zorder=4)
tt = np.linspace(-np.pi / 2, np.pi / 2, 300); ax.plot(ox + k * tt, oy + k * np.sin(tt), color=ANG, lw=3, zorder=4)
M(ax, ox + 2.7, oy + 2.15, [(TH, WH)], size=20); M(ax, ox + 2.75, oy + 1.55, [("\\mathrm{sen}\\,", ANG), (TH, ANG)], size=20)
a = np.radians(45); ax.plot([ox + k * a] * 2, [oy + k * np.sin(a), oy + k * a], color=X, lw=2.2, zorder=5)
T(ax, ox + k * a + .22, oy + k * (a + np.sin(a)) / 2, "11 %", X, size=18)
T(ax, ox, oy - 3.3, "±15°", TURQ, size=15, ha="center", bold=False)
coluna(ax, [([("\\mathrm{sen}\\,", WH), (TH, ANG), ("\\neq", WH), (TH, ANG), ("@ ⇒ NÃO É MHS", WH)], 2.5),
            ([("\\mathrm{sen}\\,", WH), (TH, ANG), ("=", WH), (TH, ANG), ("-", WH), (TH + "^3", ANG), ("/6+", WH), (TH + "^5", ANG), ("/120-\\ldots", WH)], 1.75),
            ([("@5°: 0,13 %   10°: 0,51 %   15°: 1,15 %", WH)], 1.0), ([("@30°: 4,7 %   45°: 11 %", WH)], .25)])
salvar(fig, "09_B2-1_seno_reta.jpg")

# ════════ 10 B2-2 · pequenos ângulos ════════
fig, ax = tela("PEQUENOS ÂNGULOS: NASCE O MHS")
pend(ax, PX, PY, 2.4, 10); arco_th(ax, PX, PY, 10, r=.7)
ox, oy = -7.0, -2.0
eixos(ax, ox, oy, 6.0, h=.85, rot="t", roty=((TH, ANG),))
curva(ax, ox, oy, 6.0, lambda t: .7 * cosq(t), ANG)
chave_h(ax, ox, ox + 4, oy + .95, VEL, lbl_parts=[("T", VEL)])
coluna(ax, [([(TH, ANG), ("\\ll 1\\ \\Rightarrow\\ \\mathrm{sen}\\,", WH), (TH, ANG), ("\\approx", WH), (TH, ANG)], 2.5),
            ([("d^2", WH), (TH, ANG), ("/dt^2=-", WH), ("g", ACC), ("/", WH), ("L", GEO), ("\\,", WH), (TH, ANG)], 1.75),
            ([(W2, VEL), ("=", WH), ("g", ACC), ("/", WH), ("L", GEO), ("\\Rightarrow", WH), (TH, ANG), ("=", WH), (TH + "_0", ANG), ("\\cos(", WH), (WO, VEL), ("t+", WH), ("\\phi", ANG), (")", WH)], 1.0),
            ([("T", VEL), ("=2\\pi/", WH), (WO, VEL), ("=2\\pi", WH), ("<R", WH), ("L", GEO), ("/", WH), ("g", ACC), ("R>", WH)], .25),
            ([("[\\sqrt{L/g}]=\\sqrt{m/(m/s^2)}=s", WH)], -.5),
            ([("@\"k\" = ", WH), ("m", MAS), ("g", ACC), ("/", WH), ("L", GEO)], -1.25),
            ([(WO, VEL), ("@ CONSTANTE ≠ ", WH), ("d" + TH + "/dt", VEL), ("@ (MUDA O TEMPO TODO)", WH)], -2.0)])
cartao_em(ax, 4.3, 3.3, [[("T", VEL), ("=2\\pi", WH), ("<R", WH), ("L", GEO), ("/", WH), ("g", ACC), ("R>", WH)]], escala=.8, ok=0)
salvar(fig, "10_B2-2_pequenos_angulos.jpg")

# ════════ 11 B2-3 · números ════════
fig, ax = tela("NÚMEROS")
pend(ax, PX, PY, LP, 8); M(ax, PX + .35, PY - 1.6, [("L", GEO), ("=1{,}000\\,m", WH)], size=20)
o3d(t="relogio", x=-6.0, y=.5, s=.95, th=6)
selo(ax, -3.0, -2.0, "LUA: g = 1,62 m/s²", ACC)
coluna(ax, [([("T", VEL), ("=2\\pi", WH), ("<R", WH), ("1{,}000\\,m", GEO), ("/", WH), ("9{,}80\\,m/s^2", ACC), ("R>", WH)], 2.5),
            ([("T", VEL), ("=2\\pi\\cdot 0{,}3194\\,s=2{,}007\\,s", WH)], 1.75),
            ([("4", WH), ("L", GEO), ("\\Rightarrow 2", WH), ("T", VEL)], 1.0),
            ([("@LUA: ", WH), ("T", VEL), ("=4{,}94\\,s", WH)], .25)])
salvar(fig, "11_B2-3_numeros.jpg")

# ════════ 12 B3-1 · amplitude grande ════════
fig, ax = tela("AMPLITUDE GRANDE")
ox, oy, k = -4.0, -1.0, 2.0
eixo2(ax, ox, oy, -1.0, 3.2, -1.0, 3.0, [(TH, ANG)], [("F_{tan}", FC)])
tt = np.linspace(-.4, 1.4, 200); ax.plot(ox + k * tt, oy + k * tt, color=WH, lw=2.2)
tt = np.linspace(-.4, np.pi / 2, 200); ax.plot(ox + k * tt, oy + k * np.sin(tt), color=ANG, lw=3)
a = np.radians(70)
seta(ax, ox + k * a, oy, 0, k * a, WH, lw=2.0, hw=.16, hl=.3)                       # força do MHS (reta), mesmo θ
seta(ax, ox + k * a, oy, 0, k * np.sin(a), ANG, lw=3.6, hw=.2, hl=.34)                   # força real (seno): a parte branca que sobra é o que falta
T(ax, ox + k * a - .3, oy + k * a + .12, "MHS", WH, size=17, ha="right"); T(ax, ox + k * a + .3, oy + k * np.sin(a) - .05, "REAL", ANG, size=17)
T(ax, ox + k * a, oy - .38, "70°", ANG, size=16, ha="center")
selo(ax, -4.0, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ)
coluna(ax, [([(TH, ANG), ("@ > 0: ", WH), ("\\mathrm{sen}\\,", WH), (TH, ANG), ("<", WH), (TH, ANG)], 2.5), ([("@FORÇA REAL < FORÇA DO MHS", WH)], 1.75),
            ([("@⇒ VOLTA MAIS DEVAGAR: ", WH), ("T", VEL), ("@ CRESCE COM ", WH), (TH + "_0", ANG)], 1.0)])
cartao_em(ax, 4.0, -.5, [[("@NÃO DEPENDE DA AMPLITUDE", WH)], [("@SÓ PARA ÂNGULO PEQUENO", TURQ)]], escala=.9)
salvar(fig, "12_B3-1_amplitude_grande.jpg")

# ════════ 13 B3-2 · conta exata ════════
fig, ax = tela("A CONTA EXATA DO PERÍODO")
pend(ax, PX, PY, 2.4, 30, r=.18); pend(ax, PX, PY, 2.4, -30, r=.18, vert=False, sup=False, ghost=True)
ax.add_patch(Arc((PX, PY), 5.4, 5.4, theta1=-120, theta2=-60, color=VEL, lw=1.8)); M(ax, PX, PY - 3.05, [("T/2", VEL)], size=20, ha="center")
coluna(ax, [([("E", WH), ("=\\frac{1}{2}", WH), ("m", MAS), ("L^2", GEO), ("(d", WH), (TH, ANG), ("/dt)^2", VEL), ("+", WH), ("m", MAS), ("g", ACC), ("L", GEO), ("(1-\\cos", WH), (TH, ANG), (")", WH)], 2.75),
            ([("=", WH), ("m", MAS), ("g", ACC), ("L", GEO), ("(1-\\cos", WH), (TH + "_0", ANG), (")", WH)], 2.2),
            ([("d" + TH + "/dt", VEL), ("=\\sqrt{(2g/L)(\\cos\\theta-\\cos\\theta_0)}", WH)], 1.75),
            ([("T/2", VEL), ("=\\sqrt{L/2g}\\int_{-\\theta_0}^{\\theta_0}\\frac{d\\theta}{\\sqrt{\\cos\\theta-\\cos\\theta_0}}", WH)], 1.0),
            ([("@θ PEQUENO: ", WH), ("\\cos\\theta-\\cos\\theta_0\\approx\\frac{1}{2}(\\theta_0^2-\\theta^2)", WH)], .25),
            ([("T/2", VEL), ("=\\sqrt{L/g}\\,[\\arcsin(\\theta/\\theta_0)]_{-\\theta_0}^{\\theta_0}", WH)], -.5),
            ([("=\\sqrt{L/g}\\,(\\pi/2-(-\\pi/2))=\\pi\\sqrt{L/g}\\Rightarrow", WH), ("T", VEL), ("=2\\pi\\sqrt{L/g}", WH)], -1.25),
            ([("@θ GRANDE: INTEGRAL ELÍPTICA (SEM PRIMITIVA ELEMENTAR)", TURQ)], -2.0)])
T(ax, .6, -3.1, "A MATEMÁTICA DA COLUNA VAI COLORIDA (θ ÂMBAR, g VERDE, L CINZA); AQUI SÓ A POSIÇÃO", DIM, size=10, bold=False)
salvar(fig, "13_B3-2_conta_exata.jpg")

# ════════ 14 B3-3 · T/T0 × θ0 ════════
from scipy.special import ellipk
fig, ax = tela("A SÉRIE, A TABELA E O RELÓGIO")
ox, oy = -7.0, -3.0
eixo2(ax, ox, oy, 0, 6.2, 0, 4.3, [(TH + "_0", ANG)], [("T/T_0", VEL)])
th0 = np.linspace(0, np.pi / 2, 300); ex = 2 * ellipk(np.sin(th0 / 2) ** 2) / np.pi
X_ = lambda d: ox + 6.0 * d / 90; Y_ = lambda r: oy + (r - 1) / .05
ax.plot(X_(np.degrees(th0)), Y_(ex), color=VEL, lw=3)
ax.plot(X_(np.degrees(th0)), Y_(1 + th0 ** 2 / 16), color=VEL, lw=1.2, ls=(0, (4, 4)), alpha=.6)
for d in range(15, 91, 15):
    r = 2 * ellipk(np.sin(np.radians(d) / 2) ** 2) / np.pi; ax.add_patch(Circle((X_(d), Y_(r)), .07, color=WH, zorder=6))
for d, lb in ((10, "10°"), (23, "23°"), (70, "70°")):
    r = 2 * ellipk(np.sin(np.radians(d) / 2) ** 2) / np.pi
    ax.plot([X_(d)] * 2, [oy, Y_(r)], color=ANG, lw=1, ls=":", alpha=.8); T(ax, X_(d), oy - .33, lb, ANG, size=15, ha="center")
for r in (1.05, 1.10, 1.15, 1.20):
    T(ax, ox - .15, Y_(r) - .08, f"{r:.2f}".replace(".", ","), DIM, size=16, ha="right", bold=False)
for d in (30, 45, 60, 90): T(ax, X_(d), oy - .33, f"{d}°", DIM, size=14, ha="center", bold=False)     # a grade vale 15° por quadradinho
lx, ly = ox + .4, oy + 3.75
ax.plot([lx, lx + .6], [ly, ly], color=VEL, lw=3); T(ax, lx + .8, ly - .08, "INTEGRAL EXATA", GEO, size=15, bold=False)
ax.add_patch(Circle((lx + .3, ly - .5), .07, color=WH, zorder=6)); T(ax, lx + .8, ly - .58, "EQUAÇÃO COMPLETA NO COMPUTADOR", GEO, size=15, bold=False)
ax.plot([lx, lx + .6], [ly - 1.0, ly - 1.0], color=VEL, lw=1.4, ls=(0, (4, 4)), alpha=.8); M(ax, lx + .8, ly - 1.12, [("1+\\theta_0^2/16", GEO)], size=17)
pend(ax, -2.0, 3.0, .9, 10, r=.09, vert=False); pend(ax, -.5, 3.0, .9, -70, r=.09, vert=False)
coluna(ax, [([("T", VEL), ("=2\\pi\\sqrt{L/g}\\,[1+", WH), (TH + "_0^2", ANG), ("/16+11", WH), (TH + "_0^4", ANG), ("/3072+\\ldots]", WH)], 2.5),
            ([("@10°: ", ANG), ("T/T_0", VEL), ("=1{,}0019", WH)], 1.75), ([("@23°: +1 %", ANG)], 1.0),
            ([("@70°: ", ANG), ("T/T_0", VEL), ("=1{,}10", WH), ("@ ⇒ OPOSIÇÃO EM 5 OSCILAÇÕES DO DE 70°", WH)], .25)])
salvar(fig, "14_B3-3_serie_tabela.jpg")

# ════════ 15 B4-1 · pêndulo físico ════════
fig, ax = tela("O PÊNDULO FÍSICO")
th = np.radians(20)
pts = np.array([[-.55, .3], [.55, .3], [.95, -1.4], [.45, -2.75], [-.75, -2.45], [-.95, -.9]])
xp, yp = np.r_[pts[:, 0], pts[0, 0]], np.r_[pts[:, 1], pts[0, 1]]; cr = xp[:-1] * yp[1:] - xp[1:] * yp[:-1]; A_ = cr.sum() / 2
gx, gy = ((xp[:-1] + xp[1:]) * cr).sum() / (6 * A_), ((yp[:-1] + yp[1:]) * cr).sum() / (6 * A_)   # centroide real da placa
rot = 20 - np.degrees(np.arctan2(gx, -gy)); d = np.hypot(gx, gy)
o3d(t="placa", x=PX, y=PY, th=rot, pts=pts); o3d(t="suporte", x=PX, y=PY + .55, w=.9)
o3d(t="barra", a=[PX, PY + .6, .22], b=[PX, PY, .22], r=.045, mat="acoesc")
T(ax, PX - .45, PY + .05, "O", WH, size=15)
cm = np.array([PX + d * np.sin(th), PY - d * np.cos(th)])
ax.plot([PX, PX], [PY, PY - 3.4], color=WH, lw=1.1, ls=(0, (4, 4)), alpha=.6)
ax.plot([PX, cm[0]], [PY, cm[1]], color=GEO, lw=1.6); M(ax, (PX + cm[0]) / 2 + .2, (PY + cm[1]) / 2, [("d", GEO)], size=20)
ax.add_patch(Circle(cm, .12, fc="#081A22", ec=WH, lw=1.4, zorder=7)); ax.plot([cm[0] - .12, cm[0] + .12], [cm[1]] * 2, color=WH, lw=1.2, zorder=8); ax.plot([cm[0]] * 2, [cm[1] - .12, cm[1] + .12], color=WH, lw=1.2, zorder=8)
seta(ax, cm[0], cm[1], 0, -2.0, FC, lw=3); M(ax, cm[0] + .2, cm[1] - 2.1, [("m", MAS), ("g", ACC)], size=22)
ax.plot([PX, cm[0]], [cm[1] - .02] * 2, color=WH, lw=1.2, ls=(0, (3, 3))); M(ax, PX + .1, cm[1] - .45, [("d\\,\\mathrm{sen}\\,", WH), (TH, ANG)], size=16)
arco_th(ax, PX, PY, 20, r=.55)
coluna(ax, [([("\\tau", FC), ("=-", WH), ("m", MAS), ("g", ACC), ("d", GEO), ("\\,\\mathrm{sen}\\,", WH), (TH, ANG)], 2.5),
            ([("I", MAS), ("d^2", WH), (TH, ANG), ("/dt^2=-", WH), ("m", MAS), ("g", ACC), ("d", GEO), ("\\,\\mathrm{sen}\\,", WH), (TH, ANG)], 1.75),
            ([(TH, ANG), ("\\ll 1:\\ d^2", WH), (TH, ANG), ("/dt^2=-(", WH), ("m", MAS), ("g", ACC), ("d", GEO), ("/", WH), ("I", MAS), (")", WH), (TH, ANG)], 1.0),
            ([(W2, VEL), ("=", WH), ("m", MAS), ("g", ACC), ("d", GEO), ("/", WH), ("I", MAS)], .25),
            ([("T", VEL), ("=2\\pi", WH), ("<R", WH), ("I", MAS), ("/(", WH), ("m", MAS), ("g", ACC), ("d", GEO), (")", WH), ("R>", WH)], -.5),
            ([("@SIMPLES: ", WH), ("I", MAS), ("=", WH), ("m", MAS), ("L^2", GEO), (",\\ ", WH), ("d", GEO), ("=", WH), ("L", GEO), ("\\Rightarrow", WH), ("T", VEL), ("=2\\pi\\sqrt{L/g}", WH)], -1.25)])
salvar(fig, "15_B4-1_pendulo_fisico.jpg")


def regua(ax, px, py, thg, topo=.1, furos=(.1, 2.1)):
    """Barra de 3,2 u (régua de 1 m com folga de furo): pivô em (px, py) a 'topo' da ponta de cima; centro a 1,5 u do furo O."""
    th = np.radians(thg); u = np.array([np.sin(th), -np.cos(th)]); p0 = np.array([px, py]) - topo * u
    o3d(t="regua", x=p0[0], y=p0[1], th=thg, L=3.2, w=.24, furos=list(furos))
    return u


# ════════ 16 B4-2 · régua de 1 m ════════
fig, ax = tela("A RÉGUA DE 1 m")
suporte(ax, -5.0, 3.0); u = regua(ax, -5.0, 3.0, 8)
cm = np.array([-5.0, 3.0]) + 1.5 * u; ax.add_patch(Circle(cm, .1, fc="#081A22", ec=WH, lw=1.3, zorder=7))
chave_v(ax, -5.55, 3.0, 3.0 - 1.5, GEO, [("L/2", GEO)], size=18, lado=-1)
pend(ax, -2.0, 3.0, 3.0, 5, r=.18, alpha=.45); T(ax, -2.3, -.45, "SIMPLES DE 1 m (FANTASMA)", DIM, size=15, bold=False)
coluna(ax, [([("I", MAS), ("=", WH), ("m", MAS), ("L^2", GEO), ("/12+", WH), ("m", MAS), ("(L/2)^2", GEO), ("=", WH), ("m", MAS), ("L^2", GEO), ("/3", WH)], 2.5),
            ([("d", GEO), ("=", WH), ("L/2", GEO)], 1.75),
            ([("T", VEL), ("=2\\pi\\sqrt{(mL^2/3)/(mgL/2)}=2\\pi\\sqrt{2L/3g}", WH)], 1.0),
            ([("L", GEO), ("=1{,}00\\,m:\\ ", WH), ("T", VEL), ("=1{,}64\\,s", WH)], .25),
            ([("@SIMPLES DE 1 m: 2,01 s (RAZÃO √(2/3) ≈ 0,82)", WH)], -.5)])
salvar(fig, "16_B4-2_regua.jpg")

# ════════ 17 B4-3 · centro de oscilação ════════
fig, ax = tela("COMPRIMENTO EQUIVALENTE E CENTRO DE OSCILAÇÃO")
suporte(ax, -5.0, 3.0); u = regua(ax, -5.0, 3.0, 12)
cm = np.array([-5.0, 3.0]) + 1.5 * u; C = np.array([-5.0, 3.0]) + 2.0 * u
ax.add_patch(Circle(cm, .1, fc="#081A22", ec=WH, lw=1.3, zorder=7)); ax.add_patch(Circle(C, .1, fill=False, ec=TURQ, lw=2, zorder=7))
T(ax, C[0] + .25, C[1], "C", TURQ, size=16); T(ax, -5.0 - .4, 3.02, "O", WH, size=15)
pend(ax, -5.0, 3.0, 2.0, 12, r=.2, alpha=.5, vert=False, sup=False, ec=MAS)
T(ax, -6.9, -.7, "BOLINHA FANTASMA EM C: MESMO RITMO", DIM, size=14, bold=False)
suporte(ax, -2.0, 2.0, z=-.4); u2 = regua(ax, -2.0, 2.0, 6, topo=1.1, furos=(1.1, 3.1)); ax.add_patch(Circle((-2.0, 2.0), .1, fill=False, ec=TURQ, lw=2, zorder=8)); cm2 = (-2.0 + .5 * np.sin(np.radians(6)), 2.0 - .5 * np.cos(np.radians(6))); ax.add_patch(Circle(cm2, .1, fc="#081A22", ec=WH, lw=1.3, zorder=7))
T(ax, -2.6, -.7, "PENDURADA EM C", DIM, size=14, bold=False)
for xx in (-5.0, -2.0):
    T(ax, xx, -1.6, "1,64 s", VEL, size=18, ha="center")
selo(ax, -3.5, -2.55, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ)
coluna(ax, [([("l_{eq}", GEO), ("=", WH), ("I", MAS), ("/(", WH), ("m", MAS), ("d", GEO), (")", WH)], 2.5),
            ([("@RÉGUA: ", WH), ("l_{eq}", GEO), ("=(mL^2/3)/(mL/2)=2L/3=0{,}667\\,m", WH)], 1.75),
            ([("@C: CENTRO DE OSCILAÇÃO", TURQ)], 1.0),
            ([("@PENDURADA EM C: ", WH), ("d_C", GEO), ("=2/3-1/2=1/6\\,m", WH)], .25),
            ([("I_C", MAS), ("=", WH), ("m", MAS), ("(1/12+1/36)=", WH), ("m", MAS), ("/9", WH)], -.5),
            ([("\\Rightarrow\\ ", WH), ("l_{eq}", GEO), ("=(1/9)/(1/6)=2/3\\,m", WH)], -1.1),
            ([("@MESMO PERÍODO: O ↔ C", WH)], -1.85)])
salvar(fig, "17_B4-3_centro_oscilacao.jpg")

# ════════ 18 B4-4 · perna e T. rex ════════
fig, ax = tela("A PERNA É UM PÊNDULO")
g0 = -3.0; ax.plot([-7.4, 0.6], [g0, g0], color=STEEL, lw=2)
o3d(t="rex", hx=-4.0, hy=0.05, Lp=4.0, pernas=[-40.2, 40.2])
ax.add_patch(Circle((-4.0, 0.05), .07, color=WH, zorder=6))
dx = 2 * 4.0 * np.sin(np.radians(40.2)) * 0 + 5.16
chave_h(ax, -4.0 - 2.58, -4.0 + 2.58, g0 - .15, X, lbl_parts=[("\\Delta x", X), ("=4{,}0\\,m", WH)], cima=False, size=20)
coluna(ax, [([("@PERNA ≈ RÉGUA PELA PONTA: ", WH), ("T", VEL), ("=2\\pi\\sqrt{2L/3g}", WH)], 2.5),
            ([("@T. REX: ", WH), ("L", GEO), ("=3{,}1\\,m\\Rightarrow", WH), ("T", VEL), ("=2\\pi\\sqrt{6{,}2/29{,}4}=2{,}9\\,s", WH)], 1.75),
            ([("v", VEL), ("=", WH), ("\\Delta x", X), ("/", WH), ("T", VEL), ("=4{,}0\\,m/2{,}9\\,s=1{,}4\\,m/s\\approx 5\\,km/h", WH)], 1.0),
            ([("@RITMO ∝ 1/√L", WH)], .25)])
salvar(fig, "18_B4-4_perna_trex.jpg")

# ════════ 19 B5-1 · torção (composição; o 3D é do Three.js) ════════
fig, ax = tela("O PÊNDULO DE TORÇÃO")
cx, cy = -3.6, -.6
TILT = 17.5; o3d(t="torcao", x=cx, y=cy, R=1.5, Lf=(2.75 - cy) / np.cos(np.radians(TILT)), th=35, tilt=TILT)
ax.add_patch(FancyArrowPatch((cx + 1.2, cy + .62), (cx - 1.2, cy + .62), connectionstyle="arc3,rad=.35", arrowstyle="-|>,head_width=.18,head_length=.35", mutation_scale=20, color=FC, lw=2.4, zorder=6))
M(ax, cx - 1.55, cy + .85, [("\\tau", FC)], size=24, ha="center")
M(ax, cx + .3, 1.6, [("\\kappa", KM)], size=22)
ix, iy = -6.5, -2.6; ax.add_patch(Circle((ix, iy), .6, fill=False, ec=STEEL, lw=1.6)); ax.plot([ix, ix + .6], [iy, iy], color=WH, lw=1, ls=":")
ax.plot([ix, ix + .6 * np.cos(.6)], [iy, iy + .6 * np.sin(.6)], color=WH, lw=1.2); ax.add_patch(Arc((ix, iy), .7, .7, theta1=0, theta2=34, color=ANG, lw=1.8)); M(ax, ix + .45, iy + .05, [(TH, ANG)], size=14)
T(ax, ix, iy - .85, "VISTA DE CIMA", DIM, size=9, ha="center", bold=False)
T(ax, -5.0, -3.55, "DISCO, FIO E FAIXA = THREE.JS · τ, κ, θ E O INSERTO = MANIM", DIM, size=10, bold=False)
selo(ax, -1.4, -2.6, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ)
coluna(ax, [([("\\tau", FC), ("=-", WH), ("\\kappa", KM), (TH, ANG)], 2.5),
            ([("\\kappa", KM), ("@: DEPENDE DO COMPRIMENTO, DA ESPESSURA", WH)], 1.75), ([("@E DO MATERIAL DO FIO", WH)], 1.35),
            ([("I", MAS), ("d^2", WH), (TH, ANG), ("/dt^2=-", WH), ("\\kappa", KM), (TH, ANG)], .6),
            ([(WO, VEL), ("=", WH), ("<R", WH), ("\\kappa", KM), ("/", WH), ("I", MAS), ("R>", WH), (";\\quad", WH), ("T", VEL), ("=2\\pi", WH), ("<R", WH), ("I", MAS), ("/", WH), ("\\kappa", KM), ("R>", WH)], -.15),
            ([("@SEM ", WH), ("\\mathrm{sen}\\,", WH), (TH, ANG), ("@: MHS DENTRO DO REGIME ELÁSTICO", WH)], -.9),
            ([("[\\sqrt{I/\\kappa}]=\\sqrt{kg\\,m^2/(N\\,m)}=s", WH)], -1.65)])
salvar(fig, "19_B5-1_torcao.jpg")

# ════════ 20 B5-2 · números e aplicações ════════
fig, ax = tela("NÚMEROS E APLICAÇÕES DA TORÇÃO")
cx, cy = -5.0, 1.4
o3d(t="torcao", x=cx, y=cy, R=1.0, Lf=(2.9 - cy) / np.cos(np.radians(17.5)), th=20, tilt=17.5)
M(ax, cx, cy - .75, [("M", MAS), ("=2{,}0\\,kg,\\ ", WH), ("R", GEO), ("=0{,}10\\,m", WH)], size=17, ha="center")
T(ax, cx + 1.6, cy + .3, "2,0 s", VEL, size=16)
rx, ry = -5.4, -1.9; o3d(t="roda", x=rx, y=ry, R=.75)
T(ax, rx, ry - 1.05, "RODA DE BALANÇO", DIM, size=10, ha="center", bold=False)
bx_, by_ = -2.4, -1.9; o3d(t="balanca", x=bx_, y=by_)
T(ax, bx_, by_ - 1.05, "BALANÇA DE TORÇÃO", DIM, size=10, ha="center", bold=False)
coluna(ax, [([("I", MAS), ("=\\frac{1}{2}", WH), ("M", MAS), ("R^2", GEO), ("=\\frac{1}{2}\\cdot 2{,}0\\cdot 0{,}10^2=0{,}010\\,kg\\,m^2", WH)], 2.5),
            ([("\\kappa", KM), ("=4\\pi^2", WH), ("I", MAS), ("/", WH), ("T^2", VEL), ("=4\\pi^2\\cdot 0{,}010/2{,}0^2", WH)], 1.75), ([("=0{,}099\\,N\\,m/rad", WH)], 1.2),
            ([("@PEÇA NOVA, ", WH), ("T", VEL), ("=3{,}0\\,s:", WH)], .5), ([("I", MAS), ("=0{,}010\\cdot(3{,}0/2{,}0)^2=0{,}0225\\,kg\\,m^2", WH)], -.05),
            ([("@RELÓGIO: RODA DE BALANÇO + MOLA ESPIRAL", WH)], -.75), ([("@BALANÇA DE TORÇÃO: FORÇAS MINÚSCULAS", WH)], -1.5)])
salvar(fig, "20_B5-2_numeros_torcao.jpg")

# ════════ 21 B5-3 · tubo em U ════════
fig, ax = tela("SEM PÊNDULO NENHUM: A ÁGUA NO TUBO EM U")
xl, xr, yb, w_, z_ = -5.6, -2.4, -2.4, .7, .55
h0 = .6
yy0 = yb + 2.4                                                     # nível de equilíbrio
o3d(t="tuboU", x0=xl, x1=xr, yb=-1.15, top=1.7, yl=yy0 + z_, yr=yy0 - z_, raio=w_ / 2)
ax.add_patch(Rectangle((xl - w_ / 2, yy0 - z_), w_, 2 * z_, fill=False, hatch="///", ec=FC, lw=0, zorder=3, alpha=.8))
for xx in (xl, xr):
    ax.plot([xx - .6, xx + .6], [yy0, yy0], color=WH, lw=1, ls=(0, (4, 3)), alpha=.7)
seta(ax, xl + .55, yy0, 0, z_, X, lw=2, hw=.14, hl=.25); M(ax, xl + .7, yy0 + .1, [("z", X)], size=18)
seta(ax, xr - .55, yy0, 0, -z_, X, lw=2, hw=.14, hl=.25); M(ax, xr - .7, yy0 - .5, [("z", X)], size=18, ha="right")
chave_v(ax, xl - .55, yy0 - z_, yy0 + z_, FC, [("2z", FC)], size=17, lado=-1)
T(ax, -4.0, -3.4, "l: COMPRIMENTO TOTAL DA COLUNA · S: SEÇÃO", GEO, size=11, ha="center", bold=False)
coluna(ax, [([("@PESO QUE SOBRA: ", WH), ("\\rho", MAS), ("S", GEO), ("(2z)", X), ("g", ACC)], 2.5),
            ([("\\rho", MAS), ("S", GEO), ("l", GEO), ("\\frac{d^2z}{dt^2}", ACC), ("=-2", WH), ("\\rho", MAS), ("S", GEO), ("g", ACC), ("z", X)], 1.75),
            ([(W2, VEL), ("=2", WH), ("g", ACC), ("/", WH), ("l", GEO)], 1.0),
            ([("l", GEO), ("=0{,}50\\,m:\\ ", WH), ("T", VEL), ("=2\\pi\\sqrt{0{,}25\\,m/9{,}8\\,m/s^2}=1{,}00\\,s", WH)], .25)])
salvar(fig, "21_B5-3_tubo_U.jpg")

# ════════ 22 S1 · síntese ════════
fig, ax = tela("SÍNTESE")
T(ax, 0, 2.6, "ω² = RESTAURAÇÃO / INÉRCIA", WH, size=34, ha="center")
itens = [("MOLA", [("k", KM), ("/", WH), ("m", MAS)]), ("SIMPLES", [("g", ACC), ("/", WH), ("L", GEO)]), ("FÍSICO", [("m", MAS), ("g", ACC), ("d", GEO), ("/", WH), ("I", MAS)]),
         ("TORÇÃO", [("\\kappa", KM), ("/", WH), ("I", MAS)]), ("TUBO EM U", [("2", WH), ("g", ACC), ("/", WH), ("l", GEO)])]
for i, (nm, parts) in enumerate(itens):
    x_ = -6.0 + 3.0 * i; T(ax, x_, 1.3, nm, DIM, size=15, ha="center"); M(ax, x_, .45, parts, size=36, ha="center")
o3d(t="mola2d", x0=-7.0, x1=-6.05, y=-1.55, s=.5, ext=.9)
pend(ax, -3.0, -.25, 1.75, 15, r=.16, vert=False)
o3d(t="placa", x=0, y=-.45, th=12, pts=[[-.3, .17], [.3, .17], [.52, -.77], [.25, -1.5], [-.41, -1.35], [-.52, -.5]]); o3d(t="suporte", x=0, y=-.15, w=.6)
o3d(t="barra", a=[0, -.12, .2], b=[0, -.45, .2], r=.035, mat="acoesc")
o3d(t="torcao", x=3.0, y=-1.95, R=.75, Lf=1.65 / np.cos(np.radians(17.5)), th=25, tilt=17.5)
o3d(t="tuboU", x0=5.5, x1=6.5, yb=-1.74, top=-.35, yl=-.95, yr=-1.35, raio=.16)
T(ax, 0, -3.05, "DESVIO PEQUENO: sen θ ≈ θ · REGIME ELÁSTICO", TURQ, size=26, ha="center")
salvar(fig, "22_S1_sintese.jpg")

# ════════ 23 S2 · gancho (prévia, depois do CTA) ════════
fig, ax = tela(None)
pend(ax, -5.6, 2.6, 2.2, 8, r=.18)
xl, xr, yb = -2.3, -1.1, -.4
o3d(t="tuboU", x0=xl, x1=xr, yb=0.0, top=1.6, yl=.6, yr=.4, raio=.2)
o3d(t="tigela", x0=.4, x1=3.6, xm=1.7, a=.55 / 1.2, b=.25, yb=-1.2, xb=1.95, rb=.15)
T(ax, 0, 3.0, "POR QUE O FUNDO DE TODO VALE VIRA MOLA?", WH, size=32, ha="center")
ax.add_patch(FancyBboxPatch((-3.4, -3.0), 6.8, 1.0, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=TURQ, lw=1.6))
T(ax, 0, -2.25, "PRÓXIMO VÍDEO", TURQ, size=13, ha="center")
T(ax, 0, -2.65, "PEQUENAS OSCILAÇÕES EM TORNO DE UM MÍNIMO", WH, size=17, ha="center")
salvar(fig, "23_S2_gancho_vale.jpg")

# ── camada Three.js: renderiza o que faltou e refaz ──
if FALTA:
    if TRES_RUN != TRES:
        for f_ in ("cena.html", "render3d.js"):
            shutil.copy(TRES / f_, TRES_RUN / f_)
    subprocess.run(["node", "render3d.js", str(OUT / "three_specs"), str(OUT / "three_png"), *FALTA], cwd=TRES_RUN, check=True, capture_output=True)
    os.execv(sys.executable, [sys.executable, *sys.argv])

# ── folha de contato ──
fs = sorted(p for p in OUT.glob("[0-9][0-9]_*.jpg") if not p.name.startswith("00_"))
if fs and not SO:
    th_w, th_h = 640, 360; cols = 4; rows = (len(fs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * th_w, rows * th_h), (5, 18, 26))
    for i, f in enumerate(fs):
        im = Image.open(f).resize((th_w, th_h)); sheet.paste(im, ((i % cols) * th_w, (i // cols) * th_h))
    sheet.save(OUT / "00_folha_contato_v1.jpg", quality=90); print("ok folha")
