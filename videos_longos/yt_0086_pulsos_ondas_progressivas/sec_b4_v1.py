"""yt_0086 · PB4 = B4-1 a conta e a onda · B4-2 a corda de vinte metros (alvos 19–20)."""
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

    # ═══════════════════ B4-1 · A CONTA E A ONDA (alvo 19) ═══════════════════
    def b41(self):
        self.an("B4-1")
        YF = 1.4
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
        self.palco("B4-1 corda (fio em 1,4) + seta v em y = 2,65", self.t, self.t, 0, 0)
        # Gatilho 0 (B4-1.1) + nota da derivada parcial
        self.b()
        l1 = Lc([vy_, "=", r"\partial", y_, r"/\partial", "t"], LIN[0])
        nota = linha([(r"\partial", GEO), ("@: DERIVADA PARCIAL (O OUTRO FICA PARADO)", GEO)], size=24, tsize=13.0)
        poe_em(nota, -3.7, -0.6, "center")
        nota._coluna = False
        r1 = self.ritmo_ate(l1, nota, extra_t=0.3)
        self.pena(l1, ritmo=r1)
        self.pena(nota, ritmo=r1)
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
        # Gatilho 5 (B4-1.p1): setas v_y em cada conta (1,6 u por m/s)
        self.b()

        def vy_de(xx):
            dt = 1e-3
            t = rel()
            return float((fo.y(np.array([xx]), t + dt)[0] - fo.y(np.array([xx]), t - dt)[0]) / (2 * dt))
        setas = VGroup()
        for xc_ in cd.xc:
            def f(xc_=xc_):
                vy = vy_de(xc_)
                if abs(vy) <= 0.03:
                    return None
                p = cd.pt(xc_)
                s_ = np.sign(vy)
                return ((p[0], p[1] + 0.1 * s_), (p[0], p[1] + 0.1 * s_ + 1.6 * vy))
            setas.add(SetaViva(f, VY, w=2.2, ponta=0.13, larg=0.11))
        self.play(*[Create(s_) for s_ in setas], run_time=0.6)
        self.degrau("B4-1.p1", "setas v_y = −v f′(x − v t) em cada conta (1,6 u por m/s; nula no pico)")
        # Gatilho 6 (B4-1.p2): reta tangente presa ao ponto de inclinação máxima da frente
        self.b()

        def tang():
            xt = fo.pico() + B_P / math.sqrt(3)
            if not (0.25 < xt < LM - 0.15) or fo.tdisp() < -0.2:
                return None
            dx = 1e-3
            slp = float((fo.y(np.array([xt + dx]))[0] - fo.y(np.array([xt - dx]))[0]) / (2 * dx))
            p = cd.pt(xt)
            return p, slp
        tg = Line(P3(0, 0), P3(1, 0), stroke_width=2.2, color=WH)
        r_tg = Fm(dydx(), size=22, caneta=False)
        r_tg._coluna = False

        def up_tg(m):
            r_ = tang()
            if r_ is None:
                m.set_stroke(opacity=0.0)
                r_tg.set_opacity(0.0)
                return
            p, slp = r_
            d = np.array([1.0, slp, 0.0]) / math.hypot(1.0, slp)
            m.put_start_and_end_on(p - 0.9 * d, p + 0.9 * d)
            m.set_stroke(WH, 2.2, 1.0)
            r_tg.move_to(p + P3(0.85, -0.62)).set_opacity(1.0)
        tg.add_updater(up_tg)
        up_tg(tg)
        self.add(tg, r_tg)
        self.degrau("B4-1.p2", "reta tangente branca em x = pico + b/√3, inclinação −0,325")
        # Gatilho 7 (B4-1.6)
        self.b()
        l6 = Lc([("@MÁXIMO:", GEO), r"1{,}0\ \mathrm{m/s}\cdot 0{,}325=0{,}33\ \mathrm{m/s}"], LIN[5])
        self.esc(l6)
        self.degrau("B4-1.6", "máximo: 1,0 m/s · 0,325 = 0,33 m/s")
        self.marca_t(fo, 0.6, "19_B4-1_conta_e_onda")
        if tang():
            print(f"[marca-t] tangente: inclinação {tang()[1]:+.4f}")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════ B4-2 · A CORDA DE VINTE METROS (alvo 20) ═══════════════════
    def b42(self):
        self.an("B4-2")
        YF, SX, SY = 1.6, 0.33, 6.6
        rel = Relogio(self).liga(de=0.0)
        fo = Fonte(self, v=10.0, rel=rel)
        cd = CordaV(self, fo, xm=XM, yf=YF, Lm=20.0, sx=SX, sy=SY, passo=0.5, r=0.05, fade=0.0, nome="B4-2 corda 20 m")
        poste = Rectangle(width=0.14, height=1.4).set_fill(STEEL, 1).set_stroke(STEEL, 1).move_to(P3(-0.33, 1.7))
        r_po = tx("POSTE", -0.33, 2.65, size=15, cor=GEO, bold=False, minimo=17.0)
        r_amp = tx("ALTURA AMPLIADA 20×", -3.7, 3.1, size=15, cor=GEO, bold=False, minimo=17.0)
        reg = regua_m(XM, 0.95, 20.0, passo=5.0, sx=SX)
        for m in (r_po, r_amp):
            m._coluna = False
        self.add(cd)
        self.titulo(TITULOS["B4-2"], rt=0.6, extra=tuple(nasce_corda(self, cd)) + (DrawBorderThenFill(poste),))
        self.play(*E(reg, ritmo=0.3), run_time=0.6)
        self.pena(r_po, r_amp, ritmo=0.35)
        pm = PainelG(-6.6, -3.1, 4.0, 1.5, passo=0.5, rot_x="t", roty=(("y", X), (r"(0,\,", WH), ("t", WH), (")", WH)),
                     marcas=((0.5, "0,5"), (1.0, "1"), (1.5, "1,5"), (2.0, "2")), sx=2.0, titulo="MÃO", tit_xy=(-4.6, -1.1))
        Y7 = [2.5, 1.75, 1.0, 0.25, -0.5, -1.25, -2.0]
        # Gatilho 0 (B4-2.1)
        self.b()
        a1 = Lc([mu_, r"=2/20=0{,}100\ \mathrm{kg/m}"], Y7[0])
        b1 = Lc([v_, "=", RZ([r"10/0{,}100"]), "=", RZ(["100"]), r"=10{,}0\ \mathrm{m/s}"], Y7[1])
        self.escs(a1, b1)
        self.degrau("B4-2.1", "μ = 2/20 = 0,100 kg/m · v = √(10/0,100) = √100 = 10,0 m/s")
        # Gatilho 1 (B4-2.p1): painel MÃO; o pulso sai em t0 = (congelamento) − 1,7 s
        self.b()
        T_p2 = self.tq(3)
        t0 = max(rel() + (T_p2 - self.tc()) - 1.7, rel() + 0.3)
        ht = h_torta(0.20, 0.5, 1.5)
        fo.add(t0, ht, T0=t0)
        print(f"[corda20] {self.lote} mão em t0 = {t0:.2f}; congela em {t0 + 1.7:.2f}")
        self.play(*entra_painel(pm), run_time=0.9)
        cmao = pm.curva(lambda tt: float(ht(np.array([tt]))[0]), lambda: rel() - t0, 12.0, 2.0)
        cur = pm.cursor(lambda: rel() - t0, 2.0)
        self.add(cmao, cur)
        self.degrau("B4-2.p1", "mão sobe 10 cm em 0,5 s; painel MÃO pelo cursor")
        # Gatilho 2 (B4-2.2)
        self.b()
        a2 = Lc([("@MÃO: SOBE A", WH), r"0{,}20\ \mathrm{m/s}", ("@POR", WH), r"0{,}5\ \mathrm{s}"], Y7[2])
        b2 = Lc([("@DESCE A", WH), r"0{,}10\ \mathrm{m/s}", ("@POR", WH), r"1{,}0\ \mathrm{s}"], Y7[3])
        self.escs(a2, b2)
        self.degrau("B4-2.2", "mão: sobe a 0,20 m/s por 0,5 s · desce a 0,10 m/s por 1,0 s")
        # Gatilho 3 (B4-2.p2): congela em t = 1,7 s
        self.b()
        self.congela(fo, t0 + 1.7)
        P = lambda xm_: float(cd.X(xm_))
        marcas = VGroup()
        for xx, lb in ((2, "2 m"), (12, "12 m"), (17, "17 m")):
            yy = float(cd.Y(fo.y(np.array([float(xx)]))[0]))
            marcas.add(tracejado((P(xx), 1.05), (P(xx), max(yy, YF) + 0.12), GEO, 1.4, 0.8, dash=0.08))
            t_ = tx(lb, P(xx), 2.62, size=15, cor=WH, minimo=17.0)
            t_._coluna = False
            marcas.add(t_)
        setas = VGroup()
        for xx in (13.0, 14.5, 16.0, 4.0, 7.0, 10.0):
            dt = 1e-3
            vy = float((fo.y(np.array([xx]), t0 + 1.7 + dt)[0] - fo.y(np.array([xx]), t0 + 1.7 - dt)[0]) / (2 * dt))
            p = cd.pt(xx)
            s_ = np.sign(vy)
            setas.add(seta((p[0], p[1] + 0.09 * s_), (p[0], p[1] + 0.09 * s_ + 2.0 * vy), VY, w=2.2, ponta=0.13, larg=0.11))
            print(f"[corda20] v_y({xx:g} m) = {vy:+.3f} m/s")
        self.play(*E(*[m for m in marcas if not hasattr(m, "_txt")], ritmo=0.4), *[Create(s_) for s_ in setas], run_time=0.8)
        self.pena(*[m for m in marcas if hasattr(m, "_txt")], ritmo=0.35)
        self.degrau("B4-2.p2", "congela em 1,7 s: frente 17 m, pico 12 m, cauda 2,0 m; setas v_y 2 : 1")
        # Gatilho 4 (B4-2.3)
        self.b()
        l3 = Lc([("@FRENTE:", GEO), x_, r"=10{,}0\cdot 1{,}7=17\ \mathrm{m}"], Y7[4])
        self.esc(l3)
        self.degrau("B4-2.3", "frente: x = 10,0 · 1,7 = 17 m")
        # Gatilho 5 (B4-2.4)
        self.b()
        a4 = Lc([("@PICO:", GEO), r"10{,}0\cdot(1{,}7-0{,}5)=12\ \mathrm{m}"], Y7[5])
        b4 = Lc([("@CAUDA:", GEO), r"10{,}0\cdot(1{,}7-1{,}5)=2{,}0\ \mathrm{m}"], Y7[6])
        self.escs(a4, b4)
        self.degrau("B4-2.4", "pico: 10,0 · (1,7 − 0,5) = 12 m · cauda: 10,0 · (1,7 − 1,5) = 2,0 m")
        # Gatilho 6 (B4-2.5): rolagem — B4-2.1 e B4-2.2 sobem e somem; ficam B4-2.3 e B4-2.4 no topo
        self.b()
        velhas = [a1, b1, a2, b2]
        ficam = [l3, a4, b4]
        self.play(*[m.animate.shift(UP * 3.0).set_opacity(0.0) for m in velhas], *[m.animate.shift(UP * 3.0) for m in ficam], run_time=0.7)
        self.remove(*velhas)
        self.ponte_log("rolagem da coluna: B4-2.1 e B4-2.2 saem; B4-2.3 e B4-2.4 sobem para o topo")
        a5 = Lc([("@FRENTE:", GEO)] + dydx() + [r"=-0{,}10/5=-0{,}020"], Y7[3])
        b5 = Lc([r"\rightarrow\ ", vy_, r"=+0{,}20\ \mathrm{m/s}"], Y7[4], x=COLX + 0.35)
        self.escs(a5, b5)
        ck5 = check_vec(b5.get_right()[0] + 0.3, Y7[4] - 0.02, s=0.22)
        self.play(Create(ck5), run_time=0.35)
        self.degrau("B4-2.5", "frente: ∂y/∂x = −0,10/5 = −0,020 → v_y = +0,20 m/s ✓")
        # Gatilho 7 (B4-2.6)
        self.b()
        a6 = Lc([("@TRÁS:", GEO)] + dydx() + [r"=+0{,}10/10=+0{,}010"], Y7[5])
        b6 = Lc([r"\rightarrow\ ", vy_, r"=-0{,}10\ \mathrm{m/s}"], Y7[6], x=COLX + 0.35)
        self.escs(a6, b6, reserva=0.6)
        ck6 = check_vec(b6.get_right()[0] + 0.3, Y7[6] - 0.02, s=0.22)
        self.play(Create(ck6), run_time=0.35)
        self.degrau("B4-2.6", "trás: ∂y/∂x = +0,10/10 = +0,010 → v_y = −0,10 m/s ✓")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("20_B4-2_corda_20m")
        self.fecha_ancora(antes=0.45)
