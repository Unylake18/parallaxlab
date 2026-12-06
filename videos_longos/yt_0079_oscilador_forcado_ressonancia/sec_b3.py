"""yt_0079 · PB3 = B3-1 ponteiros e Pitágoras · B3-2 A(ω) · B3-3 δ(ω) · B3-4 empurra a favor · B3-5 pico exato (alvos 10–14)."""
from k79 import *  # noqa: F401,F403

DOT, DDOT = r"\dot{x}", r"\ddot{x}"
WU = W0 / 3.0                                   # 1 u de ω = ω₀/3
FAM = [(2.0, 0.30), (1.0, 0.42), (0.7, 0.55), (0.4, 0.70), (0.2, 0.85)]   # b/√(km), opacidade


def I(p, *ks):
    return sum([ii(p, k) for k in ks], [])


def curva_w(fun, cur, ox, oy, sx, sy, cor, w0_, w1_, w=4.0, op=1.0, n=400, ymax=None):
    """Curva y = fun(ω) traçada por um cursor ω (ValueTracker ou callable) da esquerda para a direita."""
    ws = np.linspace(w0_, w1_, n)
    ys = np.array([fun(w) for w in ws])
    if ymax is not None:
        ys = np.minimum(ys, ymax)
    m = VMobject().set_stroke(cor, w, op)
    m.joint_type = LineJointType.ROUND
    get = cur.get_value if hasattr(cur, "get_value") else cur
    mx = {"w": -1e9}

    def up(mm):
        mx["w"] = max(mx["w"], get())
        wl = mx["w"]
        k = int(np.searchsorted(ws, wl))
        if k < 2:
            mm.set_points_as_corners([P3(ox, oy), P3(ox + 1e-4, oy)]).set_stroke(opacity=0)
            return
        xs_, ys_ = ws[:k], ys[:k]
        if k < n:
            xs_ = np.r_[xs_, wl]
            ys_ = np.r_[ys_, min(fun(wl), ymax) if ymax is not None else fun(wl)]
        mm.set_points_as_corners([P3(ox + (a - w0_) * sx, oy + b * sy) for a, b in zip(xs_, ys_)]).set_stroke(opacity=op)
    m.add_updater(up)
    up(m)
    return m


