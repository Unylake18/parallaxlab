"""yt_0085 · PE2 = E4-1 a troca · E4-2 quanto tempo e para onde vai a energia · E5-1 modos tortos · E5-2 só metade passa ·
E6-1 duas massas penduradas · E6-2 a razão áurea (alvos 09–14)."""
from x85 import *  # noqa: F401,F403

U4 = 0.1             # pêndulos do E4: 0,1 u por cm
SY4 = 0.1            # v2: painéis do E4 com amplitude ±0,5 u (5 cm)
SX4 = 4.5 / 40       # v2: 40 s em 4,5 u nas duas âncoras
OY4 = (0.0, -1.5)    # v2: origens (−7, 0) e (−7, −1,5)
P_E = 2 * math.pi / E4_DW      # período da troca de energia (35,46 s)
A5 = 0.35            # E5: amplitude desenhada do pêndulo 1 (u)
U_PL5 = 1.1          # plano do E5: A = 1,1 u
TH = 22.5


def curva_geo(fun, tau, geo, cor, tmax, w=1.6, n=2400):
    """y = fun(t) traçada por cursor τ() até tmax, com geometria viva geo() → (ox, oy, sx, sy) (desliza e reescala)."""
    ts_all = np.linspace(0, tmax, n)
    ys_all = np.array([fun(t) for t in ts_all])
    m = VMobject().set_stroke(cor, w, 1)
    m._curva = True
    m.joint_type = LineJointType.ROUND

    def up(mm):
        ox, oy, sx, sy = geo()
        tt = min(tmax, max(0.0, tau()))
        if tt <= 1e-6:
            mm.set_points_as_corners([P3(ox, oy), P3(ox + 1e-4, oy)]).set_stroke(cor, w, 0)
            return
        k_ = int(np.searchsorted(ts_all, tt))
        ts = np.r_[ts_all[:k_], tt]
        ys = np.r_[ys_all[:k_], fun(tt)]
        mm.set_points_as_corners([P3(ox + a * sx, oy + b * sy) for a, b in zip(ts, ys)]).set_stroke(cor, w, 1)
    m.add_updater(up)
    up(m)
    return m


