"""Helpers dos quadros-alvo do EP. 11 (herdados do EP. 08, base22.py). Unidades do Manim: 1 u = 120 px, origem no centro.
Gráficos, setas, rótulos e contas aqui; o Wilberforce do B4-3 é a única cena Three.js (aqui um mock 2D).
"""
import sys, os, json, shutil, subprocess, re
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
TOPO = "OSCILAÇÕES E ONDAS · BATIMENTO COMO TROCA DE ENERGIA"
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




# ════════════════ helpers da bancada acoplada (geometria do EP. 10) ════════════════
W1n = 4.0; W2n = float(np.sqrt(20)); WB = (W1n + W2n) / 2; DW = W2n - W1n; AA = 0.06; UCM = 1 / 12   # 1 u = 12 cm
POT = "#35D9FF"; HEAT = "#FF5A36"
mm, kk, kap = 0.5, 8.0, 1.0
Etot = 0.5 * (kk + kap) * AA ** 2


def xs(t):
    return AA * np.cos(DW * t / 2) * np.cos(WB * t), AA * np.sin(DW * t / 2) * np.sin(WB * t)


def vs(t):
    v1 = -AA * (DW / 2 * np.sin(DW * t / 2) * np.cos(WB * t) + WB * np.cos(DW * t / 2) * np.sin(WB * t))
    v2 = AA * (DW / 2 * np.cos(DW * t / 2) * np.sin(WB * t) + WB * np.sin(DW * t / 2) * np.cos(WB * t))
    return v1, v2


def ens(t):
    (x1, x2), (v1, v2) = xs(t), vs(t)
    return (0.5 * mm * v1 ** 2 + 0.5 * (kk + kap) * x1 ** 2) / Etot, (0.5 * mm * v2 ** 2 + 0.5 * (kk + kap) * x2 ** 2) / Etot


def mola_h(ax, x0, x1, y, n=9, amp=.13, cor=STEEL, lw=2.4, z=3):
    t = np.linspace(0, 1, 2 * n + 3)
    off = np.r_[0, [amp * (-1) ** i for i in range(2 * n + 1)], 0]
    ax.plot(x0 + (x1 - x0) * t, y + off, color=cor, lw=lw, solid_joinstyle="round", zorder=z)


def dupla(ax, piso, d1=0.0, d2=0.0, ox=0.0, s=1.0, meio="fraca", rot=True, num=True, m2=1.0, eqs=True, alpha=1.0, mlbl=("m", "m"), kw=None):
    """Bancada parede–k–m–κ–m–k–parede. Coordenadas do EP. 10 (paredes em −7 e 0, blocos em −5 e −2), escaladas por s
    a partir de ox (x_tela = ox + s·X). d1, d2 em u da bancada (6 cm = 0,5 u)."""
    P = lambda X: ox + s * X
    b = .8 * s; b2 = b * (m2 ** (1 / 3)); h = 1.5 * s
    for xw, sg in ((-7, -1), (0, 1)):
        ax.add_patch(Rectangle((P(xw) + (0 if sg > 0 else -.3 * s), piso), .3 * s, h, color=STEEL, zorder=3, alpha=alpha))
    ax.plot([P(-7), P(0)], [piso, piso], color=STEEL, lw=2.2 * s ** .5, zorder=3, alpha=alpha)
    c1 = P(-5 + d1); c2 = P(-2 + d2); yc = piso + b / 2
    mola_h(ax, P(-7), c1 - b / 2, yc, amp=.13 * s, lw=2.4 * s ** .5)
    if meio:
        fr = meio == "fraca"
        mola_h(ax, c1 + b / 2, c2 - b2 / 2, yc, n=16 if fr else 9, amp=(.10 if fr else .14) * s,
               cor=KM if fr else STEEL, lw=(kw if kw else (1.5 if fr else 2.6)) * s ** .5)
    mola_h(ax, c2 + b2 / 2, P(0), yc, amp=.13 * s, lw=2.4 * s ** .5)
    for (c, bb, lab, ec), ml in zip(((c1, b, "1", X1), (c2, b2, "2", X2)), mlbl):
        ax.add_patch(FancyBboxPatch((c - bb / 2, piso), bb, bb, boxstyle="round,pad=0,rounding_size=.05", fc=BLOCO, ec=MAS,
                                    lw=2.2 * s ** .5 * (1.4 if bb > b * 1.01 else 1), zorder=4, alpha=alpha))
        if rot:
            M(ax, c, piso + bb / 2 - .1 * s, [(ml, MAS)], size=22 * s ** .6, ha="center")
        if num:
            T(ax, c, piso - .22 * s, lab, ec, size=13 * s ** .6, ha="center")
    if eqs:
        for xe in (-5, -2):
            ax.plot([P(xe)] * 2, [piso - .1, piso + b + .25 * s], color=WH, lw=1.0, ls=(0, (4, 4)), alpha=.55, zorder=2)
    if rot and s >= .8:
        M(ax, (P(-7) + c1 - b / 2) / 2, yc + .32 * s, [("k", KM)], size=20 * s ** .6, ha="center")
        M(ax, (c1 + c2) / 2, yc + .3 * s, [("\\kappa", KM)], size=22 * s ** .6, ha="center")
        M(ax, (c2 + P(0)) / 2, yc + .32 * s, [("k", KM)], size=20 * s ** .6, ha="center")
    return c1, c2


