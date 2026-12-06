"""yt_0089 · FÍSICA II · EP. 17 · aparato do vídeo (sobre o kit k89/p89/a89 copiado do yt_0088).
Cordas de três espessuras com emenda, parede/haste/anel e corda de mentira, solução exata (pulso gaussiano e senoide com
frente), mão sem degrau, zooms circulares, painel com rolagem, barra de potência, mini-cartão de dois slots."""
from a89 import *  # noqa: F401,F403
from a89 import _casa, _base_y  # noqa: F401

ZC = "#FFB3D1"                 # impedância Z (rosa-claro, a única cor nova do vídeo)
XR, XT = X1, X2                # A_r laranja-claro, A_t laranja-escuro
CI = "#35D9FF"
PILULA = "#06161F"
ZOOM_F = "#06161F"

TIT = {
    "A1": "RETOMADA: O QUE A GENTE JÁ TEM", "R1": "O QUE O ENSINO MÉDIO JÁ DIZ",
    "B1-1": "PONTA PRESA: A CORDA DE MENTIRA", "B1-2": "PONTA SOLTA: O ANEL NA HASTE",
    "B2-1": "A EMENDA: DUAS CONDIÇÕES", "B2-2": "IMPEDÂNCIA: QUANTO A CORDA EMPURRA DE VOLTA",
    "B2-3": "A FREQUÊNCIA FICA, O COMPRIMENTO DE ONDA MUDA", "B2-4": "QUANTO VOLTA, QUANTO PASSA",
    "B2-5": "OS NÚMEROS E OS EXTREMOS", "B2-6": "A ENERGIA CONFERE",
    "B3-1": "DA CORDA PARA A ÁGUA: FRENTES DE ONDA", "B3-2": "A ENERGIA SE ESPALHA",
    "B3-3": "REFLEXÃO NUMA PAREDE: AS CRISTAS CASAM", "B3-4": "REFRAÇÃO: A FAIXA RASA",
    "B3-5": "DUAS FONTES: ONDE A ÁGUA FICA PARADA", "S1": "SÍNTESE", "S2": "",
}
LEG10 = "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×"
LEG8 = "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 8×"
LEG5 = "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 5×"

# ═══════════════ física congelada (§3) ═══════════════
A0, LP = 0.050, 0.35
FT0, MU0, V0, Z0 = 2.0, 2.0, 1.0, 2.0
OM = math.pi
CORDAS = {
    "media": dict(mu=2.0, v=1.0, Z=2.0, r=0.085, w=2.2, bw=1.4),
    "pesada": dict(mu=8.0, v=0.5, Z=4.0, r=0.112, w=3.8, bw=2.1),
    "leve": dict(mu=0.5, v=2.0, Z=1.0, r=0.058, w=1.05, bw=1.0),
}


def coef(tipo):
    Z2 = CORDAS[tipo]["Z"]
    return (Z0 - Z2) / (Z0 + Z2), 2 * Z0 / (Z0 + Z2)


def gp(s, A=A0, L=LP):
    s = np.asarray(s, float)
    return A * np.exp(-(s / L) ** 2)


def chegadas(t_ref, P, n_antes=8, n_depois=0):
    """Instantes de chegada de um trem de pulsos (período P) com um pulso chegando em t_ref."""
    return [t_ref + k * P for k in range(-n_antes, n_depois + 1)]


def y_emenda_pulsos(tipo, cheg, A=A0, L=LP):
    """y(x, t) exato de um trem de pulsos gaussianos chegando à emenda (x = 0) nos instantes cheg."""
    v2 = CORDAS[tipo]["v"]
    rho, tau = coef(tipo)
    cheg = np.asarray(cheg, float)

    def f(xs, t):
        xs = np.asarray(xs, float)
        out = np.zeros_like(xs)
        esq, dir_ = xs < 0, xs >= 0
        for tc in cheg:
            tt = t - tc
            out = out + np.where(esq, gp(xs - V0 * tt, A, L) + rho * gp(-xs - V0 * tt, A, L),
                                 tau * gp((V0 / v2) * xs - V0 * tt, A, L))
        return out
    f.spec = dict(k="emenda_pulsos", tipo=tipo, cheg=[float(c) for c in cheg], A=A, L=L)
    return f


