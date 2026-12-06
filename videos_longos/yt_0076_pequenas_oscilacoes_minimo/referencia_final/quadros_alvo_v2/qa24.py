"""Quadros-alvo v2 do yt_0076 · FÍSICA II · EP. 04 · Pequenas oscilações em torno de um mínimo.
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
TOPO = "OSCILAÇÕES E ONDAS · PEQUENAS OSCILAÇÕES EM TORNO DE UM MÍNIMO"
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




# ════════════════ T4: cores e helpers ════════════════
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
UPOT = "#EA63FF"; KC = "#35D9FF"; LIMA = "#B4F05A"
TH = "\\theta"; W2 = "\\omega^2"; WO = "\\omega"; UPP = "U^{\\prime\\prime}"; UP = "U^{\\prime}"; UPPP = "U^{\\prime\\prime\\prime}"
X0 = "x_0"


def coluna(ax, linhas, x=COLX, size=27):
    for parts, y in linhas:
        M(ax, x, y - .12, parts, size=size)


def selo_em(ax, x=-4.0):
    selo(ax, x, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", GEO, size=15)


def pc(ax, xs, ys, cor, lw=3.2, ls="-", alpha=1, z=4):
    ax.plot(xs, ys, color=cor, lw=lw, ls=ls, alpha=alpha, zorder=z, solid_capstyle="round")


def bolinha(ax, x, y, r=.16, z=6):
    ax.add_patch(Circle((x, y), r, fc="#9AA6B8", ec=MAS, lw=1.6, zorder=z))


# vale do B1 (unidades de tela): dois vales, morro, trecho plano
U1 = PchipInterpolator([-7.0, -5.5, -4.0, -2.5, -1.6, -0.8, -0.5], [2.2, 0.3, 1.6, -1.2, 0.9, 0.9, 0.9])
OXU, OYU = -7.0, -2.0

# tigela torta (metros) e escala de tela 1 u = 0,1 m
RB, CB = 0.50, 0.8
hb = lambda x: x ** 2 / (2 * RB) + CB * x ** 3


def gelo_traj(x0, tmax, n=3000):
    from scipy.integrate import solve_ivp
    hp = lambda X: X / RB + 3 * CB * X ** 2; hpp = lambda X: 1 / RB + 6 * CB * X
    f = lambda t, s: [s[1], -(hp(s[0]) * hpp(s[0]) * s[1] ** 2 + 9.8 * hp(s[0])) / (1 + hp(s[0]) ** 2)]
    t = np.linspace(0, tmax, n); sol = solve_ivp(f, (0, tmax), [x0, 0], t_eval=t, rtol=1e-10, atol=1e-12, max_step=1e-3)
    return sol.t, sol.y[0]


def painel_xt(ax, ox, oy, t, xm, esc, cor=X, L=None):
    """traço x(t): 1 u = 1 s, esc = u por metro."""
    L = L or t[-1]
    eixo2(ax, ox, oy, 0, L + .3, -.75, .75, [("t", WH)], [("x", X)])
    pc(ax, ox + t, oy + xm * esc, cor, lw=3.0)


def tigela_obj(gelo=None, traco=None, eixos=None, cam=None, x=0, y=0, eg=.05):
    o3d(t="tigela3d", Rx=RB, Ry=RB / 2.25, c=CB, s=10, ax=.46, ay=.30, x=x, y=y, eg=eg,
        **({"gelo": gelo} if gelo else {}), **({"traco": traco} if traco else {}), **({"eixos": eixos} if eixos else {}))
    if cam:
        CAM.update(cam)


CAM_LADO = {"pos": [0, 14.0, 20.0], "alvo": [0, 0.3, 0], "fov": 30}
CAM_CIMA = {"pos": [0, 13.5, 2.2], "alvo": [0, 0, 0], "fov": 30}

# ════════ 01/02 H1 (v2: painel x(t) grande, T ao lado do painel, cubo de 5 cm, fantasma do cosseno) ════════
KT = 1.6   # u por segundo no painel x(t)
def painel_xt2(ax, ox, oy, t, xm, esc, ghost=None, ycm=None):
    L = 4.0
    ax.plot([ox, ox + L * KT + .2], [oy, oy], color=DIM, lw=1.8, zorder=3); seta(ax, ox + L * KT + .15, oy, .22, 0, DIM, lw=1.8, hw=.16, hl=.3)
    ax.plot([ox, ox], [oy - .95, oy + .95], color=DIM, lw=1.8, zorder=3); seta(ax, ox, oy + .9, 0, .22, DIM, lw=1.8, hw=.16, hl=.3)
    M(ax, ox + L * KT + .5, oy - .12, [("t", WH)], size=24, ha="center"); M(ax, ox + .2, oy + 1.12, [("x", X)], size=24)
    if ghost is not None: pc(ax, ox + t * KT, oy + ghost * esc, GEO, lw=1.8, ls=(0, (5, 4)), alpha=.85, z=3.5)
    pc(ax, ox + t * KT, oy + xm * esc, X, lw=3.6)

fig, ax = tela(None)
T(ax, 0, 3.6, "POR QUE O FUNDO DE TODO VALE VIRA MOLA?", WH, size=30, ha="center")
t, xg = gelo_traj(0.02, 4.0)
tigela_obj(gelo=[0.02 * np.cos(2 * np.pi * 1.1 / 1.419), 0], cam=CAM_LADO, y=.4)
painel_xt2(ax, -6.1, -2.6, t, xg, 30)
chave_h(ax, -6.1, -6.1 + 1.419 * KT, -2.6 + .72, VEL, lbl_parts=[("T", VEL)], size=24)
T(ax, 1.0, -2.45, "T = 1,42 s", VEL, size=34)
T(ax, 0, -1.2, "EMPURRÃO DE LEVE: COSSENO", WH, size=26, ha="center")
salvar(fig, "01_H1_leve.jpg")

fig, ax = tela(None)
T(ax, 0, 3.6, "POR QUE O FUNDO DE TODO VALE VIRA MOLA?", WH, size=30, ha="center")
t, xg = gelo_traj(0.30, 4.0)
k_ = np.argmin(np.abs(t - 2.4))
tigela_obj(gelo=[float(xg[k_]), 0], cam=CAM_LADO, y=.4)
painel_xt2(ax, -6.1, -2.6, t, xg, 2.0, ghost=0.30 * np.cos(2 * np.pi * t / 1.419))
for yy_, cm_ in ((.6, "+30\\,\\mathrm{cm}"), (-.82, "-41\\,\\mathrm{cm}")):
    pc(ax, [-6.1, -6.1 + 6.4], [-2.6 + yy_] * 2, X, lw=1.0, ls=(0, (2, 4)), alpha=.6, z=2)
    M(ax, -6.3, -2.6 + yy_ - .1, [(cm_, X)], size=22, ha="right")
chave_h(ax, -6.1, -6.1 + 1.69 * KT, -2.6 + 1.0, VEL, lbl_parts=[("T", VEL)], size=24)
T(ax, 1.0, -2.2, "T = 1,69 s", VEL, size=34)
T(ax, 1.0, -2.95, "MAIS TEMPO DO LADO SUAVE", DIM, size=22)
T(ax, 0, -1.2, "DE LONGE: TORTO E MAIS LENTO", WH, size=26, ha="center")
T(ax, 1.0, -3.4, "-- O COSSENO DE 1,42 s", GEO, size=18)
salvar(fig, "02_H1_longe.jpg")

# ════════ 03 A1 · título e retomada ════════
fig, ax = tela(None)
ax.imshow(np.asarray(LOGO), extent=(-2.2, 2.2, 2.3, 2.3 + 4.4 * LOGO.height / LOGO.width), zorder=6)
T(ax, 0, 1.55, "FÍSICA II · EP. 04", TURQ, size=18, ha="center")
T(ax, 0, .8, "PEQUENAS OSCILAÇÕES EM TORNO DE UM MÍNIMO", WH, size=36, ha="center")
T(ax, 0, .05, "NESTE VÍDEO: TODO VALE, DE PERTO, É UMA PARÁBOLA", DIM, size=20, ha="center")
o3d(t="mola2d", x0=-6.6, x1=-5.3, y=-1.6, s=.6, ext=.9)
o3d(t="pendulo", x=-2.5, y=-.8, L=1.4, th=20, r=.16, mat="bola", alpha=1, sup=True, fio=.015)
o3d(t="torcao", x=1.2, y=-2.6, R=.6, Lf=1.5, th=25, s=1)
o3d(t="tuboU", x0=4.6, x1=5.6, yb=-2.4, top=-.8, yl=-1.15, yr=-1.45, raio=.14)
M(ax, 0, -3.15, [(W2, VEL), ("=", WH), ("@RESTAURAÇÃO / INÉRCIA", WH)], size=28, ha="center")
salvar(fig, "03_A1_bem_vindos.jpg")

# ════════ 04 R1 · ensino médio ════════
fig, ax = tela("COMO VOCÊ VIU NO ENSINO MÉDIO")
ax.add_patch(FancyBboxPatch((-4.5, -1.6), 9.0, 4.1, boxstyle="round,pad=0,rounding_size=.15", fc="#0A1E28", ec=GEO, lw=1.6, zorder=4))
selo(ax, -3.2, 2.5, "ENSINO MÉDIO", GEO)
for yy, tipo in ((1.5, "vale"), (.5, "topo")):
    xs = np.linspace(-4.1, -3.1, 50); pc(ax, xs, yy - .25 + (.9 if tipo == "vale" else -.9) * (xs + 3.6) ** 2 * (1 if tipo == "vale" else 1) * (1 if tipo == "vale" else 1), GEO, lw=2, z=5) if tipo == "vale" else pc(ax, xs, yy + .15 - .9 * (xs + 3.6) ** 2, GEO, lw=2, z=5)
    bolinha(ax, -3.6, (yy - .25 + .12) if tipo == "vale" else (yy + .15 + .12), r=.12, z=6)
T(ax, -2.8, 1.35, "BOLA NO FUNDO DO VALE: EQUILÍBRIO ESTÁVEL", WH, size=21)
T(ax, -2.8, .55, "BOLA NO TOPO DO MORRO: INSTÁVEL", WH, size=21)
mola(ax, -4.2, -3.6, -.45, n=5, amp=.1); ax.add_patch(Rectangle((-3.6, -.65), .4, .4, fc=BLOCO, ec=MAS, lw=1.6, zorder=5))
M(ax, -2.8, -.6, [("@MHS:", WH), ("F", FC), ("=-", WH), ("k", KM), ("x", X), ("@(MOLA)", WH)], size=30)
selo(ax, 2.6, -1.6, "ENSINO SUPERIOR", TURQ)
T(ax, 0, -2.45, "POR QUE TODO VALE VIRA MOLA? E QUEM É O k?", TURQ, size=22, ha="center")
salvar(fig, "04_R1_ensino_medio.jpg")

# ════════ 05 B1-1 · a força é a inclinação ════════
fig, ax = tela("O GRÁFICO DA ENERGIA")
eixo2(ax, OXU, OYU, 0, 6.5, 0, 4.5, [("x", X)], [("U", UPOT)])
xs = np.linspace(-7, -0.5, 400); pc(ax, xs, U1(xs), UPOT, lw=3.4)
xc = -4.7; yc = float(U1(xc)); sl = float(U1.derivative()(xc))
bolinha(ax, xc, yc + .17)
d = .6 / np.hypot(1, sl); pc(ax, [xc - d, xc + d], [yc - d * sl, yc + d * sl], WH, lw=1.6, z=5)
seta(ax, xc, yc + .17, -.9 * sl, 0, FC, lw=3.4, hw=.24, hl=.45); M(ax, xc - .9 * sl + (.18 if sl < 0 else -.18), yc + .05, [("F", FC)], size=26, ha="left" if sl < 0 else "right")
coluna(ax, [([("U(x)", UPOT), ("@: ENERGIA POTENCIAL", WH)], 2.5), ([("F", FC), ("=-", WH), ("dU", UPOT), ("/", WH), ("dx", X)], 1.75),
            ([("@INCLINAÇÃO + ⇒ F PARA TRÁS", WH)], 1.0), ([("U", UPOT), ("@+ CONSTANTE: MESMA FORÇA", WH)], .25)])
salvar(fig, "05_B1-1_forca_inclinacao.jpg")

# ════════ 06 B1-2 · três equilíbrios ════════
fig, ax = tela("TRÊS EQUILÍBRIOS")
eixo2(ax, OXU, OYU, 0, 6.5, 0, 4.5, [("x", X)], [("U", UPOT)])
pc(ax, xs, U1(xs), UPOT, lw=3.4)
for xe, nome, sgs in ((-2.5, "ESTÁVEL", (1, -1)), (-4.0, "INSTÁVEL", (-1, 1)), (-1.2, "INDIFERENTE", None)):
    ye = float(U1(xe)); bolinha(ax, xe, ye + .17); pc(ax, [xe - .5, xe + .5], [ye, ye], WH, lw=1.4, z=5)
    if sgs:
        for s_, dirc in zip((-1, 1), sgs):
            seta(ax, xe + s_ * .55, ye + .55 if nome == "INSTÁVEL" else ye + .7, dirc * .35, 0, FC, lw=2.4, hw=.18, hl=.32)
    T(ax, xe, ye - .45 if nome != "INSTÁVEL" else ye + 1.1, nome, GEO, size=20, ha="center")
coluna(ax, [([("@EQUILÍBRIO:", WH), ("dU/dx", UPOT), ("=0", WH)], 2.5), ([("@VALE:", WH), ("d^2U/dx^2", UPOT), (">0", WH), ("@⇒ ESTÁVEL", WH)], 1.75),
            ([("@TOPO:", WH), ("d^2U/dx^2", UPOT), ("<0", WH), ("@⇒ INSTÁVEL", WH)], 1.0), ([("@PLANO: INDIFERENTE", WH)], .25)])
cartao_em(ax, 4.3, -1.0, [[("@VALE: ESTÁVEL", WH)], [("@TOPO: INSTÁVEL", WH)], [("F=-kx", WH)]], escala=.85, ok=[0, 1])
salvar(fig, "06_B1-2_equilibrios.jpg")

# ════════ 07 B1-3 · diagrama de energia ════════
fig, ax = tela("O DIAGRAMA DE ENERGIA")
U2 = PchipInterpolator([-7.0, -4.0, -1.0], [2.4, -1.5, 2.4]) if False else (lambda x: -1.5 + .43 * (x + 4) ** 2 + .05 * (x + 4) ** 3)
eixo2(ax, OXU, OYU, 0, 6.3, 0, 4.6, [("x", X)], [("U", UPOT)])
xs2 = np.linspace(-6.6, -1.2, 300); pc(ax, xs2, U2(xs2), UPOT, lw=3.4)
E_ = .5; from scipy.optimize import brentq
xa = brentq(lambda x: U2(x) - E_, -6.6, -4); xb = brentq(lambda x: U2(x) - E_, -4, -1.2)
pc(ax, [-6.8, -1.0], [E_, E_], WH, lw=2.0); M(ax, -0.85, E_ - .1, [("E", WH)], size=22)
for xx in (xa, xb):
    ax.add_patch(Circle((xx, E_), .1, color=X, zorder=7)); ax.plot([xx, xx], [OYU, E_], color=X, lw=1.2, ls=(0, (3, 3)), zorder=3)
for x0_, x1_ in ((-6.9, xa), (xb, -0.9)):
    ax.add_patch(Rectangle((x0_, OYU + .02), x1_ - x0_, 4.4, fc=GEO, alpha=.10, hatch="///", ec=GEO, lw=0, zorder=1.8))
T(ax, -6.85, 2.3, "U > E: PROIBIDO", GEO, size=20)
xc = -3.3; bolinha(ax, xc, U2(xc) + .17); pc(ax, [xc, xc], [U2(xc) + .36, E_ - .02], KC, lw=5); M(ax, xc - .3, (U2(xc) + E_) / 2 - .02, [("K", KC)], size=26, ha="right")
coluna(ax, [([("E", WH), ("=\\frac{1}{2}", WH), ("m", MAS), ("v^2", VEL), ("+", WH), ("U(x)", UPOT)], 2.5), ([("K", KC), ("=", WH), ("E", WH), ("-", WH), ("U(x)", UPOT), ("\\geq 0", WH)], 1.75),
            ([("v", VEL), ("=\\pm\\sqrt{(2/m)(E-U)}", WH)], 1.0), ([("U", UPOT), ("=", WH), ("E", WH), ("@: PONTO DE VOLTA", WH)], .25)])
salvar(fig, "07_B1-3_diagrama_energia.jpg")

# ════════ 08 B2-1 · Taylor ════════
fig, ax = tela("A SÉRIE DE TAYLOR NO FUNDO")
eixo2(ax, OXU, OYU, 0, 6.3, 0, 4.6, None, [("U", UPOT)])
pc(ax, xs2, U2(xs2), UPOT, lw=3.4)
ax.plot([-4, -4], [OYU, -1.5], color=X, lw=1.2, ls=(0, (3, 3))); M(ax, -4, OYU - .45, [(X0, X)], size=20, ha="center"); M(ax, -2.8, OYU - .45, [("x", X)], size=20, ha="center")
chave_h(ax, -4, -2.8, OYU + .25, X, lbl_parts=[("x-x_0", X)], size=19)
coluna(ax, [([("x", X), ("=", WH), (X0, X), ("+(x-x_0)", X)], 2.5),

            ([("+\\frac{1}{2}", WH), ("U^{\\prime\\prime}(x_0)", UPOT), ("(x-x_0)^2", X), ("+\\frac{1}{6}", WH), ("U^{\\prime\\prime\\prime}(x_0)", UPOT), ("(x-x_0)^3", X), ("+\\dots", WH)], 1.0),
            ([("U^{\\prime}(x_0)", UPOT), ("=0", WH)], .25),
            ([("U(x)", UPOT), ("\\approx", WH), ("U(x_0)", UPOT), ("+\\frac{1}{2}", WH), ("U^{\\prime\\prime}(x_0)", UPOT), ("(x-x_0)^2", X)], -.5)], size=25)
x_, w_ = M(ax, COLX, 1.75 - .12, [("U(x)", UPOT), ("=", WH), ("U(x_0)", UPOT), ("+", WH)], size=25)
x2_, w2_ = M(ax, x_ + w_ + .05, 1.75 - .12, [("U^{\\prime}(x_0)", UPOT), ("(x-x_0)", X)], size=25)
ax.plot([x2_ - .05, x2_ + w2_ + .05], [1.62, 1.95], color=WH, lw=2.2, zorder=7)          # termo linear riscado (B2-1.p2)
salvar(fig, "08_B2-1_taylor.jpg")

# ════════ 09 B2-2 · a mola escondida ════════
fig, ax = tela("A MOLA ESCONDIDA")
eixo2(ax, OXU, OYU, 0, 6.3, 0, 4.6, None, [("U", UPOT)])
pc(ax, xs2, U2(xs2), UPOT, lw=3.4)
xp = np.linspace(-5.9, -2.1, 200); pc(ax, xp, -1.5 + .43 * (xp + 4) ** 2, KM, lw=2.4, ls=(0, (5, 4)), z=5)
T(ax, -4, -1.85, "CURVATURA", GEO, size=20, ha="center")
o3d(t="mola2d", x0=-6.1, x1=-4.6, y=2.3, s=.55, ext=1.3)
coluna(ax, [([("U(x)", UPOT), ("\\approx", WH), ("U(x_0)", UPOT), ("+\\frac{1}{2}", WH), ("U^{\\prime\\prime}(x_0)", UPOT), ("(x-x_0)^2", X)], 2.5),
            ([("U(x)", UPOT), ("\\approx", WH), ("U(x_0)", UPOT), ("+\\frac{1}{2}", WH), ("k_{ef}", KM), ("(x-x_0)^2", X)], 1.75),
            ([("k_{ef}", KM), ("=", WH), ("U^{\\prime\\prime}(x_0)", UPOT)], 1.0),
            ([("F", FC), ("=-dU/dx\\approx-", WH), ("U^{\\prime\\prime}(x_0)", UPOT), ("(x-x_0)", X)], .25),
            ([("m", MAS), ("\\ddot{x}", ACC), ("=-", WH), ("U^{\\prime\\prime}(x_0)", UPOT), ("(x-x_0)", X)], -.5),
            ([("\\omega", VEL), ("=", WH), ("<R", WH), ("U^{\\prime\\prime}(x_0)", UPOT), ("/", WH), ("m", MAS), ("R>", WH)], -1.25)], size=25)
moldura(ax, .45, -1.75, 4.6, -.85)
cartao_em(ax, 4.3, -2.0, [[("@VALE: ESTÁVEL", WH)], [("@TOPO: INSTÁVEL", WH)], [("F=-kx", WH)]], escala=.6, ok=[0, 1, 2])
salvar(fig, "09_B2-2_mola_escondida.jpg")

# ════════ 10 B2-3 · de perto, todo vale é parábola (v2: curva dentro do quadro, painéis maiores) ════════
fig, ax = tela("DE PERTO, TODO VALE É PARÁBOLA")
selo_em(ax, -4.0)
xm_ = np.linspace(-.28, .26, 400); ox, oy, e = -4.0, .3, 12.0
pc(ax, ox + xm_ * e, oy + hb(xm_) * e, UPOT, lw=3.8)
pc(ax, ox + xm_ * e, oy + xm_ ** 2 / (2 * RB) * e, KM, lw=2.4, ls=(0, (5, 4)), z=5)
for a_, cor_, lw_ in ((.07, "#3E7F7A", 1.4), (.0175, MOLD, 2.2)):
    ax.add_patch(Rectangle((ox - a_ * e, oy - .1), 2 * a_ * e, .1 + .7 * a_ * e * 8 * .15 + .2 * 0 + .45, fill=False, ec=cor_, lw=lw_, zorder=6))
T(ax, -6.9, -.85, "-- PARÁBOLA", KM, size=22); T(ax, -6.9, -1.35, "— VALE TORTO", UPOT, size=22)
for i, (z_, a_) in enumerate(((1, .28), (4, .07), (16, .0175))):
    cx = 2.1 + 2.3 * i; w = 1.0
    ax.add_patch(Rectangle((cx - w, -.8), 2 * w, 2.9, fill=False, ec=MOLD if i == 2 else "#3E7F7A", lw=1.8, zorder=5))
    u = np.linspace(-a_, a_, 300); hh = hb(u); pp = u ** 2 / (2 * RB); sc = w / a_; sy = 2.5 / max(hb(a_), hb(-a_))
    pc(ax, cx + u * sc, -.7 + hh * sy, UPOT, lw=3.2); pc(ax, cx + u * sc, -.7 + pp * sy, KM, lw=2.2, ls=(0, (5, 4)), z=5)
    T(ax, cx, 2.3, f"×{z_}", WH, size=26, ha="center")
T(ax, 4.4, -1.55, "DE PERTO: PARÁBOLA ⇒ QUASE TUDO VIBRA IGUAL", WH, size=22, ha="center")
M(ax, 4.4, -2.5, [("@PEQUENO:", WH), ("|x-x_0|\\ll 3", X), (UPP, UPOT), ("/|", WH), (UPPP, UPOT), ("|", WH)], size=26, ha="center")
salvar(fig, "10_B2-3_de_perto.jpg")

# ════════ 11 B2-4 · a conta no arame (v2: arame dentro do quadro, U = mgh como gráfico ligado à conta) ════════
fig, ax = tela("A CONTA NO ARAME")
xa_ = np.linspace(-.30, .26, 200); ox, oy, e = -4.0, -2.3, 10.0
o3d(t="tubo", pts=[[ox + x * e, oy + hb(x) * e] for x in xa_[::4]], r=.035, mat="aco")
xc_ = .05; bx_, by_ = ox + xc_ * e, oy + hb(xc_) * e
o3d(t="conta", x=bx_, y=by_ + .02, r=.18)
ax.add_patch(Circle((bx_, by_ + .02), .2, fill=False, ec=MAS, lw=1.4, zorder=6))
dyU = 1.45
pc(ax, ox + xa_ * e, oy + hb(xa_) * e + dyU, UPOT, lw=3.0)
pc(ax, [bx_, bx_], [by_ + .3, by_ + dyU - .1], UPOT, lw=1.3, ls=(0, (2, 3))); ax.add_patch(Circle((bx_, by_ + dyU), .09, color=UPOT, zorder=7))
M(ax, -7.0, oy + hb(-.30) * e + dyU + .45, [("U=mgh", UPOT)], size=24)
ang = np.linspace(-np.radians(33), np.radians(27), 100); pc(ax, ox + 5 * np.sin(ang), oy + 5 - 5 * np.cos(ang), GEO, lw=1.6, ls=(0, (4, 4)), alpha=.75)
pc(ax, [ox, ox + 5 * np.sin(np.radians(14))], [oy + 5, oy + 5 - 5 * np.cos(np.radians(14))], GEO, lw=1.3, ls=(0, (4, 4)), alpha=.75)
ax.add_patch(Circle((ox + 5 * np.sin(np.radians(14)), oy + 5 - 5 * np.cos(np.radians(14))), .18, fill=False, ec=MAS, lw=1.3, ls=(0, (3, 3)), alpha=.75))
T(ax, ox + .2, oy + 5.0, "PÊNDULO DE COMPRIMENTO R", GEO, size=18)
chave_v(ax, ox + 2.6, oy, oy + hb(.26) * e, GEO, [("h(x)", GEO)], size=24, lado=1)
coluna(ax, [([("U", UPOT), ("=", WH), ("m", MAS), ("g", ACC), ("h(x)", GEO)], 2.5),
            ([("K", KC), ("=\\frac{1}{2}", WH), ("m", MAS), ("(1+h^{\\prime 2})", GEO), ("\\dot{x}^2", VEL), ("\\approx\\frac{1}{2}", WH), ("m", MAS), ("\\dot{x}^2", VEL)], 1.75),
            ([(UPP, UPOT), ("=", WH), ("m", MAS), ("g", ACC), ("h^{\\prime\\prime}(x_0)", GEO)], 1.0),
            ([(W2, VEL), ("=", WH), ("m", MAS), ("g", ACC), ("h^{\\prime\\prime}(x_0)", GEO), ("/", WH), ("m", MAS), ("=", WH), ("g", ACC), ("h^{\\prime\\prime}(x_0)", GEO)], .25),
            ([("@CALHA DE RAIO R:", WH), ("h^{\\prime\\prime}(0)=1/R", GEO), ("\\Rightarrow", WH), (W2, VEL), ("=", WH), ("g", ACC), ("/R", GEO)], -.5),
            ([("R=0{,}50\\,\\mathrm{m}:", GEO), ("T", VEL), ("=2\\pi\\sqrt{0{,}50/9{,}8}=1{,}42\\,\\mathrm{s}", WH)], -1.25)], size=24)
salvar(fig, "11_B2-4_conta_arame.jpg")

CAMX, BXC, BYC = 9.1, -4.0, 1.0
# ════════ 12 B2-5 · a tigela de verdade (v2: tigela menor + lupa 2D do traço) ════════
fig, ax = tela("A TIGELA DE VERDADE")
tt = np.linspace(0, 2 * 1.419, 900); wx = 2 * np.pi / 1.419
tr = [[.10 * np.cos(wx * t_), .045 * np.cos(1.5 * wx * t_ + np.pi / 4)] for t_ in tt]
CAM_CIMA2 = {"pos": [CAMX, 38.0, 2.2], "alvo": [CAMX, 0, 0], "fov": 30}
tigela_obj(gelo=tr[-60], traco=tr, eixos=[["#F2A65E", "x"], ["#B8692E", "y"]], cam=CAM_CIMA2, x=0, eg=.04)
M(ax, BXC + 2.15, BYC - .1, [("x", X1)], size=22); M(ax, BXC, BYC + 1.55, [("y", X2)], size=22, ha="center")
# lupa 2D do fundo
cx, cy, sc = -4.15, -2.6, 17.0
ax.add_patch(Rectangle((cx - 2.9, cy - .98), 5.8, 1.96, fc="#0A1E28", ec=GEO, lw=1.6, zorder=4))
pc(ax, [cx - 2.8, cx + 2.8], [cy, cy], X1, lw=1.6, z=5); pc(ax, [cx, cx], [cy - .92, cy + .92], X2, lw=1.6, z=5)
M(ax, cx + 2.62, cy + .12, [("x", X1)], size=20); M(ax, cx + .1, cy + .78, [("y", X2)], size=20)
pc(ax, [cx + p[0] * sc for p in tr], [cy + p[1] * sc for p in tr], X, lw=2.6, z=6)
T(ax, cx + 3.05, cy + .1, "O FUNDO", DIM, size=18); T(ax, cx + 3.05, cy - .3, "DE PERTO", DIM, size=18)
pc(ax, [BXC - .45, cx - 2.9], [BYC - .2, cy + .98], GEO, lw=1.0, ls=(0, (3, 4)), alpha=.7); pc(ax, [BXC + .45, cx + 2.9], [BYC - .2, cy + .98], GEO, lw=1.0, ls=(0, (3, 4)), alpha=.7)
coluna(ax, [([("@DUAS CURVATURAS:", WH), ("1/R_x", GEO), ("@E", WH), ("1/R_y", GEO)], 2.5),
            ([("\\omega_x^2", VEL), ("=", WH), ("g", ACC), ("/R_x", GEO), ("\\quad", WH), ("\\omega_y^2", VEL), ("=", WH), ("g", ACC), ("/R_y", GEO)], 1.75),
            ([("R_x=0{,}50\\,\\mathrm{m}:", GEO), ("1{,}42\\,\\mathrm{s}", VEL), ("\\quad", WH), ("R_y=0{,}22\\,\\mathrm{m}:", GEO), ("0{,}95\\,\\mathrm{s}", VEL)], 1.0),
            ([("@RAZÃO 3 : 2 ⇒ LISSAJOUS", WH)], .25)], x=1.6, size=25)
salvar(fig, "12_B2-5_tigela_cima.jpg")

# ════════ 13 B3-1 · a receita pela energia ════════
fig, ax = tela("A RECEITA PELA ENERGIA")
o3d(t="mola2d", x0=-7.3, x1=-6.4, y=2.0, s=.42, ext=.5)
o3d(t="pendulo", x=-6.6, y=1.45, L=.85, th=20, r=.11, mat="bola", alpha=1, sup=True, fio=.012)
o3d(t="regua", x=-6.6, y=.1, th=15, L=.9, w=.09, furos=[])
o3d(t="torcao", x=-6.6, y=-1.45, R=.35, Lf=.7, th=25, s=1)
o3d(t="tuboU", x0=-6.95, x1=-6.25, yb=-2.55, top=-1.95, yl=-2.05, yr=-2.25, raio=.09)
res = [(("x", X), ("k/m", KM)), ((TH, ANG), ("g/L", ACC)), ((TH, ANG), ("mgd/I", MAS)), ((TH, ANG), ("\\kappa/I", KM)), (("z", X), ("2g/l", ACC))]
for (q_, r_), yy in zip(res, (2.0, 1.0, 0.0, -1.0, -2.0)):
    M(ax, -5.4, yy - .2, [q_, ("@→", WH), (W2, VEL), ("=", WH), r_], size=24)
coluna(ax, [([("E", WH), ("=\\frac{1}{2}", WH), ("M_{ef}", MAS), ("\\dot{q}^2", VEL), ("+", WH), ("U(q)", UPOT)], 2.5),
            ([(W2, VEL), ("=", WH), ("U^{\\prime\\prime}(q_0)", UPOT), ("/", WH), ("M_{ef}", MAS)], 1.75),
            ([("@MOLA VERTICAL:", WH), ("U", UPOT), ("=\\frac{1}{2}", WH), ("k", KM), ("y^2", X), ("-", WH), ("m", MAS), ("g", ACC), ("y", X)], 1.0),
            ([("dU/dy=0", UPOT), ("\\Rightarrow", WH), ("y_0", X), ("=", WH), ("mg/k", MAS), (";\\ ", WH), ("U^{\\prime\\prime}(y_0)", UPOT), ("=", WH), ("k", KM)], .25)], size=25)
moldura(ax, .45, 1.25, 4.6, 2.2)
o3d(t="barra", a=[-1.6, 2.9], b=[-.4, 2.9], r=.05, mat="acoesc")
o3d(t="helice", a=[-1.0, 2.85], b=[-1.0, .2], r=.16, n=9, fio=.022)
o3d(t="bloco", x=-1.0, y=-.15, w=.7, h=.7, mat="placa")
ax.add_patch(Rectangle((-1.35, -.5), .7, .7, fill=False, ec=MAS, lw=1.4, zorder=5))
pc(ax, [-1.9, -.1], [.9, .9], WH, lw=1.0, ls=(0, (4, 4)), alpha=.6); T(ax, -1.2, .52, "COMPRIMENTO NATURAL", DIM, size=16, bold=False, ha="right")
pc(ax, [-1.9, -.1], [-.15, -.15], X, lw=1.4, ls=(0, (4, 4))); M(ax, -2.0, -.27, [("y_0", X)], size=20, ha="right")
salvar(fig, "13_B3-1_receita.jpg")

# ════════ 14 B3-2 · o pêndulo pela energia (v2: pêndulo maior + ponto em U(θ)) ════════
fig, ax = tela("O PÊNDULO PELA ENERGIA")
px, py, Lp = -4.0, 3.1, 2.4
o3d(t="suporte", x=px, y=py, w=1.0)
o3d(t="pendulo", x=px, y=py, L=Lp, th=25, r=.24, mat="bola", alpha=1, sup=False, fio=.02)
bx, by = px + Lp * np.sin(np.radians(25)), py - Lp * np.cos(np.radians(25))
ax.add_patch(Circle((bx, by), .26, fill=False, ec=MAS, lw=1.4, zorder=4))
ax.plot([px, px], [py, py - Lp - .2], color=WH, lw=1.1, ls=(0, (4, 4)), alpha=.6)
ax.add_patch(Arc((px, py), 1.6, 1.6, theta1=-90, theta2=-65, color=ANG, lw=2)); M(ax, px + .26, py - 1.42, [(TH, ANG)], size=24, ha="center")
ox, oy = -4.0, -3.2
eixo2(ax, ox, oy, -3.4, 3.4, 0, 2.6, [(TH, ANG)], [("U", UPOT)])
th_ = np.linspace(-np.pi, np.pi, 400); pc(ax, ox + th_, oy + (1 - np.cos(th_)), UPOT, lw=3.6)
thp = np.linspace(-2.0, 2.0, 300); pc(ax, ox + thp, oy + thp ** 2 / 2, KM, lw=2.4, ls=(0, (5, 4)), z=5)
ax.fill_between(ox + thp, oy + (1 - np.cos(thp)), oy + thp ** 2 / 2, color=KM, alpha=.12, zorder=2)
t25 = np.radians(25); ax.add_patch(Circle((ox + t25, oy + 1 - np.cos(t25)), .11, color=UPOT, zorder=8)); pc(ax, [ox + t25] * 2, [oy, oy + 1 - np.cos(t25)], ANG, lw=1.4, ls=(0, (2, 3)))
t7 = np.radians(70); pc(ax, [ox + t7] * 2, [oy, oy + t7 ** 2 / 2], KM, lw=1.4, ls=(0, (2, 3))); ax.add_patch(Circle((ox + t7, oy + 1 - np.cos(t7)), .08, color=UPOT, zorder=7))
T(ax, ox + t7 + .15, oy + .4, "70°: 88 %", WH, size=20)
coluna(ax, [([("U(\\theta)", UPOT), ("=", WH), ("m", MAS), ("g", ACC), ("L", GEO), ("(1-\\cos", WH), (TH, ANG), (")", WH)], 2.5),
            ([("M_{ef}", MAS), ("=", WH), ("m", MAS), ("L^2", GEO)], 1.75),
            ([("U^{\\prime\\prime}(0)", UPOT), ("=", WH), ("m", MAS), ("g", ACC), ("L", GEO), ("\\cos 0=", WH), ("m", MAS), ("g", ACC), ("L", GEO)], 1.0),
            ([(W2, VEL), ("=", WH), ("mgL", MAS), ("/", WH), ("(mL^2)", MAS), ("=", WH), ("g", ACC), ("/", WH), ("L", GEO)], .25),
            ([("1-\\cos\\theta\\leq\\theta^2/2", ANG), ("@: U ABAIXO DA PARÁBOLA", WH)], -.5)], size=25)
salvar(fig, "14_B3-2_pendulo_energia.jpg")

# ════════ 15 B3-3 · o topo ════════
fig, ax = tela("O TOPO: CURVATURA NEGATIVA")
o3d(t="suporte", x=-4.0, y=.4, w=.9)
o3d(t="barra", a=[-4.0, .4], b=[-4.0 + 2 * np.sin(np.radians(170)), .4 - 2 * np.cos(np.radians(170))], r=.05, mat="aco")
o3d(t="esfera", x=-4.0 + 2 * np.sin(np.radians(170)), y=.4 - 2 * np.cos(np.radians(170)), r=.2, mat="bola")
ax.plot([-4, -4], [.4, 2.9], color=WH, lw=1.1, ls=(0, (4, 4)), alpha=.6)
ax.add_patch(Arc((-4, .4), 1.6, 1.6, theta1=90, theta2=100, color=ANG, lw=2)); M(ax, -4.55, 1.45, [("\\varphi", ANG)], size=20, ha="center")
T(ax, -3.2, .25, "HASTE RÍGIDA", GEO, size=15)
ox, oy = -4.0, -3.0
eixo2(ax, ox, oy, -3.4, 3.4, 0, 1.7, [(TH, ANG)], [("U", UPOT)])
th_ = np.linspace(-2 * np.pi, 2 * np.pi, 600); pc(ax, ox + th_ / 2, oy + .7 * (1 - np.cos(th_)), UPOT, lw=3.2)
for tk, lb in ((-np.pi, "-\\pi"), (np.pi, "\\pi")):
    ax.add_patch(Circle((ox + tk / 2, oy + 1.4), .09, color=WH, zorder=7)); M(ax, ox + tk / 2, oy - .45, [(lb, ANG)], size=18, ha="center")
coluna(ax, [([("\\theta=\\pi:", ANG), ("dU/d\\theta=0,\\ ", UPOT), ("U^{\\prime\\prime}(\\pi)", UPOT), ("=-", WH), ("mgL", MAS), ("<0", WH)], 2.5),
            ([("\\theta=\\pi+\\varphi:", ANG), ("\\ddot{\\varphi}", ANG), ("=+(", WH), ("g", ACC), ("/", WH), ("L", GEO), (")\\varphi", ANG)], 1.75),
            ([("\\varphi\\propto e^{\\sqrt{g/L}\\,t}", ANG)], 1.0),
            ([("L=1\\,\\mathrm{m}:", GEO), ("@×e A CADA 0,32 s", WH)], .25)], size=25)
salvar(fig, "15_B3-3_topo.jpg")

# ════════ 16 B3-4 · o pêndulo que dá a volta ════════
fig, ax = tela("O PÊNDULO QUE DÁ A VOLTA")
selo_em(ax, -4.0)
for i, (thg, lb) in enumerate(((40, "OSCILA · E₁"), (178, "NO TOPO · 2mgL"), (250, "GIRA · E₂"))):
    px = -6.2 + 2.2 * i; py = 1.4
    o3d(t="barra", a=[px, py], b=[px + 1.0 * np.sin(np.radians(thg)), py - 1.0 * np.cos(np.radians(thg))], r=.04, mat="aco")
    o3d(t="esfera", x=px + 1.0 * np.sin(np.radians(thg)), y=py - 1.0 * np.cos(np.radians(thg)), r=.15, mat="bola")
    o3d(t="esfera", x=px, y=py, r=.06, mat="acoesc")
    T(ax, px, -.05, lb, [WH, TURQ, WH][i], size=19, ha="center")
ax.add_patch(Arc((-1.8, 1.4), 2.4, 2.4, theta1=200, theta2=520, color=VEL, lw=1.6, ls=(0, (4, 3)), zorder=3))
ox, oy = -4.0, -3.0
eixo2(ax, ox, oy, -3.4, 3.4, 0, 2.2, [(TH, ANG)], [("U", UPOT)])
pc(ax, ox + th_ / 2, oy + .7 * (1 - np.cos(th_)), UPOT, lw=3.2)
for tk, lb in ((-np.pi, "-\\pi"), (np.pi, "\\pi")):
    M(ax, ox + tk / 2, oy - .45, [(lb, ANG)], size=18, ha="center")
T(ax, 4.0, -1.3, "HASTE RÍGIDA: GIRA SE E > 2mgL", GEO, size=20, ha="center")
for E_, c_, nm in ((.9, WH, "E_1"), (1.4, TURQ, "2mgL"), (1.9, WH, "E_2")):
    pc(ax, [ox - 3.3, ox + 3.3], [oy + E_] * 2, c_, lw=1.8); M(ax, ox + 3.45, oy + E_ - .1, [(nm, c_)], size=18)
a1 = np.arccos(1 - .9 / .7)
for s_ in (-1, 1):
    ax.add_patch(Circle((ox + s_ * a1 / 2, oy + .9), .08, color=X, zorder=7))
coluna(ax, [([("@NO TOPO:", WH), ("E_0=U(\\pi)=2mgL", UPOT)], 2.5), ([("E<2mgL", WH), ("@: OSCILA", WH)], 1.75), ([("E>2mgL", WH), ("@: DÁ A VOLTA", WH)], 1.0),
            ([("\\frac{1}{2}", WH), ("m", MAS), ("v^2", VEL), (">2", WH), ("mgL", MAS), ("\\Rightarrow", WH), ("v", VEL), (">\\sqrt{4gL}=6{,}26\\,\\mathrm{m/s}", WH)], .25),
            ([("E=2mgL", TURQ), ("@: PERÍODO → ∞", WH)], -.5)], size=25)
salvar(fig, "16_B3-4_da_volta.jpg")

# ════════ 17 B4-1 · Lennard-Jones ════════
LJ = lambda r: r ** -12 - 2 * r ** -6
fig, ax = tela("DOIS ÁTOMOS: O POÇO DE LENNARD-JONES")
o3d(t="helice", a=[-5.65, 2.2], b=[-3.85, 2.2], r=.1, n=8, fio=.014, mat="aco")
o3d(t="esfera", x=-6.0, y=2.2, r=.35, mat="bola"); o3d(t="esfera", x=-3.5, y=2.2, r=.35, mat="bola")
for xx in (-6.0, -3.5): ax.add_patch(Circle((xx, 2.2), .37, fill=False, ec=MAS, lw=1.4, zorder=4))
chave_h(ax, -6.0, -3.5, 2.75, X, lbl_parts=[("r", X)], size=20)
ox, oy = -7.0, .0; sx = 4.0; sy = 2.0   # r: 1 u = 0,25 R0, R0 em x = -3 → r = (x - ox)/4 ... origem r = 0 fora: usar r0 = 0,0
r_ = np.linspace(.86, 1.62, 400); xr = ox + r_ * sx; yr = oy + np.clip(LJ(r_), -2, .75) * sy
eixo2(ax, ox, oy, 0, 6.6, -2.3, 1.6, [("r", X)], [("U", UPOT)])
pc(ax, xr, yr, UPOT, lw=3.4)
pc(ax, [ox + sx] * 2, [oy, oy - 2], X, lw=1.2, ls=(0, (3, 3))); M(ax, ox + sx, oy + .2, [("R_0", X)], size=20, ha="center")
pc(ax, [ox, ox + sx], [oy - 2] * 2, UPOT, lw=1.2, ls=(0, (3, 3))); M(ax, ox - .1, oy - 2.12, [("-U_0", UPOT)], size=19, ha="right")
coluna(ax, [([("U(r)", UPOT), ("=", WH), ("U_0", UPOT), ("[(", WH), ("R_0/r", X), (")^{12}-2(", WH), ("R_0/r", X), (")^{6}]", WH)], 2.5),
            ([("(R_0/r)^{12}", X), ("@: REPULSÃO DE PERTO", WH)], 1.75), ([("-2(R_0/r)^{6}", X), ("@: ATRAÇÃO DE LONGE", WH)], 1.0),
            ([("U(R_0)", UPOT), ("=-", WH), ("U_0", UPOT), ("@(FUNDO);", WH), ("U(\\infty)=0", UPOT)], .25)], size=25)
salvar(fig, "17_B4-1_lennard_jones.jpg")

# ════════ 18 B4-2 · a curvatura do fundo ════════
fig, ax = tela("A CURVATURA DO FUNDO")
eixo2(ax, ox, oy, 0, 6.6, -2.3, 1.6, [("r", X)], [("U", UPOT)])
pc(ax, xr, yr, UPOT, lw=3.4)
rp = np.linspace(.9, 1.12, 200); pc(ax, ox + rp * sx, oy + (-1 + 36 * (rp - 1) ** 2) * sy, KM, lw=2.2, ls=(0, (5, 4)), z=5)
coluna(ax, [([("U^{\\prime}", UPOT), ("=", WH), ("U_0", UPOT), ("(-12R_0^{12}/r^{13}+12R_0^{6}/r^{7})", X)], 2.5),
            ([("U^{\\prime}(R_0)", UPOT), ("=", WH), ("U_0", UPOT), ("(-12+12)/R_0=0", WH), ("@✓ FUNDO", TURQ)], 1.75),
            ([(UPP, UPOT), ("=", WH), ("U_0", UPOT), ("(156R_0^{12}/r^{14}-84R_0^{6}/r^{8})", X)], 1.0),
            ([("U^{\\prime\\prime}(R_0)", UPOT), ("=(156-84)", WH), ("U_0", UPOT), ("/", WH), ("R_0^2", X), ("=72", WH), ("U_0", UPOT), ("/", WH), ("R_0^2", X)], .25),
            ([("k_{ef}", KM), ("=72", WH), ("U_0", UPOT), ("/", WH), ("R_0^2", X)], -.5)], size=24)
moldura(ax, .45, -1.0, 3.7, -.05)
salvar(fig, "18_B4-2_curvatura_LJ.jpg")

# ════════ 19 B4-3 · massa reduzida ════════
fig, ax = tela("OS DOIS SE MEXEM: MASSA REDUZIDA")
selo_em(ax, -4.0)
o3d(t="helice", a=[-5.55, 1.0], b=[-2.85, 1.0], r=.1, n=8, fio=.014)
o3d(t="esfera", x=-6.0, y=1.0, r=.45, mat="bola"); o3d(t="esfera", x=-2.6, y=1.0, r=.25, mat="bola")
ax.add_patch(Circle((-6.0, 1.0), .47, fill=False, ec=MAS, lw=1.4, zorder=4)); ax.add_patch(Circle((-2.6, 1.0), .27, fill=False, ec=MAS, lw=1.4, zorder=4))
M(ax, -6.0, 1.75, [("m_1", MAS)], size=20, ha="center"); M(ax, -2.6, 1.55, [("m_2", MAS)], size=20, ha="center")
T(ax, -4.6, 1.0, "⊕", WH, size=22, ha="center"); T(ax, -4.6, .45, "CM PARADO", DIM, size=13, ha="center")
seta(ax, -6.0, .35, -.3, 0, X, lw=2.2, hw=.16, hl=.3); seta(ax, -2.6, .55, .55, 0, X, lw=2.2, hw=.16, hl=.3)
o3d(t="bloco", x=-7.0, y=-1.5, w=.16, h=1.1, mat="acoesc")
o3d(t="helice", a=[-6.92, -1.5], b=[-4.85, -1.5], r=.1, n=8, fio=.014)
o3d(t="esfera", x=-4.6, y=-1.5, r=.27, mat="bola"); ax.add_patch(Circle((-4.6, -1.5), .29, fill=False, ec=MAS, lw=1.4, zorder=4))
M(ax, -4.6, -2.2, [("\\mu", MAS)], size=22, ha="center")
coluna(ax, [([("m_1", MAS), ("\\ddot{x}_1", ACC), ("=+", WH), ("k", KM), ("X", X), ("\\qquad", WH), ("m_2", MAS), ("\\ddot{x}_2", ACC), ("=-", WH), ("k", KM), ("X", X)], 2.5),
            ([("\\ddot{X}", ACC), ("=", WH), ("\\ddot{x}_2-\\ddot{x}_1", ACC), ("=-", WH), ("k", KM), ("X", X), ("(1/m_1+1/m_2)", MAS)], 1.75),
            ([("\\mu", MAS), ("\\ddot{X}", ACC), ("=-", WH), ("k", KM), ("X", X), (",\\quad", WH), ("\\mu=m_1m_2/(m_1+m_2)", MAS)], 1.0),
            ([("@MASSAS IGUAIS:", WH), ("\\mu=m/2", MAS)], .25), ([("m_2\\gg m_1", MAS), ("@(PAREDE):", WH), ("\\mu\\to m_1", MAS)], -.5)], size=24)
salvar(fig, "19_B4-3_massa_reduzida.jpg")

# ════════ 20 B4-4 · números ════════
fig, ax = tela("NÚMEROS: ARGÔNIO E MONÓXIDO DE CARBONO")
o3d(t="helice", a=[-5.27, 1.8], b=[-4.3, 1.8], r=.08, n=6, fio=.014)
o3d(t="esfera", x=-5.55, y=1.8, r=.28, mat="bola"); o3d(t="esfera", x=-4.0, y=1.8, r=.30, mat="bola")
T(ax, -5.55, 1.2, "C", GEO, size=18, ha="center"); T(ax, -4.0, 1.2, "O", GEO, size=18, ha="center")
ax.add_patch(FancyBboxPatch((-7.0, -2.4), 4.4, 1.9, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=GEO, lw=1.4, zorder=4))
T(ax, -6.75, -.8, "CO", GEO, size=16, z=6)
M(ax, -6.75, -1.35, [("U_0\\approx1{,}6\\cdot10^{-18}\\,\\mathrm{J}", UPOT), ("\\quad", WH), ("R_0\\approx1{,}1\\cdot10^{-10}\\,\\mathrm{m}", X)], size=19, z=6)
M(ax, -6.75, -1.95, [("\\mu=6{,}86\\,\\mathrm{u}", MAS)], size=19, z=6)
# régua do espectro: λ cresce para a direita, x = −7 + 4,5·log10(λ/0,4 μm)
lx = lambda lam_um: -7 + 4.5 * np.log10(lam_um / .4)
cores = ("#8F5BFF", "#4F7BFF", "#3FE08B", "#FFE14D", "#FF9A3D", "#FF4D4D")
x0v, x1v = lx(.4), lx(.75)
for i, c_ in enumerate(cores): ax.add_patch(Rectangle((x0v + i * (x1v - x0v) / 6, -3.35), (x1v - x0v) / 6, .25, color=c_, zorder=3))
ax.add_patch(Rectangle((x1v, -3.35), 7.5 - x1v, .25, color=LIMA, alpha=.55, zorder=3))
T(ax, (x0v + x1v) / 2, -2.85, "VISÍVEL", WH, size=13, ha="center"); T(ax, 1.5, -2.85, "INFRAVERMELHO →", LIMA, size=13, ha="center")
for lam, lb in ((2.0, "CO ~ 2 μm"), (4.7, "MEDIDO 4,7 μm"), (380, "Ar₂ ~ 0,4 mm")):
    xx = lx(lam); pc(ax, [xx, xx], [-3.4, -3.05], WH, lw=1.6); T(ax, xx, -2.85, lb, WH, size=13, ha="center")
coluna(ax, [([("k", KM), ("=72\\cdot1{,}68\\cdot10^{-21}/(3{,}82\\cdot10^{-10})^2=0{,}829\\,\\mathrm{N/m}", WH)], 2.5),
            ([("\\mu", MAS), ("=m/2=3{,}32\\cdot10^{-26}\\,\\mathrm{kg}", WH)], 1.75),
            ([("f", VEL), ("=\\frac{1}{2\\pi}\\sqrt{k/\\mu}=7{,}96\\cdot10^{11}\\,\\mathrm{Hz}", WH)], 1.0),
            ([("@CO:", WH), ("k", KM), ("\\approx9{,}5\\cdot10^{3}\\,\\mathrm{N/m}", WH), (",\\ ", WH), ("f", VEL), ("\\approx1{,}4\\cdot10^{14}\\,\\mathrm{Hz}", WH)], .25),
            ([("\\lambda", LIMA), ("=c/f\\approx2\\,\\mu\\mathrm{m}", WH), ("@: INFRAVERMELHO", LIMA)], -.5)], size=23)
salvar(fig, "20_B4-4_numeros.jpg")

# ════════ 21 B5-1 · o vale torto ════════
fig, ax = tela("O VALE TORTO: DILATAÇÃO TÉRMICA")
selo_em(ax, -4.0)
ox, oy = -7.0, -2.6; sxr, syu = 20.0, 4.5          # r: 1 u = 0,05 R0 a partir de 0,92 R0; U: 1 u = 0,222 U0 a partir de −U0
rr = np.linspace(.925, 1.24, 500)
eixo2(ax, ox, oy, 0, 6.6, 0, 5.0, [("r", X)], [("U", UPOT)])
pc(ax, ox + (rr - .92) * sxr, oy + (LJ(rr) + 1) * syu, UPOT, lw=3.4)
rp = np.linspace(.93, 1.07, 200); pc(ax, ox + (rp - .92) * sxr, oy + 36 * (rp - 1) ** 2 * syu, KM, lw=2.0, ls=(0, (5, 4)), z=5)
pts = []
for Ef in (-.99, -.9, -.7):
    a = brentq(lambda r: LJ(r) - Ef, .8, 1); b = brentq(lambda r: LJ(r) - Ef, 1, 3)
    from scipy.integrate import quad
    dt = lambda r: 1 / np.sqrt(2 * (Ef - LJ(r))); Tq = quad(dt, a, b, limit=300)[0]; rm = quad(lambda r: r * dt(r), a, b, limit=300)[0] / Tq
    yE = oy + (Ef + 1) * syu; pc(ax, [ox + (a - .92) * sxr, ox + (min(b, 1.24) - .92) * sxr], [yE, yE], WH, lw=1.6)
    for xx in (a, b):
        if xx < 1.24: ax.add_patch(Circle((ox + (xx - .92) * sxr, yE), .07, color=X, zorder=7))
    ax.add_patch(Circle((ox + (rm - .92) * sxr, yE), .11, color=X, zorder=8)); pts.append((ox + (rm - .92) * sxr, yE))
pc(ax, [p[0] for p in pts], [p[1] for p in pts], X, lw=1.4)
pc(ax, [ox + .08 * sxr] * 2, [oy, oy + 4.6], X, lw=1.0, ls=(0, (3, 3)), alpha=.6); M(ax, ox + .08 * sxr, oy - .45, [("R_0", X)], size=18, ha="center")
coluna(ax, [([("U\\approx-", WH), ("U_0", UPOT), ("+36", WH), ("U_0", UPOT), ("x^2/R_0^2", X), ("-252", WH), ("U_0", UPOT), ("x^3/R_0^3", X)], 2.5),
            ([("x=r-R_0", GEO)], 2.0), ([("@CÚBICO < 0: ESTICAR É MAIS FÁCIL", WH)], 1.3), ([("@MAIS ENERGIA ⇒", WH), ("\\langle r\\rangle", X), ("@MAIOR", WH)], .55),
            ([("\\langle r\\rangle:\\ 1{,}0015\\,R_0\\to1{,}016\\,R_0\\to1{,}054\\,R_0", X)], -.2), ([("@⇒ DILATAÇÃO TÉRMICA", WH)], -.95)], x=1.6, size=23)
salvar(fig, "21_B5-1_vale_torto.jpg")

# ════════ 22 B5-2 · o vale achatado ════════
fig, ax = tela("O VALE ACHATADO")
o3d(t="bloco", x=-7.0, y=1.2, w=.16, h=1.2, mat="acoesc"); o3d(t="bloco", x=-1.0, y=1.2, w=.16, h=1.2, mat="acoesc")
yb_ = .8
o3d(t="helice", a=[-6.92, 1.2], b=[-4.0, 1.2 + yb_], r=.1, n=9, fio=.014); o3d(t="helice", a=[-1.08, 1.2], b=[-4.0, 1.2 + yb_], r=.1, n=9, fio=.014)
o3d(t="esfera", x=-4.0, y=1.2 + yb_, r=.25, mat="bola"); ax.add_patch(Circle((-4.0, 1.2 + yb_), .27, fill=False, ec=MAS, lw=1.4, zorder=4))
pc(ax, [-7, -1], [1.2, 1.2], WH, lw=1.0, ls=(0, (4, 4)), alpha=.5)
chave_v(ax, -3.5, 1.2, 1.2 + yb_, X, [("y", X)], size=20, lado=1); chave_h(ax, -6.92, -4.0, .75, GEO, lbl_parts=[("a", GEO)], cima=False, size=19)
ox, oy = -4.0, -3.0
eixo2(ax, ox, oy, -2.4, 2.4, 0, 2.2, [("y", X)], [("U", UPOT)])
yy_ = np.linspace(-2.2, 2.2, 300); pc(ax, ox + yy_, oy + .085 * yy_ ** 4, UPOT, lw=3.4); pc(ax, ox + yy_, oy + .4 * yy_ ** 2, KM, lw=1.8, ls=(0, (5, 4)), alpha=.7)
coluna(ax, [([("U", UPOT), ("=", WH), ("k", KM), ("(\\sqrt{a^2+y^2}-a)^2", GEO)], 2.5),
            ([("\\approx", WH), ("k", KM), ("y^4/(4a^2);\\quad", X), ("U^{\\prime\\prime}(0)=0", UPOT)], 1.75),
            ([("F\\propto -y^3", FC), ("@: NÃO É MHS (T ∝ 1/A)", WH)], 1.0),
            ([("@PRÉ-ESTICADAS:", WH), ("U^{\\prime\\prime}(0)", UPOT), ("=2", WH), ("k", KM), ("(1-l_0/a)>0", GEO)], .25)], size=25)
salvar(fig, "22_B5-2_vale_achatado.jpg")

# ════════ 23 B5-3 · microscópio de força atômica ════════
fig, ax = tela("MEDIR A CURVATURA: MICROSCÓPIO DE FORÇA ATÔMICA")
o3d(t="bloco", x=-6.8, y=1.0, w=.8, h=.6, mat="acoesc")
o3d(t="bloco", x=-4.75, y=1.0, w=3.3, h=.08, d=.4, mat="regua")
o3d(t="cone", x=-3.2, y=.72, r=.14, h=.5)
for i in range(13): o3d(t="esfera", x=-6.8 + .45 * i, y=-.15 - .05 * np.sin(i * 1.3), r=.2, mat="bola")
seta(ax, -2.75, .8, 0, .4, X, lw=2, hw=.14, hl=.25); seta(ax, -2.75, .8, 0, -.4, X, lw=2, hw=.14, hl=.25)
ox, oy = -4.0, -2.9
eixo2(ax, ox, oy, -2.4, 2.4, 0, 1.9, [("y", X)], [("U", UPOT)])
yy_ = np.linspace(-1.9, 1.9, 300); pc(ax, ox + yy_, oy + .45 * yy_ ** 2, KM, lw=2.2, ls=(0, (5, 4))); pc(ax, ox + yy_, oy + .37 * yy_ ** 2, WH, lw=3.0)
T(ax, -1.4, -1.4, "HASTE", KM, size=14); T(ax, -1.4, -1.85, "HASTE + SUPERFÍCIE", WH, size=14)
T(ax, -1.5, 2.4, "100 000 Hz → 99 750 Hz", VEL, size=20, ha="center")
coluna(ax, [([("k_{ef}", KM), ("=", WH), ("k", KM), ("-", WH), ("k_{sup}", KM)], 2.5),
            ([("f", VEL), ("=", WH), ("f_0", VEL), ("\\sqrt{1-k_{sup}/k}", KM)], 1.75),
            ([("k=1000\\,\\mathrm{N/m},\\ k_{sup}=5\\,\\mathrm{N/m}", KM), ("@: −0,25 % (−250 Hz)", WH)], 1.0)], x=1.0, size=25)
salvar(fig, "23_B5-3_afm.jpg")

# ════════ 24 S1 · síntese ════════
fig, ax = tela("SÍNTESE")
for cx, tipo, nm in ((-5.0, 1, "VALE"), (0.0, -1, "TOPO"), (5.0, 0, "ACHATADO")):
    u = np.linspace(-1.5, 1.5, 200)
    yy = .5 * tipo * u ** 2 if tipo else .12 * u ** 4
    pc(ax, cx + u, 1.0 + yy - (0 if tipo >= 0 else -.0), UPOT, lw=3.2)
    bolinha(ax, cx + (.0 if tipo != -1 else .35), 1.0 + (.17 if tipo != -1 else -.5 * .35 ** 2 + .17))
    T(ax, cx, 2.6, nm, GEO, size=17, ha="center")
M(ax, 0, -.85, [("k_{ef}", KM), ("=", WH), ("U^{\\prime\\prime}(x_0)", UPOT)], size=32, ha="center")
M(ax, 0, -1.62, [(W2, VEL), ("=", WH), ("U^{\\prime\\prime}(q_0)", UPOT), ("/", WH), ("M_{ef}", MAS)], size=32, ha="center")
M(ax, 0, -2.4, [(UPP, UPOT), (">0", WH), ("@: OSCILA   ·", WH), (UPP, UPOT), ("<0", WH), ("@: FOGE   ·", WH), (UPP, UPOT), ("=0", WH), ("@: NÃO É MHS", WH)], size=24, ha="center")
salvar(fig, "24_S1_sintese.jpg")

# ════════ 25 S2 · gancho: e se rolar? ════════
fig, ax = tela(None)
T(ax, 0, 2.6, "E SE A BOLINHA ROLAR EM VEZ DE DESLIZAR?", WH, size=30, ha="center")
for cx, rola in ((-3.5, False), (3.5, True)):
    o3d(t="calha", cx=cx, cy=1.5, R=2.0, a0=-60, a1=60, esp=.06)
    a = np.radians(-22 if rola else -30); bx, by = cx + 1.8 * np.sin(a), 1.5 - 1.8 * np.cos(a)
    if rola: o3d(t="bolarola", x=bx, y=by, r=.17, giro=1.1)
    else: o3d(t="conta", x=bx, y=by, r=.17)
    T(ax, cx, -1.0, "ROLA" if rola else "DESLIZA", GEO, size=17, ha="center")
ax.add_patch(FancyBboxPatch((-3.0, -3.1), 6.0, .95, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=TURQ, lw=1.6))
T(ax, 0, -2.4, "PRÓXIMO VÍDEO", TURQ, size=13, ha="center"); T(ax, 0, -2.8, "EXERCÍCIOS DO MÓDULO", WH, size=19, ha="center")
salvar(fig, "25_S2_gancho_rolar.jpg")

# ═══ FIM DOS QUADROS ═══
# ── camada Three.js: renderiza o que faltou e refaz ──
if FALTA:
    if TRES_RUN != TRES:
        for f_ in ("cena.html", "render3d.js"):
            shutil.copy(TRES / f_, TRES_RUN / f_)
    r_ = subprocess.run(["node", "render3d.js", str(OUT / "three_specs"), str(OUT / "three_png"), *FALTA], cwd=TRES_RUN, capture_output=True, text=True)
    if r_.returncode:
        print(r_.stdout[-2000:], r_.stderr[-2000:]); sys.exit(1)
    os.execv(sys.executable, [sys.executable, *sys.argv])

# ── folha de contato ──
fs = sorted(p for p in OUT.glob("[0-9][0-9]_*.jpg") if not p.name.startswith("00_"))
if fs and not SO:
    th_w, th_h = 640, 360; cols = 4; rows = (len(fs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * th_w, rows * th_h), (5, 18, 26))
    for i, f in enumerate(fs):
        im = Image.open(f).resize((th_w, th_h)); sheet.paste(im, ((i % cols) * th_w, (i // cols) * th_h))
    sheet.save(OUT / "00_folha_contato_v2.jpg", quality=90); print("ok folha")
