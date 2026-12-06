"""yt_0087 · aparato do vídeo: corda de contas viva (vista de cima, mesa lisa), pulso triangular do gancho com quinas
arredondadas pela janela TRIANGULAR de 10 cm (y e y'' analíticos), senoide que nasce da mão (relógio desde t = −0,5 s),
pulso suave, D'Alembert, relógio físico com congelamento, painéis com cursor, cartão / mini-cartão ENSINO MÉDIO."""
from p87b import *  # noqa: F401,F403
from k87 import _nglifos, _base_y, _casa, _Caneta  # noqa: F401

CONTA = "#2A3442"
PEG = "#13303C"
X1C, X2C = "#F2A65E", "#B8692E"
PT = r"\partial"
VX = "#9C8CFF"

TITULOS = {
    "H1": "QUEM ACELERA NUMA ONDA?", "A1": "UMA FORMA QUE ANDA", "R1": "AS DUAS FÓRMULAS PRONTAS",
    "B1-1": "A ONDA É UM TERRENO", "B1-2": "DUAS DERIVADAS PARCIAIS", "B1-3": "ACELERAÇÃO E CURVATURA",
    "B2-1": "A MÃO DESENHA UMA SENOIDE", "B2-2": "COMPRIMENTO DE ONDA E PERÍODO",
    "B2-3": "QUEM ESCOLHE O QUÊ: FONTE × MEIO", "B2-4": "A FASE", "B2-5": "EXEMPLO: O VARAL",
    "B3-1": "UM PEDAÇO DE CORDA", "B3-2": "A FORÇA VERTICAL", "B3-3": "NASCE A EQUAÇÃO DE ONDA",
    "B3-4": "QUEM ACELERA É QUEM ESTÁ NA CURVA", "B3-5": "A MESMA EQUAÇÃO, CONTA POR CONTA",
    "B4-1": "QUALQUER FORMA QUE ANDA?", "B4-2": "A VELOCIDADE SAI DA EQUAÇÃO",
    "B4-3": "A SENOIDE: CADA CONTA FAZ UM MHS", "B4-4": "EXEMPLO: O SINAL NO POÇO DA MINA",
    "B5-1": "A CORDA SOLTA SE DIVIDE EM DOIS", "S1": "SÍNTESE",
}

# ── bancada (congelada, §3) ──
FT1, MU1 = 2.0, 2.0
V1 = math.sqrt(FT1 / MU1)              # 1,0 m/s
F1, A1 = 0.50, 0.050
W1 = 2 * math.pi * F1                  # π rad/s
K1 = W1 / V1                           # π rad/m
T1 = 1 / F1                            # 2,0 s
LAM1 = V1 / F1                         # 2,0 m
SY = 15.0                              # u por metro de deslocamento (palco padrão, gancho, B3-4, B5-1)

# ── peças coloridas ──
y_, A_, f_, g_, y0_ = ("y", X), ("A", X), ("f", X), ("g", X), ("y_0", X)
v_, om_, fv_, T_ = ("v", VEL), (r"\omega", VEL), ("f", VEL), ("T", VEL)
ac_ = ("a_y", ACC)
FT_, Fy_, Fx_ = ("F_T", FC), ("F_y", FC), ("F_x", FC)
mu_, dm_ = (r"\mu", MAS), (r"\Delta m", MAS)
la_, k_ = (r"\lambda", LIM), ("k", LIM)
ph_, ph0_, th_ = (r"\varphi", ANG), (r"\varphi_0", ANG), (r"\theta", ANG)
dx_ = (r"\Delta x", GEO)
DYDT = (PT + r" y/" + PT + r" t", VEL)
D2YDT2 = (PT + r"^2 y/" + PT + r" t^2", ACC)


def dx1(sfx=""):
    """∂y/∂x com y laranja e o resto branco (sufixo branco opcional)."""
    out = [(PT, WH), y_, ("/" + PT + " x" + sfx, WH)]
    return out


def dx2(sfx=""):
    return [(PT + "^2", WH), y_, ("/" + PT + " x^2" + sfx, WH)]


EQ = [D2YDT2, ("=", WH), ("(", WH), FT_, ("/", WH), mu_, (r")\,", WH)] + dx2()


def ss(u):
    u = np.clip(np.asarray(u, float), 0.0, 1.0)
    return u * u * (3 - 2 * u)


