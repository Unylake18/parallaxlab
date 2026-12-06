"""yt_0089 · PB3 = B3-2 a energia se espalha (alvos 15–16) · B3-3 reflexão numa parede (alvo 17) · B3-4 refração (alvo 18).
Cuba vista de cima no Manim: cristas laranja contínuas, vales tracejados finos, raios lima, normais GEO, arcos âmbar.
Câmera lenta 10×: 0,30 m/s real ⇒ 1 u/s na tela a 1 u = 3,0 cm."""
from c89col import *  # noqa: F401,F403

VW = 1.0                       # velocidade das frentes na tela (u/s) na água funda (B3-3, B3-4)
LEGC = "VISTA DE CIMA · CUBA · 1 u = 3,0 cm · CÂMERA LENTA 10×"


def clip_raio(p0, d, rect):
    """Maior s ≥ 0 com p0 + s·d dentro do retângulo (x0, x1, y0, y1), e o menor s ≥ 0 em que entra; None se não cruza."""
    x0, x1, y0, y1 = rect
    s_in, s_out = 0.0, 1e9
    for p, dd, lo, hi in ((p0[0], d[0], x0, x1), (p0[1], d[1], y0, y1)):
        if abs(dd) < 1e-12:
            if p < lo or p > hi:
                return None
            continue
        a, b = (lo - p) / dd, (hi - p) / dd
        if a > b:
            a, b = b, a
        s_in, s_out = max(s_in, a), min(s_out, b)
    if s_out <= s_in + 1e-6:
        return None
    return s_in, s_out


class Familia(VGroup):
    """Família de frentes retas definida pelos PÉS numa linha horizontal y = yb: pé m em x = xr + passo·m + vx·t;
    cada frente sai do pé na direção d, recortada no retângulo. existe(m, t) decide quem já entrou; cresce(t) limita o
    comprimento a partir do pé (onda que nasce na fronteira). tau() = relógio da água (s)."""

    def __init__(self, tau, yb, xr, passo, vx, d, rect, cor, w=2.4, op=1.0, dash=None, existe=None, cresce=None, n=16):
        super().__init__()
        self._tau = (lambda f: (lambda: f))(tau)
        self.yb, self.xr, self.passo, self.vx = yb, xr, passo, vx
        self.d = np.array(d, float) / np.linalg.norm(d)
        self.rect, self.cor, self.w, self.op, self.dash = rect, cor, w, op, dash
        self._ex = (lambda f: (lambda: f))(existe)
        self._cr = (lambda f: (lambda: f))(cresce)
        self.al = ValueTracker(1.0)
        self.ms = list(range(-n, n + 1))
        self.lin = VGroup(*[VMobject().set_stroke(cor, w) for _ in self.ms])
        self.add(self.lin)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def pe(self, m, t=None):
        t = self._tau()() if t is None else t
        return self.xr + self.passo * m + self.vx * t

    def atualiza(self):
        t = self._tau()()
        ex, cr = self._ex(), self._cr()
        lmax = cr(t) if cr is not None else 1e9
        mc = int(round(-(self.vx * t + self.xr + 4.0) / self.passo))
        for m, ln in zip([mc + k for k in self.ms], self.lin):
            ok = ex(m, t) if ex is not None else True
            p0 = np.array([self.pe(m, t), self.yb])
            seg_ = clip_raio(p0, self.d, self.rect) if ok and lmax > 1e-3 else None
            if seg_ is not None:
                a, b = seg_
                b = min(b, lmax)
                if b <= a + 1e-3:
                    seg_ = None
            if seg_ is None:
                ln.set_points_as_corners([P3(0, 0), P3(1e-4, 0)]).set_stroke(opacity=0)
                continue
            A_, B_ = p0 + a * self.d, p0 + b * self.d
            if not self.dash:
                ln.set_points_as_corners([P3(*A_), P3(*B_)]).set_stroke(self.cor, self.w, self.op * self.al.get_value())
            else:
                L_ = float(np.linalg.norm(B_ - A_))
                dl, gp_ = self.dash
                ln.clear_points()
                s, first = 0.0, True
                while s < L_ - 1e-6:
                    e = min(L_, s + dl)
                    q0, q1 = A_ + (B_ - A_) * s / L_, A_ + (B_ - A_) * e / L_
                    if first:
                        ln.set_points_as_corners([P3(*q0), P3(*q1)])
                        first = False
                    else:
                        ln.start_new_path(P3(*q0))
                        ln.add_line_to(P3(*q1))
                    s += dl + gp_
                ln.set_stroke(self.cor, self.w, self.op * self.al.get_value())
        return self


