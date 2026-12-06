"""yt_0088 · aparato do EP. 16 (energia, potência e intensidade): física exata em regime, envelope do gancho,
barras de energia por conta, medidor ENTREGUE PELA MÃO, painéis com cursor. Reusa Corda/Relogio/Painel do p88."""
from p88 import *  # noqa: F401,F403
from p88 import _casa, _base_y  # noqa: F401

MAG = "#EA63FF"
CI = "#35D9FF"
LIMA = LIM
TIT = {
    "H1": "QUEM LEVA A ENERGIA NUMA ONDA?", "A1": "A CORDA DA BANCADA", "R1": "O QUE VEM PRONTO",
    "B1-1": "O LADO ESQUERDO PUXA O DIREITO", "B1-2": "POTÊNCIA = FORÇA × VELOCIDADE",
    "B1-3": "A ENERGIA SÓ VAI PARA A FRENTE", "B2-1": "A ENERGIA DE MOVIMENTO",
    "B2-2": "A ENERGIA GUARDADA: A CORDA ESTICA", "B2-3": "A ENERGIA ANDA COM A ONDA",
    "B2-4": "O BALANÇO DE UM PEDAÇO", "B3-1": "A POTÊNCIA DA SENOIDE", "B3-2": "A MÉDIA DO SENO AO QUADRADO",
    "B3-3": "OS NÚMEROS DA BANCADA", "B3-4": "AS ALAVANCAS DA POTÊNCIA", "B4-1": "UM VARAL",
    "B5-1": "DA POTÊNCIA PARA A INTENSIDADE", "S1": "SÍNTESE", "S2": "",
}
LEG10 = "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×"
LEG5 = "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 5× · BARRAS: ENERGIA DE CADA PEDAÇO"
D_ = r"\partial"
PMAX_ = (r"P_{\mathrm{m\acute{a}x}}", CI)
PMED_ = (r"P_{\mathrm{m\acute{e}d}}", CI)
UMED_ = (r"u_{\mathrm{m\acute{e}d}}", WH)
P_ = ("P", CI)
UK_, UU_, U_ = ("u_K", CI), ("u_U", MAG), ("u", WH)
CS = M_COL          # tamanho único da coluna (MathTex do kit, equivale ao 24 dos alvos)


def dyx(p=""):
    return [(D_ + " ", WH), y_, ("/" + D_ + " x" + p, WH)]


def dyt(p=""):
    return [(D_ + " y/" + D_ + " t" + p, VEL)]


def arg():
    return [("(", WH), k_, ("x-", WH), om_, ("t)", WH)]


def sen(q=""):
    return [(r"\,\mathrm{sen}" + q, WH)] + arg()


# ═══════════════ física exata ═══════════════
def env(tau):
    s = np.clip((np.asarray(tau, float) + 0.5) / 2.0, 0, 1)
    return s * s * (3 - 2 * s)


def denv(tau):
    s = np.clip((np.asarray(tau, float) + 0.5) / 2.0, 0, 1)
    return np.where((s > 0) & (s < 1), 6 * s * (1 - s) / 2.0, 0.0)


def y_reg(xm, t, A=A1, k=K1, w=W1):
    return A * np.cos(k * np.asarray(xm, float) - w * t)


def vy_reg(xm, t, A=A1, k=K1, w=W1):
    return w * A * np.sin(k * np.asarray(xm, float) - w * t)


def y_env(xm, t):
    xm = np.asarray(xm, float)
    return A1 * env(t - xm / V1) * np.cos(K1 * xm - W1 * t)


def vy_env(xm, t):
    xm = np.asarray(xm, float)
    tau = t - xm / V1
    return A1 * (denv(tau) * np.cos(K1 * xm - W1 * t) + env(tau) * W1 * np.sin(K1 * xm - W1 * t))


def u_of(vyf):
    return lambda xs, t: MU1 * vyf(xs, t) ** 2


PMAXV = MU1 * V1 * (W1 * A1) ** 2          # 0,0493 W
# energia entregue pela mão com o envelope (integral de P(0,t) = μ v vy²)
_TT = np.linspace(-0.5, 40.0, 40501)
_E_H = np.cumsum(MU1 * V1 * vy_env(0.0, _TT) ** 2) * (_TT[1] - _TT[0])