def y_ponta_pulsos(cheg, solta=False, A=A0, L=LP, continua=True):
    """Ponta em x = 0 (x < 0 é a corda real): presa y = f(x − vt) − f(−x − vt), solta com +. Para x > 0 a mesma fórmula
    continua (a corda de mentira, sem quina na ponta)."""
    sg = 1.0 if solta else -1.0
    cheg = np.asarray(cheg, float)

    def f(xs, t):
        xs = np.asarray(xs, float)
        out = np.zeros_like(xs)
        for tc in cheg:
            tt = t - tc
            out = out + gp(xs - V0 * tt, A, L) + sg * gp(-xs - V0 * tt, A, L)
        return out
    f.spec = dict(k="ponta_pulsos", solta=solta, cheg=[float(c) for c in cheg], A=A, L=L)
    return f


def y_imagem(cheg, solta=False, A=A0, L=LP):
    """Só o pulso-imagem g(x + vt) (o que vem pela corda de mentira)."""
    sg = 1.0 if solta else -1.0
    cheg = np.asarray(cheg, float)

    def f(xs, t):
        xs = np.asarray(xs, float)
        return sum(sg * gp(-xs - V0 * (t - tc), A, L) for tc in cheg)
    return f


def y_emenda_seno(tipo, A=A0):
    """Senoide com frente: incidente chega ao nó em t = 0 (antes, a direita está reta); refletida nasce no nó.
    y_i = A sen(ωt − k₁x) (x ≤ v₁t) · y_r = ρA sen(ωt + k₁x) (x ≥ −v₁t, t > 0) · y_t = τA sen(ωt − k₂x) (0 < x ≤ v₂t)."""
    v2 = CORDAS[tipo]["v"]
    rho, tau = coef(tipo)
    k1, k2 = OM / V0, OM / v2

    def f(xs, t):
        xs = np.asarray(xs, float)
        yi = np.where(xs <= V0 * t, A * np.sin(OM * t - k1 * xs), 0.0)
        yr = np.where((xs >= -V0 * t) & (t > 0), rho * A * np.sin(OM * t + k1 * xs), 0.0)
        yt = np.where((xs <= v2 * t) & (t > 0), tau * A * np.sin(OM * t - k2 * xs), 0.0)
        return np.where(xs < 0, yi + yr, yt)
    f.spec = dict(k="emenda_seno", tipo=tipo, A=A)
    return f


def partes_seno(tipo, A=A0):
    """(y_i, y_r, y_t) separadas, com as mesmas frentes (para as parcelas tracejadas do B2-4)."""
    v2 = CORDAS[tipo]["v"]
    rho, tau = coef(tipo)
    k1, k2 = OM / V0, OM / v2
    yi = lambda xs, t: np.where(np.asarray(xs) <= V0 * t, A * np.sin(OM * t - k1 * np.asarray(xs)), 0.0)
    yr = lambda xs, t: np.where((np.asarray(xs) >= -V0 * t) & (t > 0), rho * A * np.sin(OM * t + k1 * np.asarray(xs)), 0.0)
    yt = lambda xs, t: np.where((np.asarray(xs) <= v2 * t) & (t > 0), tau * A * np.sin(OM * t - k2 * np.asarray(xs)), 0.0)
    return yi, yr, yt


def y_mao(A=A0, v=V0):
    """Mão em u = 0 (u = distância à mão): y = A sen(ω(t − u/v)) para 0 ≤ u ≤ vt, 0 adiante (frente inclinada, sem degrau)."""
    def f(us, t):
        us = np.asarray(us, float)
        return np.where((us <= v * t) & (t > 0), A * np.sin(OM * (t - us / v)), 0.0)
    f.spec = dict(k="mao", A=A, v=v)
    return f


def vy_mao(t, A=A0):
    return np.where(np.asarray(t) > 0, A * OM * np.cos(OM * np.asarray(t)), 0.0)


# ═══════════════ desenho: contas, fios, emenda ═══════════════
def _contas(xs, r, bw):
    cs = VGroup(*[Circle(radius=r).set_fill(CONTA, 1).set_stroke(MAS, bw) for _ in xs])
    br = VGroup(*[Arc(radius=r * 0.62, start_angle=1.9, angle=1.0).set_stroke("#AEBBD0", max(0.7, 0.75 * bw), 0.5) for _ in xs])
    return cs, br


