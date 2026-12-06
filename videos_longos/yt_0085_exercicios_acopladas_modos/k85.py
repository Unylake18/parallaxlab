"""yt_0085 · FÍSICA II · EP. 09 · Exercícios do módulo: oscilações amortecidas e forçadas · kit da unidade (portado do yt_0080).
Portado do kit do yt_0078 (por sua vez do yt_0076 (relógio por quadro, âncoras an/b/gat, caneta glifo a glifo,
portão FLASH POR QUADRO = 0, glyph map, voo, camada Three.js por quadro, still 1080p) e especializado
para o oscilador amortecido (fis78.py, k78_3d.py).
"""
import json
import math
import os
import re
import sys
from pathlib import Path

import numpy as np
from manim import *  # noqa: F401,F403

AQUI = Path(__file__).resolve().parent
ROOT = AQUI.parents[1]
sys.path.insert(0, str(ROOT))
from template.config_horizontal import WATERMARK_PATH  # noqa: E402
from template.fonts import DISPLAY_FONT, official_text, screen_text  # noqa: E402
from assets.fisica2.fundo import aplicar_fundo_fisica2  # noqa: E402
from MF_Tools import TransformByGlyphMap  # noqa: E402

sys.path.insert(0, str(AQUI))
from fis85 import *  # noqa: E402,F401,F403
from k85_3d import *  # noqa: E402,F401,F403
from k85_3d import PED, Camada3D, TempoSim, despeja_pedidos, r4  # noqa: E402,F401

config.media_dir = os.environ.get("MEDIA_DIR", str(AQUI / "media"))

# ── paleta oficial Física II §2 + proposta yt_0078 §1/§6 ───────────────────────
X = "#D2823A"
X1 = "#F2A65E"
X2 = "#B8692E"
VEL = "#9C8CFF"
ACC = "#3FE08B"
FC = "#5AA2FF"
KM = "#9CC7FF"
MAS = "#FF7EB6"
ANG = "#FFC24D"
HEAT = "#FF5A36"
KC = "#35D9FF"
UPOT = "#EA63FF"
PANEL = "#0B2A36"
MEL = "#C97A2B"
OLEO = "#F2D16B"
AMB = "#FFC24D"
GOTA = "#8FD3FF"
GEO = "#B8C4DA"
DIM = "#8FA3C4"
WH = "#F5F7FF"
STEEL = "#7A8696"
BLOCO = "#2A3442"
TURQ = "#2EE6D0"
MOLD = "#8CFFD2"
CARD = "#0A1E28"
SELO_F = "#081A22"
LIQ_COR = {"ÁGUA": "#6EC6FF", "AR": "#C9D6E3"}
AGUA_C = "#6EC6FF"
AR_C = "#C9D6E3"
POT = "#EA63FF"
PANEL = "#0B2A36"
MEL = "#C97A2B"
OLEO = "#F2D16B"
AMB = "#FFC24D"
GOTA = "#8FD3FF"

TOPO = "OSCILAÇÕES E ONDAS · EXERCÍCIOS DO MÓDULO: OSCILAÇÕES ACOPLADAS E MODOS NORMAIS"
COLX = 0.6
LIN = [2.5, 1.75, 1.0, 0.25, -0.5, -1.25, -2.0, -2.75]
M_COL = 27.0          # MathTex padrão da coluna (altura constante ±2 % no vídeo todo; 27 ≈ 23 px a 1080p)
T_COL = 16.5          # Space Grotesk bold na coluna (~19,3 px a 1080p ≥ 18 px)
XMAX = 7.6
BASE_DY = 0.12
TA_MIN = 20.5         # texto normal ≥ 18 px a 1080p (minimo=17 para eixos/unidades ≥ 16 px)

