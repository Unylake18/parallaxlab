"""yt_0081 · PE4 = E10-1 o empurrão que se apaga · E10-2 o que sobra · E11-1 só a parte em quadratura ·
E11-2 o fator de qualidade fora do ritmo · E12-1 o diapasão: o desafio · E12-2 por que só canta se for igualzinho (alvos 21–26)."""
from u81 import *  # noqa: F401,F403

P11 = 2 * 2 * math.pi / E11_WD          # dois períodos no ω de desenho (18 rad/s)
SXT11 = 2.4 / P11
SP11 = 1.0 / max(abs(-E11_C * E11_WD * E11_F * math.sin(E11_WD * t) * math.cos(E11_WD * t) + E11_S * E11_WD * E11_F * math.cos(E11_WD * t) ** 2)
                for t in np.linspace(0, 2 * math.pi / E11_WD, 2000))     # P total cabe em ±1 u (mesma escala nas partes)
E12_SX, E12_SY = 4.0 / 6, 2.6


def amp_diap(t, env, f_vis=2.0, a0=0.09):
    """Deflexão visual da ponta dos braços (câmera lenta): amplitude a0·env(t), ~2 Hz na tela."""
    return a0 * env(t) * math.sin(2 * math.pi * f_vis * t)


class PE4(Base):
    ANTES = "EXERCÍCIO 9 · A FORÇA NA MÃO, E O QUE O ATRITO FARIA"

    def corpo(self):
        self.e101()
        self.e102()
        self.e111()
        self.e112()
        self.e121()
        self.e122()
        self.encerra(rt=0.4)

    # ═══════════════════════════════════════════════════════════════════════
    # E10-1 · O EMPURRÃO QUE SE APAGA (alvo 21)
    # ═══════════════════════════════════════════════════════════════════════
    def e101(self):
        self.an("E10-1")
        self.col_zera()
        lc = Laco(self, 2.5, taxa=0.35, pausa=1.0, repete=False)

        def tl():
            return lc._el() if lc.t0 is not None else 0.0

        def xb():
            return 0.5 * e10_x(tl()) if lc.t0 is not None else 0.0
        ap = Ap(self, lambda: [o_banc(1.5, -5.0, d=xb(), s=1.0, parede=-7.0, xfim=-3.4, espiras=6, hpar=1.6)])
        lm = Fm([("m", MAS)], size=30, caneta=False)
        lm.add_updater(lambda m: m.move_to(P3(-5.0 + xb(), 2.0)))
        sF = SetaViva(lambda: ((-4.4 + xb(), 2.0), (-4.4 + xb() + 0.8 * e10_F(tl()), 2.0)) if lc.t0 is not None else None, FC, w=3.4)
        lF = rotm("«F|F»", 0, 0, size=21)
        lF.add_updater(lambda m: m.move_to(P3(-4.4 + xb() + 0.8 * e10_F(tl()) + 0.25, 1.88)).set_opacity(min(1.0, 4 * e10_F(tl())) if lc.t0 else 0))
        lF._esc = True
        exF = eixos81(-3, 1, 2.0, 1.8, rx="t", ry="«F|F»")
        cF = curva_cursor(e10_F, lc.mono, -3, 1, 2.0, 1.5, FC, 1.0, w=3.0, n=500)
        exX = eixos81(-6, -1, 5.0, 2.0, hneg=1.0, rx="t", ry="«X|x»")
        cX = curva_cursor(e10_x, lc.mono, -6, -1, 2.0, 1.4, X, 2.5, w=3.2, n=900)
        self.cur("E10-1 F(t)", cF, 0)
        self.cur("E10-1 x(t)", cX, 0)
        dados = cartao_dados([r"‹SEM ATRITO ›\cdot\ «M|m»,\ «V|\omega_0»\ \cdot\ «F|F»=«F|F_0»e^{-«F|\beta» t}",
                              r"‹PARTE DO REPOUSO NO EQUILÍBRIO›"])
        self.add(cF, cX, sF, lF)
        self.titulo("EXERCÍCIO 10 · O EMPURRÃO QUE SE APAGA", rt=0.7,
                    extra=(ap.ver(), *E(lm, exF, exX, ritmo=0.4), DrawBorderThenFill(dados.box), *E(dados.rot, *dados.ls, ritmo=0.45)))

        # Gatilho 0 (E10-1.p1): o empurrão começa cheio e encolhe; os gráficos nascem
        self.b()
        lc.liga()
        # Gatilho 1 (E10-1.1)
        self.b()
        self.w(r"«M|m»«X|\ddot{x}»+«K|k»«X|x»=«F|F_0»e^{-«F|\beta» t};\ \ «X|x»(0)=0,\ «X|\dot{x}»(0)=0")
        # Gatilho 2 (E10-1.2)
        self.b()
        self.w(r"«X|x_p»=«X|C»e^{-«F|\beta» t}\ \Rightarrow\ «M|m»«F|\beta^2»«X|C»+«K|k»«X|C»=«F|F_0»")
        # Gatilho 3 (E10-1.3)
        self.b()
        self.w(r"«X|C»=«F|F_0»/(«M|m»«F|\beta^2»+«K|k»)=«F|F_0»/(«M|m»(«F|\beta^2»+«V|\omega_0^2»))")
        # Gatilho 4 (E10-1.4)
        self.b()
        self.w(r"«X|x»=«X|C»e^{-«F|\beta» t}+«X|D_1»\cos«V|\omega_0»t+«X|D_2»\,\mathrm{sen}\,«V|\omega_0»t")
        # Gatilho 5 (E10-1.5)
        self.b()
        self.w(r"«X|x»(0)=«X|C»+«X|D_1»=0\ \Rightarrow\ «X|D_1»=-«X|C»")
        # Gatilho 6 (E10-1.6)
        self.b()
        self.w(r"«X|\dot{x}»(0)=-«F|\beta»«X|C»+«V|\omega_0»«X|D_2»=0\ \Rightarrow\ «X|D_2»=«F|\beta»«X|C»/«V|\omega_0»")
        # Gatilho 7 (E10-1.7)
        self.b()
        self.w(r"#«X|x»=\frac{«F|F_0»}{«M|m»(«V|\omega_0^2»+«F|\beta^2»)}\Big[e^{-«F|\beta» t}-\cos«V|\omega_0»t+\frac{«F|\beta»}{«V|\omega_0»}\,\mathrm{sen}\,«V|\omega_0»t\Big]")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("21_E10-1_empurrao")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E10-2 · O QUE SOBRA DEPOIS DO EMPURRÃO (alvo 22)
    # ═══════════════════════════════════════════════════════════════════════
    def e102(self):
        self.an("E10-2")
        self.col_zera()
        lc = Laco(self, 4.8, taxa=1.0, pausa=1.2)
        ex = eixos81(-6, 2, 5.4, 1.3, hneg=1.0, rx="t", ry="«X|x»")
        cv = curva_cursor(e10_x, lc.mono, -6, 2, 1.0, 1.0, X, 4.8, w=3.0, n=1400)
        self.cur("E10-2 x(t)", cv, 0)
        cur = ponto_cursor(e10_x, lc.tau, -6, 2, 1.0, 1.0, WH, r=0.055, linha=False)
        Ar = 1.0 / math.sqrt(2)
        ch = chave_v(-0.8, 2, 2 + Ar, X, pares=[(r"A_{\mathrm{sobra}}", X)], lado=1, size=21)
        minis = []
        GM = {"deg": 2, "panc": 3, "mid": 4}
        for i, (lab, kind) in enumerate(((r"«F|\beta»\to0", "deg"), (r"«F|\beta»=«V|\omega_0»", "mid"), (r"«F|\beta»\to\infty", "panc"))):
            ox = -6.0 + 2.0 * i
            g = VGroup(seg((ox, -2), (ox + 1.6, -2), DIM, 1.6), seg((ox, -3), (ox, -0.6), DIM, 1.6))
            tt = np.linspace(0, 1.45, 300)
            if kind == "deg":
                f_ = np.full_like(tt, 0.8)
                x_ = 0.8 * 0.5 * (1 - np.cos(E10_W * tt)) * 1.0
            elif kind == "mid":
                f_ = 0.8 * np.exp(-E10_W * tt)
                x_ = np.array([0.8 * e10_x(t) for t in tt])
            else:
                f_ = None
                x_ = 0.8 * np.sin(E10_W * tt)
            if f_ is not None:
                cf = pc(ox + tt, -2 + f_, FC, w=2.0, op=0.85)
            else:
                cf = VMobject().set_points_as_corners([P3(ox + 0.02, -2), P3(ox + 0.04, -2 + 1.0), P3(ox + 0.06, -2)]).set_stroke(FC, 2.0, 0.85)
            cf._curva = True
            cx_ = pc(ox + tt, -2 + x_, X, w=2.6)
            self.cur(f"E10-2 mini {kind} F", cf, GM[kind])
            self.cur(f"E10-2 mini {kind} x", cx_, GM[kind])
            lb = rotm(lab, ox + 0.9, -0.3, size=20, ha="center")
            minis.append((g, cf, cx_, lb))
        self.add(cv)
        self.titulo("EXERCÍCIO 10 · O QUE SOBRA DEPOIS DO EMPURRÃO", rt=0.45, extra=(*E(ex, ritmo=0.4),))

        # Gatilho 0 (E10-2.1): o painel x(t) nasce para tempos longos
        self.b()
        lc.liga()
        self.w(r"t\to\infty:\ e^{-«F|\beta» t}\to0", r"\qquad‹SOBRA ›«X|C»[-\cos«V|\omega_0»t+(«F|\beta»/«V|\omega_0»)\,\mathrm{sen}\,«V|\omega_0»t]")
        self.add(cur)
        # Gatilho 1 (E10-2.2): a chave da amplitude que sobra
        self.b()
        self.w(r"‹AMPLITUDE QUE SOBRA: ›«X|C»\sqrt{1+«F|\beta^2»/«V|\omega_0^2»}", r"\qquad=«F|F_0»/(«M|m»«V|\omega_0»\sqrt{«V|\omega_0^2»+«F|\beta^2»})",
               extra=(*E(ch, ritmo=0.5),))

        def mini(k):
            g, cf, cx_, lb = minis[k]
            return (*E(g, ritmo=0.4), Create(cf, rate_func=linear), Create(cx_, rate_func=linear), *E(lb, ritmo=0.5))
        # Gatilho 2 (E10-2.3): β → 0 (degrau)
        self.b()
        self.w(r"«F|\beta»\to0:\ «X|x»=(«F|F_0»/«K|k»)(1-\cos«V|\omega_0»t),\ ‹VAI ATÉ ›2«F|F_0»/«K|k»", extra=mini(0))
        # Gatilho 3 (E10-2.4): β → ∞ (pancada)
        self.b()
        self.w(r"«F|\beta»\to\infty‹ COM ›«F|F_0»/«F|\beta»=«F|J»:\ «X|x»=(«F|J»/«M|m»«V|\omega_0»)\,\mathrm{sen}\,«V|\omega_0»t", extra=mini(2))
        # Gatilho 4 (E10-2.5): β = ω₀
        self.b()
        self.w(r"«F|\beta»=«V|\omega_0»:\ ‹SOBRA ›«F|F_0»/(\sqrt{2}«K|k»)=71\,\%‹ DE ›«F|F_0»/«K|k»", extra=mini(1))
        # Gatilho 5 (E10-2.6)
        self.b()
        self.w(r"✓ ‹SEM ATRITO, O QUE SOBRA NUNCA MORRE:›", r"~‹É UM TRANSIENTE SEM FREIO›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("22_E10-2_sobra")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E11-1 · QUEM PAGA A CONTA: SÓ A PARTE EM QUADRATURA (alvo 23)
    # ═══════════════════════════════════════════════════════════════════════
    def e111(self):
        self.an("E11-1")
        self.col_zera()
        W_ = E11_WD
        lc = Laco(self, P11, taxa=0.15, pausa=0.0)
        AM = 0.85
        fF = lambda t: AM * math.cos(W_ * t)                                  # noqa: E731  F azul
        fx = lambda t: AM * math.cos(W_ * t - E11_DEL)                        # noqa: E731  x laranja (atraso δ)
        fv = lambda t: -AM * math.sin(W_ * t - E11_DEL)                       # noqa: E731  v violeta (derivada de x, mesma escala)
        fC = lambda t: AM * (E11_C / E11_A) * math.cos(W_ * t)                # noqa: E731
        fS = lambda t: AM * (E11_S / E11_A) * math.sin(W_ * t)                # noqa: E731
        ex = eixos81(-7, 2, 2.8, 1.0, hneg=1.0, rx="t", ry=None)
        let = VGroup(rotm("«F|F»", -7.0, 3.15, size=21, ha="center"), rotm("«X|x»", -6.1, 3.15, size=21, ha="center"),
                     rotm("«V|v»", -5.2, 3.15, size=21, ha="center"))
        cFt = curva_cursor(fF, lc.mono, -7, 2, SXT11, 1.0, FC, P11, w=1.8, op=0.85, n=500)
        cxt = curva_cursor(fx, lc.mono, -7, 2, SXT11, 1.0, X, P11, w=3.2, n=500)
        cvt = curva_cursor(fv, lc.mono, -7, 2, SXT11, 1.0, VEL, P11, w=1.8, op=0.85, n=500)
        self.cur("E11-1 F(t)", cFt, 0)
        self.cur("E11-1 x(t)", cxt, 0)
        self.cur("E11-1 v(t)", cvt, 0)
        lw = rotm(r"«G|\omega=18\,rad/s»", -4.65, -2.05, size=17, ha="center")
        cC = curva_x(fC, 0, P11, -7, 2, SXT11, 1.0, X1, w=2.2, n=500)
        cS = curva_x(fS, 0, P11, -7, 2, SXT11, 1.0, X2, w=2.2, n=500)
        # potência: total ciano; a parte de C oscila em torno de zero e a de S fica sempre positiva (entram no E11-1.3)
        lp = Laco(self, P11, taxa=0.15, pausa=0.0)
        lp2 = Laco(self, P11, taxa=0.15, pausa=0.0)
        Pc = lambda t: -E11_C * W_ * E11_F * math.sin(W_ * t) * math.cos(W_ * t)   # noqa: E731
        Ps = lambda t: E11_S * W_ * E11_F * math.cos(W_ * t) ** 2                   # noqa: E731
        Pt = lambda t: Pc(t) + Ps(t)                                                # noqa: E731
        exP = eixos81(-3, 2, 2.4, 1.0, hneg=1.0, rx="t", ry="«C|P»")
        cPt = curva_cursor(Pt, lp.mono, -3, 2, SXT11, SP11, KC, P11, w=3.0, n=500)
        cPc = curva_cursor(Pc, lp2.mono, -3, 2, SXT11, SP11, X1, P11, w=1.8, op=0.85, n=500)
        cPs = curva_cursor(Ps, lp2.mono, -3, 2, SXT11, SP11, KC, P11, w=1.6, op=0.5, n=500)
        self.cur("E11-1 P(t)", cPt, 1)
        self.cur("E11-1 parte de C", cPc, 3)
        self.cur("E11-1 parte de S", cPs, 3)
        ym = 2 + 0.5 * E11_S * W_ * E11_F * SP11
        med = VGroup(tracejado((-3, ym), (-0.6, ym), KC, 1.8, 0.95, dash=0.1), rotm(r"«C|\langle P\rangle»", -0.5, ym - 0.04, size=20))
        # cursor de leitura (laço) nos dois painéis depois de traçados
        lr = Laco(self, P11, taxa=0.12, pausa=0.0)
        cur = VGroup(Line(P3(-7, 0.95), P3(-7, 3.05), stroke_width=1.3, color=GEO).set_stroke(opacity=0.55),
                     Line(P3(-3, 0.95), P3(-3, 3.05), stroke_width=1.3, color=GEO).set_stroke(opacity=0.55))
        cur[0].add_updater(lambda m: m.put_start_and_end_on(P3(-7 + lr.tau() * SXT11, 0.95), P3(-7 + lr.tau() * SXT11 + 1e-4, 3.05)))
        cur[1].add_updater(lambda m: m.put_start_and_end_on(P3(-3 + lr.tau() * SXT11, 0.95), P3(-3 + lr.tau() * SXT11 + 1e-4, 3.05)))
        # mini-triângulo dos ponteiros: vértice (−6, −1), hipotenusa 2,7 u, δ = 25,3°
        O = (-6.0, -1.0)
        Lh = 2.7
        hx, vy = Lh * math.cos(E11_DEL), Lh * math.sin(E11_DEL)
        tri = VGroup(seg(O, (O[0] + hx, O[1]), MAS, 2.8), seg((O[0] + hx, O[1]), (O[0] + hx, O[1] + vy), HEAT, 2.8),
                     seg(O, (O[0] + hx, O[1] + vy), FC, 3.2),
                     Arc(radius=0.6, start_angle=0, angle=E11_DEL, arc_center=P3(*O)).set_stroke(ANG, 2.0))
        ld = rotm(r"«P|\delta»", O[0] + 0.85, O[1] + 0.12, size=20)
        lbw = rotm(r"«H|b»«V|\omega»«X|A»", O[0] + hx + 0.15, O[1] + vy / 2, size=20)
        lF0 = rotm(r"«F|F_0»", O[0] + hx / 2 - 0.35, O[1] + vy / 2 + 0.3, size=20)
        lkm = rotm(r"(«K|k»-«M|m»«V|\omega^2»)«X|A»", O[0] + hx / 2, O[1] - 0.35, size=18, ha="center")
        dados = cartao_dados([r"«M|m»=0{,}20\,kg\ \cdot\ «K|k»=80\,N/m\ \cdot\ «H|b»=0{,}40\,kg/s\ \cdot\ «F|F_0»=0{,}50\,N"])
        self.titulo("EXERCÍCIO 11 · QUEM PAGA A CONTA: SÓ A PARTE EM QUADRATURA", rt=0.5, extra=(*E(ex, let, lw, ritmo=0.9),))

        # Gatilho 0 (E11-1.1 + p1): as duas componentes se separam da soma
        self.b()
        cx_st = curva_x(fx, 0, P11, -7, 2, SXT11, 1.0, X, w=3.2, n=500)
        lc.liga()
        self.add(cFt, cxt, cvt)
        self.w(r"«X|x»=«X1|C»\cos«V|\omega»t+«X2|S»\,\mathrm{sen}\,«V|\omega»t,\ \ «F|F»=«F|F_0»\cos«V|\omega»t",
               depois=(TransformFromCopy(cx_st, cC), TransformFromCopy(cx_st.copy(), cS), fade_curva(cFt, 0.85, 0.35), fade_curva(cvt, 0.85, 0.35)))
        lr.liga()
        self.add(cur)
        # Gatilho 1 (E11-1.p2): a potência é força vezes velocidade — o painel P(t) nasce
        self.b()
        self.add(cPt)
        lp.liga()
        self.play(*E(exP, ritmo=0.4), run_time=0.7)
        # Gatilho 2 (E11-1.2): derivando
        self.b()
        self.w(r"«C|P»=«F|F»«X|\dot{x}»=«F|F_0»\cos«V|\omega»t\cdot", r"\qquad(-«X1|C»«V|\omega»\,\mathrm{sen}\,«V|\omega»t+«X2|S»«V|\omega»\cos«V|\omega»t)")
        # Gatilho 3 (E11-1.3): distribuindo
        self.b()
        self.add(cPc, cPs)
        lp2.liga()
        self.w(r"«C|P»=-«X1|C»«V|\omega»«F|F_0»\,\mathrm{sen}\,«V|\omega»t\cos«V|\omega»t+«X2|S»«V|\omega»«F|F_0»\cos^2«V|\omega»t")
        # Gatilho 4 (E11-1.4): as médias numa volta
        self.b()
        self.w(r"\langle\mathrm{sen}\,«V|\omega»t\cos«V|\omega»t\rangle=0,\ \ \langle\cos^2«V|\omega»t\rangle=\tfrac{1}{2}", depois=(*E(med, ritmo=0.5),))
        # Gatilho 5 (E11-1.5)
        self.b()
        self.w(r"#«C|\langle P\rangle»=\tfrac{1}{2}«V|\omega»«F|F_0»«X2|S»")
        # Gatilho 6 (E11-1.6): o mini-triângulo dos ponteiros; b ω A voa dele
        self.b()
        self.play(Create(tri[0]), Create(tri[1]), Create(tri[2]), Create(tri[3]), *E(ld, lbw, lF0, lkm, ritmo=0.5), run_time=0.9)
        s6 = r"«X2|S»=«X|A»\,\mathrm{sen}\,«P|\delta»=«X|A»\cdot"
        i6 = nf(s6)
        self.w(s6 + r"«H|b»«V|\omega»«X|A»/«F|F_0»=«H|b»«V|\omega»«X|A^2»/«F|F_0»", voos={0: [(lbw, list(range(i6, i6 + 3)))]})
        # Gatilho 7 (E11-1.7): F₀ corta (riscado) e fica a média do que o amortecedor queima
        self.b()
        s7 = r"«C|\langle P\rangle»=\tfrac{1}{2}«V|\omega»«F|F_0»\cdot«H|b»«V|\omega»«X|A^2»/«F|F_0»"
        l7 = self.w(s7, r"\qquad=\tfrac{1}{2}«H|b»«V|\omega^2»«X|A^2»=\langle«H|b»«V|v^2»\rangle")
        a7 = l7[0]
        k1 = nf(r"«C|\langle P\rangle»=\tfrac{1}{2}«V|\omega»")
        k2 = nf(r"«C|\langle P\rangle»=\tfrac{1}{2}«V|\omega»«F|F_0»\cdot«H|b»«V|\omega»«X|A^2»/")
        rs = VGroup(risco(a7, [k1, k1 + 1]), risco(a7, [k2, k2 + 1]))
        self.play(*[Create(r_) for r_ in rs], run_time=0.5)
        self.col.itens[-2] = (VGroup(self.col.itens[-2][0], rs), *self.col.itens[-2][1:])
        # Gatilho 8 (E11-1.8): os números do cartão
        self.b()
        self.w(r"✓ «V|\omega_0»:\ «C|\langle P\rangle»=«F|F_0^2»/2«H|b»=0{,}50^2/(2\cdot0{,}40)=0{,}31\,W", r"~\qquad«V|\omega»=40:\ 1{,}4\,mW",
               extra=(DrawBorderThenFill(dados.box), *E(dados.rot, *dados.ls, ritmo=0.45)))
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("23_E11-1_quadratura")
        self.fecha_ancora(keep=(ex, let, cFt, cxt, cvt, lw, cC, cS, exP, cPt, cPc, cPs, med, cur, dados), antes=0.45)
        self.p11 = (ex, let, cFt, cxt, cvt, lw, cC, cS, exP, cPt, cPc, cPs, med, cur)
        self.dados11 = dados

    # ═══════════════════════════════════════════════════════════════════════
    # E11-2 · O FATOR DE QUALIDADE FORA DO RITMO (alvo 24)
    # ═══════════════════════════════════════════════════════════════════════
    def e112(self):
        self.an("E11-2")
        self.col_zera()
        W_ = E11_WD
        self.persiste(*self.p11, self.dados11)
        # barra ⟨E⟩ = ⟨K⟩ (ciano) + ⟨U⟩ (magenta), iguais
        bx, by0, bh = -3.6, 1.5, 1.1
        bar = VGroup(Rectangle(width=0.3, height=bh).set_stroke(WH, 2.0).move_to(P3(bx, by0 + bh / 2)),
                     Rectangle(width=0.24, height=bh / 2 - 0.04).set_stroke(width=0).set_fill(KC, 0.9).move_to(P3(bx, by0 + bh / 4 + 0.01)),
                     Rectangle(width=0.24, height=bh / 2 - 0.04).set_stroke(width=0).set_fill(UPOT, 0.9).move_to(P3(bx, by0 + 3 * bh / 4 - 0.01)))
        lbar = rotm(r"\langle E\rangle", bx, by0 + bh + 0.14, size=20, ha="center")
        Tw = 2 * math.pi / W_
        ym = 2 + 0.5 * E11_S * W_ * E11_F * SP11
        ret = Rectangle(width=Tw * SXT11, height=ym - 2).set_stroke(HEAT, 1.6).set_fill(HEAT, 0.42).move_to(P3(-3 + Tw * SXT11 / 2, (2 + ym) / 2))
        exQ = eixos81(-6, -1, 5.4, 3.9, rx=r"«V|\omega»", ry="Q")
        sQ = 0.15
        cQ = curva_x(e11_Q, 4.4, 54, -6, -1, 0.1, sQ, WH, w=3.4, n=900, cut=3.6)
        self.cur("E11-2 Q(ω)", cQ, 3)
        tks = marcas_eixo(-1, [-4, -2], ["20", "40"], -1.5)
        m10 = VGroup(tracejado((-4, -1), (-4, -1 + 10 * sQ), GEO, 1.3, 0.6, dash=0.08),
                     marca_pt(-4, -1 + 10 * sQ, r"Q=10", WH, dx=0.0, dy=0.26, size=21, ha="center"))
        m125 = VGroup(tracejado((-2, -1), (-2, -1 + 12.5 * sQ), GEO, 1.3, 0.6, dash=0.08),
                      marca_pt(-2, -1 + 12.5 * sQ, r"12{,}5", WH, dx=0.0, dy=0.26, size=21, ha="center"))
        self.titulo("EXERCÍCIO 11 · O FATOR DE QUALIDADE FORA DO RITMO", rt=0.6)

        # Gatilho 0 (E11-2.1): a barra ⟨E⟩ se divide em ⟨K⟩ e ⟨U⟩
        self.b()
        self.w(r"\langle E\rangle=\langle\tfrac{1}{2}«M|m»«X|\dot{x}^2»\rangle+\langle\tfrac{1}{2}«K|k»«X|x^2»\rangle=\tfrac{1}{4}«M|m»«V|\omega^2»«X|A^2»+\tfrac{1}{4}«K|k»«X|A^2»",
               r"\qquad=\tfrac{1}{4}«M|m»(«V|\omega^2»+«V|\omega_0^2»)«X|A^2»", extra=(Create(bar[0]), *E(lbar, ritmo=0.5)),
               depois=(GrowFromEdge(bar[1], DOWN), GrowFromEdge(bar[2], DOWN)))
        # Gatilho 1 (E11-2.2): a área de uma volta sob P(t) — a perda por ciclo
        self.b()
        self.w(r"‹PERDA POR CICLO = ›«C|\langle P\rangle»«V|T»=\tfrac{1}{2}«H|b»«V|\omega^2»«X|A^2»\cdot2\pi/«V|\omega»=\pi«H|b»«V|\omega»«X|A^2»",
               extra=(DrawBorderThenFill(ret),))
        # Gatilho 2 (E11-2.3): a fração inteira (barra e área viajam para ela) antes de riscar A² e π
        self.b()
        s3b = r"\qquad=2\pi\cdot"
        num = r"\tfrac{1}{4}«M|m»(«V|\omega^2»+«V|\omega_0^2»)«X|A^2»"
        den = r"(\pi«H|b»«V|\omega»«X|A^2»)"
        i_n, i_d = nf(s3b), nf(s3b + num + "/")
        ls3 = self.w(r"Q(«V|\omega»)=2\pi\langle E\rangle/‹(PERDA POR CICLO)›", s3b + num + "/" + den,
                     voos={1: [(bar, list(range(i_n, nf(s3b + num)))), (ret, list(range(i_d, nf(s3b + num + "/" + den))))]})
        L3 = ls3[1]
        ia1 = nf(s3b + r"\tfrac{1}{4}«M|m»(«V|\omega^2»+«V|\omega_0^2»)")
        ia2 = nf(s3b + num + r"/(\pi«H|b»«V|\omega»")
        ip1 = nf(r"\qquad=2")
        ip2 = nf(s3b + num + "/(")
        rs = VGroup(risco(L3, [ia1, ia1 + 1]), risco(L3, [ia2, ia2 + 1]), risco(L3, [ip1]), risco(L3, [ip2]))
        self.play(*[Create(r_) for r_ in rs], FadeOut(bar), FadeOut(lbar), FadeOut(ret), run_time=0.6)
        self.remove(bar, lbar, ret)
        self.col.itens[-1] = (VGroup(self.col.itens[-1][0], rs), *self.col.itens[-1][1:])
        # Gatilho 3 (E11-2.4 + p1): os painéis saem e nasce Q(ω)
        self.b()
        sai_ = [m for m in self.p11]
        for m in sai_:
            for x_ in m.get_family():
                x_.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.w(r"#Q(«V|\omega»)=«M|m»(«V|\omega^2»+«V|\omega_0^2»)/(2«H|b»«V|\omega»)",
               extra=(*E(exQ, tks, ritmo=0.4), Create(cQ, rate_func=linear)))
        vr = varredura(self, lambda w: -6 + w * 0.1, lambda w: -1 + min(24.0, e11_Q(w)) * sQ, 10, 52, -1, per=12.0)
        self.add(vr)
        self.play(FadeIn(vr), run_time=0.4)
        # Gatilho 4 (E11-2.5): no ritmo próprio, Q = 10 (mínimo)
        self.b()
        self.w(r"«V|\omega»=«V|\omega_0»:\ Q=«M|m»\cdot2«V|\omega_0^2»/(2«H|b»«V|\omega_0»)=«M|m»«V|\omega_0»/«H|b»", depois=(*E(m10, ritmo=0.5),))
        # Gatilho 5 (E11-2.6): no dobro, 12,5
        self.b()
        self.w(r"«V|\omega»=40:\ Q=0{,}20\cdot(1600+400)/(2\cdot0{,}40\cdot40)", r"\qquad=400/32=12{,}5", depois=(*E(m125, ritmo=0.5),))
        # Gatilho 6 (E11-2.7)
        self.b()
        self.w(r"✓ Q(«V|\omega»)=\tfrac{1}{2}(«V|\omega»/«V|\omega_0»+«V|\omega_0»/«V|\omega»)\cdot«M|m»«V|\omega_0»/«H|b»\geq«M|m»«V|\omega_0»/«H|b»")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("24_E11-2_Q_fora")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E12-1 · O DIAPASÃO: O DESAFIO (alvo 25)
    # ═══════════════════════════════════════════════════════════════════════
    def e121(self):
        self.an("E12-1")
        self.col_zera()
        lcE = Laco(self, 14.0 * E12_TE, taxa=E12_TE, pausa=1.5)            # E(t), barra de dB e diapasão: 1 s de vídeo = τ_E
        lcD = Laco(self, 60.0, taxa=E12_TE, pausa=1.0, repete=False)       # 1ª batida (antes da curva)
        mg = ValueTracker(-0.35)
        mal = ValueTracker(0.0)

        def a_br():
            l_ = lcE if lcE.t0 is not None else lcD
            if l_.t0 is None:
                return 0.0
            t = l_._el()
            return 0.06 * math.exp(-t / (2 * E12_TE)) * math.sin(2 * math.pi * 5.0 * t / E12_TE)     # amplitude ∝ √E(t)

        def spec():
            out = [o_diap(-6.0, 0.0, s=0.8, boca=1, a=a_br())]
            if mal.get_value() > 0.001:
                out.append(o_martelo(-7.0, 2.65, mg.get_value(), s=0.9, alpha=mal.get_value()))
            return out
        ap = Ap(self, spec)
        lq = rotm(r"440\,Hz\ \cdot\ Q=1000", -6.0, 2.85, size=22, ha="center")
        sel = selo_padrao("CÂMERA LENTA")
        ex = eixos81(-4, 0, 3.4, 3.0, rx="t", ry="E")
        cv = curva_cursor(e12_E, lcE.mono, -4, 0, 1 / E12_TE, 2.6, WH, 3.4 * E12_TE, w=3.2, n=900)
        self.cur("E12-1 E(t)", cv, 2)
        m37 = VGroup(tracejado((-3, 0), (-3, 2.6 / math.e), GEO, 1.3, 0.7, dash=0.07),
                     marca_pt(-3, 2.6 / math.e, r"37\,\%", WH, dx=0.15, dy=0.3, size=20),
                     marcas_eixo(0, [-3, -2, -1], [r"«V|\tau_E»", r"2«V|\tau_E»", r"3«V|\tau_E»"], -0.5))
        # barra de dB: x −7…−1, y −2,2…−1,2 (1 u = 10 dB), preenchida só da esquerda até o cursor
        db = VGroup(Rectangle(width=6.0, height=1.0).set_stroke(WH, 1.8).set_fill(KC, 0.10).move_to(P3(-4.0, -1.7)))

        def xdb():
            t_ = lcE.tau() if lcE.t0 is not None else 0.0
            return -7 - max(-60.0, e12_db(t_)) / 10

        enche = Rectangle(width=0.01, height=1.0).set_stroke(width=0).set_fill(KC, 0.35)
        enche.add_updater(lambda m: m.stretch_to_fit_width(max(0.01, xdb() + 7)).move_to(P3(-7 + max(0.01, xdb() + 7) / 2, -1.7)))
        for d_, s_, yl in ((0, r"0\,dB", -2.65), (-4.3, r"-4{,}3", -3.1), (-60, r"-60\,dB", -2.65)):
            xx = -7 - d_ / 10
            db.add(seg((xx, -2.25), (xx, -2.15), WH, 1.4), rotm(s_, xx, yl, size=18, ha="center"))
            if yl < -3:
                db.add(tracejado((xx, -2.3), (xx, yl + 0.25), DIM, 0.9, 0.6, dash=0.05))
        cdb = Triangle().set_stroke(width=0).set_fill(TURQ, 1).scale(0.12).rotate(PI)
        cdb.add_updater(lambda m: m.move_to(P3(xdb(), -1.15 + 0.09)))
        tl_ = {}

        def rotulo_t(t_):
            k_ = round(t_, 1)
            if k_ not in tl_:
                tl_[k_] = txt(("t = %.1f s" % k_).replace(".", ","), 15.6, TURQ, up=False)
            return tl_[k_].copy()
        lt = rotulo_t(0.0)

        def up_lt(m):
            t_ = lcE.tau() if lcE.t0 is not None else 0.0
            m.become(rotulo_t(t_).move_to(P3(max(-6.4, min(-1.6, xdb())), -0.72)))
        lt.add_updater(up_lt)
        self.add(cv)
        self.titulo("EXERCÍCIO 12 · O DIAPASÃO: O DESAFIO", rt=0.7, extra=(ap.ver(), *E(lq, sel, ex, db, ritmo=0.4)))

        # Gatilho 0 (E12-1.p1): bate no diapasão; ele vibra (a curva de energia só nasce no gatilho da linha que a descreve)
        self.b()
        self.play(mal.animate.set_value(1.0), run_time=0.3)
        self.play(mg.animate.set_value(0.9), run_time=0.3, rate_func=rush_into)
        lcD.liga()
        self.play(mg.animate.set_value(-0.35), mal.animate.set_value(0.0), run_time=0.5)
        # Gatilho 1 (E12-1.1)
        self.b()
        self.w(r"«V|f_0»=440\,Hz\ \Rightarrow\ «V|\omega_0»=2\pi\cdot440=2765\,rad/s")
        # Gatilho 2 (E12-1.2)
        self.b()
        self.add(enche, cdb, lt)
        self.play(mal.animate.set_value(1.0), run_time=0.25)
        self.play(mg.animate.set_value(0.9), run_time=0.25, rate_func=rush_into)
        lcE.liga()
        self.play(mg.animate.set_value(-0.35), mal.animate.set_value(0.0), run_time=0.4)
        self.w(r"E=E_0\,e^{-t/«V|\tau_E»},\ \ «V|\tau_E»=«M|m»/«H|b»=Q/«V|\omega_0»", depois=(*E(m37, ritmo=0.5),))
        # Gatilho 3 (E12-1.3)
        self.b()
        self.w(r"#«V|\tau_E»=1000/2765=0{,}362\,s")
        # Gatilho 4 (E12-1.4)
        self.b()
        self.w(r"#‹IDAS E VOLTAS: ›«V|f_0»«V|\tau_E»=440\cdot0{,}362=159")
        # Gatilho 5 (E12-1.5)
        self.b()
        self.w(r"60\,dB:\ e^{-t/«V|\tau_E»}=10^{-6}", r"\qquad\Rightarrow\ t=«V|\tau_E»\ln10^6=0{,}362\cdot13{,}8=5{,}0\,s")
        # Gatilho 6 (E12-1.6)
        self.b()
        self.w(r"✓ ‹OUTRO CAMINHO: ›Q/2\pi=1000/6{,}28=159")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("25_E12-1_desafio")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E12-2 · O DIAPASÃO: POR QUE O SEGUNDO SÓ CANTA SE FOR IGUALZINHO (alvo 26)
    # ═══════════════════════════════════════════════════════════════════════
    def e122(self):
        self.an("E12-2")
        self.col_zera()
        SXf, SYa = 2.0, 2.6
        lc = Laco(self, 7.0, taxa=1.0, pausa=1.5)
        mg = ValueTracker(-0.4)
        mal = ValueTracker(0.0)
        bate = {"on": False}

        def tt():
            return lc.tau() if bate["on"] else 0.0

        def spec():
            ae = amp_diap(tt(), lambda t: math.exp(-t / 3.5), a0=0.04) if bate["on"] else 0.0
            ad = amp_diap(tt(), lambda t: 0.215 * (1 - math.exp(-t / 0.8)), a0=0.04) if bate["on"] else 0.0
            out = [o_diap(-5.0, 1.95, s=0.45, boca=1, a=ae), o_diap(-2.0, 1.95, s=0.45, boca=-1, clipe=True, a=-ad)]
            if mal.get_value() > 0.001:
                out.append(o_martelo(-5.89, 3.28, mg.get_value(), s=0.8, alpha=mal.get_value()))
            return out
        ap = Ap(self, spec)
        l440 = rotm(r"440\,Hz", -4.4, 2.3, size=19, ha="center")
        l439 = rotm(r"439\,Hz", -1.4, 2.3, size=19, ha="center")
        ex = eixos81(-7, -1, 6.5, 2.9, rx="«V|f»", ry=r"«X|A»/«X|A(f_0)»")
        tks = marcas_eixo(-1, [-5, -3, -1], ["439", "440", "441"], -1.5)
        ox_f = -7 - 438 * SXf
        cpk = curva_x(lambda f: a_rel(f / 440, 1000), 438, 441.25, ox_f, -1, SXf, SYa, X, w=3.2, n=4000)
        c10 = DashedVMobject(curva_x(lambda f: min(1.02, a_rel(f / 440, 10)), 438, 441.25, ox_f, -1, SXf, SYa, X1, w=2.2, n=400),
                             num_dashes=60).set_stroke(X1, 2.2, 0.9)
        c10._curva = True
        self.cur("E12-2 A(f)", cpk, 2)
        self.cur("E12-2 Q=10", c10, 7)
        l10 = txt("Q = 10", 14.6, X1, up=False).move_to(P3(-2.3, 1.4))
        hh = -1 + SYa / math.sqrt(2)
        dfs = VGroup(seg((-3.44, hh), (-2.56, hh), VEL, 2.8),
                     rotm(r"«V|\Delta f»=0{,}44\,Hz", -2.2, hh - 0.02, size=19, ha="left"))
        m215 = marca_pt(-5, -1 + a_rel(439 / 440, 1000) * SYa, r"0{,}215", X, dx=-0.12, dy=0.28, size=20, ha="right")
        l215 = rotm(r"«X|21{,}5\,\%»", -0.75, 2.3, size=22, ha="center")
        sel = selo_padrao("CÂMERA LENTA", x=-0.8)
        self.titulo("EXERCÍCIO 12 · O DIAPASÃO: POR QUE O SEGUNDO SÓ CANTA SE FOR IGUALZINHO", rt=0.7,
                    extra=(ap.ver(), *E(l440, l439, ex, tks, ritmo=0.4)))
        vr = None

        # Gatilho 0 (E12-2.1 + p1): o pico estreito nasce; a largura Δf na meia altura de energia
        self.b()
        self.w(r"«V|\Delta f»=«V|f_0»/Q=440/1000=0{,}44\,Hz")
        # Gatilho 1 (E12-2.2)
        self.b()
        self.w(r"\qquad«V|\Delta\omega»\cdot«V|\tau_E»=(«V|\omega_0»/Q)\cdot(Q/«V|\omega_0»)=1")
        # Gatilho 2 (E12-2.3)
        self.b()
        self.w(r"«X|A»/«X|A(f_0)»=(1/Q)/\sqrt{(1-«V|u^2»)^2+(«V|u»/Q)^2},\ \ «V|u»=«V|f»/«V|f_0»",
               extra=(Create(cpk, rate_func=linear),), depois=(*E(dfs, ritmo=0.5),))
        vr = varredura(self, lambda f: -7 + (f - 438) * SXf, lambda f: -1 + a_rel(f / 440, 1000) * SYa, 439.2, 440.8, -1, per=10.0)
        self.add(vr)
        self.play(FadeIn(vr), run_time=max(0.12, min(0.4, self.tb() - self.t)))
        # Gatilho 3 (E12-2.4)
        self.b()
        self.w(r"439\,Hz:\ «V|u»=0{,}99773", r"\qquad1-«V|u^2»=0{,}00454;\ \ («V|u»/Q)^2=0{,}00000100")
        # Gatilho 4 (E12-2.5): o denominador com os dois termos antes da raiz; a marca 0,215 no painel
        self.b()
        self.w(r"«X|A»/«X|A(f_0)»=0{,}001/\sqrt{0{,}00454^2+0{,}00000100}", r"\qquad\sqrt{0{,}0000206+0{,}0000010}=\sqrt{0{,}0000216}=0{,}00465",
               r"#«X|A»/«X|A(f_0)»=0{,}001/0{,}00465=0{,}215=21{,}5\,\%", depois=(*E(m215, ritmo=0.5),))
        # Gatilho 5 (E12-2.6): 0,215 voa da marca do painel
        self.b()
        s6 = r"‹ENERGIA: ›"
        self.w(r"‹ENERGIA: ›0{,}215^2=0{,}046\ \to\ ‹MENOS DE 5 %›",
               voos={0: lambda out: [(m215[1], list(range(len(glifos(txt("ENERGIA:", T_COL, WH, up=False))),
                                                            len(glifos(txt("ENERGIA:", T_COL, WH, up=False))) + nf(r"0{,}215"))))]})
        # Gatilho 6 (E12-2.p2): volta a cena dos dois diapasões; bate no primeiro e o do clipe mal responde
        self.b()
        self.play(mal.animate.set_value(1.0), *E(sel, ritmo=0.5), run_time=0.3)
        self.play(mg.animate.set_value(1.0), run_time=0.3, rate_func=rush_into)
        bate["on"] = True
        lc.liga()
        self.play(mg.animate.set_value(-0.4), mal.animate.set_value(0.0), *E(l215, ritmo=0.5), run_time=0.6)
        # Gatilho 7 (E12-2.7): ⚠ com Q = 10 o mesmo 1 Hz dá 100,1 %
        self.b()
        self.w(r"⚠ Q=10:\ ‹O MESMO 1 Hz DÁ 100,1 %›", r"~‹(O PICO DE A FICA UM POUCO ABAIXO DE ›«V|f_0»‹)›",
               extra=(Create(c10), *E(l10, ritmo=0.5)))
        # Gatilho 8 (E12-2.8)
        self.b()
        self.w(r"✓ 1/\sqrt{1+(2(«V|f»-«V|f_0»)/«V|\Delta f»)^2}", r"~\qquad=1/\sqrt{1+(2\cdot1/0{,}44)^2}=1/\sqrt{1+4{,}55^2}=0{,}215")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("26_E12-2_igualzinho")
