"""yt_0092 · aparato do vídeo (sobre o kit k92): cuba vista de cima com água viva (cristas que andam a 1 u/s),
boias de cortiça que sobem e descem (raio aparente ∝ altura), mapa de intensidade 4cos²(δ/2) (ImageMobject em
resolução cheia, revelado por cursor das fontes para fora), hipérboles por cursor, gráfico da boia, fasores,
tabela que cresce coluna a coluna, cartão ENSINO MÉDIO, fio de aço, fone, alto-falantes e Young.
Escala do palco: 1 u = 3,0 cm (λ = 2 u, d = 4 u). Câmera lenta 10×: ω_tela = π rad/s, v_tela = 1 u/s."""
from k92 import *  # noqa: F401,F403
from k92 import _base_y, _casa, _Caneta, _nglifos  # noqa: F401

# ── bancada (§3) ──
F1 = np.array([-6.0, -2.8])
F2 = np.array([-2.0, -2.8])
RECT = (-7.2, -3.4, -0.8, 3.3)
KU = math.pi                     # rad por u (λ = 2 u)
OMT = math.pi                    # rad/s na tela (5,0 Hz em câmera lenta 10×)
AGUA = "#06161F"
MAPA0, MAPA1 = "#05121A", "#35D9FF"


def pos_boia(r1, r2):
    x = (r1 ** 2 - r2 ** 2) / (4 * 6.0)
    y = math.sqrt(r1 ** 2 - (x + 6) ** 2)
    return np.array([-4 + x / 3, -2.8 + y / 3])


BOIAS = {"Q": pos_boia(15, 15), "R": pos_boia(15, 17), "P": pos_boia(15, 18)}
DR_CM = {"Q": 0.0, "R": 2.0, "P": 3.0}

TIT = {
    "A1": "RETOMADA", "R1": "COMO VOCÊ VIU NO ENSINO MÉDIO", "B1-1": "UMA BOIA, DUAS ONDAS",
    "B1-2": "A DIFERENÇA DE FASE TEM ENDEREÇO", "B2-1": "A SOMA EM CADA PONTO",
    "B2-2": "INTENSIDADE: QUATRO, TRÊS, DOIS, UM, ZERO", "B2-3": "O MAPA DA CUBA INTEIRA",
    "B2-3b": "LONGE DAS FONTES", "B3-1": "PARA ONDE VAI A ENERGIA", "B3-2": "E SE AS FONTES NÃO BATEM JUNTAS?",
    "B4-1": "QUANDO AS AMPLITUDES SÃO DIFERENTES", "B4-2": "O FONE DE CANCELAMENTO DE RUÍDO",
    "S1": "SÍNTESE", "S2": "PRÓXIMO VÍDEO",
}
LEG_CUBA = "VISTA DE CIMA · 1 u = 3,0 cm · CÂMERA LENTA 10×"

# ── peças de notação (cores §3) ──
dl_ = (r"\delta", ANG)
DR = (r"\Delta r", GEO)
la_ = (r"\lambda", LIM)
kk_ = ("k", LIM)
om_ = (r"\omega", VEL)
AA = ("A", X)
II = ("I", CI)
I0 = ("I_0", CI)
r1_, r2_ = ("r_1", GEO), ("r_2", GEO)
mu_ = (r"\mu", MAS)
FT = ("F_T", FC)
pi_ = (r"\pi", WH)
ARES = (r"A_{\mathrm{res}}", X)


def fmt(v, n=1):
    return f"{v:.{n}f}".replace(".", "{,}")


# ═══════════════ água viva: cristas e vales que andam (vista de cima) ═══════════════
def _arco_pts(c, r, rect, n=None):
    x0, y0, x1, y1 = rect
    n = n or max(24, int(r * 40))
    th = np.linspace(0, 2 * np.pi, n)
    xs, ys = c[0] + r * np.cos(th), c[1] + r * np.sin(th)
    ok = (xs > x0 + 0.02) & (xs < x1 - 0.02) & (ys > y0 + 0.02) & (ys < y1 - 0.02)
    seg_, cur = [], []
    for i in range(n):
        if ok[i]:
            cur.append((xs[i], ys[i]))
        elif cur:
            seg_.append(cur)
            cur = []
    if cur:
        if seg_ and ok[0]:
            seg_[0] = cur + seg_[0]
        else:
            seg_.append(cur)
    return [s for s in seg_ if len(s) >= 2]


