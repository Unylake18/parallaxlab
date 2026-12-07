"""yt_0091 · aparatos 2D do Manim (sem Three.js): corda de contas viva (deitada, de lado ou pendurada; fios de
espessuras diferentes), mão, poste, suporte hachurado, teto, haste com anel livre, bloco, cronômetro, formiga,
diapasão, boia e utilidades de painel. Tudo anda pela física exata de fis91 através de um relógio Rel."""
from x91 import *  # noqa: F401,F403
from fis91 import *  # noqa: F401,F403

LIMA = "#B4F05A"
CONTA = "#EEF2FA"
CONTA_LUZ = "#FFFFFF"
PEG = "#1B2E3B"
ACO_ESC = "#4E5A6B"
VIDRO = "#1E5566"
AGUA1 = "#0F3D4E"
AGUA2 = "#1A5A6C"
VIOL_CL = "#C7BEFF"
TOPO = "OSCILAÇÕES E ONDAS · EXERCÍCIOS DO MÓDULO: ONDAS MECÂNICAS"


# ── mapas (metros → tela) ───────────────────────────────────────────────────────
def mapa_h(xa, sx, yc, sy, m0=0.0):
    """Corda deitada: X = xa + sx·(xm − m0), Y = yc + sy·y."""
    return lambda xm, y: (xa + sx * (np.asarray(xm, float) - m0), yc + sy * np.asarray(y, float))


def mapa_v(xc, yb, ss, sd):
    """Corda pendurada: s (m, de baixo para cima) → Y = yb + ss·s; deslocamento → X = xc + sd·y."""
    return lambda s, y: (xc + sd * np.asarray(y, float), yb + ss * np.asarray(s, float))


class Corda(VGroup):
    """Corda de contas viva. yfun(xm, t) → deslocamento (m); rel() → t físico; mapa(xm, y) → (X, Y).
    trechos = [(m_a, m_b, w_fio, r_conta)] (espessura = pista da massa). Contas a cada 'passo' m.
    al = opacidade geral; cf = fração nascida (de m0 para m1). rep = linha de repouso tracejada a 25 %."""

    def __init__(self, yfun, rel, mapa, m0, m1, passo, r=0.085, wfio=2.0, trechos=None, n_fio=500, rep=True,
                 borda=MAS, contas=True, cor_fio=STEEL, op_max=1.0):
        super().__init__()
        self._yf = (lambda f_: (lambda: f_))(yfun)
        self._rel = (lambda f_: (lambda: f_))(rel)
        self._mp = (lambda f_: (lambda: f_))(mapa)
        self.m0, self.m1, self.op_max = m0, m1, op_max
        self.al = ValueTracker(1.0)
        self.cf = ValueTracker(1.0)
        self.trechos = trechos or [(m0, m1, wfio, r)]
        self.fios, self.cs, self.luz, self.xc = [], VGroup(), VGroup(), []
        for (a, b, w, rr) in self.trechos:
            f = VMobject().set_stroke(cor_fio, w)
            f.joint_type = LineJointType.ROUND
            f._xf = np.linspace(a, b, max(40, int(n_fio * (b - a) / (m1 - m0))))
            self.fios.append(f)
            if contas and rr > 0:
                n = int(round((b - a) / passo))
                for k in range(n + 1):
                    x = a + k * passo
                    if self.xc and abs(x - self.xc[-1]) < 1e-6:
                        continue
                    self.xc.append(x)
                    self.cs.add(Circle(radius=rr).set_fill(CONTA, 1).set_stroke(borda, max(1.0, 1.6 * rr / 0.085)))
                    self.luz.add(Arc(radius=rr * 0.58, start_angle=1.75, angle=1.15).set_stroke(CONTA_LUZ, max(0.6, rr * 9), 0.55))
        self.xc = np.array(self.xc)
        X0, Y0 = mapa(np.array([m0, m1]), np.zeros(2))
        self.rep = tracejado((X0[0], Y0[0]), (X0[1], Y0[1]), WH, 1.0, 0.25, dash=0.12) if rep else VMobject()
        self.add(self.rep, *self.fios, self.cs, self.luz)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def ys(self, xm, t=None):
        return self._yf()(np.asarray(xm, float), self._rel()() if t is None else t)

    def pt(self, xm, t=None):
        X, Y = self._mp()(np.array([float(xm)]), self.ys(np.array([float(xm)]), t))
        return P3(float(X[0]), float(Y[0]))

    def atualiza(self):
        a = self.al.get_value() * self.op_max
        t = self._rel()()
        cf = self.cf.get_value()
        xlim = self.m0 + (self.m1 - self.m0) * cf
        mp = self._mp()
        for f in self.fios:
            xf = f._xf[f._xf <= xlim + 1e-9]
            if len(xf) >= 2 and cf > 0.002:
                X, Y = mp(xf, self.ys(xf, t))
                f.set_points_as_corners([P3(x, y) for x, y in zip(X, Y)]).set_stroke(opacity=a)
            else:
                f.set_points_as_corners([P3(0, 0), P3(1e-4, 0)]).set_stroke(opacity=0)
        if len(self.xc):
            X, Y = mp(self.xc, self.ys(self.xc, t))
            for i, (c, l) in enumerate(zip(self.cs, self.luz)):
                vis = a * float(np.clip((xlim - self.xc[i]) / 0.08 + 0.5, 0, 1)) * (cf > 0.002)   # nada antes de nascer
                c.move_to(P3(X[i], Y[i])).set_fill(CONTA, vis).set_stroke(opacity=vis)
                l.move_arc_center_to(P3(X[i], Y[i]))
                l.set_stroke(opacity=0.55 * vis)
        self.rep.set_stroke(opacity=0.25 * a * min(1.0, 3 * cf))
        return self