class Pes(VGroup):
    """Pontinhos laranja com borda branca fina nos pés das cristas (correm pela parede/fronteira)."""

    def __init__(self, fam, x0, x1, existe=None, n=16, fios=()):
        super().__init__()
        self.fdir = [np.array(d, float) / np.linalg.norm(d) for d in fios]
        self.fal = ValueTracker(0.0)
        self._f = (lambda f: (lambda: f))(fam)
        self._ex = (lambda f: (lambda: f))(existe)
        self.x0, self.x1 = x0, x1
        self.ms = list(range(-n, n + 1))
        self.ds = VGroup(*[Circle(radius=0.085).set_fill(X, 1).set_stroke(WH, 1.0) for _ in self.ms])
        self.al = ValueTracker(1.0)
        self.fl = VGroup(*[Line(ORIGIN, RIGHT * 1e-3, stroke_width=1.3, color=LIM) for _ in range(len(self.ms) * len(self.fdir))])
        self.add(self.fl, self.ds)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        f = self._f()
        t = f._tau()()
        ex = self._ex()
        mc = int(round(-(f.vx * t + f.xr + 4.0) / f.passo))
        for m, d in zip([mc + k for k in self.ms], self.ds):
            x = f.pe(m, t)
            ok = (self.x0 + 0.05 < x < self.x1 - 0.05) and (ex(m, t) if ex is not None else True)
            d.move_to(P3(x, f.yb))
            op = self.al.get_value() if ok else 0.0
            d.set_fill(X, op).set_stroke(WH, 1.0, op)
            for j, u in enumerate(self.fdir):
                ln = self.fl[self.ms.index(m - mc) * len(self.fdir) + j]
                ln.put_start_and_end_on(P3(x, f.yb), P3(x, f.yb) + 0.75 * P3(u[0], u[1]))
                ln.set_stroke(LIM, 1.3, 0.55 * op * self.fal.get_value())
        return self


class Aneis(VGroup):
    """Anéis (cristas) que nascem na fonte a cada 1/5 s e crescem até rmax (esquema do B3-2)."""

    def __init__(self, tau, c, dr=0.4, vel=2.0, rmax=2.8, cor=X, w=1.8):
        super().__init__()
        self._tau = (lambda f: (lambda: f))(tau)
        self.c, self.dr, self.vel, self.rmax, self.cor, self.w = P3(*c), dr, vel, rmax, cor, w
        self.n = int(rmax / dr) + 2
        self.cs = VGroup(*[Circle(radius=0.1).set_stroke(cor, w).set_fill(opacity=0) for _ in range(self.n)])
        self.al = ValueTracker(1.0)
        self.add(self.cs)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        t = self._tau()()
        fase = (self.vel * t) % self.dr
        for i, c in enumerate(self.cs):
            r = fase + i * self.dr
            if r < 0.03 or r > self.rmax or r > self.vel * t:
                c.set_stroke(opacity=0)
                continue
            op = min(1.0, (self.rmax - r) / 0.35) * min(1.0, r / 0.2) * 0.85 * self.al.get_value()
            c.become(Circle(radius=r, arc_center=self.c).set_stroke(self.cor, self.w, op).set_fill(opacity=0))
        return self


def arco_ang(c, r, a0, a1, cor=ANG, w=2.0):
    return Arc(radius=r, arc_center=P3(*c), start_angle=a0, angle=a1 - a0).set_stroke(cor, w)


def raio_lima(a, b, w=2.6):
    return SetaF(a, b, LIM, w=w, ponta=0.22, larg=0.16)


def normal_tr(x, y0, y1):
    return DashedLine(P3(x, y0), P3(x, y1), dash_length=0.10, dashed_ratio=0.55, stroke_width=1.6, color=GEO).set_stroke(opacity=0.85)


def chave_h(x0, x1, y, cor=GEO, cima=True, w=2.0, h=0.13):
    s = -1 if cima else 1
    xm = (x0 + x1) / 2
    m = VMobject().set_points_as_corners([P3(x0, y + s * h), P3(x0, y), P3(x1, y), P3(x1, y + s * h)]).set_stroke(cor, w)
    t = Line(P3(xm, y), P3(xm, y - s * h), stroke_width=w, color=cor)
    return VGroup(m, t)


