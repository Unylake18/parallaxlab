"""Quadros-alvo v4 do yt_0077 · FÍSICA II · EP. 05 · Exercícios do módulo: movimento harmônico simples (base: qa23.py do EP. 03).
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
TOPO = "OSCILAÇÕES E ONDAS · EXERCÍCIOS DO MÓDULO: MOVIMENTO HARMÔNICO SIMPLES"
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


def dados(ax, linhas, y1=-2.45, y0=-3.55):
    ax.add_patch(FancyBboxPatch((-7.2, y0), 6.6, y1 - y0, boxstyle="round,pad=0,rounding_size=.08", fc=PANEL, ec=GEO, lw=1.0, alpha=.85, zorder=6))
    T(ax, -7.02, y1 - .16, "DADOS", DIM, size=10, z=7)
    n = len(linhas)
    for i, s in enumerate(linhas):
        M(ax, -6.95, (y1 - .62 if n == 1 else y1 - .55 - .39 * i), L(s), size=17 if n == 1 else 16, z=7)


def banc3d(piso, parede, xb, s=.7, alt=None, xfim=None, mat="placa"):
    """bancada Three.js: parede, piso, mola helicoidal azul-gelo e bloco de lado s cujo centro está em xb."""
    alt = alt or s * 1.9; xfim = xfim if xfim is not None else xb + 2.6
    o3d(t="bloco", x=parede - .09, y=piso + alt / 2, w=.18, h=alt, d=1.0)
    o3d(t="bloco", x=(parede - .18 + xfim) / 2, y=piso - .05, w=xfim - parede + .18, h=.1, d=1.0)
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


# ════════ 01 H1 · e se a bolinha rolar? ════════
fig, ax = tela(None)
T(ax, 0, 3.72, "E SE A BOLINHA ROLAR EM VEZ DE DESLIZAR?", WH, size=30, ha="center")
RC, CYH, AH = 3.0, 3.6, 38                            # calha de raio 3 u; fundo em y = 0,6 u
for cx in (-3.6, 3.6):
    o3d(t="calha", cx=cx, cy=CYH, R=RC, a0=-AH, a1=AH, e=.18, d=.9)
thb, thr = -4.0, 9.0                                  # depois de ~4 idas e voltas: bloquinho adiantado
a = np.radians(thb); bx, by = -3.6 + (RC - .25) * np.sin(a), CYH - (RC - .25) * np.cos(a)
o3d(t="bloco", x=bx, y=by, w=.5, h=.5, d=.5, mat="aco", rz=thb)
a = np.radians(thr); sx, sy = 3.6 + (RC - .3) * np.sin(a), CYH - (RC - .3) * np.cos(a)
o3d(t="esfera", x=sx, y=sy, r=.3, mat="bola", faixa=35)
T(ax, -3.6, -.05, "DESLIZA", GEO, size=18, ha="center"); T(ax, 3.6, -.05, "ROLA", GEO, size=18, ha="center")
M(ax, 0, -.95, L("‹DESLIZA SEM ATRITO: ›«V|\\omega^2»=«A|g»/«G|R»"), size=28, ha="center")
T(ax, 0, -1.95, "QUEM É MAIS LENTA, E QUANTO?", ANG, size=26, ha="center")
salvar(fig, "01_H1_bolinha_rola.jpg")

# ════════ 02 A1 · bem-vindos ════════
fig, ax = tela(None)
ax.imshow(np.asarray(LOGO), extent=(-2.2, 2.2, 2.4, 2.4 + 4.4 * LOGO.height / LOGO.width), zorder=6)
T(ax, 0, 1.6, "FÍSICA II · EP. 05", TURQ, size=18, ha="center")
T(ax, 0, .85, "EXERCÍCIOS DO MÓDULO: MOVIMENTO HARMÔNICO SIMPLES", WH, size=36, ha="center")
T(ax, 0, .0, "NESTE VÍDEO:", DIM, size=18, ha="center")
et = [["EQUAÇÃO", "BARCO", "ATRITO", "ESFERA QUE SOLTA", "COLISÃO", "MOLAS"], ["DENSÍMETRO", "ENERGIA E FASE", "DUAS PARTÍCULAS", "PÊNDULOS", "PEQUENAS OSCILAÇÕES", "SUPERPOSIÇÃO"]]
for j, fila in enumerate(et):
    for i, e in enumerate(fila):
        x_ = -6.25 + 2.5 * i; y_ = -.9 - 1.0 * j
        ax.add_patch(FancyBboxPatch((x_ - 1.18, y_ - .3), 2.36, .6, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=GEO, lw=1.2, zorder=5))
        T(ax, x_, y_, e, WH, size=12.5, ha="center", z=6)
seta(ax, -7.3, -2.9, 14.4, 0, GEO, lw=1.6, hw=.16, hl=.3)
salvar(fig, "02_A1_bem_vindos.jpg")

# ════════ 03 H2 · a receita ════════
fig, ax = tela("A RECEITA")
ax.add_patch(FancyBboxPatch((-6.6, -2.6), 13.2, 5.0, boxstyle="round,pad=0,rounding_size=.15", fc=PANEL, ec=GEO, lw=1.4, alpha=.92, zorder=4))
rec = [("QUEM FAZ O PAPEL DO k E DO m?", "«V|\\omega^2»=‹(RESTAURAÇÃO POR UNIDADE DE DESVIO) ÷ (INÉRCIA)›"),
       ("BANCADA OU LARGADA?", "‹O SISTEMA DÁ O ›«V|\\omega»‹;  A LARGADA DÁ O ›«X|A»‹ E O ›«P|\\varphi»"),
       ("ENERGIA RESPONDE \"QUANTO\"", "‹O CÍRCULO RESPONDE \"QUANDO\"›"),
       ("CONFERE", "‹UNIDADE · CASO-LIMITE · OUTRO CAMINHO›")]
for i, (a_, b_) in enumerate(rec):
    y_ = 1.75 - 1.15 * i
    ax.add_patch(Circle((-5.9, y_), .3, fc="#0A1E28", ec=TURQ, lw=1.8, zorder=5)); T(ax, -5.9, y_, str(i + 1), TURQ, size=18, ha="center", z=6)
    T(ax, -5.35, y_ + .2, a_, WH, size=21, z=6); M(ax, -5.35, y_ - .37, L(b_), size=19, z=6)
salvar(fig, "03_H2_receita.jpg")

# ════════ 04 E1-1 · lendo a equação ════════
fig, ax = topo("EXERCÍCIO 1 · LENDO A EQUAÇÃO")
PISO, EQ, AU = -.5, -4.0, 1.85
banc3d(PISO, -7.0, EQ + .9, s=1.0, xfim=-.5); borda(ax, EQ + .9, PISO + .5, 1.02, 1.02)
M(ax, EQ + .9, PISO + .38, [("m", MAS)], size=24, ha="center"); M(ax, -5.5, PISO + 1.2, [("k", KM)], size=22, ha="center")
tracej(ax, [EQ, EQ], [PISO - .3, PISO + 1.9])
ax.plot([EQ - AU - .3, EQ + AU + .4], [PISO - .55, PISO - .55], color=DIM, lw=1.4, zorder=3)
eixo_marcas(ax, PISO - .55, [EQ - AU, EQ, EQ + AU], ["-«X|A»", "0", "«X|A»"])
M(ax, EQ + AU + .7, PISO - .67, [("x", X)], size=20)
dados(ax, ["«M|m»=1{,}50\\,kg", "«X|x»(t)=(«X|7{,}40\\,cm»)\\cos[(«V|4{,}16\\,rad/s»)t-«P|2{,}42»]"])
col(ax, ["«X|A»=7{,}40\\,cm  \\cdot  «V|\\omega»=4{,}16\\,rad/s  \\cdot  «P|\\varphi»=-2{,}42\\,rad",
         "«V|T»=2\\pi/«V|\\omega»=2\\pi/4{,}16=1{,}51\\,s",
         "«V|\\omega^2»=«K|k»/«M|m»  \\Rightarrow  «K|k»=«M|m»«V|\\omega^2»",
         "«K|k»=1{,}50\\cdot(4{,}16)^2=1{,}50\\cdot17{,}3=26{,}0\\,N/m",
         "«V|v_{máx}»=«X|A»«V|\\omega»=0{,}0740\\cdot4{,}16=0{,}308\\,m/s",
         "«F|F_{máx}»=«K|k»«X|A»=26{,}0\\cdot0{,}0740=1{,}92\\,N",
         "✓ «M|m»«A|a_{máx}»=«M|m»«X|A»«V|\\omega^2»=1{,}50\\cdot0{,}0740\\cdot17{,}3=1{,}92\\,N"], nome="04")
salvar(fig, "04_E1-1_lendo_equacao.jpg")

# ════════ 05 E1-2 · t = 1 s ════════
fig, ax = topo("EXERCÍCIO 1 · LENDO A EQUAÇÃO")
PISO = -2.0; xb = EQ - 1.25 / 4.0; SB = .75
banc3d(PISO, -7.0, xb, s=SB, xfim=-.5); borda(ax, xb, PISO + SB / 2, SB + .02, SB + .02)
M(ax, xb, PISO + SB / 2 - .1, [("m", MAS)], size=22, ha="center")
tracej(ax, [EQ, EQ], [PISO - .3, PISO + 1.2], alpha=.5)
ax.plot([EQ - AU - .3, EQ + AU + .4], [PISO - .5, PISO - .5], color=DIM, lw=1.4, zorder=3)
eixo_marcas(ax, PISO - .5, [EQ - AU, EQ, EQ + AU], ["-«X|A»", "0", "«X|A»"], size=15)
CY = 1.5
px_, py_ = circref(ax, EQ, CY, AU, np.degrees(1.74), arc_r=.5)
M(ax, EQ + .5, CY + .55, L("«P|99{,}7°»"), size=17)
tracej(ax, [px_, px_], [py_, PISO + SB])
seta(ax, px_, py_, -.75 * np.sin(1.74) * 1.0, .75 * np.cos(1.74), VEL, lw=2.2, hw=.16, hl=.3)
seta(ax, xb, PISO + SB + .02, -1.0, 0, VEL, lw=2.6, hw=.22, hl=.4); M(ax, xb - 1.3, PISO + SB - .1, [("v", VEL)], size=20, ha="right")
seta(ax, xb + SB / 2, PISO + .52, .7, 0, ACC, lw=2.6, hw=.22, hl=.4); M(ax, xb + SB / 2 + .85, PISO + .42, [("a", ACC)], size=20)
seta(ax, xb + SB / 2, PISO + .2, .7, 0, FC, lw=2.6, hw=.22, hl=.4); M(ax, xb + SB / 2 + .85, PISO + .1, [("F", FC)], size=20)
col(ax, ["t=1{,}00\\,s:\\ «V|\\omega»t+«P|\\varphi»=4{,}16-2{,}42=«P|1{,}74\\,rad»\\approx«P|99{,}7°»",
         "«X|x»=7{,}40\\cdot\\cos(1{,}74)=7{,}40\\cdot(-0{,}168)=-1{,}25\\,cm",
         "«V|v»=-«X|A»«V|\\omega»\\,\\mathrm{sen}(1{,}74)=-30{,}8\\cdot0{,}986=-30{,}3\\,cm/s",
         "«A|a»=-«V|\\omega^2»«X|x»=-17{,}3\\cdot(-1{,}25)=+21{,}6\\,cm/s^2",
         "«F|F»=«M|m»«A|a»=1{,}50\\cdot0{,}216=+0{,}324\\,N",
         "«X|x»<0,\\ «V|v»<0,\\ «A|a»>0:\\ ‹INDO PARA A ESQUERDA, FREANDO›",
         "✓ ‹PONTEIRO NO 2º QUADRANTE, GIRANDO PARA A ESQUERDA›"], nome="05")
salvar(fig, "05_E1-2_instante.jpg")

# ════════ 06 E2 · barco ════════
fig, ax = topo("EXERCÍCIO 2 · NÃO PERCA O BARCO")
Y0 = 0.0; AU = 1.6; YB = Y0 + AU * np.cos(np.radians(40))           # 1 u = 12,5 cm; convés agora (θ = 40°)
o3d(t="cais", x0=-7.2, x1=-6.1, y=Y0 + AU, yb=-2.15)
o3d(t="agua", x0=-6.1, x1=-4.2, y=YB - .42, yb=-2.15)
o3d(t="barco", x=-5.15, y=YB, w=1.3, h=.62)
XA = -3.9
ax.add_patch(Rectangle((XA - .13, Y0 + AU / 2), .26, AU / 2, color=TURQ, alpha=.35, zorder=3))
ax.plot([XA, XA], [Y0 - AU - .2, Y0 + AU + .3], color=X, lw=1.6, zorder=4)
for v_, r_ in ((AU, "+20\\,cm"), (AU / 2, "+10\\,cm"), (0, "0"), (-AU, "-20\\,cm")):
    ax.plot([XA - .08, XA + .08], [Y0 + v_] * 2, color=X, lw=1.6, zorder=4); M(ax, XA + .15, Y0 + v_ - .1, L(r_), size=13)
tracej(ax, [-6.1, XA], [Y0 + AU, Y0 + AU], GEO, alpha=.5); tracej(ax, [-4.5, XA], [YB, YB], WH, alpha=.6)
T(ax, XA, Y0 + AU + .55, "ZONA DE EMBARQUE", TURQ, size=11, ha="center")
M(ax, XA - .3, Y0 + AU + .05, [("x", X)], size=18, ha="right")
CX = -1.5
ax.add_patch(Circle((CX, Y0), AU, fill=False, ec=GEO, lw=1.2, alpha=.8, zorder=3))
ax.add_patch(Arc((CX, Y0), 2 * AU, 2 * AU, theta1=30, theta2=150, color=TURQ, lw=4, zorder=4))
for s_ in (-1, 1):
    a = np.radians(90 + s_ * 60); ax.plot([CX, CX + AU * np.cos(a)], [Y0, Y0 + AU * np.sin(a)], color=TURQ, lw=1.2, ls=(0, (3, 3)), zorder=4)
a = np.radians(90 + 40); px_, py_ = CX + AU * np.cos(a), Y0 + AU * np.sin(a)
seta(ax, CX, Y0, px_ - CX, py_ - Y0, X, lw=3, hw=.2, hl=.35, z=5)
ax.add_patch(Arc((CX, Y0), .9, .9, theta1=90, theta2=130, color=ANG, lw=2, zorder=5)); M(ax, CX - .15, Y0 + .6, [("\\theta", ANG)], size=17, ha="right")
tracej(ax, [px_, XA], [py_, py_]); tracej(ax, [CX, CX], [Y0, Y0 + AU + .2], GEO, alpha=.5)
M(ax, CX + .1, Y0 + AU + .25, L("«P|0°»"), size=13); T(ax, CX, Y0 - AU - .35, "120° DE 360°", TURQ, size=13, ha="center")
dados(ax, ["«X|A»=20\\,cm\\ \\cdot\\ «V|T»=3{,}5\\,s\\ \\cdot\\ ‹NO TOPO, CONVÉS = CAIS›", "‹EMBARCA SE O CONVÉS ESTIVER A ATÉ 10 cm DO CAIS›"])
col(ax, ["«X|x»=«X|A»\\cos«P|\\theta»,\\ \\ «X|x»‹ PARA CIMA A PARTIR DO EQUILÍBRIO›",
         "‹EMBARQUE: ›10\\,cm\\leq«X|x»\\leq20\\,cm",
         "\\cos«P|\\theta»\\geq10/20=1/2\\Rightarrow-60°\\leq«P|\\theta»\\leq60°",
         "‹ARCO DE 120° = 1/3 DA VOLTA›",
         "#\\Delta t=«V|T»/3=3{,}5/3=1{,}17\\,s‹  POR CICLO›",
         "✓ 1{,}17\\,s‹ PARA PULAR, ›2{,}33\\,s‹ ESPERANDO›"], nome="06")
salvar(fig, "06_E2_barco.jpg")

# ════════ 07 E3 · bloquinho ════════
fig, ax = topo("EXERCÍCIO 3 · O BLOQUINHO QUE NÃO PODE ESCORREGAR")
PISO = -1.0; xb = EQ + 1.0; HM = .9                    # M: 1,5 × 0,9 u; m: 0,6 × 0,6 u em cima
o3d(t="bloco", x=-7.09, y=PISO + .95, w=.18, h=1.9, d=1.0); o3d(t="bloco", x=-3.79, y=PISO - .05, w=6.78, h=.1, d=1.0)
o3d(t="helice", a=[-7.0, PISO + HM / 2], b=[xb - .75, PISO + HM / 2], r=.2, n=8)
o3d(t="bloco", x=xb, y=PISO + HM / 2, w=1.5, h=HM, d=1.0, mat="placa"); o3d(t="bloco", x=xb, y=PISO + HM + .3, w=.6, h=.6, d=.5, mat="aco")
borda(ax, xb, PISO + HM / 2, 1.52, HM + .02); borda(ax, xb, PISO + HM + .3, .62, .62, cor=MAS, lw=1.3)
M(ax, xb + .95, PISO + .35, [("M", MAS)], size=22); M(ax, xb + .45, PISO + HM + .22, [("m", MAS)], size=18)
M(ax, -5.5, PISO + HM / 2 + .5, [("k", KM)], size=22, ha="center")
tracej(ax, [EQ, EQ], [PISO - .3, PISO + 2.1], alpha=.6); tracej(ax, [EQ + 1, EQ + 1], [PISO - .3, PISO - .1], X, alpha=.9)
chave_h(ax, EQ, EQ + 1.0, PISO - .3, X, lbl_parts=[("A", X)], cima=False, size=18)
seta(ax, xb - .3, PISO + HM + .45, -.8, 0, FC, lw=2.6, hw=.2, hl=.35); M(ax, xb - 1.25, PISO + HM + .35, [("f", FC)], size=20, ha="right")
seta(ax, xb - .3, PISO + HM + .15, -.8, 0, ACC, lw=2.6, hw=.2, hl=.35); M(ax, xb - 1.25, PISO + HM + .05, [("a", ACC)], size=20, ha="right")
T(ax, xb, PISO + HM + .95, "NO EXTREMO", DIM, size=13, ha="center")
dados(ax, ["«M|M»=0{,}40\\,kg\\ \\cdot\\ «M|m»=0{,}10\\,kg\\ \\cdot\\ «K|k»=200\\,N/m\\ \\cdot\\ \\mu_e=0{,}40"])
col(ax, ["‹NO BLOQUINHO, NA HORIZONTAL, SÓ O ATRITO: ›«F|f»=«M|m»«A|a»",
         "‹NÃO ESCORREGA ›\\Leftrightarrow |«F|f»|\\leq\\mu_e«M|m»«A|g»\\Leftrightarrow|«A|a»|\\leq\\mu_e«A|g»",
         "‹JUNTOS: ›«V|\\omega^2»=«K|k»/(«M|M»+«M|m»),\\ \\ |«A|a»|_{máx}=«V|\\omega^2»«X|A»",
         "«V|\\omega^2»«X|A»\\leq\\mu_e«A|g»\\Rightarrow«X|A_{máx}»=\\mu_e«A|g»/«V|\\omega^2»=\\mu_e«A|g»(«M|M»+«M|m»)/«K|k»",
         "«V|\\omega^2»=200/0{,}50=400\\,s^{-2}\\ \\ («V|\\omega»=20\\,rad/s)",
         "#«X|A_{máx}»=0{,}40\\cdot9{,}8/400=0{,}0098\\,m\\approx1{,}0\\,cm",
         "✓ ‹ESCORREGA PRIMEIRO NOS EXTREMOS, NUNCA NO CENTRO›"], nome="07")
salvar(fig, "07_E3_bloquinho.jpg")

# ════════ 08 E4-1 · esfera: onde solta ════════
fig, ax = topo("EXERCÍCIO 4 · A ESFERA QUE SAI DO PRATO")
XM, CH, YE = -5.2, -2.2, .4                            # 1 u = 10 cm
YA, YS = YE - 1.5, YE + .94
def bandeja(yb, bola=True, ghost=False):
    if ghost:
        borda(ax, XM, yb, 1.62, .12, ls=(0, (3, 3)), alpha=.55); return
    o3d(t="helice", a=[XM, CH], b=[XM, yb - .06], r=.26, n=8)
    o3d(t="bloco", x=XM, y=yb, w=1.6, h=.1, d=1.0, mat="aco"); borda(ax, XM, yb, 1.62, .12, lw=1.2)
    if bola:
        o3d(t="esfera", x=XM, y=yb + .27, r=.22, mat="bola"); ax.add_patch(Circle((XM, yb + .27), .24, fill=False, ec=MAS, lw=1.4, zorder=5))
o3d(t="bloco", x=XM, y=CH - .06, w=2.0, h=.12, d=1.0)
bandeja(YS); bandeja(YA, ghost=True)
tracej(ax, [-7.1, -3.6], [YE, YE], WH, alpha=.8); T(ax, -3.5, YE, "EQUILÍBRIO", WH, size=11)
ax.plot([-6.75, -6.75], [YA - .2, YE + 1.75], color=DIM, lw=1.4, zorder=3); seta(ax, -6.75, YE + 1.6, 0, .35, X, lw=2.0, hw=.14, hl=.25)
M(ax, -6.6, YE + 1.85, [("y", X)], size=18)
for yy, r_ in ((YA, "-«X|A»"), (YE, "0"), (YE + 1.5, "«X|A»")):
    ax.plot([-6.85, -6.65], [yy, yy], color=DIM, lw=1.4); M(ax, -6.95, yy - .1, L(r_), size=14, ha="right")
ax.plot([-6.75, -3.6], [YS, YS], color=ANG, lw=1.4, ls=(0, (5, 4)), zorder=3); M(ax, -3.55, YS - .1, L("«X|y»=«A|g»/«V|\\omega^2»"), size=16)
chave_v(ax, -6.35, YE, YS, X, None)
chave_v(ax, -4.05, YA, YS, GEO, [("0{,}244\\,\\mathrm{m}", GEO)], size=14, lado=1)
FBX, FBY = -1.5, 2.2                                   # diagrama de forças na esfera (esfera 3D igual à do desenho)
o3d(t="esfera", x=FBX, y=FBY, r=.3, mat="bola"); ax.add_patch(Circle((FBX, FBY), .32, fill=False, ec=MAS, lw=1.4, zorder=5))
T(ax, FBX, FBY + 1.05, "NA ESFERA", DIM, size=11, ha="center", bold=False)
seta(ax, FBX, FBY + .32, 0, .62, FC, lw=2.4, hw=.16, hl=.26, z=7); M(ax, FBX + .2, FBY + .72, [("N", FC)], size=16)
seta(ax, FBX, FBY - .32, 0, -.62, FC, lw=2.4, hw=.16, hl=.26, z=7); M(ax, FBX + .2, FBY - .92, L("«M|m»«A|g»"), size=15)
dados(ax, ["«M|M»=1{,}50\\,kg\\ ‹(BANDEJA)›\\ \\cdot\\ «M|m»=0{,}275\\,kg\\ ‹(ESFERA)›\\ \\cdot\\ «K|k»=185\\,N/m",
           "‹EMPURRADA ›«X|15{,}0\\,cm»‹ ABAIXO DO EQUILÍBRIO (EM −A) E SOLTA DO REPOUSO›"])
col(ax, ["‹NA ESFERA: ›«F|N»-«M|m»«A|g»=«M|m»«A|a»",
         "‹SOLTA ›\\Leftrightarrow«F|N»=0\\Leftrightarrow«A|a»=-«A|g»",
         "«V|\\omega^2»=«K|k»/(«M|M»+«M|m»)=185/1{,}775=104{,}2\\,s^{-2}",
         "«A|a»=-«V|\\omega^2»«X|y»=-«A|g»\\Rightarrow«X|y»=«A|g»/«V|\\omega^2»=9{,}8/104{,}2=0{,}094\\,m",
         "0{,}094\\,m<«X|A»=0{,}150\\,m:\\ ‹SOLTA ANTES DO TOPO›",
         "#‹ACIMA DE −A: ›0{,}150+0{,}094=0{,}244\\,m",
         "✓ ‹NO CENTRO ›«A|a»=0‹ E ›«F|N»=«M|m»«A|g»:\\ ‹LÁ ELA NÃO SOLTA›"], size=22, nome="08")
salvar(fig, "08_E4-1_esfera_onde.jpg")

# ════════ 09 E4-2 · esfera: quando e com que velocidade ════════
fig, ax = topo("EXERCÍCIO 4 · A ESFERA QUE SAI DO PRATO")
o3d(t="bloco", x=XM, y=CH - .06, w=2.0, h=.12, d=1.0)
bandeja(YS); bandeja(YA, ghost=True)
tracej(ax, [-7.1, -3.9], [YE, YE], WH, alpha=.8); T(ax, -7.1, YE + .2, "EQUILÍBRIO", WH, size=11)
ax.plot([-6.75, -.9], [YS, YS], color=ANG, lw=1.2, ls=(0, (5, 4)), alpha=.7, zorder=3)
tracej(ax, [XM, XM], [YS + .52, YS + .27 + .73 - .24], VEL, alpha=.8)
ax.add_patch(Circle((XM, YS + .27 + .73), .24, fill=False, ec=MAS, lw=1.3, ls=(0, (3, 3)), alpha=.7, zorder=5))
chave_v(ax, XM - .45, YS + .27, YS + 1.0, GEO, [("0{,}073\\,\\mathrm{m}", GEO)], size=13)
seta(ax, XM + .4, YS + .3, 0, .7, VEL, lw=2.4, hw=.16, hl=.26, z=7); M(ax, XM + .55, YS + .75, [("v", VEL)], size=17)
CX4 = -2.5
px_, py_ = circref(ax, CX4, YE, 1.5, 128.8, ref=-90, arc_r=.5)
M(ax, CX4 + .25, YE - .85, L("«P|128{,}8°»"), size=15)
tracej(ax, [CX4, CX4], [YE - 1.65, YE + 1.65], GEO, alpha=.35)
T(ax, CX4, YE - 1.85, "CÍRCULO COM EIXO VERTICAL · COMEÇA EMBAIXO", DIM, size=10, ha="center", bold=False)
dados(ax, ["«X|A»=0{,}150\\,m\\ \\cdot\\ «V|\\omega^2»=104{,}2\\,s^{-2}\\ \\cdot\\ ‹SOLTA EM ›«X|y»=0{,}094\\,m"])
col(ax, ["«X|y»=-«X|A»\\cos«V|\\omega»t\\ \\ ‹(SAI DO PONTO MAIS BAIXO, DO REPOUSO)›",
         "-0{,}150\\cos«V|\\omega»t=0{,}094\\Rightarrow\\cos«V|\\omega»t=-0{,}627",
         "«V|\\omega»t=«P|2{,}249\\,rad»=«P|128{,}8°»",
         "#«V|\\omega»=\\sqrt{104{,}2}=10{,}21\\,rad/s\\Rightarrow t=2{,}249/10{,}21=0{,}220\\,s",
         "«V|v»=«V|\\omega»\\sqrt{«X|A»^2-«X|y»^2}=10{,}21\\cdot\\sqrt{0{,}0225-0{,}00884}",
         "#«V|v»=1{,}19\\,m/s,\\ ‹PARA CIMA›",
         "✓ «V|v»=«X|A»«V|\\omega»\\,\\mathrm{sen}\\,«V|\\omega»t=0{,}150\\cdot10{,}21\\cdot0{,}778=1{,}19\\,m/s",
         "‹DEPOIS, SOZINHA: SOBE MAIS ›«V|v»^2/(2«A|g»)=0{,}073\\,m"], size=22, nome="09")
salvar(fig, "09_E4-2_esfera_quando.jpg")

# ════════ 10 E5-1 · açougueiro: queda e colisão ════════
fig, ax = topo("EXERCÍCIO 5 · O AÇOUGUEIRO")
CHAO, YP, XC = -2.0, -.5, -4.5                         # 1 u = 16,7 cm; prato em cima da mola
YCN = YP + .06 + 2.4 + .3                              # centro da carne: h = 0,40 m = 2,4 u acima do prato
o3d(t="bloco", x=XC, y=CHAO - .06, w=2.8, h=.12, d=1.0)
o3d(t="helice", a=[XC, CHAO], b=[XC, YP - .06], r=.3, n=4)
o3d(t="bloco", x=XC, y=YP, w=1.7, h=.12, d=1.0, mat="aco")
o3d(t="bloco", x=XC, y=YCN, w=1.0, h=.6, d=.7, mat="carne")
borda(ax, XC, YCN, 1.02, .62); M(ax, XC + .7, YCN - .08, [("m_c", MAS)], size=18)
M(ax, XC + 1.05, YP - .1, [("m_p", MAS)], size=18); M(ax, XC - .75, CHAO + .8, [("k", KM)], size=22, ha="center")
chave_v(ax, XC - 1.15, YP + .06, YCN - .3, GEO, [("h", GEO)], size=20)
seta(ax, XC, YCN - .32, 0, -.9, VEL, lw=2.6, hw=.2, hl=.35); M(ax, XC + .2, YCN - .85, [("v", VEL)], size=20)
dados(ax, ["«K|k»=400\\,N/m\\ \\cdot\\ «M|m_p»=0{,}200\\,kg\\ ‹(PRATO)›", "«M|m_c»=2{,}2\\,kg\\ ‹(CARNE)›\\ \\cdot\\ «G|h»=0{,}40\\,m ‹(ALTURA DA QUEDA)›"])
col(ax, ["‹QUEDA: ›«V|v»=\\sqrt{2«A|g»«G|h»}=\\sqrt{2\\cdot9{,}8\\cdot0{,}40}=2{,}80\\,m/s",
         "‹GRUDA: ›«M|m_c»«V|v»=(«M|m_c»+«M|m_p»)«V|V»",
         "«V|V»=2{,}2\\cdot2{,}80/2{,}4=2{,}57\\,m/s",
         "«KC|K»:\\ 8{,}62\\,J\\rightarrow7{,}91\\,J\\ \\ ‹(0,72 J VIRAM CALOR E SOM)›"], nome="10")
salvar(fig, "10_E5-1_queda_colisao.jpg")

# ════════ 11 E5-2 · equilíbrio mudou ════════
fig, ax = topo("EXERCÍCIO 5 · O AÇOUGUEIRO")
XC = -6.0; DL = .0539 * 6; CHAO, YP = -1.5, 0.0; YN = YP - DL   # 1 u = 16,7 cm; aparato subido 0,6 u
o3d(t="bloco", x=XC, y=CHAO - .06, w=2.4, h=.12, d=1.0)
o3d(t="helice", a=[XC, CHAO], b=[XC, YP - .06], r=.26, n=4)
o3d(t="bloco", x=XC, y=YP, w=1.5, h=.12, d=1.0, mat="aco"); o3d(t="bloco", x=XC, y=YP + .06 + .27, w=.9, h=.54, d=.6, mat="carne")
borda(ax, XC, YP + .33, .92, .56)
tracej(ax, [-7.1, -4.6], [YP, YP], GEO, alpha=.6); T(ax, -4.55, YP + .2, "EQ. ANTIGO", GEO, size=11, bold=False)
tracej(ax, [-7.1, -4.6], [YN, YN], WH, alpha=.9); T(ax, -4.55, YN - .2, "EQ. NOVO", WH, size=11)
chave_v(ax, -7.0, YN, YP, X, None); M(ax, -7.5, (YN + YP) / 2 - .02, [("y_0", X)], size=16, ha="center")
seta(ax, XC + .8, YP + .33, 0, -.8, VEL, lw=2.6, hw=.2, hl=.35); M(ax, XC + .95, YP - .2, [("V", VEL)], size=20)
CCX, CCY, RA, V0W = -2.0, .5, .206 * 6, .199 * 6
ax.add_patch(Circle((CCX, CCY), RA, fill=False, ec=GEO, lw=1.2, alpha=.8, zorder=3))
# triângulo: y0 vertical (para cima, na tela), v0/ω horizontal; hipotenusa = A (ponteiro)
ax.plot([CCX, CCX], [CCY, CCY + DL], color=X, lw=2.4, zorder=5)
ax.plot([CCX, CCX + V0W], [CCY + DL, CCY + DL], color=VEL, lw=2.4, zorder=5)
seta(ax, CCX, CCY, V0W, DL, X, lw=2.6, hw=.16, hl=.28, z=6)
ax.plot([CCX], [CCY], "o", color=GEO, ms=3, zorder=6)
M(ax, CCX - .12, CCY + DL / 2 - .05, [("y_0", X)], size=15, ha="right"); M(ax, CCX + V0W / 2, CCY + DL + .24, [("v_0/\\omega", VEL)], size=15, ha="center")
M(ax, CCX + .75, CCY - .17, [("A", X)], size=17)
T(ax, CCX, CCY - RA - .3, "CÍRCULO COM EIXO VERTICAL", DIM, size=10, ha="center", bold=False)
dados(ax, ["«K|k»=400\\,N/m\\ \\cdot\\ «M|m_c»+«M|m_p»=2{,}4\\,kg\\ \\cdot\\ «V|V»=2{,}57\\,m/s\\ ‹(PARA BAIXO)›"])
col(ax, ["«X|y»‹ PARA BAIXO, A PARTIR DO NOVO EQUILÍBRIO›",
         "«K|k»«X|\\Delta»=«M|m_c»«A|g»\\Rightarrow«X|\\Delta»=2{,}2\\cdot9{,}8/400=0{,}0539\\,m",
         "‹LARGADA: ›«X|y_0»=-0{,}0539\\,m,\\ \\ «V|v_0»=+2{,}57\\,m/s",
         "«V|\\omega»=\\sqrt{«K|k»/(«M|m_c»+«M|m_p»)}=\\sqrt{400/2{,}4}=12{,}9\\,rad/s",
         "«V|v_0»/«V|\\omega»=2{,}57/12{,}9=0{,}199\\,m",
         "#«X|A»=\\sqrt{«X|y_0»^2+(«V|v_0»/«V|\\omega»)^2}=\\sqrt{0{,}00291+0{,}0395}=0{,}206\\,m",
         "#«V|T»=2\\pi/«V|\\omega»=2\\pi/12{,}9=0{,}487\\,s",
         "✓ \\frac{1}{2}(2{,}4)(2{,}57)^2+\\frac{1}{2}(400)(0{,}0539)^2=\\frac{1}{2}(400)(0{,}206)^2\\approx8{,}49\\,J"], size=22, nome="11")
salvar(fig, "11_E5-2_novo_equilibrio.jpg")

# ════════ 12 E6-1 · molas dos dois lados ════════
fig, ax = topo("EXERCÍCIO 6 · QUEM É O k?")
TETO, CHAO, YBL = 3.0, -2.0, .4
o3d(t="bloco", x=-3.8, y=TETO + .08, w=2.4, h=.16, d=1.0); o3d(t="bloco", x=-3.8, y=CHAO - .06, w=2.4, h=.12, d=1.0)
o3d(t="helice", a=[-3.8, TETO], b=[-3.8, YBL + .35], r=.2, n=5); o3d(t="helice", a=[-3.8, YBL - .35], b=[-3.8, CHAO], r=.2, n=5)
o3d(t="bloco", x=-3.8, y=YBL, w=.7, h=.7, d=.6, mat="placa"); borda(ax, -3.8, YBL, .72, .72); M(ax, -3.8, YBL - .12, [("m", MAS)], size=22, ha="center")
borda(ax, -3.8, YBL + .72, .72, .72, ls=(0, (4, 3)), alpha=.45)
M(ax, -4.45, 1.85, [("k_1", KM)], size=22, ha="right"); M(ax, -4.45, -1.0, [("k_2", KM)], size=22, ha="right")
seta(ax, -2.6, YBL + .72, 0, -.72, X, lw=2, hw=.14, hl=.2); M(ax, -2.45, YBL + .3, [("y", X)], size=18)
seta(ax, -3.3, YBL + .4, 0, .75, FC, lw=2.4, hw=.18, hl=.3); M(ax, -3.15, YBL + 1.0, L("-«K|k_1»«X|y»"), size=16)
seta(ax, -4.3, YBL - .2, 0, .75, FC, lw=2.4, hw=.18, hl=.3); M(ax, -4.45, YBL + .05, L("-«K|k_2»«X|y»"), size=16, ha="right")
dados(ax, ["«K|k_1»=100\\,N/m\\ \\cdot\\ «K|k_2»=300\\,N/m\\ \\cdot\\ «M|m»=1{,}00\\,kg"])
col(ax, ["‹DESCE ›«X|y»‹ A PARTIR DO EQUILÍBRIO›",
         "‹MOLA DE CIMA: ESTICA MAIS ›«X|y»\\Rightarrow-«K|k_1»«X|y»",
         "‹MOLA DE BAIXO: COMPRIME MAIS ›«X|y»\\Rightarrow-«K|k_2»«X|y»",
         "#«F|F»=-(«K|k_1»+«K|k_2»)«X|y»\\Rightarrow«K|k_a»=«K|k_1»+«K|k_2»",
         "«V|\\omega_a»=\\sqrt{(«K|k_1»+«K|k_2»)/«M|m»}=\\sqrt{400/1{,}00}=20\\,rad/s",
         "✓ ‹O PESO SÓ MUDA O EQUILÍBRIO, NÃO O ›«V|\\omega»"], nome="12")
salvar(fig, "12_E6-1_dois_lados.jpg")

# ════════ 13 E6-2 · em série e mola cortada ════════
fig, ax = topo("EXERCÍCIO 6 · QUEM É O k?")
YJ, YBL = .7, -1.3
o3d(t="bloco", x=-4.6, y=TETO + .08, w=1.8, h=.16, d=1.0)
o3d(t="helice", a=[-4.6, TETO], b=[-4.6, YJ + .06], r=.2, n=4); ax.plot([-4.8, -4.4], [YJ, YJ], color=WH, lw=2.0, zorder=5)
o3d(t="helice", a=[-4.6, YJ - .06], b=[-4.6, YBL + .35], r=.2, n=3)
o3d(t="bloco", x=-4.6, y=YBL, w=.7, h=.7, d=.6, mat="placa"); borda(ax, -4.6, YBL, .72, .72); M(ax, -4.6, YBL - .12, [("m", MAS)], size=22, ha="center")
M(ax, -6.1, 1.75, [("k_1", KM)], size=22, ha="right"); M(ax, -6.1, -.3, [("k_2", KM)], size=22, ha="right")
chave_v(ax, -3.95, YJ, TETO, X, [("y_1", X)], size=16, lado=1); chave_v(ax, -3.95, YBL + .35, YJ, X, [("y_2", X)], size=16, lado=1)
seta(ax, -5.1, 1.5, 0, .6, FC, lw=2.2, hw=.16, hl=.28); seta(ax, -5.1, -.55, 0, .6, FC, lw=2.2, hw=.16, hl=.28)
M(ax, -5.4, 1.7, [("F", FC)], size=16, ha="right"); M(ax, -5.4, -.35, [("F", FC)], size=16, ha="right")
o3d(t="bloco", x=-1.8, y=TETO + .08, w=1.4, h=.16, d=1.0); o3d(t="helice", a=[-1.8, TETO], b=[-1.8, YBL + .35], r=.2, n=7)
YM = (TETO + YBL + .35) / 2
ax.plot([-2.25, -1.35], [YM, YM], color=ANG, lw=1.8, ls=(0, (4, 3)), zorder=5); T(ax, -1.15, YM, "CORTE", ANG, size=11)
M(ax, -2.15, (TETO + YM) / 2, [("2k", KM)], size=18, ha="right"); M(ax, -2.15, (YM + YBL + .35) / 2, [("2k", KM)], size=18, ha="right")
T(ax, -1.8, YBL + .05, "MEIA MOLA", DIM, size=11, ha="center")
dados(ax, ["«K|k_1»=100\\,N/m\\ \\cdot\\ «K|k_2»=300\\,N/m\\ \\cdot\\ «M|m»=1{,}00\\,kg"])
col(ax, ["‹A MESMA FORÇA PASSA PELAS DUAS: ›«F|F»=«K|k_1»«X|y_1»=«K|k_2»«X|y_2»",
         "«X|y»=«X|y_1»+«X|y_2»=«F|F»/«K|k_1»+«F|F»/«K|k_2»",
         "#1/«K|k_b»=1/«K|k_1»+1/«K|k_2»\\Rightarrow«K|k_b»=«K|k_1»«K|k_2»/(«K|k_1»+«K|k_2»)",
         "«K|k_b»=100\\cdot300/400=75\\,N/m;\\ \\ «V|\\omega_b»=\\sqrt{75}=8{,}66\\,rad/s",
         "‹MOLA CORTADA AO MEIO: DUAS METADES EM SÉRIE DÃO ›«K|k»",
         "«K|k_{meia}»\\cdot«K|k_{meia}»/(2«K|k_{meia}»)=«K|k»\\Rightarrow«K|k_{meia}»=2«K|k»",
         "✓ ‹COM MEIA MOLA, ›«V|f»‹ FICA ›\\sqrt{2}‹ VEZES MAIOR›"], nome="13")
salvar(fig, "13_E6-2_serie_cortada.jpg")

# ════════ 14 E7 · densímetro ════════
fig, ax = topo("EXERCÍCIO 7 · O DENSÍMETRO")
DX, SUP, DY = -4.4, .6, -.35                           # fora de escala; afundado DY
o3d(t="agua", x0=-6.6, x1=-2.2, y=SUP, yb=-2.15)
for x_ in (-6.63, -2.17):
    o3d(t="bloco", x=x_, y=-.6, w=.06, h=3.2, d=1.7, mat="aco", alpha=.55)
o3d(t="bloco", x=-4.4, y=-2.18, w=4.5, h=.06, d=1.7, mat="aco", alpha=.55)
o3d(t="barra", a=[DX, -1.6 + DY, .3], b=[DX, -.3 + DY, .3], r=.4, mat="branco")
o3d(t="barra", a=[DX, -1.62 + DY, .3], b=[DX, -1.15 + DY, .3], r=.41, mat="acoesc")
o3d(t="barra", a=[DX, -.3 + DY, .3], b=[DX, 2.6 + DY, .3], r=.1, mat="branco")
for i in range(9):
    yy = .1 + .3 * i + DY; ax.plot([DX - .1, DX + .1], [yy, yy], color=GEO, lw=1.0, zorder=5)
YM = SUP + DY
ax.plot([DX - .55, DX + .55], [YM, YM], color=WH, lw=1.4, ls=(0, (3, 3)), zorder=6); T(ax, DX - .75, YM, "MARCA DO EQUILÍBRIO", WH, size=10, ha="right", bold=False)
borda(ax, DX, (YM + SUP) / 2, .26, SUP - YM, cor=X, lw=1.4)
chave_v(ax, DX + .45, YM, SUP, X, [("y", X)], size=17, lado=1)
seta(ax, DX + .62, -1.45 + DY, 0, .9, FC, lw=2.4, hw=.16, hl=.26, z=7); M(ax, DX + .78, -1.05 + DY, L("«F|\\rho gAy»"), size=15)
M(ax, DX - .75, 1.9, [("A", GEO)], size=16, ha="right"); ax.plot([DX - .65, DX - .1], [1.9 + .06, 1.9 + .06], color=GEO, lw=1.2, zorder=6); T(ax, -2.3, SUP + .25, "SUPERFÍCIE", GEO, size=10, ha="right", bold=False)
seta(ax, -6.95, SUP, 0, -.8, X, lw=2.0, hw=.14, hl=.25); M(ax, -6.85, SUP - 1.05, [("y", X)], size=17)
T(ax, -2.3, 2.75, "FORA DE ESCALA", DIM, size=10, ha="right", bold=False)
dados(ax, ["«G|A»=0{,}50\\,cm^2\\ ‹(SEÇÃO DA HASTE)›\\ \\cdot\\ «G|V_0»=60\\,cm^3\\ ‹(SUBMERSO NO EQUILÍBRIO)›",
           "\\rho‹: DENSIDADE DO LÍQUIDO  ·  ›«M|M»‹: MASSA DO DENSÍMETRO›"])
col(ax, ["‹EQUILÍBRIO: ›\\rho«A|g»«G|V_0»=«M|M»«A|g»\\Rightarrow«M|M»=\\rho«G|V_0»",
         "‹AFUNDA ›«X|y»‹: EMPUXO EXTRA ›«F|\\rho gAy»‹, PARA CIMA›",
         "«F|F»=-(«K|\\rho gA»)«X|y»\\Rightarrow«K|k_{ef}»=«K|\\rho gA»",
         "#«V|\\omega^2»=«K|k_{ef}»/«M|M»=\\rho«A|g»«G|A»/(\\rho«G|V_0»)=«A|g»«G|A»/«G|V_0»",
         "«V|\\omega^2»=9{,}8\\cdot0{,}50\\cdot10^{-4}/(60\\cdot10^{-6})=8{,}17\\,s^{-2}",
         "#«V|\\omega»=2{,}86\\,rad/s\\Rightarrow«V|T»=2\\pi/«V|\\omega»=2{,}20\\,s",
         "✓ \\mathrm{(m/s^2)\\cdot m^2/m^3=1/s^2}",
         "‹LÍQUIDO MAIS DENSO ›\\Rightarrow«G|V_0»‹ MENOR ›\\Rightarrow«V|T»‹ MENOR›"], size=22, nome="14")
salvar(fig, "14_E7_densimetro.jpg")

# ════════ 15 E8-1 · do gráfico ao phi ════════
fig, ax = topo("EXERCÍCIO 8 · ENERGIA E FASE")
OX, OY = -3.8, -2.0; sx, sy = 10.0, 10.0                # 1 u = 0,10 m ; 1 u = 0,10 J
eixo2(ax, OX, OY, -3.0, 3.1, 0, 2.6, [("x", X)], [("U", UU)])
xx = np.linspace(-.24, .24, 300); ax.plot(OX + xx * sx, OY + 5 * xx ** 2 * sy, color=UU, lw=3.0, zorder=4)
ax.plot([OX - 2.6, OX + 2.6], [OY + 2.0, OY + 2.0], color=WH, lw=1.8, zorder=4); M(ax, OX + 2.75, OY + 1.9, L("E=0{,}200\\,J"), size=15)
for s_ in (-1, 1):
    ax.plot([OX + s_ * 2.0] * 2, [OY, OY + 2.0], color=X, lw=1.2, ls=(0, (3, 3)), zorder=3)
eixo_marcas(ax, OY, [OX - 2.0, OX - 1.67, OX + 1.41, OX + 2.0], ["-«X|A»", "«X|x_0»", "", "«X|A»"], size=14)
M(ax, OX + 1.41, OY - .42, L("«X|A/\\sqrt{2}»"), size=13, ha="center")
x0 = -1.67; ax.plot([OX + x0] * 2, [OY, OY + 1.4], color=UU, lw=5, zorder=5); ax.plot([OX + x0] * 2, [OY + 1.4, OY + 2.0], color=KC, lw=5, zorder=5)
M(ax, OX + x0 - .15, OY + .6, L("«U|U_0»"), size=15, ha="right"); M(ax, OX + x0 - .15, OY + 1.6, L("«KC|K_0»"), size=15, ha="right")
ax.plot([OX + 1.41] * 2, [OY, OY + 1.0], color=UU, lw=5, zorder=5); ax.plot([OX + 1.41] * 2, [OY + 1.0, OY + 2.0], color=KC, lw=5, zorder=5)
T(ax, OX + 1.41 + .15, OY + 1.0, "K = U", WH, size=12)
CX, CY, R0 = -5.6, 2.1, .85
px_, py_ = circref(ax, CX, CY, R0, -147, arc_r=.38)
ax.plot([CX, CX + R0 * np.cos(np.radians(33.2))], [CY, CY + R0 * np.sin(np.radians(33.2))], color=X, lw=1.6, ls=(0, (3, 3)), alpha=.6, zorder=4)
ax.plot([CX + .3, CX + .75], [CY + .1, CY + .55], color=ANG, lw=1.8, zorder=5); ax.plot([CX + .3, CX + .75], [CY + .55, CY + .1], color=ANG, lw=1.8, zorder=5)
M(ax, CX + 1.05, CY - .55, L("«P|-147°»"), size=15)
dados(ax, ["«M|m»=0{,}200\\,kg\\ \\cdot\\ «K|k»=10{,}0\\,N/m\\ («V|\\omega»=7{,}07\\,rad/s)", "«U|U_0»=0{,}140\\,J\\ \\cdot\\ «KC|K_0»=0{,}060\\,J\\ \\cdot\\ «X|x_0»<0,\\ «V|v_0»>0"])
col(ax, ["E=«U|U_0»+«KC|K_0»=0{,}140+0{,}060=0{,}200\\,J",
         "‹NA PONTA ›«KC|K»=0:\\ \\frac{1}{2}«K|k»«X|A»^2=E\\Rightarrow«X|A»=\\sqrt{2E/«K|k»}=0{,}200\\,m",
         "«U|U»(«X|A»/2)=\\frac{1}{2}«K|k»(«X|A»/2)^2=E/4=0{,}050\\,J",
         "«KC|K»=«U|U»\\Rightarrow«U|U»=E/2\\Rightarrow«X|x»=\\pm«X|A»/\\sqrt{2}=\\pm0{,}141\\,m",
         "«X|x_0»=-\\sqrt{2«U|U_0»/«K|k»}=-0{,}167\\,m;\\ «V|v_0»=+\\sqrt{2«KC|K_0»/«M|m»}=+0{,}775\\,m/s",
         "\\cos«P|\\varphi»=«X|x_0»/«X|A»=-0{,}837;\\ \\ \\mathrm{sen}«P|\\varphi»=-«V|v_0»/(«V|\\omega»«X|A»)=-0{,}548",
         "#\\cos<0,\\ \\mathrm{sen}<0\\Rightarrow‹3º QUADRANTE: ›«P|\\varphi»=-2{,}56\\,rad\\approx-147°",
         "⚠ \\mathrm{tg}^{-1}(-«V|v_0»/(«V|\\omega»«X|x_0»))=+0{,}58\\,rad:\\ ‹ERRA POR π›"], size=21, nome="15")
salvar(fig, "15_E8-1_grafico_phi.jpg")

# ════════ 16 E8-2 · depois de T/4 ════════
fig, ax = topo("EXERCÍCIO 8 · ENERGIA E FASE")
CX, CY, R0 = -3.8, .2, 2.0
ax.add_patch(Circle((CX, CY), R0, fill=False, ec=GEO, lw=1.2, alpha=.8, zorder=3))
ax.plot([CX - R0 - .4, CX + R0 + .4], [CY, CY], color=DIM, lw=1.0, zorder=2)
for a0 in (30, -30, 150, -150):
    a = np.radians(a0); ax.plot([CX, CX + R0 * np.cos(a)], [CY, CY + R0 * np.sin(a)], color=ANG, lw=1.4, alpha=.8, zorder=4)
    a2 = np.radians(a0 + 90); px_, py_ = CX + R0 * np.cos(a2), CY + R0 * np.sin(a2)
    seta(ax, CX, CY, px_ - CX, py_ - CY, X, lw=2.4, hw=.16, hl=.28, z=5)
    tracej(ax, [px_, px_], [py_, CY], X, alpha=.6)
ax.add_patch(Arc((CX, CY), 1.3, 1.3, theta1=30, theta2=120, color=ANG, lw=2.0, zorder=5)); M(ax, CX + .25, CY + .75, L("«P|90°»"), size=15)
for s_ in (-1, 1):
    ax.plot([CX + s_ * R0 / 2] * 2, [CY - .1, CY + .1], color=X, lw=3, zorder=6)
M(ax, CX + R0 / 2, CY - .45, L("«X|A/2»"), size=15, ha="center"); M(ax, CX - R0 / 2, CY - .45, L("-«X|A/2»"), size=15, ha="center")
M(ax, CX + R0 * .87 + .15, CY + R0 * .5, L("«P|\\pi/6»"), size=14)
bx0, by0 = -.95, -2.3
ax.add_patch(Rectangle((bx0 - .18, by0), .36, 3.0 * .75, color=KC, zorder=4)); ax.add_patch(Rectangle((bx0 - .18, by0 + 2.25), .36, .75, color=UU, zorder=4))
M(ax, bx0, by0 - .4, L("«KC|K»"), size=15, ha="center"); M(ax, bx0, by0 + 3.15, L("«U|U»"), size=15, ha="center")
T(ax, CX, -2.6, "QUATRO LARGADAS (ÂMBAR) · DEPOIS DE T/4 (LARANJA)", DIM, size=11, ha="center", bold=False)
col(ax, ["t=«V|T»/4\\Rightarrow«V|\\omega»t=\\pi/2:\\ «X|x»=«X|A»\\cos(\\pi/2+«P|\\varphi»)=-«X|A»\\,\\mathrm{sen}«P|\\varphi»",
         "«U|U»=\\frac{1}{2}«K|k»«X|A»^2\\mathrm{sen}^2«P|\\varphi»,\\ \\ «KC|K»=E-«U|U»=\\frac{1}{2}«K|k»«X|A»^2\\cos^2«P|\\varphi»",
         "«KC|K»=3«U|U»\\Rightarrow\\cos^2«P|\\varphi»=3\\,\\mathrm{sen}^2«P|\\varphi»\\Rightarrow\\mathrm{tg}^2«P|\\varphi»=1/3",
         "\\mathrm{tg}«P|\\varphi»=\\pm1/\\sqrt{3}\\Rightarrow«P|\\varphi»=\\pm\\pi/6\\ ‹ OU ›\\ «P|\\varphi»=\\pm5\\pi/6",
         "#«P|\\varphi»=\\pm\\pi/6+n\\pi:\\ ‹QUATRO RESPOSTAS›",
         "\\mathrm{sen}^2«P|\\varphi»=1/4\\Rightarrow«U|U»=E/4,\\ \\ «KC|K»=3E/4",
         "✓ ‹NO CÍRCULO: GIRA 90° E A SOMBRA CAI EM ›«X|x»=\\pm«X|A»/2"], size=22, nome="16")
salvar(fig, "16_E8-2_quarto_periodo.jpg")

# ════════ 17 E9-1 · duas partículas ════════
fig, ax = topo("EXERCÍCIO 9 · AS DUAS PARTÍCULAS")
PISO = -1.8; AU = 1.6; YC = PISO + .16
x1, x2 = EQ - .8, EQ + .8
o3d(t="bloco", x=-7.09, y=PISO + .7, w=.18, h=1.4, d=1.0); o3d(t="bloco", x=-.51, y=PISO + .7, w=.18, h=1.4, d=1.0)
o3d(t="bloco", x=-3.8, y=PISO - .05, w=6.6, h=.1, d=1.0)
o3d(t="helice", a=[-7.0, YC], b=[x1 - .16, YC], r=.12, n=9); o3d(t="helice", a=[x2 + .16, YC], b=[-.6, YC], r=.12, n=9)
for xx_ in (x1, x2):
    o3d(t="esfera", x=xx_, y=YC, r=.16, mat="bola"); ax.add_patch(Circle((xx_, YC), .18, fill=False, ec=MAS, lw=1.3, zorder=4))
M(ax, x1, YC - .55, L("«M|1»"), size=15, ha="center"); M(ax, x2, YC - .55, L("«M|2»"), size=15, ha="center")
seta(ax, x1 - .2, YC + .45, -.7, 0, VEL, lw=2.4, hw=.18, hl=.3); seta(ax, x2 + .2, YC + .45, .7, 0, VEL, lw=2.4, hw=.18, hl=.3)
M(ax, x1 - 1.0, YC + .35, L("«V|v_1»"), size=16, ha="right"); M(ax, x2 + 1.0, YC + .35, L("«V|v_2»"), size=16)
tracej(ax, [EQ, EQ], [PISO, PISO + 1.0], alpha=.5)
CY = 1.2
p2 = circref(ax, EQ, CY, AU, -60, cor=X2, arc_r=.5); p1 = circref(ax, EQ, CY, AU, 120, cor=X1, arco=False)
ax.add_patch(Arc((EQ, CY), .7, .7, theta1=0, theta2=120, color=ANG, lw=1.6, zorder=4))
tracej(ax, [p2[0], p2[0]], [p2[1], YC + .2], X2, alpha=.8); tracej(ax, [p1[0], p1[0]], [p1[1], YC + .2], X1, alpha=.8)
M(ax, p2[0] + .15, p2[1] - .2, L("«P|-\\pi/3»"), size=15); M(ax, p1[0] - .15, p1[1] + .1, L("«P|2\\pi/3»"), size=15, ha="right")
dados(ax, ["«M|m»=10\\,g\\ \\cdot\\ «K|k»=100\\,N/m", "«M|1»: «X|x»=-1\\,cm,\\ «V|v»=-\\sqrt{3}\\,m/s\\ \\cdot\\ «M|2»: «X|x»=+1\\,cm,\\ «V|v»=+\\sqrt{3}\\,m/s"])
col(ax, ["«V|\\omega»=\\sqrt{«K|k»/«M|m»}=\\sqrt{100/0{,}010}=100\\,rad/s",
         "«V|v_0»/«V|\\omega»=\\sqrt{3}/100\\,m=\\sqrt{3}\\,cm",
         "«X|A»=\\sqrt{«X|x_0»^2+(«V|v_0»/«V|\\omega»)^2}=\\sqrt{1+3}\\,cm=2\\,cm",
         "«X2|2»:\\ \\cos«P|\\varphi_2»=1/2,\\ \\mathrm{sen}«P|\\varphi_2»=-\\sqrt{3}/2\\Rightarrow«P|\\varphi_2»=-\\pi/3",
         "«X1|1»:\\ \\cos«P|\\varphi_1»=-1/2,\\ \\mathrm{sen}«P|\\varphi_1»=+\\sqrt{3}/2\\Rightarrow«P|\\varphi_1»=2\\pi/3=«P|\\varphi_2»+\\pi",
         "#«X2|x_2»=0{,}02\\cos(100t-\\pi/3)=-«X1|x_1»\\ \\ (m)",
         "✓ ‹UMA É O ESPELHO DA OUTRA›"], size=22, nome="17")
salvar(fig, "17_E9-1_fases.jpg")

# ════════ 18 E9-2 · quando batem ════════
fig, ax = topo("EXERCÍCIO 9 · AS DUAS PARTÍCULAS")
o3d(t="bloco", x=-7.09, y=PISO + .7, w=.18, h=1.4, d=1.0); o3d(t="bloco", x=-.51, y=PISO + .7, w=.18, h=1.4, d=1.0)
o3d(t="bloco", x=-3.8, y=PISO - .05, w=6.6, h=.1, d=1.0)
o3d(t="helice", a=[-7.0, YC], b=[EQ - .32, YC], r=.12, n=9); o3d(t="helice", a=[EQ + .32, YC], b=[-.6, YC], r=.12, n=9)
for xx_ in (EQ - .16, EQ + .16):
    o3d(t="esfera", x=xx_, y=YC, r=.16, mat="bola"); ax.add_patch(Circle((xx_, YC), .18, fill=False, ec=MAS, lw=1.3, zorder=4))
ax.plot([EQ, EQ], [YC + .25, YC + .5], color=GEO, lw=2, zorder=5); T(ax, EQ, YC + .72, "TOQUE", GEO, size=11, ha="center")
ax.add_patch(Circle((EQ, CY), AU, fill=False, ec=GEO, lw=1.2, alpha=.8, zorder=3))
a = np.radians(-60); ax.plot([EQ, EQ + AU * np.cos(a)], [CY, CY + AU * np.sin(a)], color=X2, lw=1.4, ls=(0, (3, 3)), alpha=.7, zorder=4)
seta(ax, EQ, CY, 0, AU, X2, lw=3, hw=.2, hl=.35, z=5); seta(ax, EQ, CY, 0, -AU, X1, lw=3, hw=.2, hl=.35, z=5)
ax.add_patch(Arc((EQ, CY), 1.2, 1.2, theta1=-60, theta2=90, color=ANG, lw=2.2, zorder=5))
M(ax, EQ + .75, CY + .1, L("«P|150°»"), size=16); M(ax, EQ + AU + .3, CY - .6, L("«P|150°/360°=5/12»"), size=15)
ax.add_patch(Rectangle((-1.45, -.4), .3, 1.0, color=WH, alpha=.85, zorder=4)); ax.add_patch(Rectangle((-1.45, .6), .3, 1.0, color=WH, alpha=.55, zorder=4))
T(ax, -1.3, 1.9, "E", WH, size=15, ha="center")
col(ax, ["‹BATEM QUANDO ›«X1|x_1»=«X2|x_2»\\Leftrightarrow«X2|x_2»=0",
         "100t-\\pi/3=\\pi/2\\Rightarrow t=(5\\pi/6)/100=\\pi/120\\,s",
         "#t\\approx0{,}0262\\,s\\approx26\\,ms",
         "‹PELO CÍRCULO: ›(150°/360°)\\cdot«V|T»=(5/12)(2\\pi/100)=\\pi/120\\,s",
         "#E=2\\cdot\\frac{1}{2}«K|k»«X|A»^2=100\\cdot(0{,}02)^2=0{,}04\\,J",
         "✓ ‹NA LARGADA: ›2\\cdot(\\frac{1}{2}\\cdot0{,}010\\cdot3+\\frac{1}{2}\\cdot100\\cdot0{,}0001)=0{,}04\\,J"], size=22, nome="18")
salvar(fig, "18_E9-2_colisao.jpg")

# ════════ 19 E10-1 · sino silencioso ════════
fig, ax = topo("EXERCÍCIO 10 · PÊNDULOS")
PVX, PVY, TH = -4.0, 2.5, 10                           # 1 u = 0,30 m
o3d(t="bloco", x=PVX, y=PVY + .3, w=3.6, h=.3, d=.6, mat="madeira")
o3d(t="sino", x=PVX, y=PVY, h=2.7, th=TH, badalo=2.94, rb=.22, corte=True)
a = np.radians(TH); cmx, cmy = PVX + 2.0 * np.sin(a), PVY - 2.0 * np.cos(a); bbx, bby = PVX + 2.94 * np.sin(a), PVY - 2.94 * np.cos(a)
ax.add_patch(Circle((bbx, bby), .24, fill=False, ec=MAS, lw=1.4, zorder=5))
ax.add_patch(Circle((cmx, cmy), .1, fill=False, ec=WH, lw=1.4, zorder=6)); ax.plot([cmx - .1, cmx + .1], [cmy, cmy], color=WH, lw=1.2, zorder=6); ax.plot([cmx, cmx], [cmy - .1, cmy + .1], color=WH, lw=1.2, zorder=6)
T(ax, cmx + .35, cmy, "CM", WH, size=11)
tracej(ax, [PVX, PVX], [PVY, PVY - 3.4], alpha=.45)
chave_v(ax, PVX - 1.7, PVY - 2.0, PVY, GEO, [("d", GEO)], size=19, lado=-1)
chave_v(ax, PVX - 2.4, PVY - 2.94, PVY, GEO, [("L", GEO)], size=19, lado=-1)
ax.add_patch(Arc((PVX, PVY), 1.4, 1.4, theta1=-90, theta2=-90 + TH, color=ANG, lw=1.8, zorder=5))
dados(ax, ["«M|M»=34{,}0\\,kg\\ \\cdot\\ «M|I»=18{,}0\\,kg\\cdot m^2\\ ‹(EM TORNO DO EIXO)›\\ \\cdot\\ «G|d»=0{,}60\\,m", "‹BADALO: BOLA DE 1,8 kg NUMA HASTE LEVE DE COMPRIMENTO ›«G|L»"])
col(ax, ["‹SINO (PÊNDULO FÍSICO): ›«V|T»=2\\pi\\sqrt{«M|I»/(«M|M»«A|g»«G|d»)}",
         "‹BADALO (PÊNDULO SIMPLES): ›«V|T»=2\\pi\\sqrt{«G|L»/«A|g»}",
         "‹SILÊNCIO ›\\Leftrightarrow‹ MESMO ›«V|T»\\Leftrightarrow«G|L»/«A|g»=«M|I»/(«M|M»«A|g»«G|d»)",
         "#«G|L»=«M|I»/(«M|M»«G|d»)=18{,}0/(34{,}0\\cdot0{,}60)=18{,}0/20{,}4=0{,}882\\,m",
         "«V|T»=2\\pi\\sqrt{0{,}882/9{,}8}=1{,}88\\,s",
         "«G|L»‹ = COMPRIMENTO EQUIVALENTE DO SINO›",
         "✓ ‹A MASSA DO BADALO NÃO ENTRA; ›kg\\cdot m^2/(kg\\cdot m)=m"], size=22, nome="19")
salvar(fig, "19_E10-1_sino.jpg")

# ════════ 20 E10-2 · pêndulo com mola no meio ════════
fig, ax = topo("EXERCÍCIO 10 · PÊNDULOS")
PVX, PVY, THG = -4.6, 2.6, 10; a = np.radians(THG)
bx_, by_ = pend(ax, PVX, PVY, 4.0, THG, r=.24)
mx_, my_ = PVX + 2.0 * np.sin(a), PVY - 2.0 * np.cos(a)
o3d(t="bloco", x=-1.1, y=my_, w=.18, h=1.4, d=1.0)
o3d(t="helice", a=[mx_ + .03, my_], b=[-1.19, my_], r=.13, n=9)
ax.plot([mx_], [my_], "o", color=GEO, ms=5, zorder=6)
M(ax, -2.0, my_ + .32, [("k", KM)], size=20, ha="center")
arco_th(ax, PVX, PVY, THG, r=1.0, lbl=False); M(ax, PVX + .55, PVY - 1.0, [("\\theta", ANG)], size=20, ha="center")
chave_h(ax, PVX, mx_, my_ - .35, X, lbl_parts=[("(l/2)\\theta", X)], cima=False, size=15)
chave_v(ax, PVX - .45, my_, PVY, GEO, [("l/2", GEO)], size=16)
chave_v(ax, PVX - 1.15, by_, PVY, GEO, [("l", GEO)], size=17)
seta(ax, bx_, by_ - .3, 0, -.7, FC, lw=2.4, hw=.16, hl=.26); M(ax, bx_ + .2, by_ - .95, L("«M|m»«A|g»"), size=15)
dados(ax, ["«G|l»=1{,}0\\,m\\ ‹(HASTE LEVE)›\\ \\cdot\\ «M|m»=0{,}50\\,kg\\ \\cdot\\ «K|k»=20\\,N/m",
           "‹MOLA PRESA NO MEIO DA HASTE, RELAXADA NA VERTICAL›"])
col(ax, ["‹PESO: ›«F|\\tau»=-«M|m»«A|g»«G|l»\\,\\mathrm{sen}\\,«P|\\theta»\\approx-«M|m»«A|g»«G|l»«P|\\theta»",
         "‹MOLA NO MEIO: ESTICA ›(«G|l»/2)«P|\\theta»‹,  BRAÇO ›«G|l»/2",
         "«F|\\tau_{mola}»=-«K|k»(«G|l»«P|\\theta»/2)(«G|l»/2)=-(«K|k»«G|l»^2/4)«P|\\theta»",
         "«M|m»«G|l»^2«V|\\ddot{\\theta}»=-(«M|m»«A|g»«G|l»+«K|k»«G|l»^2/4)«P|\\theta»",
         "#«V|\\omega^2»=(«M|m»«A|g»«G|l»+«K|k»«G|l»^2/4)/(«M|m»«G|l»^2)=«A|g»/«G|l»+«K|k»/(4«M|m»)",
         "«V|\\omega^2»=9{,}8/1{,}0+20/(4\\cdot0{,}50)=9{,}8+10=19{,}8\\,s^{-2}",
         "#«V|T»=2\\pi/\\sqrt{19{,}8}=1{,}41\\,s\\ \\ ‹(SEM MOLA: 2,01 s)›",
         "✓ «K|k»\\rightarrow0:\\ «V|\\omega^2»=«A|g»/«G|l»;\\ \\ «A|g»\\rightarrow0:\\ «V|\\omega^2»=«K|k»/(4«M|m»)"], size=21, nome="20")
salvar(fig, "20_E10-2_mola_no_meio.jpg")

# ════════ 21 E10-3 · régua de período mínimo ════════
fig, ax = topo("EXERCÍCIO 10 · PÊNDULOS")
LR, s_ = 2.6, .289 * 2.6; PVX, PVY, TH = -4.5, 2.5, 12
o3d(t="suporte", x=PVX, y=PVY, w=.8)
o3d(t="regua", x=PVX - (LR / 2 - s_) * np.sin(np.radians(TH)), y=PVY + (LR / 2 - s_) * np.cos(np.radians(TH)), th=TH, L=LR, w=.22, furos=[LR / 2 - s_])
a = np.radians(TH); cmx, cmy = PVX + s_ * np.sin(a), PVY - s_ * np.cos(a)
ax.add_patch(Circle((cmx, cmy), .09, fill=False, ec=WH, lw=1.3, zorder=6)); T(ax, cmx + .35, cmy, "CM", WH, size=10)
M(ax, PVX + .35, PVY - .45, [("s", GEO)], size=17); _t = np.radians(TH); _xt, _yt = PVX - (LR / 2 - s_) * np.sin(_t), PVY + (LR / 2 - s_) * np.cos(_t)
chave_v(ax, max(_xt, _xt + LR * np.sin(_t)) + .55, _yt - LR * np.cos(_t), _yt, GEO, [("l", GEO)], size=18, lado=1)
OX, OY = -6.8, -2.3; SX = 5.0 / .5; TY = 1.6                       # s de 0 a 0,5 l (5 u); T: 1 u = 0,5 s a partir de 1,2 s
eixo2(ax, OX, OY, 0, 5.4, 0, 2.0, [("s", GEO)], [("T", VEL)])
ss = np.linspace(.07, .5, 300); Tt = 2 * np.pi * np.sqrt((1 / 12 + ss ** 2) / (9.8 * ss))
ax.plot(OX + ss * SX, OY + (Tt - 1.2) * 2.0, color=VEL, lw=3, zorder=4)
smin = 1 / (2 * np.sqrt(3)); Tmin = 2 * np.pi * np.sqrt(1 / (np.sqrt(3) * 9.8)); ax.plot([OX + smin * SX], [OY + (Tmin - 1.2) * 2], "o", color=TURQ, ms=9, zorder=6)
tracej(ax, [OX + smin * SX] * 2, [OY, OY + (Tmin - 1.2) * 2], ANG, alpha=.8)
M(ax, OX + smin * SX, OY - .4, L("«G|s^*»"), size=14, ha="center"); M(ax, OX + .5 * SX, OY - .4, L("«G|l/2»"), size=14, ha="center")
T1 = 2 * np.pi * np.sqrt((1 / 12 + .25) / (9.8 * .5)); ax.plot([OX + .5 * SX], [OY + (T1 - 1.2) * 2], "o", color=GEO, ms=6, zorder=6); T(ax, OX + .5 * SX - .1, OY + (T1 - 1.2) * 2 + .3, "PELA PONTA", GEO, size=10, ha="right")
col(ax, ["«M|I»=«M|M»«G|l»^2/12+«M|M»«G|s»^2\\ \\ ‹(EIXOS PARALELOS)›",
         "«V|T»=2\\pi\\sqrt{«M|I»/(«M|M»«A|g»«G|s»)}=2\\pi\\sqrt{(«G|l»^2/12+«G|s»^2)/(«A|g»«G|s»)}",
         "«V|T»‹ MÍNIMO ›\\Leftrightarrow f(«G|s»)=«G|l»^2/(12«G|s»)+«G|s»‹ MÍNIMO›",
         "f'(«G|s»)=-«G|l»^2/(12«G|s»^2)+1=0\\Rightarrow«G|s»^2=«G|l»^2/12",
         "«G|s^*»=«G|l»/(2\\sqrt{3})‹ = RAIO DE GIRAÇÃO›",
         "#«V|T_{mín}»=2\\pi\\sqrt{2«G|s^*»/«A|g»}=2\\pi\\sqrt{«G|l»/(\\sqrt{3}«A|g»)}",
         "«G|l»=1{,}00\\,m:\\ «G|s^*»=0{,}289\\,m,\\ «V|T_{mín}»=1{,}52\\,s\\ ‹(PELA PONTA: 1,64 s)›",
         "✓ «G|s»\\rightarrow0:\\ «V|T»\\rightarrow\\infty;\\ \\ f''(«G|s»)>0:\\ ‹É MÍNIMO›"], size=22, nome="21")
salvar(fig, "21_E10-3_regua.jpg")

# ════════ 22 E10-4 · arame em V ════════
fig, ax = topo("EXERCÍCIO 10 · PÊNDULOS")
VX, VY, THG, LA = -4.4, 2.4, 0, 4.0; a = np.radians(THG)
o3d(t="suporte", x=VX, y=VY, w=.7)
ends = []
for s_ in (-1, 1):
    b_ = np.radians(THG + 30 * s_); ex, ey = VX + LA * np.sin(b_), VY - LA * np.cos(b_); ends.append((ex, ey, b_))
    o3d(t="barra", a=[VX, VY, 0], b=[ex, ey, 0], r=.045, mat="aco")
cms = [(VX + LA / 2 * np.sin(b_), VY - LA / 2 * np.cos(b_)) for _, _, b_ in ends]
def mais(x, y, r=.1, c=WH):
    ax.add_patch(Circle((x, y), r, fill=False, ec=c, lw=1.3, zorder=6)); ax.plot([x - r, x + r], [y, y], color=c, lw=1.1, zorder=6); ax.plot([x, x], [y - r, y + r], color=c, lw=1.1, zorder=6)
for x_, y_ in cms: mais(x_, y_, .08, GEO)
ax.plot([cms[0][0], cms[1][0]], [cms[0][1], cms[1][1]], color=WH, lw=1.1, ls=(0, (4, 4)), alpha=.7, zorder=5)
D = LA * np.sqrt(3) / 4; cx_, cy_ = VX + D * np.sin(a), VY - D * np.cos(a); mais(cx_, cy_); T(ax, cx_ - .2, cy_ - .3, "CM", WH, size=10, ha="right")
tracej(ax, [VX, VX], [VY, VY - 3.9], alpha=.4)
ax.add_patch(Arc((VX, VY), 1.3, 1.3, theta1=-90 + THG - 30, theta2=-90 + THG + 30, color=ANG, lw=1.8, zorder=5)); M(ax, VX - .3, VY - 1.05, L("«P|60°»"), size=14, ha="center")
nx_, ny_ = np.cos(a), np.sin(a)
chave_v(ax, VX + .3, cy_, VY - .05, GEO, None, lado=1)
M(ax, VX + .55, (VY + cy_) / 2 - .35, [("d", GEO)], size=17)
LE = 4 * LA / (3 * np.sqrt(3)); ox_, oy_ = VX + LE * np.sin(a), VY - LE * np.cos(a)
bx_, by_ = pend(ax, -1.6, VY, LE, THG, r=.16, vert=False)
ax.plot([ox_, bx_], [oy_, by_], color=ANG, lw=1.2, ls=(0, (3, 3)), alpha=.85, zorder=5); ax.plot([ox_], [oy_], "o", color=ANG, ms=4, zorder=6)
chave_v(ax, -.95, by_, VY, GEO, [("l_{eq}", GEO)], size=15, lado=1)
M(ax, cms[0][0] - .45, cms[0][1] - .1, [("l", GEO)], size=17, ha="right")
dados(ax, ["‹ARAME EM V, 60° ENTRE OS BRAÇOS · CADA BRAÇO: MASSA ›«M|m»‹, COMPRIMENTO ›«G|l»",
           "‹PENDURADO PELO VÉRTICE  ·  ›«G|l»=0{,}50\\,m"])
col(ax, ["‹CM DE CADA BRAÇO: ›«G|l»/2‹ DO VÉRTICE, A 30° DA VERTICAL›",
         "«G|d»=(«G|l»/2)\\cos30°=\\sqrt{3}«G|l»/4",
         "«M|I_O»=2\\cdot(«M|m»«G|l»^2/3)=(2/3)«M|m»«G|l»^2",
         "«M|I_O»/(2«M|m»«A|g»«G|d»)=(2/3)«M|m»«G|l»^2/(\\sqrt{3}«M|m»«A|g»«G|l»/2)=4«G|l»/(3\\sqrt{3}«A|g»)",
         "#«V|T»=2\\pi\\sqrt{4«G|l»/(3\\sqrt{3}«A|g»)}=(4\\pi/3)\\sqrt{\\sqrt{3}«G|l»/«A|g»}",
         "«G|l»=0{,}50\\,m:\\ «V|T»=(4\\pi/3)\\sqrt{\\sqrt{3}\\cdot0{,}50/9{,}8}=1{,}25\\,s",
         "«G|l_{eq}»=«M|I_O»/(2«M|m»«G|d»)=4«G|l»/(3\\sqrt{3})\\approx0{,}770«G|l»=0{,}385\\,m",
         "✓ «G|l_{eq}»=0{,}770«G|l»>«G|d»=0{,}433«G|l»,\\ ‹COMO NO SINO›"], size=21, nome="22")
salvar(fig, "22_E10-4_arame_v.jpg")

# ════════ 23 E11-1 · atalho da energia ════════
fig, ax = topo("EXERCÍCIO 11 · PEQUENAS OSCILAÇÕES")
FL = .5
o3d(t="bloco", x=-7.07, y=FL + .8, w=.14, h=1.6, d=.8); o3d(t="bloco", x=-6.0, y=FL - .03, w=2.3, h=.06, d=.8)
o3d(t="helice", a=[-7.0, FL + .3], b=[-5.6, FL + .3], r=.13, n=3); o3d(t="bloco", x=-5.3, y=FL + .3, w=.6, h=.6, d=.5, mat="placa")
borda(ax, -5.3, FL + .3, .62, .62, lw=2.4, cor=TURQ)
pend(ax, -3.5, 3.0, 2.0, 14, r=.15)
o3d(t="calha", cx=-1.0, cy=FL + 1.7, R=1.7, a0=-40, a1=40, e=.1, d=.6)
o3d(t="esfera", x=-1.0 + 1.55 * np.sin(np.radians(12)), y=FL + 1.7 - 1.55 * np.cos(np.radians(12)), r=.15, mat="bola")
for x_, q_ in ((-6.0, "x"), (-3.5, "\\theta"), (-1.0, "\\theta")):
    M(ax, x_, -.45, L(f"‹q = ›«X|{q_}»"), size=18, ha="center")
M(ax, -6.0, -1.2, L("\\frac{1}{2}«M|m»«V|\\dot{x}»^2+\\frac{1}{2}«K|k»«X|x»^2"), size=17, ha="center")
col(ax, ["E=a(«V|\\dot{q}»^2+«V|\\omega^2»«X|q»^2),\\ \\ a\\ ‹E ›«V|\\omega»‹ CONSTANTES›",
         "dE/dt=a(2«V|\\dot{q}»«A|\\ddot{q}»+2«V|\\omega^2»«X|q»«V|\\dot{q}»)",
         "=2a«V|\\dot{q}»(«A|\\ddot{q}»+«V|\\omega^2»«X|q»)=0",
         "#«V|\\dot{q}»\\neq0\\Rightarrow«A|\\ddot{q}»=-«V|\\omega^2»«X|q»:\\ ‹MHS COM ESSE ›«V|\\omega»",
         "‹RECEITA: ›«V|\\omega^2»=‹(COEFICIENTE DE ›«X|q»^2‹)/(COEFICIENTE DE ›«V|\\dot{q}»^2‹)›",
         "✓ ‹MASSA–MOLA: ›E=\\frac{1}{2}«M|m»«V|\\dot{x}»^2+\\frac{1}{2}«K|k»«X|x»^2\\Rightarrow«V|\\omega^2»=«K|k»/«M|m»"], nome="23")
salvar(fig, "23_E11-1_atalho.jpg")

# ════════ 24 E11-2 · mola com massa ════════
fig, ax = topo("EXERCÍCIO 11 · PEQUENAS OSCILAÇÕES")
PISO, PAR, XL = -1.0, -6.8, -2.4
o3d(t="bloco", x=PAR - .09, y=PISO + .65, w=.18, h=1.3, d=1.0); o3d(t="bloco", x=(PAR - .5) / 2, y=PISO - .05, w=-.5 - PAR, h=.1, d=1.0)
o3d(t="helice", a=[PAR, PISO + .35], b=[XL, PISO + .35], r=.2, n=11, fio=.032)
o3d(t="bloco", x=XL + .35, y=PISO + .35, w=.7, h=.7, d=.63, mat="placa"); borda(ax, XL + .35, PISO + .35, .72, .72)
M(ax, XL + .35, PISO + .23, [("m", MAS)], size=20, ha="center"); M(ax, -5.4, PISO + .82, L("«K|k»,\\ «M|M»"), size=18, ha="center")
LL = XL - PAR; YV = PISO + 1.45
for i in range(1, 6):
    xi = PAR + LL * i / 5 - (.0 if i < 5 else -.35); ln = .8 * i / 5
    seta(ax, xi - (.35 if i == 5 else 0), YV, ln, 0, VEL, lw=2.0, hw=.13, hl=.2)
M(ax, XL + .35 + .9, YV - .1, [("v", VEL)], size=17)
ax.plot([PAR, XL + .45 + .8], [YV + .32, YV + .32], color=DIM, lw=0)
xd = PAR + 2.6; borda(ax, xd, PISO + .35, .3, .52, cor=MAS, lw=1.2); M(ax, xd, PISO + .7, [("dm", MAS)], size=15, ha="center")
chave_h(ax, PAR, xd, PISO - .3, GEO, lbl_parts=[("l", GEO)], cima=False, size=16)
chave_h(ax, PAR, XL, PISO - .95, GEO, lbl_parts=[("L", GEO)], cima=False, size=16)
T(ax, PAR + .1, YV + .45, "VELOCIDADE DE CADA PEDAÇO: CRESCE EM LINHA RETA ATÉ A DO BLOCO", DIM, size=10, bold=False)
dados(ax, ["«K|k»=160\\,N/m\\ \\cdot\\ «M|m»=0{,}40\\,kg\\ ‹(BLOCO)›\\ \\cdot\\ «M|M»=0{,}12\\,kg\\ ‹(MOLA)›",
           "‹MOLA UNIFORME DE COMPRIMENTO ›«G|L»‹, QUE ESTICA POR IGUAL›"])
col(ax, ["‹PEDAÇO A DISTÂNCIA ›«G|l»‹ DA PAREDE: ›«V|v_l»=«V|v»\\cdot«G|l»/«G|L»",
         "«M|dm»=(«M|M»/«G|L»)\\,d«G|l»",
         "«KC|K_{mola}»=\\int_0^{L}\\frac{1}{2}(«M|M»/«G|L»)(«V|v»«G|l»/«G|L»)^2d«G|l»=(«M|M»«V|v»^2/2«G|L»^3)\\cdot«G|L»^3/3",
         "#«KC|K_{mola}»=\\frac{1}{2}(«M|M»/3)«V|v»^2",
         "E=\\frac{1}{2}(«M|m»+«M|M»/3)«V|v»^2+\\frac{1}{2}«K|k»«X|x»^2\\Rightarrow«V|\\omega^2»=«K|k»/(«M|m»+«M|M»/3)",
         "#«V|\\omega»=\\sqrt{160/(0{,}40+0{,}04)}=\\sqrt{364}=19{,}07\\,rad/s",
         "‹SEM MASSA NA MOLA: ›«V|\\omega»=\\sqrt{160/0{,}40}=20{,}0\\,rad/s",
         "✓ «M|M»\\rightarrow0:\\ ‹VOLTA ›«K|k»/«M|m»;\\ \\ ‹AQUI, 4,7 % MAIS LENTO›"], size=21, nome="24")
salvar(fig, "24_E11-2_mola_com_massa.jpg")

# ════════ 25 E11-3 · rolando na calha ════════
fig, ax = topo("EXERCÍCIO 11 · PEQUENAS OSCILAÇÕES")
CCX, CCY, RC, rb = -4.0, 2.5, 3.0, .35; TH = 12; a = np.radians(TH)
o3d(t="calha", cx=CCX, cy=CCY, R=RC, a0=-38, a1=38, e=.16, d=.9)
bx_, by_ = CCX + (RC - rb) * np.sin(a), CCY - (RC - rb) * np.cos(a)
o3d(t="esfera", x=bx_, y=by_, r=rb, mat="bola", faixa=50)
ax.add_patch(Circle((bx_, by_), rb + .02, fill=False, ec=MAS, lw=1.3, zorder=5))
tracej(ax, [CCX, CCX], [CCY, CCY - RC], GEO, alpha=.5); tracej(ax, [CCX, bx_], [CCY, by_], WH, alpha=.8)
ax.plot([CCX], [CCY], "o", color=GEO, ms=4)
ax.add_patch(Arc((CCX, CCY), 2 * (RC - rb), 2 * (RC - rb), theta1=-125, theta2=-55, color=GEO, lw=1.0, ls=(0, (3, 4)), alpha=.6, zorder=3))
ax.add_patch(Arc((CCX, CCY), 1.6, 1.6, theta1=-90, theta2=-90 + TH, color=ANG, lw=2, zorder=5)); M(ax, CCX + .2, CCY - 1.35, [("\\theta", ANG)], size=17)
M(ax, CCX + .75, CCY - 1.6, L("«G|R-r»"), size=16)
tg = np.array([np.cos(a), np.sin(a)]); seta(ax, bx_, by_, .85 * tg[0], .85 * tg[1], VEL, lw=2.4, hw=.16, hl=.28, z=6); M(ax, bx_ + 1.1, by_ + .4, [("v", VEL)], size=18)
ax.add_patch(Arc((bx_, by_), 1.15, 1.15, theta1=110, theta2=230, color=VEL, lw=2, zorder=6)); seta(ax, bx_ - .52, by_ - .3, .06, -.08, VEL, lw=2, hw=.13, hl=.2, z=6)
M(ax, bx_ - .75, by_ + .3, [("\\Omega", VEL)], size=17, ha="right")
dados(ax, ["‹ROLA SEM DESLIZAR · BOLINHA MACIÇA: ›«M|I»=(2/5)«M|m»«G|r»^2\\ \\cdot\\ «G|r»\\ll«G|R»"])
col(ax, ["‹CENTRO: CÍRCULO DE RAIO ›«G|R-r»\\Rightarrow«V|v»=(«G|R-r»)«V|\\dot{\\theta}»",
         "‹ROLA SEM DESLIZAR: ›«V|\\Omega»=«V|v»/«G|r»;\\ \\ «M|I»=(2/5)«M|m»«G|r»^2",
         "«KC|K»=\\frac{1}{2}«M|m»«V|v»^2+\\frac{1}{2}«M|I»«V|\\Omega»^2=\\frac{1}{2}«M|m»«V|v»^2+\\frac{1}{5}«M|m»«V|v»^2=\\frac{7}{10}«M|m»«V|v»^2",
         "«U|U»=«M|m»«A|g»(«G|R-r»)(1-\\cos«P|\\theta»)\\approx\\frac{1}{2}«M|m»«A|g»(«G|R-r»)«P|\\theta»^2",
         "E\\approx\\frac{7}{10}«M|m»(«G|R-r»)^2«V|\\dot{\\theta}»^2+\\frac{1}{2}«M|m»«A|g»(«G|R-r»)«P|\\theta»^2",
         "#«V|\\omega^2»=\\frac{1}{2}«M|m»«A|g»(«G|R-r»)\\div\\frac{7}{10}«M|m»(«G|R-r»)^2=\\frac{5}{7}«A|g»/(«G|R-r»)\\approx5«A|g»/7«G|R»",
         "«V|T_{rola}»/«V|T_{desliza}»=\\sqrt{7/5}\\approx1{,}18\\ \\ («G|R»=0{,}50\\,m:\\ 1{,}68\\,s\\times1{,}42\\,s)",
         "✓ ‹O 2/5 VEM DO GIRO: PARTE DA ENERGIA VAI PARA A ROTAÇÃO›"], size=21, nome="25")
salvar(fig, "25_E11-3_calha.jpg")

# ════════ 26 E11-4 · HCl ════════
fig, ax = topo("EXERCÍCIO 11 · PEQUENAS OSCILAÇÕES")
o3d(t="esfera", x=-5.2, y=2.2, r=.55, mat="cl"); o3d(t="esfera", x=-3.2, y=2.2, r=.22, mat="branco")
o3d(t="helice", a=[-4.66, 2.2], b=[-3.42, 2.2], r=.08, n=7, fio=.014)
ax.add_patch(Circle((-5.2, 2.2), .57, fill=False, ec=MAS, lw=1.3, zorder=5)); ax.add_patch(Circle((-3.2, 2.2), .24, fill=False, ec=MAS, lw=1.3, zorder=5))
T(ax, -5.2, 1.4, "Cl⁻", WH, size=14, ha="center"); T(ax, -3.2, 1.7, "H⁺", WH, size=14, ha="center"); M(ax, -4.05, 2.45, [("k", KM)], size=17, ha="center")
OX, OY = -6.6, -.8; SXr = 2.0                          # 1 u = 0,5 Å
eixo2(ax, OX, OY - .9, 0, 5.6, 0, 2.2, [("r", GEO)], [("U", UU)])
K9 = 9e9 * (1.6e-19) ** 2; r0 = 1.28e-10; B = K9 * r0 ** 9 / 10
rr_ = np.linspace(1.02e-10, 2.7e-10, 400); UU_ = -K9 / rr_ + B / rr_ ** 10; U0 = -K9 / r0 + B / r0 ** 10
ys = (UU_ - U0) / (abs(U0)) * 4.0; m_ = ys < 2.1
ax.plot(OX + rr_[m_] * 1e10 * SXr, OY - .9 + ys[m_], color=UU, lw=3, zorder=4)
kk = 9 * K9 / r0 ** 3; rp = np.linspace(r0 - .2e-10, r0 + .2e-10, 100); yp = .5 * kk * (rp - r0) ** 2 / abs(U0) * 4.0
ax.plot(OX + rp * 1e10 * SXr, OY - .9 + yp, color=WH, lw=1.4, ls=(0, (3, 3)), zorder=5)
ax.plot([OX + r0 * 1e10 * SXr] * 2, [OY - .9, OY - .9 - .08], color=GEO, lw=1.6); M(ax, OX + r0 * 1e10 * SXr, OY - 1.35, L("«G|r_0»"), size=14, ha="center")
dados(ax, ["«U|U»(«G|r»)=-e^2/(4\\pi\\varepsilon_0«G|r»)+B/«G|r»^{10}\\ \\cdot\\ «G|r_0»=1{,}28\\,Å\\ \\cdot\\ 1/(4\\pi\\varepsilon_0)=9\\cdot10^9\\,N\\,m^2/C^2", "e=1{,}6\\cdot10^{-19}\\,C\\ \\cdot\\ ‹H: 1 u, Cl: 35 u›\\ (1\\,u=1{,}66\\cdot10^{-27}\\,kg)"])
col(ax, ["‹EQUILÍBRIO: ›«U|U'»(«G|r_0»)=e^2/(4\\pi\\varepsilon_0«G|r_0»^2)-10B/«G|r_0»^{11}=0",
         "B=e^2«G|r_0»^9/(40\\pi\\varepsilon_0)",
         "«K|k»=«U|U''»(«G|r_0»)=-2e^2/(4\\pi\\varepsilon_0«G|r_0»^3)+110B/«G|r_0»^{12}",
         "=-2e^2/(4\\pi\\varepsilon_0«G|r_0»^3)+11e^2/(4\\pi\\varepsilon_0«G|r_0»^3)=9e^2/(4\\pi\\varepsilon_0«G|r_0»^3)",
         "#«K|k»=9\\cdot9\\cdot10^9\\cdot(1{,}6\\cdot10^{-19})^2/(1{,}28\\cdot10^{-10})^3\\approx989\\,N/m",
         "«M|\\mu»=«M|m_H»«M|m_{Cl}»/(«M|m_H»+«M|m_{Cl}»)=(35/36)\\,u=1{,}61\\cdot10^{-27}\\,kg",
         "#«V|f»=(1/2\\pi)\\sqrt{«K|k»/«M|\\mu»}\\approx1{,}24\\cdot10^{14}\\,Hz",
         "✓ ‹INFRAVERMELHO; MEDIDO ≈ 8,7·10¹³ Hz: A ORDEM BATE›"], size=21, nome="26")
salvar(fig, "26_E11-4_HCl.jpg")

# ════════ 27 E12-1 · somando ponteiros ════════
fig, ax = topo("EXERCÍCIO 12 · SUPERPOSIÇÃO")
OX, OY, S = -4.6, 1.6, 1.6
ax.plot([OX - .6, OX + 2.4], [OY, OY], color=DIM, lw=1.2, zorder=2); ax.plot([OX, OX], [OY - 2.9, OY + .6], color=DIM, lw=1.0, zorder=2)
p1 = (OX + S * np.cos(np.radians(-30)), OY + S * np.sin(np.radians(-30))); p2 = (OX, OY - S); ps = (p1[0] + 0, p1[1] - S)
seta(ax, OX, OY, p1[0] - OX, p1[1] - OY, X1, lw=2.8, hw=.18, hl=.3, z=5); seta(ax, OX, OY, 0, -S, X2, lw=2.8, hw=.18, hl=.3, z=5)
ax.plot([p1[0], ps[0]], [p1[1], ps[1]], color=X2, lw=1.2, ls=(0, (3, 3)), zorder=4); ax.plot([p2[0], ps[0]], [p2[1], ps[1]], color=X1, lw=1.2, ls=(0, (3, 3)), zorder=4)
seta(ax, OX, OY, ps[0] - OX, ps[1] - OY, X, lw=4.0, hw=.24, hl=.4, z=6)
ax.add_patch(Arc((OX, OY), 1.1, 1.1, theta1=-60, theta2=0, color=ANG, lw=2, zorder=5)); M(ax, OX + .7, OY - .45, L("«P|-60°»"), size=14)
M(ax, p1[0] + .15, p1[1], L("«X1|x_1»"), size=16); M(ax, p2[0] - .15, p2[1] - .1, L("«X2|x_2»"), size=16, ha="right"); M(ax, ps[0] + .15, ps[1] - .2, L("«X|\\sqrt{3}»"), size=16)
TO, TY = -7.0, -2.2; tt = np.linspace(0, 6.0, 500); w_ = 2 * np.pi / 3.0
ax.plot([TO, TO + 6.3], [TY, TY], color=DIM, lw=1.2); M(ax, TO + 6.5, TY - .1, [("t", WH)], size=15)
ax.plot(TO + tt, TY + .45 * np.cos(w_ * tt - np.pi / 6), color=X1, lw=2, zorder=4); ax.plot(TO + tt, TY + .45 * np.sin(w_ * tt), color=X2, lw=2, zorder=4)
ax.plot(TO + tt, TY + .45 * np.sqrt(3) * np.cos(w_ * tt - np.pi / 3), color=X, lw=3.2, zorder=5)
col(ax, ["«X1|x_1»=\\cos(«V|\\omega»t-\\pi/6),\\ \\ «X2|x_2»=\\mathrm{sen}\\,«V|\\omega»t=\\cos(«V|\\omega»t-\\pi/2)",
         "‹PONTEIROS: 1 EM ›«P|-30°»‹ E 1 EM ›«P|-90°»",
         "‹HORIZONTAL: ›\\cos(-30°)+\\cos(-90°)=\\sqrt{3}/2+0=\\sqrt{3}/2",
         "‹VERTICAL: ›\\mathrm{sen}(-30°)+\\mathrm{sen}(-90°)=-1/2-1=-3/2",
         "\\sqrt{3/4+9/4}=\\sqrt{3};\\ \\mathrm{tg}=-\\sqrt{3}‹ NO 4º QUADRANTE ›\\Rightarrow«P|-60°»",
         "#«X1|x_1»+«X2|x_2»=\\sqrt{3}\\cos(«V|\\omega»t-\\pi/3)",
         "✓ ‹LEI DOS COSSENOS: ›«X|A»^2=1+1+2\\cos60°=3"], size=22, nome="27")
salvar(fig, "27_E12-1_ponteiros.jpg")

# ════════ 28 E12-2 · violino ════════
fig, ax = topo("EXERCÍCIO 12 · SUPERPOSIÇÃO")
o3d(t="violino", x=-5.4, y=.75, s=.72, th=-12, v=2); o3d(t="falante", x=-2.2, y=1.1, s=.95)
T(ax, -2.2, 2.2, "440 Hz", WH, size=15, ha="center"); T(ax, -4.3, -.2, "CORDA LÁ", GEO, size=12, ha="center")
TO, TY = -7.0, -2.1; tt = np.linspace(0, 6.0, 2400)
ax.plot([TO, TO + 6.3], [TY, TY], color=DIM, lw=1.0); M(ax, TO + 6.5, TY - .1, [("t", WH)], size=14)
env = np.abs(np.cos(np.pi * 3 * tt / 6.0)); car = np.cos(2 * np.pi * 40 * tt / 6.0)
ax.plot(TO + tt, TY + .5 * env * car, color=X, lw=1.0, zorder=4); ax.plot(TO + tt, TY + .5 * env, color=WH, lw=1.2, ls=(0, (3, 3)), zorder=5); ax.plot(TO + tt, TY - .5 * env, color=WH, lw=1.2, ls=(0, (3, 3)), zorder=5)
T(ax, TO, TY + .85, "1 s DE SOM: 3 PULSOS", DIM, size=11, bold=False)
col(ax, ["\\cos a+\\cos b=2\\cos((a-b)/2)\\cos((a+b)/2)",
         "‹O ENVELOPE PULSA COM ›«V|f_{bat}»=|«V|f_1»-«V|f_2»|",
         "|«V|f»-440|=3\\Rightarrow«V|f»=437\\,Hz‹ OU ›443\\,Hz",
         "‹APERTAR A CORDA ›\\Rightarrow«V|f»‹ SOBE›",
         "437\\rightarrow438:\\ «V|f_{bat}»=2\\,Hz;\\ \\ 443\\rightarrow444:\\ «V|f_{bat}»=4\\,Hz",
         "#‹OUVIU 4 Hz ›\\Rightarrow‹ ERA 443 Hz›",
         "✓ ‹PARA AFINAR: AFROUXAR ATÉ O BATIMENTO SUMIR›"], nome="28")
salvar(fig, "28_E12-2_violino.jpg")

# ════════ 29 E12-3 · parábola ════════
fig, ax = topo("EXERCÍCIO 12 · SUPERPOSIÇÃO")
QX, QY, AQ = -3.6, -.5, 1.5
ax.add_patch(Rectangle((QX - AQ, QY - AQ), 2 * AQ, 2 * AQ, fill=False, ec=GEO, lw=1.0, alpha=.6))
ax.plot([QX - AQ, QX + AQ], [QY, QY], color=DIM, lw=.8); ax.plot([QX, QX], [QY - AQ, QY + AQ], color=DIM, lw=.8)
xx = np.linspace(-1, 1, 200); ax.plot(QX + AQ * xx, QY + AQ * (1 - 2 * xx ** 2), color=X, lw=3.2, zorder=5)
tt0 = .35; px_, py_ = QX + AQ * np.sin(tt0), QY + AQ * np.cos(2 * tt0); ax.plot([px_], [py_], "o", color=WH, ms=7, zorder=6)
cxx, cyx, rc = QX, QY + AQ + 1.0, .8
ax.add_patch(Circle((cxx, cyx), rc, fill=False, ec=GEO, lw=1.1)); a_ = np.pi / 2 - tt0; seta(ax, cxx, cyx, rc * np.cos(a_), rc * np.sin(a_), X1, lw=2.2, hw=.13, hl=.22)
tracej(ax, [cxx + rc * np.cos(a_), px_], [cyx + rc * np.sin(a_), py_], X1, alpha=.6)
cxy, cyy = QX - AQ - 1.2, QY
ax.add_patch(Circle((cxy, cyy), rc, fill=False, ec=GEO, lw=1.1)); a2 = 2 * tt0; seta(ax, cxy, cyy, rc * np.sin(a2) * 0 + rc * np.cos(np.pi / 2 - a2 + np.pi / 2) * 0 + rc * np.sin(a2), rc * np.cos(a2), X2, lw=2.2, hw=.13, hl=.22)
tracej(ax, [cxy + rc * np.sin(a2), px_], [cyy + rc * np.cos(a2), py_], X2, alpha=.6)
M(ax, cxx + rc + .1, cyx + .2, L("«V|\\omega»"), size=14); M(ax, cxy - rc - .1, cyy + rc, L("«V|2\\omega»"), size=14, ha="right")
seta(ax, QX - .9, QY + .75, -.25, -.25, X, lw=1.6, hw=.12, hl=.2); seta(ax, QX - .55, QY + .95, .25, .2, X, lw=1.6, hw=.12, hl=.2)
IX, IY, AI = -1.3, 1.9, .7
ax.add_patch(Rectangle((IX - AI, IY - AI), 2 * AI, 2 * AI, fill=False, ec=GEO, lw=.9, alpha=.5))
tt = np.linspace(0, 2 * np.pi, 400); ax.plot(IX + AI * np.cos(tt), IY + AI * np.sin(2 * tt), color=X, lw=2.2, zorder=5)
T(ax, IX, IY - AI - .25, "(a)", DIM, size=12, ha="center"); T(ax, QX, QY - AQ - .3, "(b)", DIM, size=12, ha="center")
col(ax, ["‹(b) ›«X1|x»=«X|A»\\,\\mathrm{sen}\\,«V|\\omega»t,\\ \\ «X2|y»=«X|A»\\cos2«V|\\omega»t",
         "‹ARCO DUPLO: ›\\cos2\\alpha=1-2\\,\\mathrm{sen}^2\\alpha",
         "«X2|y»=«X|A»(1-2\\,\\mathrm{sen}^2«V|\\omega»t)=«X|A»-2«X|A»\\,\\mathrm{sen}^2«V|\\omega»t",
         "#\\mathrm{sen}\\,«V|\\omega»t=«X1|x»/«X|A»\\Rightarrow«X2|y»=«X|A»-2«X1|x»^2/«X|A»",
         "‹PARÁBOLA: VÉRTICE ›(0,«X|A»)‹, PONTAS ›(\\pm«X|A»,-«X|A»)‹, VAI E VOLTA›",
         "‹(a) ›«X1|x»=«X|A»\\cos«V|\\omega»t,\\ «X2|y»=«X|A»\\,\\mathrm{sen}2«V|\\omega»t=2«X|A»\\,\\mathrm{sen}«V|\\omega»t\\cos«V|\\omega»t",
         "#«X2|y»^2=4«X1|x»^2(1-«X1|x»^2/«X|A»^2):\\ ‹O \"8\" DEITADO›",
         "✓ ‹MESMA RAZÃO 1:2, FASES DIFERENTES, DESENHOS DIFERENTES›"], size=21, nome="29")
salvar(fig, "29_E12-3_lissajous.jpg")

# ════════ 30 S1 · a receita de volta ════════
fig, ax = tela("A RECEITA, DE VOLTA")
ax.add_patch(FancyBboxPatch((-6.6, -2.6), 13.2, 5.0, boxstyle="round,pad=0,rounding_size=.15", fc=PANEL, ec=GEO, lw=1.4, alpha=.92, zorder=4))
tags = ["E3 · E4 · E6 · E7 · E10 · E11", "E4 · E5 · E8 · E9", "E1 · E2 · E4 · E8 · E9 · E12", "TODOS"]
for i, ((a_, b_), tg_) in enumerate(zip(rec, tags)):
    y_ = 1.75 - 1.15 * i
    ax.add_patch(Circle((-5.9, y_), .3, fc="#0A1E28", ec=TURQ, lw=1.8, zorder=5)); T(ax, -5.9, y_, str(i + 1), TURQ, size=18, ha="center", z=6)
    T(ax, -5.35, y_ + .2, a_, WH, size=21, z=6); M(ax, -5.35, y_ - .37, L(b_), size=19, z=6)
    T(ax, 6.3, y_ + .2, tg_, TURQ, size=14, ha="right", z=6)
salvar(fig, "30_S1_receita_de_volta.jpg")

# ════════ 31 S2 · gancho ════════
fig, ax = tela(None)
T(ax, 0, 3.6, "E QUANDO A ENERGIA VAZA?", WH, size=32, ha="center")
for y_, oleo_ in ((1.4, False), (-1.0, True)):
    o3d(t="bloco", x=-4.99, y=y_ + .5, w=.16, h=1.0, d=.8); o3d(t="bloco", x=-1.6, y=y_ - .04, w=6.8, h=.08, d=.8)
    xb_ = -1.6 + (1.3 if not oleo_ else .35)
    o3d(t="helice", a=[-4.9, y_ + .28], b=[xb_ - .28, y_ + .28], r=.11, n=9); o3d(t="bloco", x=xb_, y=y_ + .28, w=.56, h=.56, d=.5, mat="placa")
    borda(ax, xb_, y_ + .28, .58, .58)
    if oleo_:
        o3d(t="oleo", x=2.4, y0=y_ + .0, y1=y_ + 1.15, R=.0001, h=.001)
        o3d(t="bloco", x=2.9, y=y_ + .28, w=1.3, h=.5, d=.5, mat="oleo"); o3d(t="barra", a=[xb_ + .28, y_ + .28, 0], b=[2.6, y_ + .28, 0], r=.03)
        o3d(t="bloco", x=2.6, y=y_ + .28, w=.06, h=.44, d=.44, mat="aco")
        T(ax, 2.9, y_ + .85, "ÓLEO", GEO, size=11, ha="center")
    for s_ in (-1, 1):
        ax.plot([-1.6 + s_ * 1.3] * 2, [y_ + .75, y_ + .9], color=X, lw=1.6)
    T(ax, 4.2, y_ + .28, "NO AR: SEMPRE IGUAL" if not oleo_ else "VAI PARANDO", DIM, size=13)
ax.add_patch(FancyBboxPatch((-3.4, -3.3), 6.8, 1.0, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=TURQ, lw=1.6))
T(ax, 0, -2.55, "PRÓXIMO VÍDEO", TURQ, size=13, ha="center"); T(ax, 0, -2.95, "OSCILAÇÕES AMORTECIDAS", WH, size=19, ha="center")
salvar(fig, "31_S2_gancho_amortecido.jpg")

if LARG:
    print("LARGURA > 7,6 u:", LARG)

# ── camada Three.js: renderiza o que faltou e refaz ──
if FALTA:
    if TRES_RUN != TRES:
        for f_ in ("cena.html", "render3d.js"):
            shutil.copy(TRES / f_, TRES_RUN / f_)
    rr = subprocess.run(["node", "render3d.js", str(OUT / "three_specs"), str(OUT / "three_png"), *FALTA], cwd=TRES_RUN, capture_output=True, text=True)
    if rr.returncode:
        print(rr.stdout[-2000:], rr.stderr[-2000:]); sys.exit(1)
    os.execv(sys.executable, [sys.executable, *sys.argv])

# ── folha de contato ──
fs = sorted(p for p in OUT.glob("[0-9][0-9]_*.jpg") if not p.name.startswith("00_"))
if fs and not SO:
    th_w, th_h = 640, 360; cols = 4; rows = (len(fs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * th_w, rows * th_h), (5, 18, 26))
    for i, f in enumerate(fs):
        im = Image.open(f).resize((th_w, th_h)); sheet.paste(im, ((i % cols) * th_w, (i // cols) * th_h))
    sheet.save(OUT / "00_folha_contato_v4.jpg", quality=90); print("ok folha")
