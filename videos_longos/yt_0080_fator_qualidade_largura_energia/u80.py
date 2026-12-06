"""yt_0080 · utilitários dos lotes: relógio relativo, emenda sem sobreposição, curvas por cursor (t e ω),
painel ⟨P⟩(ω) com zoom (ω₀ parado em x = −4), medidor de energia, índices de glifos por peça."""
from k80 import *  # noqa: F401,F403
from k80 import _nglifos  # noqa: F401

W, W_0, DW, PMT, TE = r"\omega", r"\omega_0", r"\Delta\omega", r"\langle P\rangle", r"\tau_E"
HALF = r"\tfrac{1}{2}"
SEN = r"\,\mathrm{sen}\,"
AMB2 = "#FFD98A"      # âmbar claro (sen² no B1-2)


def I(p, *ks):
    return sum([ii(p, k) for k in ks], [])


def ntot(p):
    return sum(_nglifos(x if isinstance(x, str) else x[0], M_COL) for x in p)


class Rel:
    """τ físico = base + (tc − t0)·taxa, limitado a [0, tmax]."""

    def __init__(self, cena, taxa=1.0, tmax=math.inf):
        self.c, self.taxa, self.tmax = cena, taxa, tmax
        self.t0, self.base = None, 0.0

    def liga(self, taxa=None, de=0.0):
        if taxa is not None:
            self.taxa = taxa
        self.t0, self.base = self.c.tc(), de
        return self

    def para(self):
        self.base, self.t0 = self.tau(), None

    def tau(self):
        t = self.base + ((self.c.tc() - self.t0) * self.taxa if self.t0 is not None else 0.0)
        return min(self.tmax, max(0.0, t))

    __call__ = tau


def fecha_ancora(self, keep=(), antes=0.45, rt=0.3):
    """Emenda: no fim da âncora velha, o que sai sai INTEIRO (FadeOut 0,4 s); o que fica (keep) não pisca."""
    self._fecha(antes=antes)
    fam = {id(x) for k in keep for x in k.get_family()}
    sai_ = [m for m in self.snap() if id(m) not in fam]
    keep_ap = [a for a in self.aps if getattr(a, "_fica", False)]
    velhos = [a for a in self.aps if a.al.get_value() > 0 and a not in keep_ap]
    for m in sai_:
        for x in m.get_family():
            x.clear_updaters()
    anims = [FadeOut(m) for m in sai_] + [a.some() for a in velhos]
    if anims:
        self.play(*anims, run_time=rt)
    self.remove(*sai_)
    for a in velhos:
        a.tira()
    for k in keep:
        self.persiste(k)
    self.wait(1 / FPS)      # 1 quadro limpo depois do fade (emenda sem resíduo)


Base.fecha_ancora = fecha_ancora
_encerra0 = Base.encerra


def encerra(self, rt=0.3):
    _encerra0(self, rt=rt)
    self.wait(1 / FPS)


Base.encerra = encerra


def curva_t(fun, tau, ox, oy, sx, sy, cor, tmax, w=3.6, op=1.0, n=500, tmin=0.0):
    """Curva y = fun(t) traçada por cursor t (τ() em s físicos) de tmin a tmax."""
    return curva_cursor(fun, tau, ox, oy, sx, sy, cor, tmax, w=w, op=op, n=n, tmin=tmin)


def curva_w(fun, cur, xw, oy, sy, cor, w0_, w1_, w=3.6, op=1.0, n=700, ymax=None, xlim=None):
    """Curva y = fun(ω) traçada por cursor ω (callable → ω atual, só cresce), x de tela = xw(ω) (pode mudar com o zoom).
    xlim = (x0, x1) corta o que sai da janela do painel."""
    ws = np.linspace(w0_, w1_, n)
    ys = np.array([fun(v) for v in ws]) * sy
    if ymax is not None:
        ys = np.minimum(ys, ymax)
    m = VMobject().set_stroke(cor, w, op)
    m.joint_type = LineJointType.ROUND
    mx = {"w": -1e9}

    def up(mm):
        mx["w"] = max(mx["w"], cur())
        wl = mx["w"]
        k = int(np.searchsorted(ws, wl))
        xs = np.array([xw(v) for v in ws[:k]])
        yy = ys[:k]
        if xlim is not None and len(xs):
            ok = (xs >= xlim[0] - 1e-6) & (xs <= xlim[1] + 1e-6)
            xs, yy = xs[ok], yy[ok]
        if len(xs) < 2:
            mm.set_points_as_corners([P3(0, oy), P3(1e-4, oy)]).set_stroke(opacity=0)
            return
        mm.set_points_as_corners([P3(a, oy + b) for a, b in zip(xs, yy)]).set_stroke(cor, w, op)
    m.add_updater(up)
    up(m)
    m._wmax = mx
    return m