def _tracos(vm, trechos, dash=None):
    first = True
    for tr in trechos:
        tr = np.asarray(tr)
        if dash:
            s = np.r_[0, np.cumsum(np.hypot(*np.diff(tr, axis=0).T))]
            a = 0.0
            while a < s[-1] - 1e-6:
                b = min(s[-1], a + dash[0])
                tt = np.linspace(a, b, 4)
                q = np.column_stack([np.interp(tt, s, tr[:, 0]), np.interp(tt, s, tr[:, 1])])
                if first:
                    vm.set_points_as_corners([P3(*p) for p in q])
                    first = False
                else:
                    vm.start_new_path(P3(*q[0]))
                    vm.add_points_as_corners([P3(*p) for p in q[1:]])
                a += dash[0] + dash[1]
        else:
            if first:
                vm.set_points_as_corners([P3(*p) for p in tr])
                first = False
            else:
                vm.start_new_path(P3(*tr[0]))
                vm.add_points_as_corners([P3(*p) for p in tr[1:]])
    return not first


class Agua(VGroup):
    """Cristas (laranja cheio, 2,5 px) e vales (tracejado, 40 %) das fontes, andando a 1 u/s, recortados na cuba.
    fontes = [(centro, φ0, ω/π)]; fase de chegada ωt − kr − φ0. al: opacidade geral (ValueTracker)."""

    def __init__(self, cena, fontes, rect=RECT, w=2.5, op=0.9, nascer=None, regime=True):
        super().__init__()
        self._cn = (lambda c_: (lambda: c_))(cena)
        self.f, self.rect, self.w, self.op = fontes, rect, w, op
        self.al = ValueTracker(1.0)
        self.t0 = cena.tc() if nascer is None else nascer
        self.regime = regime
        self.cr = VMobject()
        self.va = VMobject()
        self.add(self.va, self.cr)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        t = self._cn().tc() - self.t0
        x0, y0, x1, y1 = self.rect
        rmax = math.hypot(x1 - x0, y1 - y0) + 0.5
        tc, tv = [], []
        for c, ph0, wf in self.f:
            c = np.asarray(c, float)
            # crista: wf·π·t − π r − φ0 = 2πn  →  r = wf·t − φ0/π − 2n ; frente só até r = t (nasce no pino)
            base = wf * t - ph0 / math.pi
            rf = rmax if self.regime else t
            for kind, off in (("c", 0.0), ("v", 1.0)):
                r = (base - off) % 2.0
                while r < min(rmax, rf):
                    if r > 0.06:
                        (tc if kind == "c" else tv).extend(_arco_pts(c, r, self.rect))
                    r += 2.0
        a = self.al.get_value()
        if not _tracos(self.cr, tc):
            self.cr.set_points_as_corners([P3(x0, y0), P3(x0 + 1e-4, y0)])
            self.cr.set_stroke(X, self.w, 0)
        else:
            self.cr.set_stroke(X, self.w, self.op * a)
        if not _tracos(self.va, tv, dash=(0.10, 0.08)):
            self.va.set_points_as_corners([P3(x0, y0), P3(x0 + 1e-4, y0)])
            self.va.set_stroke(X, 1.8, 0)
        else:
            self.va.set_stroke(X, 1.8, 0.40 * self.op * a)
        return self


def borda_cuba(rect=RECT, w=1.8):
    x0, y0, x1, y1 = rect
    r = Rectangle(width=x1 - x0, height=y1 - y0).move_to(P3((x0 + x1) / 2, (y0 + y1) / 2))
    r.set_stroke(GEO, w).set_fill(AGUA, 0.55)
    r.set_z_index(-2)
    return r


def pino(c, nome=None, lado=DOWN, cor=WH):
    """Fonte: pino branco com aro fino (vista de cima) e rótulo F₁/F₂."""
    c = np.asarray(c, float)
    g = VGroup(Circle(radius=0.13).move_to(P3(*c)).set_stroke(GEO, 1.2, 0.6).set_fill(opacity=0),
               Dot(P3(*c), radius=0.075, color=cor))
    if nome:
        lb = rotulo_mu([(nome, WH)], c[0], c[1] - 0.32 if lado is DOWN else c[1] + 0.32, size=24)
        g.add(lb)
    return g