def e_mao(t):
    return float(np.interp(t, _TT, _E_H))


def smooth01(a):
    a = min(1.0, max(0.0, a))
    return a * a * (3 - 2 * a)


# ═══════════════ barras de energia por conta ═══════════════
class BarrasU(VGroup):
    """Barras sob cada conta: altura ∝ u (ciano embaixo = u_K, magenta em cima = u_U, metades iguais).
    ufun(xs_m, t) em J/m; esc em u por J/m; gr cresce 0 → 1."""

    def __init__(self, cd, ufun, base=-1.5, esc=25.3, larg=0.22, eixo=True, sweep=False):
        super().__init__()
        self.sweep = sweep
        self.cd, self.uf, self.base, self.esc, self.larg = cd, ufun, base, esc, larg
        self.gr = ValueTracker(0.0)
        self.al = ValueTracker(1.0)
        self.q1 = [VMobject().set_stroke(width=0) for _ in cd.xc]
        self.q2 = [VMobject().set_stroke(width=0) for _ in cd.xc]
        self.ln = seg((float(cd.X(cd.m0)) - 0.2, base), (float(cd.X(cd.m1)) + 0.2, base), DIM, 1.4)
        self.add(self.ln, *self.q1, *self.q2)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        t = self.cd.rel()
        u = self.uf(self.cd.xc, t)
        g, a = self.gr.get_value(), self.al.get_value()
        xs = self.cd.X(self.cd.xc)
        n_ = len(self.q1)
        for i, (q1, q2) in enumerate(zip(self.q1, self.q2)):
            gi = g if not self.sweep else smooth01((g * (n_ + 4) - i) / 4.0)
            h = float(u[i]) * self.esc * gi
            if h < 0.006:
                q1.set_fill(CI, 0)
                q2.set_fill(MAG, 0)
                q1.set_points_as_corners([P3(0, 0), P3(0, 0), P3(0, 0)])
                q2.set_points_as_corners([P3(0, 0), P3(0, 0), P3(0, 0)])
                continue
            x0, x1 = xs[i] - self.larg / 2, xs[i] + self.larg / 2
            b = self.base
            q1.set_points_as_corners([P3(x0, b), P3(x1, b), P3(x1, b + h / 2), P3(x0, b + h / 2), P3(x0, b)]).set_fill(CI, a).set_stroke(width=0)
            q2.set_points_as_corners([P3(x0, b + h / 2), P3(x1, b + h / 2), P3(x1, b + h), P3(x0, b + h), P3(x0, b + h / 2)]).set_fill(MAG, a).set_stroke(width=0)
        self.ln.set_stroke(DIM, 1.4, a)
        return self


# ═══════════════ medidor ENTREGUE PELA MÃO ═══════════════
class Medidor(VGroup):
    """Tubo vazado com enchimento ciano; frac() em [0,1] lido a cada quadro."""

    def __init__(self, x, y0, h, frac, rot=("ENTREGUE", "PELA MÃO"), cima=False, w=0.2, cor=CI):
        super().__init__()
        self.cor = cor
        self.x, self.y0, self.h, self.fr = x, y0, h, frac
        self.al = ValueTracker(1.0)
        self.cx = Rectangle(width=w, height=h).set_stroke(GEO, 1.5).set_fill(opacity=0).move_to(P3(x, y0 + h / 2))
        self.en = VMobject().set_stroke(width=0)
        self.rots = VGroup()
        yl = y0 + h + 0.42 if cima else y0 - 0.26
        for i, s in enumerate(rot):
            t = ta(s, 11, GEO, bold=False, minimo=18.5).move_to(P3(x, yl - 0.30 * i))
            t._coluna = False
            self.rots.add(t)
        self.add(self.cx, self.en)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        f = min(1.0, max(0.0, float(self.fr())))
        a = self.al.get_value()
        hh = (self.h - 0.05) * f
        w = self.cx.width - 0.06
        if hh < 0.004:
            self.en.set_points_as_corners([P3(0, 0), P3(0, 0), P3(0, 0)]).set_fill(CI, 0)
        else:
            y0 = self.y0 + 0.025
            self.en.set_points_as_corners([P3(self.x - w / 2, y0), P3(self.x + w / 2, y0), P3(self.x + w / 2, y0 + hh),
                                            P3(self.x - w / 2, y0 + hh), P3(self.x - w / 2, y0)]).set_fill(self.cor, a)
        self.cx.set_stroke(GEO, 1.5, a)
        return self


