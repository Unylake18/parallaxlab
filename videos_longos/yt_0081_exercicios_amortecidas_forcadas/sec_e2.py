"""yt_0081 · PE2 = E4-1 Q = 10 (freio e mola) · E4-2 a posição · E5-1 o tranco crítico · E5-2 fora do equilíbrio ·
E6-1 a gotinha na horizontal · E6-2 o peso entra (alvos 09–14)."""
from u81 import *  # noqa: F401,F403

E4_SC = 2.2      # u por m na bancada do E4 (0,25 m → 0,55 u)


class PE2(Base):
    ANTES = "EXERCÍCIO 3 · E LONGE DO PICO?"

    def corpo(self):
        self.e41()
        self.e42()
        self.e51()
        self.e52()
        self.e61()
        self.e62()
        self.encerra(rt=0.4)

    # ═══════════════════════════════════════════════════════════════════════
    # E4-1 · FATOR DE QUALIDADE DEZ: O FREIO E A MOLA (alvo 09)
    # ═══════════════════════════════════════════════════════════════════════
    def e41(self):
        self.an("E4-1")
        self.col_zera()
        lc = Laco(self, 1.2, taxa=0.1, pausa=1.0)
        src = {"l": lc}
        self.lc4, self.src4 = lc, src

        def xb():
            l_ = src["l"]
            return E4_SC * e4_x(l_.tau()) if l_.t0 is not None else 0.0
        self.xb4 = xb
        ap = Ap(self, lambda: [o_banc(1.5, -4.0, d=xb(), s=1.0, parede=-7.0, amort=(-2.5, -0.82), liq="ÓLEO", liq_op=0.35, hpar=1.6)])
        ap._fica = True
        self.ap4 = ap
        lm = Fm([("m", MAS)], size=30, caneta=False)
        lm.add_updater(lambda m: m.move_to(P3(-4.0 + xb(), 2.0)))
        self.lm4 = lm
        sel = selo_padrao("CÂMERA LENTA ×0,1")
        mK = Medidor(-6, -2, 2.5, [(lambda: e4_K(lc.tau()) if lc.t0 is not None else 0.0, KC)], w=1.0, rot=None)
        mE = Medidor(-3, -2, 2.5, [(lambda: e4_E(lc.tau()) if lc.t0 is not None else 0.0, WH)], w=1.0, rot=None)
        lK = Fm([("K", KC)], size=28, caneta=False).move_to(P3(-6, 0.8))
        lE = Fm([("E", WH)], size=28, caneta=False).move_to(P3(-3, 0.8))
        sd = SetaViva(lambda: ((-2.4, -0.5), (-2.4 + 1.2 * e4_K(lc.tau()), -0.5)) if lc.t0 is not None else None, HEAT, w=3.4)
        lsd = rotm(r"«H|dE/dt»", -1.8, -0.18, size=20, ha="center")
        v0 = VGroup(seta_cor(-3.5, 2.85, 0.9, 0, VEL), rotm(r"«V|v_0»", -2.5, 2.75, size=22, ha="center"))
        dados = cartao_dados([r"Q=10\ \cdot\ «X|x_0»=0\ \cdot\ «V|v_0»=5\,m/s\ \cdot\ dE/dt=-(4\,s^{-1})\,«C|K»"])
        self.titulo("EXERCÍCIO 4 · FATOR DE QUALIDADE DEZ: O FREIO E A MOLA", rt=0.7,
                    extra=(ap.ver(), *E(lm, sel, mE.cont, mK.cont, lE, lK, ritmo=0.4), DrawBorderThenFill(dados.box),
                           *E(dados.rot, *dados.ls, ritmo=0.45)))
        self.add(mE, mK)

        # Gatilho 0 (E4-1.p1): o tranco comunica v₀; o bloco sai do equilíbrio e as barras começam a se mexer
        self.b()
        self.play(*E(v0, ritmo=0.5), run_time=0.6)
        lc.liga()
        self.wait(1.6)
        self.play(FadeOut(v0), run_time=0.4)
        self.remove(v0)
        # Gatilho 1 (E4-1.1)
        self.b()
        self.w(r"dE/dt=-«H|b»«V|v^2»")
        # Gatilho 2 (E4-1.2): a seta dE/dt aparece com 4 vezes a barra K
        self.b()
        self.add(sd)
        self.w(r"-«H|b»«V|v^2»=-(4\,s^{-1})«C|K»=-(4\,s^{-1})\cdot\tfrac{1}{2}«M|m»«V|v^2»",
               r"\qquad=-(2\,s^{-1})«M|m»«V|v^2»", extra=(FadeIn(sd), *E(lsd, ritmo=0.5)))
        # Gatilho 3 (E4-1.3)
        self.b()
        self.w(r"«H|b»=(2\,s^{-1})«M|m»\ \Rightarrow\ «H|b»/«M|m»=2\,s^{-1}", r"\qquad\Rightarrow\ «H|\gamma»=«H|b»/2«M|m»=1\,s^{-1}")
        # Gatilho 4 (E4-1.4)
        self.b()
        self.w(r"Q=«M|m»«V|\omega_0»/«H|b»=«V|\omega_0»/(«H|b»/«M|m»)=«V|\omega_0»/2")
        # Gatilho 5 (E4-1.5)
        self.b()
        self.w(r"#«V|\omega_0»/2=10\ \Rightarrow\ «V|\omega_0»=20\,rad/s")
        # Gatilho 6 (E4-1.6)
        self.b()
        self.w(r"✓ [«H|b»/«M|m»]=\mathrm{s}^{-1}‹: A MASSA NÃO FOI DADA E NÃO FAZ FALTA›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("09_E4-1_freio_mola")
        self.fecha_ancora(keep=(lm,), antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E4-2 · FATOR DE QUALIDADE DEZ: A POSIÇÃO (alvo 10)
    # ═══════════════════════════════════════════════════════════════════════
    def e42(self):
        self.an("E4-2")
        self.col_zera()
        SXt, SYx = 2.0, 6.0
        ex = eixos81(-7, 0, 6.5, 1.7, hneg=1.6, rx="t", ry="«X|x»")
        tk = marcas_eixo(0, [-5, -3, -1], [r"1\,s", r"2\,s", r"3\,s"], -1.95)
        t_ = np.linspace(0, 3, 300)
        env = VGroup(pct(-7 + t_ * SXt, 0.25 * np.exp(-t_) * SYx, HEAT, w=2.2, op=0.95),
                     pct(-7 + t_ * SXt, -0.25 * np.exp(-t_) * SYx, HEAT, w=2.2, op=0.95))
        self.cur("E4-2 envoltória", env, 1)
        lenv = rotm(r"«H|0{,}25\,e^{-t}»", -4.6, 1.15, size=20)
        lc = Laco(self, 3.0, taxa=0.5, pausa=1.2)          # relógio da curva e (depois do E4-2.6) do bloco
        cv = curva_cursor(e4_x, lc.mono, -7, 0, SXt, SYx, X, 3.0, w=2.6, n=2400)
        self.cur("E4-2 x(t)", cv, 5)
        cur = ponto_cursor(e4_x, lc.tau, -7, 0, SXt, SYx, WH, r=0.065, linha=True, h=(-1.6, 1.7))
        self.add(cv)
        self.titulo("EXERCÍCIO 4 · FATOR DE QUALIDADE DEZ: A POSIÇÃO", rt=0.45)

        # Gatilho 0 (E4-2.1): eixos do painel
        self.b()
        self.w(r"«V|\omega_d»=\sqrt{«V|\omega_0^2»-«H|\gamma^2»}=\sqrt{400-1}", r"\qquad=\sqrt{399}=19{,}97\,rad/s\approx20\,rad/s",
               extra=(*E(ex, tk, ritmo=0.4),))
        # Gatilho 1 (E4-2.2): envoltória ±0,25 e^(−t)
        self.b()
        self.w(r"«X|x»=e^{-«H|\gamma» t}(«X|C_1»\cos«V|\omega_d»t+«X|C_2»\,\mathrm{sen}\,«V|\omega_d»t)",
               extra=(*E(env, ritmo=0.5),), depois=(*E(lenv, ritmo=0.5),))
        # Gatilho 2 (E4-2.3)
        self.b()
        self.w(r"«X|x»(0)=«X|C_1»=0")
        # Gatilho 3 (E4-2.4)
        self.b()
        self.w(r"«X|\dot{x}»=«X|C_2»e^{-«H|\gamma» t}(«V|\omega_d»\cos«V|\omega_d»t-«H|\gamma»\,\mathrm{sen}\,«V|\omega_d»t)")
        # Gatilho 4 (E4-2.5)
        self.b()
        self.w(r"«X|\dot{x}»(0)=«X|C_2»«V|\omega_d»=5\ \Rightarrow\ «X|C_2»=5/19{,}97=0{,}250\,m")
        # Gatilho 5 (E4-2.6): a curva nasce, traçada por um cursor t junto com o bloco da bancada
        self.b()
        lc.liga()
        self.src4["l"] = lc
        self.w(r"#«X|x»\approx0{,}25\,e^{-t}\,\mathrm{sen}\,20t\ \ \ (\mathrm{m},\ \mathrm{s})")
        # Gatilho 6 (E4-2.p1): o cursor vertical percorre a curva e o bloco anda junto
        self.b()
        self.add(cur)
        self.play(FadeIn(cur), run_time=0.5)
        # Gatilho 7 (E4-2.7)
        self.b()
        self.w(r"✓ «X|\dot{x}»(0)=0{,}25\cdot20=5\,m/s")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("10_E4-2_posicao")
        self.ap4._fica = False
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E5-1 · O TRANCO NO OSCILADOR CRÍTICO (alvo 11)
    # ═══════════════════════════════════════════════════════════════════════
    def e51(self):
        self.an("E5-1")
        self.col_zera()
        SX5, SY5 = 1.0, 0.5
        lc = Laco(self, 5.5, taxa=1.0, pausa=1.5)
        mg = ValueTracker(-0.6)          # ângulo do martelinho (repouso afastado)
        mal = ValueTracker(0.0)

        def xb():
            return 0.2 * e5_x1(lc.tau()) if lc.t0 is not None else 0.0

        def spec():
            out = [o_banc(1.5, -4.0, d=xb(), s=1.0, parede=-7.0, amort=(-2.5, -0.82), liq="ÓLEO", liq_op=0.45, hpar=1.6)]
            if mal.get_value() > 0.001:
                out.append(o_martelo(-5.4, 2.7, mg.get_value(), s=0.85, alpha=mal.get_value()))
            return out
        ap = Ap(self, spec)
        lm = Fm([("m", MAS)], size=30, caneta=False)
        lm.add_updater(lambda m: m.move_to(P3(-4.0 + xb(), 2.0)))
        sel = selo_padrao("ESCALA ×0,2")
        ex = eixos81(-6, -1, 5.5, 2.0, rx="t", ry="«X|x»")
        tk = marcas_eixo(-1, [-5, -4, -3, -2, -1], ["1", "2", "3", "4", r"5\,s"], -1.5)
        cv = curva_cursor(e5_x1, lc.mono, -6, -1, SX5, SY5, X, 5.5, w=3.4, n=900)
        cur = ponto_cursor(e5_x1, lc.tau, -6, -1, SX5, SY5, X, r=0.065, linha=False)
        self.cur("E5-1 x(t)", cv, 0)
        mx = VGroup(tracejado((-5, -1), (-5, -1 + 3.679 * SY5), GEO, 1.3, 0.6, dash=0.08),
                    marca_pt(-5, -1 + 3.679 * SY5, r"3{,}68\,m‹ EM ›1\,s", X, dx=0.3, dy=0.12, size=21))
        self.mx5 = mx
        dados = cartao_dados([r"‹CRÍTICO ›\cdot\ «X|x_0»=0\ \cdot\ «X|x_{máx}»=3{,}68\,m‹ EM ›t=1\,s"])
        self.add(cv)
        self.titulo("EXERCÍCIO 5 · O TRANCO NO OSCILADOR CRÍTICO", rt=0.7,
                    extra=(ap.ver(), *E(lm, sel, ex, tk, ritmo=0.4), DrawBorderThenFill(dados.box), *E(dados.rot, *dados.ls, ritmo=0.45)))

        # Gatilho 0 (E5-1.p1): o martelinho bate, o bloco anda e o gráfico nasce
        self.b()
        self.play(mal.animate.set_value(1.0), run_time=0.35)
        self.play(mg.animate.set_value(0.85), run_time=0.3, rate_func=rush_into)
        lc.liga()
        self.add(cur)
        self.play(mg.animate.set_value(-0.6), run_time=0.45, rate_func=rush_from)
        self.play(mal.animate.set_value(0.0), run_time=0.5)
        self.wait(1.0)
        self.play(*E(mx, ritmo=0.5), run_time=0.6)
        # Gatilho 1 (E5-1.1)
        self.b()
        self.w(r"‹CRÍTICO: ›«X|x»=(«X|x_0»+(«V|v_0»+«H|\gamma»«X|x_0»)t)\,e^{-«H|\gamma» t}")
        # Gatilho 2 (E5-1.2)
        self.b()
        self.w(r"«X|x_0»=0\ \Rightarrow\ «X|x»=«V|v_0»t\,e^{-«H|\gamma» t}")
        # Gatilho 3 (E5-1.3): regra do produto escrita com os dois termos antes de pôr e^(−γt) em evidência
        self.b()
        self.w(r"«X|\dot{x}»=«V|v_0»e^{-«H|\gamma» t}-«H|\gamma»«V|v_0»t\,e^{-«H|\gamma» t}",
               r"\qquad=«V|v_0»e^{-«H|\gamma» t}(1-«H|\gamma» t)")
        # Gatilho 4 (E5-1.4)
        self.b()
        self.w(r"«X|\dot{x}»=0\ \Rightarrow\ t=1/«H|\gamma»=1\,s\ \Rightarrow\ «H|\gamma»=1\,s^{-1}")
        # Gatilho 5 (E5-1.5): 3,68 m voa do máximo marcado
        self.b()
        pb = r"«X|x_{máx}»=«V|v_0»\cdot(1/«H|\gamma»)\cdot e^{-1}=«V|v_0»/(«H|\gamma» e)="
        ib = nf(pb)
        lab = mx[1][1]
        self.w(pb + r"3{,}68\,m", voos={0: [(lab[0], list(range(ib, nf(pb + r"3{,}68\,m"))))]})
        # Gatilho 6 (E5-1.6): a unidade fica escrita
        self.b()
        self.w(r"#«V|v_0»=3{,}68\,m\cdot1\,s^{-1}\cdot e=3{,}68\cdot2{,}718=10{,}0\,m/s")
        # Gatilho 7 (E5-1.7)
        self.b()
        self.w(r"✓ [«V|v_0»/«H|\gamma»]=(\mathrm{m/s})/(\mathrm{s}^{-1})=\mathrm{m}")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("11_E5-1_tranco")
        cur.clear_updaters()
        self._fecha(antes=0.45)
        self.play(FadeOut(cur), FadeOut(lm), FadeOut(sel), ap.some(), *[FadeOut(m) for m in self.col_mobs()], FadeOut(dados),
                  run_time=0.4)
        self.remove(cur, lm, sel, dados, *self.col_mobs())
        ap.tira()
        self.wait(1 / FPS)
        self.ex5, self.tk5, self.cv5 = ex, tk, cv

    def col_mobs(self):
        return [g for g, *_ in self.col.itens] if getattr(self, "col", None) else []

    # ═══════════════════════════════════════════════════════════════════════
    # E5-2 · E SE ELE JÁ ESTIVESSE FORA DO EQUILÍBRIO? (alvo 12)
    # ═══════════════════════════════════════════════════════════════════════
    def e52(self):
        self.an("E5-2")
        self.col_zera()
        SX5, SY5 = 1.0, 0.6
        self.persiste(self.tk5)
        ex2 = eixos81(-6, -1, 5.5, 4.2, rx="t", ry="«X|x»")
        for x_ in ex2.get_family():
            if getattr(x_, "_caneta", False):
                ja_escrita(x_)
        self.cv5.clear_updaters()
        cv1b = curva_x(e5_x1, 0, 5.5, -6, -1, SX5, SY5, X1, w=2.4, op=0.7, n=900)
        lc = Laco(self, 5.5, taxa=1.0, pausa=1.5)
        cv2 = curva_cursor(e5_x2, lc.mono, -6, -1, SX5, SY5, X, 5.5, w=3.4, n=900)
        self.cur("E5-2 x(t)", cv2, 2)
        cur = ponto_cursor(e5_x2, lc.tau, -6, -1, SX5, SY5, X, r=0.065, linha=False)
        m2 = marca_pt(-6, -1 + 2 * SY5, r"2\,m", X, dx=-0.13, dy=-0.1, size=21, ha="right")
        xp = -6 + 5 / 6
        mx2 = VGroup(tracejado((xp, -1), (xp, -1 + 5.215 * SY5), GEO, 1.3, 0.6, dash=0.08),
                     marca_pt(xp, -1 + 5.215 * SY5, r"5{,}2\,m‹ EM ›0{,}83\,s", X, dx=0.15, dy=0.27, size=21))
        leg5 = legenda(-3.5, 2.95, [(X1, False, r"‹SEM POSIÇÃO INICIAL: ›3{,}68\,m‹ EM ›1\,s")], size=19)
        self.add(cv2)
        self.titulo("EXERCÍCIO 5 · E SE ELE JÁ ESTIVESSE FORA DO EQUILÍBRIO?", rt=0.7,
                    extra=(ReplacementTransform(self.ex5, ex2), ReplacementTransform(self.cv5, cv1b), FadeOut(self.mx5)))

        # Gatilho 0 (E5-2.1)
        self.b()
        self.w(r"«X|x_0»=2\,m,\ \ «V|v_0»=10\,m/s,\ \ «H|\gamma»=1\,s^{-1}", depois=(*E(m2, ritmo=0.5), *E(leg5, ritmo=0.5)))
        # Gatilho 1 (E5-2.2)
        self.b()
        self.w(r"«V|v_0»+«H|\gamma»«X|x_0»=10+1\cdot2=12\,m/s")
        # Gatilho 2 (E5-2.3 + p1): a nova curva nasce partindo de 2 m
        self.b()
        lc.liga()
        self.add(cur)
        self.w(r"#«X|x»=(2+12t)\,e^{-t}\ \ \ (\mathrm{m},\ \mathrm{s})")
        # Gatilho 3 (E5-2.4): regra do produto com os dois termos
        self.b()
        self.w(r"«X|\dot{x}»=12e^{-t}-(2+12t)e^{-t}=(10-12t)e^{-t}")
        # Gatilho 4 (E5-2.5)
        self.b()
        self.w(r"«X|\dot{x}»=0\ \Rightarrow\ t=10/12=5/6\,s\approx0{,}83\,s")
        # Gatilho 5 (E5-2.6): o máximo marcado
        self.b()
        self.w(r"«X|x_{máx}»=(2+12\cdot5/6)\,e^{-5/6}=12\cdot0{,}435=5{,}2\,m", depois=(*E(mx2, ritmo=0.5),))
        # Gatilho 6 (E5-2.7)
        self.b()
        self.w(r"✓ ‹PARA ›t>0,\ «X|x»>0‹: VOLTA SEM CRUZAR O ZERO›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("12_E5-2_fora_equilibrio")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E6-1 · A GOTINHA: O FREIO SEM MOLA (alvo 13)
    # ═══════════════════════════════════════════════════════════════════════
    def e61(self):
        self.an("E6-1")
        self.col_zera()
        lc = Laco(self, 5.0, taxa=1.0, pausa=1.4)

        def tt():
            return lc.tau() if lc.t0 is not None else 0.0

        def gx():
            return -6.5 + 4.5 * (1 - math.exp(-tt()))
        ap = Ap(self, lambda: [o_gota(gx(), 2.0, r=0.25)])
        eix = VGroup(seg((-7, 2), (-1, 2), DIM, 1.8), seta_cor(-1.15, 2, 0.22, 0, DIM, w=1.8, ponta=0.15, larg=0.12),
                     rotm("«X|x»", -0.72, 1.9, size=22))
        sv = SetaViva(lambda: ((gx() + 0.3, 2.0), (gx() + 0.3 + 1.1 * math.exp(-tt()), 2.0)) if lc.t0 is not None else None, VEL, w=3.2)
        sb = SetaViva(lambda: ((gx() - 0.3, 2.0), (gx() - 0.3 - 1.0 * math.exp(-tt()), 2.0)) if lc.t0 is not None else None, HEAT, w=3.2)
        lv = rotm("«V|v_x»", 0, 0, size=21)
        lb = rotm(r"-«H|b»«V|v_x»", 0, 0, size=21, ha="right")
        lv.add_updater(lambda m: m.move_to(P3(gx() + 0.3 + 0.55 * math.exp(-tt()), 2.5)).set_opacity(min(1, 3 * math.exp(-tt())) if lc.t0 else 0))
        lb.add_updater(lambda m: m.move_to(P3(gx() - 0.3 - 0.5 * math.exp(-tt()) - m.width / 2 + 0.2, 2.5)).set_opacity(min(1, 3 * math.exp(-tt())) if lc.t0 else 0))
        for m in (lv, lb):
            m._esc = True
        sel = selo_padrao("CÂMERA LENTA")
        ex = eixos81(-6, -1, 5.0, 2.4, rx="t", ry="«V|v_x»")
        cv = curva_cursor(lambda t: math.exp(-t), lc.mono, -6, -1, 1.0, 2.0, VEL, 5.0, w=3.4, n=700)
        self.cur("E6-1 v_x(t)", cv, 0)
        mv0 = marca_pt(-6, 1.0, "«V|v_0»", VEL, dx=-0.16, dy=0.0, size=22, ha="right")
        mt = VGroup(tracejado((-5, -1), (-5, -1 + 2.0 * math.exp(-1)), GEO, 1.3, 0.7, dash=0.07),
                    rotm(r"«V|\tau»", -5, -1.5, size=22, ha="center"))
        dados = cartao_dados([r"‹ARRASTO ›-«H|b»«V|v»\ \cdot\ ‹NA HORIZONTAL NÃO HÁ PESO›",
                              r"«X|x»(0)=«X|x_0»\ \cdot\ «V|v_x»(0)=«V|v_0»"])
        self.add(cv, sv, sb, lv, lb)
        self.titulo("EXERCÍCIO 6 · A GOTINHA: O FREIO SEM MOLA", rt=0.7,
                    extra=(ap.ver(), *E(eix, sel, ritmo=0.4), DrawBorderThenFill(dados.box), *E(dados.rot, *dados.ls, ritmo=0.45)))
        self.ocupa(*E(ex, ritmo=0.9), maxrt=4.0)

        # Gatilho 0 (E6-1.p1): a gotinha sai na horizontal e freia; o gráfico nasce
        self.b()
        self.play(*E(mv0, ritmo=0.5), run_time=0.5)
        lc.liga()
        self.wait(1.4)
        self.play(*E(mt, ritmo=0.5), run_time=0.6)
        # Gatilho 1 (E6-1.1)
        self.b()
        self.w(r"«M|m»\,d«V|v_x»/dt=-«H|b»«V|v_x»")
        # Gatilho 2 (E6-1.2): integrais definidas com os limites
        self.b()
        self.w(r"\int_{«V|v_0»}^{«V|v_x»}\frac{d«V|v'»}{«V|v'»}=-\frac{1}{«V|\tau»}\int_0^t dt',\ \ «V|\tau»=«M|m»/«H|b»")
        # Gatilho 3 (E6-1.3)
        self.b()
        self.w(r"\ln(«V|v_x»/«V|v_0»)=-t/«V|\tau»\ \ \Rightarrow\ \ «V|v_x»=«V|v_0»\,e^{-t/«V|\tau»}")
        # Gatilho 4 (E6-1.4): primitiva com os limites, em duas sublinhas
        self.b()
        self.w(r"«X|x»=«X|x_0»+\int_0^t«V|v_0»\,e^{-t'/«V|\tau»}dt'",
               r"\qquad=«X|x_0»+\Big[-«V|v_0»«V|\tau»\,e^{-t'/«V|\tau»}\Big]_0^t")
        # Gatilho 5 (E6-1.5): G(t) − G(0) escrito antes do resultado
        self.b()
        self.w(r"\qquad=«X|x_0»+\big(-«V|v_0»«V|\tau»\,e^{-t/«V|\tau»}\big)-\big(-«V|v_0»«V|\tau»\big)",
               r"#«X|x»=«X|x_0»+«V|v_0»«V|\tau»(1-e^{-t/«V|\tau»})")
        # Gatilho 6 (E6-1.6)
        self.b()
        self.w(r"✓ t\to\infty:\ «X|x»\to«X|x_0»+«V|v_0»«V|\tau»", r"~‹(PARA A UMA DISTÂNCIA FINITA)›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("13_E6-1_gotinha_horizontal")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E6-2 · A GOTINHA: O PESO ENTRA (alvo 14)
    # ═══════════════════════════════════════════════════════════════════════
    def e62(self):
        self.an("E6-2")
        self.col_zera()
        SXm, SYv = 0.5, 0.5
        VT = E6_VT * 100
        lc = Laco(self, 7.2, taxa=1.0, pausa=1.4)      # 1 ms de física por segundo de vídeo
        ZS, Y0 = 17.0, 1.0                              # u por mm na queda

        def tt():
            return lc.tau() if lc.t0 is not None else 0.0

        def gy():
            return Y0 - ZS * e6_z(tt())
        ap = Ap(self, lambda: [o_gota(-1.0, gy(), r=0.25)])
        eix = VGroup(seg((-1, 3), (-1, -1.8), DIM, 1.8), seta_cor(-1, -1.75, 0, -0.22, DIM, w=1.8, ponta=0.15, larg=0.12),
                     rotm("«X|z»", -0.82, -2.05, size=22))
        smg = SetaViva(lambda: ((-1.0, gy() - 0.25), (-1.0, gy() - 0.25 - 0.4)), FC, w=3.2)
        sbv = SetaViva(lambda: ((-1.0, gy() + 0.25), (-1.0, gy() + 0.25 + min(2.0, 0.4 * e6_v(tt()) / VT))), HEAT, w=3.2)
        lmg = rotm(r"«M|m»«A|g»", 0, 0, size=21, ha="right")
        lbv = rotm(r"-«H|b»«V|v»", 0, 0, size=21, ha="right")
        lmg.add_updater(lambda m: m.move_to(P3(-1.2 - m.width / 2, gy() - 0.45)))
        lbv.add_updater(lambda m: m.move_to(P3(-1.2 - m.width / 2, gy() + 0.25 + 0.2 * min(2.0, 0.4 * e6_v(tt()) / VT) / 0.4 * 0.5 + 0.2)))
        sel = selo_padrao("CÂMERA LENTA", x=-3.5)
        ex = eixos81(-6, -1, 3.6, 3.8, rx="t", ry="«V|v»")
        tk = marcas_eixo(-1, [-5, -4, -3], [r"2\,ms", r"4\,ms", r"6\,ms"], -1.5)
        cv = curva_cursor(e6_v, lc.mono, -6, -1, SXm, SYv, X1, 7.2, w=3.4, n=700)
        self.cur("E6-2 v(t)", cv, 0)
        mv0 = marca_pt(-6, -1 + 6.0 * SYv, r"«V|v_0»=6{,}0\,cm/s", X1, dx=0.16, dy=0.17, size=20)
        lvt = VGroup(tracejado((-6, -1 + VT * SYv), (-2.4, -1 + VT * SYv), VEL, 2.2, 0.95, dash=0.1),
                     rotm(r"«V|v_T»=1{,}21\,cm/s", -2.7, -1 + VT * SYv + 0.55, size=19, ha="center"))
        ts = np.linspace(0, 7.2, 200)
        vv = np.array([e6_v(t_) for t_ in ts])
        faixa = Polygon(*[P3(-6 + a * SXm, -1 + b * SYv) for a, b in zip(ts, vv)],
                        *[P3(-6 + a * SXm, -1 + VT * SYv) for a in ts[::-1]]).set_stroke(width=0).set_fill(X1, 0.18)
        lmo = txt("O QUE MORRE", 14.6, X1, up=False).move_to(P3(-4.5, 0.6))
        lfi = txt("O QUE FICA", 14.6, VEL, up=False).move_to(P3(-4.9, -0.75))
        dados = cartao_dados([r"«M|m»=4{,}19\cdot10^{-12}\,kg\ \cdot\ «H|b»=3{,}39\cdot10^{-9}\,kg/s",
                              r"«V|v_0»=0{,}060\,m/s‹ PARA BAIXO ›\cdot\ «A|g»=9{,}8\,m/s^2"])
        self.add(cv)
        self.titulo("EXERCÍCIO 6 · A GOTINHA: O PESO ENTRA", rt=0.7,
                    extra=(ap.ver(), *E(eix, sel, ex, tk, ritmo=0.4), DrawBorderThenFill(dados.box), *E(dados.rot, *dados.ls, ritmo=0.45)))

        # Gatilho 0 (E6-2.p1): lançada para baixo a 6 cm/s, ela cai; o gráfico nasce
        self.b()
        self.add(smg, sbv)
        self.play(*E(mv0, ritmo=0.5), FadeIn(smg), FadeIn(sbv), *E(lmg, lbv, ritmo=0.5), run_time=0.6)
        lc.liga()
        # Gatilho 1 (E6-2.1)
        self.b()
        self.w(r"«M|m»\,d«V|v»/dt=«M|m»«A|g»-«H|b»«V|v»")
        # Gatilho 2 (E6-2.2): a reta tracejada da velocidade terminal
        self.b()
        self.w(r"d«V|v»/dt=0\ \Rightarrow\ «V|v_T»=«M|m»«A|g»/«H|b»=«A|g»«V|\tau»", depois=(*E(lvt, ritmo=0.5),))
        # Gatilho 3 (E6-2.3): w = v − v_T (auxiliar, branco)
        self.b()
        self.w(r"w=«V|v»-«V|v_T»\ \Rightarrow\ dw/dt=-w/«V|\tau»", r"\qquad\Rightarrow\ w=(«V|v_0»-«V|v_T»)\,e^{-t/«V|\tau»}")
        # Gatilho 4 (E6-2.4): o que morre e o que fica
        self.b()
        self.w(r"«V|v»=«V|v_T»+(«V|v_0»-«V|v_T»)\,e^{-t/«V|\tau»}\ \ ‹(ESTACIONÁRIO + TRANSIENTE)›",
               extra=(FadeIn(faixa),), depois=(*E(lmo, lfi, ritmo=0.5),))
        # Gatilho 5 (E6-2.5)
        self.b()
        self.w(r"#«X|z»=«X|z_0»+«V|v_T»t+(«V|v_0»-«V|v_T»)«V|\tau»(1-e^{-t/«V|\tau»})")
        # Gatilho 6 (E6-2.6)
        self.b()
        self.w(r"«V|\tau»=«M|m»/«H|b»=4{,}19\cdot10^{-12}/3{,}39\cdot10^{-9}=1{,}236\cdot10^{-3}\,s")
        # Gatilho 7 (E6-2.7)
        self.b()
        self.w(r"«V|v_T»=«A|g»«V|\tau»=9{,}8\cdot1{,}236\cdot10^{-3}=1{,}21\cdot10^{-2}\,m/s")
        # Gatilho 8 (E6-2.8)
        self.b()
        self.w(r"✓ («V|v_0»-«V|v_T»)«V|\tau»=(0{,}060-0{,}012)\cdot1{,}236\cdot10^{-3}", r"~\qquad=5{,}9\cdot10^{-5}\,m=0{,}059\,mm")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("14_E6-2_gotinha_vertical")