def y_ponto(p, t, fontes, amp=1.0, regime=True):
    """Deslocamento normalizado (soma das fontes, amplitude de uma = amp) no ponto p, instante de tela t."""
    s = 0.0
    for c, ph0, wf in fontes:
        r = math.hypot(p[0] - c[0], p[1] - c[1])
        if regime or r <= t + 1e-9:
            s += amp * math.cos(wf * OMT * t - KU * r - ph0)
    return s


class Boia(VGroup):
    """Boia de cortiça vista de cima: sombra de contato suave, corpo, listra GEO, aro âmbar; o raio aparente cresce
    quando ela sobe (1 + 0,16·y/2A) — a altura vem de yfun() (normalizada por 2A)."""

    def __init__(self, p, yfun=None, r=0.12, letra=None, off=(0.30, 0.0), val=None):
        super().__init__()
        self.p, self.yfun, self.r0 = np.asarray(p, float), yfun, r
        self.sombra = Circle(radius=r * 1.25).move_to(P3(*self.p) + P3(0.025, -0.03)).set_stroke(width=0).set_fill("#000000", 0.35)
        self.corpo = Circle(radius=r).move_to(P3(*self.p)).set_fill(BLOCO, 1).set_stroke(ANG, 2.4)
        self.listra = Circle(radius=r * 0.55).move_to(P3(*self.p)).set_stroke(GEO, 1.0, 0.7).set_fill(opacity=0)
        self.add(self.sombra, self.corpo, self.listra)
        self.set_z_index(8)
        if yfun is not None:
            self.add_updater(lambda m: m.atualiza())

    def atualiza(self):
        y = float(self.yfun())
        k = 1.0 + 0.16 * y
        for m, r in ((self.corpo, self.r0), (self.listra, self.r0 * 0.55), (self.sombra, self.r0 * 1.25)):
            m.set_width(2 * r * k)
        self.corpo.move_to(P3(*self.p))
        self.listra.move_to(P3(*self.p))
        self.sombra.move_to(P3(*self.p) + P3(0.025 + 0.03 * y, -0.03 - 0.03 * y))
        return self


def rot_boia(letra, val=None, off=None, size=17.0):
    p = BOIAS[letra]
    off = off or {"Q": (0.42, -0.02), "R": (0.0, 0.36), "P": (-0.42, -0.02)}[letra]
    s = letra if val is None else f"{letra} {val}"
    t = txt(s, size, ANG, up=False)
    t.move_to(P3(p[0] + off[0] * (1.6 if val is not None and letra != "R" else 1.0), p[1] + off[1]))
    t._coluna = False
    return t


# ═══════════════ mapa de intensidade (ImageMobject, cursor das fontes para fora) ═══════════════
def _rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)


def mapa_rgb(I):
    """I/I₀ ∈ [0, 4] → azul-petróleo #05121A → ciano #35D9FF (curva suave γ = 0,8: a faixa média já se lê)."""
    u = np.clip(I / 4.0, 0, 1) ** 0.8
    a, b = _rgb(MAPA0), _rgb(MAPA1)
    return a[None, None, :] * (1 - u[..., None]) + b[None, None, :] * u[..., None]