FPS = int(os.environ.get("FPS_RENDER", "15"))
FRAC = 0.02 / FPS
STILL = float(os.environ["STILL"]) if os.environ.get("STILL") else None
ORIG_AID = [None]
CV_REG = []        # [(obj, nome, aid, gatilho esperado, t do 1º pixel)]
ANC = json.loads((AQUI / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]
LEAD = 0.15
RODADA = os.environ.get("RODADA", "v1")
QA_DIR = AQUI / "renders" / RODADA / "qa"

EM_LINHAS = [
    "AMPLITUDE MÁXIMA",
    "ATRITO VIRA CALOR",
    "RÁDIO: UMA FREQUÊNCIA",
]
EM_CORES = [X, HEAT, WH]


def P3(x, y, z=0.0):
    return np.array([x, y, z], dtype=float)


def px(p):
    return (960 + p[0] * 120, 540 - p[1] * 120)


# ── texto & MathTex ────────────────────────────────────────────────────────────
def txt(s, size=T_COL, color=WH, op=1.0, bold=True, up=True):
    """Texto de tela em Space Grotesk. Nunca usar para matemática pura."""
    s = s.upper() if up else s
    if bold:
        m = official_text(s, DISPLAY_FONT, BOLD, size, oversample=4, color=color)   # v2 (A7): oversample 4 uniformiza o espaçamento (2 deixava buraco após o I)
    else:
        m = screen_text(s, size, color=color, oversample=4)
    m._txt = s
    m._sz = size
    m._w0 = m.width
    return m.set_opacity(op)


def ta(s, size, *a, minimo=TA_MIN, **k):
    """Texto com tamanho em pt do alvo (matplotlib): fator 0,84 calibrado para 1080p."""
    k.setdefault("up", False)
    return txt(s, max(minimo, size) * 0.84, *a, **k)


def _base_y(m):
    if getattr(m, "_off", None) is not None and m.height > 0:
        return m.get_bottom()[1] + m._off * m.height / m._h0
    gs = [g for g in m.family_members_with_points() if len(g.points)]
    return float(np.median([g.get_bottom()[1] for g in gs])) if gs else m.get_bottom()[1]


_NGL_CACHE = {}


def _nglifos(tex, size):
    key = (tex, round(float(size), 1))
    if key not in _NGL_CACHE:
        if tex.strip() in ("", r"\,", r"\;", r"\quad", r"\ ", r"\qquad", r"\!"):
            _NGL_CACHE[key] = 0
        else:
            _NGL_CACHE[key] = len(MathTex(tex, font_size=size)[0])
    return _NGL_CACHE[key]


def Fm(pares, size=M_COL, caneta=True):
    """MathTex de string única colorida por partes: pares = [(tex, cor)]."""
    pares = [(p, WH) if isinstance(p, str) else (p[0], WH if p[1] is None else p[1]) for p in pares]
    tex = " ".join(p for p, _ in pares)
    m = MathTex(tex + r"\ \mathrm{x}", font_size=size)
    gl = m[0]
    ref = gl[-1]
    gl.remove(ref)
    m._off = ref.get_bottom()[1] - m.get_bottom()[1]
    m._h0 = m.height
    cores = []
    for p, c in pares:
        n = _nglifos(p, size)
        if isinstance(c, (list, tuple)):
            assert len(c) == n, (p, len(c), n)
            cores += list(c)
        else:
            cores += [c] * n
    if len(cores) != len(gl):
        print(f"[Fm] AVISO contagem {len(cores)} ≠ {len(gl)} em {tex!r}")
        cores = (cores + [WH] * len(gl))[:len(gl)]
    for g, c in zip(gl, cores):
        g.set_fill(c, 1).set_stroke(c, 0)
    m._tex = tex
    m._fs = size
    m._w0 = m.width
    m._caneta, m._esc, m._em_caneta = caneta, not caneta, False
    return m


def RZ(pares, size=M_COL):
    """Raiz quadrada colorida para Fm: (\\sqrt{...}, [√, barra, conteúdo...])."""
    pares = [(p, WH) if isinstance(p, str) else p for p in pares]
    cores = [WH, WH]
    for p, c in pares:
        cores += [c] * _nglifos(p, size)
    return (r"\sqrt{" + " ".join(p for p, _ in pares) + "}", cores)


def linha(pares, size=M_COL, tsize=T_COL, caneta=True):
    """Linha mista: partes '@TEXTO' em Space Grotesk bold, o resto em MathTex, alinhadas na linha de base."""
    if isinstance(pares, str):
        m = txt(pares, size=tsize, color=WH, up=False)
        m._caneta, m._esc, m._em_caneta = caneta, not caneta, False
        return m
    pares = [(p, WH) if isinstance(p, str) else (p[0], p[1] or WH) for p in pares]
    if not any(p.startswith("@") for p, _ in pares):
        return Fm(pares, size=size, caneta=caneta)
    blocos, cur = [], []
    for p, c in pares:
        if p.startswith("@"):
            if cur:
                blocos.append(("m", cur)); cur = []
            blocos.append(("t", (p[1:], c)))
        else:
            cur.append((p, c))
    if cur:
        blocos.append(("m", cur))
    ms = []
    for k, b in blocos:
        if k == "t":
            s, c = b
            ms.append(txt(s.strip(), size=tsize, color=c, up=False))
        else:
            ms.append(Fm(b, size=size, caneta=False))
    x = 0.0
    for i, m in enumerate(ms):
        gap = 0.0 if i == 0 else (0.02 if getattr(m, "_tex", "").startswith("^") else 0.13) * size / M_COL
        m.shift(RIGHT * (x + gap - m.get_left()[0]) + UP * (0.0 - _base_y(m)))
        x = m.get_right()[0]
    g = VGroup(*ms)
    g._off, g._h0 = 0.0 - g.get_bottom()[1], g.height
    g._fs = size if any(k == "m" for k, _ in blocos) else 0.0
    g._tex = " ".join(getattr(m, "_tex", getattr(m, "_txt", "")) for m in ms)
    g._caneta, g._esc, g._em_caneta = caneta, not caneta, False
    return g


def poe(m, y, x=COLX):
    m.shift(RIGHT * (x - m.get_left()[0]) + UP * (y - BASE_DY - _base_y(m)))
    return m


def poe_em(m, x, y, ha="left"):
    dx = {"left": x - m.get_left()[0], "center": x - m.get_center()[0], "right": x - m.get_right()[0]}[ha]
    m.shift(RIGHT * dx + UP * (y - _base_y(m)))
    return m


def L(pares, y, x=COLX, size=M_COL, tsize=T_COL):
    return poe(linha(pares, size=size, tsize=tsize), y, x)


def col(n, pares, x=COLX):
    return L(pares, LIN[n] if isinstance(n, int) else n, x)


def rot(pares, x, y, size=24.0, ha="center"):
    return poe_em(Fm(pares, size=size, caneta=False), x, y, ha)


def tx(s, x, y, size=15, cor=GEO, ha="center", **k):
    t = ta(s, size, cor, **k)
    t.move_to(P3(x, y))
    if ha == "left":
        t.align_to(P3(x, 0), LEFT)
    elif ha == "right":
        t.align_to(P3(x, 0), RIGHT)
    return t


def pend_txt(m):
    m._caneta, m._esc, m._em_caneta = True, False, False
    return m


def ja_escrita(m):
    m._esc = True
    return m


# ── colorização por forma de glifo (Fx) para frações e raízes complexas ────────
_REF = {}


def _assin(g):
    p = np.asarray(g.points)[:, :2]
    if not len(p):
        return 0, None
    c = (p.max(0) + p.min(0)) / 2
    h = max(float(np.ptp(p[:, 1])), float(np.ptp(p[:, 0])), 1e-6)
    return len(p), (p - c) / h


def _refs(sym):
    if sym not in _REF:
        _REF[sym] = [_assin(MathTex(t, font_size=48)[0][-1]) for t in (sym, "x_{%s}" % sym, "x_{y_{%s}}" % sym)]
    return _REF[sym]


def _casa(g, sym):
    n, a = _assin(g)
    for n2, b in _refs(sym):
        if n == n2 and a is not None and b is not None and a.shape == b.shape and float(np.abs(a - b).max()) < 0.03:
            return True
    return False


def Fx(tex, regras=(), idx=None, size=M_COL, caneta=True, base=WH, seqs=None):
    """MathTex string única colorida por forma de glifo (útil para \\frac e \\sqrt)."""
    m = MathTex(tex + r"\ \mathrm{x}", font_size=size)
    gl = m[0]
    ref = gl[-1]
    gl.remove(ref)
    m._off = ref.get_bottom()[1] - m.get_bottom()[1]
    m._h0 = m.height
    cores = [base] * len(gl)
    for sym, cor, occ in regras:
        hits = sorted([i for i, g in enumerate(gl) if _casa(g, sym)], key=lambda i: gl[i].get_center()[0])
        for k, i in enumerate(hits):
            if occ is None or k in occ:
                cores[i] = cor
    ordem = sorted(range(len(gl)), key=lambda i: gl[i].get_center()[0])
    for syms, cor in (seqs or ()):
        n = len(syms)
        for k in range(len(ordem) - n + 1):
            jj = ordem[k:k + n]
            if all(_casa(gl[j], s_) for j, s_ in zip(jj, syms)):
                for j in jj:
                    cores[j] = cor
    for i, c in (idx or {}).items():
        cores[i] = c
    for g, c in zip(gl, cores):
        g.set_fill(c, 1).set_stroke(c, 0)
    m._tex, m._fs, m._w0 = tex, size, m.width
    m._caneta, m._esc, m._em_caneta = caneta, not caneta, False
    return m


def LX(tex, y, regras=(), idx=None, x=COLX, size=M_COL, seqs=None):
    return poe(Fx(tex, regras, idx, size=size, seqs=seqs), y, x)


def ii(pares, k, size=M_COL):
    n = [_nglifos(p if isinstance(p, str) else p[0], size) for p in pares]
    a = sum(n[:k])
    return list(range(a, a + n[k]))


def risco(m, idx, cor=HEAT):
    g = VGroup(*[m[0][i] for i in idx])
    d = 0.05
    ln = Line(g.get_corner(DL) + P3(-d, -d / 2), g.get_corner(UR) + P3(d, d / 2), stroke_width=2.6, color=cor)
    ln._livre = True
    return ln


# ── caneta glifo a glifo (regra §8: contorno finíssimo + ponta branca + preenchimento) ──
def glifos(m):
    return [g for g in m.family_members_with_points() if isinstance(g, VMobject)]


CANETA_W = 1.4
PASSO, DG = 0.11, 0.42


class _Caneta(Animation):
    """Contorno finíssimo glifo a glifo (esquerda → direita) com preenchimento sem contorno residual.
    Zero preview do destino: nada visível antes da vez."""

    def __init__(self, m, atraso=0.0, ritmo=1.0, **kw):
        self.atraso = atraso
        self.passo, self.dg = PASSO * ritmo, DG * ritmo
        gs = sorted(glifos(m), key=lambda g: (round(g.get_left()[0], 2), -g.get_center()[1]))
        self.gl = gs
        self.orig = [g.copy() for g in gs]
        self.n = len(gs)
        self.tot = atraso + self.passo * max(0, self.n - 1) + self.dg
        m._em_caneta = True
        super().__init__(m, rate_func=linear, introducer=True, run_time=max(1 / FPS, self.tot), **kw)

    def interpolate_mobject(self, alpha):
        t = alpha * self.tot - self.atraso
        for i, (g, o) in enumerate(zip(self.gl, self.orig)):
            u = (t - self.passo * i) / self.dg
            if u <= 0:
                g.set_fill(opacity=0).set_stroke(width=0, opacity=0)
                continue
            if u >= 1:
                g.become(o)
                continue
            p1, p2 = min(1.0, u / 0.6), max(0.0, (u - 0.45) / 0.55)
            g.pointwise_become_partial(o, 0, p1)
            c = o.get_fill_color() if o.get_fill_opacity() > 0 else o.get_stroke_color()
            if o.get_fill_opacity() > 0:
                g.set_stroke(c, CANETA_W, 1).set_fill(c, p2 * o.get_fill_opacity())
            else:
                g.set_stroke(c, o.get_stroke_width(), o.get_stroke_opacity())

    def finish(self):
        super().finish()
        for g, o in zip(self.gl, self.orig):
            g.become(o)
        self.mobject._em_caneta, self.mobject._esc = False, True


def caneta(m, atraso=0.0, ritmo=1.0):
    return _Caneta(m, atraso=atraso, ritmo=ritmo)


def E(*ms, ritmo=0.6):
    """Entrada sem FadeIn de linha pronta: textos na caneta, traços por Create, círculos/pontos por GrowFromCenter."""
    out = []

    def anda(x):
        if hasattr(x, "_tex") or hasattr(x, "_txt") or isinstance(x, (MathTex, Text)):
            if glifos(x):
                out.append(caneta(pend_txt(x), ritmo=ritmo))
        elif getattr(x, "_trac", False):
            out.append(LaggedStart(*[Create(s) for s in x], lag_ratio=0.04))
        elif isinstance(x, (SetaF, DashedVMobject, DashedLine)):
            out.append(Create(x))
        elif x.submobjects:
            for s in x.submobjects:
                anda(s)
        elif len(x.points):
            if x.get_fill_opacity() > 0.02:
                if x.get_stroke_width() > 0 and not isinstance(x, (Circle, Dot)):
                    out.append(DrawBorderThenFill(x))
                else:
                    g = GrowFromCenter(x)
                    g.suspend_mobject_updating = False
                    out.append(g)
            else:
                out.append(Create(x))
    for m in ms:
        anda(m)
    return out


# ── primitivas gráficas ────────────────────────────────────────────────────────
def seg(a, b, cor, w=2.2, op=1.0):
    return Line(P3(*a), P3(*b), stroke_width=w, color=cor).set_stroke(opacity=op)


def tracejado(a, b, cor=WH, w=1.6, op=0.75, dash=0.11):
    return DashedLine(P3(*a), P3(*b), dash_length=dash, dashed_ratio=0.5, stroke_width=w, color=cor).set_stroke(opacity=op)


class SetaF(VMobject):
    """Seta fina vetorial: haste + ponta triangular limpa."""

    def __init__(self, a, b, cor, w=3.6, ponta=0.20, larg=0.17, **kw):
        super().__init__(**kw)
        self.cor, self.w, self.pt, self.lg = cor, w, ponta, larg
        self.haste = VMobject()
        self.cab = VMobject()
        self.add(self.haste, self.cab)
        self.poe(a, b)

    def poe(self, a, b):
        a, b = P3(*a[:2]), P3(*b[:2])
        d = b - a
        L_ = float(np.linalg.norm(d))
        if L_ < 1e-4:
            self.haste.set_points_as_corners([a, a + 1e-4 * RIGHT]).set_stroke(self.cor, 0, 0)
            self.cab.set_points_as_corners([a, a, a]).set_fill(self.cor, 0).set_stroke(width=0)
            return self
        u = d / L_
        n = np.array([-u[1], u[0], 0.0])
        pt = min(self.pt, 0.55 * L_)
        lg = self.lg * pt / self.pt
        base = b - u * pt
        self.haste.set_points_as_corners([a, base + u * 0.01]).set_stroke(self.cor, self.w, 1)
        self.cab.set_points_as_corners([b, base + n * lg / 2, base - n * lg / 2, b]).set_fill(self.cor, 1).set_stroke(self.cor, 0.5, 1)
        return self


def seta(a, b, cor, w=3.6, ponta=0.20, larg=0.17):
    return SetaF(a, b, cor, w=w, ponta=ponta, larg=larg)


def pc(xs, ys, cor, w=4.2, op=1.0):
    m = VMobject().set_points_as_corners([P3(a, b) for a, b in zip(xs, ys)])
    m.joint_type = LineJointType.ROUND
    m._curva = True
    return m.set_stroke(cor, w, op)


def pct(xs, ys, cor, w=2.6, op=0.9, passo=0.11):
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    s = np.r_[0, np.cumsum(np.hypot(np.diff(xs), np.diff(ys)))]
    g = VGroup()
    a = 0.0
    while a < s[-1] - 1e-9:
        b = min(s[-1], a + passo * 1.15)
        t = np.linspace(a, b, 6)
        g.add(VMobject().set_points_as_corners([P3(p, q) for p, q in zip(np.interp(t, s, xs), np.interp(t, s, ys))]).set_stroke(cor, w, op))
        a += passo * 2
    g._trac = True
    g._curva = True
    return g


def painel_eixos(ox, oy, L_, h, hneg=None, rot_x="t", roty=(("x", X),), cor=DIM):
    """Eixos de painel sobre a retícula (sem grade própria)."""
    hn = h if hneg is None else hneg
    g = VGroup(
        seg((ox, oy), (ox + L_, oy), cor, 2.0),
        SetaF((ox + L_ - 0.05, oy), (ox + L_ + 0.22, oy), cor, w=2.0, ponta=0.16, larg=0.13),
        seg((ox, oy - hn), (ox, oy + h), cor, 2.0),
    )
    if roty:
        ry = Fm(list(roty), size=24, caneta=False)
        poe_em(ry, ox + 0.14, oy + h + 0.10, "left")
        g.add(ry)
    if rot_x:
        rx = Fm([(rot_x, WH)], size=24, caneta=False)
        rx.move_to(P3(ox + L_ + 0.42, oy))
        g.add(rx)
    return g


def ticks_eixo(ox, oy, vals, sx, fmt="{:g}", unit="s", size=14.5):
    """Marcas numéricas de eixo (mínimo 16 px a 1080p: minimo=17)."""
    g = VGroup()
    for v in vals:
        x = ox + v * sx
        g.add(seg((x, oy - 0.06), (x, oy + 0.06), DIM, 1.5))
        s = fmt.format(v).replace(".", ",")
        t = ta(s, size, DIM, bold=False, minimo=17.0).move_to(P3(x, oy - 0.28))
        g.add(t)
    if unit:
        u = ta(unit, size, DIM, bold=False, minimo=17.0)
        u.move_to(P3(ox + vals[-1] * sx + 0.30, oy - 0.28)).align_to(P3(ox + vals[-1] * sx + 0.24, 0), LEFT)
        g.add(u)
    return g


def chave_v(x, y0, y1, cor, pares=None, lado=1, size=24, w=2.2):
    d = 0.13 * lado
    g = VGroup(
        VMobject().set_points_as_corners([P3(x - d, y0), P3(x, y0), P3(x, y1), P3(x - d, y1)]).set_stroke(cor, w),
        seg((x, (y0 + y1) / 2), (x + d * 0.8, (y0 + y1) / 2), cor, w),
    )
    if pares:
        r = Fm(pares, size=size, caneta=False)
        r.move_to(P3(x + 0.44 * lado, (y0 + y1) / 2))
        g.add(r)
    return g


def moldura(x0, y0, x1, y1, cor=MOLD, w=2.2):
    m = RoundedRectangle(corner_radius=0.10, width=x1 - x0, height=y1 - y0)
    return m.set_stroke(cor, w).set_fill(opacity=0).move_to(P3((x0 + x1) / 2, (y0 + y1) / 2))


def selo(x, y, s, borda=TURQ, size=17.3, w=None, h=0.48):
    t = txt(s, size, WH, up=False)
    w = w or (t.width + 0.44)
    r = RoundedRectangle(corner_radius=0.10, width=w, height=h).set_stroke(borda, 2.4).set_fill(SELO_F, 1).move_to(P3(x, y))
    t.move_to(P3(x, y))
    return VGroup(r, t)


def selo_em(x=0.0):
    """Selo padrão Passo 3 da ponte, fixo em y = +3,05 (borda turquesa)."""
    return selo(x, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ, size=17.3)


def check_vec(x, y, s=0.18, cor=TURQ, w=3.4):
    """Símbolo ✓ vetorial perfeito (nunca falha por fonte)."""
    m = VMobject().set_points_as_corners([
        P3(x - 0.50 * s, y - 0.02 * s),
        P3(x - 0.12 * s, y - 0.42 * s),
        P3(x + 0.56 * s, y + 0.46 * s),
    ]).set_stroke(cor, w, 1)
    m.joint_type = LineJointType.ROUND
    return m


def mini_cartao_em(ok_idx, x0=5.3, y0=-2.3, oks=()):
    """Mini-cartão ENSINO MÉDIO (texto ≥ 14 px a 1080p) no slot fixo do canto inferior direito (x de 5,3 a ~7,0,
    topo em y = −2,3). ok_idx = linha que ganha o ✓ agora; oks = linhas já com ✓. Retorna (caixa_e_textos, check_novo)."""
    tit = txt("ENSINO MÉDIO", size=12.0, color=GEO, up=False)
    lins = [txt(s_, size=12.0, color=(EM_CORES[i] if i == ok_idx else GEO), up=False) for i, s_ in enumerate(EM_LINHAS)]
    w = max(1.7, max(t.width for t in lins) + 0.52)
    h = 1.12
    x0 = min(x0, 7.55 - w)
    box = RoundedRectangle(corner_radius=0.08, width=w, height=h).set_stroke(GEO, 1.8).set_fill(CARD, 0.96)
    box.move_to(P3(x0 + w / 2, y0 - h / 2))
    tit._mini_cartao = True
    tit.move_to(P3(0, y0 - 0.17)).align_to(P3(x0 + 0.12, 0), LEFT)
    extra = VGroup()
    for i, t in enumerate(lins):
        yy = y0 - 0.46 - 0.25 * i
        t._mini_cartao = True
        t.move_to(P3(0, yy)).align_to(P3(x0 + 0.12, 0), LEFT)
        if i in oks:
            extra.add(check_vec(x0 + w - 0.18, yy, s=0.16, cor=TURQ, w=2.8))
    yk = y0 - 0.46 - 0.25 * ok_idx
    chk = check_vec(x0 + w - 0.18, yk, s=0.18, cor=TURQ, w=3.2)
    g = VGroup(box, tit, *lins, extra)
    g.set_z_index(25)
    chk.set_z_index(26)
    return g, chk


def ponto(x, y, r=0.08, cor=WH):
    return Dot(P3(x, y), radius=r, color=cor)


def suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


# ── v2: curva traçada por cursor t (a curva NUNCA está pronta no 1º quadro) ────
def curva_cursor(fun, tau, ox, oy, sx, sy, cor, tmax, w=4.2, op=1.0, n=260, tmin=0.0):
    """Curva y = fun(t) traçada de tmin até tau() (callable em s físicos) sobre o painel de origem (ox, oy),
    sx = u por s, sy = u por unidade de fun. Updater: nada aparece com tau ≤ tmin; fica inteira com tau ≥ tmax.
    A opacidade vive em m._op[0] (mutável: fade_curva). Retorna VMobject com .ponta() e ._tau_f."""
    m = VMobject().set_stroke(cor, w, op)
    m._curva = True
    m._op = [op]
    m.joint_type = LineJointType.ROUND
    ts_all = np.linspace(tmin, tmax, n)
    ys_all = np.array([fun(t) for t in ts_all])

    def up(mm):
        tt = min(tmax, max(tmin, tau()))
        if tt <= tmin + 1e-6:
            mm.set_points_as_corners([P3(ox + tmin * sx, oy), P3(ox + tmin * sx + 1e-4, oy)]).set_stroke(cor, w, 0)
            return
        k_ = int(np.searchsorted(ts_all, tt))
        ts = np.r_[ts_all[:k_], tt]
        ys = np.r_[ys_all[:k_], fun(tt)]
        mm.set_points_as_corners([P3(ox + a_ * sx, oy + b_ * sy) for a_, b_ in zip(ts, ys)]).set_stroke(cor, w, mm._op[0])

    m.add_updater(up)
    up(m)
    m.ponta = lambda: P3(ox + min(tmax, max(tmin, tau())) * sx, oy + fun(min(tmax, max(tmin, tau()))) * sy)
    return m


def fade_curva(m, a, b):
    """Animação que leva a opacidade de uma curva_cursor de a para b (sem FadeOut: a curva continua traçada)."""
    return UpdateFromAlphaFunc(m, lambda mm, al: mm._op.__setitem__(0, a + (b - a) * al), rate_func=smooth)


# ── Aparato Three.js + Movimento Amortecido RK4 ────────────────────────────────
class Ap:
    """Aparato na camada Three.js com controle suave de opacidade."""

    def __init__(self, cena, f, alpha=0.0):
        self.c, self.f, self.al = cena, f, ValueTracker(alpha)
        cena.ap(self.f3d)
        cena.aps.append(self)

    def f3d(self):
        a = self.al.get_value()
        if a <= 0.001:
            return []
        out = []
        for o in self.f():
            t = a * o.get("alpha", 1.0)
            if t <= 0.001:
                continue
            o2 = dict(o)
            if t < 0.999:
                o2["alpha"] = r4(t, 3)
            out.append(o2)
        return out

    def ver(self):
        return self.al.animate.set_value(1.0)

    def some(self):
        return self.al.animate.set_value(0.0)

    def tira(self):
        self.c.tira(self.f3d)
        if self in self.c.aps:
            self.c.aps.remove(self)


# ── Cena Base (relógio exato por quadro, âncoras, caneta, QA integrado) ────────
class Base(Scene):
    CANTO = True
    ANTES = None

    def construct(self):
        self.setup_base()
        self.corpo()
        self.fim()

    def setup_base(self):
        aplicar_fundo_fisica2(self)
        if os.environ.get("SO_AUDITORIA") == "1":
            self.renderer.render = lambda *a, **k: None
        if STILL is not None:
            _r0 = self.renderer.render
            self.renderer.render = lambda *a, **k: _r0(*a, **k) if self.nq / FPS >= STILL - 0.2 else None
        self.clk = ValueTracker(0.0)
        self.add(self.clk)
        self.nq = 0
        self.lote = type(self).__name__
        self._pend = []
        self.wm = ImageMobject(str(WATERMARK_PATH)).set_width(1.9).set_opacity(0.45)
        self.wm.move_to(P3(6.65, 3.6 + self.wm.height / 2)).set_z_index(40)
        self.h1 = self._canto(txt(TOPO, 12.6, color=DIM, op=0.85, bold=True), 4.12)
        self.h2 = None
        self.add(self.wm)

        self.semret = ImageMobject(
            str(AQUI / f"fundo_sem_reticula_{'1920x1080' if config.pixel_height >= 1080 else '960x540'}.png")
        )
        self.semret.set_width(16).move_to(ORIGIN).set_z_index(-30)
        self.semret_op = ValueTracker(0.0)
        self.semret.add_updater(lambda m: m.set_opacity(self.semret_op.get_value()))
        self.semret.set_opacity(0.0)

        self.ap3d = []
        self.aps = []
        self.c3d = Camada3D(self)
        self.add(self.semret_op, self.semret, self.c3d)

        self.quadros3d = []
        self.esp_log = []
        self.log_din = []
        self.fade_linha = 0
        self.borda_viol = {}
        self.sobrep_viol = {}
        self.flash = 0
        self.log_pena = []
        if self.CANTO:
            self.add(self.h1)
            if self.ANTES:
                self.h2 = self._canto(txt(self.ANTES, 20.5, color=WH, bold=True), 3.75)
                self.add(self.h2)
        self._aid, self._q0, self._off, self.alvo, self._ib = None, 0, None, 0, 0

    @property
    def t(self):
        return self.nq / FPS

    def tc(self):
        return self.clk.get_value()

    def play(self, *anims, run_time=None, **kw):
        if self._pend:
            anims, self._pend = (*anims, *self._pend), []
        self._still()
        from manim.animation.animation import prepare_animation
        anims = [prepare_animation(a) for a in anims]
        for a in anims:
            if isinstance(a, (FadeIn, FadeOut)):
                a.suspend_mobject_updating = False
            if isinstance(a, FadeIn) and any(
                hasattr(x, "_tex") or hasattr(x, "_txt") or isinstance(x, (MathTex, Text))
                for x in a.mobject.get_family()
            ):
                self.fade_linha += 1
                print(
                    f"[fadein-linha] {self._aid} {self.t:.2f} "
                    f"{[getattr(x, '_tex', getattr(x, '_txt', '?')) for x in a.mobject.get_family() if hasattr(x, '_tex') or hasattr(x, '_txt')][:2]}"
                )
        rt = run_time if run_time is not None else max([a.run_time for a in anims] or [1.0])
        n = max(1, round(rt * FPS))
        rtq = n / FPS - FRAC
        t0 = self.nq / FPS
        clk = UpdateFromAlphaFunc(self.clk, lambda m, a: m.set_value(t0 + a * n / FPS), rate_func=linear, run_time=rtq)
        self._em_play = True
        super().play(*anims, clk, run_time=rtq, **kw)
        self._em_play = False
        self.nq += n
        self.clk.set_value(self.nq / FPS)
        self._borda()
        self._sobrep()

    def update_to_time(self, t):
        super().update_to_time(t)
        if getattr(self, "_em_play", False):
            self._porta_flash()
            if os.environ.get("SO_AUDITORIA") == "1" and CV_REG:
                self._scan_curvas()

    def cur(self, nome, obj, gat):
        """Registra uma curva principal (portão 18): nome, gatilho (índice 0-based de b()) que a descreve."""
        objs = obj if isinstance(obj, (list, tuple)) else [obj]
        for o in objs:
            CV_REG.append([o, nome, self._aid, gat, None, self.lote])
        return obj

    def _scan_curvas(self):
        """1º instante (relógio do lote) em que cada curva registrada tem tinta visível e está na cena."""
        pend = [r for r in CV_REG if r[4] is None and r[5] == self.lote]
        if not pend:
            return
        fam = None
        for r in pend:
            o = r[0]
            fm = [x for x in o.get_family() if isinstance(x, VMobject) and len(x.points) > 3]
            vis = False
            for x in fm:
                if x.get_stroke_opacity() > 0.05 and x.get_stroke_width() > 0.3:
                    p = np.asarray(x.points)[:, :2]
                    if float(np.ptp(p[:, 0])) > 0.02 or float(np.ptp(p[:, 1])) > 0.02:
                        vis = True
                        break
            if not vis:
                continue
            if fam is None:
                fam = {id(z) for m in self.mobjects for z in m.get_family()}
            if id(o) in fam or any(id(z) in fam for z in o.get_family()):
                r[4] = self.clk.get_value()
                print(f"[curva] {self.lote} {r[2]} {r[1]} gatilho={r[3]} t1={r[4]:.3f}")

    def _porta_flash(self):
        for mob in self.mobjects:
            for x in mob.get_family():
                if getattr(x, "_caneta", False) and not x._esc and not x._em_caneta:
                    if any(
                        g.get_fill_opacity() > 0.02 or (g.get_stroke_opacity() > 0.02 and g.get_stroke_width() > 0)
                        for g in glifos(x)
                    ):
                        self.flash += 1
                        print(f"[flash] {self._aid} {self.t:7.2f}s {getattr(x, '_tex', getattr(x, '_txt', '?'))!r}")

    def _still(self):
        if STILL is not None and self.nq / FPS >= STILL - 1e-6:
            from manim.utils.exceptions import EndSceneEarlyException
            self.c3d.atualiza(forca=True)
            despeja_pedidos(self.lote)
            try:
                self._riscado(f"still {self.lote} t={STILL:.3f}")
            except Exception as e:
                print(f"[riscado] erro na medida: {e}")
            try:
                self._seta_rotulo(f"still {self.lote} t={STILL:.3f}")
            except Exception as e:
                print(f"[seta-rotulo] erro na medida: {e}")
            try:
                self._texto_min(f"still {self.lote} t={STILL:.3f}")
            except Exception as e:
                print(f"[texto-min] erro na medida: {e}")
            raise EndSceneEarlyException()

    def wait(self, duration=1.0, *a, **kw):
        n = max(1, round(duration * FPS))
        if STILL is not None and self.nq < STILL * FPS < self.nq + n:
            n = max(1, round(STILL * FPS) - self.nq)
        self._still()
        rtq = n / FPS - FRAC
        t0 = self.nq / FPS
        self._em_play = True
        super().play(
            UpdateFromAlphaFunc(self.clk, lambda m, a_: m.set_value(t0 + a_ * n / FPS), rate_func=linear, run_time=rtq),
            run_time=rtq,
        )
        self._em_play = False
        self.nq += n
        self.clk.set_value(self.nq / FPS)
        if STILL is not None and self.nq / FPS >= STILL - 1e-6:
            self._still()

    def ate_t(self, t_lote):
        q = round(t_lote * FPS)
        if q - self.nq >= 1:
            self.wait((q - self.nq) / FPS)

    # ── âncoras e gatilhos ─────────────────────────────────────────────────────
    def _k_frase(self, aid, frase):
        fala = ANC.get(aid, {}).get("fala", "").split()
        alvo = re.findall(r"\w+", frase.lower())
        ks = [i for i in range(len(fala)) if fala[i:i + len(alvo)] == alvo]
        if not ks:
            return None
        agora = (self.nq - self._q0) / FPS
        tw = ANC[aid]["t"]
        return next((k for k in ks if tw[k] - LEAD >= agora - 0.6), ks[-1])

    def t_gat(self, frase):
        k = self._k_frase(self._aid, frase)
        return None if k is None else (self._q0 / FPS + max(0.0, ANC[self._aid]["t"][k] - LEAD))

    def gat(self, frase):
        k = self._k_frase(self._aid, frase)
        if k is None:
            print(f"[gatilho-sem-frase] {self._aid}: {frase!r}")
            return
        alvo = self._q0 + max(0.0, ANC[self._aid]["t"][k] - LEAD) * FPS
        if alvo - self.nq >= 1:
            self.wait((alvo - self.nq) / FPS)
        atraso = (self.nq - alvo) / FPS
        print(f"[gatilho] {self.lote} {self._aid} {(self.nq - self._q0) / FPS:6.2f}s {self.t:8.2f} (alvo {(alvo - self._q0) / FPS:6.2f}s, atraso {atraso:+.2f}s) {frase}")

    def tb(self, i=None):
        g = ANC[self._aid]["gatilhos"]
        i = self._ib if i is None else i
        if i >= len(g):
            return self.alvo / FPS
        return self._q0 / FPS + max(0.0, ANC[self._aid]["t"][g[i][1]] - LEAD)

    def b(self):
        """Espera o próximo gatilho em negrito da âncora (1 gatilho ↔ 1 linha/evento, na ordem)."""
        fr, _ = ANC[self._aid]["gatilhos"][self._ib]
        alvo = round(self.tb() * FPS)
        self._ib += 1
        if alvo - self.nq >= 1:
            self.wait((alvo - self.nq) / FPS)
        print(f"[gatilho] {self.lote} {self._aid} {(self.nq - self._q0) / FPS:6.2f}s {self.t:8.2f} (alvo {(alvo - self._q0) / FPS:6.2f}s, atraso {(self.nq - alvo) / FPS:+.2f}s) {fr[:50]}")
        print(f"[gatilho-b] {self.lote} {self._aid} {self.t:8.2f} {fr}")

    def esc(self, *ms, extra=(), reserva=0.15, rmin=0.35, rmax=1.0):
        tot = max(caneta(m).tot for m in ms)
        for m in ms:
            m._em_caneta = False
        folga = self.tb() - self.t - reserva
        self.pena(*ms, ritmo=min(rmax, max(rmin, folga / tot)), extra=extra)

    def rotulos(self, *ms, ritmo=0.55, extra=()):
        for m in ms:
            pend_txt(m)
        self.pena(*ms, ritmo=ritmo, extra=extra)

    def troca(self, tit, keep=(), extra=(), rt=0.6, keep3d=()):
        fam = {id(x) for k in keep for x in k.get_family()}
        sai = [m for m in self.snap() if id(m) not in fam]
        for m in sai:
            for x in m.get_family():
                x.clear_updaters()
        velhos = [a for a in self.aps if a not in keep3d and a.al.get_value() > 0]
        self.titulo(tit, rt=rt, extra=(*[FadeOut(m) for m in sai], *[a.some() for a in velhos], *extra))
        self.remove(*sai)
        for a in velhos:
            a.tira()

    def encerra(self, rt=0.3):
        self._fecha(antes=rt)
        sai = self.snap()
        for m in sai:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai], *[a.some() for a in self.aps], self.semret_op.animate.set_value(0.0), run_time=rt)
        self.remove(*sai)
        self.ap3d.clear()
        self.aps.clear()

    def an(self, aid):
        self._fecha()
        a = ANC[aid]
        ini_q = round(a["ini"] * FPS)
        if self._off is None:
            self._off = ini_q - self.nq
        self._aid = aid
        self._q0 = ini_q - self._off
        if self.nq > self._q0:
            print(f"[estouro] {aid} começou {(self.nq - self._q0) / FPS:.2f}s depois do previsto")
            self._off -= self.nq - self._q0
            self._q0 = self.nq
        self.alvo = round(a["fim"] * FPS) - self._off
        self._ib = 0
        ORIG_AID[0] = aid
        print(f"[ancora] {self.lote} {aid} {self.nq / FPS:.3f}")

    def resta(self):
        return max(0.0, (self.alvo - self.nq) / FPS)

    def _fecha(self, antes=0.0):
        if self._aid is not None:
            alvo = self.alvo - round(antes * FPS)
            if alvo - self.nq >= 1:
                self.wait((alvo - self.nq) / FPS)
        self._aid = None

    def fim(self):
        fim_alvo = self.alvo
        self._fecha()
        print(f"[deriva] {self.lote} {(self.nq - fim_alvo) / FPS:+.2f}s além do fim da última âncora")
        for r in CV_REG:
            if r[5] == self.lote and r[4] is None:
                print(f"[curva-sem-tinta] {self.lote} {r[2]} {r[1]}")
        print(f"[flash-total] {self.lote} {self.flash}")
        print(f"[fadein-total] {self.lote} {self.fade_linha}")
        self._borda()
        print(f"[borda-total] {self.lote} {len(self.borda_viol)}")
        print(f"[sobreposicao-total] {self.lote} {len(self.sobrep_viol)}")
        print(f"[tempo] total {self.nq / FPS:.2f}s ({self.nq} quadros)")
        n = despeja_pedidos(self.lote)
        print(f"[3d] {self.lote} pedidos sem PNG: {n}")
        if os.environ.get("SO_AUDITORIA") == "1":
            d = AQUI / "threejs" / "ped"
            d.mkdir(parents=True, exist_ok=True)
            (d / f"{self.lote}_quadros.json").write_text(json.dumps(self.quadros3d), encoding="utf-8")
            (d / f"{self.lote}_esp.json").write_text(json.dumps(self.esp_log), encoding="utf-8")
            (d / f"{self.lote}_din.json").write_text(json.dumps(self.log_din), encoding="utf-8")
            (d / f"{self.lote}_pena.json").write_text(json.dumps(self.log_pena, ensure_ascii=False), encoding="utf-8")

    # ── cabeçalho, limpeza, logo ───────────────────────────────────────────────
    @staticmethod
    def _canto(m, yc):
        m.move_to(P3(0, yc)).align_to(P3(-7.68, 0), LEFT)
        cap = txt("H", m._sz, bold=True).height if getattr(m, "_sz", None) else 0.0
        if cap:
            m.shift(UP * ((yc - cap / 2) - _base_y(m)))
        return m.set_z_index(40)

    def fixos(self):
        return {self.wm, self.h1, self.clk, self.c3d, self.semret, self.semret_op, *([self.h2] if self.h2 else [])}

    def titulo(self, s, rt=0.45, up=True, extra=()):
        if self._ib == 0 and self._aid in ANC:                       # 1º gatilho logo no início da âncora: o título não pode atrasá-lo
            rt = max(0.12, min(rt, self.tb() - self.t + 0.1))
        novo = self._canto(txt(s, 20.5, color=WH, bold=True, up=up), 3.75)
        if self.h2 is not None:
            cn = caneta(pend_txt(novo), atraso=0.0, ritmo=0.18)
            cn.atraso, cn.tot = 0.30 * cn.tot, 1.30 * cn.tot
            self.play(FadeOut(self.h2, rate_func=lambda a: min(1.0, 3 * a)), cn, *extra, run_time=rt)
            self.remove(self.h2)
        else:
            self.play(caneta(pend_txt(novo), ritmo=0.18), *extra, run_time=rt)
        self.h2 = novo
        print(f"[canto] {self.lote} {self._aid} {self.t:.2f} {s}")

    def snap(self):
        keep = self.fixos()
        return [m for m in self.mobjects if m not in keep and not isinstance(m, ValueTracker)]

    def limpa(self, *keep, rt=0.4):
        sai = [m for m in self.snap() if m not in keep]
        if sai:
            self.play(*[FadeOut(m) for m in sai], run_time=rt)
        for m in sai:
            for x in m.get_family():
                x.clear_updaters()
        self.remove(*sai)

    def logo(self, largura):
        img = ImageMobject(str(ROOT / "assets" / "branding" / "overlays" / "parallax_lab_logo_horizontal.png"))
        arr = img.get_pixel_array()
        ys, xs = np.nonzero(arr[:, :, 3] > 120)
        return ImageMobject(arr[ys.min():ys.max() + 1, xs.min():xs.max() + 1]).set_width(largura)

    # ── escrita, voo, glyph map, auditoria ─────────────────────────────────────
    def marca(self, alvo):
        print(f"[marca] {alvo} {self.t:.3f}")
        try:
            self._riscado(alvo)
            self._seta_rotulo(alvo)
        except Exception as e:
            print(f"[seta-rotulo] {alvo} erro: {e}")

    def degrau(self, conta, desc=""):
        print(f"[degrau] {self.lote} {self._aid} {(self.nq - self._q0) / FPS:7.2f} {self.t:8.2f} {conta} :: {desc}")

    def ponte_log(self, evento):
        print(f"[ponte] {self.lote} {self._aid} {self.t:.2f} {evento}")

    def _reg_pena(self, m, tipo="pena"):
        r = m.get_right()[0]
        txt_ = getattr(m, "_tex", getattr(m, "_txt", ""))
        self.log_pena.append((self.lote, self._aid, round(self.t, 2), txt_, round(r, 3)))
        fs = getattr(m, "_fs", 0.0) * (m.height / m._h0 if getattr(m, "_h0", None) else 1.0)
        print(f"[{tipo}] {self.lote} {self._aid} {(self.nq - self._q0) / FPS:6.2f}s {self.t:8.2f} dir={r:.3f} fs={fs:.1f} {txt_[:100]!r}")
        if r > XMAX + 0.005 and getattr(m, "_coluna", True):
            print(f"[largura] AVISO {txt_[:60]!r} passa de x = {XMAX} ({r:.3f})")

    def pena(self, *ms, atraso=0.0, ritmo=1.0, extra=(), rt=None):
        an = [caneta(m, atraso=atraso, ritmo=ritmo) for m in ms]
        tot = max(a.tot for a in an)
        self.play(*an, *extra, run_time=rt or tot)
        for m in ms:
            self._reg_pena(m)

    def escreve(self, F, voos=(), rt_voo=0.85, extra=(), arco=-0.45, ritmo=0.8, nota=""):
        gls = list(F[0]) if isinstance(F, MathTex) else glifos(F)
        anims, voados = [], set()
        for src, ii_ in voos:
            alvo = VGroup(*[gls[i] for i in ii_])
            src_c = src.copy()
            for x in src_c.get_family():
                x.clear_updaters()
            anims.append(TransformFromCopy(src_c, alvo, path_arc=arco, run_time=rt_voo))
            voados |= set(ii_)
            print(f"[voo] {self.lote} {self._aid} {self.t:8.2f} {nota} {getattr(F, '_tex', '')[:60]!r} glifos {list(ii_)[:4]}")
        resto = VGroup(*[g for i, g in enumerate(gls) if i not in voados])
        if len(resto):
            resto._tex = getattr(F, "_tex", "") + " (resto)"
            anims.append(caneta(resto, atraso=0.12 if voos else 0.0, ritmo=ritmo))
        tot = max([rt_voo if voos else 0.0] + [a.tot for a in anims if isinstance(a, _Caneta)])
        F._em_caneta = True
        self.play(*anims, *extra, run_time=tot)
        for a in anims:
            if isinstance(a, TransformFromCopy):
                self.remove(a.mobject)
        self.remove(*[a.mobject for a in anims if isinstance(a, _Caneta)])
        F._em_caneta, F._esc = False, True
        self.add(F)
        self._reg_pena(F)
        return F

    def voa(self, src, alvo, rt=0.85, arco=-0.45, extra=(), nota=""):
        ja_escrita(alvo)
        s = src.copy()
        for x in s.get_family():
            x.clear_updaters()
        self.play(TransformFromCopy(s, alvo, path_arc=arco), *extra, run_time=rt)
        self.remove(s)
        self.add(alvo)
        print(f"[voo] {self.lote} {self._aid} {self.t:8.2f} {nota} {getattr(alvo, '_tex', getattr(alvo, '_txt', ''))[:60]!r}")

    def gm(self, nome, A, B, pares, rt=1.15, copia=False, extra=(), novos_caneta=True):
        alvo = set(i for _, b in pares for i in b)
        novos = [i for i in range(len(B[0])) if i not in alvo]
        orig = {i: B[0][i].copy() for i in novos}
        mp = list(pares)
        if novos:
            mp.append(([], novos))
        B._esc = True
        an = TransformByGlyphMap(A, B, *mp, from_copy=copia, auto_fade=True, run_time=rt, show_indices=False)
        print(f"[gm] {self.lote} {self._aid} {(self.nq - self._q0) / FPS:6.2f}s {self.t:8.2f} mapa={nome} pares={len(pares)} novos={len(novos)} :: {A._tex[:60]!r} -> {B._tex[:70]!r}")
        if novos and novos_caneta:
            self.play(an, *extra, run_time=rt)
            for i in novos:
                B[0][i].become(orig[i])
            g = VGroup(*[B[0][i] for i in novos])
            g._tex = B._tex + " (novos)"
            self.add(B)
            self.play(caneta(g, ritmo=0.7), run_time=caneta(g.copy(), ritmo=0.7).tot)
        else:
            self.play(an, *extra, run_time=rt)
        if not copia:
            self.remove(A)
        self.add(B)
        self._reg_pena(B, "pena-gm")
        return B

    def _texto_min(self, alvo):
        itens, mini = [], []
        for m in self.mobjects:
            for x in m.get_family():
                sz, k = (getattr(x, "_sz", None), 1.168) if hasattr(x, "_txt") and hasattr(x, "_sz") else (getattr(x, "_fs", None), 0.85)
                if not sz or not getattr(x, "_w0", None) or not x.family_members_with_points():
                    continue
                if x.get_bottom()[1] > 3.4:
                    continue
                op = max((g.get_fill_opacity() for g in x.family_members_with_points()), default=0.0)
                if op < 0.05:
                    continue
                esc = x.width / x._w0 if x._w0 > 1e-6 else 1.0
                val = (k * sz * esc, getattr(x, "_txt", getattr(x, "_tex", "?"))[:30])
                if getattr(x, "_mini_cartao", False):
                    mini.append(val)
                else:
                    itens.append(val)
        if itens:
            v, t = min(itens)
            ex = f" | mini-cartão {min(mini)[0]:.1f} px" if mini else ""
            print(f"[texto-min] {alvo} textos={len(itens)} menor versal {v:.1f} px ({t!r}){ex}")

    def persiste(self, *ms):
        """v2: marca o que continua igual de uma âncora para a seguinte (bancada, eixos): fora do QA SOBREPOSIÇÃO."""
        for m in ms:
            for x in m.get_family():
                x._persiste = True
        return ms[0] if len(ms) == 1 else ms

    def _sobrep(self):
        """QA v2 SOBREPOSIÇÃO NA EMENDA: depois de um play, nenhum mobject visível carimbado numa âncora anterior
        pode coexistir com mobjects da âncora corrente, exceto os marcados com persiste()."""
        if os.environ.get("SO_AUDITORIA") != "1" or self._aid is None:
            return
        velhos, novos = [], 0
        for m in self.snap():
            if not hasattr(m, "_anc"):
                m._anc = self._aid
            if isinstance(m, ImageMobject):
                continue
            vs = [g for g in m.family_members_with_points() if isinstance(g, VMobject)]
            op = max((g.get_fill_opacity() for g in vs), default=0.0)
            op = max(op, max((g.get_stroke_opacity() for g in vs if g.get_stroke_width() > 0), default=0.0))
            if op < 0.05:
                continue
            if m._anc == self._aid:
                novos += 1
            elif not getattr(m, "_persiste", False):
                velhos.append((m._anc, type(m).__name__, getattr(m, "_tex", getattr(m, "_txt", ""))[:20]))
        if velhos and novos:
            k = (self._aid, velhos[0][0])
            if k not in self.sobrep_viol:
                self.sobrep_viol[k] = 1
                print(f"[sobreposicao] {self._aid} {self.t:.2f} velhos de {velhos[0][0]}: {velhos[:4]} + {novos} novos")

    def _borda(self):
        if os.environ.get("SO_AUDITORIA") != "1":
            return
        for m in self.snap():
            for x in m.get_family():
                if not isinstance(x, VMobject) or not len(x.points):
                    continue
                if max(x.get_fill_opacity(), x.get_stroke_opacity() if x.get_stroke_width() > 0 else 0) < 0.05:
                    continue
                p = np.asarray(x.points)[:, :2]
                (x0, y0), (x1, y1) = p.min(0), p.max(0)
                if y0 > 3.45 and x0 < -7.4:
                    continue
                if x0 < -7.65 or x1 > 7.65 or y0 < -3.605 or y1 > 4.005:
                    k = (self._aid, type(m).__name__, getattr(m, "_tex", getattr(m, "_txt", ""))[:24])
                    if k not in self.borda_viol:
                        self.borda_viol[k] = 1
                        print(f"[borda] {self._aid} {self.t:.2f} {k[1:]} caixa x {x0:.2f}…{x1:.2f} y {y0:.2f}…{y1:.2f}")

    def _riscado(self, alvo):
        """Portão 15: nenhum rótulo/legenda/marca (fora da coluna) toca curva ou seta (folga ≥ 0,1 u)."""
        rots, curvas, setas = [], [], []
        for m in self.mobjects:
            for x in m.get_family():
                if isinstance(x, SetaF) and x.haste.get_stroke_opacity() > 0.05 and not getattr(x, "_eixo", False):
                    setas.append(x)
                elif getattr(x, "_curva", False) and isinstance(x, VMobject) and len(x.points):
                    if x.get_stroke_opacity() > 0.05 and x.get_stroke_width() >= 1.0:
                        curvas.append(x)
                elif (isinstance(x, MathTex) or hasattr(x, "_txt")) and x.family_members_with_points():
                    op = max((g.get_fill_opacity() for g in x.family_members_with_points()), default=0.0)
                    if x.get_left()[0] >= 0.55 or x.get_bottom()[1] > 3.45 or op < 0.05 or getattr(x, "_sem_riscado", False):
                        continue
                    rots.append(x)
        viol = []
        for r_ in rots:
            pts = np.vstack([g.points for g in r_.family_members_with_points()])[:, :2]
            x0, y0 = pts.min(0) - 0.1
            x1, y1 = pts.max(0) + 0.1
            nome = getattr(r_, "_tex", getattr(r_, "_txt", "?"))[:24]
            for c in curvas:
                p = np.asarray(c.points)[:, :2]
                if len(p) and np.any((p[:, 0] > x0) & (p[:, 0] < x1) & (p[:, 1] > y0) & (p[:, 1] < y1)):
                    viol.append((nome, "curva"))
                    break
            else:
                for s_ in setas:
                    q = np.vstack([np.asarray(s_.haste.points)[:, :2], np.asarray(s_.cab.points)[:, :2]])
                    if len(q) and np.any((q[:, 0] > x0) & (q[:, 0] < x1) & (q[:, 1] > y0) & (q[:, 1] < y1)):
                        viol.append((nome, "seta"))
                        break
        print(f"[riscado] {alvo} rótulos={len(rots)} curvas={len(curvas)} violações={len(viol)} {viol[:6]}")

    def _seta_rotulo(self, alvo):
        setas, rots = [], []
        for m in self.mobjects:
            for x in m.get_family():
                if isinstance(x, SetaF) and x.haste.get_stroke_opacity() > 0.05:
                    if getattr(x, "_eixo", False) or getattr(x, "_fluxo", False):
                        continue
                    setas.append(x)
                elif (isinstance(x, MathTex) or hasattr(x, "_txt")) and x.family_members_with_points():
                    op = max((g.get_fill_opacity() for g in x.family_members_with_points()), default=0.0)
                    if x.get_left()[0] >= 0.55 or x.get_bottom()[1] > 3.45 or op < 0.05:
                        continue
                    rots.append(x)
        pior = None
        for s_ in setas:
            for r_ in rots:
                pts = np.vstack([g.points for g in r_.family_members_with_points()])[:, :2]
                x0, y0 = pts.min(0)
                x1, y1 = pts.max(0)
                for parte in (s_.haste, s_.cab):
                    q = np.asarray(parte.points)[:, :2]
                    if not len(q):
                        continue
                    a = np.linspace(0, 1, 25)
                    seg_ = np.vstack([q[0] + (q[-1] - q[0]) * t for t in a]) if parte is s_.haste else q
                    dx = np.maximum(0, np.maximum(x0 - seg_[:, 0], seg_[:, 0] - x1))
                    dy = np.maximum(0, np.maximum(y0 - seg_[:, 1], seg_[:, 1] - y1))
                    d = float(np.min(np.hypot(dx, dy))) * 120
                    if np.any((seg_[:, 0] > x0) & (seg_[:, 0] < x1) & (seg_[:, 1] > y0) & (seg_[:, 1] < y1)):
                        d = -1.0
                    if pior is None or d < pior[0]:
                        pior = (d, getattr(r_, "_tex", getattr(r_, "_txt", "?"))[:30])
        if pior is not None:
            print(f"[seta-rotulo] {alvo} setas={len(setas)} rótulos={len(rots)} menor folga {pior[0]:.1f} px ({pior[1]!r})")

    def ap(self, f):
        if f not in self.ap3d:
            self.ap3d.append(f)
        return f

    def tira(self, *fs):
        for f in fs:
            if f in self.ap3d:
                self.ap3d.remove(f)