class PB3(Base):
    ANTES = "RESSONÂNCIA SEM ATRITO"

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # B3-1 · COM ATRITO: QUATRO PONTEIROS E PITÁGORAS (alvo 10)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B3-1")
        COL["x"] = 1.4                                     # final: ≥ 0,45 u entre a parede do cilindro (0,6) e a coluna
        w9 = 0.9 * W0
        ig9 = IntegForc(0.0, b=B, x0=0.10, v0=0.0, tmax=40.0, f0=0.0, nome="B3-1 livre (sem motor)")
        bc, ap, rots = bancada_viva(self, 1.0, ig9, nome="B3-1 bancada sem motor", motor=False, periodo=9.0)
        self.add(rots)
        self.emenda("COM ATRITO: OS PONTEIROS", keep=(rots,), entra=(ap.ver(), *E(rots, ritmo=0.4)), rt=0.7)

        A9 = amp(w9)
        kA, bA, mA, F_ = K * A9, B * w9 * A9, M * w9 * w9 * A9, F0      # N
        dl9 = atraso(w9)
        SF = 2.55                                         # v2: kA com 4,6 u (tamanho do alvo)
        O = np.array([-7.0, -1.0, 0.0])
        LX_ = 2.6                                         # ponteiro de x (escala própria)
        th = ValueTracker(0.0)
        gira = {"on": False, "t1": 0.0}

        def theta():
            return th.get_value()

        def pt(a, L_):
            return O + L_ * np.array([math.cos(a), math.sin(a), 0.0])

        eixo_h = tracejado((O[0], O[1]), (-1.6, O[1]), GEO, 1.3, 0.5)
        sx_ = SetaViva(lambda: (tuple(O[:2]), tuple(pt(theta(), LX_)[:2])), X, w=3.0, ponta=0.18, larg=0.14)
        rX = rot([("x", X)], 0, 0, size=26)
        rX.add_updater(lambda m: m.move_to(pt(theta(), 0.9) + 0.36 * np.array([math.cos(theta() - PI / 2), math.sin(theta() - PI / 2), 0.0])))

        def P_k():
            return pt(theta(), kA * SF)

        def P_b():
            return P_k() + bA * SF * np.array([math.cos(theta() + PI / 2), math.sin(theta() + PI / 2), 0])

        def P_m():
            return P_b() + mA * SF * np.array([math.cos(theta() + PI), math.sin(theta() + PI), 0])

        s_k = SetaViva(lambda: (tuple(O[:2]), tuple(P_k()[:2])), KM, w=4.6, ponta=0.2, larg=0.16)
        s_b = SetaViva(lambda: (tuple(P_k()[:2]), tuple(P_b()[:2])), HEAT, w=4.0, ponta=0.13, larg=0.12)
        s_m = SetaViva(lambda: (tuple(P_b()[:2]), tuple(P_m()[:2])), MAS, w=4.0, ponta=0.2, larg=0.16)
        s_F = SetaViva(lambda: (tuple(O[:2]), tuple(P_m()[:2])), FC, w=4.0, ponta=0.13, larg=0.12)

        def nrm(a):
            return np.array([math.cos(a), math.sin(a), 0])

        r_k = rot([("k", KM), ("A", X)], 0, 0, size=24)
        r_k.add_updater(lambda m: m.move_to(O + 0.5 * kA * SF * nrm(theta()) + 0.28 * nrm(theta() - PI / 2)))
        r_m = rot([("m", MAS), (r"\omega", VEL), ("^2", WH), ("A", X)], 0, 0, size=24)
        r_m.add_updater(lambda m: m.move_to(P_b() + 0.5 * mA * SF * nrm(theta() + PI) + 0.30 * nrm(theta() + PI / 2)))
        r_b = rot([("b", HEAT), (r"\omega", VEL), ("A", X)], 0, 0, size=24)
        r_b.add_updater(lambda m: m.move_to(P_k() + 0.55 * nrm(theta())))
        r_F = rot([("F_0", FC)], 0, 0, size=24)
        r_F.add_updater(lambda m: m.move_to(O + 0.5 * F_ * SF * nrm(theta() + dl9) + 0.3 * nrm(theta() + dl9 + PI / 2)))

        # Gatilho 0 (B3-1.1): x_p = A cos(ωt − δ)
        self.b()
        q1 = col(2.3, [("x_p", X2), ("=", WH), ("A", X), (r"\cos", WH), ("(", WH), (r"\omega", VEL), ("t", WH), ("-", WH), (r"\delta", ANG), (")", WH)])
        self.esc(q1)
        # final (2.2·12): a fala diz "na tela, esse ângulo é o delta" logo depois deste gatilho — o arco do δ nasce já aqui
        t_arc = self.tc()
        arco = VMobject().set_stroke(ANG, 2.4)
        arco.add_updater(lambda m: m.set_points_as_corners([O + 0.55 * nrm(theta() + dl9 * u * min(1.0, (self.tc() - t_arc) / 0.7)) for u in np.linspace(0, 1, 20)]))
        ray0 = Line(P3(0, 0), P3(0, 1), stroke_width=2.2, color=FC).set_stroke(opacity=0.55)
        ray0.add_updater(lambda m: m.put_start_and_end_on(O, O + max(1e-3, 2.1 * min(1.0, (self.tc() - t_arc) / 0.7)) * nrm(theta() + dl9)))
        r_d = rot([(r"\delta", ANG)], 0, 0, size=24)
        r_d.add_updater(lambda m: m.move_to(O + 1.3 * nrm(theta() + dl9 / 2)))
        self.add(arco, ray0)
        self.play(Create(eixo_h), *E(r_d, ritmo=0.4), run_time=0.8)

        # Gatilho 1 (B3-1.p1): "cada termo é um ponteiro" — nasce o ponteiro de x, girando devagar (0,3 rad/s)
        self.b()
        t_stop = self.tb(6)
        t_ini = self.tc()

        def swing(m):                                   # v2: o ponteiro gira devagar (0,3 rad/s) como balanço de ±0,18 rad: com 4,6 u de raio ele não pode dar a volta
            tt = self.tc()
            m.set_value(0.18 * math.sin(0.3 * (tt - t_ini)) * min(1.0, max(0.0, (t_stop - tt) / 1.5)))
        th.set_value(0.0)
        th.add_updater(swing)
        self.add(th, sx_)
        self.play(GrowFromPoint(sx_, O), *E(rX, ritmo=0.4), run_time=0.8)

        # Gatilho 2 (B3-1.2): ẋ_p = ωA cos(ωt − δ + π/2)
        self.b()
        q2 = col(1.4, [(DOT + "_p", VEL), ("=", WH), (r"\omega", VEL), ("A", X), (r"\cos", WH), ("(", WH), (r"\omega", VEL), ("t", WH), ("-", WH),
                     (r"\delta", ANG), ("+", WH), (r"\pi/2", ANG), (")", WH)])
        self.esc(q2)
        self.degrau("B3-1.2", "derivar = girar +π/2 e multiplicar por ω")

        # Gatilho 3 (B3-1.3): ẍ_p = ω²A cos(ωt − δ + π)
        self.b()
        q3 = col(0.5, [(DDOT + "_p", ACC), ("=", WH), (r"\omega", VEL), ("^2", WH), ("A", X), (r"\cos", WH), ("(", WH), (r"\omega", VEL), ("t", WH), ("-", WH),
                     (r"\delta", ANG), ("+", WH), (r"\pi", ANG), (")", WH)])
        self.esc(q3)
        self.degrau("B3-1.3", "derivar de novo = meia volta")

        # Gatilho 4 (B3-1.p2): três ponteiros: kA, bωA, mω²A (ponta com cauda)
        self.b()
        self.add(s_k)
        self.play(GrowFromPoint(s_k, O), *E(r_k, ritmo=0.4), run_time=0.8)
        self.add(s_b)
        self.play(*E(r_b, ritmo=0.4), run_time=0.5)
        self.add(s_m)
        self.play(*E(r_m, ritmo=0.4), run_time=0.6)

        # Gatilho 5 (B3-1.p3): "a soma dos três" — F₀ fecha o polígono + arco δ
        self.b()
        self.add(s_F)
        self.remove(ray0)                                  # o raio provisório do motor vira a seta F₀
        self.play(*E(r_F, ritmo=0.4), run_time=0.8)

        # Gatilho 6 (B3-1.4): a rotação para (θ = 0) e o triângulo ×4; F₀² = (k − mω²)²A² + (bω)²A²
        self.b()
        th.clear_updaters()
        th.set_value(0.0)
        self.sai(r_b, r_F, r_d, arco, rt=0.3)
        Z = 3.5 / (kA - mA)                              # v2: triângulo ampliado com a base de 3,5 u, vértice em (−5, −3)
        V0 = np.array([-5.0, -3.0, 0.0])
        cat_h = (kA - mA) * Z
        cat_v = bA * Z
        tri = VGroup(
            seg(tuple(V0[:2]), (V0[0] + cat_h, V0[1]), KM, 4.0),
            seg((V0[0] + cat_h, V0[1]), (V0[0] + cat_h, V0[1] + cat_v), HEAT, 4.0),
            SetaF(tuple(V0[:2]), (V0[0] + cat_h, V0[1] + cat_v), FC, w=4.0, ponta=0.2, larg=0.16),
            VMobject().set_points_as_corners([V0 + 0.5 * nrm(dl9 * u) for u in np.linspace(0, 1, 20)]).set_stroke(ANG, 2.4),
            VMobject().set_points_as_corners([V0 + np.array([cat_h - 0.16, 0, 0]), V0 + np.array([cat_h - 0.16, 0.16, 0]),
                                              V0 + np.array([cat_h, 0.16, 0])]).set_stroke(WH, 1.4),
        )
        lt_h = rot([("(", WH), ("k", KM), ("-", WH), ("m", MAS), (r"\omega", VEL), ("^2", WH), (")", WH), ("A", X)], V0[0] + cat_h / 2, V0[1] - 0.32, size=22)
        lt_v = rot([("b", HEAT), (r"\omega", VEL), ("A", X)], V0[0] + cat_h + 0.42, V0[1] + cat_v / 2, size=22)
        lt_F = rot([("F_0", FC)], V0[0] + cat_h / 2 - 0.25, V0[1] + cat_v / 2 + 0.28, size=22)
        lt_d = rot([(r"\delta", ANG)], V0[0] + 1.3, V0[1] + 0.18, size=22)
        liga = tracejado((O[0] + (kA - mA) * SF, O[1] + bA * SF / 2 - 0.1), (V0[0] + cat_h / 2, V0[1] + cat_v + 0.1), GEO, 1.2, 0.6)
        lz = tx(f"AMPLIADO ×{Z:.0f}", -7.0, V0[1] + 0.55, size=17, cor=GEO, ha="left")
        self.play(Create(liga), *E(tri, ritmo=0.4), run_time=1.0)
        self.rotulos(lt_h, lt_v, lt_F, lt_d, lz, ritmo=0.4)
        p4 = [("F_0", FC), ("^2", WH), ("=", WH), ("(", WH), ("k", KM), ("-", WH), ("m", MAS), (r"\omega", VEL), ("^2", WH), (")", WH), ("^2", WH),
              ("A", X), ("^2", WH), ("+", WH), ("(", WH), ("b", HEAT), (r"\omega", VEL), (")", WH), ("^2", WH), ("A", X), ("^2", WH)]
        q4 = col(-0.4, p4)
        self.escreve(q4, voos=[(lt_h, I(p4, 3, 4, 5, 6, 7, 8, 9, 11)), (lt_v, I(p4, 15, 16, 19)), (lt_F, I(p4, 0))], ritmo=0.6, nota="catetos do triângulo")
        self.degrau("B3-1.4", "Pitágoras: F₀² = (k − mω²)²A² + (bω)²A²")

        # Gatilho 7 (B3-1.5): A = F₀/√((k − mω²)² + (bω)²) em moldura
        self.b()
        q5 = col(-1.3, [("A", X), ("=", WH), ("F_0", FC), ("/", WH),
                     RZ([("(", WH), ("k", KM), ("-", WH), ("m", MAS), (r"\omega", VEL), ("^2", WH), (")", WH), ("^2", WH), ("+", WH),
                         ("(", WH), ("b", HEAT), (r"\omega", VEL), (")", WH), ("^2", WH)])])
        q5.shift(DOWN * 0.08)
        m5 = moldura(q5.get_left()[0] - 0.18, q5.get_bottom()[1] - 0.1, q5.get_right()[0] + 0.18, q5.get_top()[1] + 0.08, MOLD)
        self.esc(q5, reserva=0.7)
        self.play(Create(m5), run_time=0.45)
        self.degrau("B3-1.5", "isola A")

        # Gatilho 8 (B3-1.6): tg δ = bω/(k − mω²) em moldura
        self.b()
        q6 = col(-2.2, [(r"\mathrm{tg}\,", WH), (r"\delta", ANG), ("=", WH), ("b", HEAT), (r"\omega", VEL), ("/", WH), ("(", WH), ("k", KM), ("-", WH),
                     ("m", MAS), (r"\omega", VEL), ("^2", WH), (")", WH)])
        q6.shift(DOWN * 0.16)
        m6 = moldura(q6.get_left()[0] - 0.18, q6.get_bottom()[1] - 0.1, q6.get_right()[0] + 0.18, q6.get_top()[1] + 0.1, MOLD)
        self.esc(q6, reserva=0.7)
        self.play(Create(m6), run_time=0.45)
        self.degrau("B3-1.6", "tg δ = cateto do atrito / cateto (mola − massa)")
        self.marca("10_B3-1_ponteiros")
        self._fecha(antes=0.6)

        # ═══════════════════════════════════════════════════════════════════════
        # B3-2 · A CURVA A(ω): PICO FINITO (alvo 11)
        # ═══════════════════════════════════════════════════════════════════════
        COL["x"] = 0.6
        self.an("B3-2")
        OX, OY, SYA = -7.0, -3.0, 0.5            # A/D: 1 u = 2·D
        pa = painel_eixos(OX, OY, 6.2, 4.0, hneg=0.0, rot_x=r"\omega", roty=(("A", X), ("/", WH), ("D", X)))
        pa[4].set_color(VEL)
        lw0 = tracejado((OX + 3.0, OY), (OX + 3.0, OY + 4.0), VEL, 1.6, 0.75)
        rw0 = rot([(r"\omega_0", VEL)], OX + 3.0, OY - 0.3, size=24)
        tks = VGroup(*[VGroup(seg((OX - 0.06, OY + v * SYA), (OX + 0.06, OY + v * SYA), DIM, 1.5),
                              tx(str(v), OX - 0.25, OY + v * SYA, size=17, cor=DIM, minimo=20.4)) for v in (2, 4, 6, 8)])
        self.add(pa)
        self.emenda("O PICO TEM ALTURA", entra=(*E(pa, ritmo=0.35),), rt=0.7)
        self.play(Create(lw0), *E(rw0, tks, ritmo=0.4), run_time=0.7)
        cw = ValueTracker(0.0)
        cA = curva_w(lambda w: amp(w) / D, cw, OX, OY, 1 / WU, SYA, X, 0.0, 2 * W0, w=4.2, n=900)
        pnt = Dot(P3(OX, OY + SYA), radius=0.07, color=VEL)
        pnt.add_updater(lambda m: m.move_to(P3(OX + cw.get_value() / WU, OY + amp(cw.get_value()) / D * SYA)))
        t_v2a = self.tc()
        v2a = varredor(self, lambda: OX + 6.2 * (((self.tc() - t_v2a) / 8.0) % 1.0), OY, OY + 4.0, cor=VEL)
        self.add(cA, pnt, v2a)

        # Gatilho 0 (B3-2.1): ω → 0: A → F₀/k (cursor ω sai do zero)
        self.b()
        self.play(cw.animate.set_value(0.55 * W0), run_time=2.0, rate_func=linear)
        r1 = col(0, [(r"\omega", VEL), (r"\to", WH), ("0:", WH), ("A", X), (r"\to", WH), ("F_0", FC), ("/", WH), ("k", KM)])
        self.esc(r1)

        # Gatilho 1 (B3-2.2): ω → ∞: A → 0 (o cursor passa o pico e vai até 2ω₀)
        self.b()
        self.play(cw.animate.set_value(2 * W0), run_time=3.2, rate_func=linear)
        r2 = col(1, [(r"\omega", VEL), (r"\to", WH), (r"\infty", WH), (":", WH), ("A", X), (r"\to", WH), ("0", WH)])
        self.esc(r2)

        # Gatilho 2 (B3-2.3): ω = ω₀: k − mω₀² = 0
        self.b()
        self.play(cw.animate.set_value(W0), run_time=1.0, rate_func=smooth)
        r3 = col(2, [(r"\omega", VEL), ("=", WH), (r"\omega_0", VEL), (":", WH), ("k", KM), ("-", WH), ("m", MAS), (r"\omega_0", VEL), ("^2", WH), ("=0", WH)])
        self.esc(r3)
        self.degrau("B3-2.3", "k − mω₀² = 0: mola e inércia se anulam")

        # Gatilho 3 (B3-2.4): A(ω₀) = F₀/(bω₀) em moldura
        self.b()
        r4_ = col(3, [("A", X), ("(", WH), (r"\omega_0", VEL), (")", WH), ("=", WH), ("F_0", FC), ("/", WH), ("(", WH), ("b", HEAT), (r"\omega_0", VEL), (")", WH)])
        m4 = moldura(r4_.get_left()[0] - 0.18, r4_.get_bottom()[1] - 0.12, r4_.get_right()[0] + 0.18, r4_.get_top()[1] + 0.1, MOLD)
        self.esc(r4_, reserva=0.6)
        self.play(Create(m4), run_time=0.45)

        # Gatilho 4 (B3-2.5): 0,40/(0,40·6,32) → = 0,158 m = 15,8 cm (rótulo no pico)
        self.b()
        r5 = col(4, [("A", X), ("(", WH), (r"\omega_0", VEL), (")", WH), ("=", WH), (r"\dfrac{0{,}40}{0{,}40\cdot 6{,}32}", None)])
        r5.shift(DOWN * 0.12)
        r6 = col(5, [("=0{,}158", WH), (r"\ \mathrm{m}", WH), ("=", WH), ("15{,}8", X), (r"\ \mathrm{cm}", X)])
        r6.shift(DOWN * 0.3)
        self.esc(r5, reserva=1.3)
        self.esc(r6, reserva=0.9)
        lpk = rot([("15{,}8", X), (r"\ \mathrm{cm}", X)], OX + 3.95, OY + amp(W0) / D * SYA + 0.05, size=24)
        self.voa(VGroup(*r6[0][-6:]), lpk, rt=0.8, nota="15,8 cm vai ao pico")
        self.degrau("B3-2.5", "A(ω₀) = 0,40/(0,40·6,32) = 0,158 m = 15,8 cm")

        # Gatilho 5 (B3-2.6): ✓ no mini-cartão (linha 2)
        self.b()
        mc, ck = mini_cartao_em(1)
        self.play(*E(mc, ritmo=0.3), run_time=0.5)
        self.play(Create(ck), run_time=0.5)
        self.ponte_log("B3-2 mini-cartão ✓ linha 2")

        # Gatilho 6 (B3-2.p1): "menos atrito" — a família nasce de b grande para b pequeno
        self.b()
        self.play(FadeOut(mc), FadeOut(ck), FadeOut(lpk), run_time=0.4)
        self.remove(mc, ck, lpk)
        fam = []
        for c_, op in FAM:
            cv = ValueTracker(0.0)
            bb = b_fam(c_)
            cf = curva_w(lambda w, bb=bb: amp(w, bb) / D, cv, OX, OY, 1 / WU, SYA, X, 0.0, 2 * W0, w=2.6, op=op, n=500)
            self.add(cf)
            fam.append((cf, cv))
            self.play(cv.animate.set_value(2 * W0), run_time=0.6, rate_func=linear)
        t_v2 = self.tc()
        self.add(varredor(self, lambda: OX + 6.2 * (((self.tc() - t_v2) / 5.0) % 1.0), OY, OY + 4.0, cor=VEL))
        self.marca("11_B3-2_familia_A")
        self._fecha(antes=0.5)

        # ═══════════════════════════════════════════════════════════════════════
        # B3-3 · O ATRASO δ(ω) (alvo 12)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B3-3")
        SYD = 3.0 / PI                              # δ: π → 3 u
        pd = painel_eixos(OX, OY, 6.2, 3.3, hneg=0.0, rot_x=r"\omega", roty=((r"\delta", ANG),))
        pd[4].set_color(VEL)
        lw0d = tracejado((OX + 3.0, OY), (OX + 3.0, OY + 3.2), VEL, 1.6, 0.75)
        rw0d = rot([(r"\omega_0", VEL)], OX + 3.0, OY - 0.3, size=24)
        tkd = VGroup(
            seg((OX - 0.06, OY + 1.5), (OX + 0.06, OY + 1.5), ANG, 1.6), rot([(r"\pi/2", ANG)], OX - 0.27, OY + 1.5, size=22),
            seg((OX - 0.06, OY + 3.0), (OX + 0.06, OY + 3.0), ANG, 1.6), rot([(r"\pi", ANG)], OX - 0.22, OY + 3.0, size=22),
            tracejado((OX, OY + 1.5), (OX + 6.0, OY + 1.5), ANG, 1.0, 0.35),
        )
        sl = selo_em(0.0)
        self.add(pd)
        self.emenda("O ATRASO", entra=(*E(pd, ritmo=0.35), *E(sl, ritmo=0.35)), rt=0.7)
        self.ponte_log("B3-3 selo O QUE O ENSINO MÉDIO NÃO MOSTRA")
        cwd = ValueTracker(0.0)
        cds = []
        for c_, op in FAM:
            bb = b_fam(c_)
            cds.append(curva_w(lambda w, bb=bb: atraso(w, bb), cwd, OX, OY, 1 / WU, SYD, X, 0.0, 2 * W0, w=2.4, op=op, n=500))
        cdb = curva_w(lambda w: atraso(w), cwd, OX, OY, 1 / WU, SYD, X, 0.0, 2 * W0, w=4.2, n=900)
        self.add(*cds, cdb)
        self.play(Create(lw0d), *E(rw0d, tkd, ritmo=0.4), cwd.animate.set_value(2 * W0), run_time=1.6)   # final: −0,6 s (gatilho 0 atrasava +0,67 s)

        # miniaturas de ponteiros (F azul fixo na fase do motor, x laranja atrasado δ), girando juntas
        t_m = self.tc()
        minis = VGroup()
        for xc, wv, nome in ((-6.0, 2.0, "DEVAGAR"), (-4.0, W0, "NO RITMO"), (-2.0, 15.0, "RÁPIDO")):
            cc = np.array([xc, 1.25, 0.0])
            dv = atraso(wv)
            circ = Circle(radius=0.5).set_stroke(GEO, 1.2, 0.5).move_to(cc)
            sF = SetaViva(lambda cc=cc: (tuple(cc[:2]), tuple((cc + 0.5 * nrm(1.0 * (self.tc() - t_m)))[:2])), FC, w=3.2, ponta=0.14, larg=0.11)
            sX = SetaViva(lambda cc=cc, dv=dv: (tuple(cc[:2]), tuple((cc + 0.42 * nrm(1.0 * (self.tc() - t_m) - dv))[:2])), X, w=3.2, ponta=0.14, larg=0.11)
            lb = tx(nome, xc, 2.03, size=16, cor=WH)
            minis.add(VGroup(circ, sF, sX, lb))
        self.add(minis)
        self.play(*[Create(g[0]) for g in minis], *E(*[g[3] for g in minis], ritmo=0.4), run_time=0.55)

        # Gatilho 0 (B3-3.1): DEVAGAR: δ ≈ 0 (JUNTO)
        self.b()
        d1 = col(LIN[0] - 0.25, [("@DEVAGAR:", WH), (r"\delta", ANG), (r"\approx", WH), ("0", WH), ("@(JUNTO)", WH)])
        self.esc(d1)

        # Gatilho 1 (B3-3.2): RÁPIDO: δ ≈ π (MEIA VOLTA)
        self.b()
        d2 = col(LIN[1] - 0.25, [("@RÁPIDO:", WH), (r"\delta", ANG), (r"\approx", WH), (r"\pi", ANG), ("@(MEIA VOLTA)", WH)])
        self.esc(d2)

        # Gatilho 2 (B3-3.p1): "o atraso desliza" — cursor ω percorre a curva da bancada
        self.b()
        cx_ = ValueTracker(0.2)
        dcur = Dot(radius=0.08, color=VEL)
        dcur.add_updater(lambda m: m.move_to(P3(OX + cx_.get_value() / WU, OY + atraso(cx_.get_value()) * SYD)))
        vcur = Line(P3(0, 0), P3(0, 1), stroke_width=1.4, color=VEL).set_stroke(opacity=0.6)
        vcur.add_updater(lambda m: m.put_start_and_end_on(P3(OX + cx_.get_value() / WU, OY), P3(OX + cx_.get_value() / WU, OY + atraso(cx_.get_value()) * SYD)))
        self.add(vcur, dcur)
        self.play(GrowFromCenter(dcur), run_time=0.3)
        self.play(cx_.animate.set_value(2 * W0 - 0.1), run_time=7.0, rate_func=smooth)
        self.play(cx_.animate.set_value(W0), run_time=2.0, rate_func=smooth)

        # Gatilho 3 (B3-3.3): ω = ω₀: tg δ → ∞ ⇒ δ = π/2
        self.b()
        d3 = col(LIN[2] - 0.25, [(r"\omega", VEL), ("=", WH), (r"\omega_0", VEL), (":", WH), (r"\mathrm{tg}\,", WH), (r"\delta", ANG), (r"\to", WH), (r"\infty", WH),
                                 (r"\Rightarrow", WH), (r"\delta", ANG), ("=", WH), (r"\pi/2", ANG)])
        self.esc(d3)
        self.degrau("B3-3.3", "tg δ → ∞ ⇒ δ = π/2")

        # Gatilho 4 (B3-3.p2): "passando da frequência natural" — trecho à direita acende; k − mω² < 0
        self.b()
        faixa = Rectangle(width=3.0, height=3.2).set_stroke(width=0).set_fill(GEO, 0.08).move_to(P3(OX + 4.5, OY + 1.6))
        neg = rot([("k", KM), ("-", WH), ("m", MAS), (r"\omega", VEL), ("^2", WH), ("<0", WH)], OX + 4.6, OY + 0.55, size=22)
        neg.set_opacity(0.9)
        self.play(FadeIn(faixa), cx_.animate.set_value(1.6 * W0), run_time=1.0)
        self.rotulos(neg, ritmo=0.5)

        # Gatilho 5 (B3-3.4): UM QUARTO DE VOLTA, PARA QUALQUER ATRITO (todas cruzam π/2 em ω₀)
        self.b()
        d4 = col(LIN[3] - 0.25, [("@UM QUARTO DE VOLTA, PARA QUALQUER ATRITO", WH)])
        anel = Circle(radius=0.16).set_stroke(ANG, 3.0).move_to(P3(OX + 3.0, OY + 1.5))
        self.play(cx_.animate.set_value(W0), Create(anel), run_time=1.0)
        self.esc(d4)
        self.marca("12_B3-3_atraso")
        self._fecha(antes=0.5)

        # ═══════════════════════════════════════════════════════════════════════
        # B3-4 · POR QUE A RESSONÂNCIA EMPURRA A FAVOR (alvo 13)
        # ═══════════════════════════════════════════════════════════════════════
        COL["x"] = 1.4                                     # final: coluna afastada da parede do cilindro
        self.an("B3-4")
        igR = integ_estac(W0, tmax=60.0, nome="B3-4 ressonância estacionária")
        bc4, ap4, rots4 = bancada_viva(self, 1.0, igR, nome="B3-4 bancada", k_dy=1.0)   # final: k num ponto fixo da mola, abaixo das linhas de F e v
        self.persiste(sl)
        TW = 1.6                                    # janela: 1 u = 0,25 s
        PX, PY = -7.0, -2.0
        p4_ = painel_eixos(PX, PY, 6.6, 1.0, hneg=1.0, rot_x="t", roty=None)
        jx = curva_janela(lambda t: igR.x(t) / amp(W0), bc4.tau, PX, PY, 6.4, 4.0, 0.8, X, w=3.2)
        jv = curva_janela(lambda t: igR.v(t) / (W0 * amp(W0)), bc4.tau, PX, PY, 6.4, 4.0, 0.8, VEL, w=3.6)
        jF = curva_janela(lambda t: math.cos(W0 * t), bc4.tau, PX, PY, 6.4, 4.0, 0.8, FC, w=2.2)
        lj = VGroup(rot([("x", X)], -1.7, PY + 1.25, size=24), rot([("v", VEL)], -1.1, PY + 1.25, size=24), rot([("F", FC)], -0.5, PY + 1.25, size=24))
        self.add(rots4, p4_, jx, jv, jF)
        self.emenda("POR QUE EMPURRA A FAVOR", keep=(sl, rots4, p4_, jx, jv, jF),
                    entra=(ap4.ver(), *E(rots4, p4_, lj, ritmo=0.4)), rt=0.7)
        yv, yF = 2.4, 2.8                                   # final: linhas de v e F acima do rótulo k (≥ 12 px entre rótulos)
        sv4 = SetaViva(lambda: ((bc4.xbloco(), yv), (bc4.xbloco() + 0.75 * bc4.v() / (W0 * amp(W0)), yv)), VEL, w=3.6)
        sF4 = SetaViva(lambda: ((bc4.xbloco(), yF), (bc4.xbloco() + 0.75 * math.cos(bc4.ang()), yF)), FC, w=3.6)
        rv4 = rot([("v", VEL)], 0, 0, size=24)
        rv4.add_updater(lambda m: m.move_to(P3(-6.2, yv)))
        rF4 = rot([("F", FC)], 0, 0, size=24)
        rF4.add_updater(lambda m: m.move_to(P3(-6.2, yF)))
        hst4 = Line(P3(0, 0), P3(0, 1), stroke_width=1.2, color=DIM)
        hst4.add_updater(lambda m: m.put_start_and_end_on(P3(bc4.xbloco(), 1.7), P3(bc4.xbloco(), yF + 0.1)).set_stroke(opacity=0.5))
        self.add(sv4, sF4, hst4)
        self.play(*E(rv4, rF4, ritmo=0.4), Create(hst4), run_time=0.6)

        # Gatilho 0 (B3-4.1): x = A sen ω₀t
        self.b()
        e1 = col(LIN[0] - 0.25, [("x", X), ("=", WH), ("A", X), (r"\,\mathrm{sen}\,", WH), (r"\omega_0", VEL), ("t", WH)])
        self.esc(e1)

        # Gatilho 1 (B3-4.2): v = ω₀ A cos ω₀t
        self.b()
        e2 = col(LIN[1] - 0.25, [("v", VEL), ("=", WH), (r"\omega_0", VEL), ("A", X), (r"\cos", WH), (r"\omega_0", VEL), ("t", WH)])
        self.esc(e2)
        self.degrau("B3-4.2", "derivando: v = ω₀A cos ω₀t")

        # Gatilho 2 (B3-4.3): F = F₀ cos ω₀t: JUNTO COM v
        self.b()
        e3 = col(LIN[2] - 0.25, [("F", FC), ("=", WH), ("F_0", FC), (r"\cos", WH), (r"\omega_0", VEL), ("t", WH), ("@: JUNTO COM", WH), ("v", VEL)])
        self.esc(e3)

        # Gatilho 3 (B3-4.4): O MOTOR SÓ DÁ ENERGIA
        self.b()
        e4 = col(LIN[3] - 0.25, [("@O MOTOR SÓ DÁ ENERGIA", KC)])
        self.esc(e4)

        # Gatilho 4 (B3-4.p1): "no balanço" — entra o balanço à direita; a mão empurra quando ela vai embora
        self.b()
        t_bal = self.tc()
        WS = 2.2

        def th_b():
            return -0.42 * math.cos(WS * (self.tc() - t_bal))

        def dth_b():
            return 0.42 * WS * math.sin(WS * (self.tc() - t_bal))

        def mao():
            return max(0.0, math.sin(WS * (self.tc() - t_bal))) if th_b() < 0.15 else 0.0

        ap_b = Ap(self, lambda: [o_balanco(4.6, -0.45, 1.75, th_b(), mao=mao(), hw=2.0, pe=-3.5)])   # final: pórtico de 4 u (alvo), base em y = −3,5
        def seat():
            return 4.6 + 1.75 * math.sin(th_b()), -0.45 - 1.75 * math.cos(th_b())

        sFb = SetaViva(lambda: None if mao() < 0.25 else ((seat()[0] - 0.62, seat()[1] + 0.4), (seat()[0] - 0.62 + 0.9 * mao(), seat()[1] + 0.4)), FC, w=3.4)
        VMX = 0.42 * WS * 1.75

        def vseta():
            vx = dth_b() * 1.75 * math.cos(th_b())
            if abs(vx) < 0.12 * VMX:
                return None
            return ((seat()[0], seat()[1] + 1.05), (seat()[0] + 1.0 * vx / VMX, seat()[1] + 1.05))
        sVb = SetaViva(vseta, VEL, w=3.4)
        rFb = rot([("F", FC)], 0, 0, size=26)
        rFb.add_updater(lambda m: m.move_to(P3(seat()[0] - 0.62 + 0.45 * max(mao(), 0.2), seat()[1] + 0.75)).set_opacity(1.0 if mao() >= 0.25 else 0.0))
        rVb = rot([("v", VEL)], 0, 0, size=26)
        rVb.add_updater(lambda m: m.move_to(P3(seat()[0], seat()[1] + 1.4)))
        self.add(sFb, sVb)
        self.play(ap_b.ver(), *E(rFb, rVb, ritmo=0.4), run_time=0.8)
        self.ate_t(min(self.alvo / FPS - 0.6, self.t + 4.5))
        self.marca("13_B3-4_balanco")
        self._fecha(antes=0.5)

        # ═══════════════════════════════════════════════════════════════════════
        # B3-5 · ONDE FICA O PICO EXATO (alvo 14)
        # ═══════════════════════════════════════════════════════════════════════
        COL["x"] = 0.6
        self.an("B3-5")
        ZX, ZY = -7.0, -3.0
        W_A, W_B = 0.6 * W0, 1.2 * W0
        SXz, SYz = 1.0 / (0.1 * W0), 1.0 / 0.2       # 1 u = 0,1 ω₀; 1 u = 0,2·D
        bex = b_fam(0.7)
        pz = painel_eixos(ZX, ZY, 6.3, 4.0, hneg=0.0, rot_x=None, roty=(("A", X), ("/", WH), ("D", X)))
        tkz = VGroup(*[VGroup(seg((ZX + k, ZY - 0.08), (ZX + k, ZY + 0.08), DIM, 1.6),
                              halo(tx(f"{0.6 + 0.1 * k:.1f}".replace(".", ","), ZX + k, ZY - 0.30, size=17, cor=DIM, minimo=20.4))) for k in range(0, 7, 2)])   # v3: 0,3 u sob o eixo
        tky = VGroup(*[VGroup(seg((ZX - 0.06, ZY + k), (ZX + 0.06, ZY + k), DIM, 1.5),
                              tx(f"{0.8 + 0.2 * k:.1f}".replace(".", ","), ZX - 0.3, ZY + k, size=17, cor=DIM, minimo=20.4)) for k in range(1, 5)])
        uw = rot([(r"\omega/\omega_0", DIM)], ZX + 6.85, ZY - 0.4, size=20)
        legz = tx("ATRITO EXAGERADO PARA ENXERGAR", -2.6, ZY + 4.35, size=16, cor=GEO)
        self.add(pz)
        self.emenda("ONDE FICA O PICO", entra=(*E(pz, tkz, tky, ritmo=0.35),), rt=0.4)
        self.play(*E(uw, legz, ritmo=0.4), run_time=0.4)
        st5 = {"b": bex, "norm": False}

        def fA(w):
            if st5["norm"]:
                return 0.8 + 0.72 * amp(w, st5["b"]) / amp(omega_pico(st5["b"]), st5["b"])
            return amp(w, st5["b"]) / D

        def fV(w):
            if st5["norm"]:
                return 0.8 + 0.72 * (w * amp(w, st5["b"])) / (W0 * amp(W0, st5["b"]))
            return w * amp(w, st5["b"]) / (W0 * D)

        cz = ValueTracker(W_A)
        czA = curva_w(lambda w: fA(w) - 0.8, cz, ZX, ZY, SXz, SYz, X, W_A, W_B, w=4.0, n=500)
        czV = curva_w(lambda w: fV(w) - 0.8, cz, ZX, ZY, SXz, SYz, VEL, W_A, W_B, w=3.0, n=500)
        self.add(czA, czV)
        self.play(cz.animate.set_value(W_B), run_time=0.6, rate_func=linear)
        wpk = omega_pico(bex)
        mk_p = VGroup(tracejado((ZX + (wpk - W_A) * SXz, ZY), (ZX + (wpk - W_A) * SXz, ZY + (fA(wpk) - 0.8) * SYz), ANG, 1.6, 0.85))
        mk_0 = VGroup(tracejado((ZX + (W0 - W_A) * SXz, ZY), (ZX + (W0 - W_A) * SXz, ZY + (fV(W0) - 0.8) * SYz), VEL, 1.6, 0.85))
        r_pk = rot([(r"\omega_{\mathrm{pico}}", ANG)], ZX + (wpk - W_A) * SXz - 0.15, ZY + 0.35, size=22)
        r_w0 = rot([(r"\omega_0", VEL)], ZX + (W0 - W_A) * SXz + 0.32, ZY + 0.35, size=22)
        rA_ = rot([("A", X)], ZX + 0.55, ZY + (fA(W_A) - 0.8) * SYz + 0.32, size=22)
        rV_ = rot([(r"\omega", VEL), ("A", X)], ZX + 6.0, ZY + (fV(W_B) - 0.8) * SYz + 0.35, size=22)
        self.play(*E(mk_p, mk_0, ritmo=0.4), *E(r_pk, r_w0, rA_, rV_, ritmo=0.4), run_time=0.6)
        t_z = self.tc()

        def wz():
            return W0 * (0.93 + 0.21 * math.sin(0.55 * (self.tc() - t_z) - 1.2))
        dzA = Dot(radius=0.1, color=X)
        dzA.add_updater(lambda m: m.move_to(P3(ZX + (wz() - W_A) * SXz, ZY + (fA(wz()) - 0.8) * SYz)))
        dzV = Dot(radius=0.1, color=VEL)
        dzV.add_updater(lambda m: m.move_to(P3(ZX + (wz() - W_A) * SXz, ZY + (fV(wz()) - 0.8) * SYz)))
        lz_ = Line(P3(0, 0), P3(0, 1), stroke_width=3.0, color=WH).set_stroke(opacity=0.8)
        lz_.add_updater(lambda m: m.put_start_and_end_on(P3(ZX + (wz() - W_A) * SXz, ZY), P3(ZX + (wz() - W_A) * SXz, ZY + (max(fA(wz()), fV(wz())) - 0.8) * SYz)))
        self.add(lz_, dzA, dzV)

        # Gatilho 0 (B3-5.1): g(ω) = (k − mω²)² + b²ω²
        self.b()
        pg = [("g", WH), ("(", WH), (r"\omega", VEL), (")", WH), ("=", WH), ("(", WH), ("k", KM), ("-", WH), ("m", MAS), (r"\omega", VEL), ("^2", WH),
              (")", WH), ("^2", WH), ("+", WH), ("b", HEAT), ("^2", WH), (r"\omega", VEL), ("^2", WH)]
        g1 = col(0, pg)
        self.esc(g1)

        # Gatilho 1 (B3-5.2): dg/dω = 2(k − mω²)(−2mω) + 2b²ω = 0
        self.b()
        pd2 = [(r"\dfrac{dg}{d\omega}", [WH, WH, WH, WH, VEL]), ("=2", WH), ("(", WH), ("k", KM), ("-", WH), ("m", MAS), (r"\omega", VEL), ("^2", WH), (")", WH),
               ("(", WH), ("-2", WH), ("m", MAS), (r"\omega", VEL), (")", WH), ("+2", WH), ("b", HEAT), ("^2", WH), (r"\omega", VEL), ("=0", WH)]
        g2 = col(1, pd2)
        g2.shift(DOWN * 0.08)
        self.esc(g2)
        self.degrau("B3-5.2", "deriva g em ω e iguala a zero")

        # Gatilho 2 (B3-5.3): cancela o fator 2ω (glyph map) → k − mω² = b²/2m
        self.b()
        p53 = [("k", KM), ("-", WH), ("m", MAS), (r"\omega", VEL), ("^2", WH), ("=", WH), ("b", HEAT), ("^2", WH), ("/", WH), ("2", WH), ("m", MAS)]
        g3 = col(2, p53)
        g3.shift(DOWN * 0.1)
        mp53 = [(I(pd2, 3), I(p53, 0)), (I(pd2, 4), I(p53, 1)), (I(pd2, 5), I(p53, 2)), (I(pd2, 6), I(p53, 3)), (I(pd2, 7), I(p53, 4)),
                (I(pd2, 18)[:1], I(p53, 5)), (I(pd2, 15), I(p53, 6)), (I(pd2, 16), I(p53, 7)), (I(pd2, 10)[1:], I(p53, 9)), (I(pd2, 11), I(p53, 10))]
        rs2 = VGroup(risco(g2, I(pd2, 12)), risco(g2, I(pd2, 17)))
        self.play(Create(rs2), run_time=0.3)
        self.gm("B3-5.2→5.3 cancela 2ω", g2, g3, mp53, rt=0.8, copia=True)
        self.play(FadeOut(rs2), run_time=0.3)
        self.remove(rs2)
        self.degrau("B3-5.3", "cancela 2ω: k − mω² = b²/2m")

        # Gatilho 3 (B3-5.4): ω_pico = √(k/m − b²/2m²) = √(ω₀² − 2γ²) (moldura, duas sublinhas) + chave γ = b/2m
        self.b()
        g4 = col(3, [(r"\omega_{\mathrm{pico}}", ANG), ("=", WH), RZ([("k", KM), ("/", WH), ("m", MAS), ("-", WH), ("b", HEAT), ("^2", WH), ("/", WH),
                                                                     ("2", WH), ("m", MAS), ("^2", WH)])])
        g4.shift(DOWN * 0.12)
        g4b = poe(Fm([("=", WH), RZ([(r"\omega_0", VEL), ("^2", WH), ("-2", WH), (r"\gamma", HEAT), ("^2", WH)])]), LIN[4] - 0.2, COLX + 1.05)
        m54 = moldura(g4.get_left()[0] - 0.18, g4b.get_bottom()[1] - 0.12, g4.get_right()[0] + 0.18, g4.get_top()[1] + 0.1, MOLD)
        chg = rot([(r"\gamma", HEAT), ("=", WH), ("b", HEAT), ("/", WH), ("2", WH), ("m", MAS)], g4b.get_right()[0] + 1.0, LIN[4] - 0.2 + 0.05, size=22, ha="left")
        self.esc(g4, reserva=1.6)
        self.esc(g4b, reserva=0.9)
        self.play(Create(m54), run_time=0.4)
        self.rotulos(chg, ritmo=0.5)
        self.degrau("B3-5.4", "ω_pico = √(k/m − b²/2m²) = √(ω₀² − 2γ²)")

        # Gatilho 4 (B3-5.4b): ω_d = √(ω₀² − γ²) pequeno, GEO, para comparar
        self.b()
        wd_ = rot([(r"\omega_d", GEO), ("=", GEO), RZ([(r"\omega_0", GEO), ("^2", GEO), ("-", GEO), (r"\gamma", GEO), ("^2", GEO)], size=22)],
                  m54.get_right()[0] + 0.2, LIN[3] - 0.1, size=22, ha="left")
        self.rotulos(wd_, ritmo=0.5)

        # Gatilho 5 (B3-5.p1 + 5.5): "Na nossa bancada" — troca para as curvas reais; BANCADA: 6,299 × 6,325 rad/s
        self.b()
        self.play(FadeOut(legz), *[FadeOut(m) for m in (mk_p, mk_0, r_pk)], run_time=0.4)
        self.remove(legz, mk_p, mk_0, r_pk)
        self.sai(czA, czV, tky, rA_, rV_, dzA, dzV, lz_, rt=0.35)
        st5["b"], st5["norm"] = B, True
        cz2 = ValueTracker(W_A)
        czA = curva_w(lambda w: fA(w) - 0.8, cz2, ZX, ZY, SXz, SYz, X, W_A, W_B, w=4.0, n=500)
        czV = curva_w(lambda w: fV(w) - 0.8, cz2, ZX, ZY, SXz, SYz, VEL, W_A, W_B, w=3.0, n=500)
        self.add(czA, czV)
        self.play(cz2.animate.set_value(W_B), run_time=1.6, rate_func=linear)
        rA2 = rot([("A", X)], ZX + 0.35, ZY + (fA(W_A) - 0.8) * SYz + 0.32, size=22)
        rV2 = rot([(r"\omega", VEL), ("A", X)], ZX + 0.55, ZY + (fV(W_A) - 0.8) * SYz - 0.32, size=22)
        self.rotulos(rA2, rV2, ritmo=0.4)
        wpk2 = omega_pico(B)
        mk_p2 = tracejado((ZX + (wpk2 - W_A) * SXz, ZY), (ZX + (wpk2 - W_A) * SXz, ZY + (fA(wpk2) - 0.8) * SYz), ANG, 1.6, 0.85)
        mk_02 = tracejado((ZX + (W0 - W_A) * SXz, ZY), (ZX + (W0 - W_A) * SXz, ZY + (fV(W0) - 0.8) * SYz), VEL, 1.6, 0.55)
        lgb = tx("BANCADA (CURVAS NORMALIZADAS)", -2.6, ZY + 4.35, size=16, cor=GEO)
        self.play(Create(mk_p2), Create(mk_02), caneta(pend_txt(lgb), ritmo=0.45), run_time=0.8)
        self._reg_pena(lgb)
        t_cur5 = self.tc()   # final: cursor ω percorre as curvas até o fim (tela viva)
        self.add(varredor(self, lambda: ZX + 0.06 + 6.1 * (((self.tc() - t_cur5) / 6.0) % 1.0), ZY, ZY + 3.9, cor=VEL))
        g5 = col(-1.4, [("@BANCADA:", WH), ("6{,}299", ANG), (r"\times", WH), ("6{,}325", VEL), (r"\ \mathrm{rad/s}", WH)])
        self.esc(g5)

        # Gatilho 6 (B3-5.6): VELOCIDADE: PICO EXATO EM ω₀
        self.b()
        g6 = col(-1.85, [("@VELOCIDADE: PICO EXATO EM", WH), (r"\omega_0", VEL)])
        self.esc(g6)

        # Gatilho 7 (B3-5.7): ✓ QUASE no mini-cartão (linha 1), com a linha 2 já marcada
        self.b()
        mc5, ck5 = mini_cartao_em(0, rotulo="QUASE", oks=(1,))
        self.play(*E(mc5, ritmo=0.3), run_time=0.5)
        self.play(Create(ck5[0]), caneta(pend_txt(ck5[1]), ritmo=0.4), run_time=0.7)
        self.ponte_log("B3-5 mini-cartão ✓ QUASE linha 1")
        self.marca("14_B3-5_pico_exato")
        self.encerra(rt=0.4)