class Mapa(Group):
    """I/I₀ = 4cos²((kΔr + Δφ)/2) em 1 px por pixel do render; .R (ValueTracker) = raio do cursor (u) a partir da
    fonte mais próxima; .al = opacidade. Sem queda 1/√r (mapa relativo)."""

    def __init__(self, extra=0.0, rect=RECT, borda=0.18):
        super().__init__()
        x0, y0, x1, y1 = rect
        ppu = config.pixel_width / config.frame_width
        nx, ny = int(round((x1 - x0) * ppu)), int(round((y1 - y0) * ppu))
        xs = x0 + (np.arange(nx) + 0.5) / ppu
        ys = y1 - (np.arange(ny) + 0.5) / ppu
        XX, YY = np.meshgrid(xs, ys)
        r1 = np.hypot(XX - F1[0], YY - F1[1])
        r2 = np.hypot(XX - F2[0], YY - F2[1])
        self._extra = extra
        self.I = 4 * np.cos((KU * (r2 - r1) + extra) / 2) ** 2
        self.rmin = np.minimum(r1, r2)
        self.rgb = mapa_rgb(self.I).astype(np.uint8)
        self.borda = borda
        self.rect = rect
        self.R = ValueTracker(0.0)
        self.al = ValueTracker(1.0)
        arr = np.zeros((ny, nx, 4), np.uint8)
        arr[..., :3] = self.rgb
        self.img = ImageMobject(arr)
        self.img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
        self.img.stretch_to_fit_width(x1 - x0).stretch_to_fit_height(y1 - y0).move_to(P3((x0 + x1) / 2, (y0 + y1) / 2))
        self.img.set_z_index(-1)
        self.add(self.img)
        self._k = None
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def valor(self, p):
        r1, r2 = np.hypot(*(np.asarray(p) - F1)), np.hypot(*(np.asarray(p) - F2))
        return float(4 * np.cos((KU * (r2 - r1) + self._extra) / 2) ** 2) if hasattr(self, "_extra") else None

    def atualiza(self):
        R, a = self.R.get_value(), self.al.get_value()
        k = (round(R, 3), round(a, 3))
        if k == self._k:
            return self
        self._k = k
        alfa = np.clip((R - self.rmin) / self.borda + 0.5, 0, 1) * a
        arr = self.img.pixel_array
        arr[..., 3] = (255 * alfa).astype(np.uint8)
        self.img.pixel_array = arr
        return self

    def nasce(self, rt=3.0):
        return self.R.animate(rate_func=smooth, run_time=rt).set_value(9.5)


def barra_escala(x=-0.62, y0=-2.6, y1=0.4, w=0.10):
    """Barra fina vertical de I/I₀ (0 → 4) à direita da cuba."""
    n = 120
    arr = np.zeros((n, 4, 4), np.uint8)
    I = np.linspace(4, 0, n)[:, None] * np.ones((1, 4))
    arr[..., :3] = mapa_rgb(I).astype(np.uint8)
    arr[..., 3] = 255
    im = ImageMobject(arr)
    im.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
    im.stretch_to_fit_width(w).stretch_to_fit_height(y1 - y0).move_to(P3(x, (y0 + y1) / 2))
    cx = Rectangle(width=w, height=y1 - y0).move_to(P3(x, (y0 + y1) / 2)).set_stroke(GEO, 0.8, 0.7).set_fill(opacity=0)
    l4 = ta("4", 15, CI, minimo=17).move_to(P3(x, y1 + 0.2))
    l0 = ta("0", 15, GEO, minimo=17).move_to(P3(x, y0 - 0.2))
    lt = rotulo_mu([("I/I_0", CI)], x, y1 + 0.55, size=22)
    for t in (l4, l0, lt):
        t._coluna = False
    return Group(im, cx), VGroup(l4, l0, lt)


# ═══════════════ hipérboles Δr = const (cursor), recortadas na cuba ═══════════════
def hiperbole(dr_u, rect=RECT, n=700):
    """r₂ − r₁ = dr_u (u); dr > 0 ⇒ mais perto de F₁ (esquerda). Do vértice para os dois lados, recortada."""
    c = 2.0
    a = abs(dr_u) / 2
    x0, y0, x1, y1 = rect
    if a < 1e-9:
        return [P3(-4.0, y) for y in np.linspace(y0 + 0.01, y1 - 0.01, n)]
    b = math.sqrt(c * c - a * a)
    sg = -1.0 if dr_u > 0 else 1.0
    pts = []
    for s in np.linspace(-3.0, 3.0, n):
        x = -4.0 + sg * a * math.cosh(s)
        y = -2.8 + b * math.sinh(s)
        if x0 + 0.01 < x < x1 - 0.01 and y0 + 0.01 < y < y1 - 0.01:
            pts.append(P3(x, y))
    # ordena do vértice (y = −2,8) para cima, com o trecho de baixo antes
    return pts