# ═══════════════════════════════ yt_0085 · helpers ═══════════════════════════════
def emenda(self, tit, keep=(), keep3d=(), entra=(), rt=0.65):
    """Emenda: o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra; o que continua fica parado."""
    fam = {id(x) for k in keep for x in k.get_family()}
    sai = [m for m in self.snap() if id(m) not in fam]
    velhos = [a for a in self.aps if a not in keep3d and a.al.get_value() > 0]
    if sai or velhos:
        for m in sai:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai], *[a.some() for a in velhos], run_time=0.4)
        self.remove(*sai)
        for a in velhos:
            a.tira()
    self.titulo(tit, rt=rt, extra=entra)


def sai(self, *ms, rt=0.4, aps=()):
    """Tira objetos inteiros (FadeOut) sem mexer no resto."""
    ms = [m for m in ms if m is not None]
    for m in ms:
        for x in m.get_family():
            x.clear_updaters()
    self.play(*[FadeOut(m) for m in ms], *[a.some() for a in aps], run_time=rt)
    self.remove(*ms)
    for a in aps:
        a.tira()


Base.emenda = emenda
Base.sai = sai


class SetaViva(SetaF):
    """Seta com extremos recalculados a cada quadro: f() -> (a, b) ou None (some)."""

    def __init__(self, f, cor, w=3.4, ponta=0.19, larg=0.15, minimo=0.03):
        a, b = f() or ((0, 0), (1e-4, 0))
        super().__init__(a, b, cor, w=w, ponta=ponta, larg=larg)
        self.f, self.minimo = f, minimo

        def up(m):
            r = m.f()
            if r is None or np.hypot(r[1][0] - r[0][0], r[1][1] - r[0][1]) < m.minimo:
                m.poe((0, 0), (0, 0))
                m.set_opacity(0)
                return
            m.poe(*r)
        self.add_updater(up)
        up(self)


