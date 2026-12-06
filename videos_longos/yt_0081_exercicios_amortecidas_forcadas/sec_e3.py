"""yt_0081 · PE3 = E7-1 o cubo: onde ele para · E7-2 o movimento · E8-1 atrito seco: meio período ·
E8-2 a escada até parar · E9-1 a mão que sacode · E9-2 a força na mão (alvos 15–20)."""
from u81 import *  # noqa: F401,F403

ZEQ_Y = -1.0          # centro do cubo no equilíbrio (z_eq)
E8_X0, E8_SC = -4.0, 4.5      # equilíbrio do bloco e escala (u por m) do atrito seco
E8_SXT = 1 / E8_TH            # painel do E8: 1 u por meio período (π/10 s)
E8_TAXA = 0.25                # câmera lenta ×0,25 (meio período de 0,31 s)
E9_SXT = 1.35
HY9 = 2.0                     # mão 0,2 u abaixo do alvo: com a mão a 0,5 u de curso o punho não invade o cabeçalho


class PE3(Base):
    ANTES = "EXERCÍCIO 6 · A GOTINHA: O PESO ENTRA"

    def corpo(self):
        self.e71()
        self.e72()
        self.e81()
        self.e82()
        self.e91()
        self.e92()
        self.encerra(rt=0.4)

    # ═══════════════════════════════════════════════════════════════════════
    # E7-1 · O CUBO NO FLUIDO VISCOSO: ONDE ELE PARA (alvo 15)
    # ═══════════════════════════════════════════════════════════════════════
    def e71(self):
        self.an("E7-1")
        self.col_zera()
        self.u7 = ValueTracker(0.0)
        self.cx7 = ValueTracker(-3.0)
        ap = Ap(self, lambda: [o_recip(-1.0 - self.u7.get_value(), cx=self.cx7.get_value())])
        ap._fica = True
        self.ap7 = ap
        CX = -3.0
        eixz = VGroup(seg((-6.7, 3.0), (-6.7, -1.8), GEO, 1.8), seta_cor(-6.7, -1.75, 0, -0.22, GEO, w=1.8, ponta=0.15, larg=0.12),
                      rotm("«X|z»", -6.5, -2.05, size=22), seg((-6.8, 3.0), (-6.6, 3.0), GEO, 1.8))
        chL = chave_v(-5.5, 2.2, 3.0, GEO, w=2.0)
        chD = chave_v(-5.5, -0.5, 2.2, X, w=2.2)
        lL = rotm("«G|L_0»", -5.8, 2.6, size=22, ha="right")
        lD = rotm(r"«X|\Delta»", -5.8, 0.85, size=24, ha="right")
        smg = seta_cor(CX - 0.3, -1.0, 0, -0.95, FC)
        sfe = seta_cor(CX + 0.1, -1.0, 0, 0.2, FC, ponta=0.13, larg=0.12)
        sfm = seta_cor(CX + 0.3, -1.0, 0, 0.85, FC)
        lmg = rotm(r"«M|m»«A|g»", CX - 0.45, -1.55, size=20, ha="right")
        lfe = rotm(r"«F|F_E»", CX + 0.65, -0.85, size=20, ha="left")
        lfm = rotm(r"«F|F_{mola}»", CX + 0.65, -0.3, size=20, ha="left")
        self.setas7 = (smg, sfe, sfm, lmg, lfe, lfm)
        dados = cartao_dados([r"«G|\ell»=10\,cm\ \cdot\ «M|\rho_c»=8\,g/cm^3\ \cdot\ «K|k»=40\,N/m\ \cdot\ «G|L_0»=0{,}5\,m",
                              r"«M|\rho_f»=1{,}25\,g/cm^3\cdot«H|b»=2\,\mathrm{N\cdot s/m}\cdot‹1 cm ABAIXO, DO REPOUSO›"])
        self.dados7 = dados
        self.titulo("EXERCÍCIO 7 · O CUBO NO FLUIDO VISCOSO: ONDE ELE PARA", rt=0.7,
                    extra=(ap.ver(), DrawBorderThenFill(dados.box), *E(dados.rot, ritmo=0.45)))
        self.ocupa(*E(eixz, chL, chD, lL, lD, ritmo=1.0), maxrt=4.5)

        # Gatilho 0 (E7-1.p1): o cubo pendurado; as três setas crescem do centro do cubo
        self.b()
        for s_, l_ in ((smg, lmg), (sfm, lfm), (sfe, lfe)):
            self.play(GrowArrow_(s_), *E(l_, ritmo=0.6), run_time=1.6)
            self.wait(0.5)
        # os dados do enunciado são escritos no cartão enquanto a voz os lê
        for l_ in dados.ls:
            tot = caneta(l_.copy()).tot
            self.pena(pend_txt(l_), ritmo=min(3.0, max(0.5, (self.tb() - self.t - 0.6) / (2 * tot))))
        # Gatilho 1 (E7-1.1)
        self.b()
        self.w(r"«M|m»=«M|\rho_c»«G|\ell^3»=8000\cdot(0{,}10)^3=8{,}0\,kg")
        # Gatilho 2 (E7-1.2)
        self.b()
        self.w(r"«M|m»«A|g»=8{,}0\cdot9{,}8=78{,}4\,N")
        # Gatilho 3 (E7-1.3)
        self.b()
        self.w(r"«F|F_E»=«M|\rho_f»«G|\ell^3»«A|g»=1250\cdot(0{,}10)^3\cdot9{,}8=12{,}25\,N")
        # Gatilho 4 (E7-1.4): k Δ = mg − F_E antes da divisão
        self.b()
        self.w(r"«K|k»«X|\Delta»=«M|m»«A|g»-«F|F_E»\ \Rightarrow\ «X|\Delta»=(78{,}4-12{,}25)/40", r"\qquad=66{,}15/40=1{,}654\,m")
        # Gatilho 5 (E7-1.5)
        self.b()
        self.w(r"#«X|z_{eq}»=«G|L_0»+«X|\Delta»=0{,}5+1{,}654=2{,}15\,m")
        # Gatilho 6 (E7-1.6)
        self.b()
        self.w(r"✓ ‹CUBO TODO SUBMERSO: EMPUXO CONSTANTE,›", r"~‹SÓ MUDA O EQUILÍBRIO›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("15_E7-1_cubo_equilibrio")
        self.fecha_ancora(keep=(dados, smg, sfe, sfm), antes=0.45)
        self.eixz7 = eixz

    # ═══════════════════════════════════════════════════════════════════════
    # E7-2 · O CUBO NO FLUIDO VISCOSO: O MOVIMENTO (alvo 16)
    # ═══════════════════════════════════════════════════════════════════════
    def e72(self):
        self.an("E7-2")
        self.col_zera()
        smg, sfe, sfm = self.setas7[:3]
        CX = -2.0
        lc = Laco(self, 30.0, taxa=1.0, pausa=1.5)
        U_SC = 12.0           # u de tela por m (1 cm → 0,12 u; exagero ×10)

        def uu():
            return e7_u(lc.tau()) if lc.t0 is not None else 0.0

        def vv():
            if lc.t0 is None:
                return 0.0
            t = lc.tau()
            h = 1e-3
            return (e7_u(t + h) - e7_u(t - h)) / (2 * h) if t < 30 else 0.0

        def yc():
            return ZEQ_Y - self.u7.get_value()
        lmg = rotm(r"«M|m»«A|g»", CX - 0.45, -1.55, size=20, ha="right")
        lfe = rotm(r"«F|F_E»", CX + 0.65, -0.85, size=20, ha="left")
        lfm = rotm(r"«F|F_{mola}»", CX + 0.65, -0.3, size=20, ha="left")
        sat = seta_cor(CX + 0.3, -1.5, 0, -0.4, HEAT, ponta=0.15, larg=0.13)
        lat = rotm(r"-«H|b»«X|\dot{z}»", CX + 0.65, -1.85, size=20, ha="left")
        zeq = VGroup(tracejado((-3.9, ZEQ_Y), (-0.1, ZEQ_Y), GEO, 1.4, 0.8, dash=0.1), rotm("«X|z_{eq}»", -3.85, ZEQ_Y + 0.25, size=19, ha="left"))
        fant = DashedVMobject(Square(1.0).move_to(P3(CX, ZEQ_Y)), num_dashes=32).set_stroke(MAS, 1.6, 0.55)
        sku = SetaViva(lambda: ((CX - 0.3, yc()), (CX - 0.3, yc() + 0.6 * uu() / 0.01)) if lc.t0 is not None else None, FC, w=3.2)
        sbu = SetaViva(lambda: ((CX + 0.3, yc()), (CX + 0.3, yc() + 0.6 * vv() / 0.0223)) if lc.t0 is not None else None, HEAT, w=3.2)
        lku = rotm(r"-«K|k»«X|u»", 0, 0, size=20, ha="right")
        lbu = rotm(r"-«H|b»«X|\dot{u}»", 0, 0, size=20)
        lku.add_updater(lambda m: m.move_to(P3(CX - 0.65 - m.width / 2, yc() + 0.5)))
        lbu.add_updater(lambda m: m.move_to(P3(CX + 0.65 + m.width / 2, yc() - 0.65)))
        sel = selo_padrao("DESLOCAMENTO EXAGERADO ×10", x=-5.7, cor=AMB)
        ex = eixos81(-7, 1, 2.4, 1.6, hneg=1.5, rx="t", ry="«X|u»")
        tk = marcas_eixo(1, [-4.8], [r"30\,s"], 0.4)
        SXu, SYu = 2.2 / 30, 130.0
        cv = curva_cursor(e7_u, lc.mono, -7, 1, SXu, SYu, X, 30.0, w=2.6, n=2400)
        self.cur("E7-2 u(t)", cv, 4)
        t_ = np.linspace(0, 30, 300)
        env = VGroup(pct(-7 + t_ * SXu, 1 + 1.3 * np.exp(-E7_G * t_), HEAT, w=2.0, op=0.95),
                     pct(-7 + t_ * SXu, 1 - 1.3 * np.exp(-E7_G * t_), HEAT, w=2.0, op=0.95))
        self.cur("E7-2 envoltória", env, 4)
        self.persiste(self.dados7, smg, sfe, sfm)
        self.titulo("EXERCÍCIO 7 · O CUBO NO FLUIDO VISCOSO: O MOVIMENTO", rt=0.6,
                    extra=(self.cx7.animate.set_value(CX), *[m.animate.shift(RIGHT) for m in (smg, sfe, sfm)]))

        # Gatilho 0 (E7-2.1): as quatro forças acendem com os termos (o atrito só existe com o cubo andando)
        self.b()
        self.w(r"«M|m»«X|\ddot{z}»=«M|m»«A|g»-«F|F_E»-«K|k»(«X|z»-«G|L_0»)-«H|b»«X|\dot{z}»",
               extra=(*E(lmg, lfe, lfm, ritmo=0.6), GrowArrow_(sat), *E(lat, ritmo=0.6)))
        # Gatilho 1 (E7-2.2): u = z − z_eq; o equilíbrio cancela (glyph map) e ficam só −k u e −b u̇
        self.b()
        A_ = self.col.itens[-1][0][0]
        sB = r"«X|u»=«X|z»-«X|z_{eq}»\ \Rightarrow\ "
        nB = nf(sB)
        B = poe(Fc(sB + r"«M|m»«X|\ddot{u}»+«H|b»«X|\dot{u}»+«K|k»«X|u»=0"), LIN[1])
        a_m, a_mg = nf(r"«M|m»«X|\ddot{z}»"), nf(r"«M|m»«X|\ddot{z}»=")
        a_k = nf(r"«M|m»«X|\ddot{z}»=«M|m»«A|g»-«F|F_E»-")
        a_b = nf(r"«M|m»«X|\ddot{z}»=«M|m»«A|g»-«F|F_E»-«K|k»(«X|z»-«G|L_0»)-")
        nA = len(A_[0])
        b_m = nB
        b_b = nf(sB + r"«M|m»«X|\ddot{u}»+")
        b_k = nf(sB + r"«M|m»«X|\ddot{u}»+«H|b»«X|\dot{u}»+")
        pares = [(list(range(0, a_m)), list(range(b_m, b_m + a_m))),
                 (list(range(a_b, nA)), list(range(b_b, b_b + (nA - a_b)))),
                 ([a_k], [b_k]),
                 (list(range(a_k + 1, a_b - 1)), [b_k + 1])]
        self.play(*[FadeOut(m) for m in (smg, sfe, sfm, sat, lmg, lfe, lfm, lat)], *E(zeq, ritmo=0.5), run_time=0.6)
        self.remove(smg, sfe, sfm, sat, lmg, lfe, lfm, lat)
        self.gm("E7-2.2", A_, B, pares, rt=1.3, copia=True)
        self.col.registra(B)
        self.add(sku, sbu)
        # Gatilho 2 (E7-2.3)
        self.b()
        self.w(r"«H|\gamma»=«H|b»/2«M|m»=2/16=0{,}125\,s^{-1}", r"\qquad«V|\omega_0^2»=«K|k»/«M|m»=40/8{,}0=5\,s^{-2}")
        # Gatilho 3 (E7-2.4)
        self.b()
        self.w(r"«V|\omega_d»=\sqrt{5-0{,}0156}=\sqrt{4{,}984}=2{,}23\,rad/s")
        # Gatilho 4 (E7-2.5 + p1): o cubo desce 1 cm (×10) e é solto; o cartão se recolhe e o painel u(t) nasce
        self.b()
        dd = self.dados7
        self.play(FadeOut(dd), Create(fant), *E(sel, ritmo=0.5), run_time=0.5)
        self.remove(dd)
        self.play(self.u7.animate.set_value(U_SC * 0.01), *E(ex, tk, ritmo=0.4), *E(lku, lbu, ritmo=0.5), run_time=0.8, rate_func=smooth)
        self.add(cv)
        lc.liga()
        self.u7.add_updater(lambda m: m.set_value(U_SC * uu()))
        self.add(self.u7)
        self.w(r"«X|u»=e^{-«H|\gamma» t}(«X|C_1»\cos«V|\omega_d»t+«X|C_2»\,\mathrm{sen}\,«V|\omega_d»t)", r"\qquad«X|u»(0)=«X|C_1»=0{,}01\,m",
               depois=(*E(env, ritmo=0.5),))
        # Gatilho 5 (E7-2.6)
        self.b()
        self.w(r"«X|\dot{u}»(0)=-«H|\gamma»«X|C_1»+«V|\omega_d»«X|C_2»=0", r"\qquad\Rightarrow\ «X|C_2»=«H|\gamma»«X|C_1»/«V|\omega_d»=0{,}056\cdot0{,}01\,m")
        # Gatilho 6 (E7-2.7)
        self.b()
        self.w(r"#«X|z»=2{,}15+0{,}01\,e^{-0{,}125t}[\cos2{,}23t+0{,}056\,\mathrm{sen}\,2{,}23t]")
        # Gatilho 7 (E7-2.8)
        self.b()
        self.w(r"✓ Q=«M|m»«V|\omega_0»/«H|b»=8{,}0\cdot\sqrt{5}/2=8{,}9", r"~‹METADE EM ›\ln2/«H|\gamma»=5{,}5\,s")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("16_E7-2_cubo_movimento")
        self.ap7._fica = False
        self.u7.clear_updaters()
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E8 · ATRITO SECO
    # ═══════════════════════════════════════════════════════════════════════
    def _esquema8(self, lc, vivo=True):
        pux = self.pux8 = ValueTracker(1.0)

        def xm():
            return e8_x(lc.tau()) if lc.t0 is not None else 0.245 * pux.get_value()

        def vm():
            return e8_v(lc.tau()) if lc.t0 is not None else 0.0

        def bx():
            return E8_X0 + E8_SC * xm()
        ap = Ap(self, lambda: [o_banc(-1.5, E8_X0, d=E8_SC * xm(), s=1.0, parede=-7.0, xfim=-1.0, hach=True, hpar=1.6)])
        lm = Fm([("m", MAS)], size=30, caneta=False)
        lm.add_updater(lambda m: m.move_to(P3(bx(), -1.0)))
        eqm = tracejado((E8_X0, -2.1), (E8_X0, -1.56), WH, 1.4, 0.7, dash=0.07)
        cen = tracejado((E8_X0 + E8_SC * E8_D, -2.1), (E8_X0 + E8_SC * E8_D, -1.56), GEO, 1.6, 0.9, dash=0.06)

        def up_cen(m):
            c = e8_centro(lc.tau()) if lc.t0 is not None else E8_D
            m.move_to(P3(E8_X0 + E8_SC * c, m.get_center()[1]))
        cen.add_updater(up_cen)
        LK, LF = 0.7 / 0.245, 0.45
        skx = SetaViva(lambda: ((bx(), -0.3), (bx() - LK * xm(), -0.3)) if abs(xm()) > 1e-3 else None, FC, w=3.2)
        sf = SetaViva(lambda: ((bx(), 0.1), (bx() - LF * np.sign(vm()), 0.1)) if abs(vm()) > 1e-3 else None,
                      HEAT, w=3.2, ponta=0.14, larg=0.12)
        lkx = rotm(r"-«K|k»«X|x»", 0, 0, size=19)
        lf = rotm(r"«H|f»", 0, 0, size=21)

        def up_lkx(m):
            x1 = bx() - LK * xm()
            s_ = 1 if x1 >= bx() else -1
            m.move_to(P3(x1 + s_ * (0.15 + m.width / 2), -0.3)).set_opacity(1 if abs(xm()) > 0.004 else 0)

        def up_lf(m):
            s_ = -np.sign(vm()) if abs(vm()) > 1e-3 else 1
            m.move_to(P3(bx() + s_ * (LF + 0.18 + m.width / 2), 0.1)).set_opacity(1 if abs(vm()) > 1e-3 else 0)
        lkx.add_updater(up_lkx)
        lf.add_updater(up_lf)
        for m in (lkx, lf):
            m._esc = True
        return ap, lm, eqm, cen, skx, sf, lkx, lf

    def _painel8(self, lc, tmax):
        ex = eixos81(-6, 2, 5.5, 1.3, hneg=1.2, rx="t", ry="«X|x»")
        tk = marcas_eixo(2, [-5, -4, -3, -2, -1], [r"«V|T»/2", "«V|T»", r"3«V|T»/2", r"2«V|T»", r"5«V|T»/2"], 0.55)
        cv = curva_cursor(e8_x, lc.mono, -6, 2, E8_SXT, E8_SC, X, tmax, w=3.0, n=1600)
        return ex, tk, cv

    def e81(self):
        self.an("E8-1")
        self.col_zera()
        lc = Laco(self, E8_TH, taxa=E8_TAXA, pausa=1.4)
        ap, lm, eqm, cen, skx, sf, lkx, lf = self._esquema8(lc)
        ex, tk, cv = self._painel8(lc, E8_TH)
        self.cur("E8-1 x(t)", cv, 0)
        cl = tracejado((-6, 2 + E8_SC * E8_D), (-5, 2 + E8_SC * E8_D), GEO, 1.4, 0.8, dash=0.09)
        sel = selo_padrao("CÂMERA LENTA ×0,25")
        dados = cartao_dados([r"«M|m»=1\,kg\ \cdot\ «K|k»=100\,N/m\ \cdot\ \mu=0{,}25\ ‹(ESTÁTICO E CINÉTICO)›",
                              r"«X|x_0»=24{,}5\,cm\ \cdot\ ‹DO REPOUSO›"])
        self.add(cv, skx, sf, lkx, lf)
        self.pux8.set_value(0.0)
        self.titulo("EXERCÍCIO 8 · ATRITO SECO: O PRIMEIRO MEIO PERÍODO", rt=0.7,
                    extra=(ap.ver(), *E(lm, eqm, sel, ritmo=0.4), DrawBorderThenFill(dados.box), *E(dados.rot, *dados.ls, ritmo=0.45)))
        self.ocupa(*E(ex, tk, ritmo=1.0), maxrt=4.0)
        # o bloco é puxado devagar até 24,5 cm enquanto a voz lê o enunciado
        self.ocupa(self.pux8.animate(rate_func=smooth).set_value(1.0), maxrt=7.0)

        # Gatilho 0 (E8-1.p1): solta do repouso; o bloco anda o primeiro meio período e para em −19,6 cm
        self.b()
        lc.liga()
        self.add(cen)
        self.play(Create(cen), Create(cl), run_time=0.5)
        # Gatilho 1 (E8-1.1)
        self.b()
        self.w(r"«H|f»=\mu«M|m»«A|g»=0{,}25\cdot1\cdot9{,}8=2{,}45\,N", r"~‹(SEMPRE CONTRA A VELOCIDADE)›")
        # Gatilho 2 (E8-1.2): −k x + f = −k(x − d) — o f vira o d
        self.b()
        s2 = r"\qquad=-«K|k»(«X|x»-"

        def voo_fd(out):
            a = out[0]
            fs = [g for g in glifos(a) if g.get_fill_color().to_hex().upper() == HEAT.upper()]
            return [(VGroup(fs[-1]), [nf(s2)])]
        self.w(r"‹INDO PARA A ESQUERDA: ›«M|m»«X|\ddot{x}»=-«K|k»«X|x»+«H|f»", s2 + r"«G|d»),\ \ «G|d»=«H|f»/«K|k»", voos={1: voo_fd})
        # Gatilho 3 (E8-1.3)
        self.b()
        self.w(r"«G|d»=2{,}45/100=0{,}0245\,m=2{,}45\,cm")
        # Gatilho 4 (E8-1.4)
        self.b()
        self.w(r"‹MHS EM TORNO DE ›«X|x»=+«G|d»", r"\qquad«V|\omega_0»=\sqrt{«K|k»/«M|m»}=\sqrt{100}=10\,rad/s")
        # Gatilho 5 (E8-1.5)
        self.b()
        self.w(r"‹AMPLITUDE: ›24{,}5-2{,}45=22{,}05\,cm", r"\qquad\to\ ‹PARA EM ›2{,}45-22{,}05=-19{,}6\,cm")
        # Gatilho 6 (E8-1.6)
        self.b()
        self.w(r"‹EM MEIO PERÍODO: ›\pi/«V|\omega_0»=0{,}314\,s")
        # Gatilho 7 (E8-1.7)
        self.b()
        self.w(r"✓ ‹PERDEU ›2«G|d»=4{,}9\,cm‹ EM MEIO PERÍODO›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("17_E8-1_meio_periodo")
        self.fecha_ancora(keep=(ex, tk), antes=0.45)
        self.ex8, self.tk8 = ex, tk

    def e82(self):
        self.an("E8-2")
        self.col_zera()
        lc = Laco(self, E8_TSTOP + 0.03, taxa=E8_TAXA, pausa=1.4)
        ap, lm, eqm, cen, skx, sf, lkx, lf = self._esquema8(lc)
        cv = curva_cursor(e8_x, lc.mono, -6, 2, E8_SXT, E8_SC, X, 1.6, w=3.0, n=2400)
        self.cur("E8-2 x(t)", cv, 1)
        cl = VMobject().set_stroke(GEO, 1.4, 0.8)

        def up_cl(m):
            c = e8_centro(lc.tau()) if lc.t0 is not None else E8_D
            n = min(4, int(max(0.0, lc.tau()) // E8_TH)) if lc.t0 is not None else 0
            xa, xb = -6 + n * E8_TH * E8_SXT, -6 + min(E8_TSTOP, (n + 1) * E8_TH) * E8_SXT
            m.become(DashedLine(P3(xa, 2 + E8_SC * c), P3(xb, 2 + E8_SC * c), dash_length=0.09, dashed_ratio=0.5).set_stroke(GEO, 1.4, 0.8))
        cl.add_updater(up_cl)
        tt = np.linspace(0, 1.6, 300)
        ret = VGroup(pct(-6 + tt * E8_SXT, 2 + np.clip(0.245 - 0.049 * tt / E8_TH, 0, None) * E8_SC, HEAT, w=2.0, op=0.95),
                     pct(-6 + tt * E8_SXT, 2 - np.clip(0.245 - 0.049 * tt / E8_TH, 0, None) * E8_SC, HEAT, w=2.0, op=0.95))
        visc = curva_x(e8_visc, 0, 1.5708, -6, 2, E8_SXT, E8_SC, X1, w=2.0, op=0.85, n=900)
        self.cur("E8-2 retas", ret, 1)
        self.cur("E8-2 exponencial", visc, 5)
        lret = legenda(-3.1, 0.1, [(HEAT, True, r"‹RETA (ATRITO SECO)›")], size=16)
        lexp = legenda(-3.1, -0.35, [(X1, False, r"‹EXPONENCIAL (VISCOSO)›")], size=16)
        sel = selo_padrao("CÂMERA LENTA ×0,25")
        self.persiste(self.ex8, self.tk8)
        self.add(cv, cl)
        self.titulo("EXERCÍCIO 8 · ATRITO SECO: A ESCADA ATÉ PARAR", rt=0.45, extra=(ap.ver(), *E(lm, eqm, sel, ritmo=0.4)))
        self.add(cen)

        # Gatilho 0 (E8-2.1)
        self.b()
        self.w(r"‹VOLTANDO: CENTRO EM ›-«G|d»‹;›", r"~‹CADA MEIO PERÍODO TIRA 4,9 cm›")
        # Gatilho 1 (E8-2.2 + p1): o bloco completa os meios períodos e para em 0; as duas retas da envoltória
        self.b()
        lc.liga()
        self.w(r"24{,}5\to19{,}6\to14{,}7\to9{,}8\to4{,}9\to0\ \ ‹(EXTREMOS)›", depois=(*E(ret, ritmo=0.5), *E(lret, ritmo=0.5)))
        # Gatilho 2 (E8-2.3)
        self.b()
        self.w(r"‹EM 4,9 cm: ›«K|k»«X|x»=100\cdot0{,}049=4{,}9\,N", r"\qquad4{,}9\,N>2{,}45\,N\ \to\ ‹AINDA ANDA›")
        # Gatilho 3 (E8-2.4)
        self.b()
        self.w(r"‹EM 0: ›«K|k»«X|x»=0\leq\mu«M|m»«A|g»\ \to\ ‹PARA DE VEZ›")
        # Gatilho 4 (E8-2.5)
        self.b()
        self.w(r"#t=5\cdot\pi/«V|\omega_0»=5\cdot0{,}314=1{,}57\,s")
        # Gatilho 5 (E8-2.6): ⚠ reta × exponencial
        self.b()
        self.w(r"⚠ ‹SECO: CAI EM LINHA RETA E PARA;›", r"~‹VISCOSO: CAI EM EXPONENCIAL E NUNCA PARA›",
               extra=(Create(visc, rate_func=linear),), depois=(*E(lexp, ritmo=0.5),))
        # Gatilho 6 (E8-2.7)
        self.b()
        self.w(r"✓ 24{,}5=5\cdot4{,}9‹:›", r"~‹O ÚLTIMO MEIO PERÍODO TERMINA NO CENTRO›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("18_E8-2_escada")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E9 · A MÃO QUE SACODE A MOLA
    # ═══════════════════════════════════════════════════════════════════════
    def e91(self):
        self.an("E9-1")
        self.col_zera()
        self.rel9 = Rel(self, taxa=1.0)
        rl = self.rel9
        ligado = {"on": False}
        self.lig9 = ligado

        def tt():
            return rl() if ligado["on"] else 0.0

        def hy():
            return 2.0 - 15 * e9_zA(tt())

        def my():
            return -1.0 - 15 * e9_z(tt())
        self.hy9, self.my9, self.tt9 = hy, my, tt
        ap = Ap(self, lambda: [o_mao(hy(), my())])
        ap._fica = True
        self.ap9 = ap
        lm = Fm([("m", MAS)], size=30, caneta=False)
        lm.add_updater(lambda m: m.move_to(P3(-6.0, my())))
        szA = SetaViva(lambda: ((-6.9, 2.0), (-6.9, hy())) if abs(hy() - 2.0) > 0.04 else None, X1, w=2.8, ponta=0.14, larg=0.12)
        lzA = rotm(r"«X1|z_A»", -7.3, 1.75, size=20, ha="center")
        self.esq9 = (lm, szA, lzA)
        ex = eixos81(-4, 1, 3.4, 1.6, hneg=1.6, rx="t", ry="«X|z»")
        inicio = {"t": None}
        cA = janela(lambda t: e9_zA(t), tt, -4, 1, 3.4, E9_SXT, 15.0, X1, w=2.0, op=0.9, n=700, ini=lambda: inicio["t"] or 0.0)
        cz = janela(lambda t: e9_z(t), tt, -4, 1, 3.4, E9_SXT, 15.0, X, w=3.0, op=1.0, n=700, ini=lambda: inicio["t"] or 0.0)
        self.cur("E9-1 z_A", cA, 0)
        self.cur("E9-1 z", cz, 0)
        leg9 = legenda(-3.4, 3.15, [(X1, False, r"«X1|z_A»\ ‹(MÃO)›")], size=19)
        leg9b = legenda(-3.4, 2.7, [(X, False, r"«X|z»\ ‹(BLOCO)›")], size=19)
        dados = cartao_dados([r"«K|k»=80\,N/m\ \cdot\ «M|m»=0{,}5\,kg\ \cdot\ «X|A»=5\,cm\ \cdot\ ‹PERÍODO 1 s›",
                              r"‹PARTE DO EQUILÍBRIO EM REPOUSO · SEM ATRITO›"])
        self.dados9 = dados
        self.add(szA)
        self.titulo("EXERCÍCIO 9 · A MÃO QUE SACODE A MOLA", rt=0.7,
                    extra=(ap.ver(), *E(lm, ex, ritmo=0.4), DrawBorderThenFill(dados.box), *E(dados.rot, *dados.ls, ritmo=0.45)))

        # Gatilho 0 (E9-1.p1): a mão começa a subir e descer; as curvas nascem
        self.b()
        rl.liga()
        ligado["on"] = True
        inicio["t"] = 0.0
        self.add(cA, cz)
        self.play(*E(lzA, ritmo=0.5), run_time=0.5)
        self.wait(2.6)
        self.play(*E(leg9, leg9b, ritmo=0.5), run_time=0.6)
        # Gatilho 1 (E9-1.1)
        self.b()
        self.w(r"«X1|z_A»=«X|A»\,\mathrm{sen}\,«V|\omega»t,\ \ «V|\omega»=2\pi/(1\,s)=6{,}28\,rad/s")
        # Gatilho 2 (E9-1.2): três sublinhas
        self.b()
        self.w(r"«M|m»«X|\ddot{z}»=-«K|k»(«X|z»-«X1|z_A»)", r"\qquad\Rightarrow\ «X|\ddot{z}»+«V|\omega_0^2»«X|z»=«V|\omega_0^2»«X|A»\,\mathrm{sen}\,«V|\omega»t",
               r"\qquad«V|\omega_0^2»=«K|k»/«M|m»=160\,s^{-2}")
        # Gatilho 3 (E9-1.3)
        self.b()
        self.w(r"«X|z_p»=«X|a»\,\mathrm{sen}\,«V|\omega»t\ \Rightarrow\ -«V|\omega^2»«X|a»+«V|\omega_0^2»«X|a»=«V|\omega_0^2»«X|A»")
        # Gatilho 4 (E9-1.4)
        self.b()
        self.w(r"«X|a»=«V|\omega_0^2»«X|A»/(«V|\omega_0^2»-«V|\omega^2»)", r"\qquad=160\cdot0{,}05/(160-39{,}5)=8/120{,}5=0{,}0664\,m")
        # Gatilho 5 (E9-1.5)
        self.b()
        self.w(r"«X|z»=«X|a»\,\mathrm{sen}\,«V|\omega»t+«X|C»\,\mathrm{sen}\,«V|\omega_0»t+«X|D»\cos«V|\omega_0»t", r"\qquad«X|z»(0)=«X|D»=0")
        # Gatilho 6 (E9-1.6)
        self.b()
        self.w(r"«X|\dot{z}»(0)=«X|a»«V|\omega»+«X|C»«V|\omega_0»=0\ \Rightarrow\ «X|C»=-«X|a»«V|\omega»/«V|\omega_0»=-0{,}497«X|a»")
        # Gatilho 7 (E9-1.7)
        self.b()
        self.w(r"#«X|z»=0{,}0664[\mathrm{sen}\,6{,}28t-0{,}497\,\mathrm{sen}\,12{,}6t]\ \ (\mathrm{m})")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("19_E9-1_mao")
        self.fecha_ancora(keep=(lm, szA, lzA, dados), antes=0.45)

    def e92(self):
        self.an("E9-2")
        self.col_zera()
        tt, hy = self.tt9, self.hy9
        ex = eixos81(-4, -1, 3.4, 4.1, rx="t", ry="«F|F»")
        yb = -1 + 4.9 * 0.35
        base = VGroup(tracejado((-4, yb), (-0.7, yb), FC, 1.6, 0.75, dash=0.1), rotm(r"«M|m»«A|g»", -0.3, yb, size=19, ha="left"))
        inicio = {"t": None}
        cF = janela(lambda t: e9_F(t), tt, -4, -1, 3.4, E9_SXT, 0.35, FC, w=3.0, n=700, ini=lambda: inicio["t"] if inicio["t"] is not None else 1e9)
        self.cur("E9-2 F(t)", cF, 3)
        FS = 0.163
        sF = SetaViva(lambda: ((-5.4, hy() + 0.1), (-5.4, hy() + 0.1 - FS * e9_F(tt()))), FC, w=3.4)
        lF = rotm("«F|F»", 0, 0, size=21)
        lF.add_updater(lambda m: m.move_to(P3(-5.0, hy() + 0.1 - FS * e9_F(tt()) * 0.5)))
        self.persiste(*self.esq9, self.dados9)
        self.add(cF)
        self.titulo("EXERCÍCIO 9 · A FORÇA NA MÃO, E O QUE O ATRITO FARIA", rt=0.45)

        # Gatilho 0 (E9-2.1 + p1): a seta F na mão pulsa com F(t) e o gráfico nasce
        self.b()
        self.add(sF)
        self.w(r"«F|F»=‹(TRAÇÃO NA PONTA A)›=«M|m»«A|g»+«K|k»(«X|z»-«X1|z_A»)",
               extra=(*E(ex, ritmo=0.4), *E(base, ritmo=0.45), GrowArrow_(sF), *E(lF, ritmo=0.5)))
        # Gatilho 1 (E9-2.2)
        self.b()
        self.w(r"«X|z»-«X1|z_A»=(«X|a»-«X|A»)\,\mathrm{sen}\,«V|\omega»t-«X|a»(«V|\omega»/«V|\omega_0»)\,\mathrm{sen}\,«V|\omega_0»t")
        # Gatilho 2 (E9-2.3): os números 0,0164 e 0,0664 antes dos coeficientes em N
        self.b()
        self.w(r"«F|F»=4{,}9+80\cdot0{,}0164\,\mathrm{sen}\,6{,}28t", r"\qquad-80\cdot0{,}0664\cdot0{,}497\,\mathrm{sen}\,12{,}6t")
        # Gatilho 3 (E9-2.4)
        self.b()
        inicio["t"] = tt()
        self.w(r"#«F|F»=4{,}9+1{,}31\,\mathrm{sen}\,6{,}28t-2{,}64\,\mathrm{sen}\,12{,}6t\ \ (\mathrm{N})")
        # Gatilho 4 (E9-2.5)
        self.b()
        self.w(r"‹COM ATRITO: O TERMO EM ›«V|\omega_0»‹ MORRE COMO ›e^{-«H|\gamma» t}")
        # Gatilho 5 (E9-2.6)
        self.b()
        self.w(r"‹FICA ›«X|z»=0{,}0664\,\mathrm{sen}\,6{,}28t‹:›", r"~‹EM FASE COM A MÃO (›«V|\omega»<«V|\omega_0»‹)›")
        # Gatilho 6 (E9-2.7)
        self.b()
        self.w(r"✓ «V|\omega»\to0:\ «X|a»\to«X|A»\ \ ‹(O BLOCO COPIA A MÃO)›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("20_E9-2_forca_mao")
        self.ap9._fica = False
