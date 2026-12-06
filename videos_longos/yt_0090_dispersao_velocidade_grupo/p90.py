"""yt_0090 · aparato do vídeo: cadeia de contas viva pelo motor EXATO (cadeia_modos.py v2), corda lisa, lago em corte,
mão que segue a conta 0, pontos âmbar (crista, SeguidorCrista quadro a quadro) e ciano (máximo calculado da envoltória),
painel ω × k com cursor e grade própria só dentro do painel, cartão / mini-cartão ENSINO MÉDIO, relógio físico."""
from p90b import *  # noqa: F401,F403
from k90 import _nglifos, _base_y, _casa, _Caneta  # noqa: F401
import cadeia_modos as cm

LIMA = LIM
TITULOS = {
    "H1": "A CRISTA E O GRUPO", "A1": "O QUE A GENTE JÁ SABE", "R1": "O QUE VEM PRONTO",
    "B1-1": "A CORDA DE CONTAS DE VERDADE", "B1-2": "UMA SENOIDE NA CADEIA", "B1-3": "A RELAÇÃO DE DISPERSÃO",
    "B1-4": "A VELOCIDADE DE FASE DEPENDE DE λ", "B2-1": "DUAS ONDAS QUASE IGUAIS", "B2-2": "DUAS VELOCIDADES",
    "B2-3": "SECANTE E TANGENTE", "B3-1": "A VELOCIDADE DE GRUPO NA CADEIA", "B3-2": "A CRISTA ATRAVESSA O GRUPO",
    "B3-3": "NO TETO, O GRUPO PARA", "B4-1": "QUEM LEVA A ENERGIA", "B4-2": "POR QUE O NOME É DISPERSÃO",
    "B5-1": "AS ONDAS DO LAGO", "B5-2": "A PEDRA NO LAGO", "S1": "SÍNTESE", "S2": "PRÓXIMO VÍDEO",
}
PERGUNTA = "A CRISTA FUGIU DO GRUPO. QUAL É A VELOCIDADE DA ONDA?"

# ── bancada (congelada, §3) ──
FT, AE, MC, G = cm.FT, cm.A_ESP, cm.M_CONTA, cm.G
W0, V = float(cm.W0), float(cm.V)
AMP = 0.05
KPI = math.pi / AE                      # 31,416 rad/m
LEG4 = "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 6×"
CONTA_F = WH
PEG = "#081A22"
LUPA_F = "#06161E"


def wc(k):
    return cm.w_cadeia(np.asarray(k, float))


def vphi(lam):
    k = 2 * math.pi / lam
    return float(wc(k)) / k


def vg(lam):
    k = 2 * math.pi / lam
    return V * math.cos(k * AE / 2)


# ── peças coloridas ──
y_, A_ = ("y", X), ("A", X)
yj_ = ("y_j", X)
v_, om_, om0_ = ("v", VEL), (r"\omega", VEL), (r"\omega_0", VEL)
vf_, vg_ = (r"v_\varphi", VEL), ("v_g", VEL)
FT_ = ("F_T", FC)
m_, mu_ = ("m", MAS), (r"\mu", MAS)
a_ = ("a", GEO)
k_, la_ = ("k", LIMA), (r"\lambda", LIMA)
g_ = ("g", ACC)
c_ = ("c", WH)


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


def leg(s, x, y, ha="left", op=0.85, cor=GEO):
    t = txt(s, 12.0, cor, op=op, bold=False, up=False)
    poe_em(t, x, y, ha)
    t._mini_cartao = True
    t._coluna = False
    t._legenda = True
    return t


def tg(s, x, y, size=12.0, cor=GEO, ha="center", bold=True):
    """Rótulo de texto pequeno (≥ 14 px a 1080p), fora da coluna."""
    t = txt(s, size, cor, bold=bold, up=False)
    poe_em(t, x, y, ha)
    t._mini_cartao = True
    t._coluna = False
    return t


def rot_m(pares, x, y, size=22, ha="left"):
    r = poe_em(Fm(pares, size=size, caneta=False), x, y, ha)
    r._coluna = False
    return r


def topo_txt(s, size=21, y=3.05, x=0.0):
    t = ta(s, size, WH)
    t.move_to(P3(x, y))
    t._coluna = False
    return t


def centro(m, x, y):
    """Linha centrada em x, com a linha de base em y."""
    m.shift(RIGHT * (x - m.get_center()[0]) + UP * (y - _base_y(m)))
    m._coluna = False
    return m


def chave_h(x0, x1, y, cor, para_baixo=True, w=1.8, h=0.14):
    d = -h if para_baixo else h
    xm = (x0 + x1) / 2
    return VGroup(VMobject().set_points_as_corners([P3(x0, y - d), P3(x0, y), P3(x1, y), P3(x1, y - d)]).set_stroke(cor, w),
                  Line(P3(xm, y), P3(xm, y + d * 0.8)).set_stroke(cor, w))


def xis_vec(x, y, s=0.13, cor=ANG, w=3.0):
    return VGroup(Line(P3(x - s, y - s), P3(x + s, y + s)).set_stroke(cor, w),
                  Line(P3(x - s, y + s), P3(x + s, y - s)).set_stroke(cor, w))


# ═══════════════ palcos ═══════════════
class Palco:
    """Corda de x0 a x1 (u) com 'metros' de comprimento; eixo y; deslocamento ampliado 'ampl' (relativo à escala x)
    ou sy fixo (u por metro, lago)."""

    def __init__(self, x0, x1, y, metros, r=0.07, ampl=4.0, sy=None):
        self.x0, self.x1, self.y, self.metros, self.r, self.ampl = x0, x1, y, metros, r, ampl
        self.sx = (x1 - x0) / metros
        self.sy = sy if sy is not None else ampl * self.sx

    def X(self, xm):
        return self.x0 + self.sx * np.asarray(xm, float)

    def Y(self, ym, y0=None):
        return (self.y if y0 is None else y0) + self.sy * np.asarray(ym, float)

    def copia(self, **kw):
        d = dict(x0=self.x0, x1=self.x1, y=self.y, metros=self.metros, r=self.r, ampl=self.ampl, sy=None)
        d.update(kw)
        return Palco(**d)