def nasce(cd, rt=1.4):
    """Animação: a corda nasce da ponta m0 para m1."""
    cd.cf.set_value(0.0)
    return cd.cf.animate(rate_func=smooth, run_time=rt).set_value(1.0)


def some_corda(cd):
    return cd.al.animate.set_value(0.0)


# ── peças ───────────────────────────────────────────────────────────────────────
def mao_mob(r=0.19):
    """Mão estilizada: punho GEO arredondado (dois dedos) com o cabo que pega a corda; seta violeta de vai e vem."""
    box = RoundedRectangle(corner_radius=0.12, width=0.46, height=0.42).set_fill(PEG, 1).set_stroke(GEO, 1.8)
    box.move_to(P3(-0.36, 0))
    ded = VGroup(*[Line(P3(-0.52, dy), P3(-0.22, dy), stroke_width=1.2, color=GEO).set_stroke(opacity=0.55) for dy in (0.08, -0.06)])
    pol = Arc(radius=0.09, start_angle=-1.2, angle=2.4).set_stroke(GEO, 1.3, 0.7).move_to(P3(-0.15, 0.12))
    cabo = Line(P3(-0.13, 0), P3(0, 0), stroke_width=2.0, color=GEO)
    return VGroup(box, ded, pol, cabo)


class Mao(VGroup):
    """Mão presa à ponta xm da corda (segue o ponto); seta violeta dupla à esquerda (fonte)."""

    def __init__(self, cd, xm=None, seta=True, lado=-1):
        super().__init__()
        self._cd = (lambda c_: (lambda: c_))(cd)
        self.xm = cd.m0 if xm is None else xm
        self.corpo = mao_mob()
        if lado > 0:
            self.corpo.rotate(PI, about_point=ORIGIN)
        self.add(self.corpo)
        p = cd.pt(self.xm)
        self.corpo.shift(p)
        self.seta = VGroup()
        if seta:
            x = p[0] + lado * 0.36                               # vai e vem acima e abaixo do punho (dentro da tela)
            self.seta = VGroup(SetaF((x, p[1] + 0.34), (x, p[1] + 0.74), VEL, w=2.6, ponta=0.15, larg=0.13),
                               SetaF((x, p[1] - 0.34), (x, p[1] - 0.74), VEL, w=2.6, ponta=0.15, larg=0.13))
            for s_ in self.seta:
                s_._fluxo = True
            self.add(self.seta)
        self.add_updater(lambda m: m.segue())

    def segue(self):
        p = self._cd().pt(self.xm)
        self.corpo.shift(p - self.corpo[3].get_end())          # o cabo termina sempre no ponto da corda
        return self


