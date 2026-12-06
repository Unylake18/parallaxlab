"""yt_0089 · PS = S1 síntese (alvo 21) · S2 CTA com prévia: grupo de ondas em água funda (alvo 22)."""
from c89col import *  # noqa: F401,F403
from sec_b3 import Familia, Aneis  # noqa: F401

XS = -2.6


class PS(C89P):
    ANTES = TIT["B3-5"]

    def corpo(self):
        self.s1()
        self.s2()

    # ═══════════════════ S1 · SÍNTESE (alvo 21) ═══════════════════
    def s1(self):
        self.an("S1")
        q = topo_txt("QUEM DECIDE O QUE VOLTA E O QUE PASSA?", 24, y=3.05)
        # v-final: três faixas largas de ~7,1 u (x −7,5…−0,4; centros y 1,6 · −0,2 · −2,0); coluna de texto em x = 0,2
        XM, WM = -3.95, 7.1                      # centro e largura dos mini-desenhos
        # mini 1: a emenda com o pulso dividido (viva)
        rel1 = Relogio(self, t=0.0).liga(de=self.t)
        ch = [self.t + 1.6 + k * 3.4 for k in range(-1, 14)]
        c1 = CordaE(self, y_emenda_pulsos("leve", ch), rel1, XM, 2.1, 1.6, 11.0, -1.7, 1.7, "media", "leve", passo=0.1, nome="S1", escala_r=1.0)
        # mini 2: frentes dobrando na faixa rasa (vivas)
        yb2 = -0.2
        rel2 = Relogio(self, t=0.0).liga(de=self.t)
        xa_, xb_ = XM - WM / 2, XM + WM / 2
        r_c, r_b = (xa_, xb_, yb2, yb2 + 0.8), (xa_, xb_, yb2 - 0.8, yb2)
        th2r = math.asin(0.25)
        f_c = Familia(rel2, yb2, XM, 3.0, 1.2, (math.cos(math.radians(30)), math.sin(math.radians(30))), r_c, X, w=2.2)
        f_b = Familia(rel2, yb2, XM, 3.0, 1.2, (-math.cos(th2r), -math.sin(th2r)), r_b, X, w=2.0)
        pl = Rectangle(width=WM, height=0.8).move_to(P3(XM, yb2 - 0.4)).set_fill(GEO, 0.10).set_stroke(width=0)
        fr = DashedLine(P3(xa_, yb2), P3(xb_, yb2), dash_length=0.09, stroke_width=1.4, color=GEO)
        ry = VGroup(Line(P3(XM - 0.8 * math.tan(math.radians(30)), yb2 + 0.8), P3(XM, yb2), stroke_width=2.6, color=LIM),
                    SetaF((XM, yb2), (XM + 0.8 * math.tan(th2r), yb2 - 0.8), LIM, w=2.6, ponta=0.14, larg=0.12))
        # mini 3: à esquerda círculos + setor ciano; à direita o MAPA DE AMPLITUDE (claro = ventre, escuro = nó) com as 4 linhas paradas
        rel3 = Relogio(self, t=0.0).liga(de=self.t)
        c3 = (xa_ + 1.2, -2.0)
        an3 = Aneis(rel3, c3, dr=0.2, vel=1.0, rmax=0.8, cor=X, w=1.8)
        st3 = AnnularSector(inner_radius=0.0, outer_radius=0.85, angle=PI / 6, start_angle=-PI / 12, arc_center=P3(*c3)).set_fill(CI, 0.24).set_stroke(width=0)
        PWm, PHm = 4.5, 1.7
        cxm, cym = xb_ - PWm / 2, -2.0
        yfm = cym - PHm / 2 + 0.12                 # altura das fontes (perto da borda de baixo)
        F1m, F2m = np.array([cxm - 1.0, yfm]), np.array([cxm + 1.0, yfm])
        npx, nph = int(PWm * 100), int(PHm * 100)
        gx = cxm - PWm / 2 + (np.arange(npx) + 0.5) / 100
        gy = cym + PHm / 2 - (np.arange(nph) + 0.5) / 100
        GX, GY = np.meshgrid(gx, gy)
        rr1 = np.maximum(np.hypot(GX - F1m[0], GY - F1m[1]), 0.05)
        rr2 = np.maximum(np.hypot(GX - F2m[0], GY - F2m[1]), 0.05)
        kq = 2 * math.pi                            # 1 u = λ = 6,0 cm
        amp = np.abs(np.exp(-1j * kq * rr1) / np.sqrt(rr1) + np.exp(-1j * kq * rr2) / np.sqrt(rr2)) / (1 / np.sqrt(rr1) + 1 / np.sqrt(rr2))
        amp = np.where(GY < yfm, 0.0, amp)
        c_esc, c_cla = np.array([0x3A, 0x1F, 0x0C]), np.array([0xF6, 0xE8, 0xD2])
        rgb = c_esc[None, None, :] + (c_cla - c_esc)[None, None, :] * (amp[..., None] ** 1.7)
        arr = np.dstack([rgb, np.full(amp.shape, 255.0)]).astype(np.uint8)
        mapa = ImageMobject(arr)
        mapa.set_width(PWm).move_to(P3(cxm, cym))
        hys = VGroup()
        for dr0 in (0.5, -0.5, 1.5, -1.5):        # Δr = ±3,0 e ±9,0 cm em u (1 u = 6,0 cm)
            a_ = abs(dr0) / 2
            b_ = math.sqrt(1.0 - a_ * a_)
            pts_ = []
            for s_ in np.linspace(0.0, 2.2, 90):
                x_ = cxm + (-1 if dr0 > 0 else 1) * a_ * math.cosh(s_)
                y_ = yfm + b_ * math.sinh(s_)
                if abs(x_ - cxm) > PWm / 2 - 0.02 or y_ > cym + PHm / 2 - 0.02:
                    break
                pts_.append(P3(x_, y_))
            if len(pts_) > 3:
                hys.add(DashedVMobject(VMobject().set_points_smoothly(pts_).set_stroke("#F5F7FF", 2.2, 0.9), num_dashes=14))
        hy = hys
        fd = VGroup(Dot(P3(*F1m), radius=0.06, color=WH), Dot(P3(*F2m), radius=0.06, color=WH))
        XS = 0.2
        L1 = poe(linha([(r"\rho=(", WH), Z1, ("-", WH), Z2, (")/(", WH), Z1, ("+", WH), Z2, (r")\ \cdot\ \tau=2", WH), Z1, ("/(", WH), Z1, ("+", WH), Z2, (")", WH)]), 1.6, XS)
        L2 = poe(linha([th1p, ("=", WH), th1, (r"\ \cdot\ \mathrm{sen}\,", WH), th1, (r"/\mathrm{sen}\,", WH), th2, ("=", WH), ("v_1/v_2", VEL)]), -0.2, XS)
        L3 = poe(linha([II, (r"\propto 1/", WH), ("r^2", GEO), (r"\ \cdot\ ", WH), DR, (r"=(n+\tfrac{1}{2})", WH), la_, ("@: PARADA", WH)]), -2.0, XS)
        self.add(c1, f_c, f_b, an3)
        self.titulo(TIT["S1"], rt=0.9, extra=(nasce(c1), FadeIn(pl), Create(fr), FadeIn(st3)))
        self.rotulos(q, ritmo=0.45)
        # S.1 · os coeficientes
        self.b()
        self.escs(L1, rmax=1.4)
        self.degrau("S.1", "ρ = (Z₁ − Z₂)/(Z₁ + Z₂) · τ = 2Z₁/(Z₁ + Z₂)")
        # S.2 · reflexão e Snell
        self.b()
        self.play(Create(ry), run_time=0.5)
        self.escs(L2, rmax=1.4)
        self.degrau("S.2", "θ′₁ = θ₁ · sen θ₁/sen θ₂ = v₁/v₂")
        # S.3 · 1/r² e as linhas paradas
        self.b()
        self.play(FadeIn(mapa), run_time=0.6)
        self.play(GrowFromCenter(fd[0]), GrowFromCenter(fd[1]), Create(hy), run_time=0.8)
        self.escs(L3, rmax=1.4)
        self.degrau("S.3", "I ∝ 1/r² · Δr = (n + ½)λ: parada")
        # S.4 · a fronteira: casar e conservar
        self.b()
        q2 = topo_txt("A FRONTEIRA: CASAR E CONSERVAR", 24, y=3.05)
        q2.set_color(TURQ)
        self.play(FadeOut(q, rate_func=lambda a: min(1.0, 4 * a)), caneta(pend_txt(q2), ritmo=0.5), run_time=1.4)
        self._reg_pena(q2)
        self.degrau("S.4", "a fronteira: casar e conservar")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("21_S1_sintese")
        self.fecha_ancora(keep=())

    # ═══════════════════ S2 · CTA COM PRÉVIA (alvo 22) ═══════════════════
    def s2(self):
        self.an("S2")
        rel = Relogio(self, t=0.0).liga(de=0.0)
        y0, Aenv, sig = 0.3, 0.85, 1.05
        vg, lam_ = 0.20, 1.25
        vf = 2 * vg
        kk = 2 * math.pi / lam_
        xg0 = -3.2
        xs = np.linspace(-4.6, 4.6, 700)

        def env(x, t):
            return Aenv * np.exp(-((np.asarray(x) - (xg0 + vg * t)) / sig) ** 2)

        onda = VMobject().set_stroke(X, 3.0)
        onda.joint_type = LineJointType.ROUND
        eup = VMobject().set_stroke(GEO, 1.4, 0.7)
        edn = VMobject().set_stroke(GEO, 1.4, 0.7)
        base = DashedLine(P3(-4.7, y0), P3(4.7, y0), dash_length=0.1, stroke_width=1.0, color=WH).set_stroke(opacity=0.25)

        def tracejar(m, X_, Y_, dl=0.14, gp_=0.10):
            p = np.column_stack([X_, Y_])
            s = np.r_[0, np.cumsum(np.hypot(np.diff(p[:, 0]), np.diff(p[:, 1])))]
            m.clear_points()
            a, first = 0.0, True
            while a < s[-1] - 1e-6:
                b = min(s[-1], a + dl)
                tt = np.linspace(a, b, 5)
                q = np.column_stack([np.interp(tt, s, p[:, 0]), np.interp(tt, s, p[:, 1])])
                if first:
                    m.set_points_as_corners([P3(*r) for r in q])
                    first = False
                else:
                    m.start_new_path(P3(*q[0]))
                    m.add_points_as_corners([P3(*r) for r in q[1:]])
                a += dl + gp_

        def up_onda(m):
            t = rel()
            e = env(xs, t)
            m.set_points_as_corners([P3(x, y0 + yy) for x, yy in zip(xs, e * np.cos(kk * (xs - vf * t)))])
        def up_env(m, s_):
            t = rel()
            e = env(xs, t)
            ok = e > 0.02
            tracejar(m, xs[ok], y0 + s_ * e[ok])
            m.set_stroke(GEO, 1.4, 0.7)
        onda.add_updater(up_onda)
        eup.add_updater(lambda m: up_env(m, 1))
        edn.add_updater(lambda m: up_env(m, -1))
        estado = {"n": None}

        def crista(t):
            xc = xg0 + vg * t
            n = estado["n"]
            if n is None or (vf * t + n * lam_) > xc + 1.15 * sig:
                n = math.ceil((xc - 0.35 * sig - vf * t) / lam_)
                estado["n"] = n
            return vf * t + n * lam_

        dot = Dot(radius=0.075, color=ANG)
        dot.add_updater(lambda m: m.move_to(P3(crista(rel()), y0 + float(env(crista(rel()), rel())))))
        sA = SetaViva(lambda: ((crista(rel()), y0 + float(env(crista(rel()), rel())) + 0.28), (crista(rel()) + 1.15, y0 + float(env(crista(rel()), rel())) + 0.28)), ANG, w=2.6, ponta=0.16, larg=0.13)
        sC = SetaViva(lambda: ((xg0 + vg * rel(), y0 + Aenv + 0.45), (xg0 + vg * rel() + 0.58, y0 + Aenv + 0.45)), CI, w=2.6, ponta=0.16, larg=0.13)
        card = ta("PRÓXIMO VÍDEO · DISPERSÃO E VELOCIDADE DE GRUPO", 18, TURQ).move_to(P3(0.0, 2.6))
        card._coluna = False
        pq = ta("A ONDA TEM DUAS VELOCIDADES?", 26, WH).move_to(P3(0.0, -2.0))
        pq._coluna = False
        lg = legenda("VISTA DE LADO · ÁGUA FUNDA · GRUPO DE ONDAS", -7.0, -3.1)
        up_onda(onda)
        up_env(eup, 1)
        up_env(edn, -1)
        # S2.1 · cartão PRÓXIMO VÍDEO + o grupo
        self.b()
        if self.h2 is not None:
            velho = self.h2
            self.play(FadeOut(velho), run_time=0.3)
            self.remove(velho)
            self.h2 = None
        self.add(onda, eup, edn)
        self.play(Create(base), FadeIn(onda), FadeIn(eup), FadeIn(edn), run_time=1.0)
        self.add(dot, sA, sC)
        self.rotulos(card, lg, ritmo=0.35)
        self.degrau("S2.1", "cartão PRÓXIMO VÍDEO; grupo anda a v_g, cristas a 2 v_g (âmbar = crista, ciano = grupo)")
        # S2.2 · a onda tem duas velocidades?
        self.b()
        self.escs(pq, rmax=1.0, reserva=6.0)
        self.degrau("S2.2", "a onda tem duas velocidades?")
        self.ate_t(self.alvo / FPS - 2.0)
        self.marca("22_S2_cta")
        self.fecha_ancora(keep=(), antes=0.55)