def mostrador(x, y, rotulo, cor=VEL, r=0.42):
    """Mostrador do motor (violeta): anel + ponteiro + rótulo embaixo."""
    circ = Circle(radius=r).set_stroke(cor, 2.6).set_fill(CARD, 0.9).move_to(P3(x, y))
    an = VGroup(circ)
    for k in range(7):
        a = math.radians(210 - 40 * k)
        an.add(seg((x + 0.78 * r * math.cos(a), y + 0.78 * r * math.sin(a)), (x + 0.93 * r * math.cos(a), y + 0.93 * r * math.sin(a)), cor, 1.6))
    pt = Line(P3(x, y), P3(x, y + 0.8 * r), stroke_width=3.2, color=WH)
    rt = tx(rotulo, x, y - r - 0.28, size=19, cor=cor)
    return VGroup(an, pt), pt, rt


def ponteiro_dial(pt, x, y, frac, r=0.42):
    a = math.radians(210 - 240 * frac)
    pt.put_start_and_end_on(P3(x, y), P3(x + 0.8 * r * math.cos(a), y + 0.8 * r * math.sin(a)))


def eixo_w(ox, oy, L_, w_por_u, marcas=((3, r"\omega_0"),), cor=DIM):
    """Eixo horizontal de ω com marcas em MathTex (violeta)."""
    g = VGroup()
    for xu, s_ in marcas:
        g.add(seg((ox + xu, oy - 0.07), (ox + xu, oy + 0.07), cor, 1.6))
        r_ = Fm([(s_, VEL)], size=24, caneta=False).move_to(P3(ox + xu, oy - 0.32))
        g.add(r_)
    return g


