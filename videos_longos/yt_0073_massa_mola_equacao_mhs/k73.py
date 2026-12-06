"""yt_0073 · FÍSICA II · EP. 01 · kit da unidade.

Portado do kit.py/k71.py do yt_0071 (relógio por quadro, âncoras an/gat, caneta glifo a glifo, portão FLASH, glyph map, voo, still),
sem o fundo violeta, sem papel(ax) e sem projeção oblíqua. O fundo é o oficial da Física II (assets/fisica2/fundo.py, imagem da câmera).
Vocabulário de física (bancada, mola, setas finas, eixos sobre a retícula, chaves, moldura, selo, cartão ENSINO MÉDIO) em unidades do Manim,
na geometria do gerador dos alvos (referencia/quadros_alvo_v1/qa21.py).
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

config.media_dir = os.environ.get("MEDIA_DIR", str(AQUI / "media"))

# ── paleta (padrão Física II §2; proposta §6 "cores") ────────────────────────────────────────────────────
X = "#D2823A"; X1 = "#F2A65E"; X2 = "#B8692E"          # deslocamento x, A, y (e a família do isocronismo)
VEL = "#9C8CFF"                                        # v, v0, ω, T, f
ACC = "#3FE08B"                                        # a, g
FC = "#5AA2FF"                                         # F, ΣF
KM = "#9CC7FF"                                         # k da mola (azul-gelo)
MAS = "#FF7EB6"                                        # m
ANG = "#FFC24D"                                        # φ
GEO = "#B8C4DA"                                        # ΔL, comprimentos fixos
DIM = "#8FA3C4"
WH = "#F5F7FF"
STEEL = "#7A8696"
BLOCO = "#2A3442"
TURQ = "#2EE6D0"
MOLD = "#8CFFD2"
CARD = "#0A1E28"
SELO_F = "#081A22"

TOPO = "OSCILAÇÕES E ONDAS · MASSA–MOLA E A EQUAÇÃO DO MHS"
COLX = 1.0                                   # v2 (G5): coluna em x = 1,0
LIN = [3.0 - 0.75 * n for n in range(9)]     # sem selo
LINS = [2.0 - 0.75 * n for n in range(8)]    # com o selo no topo da coluna (y 2,5 a 3,0)
PAREDE, EQ = -7, -4                          # v2 (G1)


PISO = 19          # v3 · G11: nenhum texto abaixo de 19 pt do gerador (26 px de fonte a 1080p)


def FS(s):
    """tamanho matplotlib do alvo (pt) → font_size do MathTex (com o piso G11)."""
    return 1.2 * max(s, PISO)


def TS(s):
    """tamanho matplotlib do alvo (pt) → tamanho do Text Space Grotesk."""
    return 0.865 * max(s, PISO)


def TS_LIVRE(s):
    """sem piso: só o trailer (vinhetas do alvo v2, que o handoff v3 manda não mexer)."""
    return 0.865 * s
M_COL = 36          # MathTex da coluna (≈ 35 px de versal a 1080p, como o alvo)
T_COL = 20.4          # texto (Space Grotesk bold) dentro da coluna
XMAX = 7.0          # v3 · G12: nada da coluna passa de x = 7,0

FPS = int(os.environ.get("FPS_RENDER", "15"))
FRAC = 0.02 / FPS
STILL = float(os.environ["STILL"]) if os.environ.get("STILL") else None
ANC = json.loads((AQUI / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]
LEAD = 0.15
RODADA = os.environ.get("RODADA", "v1")
QA_DIR = AQUI / "renders" / RODADA / "qa"


def P3(x, y, z=0.0):
    return np.array([x, y, z], dtype=float)


def px(p):
    """ponto do Manim → (x, y) em px a 1080p."""
    return (960 + p[0] * 120, 540 - p[1] * 120)


# ── texto ────────────────────────────────────────────────────────────────────────────────────────────
def txt(s, size=T_COL, color=WH, op=1.0, bold=True, up=True):
    """Texto de tela: Space Grotesk (bold = 'official', senão Medium). Nunca matemática aqui."""
    s = s.upper() if up else s
    if bold:
        m = official_text(s, DISPLAY_FONT, BOLD, size, oversample=2, color=color)
    else:
        m = screen_text(s, size, color=color, oversample=4 if len(s) < 34 else 2)
    m._txt = s
    m._sz = size
    m._h_ini = m.height
    return m.set_opacity(op)


def _base_y(m):
    """linha de base. MathTex/linha: medida por um 'x' de referência compilado junto e retirado (Fm); texto: mediana do fundo dos glifos."""
    if getattr(m, "_off", None) is not None and m.height > 0:
        return m.get_bottom()[1] + m._off * m.height / m._h0
    gs = [g for g in m.family_members_with_points() if len(g.points)]
    return float(np.median([g.get_bottom()[1] for g in gs])) if gs else m.get_bottom()[1]


def _nglifos(tex, size):
    if tex.strip() in ("", r"\,", r"\;", r"\quad", r"\ ", r"\qquad"):
        return 0
    return len(MathTex(tex, font_size=size)[0])


def Fm(pares, size=M_COL, caneta=True):
    """MathTex de string única (serve ao TransformByGlyphMap), colorida por partes: pares = [(tex, cor)] (cor None = branco).
    A contagem de glifos de cada parte vem da compilação da parte sozinha (as partes precisam ser LaTeX completo)."""
    pares = [(p, WH) if isinstance(p, str) else (p[0], WH if p[1] is None else p[1]) for p in pares]
    tex = " ".join(p for p, _ in pares)
    m = MathTex(tex + r"\ \mathrm{x}", font_size=size)
    gl = m[0]
    ref = gl[-1]
    gl.remove(ref)
    m._off = ref.get_bottom()[1] - m.get_bottom()[1]
    m._h0 = m.height
    i = 0
    cores = []
    for p, c in pares:
        n = _nglifos(p, size)
        if isinstance(c, (list, tuple)):          # cor glifo a glifo (raiz: [√, barra, conteúdo...])
            assert len(c) == n, (p, len(c), n)
            cores += list(c)
        else:
            cores += [c] * n
        i += n
    if len(cores) != len(gl):
        print(f"[Fm] AVISO contagem {len(cores)} ≠ {len(gl)} em {tex!r}")
        cores = (cores + [WH] * len(gl))[:len(gl)]
    for g, c in zip(gl, cores):
        g.set_fill(c, 1).set_stroke(c, 0)
    m._tex = tex
    m._fs = size
    m._caneta, m._esc, m._em_caneta = caneta, not caneta, False
    return m


def linha(pares, size=M_COL, tsize=T_COL, caneta=True):
    """Linha mista: partes '@TEXTO' em Space Grotesk bold, o resto em MathTex; alinhadas pela linha de base, esquerda → direita.
    Sem '@': uma MathTex só (Fm)."""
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
            ms[-1]._lead = s.startswith(" ") or s.startswith(":") is False
        else:
            ms.append(Fm(b, size=size, caneta=False))
    x = 0.0
    y0 = 0.0
    for i, m in enumerate(ms):
        gap = 0.0 if i == 0 else 0.14 * size / M_COL
        m.shift(RIGHT * (x + gap - m.get_left()[0]) + UP * (y0 - _base_y(m)))
        x = m.get_right()[0]
    g = VGroup(*ms)
    g._off, g._h0 = 0.0 - g.get_bottom()[1], g.height
    g._fs = size
    g._tex = " ".join(getattr(m, "_tex", getattr(m, "_txt", "")) for m in ms)
    g._caneta, g._esc, g._em_caneta = caneta, not caneta, False
    return g


def poe(m, y, x=COLX):
    """coluna: borda esquerda em x, linha de base em y (como o alvo: va=baseline)."""
    m.shift(RIGHT * (x - m.get_left()[0]) + UP * (y - _base_y(m)))
    return m


def L(pares, y, x=COLX, size=M_COL, tsize=T_COL, s=None):
    """linha da coluna; `s` = tamanho do alvo (pontos do matplotlib, 30 = padrão) → MathTex 40·s/30, texto 21·s/30."""
    if s is not None:
        size, tsize = M_COL * s / 30, T_COL * s / 30
    m = poe(linha(pares, size=size, tsize=tsize), y, x)
    if m.get_right()[0] > XMAX - 0.02:                 # encaixa na largura da coluna (x ≤ 7,0 u), mantendo a borda esquerda e a linha de base
        k = (XMAX - 0.02 - x) / (m.get_right()[0] - x)
        b0 = _base_y(m)
        m.scale(k, about_point=P3(x, b0))
        m._fs = getattr(m, "_fs", size) * 1.0
        print(f"[largura] ajuste ×{k:.3f} {getattr(m, '_tex', '')[:50]!r}")
    return m


def glifos(m):
    return [g for g in m.family_members_with_points() if isinstance(g, VMobject)]


CANETA_W = 1.5
PASSO, DG = 0.11, 0.42      # passo entre glifos e duração de cada glifo (caneta finíssima, sem pressa)


class _Caneta(Animation):
    """Contorno fino glifo a glifo (esquerda → direita), depois o preenchimento. Nada aparece antes da vez."""

    def __init__(self, m, atraso=0.0, ritmo=1.0, **kw):
        self.atraso = atraso
        self.passo, self.dg = PASSO * ritmo, DG * ritmo
        gs = sorted(glifos(m), key=lambda g: (round(g.get_left()[0], 2), -g.get_center()[1]))
        self.gl = gs
        self.orig = [g.copy() for g in gs]
        self.n = len(gs)
        self.tot = atraso + self.passo * max(0, self.n - 1) + self.dg
        m._em_caneta = True
        super().__init__(m, rate_func=linear, introducer=True, run_time=self.tot, **kw)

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


def ja_escrita(m):
    m._esc = True
    return m


# ── desenho ──────────────────────────────────────────────────────────────────────────────────────────
def seg(a, b, cor, w=2.2, op=1.0):
    return Line(P3(*a), P3(*b), stroke_width=w, color=cor).set_stroke(opacity=op)


def tracejado(a, b, cor=WH, w=1.6, op=0.75, dash=0.11):
    ln = Line(P3(*a), P3(*b))
    n = max(2, int(ln.get_length() / (2 * dash)))
    return DashedLine(P3(*a), P3(*b), dash_length=dash, dashed_ratio=0.5, stroke_width=w, color=cor).set_stroke(opacity=op)


class SetaF(VMobject):
    """Seta fina horizontal ou qualquer: haste + ponta triangular cheia. `ponta` em u (comprimento da ponta)."""

    def __init__(self, a, b, cor, w=3.6, ponta=0.2, larg=0.17, **kw):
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
        n = np.array([-u[1], u[0], 0])
        pt = min(self.pt, 0.6 * L_)
        lg = self.lg * pt / self.pt
        base = b - u * pt
        self.haste.set_points_as_corners([a, base + u * 0.01]).set_stroke(self.cor, self.w, 1)
        self.cab.set_points_as_corners([b, base + n * lg / 2, base - n * lg / 2, b]).set_fill(self.cor, 1).set_stroke(self.cor, 0.5, 1)
        return self


def seta(a, b, cor, w=3.6, ponta=0.2, larg=0.17):
    return SetaF(a, b, cor, w=w, ponta=ponta, larg=larg)


def mola_pts(x0, x1, y, n=10, amp=0.17, vertical=False):
    t = np.linspace(0, 1, 2 * n + 3)
    off = np.r_[0, [amp * (-1) ** i for i in range(2 * n + 1)], 0]
    if vertical:
        return [P3(y + o, x0 + (x1 - x0) * s) for s, o in zip(t, off)]
    return [P3(x0 + (x1 - x0) * s, y + o) for s, o in zip(t, off)]


def mola(x0, x1, y, n=10, amp=0.17, cor=STEEL, w=3.6, vertical=False):
    m = VMobject().set_points_as_corners(mola_pts(x0, x1, y, n, amp, vertical)).set_stroke(cor, w, 1)
    m.joint_type = LineJointType.ROUND
    return m


class Bancada(VGroup):
    """Bancada horizontal: parede, piso, mola (10 espiras, estica junto), bloco s×s (borda rosa), m no centro, k acima, equilíbrio tracejado.
    `d` (ValueTracker): deslocamento do centro do bloco a partir de `eq` (u)."""

    def __init__(self, piso=0, parede=PAREDE, eq=EQ, s=1.0, d=0.0, rot_m="m", rot_k="k", xfim=None, eq_lbl=True, eq_linha=True,
                 kcor=KM, borda=3.3, molaw=3.6, amp=None, msize=None, kpos=None, hpar=None, n=10):
        super().__init__()
        self.piso, self.parede, self.eq, self.s = piso, parede, eq, s
        self.d = ValueTracker(d)
        xfim = xfim if xfim is not None else eq + 3
        self.n = n
        self.ym = piso + 0.5 * min(s, 1)             # altura da mola (v2: meio do bloco de 1 u; bloco maior fica com a mola embaixo)
        self.amp = 0.15 * min(s, 1) if amp is None else amp
        hp = 2.0 if hpar is None else hpar
        self.par = Rectangle(width=0.16, height=hp, stroke_width=0).set_fill(STEEL, 1).move_to(P3(parede - 0.08, piso + hp / 2))
        self.pis = seg((parede, piso), (xfim, piso), STEEL, 3.0)
        self.mol = mola(parede, self._bx(), self.ym, n=n, amp=self.amp, w=molaw)
        self.blo = RoundedRectangle(corner_radius=0.06, width=s, height=s, stroke_width=borda).set_stroke(MAS, borda).set_fill(BLOCO, 1)
        self.blo.move_to(P3(eq + d, piso + s / 2))
        self.add(self.par, self.pis, self.mol, self.blo)
        self.lm = None
        if rot_m:
            self.lm = MathTex(rot_m, font_size=msize or 33 * s ** 0.5).set_color(MAS).move_to(self.blo)
            self.add(self.lm)
        self.lk = None
        if rot_k:
            self.lk = MathTex(rot_k, font_size=FS(22)).set_color(kcor)
            self.ky = self.ym + 0.38 if kpos is None else kpos[1]
            self.lk.move_to(P3((parede + self._bx()) / 2, self.ky))
            self.lk.add_updater(lambda m: m.move_to(P3((self.parede + self._bx()) / 2, self.ky)))
            self.add(self.lk)
        self.leq = tracejado((eq, piso - 0.25), (eq, piso + s + 0.3)) if eq_linha else None
        if self.leq is not None:
            self.add(self.leq)
        self.lx0 = None
        if eq_lbl:
            self.lx0 = Fm([("x", X), ("=0", WH)], size=FS(19), caneta=False).move_to(P3(eq, piso + s + 0.52))
            self.add(self.lx0)
        self.mol.add_updater(lambda m: m.set_points_as_corners(mola_pts(self.parede, self._bx(), self.ym, n=self.n, amp=self.amp)))
        # G2: a tracejada passa atrás do bloco e da mola; m e textos na frente
        if self.leq is not None:
            self.leq.set_z_index(-2)
        self.mol.set_z_index(-1)
        self.blo.add_updater(lambda m: m.move_to(P3(self.eq + self.d.get_value(), self.piso + self.s / 2)))
        if self.lm is not None:
            self.lm.add_updater(lambda m: m.move_to(self.blo.get_center() + 0.0 * UP))

    def _bx(self):
        return self.eq + self.d.get_value() - self.s / 2

    def xc(self):
        return self.eq + self.d.get_value()


def vet_lbl(pares, size=28):
    return Fm(pares, size=size, caneta=False)


class Vet(VGroup):
    """Seta fina horizontal em y, de x0 com comprimento dx (função ou número); rótulo sempre além da ponta. Some quando |dx| < 0,02."""

    def __init__(self, x0, y, dx, cor, pares, size=28, w=3.6, pares_neg=None, g0=1.0):
        super().__init__()
        self.g = ValueTracker(g0)      # fator de crescimento (GrowArrow pelo valor: 0 → 1)
        self.f0 = x0 if callable(x0) else (lambda v=x0: v)
        self.fd = dx if callable(dx) else (lambda v=dx: v)
        self.y = y
        self.s = SetaF((0, y), (1, y), cor, w=w)
        self.rp = vet_lbl(pares, size)
        self.rn = vet_lbl(pares_neg, size) if pares_neg else None
        self.r = self.rp
        self.add(self.s, self.rp, *([self.rn] if self.rn is not None else []))
        self.atualiza()
        self.add_updater(lambda m: m.atualiza())

    def atualiza(self):
        x0, dx = self.f0(), self.fd() * self.g.get_value()
        sg = 1 if self.fd() >= 0 else -1
        vis = abs(dx) > 0.02
        self.s.poe((x0, self.y), (x0 + (dx if vis else 0.0), self.y))
        self.s.set_opacity(1 if vis else 0)
        tip = x0 + dx
        if self.rn is not None:
            self.r = self.rp if sg > 0 else self.rn
            (self.rn if sg > 0 else self.rp).set_opacity(0)
        if sg > 0:
            self.r.move_to(P3(0, self.y)).align_to(P3(tip + 0.14, 0), LEFT)
        else:
            self.r.move_to(P3(0, self.y)).align_to(P3(tip - 0.14, 0), RIGHT)
        self.r.shift(UP * (self.y - 0.1 - _base_y(self.r) + 0.0))
        self.r.set_opacity(1 if vis else 0)
        return self


def eixos(ox, oy, L_, h=1.25, rot="t", cor=DIM, roty=(("x", X),), x0=None, h0=None):
    """Eixos sobre a retícula: horizontal de ox (ou x0) a ox+L, vertical de oy−h0 a oy+h. Rótulo t branco no fim, x no topo."""
    g = VGroup()
    xa = ox if x0 is None else x0
    g.add(seg((xa, oy), (ox + L_, oy), cor, 2.2))
    g.add(SetaF((ox + L_ - 0.05, oy), (ox + L_ + 0.2, oy), cor, w=2.2, ponta=0.18, larg=0.15))
    g.add(seg((ox, oy - (h if h0 is None else h0)), (ox, oy + h), cor, 2.2))
    if roty:                         # v2 (C12): rótulo à esquerda do topo do eixo
        r = Fm(list(roty), size=FS(19), caneta=False)
        r.shift(RIGHT * (ox - 0.14 - r.get_right()[0]) + UP * (oy + h - 0.05 - _base_y(r)))
        g.add(r)
    if rot:
        r = MathTex(rot, font_size=FS(20)).set_color(WH)
        r.shift(RIGHT * (ox + L_ + 0.42 - r.get_center()[0]) + UP * (oy - 0.12 - r.get_bottom()[1]))
        g.add(r)
    return g


def curva(ox, oy, L_, f, cor, w=4.6, t0=0.0, n=600, op=1.0):
    t = np.linspace(t0, L_, n)
    m = VMobject().set_points_smoothly([P3(ox + s, oy + f(s)) for s in t]) if n < 80 else VMobject().set_points_as_corners([P3(ox + s, oy + f(s)) for s in t])
    return m.set_stroke(cor, w, op)


def curva_trac(ox, oy, L_, f, cor, w=3.0, op=0.5, dash=0.1):
    return DashedVMobject(curva(ox, oy, L_, f, cor, w, op=op), num_dashes=int(L_ / dash / 1.3)).set_stroke(cor, w, op)


def chave_h(x0, x1, y, cor, pares=None, cima=True, size=30, w=2.4, txt_=None, tsize=16):
    d = 0.14 if cima else -0.14
    g = VGroup(VMobject().set_points_as_corners([P3(x0, y - d), P3(x0, y), P3(x1, y), P3(x1, y - d)]).set_stroke(cor, w),
               seg(((x0 + x1) / 2, y), ((x0 + x1) / 2, y + d * 0.8), cor, w))
    if pares:
        r = Fm(pares, size=size, caneta=False)
        yb = y + (0.3 if cima else -0.55)
        r.move_to(P3((x0 + x1) / 2, 0)).shift(UP * (yb - _base_y(r)))
        g.add(r)
    if txt_:
        r = txt(txt_, tsize, cor)
        r.move_to(P3((x0 + x1) / 2, y + (0.38 if cima else -0.45)))
        g.add(r)
    return g


def chave_v(x, y0, y1, cor, pares=None, lado=-1, size=30, w=2.4):
    d = 0.14 * lado
    g = VGroup(VMobject().set_points_as_corners([P3(x - d, y0), P3(x, y0), P3(x, y1), P3(x - d, y1)]).set_stroke(cor, w),
               seg((x, (y0 + y1) / 2), (x + d * 0.8, (y0 + y1) / 2), cor, w))
    if pares:
        r = Fm(pares, size=size, caneta=False)
        r.move_to(P3(x + 0.45 * lado, (y0 + y1) / 2))
        g.add(r)
    return g


def moldura(x0, y0, x1, y1, cor=MOLD, w=2.5):
    return RoundedRectangle(corner_radius=0.1, width=x1 - x0, height=y1 - y0).set_stroke(cor, w).set_fill(opacity=0).move_to(P3((x0 + x1) / 2, (y0 + y1) / 2))


def selo(x, y, s, borda, size=14, w=None, h=0.48):
    t = txt(s, size, WH)
    w = w or t.width + 0.5
    r = RoundedRectangle(corner_radius=0.1, width=w, height=h).set_stroke(borda, 2.5).set_fill(SELO_F, 1).move_to(P3(x, y))
    t.move_to(P3(x, y))
    g = VGroup(r, t)
    g._txt = s
    return g


def eixo_x(y=-1, x0=-7, x1=-0.5, eq=EQ):
    """eixo x laranja sob a bancada (v2, C6): marcas a cada 0,5 u (inteiras maiores), x no fim, 0 acima à esquerda da tracejada."""
    g = VGroup(seg((x0, y), (x1, y), X, 2.5), SetaF((x1 - 0.05, y), (x1 + 0.2, y), X, w=2.5, ponta=0.18, larg=0.15))
    xi = x0 + 1
    while xi < x1 - 1e-6:
        h = 0.14 if abs(xi - round(xi)) < 1e-6 else 0.08
        g.add(seg((xi, y - h), (xi, y + h), X, 1.7))
        xi += 0.5
    g.add(MathTex("x", font_size=FS(20)).set_color(X).move_to(P3(x1 + 0.45, y)))
    z = MathTex("0", font_size=FS(18)).set_color(WH)
    z.shift(RIGHT * (eq - 0.12 - z.get_right()[0]) + UP * (y + 0.2 - z.get_bottom()[1]))
    g.add(z)
    return g


def moldura_em(x0, y, pares, s=30, cor=MOLD):
    """G6 (moldura_em do qa21_v2): caixa de 1 u de altura, bordas em múltiplos de 0,5 u; a linha se acomoda no centro
    (centro = múltiplo de 0,5 u logo abaixo de y + 0,15; baseline = centro − 0,15). Devolve (linha, moldura)."""
    yc = math.floor((y + 0.15) * 2) / 2
    yb = yc - 0.15 * s / 30
    ln = L(pares, yb, x=x0, s=s)

    def meio(v, lado):
        r = round(v * 2) / 2
        if lado < 0 and r > v - 0.15:
            r -= 0.5
        if lado > 0 and r < v + 0.15:
            r += 0.5
        return r
    if ln.get_right()[0] > 6.7:                       # G12: a moldura (0,3 u além da linha, em meio u) não passa de x = 7,0
        k = (6.7 - x0) / (ln.get_right()[0] - x0)
        ln.scale(k, about_point=P3(x0, yb))
    xa, xb = meio(ln.get_left()[0] - 0.15, -1), meio(ln.get_right()[0] + 0.15, 1)
    return ln, moldura(xa, yc - 0.5, xb, yc + 0.5, cor=cor)


def selo2(x0, y0, x1, s, borda, size=15):
    """selo de 0,5 u de altura com bordas em múltiplos de 0,5 u."""
    r = RoundedRectangle(corner_radius=0.1, width=x1 - x0, height=0.5).set_stroke(borda, 2.5).set_fill(SELO_F, 1).move_to(P3((x0 + x1) / 2, y0 + 0.25))
    t = txt(s, TS(size), WH).move_to(P3((x0 + x1) / 2, y0 + 0.25))
    g = VGroup(r, t)
    g._txt = s
    return g


def selo_topo():
    return selo2(COLX, 2.5, COLX + 5.0, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ, size=14)


def cartao_v2(pares):
    """G5: cartão ENSINO MÉDIO sempre em x 4…7, y −3…−2. Devolve (caixa+etiqueta, fórmula, ✓)."""
    r = RoundedRectangle(corner_radius=0.1, width=3, height=1).set_stroke(GEO, 2.0).set_fill(CARD, 0.95).move_to(P3(5.5, -2.5))
    t = txt("ENSINO MÉDIO", TS(10), GEO)
    t.shift(RIGHT * (4.18 - t.get_left()[0]) + UP * (-2.22 - t.get_center()[1]))
    f = Fm(pares, size=FS(19), caneta=False)
    f.shift(RIGHT * (4.2 - f.get_left()[0]) + UP * (-2.78 - _base_y(f)))
    ok = MathTex(r"\checkmark", font_size=FS(20)).set_color(TURQ).move_to(P3(6.72, -2.6))
    return VGroup(r, t), f, ok


def check(x, y, size=19, cor=TURQ):
    c = Text("✓", font="Segoe UI Symbol", font_size=size).set_color(cor).move_to(P3(x, y))
    return c


def cartao_em(x, y, linhas, escala=1.0):
    """cartão ENSINO MÉDIO pequeno no canto (passo 2 da ponte). linhas = [pares]. Devolve (grupo, [fórmulas], (x_ok, [y_ok]))."""
    w, h = 3.3 * escala, (0.62 + 0.55 * len(linhas)) * escala
    r = RoundedRectangle(corner_radius=0.1, width=w, height=h).set_stroke(GEO, 2.2).set_fill(CARD, 0.95).move_to(P3(x + w / 2, y - h / 2))
    t = txt("ENSINO MÉDIO", 11.5 * escala, GEO)
    t.move_to(P3(0, y - 0.26 * escala)).align_to(P3(x + 0.18, 0), LEFT)
    fs, ys = [], []
    for i, pares in enumerate(linhas):
        yy = y - (0.75 + 0.55 * i) * escala
        f = Fm(pares, size=27 * escala, caneta=False)
        if f.width > w - 0.85:
            f.scale((w - 0.85) / f.width)
        f.shift(RIGHT * (x + 0.25 - f.get_left()[0]) + UP * (yy - 0.1 - _base_y(f)))
        fs.append(f)
        ys.append(yy)
    g = VGroup(r, t, *fs)
    return g, fs, (x + w - 0.32, ys)


def ponto(x, y, r=0.09, cor=WH):
    return Dot(P3(x, y), radius=r, color=cor)


def suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


class Relogio:
    """fase de um MHS no relógio do lote, com pausa e retomada (a fase não salta)."""

    def __init__(self, cena, w):
        self.c, self.w, self.t0, self.f0, self.on = cena, w, cena.tc(), 0.0, True

    def fase(self):
        return self.f0 + (self.w * (self.c.tc() - self.t0) if self.on else 0.0)

    def pausa(self):
        self.f0, self.on = self.fase(), False

    def segue(self):
        if not self.on:
            self.t0, self.on = self.c.tc(), True


# ── cena base ────────────────────────────────────────────────────────────────────────────────────────
class Base(Scene):
    """Todo `play` é quantizado em quadros inteiros e arrasta o relógio `self.clk` (segundos do lote)."""
    CANTO = True
    ANTES = None        # título da cena anterior, presente no 1º quadro do lote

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
        if self.CANTO:
            self.add(self.h1)
            if self.ANTES:
                self.h2 = self._canto(txt(self.ANTES, 20.5, color=WH, bold=True), 3.75)
                self.add(self.h2)
        self._aid, self._q0, self._off, self.alvo = None, 0, None, 0
        self.flash = 0
        self.sobre = []
        self.tam, self.marg = [], []
        self.log_pena = []
        self.mhs = []          # (lote, aid, t, nome, x_desenhado, x_esperado)

    @property
    def t(self):
        return self.nq / FPS

    def tc(self):
        return self.clk.get_value()

    # tempo ---------------------------------------------------------------------------------------------
    def play(self, *anims, run_time=None, **kw):
        if self._pend:
            anims, self._pend = (*anims, *self._pend), []
        self._still()
        from manim.animation.animation import prepare_animation
        anims = [prepare_animation(a) for a in anims]
        for a in anims:                       # fades não congelam o MHS (bloco e sombra seguem no mesmo quadro)
            if isinstance(a, (FadeIn, FadeOut)):
                a.suspend_mobject_updating = False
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

    def update_to_time(self, t):
        super().update_to_time(t)
        if getattr(self, "_em_play", False):
            self._porta_flash()
            if os.environ.get("QA_SOBRE") == "1":
                self._amostra_sobre()

    # ── Q-SOBRE (v2): amostra a cada 0,5 s (só na passada seca com QA_SOBRE=1) ─────────────────────────────
    def _unidades(self):
        """textos (unidade = objeto com _tex/_txt, MathTex ou Text, sem descer) e traços (folhas VMobject fora de texto)."""
        txts, drs = [], []
        fix = {id(x) for m in self.fixos() for x in m.get_family()}

        def anda(m, z_pai=0):
            if id(m) in fix or isinstance(m, (ValueTracker, ImageMobject)):
                return
            z = getattr(m, "z_index", 0) or z_pai
            if getattr(m, "_tex", None) is not None or getattr(m, "_txt", None) is not None or isinstance(m, (MathTex, Text, SingleStringMathTex)):
                if any(g.get_fill_opacity() > 0.2 for g in glifos(m)):
                    txts.append(m)
                return
            if isinstance(m, VMobject) and len(m.points) and not m.submobjects:
                vis = (m.get_stroke_width() > 0.3 and m.get_stroke_opacity() > 0.15) or m.get_fill_opacity() > 0.15
                if vis:
                    drs.append((m, z))
            for c in m.submobjects:
                anda(c, z)
        for m in self.mobjects:
            anda(m)
        return txts, drs

    @staticmethod
    def _pt(t):
        """tamanho em pt do gerador do alvo (19 pt = 26 px de fonte a 1080p): Text = size/0,865, MathTex = font_size/1,2."""
        h = t.height
        if h <= 1e-6:
            return None
        if getattr(t, "_sz", None) is not None and getattr(t, "_h_ini", 0) > 0:
            return t._sz * h / t._h_ini / 0.865
        if getattr(t, "_fs", None) is not None and getattr(t, "_h0", 0) > 0:
            return t._fs * h / t._h0 / 1.2
        if isinstance(t, (MathTex, SingleStringMathTex)):
            return t.font_size / 1.2
        if isinstance(t, Text):
            return t.font_size / 0.865
        return None

    def _amostra_sobre(self):
        tq = self.tc()
        if tq + 1e-6 < getattr(self, "_prox_sobre", 0.0):
            return
        self._prox_sobre = math.floor(tq / 0.5 + 1e-6) * 0.5 + 0.5
        LIM = 12 / 120
        txts, drs = self._unidades()
        nm_ = lambda m: str(getattr(m, "_tex", getattr(m, "_txt", type(m).__name__)))[:40]
        for t in txts:                                   # Q-TAMANHO (v3): tamanho equivalente em pt do gerador (piso 19)
            pt = self._pt(t)
            if pt is not None:
                self.tam.append((self.lote, self._aid, round(tq, 2), nm_(t), round(pt, 1)))
            if t.get_right()[0] > 7.0 + 0.02:            # Q-MARGEM (v3): nada passa de x = 7,0
                self.marg.append((self.lote, self._aid, round(tq, 2), "texto", nm_(t), round(t.get_right()[0], 3)))
        for d, z in drs:
            if isinstance(d, (RoundedRectangle, Rectangle)) and d.get_right()[0] > 7.0 + 0.02:
                self.marg.append((self.lote, self._aid, round(tq, 2), "caixa", type(d).__name__ + f" @({d.get_center()[0]:.2f},{d.get_center()[1]:.2f})", round(d.get_right()[0], 3)))
        caixas = [(t, t.get_left()[0], t.get_bottom()[1], t.get_right()[0], t.get_top()[1]) for t in txts]
        nome = lambda m: str(getattr(m, "_tex", getattr(m, "_txt", type(m).__name__)))[:40]
        for i, (a, ax0, ay0, ax1, ay1) in enumerate(caixas):
            for b, bx0, by0, bx1, by1 in caixas[i + 1:]:
                dx = max(0.0, max(ax0, bx0) - min(ax1, bx1))
                dy = max(0.0, max(ay0, by0) - min(ay1, by1))
                if max(dx, dy) < LIM and not (a in b.get_family() or b in a.get_family()):
                    self.sobre.append((self.lote, self._aid, round(tq, 2), "texto×texto", nome(a), nome(b), round(max(dx, dy) * 120, 1)))
            for d, z in drs:
                if z < 0 or type(d).__name__ == "VMobjectFromSVGPath":
                    # G2 (tracejada e cursor atrás) e glifos soltos de uma transformação em curso
                    continue                                 # G2: tracejada e cursor passam atrás (z < 0)
                dx0, dy0, dx1, dy1 = d.get_left()[0], d.get_bottom()[1], d.get_right()[0], d.get_top()[1]
                if d.get_fill_opacity() > 0.15 and dx0 <= ax0 + 1e-3 and dx1 >= ax1 - 1e-3 and dy0 <= ay0 + 1e-3 and dy1 >= ay1 - 1e-3:
                    continue                                 # caixa que contém o texto (bloco, selo, cartão, moldura cheia)
                if dx1 < ax0 - LIM or dx0 > ax1 + LIM or dy1 < ay0 - LIM or dy0 > ay1 + LIM:
                    continue
                P = np.asarray(d.points)
                if len(P) == 0:
                    continue
                ddx = np.maximum(0.0, np.maximum(ax0 - P[:, 0], P[:, 0] - ax1))
                ddy = np.maximum(0.0, np.maximum(ay0 - P[:, 1], P[:, 1] - ay1))
                dmin = float(np.min(np.hypot(ddx, ddy)))
                if dmin < LIM:
                    dentro = ((P[:, 0] > ax0) & (P[:, 0] < ax1) & (P[:, 1] > ay0) & (P[:, 1] < ay1)).any()
                    # moldura/caixa sem preenchimento que envolve o texto: só conta se o traço cruza a caixa do texto
                    if not dentro and dx0 <= ax0 and dx1 >= ax1 and dy0 <= ay0 and dy1 >= ay1:
                        if min(ax0 - dx0, dx1 - ax1, ay0 - dy0, dy1 - ay1) >= LIM:
                            continue
                    c_ = d.get_center()
                    self.sobre.append((self.lote, self._aid, round(tq, 2), "texto×traço", nome(a) + f" @({a.get_center()[0]:.2f},{a.get_center()[1]:.2f})",
                                       f"{type(d).__name__} @({c_[0]:.2f},{c_[1]:.2f})", round(dmin * 120, 1)))

    def _porta_flash(self):
        for mob in self.mobjects:
            for x in mob.get_family():
                if getattr(x, "_caneta", False) and not x._esc and not x._em_caneta:
                    if any(g.get_fill_opacity() > 0.02 or g.get_stroke_opacity() > 0.02 and g.get_stroke_width() > 0 for g in glifos(x)):
                        self.flash += 1
                        print(f"[flash] {self._aid} {self.t:7.2f}s {getattr(x, '_tex', '?')!r}")

    def _still(self):
        if STILL is not None and self.nq / FPS >= STILL - 1e-6:
            from manim.utils.exceptions import EndSceneEarlyException
            raise EndSceneEarlyException()

    def wait(self, duration=1.0, *a, **kw):
        n = max(1, round(duration * FPS))
        if STILL is not None and self.nq < STILL * FPS < self.nq + n:
            n = max(1, round(STILL * FPS) - self.nq)
        self._still()
        rtq = n / FPS - FRAC
        t0 = self.nq / FPS
        self._em_play = True
        super().play(UpdateFromAlphaFunc(self.clk, lambda m, a_: m.set_value(t0 + a_ * n / FPS), rate_func=linear, run_time=rtq), run_time=rtq)
        self._em_play = False
        self.nq += n
        self.clk.set_value(self.nq / FPS)
        if STILL is not None and self.nq / FPS >= STILL - 1e-6:
            self._still()

    def ate_t(self, t_lote):
        """espera até o instante t_lote (s do lote)."""
        q = round(t_lote * FPS)
        if q - self.nq >= 1:
            self.wait((q - self.nq) / FPS)

    # âncoras -------------------------------------------------------------------------------------------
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
        """Espera até LEAD s antes da palavra `frase` da âncora corrente (fala estimada a 3 palavras/s)."""
        k = self._k_frase(self._aid, frase)
        if k is None:
            print(f"[gatilho-sem-frase] {self._aid}: {frase!r}")
            return
        alvo = self._q0 + max(0.0, ANC[self._aid]["t"][k] - LEAD) * FPS
        if alvo - self.nq >= 1:
            self.wait((alvo - self.nq) / FPS)
        atraso = (self.nq - alvo) / FPS
        self._ult_gat = frase
        print(f"[gatilho] {self.lote} {self._aid} {(self.nq - self._q0) / FPS:6.2f}s {self.t:8.2f} (alvo {(alvo - self._q0) / FPS:6.2f}s, atraso {atraso:+.2f}s) {frase}")

    def agenda(self, frase, *anims, rt=0.8, desloc=0.0):
        """ação de PALCO agendada no início da frase `frase` (gatilho {{…}}) para rodar junto com outra animação (ex.: a caneta).
        Cada animação recebe uma rate_func que fica parada em 0 até o instante e anda em `rt` s. Use como extra= de pena/play."""
        t = self.t_gat(frase)
        if t is None:
            print(f"[gatilho-sem-frase] {self._aid}: {frase!r}")
            t = self.t
        t += desloc
        dt = max(0.0, t - self.t)
        T = dt + rt
        print(f"[gatilho-p] {self.lote} {self._aid} {self.t + dt:8.2f} {frase} (agendado, atraso {self.t + dt - t:+.2f}s)")
        out = []
        for an in anims:
            from manim.animation.animation import prepare_animation
            an = prepare_animation(an)
            rf0 = an.rate_func
            an.rate_func = (lambda u, rf0=rf0, dt=dt, T=T, rt=rt: rf0(min(1.0, max(0.0, (u * T - dt) / rt))))
            an.run_time = T
            an._t_fim = T
            out.append(an)
        return out

    def gp(self, frase):
        """gatilho de PALCO {{…}} (v1.3): espera o início da frase; o QA Q-PALCO confere a ação a ≤ 0,2 s daqui."""
        t0 = self.t_gat(frase)
        self.gat(frase)
        print(f"[gatilho-p] {self.lote} {self._aid} {self.t:8.2f} {frase} (imediato, atraso {self.t - (t0 if t0 is not None else self.t):+.2f}s)")

    def gb(self, frase):
        """gatilho em NEGRITO da narração (1 gatilho ↔ 1 linha/evento): o QA de gatilhos conta só estes."""
        self.gat(frase)
        print(f"[gatilho-b] {self.lote} {self._aid} {self.t:8.2f} {frase}")

    def an(self, aid):
        self._fecha()
        a = ANC[aid]
        ini_q = round(a["ini"] * FPS)
        if self._off is None:
            self._off = ini_q - self.nq
        self._aid = aid
        self._q0 = ini_q - self._off
        if self.nq > self._q0:
            print(f"[estouro] {aid} começou {(self.nq - self._q0) / FPS:.2f}s depois do previsto (a cena se esticou)")
            self._off -= self.nq - self._q0
            self._q0 = self.nq
        self.alvo = round(a["fim"] * FPS) - self._off
        print(f"[ancora] {self.lote} {aid} {self.nq / FPS:.3f}")

    def tvid(self):
        """tempo absoluto do vídeo (s), contínuo entre lotes (a bancadinha do trailer segue em fase do PH para o PA)."""
        return self.clk.get_value() + (self._off or 0) / FPS

    def bancadinha(self):
        """a bancadinha do cartão do trailer e do A1 (alvos 03 e 04): bloco 0,5 u, parede −7, piso −3, eq −5,5, oscilando
        com A = 0,5 u e T = 2,0 s no tempo absoluto do vídeo."""
        bk = Bancada(piso=-3, parede=-7, eq=-5.5, s=0.5, d=0.5, rot_m=None, rot_k=None, eq_lbl=False, xfim=-4, borda=2.5, n=7, hpar=1)

        def up(m):
            v = 0.5 * math.cos(2 * PI * self.tvid() / 2.0)
            m.d.set_value(v)
            self.mhs.append((self.lote, self._aid, round(self.tc(), 4), "bancadinha", m.xc(), m.eq + 0.5 * math.cos(2 * PI * self.tvid() / 2.0)))
        bk._osc = up
        bk.add_updater(up)
        up(bk)
        for x in bk.submobjects:
            x.update(0)
        return bk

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
        print(f"[flash-total] {self.lote} {self.flash}")
        if os.environ.get("QA_SOBRE") == "1":
            vis = {}
            for r in self.sobre:
                k = (r[1], r[3], r[4], r[5])
                if k not in vis:
                    vis[k] = [r[2], r[2], 0, r[6]]
                vis[k][1] = r[2]
                vis[k][2] += 1
                vis[k][3] = min(vis[k][3], r[6])
            for (aid, tipo, a, b), (t0, t1, n, dmin) in vis.items():
                print(f"[sobre] {self.lote} {aid} {t0:7.2f}–{t1:7.2f}s {tipo} {a!r} × {b!r} dist mín {dmin:.1f} px ({n} amostras)")
            print(f"[sobre-total] {self.lote} {len(vis)} pares")
            tg = {}
            for lote, aid, tq, nm, pt in self.tam:
                tg.setdefault((aid, nm), []).append((tq, pt))
            n_peq = 0
            for (aid, nm), v in tg.items():
                med = float(np.median([p for _, p in v]))
                if med < PISO - 0.3:
                    n_peq += 1
                print(f"[tam] {self.lote} {aid} {v[0][0]:7.2f}s {med:5.1f} pt {nm!r}")
            print(f"[tam-total] {self.lote} {len(tg)} textos; abaixo de {PISO} pt: {n_peq}")
            mg = {}
            for lote, aid, tq, tipo, nm, xr in self.marg:
                k = (aid, tipo, nm)
                mg.setdefault(k, [tq, tq, 0, xr])
                mg[k][1] = tq; mg[k][2] += 1; mg[k][3] = max(mg[k][3], xr)
            for (aid, tipo, nm), (t0, t1, n, xr) in mg.items():
                print(f"[margem] {self.lote} {aid} {t0:7.2f}–{t1:7.2f}s {tipo} {nm!r} x_dir {xr:.3f} ({n} amostras)")
            print(f"[margem-total] {self.lote} {len(mg)}")
        if self.mhs:
            err = max(abs(a - b) for *_, a, b in self.mhs) * 120
            print(f"[mhs] {self.lote} amostras={len(self.mhs)} erro_max={err:.3f}px")
        print(f"[tempo] total {self.nq / FPS:.2f}s ({self.nq} quadros)")

    # canto ------------------------------------------------------------------------------------------------
    @staticmethod
    def _canto(m, yc):
        """linha do canto: x = −7,68; linha de base tal que a versal (sem acento) fique centrada em yc."""
        m.move_to(P3(0, yc)).align_to(P3(-7.68, 0), LEFT)
        cap = txt("H", m._sz, bold=True).height if getattr(m, "_sz", None) else 0.0
        if cap:
            m.shift(UP * ((yc - cap / 2) - _base_y(m)))
        return m.set_z_index(40)

    def fixos(self):
        return {self.wm, self.h1, self.clk, *([self.h2] if self.h2 else [])}

    def _corta_titulo(self, s, up=True):
        """final M3: corte seco do título: o antigo sai neste quadro e o novo entra no mesmo passo (nunca dois títulos na tela)."""
        novo = self._canto(txt(s, 20.5, color=WH, bold=True, up=up), 3.75)
        if self.h2 is not None:
            self.remove(self.h2)
        self.add(novo)
        self.h2 = novo
        print(f"[canto] {self.lote} {self._aid} {self.t:.2f} {s} (corte seco)")
        return novo

    def titulo(self, s, rt=0.4, up=True):
        self._corta_titulo(s, up)
        self.wait(rt)

    def titulo_anims(self, s, up=True):
        """final M3: o título troca por corte seco já na chamada; não há animação de título."""
        self._corta_titulo(s, up)
        return []

    def troca(self, aid, sai, titulo=None, antes=0.5, entra=(), up=True):
        """final M3: troca de cena por corte seco: o desenho velho e o título velho saem no mesmo quadro; o título novo entra junto;
        o desenho novo entra em 0,45 s (sem cruzamento com o velho)."""
        self._fecha(antes=antes)
        ids = {id(m) for m in sai}
        for top in list(self.mobjects):                     # peça de um grupo que continua (ex.: o x = 0 da bancada) sai do grupo também
            for pai in top.get_family():
                for filho in [f_ for f_ in pai.submobjects if id(f_) in ids]:
                    pai.remove(filho)
        fam = [x_ for m in sai for x_ in m.get_family()]
        for x_ in fam:
            x_.clear_updaters()
        self.remove(*fam)                    # a família inteira: partes adicionadas soltas (rótulos, setas) também saem neste quadro
        if titulo:
            self._corta_titulo(titulo, up)
        if entra:
            self.play(*entra, run_time=0.45)
        else:
            self.wait(0.45)
        self.an(aid)

    def canto_sai(self, rt=0.3):
        sai = [m for m in (self.h1, self.h2) if m is not None and m in self.mobjects]
        if sai:
            self.play(*[FadeOut(m) for m in sai], run_time=rt)
            self.remove(*sai)
        self.h2 = None

    def snap(self):
        keep = self.fixos()
        return [m for m in self.mobjects if m not in keep and not isinstance(m, ValueTracker)]

    def limpa(self, *keep, rt=0.4):
        sai = [m for m in self.snap() if m not in keep]
        if sai:
            self.play(*[FadeOut(m) for m in sai], run_time=rt)
        for m in sai:
            m.clear_updaters()
            for x in m.get_family():
                x.clear_updaters()
        self.remove(*sai)

    def corta(self, *keep):
        """corte seco: tudo (fora o canto) sai no mesmo quadro."""
        sai = [m for m in self.snap() if m not in keep]
        for m in sai:
            for x in m.get_family():
                x.clear_updaters()
        self.remove(*sai)

    def logo(self, largura):
        img = ImageMobject(str(ROOT / "assets" / "branding" / "overlays" / "parallax_lab_logo_horizontal.png"))
        arr = img.get_pixel_array()
        ys, xs = np.nonzero(arr[:, :, 3] > 120)
        return ImageMobject(arr[ys.min():ys.max() + 1, xs.min():xs.max() + 1]).set_width(largura)

    # escrita ---------------------------------------------------------------------------------------------
    def marca(self, alvo):
        print(f"[marca] {alvo} {self.t:.3f}")

    def degrau(self, conta, desc=""):
        print(f"[degrau] {self.lote} {self._aid} {(self.nq - self._q0) / FPS:7.2f} {self.t:8.2f} {conta} :: {desc}")

    def _reg_pena(self, m, tipo="pena"):
        r = m.get_right()[0]
        txt_ = getattr(m, "_tex", getattr(m, "_txt", ""))
        h = max((g.height for g in glifos(m)), default=0)
        self.log_pena.append((self.lote, self._aid, round(self.t, 2), txt_, round(r, 3)))
        fs = getattr(m, "_fs", 0.0) * (m.height / m._h0 if getattr(m, "_h0", None) else 1.0)
        print(f"[{tipo}] {self.lote} {self._aid} {(self.nq - self._q0) / FPS:6.2f}s {self.t:8.2f} dir={r:.3f} fs={fs:.1f} {txt_[:100]!r}")
        if r > XMAX + 0.005 and getattr(m, "_coluna", True):
            print(f"[largura] AVISO {txt_[:60]!r} passa de x = {XMAX} ({r:.3f})")

    def pena(self, *ms, atraso=0.0, ritmo=1.0, extra=(), rt=None):
        an = [caneta(m, atraso=atraso, ritmo=ritmo) for m in ms]
        tot = max(a.tot for a in an)
        ex = [e for e in extra]
        tex = max([getattr(e, "_t_fim", 0.0) for e in ex] or [0.0])
        self.play(*an, *ex, run_time=rt or max(tot, tex))
        for m in ms:
            self._reg_pena(m)

    def pena2(self, l1, l2, atraso2=0.6, ritmo=1.0, extra=()):
        """final M2: uma linha longa em duas, no MESMO gatilho; a caneta da 2ª começa 0,6 s depois do início da 1ª."""
        a_ = caneta(l1, ritmo=ritmo)
        b_ = caneta(l2, atraso=atraso2, ritmo=ritmo)
        ex = [e for e in extra]
        tex = max([getattr(e, "_t_fim", 0.0) for e in ex] or [0.0])
        self.play(a_, b_, *ex, run_time=max(a_.tot, b_.tot, tex))
        self._reg_pena(l1)
        self._reg_pena(l2)
        print(f"[linha2] {self.lote} {self._aid} {self.t:8.2f} 2ª linha {atraso2:.1f} s depois: {getattr(l1, '_tex', '')[:40]!r} / {getattr(l2, '_tex', '')[:40]!r}")

    def escreve(self, F, voos=(), rt_voo=0.9, extra=(), arco=-0.5, ritmo=1.0, nota=""):
        """F com glifos vindos de outro objeto (TransformFromCopy) e o resto na caneta. voos = [(origem, [índices de F[0]])]."""
        gls = list(F[0]) if isinstance(F, MathTex) else glifos(F)
        anims, voados = [], set()
        for src, ii in voos:
            alvo = VGroup(*[gls[i] for i in ii])
            src_c = src.copy()
            for x in src_c.get_family():
                x.clear_updaters()
            anims.append(TransformFromCopy(src_c, alvo, path_arc=arco, run_time=rt_voo))
            voados |= set(ii)
            print(f"[voo] {self.lote} {self._aid} {self.t:8.2f} {nota} {getattr(F, '_tex', '')[:60]!r} glifos {list(ii)[:4]}")
        resto = VGroup(*[g for i, g in enumerate(gls) if i not in voados])
        if len(resto):
            resto._tex = getattr(F, "_tex", "") + " (resto)"
            anims.append(caneta(resto, atraso=0.15 if voos else 0.0, ritmo=ritmo))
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

    def voa(self, src, alvo, rt=0.9, arco=-0.5, extra=(), nota=""):
        """objeto inteiro que nasce de uma cópia de outro (voo)."""
        ja_escrita(alvo)
        s = src.copy()
        for x in s.get_family():
            x.clear_updaters()
        self.play(TransformFromCopy(s, alvo, path_arc=arco), *extra, run_time=rt)
        self.remove(s)
        self.add(alvo)
        print(f"[voo] {self.lote} {self._aid} {self.t:8.2f} {nota} {getattr(alvo, '_tex', getattr(alvo, '_txt', ''))[:60]!r}")

    def gm(self, nome, A, B, pares, rt=1.2, copia=False, extra=(), novos_caneta=True):
        """TransformByGlyphMap A → B com mapa explícito; glifos de B fora do mapa entram na caneta logo depois."""
        alvo = set(i for _, b in pares for i in b)
        novos = [i for i in range(len(B[0])) if i not in alvo]
        orig = {i: B[0][i].copy() for i in novos}
        mp = list(pares)
        if novos:
            mp.append(([], novos))
        B._esc = True
        an = TransformByGlyphMap(A, B, *mp, from_copy=copia, auto_fade=True, run_time=rt, show_indices=False)
        print(f"[gm] {self.lote} {self._aid} {(self.nq - self._q0) / FPS:6.2f}s {self.t:8.2f} mapa={nome} pares={len(pares)} novos={len(novos)} :: "
              f"{A._tex[:70]!r} -> {B._tex[:80]!r}")
        if novos and novos_caneta:
            self.play(an, *extra, run_time=rt)
            for i in novos:
                B[0][i].become(orig[i])
            g = VGroup(*[B[0][i] for i in novos])
            g._tex = B._tex + " (novos)"
            self.add(B)
            self.play(caneta(g), run_time=caneta(g.copy()).tot)
        else:
            self.play(an, *extra, run_time=rt)
        if not copia:
            self.remove(A)
        self.add(B)
        self._reg_pena(B, "pena-gm")
        return B

    # MHS -------------------------------------------------------------------------------------------------
    def oscila(self, banc, A, w, phi=0.0, t0=None, nome="", taxa=None):
        """bloco em MHS exato: d = A cos(w (t − t0) + phi), t no relógio do lote (s). `taxa`: ValueTracker com o tempo do MHS (câmera lenta)."""
        t0 = self.tc() if t0 is None else t0
        if callable(taxa):
            f = lambda: A * math.cos(w * taxa() + phi)
        elif taxa is not None:
            f = lambda: A * math.cos(w * taxa.get_value() + phi)
        else:
            f = lambda: A * math.cos(w * (self.clk.get_value() - t0) + phi)

        def up(m):        # no próprio grupo: roda antes dos filhos (mola e bloco), sem atraso de quadro
            v = f()
            m.d.set_value(v)
            self.mhs.append((self.lote, self._aid, round(self.clk.get_value(), 4), nome, m.xc(), m.eq + f()))
        if getattr(banc, "_osc", None) is not None:
            banc.remove_updater(banc._osc)
        banc._osc = up
        banc.add_updater(up)
        up(banc)
        for x in banc.submobjects:
            x.update(0)
        return f

    def relogio(self, w):
        return Relogio(self, w)

    def osc_rel(self, banc, A, rel, phi=0.0, nome=""):
        """bloco em MHS pelo relógio `rel` (que pode pausar e seguir): d = A cos(fase + phi)."""
        def up(m):
            v = A * math.cos(rel.fase() + phi)
            m.d.set_value(v)
            self.mhs.append((self.lote, self._aid, round(self.tc(), 4), nome, m.xc(), m.eq + A * math.cos(rel.fase() + phi)))
        if getattr(banc, "_osc", None) is not None:
            banc.remove_updater(banc._osc)
        banc._osc = up
        banc.add_updater(up)
        up(banc)
        for x in banc.submobjects:
            x.update(0)

    def ate_fase(self, rel, alvo, tmax=12.0):
        """corre até a fase do relógio chegar a `alvo` (rad) e pausa ali (quadro exato quando o período é múltiplo de 4 quadros)."""
        self.corre_ate(lambda: rel.fase() >= alvo - 1e-6, tmax=tmax)
        rel.pausa()

    def pausa_antes(self, rel, mod, off, ate_t):
        """pausa o relógio na última fase ≡ off (mod `mod`) alcançável até o instante ate_t (s do lote); se nenhuma couber, na próxima."""
        f_now = rel.fase()
        f_lim = f_now + rel.w * max(0.0, ate_t - self.tc())
        alvo = math.floor((f_lim - off) / mod + 1e-9) * mod + off
        if alvo < f_now - 1e-9:
            print(f"[pausa] AVISO nenhuma fase-alvo até {ate_t:.2f}s: pausa agora (fora da fase)")
            rel.pausa()
            return
        rel.segue()
        self.ate_fase(rel, alvo, tmax=60)

    def corre_ate(self, cond, tmax=8.0):
        """deixa o tempo correr quadro a quadro até cond() ser verdadeira (pausa no quadro certo)."""
        for _ in range(int(tmax * FPS)):
            if cond():
                return True
            self.wait(1 / FPS)
        return cond()

    def congela_em(self, banc, valor, desce=None, tmax=8.0):
        """deixa o MHS correr quadro a quadro até o bloco passar por `valor` (no sentido `desce`, se dado) e para ali (pausa)."""
        ant = banc.d.get_value()
        for _ in range(int(tmax * FPS)):
            self.wait(1 / FPS)
            v = banc.d.get_value()
            if (ant - valor) * (v - valor) <= 0 and (desce is None or (v < ant) == desce):
                break
            ant = v
        self.para(banc)

    def para(self, *bancs):
        for b in bancs:
            if getattr(b, "_osc", None) is not None:
                b.remove_updater(b._osc)
                b._osc = None


# ── FINAL: PRESSA, duas passadas para a cena seguir a voz real (portado do k71/yt_0071) ───────────────────────────────
# Passada 1 (PRESSA=grava, --dry_run): cada trecho entre dois gatilhos (gat, an, fim) anota o tempo de animação e o atraso com que
# chegou ao gatilho do fim. Fator = (tempo − atraso criado pelo trecho − 0,1 s) ÷ tempo, piso 0,6; trechos com folga se esticam (teto
# 2,6×) em vez de a tela esperar parada. A voz nunca muda. Esperas de sincronia (ate_t, _fecha, pausas por fase) e plays com ação de
# palco agendada (agenda) nunca são esticados; a troca de cena também não (corte seco, M3).
import json as _json
from pathlib import Path as _Path

PRESSA = os.environ.get("PRESSA", "nao")
PISO_PRESSA = float(os.environ.get("PISO_PRESSA", "0.6"))
_DIRPR = AQUI / "renders" / "pressa"
_play_pr0, _wait_pr0, _gat_pr0, _an_pr0, _fim_pr0 = Base.play, Base.wait, Base.gat, Base.an, Base.fim
_atet0, _fecha0, _troca0 = Base.ate_t, Base._fecha, Base.troca


def _pr(self):
    if not hasattr(self, "_prs"):
        self._prs, self._seg, self._em_gat, self._sem_estica = {}, 0, False, False
        arq = _DIRPR / f"{self.lote}.json"
        self._fat = {} if PRESSA != "usa" or not arq.exists() else {int(k): v for k, v in _json.loads(arq.read_text(encoding="utf-8"))["fator"].items()}
    return self._prs


def _play_pr(self, *anims, run_time=None, **kw):
    from manim.animation.animation import prepare_animation
    S = _pr(self)
    anims = [prepare_animation(a) for a in anims]
    rt = run_time if run_time is not None else max([a.run_time for a in anims] or [1.0])
    f = self._fat.get(self._seg, 1.0)
    if self._em_gat or self._sem_estica or any(getattr(a, "_t_fim", None) is not None for a in anims):
        f = 1.0
    if abs(f - 1.0) > 0.001:
        for a in anims:
            a.run_time *= f
        rt *= f
        run_time = rt if run_time is not None else None
    S.setdefault(self._seg, {"rt": 0.0, "late": 0.0, "nome": ""})["rt"] += rt
    return _play_pr0(self, *anims, run_time=run_time, **kw)


def _wait_pr(self, duration=1.0, *a, **k):
    S = _pr(self)
    if not self._em_gat and not self._sem_estica and duration > 0.2:
        f = self._fat.get(self._seg, 1.0)
        duration *= f
        S.setdefault(self._seg, {"rt": 0.0, "late": 0.0, "nome": ""})["rt"] += duration
        if duration < 1 / FPS:
            return
    return _wait_pr0(self, duration, *a, **k)


def _fecha_seg(self, late, nome):
    S = _pr(self)
    S.setdefault(self._seg, {"rt": 0.0, "late": 0.0, "nome": ""}).update(late=round(late, 3), nome=nome)
    self._seg += 1


def _sem(f0):
    def g(self, *a, **k):
        _pr(self)
        ant, self._em_gat = self._em_gat, True
        try:
            return f0(self, *a, **k)
        finally:
            self._em_gat = ant
    return g


def _gat_pr(self, frase):
    _pr(self)
    k = self._k_frase(self._aid, frase)
    if k is not None:
        alvo = self._q0 + max(0.0, ANC[self._aid]["t"][k] - LEAD) * FPS
        _fecha_seg(self, (self.nq - alvo) / FPS, f"{self._aid}: {frase}")
    return _sem(_gat_pr0)(self, frase)


def _an_pr(self, aid):
    _pr(self)
    if self._off is not None:
        _fecha_seg(self, (self.nq - (round(ANC[aid]["ini"] * FPS) - self._off)) / FPS, f"início de {aid}")
    return _sem(_an_pr0)(self, aid)


def _troca_pr(self, *a, **k):
    _pr(self)
    ant, self._sem_estica = self._sem_estica, True
    try:
        return _troca0(self, *a, **k)
    finally:
        self._sem_estica = ant


def _fim_pr(self):
    S = _pr(self)
    _fecha_seg(self, (self.nq - self.alvo) / FPS, "fim do lote")
    self._em_gat = True
    if PRESSA == "grava":
        fat, ant = {}, 0.0
        for s in sorted(S):
            d = S[s]
            need = d["late"] - max(0.0, ant)
            if need > 0.05 and d["rt"] > 0.2:
                fat[s] = round(max(PISO_PRESSA, (d["rt"] - need - 0.1) / d["rt"]), 3)
            elif -d["late"] > 1.2 and d["rt"] > 0.15 and not d["nome"].startswith("in"):
                fat[s] = round(min(2.6, (d["rt"] - d["late"] - 0.4) / d["rt"]), 3)
            ant = d["late"]
        _DIRPR.mkdir(parents=True, exist_ok=True)
        (_DIRPR / f"{self.lote}.json").write_text(_json.dumps({"fator": fat, "trechos": S}, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"[pressa] {self.lote}: {len(fat)} trechos ajustados; fator de {min(fat.values()) if fat else 1:.2f} a {max(fat.values()) if fat else 1:.2f}")
    return _fim_pr0(self)


if PRESSA in ("grava", "usa"):
    Base.play, Base.wait, Base.gat, Base.an, Base.fim = _play_pr, _wait_pr, _gat_pr, _an_pr, _fim_pr
    Base.ate_t, Base._fecha, Base.troca = _sem(_atet0), _sem(_fecha0), _troca_pr