def suporte(x, yc, h=1.6, lado=1, w=0.16):
    """Suporte/poste fixo visto de cima: barra de aço com hachura do lado de fora (lado +1: fora à direita)."""
    bar = RoundedRectangle(corner_radius=0.03, width=w, height=h).set_fill(ACO_ESC, 1).set_stroke(GEO, 1.5)
    bar.move_to(P3(x + lado * w / 2, yc))
    luz = Line(P3(x + lado * w * 0.3, yc - h / 2 + 0.05), P3(x + lado * w * 0.3, yc + h / 2 - 0.05), stroke_width=1.0, color="#C9D3E2").set_stroke(opacity=0.5)
    hs = VGroup()
    n = max(3, int(h / 0.17))
    for i in range(n + 1):
        yy = yc - h / 2 + i * h / n
        b = (x + lado * (w + 0.17), yy + 0.17)
        if b[1] <= yc + h / 2 + 0.01:
            hs.add(seg((x + lado * w, yy), b, GEO, 1.2, 0.65))
    return VGroup(bar, luz, hs)


def poste(x, yc, r=0.17):
    """Poste visto de cima (círculo de aço com anel) onde a corda é amarrada."""
    return VGroup(Circle(radius=r).set_fill(ACO_ESC, 1).set_stroke(GEO, 1.8).move_to(P3(x, yc)),
                  Circle(radius=r * 0.45).set_fill(STEEL, 1).set_stroke(GEO, 1.0).move_to(P3(x, yc)),
                  Arc(radius=r * 0.75, start_angle=1.7, angle=1.2).set_stroke("#DCE5F2", 1.0, 0.6).move_arc_center_to(P3(x, yc)))


def teto(x0, x1, y, esp=0.12):
    """Teto: barra de aço com hachura por cima."""
    bar = Rectangle(width=x1 - x0, height=esp).set_fill(ACO_ESC, 1).set_stroke(GEO, 1.5).move_to(P3((x0 + x1) / 2, y + esp / 2))
    hs = VGroup(*[seg((xx, y + esp), (xx + 0.16, y + esp + 0.16), GEO, 1.2, 0.65) for xx in np.arange(x0 + 0.04, x1 - 0.12, 0.2)])
    return VGroup(bar, hs)


def haste(x, yc, h=2.2):
    corpo = RoundedRectangle(corner_radius=0.03, width=0.09, height=h).set_fill("#6C7B93", 1).set_stroke(GEO, 1.2).move_to(P3(x, yc))
    luz = Line(P3(x - 0.018, yc - h / 2 + 0.05), P3(x - 0.018, yc + h / 2 - 0.05), stroke_width=1.0, color="#DCE5F2").set_stroke(opacity=0.55)
    return VGroup(corpo, luz)


class Anel(VGroup):
    """Anel sem massa na haste: segue a ponta xm da corda (sobe e desce com ela)."""

    def __init__(self, cd, xm, r=0.15):
        super().__init__(Circle(radius=r).set_stroke(GEO, 3.0).set_fill(opacity=0),
                         Arc(radius=r - 0.035, start_angle=1.8, angle=1.2).set_stroke("#E6EDF8", 1.1, 0.7))
        self._cd = (lambda c_: (lambda: c_))(cd)
        self.xm = xm
        self.add_updater(lambda m: m.move_to(m._cd().pt(m.xm)))
        self.move_to(cd.pt(xm))


def bloco(xc, ytopo, w=0.7, h=0.6, rot=None):
    """Bloco pendurado: corpo #0B2A36 com aro rosa (massa), gancho e rótulo opcional (marcação)."""
    b = RoundedRectangle(corner_radius=0.07, width=w, height=h).set_fill(PANEL, 1).set_stroke(MAS, 2.2).move_to(P3(xc, ytopo - h / 2))
    luz = Line(P3(xc - w / 2 + 0.08, ytopo - 0.07), P3(xc + w / 2 - 0.08, ytopo - 0.07), stroke_width=1.0, color=MAS).set_stroke(opacity=0.45)
    g = VGroup(b, luz, Circle(radius=0.05).set_stroke(GEO, 1.6).move_to(P3(xc, ytopo + 0.03)))
    if rot:
        r = Lm(rot, size=18, tsize=13.0, caneta=False)      # rótulo do corpo: entra com o bloco (não é linha da coluna)
        r._coluna = False
        sobre(r)
        r.move_to(P3(xc, ytopo - h / 2))
        g.add(r)
    return g


