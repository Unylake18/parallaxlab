"""yt_0086 · aparato do vídeo: corda de contas viva (vista de cima, mesa lisa; 3 u por metro nas duas direções),
relógio físico com congelamento, fonte de pulsos feita pela mão (y(x, t) = y_mão(t − x/v)), cronômetro,
painéis com grade própria e cursor, mini-cartão ENSINO MÉDIO (≥ 14 px)."""
from p86b import *  # noqa: F401,F403
from k86 import _nglifos, _base_y  # noqa: F401

CONTA = "#2A3442"
GRADE = "#1A4A58"
VY = "#C9B8FF"
PEG = "#16303C"
BRILHO = "#AEBBD0"
PT = r"\partial"
A_P, B_P, X0_P = 0.15, 0.30, 0.5          # pulso de referência: A b²/(b² + (s − 0,5)²)
ESC = 3.0                                  # u por metro (corda padrão)
TITULOS = {
    "A1": "UMA FILA DE CONTAS", "R1": "COMO VOCÊ VIU NO ENSINO MÉDIO",
    "B1-1": "FOTO E FILME", "B1-2": "O REFERENCIAL QUE ANDA JUNTO", "B1-3": "PARA QUE LADO ANDA?",
    "B1-4": "A CORDA GUARDA A HISTÓRIA DA MÃO", "B2-1": "TRANSVERSAL E LONGITUDINAL",
    "B2-2": "TERREMOTO: DUAS ONDAS, DUAS VELOCIDADES", "B3-1": "A VELOCIDADE É DO MEIO",
    "B3-2": "O PALPITE DAS UNIDADES", "B3-3": "O EMPURRÃO DA MÃO", "B3-4": "O SINAL NO POÇO DA MINA",
    "B3-5": "O BLOCO DE FERRO", "B4-1": "A CONTA E A ONDA", "B4-2": "A CORDA DE VINTE METROS", "S1": "SÍNTESE",
}

# ── peças coloridas (proposta v2 §(b), convenções) ──
y_, f_, g_, u_, A_ = ("y", X), ("f", X), ("g", X), ("u", X), ("A", X)
x_, xl_, b_, d_ = ("x", GEO), ("x'", GEO), ("b", GEO), ("d", GEO)
v_, vP_, vS_, vy_ = ("v", VEL), ("v_P", VEL), ("v_S", VEL), ("v_y", VY)
FT_, Fy_, P_, E_, FTl_ = ("F_T", FC), ("F_y", FC), ("P", FC), ("E", FC), ("F_T'", FC)
mu_, m_, rho_, rhoa_ = (r"\mu", MAS), ("m", MAS), (r"\rho", MAS), (r"\rho_{\mathrm{\acute{a}gua}}", MAS)
vl_ = ("v'", VEL)
MS_, M_U, S_U, N_U, KGM = r"\ \mathrm{m/s}", r"\ \mathrm{m}", r"\ \mathrm{s}", r"\ \mathrm{N}", r"\ \mathrm{kg/m}"


def ss(u):
    u = np.clip(np.asarray(u, float), 0.0, 1.0)
    return u * u * (3 - 2 * u)


def fref(s, A=A_P, b=B_P, x0=X0_P):
    s = np.asarray(s, float)
    return A * b * b / (b * b + (s - x0) ** 2)


def dfref(s, A=A_P, b=B_P, x0=X0_P):
    s = np.asarray(s, float) - x0
    return -2 * A * b * b * s / (b * b + s * s) ** 2


def fcen(s, A=A_P, b=B_P):
    s = np.asarray(s, float)
    return A * b * b / (b * b + s * s)


# ═══════════════ formas de mão (h(τ) em m; τ = tempo na mão desde t0) ═══════════════
def h_lor(A=A_P, b=B_P, v=1.0, s1=6.5, s2=11.0):
    """Pulso lorentziano cujo pico passa pela mão em τ = 0: y(0, τ) = A b²/(b² + v²τ²), com janela suave nas caudas
    (a mão só começa/termina a mexer onde a cauda já é < 1,3 px): exato para |x − pico| ≤ 6,5 b."""
    S1, S2 = s1 * b, s2 * b

    def h(tau):
        s = -v * np.asarray(tau, float)
        w = ss((S2 - s) / (S2 - S1)) * ss((s + S2) / (S2 - S1))
        return A * b * b / (b * b + s * s) * w
    h.sup = (-S2 / v, S2 / v)
    h.exato = S1
    return h