def curva_janela(fun, tau, ox, oy, L_, sx, sy, cor, w=3.2, op=1.0, n=260):
    """Traço x(t) numa janela que rola: mostra t de max(0, τ − L/sx) até τ (cresce da esquerda e depois rola)."""
    m = VMobject().set_stroke(cor, w, op)
    m.joint_type = LineJointType.ROUND
    Tw = L_ / sx

    def up(mm):
        tt = tau()
        if tt <= 1e-3:
            mm.set_points_as_corners([P3(ox, oy), P3(ox + 1e-4, oy)]).set_stroke(cor, w, 0)
            return
        t0 = max(0.0, tt - Tw)
        ts = np.linspace(t0, tt, n)
        mm.set_points_as_corners([P3(ox + (a - t0) * sx, oy + fun(a) * sy) for a in ts]).set_stroke(cor, w, op)
    m.add_updater(up)
    up(m)
    return m


# ═══════════════════════════════ yt_0085 · marcação dos alvos → linhas Manim ═══════════════════════
# «C|tex» = math colorido (cada símbolo leva a sua cor, também em expoente: o \color vai dentro do LaTeX);
# ‹TEXTO› = palavra em Space Grotesk; '#' no começo = moldura; '✓ ' / '⚠ ' no começo = ícone.
COR_M = {"X": X, "X1": X1, "X2": X2, "V": VEL, "A": ACC, "F": FC, "K": KM, "M": MAS, "P": ANG, "C": KC, "KC": KC,
         "U": UPOT, "G": GEO, "W": WH, "T": TURQ, "D": DIM, "H": HEAT}