# ═══════════════ construtores de palco ═══════════════
def corda_padrao(cena, yf, rel, nome="", yc=1.5, mao=True, **k):
    return Corda(cena, yf, rel, m0=0.0, m1=4.0, xa=-7.0, sx=1.5, yc=yc, sy=15.0, passo=1 / 6, r=0.09, mao=mao, nome=nome, **k)


def corda_larga(cena, yf, rel, nome="", mao=True, **k):
    return Corda(cena, yf, rel, m0=0.0, m1=4.0, xa=-6.0, sx=3.0, yc=1.0, sy=15.0, passo=1 / 6, r=0.10, mao=mao, nome=nome, **k)


def painel_u_x(unid=r"u\ (\mathrm{J/m})", x0=-7.0, x1=-1.0, y0=-1.5, h=1.5, cor=WH):
    """Painel u(x) sob a corda, alinhado com ela: eixo em y0."""
    p = Painel(x0, y0, x1 - x0, h, hneg=0.0, rot_x="x", roty=((unid, cor),))
    return p


def painel_pt(ox=-7.0, oy=-2.25, L_=6.0, h=1.5, marcas=True, roty=(P_, (r"\ (\mathrm{W})", WH))):
    mk = tuple((i, str(i)) for i in range(1, int(L_) + 1)) if marcas else ()
    return Painel(ox, oy, L_, h, hneg=0.0, rot_x="t", roty=roty, marcas=mk)


def gancho_ok(*a):
    return None


# ═══════════════ cartão e mini-cartão ENSINO MÉDIO (versão do EP. 16) ═══════════════
def cartao88(cx, cy, w, h, tsize, lsize, ok=False, z=25):
    """Cartão ENSINO MÉDIO: título GEO e a frase em duas linhas. Devolve VGroup(box, tit, l1, l2[, check])."""
    box = RoundedRectangle(corner_radius=0.10, width=w, height=h).set_stroke(GEO, 1.8).set_fill(CARD, 0.96).move_to(P3(cx, cy))
    x0, y0 = cx - w / 2, cy + h / 2
    tit = txt("ENSINO MÉDIO", tsize, GEO, up=False)
    poe_em(tit, x0 + 0.18, y0 - 0.30, "left")
    l1 = txt("ONDA TRANSPORTA ENERGIA,", lsize, WH, up=False)
    l2 = txt("NÃO MATÉRIA", lsize, WH, up=False)
    if h < 1.5:
        poe_em(l1, cx, cy + 0.04, "center")
        poe_em(l2, cx, cy - 0.26, "center")
    else:
        poe_em(l1, cx, cy - 0.02 * h + 0.06 * h, "center")
        poe_em(l2, cx, cy - 0.30 * h, "center")
    g = VGroup(box, tit, l1, l2)
    g.set_z_index(z)
    for m in (tit, l1, l2):
        m._mini_cartao = True
        m._coluna = False
        m.set_z_index(z + 2)
    if ok:
        c = check_vec(x0 + w - 0.30, cy - (0.26 if h < 1.5 else 0.30 * h), s=0.22, cor=TURQ, w=3.2)
        c.set_z_index(z + 3)
        g.add(c)
    return g


def card88_grande():
    return cartao88(3.5, 0.5, 5.0, 1.6, 15.0, 22.0 * 0.84)


def card88_mini(ok=False):
    # x de 4,5 a 7,5; topo −2,25; altura 1,25 u
    return cartao88(6.0, -2.25 - 0.625, 3.0, 1.25, 14.0, 12.6, ok=ok)


# ═══════════════ coluna com rolagem, slot de cima, espalhamento de passos ═══════════════
COL_YS = [2.0, 1.0, 0.0, -1.0, -2.0]
COL_SLOT = [1.6, 0.6, -0.4, -1.4, -2.4]
SLOT_Y = 2.8