# ═══════════════ pulso do gancho: triângulo (6,0 cm, meia-base 0,30 m) * janela triangular de base 0,10 m ═══════════════
HQ, BQ, WQ = 0.060, 0.30, 0.050        # altura, meia-base, meia-largura da janela
SQ = HQ / BQ                           # inclinação das rampas: 0,20


def _G(s, h=WQ):
    """Rampa max(0, s) convoluída com a janela triangular (meia-largura h, área 1): cúbica por partes, exata."""
    s = np.asarray(s, float)
    out = np.where(s >= h, s, 0.0)
    m1 = (s > -h) & (s <= 0)
    m2 = (s > 0) & (s < h)
    out = np.where(m1, (s + h) ** 3 / (6 * h * h), out)
    out = np.where(m2, s + (h - s) ** 3 / (6 * h * h), out)
    return out


def _Gp(s, h=WQ):
    s = np.asarray(s, float)
    out = np.where(s >= h, 1.0, 0.0)
    out = np.where((s > -h) & (s <= 0), (s + h) ** 2 / (2 * h * h), out)
    out = np.where((s > 0) & (s < h), 1 - (h - s) ** 2 / (2 * h * h), out)
    return out


def _w(s, h=WQ):
    s = np.asarray(s, float)
    return np.clip(1 - np.abs(s) / h, 0.0, None) / h


def tri(s):
    """Deslocamento (m) do pulso do gancho centrado em s = 0."""
    return SQ * (_G(s + BQ) - 2 * _G(s) + _G(s - BQ))


def tri_p(s):
    return SQ * (_Gp(s + BQ) - 2 * _Gp(s) + _Gp(s - BQ))


def tri_pp(s):
    """Curvatura exata (m⁻¹): −8,0 no bico, +4,0 em cada quina da base, 0 nas rampas."""
    return SQ * (_w(s + BQ) - 2 * _w(s) + _w(s - BQ))


def lomb(s, larg=0.35, A=0.05):
    s = np.asarray(s, float)
    return A * np.exp(-(s / larg) ** 2)


def lomb_pp(s, larg=0.35, A=0.05):
    s = np.asarray(s, float)
    return A * np.exp(-(s / larg) ** 2) * (4 * s * s / larg ** 4 - 2 / larg ** 2)


def seno_mao(xs, t, A=A1, k=K1, w=W1, v=V1, t_ini=-0.5):
    """Senoide que nasce da mão: a mão bate desde t_ini (sai do meio subindo); frente em x = v(t − t_ini) com y = 0."""
    xs = np.asarray(xs, float)
    y = A * np.cos(k * xs - w * t)
    return np.where(xs <= v * (t - t_ini), y, 0.0)


def dal(xs, t, v=V1):
    xs = np.asarray(xs, float)
    return 0.5 * (tri(xs - v * t) + tri(xs + v * t))


# ═══════════════ relógio físico ═══════════════
class Relogio:
    """t físico = base + (tc − t0)·taxa; para() congela."""

    def __init__(self, cena, t=0.0):
        self.c, self.base, self.t0, self.taxa = cena, t, None, 1.0

    def __call__(self):
        return self.base + ((self.c.tc() - self.t0) * self.taxa if self.t0 is not None else 0.0)

    def liga(self, de=None):
        if de is not None:
            self.base = de
        self.t0 = self.c.tc()
        return self

    def para(self, em=None):
        self.base = self() if em is None else em
        self.t0 = None
        return self

    @property
    def parado(self):
        return self.t0 is None


# ═══════════════ corda de contas (vista de cima) ═══════════════
def leg(s, x, y, ha="left", op=0.85):
    t = txt(s, 12.0, GEO, op=op, bold=False, up=False)
    poe_em(t, x, y, ha)
    t._mini_cartao = True
    t._coluna = False
    t._legenda = True
    return t


def mao_box(x, y):
    """Mão estilizada: caixinha arredondada GEO com dois dedos e o cabo que pega a corda."""
    box = RoundedRectangle(corner_radius=0.11, width=0.44, height=0.44).set_fill(PEG, 1).set_stroke(GEO, 1.8)
    box.move_to(P3(x - 0.36, y))
    ded = VGroup(*[Line(P3(x - 0.50, y + dy), P3(x - 0.24, y + dy), stroke_width=1.2, color=GEO).set_stroke(opacity=0.55)
                   for dy in (0.07, -0.07)])
    cabo = Line(P3(x - 0.14, y), P3(x, y), stroke_width=1.8, color=GEO)
    return VGroup(box, ded, cabo)


