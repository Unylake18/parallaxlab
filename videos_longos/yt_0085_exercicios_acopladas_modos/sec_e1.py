"""yt_0085 · PE1 = E1 dois carrinhos · E2-1 ler a solução · E2-2 a energia de cada modo · E3-1 o empurrão ·
E3-2 o empurrão nos pêndulos (alvos 04–08)."""
from x85 import *  # noqa: F401,F403

U_E2 = 0.25          # bancada: 0,25 u por cm
U_PL2 = 1.1 / 3      # plano do E2: 1,1 u para 3 cm
T_E2 = 2 * math.pi / 4


class PE1(Base):
    ANTES = "A RECEITA"

    def corpo(self):
        self.e1()
        self.e21()
        self.e22()
        self.e31()
        self.e32()
        self.encerra(rt=0.4)

    # ═══════════════════════════════════════════════════════════════════════
    # E1 · DOIS CARRINHOS E UMA MOLA (alvo 04)
    # ═══════════════════════════════════════════════════════════════════════
    def e1(self):
        self.an("E1")
        self.col_zera()
        p1, p2, s = 1.5, -1.0, 0.8          # v2: trilhos em y = 1,5 e −1,0; centros dos carrinhos em 2,0 e −0,5
        pux = ValueTracker(0.0)
        rel = Rel(self)
        tp2 = [None]

        class _D:
            def get_value(self_):
                return 0.0 if tp2[0] is None else 0.15 * max(0.0, self.tc() - tp2[0])
        desl = _D()          # deslizamento do par (E1.p2), função do relógio (sem atraso de updater)

        def xp():
            return e1_parede(rel.tau()) if rel.t0 is not None else 0.4 * pux.get_value()

        def xpar():
            if rel.t0 is None:
                return -0.3 * pux.get_value(), 0.3 * pux.get_value()
            return e1_par(rel.tau())

        ys = p2 + s / 2 + 0.1
        ap1 = Ap(self, lambda: [o_carro_parede(p1, -6.8, -4.0 + xp(), -0.5, s=s, idx="C")])
        ap2 = Ap(self, lambda: [o_par(p2, -5.0 + xpar()[0] + desl.get_value(), -3.0 + xpar()[1] + desl.get_value(), -7.0, -0.5, s=s, idx="P")])
        lm = [Fm([("m", MAS)], size=26, caneta=False) for _ in range(3)]
        for m_ in lm:
            m_._coluna = False
            sobre(m_)
        segue(lm[0], lambda: (-4.0 + xp(), p1 + s / 2 + 0.1))
        segue(lm[1], lambda: (-5.0 + xpar()[0] + desl.get_value(), ys))
        segue(lm[2], lambda: (-3.0 + xpar()[1] + desl.get_value(), ys))
        kk1 = segue(rot_cor("k", KM, 0, 0, size=24, ha="mid"), lambda: ((-6.8 + (-4.0 + xp() - s / 2)) / 2, p1 + s + 0.5))
        kk2 = segue(rot_cor("k", KM, 0, 0, size=24, ha="mid"), lambda: (-4.0 + desl.get_value(), ys + 0.78))
        meio = Dot(radius=0.07, color=WH).set_z_index(6)
        meio.add_updater(lambda m_: m_.move_to(P3(-4.0 + desl.get_value() + (xpar()[0] + xpar()[1]) / 2, ys)))
        eqs = VGroup(tracejado((-4.0, p1 - 0.2), (-4.0, p1 + s + 0.4), WH, 1.3, 0.6, dash=0.07),
                     tracejado((-4.0, p2 - 0.2), (-4.0, p2 + s + 0.4), WH, 1.3, 0.6, dash=0.07))
        cmt = segue(ta("CM", 15.5, WH, minimo=0), lambda: (-4.0 + desl.get_value(), ys - 0.3))
        cmt._coluna = False
        sobre(cmt)
        self.grade("E1 parede/trilhos/equilíbrios", -7.0, 1.5, -1.0, -4.0, -5.0, -3.0, 2.0, -0.5)
        # v3: setas de velocidade PRESAS aos blocos do par (cauda no centro, acima da face oblíqua do bloco (0,8 u)), comprimento ∝ v(t)
        def v_par():
            if rel.t0 is None:
                return 0.0, 0.0
            t_, h_ = rel.tau(), 1e-3
            a_, b_ = e1_par(t_ + h_), e1_par(t_ - h_)
            dd = 0.15 if tp2[0] is not None else 0.0
            return (a_[0] - b_[0]) / (2 * h_) + dd, (a_[1] - b_[1]) / (2 * h_) + dd

        def f_vseta(i):
            def f():
                x_ = (-5.0, -3.0)[i] + xpar()[i] + desl.get_value()
                return (x_, ys + 1.1), (x_ + 0.35 * v_par()[i], ys + 1.1)
            return f
        sa = SetaViva(f_vseta(0), VEL, w=3.0, ponta=0.16, larg=0.13)
        sb = SetaViva(f_vseta(1), VEL, w=3.0, ponta=0.16, larg=0.13)
        for sx_ in (sa, sb):
            sobre(sx_)

        def f_vlab(i):
            def f():
                x_ = (-5.0, -3.0)[i] + xpar()[i] + desl.get_value()
                v_ = v_par()[i]
                return x_ + 0.35 * v_ + (0.24 if v_ >= 0 else -0.24), ys + 1.1
            return f
        vl1 = segue(Fm([("v_1", VEL)], size=22, caneta=False), f_vlab(0))
        vl2 = segue(Fm([("v_2", VEL)], size=22, caneta=False), f_vlab(1))
        for vl_ in (vl1, vl2):
            vl_._coluna = False
            sobre(vl_)
        sel = selo_esc("DESLOCAMENTO EXAGERADO", -1.0, 3.2, ha="right")
        dados = cartao_dados([r"«M|m»=0{,}50\,kg\ ‹G|(CADA)›\ \cdot\ «K|k»=8{,}0\,N/m\ \cdot\ ‹G|TRILHO SEM ATRITO›"])
        self.add(*lm, kk1, kk2)
        for m_ in (*lm, kk1, kk2):
            m_.set_opacity(0)
        self.titulo("EXERCÍCIO 1 · DOIS CARRINHOS E UMA MOLA", rt=0.7,
                    extra=(ap1.ver(), ap2.ver(), *E(eqs, sel, ritmo=0.4), *entra_dados(dados)))
        self.play(*[m_.animate.set_opacity(1) for m_ in (*lm, kk1, kk2)], run_time=0.4)
        # os carrinhos são afastados devagar enquanto a voz apresenta o exercício
        self.ocupa(pux.animate(rate_func=smooth).set_value(1.0), maxrt=4.0)
        # E1.p1 · afasta e solta: o da parede a 4 rad/s, o par em oposição a 5,66 rad/s, o meio da mola parado
        self.b()
        rel.liga()
        self.add(sa, sb, cmt, vl1, vl2)
        for m_ in (cmt, vl1, vl2):
            m_.set_opacity(0)
        self.play(GrowFromCenter(meio), *[m_.animate.set_opacity(1) for m_ in (cmt, vl1, vl2)], run_time=0.5)
        self.log_din.append(("E1", "ω parede", E1_W, "ω par", E1_WP))
        # E1.1
        self.b()
        self.w(r"‹G|PAREDE:› «M|m»«X|\ddot{x}»=-«K|k»«X|x»\ \Rightarrow\ «V|\omega»=\sqrt{«K|k»/«M|m»}",
               r"~=\sqrt{8{,}0/0{,}50}=4{,}0\,rad/s")
        self.b()
        self.w(r"«V|T»=2\pi/«V|\omega»=2\pi/4{,}0=1{,}57\,s")
        self.b()
        self.w(r"«M|m»«X1|\ddot{x}_1»=+«K|k»(«X2|x_2»-«X1|x_1»)\ ;\ «M|m»«X2|\ddot{x}_2»=-«K|k»(«X2|x_2»-«X1|x_1»)")
        self.b()
        self.w(r"‹G|SOMA:› «M|m»(«X1|\ddot{x}_1»+«X2|\ddot{x}_2»)=0\Rightarrow‹G|O CENTRO DE MASSA NÃO ACELERA›")
        self.b()
        self.w(r"«X|u»=«X2|x_2»-«X1|x_1»:\ \ «X|\ddot{u}»=«X2|\ddot{x}_2»-«X1|\ddot{x}_1»",
               r"~=-(«K|k»/«M|m»)«X|u»-(«K|k»/«M|m»)«X|u»=-(2«K|k»/«M|m»)«X|u»")
        self.b()
        self.w(r"«V|\omega»=\sqrt{2«K|k»/«M|m»}=\sqrt{2\cdot8{,}0/0{,}50}=\sqrt{32}",
               r"#~=5{,}66\,rad/s\ \Rightarrow\ «V|T»=1{,}11\,s")
        self.b()
        self.w(r"✓ «V|T»_{par}/«V|T»_{parede}=1{,}11/1{,}57=0{,}707=1/\sqrt{2}",
               r"~‹G|DOIS MODOS:› «V|\omega»=0\ ‹G|E› «V|\omega»=5{,}66\,rad/s")
        # E1.p2 · empurrão comum: o par desliza a 0,15 u/s enquanto oscila (seta v_CM acompanha o centro de massa)
        self.b()
        t_p2 = self.tc()
        tp2[0] = t_p2
        vcm = SetaViva(lambda: ((-4.0 + desl.get_value(), -1.6), (-3.2 + desl.get_value(), -1.6)), VEL, w=3.0, ponta=0.18, larg=0.15)
        lv = segue(Lm(r"«V|v_{CM}»", size=22), lambda: (-4.6 + desl.get_value(), -1.6))
        lv._coluna = False
        self.play(GrowFromPoint(vcm, P3(-4.0, -1.6)), *E(lv, ritmo=0.5), run_time=0.6)
        # o par sai suavemente antes de deixar o trilho (borda do carrinho em x = −0,6 aos ~5,5 s)
        t_sai = t_p2 + 5.4
        self.ate_t(min(t_sai, self.alvo / FPS - 1.6))
        self.marca("04_E1_carrinhos")
        self.sai(meio, cmt, vcm, lv, lm[1], lm[2], kk2, sa, sb, vl1, vl2, rt=0.6, aps=(ap2,))
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E2-1 · LER A SOLUÇÃO (alvo 05)
    # ═══════════════════════════════════════════════════════════════════════
    def e21(self):
        self.an("E2-1")
        self.col_zera()
        pux = ValueTracker(0.0)
        rel = Rel(self)
        self.rel2 = rel

        def xcm():
            if rel.t0 is None:
                return 3.0 * pux.get_value(), 1.0 * pux.get_value()
            return e2_x(rel.tau())
        self.x2f = xcm
        bc = Banc3(self, 1.5, lambda: tuple(U_E2 * v for v in xcm()))
        bc.ap._fica = True
        self.bc2 = bc
        self.grade("E2-1 bancada paredes/equilíbrios/trilho/centro dos blocos", -7.0, -1.0, -5.0, -3.0, 1.5, 2.0)
        self.grade("E2-1 plano (origem, meia-largura)", -5.0, -1.0)
        pl = PlanoC(self, -5.0, -1.0, 1.25, lambda: tuple(U_PL2 * v for v in xcm()), t_novo=1.6,
                    traj=(lambda t: tuple(U_PL2 * v for v in e2_x(t)), rel))
        dados = cartao_dados([r"«X1|x_1»=2\cos4t+\cos8t\ \cdot\ «X2|x_2»=2\cos4t-\cos8t",
                              r"(cm;\ t\ ‹G|EM› s)\ \cdot\ «M|m»=0{,}50\,kg\ \cdot\ ‹G|ACHE: INÍCIO,› «K|k»,\ «K|\kappa»"])
        self.titulo("EXERCÍCIO 2 · LER A SOLUÇÃO", rt=0.7,
                    extra=(bc.ap.ver(), *E(bc.mob, ritmo=0.4), *entra_dados(dados)))
        self.play(*E(pl.fundo, pl.eixos, pl.rots, ritmo=0.4), Create(pl.retas), run_time=1.0)
        self.add(pl)
        # os blocos são levados a 3 cm e 1 cm enquanto a voz apresenta
        self.ocupa(pux.animate(rate_func=smooth).set_value(1.0), maxrt=5.0)
        # E2-1.p1 · solta: o ponto (x₁, x₂) desenha a trajetória (fecha em 1,571 s)
        self.b()
        pl.grava.set_value(1.0)
        rel.liga()
        self.log_din.append(("E2", "x(0)", xcm(), "período", T_E2))
        self.b()
        self.w(r"t=0:\ «X1|x_1(0)»=2+1=3\,cm\ ;\ «X2|x_2(0)»=2-1=1\,cm")
        self.b()
        self.w(r"«V|\dot{x}_1»=d«X1|x_1»/dt=-8\,\mathrm{sen}\,4t-8\,\mathrm{sen}\,8t\ \Rightarrow\ «V|\dot{x}_1(0)»=0",
               r"~«V|\dot{x}_2»=-8\,\mathrm{sen}\,4t+8\,\mathrm{sen}\,8t\ \Rightarrow\ «V|\dot{x}_2(0)»=0")
        self.b()
        self.w(r"«A|\ddot{x}_1»=-32\cos4t-64\cos8t")
        # E2-1.4 + E2-1.p2: as componentes ao longo das diagonais
        self.b()
        a = 2 * U_PL2
        sf = seta((-5.0, -1.0), (-5.0 + a, -1.0 + a), TURQ, w=2.8, ponta=0.16, larg=0.13)
        so = seta((-5.0 + a, -1.0 + a), (-5.0 + a + U_PL2, -1.0 + a - U_PL2), AMB, w=2.8, ponta=0.16, larg=0.13)
        lf = selo_esc("EM FASE 2 cm", -3.3, 0.0, ha="left", cor=TURQ, size=13.6)
        lo = selo_esc("OPOSIÇÃO 1 cm", -3.3, -0.5, ha="left", cor=AMB, size=13.6)
        self.w(r"\text{``}2\cos4t\text{''}\ ‹G|IGUAL NOS DOIS: MODO EM FASE,› «V|\omega_1»=4{,}0\,rad/s",
               extra=(GrowArrow_(sf), GrowArrow_(so), *E(lf, lo, ritmo=0.5)))
        self.b()
        self.w(r"\text{``}\cos8t\text{''}\ ‹G|COM SINAL TROCADO:›", r"~‹G|MODO EM OPOSIÇÃO,› «V|\omega_2»=8{,}0\,rad/s")
        self.b()
        self.w(r"#«V|\omega_1^2»=«K|k»/«M|m»\ \Rightarrow\ «K|k»=«M|m»«V|\omega_1^2»=0{,}50\cdot16=8{,}0\,N/m")
        self.b()
        self.w(r"«V|\omega_2^2»=(«K|k»+2«K|\kappa»)/«M|m»\ \Rightarrow\ 0{,}50\cdot64=8{,}0+2«K|\kappa»",
               r"#~\Rightarrow\ «K|\kappa»=(32-8{,}0)/2=12\,N/m")
        self.b()
        self.w(r"✓ «M|m»«X1|\ddot{x}_1»+«K|k»«X1|x_1»+«K|\kappa»(«X1|x_1»-«X2|x_2»)",
               r"~=(-16+16)\cos4t+(-32+8+24)\cos8t=0")
        self.ate_t(self.alvo / FPS - 2.2)
        self.marca("05_E2-1_ler")
        # a bancada para exatamente num múltiplo do período (estado de t = 0: 3 cm e 1 cm) para o E2-2
        n = math.ceil((rel.tau() + 0.2) / T_E2)
        rel.tmax = n * T_E2
        self.log_din.append(("E2", "congela em", rel.tmax))
        self.fecha_ancora(keep=(bc.mob,), antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E2-2 · A ENERGIA DE CADA MODO (alvo 06)
    # ═══════════════════════════════════════════════════════════════════════
    def e22(self):
        self.an("E2-2")
        self.col_zera()
        rel = self.rel2
        rm = Rel(self)
        # v2: miniaturas com trilho em y = −0,5, de −7 a −4 e de −3,5 a −0,5 (equilíbrios em −6, −5 e −2,5, −1,5, na grade)
        mf = Banc3(self, -0.5, lambda: (0.3 * math.cos(4 * rm.tau()),) * 2, x0=-7.0, x1=-4.0, s=0.5, size_k=17, idx="MF")
        mo = Banc3(self, -0.5, lambda: (0.15 * math.cos(8 * rm.tau()), -0.15 * math.cos(8 * rm.tau())), x0=-3.5, x1=-0.5, s=0.5,
                   size_k=17, idx="MO")
        self.grade("E2-2 miniaturas (trilho, paredes, equilíbrios)", -0.5, -7.0, -4.0, -6.0, -5.0, -3.5, -0.5, -2.5, -1.5)
        self.grade("E2-2 barras (x, base)", -5.5, -4.0, -2.0, -2.0)
        lf = selo_esc("EM FASE: 2 cm, 2 cm", -5.5, 0.85, size=13.6)
        lo = selo_esc("EM OPOSIÇÃO: 1 cm, −1 cm", -2.0, 0.85, size=13.6)
        hb1, hb2 = ValueTracker(0.0), ValueTracker(0.0)
        b1 = Barra(-5.5, -2.0, lambda: hb1.get_value(), cor=UPOT, op=0.95)
        b2 = Barra(-2.0, -2.0, lambda: hb2.get_value(), cor=UPOT, op=0.95)
        r1 = selo_esc("3,2 mJ", -5.5, -1.48, cor=UPOT, size=13.6)
        r2 = selo_esc("3,2 mJ", -2.0, -1.48, cor=UPOT, size=13.6)
        base = seg((-6.5, -2.0), (-1.0, -2.0), DIM, 1.4)
        lg1 = selo_esc("EM FASE", -5.5, -2.24, size=13.6)
        lg2 = selo_esc("TOTAL", -4.0, -2.24, size=13.6)
        lg3 = selo_esc("EM OPOSIÇÃO", -2.0, -2.24, size=13.6)
        dados = cartao_dados([r"‹NO INÍCIO TUDO PARADO: A ENERGIA ESTÁ NAS TRÊS MOLAS›"])
        self.titulo("EXERCÍCIO 2 · A ENERGIA DE CADA MODO", rt=0.6, extra=(*entra_dados(dados),))
        self.b()
        self.w(r"t=0,\ ‹G|TUDO PARADO:› E=\tfrac{1}{2}«K|k»«X1|x_1^2»+\tfrac{1}{2}«K|k»«X2|x_2^2»+\tfrac{1}{2}«K|\kappa»(«X1|x_1»-«X2|x_2»)^2")
        self.b()
        self.w(r"E=\tfrac{1}{2}\cdot8\cdot(0{,}03)^2+\tfrac{1}{2}\cdot8\cdot(0{,}01)^2+\tfrac{1}{2}\cdot12\cdot(0{,}02)^2",
               r"~=3{,}6+0{,}4+2{,}4=6{,}4\,mJ")
        # E2-2.3 + E2-2.p1: as miniaturas nascem; a barra do modo em fase cresce
        self.b()
        self.add(b1, b2)
        self.play(mf.ap.ver(), mo.ap.ver(), *E(mf.mob, mo.mob, lf, lo, base, lg1, lg3, ritmo=0.4), run_time=0.9)
        self.w(r"‹G|SÓ EM FASE› (2\,cm\ ;\ 2\,cm):\ 2\cdot\tfrac{1}{2}\cdot8\cdot(0{,}02)^2+0=3{,}2\,mJ",
               extra=(hb1.animate.set_value(0.32), *E(r1, ritmo=0.5)))
        self.b()
        self.w(r"‹G|SÓ EM OPOSIÇÃO› (1\,cm\ ;\ -1\,cm):",
               r"~2\cdot\tfrac{1}{2}\cdot8\cdot(0{,}01)^2+\tfrac{1}{2}\cdot12\cdot(0{,}02)^2=0{,}8+2{,}4=3{,}2\,mJ",
               extra=(hb2.animate.set_value(0.32), *E(r2, ritmo=0.5)))
        # E2-2.5: a barra do sistema vira a pilha das duas
        self.b()
        p1_ = Rectangle(width=0.35, height=0.32).set_stroke(width=0).set_fill(UPOT, 0.95).move_to(P3(-4.0, -1.84))
        p2_ = Rectangle(width=0.35, height=0.32).set_stroke(width=0).set_fill(UPOT, 0.95).move_to(P3(-4.0, -1.52))
        div = seg((-4.2, -1.68), (-3.8, -1.68), PANEL, 2.0)
        r3 = selo_esc("6,4 mJ", -4.0, -1.16, cor=UPOT, size=13.6)
        self.play(TransformFromCopy(b1.r, p1_), TransformFromCopy(b2.r, p2_), run_time=0.9)
        self.add(div)
        self.w(r"#3{,}2+3{,}2=6{,}4\,mJ:\ ‹G|CADA MODO GUARDA A SUA ENERGIA›", extra=(*E(r3, lg2, ritmo=0.5),))
        # E2-2.6 + E2-2.p2: a bancada volta a andar e as miniaturas oscilam cada uma no seu modo
        self.b()
        tz = rel.tau()
        rel.tmax = math.inf
        rel.base, rel.t0 = tz, self.tc()
        rm.liga()
        self.w(r"✓ «V|\omega_2»/«V|\omega_1»=8{,}0/4{,}0=2", r"~\Rightarrow\ ‹G|TUDO SE REPETE A CADA› 2\pi/4{,}0=1{,}57\,s")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("06_E2-2_energia")
        self.bc2.ap._fica = False
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E3-1 · O EMPURRÃO (alvo 07)
    # ═══════════════════════════════════════════════════════════════════════
    def e31(self):
        self.an("E3-1")
        self.col_zera()
        rel = Rel(self)

        def xcm():
            return e31_x(rel.tau()) if rel.t0 is not None else (0.0, 0.0)
        bc = Banc3(self, 1.5, lambda: tuple(U_E2 * v for v in xcm()))
        self.grade("E3-1 bancada/painel", -7.0, -1.0, -5.0, -3.0, 1.5, 2.0, -7.0, -1.0)
        ang = ValueTracker(-0.95)
        hop = ValueTracker(1.0)
        apm = Ap(self, lambda: [o_martelo(-3.82, 3.45, ang.get_value(), s=1.0, alpha=hop.get_value(), idx="H")])
        ex = painel_t(-7.0, -1.0, 6.0, 0.9)
        c1 = curva_t(lambda t: e31_x(t)[0], rel, -7.0, -1.0, 1.0, 0.42, X1, 6.0, w=3.2)
        c2 = curva_t(lambda t: e31_x(t)[1], rel, -7.0, -1.0, 1.0, 0.42, X2, 6.0, w=3.2)
        self.cur("E3-1 x1(t)", c1, 0)
        self.cur("E3-1 x2(t)", c2, 0)
        l1 = rotulo_fim("x_1", X1, -0.62, -0.35)
        l2 = rotulo_fim("x_2", X2, -0.62, -0.7)
        sv = seta((-3.0, 3.25), (-2.2, 3.25), VEL, w=3.2, ponta=0.18, larg=0.15)
        lv = rot_cor("v", VEL, -2.0, 3.25, size=26, ha="mid")
        dados = cartao_dados([r"‹G|MASSAS› «M|m»\ \cdot\ ‹G|MOLAS› «K|k» ‹G|(PAREDES) E› «K|\kappa» ‹G|(MEIO)›",
                              r"‹G|EM› t=0:\ ‹G|TUDO NO EQUILÍBRIO, BLOCO 2 COM VELOCIDADE› «V|v»"], size=21)
        self.add(c1, c2)
        self.titulo("EXERCÍCIO 3 · O EMPURRÃO", rt=0.7,
                    extra=(bc.ap.ver(), apm.ver(), *E(bc.mob, ex, l1, l2, ritmo=0.4), *entra_dados(dados)))
        # o martelinho recua devagar
        self.ocupa(ang.animate(rate_func=smooth).set_value(-1.25), maxrt=3.0)
        # E3-1.p1 · o martelinho bate no bloco 2: ele sai com v e as curvas nascem
        self.b()
        self.play(ang.animate(rate_func=rate_functions.ease_in_quad).set_value(0.318), run_time=0.35)
        rel.liga()
        self.play(ang.animate(rate_func=smooth).set_value(-0.6), GrowArrow_(sv), *E(lv, ritmo=0.5), run_time=0.6)
        self.play(hop.animate.set_value(0.0), run_time=0.5)
        apm.tira()
        self.log_din.append(("E3-1", "v1(0)", (e31_x(1e-4)[0] - e31_x(0)[0]) / 1e-4))
        self.b()
        self.w(r"«X1|x_1(0)»=«X2|x_2(0)»=0\ ;\ «X1|\dot{x}_1(0)»=0\ ;\ «X2|\dot{x}_2(0)»=«V|v»")
        self.b()
        self.w(r"«X1|q_1»=(«X1|x_1»+«X2|x_2»)/2\ ;\ «X2|q_2»=(«X1|x_1»-«X2|x_2»)/2",
               r"~\Rightarrow\ «X1|\ddot{q}_1»=-«V|\omega_1^2»«X1|q_1»\ ;\ «X2|\ddot{q}_2»=-«V|\omega_2^2»«X2|q_2»",
               r"~«V|\omega_1^2»=«K|k»/«M|m»\ ;\ «V|\omega_2^2»=(«K|k»+2«K|\kappa»)/«M|m»")
        self.b()
        self.w(r"«X1|q_1(0)»=«X2|q_2(0)»=0",
               r"~«X1|\dot{q}_1(0)»=(0+«V|v»)/2=«V|v»/2\ ;\ «X2|\dot{q}_2(0)»=(0-«V|v»)/2=-«V|v»/2")
        self.b()
        self.w(r"‹G|PARTE DO ZERO› \Rightarrow ‹G|SÓ SENO:› «X1|q_1»=(«V|v»/2«V|\omega_1»)\,\mathrm{sen}\,«V|\omega_1»t",
               r"~«X2|q_2»=-(«V|v»/2«V|\omega_2»)\,\mathrm{sen}\,«V|\omega_2»t",
               r"~«X1|\dot{q}_1»=(«V|v»/2«V|\omega_1»)\cdot«V|\omega_1»\cos«V|\omega_1»t\ \Rightarrow\ «X1|\dot{q}_1(0)»=«V|v»/2\ «T|\checkmark»")
        self.b()
        self.w(r"#«X1|x_1»=«X1|q_1»+«X2|q_2»=(«V|v»/2)[\mathrm{sen}\,«V|\omega_1»t/«V|\omega_1»-\mathrm{sen}\,«V|\omega_2»t/«V|\omega_2»]")
        self.b()
        self.w(r"#«X2|x_2»=«X1|q_1»-«X2|q_2»=(«V|v»/2)[\mathrm{sen}\,«V|\omega_1»t/«V|\omega_1»+\mathrm{sen}\,«V|\omega_2»t/«V|\omega_2»]")
        self.b()
        self.w(r"✓ «X1|\dot{x}_1(0)»=(«V|v»/2)[1-1]=0\ ;\ «X2|\dot{x}_2(0)»=(«V|v»/2)[1+1]=«V|v»")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("07_E3-1_empurrao")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E3-2 · O EMPURRÃO NOS PÊNDULOS (alvo 08)
    # ═══════════════════════════════════════════════════════════════════════
    def e32(self):
        self.an("E3-2")
        self.col_zera()
        rel = Rel(self)

        def xcm():
            return e32_x(rel.tau()) if rel.t0 is not None else (0.0, 0.0)
        pd = Pend(self, lambda: tuple(0.2 * v for v in xcm()), lbl_l=(-5.65, 2.1))
        self.grade("E3-2 teto/pivôs/bolas/painel", 3.0, -6.5, -2.5, -5.0, -3.0, 1.2, -7.0, -1.0)
        ex = painel_t(-7.0, -1.0, 6.0, 0.8)
        c1 = curva_t(lambda t: e32_x(t)[0], rel, -7.0, -1.0, 1.0, 0.5, X1, 6.0, w=3.0, n=900)
        c2 = curva_t(lambda t: e32_x(t)[1], rel, -7.0, -1.0, 1.0, 0.5, X2, 6.0, w=3.0, n=900)
        self.cur("E3-2 x1(t)", c1, 0)
        self.cur("E3-2 x2(t)", c2, 0)
        l1 = rotulo_fim("x_1", X1, -0.62, -0.45)
        l2 = rotulo_fim("x_2", X2, -0.62, -0.75)
        sv = seta((-2.7, 1.8), (-2.0, 1.8), VEL, w=3.2, ponta=0.18, larg=0.15)
        lv = rot_cor("v", VEL, -1.8, 1.8, size=26, ha="mid")
        sel = VGroup(selo_esc("DESLOCAMENTO", -1.0, 2.75, ha="right"), selo_esc("EXAGERADO ×5,6", -1.0, 2.5, ha="right"))
        dados = cartao_dados([r"«M|m»=250\,g\ \cdot\ «G|l»=0{,}50\,m\ \cdot\ «K|\kappa»=25\,N/m",
                              r"«V|v»=10\,cm/s\ ‹G|NO 2›\ \cdot\ «A|g»=9{,}8\,m/s^2"])
        self.add(c1, c2)
        self.titulo("EXERCÍCIO 3 · O EMPURRÃO NOS PÊNDULOS", rt=0.5, extra=(pd.ap.ver(), *E(pd.mob, ritmo=0.4)))
        # E3-2.p1 · o pêndulo 2 leva o empurrão: as curvas nascem com o cursor
        self.b()
        rel.liga()
        self.play(GrowArrow_(sv), *E(lv, ex, l1, l2, sel, ritmo=0.45), *entra_dados(dados), run_time=1.2)
        self.log_din.append(("E3-2", "ω1", E32_W1, "ω2", E32_W2, "A1", E32_A1, "A2", E32_A2))
        self.b()
        self.w(r"‹G|PÊNDULO:› «M|m»«X|\ddot{x}»=-(«M|m»«A|g»/«G|l»)«X|x»",
               r"~\Rightarrow\ ‹G|A GRAVIDADE FAZ A MOLA DA PAREDE:› «K|k_g»=«M|m»«A|g»/«G|l»")
        self.b()
        self.w(r"«K|k_g»=0{,}25\cdot9{,}8/0{,}50=4{,}9\,N/m")
        self.b()
        self.w(r"«V|\omega_1^2»=«K|k_g»/«M|m»=«A|g»/«G|l»=9{,}8/0{,}50=19{,}6\ \Rightarrow\ «V|\omega_1»=4{,}43\,rad/s")
        self.b()
        self.w(r"«V|\omega_2^2»=«A|g»/«G|l»+2«K|\kappa»/«M|m»=19{,}6+2\cdot25/0{,}25",
               r"~=19{,}6+200=219{,}6\ \Rightarrow\ «V|\omega_2»=14{,}8\,rad/s")
        self.b()
        self.w(r"«V|v»/2«V|\omega_1»=10/(2\cdot4{,}43)=1{,}13\,cm\ ;", r"~«V|v»/2«V|\omega_2»=10/(2\cdot14{,}8)=0{,}34\,cm")
        self.b()
        self.w(r"#«X1|x_1»=1{,}13\,\mathrm{sen}\,4{,}43t-0{,}34\,\mathrm{sen}\,14{,}8t\ \ (\mathrm{cm})",
               r"#«X2|x_2»=1{,}13\,\mathrm{sen}\,4{,}43t+0{,}34\,\mathrm{sen}\,14{,}8t\ \ (\mathrm{cm})")
        self.b()
        self.w(r"✓ (1{,}13+0{,}34)/50=0{,}029\,rad\approx1{,}7^\circ:", r"~‹G|ÂNGULO PEQUENO, O MODELO VALE›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("08_E3-2_pendulos")
        self.fim_pe1 = True