TT_COR = TexTemplate()
TT_COR.add_to_preamble(r"\usepackage{xcolor}\usepackage{amssymb}")
_UNI = re.compile(r"\\,((?:rad|THz|kHz|kN|kg|cm|mm|ms|mW|mJ|nm|Hz|dB|N|m|s|J|g|W)(?:/(?:rad|kg|cm|Hz|N|m|s|J|g)(?:\^\{?-?\d\}?)?)?(?:\^\{?-?\d\}?)?)(?![A-Za-z{])")
_TOK = re.compile(r"‹(.*?)›")


def _uni(t):
    return _UNI.sub(lambda m: r"\,\mathrm{" + m.group(1) + "}", t)


def tex_cor(s):
    """«C|tex» → {\\color[HTML]{RRGGBB}tex}; unidades depois de '\\,' em romano."""
    s = s.replace("máx", r"m\acute{a}x")
    s = re.sub(r"«(\w+)\|(.*?)»", lambda m: r"{\color[HTML]{%s}%s}" % (COR_M[m.group(1)].lstrip("#").upper(), m.group(2)), s)
    return _uni(s)


_NF = {}


def nf(tex, size=M_COL):
    """número de glifos de um trecho de LaTeX (marcação aceita), para índices de voo e glyph map."""
    key = (tex, round(size, 1))
    if key not in _NF:
        _NF[key] = 0 if not tex.strip() else len(MathTex(tex_cor(tex), font_size=size, tex_template=TT_COR)[0])
    return _NF[key]