def h_torta(sobe=0.30, t1=0.5, t2=1.5):
    """Mão torta: sobe com velocidade 'sobe' até t1, desce com metade da velocidade até t2, 0 fora."""
    amp = sobe * t1

    def h(tau):
        t = np.asarray(tau, float)
        return np.where(t <= 0, 0.0, np.where(t <= t1, sobe * t, np.where(t <= t2, amp - amp * (t - t1) / (t2 - t1), 0.0)))
    h.sup = (0.0, t2)
    return h


def h_rampa(vy=0.30):
    def h(tau):
        t = np.asarray(tau, float)
        return np.where(t <= 0, 0.0, vy * t)
    h.sup = (0.0, 1e9)
    return h


def h_seno(amp=0.12, per=1.0):
    def h(tau):
        t = np.asarray(tau, float)
        return np.where(t <= 0, 0.0, amp * np.sin(2 * np.pi * t / per))
    h.sup = (0.0, 1e9)
    return h


# ═══════════════ relógio físico e fonte de pulsos ═══════════════
class Relogio:
    """t físico = base + (tc − t0)·taxa; para() congela (cronômetro laranja)."""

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


class Fonte:
    """Pulsos feitos pela mão: y(x, t) = Σ h_i(τ_i), τ_i = t − t0_i − (x − x_src)·dir/v (dir = +1: mão em x = 0;
    dir = −1: fonte virtual à direita, pulso para −x). ref(T0): pulso de referência com t = 0 (pico em 0,5 m) no
    instante T0 do relógio; repete(T0, P): um pulso de referência a cada P s a partir de T0."""

    def __init__(self, cena, v=1.0, rel=None, A=A_P, b=B_P):
        self.c, self.v = cena, v
        self.rel = rel if rel is not None else Relogio(cena)
        self.hs = []                      # (t0, h, T0 do cronômetro, dir, x_src)
        self.rep = None                   # (T0, P, ate)
        self.A, self.b = A, b
        self.href = h_lor(A, b, v)

    def add(self, t0, h, T0=None, dir_=1, xsrc=0.0):
        self.hs.append((t0, h, t0 if T0 is None else T0, dir_, xsrc))
        return self

    def ref(self, T0, A=None, b=None):
        h = self.href if A is None and b is None else h_lor(A or self.A, b or self.b, self.v)
        return self.add(T0 - X0_P / self.v, h, T0)

    def repete(self, T0, P=6.0, ate=math.inf):
        self.rep = (T0, P, ate)
        return self

    def corta_rep(self, ate):
        """Encerra a repetição: os pulsos já agendados até 'ate' (T0 ≤ ate) viram pulsos explícitos."""
        if self.rep:
            T0, P, ate0 = self.rep
            k = 0
            while T0 + k * P <= min(ate, ate0) + 1e-9:
                self.ref(T0 + k * P)
                k += 1
            self.rep = None
        return self

    def ultimo_t0(self):
        return max([t0 for t0, *_ in self.hs] + [-1e9])

    def pulsos(self, t):
        out = list(self.hs)
        if self.rep:
            T0, P, ate = self.rep
            h = self.href
            k1 = int(math.floor((t - (T0 - X0_P / self.v) - h.sup[0]) / P))
            for k in range(0, k1 + 1):
                Tk = T0 + k * P
                if Tk > ate:
                    break
                if t - (Tk - X0_P / self.v) < h.sup[1] + 30.0:
                    out.append((Tk - X0_P / self.v, h, Tk, 1, 0.0))
        return out

    def y(self, xs, t=None):
        t = self.rel() if t is None else t
        xs = np.asarray(xs, float)
        y = np.zeros_like(xs)
        for t0, h, _, d, xsrc in self.pulsos(t):
            y = y + h(t - t0 - (xs - xsrc) * d / self.v)
        return y

    def ymao(self, ts):
        ts = np.atleast_1d(np.asarray(ts, float))
        return np.array([float(self.y(np.array([0.0]), t)[0]) for t in ts])

    def tdisp(self, t=None):
        """Tempo do pulso corrente para o cronômetro (0 quando o pico de referência está em 0,5 m)."""
        t = self.rel() if t is None else t
        Ts = sorted(T0 for _, _, T0, d, _ in self.pulsos(t) if d == 1 and t >= T0 - 0.9)
        return (t - Ts[-1]) if Ts else 0.0

    def pico(self, t=None):
        """x (m) do pico do pulso de referência corrente."""
        return X0_P + self.v * self.tdisp(t)