class Corda(VGroup):
    """Corda de contas viva. yfun(xs_m, t) → deslocamento (m); rel() → t físico. Posição na tela:
    X(xm) = xa + sx·(xm − m0); Y(y) = yc + sy·y. Contas a cada 'passo' (m) de m0 a m1; fio contínuo pela fórmula;
    linha de repouso tracejada branca 30 %. acel = (afun(xs, t) m/s², u por m/s²): setas verdes que saem do centro."""

    def __init__(self, cena, yfun, rel, m0=0.0, m1=4.0, xa=-7.0, sx=1.5, yc=1.5, sy=SY, passo=1 / 6, r=0.085,
                 mao=True, nome="", n_fio=700, wfio=2.3, acel=None, mao_y=None, borda=MAS):
        super().__init__()
        self._c = (lambda c_: (lambda: c_))(cena)
        self._yf = (lambda f_: (lambda: f_))(yfun)
        self._rel = (lambda f_: (lambda: f_))(rel)
        self.m0, self.m1, self.xa, self.sx, self.yc, self.sy, self.r, self.nome = m0, m1, xa, sx, yc, sy, r, nome
        n = int(round((m1 - m0) / passo))
        self.xc = m0 + passo * np.arange(n + 1)
        self.xf = np.linspace(m0, m1, n_fio)
        self.al = ValueTracker(1.0)        # opacidade geral
        self.aa = ValueTracker(0.0)        # crescimento das setas de aceleração (0 → 1)
        self.cf = ValueTracker(1.0)        # fração do fio/contas nascida (da mão para a direita)
        self.mao_y = mao_y                 # None: a mão segue y(m0); callable → y da mão (m) e x da mão (m)
        self.rep = tracejado((self.X(m0), yc), (self.X(m1), yc), WH, 1.0, 0.30, dash=0.12)
        self.fio = VMobject().set_stroke(STEEL, wfio)
        self.fio.joint_type = LineJointType.ROUND
        self.contas = VGroup(*[Circle(radius=r).set_fill(CONTA, 1).set_stroke(borda, 1.4) for _ in self.xc])
        self.brilhos = VGroup(*[Arc(radius=r * 0.62, start_angle=1.9, angle=1.0).set_stroke("#AEBBD0", 1.0, 0.5) for _ in self.xc])
        self.mao = mao_box(self.X(m0), yc) if mao else VGroup()
        self.acel = acel
        self.setas = VGroup(*[SetaF((0, 0), (0, 1e-4), ACC, w=2.2, ponta=0.15, larg=0.13) for _ in self.xc]) if acel else VGroup()
        self.aneis = {}
        self.add(self.rep, self.fio, self.contas, self.brilhos, self.setas, self.mao)
        self._mao0 = self.mao.get_center().copy() if mao else None
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    @property
    def rel(self):
        return self._rel()

    def X(self, xm):
        return self.xa + self.sx * (np.asarray(xm, float) - self.m0)

    def Y(self, ym):
        return self.yc + self.sy * np.asarray(ym, float)

    def ys(self, xs, t=None):
        return self._yf()(np.asarray(xs, float), self.rel() if t is None else t)

    def pt(self, xm, t=None):
        return P3(float(self.X(xm)), float(self.Y(self.ys(np.array([xm]), t)[0])))

    def anel(self, xm, cor=ANG, w=2.4):
        """Anel numa conta (mobject próprio, segue a conta; sai inteiro nas emendas)."""
        i = int(np.argmin(np.abs(self.xc - xm)))
        xr = float(self.xc[i])
        c = Circle(radius=self.r + 0.085).set_stroke(cor, w).set_fill(opacity=0)
        c._anel = True
        cd = self

        def up(m):
            m.move_to(cd.pt(xr))
        c.add_updater(up)
        up(c)
        return c

    def atualiza(self):
        a = self.al.get_value()
        t = self.rel()
        yf = self.Y(self.ys(self.xf, t))
        xf = self.X(self.xf)
        cf = self.cf.get_value()
        k = max(2, int(round(len(self.xf) * cf)))
        if k >= 2 and cf > 0.002:
            self.fio.set_points_as_corners([P3(x, y) for x, y in zip(xf[:k], yf[:k])])
            self.fio.set_stroke(STEEL, opacity=a)
        else:
            self.fio.set_points_as_corners([P3(xf[0], yf[0]), P3(xf[0] + 1e-4, yf[0])]).set_stroke(opacity=0)
        yv = self.ys(self.xc, t)
        yc = self.Y(yv)
        xc = self.X(self.xc)
        nvis = cf * (len(self.xc) - 1) + 0.5
        av = self.acel[0](self.xc, t) if self.acel else None
        for i, (c, br) in enumerate(zip(self.contas, self.brilhos)):
            vis = a * float(min(1.0, max(0.0, nvis - i + 0.5)))
            c.move_to(P3(xc[i], yc[i]))
            c.set_fill(CONTA, vis).set_stroke(opacity=vis)
            br.move_arc_center_to(P3(xc[i], yc[i]))
            br.set_stroke(opacity=0.5 * vis)
            if self.acel:
                s_ = self.setas[i]
                L_ = self.acel[1] * float(av[i]) * self.aa.get_value()
                if abs(float(av[i])) > 0.3 and abs(L_) > 0.02 and vis > 0.01:
                    s_.poe((xc[i], yc[i]), (xc[i], yc[i] + L_))
                    s_.set_opacity(vis)
                else:
                    s_.poe((xc[i], yc[i]), (xc[i], yc[i]))
                    s_.set_opacity(0)
        nas = float(min(1.0, 3 * cf))
        self.rep.set_stroke(opacity=0.30 * a * nas)
        if len(self.mao):
            a = a * nas
            if self.mao_y is None:
                xm_, ym_ = self.m0, float(yv[0])
            else:
                xm_, ym_ = self.mao_y(t)
            alvo = P3(float(self.X(xm_)) - 0.31, float(self.Y(ym_)))
            self.mao.shift(alvo - self.mao.get_center())
            self.mao.set_opacity(a)
            self.mao[0].set_fill(PEG, a)
            self.mao[1].set_stroke(opacity=0.55 * a)
        c_ = self._c()
        if self.nome and c_ is not None and getattr(c_, "_em_play", False):
            q = int(round(c_.tc() * FPS))
            if not c_.log_din or c_.log_din[-1][1] != q or c_.log_din[-1][2] != self.nome:
                c_.log_din.append((c_.lote, q, self.nome, r4(t, 5), [r4(v, 6) for v in yv], [r4(p, 4) for p in yc],
                                   [r4(p, 4) for p in xc], (None if not self.acel else [r4(v, 4) for v in av])))
        return self