def no_emenda(x, y, r=0.075):
    return VGroup(Circle(radius=r).set_fill("#C9D6E8", 1).set_stroke(GEO, 1.5).move_to(P3(x, y)),
                  Circle(radius=r * 0.38).set_fill(GEO, 1).set_stroke(width=0).move_to(P3(x, y)))


class Crono(VGroup):
    """Cronômetro: caixa com DecimalNumber vivo (valor = f()), unidade e rótulo GEO opcional."""

    def __init__(self, x, y, f, casas=4, unid="s", cor=TURQ, size=26, larg=None):
        super().__init__()
        self.casas, self.size = casas, size
        self._cache = {}
        self.num = self._mt(0.0)
        self.u = txt(unid, 15.0, WH, up=False)
        self.u._sobre = True
        del self.u._txt                                         # unidade do instrumento (entra com a caixa; não é linha)
        w = larg or (self.num.width + self.u.width + 0.55)
        self.box = RoundedRectangle(corner_radius=0.09, width=w, height=0.52).set_fill(SELO_F, 1).set_stroke(cor, 2.0).move_to(P3(x, y))
        self.add(self.box, self.num, self.u)
        self._f, self._xy = f, (x, y)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def _mt(self, v):
        """número com vírgula decimal (DecimalNumber usaria ponto)."""
        s_ = f"{v:.{self.casas}f}".replace(".", "{,}")
        if s_ not in self._cache:
            m = MathTex(s_, font_size=self.size, color=WH)
            m._sobre = True
            self._cache[s_] = m
        return self._cache[s_].copy()

    def atualiza(self):
        novo = self._mt(max(0.0, self._f()))
        novo.set_opacity(max((g.get_fill_opacity() for g in self.num.family_members_with_points()), default=1.0))
        self.num.become(novo)
        x, y = self._xy
        tot = self.num.width + 0.10 + self.u.width
        self.num.move_to(P3(x - tot / 2 + self.num.width / 2, y))
        self.u.move_to(P3(x + tot / 2 - self.u.width / 2, y - 0.01)).align_to(self.num, DOWN)
        return self


def formiga(x, y, s=1.0, cor=WH):
    """Formiga estilizada: três elipses com cor própria e contorno (abdome, tórax, cabeça), seis pernas e antenas (cor = pernas)."""
    def el(w, h, cx, cy, fill):
        return Ellipse(width=w * s, height=h * s).set_fill(fill, 1).set_stroke("#FFE9C2", 1.3).move_to(P3(x + cx * s, y + cy * s))
    ab = el(0.22, 0.15, -0.15, 0.085, "#B8692E")
    to = el(0.14, 0.11, 0.0, 0.085, "#E08A2E")
    ca = el(0.11, 0.10, 0.10, 0.10, "#F2C14E")
    pernas = VGroup()
    for dx in (-0.05, 0.0, 0.05):
        pernas.add(VMobject().set_points_as_corners([P3(x + dx * s, y + 0.07 * s), P3(x + (dx - 0.04) * s, y + 0.035 * s), P3(x + (dx - 0.06) * s, y)]).set_stroke(cor, 1.6))
        pernas.add(VMobject().set_points_as_corners([P3(x + dx * s, y + 0.07 * s), P3(x + (dx + 0.04) * s, y + 0.035 * s), P3(x + (dx + 0.06) * s, y)]).set_stroke(cor, 1.6))
    ant = VGroup(*[Line(P3(x + 0.13 * s, y + 0.14 * s), P3(x + (0.18 + 0.03 * k) * s, y + (0.23 - 0.03 * k) * s), stroke_width=1.3, color=cor) for k in (0, 1)])
    return VGroup(pernas, ab, to, ca, ant)