class PainelP:
    """Painel ⟨P⟩(ω): origem (ox, oy); ω de 0 a 2ω₀ em 6 u (ω₀ em ox + 3); zoom z ∈ [0, 1] leva a janela a
    ω₀ ± 1,5 rad/s em 6 u (1 u = 0,5 rad/s), com ω₀ parado em ox + 3."""

    def __init__(self, ox=-7.0, oy=-2.0, L_=6.0, z=0.0, h=4.0, sy=16.0):
        self.ox, self.oy, self.L, self.h, self.sy = ox, oy, L_, h, sy
        self.z = ValueTracker(z)

    def s(self):
        z = self.z.get_value()
        return (1 - z) * (3.0 / W0) + z * 2.0

    def x(self, w):
        return self.ox + 3.0 + (w - W0) * self.s()

    def eixos(self, ticks=True, roty=True):
        g = painel_eixos(self.ox, self.oy, self.L + 0.3, self.h, hneg=0.0, rot_x=W, roty=((PMT, KC),) if roty else None)
        g[-1].set_color(VEL)
        if ticks:
            g.add(self.ticks())
        return g

    def ticks(self):
        g = VGroup()
        for v, s_ in ((0.10, "0,10"), (0.20, "0,20")):
            y = self.oy + v * self.sy
            g.add(seg((self.ox - 0.07, y), (self.ox + 0.07, y), DIM, 1.5))
            g.add(ta(s_, 14.5, DIM, bold=False, minimo=17.0).move_to(P3(self.ox - 0.36, y)))
        g.add(ta("W", 14.5, DIM, bold=False, minimo=17.0).move_to(P3(self.ox - 0.36, self.oy + self.h - 0.15)))
        return g

    def marca_w0(self):
        g = VGroup(seg((self.ox + 3, self.oy - 0.07), (self.ox + 3, self.oy + 0.07), DIM, 1.6),
                   Fm([(W_0, VEL)], size=24, caneta=False).move_to(P3(self.ox + 3, self.oy - 0.32)))
        return g

    def curva(self, b, cur, cor=KC, w=3.6, op=1.0, norm=None, D_=D):
        """norm = altura do pico em u (cada curva na própria altura); senão ⟨P⟩ em W × sy."""
        if norm is None:
            f = lambda v: pm(v, b, D_)     # noqa: E731
            sy = self.sy
        else:
            f = lambda v: pm(v, b, D_) / pmax(b, D_)     # noqa: E731
            sy = norm
        return curva_w(f, cur, self.x, self.oy, sy, cor, 0.05, 2.0 * W0 + 0.6, w=w, op=op,
                       n=1600, xlim=(self.ox, self.ox + self.L))


class Medidor(VGroup):
    """Medidor de energia: contorno branco (x, y0..y0+h) e preenchimento E/Emax vivo; partes = [(f(), cor)] empilhadas."""

    def __init__(self, x, y0, h, partes, w=0.36, rot="E", op_fill=0.92):
        super().__init__()
        self.x_, self.y0, self.h, self.w_ = x, y0, h, w
        self.cont = Rectangle(width=w, height=h).set_stroke(WH, 2.0).set_fill(opacity=0).move_to(P3(x, y0 + h / 2))
        self.add(self.cont)
        self.fills = []
        self.op = ValueTracker(op_fill)
        for f, cor in partes:
            r = Rectangle(width=w - 0.08, height=0.01).set_stroke(width=0).set_fill(cor() if callable(cor) else cor, op_fill)
            r._f, r._cor = f, cor
            self.fills.append(r)
            self.add(r)
        if rot:
            self.lab = Fm([(rot, WH)], size=26, caneta=False).move_to(P3(x, y0 + h + 0.24))
            self.add(self.lab)

        def up(m):
            yy = m.y0
            for r in m.fills:
                fr = max(0.0, min(1.0, r._f()))
                hh = max(0.002, fr * (m.h - 0.06))
                r.stretch_to_fit_height(hh).move_to(P3(m.x_, yy + 0.03 + hh / 2))
                cor = r._cor() if callable(r._cor) else r._cor
                r.set_fill(cor, m.op.get_value() if fr > 0.001 else 0)
                yy += fr * (m.h - 0.06)
        self.add_updater(up)
        up(self)


def chave_h(x0, x1, y, cor, rot_=None, size=24, para_baixo=True, w=2.0, h=0.14, txt_=None, tsize=15):
    """Chave horizontal (abre para baixo) com rótulo MathTex embaixo ou texto."""
    s_ = -1 if para_baixo else 1
    xm = (x0 + x1) / 2
    g = VGroup(VMobject().set_points_as_corners([P3(x0, y - s_ * h), P3(x0, y), P3(xm - 0.07, y), P3(xm, y + s_ * h),
                                                   P3(xm + 0.07, y), P3(x1, y), P3(x1, y - s_ * h)]).set_stroke(cor, w))
    g[0].joint_type = LineJointType.ROUND
    if rot_:
        r = Fm(rot_, size=size, caneta=False).move_to(P3(xm, y + s_ * (h + 0.30)))
        g.add(r)
    if txt_:
        t = tx(txt_, xm, y + s_ * (h + 0.30), size=tsize, cor=cor)
        g.add(t)
    return g