class LinhaCursor(VMobject):
    """Curva (tracejada ou cheia) traçada por cursor .fr 0 → 1 do comprimento."""

    def __init__(self, pts, cor, w=2.0, op=1.0, dash=(0.12, 0.08)):
        super().__init__()
        p = np.array([[q[0], q[1]] for q in pts])
        self.p, self.cor, self.w, self.op, self.dash = p, cor, w, op, dash
        self.s = np.r_[0, np.cumsum(np.hypot(np.diff(p[:, 0]), np.diff(p[:, 1])))]
        self.fr = ValueTracker(0.0)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        L_ = self.s[-1] * self.fr.get_value()
        self.clear_points()
        first = True
        if self.dash is None:
            if L_ > 1e-4:
                k = int(np.searchsorted(self.s, L_))
                q = np.vstack([self.p[:k], [np.interp(L_, self.s, self.p[:, 0]), np.interp(L_, self.s, self.p[:, 1])]])
                self.set_points_as_corners([P3(*r) for r in q])
                first = False
        else:
            a = 0.0
            dl, gp_ = self.dash
            while a < L_ - 1e-6:
                b = min(L_, a + dl)
                tt = np.linspace(a, b, 5)
                q = np.column_stack([np.interp(tt, self.s, self.p[:, 0]), np.interp(tt, self.s, self.p[:, 1])])
                if first:
                    self.set_points_as_corners([P3(*r) for r in q])
                    first = False
                else:
                    self.start_new_path(P3(*q[0]))
                    self.add_points_as_corners([P3(*r) for r in q[1:]])
                a += dl + gp_
        if first:
            self.set_points_as_corners([P3(*self.p[0]), P3(*self.p[0]) + RIGHT * 1e-4])
            self.set_stroke(self.cor, self.w, 0)
            return self
        self.set_stroke(self.cor, self.w, self.op)
        return self


def hip_familia(drs, cor, w, op, dash):
    out = []
    for d in drs:
        pts = hiperbole(d)
        if len(pts) > 2:
            out.append(LinhaCursor(pts, cor, w=w, op=op, dash=dash))
    return out


# ═══════════════ gráfico com cursor (eixos sobre a retícula) ═══════════════
class Curva(VMobject):
    """y = f(s) de s0 até s_cursor() (unidades de eixo), na origem (ox, oy) com escalas sx, sy."""

    def __init__(self, f, cursor, ox, oy, sx, sy, s1, cor, w=3.2, op=1.0, s0=0.0, n=360, dash=None, rola=False):
        super().__init__()
        self.rola = rola
        self.f, self.cur, self.ox, self.oy, self.sx, self.sy = f, cursor, ox, oy, sx, sy
        self.s0, self.s1, self.cor, self.w, self.op, self.dash = s0, s1, cor, w, op, dash
        self.ss = np.linspace(s0, s1, n)
        self.ys = np.array([f(s) for s in self.ss])
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def ponto(self, s):
        return P3(self.ox + s * self.sx, self.oy + self.f(s) * self.sy)

    def atualiza(self):
        bruto = self.cur.raw() if (self.rola and hasattr(self.cur, "raw")) else self.cur()
        if self.rola and bruto > self.s1:
            # osciloscópio: o tempo continua correndo e a janela anda (a curva nunca congela)
            sh = bruto - self.s1
            pts = [(self.ox + a * self.sx, self.oy + self.f(a + sh) * self.sy) for a in self.ss]
            self.clear_points()
            if self.dash:
                _tracos(self, [pts], dash=self.dash)
            else:
                self.set_points_as_corners([P3(*p) for p in pts])
            self.set_stroke(self.cor, self.w, self.op)
            return self
        sc = min(self.s1, max(self.s0, self.cur()))
        if sc <= self.s0 + 1e-6:
            self.set_points_as_corners([P3(self.ox, self.oy), P3(self.ox + 1e-4, self.oy)]).set_stroke(self.cor, self.w, 0)
            return self
        k = int(np.searchsorted(self.ss, sc))
        xs = np.r_[self.ss[:k], sc]
        ys = np.r_[self.ys[:k], self.f(sc)]
        pts = [(self.ox + a * self.sx, self.oy + b * self.sy) for a, b in zip(xs, ys)]
        self.clear_points()
        if self.dash:
            _tracos(self, [pts], dash=self.dash)
        else:
            self.set_points_as_corners([P3(*p) for p in pts])
        self.joint_type = LineJointType.ROUND
        self.set_stroke(self.cor, self.w, self.op)
        return self