# ═══════════════ a corda de contas (vista de cima) ═══════════════
def mao_mob(xm, yf, dy=0.0):
    trilho = Line(P3(xm - 0.2, yf - 0.7), P3(xm - 0.2, yf + 0.7), stroke_width=1.6, color=GEO).set_stroke(opacity=0.6)
    peg = RoundedRectangle(corner_radius=0.06, width=0.36, height=0.44).set_fill(PEG, 1).set_stroke(GEO, 1.8)
    peg.move_to(P3(xm - 0.2, yf + dy))
    return trilho, peg


def rot_mesa(x, y, ha="left"):
    t = txt("VISTA DE CIMA · MESA LISA", 12.0, GEO, op=0.8, bold=False, up=False)
    poe_em(t, x, y, ha)
    t._mini_cartao = True
    t._coluna = False
    return t


class CordaV(VGroup):
    """Corda de contas viva: a mão (pegador num trilho) em x_mão, fio contínuo y(x, t) pelo centro das contas,
    contas só na vertical (x fixo), linha de repouso tracejada branca 25 %, fade fino depois de Lm.
    fonte.y(xs_m) → deslocamento (m). sx, sy = u por metro."""

    def __init__(self, cena, fonte, xm=-7.0, yf=1.8, Lm=2.2, sx=ESC, sy=ESC, passo=0.10, r=0.07, mao=True,
                 rot=None, fade=0.20, nome="", wfio=2.2, x_ini=0.0, n_fio=None):
        super().__init__()
        self._c = (lambda c_: (lambda: c_))(cena)
        self._f = (lambda f_: (lambda: f_))(fonte)          # fechamento: o deepcopy do FadeOut não copia a cena
        self.xm, self.yf, self.Lm, self.sx, self.sy, self.r, self.nome = xm, yf, Lm, sx, sy, r, nome
        self.fadem = fade
        self.xc = np.arange(passo, Lm + 1e-9, passo)
        self.xf = np.linspace(x_ini, Lm, n_fio or max(160, int(Lm / passo * 12)))
        self.xfa = np.linspace(Lm, Lm + fade, 12) if fade > 0 else np.zeros(0)
        self.al = ValueTracker(1.0)
        self.alx = lambda: 1.0                         # opacidade extra por função (laço da rampa do B3-3)
        self.am = ValueTracker(1.0)                    # opacidade da mão (B1-3 tira o pegador)
        self.ar = ValueTracker(1.0)                    # opacidade da linha de repouso
        self.dx = ValueTracker(0.0)                    # deslocamento do palco (B3-1 → B3-2)
        self.dy = ValueTracker(0.0)
        self._off = (0.0, 0.0)
        self.nc = ValueTracker(float(len(self.xc)))     # contas visíveis (a corda nasce conta a conta)
        self.cf = ValueTracker(1.0)                    # fração do fio desenhada (nasce da mão para a direita)
        self.rep = tracejado((xm, yf), (xm + sx * Lm, yf), WH, 1.2, 0.25, dash=0.12)
        self.fio = VMobject().set_stroke(STEEL, wfio)
        self.fio.joint_type = LineJointType.ROUND
        self.fio_fade = VGroup(*[VMobject().set_stroke(STEEL, wfio) for _ in range(max(0, len(self.xfa) - 1))])
        self.contas = VGroup(*[Circle(radius=r).set_fill(CONTA, 1).set_stroke(WH, 1.5) for _ in self.xc])
        self.brilhos = VGroup(*[Arc(radius=r * 0.66, start_angle=1.9, angle=1.0).set_stroke(BRILHO, 1.1, 0.55) for _ in self.xc])
        self.mao = VGroup()
        if mao:
            self.mao = VGroup(*mao_mob(xm, yf))
        self.rot = rot_mesa(*rot) if rot else VGroup()
        self.aneis = {}
        self.add(self.rep, self.fio, self.fio_fade, self.contas, self.brilhos, self.mao)      # rot: a cena escreve na caneta
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    @property
    def fonte(self):
        return self._f()

    def X(self, xm_):
        return self.xm + self.dx.get_value() + self.sx * np.asarray(xm_, float)

    def Y(self, ym_):
        return self.yf + self.dy.get_value() + self.sy * np.asarray(ym_, float)

    def ys(self, xs):
        return self.fonte.y(xs)

    def pt(self, xmet):
        """Ponto da corda (cena) na posição xmet (m) agora."""
        return P3(float(self.X(xmet)), float(self.Y(self.ys(np.array([xmet]))[0])))

    def anel(self, j_x, cor=TURQ):
        """Anel turquesa na conta em x = j_x (m)."""
        i = int(np.argmin(np.abs(self.xc - j_x)))
        c = Circle(radius=self.r + 0.04).set_stroke(cor, 2.6).set_fill(opacity=0)
        self.aneis[i] = c
        self.add(c)
        self.atualiza()
        return c

    def solta_anel(self):
        """Destaca os anéis do grupo (para sair por FadeOut no nível da cena sem dissolver a corda)."""
        rs = list(self.aneis.values())
        self.aneis = {}
        self.remove(*rs)
        return rs

    def atualiza(self):
        a = self.al.get_value() * self.alx()
        yfio = self.Y(self.ys(self.xf))
        xfio = self.X(self.xf)
        k = max(2, int(round(len(self.xf) * self.cf.get_value())))
        self.fio.set_points_smoothly([P3(x, y) for x, y in zip(xfio[:k], yfio[:k])]) if k >= 3 else \
            self.fio.set_points_as_corners([P3(xfio[0], yfio[0]), P3(xfio[0] + 1e-4, yfio[0])])
        self.fio.set_stroke(STEEL, opacity=a * (1.0 if self.cf.get_value() > 0.002 else 0.0))
        if len(self.xfa):
            yfa = self.Y(self.ys(self.xfa))
            xfa = self.X(self.xfa)
            vis = self.cf.get_value() >= 0.999
            for i, s_ in enumerate(self.fio_fade):
                s_.set_points_as_corners([P3(xfa[i], yfa[i]), P3(xfa[i + 1], yfa[i + 1])])
                s_.set_stroke(STEEL, opacity=a * (0.8 * (1 - (i + 0.5) / len(self.fio_fade)) if vis else 0.0))
        yc = self.Y(self.ys(self.xc))
        xc = self.X(self.xc)
        nc = self.nc.get_value()
        for i, (c, br) in enumerate(zip(self.contas, self.brilhos)):
            vis = a * float(min(1.0, max(0.0, nc - i)))
            c.move_to(P3(xc[i], yc[i]))
            c.set_fill(CONTA, vis).set_stroke(WH, opacity=vis)
            br.move_arc_center_to(P3(xc[i], yc[i]))
            br.set_stroke(opacity=0.55 * vis)
            if i in self.aneis:
                self.aneis[i].move_to(P3(xc[i], yc[i])).set_stroke(opacity=vis)
        off = (self.dx.get_value(), self.dy.get_value())
        if off != self._off:
            self.rep.shift(RIGHT * (off[0] - self._off[0]) + UP * (off[1] - self._off[1]))
            if len(self.mao):
                self.mao[0].shift(RIGHT * (off[0] - self._off[0]) + UP * (off[1] - self._off[1]))
            self._off = off
        self.rep.set_stroke(opacity=0.25 * a * self.ar.get_value())
        if len(self.mao):
            dy = self.sy * float(self.ys(np.array([0.0]))[0])
            am = a * self.am.get_value()
            self.mao[0].set_stroke(opacity=0.6 * am)
            self.mao[1].move_to(P3(float(self.X(0)) - 0.2, float(self.Y(0)) + dy)).set_fill(PEG, am).set_stroke(GEO, opacity=am)
        c_ = self._c()
        if self.nome and c_ is not None and getattr(c_, "_em_play", False):
            q = int(round(c_.tc() * FPS))
            if not c_.log_din or c_.log_din[-1][1] != q or c_.log_din[-1][2] != self.nome:
                c_.log_din.append((c_.lote, q, self.nome, r4(self.fonte.rel(), 5),
                                   [r4(v, 5) for v in self.ys(self.xc)], [r4(p, 4) for p in yc], [r4(p, 4) for p in xc]))
        return self