def nasce_corda(cd):
    """A corda nasce da mão para a direita (fio e contas), sem nada pronto no 1º quadro."""
    cd.cf.set_value(0.0)
    cd.atualiza()
    return [cd.cf.animate(rate_func=linear).set_value(1.0)]


# ═══════════════ painéis com cursor ═══════════════
class Painel(VGroup):
    """Painel sobre a retícula: origem (ox, oy), largura w, altura h (para cima) e hneg (para baixo); eixos DIM,
    marcas [(u, texto)], rótulos, título pequeno acima. curva(fun, tau, sy, tmax): nasce com o cursor."""

    def __init__(self, ox, oy, w, h, hneg=None, rot_x="t", roty=(y_,), marcas=(), titulo=None, tit_x=None,
                 marcas_y=()):
        super().__init__()
        self.ox, self.oy, self.w, self.h = ox, oy, w, h
        hn = h if hneg is None else hneg
        ax = VGroup(seg((ox, oy), (ox + w, oy), DIM, 2.0),
                    SetaF((ox + w - 0.05, oy), (ox + w + 0.2, oy), DIM, w=2.0, ponta=0.15, larg=0.12),
                    seg((ox, oy - hn), (ox, oy + h), DIM, 2.0))
        for x in ax.get_family():
            x._eixo = True
        self.eixos = ax
        self.rots = VGroup()
        if rot_x:
            rx = Fm([(rot_x, WH)], size=24, caneta=False)
            rx.move_to(P3(ox + w + 0.42, oy))
            rx._coluna = False
            self.rots.add(rx)
        if roty:
            ry = Fm(list(roty), size=24, caneta=False)
            poe_em(ry, ox + 0.12, oy + h + 0.10, "left")
            ry._coluna = False
            self.rots.add(ry)
        mk = VGroup()
        for u, s_ in marcas:
            xx = ox + u
            mk.add(seg((xx, oy - 0.06), (xx, oy + 0.06), DIM, 1.5))
            t = ta(s_, 14, DIM, bold=False, minimo=17.0).move_to(P3(xx, oy - 0.28))
            t._coluna = False
            mk.add(t)
        for u, s_ in marcas_y:
            yy = oy + u
            mk.add(seg((ox - 0.06, yy), (ox + 0.06, yy), DIM, 1.5))
            t = ta(s_, 14, WH, bold=False, minimo=17.0)
            poe_em(t, ox - 0.12, yy - 0.07, "right")
            t._coluna = False
            mk.add(t)
        self.marcas = mk
        self.tit = VGroup()
        if titulo:
            tt = txt(titulo, 12.6, GEO, up=False)
            poe_em(tt, ox + (0.9 if tit_x is None else tit_x), oy + h + 0.22, "left")
            tt._coluna = False
            tt._mini_cartao = True
            self.tit.add(tt)
        self.add(self.eixos, self.rots, self.marcas, self.tit)

    def curva(self, fun, tau, sx, sy, tmax, cor=X, w=3.0, tmin=0.0, n=360):
        return curva_cursor(fun, tau, self.ox, self.oy, sx, sy, cor, tmax, w=w, n=n, tmin=tmin)

    def cursor(self, tau, sx, tmax, tmin=0.0, cor=VEL):
        ln = Line(P3(self.ox, self.oy - 0.04), P3(self.ox, self.oy + self.h), stroke_width=1.4, color=cor).set_stroke(opacity=0.0)

        def up(m):
            tt = tau()
            x = self.ox + min(tmax, max(tmin, tt)) * sx
            m.put_start_and_end_on(P3(x, self.oy - self.h), P3(x, self.oy + self.h))
            m.set_stroke(cor, 1.4, 0.55 if tmin + 1e-3 < tt < tmax - 1e-3 else 0.0)
        ln.add_updater(up)
        up(ln)
        return ln


