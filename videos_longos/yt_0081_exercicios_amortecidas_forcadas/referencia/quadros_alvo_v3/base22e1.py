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
TOPO = "OSCILAÇÕES E ONDAS · EXERCÍCIOS DO MÓDULO: OSCILAÇÕES AMORTECIDAS E FORÇADAS"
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


# ════════════════ helpers do 2.1-E1 ════════════════
import re
KC = "#35D9FF"; UU = "#EA63FF"; WOOD = "#C9A27A"
COR = {"X": X, "X1": X1, "X2": X2, "V": VEL, "A": ACC, "F": FC, "K": KM, "M": MAS, "P": ANG, "KC": KC, "U": UU, "G": GEO, "W": WH, "T": TURQ, "D": DIM}
UNI = re.compile(r"\\,((?:rad|kg|cm|Hz|N|m|s|J|g|u|C)(?:/(?:rad|kg|cm|Hz|N|m|s|J|g|u|C))?(?:\^\{?-?\d\}?)?)(?![A-Za-z])")
ESP = lambda t: UNI.sub(lambda m: "\\,\\mathrm{" + m.group(1) + "}", re.sub(r"(?<!\\) ", r"\\ ", t).replace("°", "^{\\circ}"))
TOK = re.compile(r"«(\w+)\|(.*?)»|‹(?:(\w+)\|)?(.*?)›")
LARG = []


def L(s):
    """«C|tex» = math colorido; ‹TEXTO› ou ‹C|TEXTO› = palavra; o resto = math branco (espaço vira '\\ ')."""
    while True:                                   # raiz que atravessa cores: vira o radical desenhado à mão do M()
        j = s.find("\\sqrt{"); k = j
        if j < 0: break
        dep, k = 0, j + 5
        for k in range(j + 5, len(s)):
            dep += (s[k] == "{") - (s[k] == "}")
            if dep == 0: break
        inner = s[j + 6:k]
        if "«" not in inner and "‹" not in inner:
            s = s[:j] + "\\SQRT{" + inner + "}" + s[k + 1:]; continue
        s = s[:j] + "⟦" + inner + "⟧" + s[k + 1:]
    s = s.replace("\\SQRT{", "\\sqrt{")
    parts, i = [], 0
    for m in TOK.finditer(s):
        if m.start() > i:
            parts.append((ESP(s[i:m.start()]), WH))
        if m.group(1):
            parts.append((ESP(m.group(2)), COR[m.group(1)]))
        else:
            parts.append(("@" + m.group(4), COR[m.group(3)] if m.group(3) else WH))
        i = m.end()
    if i < len(s):
        parts.append((ESP(s[i:]), WH))
    out = []
    for tex, c in parts:
        if tex.startswith("@") or ("⟦" not in tex and "⟧" not in tex):
            out.append((tex, c)); continue
        for piece in re.split(r"([⟦⟧])", tex):
            if piece == "⟦": out.append(("<R", WH))
            elif piece == "⟧": out.append(("R>", WH))
            elif piece: out.append((piece, c))
    return [p for p in out if p[0] not in ("", "\\ ")]


def col(ax, linhas, size=24, nome=""):
    """linhas na ordem dos y do padrão; prefixo '#' = moldura; '✓ ' turquesa; '⚠ ' âmbar."""
    for s, y in zip(linhas, LIN):
        mold = s.startswith("#"); s = s.lstrip("#")
        x0 = COLX
        if s.startswith("✓ ") or s.startswith("⚠ "):
            T(ax, x0 + .12, y, s[0], TURQ if s[0] == "✓" else ANG, size=size * .85, ha="center"); s = s[2:]; x0 += .42
        _, w = M(ax, x0, y - .12, L(s), size=size)
        if x0 + w > 7.6:
            LARG.append((nome, round(y, 2), round(x0 + w, 2)))
        if mold:
            moldura(ax, x0 - .14, y - .33, x0 + w + .14, y + .36)


