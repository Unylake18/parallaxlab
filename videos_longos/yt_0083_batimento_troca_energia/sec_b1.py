"""yt_0083 · PB1 = B1-1 metade de cada modo · B1-2 cada modo no seu ritmo · B1-3 ponteiros · B1-4 da soma ao produto ·
B1-5 lento por fora, rápido por dentro · B1-6 quanto tempo demora (alvos 05–10)."""
from p83 import *  # noqa: F401,F403

YB4 = [2.4, 1.55, 0.7, -0.05, -0.85]
X0B4 = -7.3


class PB1(C83):
    ANTES = TITULOS["R1"]

    def corpo(self):
        self.b11()
        self.b12()
        self.b13()
        self.b14()
        self.b15()
        self.b16()

    # ═══════════════════ B1-1 · UMA PUXADA SÓ É METADE DE CADA MODO (alvo 05) ═══════════════════
    def b11(self):
        self.an("B1-1")
        PM = 1.5                                   # piso da bancada principal
        mov, bc = self.bancada(PM, 6.0, 0.0, nome="B1-1 congelada no puxão")
        bc.al.set_value(0.0)
        bc.atualiza()
        mF = Banc(self, -0.5, lambda: 3.0, lambda: 3.0, ox=-3.2, s=0.6, rot=False, num=False)
        mO = Banc(self, -2.1, lambda: 3.0, lambda: -3.0, ox=-3.2, s=0.6, rot=False, num=False)
        for m in (mF, mO):
            m.al.set_value(0.0)
            m.atualiza()
        self.add(bc, mF, mO)
        sA = SetaF((EQ1, PM - 0.55), (EQ1 + 0.5, PM - 0.55), X1, w=3.2, ponta=0.17, larg=0.15)
        rA = rot([A_], EQ1 + 0.68, PM - 0.63, size=28, ha="left")
        # setas ±3 cm nas miniaturas (desenhadas 2,2× para ficarem legíveis)
        L3 = 0.6 * 0.25 * 2.2
        yF, yO = -0.5 + 0.48 + 0.22, -2.1 + 0.48 + 0.22
        sm = [SetaF((mF.P(EQ1), yF), (mF.P(EQ1) + L3, yF), X, w=2.8, ponta=0.13, larg=0.12),
              SetaF((mF.P(EQ2), yF), (mF.P(EQ2) + L3, yF), X, w=2.8, ponta=0.13, larg=0.12),
              SetaF((mO.P(EQ1), yO), (mO.P(EQ1) + L3, yO), X, w=2.8, ponta=0.13, larg=0.12),
              SetaF((mO.P(EQ2), yO), (mO.P(EQ2) - L3, yO), X, w=2.8, ponta=0.13, larg=0.12)]
        mais = tx("+", -5.4, -1.2, size=32, cor=WH)
        lgF = tx("EM FASE: 3 cm E 3 cm", -2.75, -0.1, size=18, cor=X, ha="left")
        lgO = tx("OPOSIÇÃO: 3 cm E −3 cm", -2.75, -1.7, size=18, cor=X, ha="left")
        for t_ in (lgF, lgO, mais, rA):
            t_._coluna = False
        self.titulo(TITULOS["B1-1"], rt=0.6, extra=(bc.al.animate.set_value(1.0), mF.al.animate.set_value(1.0),
                                                     mO.al.animate.set_value(1.0), *E(sA, *sm, ritmo=0.4)))
        self.pena(rA, ritmo=0.3)

        # Gatilho 0 (B1-1.1): x₁(0) = A, x₂(0) = 0 (o A voa da seta do puxão)
        self.b()
        P0 = [("x_1(0)", X1), "=", A_, r",\quad", ("x_2(0)", X2), "=", "0"]
        l0 = col(0, P0)
        self.pena(*bc.rots, mais, ritmo=0.35)
        self.pena(lgF, lgO, ritmo=0.35)
        self.voa_esc(l0, [(rA, I(P0, 2))], ritmo=self.ritmo_ate(l0, extra_t=0.9, rmax=4.0), nota="A do puxão")
        self.degrau("B1-1.1", "x₁(0) = A, x₂(0) = 0")
        self.play(FadeOut(sA), FadeOut(rA), run_time=0.4)
        self.remove(sA, rA)

        # Gatilho 1 (B1-1.2): as coordenadas normais
        self.b()
        P1 = [q1_, "=", "(", x1_, "+", x2_, ")/2", r",\quad", q2_, "=", "(", x1_, "-", x2_, ")/2"]
        self.esc(col(1, P1))
        self.degrau("B1-1.2", "q₁ = (x₁ + x₂)/2, q₂ = (x₁ − x₂)/2")

        # Gatilho 2 (B1-1.3): q₁(0) = (A + 0)/2 = A/2 (o A/2 voa da seta de 3 cm do modo em fase)
        self.b()
        P2 = [("q_1(0)", X), "=", "(", A_, "+", "0", ")/2", "=", ("A/2", X)]
        l2 = col(2, P2)
        self.voa_esc(l2, [(sm[0], I(P2, 8))], ritmo=self.ritmo_ate(l2, extra_t=0.9, rmax=7.0), nota="3 cm da miniatura em fase")
        self.degrau("B1-1.3", "q₁(0) = (A + 0)/2 = A/2")

        # Gatilho 3 (B1-1.4): q₂(0) = (A − 0)/2 = A/2
        self.b()
        P3_ = [("q_2(0)", X), "=", "(", A_, "-", "0", ")/2", "=", ("A/2", X)]
        l3 = col(3, P3_)
        self.voa_esc(l3, [(sm[2], I(P3_, 8))], ritmo=self.ritmo_ate(l3, extra_t=0.9, rmax=7.0), nota="3 cm da miniatura em oposição")
        self.degrau("B1-1.4", "q₂(0) = (A − 0)/2 = A/2")
        self.ate_t(min(self.tb() - 0.6, self.t + 2.5))
        self.marca("05_B1-1_metade_cada_modo")

        # Gatilho 4 (B1-1.p1): as duas fotos sobem, se sobrepõem à bancada e os deslocamentos se somam
        self.b()
        fant = []
        for mm, ss in ((mF, sm[:2]), (mO, sm[2:])):
            g = VGroup(mm.copy(), *[s_.copy() for s_ in ss])
            for x in g.get_family():
                x.clear_updaters()
            alvo = g.copy().scale(1 / 0.6, about_point=P3(mm.ox, mm.piso)).shift(P3(-mm.ox, PM - mm.piso))
            alvo.set_opacity(0.4)
            fant.append((g, alvo))
        for x in (mF, mO, *sm):
            x.clear_updaters()
        self.remove(mF, mO, *sm)
        self.add(*[g for g, _ in fant])
        self.play(*[Transform(g, a_, rate_func=smooth) for g, a_ in fant], run_time=1.6)
        q = 0.25
        ya = PM + 1.05
        s1a = SetaF((EQ1, ya), (EQ1 + q, ya), X, w=3.0, ponta=0.13, larg=0.13)
        s1b = SetaF((EQ1 + q, ya), (EQ1 + 2 * q, ya), X, w=3.0, ponta=0.13, larg=0.13)
        s2a = SetaF((EQ2, ya), (EQ2 + q, ya), X, w=3.0, ponta=0.13, larg=0.13)
        s2b = SetaF((EQ2 + q, ya + 0.2), (EQ2, ya + 0.2), X, w=3.0, ponta=0.13, larg=0.13)
        self.play(Create(s1a), Create(s2a), run_time=0.6)
        self.play(Create(s1b), Create(s2b), run_time=0.6)
        self.play(*[FadeOut(g) for g, _ in fant], FadeOut(lgF), FadeOut(lgO), FadeOut(mais), run_time=0.6)
        self.remove(*[g for g, _ in fant], lgF, lgO, mais)
        fim = tx("BLOCO 1: 3 + 3 = 6 cm     BLOCO 2: 3 − 3 = 0", -3.6, -3.15, size=19, cor=WH)
        fim._coluna = False
        self.esc(fim, rmax=9.0)
        self.degrau("B1-1.p1", "soma das fotos: 3 + 3 = 6 cm; 3 − 3 = 0")
        self.fecha_ancora()

    # ═══════════════════ B1-2 · CADA MODO NO SEU RITMO (alvo 06) ═══════════════════
    def b12(self):
        self.an("B1-2")
        mf, mo = Mov(self, 3.0, 3.0), Mov(self, 3.0, -3.0)
        bF = Banc(self, 1.4, mf.d1, mf.d2, ox=-3.0, s=0.6, rot=False, num=False, nome="B1-2 modo em fase")
        bO = Banc(self, -1.6, mo.d1, mo.d2, ox=-3.0, s=0.6, rot=False, num=False, nome="B1-2 modo em oposição")
        for b_ in (bF, bO):
            b_.al.set_value(0.0)
            b_.atualiza()
        self.add(bF, bO)
        eF = linha([("@EM FASE ·", WH), w1_], size=26, tsize=16.0)
        eO = linha([("@EM OPOSIÇÃO ·", WH), w2_], size=26, tsize=16.0)
        poe_em(eF, -4.95, 2.6, "center")
        poe_em(eO, -4.95, -0.4, "center")
        relo = []
        RP, XP_ = 1.0, -1.2
        for yy, mv, w in ((1.85, mf, W1), (-1.15, mo, W2)):
            c_ = Circle(radius=RP).set_stroke(GEO, 1.8).move_to(P3(XP_, yy))
            cen = Dot(P3(XP_, yy), radius=0.05, color=GEO)
            pt = Line(P3(XP_, yy), P3(XP_ + RP, yy), stroke_width=4.0, color=ANG)
            pd = Dot(radius=0.085, color=ANG)

            def up_pt(m, yy=yy, mv=mv, w=w):
                a = w * mv.tau()
                m.put_start_and_end_on(P3(XP_, yy), P3(XP_ + RP * math.cos(a), yy + RP * math.sin(a)))
            pt.add_updater(up_pt)
            pd.add_updater(lambda m, yy=yy, mv=mv, w=w: m.move_to(P3(XP_ + RP * math.cos(w * mv.tau()), yy + RP * math.sin(w * mv.tau()))))
            pt.update(); pd.update()
            relo += [c_, cen, pt, pd]
        # os modos soltam e os ponteiros giram desde o título, em câmera lenta (0,2×: ≤ 0,15 volta/s); a fala "agora solta os dois modos" cai no 1º gatilho
        mf.rel.taxa = mo.rel.taxa = 0.2
        mf.solta(Modo(3.0, W1, 1, "modo em fase 3 cm"))
        mo.solta(Modo(3.0, W2, -1, "modo em oposição 3 cm"))
        # Gatilho 0 (B1-2.p1): "agora solta os dois modos" é a 1ª frase da âncora: o gatilho vem antes do título
        self.b()
        self.titulo(TITULOS["B1-2"], rt=0.45, extra=(bF.al.animate.set_value(1.0), bO.al.animate.set_value(1.0),
                                                     *[Create(r_) for r_ in relo]))
        self.pena(eF, eO, ritmo=0.35)
        self.degrau("B1-2.p1", "modos soltos: ω₁ e ω₂ (ponteiros de 1 u girando em câmera lenta)")

        # Gatilho 1 (B1-2.1): q₁ = (A/2) cos ω₁t, q₂ = (A/2) cos ω₂t (ω₁, ω₂ voam das etiquetas)
        self.b()
        P0 = [q1_, "=", ("(A/2)", X), r"\cos", w1_, "t", r",\quad", q2_, "=", ("(A/2)", X), r"\cos", w2_, "t"]
        l0 = col(0, P0)
        self.voa_esc(l0, [(eF[1], I(P0, 4)), (eO[1], I(P0, 11))], nota="ω₁, ω₂ das miniaturas")
        self.degrau("B1-2.1", "q₁ = (A/2) cos ω₁t, q₂ = (A/2) cos ω₂t")

        # Gatilho 2 (B1-2.2)
        self.b()
        self.esc(col(1, [x1_, "=", q1_, "+", q2_, "=", ("(A/2)", X), *W(r"(\cos \omega_1 t+\cos \omega_2 t)")]))
        self.degrau("B1-2.2", "x₁ = q₁ + q₂ = (A/2)(cos ω₁t + cos ω₂t)")

        # Gatilho 3 (B1-2.3)
        self.b()
        self.esc(col(2, [x2_, "=", q1_, "-", q2_, "=", ("(A/2)", X), *W(r"(\cos \omega_1 t-\cos \omega_2 t)")]))
        self.degrau("B1-2.3", "x₂ = q₁ − q₂ = (A/2)(cos ω₁t − cos ω₂t)")

        # Gatilho 4 (B1-2.4): t = 0 ✓
        self.b()
        l3 = col(3, ["t=0:", r"\quad", x1_, "=", A_, r",\quad", x2_, "=", "0"])
        self.esc(l3, reserva=2.6)
        ck = check_vec(l3.get_right()[0] + 0.35, LIN[3] - 0.02, s=0.22, cor=TURQ, w=3.4)
        self.play(Create(ck), run_time=0.5)
        self.degrau("B1-2.4", "t = 0: x₁ = A, x₂ = 0 ✓")
        self.fim_ancora("06_B1-2_cada_modo_seu_ritmo")

    # ═══════════════════ B1-3 · OS DOIS MODOS SE DESENCONTRAM (alvo 07, v3: ponteiros em cadeia) ═══════════════════
    def b13(self):
        self.an("B1-3")
        cx, cy, R = -3.6, 0.2, 1.5
        rel = Rel(self)
        a1 = lambda: W1 * rel()
        a2 = lambda: W2 * rel()
        O = np.array([cx, cy])
        u = lambda a: np.array([math.cos(a), math.sin(a)])
        T1 = lambda: O + R * u(a1())
        Sx = lambda: T1() + R * u(a2())
        Dx = lambda: T1() - R * u(a2())
        circ = DashedVMobject(Circle(radius=R).move_to(P3(cx, cy)), num_dashes=60).set_stroke(GEO, 1.8, 0.85)
        cen = Dot(P3(cx, cy), radius=0.05, color=GEO)
        p1 = SetaViva(lambda: ((cx, cy), tuple(T1())), VEL, w=2.6, ponta=0.18, larg=0.15)
        p2 = SetaViva(lambda: (tuple(T1()), tuple(Sx())), VEL, w=2.6, ponta=0.18, larg=0.15)
        p2r = Line(ORIGIN, RIGHT, stroke_width=1.8, color=VEL)
        p2r.add_updater(lambda m: m.put_start_and_end_on(P3(*T1()), P3(*Dx())).set_stroke(VEL, 1.8, 0.45))
        p2r.update()
        dS = SetaViva(lambda: ((cx, cy), tuple(Sx())), X1, w=7.0, ponta=0.30, larg=0.26, minimo=0.06)
        dD = SetaViva(lambda: ((cx, cy), tuple(Dx())), X2, w=7.0, ponta=0.30, larg=0.26, minimo=0.06)
        e1 = Fm([w1_], size=28, caneta=False)
        e2 = Fm([w2_], size=28, caneta=False)
        perp = lambda a: np.array([-math.sin(a), math.cos(a)])
        e1.add_updater(lambda m: m.move_to(P3(*(O + 0.72 * R * u(a1()) + 0.42 * perp(a1())))))
        e2.add_updater(lambda m: m.move_to(P3(*(T1() + 0.72 * R * u(a2()) + 0.42 * perp(a2())))))
        e1.update(); e2.update()
        eA1 = Fm([A1_], size=30, caneta=False)
        eA2 = Fm([A2_], size=30, caneta=False)

        def poe_tip(m, ponta, c):
            v = ponta() - O
            n = float(np.hypot(*v))
            d = v / n if n > 0.05 else np.array([0.0, 1.0])
            m.move_to(P3(*(ponta() + 0.42 * d)))
            m.set_opacity(float(min(1.0, n / 0.45)) * c.get_value())
        gl = ValueTracker(0.0)
        eA1.add_updater(lambda m: poe_tip(m, Sx, gl))
        eA2.add_updater(lambda m: poe_tip(m, Dx, gl))
        eA1.update(); eA2.update()
        arco = VMobject().set_stroke(ANG, 3.0)
        ga = ValueTracker(0.0)

        def up_arco(m):
            d = a2() - a1()
            if d < 0.03 or ga.get_value() < 0.5:
                m.set_points_as_corners([P3(*T1())] * 2).set_stroke(opacity=0)
                return
            d = min(d, 2 * math.pi - 1e-3)
            th = np.linspace(a1(), a1() + d, max(6, int(40 * d)))
            c = T1()
            m.set_points_as_corners([P3(c[0] + 0.5 * math.cos(a), c[1] + 0.5 * math.sin(a)) for a in th]).set_stroke(ANG, 3.0, 1)
        arco.add_updater(up_arco)
        up_arco(arco)
        v1 = contador(-6.2, -3.15, "VOLTAS: ", lambda: W1 * rel() / (2 * math.pi), size=20.5)
        v2 = contador(-1.0, -3.15, "VOLTAS: ", lambda: W2 * rel() / (2 * math.pi), size=20.5)
        pref = MathTex("t =", font_size=34).set_fill(VEL, 1).set_stroke(width=0)
        suf = MathTex(r"\mathrm{s}", font_size=34).set_fill(VEL, 1).set_stroke(width=0)
        clk = num_txt(-3.6, -3.15, lambda: f"{rel():.2f}".replace(".", ","), size=34, cor=VEL, pref=pref, suf=suf)
        # legenda das diagonais (colunas à direita, embaixo)
        lg1 = VGroup(Line(P3(0.7, -2.0), P3(1.25, -2.0), stroke_width=7.0, color=X1))
        lg2 = VGroup(Line(P3(0.7, -2.55), P3(1.25, -2.55), stroke_width=7.0, color=X2))
        tg1 = tx("SOMA = BLOCO 1", 1.45, -2.0, size=19, cor=X1, ha="left")
        tg2 = tx("DIFERENÇA = BLOCO 2", 1.45, -2.55, size=19, cor=X2, ha="left")
        for t_ in (e1, e2, eA1, eA2, v1, v2, clk, tg1, tg2):
            t_._coluna = False
        self.titulo(TITULOS["B1-3"], rt=0.6, extra=(Create(circ), GrowFromCenter(cen)))
        self.add(p1, p2, p2r, dS, dD, arco)
        # os ponteiros já giram, em câmera lenta: t virtual 0 → 6,654 s espalhado até o gatilho 5 (≥ 45 s)
        t_ini = self.t
        dur1 = max(46.0, self.tb(5) - 0.5 - t_ini)
        rel.tmax = TP
        rel.liga(taxa=TP / dur1)
        t_tp = t_ini + dur1
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} ponteiros em câmera lenta: 0 → {TP:.3f} s em {dur1:.1f} s (taxa {TP / dur1:.3f})")
        self.play(*E(e1, e2, ritmo=0.4), run_time=0.8)
        self.play(*E(v1, v2, clk, ritmo=0.35), run_time=1.0)
        self.add(eA1, eA2)
        self.play(gl.animate.set_value(1.0), run_time=0.8)
        self.add(lg1, lg2)
        self.pena(tg1, tg2, ritmo=0.5)

        # Gatilho 0 (B1-3.1)
        self.b()
        self.esc(col(0, [w2_, ">", w1_, "@: O MODO EM OPOSIÇÃO VAI NA FRENTE"]), rmax=4.0)
        self.degrau("B1-3.1", "ω₂ > ω₁")

        # Gatilho 1 (B1-3.p1): "deixa o tempo correr": aparece o ângulo entre os dois ponteiros
        self.b()
        ga.set_value(1.0)
        self.wait(0.3)
        selo_m = selo(3.6, -3.2, "MEIA VOLTA A MAIS", ANG, size=19.0, h=0.56)

        # Gatilho 2 (B1-3.2): (ω₂ − ω₁) t = π (π voa do ângulo âmbar)
        self.b()
        P1 = ["(", w2_, "-", w1_, ")", "t", "=", r"\pi"]
        l1 = col(1, P1)
        self.voa_esc(l1, [(arco, I(P1, 7))], ritmo=1.2, nota="π do ângulo âmbar")
        self.degrau("B1-3.2", "(ω₂ − ω₁) t = π")

        # Gatilho 3 (B1-3.3)
        self.b()
        self.esc(col(2, ["t", "=", r"\pi", "/(", w2_, "-", w1_, ")"]), rmax=4.0)
        self.degrau("B1-3.3", "t = π/(ω₂ − ω₁)")

        # Gatilho 4 (B1-3.4): A₁ = 0, A₂ = A; o 1 para e o 2 balança com a amplitude toda
        self.b()
        self.esc(col(3, [A1_, "=", "0", r",\quad", A2_, "=", A_]), rmax=4.0)
        self.degrau("B1-3.4", "A₁ = 0, A₂ = A")
        self.esc(col(4, "O BLOCO 1 PARA; O 2 BALANÇA COM A AMPLITUDE TODA"), rmax=6.0, reserva=2.8)
        if t_tp - 2.8 > self.t:
            self.ate_t(t_tp - 2.8)
        self.play(*E(selo_m[0], ritmo=0.3), run_time=0.5)
        self.pena(selo_m[1], ritmo=0.5)
        self.marca("07_B1-3_ponteiros_opostos")

        # Gatilho 5 (B1-3.p2): mais meia volta, até 13,3 s (alinham de novo); a soma volta a ser a amplitude toda
        self.b()
        rel.para()
        rel.tmax = TV
        rel.liga(taxa=TP / max(12.5, self.alvo / FPS - self.t - 0.8), de=TP)
        self.play(FadeOut(selo_m), run_time=0.4)
        self.remove(selo_m)
        self.esc(col(5, "COM MAIS MEIA VOLTA: DE NOVO ALINHADOS"), rmax=3.0)
        self.fecha_ancora()

    # ═══════════════════ B1-4 · DA SOMA AO PRODUTO (alvo 08) ═══════════════════
    def b14(self):
        self.an("B1-4")
        rel14 = Rel(self)
        tau14 = lambda: min(rel14(), 13.9)
        pn14 = PainelPag(-7.0, -2.4, 1.15, st=0.5, L_=7.0, pag=14.0, hneg=1.15)
        c14a = pn14.curva(lambda t: np.cos(W1 * np.asarray(t)), tau14, VEL, w=1.8, op=0.9, sy=0.55, n=1600)
        c14b = pn14.curva(lambda t: np.cos(W2 * np.asarray(t)), tau14, VEL, w=1.8, op=0.55, sy=0.55, n=1600)
        gs14, ge14 = ValueTracker(0.0), ValueTracker(0.0)
        c14s = pn14.curva(lambda t: np.cos(W1 * np.asarray(t)) + np.cos(W2 * np.asarray(t)), tau14, X1, w=3.8, sy=0.55, n=1600)
        c14s.add_updater(lambda m: m.set_stroke(X1, 3.8, gs14.get_value()))
        envA = pn14.curva(lambda t: 2 * np.cos(DW * np.asarray(t) / 2), tau14, X1, w=1.7, op=0.9, dash=0.15, sy=0.55, n=900)
        envB = pn14.curva(lambda t: -2 * np.cos(DW * np.asarray(t) / 2), tau14, X1, w=1.7, op=0.9, dash=0.15, sy=0.55, n=900)
        envA.add_updater(lambda m: m.set_stroke(X1, 1.7, 0.9 * ge14.get_value()))
        envB.add_updater(lambda m: m.set_stroke(X1, 1.7, 0.9 * ge14.get_value()))
        self.add(c14a, c14b, c14s, envA, envB)
        rel14.liga(taxa=TV / max(35.0, self.tb(6) + 1.0 - self.t))
        self.palco("B1-4 cos/soma", self.t, self.t, 14.0, 13.9)
        self.titulo(TITULOS["B1-4"], rt=0.6, extra=(*E(pn14, ritmo=0.3),))
        Lx = lambda pares, i, size=M_COL: poe(linha(pares, size=size), YB4[i], X0B4)

        # Gatilho 0 (B1-4.1)
        self.b()
        P0 = [wb_, "=", "(", w1_, "+", w2_, ")/2", r",\quad", dw_, "=", w2_, "-", w1_]
        self.esc(Lx(P0, 0))
        self.degrau("B1-4.1", "ω̄ = (ω₁ + ω₂)/2, Δω = ω₂ − ω₁")

        # Gatilho 1 (B1-4.2)
        self.b()
        P1 = [w1_, "=", wb_, "-", dw_, "/2", r",\quad", w2_, "=", wb_, "+", dw_, "/2"]
        self.esc(Lx(P1, 1))
        self.degrau("B1-4.2", "ω₁ = ω̄ − Δω/2, ω₂ = ω̄ + Δω/2")

        # Gatilho 2 (B1-4.3): cosseno da diferença aberto
        self.b()
        P2 = W(r"\cos(\bar{\omega}t-\Delta\omega t/2)=\cos \bar{\omega}t\,\cos(\Delta\omega t/2)+\mathrm{sen}\,\bar{\omega}t\,\mathrm{sen}(\Delta\omega t/2)")
        l2 = Lx(P2, 2)
        self.esc(l2)
        self.degrau("B1-4.3", "cos(ω̄t − Δωt/2) = cos cos + sen sen")

        # Gatilho 3 (B1-4.4): cosseno da soma aberto
        self.b()
        P3_ = W(r"\cos(\bar{\omega}t+\Delta\omega t/2)=\cos \bar{\omega}t\,\cos(\Delta\omega t/2)-\mathrm{sen}\,\bar{\omega}t\,\mathrm{sen}(\Delta\omega t/2)")
        l3 = Lx(P3_, 3)
        self.esc(l3)
        self.degrau("B1-4.4", "cos(ω̄t + Δωt/2) = cos cos − sen sen")

        # Gatilho 4 (B1-4.5): somando, os termos com sen se cancelam; subtraindo, os com cos (a soma aparece no gráfico)
        self.b()
        self.play(gs14.animate.set_value(1.0), run_time=0.8)
        tex_esq = r"\cos(\bar{\omega}t-\Delta\omega t/2)="
        n_esq = len(MathTex(tex_esq, font_size=M_COL)[0])
        tex_cc = r"\cos \bar{\omega}t\,\cos(\Delta\omega t/2)"
        n_cc = len(MathTex(tex_cc, font_size=M_COL)[0])
        sen2 = list(range(n_esq + n_cc, len(l2[0])))
        sen3 = list(range(n_esq + n_cc, len(l3[0])))
        rz = [risco(l2, sen2, HEAT), risco(l3, sen3, HEAT)]
        self.play(*[Create(r_) for r_ in rz], run_time=0.7)
        P4 = [("@SOMA:", WH), *W(r"2\cos \bar{\omega}t\,\cos(\Delta\omega t/2)"), r"\qquad",
              ("@DIFERENÇA:", WH), *W(r"2\,\mathrm{sen}\,\bar{\omega}t\,\mathrm{sen}(\Delta\omega t/2)")]
        l4 = Lx(P4, 4)
        self.esc(l4, reserva=0.9)
        self.play(*[FadeOut(r_) for r_ in rz], run_time=0.4)
        self.remove(*rz)
        self.degrau("B1-4.5", "soma: 2 cos ω̄t cos(Δωt/2); diferença: 2 sen ω̄t sen(Δωt/2)")

        # Gatilho 5 (B1-4.6): x₁ = (A/2)·2 cos … → o 2 corta com o ½ (glyph map) → x₁ = A cos(Δωt/2) cos ω̄t (a envoltória aparece no gráfico)
        self.b()
        self.play(ge14.animate.set_value(1.0), run_time=0.8)
        PA_ = [x1_, "=", ("(A/2)", X), *W(r"\cdot 2\cos \bar{\omega}t\,\cos(\Delta\omega t/2)")]
        a1 = Fm(PA_, size=34)
        poe_em(a1, 3.9 - a1.width / 2, -1.7 - 0.12, "left")
        PB_ = [x1_, "=", A_, *W(r"\cos(\Delta\omega t/2)\,\cos \bar{\omega}t")]
        b1 = Fm(PB_, size=34)
        poe_em(b1, 3.9 - b1.width / 2, -1.7 - 0.12, "left")
        r_ = self.ritmo_ate(a1, extra_t=3.2)
        self.pena(a1, ritmo=min(1.2, r_))
        # glifos: x 1 = ( A / 2 ) · 2 c o s ω̄ t c o s ( Δ ω t / 2 )
        nA = 3   # x, 1, =
        i_par, i_A, i_bar, i_2a, i_fp, i_dot, i_2b = nA, nA + 1, nA + 2, nA + 3, nA + 4, nA + 5, nA + 6
        rr = [risco(a1, [i_bar, i_2a], HEAT), risco(a1, [i_2b], HEAT)]
        self.play(*[Create(x) for x in rr], run_time=0.6)
        self.wait(0.4)
        self.play(*[FadeOut(x) for x in rr], run_time=0.2)
        self.remove(*rr)
        # mapa: x1= → x1= ; A → A ; 'cos ω̄t' (depois do 2) → final 'cos ω̄t' ; 'cos(Δωt/2)' → início
        n_cw = len(MathTex(r"\cos \bar{\omega}t", font_size=34)[0])
        n_cd = len(MathTex(r"\cos(\Delta\omega t/2)", font_size=34)[0])
        a_cw = list(range(i_2b + 1, i_2b + 1 + n_cw))
        a_cd = list(range(i_2b + 1 + n_cw, i_2b + 1 + n_cw + n_cd))
        b_cd = list(range(4, 4 + n_cd))
        b_cw = list(range(4 + n_cd, 4 + n_cd + n_cw))
        pares = [([0, 1, 2], [0, 1, 2]), ([i_A], [3]), (a_cw, b_cw), (a_cd, b_cd), ([i_par, i_bar, i_2a, i_fp, i_dot, i_2b], [])]
        self.gm("B1-4.6 corta o 2", a1, b1, pares, rt=1.3, novos_caneta=False)
        mol1 = moldura(b1.get_left()[0] - 0.2, -2.2, b1.get_right()[0] + 0.2, -1.2, X1)
        self.play(Create(mol1), run_time=max(0.6, min(5.0, self.tb() - self.t - 0.3)))
        self.degrau("B1-4.6", "x₁ = A cos(Δωt/2) cos ω̄t (o 2 corta com o meio)")

        # Gatilho 6 (B1-4.7)
        self.b()
        PC_ = [x2_, "=", A_, *W(r"\mathrm{sen}(\Delta\omega t/2)\,\mathrm{sen}\,\bar{\omega}t")]
        b2 = Fm(PC_, size=34)
        poe_em(b2, 3.9 - b2.width / 2, -2.8 - 0.12, "left")
        b2._coluna = False
        self.esc(b2, reserva=3.5)
        mol2 = moldura(b2.get_left()[0] - 0.2, -3.3, b2.get_right()[0] + 0.2, -2.3, X2)
        self.play(Create(mol2), run_time=0.6)
        ex = tx("EXATO, PARA QUALQUER MOLA DO MEIO", 3.9, -3.5, size=17, cor=DIM, minimo=17.0)
        self.pena(ex, ritmo=0.45)
        self.degrau("B1-4.7", "x₂ = A sen(Δωt/2) sen ω̄t")
        self.b14_res = (b1, b2)
        self.fim_ancora("08_B1-4_soma_produto", keep=(b1, b2))

    # ═══════════════════ B1-5 · LENTO POR FORA, RÁPIDO POR DENTRO (alvo 09) ═══════════════════
    def b15(self):
        self.an("B1-5")
        mov, bc = self.bancada(1.7, 6.0, 0.0, nome="B1-5 bancada viva")
        bc.al.set_value(0.0)
        bc.atualiza()
        self.add(bc)
        p1 = PainelPag(-7.0, -0.6, 0.8)
        p2 = PainelPag(-7.0, -2.5, 0.8)
        rx1 = Fm([x1_], size=26, caneta=False).move_to(P3(-7.45, -0.6))
        rx2 = Fm([x2_], size=26, caneta=False).move_to(P3(-7.45, -2.5))
        self.tau15 = lambda: min(mov.tau(), 13.9)          # cursor monótono; o 1× vira câmera lenta (taxa definida no gatilho 0)
        tau = self.tau15
        c1 = p1.curva(mov.f1, tau, X1, w=3.2)
        c2 = p2.curva(mov.f2, tau, X2, w=3.2)
        en1 = env_pag(p1, lambda t: A_CM * np.cos(DW * np.asarray(t) / 2), tau, X1)
        en2 = env_pag(p2, lambda t: A_CM * np.sin(DW * np.asarray(t) / 2), tau, X2)
        d1 = p1.ponta(mov.f1, tau, X1)
        d2 = p2.ponta(mov.f2, tau, X2)
        cur = cursor_v(p1.xt, tau, -3.4, 0.25)
        tr1, tr2 = tracinho(bc, 1, X1, tau), tracinho(bc, 2, X2, tau)
        b1, b2 = self.b14_res
        self.titulo(TITULOS["B1-5"], rt=0.5, extra=(bc.al.animate.set_value(1.0),))

        # Gatilho 0 (B1-5.p1): solta em câmera lenta; os eixos nascem com a 1ª curva e os x₁, x₂ voam do resultado do B1-4
        self.b()
        taxa = TP / max(20.0, self.tb(5) - self.t - 0.1)
        mov.rel.taxa = taxa
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} B1-5 câmera lenta taxa {taxa:.3f} (6,654 s no gatilho 5)")
        self.add(en1, en2, c1, c2, cur, d1, d2, tr1, tr2)
        mov.solta(Exato(nome="B1-5 exato 6/0"))
        self.palco("B1-5 x1/x2", self.t, self.t, 14.0, min(13.9, taxa * (self.alvo / FPS - self.t) + 4.5))
        self.play(*E(p1, p2, ritmo=0.3), run_time=0.6)
        self.pena(*bc.rots, ritmo=0.4)
        self.voa(VGroup(b1[0][0], b1[0][1]), rx1, rt=0.6, extra=(FadeOut(b1),), nota="x₁ do resultado do B1-4")
        self.remove(b1)
        self.voa(VGroup(b2[0][0], b2[0][1]), rx2, rt=0.6, extra=(FadeOut(b2),), nota="x₂ do resultado do B1-4")
        self.remove(b2)

        # Gatilho 1 (B1-5.1)
        self.b()
        self.esc(col(0, [*W(r"\cos \bar{\omega}t,\ \mathrm{sen}\,\bar{\omega}t"), "@: O BALANÇO RÁPIDO"]), rmax=4.0)
        # Gatilho 2 (B1-5.2)
        self.b()
        self.esc(col(1, [A1_, "=", A_, *W(r"\cos(\Delta\omega t/2)"), "@: AMPLITUDE LENTA DO 1"]), rmax=4.0)
        # Gatilho 3 (B1-5.3)
        self.b()
        self.esc(col(2, [A2_, "=", A_, *W(r"\mathrm{sen}(\Delta\omega t/2)"), "@: AMPLITUDE LENTA DO 2"]), rmax=4.0)
        # Gatilho 4 (B1-5.4)
        self.b()
        self.esc(col(3, [("@QUADRATURA: O MÁXIMO DE UM É O ZERO DO OUTRO", ANG)]), rmax=4.0)
        # Gatilho 5 (B1-5.p2): a faixa âmbar nasce quando o cursor passa por 6,654 s
        self.b()
        f1, f2 = p1.faixa(TP), p2.faixa(TP)
        self.play(GrowFromCenter(f1), GrowFromCenter(f2), run_time=0.6)
        self.degrau("B1-5.p2", "faixa âmbar em t = 6,65 s (zero de um, máximo do outro)")
        self.palco15 = (bc, *bc.rots, p1, p2, rx1, rx2, en1, en2, c1, c2, cur, d1, d2, tr1, tr2, f1, f2)
        self.mov15 = mov
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("09_B1-5_lento_rapido")
        self.fecha_ancora(keep=self.palco15)

    # ═══════════════════ B1-6 · QUANTO TEMPO DEMORA (alvo 10) ═══════════════════
    def b16(self):
        self.an("B1-6")
        self.titulo(TITULOS["B1-6"], rt=0.6)
        # Gatilho 0 (B1-6.1)
        self.b()
        self.esc(col(0, [w1_, "=", r"4{,}00" + RADS, r",\quad", w2_, "=", r"\sqrt{20}\approx 4{,}47" + RADS]))
        # Gatilho 1 (B1-6.2)
        self.b()
        self.esc(col(1, [wb_, r"\approx 4{,}24" + RADS, r",\quad", dw_, r"\approx 0{,}472" + RADS]))
        # Gatilho 2 (B1-6.3): passagem + chave PASSAGEM
        self.b()
        ch1 = chave_h(-7.0, -7.0 + TP * 0.5 - 0.03, 0.8, VEL, para_baixo=False, w=2.2, h=0.1)
        rp = tx("PASSAGEM", -7 + TP * 0.25, 1.13, size=17, cor=WH, minimo=17.0)
        rp._coluna = False
        self.play(Create(ch1), run_time=0.5)
        self.pena(rp, ritmo=0.5)
        self.esc(col(2, ["@PASSAGEM:", r"\pi/", dw_, r"\approx 6{,}65" + SS]))
        # Gatilho 3 (B1-6.4): ida e volta + chave E A VOLTA
        self.b()
        ch2 = chave_h(-7.0 + TP * 0.5 + 0.03, -7.0 + TV * 0.5, 0.8, VEL, para_baixo=False, w=2.2, h=0.1)
        rv = tx("E A VOLTA", -3.0, 1.13, size=17, cor=WH, minimo=17.0)
        rv._coluna = False
        self.play(Create(ch2), run_time=0.5)
        self.pena(rv, ritmo=0.5)
        self.esc(col(3, ["@IDA E VOLTA:", r"2\pi/", dw_, r"\approx 13{,}3" + SS]))
        # Gatilho 4 (B1-6.5)
        self.b()
        self.esc(col(4, "≈ 4,5 IDAS E VOLTAS POR PASSAGEM"))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("10_B1-6_numeros")
        self.fecha_ancora()
