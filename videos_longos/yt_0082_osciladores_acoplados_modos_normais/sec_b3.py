"""yt_0082 · PB3 = B3-1 modo em fase · B3-2 modo em oposição · B3-3 o que é um modo normal · B3-4 extremos (alvos 14–18)."""
from p82 import *  # noqa: F401,F403

YL = [2.5, 1.75, 1.0, 0.25, -0.5, -1.25, -2.0]


class PB3(C82):
    ANTES = TITULOS["B2-4"]

    def corpo(self):
        mov, bc = palco_b2_b3(self)
        self.add(bc)
        self.rots_ja(bc)
        self.mov, self.bc = mov, bc
        self.b31()
        self.b32()
        self.b33()
        self.b34()

    # ═══════════════════ B3-1 · MODO EM FASE (alvo 14) ═══════════════════
    def b31(self):
        self.an("B3-1")
        mov, bc = self.mov, self.bc
        pn, cs, cu, lg = self.painel_x(mov, dash2=True)
        self.add(cs, cu)
        self.titulo(TITULOS["B3-1"], rt=0.6, extra=(*E(pn, ritmo=0.35), *E(lg, ritmo=0.4)))
        # puxa os dois juntos até 6 cm (devagar, até o gatilho de soltar)
        rt = max(1.0, self.tb() - self.t - 0.1)
        self.play(*mov.leva(6.0, 6.0, rt=rt), run_time=rt)

        # Gatilho 0 (B3-1.p1): solta (modo em fase puro, EDO)
        self.b()
        mov.solta(Integ(6.0, 6.0, tmax=80.0, nome="B3-1 modo em fase 6/6"))
        self.pn, self.cs, self.cu, self.lg = pn, cs, cu, lg

        # Gatilho 1 (B3-1.1)
        self.b()
        self.esc(L([q2_, "=", "0", r"\ \Rightarrow\ ", x1_, "=", x2_, "=", q1_], YL[0]))
        self.degrau("B3-1.1", "q₂ = 0 ⇒ x₁ = x₂ = q₁")

        # Gatilho 2 (B3-1.2)
        self.b()
        self.esc(L([x1_, "=", x2_, "=", A1_, r"\cos(", w1_, "t", "+", p1_, ")"], YL[1]))
        self.degrau("B3-1.2", "x₁ = x₂ = A₁ cos(ω₁t + φ₁)")

        # Gatilho 3 (B3-1.3): a mola do meio não deforma
        self.b()
        nd = tx("NÃO DEFORMA", -3.5, 0.68, size=15, cor=TURQ)
        nd.add_updater(lambda m: m.move_to(P3(bc.xmeio(), 0.68)))
        self.play(bc.luzm.animate.set_value(0.6), run_time=0.3)
        self.pena(nd, ritmo=0.4)
        self.esc(L([x2_, "-", x1_, "=", "0", "@: A MOLA DO MEIO NÃO FAZ FORÇA"], YL[2]))
        self.play(bc.luzm.animate.set_value(0.0), run_time=0.3)

        # Gatilho 4 (B3-1.4): o ritmo de um bloco sozinho + ✓ linha 1 do mini-cartão
        self.b()
        mc, chk = mini_em(oks=(), novo=0)
        self.play(FadeIn(mc[0]), *E(*mc[1:], ritmo=0.3), run_time=0.9)
        self.play(Create(chk), run_time=0.5)
        self.ponte_log("mini-cartão ENSINO MÉDIO ✓ linha 1 (B3-1.4)")
        self.esc(L([w1_, "=", RQ(k_, "/", m_), "@: O RITMO DE UM BLOCO SOZINHO"], YL[3]))

        # Gatilho 5 (B3-1.5)
        self.b()
        self.esc(L(["@COMEÇA ASSIM:", ("x_{10}", X1), "=", ("x_{20}", X2), "@E", ("v_{10}", VEL), "=", ("v_{20}", VEL)], YL[4]))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("14_B3-1_modo_em_fase")
        self.fecha_ancora(keep=(bc, *bc.rots, pn, cs[0], cu, lg))
        self.remove(cs[1])

    # ═══════════════════ B3-2 · MODO EM OPOSIÇÃO (alvo 15) ═══════════════════
    def b32(self):
        self.an("B3-2")
        mov, bc, pn = self.mov, self.bc, self.pn
        c2 = pn.curva(mov.f2, mov.tau, X2, w=3.6, chave=mov.chave)
        self.add(c2)

        # Gatilho 0 (B3-2.p1): um para cada lado, 6 cm, e solta
        self.b()
        self.titulo(TITULOS["B3-2"], rt=0.6, extra=mov.leva(6.0, -6.0, rt=0.6))
        mov.solta(Integ(6.0, -6.0, tmax=80.0, nome="B3-2 modo em oposição 6/−6"))

        # Gatilho 1 (B3-2.1)
        self.b()
        self.esc(L([q1_, "=", "0", r"\ \Rightarrow\ ", x1_, "=", q2_, r",\ ", x2_, "=", "-", q2_], YL[0]))
        self.degrau("B3-2.1", "q₁ = 0 ⇒ x₁ = q₂, x₂ = −q₂")

        # Gatilho 2 (B3-2.2)
        self.b()
        self.esc(L([x1_, "=", "-", x2_, "=", A2_, r"\cos(", w2_, "t", "+", p2_, ")"], YL[1]))
        self.degrau("B3-2.2", "x₁ = −x₂ = A₂ cos(ω₂t + φ₂)")

        # Gatilho 3 (B3-2.p2): o pontinho no meio da mola do meio + as duas metades com 2κ
        self.b()
        k2a = rot(["2", K_], -4.05, 2.3, size=26)
        k2b = rot(["2", K_], -2.95, 2.3, size=26)
        for r_ in (k2a, k2b):
            pend_txt(r_)._coluna = False
        self.play(bc.pin.animate.set_value(1.0), bc.met.animate.set_value(1.0), FadeOut(bc.lkap), run_time=0.8)
        self.remove(bc.lkap)
        self.pena(k2a, k2b, ritmo=0.5)
        self.k2 = VGroup(k2a, k2b)

        # Gatilho 4 (B3-2.3)
        self.b()
        self.esc(L("O MEIO DA MOLA DO MEIO FICA PARADO", YL[2]))

        # Gatilho 5 (B3-2.4)
        self.b()
        self.esc(L(["@MEIA MOLA: CONSTANTE", "2", K_], YL[3]))

        # Gatilho 6 (B3-2.5)
        self.b()
        self.esc(L([F_("F_1"), "=", "-", k_, x1_, "-", "2", K_, x1_, "=", "-", "(", k_, "+", "2", K_, ")", r"\,", x1_], YL[4]))
        self.degrau("B3-2.5", "F₁ = −k x₁ − 2κ x₁ = −(k + 2κ) x₁")

        # Gatilho 7 (B3-2.6)
        self.b()
        self.esc(L(["@COMEÇA ASSIM:", ("x_{10}", X1), "=", "-", ("x_{20}", X2), "@E", ("v_{10}", VEL), "=", "-", ("v_{20}", VEL)], YL[5]))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("15_B3-2_modo_em_oposicao")
        # a bancada fica (sem rótulos no B3-3); as metades e o ponto do meio se apagam junto com a saída
        self._fecha(antes=0.45)
        fica = {id(x) for x in bc.get_family()}
        sai_ = [m for m in self.snap() if id(m) not in fica]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], bc.pin.animate.set_value(0.0), bc.met.animate.set_value(0.0),
                  bc.med.animate.set_value(0.0), run_time=0.4)
        self.remove(*sai_)
        bc.rot = False
        self.persiste(bc)
        self.wait(1 / FPS)

    # ═══════════════════ B3-3 · O QUE É UM MODO NORMAL (alvos 16 e 17) ═══════════════════
    def b33(self):
        self.an("B3-3")
        mov, bc = self.mov, self.bc
        self.titulo(TITULOS["B3-3"], rt=0.6)
        CX, CY, UC = -4.0, -2.0, 4.0

        # Gatilho 0 (B3-3.1)
        self.b()
        self.esc(L("MODO NORMAL: TODAS AS PARTES NO MESMO RITMO", YL[0]))

        # Gatilho 1 (B3-3.2)
        self.b()
        self.esc(L("EM FASE OU EM OPOSIÇÃO, PROPORÇÃO FIXA", YL[1]))

        # Gatilho 2 (B3-3.p1): o plano (x₁, x₂) nasce; a bancada roda o modo em fase e o ponto corre na diagonal
        self.b()
        pl, dg = plano(CX, CY, 1.6, UC, [4], "1 u = 4 cm")
        self.play(*E(pl, ritmo=0.35), *[Create(d) for d in dg], *mov.leva(6.0, 6.0, rt=0.9), run_time=1.0)
        mov.solta(Integ(6.0, 6.0, tmax=40.0, nome="B3-3 modo 1"))
        tr1 = trilha(mov, CX, CY, UC)
        dot, rc = ponto_plano(mov, CX, CY, UC)
        self.add(tr1, rc, dot)
        self.play(GrowFromCenter(dot), run_time=0.3)

        # Gatilho 3 (B3-3.3)
        self.b()
        r1 = linha(["@MODO 1 ·", ("(1,\\ 1)", WH)], size=26, tsize=15.6)
        poe_em(r1, -2.2, -0.6 - 0.09, "left")
        r1._coluna = False
        self.pena(r1, ritmo=0.45)
        self.esc(L(["@MODO 1:", "(", x1_, ",", x2_, ")", r"\ \propto\ ", r"(1,\ 1)"], YL[2]))
        self.ate_t(self.tb() - 1.2)
        self.marca("16_B3-3_plano_modo1")

        # Gatilho 4 (B3-3.p2): troca para o modo em oposição; a primeira diagonal fica apagada (35 %)
        self.b()
        tr1.clear_updaters()
        self.play(tr1.animate.set_stroke(opacity=0.35), *mov.leva(6.0, -6.0, rt=0.8), run_time=0.8)
        mov.solta(Integ(6.0, -6.0, tmax=40.0, nome="B3-3 modo 2"))
        tr2 = trilha(mov, CX, CY, UC)
        self.add(tr2)
        self.bring_to_front(rc, dot)

        # Gatilho 5 (B3-3.4)
        self.b()
        r2 = linha(["@MODO 2 ·", ("(1,\\ -1)", WH)], size=26, tsize=15.6)
        poe_em(r2, -2.2, -3.3 - 0.09, "left")
        r2._coluna = False
        self.pena(r2, ritmo=0.45)
        self.esc(L(["@MODO 2:", "(", x1_, ",", x2_, ")", r"\ \propto\ ", r"(1,\ -1)"], YL[3]))

        # Gatilho 6 (B3-3.5): 2 graus de liberdade ⇒ 2 modos + ✓ linha 2
        self.b()
        mc, chk = mini_em(oks=(0,), novo=1)
        self.play(FadeIn(mc[0]), *E(*mc[1:-1], ritmo=0.3), Create(mc[-1]), run_time=0.9)
        self.play(Create(chk), run_time=0.5)
        self.ponte_log("mini-cartão ENSINO MÉDIO ✓ linhas 1 e 2 (B3-3.5)")
        self.esc(L(["@2 GRAUS DE LIBERDADE", r"\Rightarrow", "@2 MODOS"], YL[4]))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("17_B3-3_plano_modo2")
        self.fecha_ancora()

    # ═══════════════════ B3-4 · OS EXTREMOS (alvo 18) ═══════════════════
    def b34(self):
        self.an("B3-4")
        OX, OY = -7.0, -3.0
        SK, SW = 1 / 4, 1 / 3          # u por N/m, u por rad/s
        g = VGroup(seg((OX, OY), (OX + 6.0, OY), DIM, 2.0), SetaF((OX + 5.95, OY), (OX + 6.22, OY), DIM, w=2.0, ponta=0.16, larg=0.13),
                   seg((OX, OY), (OX, OY + 4.0), DIM, 2.0), SetaF((OX, OY + 3.95), (OX, OY + 4.22), DIM, w=2.0, ponta=0.16, larg=0.13))
        for x in g.get_family():
            x._eixo = True
        rk = rot([K_], OX + 6.5, OY + 0.0, size=28, ha="left")
        rw = rot([w_], OX + 0.16, OY + 4.42, size=28, ha="left")
        un1 = ta("(N/m)", 13, DIM, bold=False, minimo=17.0).move_to(P3(OX + 6.6 + 0.35, OY - 0.3))
        un2 = ta("(rad/s)", 13, DIM, bold=False, minimo=17.0)
        un2.move_to(P3(0, OY + 4.42)).align_to(P3(OX + 0.62, 0), LEFT)
        mk = VGroup()
        for v in (12, 24):
            mk.add(seg((OX + v * SK, OY - 0.07), (OX + v * SK, OY + 0.07), DIM, 1.5),
                   ta(f"{v}", 13, DIM, bold=False, minimo=17.0).move_to(P3(OX + v * SK, OY - 0.3)))
        for v in (4, 8):
            mk.add(seg((OX - 0.08, OY + v * SW), (OX + 0.08, OY + v * SW), DIM, 1.5),
                   ta(f"{v}", 13, DIM, bold=False, minimo=17.0).move_to(P3(OX - 0.28, OY + v * SW)))
        self.titulo(TITULOS["B3-4"], rt=0.6, extra=(*E(g, rk, rw, un1, un2, mk, ritmo=0.3),))

        # Gatilho 0 (B3-4.1)
        self.b()
        self.esc(L([("\\omega_2^2", VEL), "=", ("\\omega_1^2", VEL), "+", "2", K_, "/", m_], YL[0]))
        self.degrau("B3-4.1", "ω₂² = ω₁² + 2κ/m")

        # Gatilho 1 (B3-4.p1): cursor κ traça as duas frequências
        self.b()
        kc = ValueTracker(0.0)
        w2f = lambda kk: np.sqrt((8.0 + 2 * np.asarray(kk)) / 0.50)

        def curva_k(f, cor, w, op):
            m = VMobject().set_stroke(cor, w, op)

            def up(mm):
                kk = kc.get_value()
                if kk < 0.05:
                    mm.set_points_as_corners([P3(OX, OY + f(0.0) * SW)] * 2).set_stroke(opacity=0)
                    return
                ks = np.linspace(0, kk, 160)
                mm.set_points_as_corners([P3(OX + a * SK, OY + b * SW) for a, b in zip(ks, f(ks))]).set_stroke(cor, w, op)
            m.add_updater(up)
            up(m)
            return m
        cw1 = curva_k(lambda kk: 4.0 + 0 * np.asarray(kk), VEL, 3.0, 0.55)
        cw2 = curva_k(w2f, VEL, 3.8, 1.0)
        cur = Line(P3(OX, OY), P3(OX, OY + 4.0), stroke_width=1.6, color=VEL).set_stroke(opacity=0.75)
        cur.add_updater(lambda m: m.put_start_and_end_on(P3(OX + kc.get_value() * SK, OY), P3(OX + kc.get_value() * SK, OY + 4.0)))
        self.add(cw1, cw2, cur)
        self.play(kc.animate(rate_func=linear).set_value(24.0), run_time=7.0)
        l1 = linha([w1_, "@· EM FASE"], size=24, tsize=14.5)
        poe_em(l1, OX + 6.1, OY + 4 * SW - 0.09, "left")
        l2 = linha([w2_, "@· OPOSIÇÃO"], size=24, tsize=14.5)
        poe_em(l2, OX + 4.9, OY + float(w2f(24)) * SW + 0.16, "left")
        for l_ in (l1, l2):
            pend_txt(l_)._coluna = False
        self.pena(l1, l2, ritmo=0.45)

        # Gatilho 2 (B3-4.2): κ → 0: as duas nascem juntas
        self.b()
        p0 = Circle(radius=0.075).set_fill(WH, 1).set_stroke(WH, 0).move_to(P3(OX, OY + 4 * SW))
        r0 = linha([K_, "=", "0", "@: IGUAIS"], size=24, tsize=14.5)
        poe_em(r0, OX + 0.18, OY + 4 * SW - 0.5, "left")
        r0._coluna = False
        self.play(GrowFromCenter(p0), run_time=0.5)
        self.pena(r0, ritmo=0.45)
        self.esc(L([K_, r"\to", "0", r":\ ", w2_, r"\to", w1_], YL[1]))

        # Gatilho 3 (B3-4.3)
        self.b()
        self.esc(L([K_, r"\to", r"\infty", "@: O MODO 2 TRAVA; O MODO 1 NÃO MUDA"], YL[2]))

        # Gatilho 4 (B3-4.4)
        self.b()
        self.esc(L([w2_, ">", w1_, "@: A MOLA DO MEIO SÓ SOMA FORÇA"], YL[3]), reserva=5.0)
        # "com doze newtons por metro, a nossa bancada está bem aqui": o cursor volta e para em κ = 12
        cur.clear_updaters()
        self.play(cur.animate.move_to(P3(OX + 12 * SK, OY + 2.0)), run_time=1.2)
        pb = Circle(radius=0.085).set_fill(WH, 1).set_stroke(WH, 0).move_to(P3(OX + 12 * SK, OY + 8 * SW))
        rb = tx("NOSSA BANCADA", OX + 12 * SK + 0.2, OY + 8 * SW - 0.32, size=15, cor=WH, ha="left")
        self.play(GrowFromCenter(pb), run_time=0.4)
        self.pena(rb, ritmo=0.45)
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("18_B3-4_extremos")
        self.fecha_ancora()