class PE2(Base):
    ANTES = "EXERCÍCIO 3 · O EMPURRÃO NOS PÊNDULOS"

    def corpo(self):
        self.e41()
        self.e42()
        self.e51()
        self.e52()
        self.e61()
        self.e62()
        self.encerra(rt=0.4)

    # ═══════════════════════════════════════════════════════════════════════
    # E4-1 · A TROCA: SOMA VIRA PRODUTO (alvo 09)
    # ═══════════════════════════════════════════════════════════════════════
    def e41(self):
        self.an("E4-1")
        self.col_zera()
        pux = ValueTracker(0.0)
        rel = Rel(self)
        self.rel4 = rel

        def xcm():
            return e4_x(rel.tau()) if rel.t0 is not None else (5.0 * pux.get_value(), 0.0)
        pd = Pend(self, lambda: tuple(U4 * v for v in xcm()), mola="fina", lbl_l=(-5.65, 2.1))
        self.grade("E4 teto/pivôs/bolas/painéis", 3.0, -6.5, -2.5, -5.0, -3.0, 1.2, -7.0, 0.0, -1.5)
        pd.ap._fica = True
        self.pd4 = pd
        gk = ValueTracker(0.0)          # 0 = geometria do E4-1; 1 = do E4-2
        self.gk4 = gk

        def geo(i):
            def f():
                k_ = gk.get_value()
                return -7.0, OY4[i], SX4, SY4
            return f
        ex1 = painel_t(-7.0, 0.0, 4.5, 0.5, ry="«X1|x_1»", rx=None)
        ex2 = VGroup(painel_t(-7.0, -1.5, 4.5, 0.5, ry="«X2|x_2»", rx=None), rotm(r"t", -2.45, -1.82, size=24, ha="center"))
        c1 = curva_geo(lambda t: e4_x(t)[0], rel, geo(0), X1, 40.0)
        c2 = curva_geo(lambda t: e4_x(t)[1], rel, geo(1), X2, 40.0)
        self.cur("E4-1 x1(t)", c1, 0)
        self.cur("E4-1 x2(t)", c2, 0)
        self.ex4, self.c4 = (ex1, ex2), (c1, c2)
        te = np.linspace(0, 40, 600)
        env = VGroup()
        for oy, f_, cor in ((0.0, lambda t: 5 * abs(math.cos(E4_DW * t / 2)), X1), (-1.5, lambda t: 5 * abs(math.sin(E4_DW * t / 2)), X2)):
            ys = np.array([f_(t) for t in te]) * SY4
            env.add(pct(-7.0 + te * SX4, oy + ys + 0.05, cor, w=2.4, op=1.0, passo=0.13), pct(-7.0 + te * SX4, oy - ys - 0.05, cor, w=2.4, op=1.0, passo=0.13))
        sel = VGroup(selo_esc("DESLOCAMENTO", -1.0, 2.75, ha="right"), selo_esc("EXAGERADO ×2,8", -1.0, 2.5, ha="right"))
        self.sel4 = sel
        dados = cartao_dados([r"«M|m»=250\,g\ \cdot\ «G|l»=0{,}50\,m\ \cdot\ «K|\kappa»=0{,}20\,N/m",
                              r"«X1|x_1(0)»=5\,cm,\ «X2|x_2(0)»=0\ \cdot\ ‹G|SOLTOS DO REPOUSO›"])
        self.add(c1, c2)
        self.titulo("EXERCÍCIO 4 · A TROCA: SOMA VIRA PRODUTO", rt=0.7,
                    extra=(pd.ap.ver(), *E(pd.mob, ex1, ex2, sel, ritmo=0.4), *entra_dados(dados)))
        # o pêndulo 1 é afastado devagar até 5 cm
        self.ocupa(pux.animate(rate_func=smooth).set_value(1.0), maxrt=10.0)
        # E4-1.p1 · solta o primeiro: as curvas nascem com o cursor (40 s em 6 u, 1×)
        self.b()
        rel.liga()
        self.log_din.append(("E4", "Δω", E4_DW, "1º zero de x1", E4_T0))
        self.b()
        self.w(r"«X1|q_1(0)»=(5+0)/2=2{,}5\,cm\ ;\ «X2|q_2(0)»=(5-0)/2=2{,}5\,cm", r"~‹G|PARADOS› \Rightarrow ‹G|COSSENO›")
        self.b()
        self.w(r"«V|\omega_1»=\sqrt{«A|g»/«G|l»}=\sqrt{19{,}6}=4{,}43\ ;\ «V|\omega_2»=\sqrt{19{,}6+2\cdot0{,}20/0{,}25}",
               r"~=\sqrt{21{,}2}=4{,}60\,rad/s")
        self.b()
        self.w(r"«X1|x_1»=«X1|q_1»+«X2|q_2»=2{,}5(\cos«V|\omega_1»t+\cos«V|\omega_2»t)",
               r"~«X2|x_2»=«X1|q_1»-«X2|q_2»=2{,}5(\cos«V|\omega_1»t-\cos«V|\omega_2»t)")
        self.b()
        self.w(r"\cos a+\cos b=2\cos\tfrac{a+b}{2}\cos\tfrac{a-b}{2}",
               r"~\cos a-\cos b=-2\,\mathrm{sen}\,\tfrac{a+b}{2}\,\mathrm{sen}\,\tfrac{a-b}{2}")
        # E4-1.5: as envoltórias tracejadas nascem encostando nos picos
        self.b()
        self.w(r"#«X1|x_1»=5\cos(«V|\Delta\omega»t/2)\cos«V|\bar{\omega}»t\ ;\ «X2|x_2»=5\,\mathrm{sen}(«V|\Delta\omega»t/2)\,\mathrm{sen}\,«V|\bar{\omega}»t",
               r"~«V|\bar{\omega}»=(«V|\omega_1»+«V|\omega_2»)/2=4{,}52\,rad/s\ ;",
               r"~«V|\Delta\omega»=«V|\omega_2»-«V|\omega_1»=0{,}177\,rad/s",
               extra=(*E(env),))
        self.b()
        self.w(r"✓ t=0:\ «X1|x_1»=5\cdot1\cdot1=5\,cm\ ;\ «X2|x_2»=5\cdot0=0")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("09_E4-1_soma_produto")
        self.env4 = env
        self.fecha_ancora(keep=(pd.mob, ex1, ex2, c1, c2, env, sel), antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E4-2 · QUANTO TEMPO E PARA ONDE VAI A ENERGIA (alvo 10)
    # ═══════════════════════════════════════════════════════════════════════
    def e42(self):
        self.an("E4-2")
        self.col_zera()
        rel, gk = self.rel4, self.gk4
        ch = VGroup(chave_h(-7.0, -7.0 + E4_T0 * SX4, -2.12, VEL, para_baixo=True), rotm(r"\pi/«V|\Delta\omega»", -4.85, -2.2, size=22, ha="left"))
        cres = ValueTracker(0.0)

        def fr(i):
            return lambda: 1.4 * cres.get_value() * e4_E(rel.tau())[i]
        b1, b2 = Barra(-2.0, -2.0, fr(0), w=0.3, cor=UPOT, op=0.95), Barra(-1.5, -2.0, fr(1), w=0.3, cor=UPOT, op=0.95)
        lb = VGroup(rot_cor("E_1", UPOT, -2.0, -2.22, size=22, ha="mid"), rot_cor("E_2", UPOT, -1.5, -2.22, size=22, ha="mid"))
        te = VGroup(tracejado((-2.25, -0.6), (-1.25, -0.6), GEO, 1.2, 0.8, dash=0.07), rot_cor("E", GEO, -1.05, -0.6, size=20, ha="mid"))
        self.grade("E4-2 barras (x, base)", -2.0, -1.5, -2.0)
        cur = Line(P3(-7, -1.8), P3(-7, 0.5), stroke_width=1.3, color=GEO).set_stroke(opacity=0.0)

        def up_cur(m):
            x = -7.0 + (rel.tau() % P_E) * SX4
            m.put_start_and_end_on(P3(x, -1.95), P3(x + 1e-4, 0.45))
        cur.add_updater(up_cur)
        dados = cartao_dados([r"E_1+E_2\approx6{,}1\,mJ\ ‹G|NOS PÊNDULOS›", r"‹G|(A MOLA GUARDA ATÉ 0,25 mJ)›"])
        self.titulo("EXERCÍCIO 4 · QUANTO TEMPO E PARA ONDE VAI A ENERGIA", rt=0.5)
        # os dois painéis deslizam e reescalam (40 s em 4,5 u) enquanto a primeira linha nasce
        e1o, e2o = self.ex4
        self.b()
        self.w(r"«X1|x_1»\ ‹G|PARA QUANDO› \cos(«V|\Delta\omega»t/2)=0",
               r"~\Rightarrow\ «V|\Delta\omega»t/2=\pi/2\ \Rightarrow\ t=\pi/«V|\Delta\omega»",
               extra=(FadeOut(self.env4),))
        self.remove(self.env4)
        self.b()
        self.w(r"#t=\pi/0{,}177=17{,}7\,s", extra=(*E(ch, ritmo=0.5), *entra_dados(dados)))
        self.b()
        self.w(r"‹G|UM BALANÇO:› 2\pi/«V|\bar{\omega}»=2\pi/4{,}52=1{,}39\,s", r"~\Rightarrow\ 17{,}7/1{,}39\approx13\ ‹G|BALANÇOS›")
        # E4-2.4 + E4-2.p1: as barras de energia nascem e acompanham o cursor
        self.b()
        self.add(b1, b2, cur)
        self.w(r"E_1\approx E\cos^2(«V|\Delta\omega»t/2)\ ;\ E_2\approx E\,\mathrm{sen}^2(«V|\Delta\omega»t/2)",
               r"~E=\tfrac{1}{2}«K|k_g»«X|A^2»=\tfrac{1}{2}\cdot4{,}9\cdot(0{,}05)^2=6{,}1\,mJ",
               extra=(cres.animate.set_value(1.0), cur.animate.set_stroke(opacity=0.6), *E(lb, te, ritmo=0.5)))
        self.b()
        self.w(r"‹G|MOLA FRACA:› «V|\omega_2»=«V|\omega_1»\sqrt{1+2«K|\kappa»/«M|m»«V|\omega_1^2»}\approx«V|\omega_1»(1+«K|\kappa»/«M|m»«V|\omega_1^2»)",
               r"~\Rightarrow«V|\Delta\omega»\approx(«K|\kappa»/«M|m»)/«V|\omega_1»=0{,}8/4{,}43=0{,}181\,rad/s")
        self.b()
        self.w(r"✓ ‹G|ATALHO ERRA 2 % ;›", r"~‹G|A ENERGIA VAI E VOLTA EM› 2\pi/«V|\Delta\omega»=35{,}5\,s",
               r"~‹G|BATIMENTO:› «V|f»=«V|f_2»-«V|f_1»=1/35{,}5=0{,}028\,Hz")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("10_E4-2_energia")
        self.pd4.ap._fica = False
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E5-1 · OS DESAFINADOS: MODOS TORTOS (alvo 11)
    # ═══════════════════════════════════════════════════════════════════════
    def e51(self):
        self.an("E5-1")
        self.col_zera()
        rel = Rel(self)
        pux = ValueTracker(0.0)
        l2 = ValueTracker(1.8)

        def xu():
            return e5_x(rel.tau()) if rel.t0 is not None else (pux.get_value(), 0.0)
        pd = Pend(self, lambda: (A5 * xu()[0], A5 * xu()[1]), mola="fina")
        self.grade("E5-1 teto/pivôs/bola 1/plano", 3.0, -6.5, -2.5, -5.0, -3.0, 1.2, -5.0, -1.0)
        pd.Ls_up = l2
        l2.add_updater(lambda m_: pd.Ls.__setitem__(1, m_.get_value()))
        self.add(l2)
        pl = PlanoC(self, -5.0, -1.0, 1.25, lambda: (U_PL5 * xu()[0], U_PL5 * xu()[1]), angs=(45, -45), cores=(GEO, GEO),
                    dash=(True, True), op_retas=0.6, t_novo=2.1, t_velho=0.0, traj=(lambda t: (U_PL5 * e5_x(t)[0], U_PL5 * e5_x(t)[1]), rel))
        L2 = 1.8 * 54.4 / 50.0
        yb2 = 3.0 - L2
        mk = VGroup(tracejado((-4.72, 1.2), (-2.35, 1.2), GEO, 1.0, 0.55, dash=0.06),
                    tracejado((-2.72, yb2), (-2.35, yb2), GEO, 1.0, 0.55, dash=0.06),
                    chave_v(-2.3, yb2, 1.2, GEO, lado=1), selo_esc("+4,4 cm", -2.05, (1.2 + yb2) / 2, ha="left", size=13.6))
        dados = cartao_dados([r"«G|l_1»=50{,}0\,cm\ \cdot\ «G|l_2»=54{,}4\,cm\ \cdot\ «M|m»=250\,g\ \cdot\ «K|\kappa»=0{,}20\,N/m",
                              r"c=«K|\kappa»/«M|m»=0{,}20/0{,}25=0{,}8\,s^{-2}"])
        self.titulo("EXERCÍCIO 5 · OS DESAFINADOS: MODOS TORTOS", rt=0.4, extra=(pd.ap.ver(), *E(pd.mob, ritmo=0.4)))
        # E5-1.p1 · o pêndulo 2 cresce 4,4 cm; o 1 é afastado e solto; o plano entra
        self.b()
        self.play(l2.animate.set_value(L2), *E(mk, ritmo=0.5), run_time=1.0)
        self.play(pux.animate(rate_func=smooth).set_value(1.0), *E(pl.fundo, pl.eixos, pl.rots, ritmo=0.4), Create(pl.retas), run_time=1.2)
        self.add(pl)
        pl.grava.set_value(1.0)
        rel.liga()
        self.play(*entra_dados(dados), run_time=0.8)
        self.b()
        self.w(r"«X1|\ddot{x}_1»=-(«A|g»/«G|l_1»+c)«X1|x_1»+c«X2|x_2»\ ;\ «X2|\ddot{x}_2»=-(«A|g»/«G|l_2»+c)«X2|x_2»+c«X1|x_1»")
        self.b()
        self.w(r"«V|\Omega_1^2»=19{,}6+0{,}8=20{,}4\ ;", r"~«V|\Omega_2^2»=9{,}8/0{,}544+0{,}8=18{,}0+0{,}8=18{,}8\,s^{-2}")
        self.b()
        self.w(r"«X|x»=(«X1|A_1»;\,«X2|A_2»)\cos«V|\omega»t\ \Rightarrow",
               r"~\begin{bmatrix}«V|\Omega_1^2»-«V|\omega^2»&-c\\-c&«V|\Omega_2^2»-«V|\omega^2»\end{bmatrix}\begin{bmatrix}«X1|A_1»\\«X2|A_2»\end{bmatrix}=0")
        self.b()
        self.w(r"\det=(«V|\Omega_1^2»-«V|\omega^2»)(«V|\Omega_2^2»-«V|\omega^2»)-c^2=0")
        self.b()
        self.w(r"«V|\omega^2»=(«V|\Omega_1^2»+«V|\Omega_2^2»)/2\pm\sqrt{(\Delta/2)^2+c^2}", r"~=19{,}6\pm\sqrt{0{,}64+0{,}64}=19{,}6\pm1{,}13")
        self.b()
        self.w(r"#\Delta=«V|\Omega_1^2»-«V|\Omega_2^2»=1{,}6\,s^{-2}\ \Rightarrow\ «V|\omega»=4{,}30\ ‹G|E› 4{,}55\,rad/s")
        # E5-1.6 + E5-1.p2: as retas dos modos giram de ±45° para 67,5° (lento) e −22,5° (rápido)
        self.b()
        rl = pl.reta(45, TURQ, False, 0.95, w=2.2)
        rr = pl.reta(-45, AMB, False, 0.95, w=2.2)
        arco = Arc(radius=0.5, start_angle=math.radians(-22.5), angle=math.radians(22.5), arc_center=P3(-5.0, -1.0)).set_stroke(AMB, 2.0)
        lt = rot_cor(r"\theta", AMB, -5.0 + 0.78 * math.cos(math.radians(-11)), -1.0 + 0.78 * math.sin(math.radians(-11)), size=22, ha="mid")
        ll = selo_esc("LENTO", -4.4, 0.05, ha="left", cor=TURQ, size=13.6)
        lr = selo_esc("RÁPIDO", -3.62, -1.55, ha="left", cor=AMB, size=13.6)
        self.add(rl, rr)
        self.w(r"\mathrm{tg}\,2«P|\theta»=2c/\Delta=1{,}6/1{,}6=1\ \Rightarrow\ «P|\theta»=22{,}5^\circ",
               extra=(Rotate(rl, math.radians(22.5), about_point=P3(-5.0, -1.0)), Rotate(rr, math.radians(22.5), about_point=P3(-5.0, -1.0))),
               depois=(Create(arco), *E(lt, ll, lr, ritmo=0.5)))
        self.b()
        self.w(r"✓ \Delta=0\ ‹G|(IGUAIS)›\Rightarrow\mathrm{tg}\,2«P|\theta»=\infty\Rightarrow«P|\theta»=45^\circ:", r"~‹G|VOLTAM AS DIAGONAIS›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("11_E5-1_modos_tortos")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E5-2 · OS DESAFINADOS: SÓ METADE PASSA (alvo 12)
    # ═══════════════════════════════════════════════════════════════════════
    def e52(self):
        self.an("E5-2")
        self.col_zera()
        rel = Rel(self)

        def xu():
            return e5_x(rel.tau()) if rel.t0 is not None else (1.0, 0.0)
        self.grade("E5-2 plano/painel", -5.0, 1.0, -7.0, -1.0)
        pl = PlanoC(self, -5.0, 1.0, 1.25, lambda: (U_PL5 * xu()[0], U_PL5 * xu()[1]), angs=(67.5, -22.5), cores=(TURQ, AMB), t_novo=2.1, t_velho=0.0,
                    traj=(lambda t: (U_PL5 * e5_x(t)[0], U_PL5 * e5_x(t)[1]), rel))
        th = math.radians(TH)
        sr = seta((-5.0, 1.0), (-5.0 + U_PL5 * math.cos(th) ** 2, 1.0 - U_PL5 * math.cos(th) * math.sin(th)), AMB, w=2.8, ponta=0.15, larg=0.12)
        sl = seta((-5.0, 1.0), (-5.0 + U_PL5 * math.sin(th) ** 2, 1.0 + U_PL5 * math.sin(th) * math.cos(th)), TURQ, w=2.8, ponta=0.15, larg=0.12)
        ex = painel_t(-7.0, -1.0, 6.1, 0.8, ry=None)
        c2 = curva_t(lambda t: e5_x(t)[1], rel, -7.0, -1.0, 0.15, 0.8, X2, 40.0, w=1.8, n=3000)
        self.cur("E5-2 x2(t)", c2, 1)
        lA = VGroup(tracejado((-3.5, -0.2), (-1.0, -0.2), GEO, 1.2, 0.7, dash=0.07), rotm(r"«X|A»", -0.88, -0.06, size=20),
                    rotm(r"«X2|x_2»", -7.35, -0.35, size=22, ha="center"))
        l71 = VGroup(tracejado((-7.0, -1.0 + 0.8 * 0.707), (-1.0, -1.0 + 0.8 * 0.707), X2, 1.6, 0.95, dash=0.08),
                     rotm(r"0{,}71\,«X|A»", -0.88, -1.0 + 0.8 * 0.707 - 0.16, size=20))
        dados = cartao_dados([r"‹G|MESMOS DADOS · PARTIDA› «X1|x_1»=«X|A»,\ «X2|x_2»=0\ \cdot\ «P|\theta»=22{,}5^\circ"])
        self.add(c2)
        self.titulo("EXERCÍCIO 5 · OS DESAFINADOS: SÓ METADE PASSA", rt=0.4,
                    extra=(*E(pl.fundo, pl.eixos, pl.rots, ritmo=0.4), Create(pl.retas)))
        self.add(pl)
        self.b()
        self.w(r"(«X|A»;0)=«X|A»\cos«P|\theta»\,(\cos«P|\theta»;-\mathrm{sen}\,«P|\theta»)+«X|A»\,\mathrm{sen}\,«P|\theta»\,(\mathrm{sen}\,«P|\theta»;\cos«P|\theta»)",
               r"~‹G|RÁPIDO› (\cos«P|\theta»;-\mathrm{sen}\,«P|\theta»)\ \cdot\ ‹G|LENTO› (\mathrm{sen}\,«P|\theta»;\cos«P|\theta»)",
               extra=(GrowArrow_(sr), GrowArrow_(sl), *E(ex, lA, ritmo=0.4), *entra_dados(dados)))
        # E5-2.2 + E5-2.p1: o ponto desenha a trajetória exata (RK4) e a curva x₂(t) nasce (40 s em 6 u, 1×)
        self.b()
        pl.grava.set_value(1.0)
        rel.liga()
        self.w(r"«X2|x_2»=«X|A»\,\mathrm{sen}\,«P|\theta»\cos«P|\theta»(\cos«V|\omega_L»t-\cos«V|\omega_R»t)",
               r"~=(«X|A»/2)\,\mathrm{sen}\,2«P|\theta»(\cos«V|\omega_L»t-\cos«V|\omega_R»t)")
        self.b()
        self.w(r"‹G|MÁXIMO QUANDO OS COSSENOS SE OPÕEM:›",
               r"~(«X|A»/2)\,\mathrm{sen}\,2«P|\theta»\cdot2=«X|A»\,\mathrm{sen}\,2«P|\theta»=«X|A»\,\mathrm{sen}\,45^\circ=0{,}71\,«X|A»",
               depois=(*E(l71, ritmo=0.5),))
        self.b()
        self.w(r"⚠ ‹G|ENERGIA› \propto ‹G|AMPLITUDE›^2", r"#~\Rightarrow\ (0{,}71)^2=0{,}50:\ ‹G|SÓ METADE PASSA›")
        self.b()
        self.w(r"‹G|FRAÇÃO› =\mathrm{sen}^2\,2«P|\theta»=4c^2/(\Delta^2+4c^2)\ ;", r"~\Delta=2c\Rightarrow4c^2/8c^2=\tfrac{1}{2}")
        self.b()
        self.w(r"✓ ‹G|SIMULAÇÃO: 50 % DA ENERGIA INICIAL DO 1 ;›", r"~‹G|E A MEIA TROCA EM› \pi/(4{,}55-4{,}30)=12{,}3\,s")
        a2 = max(abs(e5_x(t)[1]) for t in np.linspace(0, 40, 8001))
        self.log_din.append(("E5", "|x2|máx/A", a2))
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("12_E5-2_metade")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E6-1 · DUAS MASSAS PENDURADAS (alvo 13)
    # ═══════════════════════════════════════════════════════════════════════
    def e61(self):
        self.an("E6-1")
        self.col_zera()
        rel = Rel(self)
        pux = ValueTracker(0.0)
        self.rel6 = rel

        def zz():
            return e6_mix(rel.tau()) if rel.t0 is not None else (0.0, E6_Z * pux.get_value())
        self.zz6 = zz
        # v2: mola de cima 2,0 u (3,0 → 1,0), de baixo 1,5 u (0,5 → −1,0); blocos de 0,5 u com o topo em 1,0 e −1,0
        ap = Ap(self, lambda: [o_pendur(3.0, -4.0, 0.75 - 0.3 * zz()[0], -1.25 - 0.3 * zz()[1], s=0.5, t0=-5.0, t1=-3.0, idx="PZ")])
        self.grade("E6-1 teto/coluna/topos dos blocos", 3.0, -5.0, -3.0, -4.0, 1.0, -1.0)
        self.ap6 = ap
        ms = [segue(Fm([("m", MAS)], size=24, caneta=False), lambda i=i: (-4.0, (0.75, -1.25)[i] - 0.3 * zz()[i])) for i in range(2)]
        for m_ in ms:
            m_._coluna = False
            sobre(m_)
        kk = VGroup(rot_cor("k", KM, -3.3, 2.0, size=24, ha="mid"), rot_cor("k", KM, -3.3, -0.25, size=24, ha="mid"))
        eqz = VGroup()
        for yy, lb, c_ in ((1.0, "z_1", X1), (-1.0, "z_2", X2)):
            eqz.add(tracejado((-3.75, yy), (-3.0, yy), GEO, 1.2, 0.8, dash=0.07),
                    seta((-3.2, yy), (-3.2, yy - 0.6), c_, w=2.8, ponta=0.16, larg=0.13),
                    rot_cor(lb, c_, -2.85, yy - 0.5, size=22, ha="mid"))
        self.mob6 = VGroup(*ms, kk, eqz, teto_hach(-5.0, -3.0, 3.1))
        dados = cartao_dados([r"«M|m»=0{,}50\,kg\ \cdot\ «K|k»=8{,}0\,N/m\ ‹G|(CADA MOLA)›\ \cdot\ K=«K|k»/«M|m»=16\,s^{-2}",
                              r"«X|z» ‹G|PARA BAIXO, A PARTIR DO EQUILÍBRIO›"])
        self.add(*ms)
        for m_ in ms:
            m_.set_opacity(0)
        self.titulo("EXERCÍCIO 6 · DUAS MASSAS PENDURADAS", rt=0.7, extra=(ap.ver(), *E(kk, eqz, self.mob6[-1], ritmo=0.4), *entra_dados(dados)))
        self.play(*[m_.animate.set_opacity(1) for m_ in ms], run_time=0.4)
        self.ocupa(pux.animate(rate_func=smooth).set_value(1.0), maxrt=3.5)
        # E6-1.p1 · puxa a de baixo e solta: mistura dos dois modos
        self.b()
        rel.liga()
        self.log_din.append(("E6", "ω1", E6_W1, "ω2", E6_W2))
        self.b()
        self.w(r"«M|m»«X1|\ddot{z}_1»=-«K|k»«X1|z_1»-«K|k»(«X1|z_1»-«X2|z_2»)=-2«K|k»«X1|z_1»+«K|k»«X2|z_2»")
        self.b()
        self.w(r"«M|m»«X2|\ddot{z}_2»=-«K|k»(«X2|z_2»-«X1|z_1»)=«K|k»«X1|z_1»-«K|k»«X2|z_2»",
               r"~‹G|(O PESO SAI:› «X|z» ‹G|MEDIDO DO EQUILÍBRIO)›")
        self.b()
        self.w(r"«X|q»=\alpha«X1|z_1»+\beta«X2|z_2»\ \Rightarrow\ «X|\ddot{q}»=\alpha«X1|\ddot{z}_1»+\beta«X2|\ddot{z}_2»",
               r"~=K[(-2\alpha+\beta)«X1|z_1»+(\alpha-\beta)«X2|z_2»]")
        self.b()
        self.w(r"‹G|QUERO UM MHS:› «X|\ddot{q}»=-«V|\omega^2»«X|q»=-«V|\omega^2»(\alpha«X1|z_1»+\beta«X2|z_2»)")
        self.b()
        self.w(r"-2\alpha+\beta=-s\,\alpha\ ;\ \alpha-\beta=-s\,\beta\ ,\quad s=«V|\omega^2»/K")
        # E6-1.6: β = (2 − s)α voa para dentro da segunda equação (substituição), depois a equação do 2º grau
        self.b()
        s_a = r"\beta="
        s_b = r"\Rightarrow\ \alpha=(1-s)\beta=(1-s)"
        ia, ib = nf(s_a), nf(s_b)
        na = nf(r"\beta=(2-s)\alpha") - ia
        self.w(r"\beta=(2-s)\alpha", r"~\Rightarrow\ \alpha=(1-s)\beta=(1-s)(2-s)\alpha", r"#~\Rightarrow\ s^2-3s+1=0",
               voos={1: lambda out, m=None: [(VGroup(*[out[0][0][j] for j in range(ia, ia + na)]), list(range(ib, ib + na)))]})
        self.degrau("β=(2−s)α → α=(1−s)(2−s)α", "voo da substituição")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("13_E6-1_penduradas")
        ap._fica = True
        self.fecha_ancora(keep=(self.mob6,), antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E6-2 · A RAZÃO ÁUREA (alvo 14)
    # ═══════════════════════════════════════════════════════════════════════
    def e62(self):
        self.an("E6-2")
        self.col_zera()
        rel = Rel(self)
        cols = []
        for xc, w_, a1, a2 in ((-5.0, E6_W1, 0.3, 0.3 * PHI), (-2.0, E6_W2, 0.45, -0.45 / PHI)):
            cols.append((xc, w_, a1, a2))

        def dz(i):
            xc, w_, a1, a2 = cols[i]
            c = math.cos(w_ * rel.tau()) if rel.t0 is not None else 1.0
            return a1 * c, a2 * c
        aps = [Ap(self, lambda i=i: [o_pendur(3.0, cols[i][0], 0.75 - dz(i)[0], -1.25 - dz(i)[1], s=0.5, t0=cols[i][0] - 1.0,
                                              t1=cols[i][0] + 1.0, idx=f"PZ{i}")]) for i in range(2)]
        self.grade("E6-2 colunas/teto/topos", -5.0, -2.0, 3.0, 1.0, -1.0)
        forma = VGroup()
        for i, (xc, w_, a1, a2) in enumerate(cols):
            forma.add(tracejado((xc + 0.5, 1.0), (xc + 0.9, 1.0), GEO, 1.2, 0.8, dash=0.06),
                      tracejado((xc + 0.5, -1.0), (xc + 0.9, -1.0), GEO, 1.2, 0.8, dash=0.06),
                      seta((xc + 0.7, 1.0), (xc + 0.7, 1.0 - a1), X1, w=2.6, ponta=0.14, larg=0.12),
                      seta((xc + 0.7, -1.0), (xc + 0.7, -1.0 - a2), X2, w=2.6, ponta=0.14, larg=0.12),
                      teto_hach(xc - 1.0, xc + 1.0, 3.1))
        nums = VGroup(rot_cor("1", WH, -3.8, 1.0 - 0.15, size=22, ha="mid"), rot_cor(r"\Phi", WH, -3.8, -1.0 - 0.3 * PHI / 2, size=22, ha="mid"),
                      rot_cor("1", WH, -0.8, 1.0 - 0.225, size=22, ha="mid"), rot_cor(r"-1/\Phi", WH, -0.65, -1.0 + 0.45 / PHI / 2, size=22, ha="mid"))
        lbs = VGroup(selo_esc("LENTO", -5.0, -2.3, cor=TURQ, size=15.0), selo_esc("RÁPIDO", -2.0, -2.3, cor=AMB, size=15.0))
        dados = cartao_dados([r"\Phi=(1+\sqrt{5})/2=1{,}618\ ‹G|(RAZÃO ÁUREA)›\ \cdot\ \Phi^2=\Phi+1"])
        self.titulo("EXERCÍCIO 6 · A RAZÃO ÁUREA", rt=0.4, extra=(*entra_dados(dados),))
        self.b()
        self.w(r"s=(3\mp\sqrt{5})/2=0{,}382\ ‹G|OU› 2{,}618")
        self.b()
        self.w(r"\Phi=(1+\sqrt{5})/2=1{,}618\ ‹G|(RAZÃO ÁUREA)›", r"~0{,}382=1/\Phi^2\ ;\ 2{,}618=\Phi^2")
        self.b()
        self.w(r"#«V|\omega»=\sqrt{sK}:\ «V|\omega_1»=4/\Phi=2{,}47\ ;\ «V|\omega_2»=4\Phi=6{,}47\,rad/s")
        # E6-2.4 + E6-2.p1: a montagem sai e as duas cópias nascem, cada uma no seu modo
        self.b()
        self.ap6._fica = False
        self.sai(self.mob6, rt=0.4, aps=(self.ap6,))
        rel.liga()
        self.play(*[a.ver() for a in aps], *E(forma, nums, lbs, ritmo=0.4), run_time=0.9)
        self.w(r"‹G|LENTO:› \beta/\alpha=2-0{,}382=1{,}618=\Phi", r"~\Rightarrow\ ‹G|FORMA› (1;\Phi):\ ‹G|A DE BAIXO ANDA› \Phi ‹G|VEZES MAIS›")
        self.b()
        self.w(r"‹G|RÁPIDO:› \beta/\alpha=2-2{,}618=-0{,}618=-1/\Phi", r"~\Rightarrow\ ‹G|FORMA› (1;-1/\Phi):\ ‹G|EM OPOSIÇÃO›")
        self.b()
        self.w(r"«K|\begin{bmatrix}2&-1\\-1&1\end{bmatrix}»\begin{bmatrix}1\\\Phi\end{bmatrix}=\begin{bmatrix}2-\Phi\\\Phi-1\end{bmatrix}=\dfrac{1}{\Phi^2}\begin{bmatrix}1\\\Phi\end{bmatrix}",
               r"~‹G|A MATRIZ SÓ ESCALA (NÃO GIRA)›")
        self.b()
        self.w(r"✓ (1;\Phi)\cdot(1;-1/\Phi)=1-1=0", r"~‹G|MODOS PERPENDICULARES›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("14_E6-2_razao_aurea")