def sem_cor(s):
    return _uni(re.sub(r"«(\w+)\|(.*?)»", lambda m: m.group(2), s))


def Fc(s, size=M_COL, caneta=True):
    """MathTex de string única com cores vindas do LaTeX (marcação «C|tex»)."""
    tex = tex_cor(s)
    m = MathTex(tex + r"\ \mathrm{x}", font_size=size, tex_template=TT_COR)
    gl = m[0]
    ref = gl[-1]
    gl.remove(ref)
    m._off = ref.get_bottom()[1] - m.get_bottom()[1]
    m._h0 = m.height
    for g in gl:
        c = g.get_fill_color().to_hex().upper()
        c = WH if c == "#FFFFFF" else c
        g.set_fill(c, 1).set_stroke(c, 0)
    m._tex, m._fs, m._w0 = sem_cor(s), size, m.width
    m._caneta, m._esc, m._em_caneta = caneta, not caneta, False
    return m


def Lm(s, size=M_COL, tsize=T_COL, caneta=True, tcor=WH):
    """Linha mista da marcação: blocos ‹TEXTO› em Space Grotesk bold, o resto em MathTex colorido, na mesma linha de base."""
    partes, i = [], 0
    for m_ in _TOK.finditer(s):
        if m_.start() > i and s[i:m_.start()].strip():
            partes.append(("m", s[i:m_.start()]))
        partes.append(("t", m_.group(1)))
        i = m_.end()
    if s[i:].strip():
        partes.append(("m", s[i:]))
    if len(partes) == 1 and partes[0][0] == "m":
        return Fc(partes[0][1], size=size, caneta=caneta)
    ms = []
    for k, p in partes:
        if k == "t":
            t = p.strip()
            cor = tcor
            mm = re.match(r"^(\w+)\|(.*)$", t)
            if mm and mm.group(1) in COR_M:
                cor, t = COR_M[mm.group(1)], mm.group(2)
            ms.append(txt(t, size=tsize, color=cor, up=False))
        else:
            ms.append(Fc(p, size=size, caneta=False))
    x = 0.0
    for i, m in enumerate(ms):
        gap = 0.0 if i == 0 else 0.13 * size / M_COL
        m.shift(RIGHT * (x + gap - m.get_left()[0]) + UP * (0.0 - _base_y(m)))
        x = m.get_right()[0]
    g = VGroup(*ms)
    g._off, g._h0 = 0.0 - g.get_bottom()[1], g.height
    g._fs = size if any(k == "m" for k, _ in partes) else 0.0
    g._tex = " ".join(getattr(m, "_tex", getattr(m, "_txt", "")) for m in ms)
    g._w0 = g.width
    g._caneta, g._esc, g._em_caneta = caneta, not caneta, False
    return g