def diapasao(x, y, h=1.3, cor=STEEL):
    """Diapasão de aço: dois dentes paralelos, a curva do U e o cabo."""
    w = 0.30
    u = VMobject().set_points_as_corners([P3(x - w / 2, y + h * 0.55), P3(x - w / 2, y)])
    arco = Arc(radius=w / 2, start_angle=PI, angle=PI).move_arc_center_to(P3(x, y))
    u2 = VMobject().set_points_as_corners([P3(x + w / 2, y), P3(x + w / 2, y + h * 0.55)])
    corpo = VGroup(u, arco, u2).set_stroke(cor, 6)
    luz = VGroup(u.copy(), arco.copy(), u2.copy()).set_stroke("#C9D3E2", 1.2, 0.5)
    cabo = Line(P3(x, y - w / 2), P3(x, y - w / 2 - h * 0.42), stroke_width=6, color=cor)
    return VGroup(corpo, luz, cabo)


def boia(x, y, s=1.0):
    """Boia ampliada: corpo laranja-claro com faixa branca e mastro."""
    corpo = Ellipse(width=0.62 * s, height=0.34 * s).set_fill("#2A3442", 1).set_stroke(X, 2.0).move_to(P3(x, y))
    faixa = Line(P3(x - 0.28 * s, y + 0.02 * s), P3(x + 0.28 * s, y + 0.02 * s), stroke_width=2.0, color=WH).set_stroke(opacity=0.8)
    mastro = Line(P3(x, y + 0.17 * s), P3(x, y + 0.52 * s), stroke_width=2.0, color=GEO)
    luz = Dot(P3(x, y + 0.55 * s), radius=0.045 * s, color=X)
    return VGroup(corpo, faixa, mastro, luz)


def seta_dupla_h(x0, x1, y, cor=GEO, w=1.8, pt=0.13):
    xm = (x0 + x1) / 2
    return VGroup(SetaF((xm, y), (x1, y), cor, w=w, ponta=pt, larg=0.10), SetaF((xm, y), (x0, y), cor, w=w, ponta=pt, larg=0.10))


def seta_dupla_v(x, y0, y1, cor=GEO, w=1.8, pt=0.13):
    ym = (y0 + y1) / 2
    return VGroup(SetaF((x, ym), (x, y1), cor, w=w, ponta=pt, larg=0.10), SetaF((x, ym), (x, y0), cor, w=w, ponta=pt, larg=0.10))


def selo_esc91(s_, x, y, ha="left"):
    """Selo honesto GEO 14 px (≈ 12,0 pt Space Grotesk)."""
    return selo_esc(s_, x, y, ha=ha, cor=GEO, size=12.0)


def rot_txt(s_, x, y, cor=GEO, size=13.0, ha="center"):
    t = txt(s_, size, cor, up=False)
    t._coluna = False
    t.move_to(P3(x, y))
    if ha == "left":
        t.align_to(P3(x, 0), LEFT)
    elif ha == "right":
        t.align_to(P3(x, 0), RIGHT)
    return t


def curva_f(fun, xs, mapa_xy, cor, w=3.2, op=1.0):
    """Curva estática a partir de amostras xs e fun(xs) (arrays) num mapa (x, y) → tela."""
    xs = np.asarray(xs, float)
    X, Y = mapa_xy(xs, fun(xs))
    m = VMobject().set_points_as_corners([P3(a, b) for a, b in zip(X, Y)])
    m.joint_type = LineJointType.ROUND
    m._curva = True
    return m.set_stroke(cor, w, op)


class CurvaViva(VMobject):
    """Curva redesenhada a cada quadro: fun(xs, t) com t = rel(); mapa_xy(xs, ys) → (X, Y)."""

    def __init__(self, fun, xs, mapa_xy, rel, cor, w=3.0, op=1.0):
        super().__init__()
        self._f = (lambda f_: (lambda: f_))(fun)
        self._m = (lambda f_: (lambda: f_))(mapa_xy)
        self._r = (lambda f_: (lambda: f_))(rel)
        self.xs = np.asarray(xs, float)
        self.cor, self.w_, self.op = cor, w, ValueTracker(op)
        self._curva = True
        self.joint_type = LineJointType.ROUND
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        X, Y = self._m()(self.xs, self._f()(self.xs, self._r()()))
        self.set_points_as_corners([P3(a, b) for a, b in zip(X, Y)]).set_stroke(self.cor, self.w_, self.op.get_value())
        return self