class PB3(C89P):
    ANTES = TIT["B3-1"]

    def corpo(self):
        self.b32()
        self.b33()
        self.b34()

    # ═══════════════════ B3-2 · A ENERGIA SE ESPALHA (alvos 15–16) ═══════════════════
    def b32(self):
        self.an("B3-2")
        cx, cy = -4.6, 0.1
        rel = Relogio(self, t=0.0)
        an = Aneis(rel, (cx, cy), dr=0.4, vel=2.0, rmax=2.8)
        fonte = Dot(P3(cx, cy), radius=0.08, color=WH)
        setor = AnnularSector(inner_radius=0.0, outer_radius=2.9, angle=PI / 6, start_angle=-PI / 12, arc_center=P3(cx, cy)).set_fill(CI, 0.12).set_stroke(width=0)
        a1 = Arc(radius=1.2, start_angle=-PI / 12, angle=PI / 6, arc_center=P3(cx, cy)).set_stroke(CI, 5.5)
        a2 = Arc(radius=2.4, start_angle=-PI / 12, angle=PI / 6, arc_center=P3(cx, cy)).set_stroke(CI, 5.5)
        r1 = rotulo_mu([("r", GEO)], cx + 1.2 * math.cos(-PI / 12) + 0.06, cy + 1.2 * math.sin(-PI / 12) - 0.30, size=24)
        r2 = rotulo_mu([("2r", GEO)], cx + 2.4 * math.cos(-PI / 12) + 0.08, cy + 2.4 * math.sin(-PI / 12) - 0.30, size=24)
        setas = VGroup(*[SetaF((cx + 3.0, cy + dy), (cx + 3.75, cy + dy * 1.45), CI, w=2.0, ponta=0.14, larg=0.12) for dy in (-0.25, 0.0, 0.25)])
        lg = legenda("VISTA DE CIMA · CUBA (ESQUEMA)", -7.6, -3.3)
        col = Col(self, LIN)
        # B3-2.p1 · a pontinha empurra a mesma potência: anéis e setor
        self.b()
        self.add(an)
        rel.liga(de=0.0)
        self.titulo(TIT["B3-2"], rt=1.0, extra=(GrowFromCenter(fonte),))
        self.play(FadeIn(setor), run_time=0.6)
        self.play(Create(a1), Create(a2), run_time=0.7)
        self.play(*[Create(s) for s in setas], run_time=0.6)
        self.rotulos(r1, r2, lg, ritmo=0.35)
        self.degrau("B3-2.p1", "anéis a cada 1/5 s; setor de 30°, arcos r e 2r")
        # B3-2.1 · no plano: P = I·2πr
        L1 = col.lin([("@NO PLANO: ", WH), PP, ("=", WH), II, (r"\cdot 2\pi", WH), rr_])
        self.linha_b(L1, rmax=1.6)
        self.degrau("B3-2.1", "P = I·2πr")
        # B3-2.2 · I ∝ 1/r ⇒ A ∝ 1/√r
        L2 = col.lin([II, ("=", WH), PP, (r"/(2\pi", WH), rr_, (r")\propto 1/", WH), rr_, (r"\ \Rightarrow\ ", WH), ("A", X), (r"\propto 1/", WH), RZ([rr_])])
        self.linha_b(L2, rmax=1.6, reserva=2.0)
        self.degrau("B3-2.2", "I = P/(2πr) ∝ 1/r ⇒ A ∝ 1/√r")
        self.ate_t(self.tb() - 1.0)
        self.marca("15_B3-2_plano_setor")
        # B3-2.3 + p2 · no espaço: a figura em perspectiva oblíqua
        self.b()
        for m in (an,):
            for x_ in m.get_family():
                x_.clear_updaters()
        self.play(*[FadeOut(m) for m in (an, fonte, setor, a1, a2, r1, r2, setas, lg)], run_time=0.4)
        self.remove(an, fonte, setor, a1, a2, r1, r2, setas, lg)
        ob = lambda x, y, z: P3(x + 0.45 * z, y + 0.30 * z)
        src = (-7.2, 0.0)

        def quad(d, s, n):
            xc = src[0] + d
            pts = [ob(xc, src[1] - s / 2, -s / 2), ob(xc, src[1] + s / 2, -s / 2), ob(xc, src[1] + s / 2, s / 2), ob(xc, src[1] - s / 2, s / 2)]
            g = VGroup(Polygon(*pts).set_fill(GEO, 0.12).set_stroke(GEO, 1.6))
            for i in range(1, n):
                g.add(Line(ob(xc, src[1] - s / 2 + s * i / n, -s / 2), ob(xc, src[1] - s / 2 + s * i / n, s / 2), stroke_width=1.0, color=GEO).set_stroke(opacity=0.6))
                g.add(Line(ob(xc, src[1] - s / 2, -s / 2 + s * i / n), ob(xc, src[1] + s / 2, -s / 2 + s * i / n), stroke_width=1.0, color=GEO).set_stroke(opacity=0.6))
            return g, pts
        q1, _ = quad(2.6, 1.25, 1)
        q2, c2 = quad(5.2, 2.5, 2)
        f2 = Dot(P3(*src), radius=0.09, color=WH)
        rays = VGroup(*[Line(P3(*src), c, stroke_width=1.6, color=LIM).set_stroke(opacity=0.9) for c in c2])
        lr1 = rotulo_mu([("r", GEO)], src[0] + 2.6 - 0.32, -1.12, size=24)
        lr2 = rotulo_mu([("2r", GEO)], src[0] + 5.2 - 0.62, -1.95, size=24)
        ax4 = tx("ÁREA ×4", src[0] + 5.2, 2.05, size=17, cor=GEO)
        ax4._coluna = False
        lg2 = legenda("ALTO-FALANTE NO ESPAÇO (PERSPECTIVA)", -7.6, -3.3)
        self.play(GrowFromCenter(f2), Create(rays), run_time=0.9)
        self.play(DrawBorderThenFill(q1[0]), *[Create(x_) for x_ in q1[1:]], run_time=0.7)
        self.play(DrawBorderThenFill(q2[0]), *[Create(x_) for x_ in q2[1:]], run_time=0.8)
        # a mesma potência atravessando seções cada vez maiores: a "folha" ciano anda com a frente (d = 0,5 → 4,6 u,
        # período 3 s), cresce com d e apaga com 1/d² (intensidade)
        t_f0 = self.t

        def folha_up(m):
            u = ((self.tc() - t_f0) / 3.0) % 1.0
            d = 0.5 + 4.9 * u
            s_ = d / 2.08
            xc = src[0] + d
            pts = [ob(xc, src[1] - s_ / 2, -s_ / 2), ob(xc, src[1] + s_ / 2, -s_ / 2), ob(xc, src[1] + s_ / 2, s_ / 2), ob(xc, src[1] - s_ / 2, s_ / 2)]
            op = min(1.0, (0.9 / d) ** 2) * min(1.0, u / 0.08) * min(1.0, (1 - u) / 0.08)
            m.set_points_as_corners(pts + [pts[0]]).set_fill(CI, 0.55 * op).set_stroke(CI, 1.4, 0.9 * op)
        folha = VMobject()
        folha_up(folha)
        folha.add_updater(folha_up)
        self.add(folha)
        L3 = col.lin([("@NO ESPAÇO: ", WH), PP, ("=", WH), II, (r"\cdot 4\pi", WH), ("r^2", GEO)])
        self.escs(L3, rmax=1.4, reserva=1.6)
        self.rotulos(lr1, lr2, ax4, lg2, ritmo=0.35)
        self.degrau("B3-2.3", "P = I·4πr²; quadrados 1×1 e 2×2 (ÁREA ×4)")
        # B3-2.4 · 4πr₁²I₁ = 4πr₂²I₂ ⇒ I₁/I₂ = r₂²/r₁²
        L4 = col.lin([(r"4\pi", WH), ("r_1^2", GEO), ("I_1", CI), (r"=4\pi", WH), ("r_2^2", GEO), ("I_2", CI), (r"\Rightarrow", WH), ("I_1/I_2", CI), ("=", WH), ("r_2^2/r_1^2", GEO)])
        self.linha_b(L4, rmax=1.6)
        self.degrau("B3-2.4", "4πr₁²I₁ = 4πr₂²I₂ ⇒ I₁/I₂ = r₂²/r₁²")
        # B3-2.5 · a sirene
        L5 = col.lin([("r_2", GEO), ("=", WH), ("r_1", GEO), RZ([("I_1/I_2", CI)]), (r"=15{,}0\cdot", WH), RZ([(r"0{,}250/0{,}010", WH)])])
        L5b = col.lin([("r_2", GEO), (r"=15{,}0\cdot", WH), RZ([("25", WH)]), (r"=75{,}0\ \mathrm{m}", WH)])
        self.linha_b(L5, L5b, rmax=1.6)
        self.degrau("B3-2.5", "r₂ = r₁√(I₁/I₂) = 15,0·√(0,250/0,010) · r₂ = 15,0·√25 = 75,0 m")
        # B3-2.6 · I ∝ A² ⇒ A ∝ 1/r
        L6 = col.lin([II, (r"\propto", WH), ("A^2", X), (r"\ \Rightarrow\ ", WH), ("A", X), (r"\propto 1/", WH), rr_])
        self.linha_b(L6, rmax=1.4)
        self.degrau("B3-2.6", "I ∝ A² ⇒ A ∝ 1/r")
        self.fim_ancora("16_B3-2_espaco_quadrado")

    # ═══════════════════ B3-3 · REFLEXÃO NUMA PAREDE (alvo 17) ═══════════════════
    def b33(self):
        self.an("B3-3")
        yw, lam = -2.2, 2.0
        rect = (-7.4, -0.6, yw, 3.2)
        T_m = self.alvo / FPS - 1.0
        t0 = self.t
        # relógio da água: na marca, tw ≡ 0 (mod 2 s) ⇒ pés em x = 4m − 3,21
        tw0 = -(T_m - self.tq(0))
        rel = Relogio(self, t=tw0)
        xr = 2 * (0.3 + yw * math.sin(math.radians(60)))          # −3,21
        n1 = np.array([0.5, -math.sqrt(3) / 2])
        s_TL = float(n1 @ np.array([-7.4, 3.2]))
        tw_ini = tw0

        def entrou(m, t, xr_=xr):
            sm = lambda tt: float(n1 @ np.array([xr_ + 4.0 * m + 2.0 * tt, yw]))
            return sm(t) >= s_TL - 1e-9 and sm(tw_ini) <= s_TL
        inc = Familia(rel, yw, xr, 4.0, 2.0 * VW, (math.cos(math.radians(30)), math.sin(math.radians(30))), rect, X, w=2.5, existe=entrou)
        vale = Familia(rel, yw, xr + 2.0, 4.0, 2.0 * VW, (math.cos(math.radians(30)), math.sin(math.radians(30))), rect, X, w=1.2, op=0.45,
                       dash=(0.09, 0.08), existe=lambda m, t: entrou(m, t, xr + 2.0))
        pes = Pes(inc, -7.4, -0.6, existe=entrou, fios=((-0.5, math.sqrt(3) / 2), (0.5, math.sqrt(3) / 2)))
        T3 = {"t": None}
        ref = Familia(rel, yw, xr, 4.0, 2.0 * VW, (-math.cos(math.radians(30)), math.sin(math.radians(30))), rect, XR, w=1.7, op=0.5,
                      existe=entrou, cresce=lambda t: 0.0 if T3["t"] is None else math.sqrt(3) * VW * max(0.0, t - T3["t"]))
        par = parede_h(-7.4, -0.6, yw, lado=-1)
        xo = -4.0
        nrm = normal_tr(xo, yw, yw + 3.6)
        L_ = 2.6
        ri = raio_lima((xo - L_ * 0.5, yw + L_ * math.sqrt(3) / 2), (xo - 0.03, yw + 0.06))
        rf = raio_lima((xo + 0.03, yw + 0.06), (xo + 2.5 * 0.5, yw + 2.5 * math.sqrt(3) / 2))
        ai = arco_ang((xo, yw), 1.0, PI / 2, PI / 2 + PI / 6)
        af = arco_ang((xo, yw), 1.0, PI / 3, PI / 2)
        ti = rotulo_mu([th1], xo - 0.36, yw + 1.38, size=24)
        tf = rotulo_mu([th1p], xo + 0.30, yw + 1.38, size=24)
        pti, ptf = [RoundedRectangle(corner_radius=0.1, width=m.width + 0.2, height=m.height + 0.14).set_fill(PILULA, 0.88).set_stroke(width=0).move_to(m) for m in (ti, tf)]
        for m_, z_ in ((pti, 4), (ptf, 4), (ti, 5), (tf, 5)):
            m_.set_z_index(z_)
        ch = chave_h(-7.21, -3.21, yw - 0.55, cima=False)
        lch = rotulo_mu([la_, (r"/\mathrm{sen}\,", WH), th_], -5.21, yw - 1.05, size=24)
        lg = legenda(LEGC, -7.4, 3.32)
        col = Col(self, LIN)
        # B3-3.p1 · frentes retas contra a parede, chegando de lado
        self.b()
        self.add(inc, vale, pes, ref)
        rel.liga(de=tw0)
        self.titulo(TIT["B3-3"], rt=1.0, extra=(DrawBorderThenFill(par[0]), Create(par[1])))
        self.rotulos(lg, ritmo=0.3)
        self.degrau("B3-3.p1", "frentes retas chegam de lado; pés correm pela parede")
        # B3-3.1 · θ do raio até a normal
        L1 = col.lin([th_, ("@: DO RAIO ATÉ A NORMAL", WH)])
        self.b()
        self.play(Create(nrm), Create(ri), run_time=0.7)
        self.play(Create(ai), run_time=0.4)
        self.rotulos(ti, ritmo=0.4, extra=(FadeIn(pti),))
        self.escs(L1, rmax=1.4)
        self.degrau("B3-3.1", "θ: do raio até a normal; normal tracejada e θ₁")
        # B3-3.2 · um pé a cada λ/sen θ (chave entre dois pés) + zoom do triângulo
        L2 = col.lin([("@NA PAREDE, UM PÉ DE CRISTA A CADA ", WH), la_, (r"/\mathrm{sen}\,", WH), th_])
        self.b()
        self.play(Create(ch), run_time=0.5)
        self.rotulos(lch, ritmo=0.4)
        zc, zr = P3(-1.7, 1.72), 1.35
        zd = zoom_disco(zc[0], zc[1], zr)
        hA, hB = zc + P3(-1.1, -0.55), zc + P3(1.1, -0.55)
        C_ = hA + (2.2 * math.cos(math.radians(30))) * P3(math.cos(math.radians(30)), math.sin(math.radians(30)))
        tri_h = Line(hA, hB, stroke_width=3.0, color=GEO)
        tri_c = Line(hA, C_, stroke_width=3.0, color=X)
        tri_l = Line(hB, C_, stroke_width=3.2, color=LIM)
        tri_a = Arc(radius=0.5, arc_center=hA, start_angle=0, angle=PI / 6).set_stroke(WH, 1.6)
        zt = rotulo_mu([th_], hA[0] + 0.82, hA[1] + 0.14, size=26)
        zl = rotulo_mu([la_], (hB[0] + C_[0]) / 2 + 0.3, (hB[1] + C_[1]) / 2 + 0.02, size=26)
        zh = rotulo_mu([la_, (r"/\mathrm{sen}\,", WH), th_], zc[0], hA[1] - 0.3, size=24)
        self.play(GrowFromCenter(zd), run_time=0.5)
        self.play(Create(tri_h), Create(tri_c), Create(tri_l), Create(tri_a), run_time=0.8)
        self.rotulos(zt, zl, zh, ritmo=0.4)
        self.escs(L2, rmax=1.4)
        self.degrau("B3-3.2", "um pé de crista a cada λ/sen θ; chave entre dois pés; zoom do triângulo")
        # B3-3.3 · a refletida nasce dos mesmos pés, com o mesmo λ
        L3 = col.lin([("@A REFLETIDA NASCE DOS MESMOS PÉS,", WH)])
        L3b = col.lin([("@COM O MESMO ", WH), la_])
        self.b()
        T3["t"] = rel()
        sai(self, zd, tri_h, tri_c, tri_l, tri_a, zt, zl, zh, rt=0.4)
        self.escs(L3, L3b, rmax=1.4, reserva=1.4)
        self.play(Create(rf), run_time=0.6)
        self.play(Create(af), run_time=0.4)
        self.rotulos(tf, ritmo=0.4, extra=(FadeIn(ptf), pes.fal.animate.set_value(1.0)))
        self.degrau("B3-3.3", "refletidas nascem dos mesmos pés (fase φ_r = 0,3 + 2·y_parede·sen 60°)")
        # B3-3.4 · λ/sen θ₁ = λ/sen θ′₁ ⇒ θ′₁ = θ₁
        L4 = col.lin([la_, (r"/\mathrm{sen}\,", WH), th1, ("=", WH), la_, (r"/\mathrm{sen}\,", WH), th1p, (r"\ \Rightarrow\ ", WH), th1p, ("=", WH), th1])
        self.linha_b(L4, rmax=1.4)
        self.degrau("B3-3.4", "λ/sen θ₁ = λ/sen θ′₁ ⇒ θ′₁ = θ₁")
        self.ate_t(T_m)
        print(f"[cuba] B3-3 marca tw = {rel():.3f} s; pés em {[round(inc.pe(m), 3) for m in range(-1, 2)]}")
        self.marca("17_B3-3_reflexao_parede")
        self.fecha_ancora(keep=())

    # ═══════════════════ B3-4 · REFRAÇÃO: A FAIXA RASA (alvo 18) ═══════════════════
    def b34(self):
        self.an("B3-4")
        yb = -0.4
        th2r = math.asin(0.25)
        T_m = self.alvo / FPS - 1.0
        t0 = self.t
        tw0 = -(T_m - self.tq(0))
        rel = Relogio(self, t=tw0)
        xr = -3.2
        rect_c = (-7.4, -0.6, yb, 3.2)
        rect_b = (-7.4, -0.6, -3.4, yb)
        n1 = np.array([0.5, -math.sqrt(3) / 2])
        s_TL = float(n1 @ np.array([-7.4, 3.2]))
        tw_ini = tw0

        def entrou(m, t, xr_=xr):
            sm = lambda tt: float(n1 @ np.array([xr_ + 4.0 * m + 2.0 * tt, yb]))
            return sm(t) >= s_TL - 1e-9 and sm(tw_ini) <= s_TL
        dc = (math.cos(math.radians(30)), math.sin(math.radians(30)))
        db = (-math.cos(th2r), -math.sin(th2r))
        dr_ = (-math.cos(math.radians(30)), math.sin(math.radians(30)))
        inc = Familia(rel, yb, xr, 4.0, 2.0 * VW, dc, rect_c, X, w=2.5, existe=entrou)
        vin = Familia(rel, yb, xr + 2.0, 4.0, 2.0 * VW, dc, rect_c, X, w=1.2, op=0.45, dash=(0.09, 0.08), existe=lambda m, t: entrou(m, t, xr + 2.0))
        tra = Familia(rel, yb, xr, 4.0, 2.0 * VW, db, rect_b, X, w=2.2, existe=entrou)
        vtr = Familia(rel, yb, xr + 2.0, 4.0, 2.0 * VW, db, rect_b, X, w=1.1, op=0.45, dash=(0.08, 0.07), existe=lambda m, t: entrou(m, t, xr + 2.0))
        ref = Familia(rel, yb, xr, 4.0, 2.0 * VW, dr_, rect_c, XR, w=1.4, op=0.30, existe=entrou)
        placa = Rectangle(width=6.8, height=3.0).move_to(P3(-4.0, -1.9)).set_fill(GEO, 0.10).set_stroke(GEO, 1.0, 0.35)
        fr = DashedLine(P3(-7.4, yb), P3(-0.6, yb), dash_length=0.12, dashed_ratio=0.6, stroke_width=1.8, color=GEO)
        pl = pilula("PLACA DE VIDRO: ÁGUA RASA", -7.25, -3.12, ha="left")
        xo = -3.2
        nrm = normal_tr(xo, yb - 2.6, yb + 3.0)
        L1_ = 2.8
        ri = raio_lima((xo - L1_ * 0.5, yb + L1_ * math.sqrt(3) / 2), (xo - 0.02, yb + 0.04))
        rt_ = raio_lima((xo + 0.01, yb - 0.04), (xo + 2.4 * math.sin(th2r), yb - 2.4 * math.cos(th2r)))
        a1 = arco_ang((xo, yb), 1.1, PI / 2, PI / 2 + PI / 6)
        a2 = arco_ang((xo, yb), 1.1, -PI / 2, -PI / 2 + th2r)
        t1 = rotulo_mu([th1], xo - 0.34, yb + 1.4, size=24)
        t2 = rotulo_mu([th2], xo + 0.98, yb - 1.25, size=24)
        ch = chave_h(-7.2, -3.2, yb + 0.18, cima=True)
        l12 = rotulo_mu([(r"12\ \mathrm{cm}", GEO)], -5.2, yb + 0.58, size=22)
        lg = legenda(LEGC, -7.4, 3.32)
        col = Col(self, LIN[:6])
        # B3-4.1 + p1 · água rasa sobre a placa; as frentes atravessam a fronteira
        L1 = col.lin([("@ÁGUA RASA: ", WH), ("v_2", VEL), (r"=0{,}15\ \mathrm{m/s}", WH)])
        self.b()
        self.add(placa, inc, vin, tra, vtr, ref)
        rel.liga(de=tw0)
        self.titulo_e(TIT["B3-4"], L1, ritmo=0.6, extra=(FadeIn(placa), Create(fr)))
        self.add(fr)
        self.rotulos(pl[1], lg, ritmo=0.3, extra=(FadeIn(pl[0]),))
        self.add(pl)
        self.degrau("B3-4.1", "água rasa v₂ = 0,15 m/s; frentes entram e atravessam a fronteira")
        # B3-4.2 · mesmo f: λ₂ = 3,0 cm; mini-cartão no slot direito e o ✓ 3 reacende
        L2 = col.lin([("@MESMO ", WH), ("f", VEL), ("@: ", WH), la2, ("=", WH), ("v_2", VEL), ("/", WH), ("f", VEL)])
        L2b = col.lin([la2, (r"=0{,}15/5{,}0=0{,}030\ \mathrm{m}=3{,}0\ \mathrm{cm}", WH)])
        mc = cartao_em(SLOTS["dir"][0], SLOTS["dir"][1] - 0.3, MINI_K, oks=(0, 1, 2))     # v-final: 0,3 u mais baixo
        for c_ in mc.chk:
            c_.set_stroke(opacity=0.6)
        self.b()
        self.play(*entra_cartao(mc, ritmo=0.12), run_time=0.9)
        self.add(mc)
        self.play(mc.chk[2].animate.set_stroke(opacity=1.0), run_time=0.5)
        self.escs(L2, L2b, rmax=1.4)
        self.degrau("B3-4.2", "λ₂ = v₂/f = 0,15/5,0 = 0,030 m = 3,0 cm · ✓ 3 reacende")
        # B3-4.3 + p2 · casar na fronteira: os dois triângulos com a mesma hipotenusa
        self.b()
        self.play(Create(nrm), Create(ri), Create(rt_), run_time=0.8)
        self.play(Create(a1), Create(a2), run_time=0.5)
        self.rotulos(t1, t2, ritmo=0.4)
        self.play(Create(ch), run_time=0.5)
        p12 = RoundedRectangle(corner_radius=0.1, width=l12.width + 0.22, height=l12.height + 0.14).set_fill(PILULA, 0.88).set_stroke(width=0).move_to(l12)
        p12.set_z_index(4)
        l12.set_z_index(5)
        self.rotulos(l12, ritmo=0.4, extra=(FadeIn(p12),))
        # os dois triângulos com a mesma hipotenusa, num zoom limpo (escala 0,58 do desenho)
        zc_, zr_, kz = np.array([-1.55, 1.68]), 1.45, 0.58
        zd4 = zoom_disco(zc_[0], zc_[1], zr_)
        zd4.set_fill(ZOOM_F, 0.95)
        A_ = zc_ + np.array([-1.16, 0.0])
        B_ = zc_ + np.array([1.16, 0.0])
        Cc = A_ + 4.0 * kz * math.cos(math.radians(30)) * np.array(dc)
        Cb = B_ + 4.0 * kz * math.cos(th2r) * np.array(db)
        hip = Line(P3(*A_), P3(*B_), stroke_width=3.0, color=GEO)
        trc = VGroup(Line(P3(*A_), P3(*Cc), stroke_width=2.4, color=X), Line(P3(*B_), P3(*Cc), stroke_width=3.0, color=LIM))
        trb = VGroup(Line(P3(*B_), P3(*Cb), stroke_width=2.4, color=X), Line(P3(*A_), P3(*Cb), stroke_width=3.0, color=LIM))
        lc = rotulo_mu([la1], (B_[0] + Cc[0]) / 2 - 0.3, (B_[1] + Cc[1]) / 2 + 0.0, size=28)
        lb = rotulo_mu([la2], zc_[0] - 0.62, zc_[1] - 0.24, size=28)
        lh = rotulo_mu([(r"12\ \mathrm{cm}", GEO)], zc_[0] + 0.2, zc_[1] + 0.2, size=24)
        for m in (hip, trc, trb, lc, lb, lh):
            m.set_z_index(6)
        zd4.set_z_index(5)
        trc_all = VGroup(zd4, hip, trc, trb)
        self.play(GrowFromCenter(zd4), run_time=0.4)
        self.play(Create(hip), Create(trc), Create(trb), run_time=0.8)
        self.rotulos(lc, lb, lh, ritmo=0.4)
        trc, trb = trc_all, VGroup(lh)
        p3 = [la1, (r"/\mathrm{sen}\,", WH), th1, ("=", WH), la2, (r"/\mathrm{sen}\,", WH), th2, (r"=12\ \mathrm{cm}", WH)]
        L3 = col.lin([("@CASAR NA FRONTEIRA:", WH)])
        L3b = col.poe(Fm(p3))
        r3 = self.ritmo_ate(L3, L3b, extra_t=1.0, rmax=1.4)
        self.pena(L3, ritmo=r3)
        n12 = ii(p3, 7)[-4:]
        self.escreve(L3b, voos=[(l12[0], n12)], ritmo=r3, nota="12 cm da chave (lembrete)")
        self.degrau("B3-4.3", "λ₁/sen θ₁ = λ₂/sen θ₂ = 12 cm; dois triângulos com a mesma hipotenusa")
        # B3-4.4 · razão dos senos = v₁/v₂ (os f riscados por glyph map)
        self.b()
        p4 = [(r"\mathrm{sen}\,", WH), th1, (r"/\mathrm{sen}\,", WH), th2, ("=", WH), (r"\lambda_1/\lambda_2", LIM), ("=(", WH), ("v_1", VEL), ("/", WH), ("f", VEL), (")/(", WH), ("v_2", VEL), ("/", WH), ("f", VEL), (")=", WH), ("v_1/v_2", VEL)]
        L4 = col.poe(Fm(p4))
        i_eq = ii(p4, 14)
        pri = VGroup(*[L4[0][i] for i in range(0, i_eq[0] + 1)])
        pri._tex = "sen θ₁/sen θ₂ = λ₁/λ₂ = (v₁/f)/(v₂/f)"
        L4._em_caneta = True
        r4_ = self.ritmo_ate(pri, extra_t=3.2, rmax=1.4)
        self.play(caneta(pri, ritmo=r4_), run_time=caneta(pri.copy(), ritmo=r4_).tot)
        self._reg_pena(pri)
        rs = self.riscos(L4, [ii(p4, 9), ii(p4, 13)])
        vv = ii(p4, 15)
        eq = VGroup(L4[0][i_eq[1]], L4[0][vv[2]])
        eq._tex = "= /"
        t1v = TransformFromCopy(VGroup(*[L4[0][i] for i in ii(p4, 7)]).copy(), VGroup(*[L4[0][i] for i in vv[0:2]]), path_arc=-0.5)
        t2v = TransformFromCopy(VGroup(*[L4[0][i] for i in ii(p4, 11)]).copy(), VGroup(*[L4[0][i] for i in vv[3:5]]), path_arc=-0.5)
        self.play(t1v, t2v, caneta(eq, ritmo=0.8), run_time=1.0)
        self.remove(t1v.mobject, t2v.mobject, eq, pri)
        self.play(*[FadeOut(r_) for r_ in rs], run_time=0.4)
        self.remove(*rs)
        L4._em_caneta, L4._esc = False, True
        self.add(L4)
        self._reg_pena(L4, "pena-gm")
        print(f"[gm] {self.lote} {self._aid} {self.t:8.2f} mapa=B3-4.4 f riscados, v₁ e v₂ voam para v₁/v₂")
        self.degrau("B3-4.4", "sen θ₁/sen θ₂ = λ₁/λ₂ = (v₁/f)/(v₂/f) = v₁/v₂ (f riscados)")
        # B3-4.5 · sen θ₂ = 0,25
        self.play(*[FadeOut(m) for m in (trc, trb, lc, lb)], run_time=0.4)
        self.remove(trc, trb, lc, lb)
        L5 = col.lin([(r"\mathrm{sen}\,", WH), th2, (r"=(0{,}15/0{,}30)\cdot\mathrm{sen}\,30^\circ=0{,}50\cdot 0{,}50=0{,}25", WH)])
        self.linha_b(L5, rmax=1.4)
        self.degrau("B3-4.5", "sen θ₂ = (0,15/0,30)·sen 30° = 0,50·0,50 = 0,25")
        # B3-4.6 · θ₂ ≈ 14°
        L6 = col.lin([th2, (r"=\mathrm{arcsen}\,0{,}25\approx 14^\circ", WH)])
        self.linha_b(L6, rmax=1.4)
        self.degrau("B3-4.6", "θ₂ = arcsen 0,25 ≈ 14°")
        self.ate_t(T_m)
        print(f"[cuba] B3-4 marca tw = {rel():.3f} s; pés em {[round(inc.pe(m), 3) for m in range(-1, 2)]}")
        self.marca("18_B3-4_refracao_faixa_rasa")
        self.fecha_ancora(keep=())