def aviso_vec(x, y, s=0.30, cor=AMB, w=2.6):
    """⚠ vetorial (triângulo âmbar com '!')."""
    h = s * 0.87
    tri = Polygon(P3(x, y + h / 2), P3(x - s / 2, y - h / 2), P3(x + s / 2, y - h / 2)).set_stroke(cor, w).set_fill(opacity=0)
    tri.joint_type = LineJointType.ROUND
    bar = Line(P3(x, y + h * 0.22), P3(x, y - h * 0.12), stroke_width=w, color=cor)
    pt = Dot(P3(x, y - h * 0.3), radius=0.022, color=cor)
    return VGroup(tri, bar, pt)


def mold_de(l, cor=MOLD):
    return moldura(l.get_left()[0] - 0.14, l.get_bottom()[1] - 0.15, l.get_right()[0] + 0.14, l.get_top()[1] + 0.13, cor=cor)


def cartao_dados(linhas, y1=-2.5, y0=-3.5):
    """Cartão DADOS (x −7,2…−0,6; painel #0B2A36 a 85 %, borda GEO fina, rótulo DADOS)."""
    box = RoundedRectangle(corner_radius=0.08, width=7.0, height=y1 - y0).set_stroke(GEO, 1.4).set_fill(PANEL, 0.85)
    box.move_to(P3(-3.5, (y0 + y1) / 2))
    rot_ = txt("DADOS", 12.4, DIM, up=False)
    rot_.move_to(P3(0, y1 - 0.17)).align_to(P3(-6.86, 0), LEFT)
    n = len(linhas)
    ls = []
    for i, s_ in enumerate(linhas):
        m = Lm(s_, size=23 if n == 1 else 22, tsize=15.6)
        m._coluna = False
        poe_em(m, -6.8, (y1 - 0.62 if n == 1 else y1 - 0.5 - 0.4 * i), "left")
        ls.append(m)
    g = VGroup(box, rot_, *ls)
    g.box, g.rot, g.ls = box, rot_, ls
    return g


class Coluna:
    """Coluna da conta em x = 0,6 (linhas LIN). Rolagem POR GRUPO de equação (v2): grupo = uma linha que não começa
    com \\qquad/\\ \\ /~ mais as suas continuações; ao chegar a 9ª sublinha, sobem grupos inteiros (os mais antigos)
    até caberem 8 linhas."""

    def __init__(self, cena):
        self.c = cena
        self.itens = []        # [(grupo mobject, slot, continuação?)]
        self.n = 0
        self.rolou = False

    def _slot(self):
        return len(self.itens)

    def _poe_espaco(self):
        """Antes da 9ª sublinha: remove grupos inteiros do topo até sobrarem ≤ 7 linhas e sobe o resto."""
        if len(self.itens) < 8:
            return
        c = self.c
        k = 0
        while len(self.itens) - k > 7:
            k += 1
            while k < len(self.itens) and self.itens[k][2]:
                k += 1
        sai_ = [g for g, _, _ in self.itens[:k]]
        fica = self.itens[k:]
        for g in sai_:
            for x in g.get_family():
                x.clear_updaters()
        anims = [FadeOut(g) for g in sai_] + [g.animate.shift(UP * (0.75 * k)) for g, _, _ in fica]
        c.play(*anims, run_time=0.55)
        c.remove(*sai_)
        self.itens = [(g, i, ct) for i, (g, _, ct) in enumerate(fica)]
        self.rolou = True
        print(f"[rolagem] {c.lote} {c._aid} {c.t:.2f} grupo de {k} linhas")

    def nova(self, mk, x=COLX):
        """Cria a próxima sublinha (sem desenhar). Retorna (linha, ícone)."""
        self._poe_espaco()
        mold = mk.startswith("#")
        mk = mk.lstrip("#")
        cont = mk.startswith(("\\qquad", "\\ \\ ", "~"))
        ic = None
        x0 = x
        y = LIN[self._slot()]
        if mk.startswith("~"):
            mk = mk[1:]
            x0 += 0.42
            cont = True
        if mk.startswith("✓ ") or mk.startswith("⚠ "):
            ic = check_vec(x0 + 0.13, y - 0.02, s=0.24, cor=TURQ, w=3.4) if mk[0] == "✓" else aviso_vec(x0 + 0.13, y - 0.02)
            mk = mk[2:]
            x0 += 0.42
        m = poe(Lm(mk), y, x0)
        m._mold = mold
        m._cont = cont
        return m, ic

    def registra(self, *ms):
        g = VGroup(*[m for m in ms if m is not None])
        cont = any(getattr(m, "_cont", False) for m in ms if m is not None)
        self.itens.append((g, self._slot(), cont))
        self.n += 1
        return g


def _ntot(mk):
    return len(glifos(Lm(mk.lstrip("#~").replace("✓ ", "", 1).replace("⚠ ", "", 1))))


def _col_w(self, *mks, extra=(), reserva=0.25, rmin=0.06, rmax=6.0, voos=None, depois=()):
    """Escreve sublinhas da coluna no gatilho corrente, uma depois da outra, na caneta, no ritmo da fala: a duração
    total é a do trecho de fala do gatilho (do gatilho ao próximo, menos a reserva), dividida entre as sublinhas
    pelo número de glifos. voos = {i_sublinha: [(src, idx_glifos)] ou função(out) → lista}; depois = animações
    tocadas junto com a moldura/fim."""
    if getattr(self, "col", None) is None:
        self.col = Coluna(self)
    voos = voos or {}
    out = []
    t_ini = self.t
    tots = [PASSO * max(1, _ntot(mk)) + DG for mk in mks]
    fim_alvo = self.tb() - reserva
    if self._ib >= len(ANC[self._aid]["gatilhos"]):
        fim_alvo = self.alvo / FPS - 1.2
    for i, mk in enumerate(mks):
        m, ic = self.col.nova(mk)
        folga = fim_alvo - self.t - 0.45 * sum(1 for mm in mks[i:] if mm.startswith("#"))
        ritmo = min(rmax, max(rmin, folga / max(0.1, sum(tots[i:]))))
        ex = list(extra) if i == 0 else []
        if ic is not None:
            ex.append(Create(ic))
        if i in voos:
            vv = voos[i](out) if callable(voos[i]) else voos[i]
            self.escreve(m, voos=vv, extra=tuple(ex), ritmo=ritmo)
        else:
            an = caneta(m, ritmo=ritmo)
            self.play(an, *ex, run_time=max(an.tot, 0.5 if ex else 0))
            self._reg_pena(m)
        mo = None
        if m._mold:
            mo = mold_de(m)
            self.play(Create(mo), *(depois if i == len(mks) - 1 else ()), run_time=max(0.2, min(0.45, fim_alvo + 0.5 * reserva - self.t)))
        elif depois and i == len(mks) - 1:
            self.play(*depois, run_time=max(0.25, min(0.6, fim_alvo + 0.5 * reserva - self.t)))
        self.col.registra(ic, m, mo)
        out.append(m)
    print(f"[ritmo] {self.lote} {self._aid} dur {self.t - t_ini:.2f} fala {max(0.1, fim_alvo + reserva - t_ini):.2f} linhas {len(mks)}")
    return out[0] if len(out) == 1 else out


def _col_zera(self):
    self.col = Coluna(self)


Base.w = _col_w
Base.col_zera = _col_zera