# ── cartão DADOS do handoff (x −7,4…−0,5, topo em y = −2,55; altura pelas linhas; base nunca abaixo de −3,6) ──
def cartao(linhas, size=21, x0=-7.4, x1=-0.5, y1=-2.55):
    n = len(linhas)
    h = 0.66 + 0.31 * (n - 1) + 0.04
    if y1 - h < -3.58:
        y1 = -3.58 + h                                   # 3 linhas: o topo sobe (registrado no relatório)
    y0 = y1 - h
    box = RoundedRectangle(corner_radius=0.08, width=x1 - x0, height=h).set_stroke(GEO, 1.4).set_fill(PANEL, 0.85)
    box.move_to(P3((x0 + x1) / 2, (y0 + y1) / 2))
    rot_ = txt("DADOS", 12.0, DIM, up=False)
    rot_.move_to(P3(0, y1 - 0.14)).align_to(P3(x0 + 0.15, 0), LEFT)
    ls = []
    for i, s_ in enumerate(linhas):
        sz = size
        m = Lm(s_, size=sz, tsize=15.2)
        while m.width > (x1 - x0) - 0.34 and sz > 18.5:
            sz -= 0.5
            m = Lm(s_, size=sz, tsize=15.2 * sz / size)
        m._coluna = False
        poe_em(m, x0 + 0.2, y1 - 0.51 - 0.31 * i, "left")
        if m.get_right()[0] > x1 - 0.1:
            print(f"[dados] AVISO linha passa da borda ({m.get_right()[0]:.2f}): {s_[:50]!r}")
        ls.append(m)
    for m in ls:
        m._bloco = id(ls)
    g = VGroup(box, rot_, *ls)
    g.box, g.rot, g.ls = box, rot_, ls
    print(f"[dados-caixa] x {x0} … {x1} y {y0:.2f} … {y1:.2f} linhas {n}")
    return g


class Viva(VMobject):
    """Objeto redesenhado a cada quadro por f() com opacidade própria (self.op: 0 → 1 para entrar).
    Substitui always_redraw + FadeIn (o número de pontos muda e quebra a interpolação)."""

    def __init__(self, f, op=0.0):
        super().__init__()
        self._f = (lambda f_: (lambda: f_))(f)
        self.op = ValueTracker(op)
        self.add_updater(lambda m: m.refaz())
        self.refaz()

    def refaz(self):
        novo = self._f()()
        self.become(novo)
        a = self.op.get_value()
        for x in self.family_members_with_points():
            x.set_fill(opacity=x.get_fill_opacity() * a).set_stroke(opacity=x.get_stroke_opacity() * a)
        return self

    def entra(self):
        return self.op.animate.set_value(1.0)


# ── portão 13: nada do palco passa de x = 0,4 u (a coluna começa em 0,6) — só nos lotes de exercício ──
_borda0 = Base._borda


def _borda91(self):
    _borda0(self)
    if os.environ.get("SO_AUDITORIA") != "1" or not self.lote.startswith("PE") or self._aid is None:
        return
    colfam = set()
    if getattr(self, "col", None) is not None:
        for g, _, _ in self.col.itens:
            colfam |= {id(x) for x in g.get_family()}
    if not hasattr(self, "pc_viol"):
        self.pc_viol = {}
    for m in self.snap():
        if id(m) in colfam or getattr(m, "_coluna_ok", False):
            continue
        for x in m.get_family():
            if id(x) in colfam or not isinstance(x, VMobject) or not len(x.points):
                continue
            if max(x.get_fill_opacity(), x.get_stroke_opacity() if x.get_stroke_width() > 0 else 0) < 0.05:
                continue
            px_ = np.asarray(x.points)
            if px_[:, 0].min() < 0.4 and px_[:, 0].max() > 0.4 + 1e-3 and px_[:, 1].min() < 3.45:
                k = (self._aid, type(m).__name__)
                if k not in self.pc_viol:
                    self.pc_viol[k] = 1
                    print(f"[painel-coluna] {self._aid} {self.t:.2f} {type(m).__name__} {getattr(x, '_tex', getattr(x, '_txt', ''))[:30]!r} x máx {np.asarray(x.points)[:, 0].max():.2f}")
                break


Base._borda = _borda91