def nasce_corda(cena, cd, rt=1.6):
    """A corda nasce da mão para a direita (fio e contas), sem nada pronto no 1º quadro."""
    cd.cf.set_value(0.0)
    cd.nc.set_value(0.0)
    cd.ar.set_value(0.0)
    cd.am.set_value(0.0)
    cd.atualiza()
    return [cd.cf.animate(rate_func=linear).set_value(1.0), cd.nc.animate(rate_func=linear).set_value(float(len(cd.xc)) + 0.5),
            cd.ar.animate(rate_func=linear).set_value(1.0), cd.am.animate(rate_func=lambda a: min(1.0, 3 * a)).set_value(1.0)]


# ═══════════════ cronômetro ═══════════════
class Crono(VGroup):
    """Ícone de cronômetro + leitura MathTex ('t = 1,0 s'); laranja quando parado (cor_fn)."""

    def __init__(self, x, y, fval, nd=1, pref="t=", size=24, cor_fn=None):
        super().__init__()
        self.x, self.y, self.nd, self.pref, self.size = x, y, nd, pref, size
        self.fval = (lambda f_: (lambda: f_()))(fval)
        self.cor_fn = (lambda f_: (lambda: f_()))(cor_fn or (lambda: WH))
        ic = VGroup(Circle(radius=0.17).set_stroke(GEO, 1.8).move_to(P3(x - 0.55, y)),
                    Line(P3(x - 0.55, y), P3(x - 0.55, y + 0.12), stroke_width=1.8, color=GEO),
                    Line(P3(x - 0.59, y + 0.215), P3(x - 0.51, y + 0.215), stroke_width=1.8, color=GEO))
        self.ic = ic
        self.cache = {}
        self.lei = self._m(0.0, WH).copy()
        self.add(ic, self.lei)
        self.lei._coluna = False
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def _m(self, v, cor):
        s = f"{max(0.0, v):.{self.nd}f}".replace(".", "{,}")
        k = (s, cor)
        if k not in self.cache:
            m = Fm([(self.pref + s + r"\ \mathrm{s}", cor)], size=self.size, caneta=False)
            poe_em(m, self.x - 0.28, self.y - 0.1, "left")
            self.cache[k] = m
        return self.cache[k]

    def atualiza(self):
        n = self._m(self.fval(), self.cor_fn())
        op = self.ic[0].get_stroke_opacity()
        self.lei.become(n)
        self.lei.set_opacity(op)
        return self

    def alfa(self, a):
        for m in self.ic:
            m.set_stroke(opacity=a)
        self.lei.set_opacity(a)


