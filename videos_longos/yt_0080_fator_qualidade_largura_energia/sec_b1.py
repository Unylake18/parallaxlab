"""yt_0080 · PB1 = B1-1 balanço de energia · B1-2 médias · B1-3 amortecedor · B1-4 motor · B1-5 instante a instante ·
B1-6 curva da potência (alvos 06–11)."""
from u80 import *  # noqa: F401,F403

LS = [2.25, 1.5, 0.75, 0.0, -0.75, -1.5, -2.25, -3.0]     # linhas da coluna com selo em +3,05

# peças coloridas recorrentes
m_, k_, b_, F_, F0_, v_, a_, x_, A_ = ("m", MAS), ("k", KM), ("b", HEAT), ("F", FC), ("F_0", FC), ("v", VEL), ("a", ACC), ("x", X), ("A", X)
w_, w0_, d_ = (W, VEL), (W_0, VEL), (r"\delta", ANG)
P_EQTOP = [m_, a_, "+", b_, v_, "+", k_, x_, "=", F_]


def ig_res():
    return integ_estac(W0, B_AGUA, tmax=200.0, nome="água ω₀ D=2cm")


class PB1(Base):
    ANTES = "COMO VOCÊ VIU NO ENSINO MÉDIO"

    def corpo(self):
        self.b11()
        self.b12()
        self.b13()
        self.b14()
        self.b15()
        self.b16()

    # ═══════════════════════════════════════════════════════════════════════
    # B1-1 · PARA ONDE VAI A ENERGIA (alvo 06)
    # ═══════════════════════════════════════════════════════════════════════
    def b11(self):
        self.an("B1-1")
        ig = ig_res()
        bc, ap, rots = bancada_viva(self, 0.0, ig, nome="B1-1 água ω₀", rot_liq="baixo", kb=True)
        SF = 2.0       # u por N
        gs = ValueTracker(0.0)    # as setas crescem do bloco na entrada

        def fF():
            x0 = bc.xbloco()
            return ((x0, 1.15), (x0 + gs.get_value() * SF * ig.forca(bc.tau()), 1.15))

        def fB():
            x0 = bc.xbloco()
            return ((x0, 1.65), (x0 - gs.get_value() * SF * B_AGUA * ig.v(bc.tau()), 1.65))
        sF = SetaViva(fF, FC, w=3.2, ponta=0.17, larg=0.14)
        sB = SetaViva(fB, HEAT, w=3.2, ponta=0.17, larg=0.14)
        rF = Fm([F_], size=26, caneta=False)
        rF.add_updater(lambda m: m.move_to(P3(max(bc.xbloco(), fF()[1][0]) + 0.28, 1.15)))
        rB = Fm([("-", HEAT), b_, v_], size=26, caneta=False)
        rB.add_updater(lambda m: m.move_to(P3(max(bc.xbloco(), fB()[1][0]) + 0.45, 1.65)))
        Emax = 0.25 / 0.92
        med = Medidor(-1.2, 1.0, 1.6, [(lambda: ig.energia(bc.tau()) / Emax, WH)], op_fill=0.0, rot=None)
        labE = Fm([("E", WH)], size=26, caneta=False).move_to(P3(-1.2, 2.84))
        eqtop = Fm(P_EQTOP, size=26)
        poe_em(eqtop, 4.0, 3.05 - 0.10, "center")
        eqtop._coluna = False
        self.add(rots, gs, sF, sB)
        self.titulo("PARA ONDE VAI A ENERGIA", rt=0.7, extra=(ap.ver(), FadeIn(med), med.op.animate.set_value(0.22), gs.animate.set_value(1.0),
                                                         *E(rots, ritmo=0.4), *E(rF, rB, ritmo=0.4)))
        self.escreve(eqtop, voos=[(bc.lm, I(P_EQTOP, 0)), (bc.lb, I(P_EQTOP, 3)), (bc.lk, I(P_EQTOP, 6))], ritmo=0.5,
                     nota="m, b, k da bancada")

        # Gatilho 0 (B1-1.1)
        self.b()
        p1 = ["E", "=", HALF, m_, v_, "^2", "+", HALF, k_, x_, "^2"]
        l1 = col(0, p1)
        self.esc(l1)
        self.degrau("B1-1.1", "E = ½mv² + ½kx²")

        # Gatilho 1 (B1-1.2)
        self.b()
        p2 = ["dE/dt", "=", m_, v_, a_, "+", k_, x_, v_]
        l2 = col(1, p2)
        self.esc(l2)
        self.degrau("B1-1.2", "derivada: regra da cadeia")

        # Gatilho 2 (B1-1.3): v sai como fator comum (glyph map)
        self.b()
        p3 = ["dE/dt", "=", v_, "(", m_, a_, "+", k_, x_, ")"]
        l3 = col(2, p3)
        mp = [(I(p2, 0), I(p3, 0)), (I(p2, 1), I(p3, 1)), (I(p2, 3, 8), I(p3, 2)), (I(p2, 2), I(p3, 4)), (I(p2, 4), I(p3, 5)),
              (I(p2, 5), I(p3, 6)), (I(p2, 6), I(p3, 7)), (I(p2, 7), I(p3, 8))]
        self.gm("B1-1.2→1.3 v em evidência", l2, l3, mp, rt=1.3, copia=True)
        self.degrau("B1-1.3", "v em evidência")

        # Gatilho 3 (B1-1.4): voa da equação do topo; −b v atravessa a igualdade
        self.b()
        p4 = [m_, a_, "+", k_, x_, "=", F_, "-", b_, v_]
        l4 = col(3, p4)
        mp = [(I(P_EQTOP, 0), I(p4, 0)), (I(P_EQTOP, 1), I(p4, 1)), (I(P_EQTOP, 5), I(p4, 2)), (I(P_EQTOP, 6), I(p4, 3)),
              (I(P_EQTOP, 7), I(p4, 4)), (I(P_EQTOP, 8), I(p4, 5)), (I(P_EQTOP, 9), I(p4, 6)), (I(P_EQTOP, 2), I(p4, 7)),
              (I(P_EQTOP, 3), I(p4, 8)), (I(P_EQTOP, 4), I(p4, 9))]
        self.gm("B1-1.4 voa do topo; −bv atravessa", eqtop, l4, mp, rt=1.6, copia=True)
        self.degrau("B1-1.4", "da equação do movimento: ma + kx = F − bv")

        # Gatilho 4 (B1-1.5)
        self.b()
        p5 = ["dE/dt", "=", ("F", KC), ("v", KC), "-", b_, v_, "^2"]
        l5 = col(4, p5)
        self.esc(l5, rmax=2.0)
        g = l5[0]
        fv = VGroup(*[g[i] for i in I(p5, 2, 3)])
        bv = VGroup(*[g[i] for i in I(p5, 5, 6, 7)])
        y0 = l5.get_bottom()[1] - 0.12
        c1 = chave_h(fv.get_left()[0] - 0.05, fv.get_right()[0] + 0.05, y0, KC)
        c2 = chave_h(bv.get_left()[0] - 0.05, bv.get_right()[0] + 0.05, y0, HEAT)
        c1.add(tx("MOTOR", fv.get_center()[0] + 0.15, y0 - 0.44, size=15, cor=KC, ha="right"))
        c2.add(tx("AMORTECEDOR", bv.get_center()[0] - 0.12, y0 - 0.44, size=15, cor=HEAT, ha="left"))
        self.play(*E(c1, c2, ritmo=0.45), run_time=1.0)
        self.degrau("B1-1.5", "dE/dt = Fv − bv²")

        # Gatilho 5 (B1-1.p1): olha o medidor — a barra acende
        self.b()
        self.play(med.op.animate.set_value(0.92), *E(labE, ritmo=0.5), run_time=0.8)
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("06_B1-1_balanco_energia")
        print(f"[din] B1-1 E no ritmo: {min(ig.energia(t) for t in np.linspace(10, 60, 2000)):.5f}…"
              f"{max(ig.energia(t) for t in np.linspace(10, 60, 2000)):.5f} J")
        self.fecha_ancora()

    # ═══════════════════════════════════════════════════════════════════════
    # B1-2 · A MÉDIA DE UM CICLO (alvo 07)
    # ═══════════════════════════════════════════════════════════════════════
    def b12(self):
        self.an("B1-2")
        T = T0
        sx, sy = 6.0 / (2 * T), 2.0
        O1, O2 = (-7.0, 0.0), (-7.0, -2.0)
        e1 = painel_eixos(*O1, 6.3, 2.4, hneg=0.0, rot_x="t", roty=None)
        e2 = painel_eixos(*O2, 6.3, 1.2, hneg=1.2, rot_x="t", roty=None)
        r1 = Rel(self, taxa=0.5, tmax=2 * T)
        c_cos = curva_t(lambda t: math.cos(W0 * t) ** 2, r1, *O1, sx, sy, VEL, 2 * T, w=3.4)
        c_sen = curva_t(lambda t: math.sin(W0 * t) ** 2, r1, *O1, sx, sy, AMB2, 2 * T, w=3.4)
        lc = rot([(r"\cos^2", VEL), (W, VEL), ("t", VEL)], -6.3, 2.62, size=24)
        ls = rot([(SEN + "^2", AMB2), (W, AMB2), ("t", AMB2)], -4.6, 2.62, size=24)
        meio = tracejado((-7, 1.0), (-1.0, 1.0), WH, 1.6, 0.8)
        lm = rot([(HALF, WH)], -0.7, 1.0, size=24)
        self.add(c_cos, c_sen)
        self.titulo("A MÉDIA DE UM CICLO", rt=0.7, extra=(*E(e1, ritmo=0.35),))
        r1.liga()
        self.play(*E(lc, ls, ritmo=0.45), run_time=1.0)

        # Gatilho 0 (B1-2.1)
        self.b()
        l1 = col(0, [(r"\cos^2", WH), w_, "t", "+", SEN + "^2", w_, "t", "=", "1"])
        self.esc(l1)
        # cursor t: em cada instante o ponto violeta (cos²) e o âmbar (sen²) somam 1
        t0c = self.tc()
        tcur = lambda: T * (1 - math.cos(2 * math.pi * (self.tc() - t0c) / 9.0))     # noqa: E731
        cl = Line(P3(O1[0], O1[1]), P3(O1[0], O1[1] + sy), stroke_width=1.3, color=WH).set_stroke(opacity=0.5)
        cl.add_updater(lambda m: m.put_start_and_end_on(P3(O1[0] + tcur() * sx, O1[1]), P3(O1[0] + tcur() * sx, O1[1] + sy)))
        dc = Dot(radius=0.06, color=VEL).set_z_index(6)
        dc.add_updater(lambda m: m.move_to(P3(O1[0] + tcur() * sx, O1[1] + math.cos(W0 * tcur()) ** 2 * sy)))
        ds = Dot(radius=0.06, color=AMB2).set_z_index(6)
        ds.add_updater(lambda m: m.move_to(P3(O1[0] + tcur() * sx, O1[1] + math.sin(W0 * tcur()) ** 2 * sy)))
        self.add(cl, dc, ds)
        self.play(FadeIn(cl), FadeIn(dc), FadeIn(ds), run_time=0.4)
        self.degrau("B1-2.1", "cos² + sen² = 1")

        # Gatilho 1 (B1-2.2)
        self.b()
        p2 = [r"\langle", r"\cos^2", w_, "t", r"\rangle", "=", r"\langle", SEN + "^2", w_, "t", r"\rangle", "=", HALF]
        l2 = col(1, p2)
        self.play(Create(meio), *E(lm, ritmo=0.4), run_time=0.7)
        self.esc(l2)
        self.degrau("B1-2.2", "médias iguais e somam 1 ⇒ ½")

        # Gatilho 2 (B1-2.p1): as sobras de cima descem e encaixam nos buracos
        self.b()
        caps, alvos = [], []
        for c in (0.0, T / 2, T, 1.5 * T, 2 * T):
            t0_, t1_ = max(0.0, c - T / 8), min(2 * T, c + T / 8)
            ts = np.linspace(t0_, t1_, 40)
            ys = np.cos(W0 * ts) ** 2
            xs_c = list(O1[0] + ts * sx) + list(O1[0] + ts[::-1] * sx)
            ys_c = list(O1[1] + ys * sy) + [O1[1] + 0.5 * sy] * len(ts)
            tt = ts + T / 4
            if tt[0] >= 2 * T - 1e-9:
                tt = tt - 2 * T
            xs_a = list(O1[0] + tt * sx) + list(O1[0] + tt[::-1] * sx)
            ys_a = list(O1[1] + (1 - ys) * sy) + [O1[1] + 0.5 * sy] * len(ts)
            caps.append(poligono(xs_c, ys_c, VEL, 0.22))
            alvos.append(poligono(xs_a, ys_a, VEL, 0.22))
        self.play(*[FadeIn(cp) for cp in caps], run_time=0.6)
        self.play(*[Transform(cp, al) for cp, al in zip(caps, alvos)], run_time=2.0, rate_func=smooth)
        self.degrau("B1-2.p1", "as sobras de cima encaixam nos buracos: faixa reta em ½")

        # Gatilho 3 (B1-2.3): sen cos = ½ sen 2ωt + painel de baixo
        self.b()
        r2 = Rel(self, taxa=0.5, tmax=2 * T)
        f2 = lambda t: math.sin(W0 * t) * math.cos(W0 * t)    # noqa: E731
        c2 = curva_t(f2, r2, *O2, sx, sy, HEAT, 2 * T, w=3.4)
        l2c = rot([(SEN, HEAT), (W, HEAT), ("t", HEAT), (r"\cos", HEAT), (W, HEAT), ("t", HEAT)], -5.6, -0.55, size=24)
        self.add(c2)
        r2.liga()
        self.play(*E(e2, ritmo=0.35), *E(l2c, ritmo=0.45), run_time=0.9)
        l3 = col(2, [SEN, w_, "t", r"\cos", w_, "t", "=", HALF, SEN, "2", w_, "t"])
        self.esc(l3)
        self.degrau("B1-2.3", "sen cos = ½ sen 2ωt")
        ts = np.linspace(0, 2 * T, 400)
        ys = np.array([f2(t) for t in ts])
        apos = poligono(list(O2[0] + ts * sx) + [O2[0] + 2 * T * sx, O2[0]], list(O2[1] + np.maximum(ys, 0) * sy) + [O2[1], O2[1]], HEAT, 0.2)
        aneg = poligono(list(O2[0] + ts * sx) + [O2[0] + 2 * T * sx, O2[0]], list(O2[1] + np.minimum(ys, 0) * sy) + [O2[1], O2[1]], HEAT, 0.2)
        mais = rot([("+", WH)], O2[0] + T / 8 * sx, O2[1] + 0.32, size=26)
        menos = rot([("-", WH)], O2[0] + 3 * T / 8 * sx, O2[1] - 0.32, size=26)

        # Gatilho 4 (B1-2.4)
        self.b()
        self.play(FadeIn(apos), FadeIn(aneg), *E(mais, menos, ritmo=0.4), run_time=0.8)
        l4 = col(3, [r"\langle", SEN, w_, "t", r"\cos", w_, "t", r"\rangle", "=", "0"])
        self.esc(l4)
        self.degrau("B1-2.4", "média do produto cruzado = 0")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("07_B1-2_medias")
        self.fecha_ancora()

    # ═══════════════════════════════════════════════════════════════════════
    # B1-3 · QUANTO O AMORTECEDOR QUEIMA (alvo 08)
    # ═══════════════════════════════════════════════════════════════════════
    def b13(self):
        self.an("B1-3")
        ig = ig_res()
        piso = 1.0
        bc, ap, rots = bancada_viva(self, piso, ig, nome="B1-3 água ω₀", rot_liq=None)
        resq = tx("ÁGUA ESQUENTANDO", -1.5, piso + 1.0, size=17, cor=AGUA_C, minimo=17.0)
        t_ini, t_fim = self.tc(), self.alvo / FPS
        veu = Rectangle(width=2.94, height=0.62).set_stroke(width=0).set_fill(HEAT, 0.15).move_to(P3(-1.5, piso + 0.4))
        veu.add_updater(lambda m: m.set_fill(HEAT, 0.15 + 0.15 * min(1.0, max(0.0, (self.tc() - t_ini) / max(1.0, t_fim - t_ini)))))
        O = (-7.0, -3.0)
        sx, sy = 6.0 / (2 * T0), 5.0
        ex = painel_eixos(*O, 6.3, 2.3, hneg=0.0, rot_x="t", roty=None)
        rr = Rel(self)
        toff = {"v": 0.0}
        cb = janela(lambda t: B_AGUA * ig.v(t + toff["v"]) ** 2, rr, *O, 6.0, sx, sy, HEAT, w=3.4)
        lbv = rot([b_, v_, "^2"], -6.55, -0.62, size=26)
        lsem = tx("SEMPRE ≥ 0", -4.6, -0.62, size=15, cor=WH)
        med_ = tracejado((-7, O[1] + 0.2 * sy), (-1.0, O[1] + 0.2 * sy), WH, 1.6, 0.8)
        lmed = rot([HALF, b_, w_, "^2", A_, "^2"], -0.25, O[1] + 0.2 * sy + 0.02, size=24)
        self.add(rots, veu, cb)
        toff["v"] = bc.tau()
        rr.liga()
        self.titulo("QUANTO O AMORTECEDOR QUEIMA", rt=0.7, extra=(ap.ver(), *E(rots, ritmo=0.4), *E(ex, ritmo=0.35), *E(resq, lbv, ritmo=0.3)))

        # Gatilho 0 (B1-3.1)
        self.b()
        l1 = col(0, [x_, "=", A_, r"\cos", "(", w_, "t", "-", d_, ")"])
        self.esc(l1)
        self.degrau("B1-3.1", "x = A cos(ωt − δ)")

        # Gatilho 1 (B1-3.2)
        self.b()
        l2 = col(1, [v_, "=", "-", w_, A_, SEN, "(", w_, "t", "-", d_, ")"])
        self.esc(l2)
        self.degrau("B1-3.2", "v = −ωA sen(ωt − δ)")

        # Gatilho 2 (B1-3.3)
        self.b()
        l3 = col(2, [b_, v_, "^2", "=", b_, w_, "^2", A_, "^2", SEN + "^2", "(", w_, "t", "-", d_, ")"])
        self.esc(l3)
        self.play(*E(lsem, ritmo=0.45), run_time=0.7)
        self.degrau("B1-3.3", "bv² = bω²A² sen²(ωt − δ) ≥ 0")

        # Gatilho 3 (B1-3.4): ½ voa do canto
        self.b()
        p4 = [r"\langle", b_, v_, "^2", r"\rangle", "=", HALF, b_, w_, "^2", A_, "^2"]
        l4 = col(3, p4)
        self.esc(l4)
        mold = moldura(l4.get_left()[0] - 0.14, l4.get_bottom()[1] - 0.16, l4.get_right()[0] + 0.14, l4.get_top()[1] + 0.14)
        self.play(Create(mold), Create(med_), *E(lmed, ritmo=0.45), run_time=0.9)
        self.degrau("B1-3.4", "⟨bv²⟩ = ½bω²A² (½ da B1-2.2)")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("08_B1-3_amortecedor")
        self.fecha_ancora()

    # ═══════════════════════════════════════════════════════════════════════
    # B1-4 · QUANTO O MOTOR DEPOSITA (alvo 09)
    # ═══════════════════════════════════════════════════════════════════════
    def b14(self):
        self.an("B1-4")
        w9 = W95
        A9 = amp(w9, B_AGUA)
        ig9 = integ_estac(w9, B_AGUA, tmax=200.0, nome="B1-4 0,95ω₀")
        SFv, SFb = 1 / 0.3, 1 / 0.3     # 1 u = 0,3 W
        T9 = 2 * math.pi / w9
        sx = 2.6 / (2 * T9)
        O1, O2 = (-7.0, -3.0), (-3.0, -3.0)
        e1 = painel_eixos(*O1, 2.75, 1.15, hneg=0.25, rot_x="t", roty=None)
        e2 = painel_eixos(*O2, 2.75, 1.15, hneg=0.25, rot_x="t", roty=None)
        rr = Rel(self)
        fv = lambda t: ig9.forca(t) * ig9.v(t)     # noqa: E731
        bv2 = lambda t: B_AGUA * ig9.v(t) ** 2      # noqa: E731
        cF = janela(fv, rr, *O1, 2.6, sx, SFv, KC, w=3.0)
        cB = janela(bv2, rr, *O2, 2.6, sx, SFb, HEAT, w=3.0)
        med = 0.5 * B_AGUA * w9 ** 2 * A9 ** 2
        m1 = tracejado((O1[0], O1[1] + med * SFv), (O1[0] + 2.6, O1[1] + med * SFv), WH, 1.4, 0.8)
        m2 = tracejado((O2[0], O2[1] + med * SFb), (O2[0] + 2.6, O2[1] + med * SFb), WH, 1.4, 0.8)
        lF = rot([("F", KC), ("v", KC)], -4.65, -1.78, size=24)
        lB = rot([b_, v_, "^2"], -0.6, -1.78, size=24)
        mm = VGroup(tx("MESMA", -3.72, -2.30, size=14, cor=WH, minimo=17.0), tx("MÉDIA", -3.72, -2.58, size=14, cor=WH, minimo=17.0))
        lfora = linha([("@FORA DO RITMO:", VEL), w_, "=", ("0{,}95", VEL), w0_], size=24, tsize=17.2)
        poe_em(lfora, -7.0, 1.62, "left")
        self.add(cF, cB)
        self.titulo("QUANTO O MOTOR DEPOSITA", rt=0.7, extra=(*E(e1, e2, ritmo=0.35),))
        rr.liga()
        self.play(*E(lF, lB, ritmo=0.45), Create(m1), Create(m2), *E(mm, ritmo=0.45), run_time=1.0)

        # Gatilho 0 (B1-4.1)
        self.b()
        y = LIN
        l1 = L([("F", KC), ("v", KC), "=", "-", F0_, w_, A_, r"\cos", w_, "t", r"\cdot", SEN, "(", w_, "t", "-", d_, ")"], y[0])
        self.esc(l1)
        self.degrau("B1-4.1", "Fv = −F₀ωA cos ωt · sen(ωt − δ)")

        # Gatilho 1 (B1-4.2): seno da diferença aberto (duas sublinhas)
        self.b()
        l2a = L(["=", "-", F0_, w_, A_, "[", r"\cos", w_, "t", SEN, w_, "t", r"\cdot", r"\cos", d_], y[1])
        l2b = L(["-", r"\cos^2", w_, "t", r"\cdot", SEN, d_, "]"], y[2], x=COLX + 0.55)
        self.esc(l2a, rmax=2.0)
        self.esc(l2b, rmax=2.0)
        self.degrau("B1-4.2", "sen(ωt − δ) = sen ωt cos δ − cos ωt sen δ, aberto")

        # Gatilho 2 (B1-4.3): médias substituídas
        self.b()
        l3 = L([r"\langle", ("F", KC), ("v", KC), r"\rangle", "=", "-", F0_, w_, A_, "[", "0", r"\cdot", r"\cos", d_, "-", HALF, r"\cdot", SEN, d_, "]"], y[3])
        self.esc(l3)
        self.degrau("B1-4.3", "⟨sen cos⟩ = 0, ⟨cos²⟩ = ½")

        # Gatilho 3 (B1-4.4)
        self.b()
        p4 = [r"\langle", ("F", KC), ("v", KC), r"\rangle", "=", HALF, F0_, w_, A_, SEN, d_]
        l4 = L(p4, y[4])
        self.esc(l4)
        self.degrau("B1-4.4", "⟨Fv⟩ = ½F₀ωA sen δ")

        # Gatilho 4 (B1-4.p1): o triângulo dos ponteiros se desenha
        self.b()
        dl = atraso(w9, B_AGUA)
        hk = (K - M * w9 ** 2) * A9
        vb = B_AGUA * w9 * A9
        S = 3.0 / F0
        V0, V1, V2 = (-7.0, -1.0), (-7.0 + hk * S, -1.0), (-7.0 + hk * S, -1.0 + vb * S)
        th = seg(V0, V1, KM, 4.0)
        tv = seg(V1, V2, HEAT, 4.0)
        tf = seg(V0, V2, FC, 4.0)
        arco = Arc(radius=0.55, start_angle=0, angle=dl, arc_center=P3(*V0)).set_stroke(ANG, 2.6)
        rk = rot([("(", WH), k_, "-", m_, w_, "^2", (")", WH), A_], (V0[0] + V1[0]) / 2, -1.36, size=24)
        rb = rot([b_, w_, A_], V1[0] + 0.55, (V1[1] + V2[1]) / 2, size=24)
        rf = rot([F0_], (V0[0] + V2[0]) / 2 - 0.35, (V0[1] + V2[1]) / 2 + 0.25, size=26)
        rd = rot([d_], V0[0] + 0.78, V0[1] + 0.25, size=24)
        fq = min(1.0, max(0.4, (self.tb() - self.t - 0.1) / 3.1))      # cabe no intervalo até o próximo gatilho (voz real)
        self.play(*E(lfora, ritmo=0.4), run_time=0.7 * fq)
        self.play(Create(th), run_time=0.6 * fq)
        self.play(Create(tv), *E(rk, ritmo=0.5), run_time=0.6 * fq)
        self.play(Create(tf), *E(rb, ritmo=0.5), run_time=0.6 * fq)
        self.play(Create(arco), *E(rf, rd, ritmo=0.5), run_time=0.6 * fq)

        # Gatilho 5 (B1-4.5): sen δ = bωA / F₀ (voa do triângulo)
        self.b()
        p5 = [SEN, d_, "=", b_, w_, A_, "/", F0_]
        l5 = L(p5, y[5])
        self.escreve(l5, voos=[(rb, I(p5, 3, 4, 5)), (rf, I(p5, 7))], ritmo=0.6, nota="cateto do atrito / hipotenusa")
        self.degrau("B1-4.5", "sen δ = bωA/F₀ (triângulo)")

        # Gatilho 6 (B1-4.6): F₀ riscado por glyph map
        self.b()
        rs1 = risco(l4, I(p4, 6), cor=HEAT)
        rs2 = risco(l5, I(p5, 7), cor=HEAT)
        self.play(Create(rs1), Create(rs2), run_time=0.5)
        p6 = [r"\langle", ("F", KC), ("v", KC), r"\rangle", "=", HALF, b_, w_, "^2", A_, "^2", "=", r"\langle", b_, v_, "^2", r"\rangle"]
        l6 = L(p6, y[6])
        mp = [(I(p4, 0, 1, 2, 3, 4, 5), I(p6, 0, 1, 2, 3, 4, 5)), (I(p4, 7), I(p6, 7)), (I(p4, 8), I(p6, 9))]
        self.gm("B1-4.4→4.6 F₀ cancela", l4, l6, mp, rt=1.3, copia=True)
        mold = moldura(l6.get_left()[0] - 0.14, l6.get_bottom()[1] - 0.15, l6.get_right()[0] + 0.14, l6.get_top()[1] + 0.13)
        cart, chk = mini_cartao_em(1)
        self.play(Create(mold), *E(cart, ritmo=0.25), run_time=0.8)
        self.play(Create(chk), run_time=0.5)
        self.ponte_log("mini-cartão ✓ linha 2 (ATRITO VIRA CALOR) no B1-4.6")
        self.degrau("B1-4.6", "⟨Fv⟩ = ½bω²A² = ⟨bv²⟩")
        self.wait(2.4)
        self.marca("09_B1-4_motor_igual")
        self.wait(0.6)
        self.sai(cart, chk)
        print(f"[din] B1-4 ⟨Fv⟩ = {np.mean([fv(t) for t in np.linspace(10, 10 + 20 * T9, 8000)]):.5f} W; "
              f"⟨bv²⟩ = {np.mean([bv2(t) for t in np.linspace(10, 10 + 20 * T9, 8000)]):.5f} W (½bω²A² = {med:.5f})")
        self.fecha_ancora()

    # ═══════════════════════════════════════════════════════════════════════
    # B1-5 · NA RESSONÂNCIA, INSTANTE A INSTANTE (alvo 10)
    # ═══════════════════════════════════════════════════════════════════════
    def b15(self):
        self.an("B1-5")
        ig = ig_res()
        w5 = 0.5 * W0
        igd = integ_estac(w5, B_AGUA, tmax=200.0, nome="B1-5 devagar 0,5ω₀")
        O1, O2 = (-7.0, 0.0), (-7.0, -2.0)
        sx = 2.0                      # 1 u = 0,5 s
        e1 = painel_eixos(*O1, 5.75, 2.15, hneg=0.0, rot_x="t", roty=None)
        rr = Rel(self)
        t_b = {"v": 1e9}
        fv = lambda t: ig.forca(t) * ig.v(t)          # noqa: E731
        bv2 = lambda t: B_AGUA * ig.v(t) ** 2           # noqa: E731
        cF = janela(fv, rr, *O1, 5.5, sx, 5.0, KC, w=5.6)
        cB = janela(bv2, rr, *O1, 5.5, sx, 5.0, HEAT, w=2.2, ini=lambda: t_b["v"])
        lno = tx("NO RITMO", -6.45, 2.38, size=15, cor=WH)
        leq = rot([("F", KC), ("v", KC), "=", b_, v_, "^2"], -5.05, 2.42, size=24)
        Emax = 0.25 / 0.97
        frac_k = ValueTracker(0.0)
        fK = lambda: ig.energia(rr()) / Emax * (1 - frac_k.get_value() * (1 - (0.5 * M * ig.v(rr()) ** 2) / ig.energia(rr())))   # noqa: E731
        fU = lambda: frac_k.get_value() * (0.5 * K * ig.x(rr()) ** 2) / Emax     # noqa: E731
        corK = lambda: interpolate_color(ManimColor(WH), ManimColor(KC), frac_k.get_value())     # noqa: E731
        med1 = Medidor(-0.1, 0.0, 1.8, [(fK, corK), (fU, POT)], rot=None, op_fill=0.0)
        labE1 = Fm([("E", WH)], size=26, caneta=False).move_to(P3(-0.1, 2.04))
        self.add(cF, cB)
        self.titulo("NA RESSONÂNCIA, INSTANTE A INSTANTE", rt=0.7, extra=(*E(e1, labE1, ritmo=0.35), FadeIn(med1), med1.op.animate.set_value(0.92)))
        rr.liga(de=20.0)
        self.play(*E(lno, ritmo=0.45), run_time=0.6)
        y = LS

        # Gatilho 0 (B1-5.1)
        self.b()
        l1 = L([w_, "=", w0_, ":", r"\;", x_, "=", A_, SEN, w0_, "t"], y[0])
        self.esc(l1)
        self.degrau("B1-5.1", "ω = ω₀: δ = 90°, x = A sen ω₀t")

        # Gatilho 1 (B1-5.2)
        self.b()
        l2 = L([v_, "=", w0_, A_, r"\cos", w0_, "t"], y[1])
        self.esc(l2)
        self.degrau("B1-5.2", "v = ω₀A cos ω₀t")

        # Gatilho 2 (B1-5.3)
        self.b()
        l3 = L([("F", KC), ("v", KC), "=", F0_, w0_, A_, r"\cos^2", w0_, "t"], y[2])
        self.esc(l3)
        self.degrau("B1-5.3", "Fv = F₀ω₀A cos² ω₀t")

        # Gatilho 3 (B1-5.4): F₀ = bω₀A ⇒ Fv = bv² — b v² desenha por cima
        self.b()
        t_b["v"] = rr()
        l4 = L([F0_, "=", b_, w0_, A_, r"\;\Rightarrow\;", ("F", KC), ("v", KC), "=", b_, v_, "^2"], y[3])
        self.esc(l4)
        self.play(*E(leq, ritmo=0.45), run_time=0.7)
        self.degrau("B1-5.4", "F₀ = bω₀A ⇒ Fv = bv² em todo instante")

        # Gatilho 4 (B1-5.5): duas sublinhas, chave k = mω₀² antes do agrupamento
        self.b()
        p5a = ["E", "=", HALF, m_, w0_, "^2", A_, "^2", r"\cos^2", w0_, "t", "+", HALF, k_, A_, "^2", SEN + "^2", w0_, "t"]
        l5a = L(p5a, y[4])
        self.esc(l5a, rmax=2.0)
        g = l5a[0]
        mw = VGroup(*[g[i] for i in I(p5a, 3, 4, 5)])
        ch = chave_h(mw.get_left()[0] - 0.03, mw.get_right()[0] + 0.03, mw.get_bottom()[1] - 0.22, KM,
                     rot_=[k_, "=", m_, w0_, "^2"], size=20)
        self.play(*E(ch, ritmo=0.5), run_time=0.8)
        self.wait(0.6)
        self.play(FadeOut(ch), run_time=0.35)
        self.remove(ch)
        p5b = ["=", HALF, k_, A_, "^2", "(", r"\cos^2", w0_, "t", "+", SEN + "^2", w0_, "t", ")", "=", HALF, k_, A_, "^2"]
        l5b = L(p5b, y[5], x=COLX + 0.08)
        self.esc(l5b, rmax=2.0)
        self.e_canto = l5b
        self.degrau("B1-5.5", "k = mω₀² ⇒ E = ½kA²(cos² + sen²) = ½kA² constante")

        # Gatilho 5 (B1-5.p2): a mola e a inércia trocam energia
        self.b()
        self.play(frac_k.animate.set_value(1.0), run_time=1.0)

        # Gatilho 6 (B1-5.p1): e fora do ritmo — acende o painel de baixo
        self.b()
        e2 = painel_eixos(*O2, 5.75, 1.0, hneg=1.0, rot_x="t", roty=None)
        rd = Rel(self)
        fvd = lambda t: igd.forca(t) * igd.v(t)      # noqa: E731
        sy2 = 25.0                                   # 1 u = 0,04 W
        cD = janela(fvd, rd, *O2, 5.5, sx, sy2, KC, w=3.2)
        aD = area_janela(fvd, rd, *O2, 5.5, sx, sy2, KC, 0.25, sinal=-1)
        ldv = tx("DEVAGAR", -6.45, -0.62, size=15, cor=WH)
        lw = rot([w_, "=", ("0{,}5", VEL), w0_], -5.1, -0.58, size=24)
        Ed = 0.5 * K * amp(w5, B_AGUA) ** 2 / 0.97
        med2 = Medidor(-0.1, -3.2, 1.8, [(lambda: igd.energia(rd()) / Ed, WH)], rot=None, op_fill=0.0)
        lpv = tx("O MOTOR PEGA DE VOLTA", -4.0, -3.42, size=15, cor=KC)
        self.add(aD, cD)
        rd.liga(de=20.0)
        self.play(*E(e2, ritmo=0.35), *E(ldv, lw, ritmo=0.45), FadeIn(med2), med2.op.animate.set_value(0.92), run_time=1.0)
        self.wait(1.2)
        self.play(*E(lpv, ritmo=0.45), run_time=0.8)

        # Gatilho 7 (B1-5.p3): o ensino médio não mostra — selo
        self.b()
        sl = selo_em(-4.0)
        self.play(*E(sl, ritmo=0.35), run_time=0.9)
        self.ponte_log("selo O QUE O ENSINO MÉDIO NÃO MOSTRA (B1-5)")
        self.ate_t(self.alvo / FPS - 1.85)
        self.marca("10_B1-5_instante_a_instante")
        Es = [ig.energia(t) for t in np.linspace(20, 80, 4000)]
        d_fv = max(abs(fv(t) - bv2(t)) for t in np.linspace(20, 30, 2000)) / max(bv2(t) for t in np.linspace(20, 30, 2000))
        print(f"[din] B1-5 E no ritmo {min(Es):.5f}…{max(Es):.5f} J (variação {100 * (max(Es) - min(Es)) / np.mean(Es):.4f} %); "
              f"|Fv − bv²|/máx = {100 * d_fv:.4f} %")
        # E = ½kA² fica guardado no canto (voa na B3-1.2)
        p_c = ["E", "=", HALF, k_, A_, "^2"]
        self.lembE = canto_lembrete(p_c)
        self.voa(VGroup(*l5b[0][-6:]), self.lembE, rt=0.9, nota="E = ½kA² guardado no canto")
        self.fecha_ancora(keep=(self.lembE,), antes=0.0)

    # ═══════════════════════════════════════════════════════════════════════
    # B1-6 · A CURVA DA POTÊNCIA: PICO EXATO (alvo 11)
    # ═══════════════════════════════════════════════════════════════════════
    def b16(self):
        self.an("B1-6")
        pp = PainelP(-7.0, -2.0)
        ex = VGroup(pp.eixos(ticks=False), pp.ticks())
        mw0 = pp.marca_w0()
        self.titulo("A CURVA DA POTÊNCIA", rt=0.7, extra=(*E(ex, ritmo=0.35),))
        cur = ValueTracker(0.0)
        # o traço da curva corre devagar durante a conta; a ponta é um círculo branco (0,08 u) no ω que a linha destaca
        ctl = {"t0": self.tc(), "t1": self.tc(), "a": 0.0, "b": 0.0}

        def drv(m):
            u = min(1.0, max(0.0, (self.tc() - ctl["t0"]) / max(1e-6, ctl["t1"] - ctl["t0"])))
            cur.set_value(ctl["a"] + (ctl["b"] - ctl["a"]) * u)
        dm = Mobject()
        dm.add_updater(drv)
        self.add(dm)

        def vai(wf):
            ctl.update(t0=self.tc(), t1=max(self.tc() + 0.5, self.tb() - 0.35), a=cur.get_value(), b=wf * W0)
        ponta = Dot(radius=0.08, color=WH).set_z_index(8)

        def up_p(m):
            w = cur.get_value()
            m.move_to(P3(pp.x(w), pp.oy + pm(w, B_AGUA) * pp.sy))
            m.set_opacity(1.0 if 0.02 < w < 2 * W0 + 0.5 else 0.0)
        ponta.add_updater(up_p)
        self.add(ponta)
        cP = pp.curva(B_AGUA, cur.get_value, KC, w=3.8)
        Amax = amp(omega_pico(B_AGUA), B_AGUA)
        cA = curva_w(lambda v: amp(v, B_AGUA) / Amax, cur.get_value, pp.x, pp.oy, 3.2, X, 0.05, 2 * W0, w=2.0, op=0.85,
                     n=1200, xlim=(-7, -1))
        self.add(cP)
        y = LIN

        # Gatilho 0 (B1-6.1)
        self.b()
        l1 = col(0, [(PMT, KC), "=", HALF, b_, w_, "^2", A_, "^2"])
        self.esc(l1)
        vai(0.45)
        self.degrau("B1-6.1", "⟨P⟩ = ½bω²A²")

        # Gatilho 1 (B1-6.2)
        self.b()
        l2 = col(1, [A_, "^2", "=", (r"F_0^2", FC), "/", "[", "(", k_, "-", m_, w_, "^2", ")", "^2", "+", "(", b_, w_, ")", "^2", "]"])
        self.esc(l2)
        vai(0.7)
        self.degrau("B1-6.2", "A² do oscilador forçado")

        # Gatilho 2 (B1-6.3)
        self.b()
        p3 = [(PMT, KC), "=", (r"F_0^2", FC), b_, (W + "^2", VEL), "/2[(", k_, "-", m_, (W + "^2", VEL), ")^2+(", b_, w_, ")^2]"]
        l3 = col(2, p3)
        self.esc(l3)
        vai(0.88)
        self.degrau("B1-6.3", "substituição")

        # Gatilho 3 (B1-6.4): ω² desce dividindo o colchete
        self.b()
        p4 = [(PMT, KC), "=", (r"F_0^2", FC), b_, "/2[(", k_, "/", w_, "-", m_, w_, ")^2+", b_, "^2]"]
        l4 = col(3, p4)
        mp = [(I(p3, 0), I(p4, 0)), (I(p3, 1), I(p4, 1)), (I(p3, 2), I(p4, 2)), (I(p3, 3), I(p4, 3)), (I(p3, 4), I(p4, 7)),
              (I(p3, 5), I(p4, 4)), (I(p3, 6), I(p4, 5)), (I(p3, 7), I(p4, 8)), (I(p3, 8), I(p4, 9)), (I(p3, 9), I(p4, 10)),
              (I(p3, 10)[:3], I(p4, 11)), (I(p3, 11), I(p4, 12)), (I(p3, 13)[1:], I(p4, 13))]
        self.gm("B1-6.3→6.4 ÷ω² em cima e embaixo", l3, l4, mp, rt=1.6, copia=True)
        vai(0.97)
        self.degrau("B1-6.4", "÷ω²: ⟨P⟩ = F₀²b / 2[(k/ω − mω)² + b²]")

        # Gatilho 4 (B1-6.5)
        self.b()
        l5 = col(4, [k_, "/", w_, "=", m_, w_, r"\;\Rightarrow\;", w_, "=", w0_])
        self.esc(l5)
        mold = moldura(l5.get_left()[0] - 0.14, l5.get_bottom()[1] - 0.15, l5.get_right()[0] + 0.14, l5.get_top()[1] + 0.13)
        vai(1.0)
        self.play(Create(mold), *E(mw0, ritmo=0.35), run_time=0.8)
        self.degrau("B1-6.5", "termo zera em ω = ω₀: pico exato")

        # Gatilho 5 (B1-6.p1): olha a curva — nasce por cursor ω; A(ω) laranja aparece atrás ~2 s e some
        self.b()
        dm.clear_updaters()
        ctl.update(a=W0, b=W0)
        cur.set_value(W0)
        self.add(cA)
        fq = min(1.0, max(0.45, (self.tb() - self.t - 0.1) / 3.9))     # cabe no intervalo até o próximo gatilho (voz real)
        rpa = tx("PICO DA AMPLITUDE", -5.55, 1.6, size=14, cor=X, minimo=17.0)
        self.play(cur.animate.set_value(2 * W0 + 0.6), *E(rpa, ritmo=0.5), run_time=2.4 * fq, rate_func=linear)
        self.wait(0.2 * fq)
        cA.clear_updaters()
        self.play(FadeOut(cA), FadeOut(rpa), run_time=0.6 * fq)
        self.remove(cA, rpa)
        topo = ponto(pp.x(W0), pp.oy + pm(W0, B_AGUA) * 16, r=0.07)
        rtopo = tx("0,20 W", pp.x(W0) + 0.62, pp.oy + 3.2 + 0.18, size=15, cor=WH)
        ponta.clear_updaters()
        self.play(FadeOut(ponta), GrowFromCenter(topo), *E(rtopo, ritmo=0.5), run_time=0.7 * fq)
        self.remove(ponta)

        # Gatilho 6 (B1-6.6): P_máx (duas sublinhas)
        self.b()
        PMX = (r"P_{\mathrm{m\acute{a}x}}", KC)
        l6a = col(5, [PMX, "=", (r"F_0^2", FC), "/2", b_])
        l6b = L(["=", ("0{,}40^2", FC), "/", "(", "2", r"\cdot", ("0{,}40", HEAT), ")", "=", ("0{,}20", KC), (r"\,\mathrm{W}", KC)], y[6], x=COLX + 0.08)
        self.esc(l6a, rmax=2.0)
        self.esc(l6b, rmax=2.0)
        self.degrau("B1-6.6", "P_máx = F₀²/2b = 0,40²/(2·0,40) = 0,20 W")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("11_B1-6_curva_potencia")
        # o painel e a curva continuam no B2-1 (não piscam)
        self.fim_painel = (ex, mw0, cP)
        cP.clear_updaters()
        self.fecha_ancora(keep=(ex, mw0, cP, self.lembE), antes=0.45)