def entra_painel(p, ritmo=0.45):
    return [*E(p.eixos, ritmo=ritmo), *E(p.marcas, ritmo=ritmo), *E(p.rots, ritmo=ritmo), *E(p.tit, ritmo=ritmo)]


# ═══════════════ cartão e mini-cartão ENSINO MÉDIO ═══════════════
def linhas_card(size):
    return [Fm([v_, "=", la_, r"\,", fv_], size=size, caneta=False),
            Fm([v_, "=", RZ([FT_, "/", mu_], size=size)], size=size, caneta=False)]


def cartao(cx, cy, w, h, size, tsize, oks=(), novos=(), z=25):
    """Cartão ENSINO MÉDIO centrado em (cx, cy): título GEO e as duas fórmulas. Devolve (grupo, checks novos)."""
    box = RoundedRectangle(corner_radius=0.10 * h / 1.9 + 0.04, width=w, height=h).set_stroke(GEO, 1.8).set_fill(CARD, 0.96)
    box.move_to(P3(cx, cy))
    x0, y0 = cx - w / 2, cy + h / 2
    tit = txt("ENSINO MÉDIO", tsize, GEO, up=False)
    poe_em(tit, x0 + 0.10 * w, y0 - 0.17 * h - 0.04, "left")
    tit._mini_cartao = True
    tit._coluna = False
    ls = linhas_card(size)
    g = VGroup(box, tit)
    ys = [y0 - 0.47 * h, y0 - 0.80 * h]
    chks, nov = VGroup(), VGroup()
    for i, (l_, yy) in enumerate(zip(ls, ys)):
        poe_em(l_, x0 + 0.12 * w, yy - 0.06 * h / 1.0, "left")
        for x in l_.get_family():
            x._mini_cartao = True
            x._coluna = False
        g.add(l_)
        s_ = 0.11 + 0.05 * h
        if i in oks:
            chks.add(check_vec(x0 + w + (0.17 if w < 2 else -0.12 * w), yy, s=s_, cor=TURQ, w=3.0))
        if i in novos:
            c_ = check_vec(x0 + w + (0.17 if w < 2 else -0.12 * w), yy, s=s_, cor=TURQ, w=3.2)
            c_.set_z_index(z + 1)
            nov.add(c_)
    g.add(chks)
    g.set_z_index(z)
    for m in (tit, *ls, chks):
        m.set_z_index(z + 2)
    return g, nov


def card_grande():
    return cartao(3.5, 0.5, 3.6, 2.1, 36, 15.0)