# ═══════════════ painéis com grade própria e cursor ═══════════════
class PainelG(VGroup):
    """Painel: origem (ox, oy), largura w, altura h (u); grade própria GRADE só dentro; eixos DIM; marcas numéricas;
    título acima. curva(fun, tau, sx, sy, tmax): nasce com o cursor (nada pronto)."""

    def __init__(self, ox, oy, w, h, passo=0.45, rot_x="t", roty=(("y", X),), marcas=(), sx=1.0, titulo=None,
                 tit_xy=None, unid=None, hneg=0.0, grade=True, ym=None):
        super().__init__()
        self.ox, self.oy, self.w, self.h, self.sx = ox, oy, w, h, sx
        gr = VGroup()
        if grade:
            for gx in np.arange(ox + passo, ox + w + 1e-6, passo):
                gr.add(Line(P3(gx, oy - hneg), P3(gx, oy + h), stroke_width=1.0, color=GRADE).set_stroke(opacity=0.85))
            for gy in np.arange(oy + passo, oy + h + 1e-6, passo):
                gr.add(Line(P3(ox, gy), P3(ox + w, gy), stroke_width=1.0, color=GRADE).set_stroke(opacity=0.85))
            for gy in np.arange(oy - passo, oy - hneg - 1e-6, -passo):
                gr.add(Line(P3(ox, gy), P3(ox + w, gy), stroke_width=1.0, color=GRADE).set_stroke(opacity=0.85))
        self.grade = gr
        ax = VGroup(seg((ox, oy), (ox + w, oy), DIM, 2.0),
                    SetaF((ox + w - 0.05, oy), (ox + w + 0.2, oy), DIM, w=2.0, ponta=0.15, larg=0.12),
                    seg((ox, oy - hneg), (ox, oy + h), DIM, 2.0))
        for x in ax.get_family():
            x._eixo = True
        self.eixos = ax
        self.rots = VGroup()
        if rot_x:
            rx = Fm([(rot_x, WH)], size=24, caneta=False)
            rx.move_to(P3(ox + w + 0.40, oy))
            rx._coluna = False
            self.rots.add(rx)
        if roty:
            ry = Fm(list(roty), size=24, caneta=False)
            poe_em(ry, ox + 0.12, oy + h + 0.12, "left")
            ry._coluna = False
            self.rots.add(ry)
        mk = VGroup()
        for v, s_ in marcas:
            xx = ox + v * sx
            mk.add(seg((xx, oy - 0.06), (xx, oy + 0.06), DIM, 1.5))
            t = ta(s_, 14, DIM, bold=False, minimo=17.0).move_to(P3(xx, oy - 0.27 if ym is None else ym))
            t._coluna = False
            mk.add(t)
        if unid:
            t = ta(unid, 14, DIM, bold=False, minimo=17.0)
            poe_em(t, ox + w + 0.35, (oy - 0.33) if ym is None else ym - 0.06, "left")
            t._coluna = False
            mk.add(t)
        self.marcas = mk
        self.tit = VGroup()
        if titulo:
            tt = txt(titulo, 15.4, WH, up=False)
            tt.move_to(P3(*(tit_xy or (ox + w / 2, oy + h + 0.55))))
            tt._coluna = False
            self.tit.add(tt)
        self.add(self.grade, self.eixos, self.rots, self.marcas, self.tit)

    def curva(self, fun, tau, sy, tmax, cor=X, w=3.4, tmin=0.0, n=300):
        return curva_cursor(fun, tau, self.ox, self.oy, self.sx, sy, cor, tmax, w=w, n=n, tmin=tmin)

    def cursor(self, tau, tmax, tmin=0.0, cor=VEL):
        ln = Line(P3(self.ox, self.oy - 0.04), P3(self.ox, self.oy + self.h), stroke_width=1.6, color=cor).set_stroke(opacity=0.0)

        def up(m):
            tt = tau()
            x = self.ox + min(tmax, max(tmin, tt)) * self.sx
            m.put_start_and_end_on(P3(x, self.oy - 0.04), P3(x, self.oy + self.h))
            m.set_stroke(cor, 1.6, 0.75 if tmin + 1e-3 < tt < tmax - 1e-3 else 0.0)
        ln.add_updater(up)
        up(ln)
        return ln

    def partes(self):
        return [self.grade, self.eixos, self.marcas, self.rots, self.tit]


