"""yt_0081 · utilitários dos lotes (portados do yt_0080): relógio relativo, laço, emenda sem sobreposição, curvas por cursor, medidor."""
from k81 import *  # noqa: F401,F403
from k81 import _nglifos  # noqa: F401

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


def fecha_ancora(self, keep=(), antes=0.45, rt=0.4):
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
    m._curva = True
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
    m._curva = True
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


# ═══════════════════════════════ yt_0081 · laço, cursor, painel ═══════════════════════════════
class Laco:
    """Relógio físico em laço: τ anda de 0 a T (taxa = s físicos por s de vídeo), segura `pausa` s no fim e recomeça.
    .mono() = tempo monotônico limitado a T (para a curva, que nunca apaga); .tau() = tempo do corpo (repete).
    Antes de ligar, τ = 0 (corpo parado na largada)."""

    def __init__(self, cena, T, taxa=1.0, pausa=1.2, repete=True):
        self.c, self.T, self.taxa, self.pausa, self.repete = cena, T, taxa, pausa, repete
        self.t0 = None

    def liga(self, taxa=None):
        if taxa is not None:
            self.taxa = taxa
        self.t0 = self.c.tc()
        return self

    def _el(self):
        return 0.0 if self.t0 is None else (self.c.tc() - self.t0) * self.taxa

    def mono(self):
        return min(self.T, self._el())

    def voltas(self):
        if self.t0 is None:
            return 0
        P = self.T + self.pausa * self.taxa
        return int(self._el() // P)

    def tau(self):
        e = self._el()
        if not self.repete or e <= self.T:
            return min(self.T, e)
        P = self.T + self.pausa * self.taxa
        r = e % P
        return min(self.T, r)

    __call__ = tau


def ponto_cursor(fun, tau, ox, oy, sx, sy, cor=WH, r=0.07, linha=True, h=(None, None)):
    """Ponto que anda sobre a curva no tempo τ() (cursor vertical GEO fino opcional de h[0] a h[1])."""
    d = Dot(radius=r, color=cor).set_z_index(6)
    d.add_updater(lambda m: m.move_to(P3(ox + tau() * sx, oy + fun(tau()) * sy)))
    g = VGroup()
    if linha:
        y0 = oy - 0.0 if h[0] is None else h[0]
        y1 = oy + 1.0 if h[1] is None else h[1]
        ln = Line(P3(ox, y0), P3(ox, y1), stroke_width=1.3, color=GEO).set_stroke(opacity=0.6)
        ln.add_updater(lambda m: m.put_start_and_end_on(P3(ox + tau() * sx, y0), P3(ox + tau() * sx + 1e-4, y1)))
        g.add(ln)
    g.add(d)
    for x in g:
        for u in x.updaters:
            u(x)
    return g


def curva_x(fun, x0, x1, ox, oy, sx, sy, cor, w=3.2, op=1.0, n=600, cut=None):
    """Curva estática y = fun(x) de x0 a x1 (em unidades da grandeza), para nascer com Create da esquerda para a direita."""
    xs = np.linspace(x0, x1, n)
    ys = np.array([fun(v) for v in xs]) * sy
    if cut is not None:
        ys = np.minimum(ys, cut)
    m = VMobject().set_points_as_corners([P3(ox + a * sx, oy + b) for a, b in zip(xs, ys)])
    m.joint_type = LineJointType.ROUND
    m._curva = True
    return m.set_stroke(cor, w, op)


def tracej_curva(fun, x0, x1, ox, oy, sx, sy, cor, w=2.0, op=0.9, n=400, passo=0.11):
    xs = np.linspace(x0, x1, n)
    return pct(ox + xs * sx, oy + np.array([fun(v) for v in xs]) * sy, cor, w=w, op=op, passo=passo)


def marca_pt(x, y, pares, cor=X, dx=0.12, dy=0.16, size=22, ha="left"):
    """Ponto + rótulo MathTex (marca de valor sobre a curva)."""
    d = Dot(P3(x, y), radius=0.065, color=cor)
    r = Lm(pares, size=size) if isinstance(pares, str) else Fm(pares, size=size, caneta=False)
    r._coluna = False
    poe_em(r, x + dx, y + dy, ha)
    return VGroup(d, r)


def eixos81(ox, oy, L_, h, hneg=0.0, rx="t", ry="«X|x»", cor=DIM):
    """Eixos de painel (setas nas duas pontas positivas, rótulos MathTex da marcação), sem grade própria."""
    g = VGroup(
        seg((ox, oy), (ox + L_, oy), cor, 2.0),
        SetaF((ox + L_ - 0.05, oy), (ox + L_ + 0.22, oy), cor, w=2.0, ponta=0.16, larg=0.13),
        seg((ox, oy - hneg), (ox, oy + h), cor, 2.0),
        SetaF((ox, oy + h - 0.05), (ox, oy + h + 0.2), cor, w=2.0, ponta=0.16, larg=0.13),
    )
    for s_ in g[1], g[3]:
        s_._eixo = True
    print(f"[origem] {ORIG_AID[0]} {ox:g} {oy:g}")
    if ry:
        r = Lm(ry, size=24)
        r._coluna = False
        poe_em(r, ox + 0.16, oy + h + 0.12, "left")
        g.add(r)
    if rx:
        r = Lm(rx, size=24)
        r._coluna = False
        r.move_to(P3(ox + L_ + 0.45, oy))
        g.add(r)
    return g


def rotm(s_, x, y, size=22, ha="left"):
    r = Lm(s_, size=size, tsize=15.6)
    r._coluna = False
    return poe_em(r, x, y, ha)


def seta_cor(x, y, dx, dy, cor, w=3.2, ponta=0.18, larg=0.15):
    return SetaF((x, y), (x + dx, y + dy), cor, w=w, ponta=ponta, larg=larg)


def selo_lento(x, y, s_="CÂMERA LENTA", cor=GEO, size=13.0):
    t = txt(s_, size, cor, up=False)
    t.move_to(P3(x, y))
    t._coluna = False
    return t


def GrowArrow_(s):
    """Seta SetaF crescendo da base (sem preview do destino)."""
    return GrowFromPoint(s, P3(*s.haste.points[0][:2]))


def _ocupa(self, *anims, maxrt=4.0, minrt=0.6, folga=0.4):
    """Toca a entrada do palco ocupando a espera até o próximo gatilho (no máximo maxrt s): a tela não fica parada."""
    rt = max(minrt, min(maxrt, self.tb() - self.t - folga))
    self.play(*anims, run_time=rt)


Base.ocupa = _ocupa


def legenda(x, y, itens, dy=0.45, size=20):
    """Legenda de curvas: coluna de traços curtos coloridos + texto (marcação) num canto livre do painel.
    itens = [(cor, tracejado?, texto)]."""
    g = VGroup()
    for i, (c, tr_, t_) in enumerate(itens):
        yy = y - dy * i
        ln = tracejado((x, yy), (x + 0.4, yy), c, 2.6, 0.95, dash=0.07) if tr_ else seg((x, yy), (x + 0.4, yy), c, 2.8)
        r = rotm(t_, x + 0.55, yy - 0.01, size=size)
        r._sem_riscado = False
        g.add(ln, r)
    return g


def marcas_eixo(oy, xs, labs, yl, size=19, h=0.08):
    """Marcas no eixo (y = oy) e rótulos numa linha abaixo (y = yl); pontilhado GEO fino quando a distância passa de 0,8 u."""
    g = VGroup()
    for x, l in zip(xs, labs):
        g.add(seg((x, oy - h), (x, oy + h), DIM, 1.5))
        g.add(rotm(l, x, yl, size=size, ha="center"))
        if abs(yl - oy) > 0.8:
            y0_, y1_ = (oy - h, yl + 0.25) if yl < oy else (oy + h, yl - 0.25)
            g.add(tracejado((x, y0_), (x, y1_), DIM, 0.9, 0.45, dash=0.05))
    return g


def selo_padrao(s_, x=-2.5, y=3.25, cor=GEO):
    """Selo de câmera lenta/escala em (−2,5; 3,25), GEO 13 px (v2)."""
    return selo_lento(x, y, s_, cor=cor)