def card_mini(oks=(), novos=()):
    w, h = 1.65, 1.02
    return cartao(5.6 + w / 2, -2.55 - h / 2, w, h, 19, 12.0, oks=oks, novos=novos)


# ═══════════════ pequenos desenhos ═══════════════
def topo_txt(s, size=24, y=3.05, x=0.0):
    t = ta(s, size, WH)
    t.move_to(P3(x, y))
    t._coluna = False
    return t


def seta_v(x, y, dx, cor=VEL, w=2.2):
    return SetaF((x, y), (x + dx, y), cor, w=w, ponta=0.17, larg=0.14)


def rot_m(pares, x, y, size=22, ha="left"):
    r = poe_em(Fm(pares, size=size, caneta=False), x, y, ha)
    r._coluna = False
    return r


# ═══════════════ cena com relógio físico ═══════════════
class C87P(C87):
    def tq(self, i=None):
        return round(self.tb(i) * FPS) / FPS

    def congela(self, rel, em=None):
        a = rel()
        rel.para(em=em)
        print(f"[congela] {self.lote} {self._aid} {self.t:.2f} t={rel():.3f} (pedido {a:.3f})")

    def solta(self, rel):
        rel.liga()
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} relógio volta a andar em t={rel():.3f}")

    def titulo_e(self, s, *ms, ritmo=None, reserva=0.15, extra=()):
        """Título do canto junto com a 1ª linha (gatilho no 1º quadro da âncora)."""
        novo = self._canto(txt(s, 20.5, color=WH, bold=True), 3.75)
        cn = caneta(pend_txt(novo), ritmo=0.18)
        tot_m = sum(caneta(m).tot for m in ms)
        for m in ms:
            m._em_caneta = False
        if ritmo is None:
            folga = self.tb() - self.t - reserva
            ritmo = min(2.4, max(0.35, folga / max(tot_m, 1e-3)))
        an = [caneta(m, ritmo=ritmo) for m in ms]
        tot = max([cn.tot] + [a.tot for a in an])
        cn.tot = max(cn.tot, tot)
        anims = [cn, *an, *extra]
        if self.h2 is not None:
            anims.append(FadeOut(self.h2, rate_func=lambda a: min(1.0, 5 * a)))
        self.play(*anims, run_time=tot)
        if self.h2 is not None:
            self.remove(self.h2)
        self.h2 = novo
        for m in ms:
            self._reg_pena(m)
        print(f"[canto] {self.lote} {self._aid} {self.t:.2f} {s}")

    def linha_b(self, *ms, reserva=0.15, rmax=2.4, extra=(), voos=None):
        """Espera o gatilho e escreve as linhas (sublinhas do mesmo gatilho em sequência) ocupando a folga."""
        self.b()
        if voos:
            for m, srcs in zip(ms, voos):
                if srcs:
                    self.voaA(m, srcs)
                else:
                    self.escs(m, reserva=reserva, rmax=rmax)
            return
        self.escs(*ms, reserva=reserva, rmax=rmax)

    def marca_fim(self, nome, antes=0.9):
        self.ate_t(self.alvo / FPS - antes)
        self.marca(nome)


# ═══════════════ v3 · terreno em CASCATA (planta oblíqua no Manim, sem Three.js) ═══════════════
CX0, CY0, CUX, CKX, CKY, CSY = -7.0, -2.5, 1.25, 0.25, 0.375, 7.0
CASC_FILL = "#0B2733"


def cproj(x, t, y=0.0):
    """X = −7,0 + 1,25 x + 0,5 t ; Y = −2,5 + 0,75 t + 7 y (x em m, t em s, y em m)."""
    x, t, y = np.asarray(x, float), np.asarray(t, float), np.asarray(y, float)
    return CX0 + CUX * x + 2 * CKX * t, CY0 + 2 * CKY * t + CSY * y


def f_pulso(x, t):
    return 0.08 * np.exp(-(((np.asarray(x, float) - 0.5 - t) / 0.3) ** 2))


def f_seno(x, t):
    return A1 * np.cos(K1 * np.asarray(x, float) - W1 * t)