def topo(cena, nivel=None):
    fig, ax = tela(cena)
    if nivel:
        r = fig.canvas.get_renderer(); t = [t for t in ax.texts if t.get_text() == cena][0]
        bb = t.get_window_extent(r); x1 = ax.transData.inverted().transform([[bb.x1, 0]])[0][0]
        selo(ax, x1 + 1.35, 3.75, nivel, GEO if nivel == "ENSINO MÉDIO" else TURQ, size=13)
    return fig, ax


def dados(ax, linhas, y1=-2.55, y0=-3.55):
    ax.add_patch(FancyBboxPatch((-7.2, y0), 6.6, y1 - y0, boxstyle="round,pad=0,rounding_size=.08", fc=PANEL, ec=GEO, lw=1.0, alpha=.85, zorder=6))
    T(ax, -7.02, y1 - .17, "DADOS", DIM, size=10, z=7)
    n = len(linhas)
    for i, s in enumerate(linhas):
        M(ax, -6.95, (y1 - .62 if n == 1 else y1 - .5 - .4 * i), L(s), size=17 if n == 1 else 16, z=7)


def banc3d(piso, parede, xb, s=.7, alt=None, xfim=None, mat="placa"):
    """bancada Three.js: parede, piso, mola helicoidal azul-gelo e bloco de lado s cujo centro está em xb."""
    alt = alt or s * 1.9; xfim = xfim if xfim is not None else xb + 2.6
    o3d(t="bloco", x=parede - .09, y=piso + alt / 2, w=.18, h=alt, d=1.0)
    o3d(t="bloco", x=(parede + xfim) / 2, y=piso - .05, w=xfim - parede, h=.1, d=1.0)
    o3d(t="helice", a=[parede, piso + s / 2], b=[xb - s / 2, piso + s / 2], r=.15 * s / .7 + .02, n=9)
    o3d(t="bloco", x=xb, y=piso + s / 2, w=s, h=s, d=s * .9, mat=mat)
    ax_ = plt.gca()


def borda(ax, x, y, w, h, cor=MAS, lw=1.6, ls="-", alpha=1):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=.04", fill=False, ec=cor, lw=lw, ls=ls, alpha=alpha, zorder=4))


def tracej(ax, xs, ys, cor=WH, lw=1.2, alpha=.75, z=3):
    ax.plot(xs, ys, color=cor, lw=lw, ls=(0, (4, 4)), alpha=alpha, zorder=z)


def circref(ax, cx, cy, R, ang, cor=X, arco=True, ref=0, lbl=None, z=4, lw=3.0, arc_r=.45, ponta=True):
    """círculo de referência: ponteiro em ang (graus, anti-horário a partir de ref)."""
    ax.add_patch(Circle((cx, cy), R, fill=False, ec=GEO, lw=1.2, alpha=.8, zorder=3))
    a = np.radians(ref + ang); px, py = cx + R * np.cos(a), cy + R * np.sin(a)
    seta(ax, cx, cy, px - cx, py - cy, cor, lw=lw, hw=.2, hl=.35, z=z) if ponta else ax.plot([cx, px], [cy, py], color=cor, lw=lw, zorder=z)
    if arco and abs(ang) > 1:
        a0, a1 = sorted((ref, ref + ang)); ax.add_patch(Arc((cx, cy), 2 * arc_r, 2 * arc_r, theta1=a0, theta2=a1, color=ANG, lw=2.0, zorder=4))
    ax.plot([cx], [cy], "o", color=GEO, ms=3, zorder=5)
    return px, py


def eixo_marcas(ax, y, xs, rots, cor=DIM, size=16):
    for xx, r in zip(xs, rots):
        ax.plot([xx, xx], [y - .08, y + .08], color=cor, lw=1.4, zorder=3)
        M(ax, xx, y - .42, L(r), size=size, ha="center")