class CordaE(VGroup):
    """Corda de contas vista de cima com emenda em x = 0 (m). Tela: X = xe + sx·x, Y = yc + sy·y.
    esq/dir: 'media' | 'pesada' | 'leve' | None. A espessura (fio, raio e borda das contas) é a única pista da massa.
    no_: desenha o nó GEO na emenda. yfun(xs, t) em metros; rel() = t físico."""

    def __init__(self, cena, yfun, rel, xe, sx, yc, sy, m0, m1, esq="media", dir_="pesada", passo=1 / 6, nome="",
                 no_=True, n_fio=520, escala_r=1.0, rotulo_no=True, rep=True, fade_u=0.0):
        super().__init__()
        self.fade_u = fade_u
        self._c = (lambda c_: (lambda: c_))(cena)
        self._yf = (lambda f_: (lambda: f_))(yfun)
        self._rel = (lambda f_: (lambda: f_))(rel)
        self.xe, self.sx, self.yc, self.sy, self.m0, self.m1, self.nome = xe, sx, yc, sy, m0, m1, nome
        self.al = ValueTracker(1.0)
        self.cf = ValueTracker(1.0)          # fração nascida (da esquerda para a direita)
        self.segs = []
        for lado, tipo in (("e", esq), ("d", dir_)):
            if tipo is None:
                continue
            st = CORDAS[tipo]
            if lado == "e":
                n = int(math.floor(-m0 / passo + 1e-9))
                xs = -passo * np.arange(n, 0, -1)
                xf = np.linspace(m0, 0.0, n_fio // 2)
            else:
                n = int(math.floor(m1 / passo + 1e-9))
                xs = passo * np.arange(1, n + 1)
                xf = np.linspace(0.0, m1, n_fio // 2)
            if lado == "e" and dir_ is not None and not no_:
                xs = np.r_[xs, 0.0]
            fio = VMobject().set_stroke(STEEL, st["w"])
            fio.joint_type = LineJointType.ROUND
            cs, br = _contas(xs, st["r"] * escala_r, st["bw"])
            self.segs.append(dict(tipo=tipo, xs=xs, xf=xf, fio=fio, cs=cs, br=br))
        self.rep = tracejado((self.X(m0), yc), (self.X(m1 if dir_ else 0.0), yc), WH, 1.0, 0.28, dash=0.12) if rep else VMobject()
        self.add(self.rep)
        for s in self.segs:
            self.add(s["fio"])
        for s in self.segs:
            self.add(s["cs"], s["br"])
        self.no = VGroup()
        if no_ and esq and dir_:
            self.no = VGroup(Circle(radius=0.085).set_fill("#C9D6E8", 1).set_stroke(GEO, 1.6),
                             Circle(radius=0.03).set_fill(GEO, 1).set_stroke(width=0))
            self.add(self.no)
        self.xc_all = np.concatenate([s["xs"] for s in self.segs]) if self.segs else np.zeros(0)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    @property
    def rel(self):
        return self._rel()

    def X(self, xm):
        return self.xe + self.sx * np.asarray(xm, float)

    def Y(self, ym):
        return self.yc + self.sy * np.asarray(ym, float)

    def ys(self, xs, t=None):
        return self._yf()(np.asarray(xs, float), self.rel() if t is None else t)

    def pt(self, xm, t=None):
        return P3(float(self.X(xm)), float(self.Y(self.ys(np.array([float(xm)]), t)[0])))

    def anel(self, xm, cor=ANG, w=2.4, r=None):
        c = Circle(radius=(r or 0.19)).set_stroke(cor, w).set_fill(opacity=0)
        cd = self

        def up(m):
            m.move_to(cd.pt(xm))
        c.add_updater(up)
        up(c)
        return c

    def atualiza(self):
        a = self.al.get_value()
        t = self.rel()
        cf = self.cf.get_value()
        xlim = self.m0 + (self.m1 - self.m0) * cf
        yv_log, yc_log, xc_log = [], [], []
        for s in self.segs:
            xf = s["xf"]
            kk = xf <= xlim + 1e-9
            if kk.sum() >= 2 and cf > 0.002:
                yy = self.Y(self.ys(xf[kk], t))
                s["fio"].set_points_as_corners([P3(x, y) for x, y in zip(self.X(xf[kk]), yy)])
                if self.fade_u > 0:
                    # v-final: as pontas esmaecem em fade_u (u) para o pulso não ser cortado por uma borda dura
                    L_ = float(self.X(self.m1) - self.X(self.m0))
                    xx_ = np.linspace(0.0, 1.0, 40)
                    g_ = np.minimum(np.clip(xx_ * L_ / self.fade_u, 0, 1), np.clip((1 - xx_) * L_ / self.fade_u, 0, 1))
                    s["fio"].set_stroke(STEEL, opacity=[float(v) * a for v in g_])
                else:
                    s["fio"].set_stroke(STEEL, opacity=a)
            else:
                s["fio"].set_points_as_corners([P3(self.X(xf[0]), self.yc), P3(self.X(xf[0]) + 1e-4, self.yc)]).set_stroke(opacity=0)
            yv = self.ys(s["xs"], t)
            Yc, Xc = self.Y(yv), self.X(s["xs"])
            for i, (c, b) in enumerate(zip(s["cs"], s["br"])):
                vis = a * float(np.clip((xlim - s["xs"][i]) / 0.08 + 0.5, 0.0, 1.0))
                if self.fade_u > 0:
                    vis *= float(np.clip(min(Xc[i] - self.X(self.m0), self.X(self.m1) - Xc[i]) / self.fade_u, 0.0, 1.0))
                c.move_to(P3(Xc[i], Yc[i]))
                c.set_fill(CONTA, vis).set_stroke(opacity=vis)
                b.move_arc_center_to(P3(Xc[i], Yc[i]))
                b.set_stroke(opacity=0.5 * vis)
            yv_log += list(yv)
            yc_log += list(Yc)
            xc_log += list(Xc)
        if len(self.no):
            p = self.pt(0.0, t)
            self.no.move_to(p)
            vis = a * float(np.clip((xlim - 0.0) / 0.08 + 0.5, 0.0, 1.0))
            self.no[0].set_fill(opacity=vis).set_stroke(opacity=vis)
            self.no[1].set_fill(opacity=vis)
        self.rep.set_stroke(opacity=0.28 * a * float(min(1.0, 3 * cf)))
        c_ = self._c()
        if self.nome and c_ is not None and getattr(c_, "_em_play", False):
            q = int(round(c_.tc() * FPS))
            if not getattr(self, "_esp_ok", False):
                sp = getattr(self._yf(), "spec", None)
                c_.esp_log.append(dict(nome=self.nome, spec=sp, xe=self.xe, sx=self.sx, yc=self.yc, sy=self.sy,
                                       xs=[r4(x, 5) for x in self.xc_all]))
                self._esp_ok = True
            if not c_.log_din or c_.log_din[-1][1] != q or c_.log_din[-1][2] != self.nome:
                c_.log_din.append((c_.lote, q, self.nome, r4(t, 5), [r4(v, 6) for v in yv_log], [r4(p, 4) for p in yc_log],
                                   [r4(p, 4) for p in xc_log], None))
        return self


def nasce(cd, rt=None):
    cd.cf.set_value(0.0)
    cd.atualiza()
    return cd.cf.animate(rate_func=linear).set_value(1.0)


class CurvaF(VMobject):
    """Curva viva y(x, t) da corda cd entre xa e xb (m), contínua ou tracejada, com opacidade por tracker."""

    def __init__(self, cd, fun, xa, xb, cor, w=1.8, op=1.0, dash=None, n=240, mask=None, yc=None, sy=None):
        super().__init__()
        self.yc_f, self.sy_f = yc, sy
        self._cd = (lambda c_: (lambda: c_))(cd)
        self.fun, self.cor, self.w, self.op, self.dash = fun, cor, w, op, dash
        self.xs = np.linspace(xa, xb, n)
        self.al = ValueTracker(1.0)
        self.mask = mask
        self.joint_type = LineJointType.ROUND
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        cd = self._cd()
        t = cd.rel()
        ys = self.fun(self.xs, t)
        X = cd.X(self.xs)
        Y = cd.Y(ys) if self.yc_f is None else self.yc_f + self.sy_f * np.asarray(ys)
        ok = np.ones(len(X), bool) if self.mask is None else self.mask(self.xs, t)
        segs, cur = [], []
        for i in range(len(X)):
            if ok[i]:
                cur.append((X[i], Y[i]))
            elif cur:
                segs.append(cur)
                cur = []
        if cur:
            segs.append(cur)
        self.clear_points()
        first = True
        dl, gap = (self.dash or (0, 0))
        for sg in segs:
            if len(sg) < 2:
                continue
            p = np.array(sg)
            if not self.dash:
                pieces = [p]
            else:
                s = np.r_[0, np.cumsum(np.hypot(np.diff(p[:, 0]), np.diff(p[:, 1])))]
                pieces, a_ = [], 0.0
                while a_ < s[-1] - 1e-6:
                    b_ = min(s[-1], a_ + dl)
                    tt = np.linspace(a_, b_, 5)
                    pieces.append(np.column_stack([np.interp(tt, s, p[:, 0]), np.interp(tt, s, p[:, 1])]))
                    a_ += dl + gap
            for q in pieces:
                if first:
                    self.set_points_as_corners([P3(x, y) for x, y in q])
                    first = False
                else:
                    self.start_new_path(P3(q[0][0], q[0][1]))
                    self.add_points_as_corners([P3(x, y) for x, y in q[1:]])
        if first:
            self.set_points_as_corners([P3(0, 0), P3(1e-4, 0)])
            self.set_stroke(self.cor, self.w, 0)
            return self
        self.set_stroke(self.cor, self.w, self.op * self.al.get_value())
        return self


def legenda(s, x=-7.0, y=-3.1):
    return leg(s, x, y)


def rotulo_mu(pares, x, y, size=24):
    r = Fm(pares, size=size, caneta=False)
    r.move_to(P3(x, y))
    r._coluna = False
    return r


def setaT(x, y, dx, cor=FC, w=3.0):
    return SetaF((x, y), (x + dx, y), cor, w=w, ponta=0.17, larg=0.14)


def seta_dupla_v(x, y0, y1, cor, w=2.2):
    s1 = SetaF((x, (y0 + y1) / 2), (x, y1), cor, w=w, ponta=0.13, larg=0.11)
    s2 = SetaF((x, (y0 + y1) / 2), (x, y0), cor, w=w, ponta=0.13, larg=0.11)
    return VGroup(s1, s2)


def pilula(s, x, y, size=13.0, cor=GEO, ha="center"):
    t = txt(s, size, cor, up=False)
    w, h = t.width + 0.30, t.height + 0.20
    r = RoundedRectangle(corner_radius=h / 2, width=w, height=h).set_fill(PILULA, 0.88).set_stroke(GEO, 0.8, 0.5)
    g = VGroup(r, t)
    g.move_to(P3(x, y))
    if ha == "left":
        g.align_to(P3(x, 0), LEFT)
    t.move_to(r.get_center())
    t._mini_cartao = True
    t._coluna = False
    return g


# ═══════════════ zoom circular ═══════════════
def zoom_disco(cx, cy, r, cor=GEO):
    d = Circle(radius=r).move_to(P3(cx, cy)).set_stroke(cor, 1.6, 0.9).set_fill(ZOOM_F, 0.6)
    d._zoom = True
    return d


# ═══════════════ parede, haste, mão ═══════════════
def parede_v(x, yc, h=2.6, lado=1, w=0.16):
    """Parede GEO vista de cima: barra fina com hachura do lado de fora (lado = +1: fora à direita)."""
    bar = Rectangle(width=w, height=h).set_fill("#5F6E86", 1).set_stroke(GEO, 1.6).move_to(P3(x + lado * w / 2, yc))
    hs = VGroup()
    n = int(h / 0.16)
    for i in range(n + 1):
        yy = yc - h / 2 + i * h / n
        a = P3(x + lado * w, yy)
        b = P3(x + lado * (w + 0.18), yy + 0.18)
        if b[1] <= yc + h / 2 + 0.01:
            hs.add(Line(a, b, stroke_width=1.3, color=GEO).set_stroke(opacity=0.7))
    return VGroup(bar, hs)


def parede_h(x0, x1, y, lado=-1, w=0.14):
    """Parede horizontal (cuba vista de cima), hachura do lado de fora (lado = −1: fora embaixo)."""
    bar = Rectangle(width=x1 - x0, height=w).set_fill("#5F6E86", 1).set_stroke(GEO, 1.6).move_to(P3((x0 + x1) / 2, y + lado * w / 2))
    hs = VGroup()
    n = int((x1 - x0) / 0.18)
    for i in range(n + 1):
        xx = x0 + i * (x1 - x0) / n
        a = P3(xx, y + lado * w)
        b = P3(xx - 0.16, y + lado * (w + 0.16))
        if b[0] >= x0 - 0.01:
            hs.add(Line(a, b, stroke_width=1.3, color=GEO).set_stroke(opacity=0.7))
    return VGroup(bar, hs)


def haste_v(x, yc, h=3.4):
    """Haste vertical polida (GEO) com reflexo fino."""
    corpo = Rectangle(width=0.09, height=h).set_fill("#6C7B93", 1).set_stroke(GEO, 1.2).move_to(P3(x, yc))
    luz = Line(P3(x - 0.018, yc - h / 2 + 0.05), P3(x - 0.018, yc + h / 2 - 0.05), stroke_width=1.0, color="#DCE5F2").set_stroke(opacity=0.55)
    return VGroup(corpo, luz)


def anel_mob(r=0.16):
    return VGroup(Circle(radius=r).set_stroke(GEO, 3.2).set_fill(opacity=0),
                  Arc(radius=r - 0.035, start_angle=1.8, angle=1.2).set_stroke("#E6EDF8", 1.1, 0.7))


class Mao(VGroup):
    """Mão estilizada presa à ponta u = 0 da corda (segue y da corda em u = 0)."""

    def __init__(self, cd, xm=None):
        super().__init__()
        self._cd = (lambda c_: (lambda: c_))(cd)
        self.xm = cd.m0 if xm is None else xm
        p = cd.pt(self.xm)
        self.add(*mao_box(p[0], p[1]))
        self.add_updater(lambda m: m.segue())

    def segue(self):
        cd = self._cd()
        p = cd.pt(self.xm)
        alvo = P3(p[0] - 0.31, p[1])
        self.shift(alvo - self.get_center())
        a = cd.al.get_value()
        self[0].set_fill(PEG, a).set_stroke(opacity=a)
        self[1].set_stroke(opacity=0.55 * a)
        self[2].set_stroke(opacity=a)
        return self


# ═══════════════ mini-cartão ENSINO MÉDIO (3 linhas, dois slots) ═══════════════
EM3 = ["PONTA PRESA: VOLTA INVERTIDO", "PONTA SOLTA: VOLTA DE PÉ", None]
CARD_W, CARD_H = 5.42, 2.93            # cartão grande (canto sup. esq. em (0,6; 2,0))
MINI_K = 0.8 / 1.3
SLOTS = {"dir": (4.3, -1.5), "esq": (-7.3, -1.75)}


def _linhas_em(tsize):
    l1 = txt(EM3[0], tsize, WH, up=False)
    l2 = txt(EM3[1], tsize, WH, up=False)
    l3 = linha([("@MUDOU DE MEIO: ", WH), ("f", VEL), ("@ FICA, ", WH), (r"\lambda", LIM), ("@ MUDA", WH)],
               size=tsize * 1.72, tsize=tsize, caneta=False)
    return [l1, l2, l3]


def cartao_em(x0=0.6, y0=2.0, k=1.0, oks=(), z=25):
    """Cartão ENSINO MÉDIO com canto superior esquerdo em (x0, y0) e escala k (1 = grande; MINI_K = mini).
    Devolve VGroup(box, tit, l1, l2, l3, checks) com .chk[i] (✓ de cada linha, já no lugar e com opacidade 0)."""
    w, h = CARD_W, CARD_H
    box = RoundedRectangle(corner_radius=0.12, width=w, height=h).set_stroke(GEO, 1.8).set_fill(CARD, 0.96)
    box.move_to(P3(w / 2, -h / 2))
    ts = 19.6
    tit = txt("ENSINO MÉDIO", ts, GEO, up=False)
    poe_em(tit, 0.30, -0.52, "left")
    ls = _linhas_em(ts)
    ys = [-1.18, -1.83, -2.48]
    for l_, yy in zip(ls, ys):
        poe_em(l_, 0.30, yy, "left")
    chk = VGroup(*[check_vec(w - 0.42, yy + 0.10, s=0.26, cor=TURQ, w=3.4).set_stroke(opacity=0) for yy in ys])
    g = VGroup(box, tit, *ls, chk)
    g.scale(k, about_point=ORIGIN).shift(P3(x0, y0))
    for m in (tit, *ls):
        for x in m.get_family():
            x._mini_cartao = True
            x._coluna = False
    g.set_z_index(z)
    for m in (tit, *ls, chk):
        m.set_z_index(z + 2)
    g.chk = chk
    for i in oks:
        chk[i].set_stroke(opacity=1.0)
    return g


def mini_em(slot="esq", oks=()):
    x0, y0 = SLOTS[slot]
    return cartao_em(x0, y0, MINI_K, oks=oks)


def entra_cartao(c, ritmo=0.25):
    """Entrada do cartão sem FadeIn de texto: caixa desenhada e textos na caneta."""
    box, tit, l1, l2, l3, chk = c
    an = [DrawBorderThenFill(box)]
    for m in (tit, l1, l2, l3):
        an.append(caneta(pend_txt(m), ritmo=ritmo))
    return an


# ═══════════════ painel com rolagem (osciloscópio): janela [t − W, t] depois de W ═══════════════
class PainelRola(VGroup):
    """Eixos com origem (ox, oy), largura Wu (1 u = 1 s), h para cima e para baixo; curvas f(t) traçadas pelo cursor;
    passado o fim do eixo, a janela rola (as marcas andam com o tempo)."""

    def __init__(self, ox, oy, Wu, h, tau, curvas, roty=(), cor_cursor=VEL):
        super().__init__()
        self.ox, self.oy, self.W, self.h = ox, oy, Wu, h
        self._tau = (lambda f: (lambda: f))(tau)
        ax = VGroup(seg((ox, oy), (ox + Wu, oy), DIM, 2.0),
                    SetaF((ox + Wu - 0.05, oy), (ox + Wu + 0.2, oy), DIM, w=2.0, ponta=0.15, larg=0.12),
                    seg((ox, oy - h), (ox, oy + h), DIM, 2.0))
        for x in ax.get_family():
            x._eixo = True
        self.eixos = ax
        rx = Fm([("t", WH)], size=24, caneta=False)
        rx.move_to(P3(ox + Wu + 0.42, oy))
        rx._coluna = False
        self.rots = VGroup(rx)
        if roty:
            ry = Fm(list(roty), size=24, caneta=False)
            poe_em(ry, ox + 0.12, oy + h + 0.10, "left")
            ry._coluna = False
            self.rots.add(ry)
        self.marcas = VGroup()
        self.nmarc = int(Wu)
        for i in range(self.nmarc):
            tk = seg((ox + i, oy - 0.06), (ox + i, oy + 0.06), DIM, 1.5)
            lb = ta(str(i), 14, DIM, bold=False, minimo=17.0)
            lb._coluna = False
            lb.move_to(P3(ox + i, oy - 0.28))
            lb._txt = str(i)
            lb._mini_cartao = True          # marcas de eixo: classe 'legenda' (≥ 14 px)
            self.marcas.add(VGroup(tk, lb))
        self.curvas = VGroup()
        self.specs = curvas            # [(fun, sy, cor, w, dash)]
        for fun, sy, cor, w, dash in curvas:
            m = VMobject().set_stroke(cor, w)
            m.joint_type = LineJointType.ROUND
            self.curvas.add(m)
        self.cur = Line(P3(ox, oy - h), P3(ox, oy + h), stroke_width=1.4, color=cor_cursor).set_stroke(opacity=0)
        self.add(self.eixos, self.rots, self.marcas, self.curvas, self.cur)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        # v-final: janela FIXA 0…5 s (varredura): o traço recomeça no 0 a cada W s; as marcas 0…5 ficam sempre legíveis
        t = max(0.0, self._tau()())
        t0 = self.W * math.floor(t / self.W - 1e-9) if t > 1e-9 else 0.0
        ts = np.linspace(t0, t, max(2, int(60 * (t - t0)) + 2))
        for m, (fun, sy, cor, w, dash) in zip(self.curvas, self.specs):
            if t <= 1e-3:
                m.set_points_as_corners([P3(self.ox, self.oy), P3(self.ox + 1e-4, self.oy)]).set_stroke(cor, w, 0)
                continue
            ys = np.asarray(fun(ts), float) * sy
            pts = [P3(self.ox + (a - t0), self.oy + b) for a, b in zip(ts, ys)]
            if not dash:
                m.set_points_as_corners(pts).set_stroke(cor, w, 1)
            else:
                m.clear_points()
                p = np.array([[q[0], q[1]] for q in pts])
                s = np.r_[0, np.cumsum(np.hypot(np.diff(p[:, 0]), np.diff(p[:, 1])))]
                a_, first = 0.0, True
                while a_ < s[-1] - 1e-6:
                    b_ = min(s[-1], a_ + dash[0])
                    tt = np.linspace(a_, b_, 5)
                    q = np.column_stack([np.interp(tt, s, p[:, 0]), np.interp(tt, s, p[:, 1])])
                    if first:
                        m.set_points_as_corners([P3(x, y) for x, y in q])
                        first = False
                    else:
                        m.start_new_path(P3(q[0][0], q[0][1]))
                        m.add_points_as_corners([P3(x, y) for x, y in q[1:]])
                    a_ += dash[0] + dash[1]
                if first:
                    m.set_points_as_corners([P3(self.ox, self.oy), P3(self.ox + 1e-4, self.oy)])
                m.set_stroke(cor, w, 1)
        xc = self.ox + (t - t0)
        self.cur.put_start_and_end_on(P3(xc, self.oy - self.h), P3(xc, self.oy + self.h))
        self.cur.set_stroke(opacity=0.5 if t > 1e-3 else 0.0)
        return self


# ═══════════════ barra de potência de 9 partes ═══════════════
def barra9(xc, y, w=0.30, h=0.26, gap=0.035, cor=CI):
    g = VGroup()
    x0 = xc - (9 * w + 8 * gap) / 2
    for i in range(9):
        r = Rectangle(width=w, height=h).set_fill(cor, 0.9).set_stroke(cor, 1.0).move_to(P3(x0 + w / 2 + i * (w + gap), y))
        g.add(r)
    return g


class RelMax(Relogio):
    """Relógio que para sozinho em tmax (congelar no instante exato, mesmo no meio de uma escrita)."""

    def __init__(self, cena, t=0.0, tmax=math.inf):
        super().__init__(cena, t)
        self.tmax = tmax

    def __call__(self):
        return min(super().__call__(), self.tmax)


# ═══════════════ camada Three.js (cuba): quadro escolhido pelo estado físico ═══════════════
import hashlib as _hl

CUBA = AQUI / "threejs" / "cuba"


def chave3d(spec):
    return _hl.md5(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:16]


class Camada3D(Group):
    """PNG da cuba (com alfa) pelo spec() do quadro: na passada seca (SO_AUDITORIA) só registra os estados pedidos
    (qa_ped/<lote>_quadros.json); na real lê out_540 (ou out_1080 no still 1080p, se houver)."""

    def __init__(self, cena, spec_fn):
        super().__init__()
        self._c = (lambda c_: (lambda: c_))(cena)
        self._s = (lambda f: (lambda: f))(spec_fn)
        self.seco = os.environ.get("SO_AUDITORIA") == "1"
        self.hd = config.pixel_height >= 1080
        self.al = ValueTracker(0.0)
        self.k = None
        self.img = ImageMobject(np.zeros((9, 16, 4), dtype=np.uint8))
        self.img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
        self.img.set_width(16).move_to(ORIGIN)
        self.add(self.img)
        self.add_updater(lambda m: m.atualiza())

    def _arr(self, k, spec):
        from PIL import Image as _PI
        f = CUBA / ("out_1080" if self.hd else "out_540") / f"{k}.png"
        if not f.exists() and self.hd:
            c_ = self._c()
            falta = AQUI / "qa_ped" / f"{c_.lote}_falta1080.json"
            falta.parent.mkdir(exist_ok=True)
            lst = json.loads(falta.read_text(encoding="utf-8")) if falta.exists() else []
            if spec not in lst:
                lst.append(spec)
                falta.write_text(json.dumps(lst), encoding="utf-8")
            f = CUBA / "out_540" / f"{k}.png"
        if not f.exists():
            c_ = self._c()
            if not hasattr(self, "_idx"):
                qs = json.loads((AQUI / "qa_ped" / f"{c_.lote}_quadros.json").read_text(encoding="utf-8"))
                self._idx = [q[1] for q in qs]
            pasta = CUBA / ("out_1080" if self.hd else "out_540")
            exist = [q for q in self._idx if (pasta / f"{chave3d(q)}.png").exists() or (CUBA / "out_540" / f"{chave3d(q)}.png").exists()]
            cand = [q for q in exist if q["el"] == spec["el"] and q["tr"] == spec["tr"] and q.get("mix", 0) == spec.get("mix", 0)] or exist or self._idx
            q = min(cand, key=lambda q: abs(q["tw"] - spec["tw"]) + abs(q["el"] - spec["el"]))
            print(f"[3d-faltou] {c_.lote} {c_.t:.2f} {spec} → {q}")
            f = pasta / f"{chave3d(q)}.png"
            if not f.exists():
                f = CUBA / "out_540" / f"{chave3d(q)}.png"
        return np.array(_PI.open(str(f)).convert("RGBA"))

    def atualiza(self):
        spec = self._s()()
        c_ = self._c()
        a = self.al.get_value()
        if self.seco:
            if a > 0.001 and getattr(c_, "_em_play", False):
                q = int(round(c_.tc() * FPS))
                if not c_.quadros3d or c_.quadros3d[-1][0] != q:
                    c_.quadros3d.append((q, spec))
            return self
        if a > 0.001:
            k = chave3d(spec)
            if k != self.k:
                arr = self._arr(k, spec)
                self.img.pixel_array = arr
                self.img.orig_alpha_pixel_array = arr[:, :, 3].copy()
                self.k = k
        self.img.set_opacity(a)
        return self


def pt_cuba(nome, X_, Z_):
    """Mundo da cuba (m) → tela do Manim (u) na vista de cima (afim e exata)."""
    esc, xs, ys = {"b31": (0.06, -4.2, 0.4), "b35": (0.04, -4.0, -2.2)}[nome]
    return P3(xs + X_ / esc, ys - Z_ / esc)
