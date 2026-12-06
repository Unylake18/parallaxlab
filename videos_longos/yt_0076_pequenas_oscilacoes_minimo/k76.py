"""yt_0076 · FÍSICA II · EP. 04 · kit da unidade (portado do k73.py do yt_0073; aparatos em Three.js por quadro).

Portado do kit.py/k71.py do yt_0071 (relógio por quadro, âncoras an/gat, caneta glifo a glifo, portão FLASH, glyph map, voo, still),
sem o fundo violeta, sem papel(ax) e sem projeção oblíqua. O fundo é o oficial da Física II (assets/fisica2/fundo.py, imagem da câmera).
Vocabulário de física (bancada, mola, setas finas, eixos sobre a retícula, chaves, moldura, selo, cartão ENSINO MÉDIO) em unidades do Manim,
na geometria do gerador dos alvos (referencia/quadros_alvo_v1/qa23.py).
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
from fis76 import *  # noqa: E402,F401,F403
from k76_3d import (PED, Camada3D, Integ, TempoSim, W0_1M, bola_xy, despeja_pedidos, o_alfa, o_pendulo,  # noqa: E402,F401
                    o_suporte, r4)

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
UPOT = "#EA63FF"; KC = "#35D9FF"; LIMA = "#B4F05A"
STEEL = "#7A8696"
BLOCO = "#2A3442"
TURQ = "#2EE6D0"
MOLD = "#8CFFD2"
CARD = "#0A1E28"
SELO_F = "#081A22"

TOPO = "OSCILAÇÕES E ONDAS · PEQUENAS OSCILAÇÕES EM TORNO DE UM MÍNIMO"
COLX = 0.6
LIN = [2.5, 1.75, 1.0, 0.25, -0.5, -1.25, -2.0, -2.75]
M_COL = 30.0        # MathTex da coluna (alvo qa23: size 27 → 36·27/30)
T_COL = 17.6        # texto (Space Grotesk bold) dentro da coluna (20,4·27/30)
XMAX = 7.6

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
    m._w0 = m.width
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
    m._w0 = m.width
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
    m.shift(RIGHT * (x - m.get_left()[0]) + UP * (y - BASE_DY - _base_y(m)))
    return m


BASE_DY = 0.12      # o alvo (qa23 coluna) põe a linha de base 0,12 u abaixo do y nominal da linha


TA_MIN = 20.5          # versal = 0,98 × tamanho do alvo em px a 1080p (medido): 19 → 18,6 px (handoff v3 §1)


def ta(s, size, *a, minimo=TA_MIN, **k):
    """texto com o tamanho em pontos do alvo (matplotlib): fator 0,84 medido no still do B1-1 (como o cabeçalho 15 → 12,6)."""
    k.setdefault("up", False)
    return txt(s, max(minimo, size) * 0.84, *a, **k)        # texto mínimo 18 px (v3); eixos/unidades com minimo=17 (16 px)


def L(pares, y, x=COLX, size=M_COL, tsize=T_COL, s=None):
    """linha da coluna; `s` = tamanho do alvo (pontos do matplotlib, 30 = padrão) → MathTex 40·s/30, texto 21·s/30."""
    if s is not None:
        size, tsize = M_COL * s / 30, T_COL * s / 30
    return poe(linha(pares, size=size, tsize=tsize), y, x)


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

    def __init__(self, piso=0.4, parede=-6.8, eq=-3.5, s=1.0, d=0.0, rot_m="m", rot_k="k", xfim=None, eq_lbl=True, eq_linha=True,
                 kcor=KM, borda=3.3, molaw=3.6, amp=None, msize=None, kpos=None, hpar=None):
        super().__init__()
        self.piso, self.parede, self.eq, self.s = piso, parede, eq, s
        self.d = ValueTracker(d)
        xfim = xfim if xfim is not None else eq + 2.4
        self.amp = 0.15 * s if amp is None else amp
        hp = s * 1.8 if hpar is None else hpar
        self.par = Rectangle(width=0.16, height=hp, stroke_width=0).set_fill(STEEL, 1).move_to(P3(parede - 0.08, piso + hp / 2))
        self.pis = seg((parede, piso), (xfim, piso), STEEL, 3.0)
        self.mol = mola(parede, self._bx(), piso + s / 2, amp=self.amp, w=molaw)
        self.blo = RoundedRectangle(corner_radius=0.06, width=s, height=s, stroke_width=borda).set_stroke(MAS, borda).set_fill(BLOCO, 1)
        self.blo.move_to(P3(eq + d, piso + s / 2))
        self.add(self.par, self.pis, self.mol, self.blo)
        self.lm = None
        if rot_m:
            self.lm = MathTex(rot_m, font_size=msize or 36 * s ** 0.5).set_color(MAS).move_to(self.blo)
            self.add(self.lm)
        self.lk = None
        if rot_k:
            self.lk = MathTex(rot_k, font_size=34).set_color(kcor)
            self.ky = piso + s + 0.32 if kpos is None else kpos[1]
            self.lk.move_to(P3((parede + self._bx()) / 2, self.ky))
            self.lk.add_updater(lambda m: m.move_to(P3((self.parede + self._bx()) / 2, self.ky)))
            self.add(self.lk)
        self.leq = tracejado((eq, piso - 0.25), (eq, piso + s + 0.3)) if eq_linha else None
        if self.leq is not None:
            self.add(self.leq)
        self.lx0 = None
        if eq_lbl:
            self.lx0 = Fm([("x", X), ("=0", WH)], size=26, caneta=False).move_to(P3(eq, piso + s + 0.62))
            self.add(self.lx0)
        self.mol.add_updater(lambda m: m.set_points_as_corners(mola_pts(self.parede, self._bx(), self.piso + self.s / 2, amp=self.amp)))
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
    if roty:
        g.add(Fm(list(roty), size=26, caneta=False).next_to(P3(ox + 0.12, oy + h + 0.12), RIGHT, buff=0).shift(UP * 0.08))
    if rot:
        g.add(MathTex(rot, font_size=28).set_color(WH).move_to(P3(ox + L_ + 0.38, oy)))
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


def selo(x, y, s, borda, size=17.3, w=None, h=0.5):
    t = txt(s, size, WH, up=False)
    w = w or t.width + 0.3
    r = RoundedRectangle(corner_radius=0.1, width=w, height=h).set_stroke(borda, 2.5).set_fill(SELO_F, 1).move_to(P3(x, y))
    t.move_to(P3(x, y))
    g = VGroup(r, t)
    return g


def check(x, y, size=19, cor=TURQ):
    c = Text("✓", font="Segoe UI Symbol", font_size=size).set_color(cor).move_to(P3(x, y))
    return c


def cartao_em(x, y, linhas, escala=1.0):
    """cartão ENSINO MÉDIO pequeno no canto (passo 2 da ponte). linhas = [pares]. Devolve (grupo, [fórmulas], (x_ok, [y_ok]))."""
    h = (0.62 + 0.55 * len(linhas)) * escala
    fs0 = [linha(pares, size=max(26.0, 27 * escala), tsize=max(17.3, 15.3 * escala), caneta=False) for pares in linhas]
    w = max(3.3 * escala, max(f.width for f in fs0) + 0.85)       # v3: o cartão cresce; o texto nunca encolhe abaixo de 18 px
    x = min(x, 7.75 - w)                                           # e recua para a esquerda se passar da borda
    r = RoundedRectangle(corner_radius=0.1, width=w, height=h).set_stroke(GEO, 2.2).set_fill(CARD, 0.95).move_to(P3(x + w / 2, y - h / 2))
    t = txt("ENSINO MÉDIO", max(17.3, 11.5 * escala), GEO)
    t.move_to(P3(0, y - 0.26 * escala)).align_to(P3(x + 0.18, 0), LEFT)
    fs, ys = [], []
    for i, f in enumerate(fs0):
        yy = y - (0.75 + 0.55 * i) * escala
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
        # fundo sem retícula (opacidade 0 = fundo intacto; sobe durante o 3D da torção) e camada Three.js dos aparatos
        self.semret = ImageMobject(str(AQUI / f"fundo_sem_reticula_{'1920x1080' if config.pixel_height >= 1080 else '960x540'}.png"))
        self.semret.set_width(16).move_to(ORIGIN).set_z_index(-30)
        self.semret_op = ValueTracker(0.0)
        self.semret.add_updater(lambda m: m.set_opacity(self.semret_op.get_value()))
        self.semret.set_opacity(0)
        self.ap3d = []
        self.c3d = Camada3D(self)
        self.add(self.semret_op, self.semret, self.c3d)
        self.quadros3d = []         # (nq, hash) por quadro, para o QA
        self.torc_log = []          # (nq, spec da torção) por quadro, para a sonda de alinhamento
        self.log_din = []
        self.fade_linha = 0
        self.borda_viol = {}
        self.aps = []
        self.log_pend = []          # (lote, aid, nq, t, nome, θ_desenhado, θ_integrado)
        if self.CANTO:
            self.add(self.h1)
            if self.ANTES:
                self.h2 = self._canto(txt(self.ANTES, 20.5, color=WH, bold=True), 3.75)
                self.add(self.h2)
        self._aid, self._q0, self._off, self.alvo = None, 0, None, 0
        self.flash = 0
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
            if isinstance(a, FadeIn) and any(hasattr(x, '_tex') or hasattr(x, '_txt') or isinstance(x, (MathTex, Text)) for x in a.mobject.get_family()):
                self.fade_linha += 1
                print(f"[fadein-linha] {self._aid} {self.t:.2f} {[getattr(x, '_tex', getattr(x, '_txt', '?')) for x in a.mobject.get_family() if hasattr(x, '_tex') or hasattr(x, '_txt')][:2]}")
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

    def update_to_time(self, t):
        super().update_to_time(t)
        if getattr(self, "_em_play", False):
            self._porta_flash()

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
            self.c3d.atualiza(forca=True)
            despeja_pedidos(self.lote)
            try:
                self._seta_rotulo(f"still {self.lote} t={STILL:.3f}")
            except Exception as e:
                print(f"[seta-rotulo] erro na medida: {e}")
            try:
                self._texto_min(f"still {self.lote} t={STILL:.3f}")
                self._sobrepoe(f"still {self.lote} t={STILL:.3f}")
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

    def tb(self, i=None):
        """instante (s do lote) do próximo gatilho em negrito (ou do i-ésimo, 0…)."""
        g = ANC[self._aid]["gatilhos"]
        i = self._ib if i is None else i
        if i >= len(g):
            return self.alvo / FPS
        return self._q0 / FPS + max(0.0, ANC[self._aid]["t"][g[i][1]] - LEAD)

    def b(self):
        """espera o próximo gatilho em negrito da âncora (1 gatilho ↔ 1 linha/evento, na ordem)."""
        fr, _ = ANC[self._aid]["gatilhos"][self._ib]
        alvo = round(self.tb() * FPS)
        self._ib += 1
        if alvo - self.nq >= 1:
            self.wait((alvo - self.nq) / FPS)
        print(f"[gatilho] {self.lote} {self._aid} {(self.nq - self._q0) / FPS:6.2f}s {self.t:8.2f} (alvo {(alvo - self._q0) / FPS:6.2f}s, atraso {(self.nq - alvo) / FPS:+.2f}s) {fr[:50]}")
        print(f"[gatilho-b] {self.lote} {self._aid} {self.t:8.2f} {fr}")

    def esc(self, *ms, extra=(), reserva=0.15, rmin=0.3, rmax=1.0):
        """escreve na caneta no ritmo que cabe até o próximo gatilho em negrito (nunca mais rápido que rmin)."""
        tot = max(caneta(m).tot for m in ms)
        for m in ms:
            m._em_caneta = False
        folga = self.tb() - self.t - reserva
        self.pena(*ms, ritmo=min(rmax, max(rmin, folga / tot)), extra=extra)

    def ate_quando(self, mov, val, t_lim, t_min=None):
        """espera o último instante ≤ t_lim (e ≥ t_min) em que o movimento passa mais perto de `val`."""
        q0 = max(self.nq, round((t_min if t_min is not None else t_lim - 2.6) * FPS))
        qs = range(q0, max(q0 + 1, round(t_lim * FPS) + 1))
        q = min(qs, key=lambda k: (round(abs(mov.ig(mov.tau() + (k / FPS - self.tc()) * mov.esc_t) - val), 3), -k))
        self.ate_t(q / FPS)

    def rotulos(self, *ms, ritmo=0.6, extra=()):
        for m in ms:
            pend_txt(m)
        self.pena(*ms, ritmo=ritmo, extra=extra)

    def troca(self, tit, keep=(), extra=(), rt=0.6, keep3d=()):
        """cena nova: o título troca e, no mesmo play, sai o palco velho (menos `keep`) e entra o novo (`extra`)."""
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
        """fim do lote: o palco sai nos últimos 0,3 s (o lote seguinte abre com o palco novo no 1º play)."""
        self._fecha(antes=rt)
        sai = self.snap()
        for m in sai:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai], *[a.some() for a in self.aps], self.semret_op.animate.set_value(0.0), run_time=rt)
        self.remove(*sai)
        self.ap3d.clear()
        self.aps.clear()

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
        self._ib = 0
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
        print(f"[flash-total] {self.lote} {self.flash}")
        print(f"[fadein-total] {self.lote} {self.fade_linha}")
        self._borda()
        print(f"[borda-total] {self.lote} {len(self.borda_viol)}")
        if self.mhs:
            err = max(abs(a - b) for *_, a, b in self.mhs) * 120
            print(f"[mhs] {self.lote} amostras={len(self.mhs)} erro_max={err:.3f}px")
        print(f"[tempo] total {self.nq / FPS:.2f}s ({self.nq} quadros)")
        n = despeja_pedidos(self.lote)
        print(f"[3d] {self.lote} pedidos sem PNG: {n}")
        if callable(getattr(self, "estado_fim", None)):
            self.estado_fim = self.estado_fim((self.nq - 1) / FPS)       # instante do último quadro do lote
        if getattr(self, "estado_fim", None) is not None and STILL is None:
            d = AQUI / "estados"
            d.mkdir(exist_ok=True)
            (d / f"{self.lote}.json").write_text(json.dumps(self.estado_fim), encoding="utf-8")
            print(f"[estado] {self.lote} {self.estado_fim}")
        if os.environ.get("SO_AUDITORIA") == "1":
            d = AQUI / "threejs" / "ped"
            d.mkdir(parents=True, exist_ok=True)
            (d / f"{self.lote}_quadros.json").write_text(json.dumps(self.quadros3d), encoding="utf-8")
            (d / f"{self.lote}_pend.json").write_text(json.dumps(self.log_pend), encoding="utf-8")
            (d / f"{self.lote}_tigela.json").write_text(json.dumps(self.torc_log), encoding="utf-8")
            (d / f"{self.lote}_din.json").write_text(json.dumps(self.log_din), encoding="utf-8")
            (d / f"{self.lote}_pena.json").write_text(json.dumps(self.log_pena, ensure_ascii=False), encoding="utf-8")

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
        return {self.wm, self.h1, self.clk, self.c3d, self.semret, self.semret_op, *([self.h2] if self.h2 else [])}

    def titulo(self, s, rt=0.4, up=True, extra=()):
        """troca o título do canto; `extra` = animações que entram no mesmo play (o palco novo junto com o título, v2 §1)."""
        novo = self._canto(txt(s, 20.5, color=WH, bold=True, up=up), 3.75)
        if self.h2 is not None:
            cn = caneta(pend_txt(novo), atraso=0.0, ritmo=0.2)
            cn.atraso, cn.tot = 0.35 * cn.tot, 1.35 * cn.tot
            self.play(FadeOut(self.h2, rate_func=lambda a: min(1.0, 3 * a)), cn, *extra, run_time=rt)
            self.remove(self.h2)
        else:
            self.play(caneta(pend_txt(novo), ritmo=0.2), *extra, run_time=rt)
        self.h2 = novo
        print(f"[canto] {self.lote} {self._aid} {self.t:.2f} {s}")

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
        try:
            self._seta_rotulo(alvo)
        except Exception as e:      # medida de QA: nunca derruba o render
            print(f"[seta-rotulo] {alvo} erro na medida: {e}")

    def _texto_min(self, alvo):
        """QA v3: menor altura de versal (px a 1080p) entre os textos visíveis do palco (fora o cabeçalho e a marca d'água).
        Texto Space Grotesk: 1,168 × tamanho; MathTex: 0,85 × font_size (medidos), corrigidos pela escala atual."""
        itens = []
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
                itens.append((k * sz * esc, getattr(x, "_txt", getattr(x, "_tex", "?"))[:30]))
        if itens:
            v, t = min(itens)
            print(f"[texto-min] {alvo} textos={len(itens)} menor versal {v:.1f} px ({t!r})")

    def _borda(self):
        """portão v2 (a): caixa de cada curva/rótulo visível do palco dentro de [−7,4; 7,4] × [−3,6; 4,0] (fora cabeçalho e marca d'água)."""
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
                    continue                    # cabeçalho
                if x0 < -7.405 or x1 > 7.405 or y0 < -3.605 or y1 > 4.005:
                    k = (self._aid, type(m).__name__, getattr(m, "_tex", getattr(m, "_txt", ""))[:24])
                    if k not in self.borda_viol:
                        self.borda_viol[k] = 1
                        print(f"[borda] {self._aid} {self.t:.2f} {k[1:]} caixa x {x0:.2f}…{x1:.2f} y {y0:.2f}…{y1:.2f}")

    def _sobrepoe(self, alvo):
        """portão v2 (regra 3): folga (px a 1080p) rótulo × curva e rótulo × rótulo; lista as menores que 8 px."""
        rots, curvas, dentro = [], [], set()
        for m in self.snap():
            for x in m.get_family():
                if (hasattr(x, "_tex") or hasattr(x, "_txt")) and id(x) not in dentro:
                    gs = [g for g in x.family_members_with_points() if g.get_fill_opacity() > 0.05]
                    if gs and x.get_bottom()[1] < 3.45:
                        rots.append((getattr(x, "_tex", getattr(x, "_txt", "?"))[:24], [(*np.asarray(g.points)[:, :2].min(0), *np.asarray(g.points)[:, :2].max(0)) for g in gs]))
                    dentro |= {id(y) for y in x.get_family()}
        for m in self.snap():
            for x in m.get_family():
                if isinstance(x, VMobject) and len(x.points) and id(x) not in dentro and x.get_stroke_opacity() > 0.05 and x.get_stroke_width() > 0 and x.get_fill_opacity() < 0.02:
                    if isinstance(x, Rectangle) or getattr(x, "_livre", False):
                        continue
                    q = np.asarray(x.points)[:, :2]
                    seg_ = [q[i] + (q[i + 1] - q[i]) * t for i in range(0, len(q) - 1) for t in np.linspace(0, 1, max(2, int(np.linalg.norm(q[i + 1] - q[i]) / 0.04)))] if len(q) > 1 else list(q)
                    curvas.append((type(x).__name__, x.get_stroke_color().to_hex(), np.array(seg_)))
        n = 0
        for nome, cx in rots:
            for tp, cor, q in curvas:
                d = min(float(np.min(np.hypot(np.maximum(0, np.maximum(x0 - q[:, 0], q[:, 0] - x1)), np.maximum(0, np.maximum(y0 - q[:, 1], q[:, 1] - y1))))) for x0, y0, x1, y1 in cx) * 120
                if d < 8:
                    n += 1
                    print(f"[sobrepoe] {alvo} {nome!r} × {tp} {cor} folga {d:.1f} px")
        for i, (a, ca) in enumerate(rots):
            for b, cb in rots[i + 1:]:
                d = min(math.hypot(max(0, p[0] - q[2], q[0] - p[2]), max(0, p[1] - q[3], q[1] - p[3])) for p in ca for q in cb) * 120
                if d < 8:
                    n += 1
                    print(f"[sobrepoe] {alvo} {a!r} × rótulo {b!r} folga {d:.1f} px")
        print(f"[sobrepoe-total] {alvo} rótulos={len(rots)} curvas={len(curvas)} abaixo de 8 px: {n}")

    def _seta_rotulo(self, alvo):
        """QA v2: menor folga (px a 1080p) entre cada seta (haste + ponta) e cada rótulo do palco (MathTex/texto fora da coluna).
        Negativo = sobreposição. A coluna da conta (x ≥ 0,55 u) e o cabeçalho ficam de fora."""
        setas, rots = [], []
        for m in self.mobjects:
            for x in m.get_family():
                if isinstance(x, SetaF) and x.haste.get_stroke_opacity() > 0.05:
                    setas.append(x)
                elif (isinstance(x, MathTex) or hasattr(x, "_txt")) and len(x.points if hasattr(x, "points") else []) >= 0:
                    if not x.family_members_with_points():
                        continue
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
                    a = np.linspace(0, 1, 30)
                    seg_ = np.vstack([q[0] + (q[-1] - q[0]) * t for t in a]) if parte is s_.haste else q
                    dx = np.maximum(0, np.maximum(x0 - seg_[:, 0], seg_[:, 0] - x1))
                    dy = np.maximum(0, np.maximum(y0 - seg_[:, 1], seg_[:, 1] - y1))
                    d = float(np.min(np.hypot(dx, dy))) * 120 - s_.w / 2 * 120 / 100 * 0      # folga em px a 1080p (haste fina)
                    inside = np.any((seg_[:, 0] > x0) & (seg_[:, 0] < x1) & (seg_[:, 1] > y0) & (seg_[:, 1] < y1))
                    if inside:
                        d = -1.0
                    if pior is None or d < pior[0]:
                        pior = (d, getattr(r_, "_tex", getattr(r_, "_txt", "?"))[:30])
        if pior is not None:
            print(f"[seta-rotulo] {alvo} setas={len(setas)} rótulos={len(rots)} menor folga {pior[0]:.1f} px ({pior[1]!r})")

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
        self.play(*an, *extra, run_time=rt or tot)
        for m in ms:
            self._reg_pena(m)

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
            alvo = math.ceil((f_now - off) / mod - 1e-9) * mod + off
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

    # aparatos 3D --------------------------------------------------------------------------------------------
    def ap(self, f):
        """liga um aparato na camada 3D (f() → lista de objetos)."""
        if f not in self.ap3d:
            self.ap3d.append(f)
        return f

    def ate_max(self, p, t_lim, folga=2.2, sinal=+1):
        """espera o último extremo do pêndulo `p` antes de t_lim (s do lote) e devolve o instante; nada se não houver."""
        tau_m = p.max_tau()
        best = None
        while tau_m is not None:
            t_m = self.tc() + (tau_m - p.tau()) / max(1e-6, p.tau.segs[-1][2])
            if t_m > t_lim:
                break
            if sinal is None or p.integ.deg(tau_m) * sinal > 0:
                best = t_m
            tau_m = p.max_tau(depois=tau_m - p.tau() + 0.05)
        if best is not None:
            self.ate_t(best)
        return best

    def tira(self, *fs):
        for f in fs:
            if f in self.ap3d:
                self.ap3d.remove(f)


# ══ yt_0076 · paleta do pêndulo, cor por forma de glifo, aparatos ══════════════════════════════════════════════════════
WOOD = "#C9A27A"
AGUA = "#6FA8B8"
TH = r"\theta"
SEN = r"\mathrm{sen}\,"
PX, PY, LP = -3.0, 3.0, 3.0            # pivô e fio padrão (B1–B3): u inteiros na retícula (alvo v2)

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


def Fx(tex, regras=(), idx=None, size=None, caneta=True, base=WH, seqs=None):
    """MathTex de string única colorida por forma de glifo: regras = [(símbolo LaTeX de 1 glifo, cor, ocorrências ou None)];
    as ocorrências contam da esquerda para a direita entre os glifos que casam. idx = {índice do glifo: cor} vale por último.
    Serve para \\frac, \\sqrt e limites, cuja ordem de glifos não é a da escrita."""
    size = M_COL if size is None else size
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
    m._tex, m._fs = tex, size
    m._caneta, m._esc, m._em_caneta = caneta, not caneta, False
    return m


def LX(tex, y, regras=(), idx=None, x=COLX, size=None, seqs=None):
    return poe(Fx(tex, regras, idx, size=size, seqs=seqs), y, x)


S_DTH = (["d", TH, "/", "d", "t"], VEL)       # dθ/dt violeta (velocidade angular)
S_T2 = (["T", "/", "2"], VEL)                  # T/2 violeta


R_TH = (TH, ANG, None)
R_G = ("g", ACC, None)
R_L = ("L", GEO, None)
R_M = ("m", MAS, None)
R_W = (r"\omega", VEL, None)
R_T = ("T", VEL, None)
R_I = ("I", MAS, None)
R_K = (r"\kappa", KM, None)
R_TAU = (r"\tau", FC, None)
R_D = ("d", GEO, None)


class Pend:
    """Pêndulo simples: θ (graus) vem de `th` (ValueTracker) ou de um motor (equação completa, `solta`).
    3D: suporte + fio + bolinha (Three.js); Manim: contorno rosa fino da bolinha e vertical tracejada (opcionais)."""

    def __init__(self, cena, px_=PX, py_=PY, L_=LP, th=0.0, r=0.22, mat="bola", sup=True, vert=True, aro=True, aro_cor=MAS,
                 nome="pend", alpha=1.0, vert_op=0.6, aro_dash=False):
        self.c, self.px, self.py, self.L, self.r, self.mat, self.sup, self.nome = cena, px_, py_, L_, r, mat, sup, nome
        self.th = ValueTracker(th)
        self.al = ValueTracker(alpha)
        self.motor, self.integ = None, None
        self.g = VGroup()
        self.vert = tracejado((px_, py_), (px_, py_ - L_ - 0.45), WH, 1.6, vert_op) if vert else None
        if self.vert is not None:
            self.g.add(self.vert)
        self.aro = None
        if aro:
            a = Circle(radius=r + 0.02).set_stroke(aro_cor, 2.0).set_fill(opacity=0)
            self.aro = DashedVMobject(a, num_dashes=14) if aro_dash else a
            self.aro.add_updater(lambda m: m.move_to(P3(*self.bola())).set_stroke(opacity=self.al.get_value()))
            self.g.add(self.aro)
        self.f3d = self.objs

    def deg(self):
        if self.motor is not None:
            v = self.motor()
            self.th.set_value(v)
            return v
        return self.th.get_value()

    def bola(self):
        return bola_xy(self.px, self.py, self.L, self.deg())

    def objs(self):
        a = self.al.get_value()
        if a <= 0.001:
            return []
        out = [o_suporte(self.px, self.py, alpha=a)] if self.sup else []
        return out + [o_pendulo(self.px, self.py, self.L, self.deg(), self.r, self.mat, alpha=a)]

    def solta(self, th0, w0, tmax=150.0, t0=None, integ=None, tau=None):
        """liga o motor: equação completa a partir de agora (ou de t0); `tau` (TempoSim) pode ser compartilhado (câmera lenta)."""
        self.integ = integ or Integ(th0, w0, tmax=tmax)
        self.tau = tau or TempoSim(self.c, t0=t0)
        ig, tau, c, nome = self.integ, self.tau, self.c, self.nome

        def motor():
            tt = tau()
            v = ig.deg(tt)
            q = round(c.clk.get_value() * FPS)
            if not c.log_pend or c.log_pend[-1][2] != q or c.log_pend[-1][4] != nome:
                c.log_pend.append((c.lote, c._aid, q, r4(tt, 5), nome, r4(v, 4), r4(th0, 3), r4(w0, 6)))
            return v
        self.motor = motor
        return self

    def para(self):
        if self.motor is not None:
            self.th.set_value(self.motor())
        self.motor = None

    def proximo(self, alvo_deg=0.0, sentido=None, depois=0.0):
        """τ do próximo instante (após o τ atual + `depois`) em que θ cruza alvo_deg (sentido: +1 subindo, −1 descendo)."""
        ig, t0 = self.integ, self.tau() + depois
        i0 = int(t0 / ig.h) + 1
        a = np.degrees(ig.th[i0:]) - alvo_deg
        s = np.sign(a)
        z = np.nonzero(s[:-1] * s[1:] <= 0)[0]
        for i in z:
            d = a[i + 1] - a[i]
            if sentido is None or np.sign(d) == sentido:
                return (i0 + i + (a[i] / (a[i] - a[i + 1]) if a[i] != a[i + 1] else 0)) * ig.h
        return None

    def max_tau(self, depois=0.0):
        """τ do próximo extremo (θ' = 0) depois do τ atual + `depois`."""
        ig, t0 = self.integ, self.tau() + depois
        i0 = int(t0 / ig.h) + 1
        om = ig.om[i0:]
        z = np.nonzero(np.sign(om[:-1]) * np.sign(om[1:]) <= 0)[0]
        if not len(z):
            return None
        i = z[0]
        return (i0 + i + om[i] / (om[i] - om[i + 1])) * ig.h


def arco_th(px_, py_, fdeg, r=0.9, cor=ANG, w=3.0):
    """arco θ âmbar no pivô, da vertical (−90°) até a direção do fio; acompanha fdeg() (graus)."""
    def mk():
        a = math.radians(fdeg())
        op = 1 if abs(a) > 2e-3 else 0
        return Arc(radius=r, start_angle=-PI / 2, angle=a if op else 1e-3, arc_center=P3(px_, py_)).set_stroke(cor, w, op)
    m = mk()
    m.add_updater(lambda x: x.become(mk()))
    return m


def rotulo_th(px_, py_, fdeg, r=0.9, size=30, cor=ANG, pares=None, caneta=False, pequeno=False):
    """rótulo θ: no meio do arco; com `pequeno` (ângulo < 18°, alvo v2) fica do outro lado da vertical, longe do fio,
    deslizando suave (tanh) quando o pêndulo cruza a vertical, sem salto."""
    m = Fm(pares or [(TH, cor)], size=size, caneta=caneta)

    def up(x):
        if pequeno:
            th_ = fdeg()
            x.move_to(P3(px_ - 0.4 * (1 if th_ >= 0 else -1), py_ - r - 0.08))
            x.set_opacity(min(1.0, max(0.0, (abs(th_) - 1.0) / 2.0)))      # 0 em |θ| ≤ 1°, 1 em |θ| ≥ 3°: nunca encosta no fio
            return
        a = math.radians(-90 + fdeg() / 2)
        x.move_to(P3(px_ + (r + 0.3) * math.cos(a), py_ + (r + 0.3) * math.sin(a)))
    m.add_updater(up)
    up(m)
    return m


def _sig(g):
    p = np.asarray(g.points)[:, :2]
    if not len(p):
        return ("vazio",)
    w, h = float(np.ptp(p[:, 0])), float(np.ptp(p[:, 1]))
    if h < 0.035 and w > 2.5 * h:
        return ("barra",)
    n, a = _assin(g)
    return (n, tuple(np.round(a[:: max(1, n // 12)].ravel(), 1)))


def auto_pares(A, B):
    """mapa de glifos A → B por maior subsequência comum de formas (barras de fração/raiz casam entre si).
    Devolve [([i], [j])] dos casados; os de A fora do mapa somem (auto_fade) e os de B novos entram na caneta (gm)."""
    a = [_sig(g) for g in A[0]]
    b = [_sig(g) for g in B[0]]
    n, m = len(a), len(b)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            D[i][j] = D[i + 1][j + 1] + 1 if a[i] == b[j] else max(D[i + 1][j], D[i][j + 1])
    i = j = 0
    out = []
    while i < n and j < m:
        if a[i] == b[j]:
            out.append(([i], [j]))
            i += 1
            j += 1
        elif D[i + 1][j] >= D[i][j + 1]:
            i += 1
        else:
            j += 1
    sai = [k for k in range(n) if all(k not in p[0] for p in out)]
    if sai:
        out.append((sai, []))
    return out


def LXT(texto, tex, y, regras=(), seqs=None, x=COLX, cor_txt=WH, size=None, tsize=None, pre=None):
    """linha da coluna: [MathTex `pre`] + texto (Space Grotesk) + MathTex colorido por forma (Fx), na mesma linha de base."""
    t = txt(texto, tsize or T_COL, cor_txt, up=False)
    if pre is not None:
        pm = Fm(pre, size=size or M_COL, caneta=False)
        t.shift(UP * (0 - _base_y(t)))
        pm.shift(UP * (0 - _base_y(pm)) + RIGHT * (t.get_left()[0] - 0.14 - pm.get_right()[0]))
        t = VGroup(pm, t)
    f = Fx(tex, regras, size=size, seqs=seqs, caneta=False)
    t.shift(UP * (0 - _base_y(t)) + RIGHT * (0 - t.get_left()[0]))
    f.shift(UP * (0 - _base_y(f)) + RIGHT * (t.get_right()[0] + 0.14 - f.get_left()[0]))
    g = VGroup(t, f)
    g._off, g._h0 = 0.0 - g.get_bottom()[1], g.height
    g._fs = f._fs
    g._tex = texto + " " + tex
    g._caneta, g._esc, g._em_caneta = True, False, False
    return poe(g, y, x)


def RZ(pares):
    """parte de Fm com raiz colorida: (\\sqrt{...}, [√, barra, conteúdo...]); pares = [(tex, cor)] do conteúdo."""
    pares = [(p, WH) if isinstance(p, str) else p for p in pares]
    cores = [WH, WH]
    for p, c in pares:
        cores += [c] * _nglifos(p, M_COL)
    return (r"\sqrt{" + " ".join(p for p, _ in pares) + "}", cores)


def eixo2(ox, oy, x0, x1, y0, y1, rx=None, ry=None, cor=DIM, rxd=0.35):
    """eixos do alvo (qa23 eixo2): horizontal de ox+x0 a ox+x1 e vertical de oy+y0 a oy+y1, ambos com ponta."""
    g = VGroup(seg((ox + x0, oy), (ox + x1, oy), cor, 2.2), SetaF((ox + x1 - 0.05, oy), (ox + x1 + 0.17, oy), cor, w=2.2, ponta=0.17, larg=0.14),
               seg((ox, oy + y0), (ox, oy + y1), cor, 2.2), SetaF((ox, oy + y1 - 0.05), (ox, oy + y1 + 0.17), cor, w=2.2, ponta=0.17, larg=0.14))
    if rx:
        r = Fm(rx, size=26.4, caneta=False).move_to(P3(ox + x1 + rxd, oy))
        g.add(r)
    if ry:
        r = Fm(ry, size=26.4, caneta=False)
        r.shift(RIGHT * (ox + 0.15 - r.get_left()[0]) + UP * (oy + y1 + 0.15 - _base_y(r)))
        g.add(r)
    return g


def poe_em(m, x, y, ha="left"):
    """posiciona m pela linha de base em y; ha = left/center/right em x."""
    dx = {"left": x - m.get_left()[0], "center": x - m.get_center()[0], "right": x - m.get_right()[0]}[ha]
    m.shift(RIGHT * dx + UP * (y - _base_y(m)))
    return m


def ponto_cm(x, y, r=0.1):
    """⊕ branco (centro de massa)."""
    return VGroup(Circle(radius=r).set_stroke(WH, 2.2).set_fill(SELO_F, 1).move_to(P3(x, y)),
                  seg((x - r, y), (x + r, y), WH, 1.8), seg((x, y - r), (x, y + r), WH, 1.8))


# ══ yt_0076 ═══════════════════════════════════════════════════════════════════════════════════════════════════════════
AR = r"\Rightarrow"
UPP0 = [("U''", UPOT), ("(x_0)", UPOT)]


class Ap:
    """aparato Three.js com opacidade própria: f() → lista de objetos."""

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
            o = {k: ([r4(x) for x in v] if isinstance(v, list) and v and isinstance(v[0], float) else (r4(v) if isinstance(v, float) else v)) for k, v in o.items()}
            t = a * o.get("alpha", 1.0)
            if t < 0.999:
                o["alpha"] = r4(t, 3)
            if t > 0.001:
                out.append(o)
        return out

    def ver(self):
        return self.al.animate.set_value(1.0)

    def some(self):
        return self.al.animate.set_value(0.0)

    def tira(self):
        self.c.tira(self.f3d)
        if self in self.c.aps:
            self.c.aps.remove(self)


class Mov:
    """movimento integrado (Int1) no relógio do lote, com registro para o QA de dinâmica; `esc` = segundos de física por segundo de tela."""

    def __init__(self, cena, tipo, x0, v0=0.0, tmax=60.0, nome="", esc=1.0, ligado=True, ig=None):
        self.c, self.nome, self.esc_t = cena, nome or tipo, esc
        self.ig = ig or Int1(tipo, x0, v0, tmax)
        self.t0 = cena.tc() if ligado else None
        self.ac = 0.0

    def solta(self):
        self.t0 = self.c.tc()
        return self

    def para(self):
        self.ac, self.t0 = self.tau(), None

    def segue(self):
        self.t0 = self.c.tc()

    def tau(self):
        return self.ac + ((self.c.tc() - self.t0) * self.esc_t if self.t0 is not None else 0.0)

    def __call__(self):
        tt = self.tau()
        v = self.ig(tt)
        q = round(self.c.tc() * FPS)
        if not self.c.log_din or not any(r[1] == q and r[2] == self.nome for r in self.c.log_din[-6:]):
            self.c.log_din.append((self.c.lote, q, self.nome, self.ig.tipo, r4(self.ig.x0, 6), r4(self.ig.v0, 6), r4(tt, 5), r4(v, 6)))
        return v


def pc(xs, ys, cor, w=4.4, op=1.0):
    """polilinha fina por pontos (gráficos)."""
    m = VMobject().set_points_as_corners([P3(a, b) for a, b in zip(xs, ys)])
    m.joint_type = LineJointType.ROUND
    return m.set_stroke(cor, w, op)


def pct(xs, ys, cor, w=3.0, op=1.0, passo=0.11):
    """polilinha tracejada de passo uniforme."""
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
    return g


def bolinha(x, y, r=0.16):
    return Circle(radius=r).set_stroke(MAS, 2.2).set_fill("#9AA6B8", 1).move_to(P3(x, y))


def segue_f(m, f):
    """prende o centro do mobject em f() → (x, y)."""
    def up(x):
        x.move_to(P3(*f()))
    m.add_updater(up)
    up(m)
    return m


def aro(f, r, ap=None, w=2.0):
    """contorno fino rosa (massa) preso em f()."""
    a = Circle(radius=r).set_stroke(MAS, w).set_fill(opacity=0)

    def up(m):
        m.move_to(P3(*f()))
        if ap is not None:
            m.set_stroke(opacity=ap.al.get_value())
    a.add_updater(up)
    up(a)
    return a


def pend_txt(m):
    """rótulo que nasce na caneta."""
    m._caneta, m._esc, m._em_caneta = True, False, False
    return m


def rot(pares, x, y, size=26.4, ha="center"):
    """rótulo MathTex pela linha de base (alvo: M(ax, x, y, …))."""
    return poe_em(Fm(pares, size=size, caneta=False), x, y, ha)


def tx(s, x, y, size=15, cor=GEO, ha="center", **k):
    t = ta(s, size, cor, **k)
    t.move_to(P3(x, y))
    if ha == "left":
        t.align_to(P3(x, 0), LEFT)
    elif ha == "right":
        t.align_to(P3(x, 0), RIGHT)
    return t


def col(n, pares, x=COLX):
    return L(pares, LIN[n] if isinstance(n, int) else n, x)


def selo_em(x=-4.0):
    return selo(x, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", GEO, size=17.3)


def eixo_u(ox, oy, x1, y1, rx=None, ry=(("U", UPOT),), x0=0.0, y0=0.0):
    return eixo2(ox, oy, x0, x1, y0, y1, list(rx) if rx else None, list(ry) if ry else None)


# tigela torta (Three.js em perspectiva): câmera e posição do grupo interpoladas por c (0 = de lado, 1 = de cima)
CAM_LADO = ((0.0, 15.88, 18.57), (0.0, 0.3, 0.0), (0.0, 0.4))     # mesma distância do alvo (24,24 u), 40° de elevação: a borda da frente não tapa o fundo
CAM_CIMA = ((9.1, 38.0, 4.46), (9.1, 0.0, 2.26), (0.0, 0.0))      # centro da tigela em (−4; 1), como os rótulos e a lupa do alvo 12
TIG = {"t": "tigela3d", "Rx": RX, "Ry": RY, "c": CB, "s": 10, "ax": 0.46, "ay": 0.30, "nome": "tigela"}


def camera_tig(c):
    f = lambda a, b, pan: [r4(p + (q - p) * (pan if i == 0 else c)) for i, (p, q) in enumerate(zip(a, b))]
    pan = c ** 0.8                  # o deslocamento lateral chega antes: a tigela sai da coluna
    return {"pos": f(CAM_LADO[0], CAM_CIMA[0], pan), "alvo": f(CAM_LADO[1], CAM_CIMA[1], pan), "fov": 30}, f(CAM_LADO[2], CAM_CIMA[2], c)


def o_tigela(gelo=None, c=0.0, eixos=None, traco=None, eg=0.05):
    cam, (x, y) = camera_tig(c)
    d = dict(TIG, cam=cam, x=x, y=y, eg=r4(eg))
    if gelo is not None:
        d["gelo"] = [r4(gelo[0], 5), r4(gelo[1], 5)]
    if eixos:
        d["eixos"] = eixos
    if traco and len(traco) > 2:
        d["traco"] = traco
    return d


def proj_tig(p, c=0.0, aresta=None):
    """projeção (u do Manim) de um ponto (x, y) da tigela em metros: mesma conta da câmera do Three.js. `aresta`: centro do gelo apoiado."""
    cam, (ox, oy) = camera_tig(c)
    x, y = p
    q = np.array([x * 10, (hb(x) + y * y / (2 * RY)) * 10, y * 10])
    if aresta:
        n = np.array([-hp(x), 1.0, -y / RY])
        q = q + n / np.linalg.norm(n) * (aresta * 5 + 0.01)
    q = q + np.array([ox, oy, 0.0])
    e, a = np.array(cam["pos"], float), np.array(cam["alvo"], float)
    z = (e - a) / np.linalg.norm(e - a)
    xv = np.cross([0, 1, 0], z)
    xv /= np.linalg.norm(xv)
    yv = np.cross(z, xv)
    d = q - e
    k = 4.5 / math.tan(math.radians(cam["fov"] / 2)) / -np.dot(d, z)
    return float(np.dot(d, xv) * k), float(np.dot(d, yv) * k)


def ii(pares, k):
    """índices dos glifos da parte k de Fm(pares)."""
    n = [_nglifos(p if isinstance(p, str) else p[0], M_COL) for p in pares]
    a = sum(n[:k])
    return list(range(a, a + n[k]))


def risco(m, idx):
    """risco fino de cancelamento sobre os glifos idx de m."""
    g = VGroup(*[m[0][i] for i in idx])
    d = 0.05
    ln = Line(g.get_corner(DL) + P3(-d, -d / 2), g.get_corner(UR) + P3(d, d / 2), stroke_width=2.4, color=WH)
    ln._livre = True          # risco de cancelamento: cruza o termo de propósito
    return ln


PM, PG, PL = ("m", MAS), ("g", ACC), ("L", GEO)


# ══ v2 ════════════════════════════════════════════════════════════════════════════════════════════════════════════════
def E(*ms, ritmo=0.6):
    """entrada de desenhos sem FadeIn de linha: textos na caneta, traços por Create, bolinhas e pontos crescem do centro."""
    out = []

    def anda(x):
        if hasattr(x, "_tex") or hasattr(x, "_txt") or isinstance(x, (MathTex, Text)):
            if glifos(x):
                out.append(caneta(pend_txt(x), ritmo=ritmo))
        elif getattr(x, "_trac", False):
            out.append(LaggedStart(*[Create(s) for s in x], lag_ratio=0.05))
        elif isinstance(x, SetaF) or isinstance(x, (DashedVMobject, DashedLine)):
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