def entra_painel(p, ritmo=0.45):
    """Entrada do painel sem nada pronto: grade e eixos por Create, textos na caneta."""
    return [Create(p.grade, lag_ratio=0.02), *E(p.eixos, ritmo=ritmo), *E(p.marcas, ritmo=ritmo), *E(p.rots, ritmo=ritmo), *E(p.tit, ritmo=ritmo)]


# ═══════════════ mini-cartão e cartão ENSINO MÉDIO ═══════════════
def linhas_em(size_m=22, size_t=12.2):
    return [txt("ONDA LEVA ENERGIA", size_t, WH, up=False),
            txt("TRANSV. × LONGIT.", size_t, WH, up=False),
            Fm([v_, "=", RZ([FT_, "/", mu_], size=size_m)], size=size_m, caneta=False)]


def mini_em(x0, y0, oks=(), novos=(), esc=0.82):
    """Mini-cartão (escala esc em relação ao cartão grande; 0,70 → 3,0 × 1,45 u) com canto superior esquerdo em (x0, y0);
    texto ≥ 14 px a 1080p; título branco. oks = linhas com ✓ já; novos = linhas que ganham o ✓ agora (devolvidos à parte)."""
    f = 1.0                                  # texto sempre ≥ 14 px; a escala só muda a caixa (alvo v3: 2,75 × 1,45 u)
    w, h = (2.75 if esc > 0.75 else 3.0), 1.45
    box = RoundedRectangle(corner_radius=0.09, width=w, height=h).set_stroke(GEO, 1.8).set_fill(CARD, 0.96)
    box.move_to(P3(x0 + w / 2, y0 - h / 2))
    tit = txt("ENSINO MÉDIO", 12.0 * f, WH, up=False)
    poe_em(tit, x0 + 0.16 * f, y0 - 0.27 * f, "left")
    tit._mini_cartao = True
    tit._coluna = False
    g = VGroup(box, tit)
    chks, nov = VGroup(), VGroup()
    for i, l_ in enumerate(linhas_em(22 * f, 12.2 * f)):
        yy = y0 - (0.62 + 0.33 * i) * f
        poe_em(l_, x0 + 0.2 * f, yy - 0.06 * f, "left")
        for x in l_.get_family():
            x._mini_cartao = True
            x._coluna = False
        g.add(l_)
        if i in oks:
            chks.add(check_vec(x0 + w - 0.26 * f, yy, s=0.18 * f, cor=TURQ, w=3.0))
        if i in novos:
            c_ = check_vec(x0 + w - 0.26 * f, yy, s=0.2 * f, cor=TURQ, w=3.2)
            c_.set_z_index(26)
            nov.add(c_)
    g.add(chks)
    g.set_z_index(25)
    return g, nov


# ═══════════════ pequenos desenhos ═══════════════
def onda_icone(xc, yc, fun, larg=1.0, cor=GEO, w=2.0, n=120):
    s = np.linspace(-larg / 2, larg / 2, n)
    return pc(xc + s, yc + fun(s), cor, w)


