"""yt_0074 · FÍSICA II · EP. 02 · kit da unidade (cópia renomeada do k73.py do EP. 01, com barra de energia, ponteiros, plano x–y e camada 3D).

Portado do kit.py/k71.py do yt_0071 (relógio por quadro, âncoras an/gat, caneta glifo a glifo, portão FLASH, glyph map, voo, still),
sem o fundo violeta, sem papel(ax) e sem projeção oblíqua. O fundo é o oficial da Física II (assets/fisica2/fundo.py, imagem da câmera).
Vocabulário de física (bancada, mola, setas finas, eixos sobre a retícula, chaves, moldura, selo, cartão ENSINO MÉDIO) em unidades do Manim,
na geometria do gerador dos alvos (referencia/quadros_alvo_v1/qa22.py).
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

TOPO = "OSCILAÇÕES E ONDAS · ENERGIA, FASE E SUPERPOSIÇÃO DE MHS"
CYA = "#35D9FF"; MAG = "#EA63FF"                       # K ciano, U magenta (E branco)
RISCO = "#FF5A5A"
PAPEL = "#E8E4D8"
LUZ = "#FFF3C4"
PAINEL_G = "#1A4A58"
COLX = 0.6
LIN = [2.5, 1.75, 1.0, 0.25, -0.5, -1.25, -2.0, -2.75]
M_COL = 36          # MathTex da coluna (≈ 35 px de versal a 1080p, como o alvo)
T_COL = 20.4          # texto (Space Grotesk bold) dentro da coluna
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
    spans = []
    for p, c in pares:
        n = _nglifos(p, size)
        spans.append(list(range(i, i + n)))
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
    m._spans = spans
    m._caneta, m._esc, m._em_caneta = caneta, not caneta, False
    return m


def gp(m, *ks, sub=None):
    """índices dos glifos das partes ks de uma Fm (sub = fatia dentro da parte)."""
    out = []
    for k in ks:
        sp = m._spans[k]
        out += sp[sub] if sub is not None else sp
    return out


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


def selo(x, y, s, borda, size=14, w=None, h=0.48):
    t = txt(s, size, WH)
    w = w or t.width + 0.5
    r = RoundedRectangle(corner_radius=0.1, width=w, height=h).set_stroke(borda, 2.5).set_fill(SELO_F, 1).move_to(P3(x, y))
    t.move_to(P3(x, y))
    g = VGroup(r, t)
    g._txt = s
    return g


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
        f = linha(pares, size=27 * escala, tsize=17 * escala, caneta=False)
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
        if not hasattr(cena, "_rels"):
            cena._rels = []
        cena._rels.append(self)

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

    def ate(self, frase):
        """a caneta esticada depois do último gatilho termina antes da deixa auxiliar `frase` (não em negrito) desta âncora."""
        t = self.t_gat(frase)
        if t is not None:
            self._prox = min(getattr(self, "_prox", t), t)

    def gb(self, frase):
        """gatilho em NEGRITO da narração (1 gatilho ↔ 1 linha/evento): o QA de gatilhos conta só estes.
        Final (voz): marca o instante do próximo gatilho em negrito da âncora (ou o fim dela) para a 1ª caneta depois dele escrever sem pressa."""
        self.gat(frase)
        print(f"[gatilho-b] {self.lote} {self._aid} {self.t:8.2f} {frase}")
        k = self._k_frase(self._aid, frase)
        prox = [kk for _, kk in ANC[self._aid].get("gatilhos", []) if kk is not None and k is not None and kk > k]
        self._prox = (self._q0 / FPS + ANC[self._aid]["t"][min(prox)] - LEAD) if prox else self.alvo / FPS
        self._esticar = os.environ.get("ESTICA", "1") == "1"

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

    def titulo(self, s, rt=0.4, up=True):
        novo = self._canto(txt(s, 20.5, color=WH, bold=True, up=up), 3.75)
        if self.h2 is not None:
            self.play(FadeOut(self.h2), FadeIn(novo), run_time=rt)
            self.remove(self.h2)
        else:
            self.play(FadeIn(novo), run_time=rt)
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
        for r_ in getattr(self, "_rels", []):           # na saída, os osciladores param juntos (sombra, barra e bloco no mesmo quadro)
            if r_.on:
                r_.pausa()
        for m in sai:                                   # e os objetos que dependem do tempo param de se redesenhar
            for x in m.get_family():
                x.clear_updaters()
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
        if STILL is not None and abs(self.t - STILL) < 0.75 / FPS:      # still: grava o estado exato da marca
            from manim.utils.exceptions import EndSceneEarlyException
            raise EndSceneEarlyException()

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
        if getattr(self, "_esticar", False) and rt is None:
            # escrita sem pressa: a 1ª caneta depois de um gatilho ocupa o tempo até o próximo (folga de 1,5 s; no máximo 2× mais lenta)
            self._esticar = False
            livre = self._prox - self.t - 1.5
            if livre > tot * 1.05:
                f = min(2.0, livre / tot)
                an = [caneta(m, atraso=atraso, ritmo=ritmo * f) for m in ms]
                tot = max(a.tot for a in an)
                print(f"[estica] {self.lote} {self._aid} {self.t:8.2f} caneta ×{f:.2f}")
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


# ══════════════════════ EP. 02: barra de energia, ponteiros, plano x–y, painel, camada 3D ══════════════════════
def circ_trac(cx, cy, r, cor=X, w=1.6, op=0.75, n=None):
    c = Circle(radius=r).move_to(P3(cx, cy)).set_stroke(cor, w, op)
    return DashedVMobject(c, num_dashes=n or max(16, int(2 * PI * r / 0.14))).set_stroke(cor, w, op)


def arco(cx, cy, r, a0, a1, cor=ANG, w=2.6):
    """arco de a0 a a1 (rad, podem ser negativos)."""
    if abs(a1 - a0) < 1e-4:
        return VMobject().set_points_as_corners([P3(cx + r, cy), P3(cx + r, cy)]).set_stroke(cor, 0)
    return Arc(radius=r, start_angle=a0, angle=a1 - a0, arc_center=P3(cx, cy)).set_stroke(cor, w)


def ponto_q(x, y, r=0.09, cor=WH):
    return Dot(P3(x, y), radius=r, color=cor)


class BarraE(VGroup):
    """barra de energia: altura h fixa (contorno branco); K ciano embaixo (fração fk()), U magenta em cima. Rótulos E, K, U."""

    def __init__(self, x, y0, h, fk, w=0.42, rot=True, borda=2.6):
        super().__init__()
        self.x, self.y0, self.h, self.w, self.fk = x, y0, h, w, (fk if callable(fk) else (lambda v=fk: v))
        self.rk = Rectangle(width=w, height=h).set_stroke(width=0).set_fill(CYA, 1)
        self.ru = Rectangle(width=w, height=h).set_stroke(width=0).set_fill(MAG, 1)
        self.cont = Rectangle(width=w, height=h).set_stroke(WH, borda).set_fill(opacity=0).move_to(P3(x, y0 + h / 2))
        self.add(self.rk, self.ru, self.cont)
        self.rot = rot
        if rot:
            self.lE = MathTex("E", font_size=30).set_color(WH).move_to(P3(x, y0 + h + 0.25))
            self.lK = MathTex("K", font_size=27).set_color(CYA)
            self.lU = MathTex("U", font_size=27).set_color(MAG)
            self.add(self.lE, self.lK, self.lU)
        self.atualiza()
        self.add_updater(lambda m: m.atualiza())

    def atualiza(self):
        f = min(1.0, max(0.0, self.fk()))
        hk, hu = max(1e-3, self.h * f), max(1e-3, self.h * (1 - f))
        self.rk.stretch_to_fit_height(hk).move_to(P3(self.x, self.y0 + hk / 2))
        self.ru.stretch_to_fit_height(hu).move_to(P3(self.x, self.y0 + self.h * f + hu / 2))
        self.rk.set_fill(opacity=1 if f > 1e-3 else 0)
        self.ru.set_fill(opacity=1 if f < 1 - 1e-3 else 0)
        if self.rot:
            self.lK.move_to(P3(self.x + self.w / 2 + 0.22, self.y0 + self.h * f / 2)).set_opacity(1 if f > 0.12 else 0)
            self.lU.move_to(P3(self.x + self.w / 2 + 0.22, self.y0 + self.h * (1 + f) / 2)).set_opacity(1 if f < 0.88 else 0)
        return self

    def divisa_y(self):
        return self.y0 + self.h * min(1.0, max(0.0, self.fk()))


def seta_l(a, b, cor, w=3.2, ponta=0.18, larg=0.15):
    return SetaF(a, b, cor, w=w, ponta=ponta, larg=larg)


def fasores(ox, oy, a1, r1, a2, r2, w=3.2, ponta=0.18, larg=0.15, wres=1.5):
    """A1 da origem, A2 ponta com cauda, resultante mais grossa (X1, X2, X)."""
    p1 = (ox + r1 * math.cos(a1), oy + r1 * math.sin(a1))
    p2 = (p1[0] + r2 * math.cos(a2), p1[1] + r2 * math.sin(a2))
    s1 = SetaF((ox, oy), p1, X1, w=w, ponta=ponta, larg=larg)
    s2 = SetaF(p1, p2, X2, w=w, ponta=ponta, larg=larg)
    s3 = SetaF((ox, oy), p2, X, w=w * wres, ponta=ponta * 1.2, larg=larg * 1.2)
    return VGroup(s1, s2, s3), p1, p2


def grade_painel(x0, x1, y0, y1, dx, dy, ox=None, oy=None, cor=PAINEL_G, w=1.4):
    """grade só dentro do painel (B1-4): linhas a cada dx em x (a partir de ox) e dy em y (a partir de oy)."""
    ox = x0 if ox is None else ox
    oy = y0 if oy is None else oy
    g = VGroup()
    k0, k1 = math.ceil((x0 - ox) / dx - 1e-9), math.floor((x1 - ox) / dx + 1e-9)
    for k in range(k0, k1 + 1):
        g.add(seg((ox + k * dx, y0), (ox + k * dx, y1), cor, w))
    k0, k1 = math.ceil((y0 - oy) / dy - 1e-9), math.floor((y1 - oy) / dy + 1e-9)
    for k in range(k0, k1 + 1):
        g.add(seg((x0, oy + k * dy), (x1, oy + k * dy), cor, w))
    return g


def curva_par(f, s0, s1, cor, w=3.4, n=600, op=1.0):
    """curva paramétrica f(s) -> (x, y) em u."""
    ss = np.linspace(s0, s1, n)
    return VMobject().set_points_as_corners([P3(*f(s)) for s in ss]).set_stroke(cor, w, op)


def curva_seta(a, b, cor=ANG, ang=-0.6, w=2.4, tip=0.18):
    return CurvedArrow(P3(*a), P3(*b), angle=ang, tip_length=tip, stroke_width=w, color=cor)


def _img_rgba(path, wh=None):
    from PIL import Image as _I
    im = _I.open(path).convert("RGBA")
    if wh is not None and im.size != wh:
        im = im.resize(wh, _I.LANCZOS)
    return np.array(im)


def _reticula(self, op_alvo, rt=0.8):
    """troca de opacidade da retícula (§4.4): sobrepõe o fundo sem retícula; op_alvo = opacidade da retícula (1 = normal)."""
    if getattr(self, "_semret", None) is None:
        nome = "fundo_sem_reticula_1920x1080.png" if config.pixel_height >= 1080 else "fundo_sem_reticula_960x540.png"
        self._semret = ImageMobject(str(AQUI / nome)).set_width(config.frame_width).move_to(ORIGIN).set_z_index(-100).set_opacity(0)
        self.add(self._semret)
    self.play(self._semret.animate.set_opacity(1 - op_alvo), run_time=rt)
    print(f"[reticula] {self.lote} {self._aid} {self.t:.2f} opacidade da retícula -> {op_alvo:.2f}")


def _camada3d(self, cena, n_quadros, t0=None, q0=None, kmin=0):
    """camada Three.js: ImageMobject cujo quadro segue o relógio do lote (quadro local = round((clk − t0)·FPS)).
    Quadros 960×540 em threejs/<cena>/q540/fNNNNN.png; nos stills 1080p usa q1080/ quando o quadro existe."""
    base = AQUI / "threejs" / cena
    t0 = self.tc() if t0 is None else t0
    alta = config.pixel_height >= 1080
    cache = {}

    def arq(k):
        k = max(kmin, min(n_quadros - 1, k))
        a = base / "q1080" / f"f{k:05d}.png"
        if alta and a.exists():
            return a
        return base / "q540" / f"f{k:05d}.png"

    wh = (config.pixel_width, config.pixel_height)
    img = ImageMobject(_img_rgba(arq(0), wh)).set_width(config.frame_width).move_to(ORIGIN).set_z_index(-50)
    img._k = 0

    def up(m):
        k = round((self.clk.get_value() - t0) * FPS)
        k = max(kmin, min(n_quadros - 1, k))
        if k != m._k or not hasattr(m, "_ok"):
            a = arq(k)
            m.pixel_array[...] = _img_rgba(a, wh)
            m._k, m._ok = k, True
            m._arq = a
    img.add_updater(up)
    img._t0 = t0
    print(f"[3d] {self.lote} {self._aid} {self.t:.2f} camada {cena} t0={t0:.3f} quadros={n_quadros}")
    return img


Base.reticula = _reticula
Base.camada3d = _camada3d


def selo_m(x, y, pares, borda, size=21, w=None, h=0.48):
    """selo com conteúdo matemático (Δφ = 0 …): MathTex, nunca Text com algarismos."""
    t = Fm(pares, size=size, caneta=False).move_to(P3(x, y))
    w = w or t.width + 0.5
    r = RoundedRectangle(corner_radius=0.1, width=w, height=h).set_stroke(borda, 2.5).set_fill(SELO_F, 1).move_to(P3(x, y))
    g = VGroup(r, t)
    g._txt = getattr(t, "_tex", "")
    return g


# ══════════════════════ v2: QA de grade (G1) e de sobreposição (G4) ══════════════════════
def _pts_de(m):
    """pontos (x, y) em u de um mobject: VMobject → pontos da curva; ImageMobject/outros → cantos da caixa."""
    ps = []
    for g in (m.family_members_with_points() if hasattr(m, "family_members_with_points") else [m]):
        if isinstance(g, VMobject) and len(g.points):
            ps.append(g.points[:, :2])
    if ps:
        return np.vstack(ps)
    c = [m.get_corner(d)[:2] for d in (UL, UR, DL, DR)]
    return np.array(c)


def _caixa(m):
    return (m.get_left()[0], m.get_bottom()[1], m.get_right()[0], m.get_top()[1])


def _folga(self, a, b, nome, modo="caixa"):
    """G4: distância mínima em px (1080p) entre a caixa do rótulo `a` e `b` (modo 'caixa': caixa × caixa; 'traco': caixa × pontos de b).
    Interseção de caixas → valor negativo (px de sobreposição)."""
    x0, y0, x1, y1 = _caixa(a)
    if modo == "caixa":
        u0, v0, u1, v1 = _caixa(b)
        dx = max(u0 - x1, x0 - u1, 0.0)
        dy = max(v0 - y1, y0 - v1, 0.0)
        if dx == 0 and dy == 0:
            ov = min(x1, u1) - max(x0, u0), min(y1, v1) - max(y0, v0)
            d = -min(ov) * 120
        else:
            d = math.hypot(dx, dy) * 120
    elif modo == "pontos":
        from scipy.spatial import cKDTree
        Pa, Pb = _pts_de(a), _pts_de(b)
        def dens(P):
            out = [P[0]]
            for q in P[1:]:
                n = int(np.ceil(np.hypot(*(q - out[-1])) / 0.01))
                out += [out[-1] + (q - out[-1]) * (i + 1) / max(1, n) for i in range(max(1, n))]
            return np.array(out)
        d = float(cKDTree(dens(Pb)).query(dens(Pa))[0].min()) * 120
    else:
        P = _pts_de(b)
        cx = np.clip(P[:, 0], x0, x1)
        cy = np.clip(P[:, 1], y0, y1)
        dd = np.hypot(P[:, 0] - cx, P[:, 1] - cy)
        dentro = (P[:, 0] > x0) & (P[:, 0] < x1) & (P[:, 1] > y0) & (P[:, 1] < y1)
        d = -1.0 if dentro.any() else float(dd.min()) * 120
    lim = 0 if modo == "caixa" and "cartão" in nome else 12
    print(f"[folga] {self.lote} {self._aid} {nome} {d:.1f}px {'OK' if d >= lim else 'VER'} (limite {lim} px)")
    return d


def _cruz(self, nome, x, y=None, texto=False):
    """G1: registra uma coordenada que precisa cair em cruzamento da grade (inteiro em u; meio-inteiro só para texto)."""
    vals = [v for v in (x, y) if v is not None]
    ok = all(abs(v - round(v)) < 1e-6 or (texto and abs(2 * v - round(2 * v)) < 1e-6) for v in vals)
    print(f"[cruz] {self.lote} {self._aid} {nome} ({', '.join(f'{v:+.3f}' for v in vals)}) {'OK' if ok else 'FORA'}")
    return ok


Base.folga = _folga
Base.cruz = _cruz


def molda(i, pares, x1, s=28, dy0=0.4, dy1=0.55):
    """v2: moldura com a borda esquerda na coluna (x = 0,6) e a fórmula 0,25 u para dentro."""
    mo = moldura(COLX, LIN[i] - dy0, x1 + 0.25, LIN[i] + dy1)
    f = L(pares, LIN[i], x=COLX + 0.25, s=s)
    return mo, f