def eixos(ox, oy, L_, h, hneg=None, rx="t", ry=(("y", X),), cor=DIM):
    return painel_eixos(ox, oy, L_, h, hneg=hneg, rot_x=rx, roty=ry, cor=cor)


class CursorT:
    """Cursor de eixo: s = (tc − t0)·vel, de 0 a smax (gráfico que nasce com o tempo)."""

    def __init__(self, cena, vel, smax, t0=None):
        self._cn = (lambda c_: (lambda: c_))(cena)
        self.v, self.smax = vel, smax
        self.t0 = cena.tc() if t0 is None else t0

    def __deepcopy__(self, memo):
        return self

    def __call__(self):
        return min(self.smax, max(0.0, (self._cn().tc() - self.t0) * self.v))

    def liga(self):
        self.t0 = self._cn().tc()
        return self

    def raw(self):
        return max(0.0, (self._cn().tc() - self.t0) * self.v)


# ═══════════════ fasores ═══════════════
def polar(c, ang, R):
    return np.array([c[0] + R * math.cos(ang), c[1] + R * math.sin(ang)])


def arco(c, r, a0, a1, cor=ANG, w=2.4):
    return Arc(radius=r, start_angle=a0, angle=a1 - a0, arc_center=P3(*c)).set_stroke(cor, w)


def fasores_losango(c, delta, R=1.25, phi=math.pi / 2):
    """Dois ponteiros iguais (A) simétricos em torno de phi, separados por delta; losango GEO tracejado; resultante."""
    c = np.asarray(c, float)
    a1, a2 = phi + delta / 2, phi - delta / 2
    p1, p2 = polar(c, a1, R), polar(c, a2, R)
    s = p1 + p2 - c
    circ = DashedVMobject(Circle(radius=R).move_to(P3(*c)), num_dashes=48, dashed_ratio=0.45).set_stroke(GEO, 1.0, 0.5)
    v1 = seta(c, p1, X1, w=3.2, ponta=0.2, larg=0.16)
    v2 = seta(c, p2, X2, w=3.2, ponta=0.2, larg=0.16)
    los = VGroup(tracejado(p1, s, GEO, w=1.4, op=0.85, dash=0.09), tracejado(p2, s, GEO, w=1.4, op=0.85, dash=0.09))
    vr = seta(c, s, X, w=4.4, ponta=0.24, larg=0.19)
    arc_ = arco(c, 0.5, a2, a1)
    ld = rotulo_mu([dl_], *polar(c, phi + delta / 4, 0.74), size=24)
    la1 = rotulo_mu([("A", X1)], *(p1 + 0.30 * np.array([math.cos(a1 + 0.5), math.sin(a1 + 0.5)])), size=24)
    la2 = rotulo_mu([("A", X2)], *(p2 + 0.30 * np.array([math.cos(a2 - 0.5), math.sin(a2 - 0.5)])), size=24)
    lr = rotulo_mu([ARES], s[0] + 0.62, s[1] + 0.05, size=24)
    return dict(circ=circ, v1=v1, v2=v2, los=los, vr=vr, arc=arc_, ld=ld, la1=la1, la2=la2, lr=lr, s=s)


# ═══════════════ tabela que cresce coluna a coluna (slot de cima à direita) ═══════════════
TAB_X = {"dr": 0.95, "d": 2.55, "a": 4.25, "I": 6.35}
TAB_TOP = 3.3
TAB_Y = [TAB_TOP - 0.92 - 0.5 * i for i in range(5)]
TAB_VAL = {
    "dr": ["0", "1{,}0", "1{,}5", "2{,}0", "3{,}0"],
    "d": ["0", r"\pi/3", r"\pi/2", r"2\pi/3", r"\pi"],
    "a": ["8{,}0", "6{,}9", "5{,}7", "4{,}0", "0"],
    "I": ["4", "3", "2", "1", "0"],
}
TAB_COR = {"dr": GEO, "d": ANG, "a": X, "I": CI}