class Cascata:
    """Cinco fotos da corda (t = 0…4 s), de trás para a frente (oclusão por preenchimento opaco #0B2733), eixos x e t
    sobre a retícula. Cada foto: curva GEO de 1,3 px, preenchimento até 0,75 u abaixo do seu eixo (a da frente, 0,12 u)."""

    def __init__(self, fun, n=400):
        self.fun = fun
        self.xg = np.linspace(0, 4, n)
        self.fotos = {}
        for t in range(5):
            self.fotos[t] = self._foto(t)

    def _foto(self, t):
        X_, Y_ = cproj(self.xg, t, self.fun(self.xg, t))
        base = CY0 + 2 * CKY * t
        z0 = 10 + (4 - t) * 3
        pts = [P3(a, b) for a, b in zip(X_, Y_)]
        fill = VMobject().set_points_as_corners(pts + [P3(X_[-1], base - (0.12 if t == 0 else 0.75)), P3(X_[0], base - (0.12 if t == 0 else 0.75))])
        fill.set_fill(CASC_FILL, 1).set_stroke(width=0).set_z_index(z0)
        curva = VMobject().set_points_as_corners(pts).set_stroke(GEO, 1.5, 0.95).set_z_index(z0 + 1)
        curva.joint_type = LineJointType.ROUND
        linha = Line(P3(X_[0], base), P3(X_[-1], base), stroke_width=0.8, color=DIM).set_stroke(opacity=0.35).set_z_index(z0 + 0.5)
        g = VGroup(fill, linha, curva)
        g._t = t
        return g

    def nasce(self, t, rt=0.7):
        f = self.fotos[t]
        return [FadeIn(f[0], run_time=rt), FadeIn(f[1], run_time=rt), Create(f[2], run_time=rt)]

    def todas(self):
        return VGroup(*[self.fotos[t] for t in range(5)])

    def realce(self, t, cor=X1C, w=3.6):
        X_, Y_ = cproj(self.xg, t, self.fun(self.xg, t))
        m = VMobject().set_points_as_corners([P3(a, b) for a, b in zip(X_, Y_)]).set_stroke(cor, w)
        m.joint_type = LineJointType.ROUND
        m.set_z_index(10 + (4 - t) * 3 + 2)
        return m

    def corte_x(self, x0, cor=VEL, w=3.0, n=240):
        tf = np.linspace(0, 4, n)
        X_, Y_ = cproj(x0, tf, self.fun(x0, tf))
        m = VMobject().set_points_as_corners([P3(a, b) for a, b in zip(X_, Y_)]).set_stroke(cor, w)
        m.joint_type = LineJointType.ROUND
        m.set_z_index(40)
        pts = VGroup(*[Dot(P3(*[float(v) for v in cproj(x0, ti, self.fun(x0, ti))]), radius=0.07, color=cor).set_z_index(41) for ti in range(5)])
        return m, pts


def cascata_eixos():
    """Eixos da cascata: x na frente (marcas 0…4 e rótulo), t na lateral esquerda diagonal (marcas 0…4 e rótulo no topo)."""
    g_x = VGroup(seg((CX0, CY0 - 0.12), (CX0 + 4 * CUX, CY0 - 0.12), DIM, 1.8))
    mk = VGroup()
    for xi in range(5):
        xx = CX0 + CUX * xi
        mk.add(seg((xx, CY0 - 0.18), (xx, CY0 - 0.06), DIM, 1.4))
        mk.add(ta(str(xi), 14, DIM, bold=False, minimo=17.0).move_to(P3(xx, CY0 - 0.42)))
    ex, ey = cproj(0, 0)
    fx, fy = cproj(0, 4)
    g_t = VGroup(seg((ex - 0.2, ey), (fx - 0.2, fy), DIM, 1.8))
    for ti in range(5):
        px_, py_ = cproj(0, ti)
        g_t.add(seg((px_ - 0.3, py_), (px_ - 0.2, py_), DIM, 1.4))
        g_t.add(ta(str(ti), 14, DIM, bold=False, minimo=17.0).move_to(P3(px_ - 0.5, py_)))
    rx = Fm([("x", WH), (r"\ (\mathrm{m})", WH)], size=24, caneta=False).move_to(P3(CX0 + 2 * CUX, CY0 - 0.85))
    rt = Fm([("t", WH), (r"\ (\mathrm{s})", WH)], size=24, caneta=False).move_to(P3(fx - 0.2, fy + 0.45))
    for m in (*mk, *g_t, rx, rt):
        m._coluna = False
    for x in g_x.get_family() + g_t.get_family():
        x._eixo = True
    for m in (g_x, mk, g_t, rx, rt):
        m.set_z_index(60)
    return VGroup(g_x, mk, g_t, rx, rt)
