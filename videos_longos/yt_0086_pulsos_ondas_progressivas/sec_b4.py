"""yt_0086 · PB4 (preview v2, alvos v3) = B4-1 a conta e a onda · B4-2 a corda de vinte metros (alvos 19–20)."""
from p86 import *  # noqa: F401,F403

XM, LM = -7.0, 2.2


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


def dydx():
    return [r"\partial", y_, r"/\partial", x_]


class PB4(C86P):
    ANTES = TITULOS["B3-5"]

    def corpo(self):
        self.b41()
        self.b42()

    # ═══════════════════ B4-1 · A CONTA E A ONDA (alvo 19 v3) ═══════════════════
    def b41(self):
        self.an("B4-1")
        YF = 1.0
        rel = Relogio(self).liga(de=0.0)
        fo = Fonte(self, v=1.0, rel=rel)
        cd = CordaV(self, fo, xm=XM, yf=YF, Lm=LM, rot=(XM + 0.1, YF - 0.95 - 0.06), nome="B4-1 corda")
        self.agenda(fo, self.tc() + 4.6, 0.0)
        self.add(cd)

        def pico_ok():
            p = fo.pico()
            return p if 0.3 < p < 1.85 else None
        sv = SetaViva(lambda: None if pico_ok() is None else ((float(cd.X(pico_ok())) + 0.4, 2.65), (float(cd.X(pico_ok())) + 1.2, 2.65)),
                      VEL, w=2.6, ponta=0.16, larg=0.13)
        rv = seta_v_rot()
        rv.add_updater(lambda m: m.move_to(P3(float(cd.X(pico_ok())) + 1.45, 2.65)).set_opacity(1.0) if pico_ok() is not None else m.set_opacity(0.0))
        self.titulo(TITULOS["B4-1"], rt=0.6, extra=tuple(nasce_corda(self, cd)))
        self.add(sv, rv)
        self.pena(cd.rot, ritmo=0.4)
        self.palco("B4-1 corda (fio em 1,0) + seta v em y = 2,65", self.t, self.t, 0, 0)
        # Gatilho 0 (B4-1.1): a 1ª linha da coluna sai no 1º gatilho (+ nota da derivada parcial)
        self.b()
        l1 = Lc([vy_, "=", r"\partial", y_, r"/\partial", "t"], LIN[0])
        nota = linha([(r"\partial", GEO), ("@: DERIVADA PARCIAL (O OUTRO FICA PARADO)", GEO)], size=24, tsize=13.0)
        poe_em(nota, -7.0, -0.70, "left")
        nota._coluna = False
        self.pena(l1, ritmo=1.0)
        self.pena(nota, ritmo=0.6)
        self.degrau("B4-1.1", "v_y = ∂y/∂t")
        # Gatilho 1 (B4-1.2)
        self.b()
        l2 = Lc([y_, "=", f_, r"(s)\qquad s=", x_, "-", v_, r"\,t"], LIN[1])
        self.esc(l2)
        self.degrau("B4-1.2", "y = f(s) · s = x − v t")
        # Gatilho 2 (B4-1.3)
        self.b()
        P3_ = [r"\partial", y_, r"/\partial t=", ("f'", X), r"(s)\cdot\partial s/\partial t=-", v_, r"\,", ("f'", X), "(s)"]
        l3 = Lc(P3_, LIN[2])
        self.esc(l3)
        self.degrau("B4-1.3", "∂y/∂t = f′(s) · ∂s/∂t = −v f′(s)")
        # Gatilho 3 (B4-1.4)
        self.b()
        l4 = Lc([r"\partial", y_, r"/\partial", x_, "=", ("f'", X), r"(s)\cdot\partial s/\partial", x_, "=", ("f'", X), "(s)"], LIN[3])
        self.esc(l4)
        self.degrau("B4-1.4", "∂y/∂x = f′(s) · ∂s/∂x = f′(s)")
        # Gatilho 4 (B4-1.5): glyph map + moldura
        self.b()
        l5 = Lc([vy_, "=-", v_, r"\,"] + dydx(), LIN[4])
        self.gmA("B4-1.5 v_y = −v ∂y/∂x", l4, l5, rt=1.2, copia=True)
        mo = moldura(l5.get_left()[0] - 0.15, l5.get_bottom()[1] - 0.13, l5.get_right()[0] + 0.15, l5.get_top()[1] + 0.12)
        self.play(Create(mo), run_time=0.6)
        self.degrau("B4-1.5", "v_y = −v ∂y/∂x (moldura)")
        # Gatilho 5 (B4-1.p1): setas v_y em cada conta (1,6 u por m/s); a conta da tangente fica sem seta
        self.b()

        def vy_de(xx):
            dt = 1e-3
            t = rel()
            return float((fo.y(np.array([xx]), t + dt)[0] - fo.y(np.array([xx]), t - dt)[0]) / (2 * dt))

        def xt_conta():
            xt = fo.pico() + B_P / math.sqrt(3)
            if not (0.25 < xt < LM - 0.15) or fo.tdisp() < -0.2:
                return None
            return round(xt / 0.1) * 0.1
        setas = VGroup()
        for xc_ in cd.xc:
            def f(xc_=xc_):
                vy = vy_de(xc_)
                xb = xt_conta()
                if abs(vy) <= 0.03 or (xb is not None and abs(xc_ - xb) < 0.05):
                    return None
                p = cd.pt(xc_)
                s_ = np.sign(vy)
                return ((p[0], p[1] + 0.13 * s_), (p[0], p[1] + 0.13 * s_ + 1.6 * vy))
            setas.add(SetaViva(f, VY, w=2.2, ponta=0.13, larg=0.11))
        # mini-gráfico v_y(x) (final, correção 9): eixos finos na grade (origem (−7,0; −2,0)), curva #C9B8FF por cursor
        GY0, SCV, COR_G = -2.0, 0.6 / 0.325, "#C9B8FF"
        xs_g = np.linspace(0.0, LM, 111)
        fr_g = ValueTracker(0.0)
        ejx = seg((XM, GY0), (float(cd.X(LM)) + 0.2, GY0), DIM, 1.6)
        ejy = seg((XM, GY0 - 0.75), (XM, GY0 + 0.75), DIM, 1.6)
        r_vyg = Fm([vy_], size=22, caneta=False)
        r_vyg._coluna = False
        poe_em(r_vyg, XM + 0.15, GY0 + 0.62, "left")
        cg = VMobject().set_stroke(COR_G, 2.6)
        cg.joint_type = LineJointType.ROUND
        pg = Dot(radius=0.05, color=COR_G)

        def up_cg(m):
            k = int(round(len(xs_g) * min(1.0, fr_g.get_value())))
            if k < 2:
                m.set_points_as_corners([P3(XM, GY0), P3(XM + 1e-4, GY0)]).set_stroke(COR_G, 2.6, 0.0)
                pg.set_opacity(0.0)
                return
            t = rel()
            vyg = (fo.y(xs_g[:k], t + 1e-3) - fo.y(xs_g[:k], t - 1e-3)) / 2e-3
            pts = [P3(float(cd.X(a)), GY0 + SCV * float(b)) for a, b in zip(xs_g[:k], vyg)]
            m.set_points_as_corners(pts).set_stroke(COR_G, 2.6, 1.0)
            pg.move_to(pts[-1]).set_opacity(1.0 if fr_g.get_value() < 0.995 else 0.0)
        cg.add_updater(up_cg)
        up_cg(cg)
        self.add(fr_g, cg, pg)
        self.play(*[Create(s_, rate_func=lambda a: min(1.0, 5 * a)) for s_ in setas], Create(ejx), Create(ejy),
                  fr_g.animate(rate_func=linear).set_value(1.0), run_time=3.0)
        self.pena(r_vyg, ritmo=0.4)
        self.degrau("B4-1.p1", "setas v_y = −v f′(x − v t) em cada conta (1,6 u por m/s; nula no pico)")
        # Gatilho 6 (B4-1.p2): reta tangente (±0,55 u) tocando a conta da inclinação máxima, marcada com ponto turquesa
        self.b()

        def tang():
            xb = xt_conta()
            if xb is None:
                return None
            dx = 0.1
            slp = float((fo.y(np.array([xb + dx]))[0] - fo.y(np.array([xb - dx]))[0]) / (2 * dx))
            return cd.pt(xb), slp
        tg = Line(P3(0, 0), P3(1, 0), stroke_width=2.2, color=WH)
        tg._tang = True
        dot = Dot(P3(0, 0), radius=0.08, color=TURQ)
        r_tg = Fm(dydx(), size=22, caneta=False)
        r_tg._coluna = False

        def up_tg(m):
            r_ = tang()
            if r_ is None:
                m.set_stroke(opacity=0.0)
                dot.set_opacity(0.0)
                r_tg.set_opacity(0.0)
                return
            p, slp = r_
            d = np.array([1.0, slp, 0.0]) / math.hypot(1.0, slp)
            m.put_start_and_end_on(p - 0.55 * d, p + 0.55 * d)
            m.set_stroke(WH, 2.2, 1.0)
            dot.move_to(p).set_opacity(1.0)
            r_tg.move_to(p + P3(-0.95, 0.50)).set_opacity(1.0)
        tg.add_updater(up_tg)
        up_tg(tg)
        self.add(tg, dot, r_tg)
        self.degrau("B4-1.p2", "reta tangente branca em x = pico + b/√3, inclinação −0,325, na conta com ponto turquesa")
        # Gatilho 7 (B4-1.6): |f′|máx e MÁXIMO no mesmo gatilho
        self.b()
        l6 = Lc([("|", WH), ("f'", X), (r"|_{\mathrm{m\acute{a}x}}=9", WH), ("A", X), (r"/(8\sqrt{3}\,", WH), ("b", GEO), (")=0{,}325", WH)], LIN[5])
        l7 = Lc([("@MÁXIMO:", GEO), vy_, r"=1{,}0\ \mathrm{m/s}\cdot 0{,}325=0{,}33\ \mathrm{m/s}"], LIN[6])
        self.escs(l6, l7)
        self.degrau("B4-1.6", "|f′|máx = 9A/(8√3 b) = 0,325 · MÁXIMO: v_y = 1,0 m/s · 0,325 = 0,33 m/s")
        self.marca_t(fo, 0.6, "19_B4-1_conta_e_onda")
        if tang():
            print(f"[marca-t] tangente: inclinação {tang()[1]:+.4f}")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════ B4-2 · A CORDA DE VINTE METROS (alvo 20 v3) ═══════════════════
    def b42(self):
        self.an("B4-2")
        YF, SX, SY = 2.0, 0.33, 6.6
        rel = Relogio(self).liga(de=0.0)
        ht = h_torta(0.20, 0.5, 1.5)
        fo = FonteCiclo(self, rel, ht, v=10.0, T0=1e9, play=1.7, hold=1.7)
        cd = CordaV(self, fo, xm=XM, yf=YF, Lm=20.0, sx=SX, sy=SY, passo=0.5, r=0.05, fade=0.0, nome="B4-2 corda 20 m")
        poste = Rectangle(width=0.14, height=1.4).set_fill(STEEL, 1).set_stroke(STEEL, 1).move_to(P3(-0.33, 2.1))
        r_po = tx("POSTE", -0.33, 3.05, size=15, cor=GEO, bold=False, minimo=17.0)
        r_amp = tx("ALTURA AMPLIADA 20×", -3.7, 0.25, size=15, cor=GEO, bold=False, minimo=17.0)
        reg = regua_m(XM, 1.0, 20.0, passo=5.0, sx=SX)
        for m in (r_po, r_amp):
            m._coluna = False
        self.add(cd)
        self.titulo(TITULOS["B4-2"], rt=0.6, extra=tuple(nasce_corda(self, cd)) + (DrawBorderThenFill(poste),))
        self.play(*E(reg, ritmo=0.3), run_time=0.6)
        self.pena(r_po, r_amp, ritmo=0.35)
        pm = PainelG(-7.0, -3.0, 4.0, 1.5, passo=0.5, rot_x="t", roty=(("y", X), (r"(0,\,", WH), ("t", WH), (")", WH)),
                     marcas=((0.5, "0,5"), (1.0, "1"), (1.5, "1,5"), (2.0, "2")), sx=2.0, titulo="MÃO", tit_xy=(-5.0, -1.2))
        Y = [2.5 - 0.58 * k for k in range(11)]
        # Gatilho 0 (B4-2.1)
        self.b()
        a1 = Lc([mu_, r"=2/20=0{,}100\ \mathrm{kg/m}"], Y[0])
        b1 = Lc([v_, "=", RZ([r"10/0{,}100"]), "=", RZ(["100"]), r"=10{,}0\ \mathrm{m/s}"], Y[1])
        self.escs(a1, b1)
        self.degrau("B4-2.1", "μ = 2/20 = 0,100 kg/m · v = √(10/0,100) = √100 = 10,0 m/s")
        # Gatilho 1 (B4-2.p1): painel MÃO; o laço da corda começa (a mão sobe 10 cm em 0,5 s e desce em 1,0 s)
        self.b()
        T_p2 = self.tq(3)
        T0 = T_p2 - 1.7 - 3.4 * math.floor((T_p2 - 1.7 - (self.tc() + 0.3)) / 3.4)
        fo.T0 = rel() + (T0 - self.tc())
        print(f"[corda20] {self.lote} laço desde {T0:.2f} s do lote (1,7 s rodando + 1,7 s parado); 1º alvo parado em {T_p2:.2f} s")
        self.play(*entra_painel(pm), run_time=0.9)
        cmao = pm.curva(lambda tt: float(ht(np.array([tt]))[0]), lambda: fo.tau(), 12.0, 2.0)
        cur = pm.cursor(lambda: fo.tau(), 2.0)
        self.add(cmao, cur)
        self.degrau("B4-2.p1", "mão sobe 10 cm em 0,5 s e desce em 1,0 s; painel MÃO pelo cursor; a corda roda em laço")
        # Gatilho 2 (B4-2.2)
        self.b()
        a2 = Lc([("@MÃO: SOBE A", WH), r"0{,}20\ \mathrm{m/s}", ("@POR", WH), r"0{,}5\ \mathrm{s}"], Y[2])
        b2 = Lc([("@DESCE A", WH), r"0{,}10\ \mathrm{m/s}", ("@POR", WH), r"1{,}0\ \mathrm{s}"], Y[3])
        self.escs(a2, b2)
        self.degrau("B4-2.2", "mão: sobe a 0,20 m/s por 0,5 s · desce a 0,10 m/s por 1,0 s")
        # Gatilho 3 (B4-2.p2): a corda para 1,7 s em t = 1,7 s (laço de 3,4 s): marcas 2/12/17 m e setas v_y (razão 2 : 1)
        self.b()
        P = lambda xm_: float(cd.X(xm_))
        t_ref = 1.7
        marcas = VGroup()
        for xx, lb in ((2, "2 m"), (12, "12 m"), (17, "17 m")):
            yy = float(cd.Y(ht(np.array([t_ref - xx / 10.0]))[0]))
            yl_ = {2: 2.45, 12: 3.05, 17: 2.85}[xx]        # final: cada rótulo logo acima da sua linha (≤ 30 px), acima das setas v_y
            marcas.add(tracejado((P(xx), 1.1), (P(xx), yl_ - 0.22), GEO, 1.4, 0.8, dash=0.08))
            t_ = tx(lb, P(xx), yl_, size=15, cor=WH, minimo=17.0)
            t_._coluna = False
            marcas.add(t_)
        for xx in (13.5, 15.0, 16.5, 4.0, 7.0, 10.0):
            vy = float((ht(np.array([t_ref + 1e-3 - xx / 10.0]))[0] - ht(np.array([t_ref - 1e-3 - xx / 10.0]))[0]) / 2e-3)
            yb = float(cd.Y(ht(np.array([t_ref - xx / 10.0]))[0]))
            s_ = np.sign(vy)
            marcas.add(seta((P(xx), yb + 0.09 * s_), (P(xx), yb + 0.09 * s_ + 2.0 * vy), VY, w=2.2, ponta=0.13, larg=0.11))
            print(f"[corda20] v_y({xx:g} m) = {vy:+.3f} m/s")

        def up_marcas(m):
            a_ = fo.mark_alfa()
            for ch in m:
                if isinstance(ch, SetaF):
                    ch.haste.set_stroke(opacity=a_)
                    ch.cab.set_fill(opacity=a_).set_stroke(opacity=a_)
                elif hasattr(ch, "_txt"):
                    ch.set_opacity(a_)
                else:
                    ch.set_stroke(opacity=0.8 * a_)
        marcas.add_updater(up_marcas)
        up_marcas(marcas)
        self.add(marcas)
        self.degrau("B4-2.p2", "a corda para 1,7 s em t = 1,7 s (laço de 3,4 s): frente 17 m, pico 12 m, cauda 2,0 m; setas v_y 2 : 1")
        # Gatilho 4 (B4-2.3)
        self.b()
        l3 = Lc([("@FRENTE:", GEO), x_, r"=10{,}0\cdot 1{,}7=17\ \mathrm{m}"], Y[4])
        self.esc(l3)
        self.degrau("B4-2.3", "frente: x = 10,0 · 1,7 = 17 m")
        # Gatilho 5 (B4-2.4)
        self.b()
        a4 = Lc([("@PICO:", GEO), r"10{,}0\cdot(1{,}7-0{,}5)=12\ \mathrm{m}"], Y[5])
        b4 = Lc([("@CAUDA:", GEO), r"10{,}0\cdot(1{,}7-1{,}5)=2{,}0\ \mathrm{m}"], Y[6])
        self.escs(a4, b4)
        self.degrau("B4-2.4", "pico: 10,0 · (1,7 − 0,5) = 12 m · cauda: 10,0 · (1,7 − 1,5) = 2,0 m")
        # Gatilho 6 (B4-2.5)
        self.b()
        a5 = Lc([("@FRENTE:", GEO)] + dydx() + [r"=-0{,}10/5=-0{,}020"], Y[7])
        b5 = Lc([r"\rightarrow\ ", vy_, r"=+0{,}20\ \mathrm{m/s}"], Y[8], x=COLX + 0.35)
        self.escs(a5, b5)
        ck5 = check_vec(b5.get_right()[0] + 0.3, Y[8] - 0.02, s=0.22)
        self.play(Create(ck5), run_time=0.35)
        self.degrau("B4-2.5", "frente: ∂y/∂x = −0,10/5 = −0,020 → v_y = +0,20 m/s ✓")
        # Gatilho 7 (B4-2.6)
        self.b()
        a6 = Lc([("@TRÁS:", GEO)] + dydx() + [r"=+0{,}10/10=+0{,}010"], Y[9])
        b6 = Lc([r"\rightarrow\ ", vy_, r"=-0{,}10\ \mathrm{m/s}"], Y[10], x=COLX + 0.35)
        self.escs(a6, b6, reserva=0.6)
        ck6 = check_vec(b6.get_right()[0] + 0.3, Y[10] - 0.02, s=0.22)
        self.play(Create(ck6), run_time=0.35)
        self.degrau("B4-2.6", "trás: ∂y/∂x = +0,10/10 = +0,010 → v_y = −0,10 m/s ✓")
        # marca: instante parado (hold) mais próximo do fim da âncora (fase 2,3 s do ciclo)
        n = math.ceil((self.tc() - T0 - 2.3) / 3.4)
        tm = T0 + 2.3 + 3.4 * n
        if tm > self.alvo / FPS - 0.6:
            tm -= 3.4
        self.ate_t(round(tm * FPS) / FPS)
        self.marca("20_B4-2_corda_20m")
        self.ate_t(self.alvo / FPS - 0.5)
        self.fecha_ancora(antes=0.45)