def topo_txt(s, size=24):
    t = ta(s, size, WH)
    t.move_to(P3(0, 3.05))
    t._coluna = False
    return t


def seta_v_rot(cor=VEL, size=24, nome="v"):
    r = Fm([(nome, cor)], size=size, caneta=False)
    r._coluna = False
    return r


def regua_m(xm, y, Lm, passo=1.0, sx=ESC, sub=" m", rotulos=None):
    g = VGroup(seg((xm, y), (xm + sx * Lm, y), GEO, 1.4, 0.7))
    for k in np.arange(0, Lm + 1e-9, passo):
        g.add(seg((xm + sx * k, y - 0.07), (xm + sx * k, y + 0.07), GEO, 1.4, 0.7))
        s = (f"{k:g}".replace(".", ",") + sub) if rotulos is None else rotulos.get(k, "")
        if s:
            t = ta(s, 14, GEO, bold=False, minimo=17.0).move_to(P3(xm + sx * k, y - 0.28))
            t._coluna = False
            g.add(t)
    return g


# ═══════════════ cena com relógio físico ═══════════════
class FonteRampa(Fonte):
    """Rampa viva do B3-3 em laço: a mão sobe com v_y constante e o bico P corre com v; a rampa cresce do zero até
    v t = 1,2 m (altura 0,36 m) em tg = 2,4 s, segura (hold) e recomeça; v_ef = 0,5 m/s e v_y,ef = 0,15 m/s (câmera lenta ×0,5,
    mesma inclinação v_y/v = 0,30). O congelamento para o relógio."""

    def __init__(self, cena, rel, v=0.5, vy=0.15, T0=0.0, tg=2.4, hold=1.0):
        super().__init__(cena, v=v, rel=rel)
        self.vy, self.T0, self.tg, self.hold = vy, T0, tg, hold

    def fase(self, t=None):
        t = self.rel() if t is None else t
        return (t - self.T0) % (self.tg + self.hold) if t >= self.T0 else 0.0

    def tl(self, t=None):
        t = self.rel() if t is None else t
        # final (correção 10): a rampa recomeça de comprimento ≈ 0 no mesmo quadro em que a anterior termina; piso de 0,25 s
        return min(max(self.fase(t), 0.25 if t >= self.T0 else 0.0), self.tg)

    def alfa(self, t=None):
        return 1.0            # final: sem fade no reset do laço (nunca há quadro em branco)

    def y(self, xs, t=None):
        xs = np.asarray(xs, float)
        tl = self.tl(t)
        return np.where(xs < self.v * tl, self.vy * (tl - xs / self.v), 0.0)

    def ymao(self, ts):
        return np.array([self.vy * self.tl(t) for t in np.atleast_1d(ts)])


class FonteCiclo(Fonte):
    """Laço do B4-2: o pulso da mão roda 'play' s (de τ = 0 a τ = 1,7 s) e fica parado 'hold' s (instante do alvo), e recomeça.
    ht: forma da mão (h(τ) em m); y(x, t) = h(τ − x/v) com τ = min(fase, play)."""

    def __init__(self, cena, rel, ht, v=10.0, T0=1e9, play=1.7, hold=1.7):
        super().__init__(cena, v=v, rel=rel)
        self.ht, self.T0, self.play_, self.hold_ = ht, T0, play, hold

    def fase(self, t=None):
        t = self.rel() if t is None else t
        return (t - self.T0) % (self.play_ + self.hold_) if t >= self.T0 else 0.0

    def tau(self, t=None):
        t = self.rel() if t is None else t
        return -1.0 if t < self.T0 else min(self.fase(t), self.play_)

    def mark_alfa(self, t=None):
        f = self.fase(t)
        t = self.rel() if t is None else t
        if t < self.T0:
            return 0.0
        return float(ss((f - self.play_) / 0.25) * (1 - ss((f - (self.play_ + self.hold_ - 0.3)) / 0.3)))

    def y(self, xs, t=None):
        xs = np.asarray(xs, float)
        tau = self.tau(t)
        if tau < 0:
            return np.zeros_like(xs)
        return self.ht(tau - xs / self.v)

    def ymao(self, ts):
        return np.array([float(self.ht(max(0.0, self.tau(t)))) if self.tau(t) >= 0 else 0.0 for t in np.atleast_1d(ts)])