def tab_cab(col):
    p = {
        "dr": [(r"\Delta r\ (\mathrm{cm})", GEO)],
        "d": [(r"\delta", ANG)],
        "a": [(r"2A\cos(\delta/2)\ (\mathrm{mm})", X)],
        "I": [(r"I/I_0", CI)],
    }[col]
    m = Fm(p, size=24, caneta=True)
    poe_em(m, TAB_X[col], TAB_TOP - 0.42, "center")
    m._coluna = False
    return m


def tab_cel(col, i):
    m = Fm([(TAB_VAL[col][i], TAB_COR[col])], size=28, caneta=True)
    poe_em(m, TAB_X[col], TAB_Y[i] - 0.09, "center")
    m._coluna = False
    return m


def tab_caixa():
    b = RoundedRectangle(corner_radius=0.10, width=7.1, height=3.15).set_stroke(GEO, 1.3, 0.9).set_fill("#07161F", 0.9)
    b.move_to(P3(0.45 + 7.1 / 2, TAB_TOP - 3.15 / 2))
    b.set_z_index(-1)
    ln = Line(P3(0.6, TAB_TOP - 0.62), P3(7.4, TAB_TOP - 0.62), stroke_width=1.0, color=GEO).set_stroke(opacity=0.55)
    return VGroup(b, ln)


# ═══════════════ cartão ENSINO MÉDIO ═══════════════
def cartao(x0, y0, k=1.0, z=25):
    """Cartão com canto superior esquerdo (x0, y0), escala k. Devolve dict(box, tit, l1a, l1b, l2a, l2b, chk1, chk2)."""
    w, h = 5.6, 3.1
    box = RoundedRectangle(corner_radius=0.12, width=w, height=h).set_stroke(GEO, 1.8).set_fill(CARD, 0.96)
    box.move_to(P3(w / 2, -h / 2))
    tit = txt("ENSINO MÉDIO", 17.6, GEO, up=False)
    poe_em(tit, 0.30, -0.45, "left")
    l1a = txt("CONSTRUTIVA: CRISTA COM CRISTA", 17.6, WH, up=False)
    l1b = Fm([DR, ("=n", WH), la_], size=30)
    l2a = txt("DESTRUTIVA: CRISTA COM VALE", 17.6, WH, up=False)
    l2b = Fm([DR, (r"=(n+\tfrac{1}{2})", WH), la_], size=30)
    for m, yy in ((l1a, -1.0), (l1b, -1.55), (l2a, -2.15), (l2b, -2.72)):
        poe_em(m, 0.30, yy, "left")
    chk1 = check_vec(w - 0.45, -1.3, s=0.30, cor=TURQ, w=3.6)
    chk2 = check_vec(w - 0.45, -2.45, s=0.30, cor=TURQ, w=3.6)
    g = VGroup(box, tit, l1a, l1b, l2a, l2b)
    allg = VGroup(g, chk1, chk2)
    allg.scale(k, about_point=ORIGIN).shift(P3(x0, y0))
    for m in (tit, l1a, l1b, l2a, l2b):
        for x in m.get_family():
            x._coluna = False
            x._mini_cartao = k < 0.9
    allg.set_z_index(z)
    return dict(g=g, box=box, tit=tit, l1a=l1a, l1b=l1b, l2a=l2a, l2b=l2b, chk1=chk1, chk2=chk2)


# ═══════════════ desenhos pequenos ═══════════════
def alto_falante(x, y, s=0.42, cor=GEO, nome=None, para=1):
    """Caixa de som: caixa + cone (trapézio) voltado para +x (para = 1) ou −x."""
    cx = Rectangle(width=0.28 * s / 0.42, height=0.5 * s / 0.42).move_to(P3(x, y)).set_stroke(cor, 1.6).set_fill(BLOCO, 1)
    k = s / 0.42
    cone = Polygon(P3(x + para * 0.14 * k, y + 0.12 * k), P3(x + para * 0.36 * k, y + 0.26 * k),
                   P3(x + para * 0.36 * k, y - 0.26 * k), P3(x + para * 0.14 * k, y - 0.12 * k)).set_stroke(cor, 1.6).set_fill(BLOCO, 1)
    g = VGroup(cx, cone)
    if nome:
        g.add(rotulo_mu([(r"\mathrm{" + nome + "}", WH)], x, y - 0.48 * k, size=22))
    return g