class Coluna:
    """Linhas em x = 0,6 com passo 1,0; passando de 5, a coluna sobe (a de cima sai) — o alvo mostra as últimas que cabem."""

    def __init__(self, cena, ys=COL_YS, x=COLX):
        self.c, self.ys, self.x, self.items = cena, list(ys), x, []
        self.anexos = {}

    def anexa(self, item, *ms):
        self.anexos.setdefault(id(item), []).extend(ms)

    def _lugar(self, m):
        if len(self.items) >= len(self.ys):
            topo = self.items[0]
            resto = self.items[1:]
            for x_ in topo.get_family():
                x_.clear_updaters()
            ax_t = self.anexos.pop(id(topo), [])
            ax_r = [a for r in resto for a in self.anexos.get(id(r), [])]
            self.c.play(FadeOut(topo), *[FadeOut(a) for a in ax_t], *[r.animate.shift(UP * 1.0) for r in resto],
                        *[a.animate.shift(UP * 1.0) for a in ax_r], run_time=0.45)
            self.c.remove(topo, *ax_t)
            self.items = resto
        poe(m, self.ys[len(self.items)], self.x)
        self.items.append(m)
        return m

    def escreve(self, *ms, rmax=2.4, reserva=0.5):
        r = self.c.ritmo_ate(*ms, reserva=reserva, rmax=rmax)
        for m in ms:
            self._lugar(m)
            self.c.pena(m, ritmo=r)
        return ms[-1]

    def poe(self, m):
        return self._lugar(m)

    def libera(self, m):
        if m in self.items:
            self.items.remove(m)

    def limpa(self, rt=0.4):
        todos = list(self.items) + [a for it in self.items for a in self.anexos.get(id(it), [])]
        if todos:
            self.c.sai(*todos, rt=rt)
        self.items, self.anexos = [], {}


def esp(self, *passos, reserva=0.5, minimo=0.35):
    """Espalha os passos (listas de animações) pela folga até o próximo gatilho: a tela nunca fica parada."""
    folga = max(minimo * len(passos), self.tb() - self.t - reserva)
    for p in passos:
        self.play(*p, run_time=folga / len(passos))


def sobe_slot(self, m, cx=None, size_alvo=None, rt=1.0):
    """A linha emoldurada sobe ao slot de cima (centro y = 2,8): devolve (moldura, linha)."""
    alvo = m.copy()
    if cx is None:
        poe(alvo, SLOT_Y, COLX)
    else:
        poe_em(alvo, cx, SLOT_Y - BASE_DY, "center")
        alvo.shift(UP * BASE_DY - UP * BASE_DY)
    x0, x1 = alvo.get_left()[0] - 0.2, alvo.get_right()[0] + 0.2
    mo = moldura(x0, SLOT_Y - 0.38, x1, SLOT_Y + 0.42)
    d = alvo.get_center() - m.get_center()
    self.play(m.animate.shift(d), Create(mo), run_time=rt)
    return mo


Base.esp = esp
Base.sobe_slot = sobe_slot


def slot_expr(pares, cx=None, size=M_COL):
    """Fórmula do slot já pronta (para trocas): devolve (linha, moldura) no slot."""
    m = linha(pares, size=size, caneta=False)
    if cx is None:
        poe(m, SLOT_Y, COLX)
    else:
        poe_em(m, cx, SLOT_Y - BASE_DY, "center")
    mo = moldura(m.get_left()[0] - 0.2, SLOT_Y - 0.38, m.get_right()[0] + 0.2, SLOT_Y + 0.42)
    ja_escrita(m)
    return m, mo


class RotVivo:
    """Rótulo seguindo um ponto: pos() → (x, y) do centro."""

    @staticmethod
    def segue(m, pos, dx=0.0, dy=0.0, vis=None):
        ja_escrita(m)

        def up(mm):
            p = pos()
            mm.move_to(P3(p[0] + dx, p[1] + dy))
            if vis is not None:
                mm.set_opacity(vis.get_value())
        m.add_updater(up)
        up(m)
        return m


def dyt2():
    return [("(", WH)] + dyt() + [(")^2", WH)]


def dyx2():
    return [("(", WH)] + dyx() + [(")^2", WH)]