class C86P(C86):
    def tq(self, i=None):
        """Instante (s do lote, quantizado ao quadro) do gatilho i da âncora corrente."""
        return round(self.tb(i) * FPS) / FPS

    def agenda(self, fonte, T_cena, tdisp, P=6.0, margem=0.3, esp=4.0, cedo=True):
        """Repetição de pulsos de referência com um pulso em t = tdisp no instante T_cena (s do lote). Os pulsos já
        nascidos viram explícitos; o novo 1º pulso nasce depois de agora (nada pronto) e a ≥ esp s do último."""
        c_now, tc = fonte.rel(), self.tc()
        nasc = X0_P / fonte.v - fonte.href.sup[0]          # quanto antes de T0 a mão começa a mexer
        fonte.corta_rep(ate=c_now + nasc)
        T_ult = max([T0 for _, _, T0, d, _ in fonte.hs if d == 1] + [-1e9])
        lim = max(c_now + nasc + margem, T_ult + esp)
        T0 = c_now + (T_cena - tc) - tdisp
        if T0 < lim - 1e-9:
            k = math.ceil((lim - T0) / P)
            print(f"[agenda] AVISO {self._aid} alvo em {T_cena:.2f} s impossível; pulso {k} período(s) depois")
            T0 += k * P
        while cedo and T0 - P >= lim:
            T0 -= P
        fonte.repete(T0, P)
        print(f"[agenda] {self.lote} {self._aid} {self.t:.2f} T0={T0:.3f} (t={tdisp} em {T_cena:.2f} s do lote) P={P}")
        return T0

    def congela(self, fonte, em, cronos=()):
        atraso = fonte.rel() - em
        fonte.rel.para(em=em)
        print(f"[congela] {self.lote} {self._aid} {self.t:.2f} t={em:.3f} (desvio do relógio {atraso:+.3f} s)")

    def solta(self, fonte):
        fonte.rel.liga()
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} relógio volta a andar em t={fonte.rel():.3f}")


    def titulo_e(self, s, *ms, ritmo=None, reserva=0.15, extra=()):
        """Título do canto junto com a 1ª linha (gatilho no 1º quadro da âncora): a caneta do título segue no seu
        ritmo e a linha ocupa a folga até o próximo gatilho."""
        novo = self._canto(txt(s, 20.5, color=WH, bold=True), 3.75)
        cn = caneta(pend_txt(novo), ritmo=0.18)
        tot_m = sum(caneta(m).tot for m in ms)
        for m in ms:
            m._em_caneta = False
        if ritmo is None:
            folga = self.tb() - self.t - reserva
            ritmo = min(2.4, max(0.35, folga / max(tot_m, 1e-3)))
        an = [caneta(m, ritmo=ritmo) for m in ms]
        tot = max([cn.tot + 0.45] + [a.tot for a in an])
        cn.atraso, cn.tot = (0.45 if self.h2 is not None else 0.0), tot
        anims = [cn, *an, *extra]
        if self.h2 is not None:
            anims.append(FadeOut(self.h2, rate_func=lambda a: min(1.0, a * tot / 0.25)))
        self.play(*anims, run_time=tot)
        if self.h2 is not None:
            self.remove(self.h2)
        self.h2 = novo
        for m in ms:
            self._reg_pena(m)
        print(f"[canto] {self.lote} {self._aid} {self.t:.2f} {s}")

    def instantes_t(self, fonte, tdisp, T_min, T_max):
        """Instantes (s do lote) em que o pulso de referência corrente passa por t = tdisp, relógio correndo."""
        c_now, tc = fonte.rel(), self.tc()
        out = []
        for _, _, T0, d, _ in fonte.pulsos(c_now + (T_max - tc) + 1):
            if d != 1:
                continue
            ts = tc + (T0 + tdisp - c_now)
            if T_min <= ts <= T_max:
                out.append(round(ts * FPS) / FPS)
        return sorted(out)

    def marca_t(self, fonte, tdisp, nome, antes=0.6):
        """Marca o alvo no último instante da âncora em que o pulso corrente está em t = tdisp."""
        ins = self.instantes_t(fonte, tdisp, self.t + 1 / FPS, self.alvo / FPS - antes)
        if ins:
            self.ate_t(ins[-1])
        else:
            print(f"[marca] AVISO {nome}: nenhum pulso em t = {tdisp} até o fim da âncora")
            self.ate_t(self.alvo / FPS - 1.0)
        print(f"[marca-t] {nome} t_pulso={fonte.tdisp():.3f} pico={fonte.pico():.3f} m")
        self.marca(nome)


def cor_crono(fonte):
    return lambda: X if fonte.rel.parado else WH