def barras(ax, piso, f1, f2, ox=0.0, s=1.0, lbl=True):
    """barras de energia acima dos blocos: miolo branco, borda na cor do bloco; f = fração de E."""
    for X_, f, ec, nm in ((-5, f1, X1, "E_1"), (-2, f2, X2, "E_2")):
        x = ox + s * X_; y0 = piso + 1.05 * s; H = 1.15 * s; w = .34 * s
        ax.add_patch(Rectangle((x - w / 2, y0), w, H, fill=False, ec=ec, lw=1.6, zorder=5))
        ax.add_patch(Rectangle((x - w / 2 + .03, y0 + .03), w - .06, max(0, (H - .06) * f), color=WH, alpha=.9, zorder=5))
        if lbl:
            M(ax, x + w / 2 + .12, y0 + H - .25 * s, [(nm, WH)], size=18 * max(s, .8) ** .6)


def col(ax, i, parts, size=28, x=COLX):
    return M(ax, x, LIN[i] - .1, parts, size=size)


def env_painel(ax, oy, cor, tmax, fenv, fx, sx=.5, sy=.75 / .06, lbl=None, L=7.0, h=1.0):
    """painel x(t): origem (−7, oy), 1 u = 2 s, 6 cm = 0,75 u."""
    eixos(ax, -7, oy, L, h=h, rot="t", roty=lbl)
    t = np.linspace(0, tmax, 1500)
    ax.plot(-7 + t * sx, oy + fenv(t) * sy, color=cor, lw=1.2, ls=(0, (5, 4)), alpha=.8, zorder=4)
    ax.plot(-7 + t * sx, oy - fenv(t) * sy, color=cor, lw=1.2, ls=(0, (5, 4)), alpha=.8, zorder=4)
    ax.plot(-7 + t * sx, oy + fx(t) * sy, color=cor, lw=2.6, zorder=5, solid_capstyle="round")


# ── v2: cor por grandeza dentro de uma fórmula (só ω, ω̄, Δω, ω₁, ω₂ em violeta; resto na cor base) ──
_VIO = re.compile(r"(\\bar\{\\omega\}|\\Delta\\omega |\\omega_[12]|\\omega)((?:\^2)?)")


def W(tex, base=None):
    base = base or WH; out = []; i = 0
    for mt in _VIO.finditer(tex):
        if mt.start() > i: out.append((tex[i:mt.start()], base))
        out.append((mt.group(0), VEL)); i = mt.end()
    if i < len(tex): out.append((tex[i:], base))
    return out


def diapasao(ax, x, y, h=.7, cor=None, z=7):
    """diapasão de pé: haste embaixo, garfo aberto para cima."""
    cor = cor or GEO
    ax.plot([x - .12, x - .12, x + .12, x + .12], [y + h, y + .25, y + .25, y + h], color=cor, lw=2.2, zorder=z, solid_joinstyle="round")
    ax.plot([x, x], [y, y + .25], color=cor, lw=2.6, zorder=z)