def fone_icone(x, y, s=1.0, cor=GEO):
    """Fone de ouvido: arco da tiara + duas conchas arredondadas."""
    arc_ = Arc(radius=0.42 * s, start_angle=0.15, angle=math.pi - 0.3, arc_center=P3(x, y)).set_stroke(cor, 2.6)
    c1 = RoundedRectangle(corner_radius=0.07 * s, width=0.2 * s, height=0.36 * s).move_to(P3(x - 0.42 * s, y - 0.02 * s)).set_stroke(cor, 1.8).set_fill(BLOCO, 1)
    c2 = c1.copy().move_to(P3(x + 0.42 * s, y - 0.02 * s))
    return VGroup(arc_, c1, c2)


def rmix(pares, x, y, tsize=15.0, ha="center", leg_=False):
    """Rótulo misto (texto Space Grotesk '@…' + MathTex para letras gregas que a fonte não tem, como λ e θ)."""
    m = linha(pares, size=tsize * 1.72, tsize=tsize, caneta=True)
    poe_em(m, x, y, ha)
    for q in m.get_family():
        q._coluna = False
        if leg_:
            q._mini_cartao = True
    return m


def com_fundo(m, pad=(0.14, 0.08), op=0.85):
    """Pílula escura atrás de um rótulo que cai sobre curvas."""
    r = RoundedRectangle(corner_radius=0.08, width=m.width + 2 * pad[0], height=m.height + 2 * pad[1]).move_to(m)
    r.set_fill(AGUA, op).set_stroke(width=0)
    r.set_z_index(m.z_index - 1 if m.z_index else 3)
    m.set_z_index(max(m.z_index, 4))
    return r


class Leitor(VGroup):
    """Leitura numérica viva com vírgula decimal (pt-BR): prefixo + valor + unidade, refeita só quando o texto muda."""

    def __init__(self, pref, fval, unid, x, y, cor=GEO, nd=1, size=24):
        super().__init__()
        self.pref, self.fval, self.unid, self.cor, self.nd, self.size = pref, fval, unid, cor, nd, size
        self.x, self.y = x, y
        self._s, self._cache = None, {}
        self.add(VMobject())
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        s = f"{self.fval():.{self.nd}f}".replace(".", "{,}").replace("-0{,}0", "0{,}0")
        if s != self._s:
            if s not in self._cache:
                m = Fm(list(self.pref) + [(s, self.cor), (self.unid, self.cor)], size=self.size, caneta=False)
                poe_em(m, self.x, self.y, "left")
                m._coluna = False
                self._cache[s] = m
            self.submobjects[0].become(self._cache[s])
            self._s = s
        return self


class BoiasEscada(VGroup):
    """As cinco boias da tabela, lado a lado, subindo e descendo em ω com as amplitudes 2A|cos(δ/2)|:
    8,0 · 6,9 · 5,7 · 4,0 · 0 mm (0,06 u por mm); régua âmbar fina do alcance de cada uma."""

    def __init__(self, cena, xs, y0, k=0.06):
        super().__init__()
        self._cn = (lambda c_: (lambda: c_))(cena)
        self.t0 = cena.tc()
        self.amp = [k * 2 * 4.0 * math.cos(d / 2) for d in (0, math.pi / 3, math.pi / 2, 2 * math.pi / 3, math.pi)]
        self.xs, self.y0 = xs, y0
        self.agua = tracejado((xs[0] - 0.5, y0), (xs[-1] + 0.5, y0), GEO, w=1.0, op=0.5, dash=0.08)
        self.reg = VGroup(*[seg((x, y0 - a), (x, y0 + a), ANG, 1.6, 0.6) for x, a in zip(xs, self.amp) if a > 1e-6])
        self.bs = VGroup(*[Boia(np.array([x, y0]), r=0.10) for x in xs])
        self.add(self.agua, self.reg, self.bs)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        t = self._cn().tc() - self.t0
        for b, x, a in zip(self.bs, self.xs, self.amp):
            b.move_to(P3(x, self.y0 + a * math.cos(OMT * t)))
        return self