def regua_h(x0, x1, y, cor=WH, w=2.0, pt=0.14):
    """Régua <-> horizontal."""
    return VGroup(SetaF((x0 + (x1 - x0) / 2, y), (x1, y), cor, w=w, ponta=pt, larg=0.11),
                  SetaF((x0 + (x1 - x0) / 2, y), (x0, y), cor, w=w, ponta=pt, larg=0.11))


def poligono(xs, ys, cor, op):
    return Polygon(*[P3(a, b) for a, b in zip(xs, ys)]).set_stroke(width=0).set_fill(cor, op)


def canto_lembrete(pares, size=24):
    """Lembrete pequeno guardado no canto superior direito (x até 7,4; y = 3,05)."""
    m = Fm(pares, size=size, caneta=False)
    poe_em(m, 7.4, 3.05 - 0.10, "right")
    m._coluna = False
    return m


def janela(fun, tau, ox, oy, L_, sx, sy, cor, w=3.2, op=1.0, n=320, ini=None):
    """Traço y = fun(t) numa janela que rola (t de max(0, τ − L/sx) até τ); ini() = instante a partir do qual a
    curva existe (começa a desenhar dali, mesmo eixo)."""
    m = VMobject().set_stroke(cor, w, op)
    m.joint_type = LineJointType.ROUND
    Tw = L_ / sx

    def up(mm):
        tt = tau()
        t0 = max(0.0, tt - Tw)
        a0 = max(t0, ini() if ini else 0.0)
        if tt - a0 <= 1e-3:
            mm.set_points_as_corners([P3(ox, oy), P3(ox + 1e-4, oy)]).set_stroke(cor, w, 0)
            return
        ts = np.linspace(a0, tt, n)
        mm.set_points_as_corners([P3(ox + (a - t0) * sx, oy + fun(a) * sy) for a in ts]).set_stroke(cor, w, op)
    m.add_updater(up)
    up(m)
    return m


def area_janela(fun, tau, ox, oy, L_, sx, sy, cor, op, sinal=-1, n=320):
    """Área entre o eixo e a parte de sinal `sinal` de fun numa janela que rola (mesma janela de janela())."""
    m = VMobject().set_stroke(width=0).set_fill(cor, op)
    Tw = L_ / sx

    def up(mm):
        tt = tau()
        t0 = max(0.0, tt - Tw)
        if tt - t0 <= 1e-3:
            mm.set_points_as_corners([P3(ox, oy), P3(ox + 1e-4, oy), P3(ox, oy)]).set_fill(cor, 0)
            return
        ts = np.linspace(t0, tt, n)
        ys = np.array([fun(a) for a in ts]) * sy
        ys = np.minimum(ys, 0) if sinal < 0 else np.maximum(ys, 0)
        pts = [P3(ox + (a - t0) * sx, oy + b) for a, b in zip(ts, ys)]
        pts += [P3(ox + (tt - t0) * sx, oy), P3(ox, oy)]
        mm.set_points_as_corners(pts + [pts[0]]).set_fill(cor, op)
    m.add_updater(up)
    up(m)
    return m


def varredura(cena, xw, yfun, w_a, w_b, oy, per=12.0, cor=WH, r=0.065):
    """Ponto de operação: o motor varre o ritmo devagar entre w_a e w_b (vai e volta, período per s) e o ponto
    anda sobre a curva já desenhada, com o tracejado até o eixo. Movimento da física (o ritmo do motor), sem efeito."""
    t0 = cena.tc()
    wm, wa = (w_a + w_b) / 2, (w_b - w_a) / 2

    def w_():
        return wm - wa * math.cos(2 * math.pi * (cena.tc() - t0) / per)
    d = Dot(radius=r, color=cor).set_z_index(6)
    ln = Line(P3(0, oy), P3(0, oy + 0.1), stroke_width=1.4, color=cor).set_stroke(opacity=0.55)

    def up_d(m):
        v = w_()
        m.move_to(P3(xw(v), yfun(v)))

    def up_l(m):
        v = w_()
        m.put_start_and_end_on(P3(xw(v), oy), P3(xw(v), max(oy + 0.02, yfun(v) - r)))
    d.add_updater(up_d)
    ln.add_updater(up_l)
    up_d(d)
    up_l(ln)
    return VGroup(ln, d)
