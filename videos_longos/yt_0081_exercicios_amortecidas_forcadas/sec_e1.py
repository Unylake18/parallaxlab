"""yt_0081 · PE1 = E1-1 oito ciclos (energia) · E1-2 quem é o freio · E2 o rato · E3-1 três vezes o atrito ·
E3-2 longe do pico (alvos 04–08)."""
from u81 import *  # noqa: F401,F403

SX1, SY1 = 5.0 / (8 * E1_T), 1 / 6      # E1: 8T em 5 u; 1/6 u por cm (6 cm = 1 u)
T8 = 8 * E1_T


class PE1(Base):
    ANTES = "A RECEITA"

    def corpo(self):
        self.e11()
        self.e12()
        self.e2()
        self.e31()
        self.e32()
        self.encerra(rt=0.4)

    # ═══════════════════════════════════════════════════════════════════════
    # E1-1 · OITO CICLOS: QUANTA ENERGIA SUMIU (alvo 04)
    # ═══════════════════════════════════════════════════════════════════════
    def e11(self):
        self.an("E1-1")
        self.col_zera()
        lc = Laco(self, T8, taxa=1.0, pausa=1.6)
        pux = ValueTracker(0.0)
        ass = ValueTracker(0.0)          # assenta no equilíbrio no fim da âncora (E1-2: bancada parada)
        self.lc1, self.ass1 = lc, ass

        def xcm():
            x = 6.0 * pux.get_value() if lc.t0 is None else e1_x(lc.tau())
            return x * (1 - ass.get_value())
        self.xcm1 = xcm
        ap = Ap(self, lambda: [o_banc(-1.5, -4.0, d=0.15 * xcm(), s=1.0, parede=-7.0, xfim=-1.0, hpar=1.6)])
        ap._fica = True
        self.ap1 = ap
        lm = Fm([("m", MAS)], size=30, caneta=False)
        lm.add_updater(lambda m: m.move_to(P3(-4.0 + 0.15 * xcm(), -1.0)))
        eqm = tracejado((-4.0, -2.1), (-4.0, -1.56), WH, 1.4, 0.7, dash=0.07)
        ex = eixos81(-6, 2, 5.5, 1.3, hneg=1.2, rx="t", ry="«X|x»")
        cv = curva_cursor(e1_x, lc.mono, -6, 2, SX1, SY1, X, T8, w=3.0, n=1600)
        self.cur("E1-1 x(t)", cv, 0)
        cur = ponto_cursor(e1_x, lc.tau, -6, 2, SX1, SY1, X, r=0.06, linha=False)
        cur.set_opacity(0)
        m6 = marca_pt(-6, 2 + 6 * SY1, r"6{,}0\,cm", X, dx=-0.14, dy=0.0, size=21, ha="right")
        m35 = marca_pt(-1, 2 + 3.5 * SY1, r"3{,}5\,cm", X, dx=0.14, dy=0.0, size=21)
        self.m6, self.m35 = m6, m35
        cic = [txt(f"CICLO {n}", 15.6, VEL, up=False).move_to(P3(-2.2, 3.3)) for n in range(1, 9)]
        cc = cic[0].copy()

        def up_cic(m):
            n = min(7, int(lc.tau() / E1_T)) if lc.t0 is not None else 0
            if getattr(m, "_n", None) != n:
                m.become(cic[n])
                m._n = n
        dados = cartao_dados([r"«M|m»=1{,}35\,kg\ \cdot\ «K|k»=2{,}5\,N/cm\ \cdot\ «X|A_0»=6{,}0\,cm",
                              r"‹DEPOIS DE 8 CICLOS: ›«X|A_8»=3{,}5\,cm"])
        self.add(cv)
        self.titulo("EXERCÍCIO 1 · OITO CICLOS: QUANTA ENERGIA SUMIU", rt=0.7,
                    extra=(ap.ver(), *E(ex, lm, eqm, ritmo=0.4), DrawBorderThenFill(dados.box),
                           *E(dados.rot, *dados.ls, ritmo=0.45)))

        # Gatilho 0 (E1-1.p1): puxa 6 cm e solta; o gráfico nasce com o bloco, o contador corre até 8
        self.b()
        self.play(pux.animate.set_value(1.0), *E(cc, ritmo=0.4), run_time=0.9, rate_func=smooth)
        cc.add_updater(up_cic)
        self.play(*E(m6, ritmo=0.5), run_time=0.5)
        lc.liga()
        cur.set_opacity(1)
        self.add(cur)
        self.wait(T8 + 0.1)
        self.play(*E(m35, ritmo=0.5), run_time=0.5)

        # Gatilho 1 (E1-1.1)
        self.b()
        self.w(r"«K|k»=2{,}5\,N/cm=250\,N/m")
        # Gatilho 2 (E1-1.2): A₀ voa da marca do painel
        self.b()
        s2 = r"E_0=\tfrac{1}{2}«K|k»«X|A_0^2»=\tfrac{1}{2}\cdot250\cdot"
        i0 = nf(s2)
        self.w(s2 + r"(0{,}060)^2=0{,}450\,J", voos={0: [(m6[1], list(range(i0, i0 + nf(s2 + "(0{,}060)") - i0)))]})
        # Gatilho 3 (E1-1.3): A₈ voa da marca
        self.b()
        s3 = r"E_8=\tfrac{1}{2}«K|k»«X|A_8^2»=\tfrac{1}{2}\cdot250\cdot"
        i3 = nf(s3)
        self.w(s3 + r"(0{,}035)^2=0{,}153\,J", voos={0: [(m35[1], list(range(i3, i3 + nf(s3 + "(0{,}035)") - i3)))]})
        # Gatilho 4 (E1-1.4)
        self.b()
        self.w(r"#\Delta E=E_0-E_8=0{,}450-0{,}153=0{,}297\,J\approx0{,}30\,J")
        # Gatilho 5 (E1-1.5)
        self.b()
        self.w(r"dE/dt=-«H|b»«V|v^2»\ \to\ ‹CALOR NO AR E NA MOLA›")
        # Gatilho 6 (E1-1.6)
        self.b()
        self.w(r"✓ E_8/E_0=(3{,}5/6{,}0)^2=0{,}34")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("04_E1-1_energia")
        # o bloco assenta no equilíbrio (E1-2: bancada parada) enquanto o resto da âncora sai
        self._fecha(antes=1.0)
        cur.clear_updaters()
        self.play(ass.animate.set_value(1.0), FadeOut(cur), run_time=0.5, rate_func=smooth)
        self.remove(cur)
        self.fecha_ancora(keep=(ex, cv, m6, m35, lm, eqm), antes=0.0)
        self.ex1, self.cv1 = ex, cv

    # ═══════════════════════════════════════════════════════════════════════
    # E1-2 · OITO CICLOS: QUEM É O FREIO (alvo 05)
    # ═══════════════════════════════════════════════════════════════════════
    def e12(self):
        self.an("E1-2")
        self.col_zera()
        # cursor de releitura: um ponto percorre a curva já traçada (a bancada fica parada no equilíbrio)
        lr = Laco(self, T8, taxa=0.5, pausa=1.0).liga()
        cur = ponto_cursor(e1_x, lr.tau, -6, 2, SX1, SY1, WH, r=0.055, linha=True, h=(2 - 1.15, 2 + 1.25))
        te = np.linspace(0, 8.3 * E1_T, 300)
        env = VGroup(pct(-6 + te * SX1, 2 + 6 * np.exp(-E1_G * te) * SY1, HEAT, w=2.2, op=0.95),
                     pct(-6 + te * SX1, 2 - 6 * np.exp(-E1_G * te) * SY1, HEAT, w=2.2, op=0.95))
        for g in env:
            g._trac = True
        self.cur("E1-2 envoltória", env, 2)
        ch = chave_h(-6, -1, 0.6, VEL, rot_=[("8", WH), ("T", VEL)], size=24, para_baixo=True)
        self.add(cur)
        self.titulo("EXERCÍCIO 1 · OITO CICLOS: QUEM É O FREIO", rt=0.7, extra=(FadeIn(cur),))

        # Gatilho 0 (E1-2.1)
        self.b()
        self.w(r"«V|\omega_0»=\sqrt{«K|k»/«M|m»}=\sqrt{250/1{,}35}=13{,}6\,rad/s")
        # Gatilho 1 (E1-2.2): a chave 8T embaixo do eixo
        self.b()
        self.w(r"«V|T»=2\pi/«V|\omega_0»=0{,}462\,s\ \to\ 8«V|T»=3{,}69\,s", depois=(*E(ch, ritmo=0.5),))
        # Gatilho 2 (E1-2.p1): a envoltória tracejada nasce encostando nos picos
        self.b()
        self.play(*E(env), run_time=1.6)
        # Gatilho 3 (E1-2.3): 8T voa da chave
        self.b()
        s3 = r"«X|A_8»=«X|A_0»e^{-«H|\gamma»\cdot 8«V|T»}\ \Rightarrow\ «H|\gamma»=\ln(«X|A_0»/«X|A_8»)/("
        i3 = nf(s3)
        self.w(s3 + r"8«V|T»)", voos={0: [(ch[1], list(range(i3, i3 + 2)))]})
        # Gatilho 4 (E1-2.4)
        self.b()
        self.w(r"«H|\gamma»=\ln(6{,}0/3{,}5)/3{,}69=0{,}539/3{,}69=0{,}146\,s^{-1}")
        # Gatilho 5 (E1-2.5)
        self.b()
        self.w(r"«H|b»=2«M|m»«H|\gamma»=2\cdot1{,}35\cdot0{,}146=0{,}394\,kg/s")
        # Gatilho 6 (E1-2.6)
        self.b()
        self.w(r"#Q=«M|m»«V|\omega_0»/«H|b»=1{,}35\cdot13{,}6/0{,}394=46{,}6")
        # Gatilho 7 (E1-2.7)
        self.b()
        self.w(r"✓ «H|\gamma»\ll«V|\omega_0»:\ 0{,}146\ll13{,}6\ \to\ «V|\omega_d»\approx«V|\omega_0»")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("05_E1-2_freio")
        self.ap1._fica = False
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E2 · O RATO (alvo 06)
    # ═══════════════════════════════════════════════════════════════════════
    def e2(self):
        self.an("E2")
        self.col_zera()
        lc = Laco(self, 5.0, taxa=1.0, pausa=1.5)
        pux = ValueTracker(0.0)

        def xcm():
            return 4.0 * pux.get_value() if lc.t0 is None else e2_x(lc.tau())
        ap = Ap(self, lambda: [o_banc(-1.5, -4.0, d=0.25 * xcm(), s=1.0, parede=-7.0, amort=(-2.5, -0.82), liq_op=0.0,
                                      pist_off=0.5, hpar=1.6)])
        r2 = Fm([(r"0{,}3\,\mathrm{kg}", WH)], size=22, caneta=False)
        r2.add_updater(lambda m: m.move_to(P3(-4.0 + 0.25 * xcm(), -1.0)))
        eqm = tracejado((-4.0, -2.1), (-4.0, -1.56), WH, 1.4, 0.7, dash=0.07)
        ex = eixos81(-6, 2, 5.5, 1.3, hneg=1.2, rx="t", ry="«X|x»")
        tk = marcas_eixo(2, [-5, -4, -3, -2, -1], ["1", "2", "3", "4", r"5\,s"], 1.55)
        cv = curva_cursor(e2_x, lc.mono, -6, 2, 1.0, 0.25, X, 5.0, w=3.2, n=900)
        self.cur("E2 x(t)", cv, 0)
        cur = ponto_cursor(e2_x, lc.tau, -6, 2, 1.0, 0.25, X, r=0.06, linha=False)
        leg0 = legenda(-3.4, 3.0, [(GEO, False, r"«G|f_0»=0{,}459\,Hz\ ‹(SEM ATRITO)›")], size=19)
        leg1 = legenda(-3.4, 2.5, [(VEL, False, r"«V|f»=0{,}393\,Hz\ ‹(COM ATRITO)›")], size=19)
        dados = cartao_dados([r"«M|m»=0{,}300\,kg\ \cdot\ «K|k»=2{,}50\,N/m\ \cdot\ «H|b»=0{,}900\,kg/s"])
        self.add(cv)
        self.titulo("EXERCÍCIO 2 · O RATO", rt=0.7,
                    extra=(ap.ver(), *E(ex, tk, eqm, ritmo=0.4), *E(r2, ritmo=0.4), DrawBorderThenFill(dados.box),
                           *E(dados.rot, *dados.ls, ritmo=0.45)))

        # o rato é puxado devagar até 4 cm enquanto a voz apresenta o exercício
        self.ocupa(pux.animate(rate_func=smooth).set_value(1.0), maxrt=6.0)
        # Gatilho 0 (E2.p1): solta o rato de 4 cm; o gráfico nasce
        self.b()
        lc.liga()
        self.add(cur)
        # Gatilho 1 (E2.1)
        self.b()
        self.w(r"«V|\omega_0^2»=«K|k»/«M|m»=2{,}50/0{,}300=8{,}33\,s^{-2}")
        # Gatilho 2 (E2.2)
        self.b()
        self.w(r"«H|\gamma»=«H|b»/2«M|m»=0{,}900/(2\cdot0{,}300)=1{,}50\,s^{-1}", r"\qquad\to\ «H|\gamma^2»=2{,}25\,s^{-2}")
        # Gatilho 3 (E2.3)
        self.b()
        self.w(r"«H|\gamma^2»<«V|\omega_0^2»\ \to\ ‹SUBCRÍTICO›")
        # Gatilho 4 (E2.4): régua de frequência com f₀
        self.b()
        self.w(r"«V|\omega_d»=\sqrt{«V|\omega_0^2»-«H|\gamma^2»}=\sqrt{8{,}33-2{,}25}", r"\qquad=\sqrt{6{,}08}=2{,}47\,rad/s",
               depois=(*E(leg0, ritmo=0.45),))
        # Gatilho 5 (E2.5): marca f
        self.b()
        self.w(r"#«V|f»=«V|\omega_d»/2\pi=2{,}47/6{,}28=0{,}393\,Hz", depois=(*E(leg1, ritmo=0.45),))
        # Gatilho 6 (E2.6): duas sublinhas
        self.b()
        self.w(r"‹CRÍTICO: ›«H|\gamma»=«V|\omega_0»\ \Leftrightarrow\ «H|b_c»=2\sqrt{«K|k»«M|m»}",
               r"#«H|b_c»=2\sqrt{2{,}50\cdot0{,}300}=2\sqrt{0{,}750}=1{,}73\,kg/s")
        # Gatilho 7 (E2.7)
        self.b()
        self.w(r"✓ «V|\omega_d»/«V|\omega_0»=2{,}47/2{,}89=0{,}85\ ;\ \ Q=«M|m»«V|\omega_0»/«H|b»=0{,}96")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("06_E2_rato")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E3-1 · TRÊS VEZES O ATRITO (alvo 07)
    # ═══════════════════════════════════════════════════════════════════════
    def e31(self):
        self.an("E3-1")
        self.col_zera()
        SX, SY = 3.0, 0.36
        UM = 1.85
        ex = eixos81(-6, -1, 5.6, 4.0, rx=r"«V|\omega»", ry="«X|A»")
        w0l = VGroup(tracejado((-3, -1.05), (-3, 2.2), GEO, 1.3, 0.6, dash=0.08),
                     rotm(r"«V|\omega_0»", -3.0, -1.5, size=22, ha="center"))
        cr, c3, c2 = ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0)
        cv1 = curva_w(lambda u: a_adim(u, 5.0), cr.get_value, lambda u: -6 + u * SX, -1, SY, X, 0.01, UM, w=3.4, n=900)
        cv3 = curva_w(lambda u: a_adim(u, 5 / 3), c3.get_value, lambda u: -6 + u * SX, -1, SY, X2, 0.01, UM, w=2.8, n=900)
        cv2 = curva_w(lambda u: a_adim(u, 10.0), c2.get_value, lambda u: -6 + u * SX, -1, SY, X1, 0.01, UM, w=2.8, n=900)
        self.cur("E3-1 b1", cv1, 0)
        self.cur("E3-1 3b1", cv3, 0)
        self.cur("E3-1 b1/2", cv2, 1)
        lb2 = legenda(-2.5, 2.7, [(X1, False, r"«X1|b_1/2»\ ‹(Q = 10)›")], size=21)
        lb1 = legenda(-2.5, 2.25, [(X, False, r"«X|b_1»\ ‹(Q = 5)›")], size=21)
        lb3 = legenda(-2.5, 1.8, [(X2, False, r"«X2|3b_1»\ ‹(Q = 5/3)›")], size=21)
        segs = VGroup()
        for Q in (5.0, 5 / 3, 10.0):
            h = -1 + a_adim(1, Q) * SY / math.sqrt(2)
            dw = SX / Q
            segs.add(VGroup(seg((-3 - dw / 2, h), (-3 + dw / 2, h), VEL, 2.6),
                            seg((-3 - dw / 2, h - 0.06), (-3 - dw / 2, h + 0.06), VEL, 2.0),
                            seg((-3 + dw / 2, h - 0.06), (-3 + dw / 2, h + 0.06), VEL, 2.0)))
        dados = cartao_dados([r"‹MESMO ›«K|k»,\ «M|m»‹ E ›«F|F_{máx}»\ \cdot\ «V|\omega»=\sqrt{«K|k»/«M|m»}\ \cdot\ «H|b_1»\to«X|A_1»"])
        self.add(cv1, cv3, cv2)
        self.titulo("EXERCÍCIO 3 · TRÊS VEZES O ATRITO", rt=0.7, extra=(*E(ex, ritmo=0.4),))
        # o enunciado leva ~17 s antes do 1º gatilho: o cartão de dados e o ω₀ entram escalonados (sem tela parada)
        self.wait(max(0.0, min(2.0, (self.tb() - self.t) * 0.12)))
        self.play(DrawBorderThenFill(dados.box), *E(dados.rot, *dados.ls, ritmo=0.45), run_time=1.0)
        self.wait(max(0.0, (self.tb() - self.t - 1.0) * 0.5))
        self.play(*E(w0l, ritmo=0.4), run_time=0.8)

        # Gatilho 0 (E3-1.p1): triplica o atrito
        self.b()
        rt0 = max(0.6, min(1.6, (self.tb() - self.t - 0.6) / 2))
        self.play(cr.animate.set_value(UM), *E(lb1, ritmo=0.5), run_time=rt0, rate_func=linear)
        vr = varredura(self, lambda u: -6 + u * SX, lambda u: -1 + a_adim(u, 5.0) * SY, 0.55, 1.45, -1, per=10.0)
        self.add(vr)
        self.play(FadeIn(vr), run_time=0.2)
        self.play(c3.animate.set_value(UM), *E(lb3, ritmo=0.5), run_time=rt0, rate_func=linear)
        # Gatilho 1 (E3-1.p2): metade do atrito
        self.b()
        self.play(c2.animate.set_value(UM), *E(lb2, ritmo=0.5), run_time=max(0.6, min(1.6, self.tb() - self.t - 0.4)), rate_func=linear)
        # Gatilho 2 (E3-1.1)
        self.b()
        self.w(r"«X|A»(«V|\omega»)=«F|F_{máx}»/\sqrt{(«K|k»-«M|m»«V|\omega^2»)^2+«H|b^2»«V|\omega^2»}")
        # Gatilho 3 (E3-1.2)
        self.b()
        self.w(r"«V|\omega»=\sqrt{«K|k»/«M|m»}\ \Rightarrow\ «K|k»-«M|m»«V|\omega^2»=0")
        # Gatilho 4 (E3-1.3)
        self.b()
        self.w(r"«X|A»=«F|F_{máx}»/\sqrt{«H|b^2»«V|\omega_0^2»}=«F|F_{máx}»/(«H|b»«V|\omega_0»)\ \Rightarrow\ «X|A»\propto1/«H|b»")
        # Gatilho 5 (E3-1.4)
        self.b()
        self.w(r"#3«H|b_1»:\ «X|A»=«X|A_1»/3\ \ \cdot\ \ «H|b_1»/2:\ «X|A»=2«X|A_1»")
        # Gatilho 6 (E3-1.5): segmentos violeta na meia potência de cada curva
        self.b()
        self.w(r"«V|\Delta\omega»=«H|b»/«M|m»:\ \ ‹×3 E ÷2›", depois=(*[Create(s_) for s_ in segs],))
        # Gatilho 7 (E3-1.6)
        self.b()
        self.w(r"«X|A»(«V|\omega_0»)\cdot«V|\Delta\omega»=(«F|F_{máx}»/«H|b»«V|\omega_0»)\cdot(«H|b»/«M|m»)=«F|F_{máx}»/(«M|m»«V|\omega_0»)")
        # Gatilho 8 (E3-1.7)
        self.b()
        self.w(r"✓ [«F|F_{máx}»/(«M|m»«V|\omega_0»)]=\mathrm{N}/(\mathrm{kg}\cdot\mathrm{s}^{-1})=\mathrm{m/s}=[«X|A»\cdot«V|\Delta\omega»]")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("07_E3-1_tres_vezes")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E3-2 · E LONGE DO PICO? (alvo 08)
    # ═══════════════════════════════════════════════════════════════════════
    def e32(self):
        self.an("E3-2")
        self.col_zera()
        SX, SY = 2.0, 0.35
        ex = eixos81(-6, -1, 4.6, 3.9, rx="«V|u»", ry=r"«X|A»/(«F|F_0»/«K|k»)")
        tk = marcas_eixo(-1, [-5, -4, -2], ["0{,}5", "1", "2"], -1.5)
        cr = ValueTracker(0.0)
        c10 = curva_w(lambda u: a_adim(u, 10.0), cr.get_value, lambda u: -6 + u * SX, -1, SY, X1, 0.01, 2.2, w=3.4, n=1600)
        c33 = curva_w(lambda u: a_adim(u, 10 / 3), cr.get_value, lambda u: -6 + u * SX, -1, SY, X2, 0.01, 2.2, w=2.8, n=1600)
        self.cur("E3-2 Q=10", c10, 1)
        self.cur("E3-2 Q=3,33", c33, 1)
        lq = legenda(-3.2, 2.7, [(X1, False, "Q=10"), (X2, False, r"Q=3{,}33")], size=21)

        def vert(uu, h):
            return seg((-6 + SX * uu, -1), (-6 + SX * uu, -1 + h), VEL, 1.8, 0.85)
        v1, v2, v05 = vert(1, 3.4), vert(2, 0.9), vert(0.5, 0.9)
        r033 = rotm(r"0{,}33", -1.9, -0.45, size=19, ha="center")
        r133 = rotm(r"1{,}33", -4.9, -0.2, size=19, ha="center")
        pr = Ap(self, lambda: [o_predio([[-0.35, -1.0, 0.44, 1.0], [0.15, -1.0, 0.44, 0.7]])])
        lpr = txt("PRÉDIO", 13.4, GEO, up=False).move_to(P3(-0.1, 0.3))
        self.add(c10, c33)
        self.titulo("EXERCÍCIO 3 · E LONGE DO PICO?", rt=0.7, extra=(*E(ex, ritmo=0.4),))
        self.ocupa(*E(tk, ritmo=1.6), maxrt=4.5)

        # Gatilho 0 (E3-2.1)
        self.b()
        self.w(r"«X|A»/(«F|F_0»/«K|k»)=1/\sqrt{(1-«V|u^2»)^2+(«V|u»/Q)^2},\ \ «V|u»=«V|\omega»/«V|\omega_0»")
        # Gatilho 1 (E3-2.p1): as duas curvas nascem juntas da esquerda para a direita
        self.b()
        self.play(cr.animate.set_value(2.2), *E(lq, ritmo=0.5), run_time=2.6, rate_func=linear)
        vr = varredura(self, lambda u: -6 + u * SX, lambda u: -1 + a_adim(u, 10.0) * SY, 0.4, 2.1, -1, per=14.0)
        self.add(vr)
        self.play(FadeIn(vr), run_time=0.4)
        # Gatilho 2 (E3-2.2): vertical em u = 1
        self.b()
        self.w(r"«V|u»=1:\ «X|A»/(«F|F_0»/«K|k»)=Q\ \to\ ‹10 CONTRA 3,33›", extra=(Create(v1),))
        # Gatilho 3 (E3-2.3): vertical em u = 2 e a leitura
        self.b()
        self.w(r"«V|u»=2:\ \ 1/\sqrt{9+0{,}04}=0{,}333", r"\qquad\quad\ 1/\sqrt{9+0{,}36}=0{,}327",
               extra=(Create(v2),), depois=(*E(r033, ritmo=0.5),))
        # Gatilho 4 (E3-2.4): vertical em u = ½ e a leitura
        self.b()
        self.w(r"‹DIFERENÇA: 1,7 %   (EM ›«V|u»=\tfrac{1}{2}‹: A MESMA, 1,7 %)›", extra=(Create(v05),),
               depois=(*E(r133, ritmo=0.5),))
        # Gatilho 5 (E3-2.5)
        self.b()
        self.w(r"‹PERTO DO PICO MANDA O ATRITO;›", r"‹LONGE, A MOLA OU A MASSA›")
        # Gatilho 6 (E3-2.6): o prédio
        self.b()
        self.play(pr.ver(), *E(lpr, ritmo=0.5), run_time=0.7)
        self.w(r"✓ ‹PRÉDIO: ›«V|\omega_0»‹ LONGE DO TERREMOTO›", r"~‹E AMORTECIMENTO GRANDE›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("08_E3-2_longe")