# ═══════════════ curvas que andam com a onda ═══════════════
class CurvaX(VMobject):
    """Curva f(x, t) sobre o painel (base oy, esc u por unidade), alinhada à corda cd; trk (m) é o cursor x (0 → 4);
    anda com o relógio da corda. dash: tracejada."""

    def __init__(self, cd, fun, oy, esc, cor, w=3.0, trk=None, dash=False, n=300, op=1.0, dl=0.16, dg=0.11):
        super().__init__()
        self.dl, self.dg = dl, dg
        self.cd, self.fun, self.oy, self.esc, self.cor, self.w, self.dash, self.op = cd, fun, oy, esc, cor, w, dash, op
        self.trk = trk if trk is not None else ValueTracker(cd.m1)
        self.xg = np.linspace(cd.m0, cd.m1, n)
        self.joint_type = LineJointType.ROUND
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def pontos(self):
        lim = self.cd.m0 + self.trk.get_value()
        xs = self.xg[self.xg <= lim]
        if len(xs) < 2:
            return None
        ys = self.fun(xs, self.cd.rel())
        return np.column_stack([self.cd.X(xs), self.oy + self.esc * ys])

    def atualiza(self):
        p = self.pontos()
        self.clear_points()
        if p is None:
            self.set_points_as_corners([P3(0, 0), P3(1e-4, 0)]).set_stroke(self.cor, self.w, 0)
            return self
        if not self.dash:
            self.set_points_as_corners([P3(a, b) for a, b in p]).set_stroke(self.cor, self.w, self.op)
            return self
        s = np.r_[0, np.cumsum(np.hypot(np.diff(p[:, 0]), np.diff(p[:, 1])))]
        a = 0.0
        first = True
        while a < s[-1] - 1e-6:
            b = min(s[-1], a + self.dl)
            idx = (s >= a) & (s <= b)
            q = p[idx]
            if len(q) >= 2:
                if first:
                    self.set_points_as_corners([P3(x, y) for x, y in q])
                    first = False
                else:
                    self.start_new_path(P3(q[0][0], q[0][1]))
                    self.add_points_as_corners([P3(x, y) for x, y in q[1:]])
            a += self.dl + self.dg
        if first:
            self.set_points_as_corners([P3(0, 0), P3(1e-4, 0)])
        self.set_stroke(self.cor, self.w, self.op)
        return self


def pedaco(cd, xa, xb, cor=MAS, w=5.0, n=24):
    """Trecho da corda entre xa e xb (m) em destaque, seguindo a onda."""
    m = VMobject().set_stroke(cor, w)
    m.joint_type = LineJointType.ROUND
    xs = np.linspace(xa, xb, n)

    def up(mm):
        mm.set_points_as_corners([P3(float(cd.X(x)), float(cd.Y(cd.ys(np.array([x]))[0]))) for x in xs]).set_stroke(cor, w)
    m.add_updater(up)
    up(m)
    m.set_z_index(6)
    return m


def chave_sup(x0, x1, y, cor=GEO, w=2.0, h=0.13):
    """Chave de pedaço (abre para baixo)."""
    xm = (x0 + x1) / 2
    m = VMobject().set_points_as_corners([P3(x0, y - h), P3(x0, y), P3(xm - 0.05, y), P3(xm, y + h), P3(xm + 0.05, y), P3(x1, y), P3(x1, y - h)]).set_stroke(cor, w)
    m.joint_type = LineJointType.ROUND
    return m


def tracejado_ret(x0, y0, x1, y1, cor=CI, w=1.4):
    """Retângulo tracejado (barra de referência)."""
    g = VGroup(tracejado((x0, y0), (x1, y0), cor, w, 1.0, dash=0.08), tracejado((x1, y0), (x1, y1), cor, w, 1.0, dash=0.08),
               tracejado((x1, y1), (x0, y1), cor, w, 1.0, dash=0.08), tracejado((x0, y1), (x0, y0), cor, w, 1.0, dash=0.08))
    return g


# ═══════════════ v2: o título antigo sai ANTES de o novo ser escrito ═══════════════
_titulo_orig = Base.titulo
_titulo_e_orig = C88P.titulo_e


def _sai_h2(self):
    if self.h2 is not None:
        v = self.h2
        self.play(FadeOut(v), run_time=0.3)
        self.remove(v)
        self.h2 = None


def _titulo_v2(self, s, rt=0.45, up=True, extra=()):
    _sai_h2(self)
    return _titulo_orig(self, s, rt, up, extra)


def _titulo_e_v2(self, s, *ms, **k):
    _sai_h2(self)
    return _titulo_e_orig(self, s, *ms, **k)


Base.titulo = _titulo_v2
C88P.titulo_e = _titulo_e_v2
