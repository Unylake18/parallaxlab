"""yt_0076 · PB3 = B3-1 a receita · B3-2 o pêndulo pela energia · B3-3 o topo · B3-4 o pêndulo que dá a volta (alvos 13–16)."""
from k76 import *  # noqa: F401,F403
from k76 import _base_y  # noqa: F401

W2 = (r"\omega^2", VEL)
MGL = [PM, PG, PL]


def haste(px_, py_, L_, th, r, rb, pivo=None, sup=False):
    """haste rígida + bolinha (Three.js); th em rad a partir de baixo."""
    bx, by = px_ + L_ * math.sin(th), py_ - L_ * math.cos(th)
    o = [{"t": "suporte", "x": px_, "y": py_, "w": 0.9}] if sup else []
    o += [{"t": "barra", "a": [px_, py_, 0.0], "b": [bx, by, 0.0], "r": r, "mat": "aco"}, {"t": "esfera", "x": bx, "y": by, "r": rb, "mat": "bola"}]
    if pivo:
        o.append({"t": "esfera", "x": px_, "y": py_, "r": pivo, "mat": "acoesc"})
    return o


class PB3(Base):
    ANTES = "A TIGELA DE VERDADE"

    def corpo(self):
        # ── B3-1 · a receita pela energia ────────────────────────────────────────────────────────────────
        self.an("B3-1")
        ic = Ap(self, lambda: [{"t": "mola2d", "x0": -7.2, "x1": -6.35, "y": 2.0, "s": 0.42, "ext": 0.5},
                               {"t": "pendulo", "x": -6.6, "y": 1.45, "L": 0.85, "th": 20, "r": 0.11, "mat": "bola", "sup": True, "fio": 0.012},
                               {"t": "regua", "x": -6.6, "y": 0.1, "th": 15, "L": 0.75, "w": 0.09, "furos": []},
                               {"t": "torcao", "x": -6.6, "y": -1.45, "R": 0.35, "Lf": 0.52, "th": 25, "s": 1},
                               {"t": "tuboU", "x0": -6.95, "x1": -6.25, "yb": -2.55, "top": -1.95, "yl": -2.05, "yr": -2.25, "raio": 0.09}])
        self.troca("A RECEITA PELA ENERGIA", extra=(ic.ver(),), rt=0.6)
        self.b()
        l1 = col(0, [("E", WH), (r"=\tfrac{1}{2}", WH), ("M_{ef}", MAS), (r"\dot{q}^2", VEL), ("+", WH), ("U(q)", UPOT)])
        self.esc(l1)
        self.b()
        l2 = col(1, [W2, ("=", WH), ("U''(q_0)", UPOT), ("/", WH), ("M_{ef}", MAS)])
        self.esc(l2)
        self.b()
        res = [((r"x", X), [("k", KM), ("/", WH), PM], None), ((TH, ANG), [PG, ("/", WH), PL], "o pêndulo simples"),
               ((TH, ANG), [PM, PG, ("d", GEO), ("/", WH), ("I", MAS)], "o pêndulo físico"), ((TH, ANG), [(r"\kappa", KM), ("/", WH), ("I", MAS)], "o fio torcido"),
               (("z", X), [("2", WH), PG, ("/", WH), ("l", GEO)], "a água no tubo")]
        for (q_, r_, fr), yy in zip(res, (2.0, 1.0, 0.0, -1.0, -2.0)):
            if fr and self.t_gat(fr) > self.t:
                self.gat(fr)
            m = poe_em(Fm([q_, (r"\to", WH), W2, ("=", WH), *r_], size=28.8), -5.3, yy - 0.2)
            m._coluna = False
            self.pena(m, ritmo=0.5)
        self.b()
        self.play(Create(moldura(0.45, 1.25, 4.6, 2.2)), run_time=0.8)
        self.gat("o bloco pendurado numa mola vertical")
        mov = {"t0": None}
        w_ = 2 * math.pi / 1.6
        yc = lambda: -0.15 - (0.2 * math.cos(w_ * (self.tc() - mov["t0"])) if mov["t0"] is not None else 0.0)
        mv = Ap(self, lambda: [{"t": "barra", "a": [-2.2, 2.9, 0.0], "b": [-1.0, 2.9, 0.0], "r": 0.05, "mat": "acoesc"},
                               {"t": "helice", "a": [-1.6, 2.85], "b": [-1.6, yc() + 0.35], "r": 0.16, "n": 9, "fio": 0.022},
                               {"t": "bloco", "x": -1.6, "y": yc(), "w": 0.7, "h": 0.7, "mat": "placa"}])
        q = Square(side_length=0.72).set_stroke(MAS, 2.0)

        def _q(m):
            m.move_to(P3(-1.6, yc())).set_stroke(opacity=mv.al.get_value())
        q.add_updater(_q)
        _q(q)
        ln = tracejado((-2.5, 0.9), (-0.7, 0.9), WH, 1.5, 0.6)
        rn = VGroup(tx("COMPRIMENTO", -1.1, 0.66, 16, DIM, ha="left"), tx("NATURAL", -1.1, 0.4, 16, DIM, ha="left"))
        self.add(q)
        self.play(mv.ver(), *E(ln), run_time=0.8)
        self.rotulos(rn, ritmo=0.4)
        self.b()
        l3 = col(2, [("@MOLA VERTICAL:", WH), ("U", UPOT), (r"=\tfrac{1}{2}", WH), ("k", KM), ("y^2", X), ("-", WH), PM, PG, ("y", X)])
        self.esc(l3, rmin=0.4)
        self.b()
        ly = tracejado((-2.5, -0.15), (-0.7, -0.15), X, 2.0, 1)
        ry = rot([("y_0", X)], -2.6, -0.24, 26.4, "right")
        l4p = [("d", WH), ("U", UPOT), ("/d", WH), ("y", X), ("=0", WH), (AR, WH), ("y_0", X), ("=", WH), PM, PG, ("/", WH), ("k", KM), (r";\quad ", WH), ("U''(y_0)", UPOT), ("=", WH), ("k", KM)]
        l4 = col(3, l4p)
        self.play(Create(ly), caneta(pend_txt(ry)), run_time=0.8)
        self.escreve(l4, voos=[(ry, ii(l4p, 6))], nota="y0")
        self.degrau("B3-1.4", "dU/dy = 0 ⇒ y0 = mg/k antes de U''(y0) = k")
        self.gat("a gravidade só muda")
        mov["t0"] = self.tc() + 1.6 * 0.75
        mov["t0"] = None
        ini = self.tc()
        # puxa 0,35 u para baixo e solta: MHS em torno de y0, o novo fundo do vale
        puxa = ValueTracker(0.0)
        yc = lambda: -0.15 - (0.2 * math.cos(w_ * (self.tc() - mov["t0"])) if mov["t0"] is not None else 0.2 * puxa.get_value())
        self.play(puxa.animate.set_value(1.0), run_time=0.7)
        mov["t0"] = self.tc()
        n = math.floor((self.alvo / FPS - 0.4 - mov["t0"] - 0.4) / 0.8)
        self.ate_t(mov["t0"] + 0.4 + 0.8 * n)
        self.marca("13_B3-1_receita")
        # ── B3-2 · o pêndulo pela energia ────────────────────────────────────────────────────────────────
        self.an("B3-2")
        q.clear_updaters()
        p = Mov(self, "pend2", math.radians(25), nome="B3-2", tmax=80)
        PX2, PY2, L2 = -4.0, 3.1, 2.4
        bola = lambda: (PX2 + L2 * math.sin(p()), PY2 - L2 * math.cos(p()))
        ap = Ap(self, lambda: [{"t": "suporte", "x": PX2, "y": PY2, "w": 1.0}, {"t": "pendulo", "x": PX2, "y": PY2, "L": L2, "th": math.degrees(p()), "r": 0.24, "mat": "bola", "sup": False, "fio": 0.02}])
        ox, oy = -4.0, -3.2
        ax = eixo_u(ox, oy, 3.4, 2.6, [(TH, ANG)], x0=-3.4)
        th_ = np.linspace(-np.pi, np.pi, 400)
        cv = pc(ox + th_, oy + (1 - np.cos(th_)), UPOT, 4.4)
        vert = tracejado((PX2, PY2), (PX2, PY2 - L2 - 0.2), WH, 1.6, 0.6)
        arc = arco_th(PX2, PY2, lambda: math.degrees(p()), r=0.8)
        lth = rotulo_th(PX2, PY2, lambda: math.degrees(p()), r=0.8, size=28.8, pequeno=True)
        self.troca("O PÊNDULO PELA ENERGIA", extra=(ap.ver(), *E(ax), Create(cv), Create(vert)), rt=0.8)
        ar = aro(bola, 0.26, ap)
        self.add(ar, arc, lth)
        # ponto magenta percorrendo U(θ) com o pêndulo, e o θ correspondente no eixo
        pth = segue_f(Dot(radius=0.11, color=UPOT).set_z_index(4), lambda: (ox + p(), oy + 1 - math.cos(p())))
        lth2 = Line(ORIGIN, UP, stroke_width=2.2, color=ANG)

        def _lt(m):
            h_ = 1 - math.cos(p())
            m.put_start_and_end_on(P3(ox + p(), oy), P3(ox + p(), oy + max(0.004, h_)))
        _lt(lth2)
        self.add(lth2)
        lth2.add_updater(_lt)
        self.play(*E(pth), run_time=0.3)
        self.b()
        l1p = [(r"U(\theta)", UPOT), ("=", WH), *MGL, (r"(1-\cos", WH), (TH, ANG), (")", WH)]
        l1 = col(0, l1p)
        self.escreve(l1, voos=[(lth, ii(l1p, 6))], nota="θ")
        self.b()
        self.esc(col(1, [("M_{ef}", MAS), ("=", WH), PM, ("L^2", GEO)]))
        self.b()
        self.esc(col(2, [("U''(0)", UPOT), ("=", WH), *MGL, (r"\cos 0=", WH), *MGL]))
        self.degrau("B3-2.3", "U''(0) = mgL cos 0 = mgL")
        self.b()
        l4p = [W2, ("=", WH), *MGL, ("/(", WH), PM, ("L^2", GEO), (")", WH)]
        l4 = col(3, l4p)
        self.esc(l4, rmax=0.8)
        i5 = ii(l4p, 6) + [ii(l4p, 7)[1]] if False else None
        rs = [risco(l4, ii(l4p, 2)), risco(l4, ii(l4p, 6)), risco(l4, ii(l4p, 4)), risco(l4, [ii(l4p, 7)[1]])]
        self.play(*[Create(r) for r in rs], run_time=0.7)
        l4bp = [("=", WH), PG, ("/", WH), PL]
        l4b = poe(Fm(l4bp), LIN[3], l4.get_right()[0] + 0.12)
        self.gm("B3-2.4 m e L cancelam", l4, l4b, [(ii(l4p, 1), [0]), (ii(l4p, 3), [1]), ([ii(l4p, 5)[0]], [2]), ([ii(l4p, 7)[0]], [3])], copia=True, rt=1.2)
        self.add(l4)
        self.degrau("B3-2.4", "ω² = mgL/(mL²) = g/L (m e L cancelam por glyph map)")
        thp = np.linspace(-2.0, 2.0, 300)
        par = pct(ox + thp, oy + thp ** 2 / 2, KM, 3.0)
        fx = VMobject().set_points_as_corners([P3(ox + a, oy + 1 - math.cos(a)) for a in thp] + [P3(ox + a, oy + a * a / 2) for a in thp[::-1]]).set_fill(KM, 0.0).set_stroke(width=0)
        self.add(fx)
        self.b()
        self.esc(col(4, [(r"1-\cos", WH), (TH, ANG), (r"\leq", WH), (TH + "^2", ANG), ("/2", WH), ("@: U ABAIXO DA PARÁBOLA", WH)]), extra=(LaggedStart(*[Create(d) for d in par], lag_ratio=0.05),), rmax=0.9)
        self.play(fx.animate.set_fill(opacity=0.12), run_time=0.6)
        self.gat("em setenta graus")
        t7 = math.radians(70)
        l70 = tracejado((ox + t7, oy), (ox + t7, oy + t7 ** 2 / 2), KM, 2.0, 1, dash=0.07)
        d70 = Dot(P3(ox + t7, oy + 1 - math.cos(t7)), radius=0.08, color=UPOT)
        self.play(Create(l70), *E(d70), run_time=0.6)
        self.rotulos(tx("70°: 88 %", ox + t7 + 0.2, oy + 0.36, 20, WH, ha="left"))
        print(f"[grafico] B3-2 U/parábola em 70° = {(1 - math.cos(t7)) / (t7 ** 2 / 2):.4f}")
        self.ate_quando(p, math.radians(25), self.alvo / FPS - 0.3)
        self.marca("14_B3-2_pendulo_energia")
        # ── B3-3 · o topo ────────────────────────────────────────────────────────────────────────────────
        self.an("B3-3")
        ox, oy = -4.0, -3.0
        ax3 = eixo_u(ox, oy, 3.4, 1.7, [(TH, ANG)], x0=-3.4)
        th4 = np.linspace(-2 * np.pi, 2 * np.pi, 600)
        c3 = pc(ox + th4 / 2, oy + 0.7 * (1 - np.cos(th4)), UPOT, 4.2)
        PX3, PY3 = -4.0, 0.4
        md = {"m": Mov(self, "pend1m", math.radians(179), nome="B3-3 topo", tmax=12, ligado=False), "freia": None}
        integ = md["m"].ig
        tq = float(np.argmax(np.degrees(integ.X) <= 100)) * integ.h

        def th3():
            m = md["m"]
            return m() if m.tau() < tq else math.radians(100)
        ap3 = Ap(self, lambda: haste(PX3, PY3, 2.0, th3(), 0.05, 0.2, sup=True))
        v3 = tracejado((-4, 0.4), (-4, 2.9), WH, 1.6, 0.6)
        self.troca("O TOPO: CURVATURA NEGATIVA", keep=(cv,), extra=(*E(ax3), Transform(cv, c3), ap3.ver(), Create(v3)), rt=1.0)
        pis = VGroup(*[Dot(P3(ox + s * math.pi / 2, oy + 1.4), radius=0.09, color=WH) for s in (-1, 1)])
        lpi = [rot([("-", ANG), (r"\pi", ANG)], ox - math.pi / 2, oy - 0.45, 26.4), rot([(r"\pi", ANG)], ox + math.pi / 2, oy - 0.45, 26.4)]
        self.gat("um topo em téta igual a pi")
        self.play(*E(pis), run_time=0.4)
        self.rotulos(*lpi)
        self.b()
        self.esc(col(0, [(TH, ANG), (r"=\pi:\ \ ", WH), ("d", WH), ("U", UPOT), ("/d", WH), (TH, ANG), (r"=0,\ \ ", WH), (r"U''(\pi)", UPOT), ("=-", WH), *MGL, ("<0", WH)]))
        self.degrau("B3-3.1", "U''(π) = −mgL < 0")
        rh = tx("HASTE RÍGIDA", -3.3, 0.2, 20, ha="left")
        self.rotulos(rh)
        rphi = rot([(r"\varphi", ANG)], -4.42, 1.95, 28.8)

        def _arc(m):
            f = math.pi - th3()
            m.become(Arc(radius=1.35, start_angle=PI / 2, angle=-max(1e-3, f), arc_center=P3(PX3, PY3)).set_stroke(ANG, 3.0, 1 if f < 1.6 else 0))
        arc3 = Arc(radius=1.35)
        _arc(arc3)
        arc3.add_updater(_arc)
        self.b()
        self.add(arc3)
        self.rotulos(rphi)
        self.esc(col(1, [(TH, ANG), (r"=\pi+", WH), (r"\varphi", ANG), (r":\ \ ", WH), (r"\ddot{\varphi}", ANG), ("=+(", WH), PG, ("/", WH), PL, (")", WH), (r"\varphi", ANG)]))
        self.degrau("B3-3.2", "θ = π + φ → φ¨ = +(g/L)φ")
        self.gat("ela não puxa de volta")
        md["m"].solta()

        def repoe():
            self.play(ap3.al.animate.set_value(0.0), run_time=0.3)
            md["m"] = Mov(self, "pend1m", math.radians(179), nome="B3-3 topo", ig=integ, ligado=False)
            self.play(ap3.al.animate.set_value(1.0), run_time=0.3)
        self.ate_t(self.t + 2.0)
        repoe()
        self.b()
        md["m"].solta()
        self.esc(col(2, [(r"\varphi", ANG), (r"\propto e^{\sqrt{g/L}\,t}", [WH, WH, WH, WH, ACC, WH, GEO, WH])]))
        self.degrau("B3-3.3", "φ ∝ e^{√(g/L) t}")
        self.ate_t(self.t + 0.6)
        repoe()
        self.b()
        self.esc(col(3, [PL, (r"=1\,\mathrm{m}:", WH), ("@×e A CADA 0,32 s", WH)]))
        self.degrau("B3-3.4", "L = 1 m: ×e a cada 0,32 s")
        self.gat("um milímetro de erro vira um palmo")
        md["m"].solta()
        self.ate_t(self.t + 2.4)
        repoe()
        t10 = float(np.argmax(np.degrees(integ.X) <= 170)) * integ.h
        self.ate_t(self.alvo / FPS - 0.2 - t10)
        md["m"].solta()
        self.ate_t(md["m"].t0 + t10)
        self.marca("15_B3-3_topo")
        # ── B3-4 · o pêndulo que dá a volta ──────────────────────────────────────────────────────────────
        self._fecha()
        self.an("B3-4")
        a0 = math.acos(1 - 0.9 / 0.7)
        E2 = 1.9 / 0.7
        mo = [Mov(self, "pend1m", a0, nome="B3-4 oscila", tmax=60, esc=0.7), Mov(self, "pend1m", 0.0, math.sqrt(4 * G), nome="B3-4 separatriz", tmax=12, esc=0.5, ligado=False),
              Mov(self, "pend1m", 0.0, math.sqrt(2 * G * E2), nome="B3-4 gira", tmax=60, esc=0.5, ligado=False)]
        tsep = float(np.argmax(mo[1].ig.X)) * mo[1].ig.h
        pm = float(mo[1].ig.X.max())

        def ths(i):
            m = mo[i]
            if i == 1:
                return m() if m.tau() < tsep else pm
            return m()
        PXS, PYS = (-6.2, -4.0, -1.8), 1.4
        aph = [Ap(self, (lambda i: lambda: haste(PXS[i], PYS, 1.0, ths(i), 0.04, 0.15, pivo=0.06))(i)) for i in range(3)]
        ax4 = eixo_u(ox, oy, 3.4, 2.2, [(TH, ANG)], x0=-3.4)
        s_ = selo_em()
        self.troca("O PÊNDULO QUE DÁ A VOLTA", keep=(cv, *lpi), extra=(*E(ax4), *[a.ver() for a in aph], *E(s_, ritmo=0.5)), rt=0.8)
        print(f"[ponte] selo B3-4 {self.t:.2f}")

        def linha_e(y, c, pares):
            return seg((ox - 3.3, oy + y), (ox + 3.3, oy + y), c, 2.4), rot(pares, ox + 3.42, oy + y - 0.1, 26.4, "left")

        def liga(i, y, cor):
            """ponto sobre a reta de energia e sobre U(θ), na posição θ do pêndulo i (a reta se liga ao movimento)."""
            def th_():
                t = ths(i)
                return (t + 2 * math.pi) % (4 * math.pi) - 2 * math.pi
            d = segue_f(Dot(radius=0.09, color=cor).set_z_index(4), lambda: (ox + th_() / 2, oy + y))
            v = Line(ORIGIN, UP, stroke_width=1.8, color=cor).set_stroke(opacity=0.7)

            def _v(m):
                a = oy + 0.7 * (1 - math.cos(th_()))
                m.put_start_and_end_on(P3(ox + th_() / 2, a), P3(ox + th_() / 2, max(a + 0.004, oy + y)))
            _v(v)
            v.add_updater(_v)
            self.add(v)
            self.play(*E(d), run_time=0.3)
        self.b()
        l0, r0 = linha_e(1.4, TURQ, [("2mgL", TURQ)])
        self.esc(col(0, [("@NO TOPO:", WH), ("E_0", WH), ("=", WH), (r"U(\pi)", UPOT), ("=2", WH), *MGL]), extra=(Create(l0), caneta(pend_txt(r0))), rmax=0.9)
        self.b()
        l1, r1 = linha_e(0.9, WH, [("E_1", WH)])
        pv = VGroup(*[Dot(P3(ox + s * a0 / 2, oy + 0.9), radius=0.09, color=X) for s in (-1, 1)])
        rot_ = [poe_em(linha(p_, size=27, tsize=17.6, caneta=False), x, -0.13, "center") for p_, x in (([("@OSCILA ·", WH), ("E_1", WH)], -6.2), ([("@NO TOPO ·", TURQ), ("2mgL", TURQ)], -4.0), ([("@GIRA ·", WH), ("E_2", WH)], -1.8))]
        for r_ in rot_:
            r_._coluna = False
        self.esc(col(1, [("E", WH), ("<2", WH), *MGL, ("@: OSCILA", WH)]), extra=(Create(l1), caneta(pend_txt(r1)), *E(pv), caneta(pend_txt(rot_[0]))), rmax=0.8)
        liga(0, 0.9, WH)
        self.b()
        l2, r2 = linha_e(1.9, WH, [("E_2", WH)])
        mo[2].solta()
        circ = DashedVMobject(Arc(radius=1.2, start_angle=math.radians(200), angle=math.radians(320), arc_center=P3(-1.8, 1.4)), num_dashes=44).set_stroke(VEL, 2.2)
        self.esc(col(2, [("E", WH), (">2", WH), *MGL, ("@: DÁ A VOLTA", WH)]), extra=(Create(l2), caneta(pend_txt(r2)), caneta(pend_txt(rot_[2])), Create(circ)), rmax=0.9)
        liga(2, 1.9, WH)
        self.b()
        nt = linha([("@HASTE RÍGIDA: GIRA SE", GEO), ("E>2mgL", GEO)], size=28, tsize=17.6)
        nt.move_to(P3(4.0, -1.3))
        self.esc(nt)
        self.b()
        self.esc(col(3, [(r"\tfrac{1}{2}", WH), PM, ("v^2", VEL), (">2", WH), *MGL, (AR, WH), ("v", VEL), (">", WH), RZ([("4", WH), PG, PL]), (r"=6{,}26\,\mathrm{m/s}", WH)]))
        self.degrau("B3-4.4", "½mv² > 2mgL ⇒ v > √(4gL) = 6,26 m/s")
        self.b()
        mo[1].solta()
        self.esc(col(4, [("E=2mgL", TURQ), ("@: PERÍODO", WH), (r"\to\infty", WH)]), extra=(caneta(pend_txt(rot_[1]), ritmo=0.6),), rmax=0.8)
        liga(1, 1.4, TURQ)
        self.ate_quando(mo[0], math.radians(40), self.alvo / FPS - 0.4, t_min=self.alvo / FPS - 5.0)
        self.marca("16_B3-4_da_volta")
        self.encerra()