LARGO = Palco(-7.0, 7.0, 0.6, 6.0, r=0.07, ampl=6.0)
ESTREITO = Palco(-7.0, -0.6, 1.5, 3.0, r=0.09)
XL = Palco(-7.0, 7.0, 1.7, 12.0, r=0.045, ampl=8.0)
LAGO = Palco(-7.0, -0.6, 1.0, 8.0, r=0.0, sy=6.0)


# ═══════════════ motor memorizado ═══════════════
class Motor:
    """f(t) -> (xs, y, envs[list], yd) em metros, memorizado por instante (a cadeia e os pontos leem o mesmo quadro)."""

    def __init__(self, f, amp=AMP, nome=""):
        self.f, self.amp, self.nome = f, amp, nome
        self._k, self._v = None, None

    def em(self, t):
        k = round(float(t), 7)
        if self._k != k:
            self._k, self._v = k, self.f(float(t))
        return self._v


def mot_pacote(lam, sig, x0, rel="cadeia", dx=AE, L=60.0, amp=AMP, x_min=-20.0):
    P = cm.Pacote(lam, sig, x0, rel, dx, L, amp, x_min)

    def f(t):
        xs, y, env, yd = P.em(t)
        return xs, y, [env], yd
    m = Motor(f, amp)
    m.P = P
    return m


class FilaMao:
    """Fila de trens iguais MANDADOS PELA MÃO: o trem n nasce em x₀ no instante n·T (T = D/v_g) e só evolui a partir daí
    (superposição exata, a cadeia é linear). Assim todo trem chega ao palco com a mesma idade e a mesma forma.
    (A cadeia_modos.Fila evolui todos desde t = 0: os trens de trás chegariam velhos, 3–4× mais largos.)"""

    def __init__(self, lam, sig, x0, D, n=8, rel="cadeia", dx=AE, L=120.0, amp=AMP, x_min=-80.0, vgrupo=None, fase=0.0):
        self.P = cm.Pacote(lam, sig, x0, rel, dx, L, amp, x_min)
        self.P.C = self.P.C * np.exp(1j * fase)          # fase da portadora no instante em que a mão começa
        self.xs = self.P.xs
        if vgrupo is None:
            k0 = 2 * math.pi / lam
            vgrupo = {"cadeia": V * math.cos(k0 * AE / 2), "lisa": V, "agua": 0.5 * math.sqrt(G / k0)}[rel]
        self.T = D / vgrupo
        self.n = n
        self.dx = dx

    def em(self, t):
        z = np.zeros_like(self.xs)
        y, yd, envs = z.copy(), z.copy(), []
        for i in range(self.n):
            ti = t - i * self.T
            if ti < 0:
                envs.append(z)
                continue
            _, yi, ei, ydi = self.P.em(ti)
            y += yi
            yd += ydi
            envs.append(ei)
        return self.xs, y, envs, yd


def mot_fila(lam, sig, x0, D, n=8, rel="cadeia", dx=AE, L=120.0, amp=AMP, x_min=-80.0):
    F = FilaMao(lam, sig, x0, D, n, rel, dx, L, amp, x_min)
    m = Motor(F.em, amp)
    m.F = F
    return m


def mot_seno(lam, amp=AMP, xs=None, fase=0.0):
    """Senoide infinita na cadeia: y_j = A cos(k x_j − ω t + fase)."""
    k = 2 * math.pi / lam
    w = float(wc(k))
    xb = np.arange(0.0, 12.0 + 1e-9, AE) if xs is None else xs

    def f(t):
        return xb, amp * np.cos(k * xb - w * t + fase), [], -amp * w * np.sin(k * xb - w * t + fase) * -1.0
    m = Motor(f, amp)
    m.k, m.w = k, w
    return m


def mot_func(fun, xs, amp=AMP):
    """Fonte genérica: fun(xs, t) -> y (metros)."""
    xs = np.asarray(xs, float)
    return Motor(lambda t: (xs, fun(xs, t), [], np.zeros_like(xs)), amp)


def mot_troca(m_ref):
    """Motor trocável (B1-4, B1-3): .usa(motor) no lugar; mistura suave opcional (.mistura de 0 a 1 em 'rt' s de cena)."""
    class _T(Motor):
        def __init__(s):
            super().__init__(None)
            s.atual, s.velho, s.mix = m_ref, None, None

        def usa(s, m, cena=None, rt=0.0):
            if rt > 0 and cena is not None:
                s.velho = s.atual
                s.mix = (cena.tc(), rt, cena)
            s.atual = m
            s._k = None

        def em(s, t):
            xs, y, envs, yd = s.atual.em(t)
            if s.mix is not None:
                t0, rt, cena = s.mix
                u = (cena.tc() - t0) / rt
                if u >= 1:
                    s.mix, s.velho = None, None
                else:
                    u = u * u * (3 - 2 * u)
                    xo, yo, _, _ = s.velho.em(t)
                    y = (1 - u) * np.interp(xs, xo, yo) + u * y
            return xs, y, envs, yd
    return _T()


# ═══════════════ busca de cristas (vetorizada) ═══════════════
def cristas_v(xs, y, x_a=-1e9, x_b=1e9):
    q = np.nonzero((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:]) & (y[1:-1] > 0))[0] + 1
    if not len(q):
        return np.zeros(0), np.zeros(0)
    d = 0.5 * (y[q - 1] - y[q + 1]) / (y[q - 1] - 2 * y[q] + y[q + 1])
    xc = xs[q] + d * (xs[1] - xs[0])
    hc = y[q] - 0.25 * (y[q - 1] - y[q + 1]) * d
    sel = (xc >= x_a) & (xc <= x_b)
    return xc[sel], hc[sel]


