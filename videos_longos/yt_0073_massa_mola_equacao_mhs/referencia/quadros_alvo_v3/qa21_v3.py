"""Quadros-alvo v3 (na retícula; v2 + piso de texto 19 pt, B3-2, B5-1, B4-3, S1 refeitos) do yt_0073 · FÍSICA II · EP. 01 · Massa–mola e a equação do MHS.
Amostra em matplotlib (posição, tamanho, cor). Coordenadas em unidades do Manim: 1 u = 120 px, origem no centro.
O Manim desenha com a caneta e as fontes de sempre; aqui vale a geometria e a cor.
Uso: python3 qa21_v3.py <pasta_saida> [chave ...]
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


# ── v2: tudo na retícula (1 u = 120 px, origem no centro) ──────────────
# estrutural (parede, piso, teto, estrada, eixos, origem, linha de equilíbrio, centro de roda) = coordenada INTEIRA;
# caixas (cartão, selo, moldura, painel) = bordas em múltiplos de 0,5 u; bloco = 1 u centrado na linha de equilíbrio.
COLX = 1.0                                              # coluna da conta (x = 1080 px)
LIN = [3.0 - .75 * n for n in range(9)]                 # sem selo: 3,0 · 2,25 · 1,5 · 0,75 · 0 · −0,75 · −1,5 · −2,25 · −3,0
LINS = [2.0 - .75 * n for n in range(8)]                # com selo no topo da coluna (selo de y 2,5 a 3,0): 2,0 … −3,25
PAREDE, EQ = -7, -4                                     # bancada padrão: parede x = −7, equilíbrio x = −4
AVISOS = []
PISO = 19                                               # v3 · G11: nenhum texto abaixo de 19 pt (26 px a 1080p, 13 px a 540p)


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
    ax._nome = cena or "-"
    return fig, ax


def M(ax, x, y, parts, size=30, ha="left", z=6):
    """parts: [(tex, cor)]; '@...' = texto em Space Grotesk; senão mathtext. Raiz: ('<R', cor) abre, ('R>', cor) fecha."""
    size = max(size, PISO)
    r = ax.figure.canvas.get_renderer(); ts = []
    for tex, cor in parts:
        if tex in ("<R", "R>"):
            ts.append(None)
        elif tex.startswith("@"):
            ts.append(ax.text(0, y, tex[1:], color=cor, fontsize=max(size * .78, PISO), va="baseline", weight="bold", zorder=z))
        else:
            ts.append(ax.text(0, y, f"${tex}$", color=cor, fontsize=size, va="baseline", zorder=z))
    inv = ax.transData.inverted(); ws = []
    for t, (tex, _) in zip(ts, parts):
        if t is None:
            ws.append(.36 * size / 30 if tex == "<R" else .04); continue
        bb = t.get_window_extent(r); (a0, _), (a1, _) = inv.transform([[bb.x0, 0], [bb.x1, 0]]); ws.append(a1 - a0)
    gaps = [(.09 if (a[0].startswith("@") or b[0].startswith("@")) else .02) * size / 30 for a, b in zip(parts, parts[1:])] + [0]
    tot = sum(ws) + sum(gaps[:-1])
    cx = x - tot / 2 if ha == "center" else (x - tot if ha == "right" else x)
    x_esq = cx; k = size / 30; pos = []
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
            ax.plot([x0 + .02 * k, x0 + .1 * k, x0 + .2 * k, x0 + .3 * k, p0 + .02], [y + .13 * k, y + .17 * k, y - .09 * k, top, top],
                    color=c, lw=1.6 * k, zorder=z, solid_joinstyle="miter")
            st = None
    if x_esq + tot > 7.6 or x_esq < -7.7:
        AVISOS.append(f"{ax._nome}: linha em y={y} sai da tela ({x_esq:.2f} … {x_esq + tot:.2f})")
    return x_esq, tot


def T(ax, x, y, s, cor=WH, size=20, ha="left", bold=True, z=6, alpha=1, va="center"):
    size = max(size, PISO)
    return ax.text(x, y, s, color=cor, fontsize=size, ha=ha, va=va, weight="bold" if bold else "normal", zorder=z, alpha=alpha)


def seta(ax, x0, y0, dx, dy, cor, lw=3.0, z=4, hw=.32, hl=.6):
    ax.annotate("", xy=(x0 + dx, y0 + dy), xytext=(x0, y0), zorder=z,
                arrowprops=dict(arrowstyle=f"-|>,head_width={hw},head_length={hl}", color=cor, lw=lw, shrinkA=0, shrinkB=0))


def mola(ax, x0, x1, y, n=10, amp=.17, cor=STEEL, lw=2.6, vertical=False, z=3):
    t = np.linspace(0, 1, 2 * n + 3)
    off = np.r_[0, [amp * (-1) ** i for i in range(2 * n + 1)], 0]
    if vertical:
        ax.plot(y + off, x0 + (x1 - x0) * t, color=cor, lw=lw, solid_joinstyle="round", zorder=z)
    else:
        ax.plot(x0 + (x1 - x0) * t, y + off, color=cor, lw=lw, solid_joinstyle="round", zorder=z)


def bancada(ax, piso, parede=PAREDE, eq=EQ, d=0.0, s=1.0, rot_m="m", rot_k="k", xfim=None, eq_lbl=True, ghost=None,
            kcor=KM, borda=2.4, n=10, alt_parede=None, eq_linha=True, klw=2.6):
    """piso e parede inteiros; bloco de lado s centrado em eq + d; a linha de equilíbrio passa ATRÁS do bloco (G2)."""
    xfim = xfim if xfim is not None else eq + 3
    ax.add_patch(Rectangle((parede - .16, piso), .16, alt_parede or 2, color=STEEL, zorder=3))
    ax.plot([parede, xfim], [piso, piso], color=STEEL, lw=2.2, zorder=3)
    bx = eq + d - s / 2
    mola(ax, parede, bx, piso + .5 * min(s, 1), n=n, amp=.15 * min(s, 1), lw=klw)
    if ghost is not None:
        ax.add_patch(Rectangle((eq + ghost - s / 2, piso), s, s, fill=False, ec=MAS, lw=1.4, ls=(0, (4, 3)), alpha=.45, zorder=2))
    ax.add_patch(FancyBboxPatch((bx, piso), s, s, boxstyle="round,pad=0,rounding_size=.06", fc=BLOCO, ec=MAS, lw=borda, zorder=4))
    if rot_m:
        M(ax, eq + d, piso + s / 2 - .12, [(rot_m, MAS)], size=26 * s ** .5, ha="center")
    if rot_k:
        M(ax, (parede + bx) / 2, piso + .5 * min(s, 1) + .32, [(rot_k, kcor)], size=22, ha="center")
    if eq_linha:
        ax.plot([eq, eq], [piso - .25, piso + s + .3], color=WH, lw=1.2, ls=(0, (4, 4)), alpha=.75, zorder=2)
    if eq_lbl:
        M(ax, eq, piso + s + .45, [("x", X), ("=0", WH)], size=19, ha="center")
    return bx


def vet(ax, x0, y, dx, cor, lbl, size=20, lw=2.8):
    """vetor horizontal; rótulo colado além da ponta (≤ 0,3 u, G3)."""
    if abs(dx) > 1e-6:
        seta(ax, x0, y, dx, 0, cor, lw=lw, hw=.26, hl=.5)
    tip = x0 + dx; sg = np.sign(dx) or 1
    M(ax, tip + sg * .14, y - .1, lbl, size=size, ha="left" if sg > 0 else "right")


def eixos(ax, ox, oy, L, h=1.25, rot="t", cor=DIM, roty=(("x", X),)):
    """origem num cruzamento da retícula; rótulo do eixo vertical à esquerda do topo (não disputa com chaves)."""
    ax.plot([ox, ox + L], [oy, oy], color=cor, lw=1.6, zorder=3)
    seta(ax, ox + L - .05, oy, .25, 0, cor, lw=1.6, hw=.18, hl=.35)
    ax.plot([ox, ox], [oy - h, oy + h], color=cor, lw=1.6, zorder=3)
    if roty:
        M(ax, ox - .14, oy + h - .2, list(roty), size=19, ha="right")
    if rot:
        M(ax, ox + L + .42, oy - .12, [(rot, WH)], size=20, ha="center")


def curva(ax, ox, oy, L, f, cor, lw=3.4, ls="-", alpha=1, t0=0):
    t = np.linspace(t0, L, 600)
    ax.plot(ox + t, oy + f(t), color=cor, lw=lw, ls=ls, alpha=alpha, zorder=4, solid_capstyle="round")


def chave_h(ax, x0, x1, y, cor, lbl_parts=None, cima=True, size=22):
    d = .14 if cima else -.14
    ax.plot([x0, x0, x1, x1], [y - d, y, y, y - d], color=cor, lw=1.8, zorder=5)
    ax.plot([(x0 + x1) / 2] * 2, [y, y + d * .8], color=cor, lw=1.8, zorder=5)
    if lbl_parts:
        M(ax, (x0 + x1) / 2, y + (.3 if cima else -.5), lbl_parts, size=size, ha="center")


def chave_v(ax, x, y0, y1, cor, lbl_parts=None, size=22, lado=-1):
    d = .14 * lado
    ax.plot([x - d, x, x, x - d], [y0, y0, y1, y1], color=cor, lw=1.8, zorder=5)
    ax.plot([x, x + d * .8], [(y0 + y1) / 2] * 2, color=cor, lw=1.8, zorder=5)
    if lbl_parts:
        M(ax, x + .25 * lado, (y0 + y1) / 2 - .1, lbl_parts, size=size, ha="left" if lado > 0 else "right")


def _meio(v, lado):
    """arredonda para o múltiplo de 0,5 u mais próximo sem comer a folga mínima de 0,15 u."""
    r = round(v * 2) / 2
    if lado < 0 and r > v - .15: r -= .5
    if lado > 0 and r < v + .15: r += .5
    return r


def moldura_em(ax, x0, y, parts, size=30, cor=MOLD):
    """G6: moldura de 1 u de altura com bordas em múltiplos de 0,5 u; a linha se acomoda no centro da caixa
    (centro = múltiplo de 0,5 u logo abaixo de y + 0,15; baseline = centro − 0,15 u). Folga lateral ≥ 0,15 u, arredondada para 0,5 u. Devolve a caixa."""
    yc = np.floor((y + .15) * 2) / 2; yb = yc - .15 * size / 30
    x_, tot = M(ax, x0, yb, parts, size=size)
    x_a, x_b = _meio(x_ - .15, -1), _meio(x_ + tot + .15, 1)
    ax.add_patch(FancyBboxPatch((x_a, yc - .5), x_b - x_a, 1.0, boxstyle="round,pad=0,rounding_size=.1", fill=False, ec=cor, lw=1.8, zorder=5))
    return x_a, yc - .5, x_b, yc + .5


def caixa(ax, x0, y0, x1, y1, ec, fc="#081A22", lw=1.8, z=7, r=.1):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw, zorder=z))


def selo(ax, x0, y0, x1, txt, borda, size=15):
    """selo de 0,5 u de altura, bordas em múltiplos de 0,5 u (x0, x1, y0 dados)."""
    caixa(ax, x0, y0, x1, y0 + .5, borda)
    T(ax, (x0 + x1) / 2, y0 + .25, txt, WH, size=size, ha="center", z=8)


def selo_topo(ax):
    """G5: selo no topo da coluna, borda de cima em y = 3; a coluna desce para LINS."""
    selo(ax, COLX, 2.5, COLX + 5.0, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ, size=14)


def cartao_em(ax, parts, ok=True):
    """G5: cartão ENSINO MÉDIO sempre no mesmo lugar: x 4…7, y −3…−2 (canto inferior direito)."""
    caixa(ax, 4, -3, 7, -2, GEO, fc="#0A1E28", lw=1.4)
    T(ax, 4.18, -2.22, "ENSINO MÉDIO", GEO, size=10, z=8)
    M(ax, 4.2, -2.78, parts, size=19, z=8)
    if ok:
        T(ax, 6.72, -2.62, "✓", TURQ, size=20, ha="center", z=8)


def coluna(ax, linhas, base=LIN, size=30):
    """linhas: lista de parts (ou (parts, size)); devolve (x, tot) de cada uma."""
    out = []
    for i, l in enumerate(linhas):
        p, s_ = (l if isinstance(l, tuple) else (l, size))
        out.append(M(ax, COLX, base[i], p, size=s_))
    return out


def salvar(fig, nome):
    if SO and nome.split("_")[0] not in SO:
        plt.close(fig); return
    fig.savefig(OUT / nome, dpi=100, pil_kwargs={"quality": 93}); plt.close(fig); print("ok", nome)


cosq = lambda t: np.cos(np.pi * t / 2)        # 1 u no eixo t = T/4
senq = lambda t: np.sin(np.pi * t / 2)
CK = ("\\ \\checkmark", TURQ)                  # ✓ sempre turquesa (G9)
RAIZ_MK = [("<R", WH), ("m", MAS), ("/", WH), ("k", KM), ("R>", WH)]
RAIZ_KM = [("<R", WH), ("k", KM), ("/", WH), ("m", MAS), ("R>", WH)]

# ════════ 01 H1 · gancho frio (os três cruzam o centro juntos) ════════
fig, ax = tela(None)
T(ax, 0, 3.0, "QUEM CHEGA PRIMEIRO?", WH, size=30, ha="center")
for piso, A, cor, nome in [(1, .5, X1, "PUXÃO 1"), (-1, 1.0, X, "PUXÃO 2"), (-3, 1.5, X2, "PUXÃO 3")]:
    bancada(ax, piso, eq=-1, d=0.0, ghost=A, rot_k=None, eq_lbl=False, xfim=3, alt_parede=1.5)
    seta(ax, -1, piso + 1.3, -.7 * A, 0, VEL, lw=2.6, hw=.22, hl=.42)
    M(ax, -.86, piso + 1.2, [("v", VEL)], size=18)                    # colado à cauda (C2)
    chave_h(ax, -1, -1 + A, piso - .22, cor, cima=False)
    T(ax, 4, piso + .5, nome, cor, size=17)
salvar(fig, "01_H1_tres_blocos.jpg")

# ════════ 03 H2 · cartão final do trailer (a bancadinha fica no canto e segue na A1) ════════
def bancadinha(ax):
    bancada(ax, -3, parede=-7, eq=-5.5, d=.5, s=.5, rot_m=None, rot_k=None, eq_lbl=False, xfim=-4, borda=1.8, n=7, alt_parede=1)
fig, ax = tela(None)
T(ax, 0, 1.5, "FÍSICA II", WH, size=66, ha="center")
T(ax, 0, .5, "OSCILAÇÕES · ONDAS · FLUIDOS · TERMODINÂMICA", WH, size=26, ha="center")
T(ax, 0, -.25, "DO BLOCO NA MOLA AO MOTOR TÉRMICO", TURQ, size=26, ha="center")
T(ax, 0, -1.0, "13 MÓDULOS · TEORIA E EXERCÍCIOS", DIM, size=16, ha="center", bold=False)
bancadinha(ax)
salvar(fig, "03_H2_cartao_curso.jpg")

# ════════ 04 A1 · bem-vindos (C4) ════════
fig, ax = tela(None, wm=False)
lg = np.asarray(LOGO); hl_ = 1.0; wl_ = hl_ * LOGO.width / LOGO.height
ax.imshow(lg, extent=(-wl_ / 2, wl_ / 2, 2.0, 3.0), zorder=6)
T(ax, 0, 1.5, "BEM-VINDOS AO PARALLAX LAB", WH, size=30, ha="center")
T(ax, 0, .75, "FÍSICA II · EP. 01", TURQ, size=20, ha="center")
T(ax, 0, 0, "MASSA–MOLA E A EQUAÇÃO DO MHS", WH, size=44, ha="center")
selo(ax, -4.5, -1.25, -1.5, "ENSINO MÉDIO", GEO, size=16)
seta(ax, -1.25, -1.0, 1.0, 0, WH, lw=2, hw=.2, hl=.4)
selo(ax, 0, -1.25, 3.5, "ENSINO SUPERIOR", TURQ, size=16)
# fileira própria dos compromissos, com ícones de linha
ix = -1.5                                   # ícone 1: coluna de três traços com ✓
for k_ in range(3):
    ax.plot([ix - .25, ix + .15], [-2.3 - .2 * k_] * 2, color=WH, lw=2)
T(ax, ix + .38, -2.5, "✓", TURQ, size=18, ha="center")
T(ax, ix + .75, -2.5, "A CONTA INTEIRA NA TELA", WH, size=17)
fx = 3.5                                    # ícone 2: folha com três itens
caixa(ax, fx - .3, -2.85, fx + .2, -2.15, WH, fc="none", lw=1.6, z=6, r=.04)
for k_ in range(3):
    ax.plot([fx - .2, fx + .1], [-2.32 - .18 * k_] * 2, color=WH, lw=1.4)
T(ax, fx + .45, -2.5, "EXERCÍCIOS EM TODO MÓDULO", WH, size=17)
bancadinha(ax)
salvar(fig, "04_A1_bem_vindos.jpg")

# ════════ 05 R1 · como você viu no ensino médio (C5) ════════
fig, ax = tela("O QUE VOCÊ JÁ SABE")
caixa(ax, -5, -3, 3, 2.5, GEO, fc="#0A1E28", lw=2, z=5, r=.15)
T(ax, -1, 1.9, "COMO VOCÊ VIU NO ENSINO MÉDIO", WH, size=22, ha="center", z=8)
M(ax, -1, .6, [("F", FC), ("=", WH), ("k", KM), ("\\,x", X)], size=44, ha="center", z=8)
M(ax, -1, -.65, [("x", X), ("=", WH), ("A", X), ("\\,\\cos(", WH), ("\\omega", VEL), ("t", WH), ("+", WH), ("\\phi", ANG), (")", WH)], size=44, ha="center", z=8)
M(ax, -1, -1.95, [("T", VEL), ("=2\\pi", WH)] + RAIZ_MK, size=44, ha="center", z=8)
selo(ax, 4, 2, 7, "ENSINO SUPERIOR", TURQ, size=16)
T(ax, 5.5, 1.4, "DE ONDE ISSO VEM?", WH, size=24, ha="center")
salvar(fig, "05_R1_ensino_medio.jpg")

# ════════ 05b B1-1 · a bancada (C6; sem gráfico: piso y = 0, eixo x em y = −1) ════════
def eixo_x(ax, y=-1, x0=-7, x1=-.5, eq=EQ):
    ax.plot([x0, x1], [y, y], color=X, lw=1.8, zorder=3); seta(ax, x1 - .05, y, .25, 0, X, lw=1.8, hw=.18, hl=.35)
    for xi in np.arange(x0 + 1, x1, .5):
        ax.plot([xi, xi], [y - .08 if xi % 1 else y - .14, y + .08 if xi % 1 else y + .14], color=X, lw=1.2, zorder=3)
    M(ax, x1 + .45, y - .1, [("x", X)], size=20, ha="center")
    M(ax, eq - .12, y + .2, [("0", WH)], size=18, ha="right")
fig, ax = tela("A BANCADA")
bancada(ax, 0)
eixo_x(ax)
T(ax, -2.5, .25, "SEM ATRITO", DIM, size=12, bold=False)
T(ax, -5.5, 1.05, "MOLA IDEAL", DIM, size=12, ha="center", bold=False)
coluna(ax, [[("x", X), ("@: POSIÇÃO A PARTIR DO EQUILÍBRIO", WH)],
            [("x", X), (">0", WH), ("@: À DIREITA;", WH), ("x", X), ("<0", WH), ("@: À ESQUERDA", WH)],
            [("@SEM ATRITO; MOLA IDEAL (SEM MASSA)", WH)]], size=28)
salvar(fig, "05b_B1-1_bancada.jpg")

# ════════ 06 B1-2 · lei de Hooke (C6) ════════
fig, ax = tela("A LEI DE HOOKE")
bancada(ax, 0, d=1.0, eq_lbl=False)
eixo_x(ax)
vet(ax, EQ, 2.25, 1.0, X, [("x", X), (">0", WH)], size=20)
vet(ax, EQ + 1, 1.6, -1.0, FC, [("F", FC)], size=22, lw=3.2)
caixa(ax, -2.0, .25, -1.0, .75, STEEL, fc="#14232E", lw=1.6, z=4, r=.06)            # dinamômetro
ax.plot([-2.5, -2.0], [.5, .5], color=STEEL, lw=1.6, zorder=4); T(ax, -1.5, .5, "6,0 N", WH, size=11, ha="center", z=6)
chave_h(ax, EQ, EQ + 1, -1.4, X, [("0{,}030\\ \\mathrm{m}", X)], cima=False, size=19)
coluna(ax, [[("F", FC), ("=-", WH), ("k", KM), ("\\,x", X)],
            [("x", X), (">0\\Rightarrow", WH), ("F", FC), ("<0;\\quad", WH), ("x", X), ("<0\\Rightarrow", WH), ("F", FC), (">0", WH)],
            [("k", KM), ("=|", WH), ("F", FC), ("|\\,/\\,|", WH), ("x", X), ("|", WH)],
            [("k", KM), ("=6{,}0\\ \\mathrm{N}\\,/\\,0{,}030\\ \\mathrm{m}", WH)],
            [("k", KM), ("=200\\ \\mathrm{N/m}", WH)],
            ([("k", KM), ("@: NEWTONS POR METRO DE DEFORMAÇÃO", WH)], 27)])
cartao_em(ax, [("F", FC), ("=-", WH), ("k", KM), ("\\,x", X)])
salvar(fig, "06_B1-2_hooke.jpg")

# ════════ 07 B1-3 · Newton e a definição de MHS (C7) ════════
fig, ax = tela("A DEFINIÇÃO DE MHS")
bancada(ax, 1, d=1.0, eq_lbl=False)
vet(ax, EQ, 2.45, 1.0, X, [("x", X)], lw=2.6)
vet(ax, EQ + 1, 2.95, -.75, ACC, [("a", ACC)], lw=2.6)
vet(ax, EQ + 1, .55, -1.0, FC, [("F", FC)], lw=3)
ox, oy = -3, -2
ax.plot([ox - 2.25, ox + 2.25], [oy, oy], color=DIM, lw=1.6); ax.plot([ox, ox], [oy - 1.25, oy + 1.25], color=DIM, lw=1.6)
seta(ax, ox + 2.2, oy, .25, 0, DIM, lw=1.6, hw=.18, hl=.35)
M(ax, ox + 2.7, oy - .12, [("x", X)], size=20, ha="center"); M(ax, ox - .14, oy + 1.05, [("a", ACC)], size=20, ha="right")
xs = np.linspace(-1.6, 1.6, 10); ax.plot(ox + xs, oy - .75 * xs, color=ACC, lw=2.4)
ax.add_patch(Circle((ox + 1, oy - .75), .09, color=WH, zorder=6))                 # estado da bancada (x = 1 u)
# chave de inclinação: degrau de 1 u na horizontal e k/m na vertical, encostado na reta
ax.plot([ox + .5, ox + 1.5], [oy - .375] * 2, color=WH, lw=1.4); ax.plot([ox + 1.5] * 2, [oy - .375, oy - 1.125], color=WH, lw=1.4)
M(ax, ox + 1.0, oy - .25, [("1", WH)], size=17, ha="center")
M(ax, ox + 1.65, oy - .85, [("-", WH), ("k", KM), ("/", WH), ("m", MAS)], size=19)
T(ax, ox + 1.65, oy - .4, "INCLINAÇÃO", DIM, size=11, bold=False)
r_ = coluna(ax, [[("\\Sigma F", FC), ("=", WH), ("m", MAS), ("\\,a", ACC)],
                 [("-", WH), ("k", KM), ("\\,x", X), ("=", WH), ("m", MAS), ("\\,a", ACC)],
                 [("a", ACC), ("=-(", WH), ("k", KM), ("/", WH), ("m", MAS), (")\\,", WH), ("x", X)]])
moldura_em(ax, COLX, LIN[4], [("@MHS:", MOLD), ("a", ACC), ("=-(", WH), ("@CONSTANTE", WH), (")\\cdot", WH), ("x", X)])
salvar(fig, "07_B1-3_definicao_mhs.jpg")

# ════════ 07b B1-4 · a equação diferencial + a curva que se dobra (C8, desenho novo) ════════
fig, ax = tela("A EQUAÇÃO DO MHS")
t0 = 4.2; d0 = float(cosq(t0))
bancada(ax, 1, d=d0, eq_lbl=False)
vet(ax, EQ + d0, 2.45, -.75 * d0, ACC, [("a", ACC)], lw=2.6)
ox, oy, L = -7, -2, 6
eixos(ax, ox, oy, L)
curva(ax, ox, oy, L, cosq, X)
# cursor do instante (bloco à direita): tangente tracejada e a curva se afastando dela, para baixo
x1_ = -np.pi / 2 * np.sin(np.pi * t0 / 2)
tt = np.array([t0 - .2, t0 + .75]); ax.plot(ox + tt, oy + d0 + x1_ * (tt - t0), color=WH, lw=1.4, ls=(0, (4, 3)), zorder=5)
ax.add_patch(Circle((ox + t0, oy + d0), .09, color=WH, zorder=7))
te = t0 + .6; yt, yc = d0 + x1_ * (te - t0), float(cosq(te))
seta(ax, ox + te + .12, oy + yt - .06, 0, (yc - yt) + .12, ACC, lw=2.4, hw=.15, hl=.3, z=6)
ax.plot([ox + t0] * 2, [oy, oy + d0], color=WH, lw=1, ls=":", zorder=3)
T(ax, ox + 2.2, oy + 1.45, "a = d²x/dt²: QUANTO A CURVA SE DOBRA", ACC, size=13)
coluna(ax, [[("a", ACC), ("=", WH), ("d^2x/dt^2", ACC)],
            [("d^2x/dt^2", ACC), ("=-(", WH), ("k", KM), ("/", WH), ("m", MAS), (")\\,", WH), ("x", X)],
            [("k", KM), ("/", WH), ("m", MAS), (">0\\Rightarrow", WH), ("\\omega^2", VEL), ("=", WH), ("k", KM), ("/", WH), ("m", MAS)],
            [("[", WH), ("k", KM), ("/", WH), ("m", MAS), ("]=(\\mathrm{N/m})/\\mathrm{kg}", WH)],
            [("=(\\mathrm{kg\\cdot m/s^2})/(\\mathrm{m\\cdot kg})=1/\\mathrm{s^2}", WH)]])
moldura_em(ax, COLX, LIN[6], [("@EQUAÇÃO DO MHS:", MOLD), ("d^2x/dt^2", ACC), ("=-", WH), ("\\omega^2", VEL), ("\\,x", X)])
salvar(fig, "07b_B1-4_curvatura.jpg")

# ════════ 08 B2-1 · a roda das derivadas (C9) ════════
fig, ax = tela("QUEM RESOLVE A EQUAÇÃO?")
cx, cy = -4, .5                                 # painéis 2 × 1 u com bordas em múltiplos de 0,5 u
pos = [(cx, cy + 2.0, "\\cos", lambda t: np.cos(t)), (cx + 2.5, cy, "-\\mathrm{sen}", lambda t: -np.sin(t)),
       (cx, cy - 2.0, "-\\cos", lambda t: -np.cos(t)), (cx - 2.5, cy, "\\mathrm{sen}", lambda t: np.sin(t))]
nome_xy = [(0, .62, "center"), (.5, .62, "center"), (0, -.85, "center"), (-.5, .62, "center")]
for k_, (px, py, nome, f) in enumerate(pos):
    caixa(ax, px - 1.0, py - .5, px + 1.0, py + .5, "#1A4A58", fc="#0A1E28", lw=1.2, z=3, r=.08)
    t = np.linspace(0, 2 * np.pi, 200); ax.plot(px - .85 + 1.7 * t / (2 * np.pi), py + .32 * f(t), color=X, lw=2.2, zorder=4)
    ax.plot([px - .85, px + .85], [py, py], color=DIM, lw=.8, zorder=4)
    dx_, dy_, ha_ = nome_xy[k_]; M(ax, px + dx_, py + dy_, [(nome, WH)], size=20, ha=ha_)
# setas da roda: da borda lateral de um painel ao canto interno do seguinte, param 0,15 u antes das bordas (C9)
TP, RP, BP, LP = pos[0][:2], pos[1][:2], pos[2][:2], pos[3][:2]
cant = [((TP[0] + 1.15, TP[1]), (RP[0] - .5, RP[1] + .65)), ((RP[0] - .5, RP[1] - .65), (BP[0] + 1.15, BP[1])),
        ((BP[0] - 1.15, BP[1]), (LP[0] + .5, LP[1] - .65)), ((LP[0] + .5, LP[1] + .65), (TP[0] - 1.15, TP[1]))]
RAD = -0.3
for i_, (p1, p2) in enumerate(cant):
    lit = i_ < 2
    ax.add_patch(FancyArrowPatch(p1, p2, connectionstyle=f"arc3,rad={RAD}", arrowstyle="-|>,head_width=.18,head_length=.35", mutation_scale=20,
                                 color=TURQ if lit else DIM, lw=2.4 if lit else 1.4, zorder=5, shrinkA=0, shrinkB=0))
    dx_, dy_ = p2[0] - p1[0], p2[1] - p1[1]
    mx_, my_ = (p1[0] + p2[0]) / 2 + .5 * RAD * dy_, (p1[1] + p2[1]) / 2 - .5 * RAD * dx_      # meio do arco
    ux, uy = mx_ - cx, my_ - cy; n_ = np.hypot(ux, uy)
    M(ax, mx_ + .4 * ux / n_, my_ + .4 * uy / n_ - .1, [("d/dt", TURQ if lit else DIM)], size=16, ha="center")
T(ax, cx, cy, "DUAS DERIVADAS = MEIA VOLTA", TURQ, size=11, ha="center")
coluna(ax, [([("@QUEM, DERIVADO DUAS VEZES, VOLTA COM", WH), ("-\\omega^2", VEL), ("?", WH)], 26),
            [("x", X), ("=\\cos(", WH), ("\\omega", VEL), ("t)", WH)],
            [("dx/dt", VEL), ("=-", WH), ("\\omega", VEL), ("\\,\\mathrm{sen}(", WH), ("\\omega", VEL), ("t)", WH)],
            [("d^2x/dt^2", ACC), ("=-", WH), ("\\omega", VEL), ("\\cdot", WH), ("\\omega", VEL), ("\\,\\cos(", WH), ("\\omega", VEL), ("t)", WH)],
            [("=-", WH), ("\\omega^2", VEL), ("\\,\\cos(", WH), ("\\omega", VEL), ("t)=-", WH), ("\\omega^2", VEL), ("\\,x", X), CK],
            ([("x", X), ("=\\mathrm{sen}(", WH), ("\\omega", VEL), ("t):\\ ", WH), ("d^2x/dt^2", ACC), ("=-", WH), ("\\omega^2", VEL), ("\\,\\mathrm{sen}(", WH), ("\\omega", VEL), ("t)", WH), CK], 27)])
salvar(fig, "08_B2-1_roda_derivadas.jpg")

# ════════ 09 B2-2 · a solução geral (C10: φ = +π/6, a cheia ADIANTA) ════════
fig, ax = tela("A SOLUÇÃO GERAL")
PH = np.pi / 6
d0 = float(np.cos(PH))
bancada(ax, 1, d=d0, eq_lbl=False)
ox, oy, L = -7, -2, 6
eixos(ax, ox, oy, L)
curva(ax, ox, oy, L, cosq, X, lw=1.6, ls=(0, (5, 4)), alpha=.55)                   # tracejada: φ = 0
fph = lambda t: np.cos(np.pi * t / 2 + PH)
curva(ax, ox, oy, L, fph, X, lw=3.4)
tpk = 4 - PH / (np.pi / 2)                                                          # pico da cheia: T/12 antes do da tracejada
ax.plot([ox + tpk] * 2, [oy, oy + 1], color=X, lw=1, ls=":"); ax.plot([ox + 4] * 2, [oy, oy + 1], color=X, lw=1, ls=":", alpha=.6)
seta(ax, ox + 4, oy + 1.3, tpk - 4, 0, ANG, lw=2, hw=.13, hl=.22)
M(ax, ox + 4.15, oy + 1.2, [("\\phi/\\omega", ANG)], size=19)
chave_v(ax, ox - .2, oy, oy + 1, X, [("A", X)], lado=-1)
ax.add_patch(Circle((ox, oy + d0), .09, color=WH, zorder=6))                         # t = 0: x = A cos φ ≈ 0,87 A
T(ax, ox + 6.15, oy - 1.0, "TRACEJADA: φ = 0", DIM, size=11, bold=False)
coluna(ax, [[("x(t)", X), ("=", WH), ("A", X), ("\\,\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)],
            [("dx/dt", VEL), ("=-", WH), ("A", X), ("\\omega", VEL), ("\\,\\mathrm{sen}(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)],
            [("d^2x/dt^2", ACC), ("=-", WH), ("A", X), ("\\omega^2", VEL), ("\\,\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)],
            [("=-", WH), ("\\omega^2", VEL), ("\\cdot", WH), ("A", X), ("\\,\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")=-", WH), ("\\omega^2", VEL), ("\\,x", X), CK],
            ([("A", X), ("@: AMPLITUDE (m)", WH)], 27),
            ([("\\omega", VEL), ("=", WH)] + RAIZ_KM + [("@: FREQUÊNCIA ANGULAR (rad/s)", WH)], 27),
            ([("\\phi", ANG), ("@: CONSTANTE DE FASE (rad)", WH)], 27)])
cartao_em(ax, [("x", X), ("=", WH), ("A", X), ("\\,\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)])
salvar(fig, "09_B2-2_solucao_geral.jpg")

# ════════ 10 B2-3 · duas constantes (C11) ════════
fig, ax = tela("POR QUE DUAS CONSTANTES")
selo_topo(ax)
for piso, tipo in [(1, 0), (-2, 1)]:
    d_ = 1.0 if tipo == 0 else 0.0
    bancada(ax, piso, eq=-5, d=d_, rot_k=None, eq_lbl=False, xfim=-3.5, n=8, alt_parede=1.5)
    gx, gy = -3, piso + .5
    ax.plot([gx, gx + 3.25], [gy, gy], color=DIM, lw=1.2); ax.plot([gx, gx], [gy - .75, gy + .75], color=DIM, lw=1.2)
    tt = np.linspace(0, 3.0, 300)
    ax.plot(gx + tt, gy + .6 * (np.cos(np.pi * tt / 1.5) if tipo == 0 else np.sin(np.pi * tt / 1.5)), color=X, lw=2.6)
    ax.add_patch(Circle((gx, gy + (.6 if tipo == 0 else 0)), .08, color=WH, zorder=6))      # cursor em t = 0, junto do bloco
    if tipo == 1:
        seta(ax, -5, piso + 1.3, .6, 0, VEL, lw=2.4, hw=.15, hl=.3); M(ax, -4.26, piso + 1.2, [("v_0", VEL)], size=18)
s27 = 25
coluna(ax, [([("@SOLTO DO REPOUSO EM", WH), ("x", X), ("=", WH), ("A", X), ("@:", WH)], s27),
            ([("x(0)", X), ("=", WH), ("A", X), ("\\,\\cos", WH), ("\\phi", ANG), ("=", WH), ("A", X), ("\\Rightarrow\\cos", WH), ("\\phi", ANG), ("=1\\Rightarrow", WH), ("\\phi", ANG), ("=0", WH)], s27),
            ([("v(0)", VEL), ("=-", WH), ("A", X), ("\\omega", VEL), ("\\,\\mathrm{sen}\\,0=0", WH), CK, ("\\Rightarrow", WH), ("x", X), ("=", WH), ("A", X), ("\\,\\cos(", WH), ("\\omega", VEL), ("t)", WH)], s27),
            ([("@PETELECO NO CENTRO,", WH), ("v_0", VEL), (">0", WH), ("@:", WH)], s27),
            ([("x(0)", X), ("=", WH), ("A", X), ("\\,\\cos", WH), ("\\phi", ANG), ("=0\\Rightarrow", WH), ("\\phi", ANG), ("=\\pm\\pi/2", WH)], s27),
            ([("v(0)", VEL), ("=-", WH), ("A", X), ("\\omega", VEL), ("\\,\\mathrm{sen}\\,", WH), ("\\phi", ANG), ("=", WH), ("v_0", VEL), (">0\\Rightarrow\\mathrm{sen}\\,", WH), ("\\phi", ANG), ("<0\\Rightarrow", WH), ("\\phi", ANG), ("=-\\pi/2", WH)], 23),
            ([("A", X), ("\\omega", VEL), ("=", WH), ("v_0", VEL), ("\\Rightarrow", WH), ("A", X), ("=", WH), ("v_0", VEL), ("/", WH), ("\\omega", VEL)], s27),
            ([("x", X), ("=(", WH), ("v_0", VEL), ("/", WH), ("\\omega", VEL), (")\\cos(", WH), ("\\omega", VEL), ("t-\\pi/2)=(", WH), ("v_0", VEL), ("/", WH), ("\\omega", VEL), (")\\,\\mathrm{sen}(", WH), ("\\omega", VEL), ("t)", WH)], s27)],
       base=LINS)
salvar(fig, "10_B2-3_duas_constantes.jpg")

# ════════ 11 B3-1 · período (C12) ════════
fig, ax = tela("PERÍODO E FREQUÊNCIA")
bancada(ax, 1, d=1.0, eq_lbl=False)
ox, oy, L = -7, -2, 6
eixos(ax, ox, oy, L); curva(ax, ox, oy, L, cosq, X)
chave_h(ax, ox, ox + 4, oy + 1.3, VEL, lbl_parts=[("T", VEL), ("@= 4 QUADRADINHOS", DIM)], size=20)
ax.add_patch(Circle((ox, oy + 1), .09, color=WH, zorder=6)); ax.add_patch(Circle((ox + 4, oy + 1), .09, color=WH, zorder=6))
coluna(ax, [[("@O", WH), ("\\cos", WH), ("@SE REPETE A CADA", WH), ("2\\pi", WH)],
            [("\\omega", VEL), ("(t+", WH), ("T", VEL), (")+", WH), ("\\phi", ANG), ("=", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), ("+2\\pi", WH)],
            [("\\omega", VEL), ("T", VEL), ("=2\\pi\\Rightarrow", WH), ("T", VEL), ("=2\\pi/", WH), ("\\omega", VEL)],
            [("T", VEL), ("=2\\pi", WH)] + RAIZ_MK,
            [("f", VEL), ("=1/", WH), ("T", VEL), ("=", WH), ("\\omega", VEL), ("/2\\pi\\qquad[", WH), ("f", VEL), ("]=1/\\mathrm{s}=\\mathrm{Hz}", WH)],
            [("\\omega", VEL), ("=2\\pi", WH), ("f", VEL)]])
cartao_em(ax, [("T", VEL), ("=2\\pi", WH)] + RAIZ_MK)
salvar(fig, "11_B3-1_periodo.jpg")

# ════════ 11b B3-3 · massa e mola (C14; sem alvo na v1) ════════
fig, ax = tela("MASSA E MOLA")
bancada(ax, 1, d=1.0, eq_lbl=False)
bancada(ax, -2, d=1.0, s=1.5, rot_m="4m", borda=3.6, eq_lbl=False, alt_parede=2)
T(ax, -6.5, .5, "IDA E VOLTA EM T", DIM, size=19, bold=False)
T(ax, -6.5, -2.5, "IDA E VOLTA EM 2T", DIM, size=19, bold=False)
coluna(ax, [[("k", KM), ("=200\\ \\mathrm{N/m},\\quad", WH), ("m", MAS), ("=0{,}50\\ \\mathrm{kg}", WH)],
            [("\\omega", VEL), ("=\\sqrt{200/0{,}50}=\\sqrt{400}=20\\ \\mathrm{rad/s}", WH)],
            [("f", VEL), ("=20/2\\pi\\approx 20/6{,}28\\approx 3{,}18\\ \\mathrm{Hz}", WH)],
            [("T", VEL), ("=1/", WH), ("f", VEL), ("\\approx 0{,}314\\ \\mathrm{s}", WH)],
            [("m", MAS), (r"\times 4\Rightarrow", WH), ("T", VEL), (r"\times 2;\quad", WH), ("k", KM), (r"\times 4\Rightarrow", WH), ("T", VEL), (r"\div 2", WH)]])
salvar(fig, "11b_B3-3_massa_mola.jpg")

# ════════ 12 B3-2 · isocronismo (v3 C1: eq = −4, A = 0,4/0,8/1,2 u; o bloco nunca chega à parede; gráfico de 2 u) ════════
fig, ax = tela("O PUXÃO NÃO IMPORTA")
selo_topo(ax)
ax.add_patch(Rectangle((-7.16, -2), .16, 5, color=STEEL, zorder=3))                # parede única, de y = −2 a 3
ax.plot([-4, -4], [-2.25, 3.1], color=WH, lw=1.2, ls=(0, (4, 4)), alpha=.75, zorder=2)     # equilíbrio único, x = −4
for piso, A, cor in [(2, .4, X1), (0, .8, X), (-2, 1.2, X2)]:
    bancada(ax, piso, eq=-4, d=A, rot_k=None, eq_lbl=False, xfim=-2, n=7, eq_linha=False, alt_parede=.01)
    chave_h(ax, -4, -4 + A, piso - .2, cor, cima=False)
ox, oy, L = -2, 0, 2.0
eixos(ax, ox, oy, L, h=1.6, roty=None, rot=None); M(ax, ox + L + .1, oy - .5, [("t", WH)], size=20, ha="center")
for A, cor in [(.4, X1), (.8, X), (1.2, X2)]:
    curva(ax, ox, oy, 2.0, lambda t, A=A: A * cosq(t), cor, lw=2.8)
ax.add_patch(Circle((ox + 1, oy), .09, color=WH, zorder=7))                          # o zero em t = 1 quadradinho, igual para os três
T(ax, -.5, -1.75, "MESMO ZERO,", DIM, size=19, ha="center", bold=False); T(ax, -.5, -2.1, "NO MESMO INSTANTE", DIM, size=19, ha="center", bold=False)
coluna(ax, [[("T", VEL), ("=2\\pi", WH)] + RAIZ_MK + [("@: CADÊ O", WH), ("A", X), ("?", WH)],
            [("@PUXÃO ×2 ⇒", WH), ("F", FC), (r"\times 2\Rightarrow", WH), ("a", ACC), (r"\times 2", WH)],
            ([("@CAMINHO ×2 COM ACELERAÇÃO ×2 ⇒ MESMO TEMPO", WH)], 26),
            [("d^2(2", WH), ("x", X), (")/dt^2=2(-", WH), ("\\omega^2", VEL), ("\\,x", X), (")=-", WH), ("\\omega^2", VEL), ("(2", WH), ("x", X), (")", WH), CK]],
       base=LINS)
moldura_em(ax, COLX, LINS[4], [("@ISOCRONISMO:", MOLD), ("T", VEL), ("@NÃO DEPENDE DE", WH), ("A", X)], size=28)
M(ax, COLX, LINS[5] - .25, [("m", MAS), ("=1{,}0\\ \\mathrm{kg},\\quad", WH), ("k", KM), ("=10\\ \\mathrm{N/m}:", WH)], size=26)
M(ax, COLX, LINS[6] - .25, [("T", VEL), ("=2\\pi\\sqrt{1{,}0/10}=2\\pi\\sqrt{0{,}10}\\approx 2\\pi\\cdot 0{,}316\\approx 1{,}99\\ \\mathrm{s}", WH)], size=26)
salvar(fig, "12_B3-2_isocronismo.jpg")

# ════════ 13 B4-1 · x, v, a (C15) ════════
def rot_pontas(ax, ox, oy, L, fs):
    for f, cor, nome in fs:
        M(ax, ox + L + .12, oy + float(f(L)) - .1, [(nome, cor)], size=19)
fig, ax = tela("RELAÇÃO ENTRE x, v E a")
bancada(ax, 1, d=0.0, eq_lbl=False)
vet(ax, EQ, 2.45, -1.0, VEL, [("v_{max}", VEL)])
ox, oy, L = -7, -2, 6.25
eixos(ax, ox, oy, L, roty=None, rot=None); M(ax, ox + L + .25, oy - .5, [("t", WH)], size=20, ha="center")
fx, fv, fa = cosq, (lambda t: -senq(t)), (lambda t: -cosq(t))
curva(ax, ox, oy, L, fx, X); curva(ax, ox, oy, L, fv, VEL, lw=2.6); curva(ax, ox, oy, L, fa, ACC, lw=2.6)
rot_pontas(ax, ox, oy, L, [(fx, X, "x"), (fv, VEL, "v"), (fa, ACC, "a")])
ax.plot([ox + 1] * 2, [oy - 1.25, oy + 1.25], color=WH, lw=1.4, zorder=3)            # cursor (atrás dos textos)
for yy, cc in [(0, X), (-1, VEL), (0, ACC)]:
    ax.add_patch(Circle((ox + 1, oy + yy), .08, color=cc, zorder=7))
T(ax, ox + 1.15, oy + 1.5, "CENTRO: a = 0, |v| MÁXIMA", DIM, size=12, bold=False)
coluna(ax, [[("x(t)", X), ("=", WH), ("A", X), ("\\,\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)],
            [("v(t)", VEL), ("=-", WH), ("A", X), ("\\omega", VEL), ("\\,\\mathrm{sen}(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")", WH)],
            [("a(t)", ACC), ("=-", WH), ("A", X), ("\\omega^2", VEL), ("\\,\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), (")=-", WH), ("\\omega^2", VEL), ("\\,x(t)", X)],
            ([("@NA PONTA", WH), ("(", WH), ("x", X), ("=\\pm", WH), ("A", X), ("):\\ ", WH), ("v", VEL), ("=0,\\ |", WH), ("a", ACC), ("|=", WH), ("A", X), ("\\omega^2", VEL)], 27),
            ([("@NO CENTRO", WH), ("(", WH), ("x", X), ("=0", WH), ("):\\ |", WH), ("v", VEL), ("|=", WH), ("A", X), ("\\omega", VEL), (",\\ ", WH), ("a", ACC), ("=0", WH)], 27)])
salvar(fig, "13_B4-1_x_v_a.jpg")

# ════════ 14 B4-2 · defasagens (C16: cursor para nos picos; eixo em x = −7, y = 0) ════════
fig, ax = tela("QUEM VEM ANTES DE QUEM")
selo_topo(ax)
ox, oy, L = -7, 0, 6.25
eixos(ax, ox, oy, L, h=1.5, roty=None, rot=None); M(ax, ox + L + .25, oy - .5, [("t", WH)], size=20, ha="center")
gx_, gv_, ga_ = (lambda t: 1.2 * cosq(t)), (lambda t: -1.2 * senq(t)), (lambda t: -1.2 * cosq(t))
curva(ax, ox, oy, L, gx_, X); curva(ax, ox, oy, L, gv_, VEL, lw=2.6); curva(ax, ox, oy, L, ga_, ACC, lw=2.6)
rot_pontas(ax, ox, oy, L, [(gx_, X, "x"), (gv_, VEL, "v"), (ga_, ACC, "a")])
ax.plot([ox + 3] * 2, [oy - 1.5, oy + 1.5], color=WH, lw=1.4, zorder=3)                 # cursor parado no pico de v
ax.add_patch(Circle((ox + 3, oy + 1.2), .08, color=VEL, zorder=7))
chave_h(ax, ox + 3, ox + 4, oy + 1.5, WH, lbl_parts=[("T/4=\\pi/2", WH)], size=19)
ax.plot([ox + 4] * 2, [oy, oy + 1.2], color=X, lw=1, ls=":")
chave_h(ax, ox + 4, ox + 6, oy - 1.5, WH, lbl_parts=[("T/2=\\pi", WH)], cima=False, size=19)
ax.plot([ox + 4] * 2, [oy, oy - 1.2], color=X, lw=1, ls=":"); ax.plot([ox + 6] * 2, [oy, oy - 1.2], color=ACC, lw=1, ls=":")
T(ax, ox, -2.6, "PICO DE v → 1 QUADRADINHO → PICO DE x", DIM, size=12, bold=False)
T(ax, ox, -3.0, "x E a SEMPRE OPOSTOS", DIM, size=12, bold=False)
coluna(ax, [([("\\cos(\\theta+\\pi/2)=\\cos\\theta\\,\\cos(\\pi/2)-\\mathrm{sen}\\,\\theta\\,\\mathrm{sen}(\\pi/2)", WH)], 27),
            ([("=\\cos\\theta\\cdot 0-\\mathrm{sen}\\,\\theta\\cdot 1=-\\mathrm{sen}\\,\\theta", WH)], 27),
            [("v(t)", VEL), ("=", WH), ("A", X), ("\\omega", VEL), ("\\,\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), ("+\\pi/2)", WH)],
            [("-\\cos\\theta=\\cos(\\theta+\\pi)", WH)],
            [("a(t)", ACC), ("=", WH), ("A", X), ("\\omega^2", VEL), ("\\,\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), ("+\\pi)", WH)]], base=LINS)
moldura_em(ax, COLX, LINS[5], [("v", VEL), ("@ADIANTADA DE", WH), ("\\pi/2", WH), ("@·", WH), ("a", ACC), ("@OPOSTA A", WH), ("x", X)], size=26)
salvar(fig, "14_B4-2_defasagens.jpg")

# ════════ 15 B4-3 · números (v3 C9: palco 1 u abaixo; C17: g horizontal sob a_max, mesma origem) ════════
fig, ax = tela("QUASE UMA GRAVIDADE")
bancada(ax, -1, d=1.0, rot_k="k=200\\,\\mathrm{N/m}", eq_lbl=False)
M(ax, -2.35, -.62, [("m", MAS), ("=0{,}50\\ \\mathrm{kg}", WH)], size=18)
vet(ax, EQ, .45, 1.0, X, [("A", X), ("@0,020 m (AMPLIADO)", X)], size=18)
LA = 1.3; LG = LA * 9.8 / 8.0
vet(ax, EQ + 1, 1.55, -LA, ACC, [("a_{max}=8{,}0\\ \\mathrm{m/s^2}", ACC)], size=18)
vet(ax, EQ + 1, 1.05, -LG, ACC, [("g=9{,}8\\ \\mathrm{m/s^2}", ACC)], size=18, lw=2.0)
ax.plot([EQ + 1] * 2, [.9, 1.7], color=WH, lw=1, zorder=3)                                 # origem comum
coluna(ax, [[("A", X), ("=0{,}020\\ \\mathrm{m},\\quad", WH), ("\\omega", VEL), ("=20\\ \\mathrm{rad/s}", WH)],
            [("v_{max}", VEL), ("=", WH), ("A", X), ("\\omega", VEL), ("=0{,}020\\cdot 20=0{,}40\\ \\mathrm{m/s}", WH)],
            [("a_{max}", ACC), ("=", WH), ("A", X), ("\\omega^2", VEL), ("=0{,}020\\cdot 20^2", WH)],
            [("=0{,}020\\cdot 400=8{,}0\\ \\mathrm{m/s^2}", WH)],
            [("8{,}0/9{,}8\\approx 0{,}82\\,", WH), ("g", ACC)],
            [("F_{max}", FC), ("=", WH), ("k", KM), ("A", X), ("=200\\cdot 0{,}020=4{,}0\\ \\mathrm{N}", WH)],
            [("=", WH), ("m", MAS), ("\\,a_{max}", ACC), ("=0{,}50\\cdot 8{,}0=4{,}0\\ \\mathrm{N}", WH), CK]])
salvar(fig, "15_B4-3_numeros.jpg")

# ════════ 16 B5-1 · mola pendurada (C18) ════════
fig, ax = tela("E SE A MOLA ESTIVER PENDURADA?")
ax.add_patch(Rectangle((-7, 3), 6, .16, color=STEEL))                                      # teto: borda de baixo em y = 3
XS = (-6, -4, -2); TOPO_M = 3; LR = 2; DL = 1; YV = .5
for xc, est in zip(XS, (0, 1, 2)):
    fim = TOPO_M - LR - (DL if est else 0) - (YV if est == 2 else 0)
    mola(ax, TOPO_M, fim, xc, n=8, amp=.14, vertical=True)
    if est:
        ax.add_patch(FancyBboxPatch((xc - .5, fim - 1), 1, 1, boxstyle="round,pad=0,rounding_size=.06", fc=BLOCO, ec=MAS, lw=2.4, zorder=4))
        M(ax, xc, fim - .62, [("m", MAS)], size=24, ha="center")
yr, ye = TOPO_M - LR, TOPO_M - LR - DL                                                       # 1 e 0: linhas inteiras
ax.plot([-6.5, -3.5], [yr] * 2, color=GEO, lw=1.2, ls=(0, (3, 3)), zorder=2)
ax.plot([-4.5, -1.4], [ye] * 2, color=WH, lw=1.2, ls=(0, (4, 4)), alpha=.8, zorder=2)
chave_v(ax, -3.3, ye, yr, GEO, [("\\Delta L", GEO)], lado=1, size=20)
seta(ax, -4.3, ye, 0, .85, FC, lw=2.6, hw=.2, hl=.4); M(ax, -4.45, ye + .32, [("k", KM), ("\\Delta L", GEO)], size=18, ha="right")
seta(ax, -4.3, ye - 1, 0, -.7, FC, lw=2.6, hw=.2, hl=.4); M(ax, -4.45, ye - 1.55, [("m", MAS), ("g", ACC)], size=18, ha="right")
chave_v(ax, -1.25, ye - YV, ye, X, [("y", X)], lado=1, size=20)
for xc, nome in zip(XS, ("RELAXADA", "EQUILÍBRIO", "OSCILANDO")):
    T(ax, xc, -2.1, nome, DIM, size=12, ha="center", bold=False)
coluna(ax, [([("@EQUILÍBRIO:", WH), ("k", KM), ("\\Delta L", GEO), ("=", WH), ("m", MAS), ("g", ACC), ("\\Rightarrow", WH), ("\\Delta L", GEO), ("=", WH), ("m", MAS), ("g", ACC), ("/", WH), ("k", KM)], 27),
            ([("y", X), ("@PARA BAIXO, A PARTIR DO EQUILÍBRIO", WH)], 27),
            [("\\Sigma F", FC), ("=", WH), ("m", MAS), ("g", ACC), ("-", WH), ("k", KM), ("(", WH), ("\\Delta L", GEO), ("+", WH), ("y", X), (")", WH)],
            [("=", WH), ("m", MAS), ("g", ACC), ("-", WH), ("k", KM), ("\\Delta L", GEO), ("-", WH), ("k", KM), ("y", X)],
            [("=-", WH), ("k", KM), ("y", X), ("\\qquad(", WH), ("m", MAS), ("g", ACC), ("-", WH), ("k", KM), ("\\Delta L", GEO), ("=0)", WH)]])
moldura_em(ax, COLX, LIN[5], [("@MESMO", WH), ("\\omega", VEL), ("=", WH)] + RAIZ_KM, size=25)
M(ax, COLX, LIN[7], [("@A GRAVIDADE SÓ MUDA O CENTRO", WH)], size=27)          # v3 C2: fora da moldura, cabe até x = 7
salvar(fig, "16_B5-1_mola_vertical.jpg")

# ════════ 17 B5-2 · suspensão do carro (C19: estrada y = −1, rodas sem raios, mola na janela, lombada) ════════
fig, ax = tela("A SUSPENSÃO DO CARRO")
def chaikin_(pts, it=2):
    P = np.asarray(pts, float)
    for _ in range(it):
        Q = []
        for a, b in zip(P, np.roll(P, -1, 0)):
            Q += [.75 * a + .25 * b, .25 * a + .75 * b]
        P = np.asarray(Q)
    return P
DX, DY = -.45, -.6
ROAD = -1
ax.plot([-7.5, .3], [ROAD, ROAD], color=STEEL, lw=2.2)
W1, W2, RW, YW = -5.55 + DX, -2.25 + DX, .5, .1 + DY
def arco(cx_, r_=.66, yb=.42 + DY):
    t0_ = np.arcsin((yb - YW) / r_); th = np.linspace(t0_, np.pi - t0_, 14)
    return [(cx_ + r_ * np.cos(a_), YW + r_ * np.sin(a_)) for a_ in th]
def carro(dy=0.0):
    topo = [(-6.95, .45), (-7.0, 1.05), (-6.8, 1.3), (-5.9, 1.36), (-5.25, 1.42), (-4.7, 1.98), (-4.4, 2.06), (-3.05, 2.06), (-2.75, 1.98), (-2.1, 1.45), (-1.15, 1.3), (-.82, 1.12), (-.78, .62), (-.92, .42)]
    topo = [(x_ + DX, y_ + DY) for x_, y_ in topo]
    base = arco(W2) + arco(W1)
    pts = topo + [(-1.6 + DX, .42 + DY)] + base[:14] + [(-4.85 + DX, .42 + DY)] + base[14:] + [(-6.3 + DX, .42 + DY)]
    return [(x_, y_ + dy) for x_, y_ in pts]
fant = chaikin_(carro(.3), 1); ax.add_patch(Polygon(fant, closed=True, fill=False, ec=MAS, lw=1.2, ls=(0, (4, 4)), alpha=.45, zorder=3))
corpo = chaikin_(carro(), 1); ax.add_patch(Polygon(corpo, closed=True, fc=BLOCO, ec=MAS, lw=2.4, zorder=4, joinstyle="round"))
for jan in ([(-5.05, 1.5), (-4.6, 1.92), (-3.98, 1.94), (-3.98, 1.5)], [(-3.8, 1.5), (-3.8, 1.94), (-3.0, 1.92), (-2.42, 1.5)]):
    ax.add_patch(Polygon(chaikin_([(x_ + DX, y_ + DY) for x_, y_ in jan], 1), closed=True, fc="#16303C", ec=GEO, lw=1.3, zorder=5))
ax.plot([-3.89 + DX] * 2, [.55 + DY, 1.5 + DY], color=GEO, lw=1.0, alpha=.7, zorder=5)
for xh_ in (-4.45, -3.2):
    ax.add_patch(FancyBboxPatch((xh_ + DX, 1.18 + DY), .3, .07, boxstyle="round,pad=0,rounding_size=.03", color=GEO, zorder=5))
ax.add_patch(FancyBboxPatch((-1.0 + DX, .95 + DY), .2, .16, boxstyle="round,pad=0,rounding_size=.05", color=WH, zorder=5))
ax.add_patch(FancyBboxPatch((-6.98 + DX, .95 + DY), .14, .2, boxstyle="round,pad=0,rounding_size=.05", color=MAS, zorder=5))
for wx in (W1, W2):
    ax.add_patch(Circle((wx, YW), RW, fc="#141A22", ec=STEEL, lw=2.6, zorder=5))             # pneu
    ax.add_patch(Circle((wx, YW), .27, fc="#1B232E", ec=GEO, lw=1.6, zorder=6))               # aro, sem raios
    caixa(ax, wx - .17, YW, wx + .17, .72 + DY + .04, GEO, fc="#0A1016", lw=1.0, z=7, r=.05)  # janela de corte
    mola(ax, YW + .04, .72 + DY, wx, n=5, amp=.1, vertical=True, lw=2.0, z=8)
    ax.add_patch(Circle((wx, YW), .07, color=GEO, zorder=9))
# lombada: meia-elipse de 0,3 u na estrada, chegando à roda dianteira (da direita para a esquerda)
xl = W2 + 1.2; tl = np.linspace(0, np.pi, 40)
ax.fill_between(xl + .55 * np.cos(tl), ROAD, ROAD + .3 * np.sin(tl), color=STEEL, alpha=.9, lw=0, zorder=4)
seta(ax, xl + .2, ROAD - .3, -.6, 0, DIM, lw=1.4, hw=.12, hl=.24)
chave_v(ax, -.5, .42 + DY, .72 + DY, GEO, [("3{,}0\\ \\mathrm{cm}", GEO)], lado=1, size=17)
T(ax, -.5, -.3, "(AMPLIADO)", DIM, size=9, bold=False)
coluna(ax, [([("@+300 kg ⇒ O CARRO DESCE 3,0 cm", WH)], 27),
            [("k", KM), ("=", WH), ("m", MAS), ("g", ACC), ("/", WH), ("\\Delta L", GEO), ("=300\\cdot 9{,}8/0{,}030", WH)],
            [("=2940/0{,}030=98\\,000\\ \\mathrm{N/m}", WH)],
            ([("@MASSA SOBRE AS MOLAS:", WH), ("1200+300=1500\\ \\mathrm{kg}", MAS)], 27),
            [("\\omega", VEL), ("=\\sqrt{98\\,000/1500}=\\sqrt{65{,}3}\\approx 8{,}08\\ \\mathrm{rad/s}", WH)],
            [("f", VEL), ("=8{,}08/2\\pi\\approx 1{,}29\\ \\mathrm{Hz};\\quad", WH), ("T", VEL), ("\\approx 0{,}78\\ \\mathrm{s}", WH)]])
salvar(fig, "17_B5-2_carro.jpg")

# ════════ 18 S1 · síntese (v3 C5: bancada viva + gráfico desde o 1º quadro; três linhas na coluna com rótulo em cima) ════════
fig, ax = tela("SÍNTESE")
bancada(ax, 1, d=1.0, eq_lbl=False)
ox, oy, L = -7, -2, 6
eixos(ax, ox, oy, L); curva(ax, ox, oy, L, cosq, X)
ax.add_patch(Circle((ox, oy + 1), .09, color=WH, zorder=7))                          # cursor em t = 0, junto do bloco
for y_, rot_, parts in [(1.5, "FORÇA QUE PUXA DE VOLTA", [("a", ACC), ("=-", WH), ("\\omega^2", VEL), ("\\,x", X)]),
                        (0, "RESPOSTA", [("x", X), ("=", WH), ("A", X), ("\\,\\cos(", WH), ("\\omega", VEL), ("t+", WH), ("\\phi", ANG), ("),\\quad", WH), ("\\omega", VEL), ("=", WH)] + RAIZ_KM),
                        (-1.5, "RITMO, SEM A AMPLITUDE", [("T", VEL), ("=2\\pi", WH)] + RAIZ_MK)]:
    T(ax, COLX, y_ + .8, rot_, DIM, size=19, bold=False)
    M(ax, COLX, y_, parts, size=34)
salvar(fig, "18_S1_sintese.jpg")

# ════════ 19 S2 · gancho (C21: bancada e roda juntas; tudo 0,5 u acima) ════════
fig, ax = tela(None)
rx, ry, R = -5, 1, 1.0
for xx in (rx - 1.0, rx, rx + 1.0):
    seta(ax, xx, 3.2, 0, -.5, "#FFF3C4", lw=1.4, hw=.14, hl=.28)
T(ax, rx + 1.3, 3.0, "LUZ", "#FFF3C4", size=12, bold=False)
ax.add_patch(FancyArrowPatch((rx + 1.3 * np.cos(np.radians(-20)), ry + 1.3 * np.sin(np.radians(-20))), (rx + 1.3 * np.cos(np.radians(60)), ry + 1.3 * np.sin(np.radians(60))),
             connectionstyle="arc3,rad=0.42", arrowstyle="-|>,head_width=.15,head_length=.3", mutation_scale=20, color=WH, lw=1.4, alpha=.8))
ax.add_patch(Circle((rx, ry), R, fill=False, ec=STEEL, lw=3)); ax.plot([rx], [ry], "o", color=STEEL)
th = np.radians(35); px, py = rx + R * np.cos(th), ry + R * np.sin(th)
ax.plot([rx, px], [ry, py], color=STEEL, lw=1.6); ax.add_patch(Circle((px, py), .11, color=ANG, zorder=6))
ax.plot([rx - 1.5, rx + 1.5], [-.5, -.5], color=STEEL, lw=2)                                # anteparo da sombra
ax.plot([px, px], [py - .12, -.45], color=ANG, lw=1, ls=":", alpha=.6)
ax.add_patch(Ellipse((px, -.5), .3, .1, color="#0A0F14", zorder=5))
T(ax, px + .32, -.82, "SOMBRA", DIM, size=11, bold=False)
bancada(ax, -3, eq=rx, d=R * np.cos(th), rot_m=None, rot_k=None, eq_lbl=False, xfim=-2, alt_parede=1.5)
ax.plot([px, px], [-.6, -1.9], color=WH, lw=1, ls=(0, (3, 3)), alpha=.6)
T(ax, 3.0, 1.0, "COINCIDÊNCIA?", WH, size=40, ha="center")
caixa(ax, -.5, -2.5, 6.5, -1.5, TURQ, fc="#0A1E28", lw=1.6, z=5)
T(ax, 3.0, -1.78, "PRÓXIMO VÍDEO", TURQ, size=13, ha="center")
T(ax, 3.0, -2.18, "ENERGIA, FASE E O CÍRCULO POR TRÁS DO MHS", WH, size=17, ha="center")
salvar(fig, "19_S2_gancho_roda.jpg")

# ── folha de contato e avisos ──
fs = sorted(p for p in OUT.glob("[0-9][0-9]*_*.jpg") if not p.name.startswith(("00_", "02_")))
if fs and not SO:
    th_w, th_h = 640, 360; cols = 4; rows = (len(fs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * th_w, rows * th_h), (5, 18, 26))
    for i, f in enumerate(fs):
        im = Image.open(f).resize((th_w, th_h)); sheet.paste(im, ((i % cols) * th_w, (i // cols) * th_h))
    sheet.save(OUT / "00_folha_contato_v3.jpg", quality=90); print("ok folha")
for a_ in AVISOS:
    print("AVISO", a_)