def centro_v(xs, env):
    return float(cm.centro_grupo(xs, env))


# ═══════════════ mão ═══════════════
def mao_vec():
    """Mão em traço simples: cabo fino até a conta 0 e a palma (elipse) fora da corda."""
    cabo = Line(P3(-0.40, -0.01), P3(-0.08, 0.0), stroke_width=2.2, color=GEO)
    palma = Ellipse(width=0.24, height=0.34).set_fill(PEG, 1).set_stroke(GEO, 1.7).move_to(P3(-0.50, 0))
    return VGroup(cabo, palma)


# ═══════════════ cadeia de contas viva ═══════════════
class Cadeia(VGroup):
    """Cadeia (ou corda lisa) viva. mot.em(t) -> (xs, y, envs, yd); rel() -> t físico.
    Fio em SEGMENTOS RETOS de conta a conta (cadeia) ou contínuo pelas amostras (lisa). mf: 0 = aparência de corda lisa
    (fio 2,2 px, marcadores pequenos de borda GEO), 1 = cadeia (fio fino, contas brancas maiores, borda rosa)."""

    def __init__(self, cena, pal, mot, rel, xb=None, lisa=False, mao=False, nome="", y0=None, mf=None,
                 r_lisa=0.05, w_lisa=2.2, w_cad=1.5, cor_fio=STEEL, contas=True, sy=None):
        super().__init__()
        self._c = (lambda c_: (lambda: c_))(cena)
        self.pal, self.mot, self._rel = pal, mot, (lambda f_: (lambda: f_))(rel)
        self.y0 = pal.y if y0 is None else y0
        self.sy = pal.sy if sy is None else sy
        self.lisa, self.nome = lisa, nome
        self.mistura_fio = True
        self.xb = np.round(np.arange(0.0, pal.metros + 1e-9, AE), 6) if xb is None else np.asarray(xb, float)
        self.mf = ValueTracker(0.0 if (lisa if mf is None else mf == 0) else 1.0)
        self.al = ValueTracker(1.0)
        self.cf = ValueTracker(1.0)
        self.hooks = []
        self.dy = ValueTracker(0.0)
        self.r_lisa, self.r_cad, self.w_lisa, self.w_cad = r_lisa, pal.r, w_lisa, w_cad
        self.cor_fio = cor_fio
        self.fio = VMobject().set_stroke(cor_fio, w_cad)
        self.fio.joint_type = LineJointType.ROUND
        self.contas = VGroup(*[Circle(radius=1.0, num_components=12).set_fill(CONTA_F, 1).set_stroke(MAS, 1.4) for _ in self.xb]) if contas else VGroup()
        self._r_atual = 1.0
        self.mao = mao_vec() if mao else VGroup()
        self.add(self.fio, self.contas, self.mao)
        self._estilo = None
        self.ult = None
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    @property
    def rel(self):
        return self._rel()

    def X(self, xm):
        return self.pal.X(xm)

    def Y(self, ym):
        return self.y0 + self.dy.get_value() + self.sy * np.asarray(ym, float)

    def dados(self, t=None):
        return self.mot.em(self.rel() if t is None else t)

    def atualiza(self):
        a = self.al.get_value()
        mf = self.mf.get_value()
        t = self.rel()
        xs, y, envs, yd = self.mot.em(t)
        M = self.pal.metros
        yb = np.interp(self.xb, xs, y)
        self.ult = (t, xs, y, envs, yd, yb)
        cf = self.cf.get_value()
        xmax = cf * M
        if self.lisa:
            sel = (xs >= -1e-9) & (xs <= xmax + 1e-9)
            yy = y[sel]
            if self.mistura_fio and mf > 1e-4:
                yy = (1 - mf) * yy + mf * np.interp(xs[sel], self.xb, yb)
            px_, py_ = self.X(xs[sel]), self.Y(yy)
        else:
            sel = self.xb <= xmax + 1e-9
            px_, py_ = self.X(self.xb[sel]), self.Y(yb[sel])
        w = self.w_lisa + (self.w_cad - self.w_lisa) * mf
        if len(px_) >= 2 and cf > 0.002:
            self.fio.set_points_as_corners(np.c_[px_, py_, np.zeros(len(px_))])
            self.fio.set_stroke(self.cor_fio, w, a)
        else:
            self.fio.set_points_as_corners([P3(self.pal.x0, self.y0), P3(self.pal.x0 + 1e-4, self.y0)]).set_stroke(opacity=0)
        if len(self.contas):
            r = self.r_lisa + (self.r_cad - self.r_lisa) * mf
            if abs(r - self._r_atual) > 1e-6:
                for c in self.contas:
                    c.scale(r / self._r_atual)
                self._r_atual = r
            nvis = int(np.sum(self.xb <= xmax + 1e-9)) if cf > 0.002 else -1
            est = (round(mf, 3), round(a, 3), nvis)
            bx, by = self.X(self.xb), self.Y(yb)
            for i, c in enumerate(self.contas):
                vis = a if (self.xb[i] <= xmax + 1e-9 and cf > 0.002) else 0.0
                c.move_to(P3(bx[i], by[i]))
                if est != self._estilo:
                    bc = interpolate_color(ManimColor(GEO), ManimColor(MAS), mf)
                    c.set_fill(CONTA_F, vis).set_stroke(bc, 0.8 + 0.8 * mf, vis)
            self._estilo = est
        if len(self.mao):
            y_m = float(np.interp(0.0, xs, y))
            alvo = P3(self.pal.x0, float(self.Y(y_m)))
            self.mao.shift(alvo - self.mao[0].get_end())
            self.mao.set_opacity(a * (1.0 if cf > 0.05 else 0.0))
        for h in self.hooks:
            h()
        c_ = self._c()
        if self.nome and c_ is not None and getattr(c_, "_em_play", False):
            q = int(round(c_.tc() * FPS))
            ult = c_._din_q.get(self.nome)
            if ult != q:
                c_._din_q[self.nome] = q
                if q % 3 == 0:
                    c_.log_din.append(("corda", c_.lote, c_._aid, q, self.nome, r4(t, 5),
                                       [r4(v, 6) for v in yb[:: max(1, len(yb) // 61)]],
                                       [r4(v, 4) for v in self.Y(yb)[:: max(1, len(yb) // 61)]]))
        return self

    def nasce(self, rt=1.2):
        self.cf.set_value(0.0)
        self.atualiza()
        return self.cf.animate(rate_func=linear, run_time=rt).set_value(1.0)

    def conta_pt(self, xm):
        i = int(np.argmin(np.abs(self.xb - xm)))
        return P3(float(self.X(self.xb[i])), float(self.Y(self.ult[5][i])))

    def anel(self, xm, cor=GEO, w=1.4, dr=0.11):
        i = int(np.argmin(np.abs(self.xb - xm)))
        c = Circle(radius=self.pal.r + dr).set_stroke(cor, w).set_fill(opacity=0)
        cd = self
        c.add_updater(lambda m: m.move_to(P3(float(cd.X(cd.xb[i])), float(cd.Y(cd.ult[5][i])))))
        c.update()
        return c


# ═══════════════ envoltória tracejada (±|ψ|) ═══════════════
class Envoltoria(VGroup):
    def __init__(self, cad, cor=X1, w=1.6, op=0.85, fun=None, n=320):
        super().__init__()
        self.cad, self.fun, self.n, self.cor, self.w, self.op = cad, fun, n, cor, w, op
        self.al = ValueTracker(1.0)
        self.add(VGroup(), VGroup())
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        cad = self.cad
        t, xs, y, envs, yd, yb = cad.ult
        xg = np.linspace(0, cad.pal.metros, self.n)
        e = self.fun(xg, t) if self.fun else np.interp(xg, xs, sum(envs))
        for k, s in enumerate((1, -1)):
            pts = np.c_[cad.X(xg), cad.Y(s * e), np.zeros(len(xg))]
            g = pct(pts[:, 0], pts[:, 1], self.cor, w=self.w, op=self.op * self.al.get_value(), passo=0.09)
            self.submobjects[k].become(g)
        return self


GUIA_C = "#5C6B84"


class Guia(VMobject):
    """Senoide-guia tracejada cinza (#5C6B84) por trás das contas: fun(xs_m, t) → deslocamento (m)."""

    def __init__(self, cad, fun, n=260, w=1.3, op=0.9, passo=0.07):
        super().__init__()
        self.cad, self.fun, self.n, self.w0, self.op0, self.passo = cad, fun, n, w, op, passo
        self.al = ValueTracker(1.0)
        self.set_z_index(-1)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        cad = self.cad
        xg = np.linspace(0, cad.pal.metros, self.n)
        X_, Y_ = cad.X(xg), cad.Y(self.fun(xg, cad.rel()))
        s = np.r_[0, np.cumsum(np.hypot(np.diff(X_), np.diff(Y_)))]
        self.clear_points()
        a = 0.0
        while a < s[-1] - 1e-9:
            b = min(s[-1], a + self.passo)
            t = np.linspace(a, b, 4)
            pts = [P3(p, q) for p, q in zip(np.interp(t, s, X_), np.interp(t, s, Y_))]
            self.start_new_path(pts[0])
            self.add_points_as_corners(pts[1:])
            a += self.passo * 2
        self.set_stroke(GUIA_C, self.w0, self.op0 * self.al.get_value())
        return self


class RelCiclos:
    """Relógio físico em ciclos: a experiência recomeça em t = 0 a cada P s de cena (ncic ciclos); depois do último ciclo
    segue contínuo. Cada foto da cascata é tirada no instante simulado 0,4·n do seu ciclo."""

    def __init__(self, cena, T0, P, ncic=6):
        self.c, self.T0, self.P, self.n = cena, T0, P, ncic

    def __call__(self):
        x = self.c.tc() - self.T0
        if x < 0:
            return 0.0
        k = min(self.n - 1, int(x // self.P))
        return x - k * self.P


def _suave3(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


class Foto(VGroup):
    """Foto da cadeia no instante simulado t_sim, tirada no relógio da cena em T_ini: o fio voa (0,4 s) da cadeia viva até a
    sua prateleira; as contas aparecem na chegada; a prateleira e o rótulo só existem quando a foto chega."""

    def __init__(self, cena, n, src, dst, base, rot, T_ini, dur=0.4, rel=None, t_sim=0.0):
        super().__init__()
        self._c = (lambda c_: (lambda: c_))(cena)
        self.n, self.src, self.dst, self.T_ini, self.dur, self.t_sim = n, np.asarray(src), np.asarray(dst), T_ini, dur, t_sim
        self._rel = (lambda f_: (lambda: f_))(rel)
        self.fio = VMobject().set_stroke(X, 1.6, 0)
        self.fio.joint_type = LineJointType.ROUND
        self.contas = VGroup(*[Circle(radius=0.035, num_components=8).set_fill(WH, 0).set_stroke(MAS, 0.7, 0) for _ in dst])
        self.base, self.rot = base, rot
        base.set_stroke(opacity=0)
        rot.set_opacity(0)
        self.add(base, self.fio, self.contas, rot)
        self.logado = False
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        c_ = self._c()
        u = (c_.tc() - self.T_ini) / self.dur
        if u <= 0:
            self.fio.set_stroke(X, 1.6, 0)
            for c in self.contas:
                c.set_fill(WH, 0).set_stroke(MAS, 0.7, 0)
            self.base.set_stroke(PAPEL, 1.0, 0)
            self.rot.set_opacity(0)
            return self
        e = _suave3(u)
        pts = self.src + (self.dst - self.src) * e
        pts = pts + np.array([0.0, -0.16 * math.sin(math.pi * min(1.0, u)), 0.0])
        self.fio.set_points_as_corners(np.c_[pts[:, 0], pts[:, 1], np.zeros(len(pts))]).set_stroke(X, 1.6, 1)
        ca = float(np.clip((u - 0.5) / 0.5, 0.0, 1.0))
        for c, p in zip(self.contas, pts):
            c.move_to(P3(p[0], p[1])).set_fill(WH, ca).set_stroke(MAS, 0.7, ca)
        chegou = u >= 1.0
        self.base.set_stroke(PAPEL, 1.0, 1.0 if chegou else 0.0)
        self.rot.set_opacity(1.0 if chegou else 0.0)
        if not self.logado and self._rel() is not None and getattr(c_, "_em_play", False):
            self.logado = True
            c_.log_din.append(("foto", c_.lote, c_._aid, int(round(c_.tc() * FPS)), self.n, r4(self._rel()(), 5), r4(self.t_sim, 4)))
        return self


# ═══════════════ pontos: ciano (grupo) e âmbar (crista) ═══════════════
def dot_m(cor, r=0.085):
    d = Dot(radius=r, color=cor).set_stroke(PEG, 1.2)
    d.set_z_index(30)
    return d


class Pontos(VGroup):
    """Ciano: centro_grupo() de cada trem (máximo calculado de |ψ|), abaixo do trem; âmbar: SeguidorCrista quadro a quadro,
    acima da crista; apaga com anel âmbar fino que se desfaz em 0,4 s quando a crista cai abaixo de 18 % do máximo do trem.
    auto=(x_entra, desloc): cada trem ganha um âmbar ao entrar (centro passa de x_entra), na crista mais perto de centro+desloc."""

    def __init__(self, cena, cad, vph, ntrens=1, auto=None, ciano=True, dy_c=0.25, dy_a=0.22, r=0.085, vert=False,
                 nome="", apaga=0.18, x_lim=None, auto_de=0):
        super().__init__()
        self._c = (lambda c_: (lambda: c_))(cena)
        self.cad, self.vph, self.auto, self.dy_c, self.dy_a, self.r, self.nome, self.apaga = cad, vph, auto, dy_c, dy_a, r, nome, apaga
        self.cianos = VGroup(*[dot_m(CIA, r) for _ in range(ntrens)]) if ciano else VGroup()
        self.verts = VGroup(*[DashedLine(ORIGIN, UP, dash_length=0.06, dashed_ratio=0.45).set_stroke(CIA, 1.1, 0) for _ in range(ntrens)]) if vert else VGroup()
        self.ambs = []            # dicts: x, i, vivo, dot, nasc, morte, anel
        self.gA = VGroup()
        self.ja_auto = set()
        self.al = ValueTracker(1.0)
        self.on_c = ValueTracker(1.0 if ciano else 0.0)
        self.t_ult = None
        self.x_lim = x_lim
        self.auto_de = auto_de
        self.add(self.verts, self.cianos, self.gA)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def env_i(self, envs, i):
        return envs[i] if i < len(envs) else None

    def xc_i(self, i):
        t, xs, y, envs, yd, yb = self.cad.ult
        e = self.env_i(envs, i)
        return None if e is None else (centro_v(xs, e), float(e.max()))

    def nasce(self, i, x_hint, nota="", vph=None):
        """Ponto âmbar novo na crista do trem i mais perto de x_hint (m)."""
        t, xs, y, envs, yd, yb = self.cad.ult
        xc, hc = cristas_v(xs, y, x_hint - 0.6, x_hint + 0.6)
        if not len(xc):
            print(f"[ambar] sem crista perto de {x_hint:.2f} m")
            return None
        j = int(np.argmin(np.abs(xc - x_hint)))
        d = dot_m(ANG, self.r)
        a = dict(x=float(xc[j]), i=i, vivo=True, dot=d, nasc=self._c().tc(), morte=None, anel=None, h=float(hc[j]),
                 vph=self.vph if vph is None else vph)
        self.ambs.append(a)
        self.gA.add(d)
        c_ = self._c()
        print(f"[ambar-nasce] {c_.lote} {c_._aid} {c_.t:.2f} trem {i} x={a['x']:.3f} m (pedido {x_hint:.2f}) {nota}")
        self._pos(a)
        return a

    def _pos(self, a):
        cad = self.cad
        X_ = float(cad.X(a["x"]))
        Y_ = float(cad.Y(a["h"])) + self.dy_a
        a["dot"].move_to(P3(X_, Y_))
        return X_, Y_

    def atualiza(self):
        cad = self.cad
        t, xs, y, envs, yd, yb = cad.ult
        c_ = self._c()
        tc = c_.tc() if c_ is not None else 0.0
        dt = 0.0 if self.t_ult is None else t - self.t_ult
        if dt < -1e-6:                       # a experiência recomeçou: os pontos nascem de novo
            for a in list(self.ambs):
                self.gA.remove(a["dot"])
                if a["anel"] is not None:
                    self.gA.remove(a["anel"])
            self.ambs.clear()
            self.ja_auto.clear()
            dt = 0.0
        novo_q = self.t_ult is None or abs(dt) > 1e-9
        self.t_ult = t
        M = cad.pal.metros
        al = self.al.get_value() * float(np.clip((cad.cf.get_value() - 0.6) / 0.4, 0.0, 1.0)) * cad.al.get_value()
        q = int(round(tc * FPS))
        log = self.nome and c_ is not None and getattr(c_, "_em_play", False) and c_._din_q.get("P" + self.nome) != q
        if log:
            c_._din_q["P" + self.nome] = q
        # ciano
        for i, d in enumerate(self.cianos):
            e = self.env_i(envs, i)
            if e is None or e.max() < 0.15 * cad.mot.amp:
                d.set_opacity(0)
                if len(self.verts):
                    self.verts[i].set_stroke(opacity=0)
                continue
            xc = centro_v(xs, e)
            op = float(np.clip((xc + 0.15) / 0.35, 0, 1) * np.clip((M + 0.15 - xc) / 0.35, 0, 1)) * al * self.on_c.get_value()
            yc = float(cad.Y(-e.max())) - self.dy_c
            d.move_to(P3(float(cad.X(xc)), yc)).set_opacity(op)
            d.set_stroke(PEG, 1.2, op)
            if len(self.verts):
                self.verts[i].put_start_and_end_on(P3(float(cad.X(xc)), yc + 0.12), P3(float(cad.X(xc)), float(cad.Y(e.max())) + 0.12))
                self.verts[i].set_stroke(CIA, 1.1, 0.6 * op)
            if self.auto and i >= self.auto_de and i not in self.ja_auto and xc >= self.auto[0] and xc < M:
                self.ja_auto.add(i)
                self.nasce(i, xc + self.auto[1], "auto")
            if log and 0 <= xc <= M:
                c_.log_din.append(("ciano", c_.lote, c_._aid, q, self.nome, r4(t, 5), i, r4(xc, 5)))
        # âmbar
        for a in list(self.ambs):
            d = a["dot"]
            if a["vivo"] and novo_q:
                e = self.env_i(envs, a["i"])
                emax = float(e.max()) if e is not None else float(np.abs(y).max())
                alvo = a["x"] + a["vph"] * dt
                xc_, hc_ = cristas_v(xs, y, alvo - 0.35, alvo + 0.35)
                if not len(xc_):
                    a["vivo"] = False
                else:
                    j = int(np.argmin(np.abs(xc_ - alvo)))
                    a["x"], a["h"] = float(xc_[j]), float(hc_[j])
                    if a["h"] < self.apaga * emax:
                        a["vivo"] = False
                if not a["vivo"] and not (-0.05 <= a["x"] <= M + 0.05):
                    a["morte"] = tc
                    self.gA.remove(d)
                    self.ambs.remove(a)
                    continue
                if not a["vivo"]:
                    a["morte"] = tc
                    X_, Y_ = self._pos(a)
                    an = Circle(radius=self.r).set_stroke(ANG, 2.0, 0.85).set_fill(opacity=0).move_to(P3(X_, Y_)).set_z_index(29)
                    a["anel"] = an
                    self.gA.add(an)
                    print(f"[ambar-morre] {c_.lote} {c_._aid} {c_.t:.2f} trem {a['i']} x={a['x']:.3f} m")
            if a["vivo"]:
                X_, Y_ = self._pos(a)
                u = min(1.0, (tc - a["nasc"]) / 0.3)
                fora = 1.0 if (-0.05 <= a["x"] <= M + 0.05) else 0.0
                if self.x_lim is not None and a["x"] > self.x_lim:
                    fora = 0.0
                d.set_opacity(al * fora).set_stroke(PEG, 1.2, al * fora)
                d.scale_to_fit_width(2 * self.r * max(0.05, u * u * (3 - 2 * u)))
                if log and fora:
                    c_.log_din.append(("ambar", c_.lote, c_._aid, q, self.nome, r4(t, 5), a["i"], r4(a["x"], 5), id(a) % 100000))
                if a["x"] > M + 1.0:
                    a["vivo"] = False
                    a["morte"] = tc - 1.0
            else:
                u = (tc - a["morte"]) / 0.4
                d.set_opacity(al * max(0.0, 1 - u / 0.4))
                if a["anel"] is not None:
                    if u >= 1:
                        self.gA.remove(a["anel"], d)
                        self.ambs.remove(a)
                    else:
                        a["anel"].set_width(2 * (self.r + 0.17 * u)).set_stroke(ANG, 2.0, 0.85 * (1 - u) * al)
                else:
                    self.gA.remove(d)
                    self.ambs.remove(a)
        return self

    def visivel(self, kind="ciano"):
        """(x, y) do ciano mais perto do meio do palco ou do âmbar vivo mais recente (para rótulos presos)."""
        M = self.cad.pal.metros
        if kind == "ciano":
            best = None
            for d in self.cianos:
                if d.get_fill_opacity() > 0.3:
                    x = d.get_center()[0]
                    k = abs(x - float(self.cad.X(M / 2)))
                    if best is None or k < best[0]:
                        best = (k, d)
            return None if best is None else best[1]
        vivos = [a for a in self.ambs if a["vivo"] and a["dot"].get_fill_opacity() > 0.3]
        return vivos[-1]["dot"] if vivos else None


def preve_morte(mot, i, t0, x_cands, vph, apaga=0.18, tmax=14.0, dt=1 / 15):
    """Para cada crista candidata (x em t0), segue quadro a quadro como o SeguidorCrista e devolve [(x0, t_morte, x_morte)]."""
    out = []
    for x0 in x_cands:
        x, t, ok = x0, t0, True
        while t < t0 + tmax:
            t += dt
            xs, y, envs, yd = mot.em(t)
            e = envs[i] if i < len(envs) else None
            emax = float(e.max()) if e is not None else float(np.abs(y).max())
            xc_, hc_ = cristas_v(xs, y, x + vph * dt - 0.35, x + vph * dt + 0.35)
            if not len(xc_):
                break
            j = int(np.argmin(np.abs(xc_ - (x + vph * dt))))
            x, h = float(xc_[j]), float(hc_[j])
            if h < apaga * emax:
                break
        out.append((x0, t, x))
    return out


def cristas_do_trem(mot, i, t, larg=1.0):
    xs, y, envs, yd = mot.em(t)
    xc = centro_v(xs, envs[i])
    xcs, hcs = cristas_v(xs, y, xc - larg, xc + larg)
    return xc, xcs, hcs


def rotulo_preso(pts, kind, pares, dy, size=20):
    """Rótulo (MathTex) que anda preso a um ponto (ciano ou âmbar); some quando não há ponto."""
    r = Fm(pares, size=size, caneta=False)
    r._coluna = False

    def up(m):
        d = pts.visivel(kind)
        if d is None:
            m.set_opacity(0)
            return
        m.move_to(d.get_center() + UP * dy)
        m.set_opacity(min(1.0, d.get_fill_opacity()))
    r.add_updater(up)
    up(r)
    return r


# ═══════════════ painel ω × k ═══════════════
class PainelWK(VGroup):
    """Painel ω × k sobre a retícula do fundo (sem grade própria): origem num cruzamento, k até 31,4 rad/m em L u,
    ω = 20 rad/s a 2,0·esc u acima do eixo (cruzamento inteiro da retícula quando esc = 1)."""

    def __init__(self, ox=-7.0, oy=-3.0, esc=1.0, L=None, marcas=True, vinte=True, rotulos=True, h20=None):
        super().__init__()
        self.ox, self.oy, self.esc = ox, oy, esc
        self.PL = L or 6.0 * esc
        self.h20 = 2.0 * esc if h20 is None else h20
        self.PH = self.h20 + 0.2 * esc
        self.grade = VGroup()
        ax = VGroup(seg((ox, oy), (ox + self.PL + 0.12, oy), DIM, 1.8),
                    SetaF((ox + self.PL + 0.05, oy), (ox + self.PL + 0.26, oy), DIM, w=1.8, ponta=0.14, larg=0.11),
                    seg((ox, oy), (ox, oy + self.PH + 0.08), DIM, 1.8),
                    SetaF((ox, oy + self.PH + 0.02), (ox, oy + self.PH + 0.22), DIM, w=1.8, ponta=0.14, larg=0.11))
        for x in ax.get_family():
            x._eixo = True
        self.eixos = ax
        s = esc ** 0.5
        self.rots = VGroup()
        if rotulos:
            rk = Fm([k_], size=max(20, 26 * s), caneta=False)
            poe_em(rk, ox + self.PL + 0.36, oy - 0.10, "left")
            rw = Fm([om_], size=max(20, 26 * s), caneta=False)
            poe_em(rw, ox + 0.14, oy + self.PH + 0.16, "left")
            for m in (rk, rw):
                m._coluna = False
            self.rots.add(rk, rw)
        self.marcas = VGroup()
        if marcas:
            for kv, lb in ((KPI / 2, "15,7"), (KPI, "31,4")):
                xx = float(self.kx(kv))
                self.marcas.add(seg((xx, oy - 0.06), (xx, oy + 0.06), DIM, 1.4))
                t = ta(lb, 14, WH, bold=False, minimo=17.0).move_to(P3(xx, oy - 0.30))
                t._coluna = False
                self.marcas.add(t)
        if vinte:
            t = ta("20", 14, WH, bold=False, minimo=17.0)
            t.move_to(P3(ox - 0.12 - t.width / 2, float(self.wy(20))))
            t._coluna = False
            self.marcas.add(t)
        self.add(self.grade, self.eixos, self.rots, self.marcas)

    def kx(self, k):
        return self.ox + np.asarray(k, float) / KPI * self.PL

    def wy(self, w):
        return self.oy + np.asarray(w, float) / 20.0 * self.h20

    def P(self, k, w):
        return P3(float(self.kx(k)), float(self.wy(w)))

    def entra(self, ritmo=0.4):
        return [*E(self.eixos, ritmo=ritmo), *E(self.rots, ritmo=ritmo), *E(self.marcas, ritmo=ritmo)]

    def arco(self, tau, w=None, kmax=KPI):
        return curva_cursor(lambda k: float(wc(k)), tau, self.ox, self.oy, self.PL / KPI, self.h20 / 20.0, VEL, kmax,
                            w=(3.6 * self.esc ** 0.5) if w is None else w, n=300)

    def arco_pronto(self, w=None):
        kk = np.linspace(0, KPI, 300)
        return pc(self.kx(kk), self.wy(wc(kk)), VEL, w=(3.6 * self.esc ** 0.5) if w is None else w)

    def reta_lisa(self, kmax=23.0, op=0.8):
        return DashedLine(self.P(0, 0), self.P(kmax, V * kmax), dash_length=0.11, dashed_ratio=0.55,
                          stroke_width=1.7, color=WH).set_stroke(opacity=op)

    def teto(self):
        return DashedLine(self.P(0, 20), self.P(KPI, 20), dash_length=0.07, dashed_ratio=0.5, stroke_width=1.3,
                          color=WH).set_stroke(opacity=0.6)

    def reta(self, k0, w0, k1, w1, cor, w=2.4):
        return Line(self.P(k0, w0), self.P(k1, w1), stroke_width=w, color=cor)

    def triang(self, k0, w0, dk, incl, cor, w=1.3):
        a, b = self.P(k0, w0), self.P(k0 + dk, w0)
        c = self.P(k0 + dk, w0 + incl * dk)
        return VMobject().set_points_as_corners([a, b, c]).set_stroke(cor, w)


def cursor_k(pn, tau, kmax=KPI, cor=VEL):
    ln = Line(pn.P(0, 0), pn.P(0, 20)).set_stroke(cor, 1.2, 0)

    def up(m):
        kk = min(kmax, max(0.0, tau()))
        m.put_start_and_end_on(pn.P(kk, 0) + DOWN * 0.04, pn.P(kk, 20.5))
        m.set_stroke(cor, 1.2, 0.5 if 1e-3 < kk < kmax - 1e-3 else 0.0)
    ln.add_updater(up)
    up(ln)
    return ln


# ═══════════════ cartão e mini-cartão ENSINO MÉDIO ═══════════════
MINI = (5.2, -2.35, 2.38, 1.24)            # x0, topo, largura, altura (base −3,59)


def cartao_em(mini=False):
    """Cartão ENSINO MÉDIO: grande centrado em (3,5; 0,3) ou mini no slot x 5,2–7,58, topo −2,35 (texto ≥ 14 px)."""
    if mini:
        x0, top, w, h = MINI
        sz1, sz2, tt = 19.0, 15.0, 12.0
        yt, y1, y2 = top - 0.22, top - 0.66, top - 1.02
        xl = x0 + 0.20
    else:
        x0, top, w, h = 1.4, 1.6, 4.2, 2.6
        sz1, sz2, tt = 40.0, 28.0, 15.5
        yt, y1, y2 = 1.25, 0.40, -0.58
        xl = None
    box = RoundedRectangle(corner_radius=0.10, width=w, height=h).set_stroke(GEO, 1.6).set_fill(CARD, 0.96)
    box.move_to(P3(x0 + w / 2, top - h / 2))
    tit = txt("ENSINO MÉDIO", tt, GEO, up=False)
    poe_em(tit, x0 + (0.18 if mini else 0.25), yt - 0.06, "left")
    l1 = Fm([v_, "=", la_, r"\,", ("f", VEL)], size=sz1, caneta=False)
    l2 = linha([v_, ("@ SÓ DEPENDE DO MEIO", WH)], size=sz2 * 1.05, tsize=sz2 * (0.62 if not mini else 0.66), caneta=False)
    if mini:
        poe_em(l1, xl, y1 - 0.08, "left")
        poe_em(l2, xl, y2 - 0.08, "left")
    else:
        centro(l1, 3.5, y1)
        centro(l2, 3.5, y2)
    for m in (tit, l1, l2):
        for x in m.get_family():
            x._mini_cartao = True
            x._coluna = False
    g = VGroup(box, tit, l1, l2)
    g.set_z_index(25)
    for m in (tit, l1, l2):
        m.set_z_index(26)
    return g


# ═══════════════ cena com relógio físico ═══════════════
def canto_m(s):
    """Título do canto; 'λ' vira MathTex (a Space Grotesk não tem λ)."""
    if "λ" not in s:
        return txt(s, 20.5, color=WH, bold=True)
    a, b = s.split("λ", 1)
    pares = [("@" + a.rstrip(), WH), la_] + ([("@" + b, WH)] if b.strip() else [])
    g = linha(pares, size=30, tsize=20.5, caneta=True)
    g._sz = 20.5
    g._txt = s
    return g


class C90P(C90):
    def setup_base(self):
        super().setup_base()
        self._din_q = {}

    def titulo(self, s, rt=0.45, up=True, extra=()):
        novo = self._canto(canto_m(s), 3.75)
        if self.h2 is not None:
            cn = caneta(pend_txt(novo), atraso=0.0, ritmo=0.18)
            cn.atraso, cn.tot = 0.30 * cn.tot, 1.30 * cn.tot
            self.play(FadeOut(self.h2, rate_func=lambda a: min(1.0, 5 * a)), cn, *extra, run_time=rt)
            self.remove(self.h2)
        else:
            self.play(caneta(pend_txt(novo), ritmo=0.18), *extra, run_time=rt)
        self.h2 = novo
        print(f"[canto] {self.lote} {self._aid} {self.t:.2f} {s}")

    def tq(self, i=None):
        return round(self.tb(i) * FPS) / FPS

    def congela(self, rel, em=None):
        a = rel()
        rel.para(em=em)
        print(f"[congela] {self.lote} {self._aid} {self.t:.2f} t={rel():.3f} (pedido {a:.3f})")

    def solta(self, rel):
        rel.liga()
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} relógio volta a andar em t={rel():.3f}")

    def titulo_e(self, s, *ms, ritmo=None, reserva=0.15, extra=(), antes=()):
        """Título do canto junto com a 1ª linha (gatilho no 1º quadro da âncora); 'antes' roda primeiro em 0,5 s."""
        if antes:
            self.play(*antes, run_time=0.5)
        novo = self._canto(canto_m(s), 3.75)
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

    def moldura_de(self, m, cor=TURQ, pad=(0.15, 0.12), rt=0.5):
        mo = moldura(m.get_left()[0] - pad[0], m.get_bottom()[1] - pad[1], m.get_right()[0] + pad[0], m.get_top()[1] + pad[1], cor=cor)
        self.play(Create(mo), run_time=rt)
        return mo

    def fecha_lote(self, ref):
        """Grava o relógio da corda no fim do lote (o lote seguinte continua do mesmo instante)."""
        if os.environ.get("SO_AUDITORIA") == "1":
            d = AQUI / "qa_ped"
            d.mkdir(parents=True, exist_ok=True)
            (d / f"{self.lote}_rel_fim.json").write_text(json.dumps({"rel": ref}), encoding="utf-8")


def rel_de(lote, padrao):
    rf = AQUI / "qa_ped" / f"{lote}_rel_fim.json"
    return json.loads(rf.read_text(encoding="utf-8"))["rel"] if rf.exists() else padrao


def Lc(pares, y, x=COLX, size=M_COL):
    return poe(linha(pares, size=size), y, x)


def Lcent(pares, y, x=0.0, size=M_COL, tsize=T_COL):
    m = linha(pares, size=size, tsize=tsize)
    return centro(m, x, y)
