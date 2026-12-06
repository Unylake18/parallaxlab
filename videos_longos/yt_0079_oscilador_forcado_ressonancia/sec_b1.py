"""yt_0079 · PB1 = B1-1 a bancada com motor: a equação · B1-2 x = x_h + x_p · B1-3 dois ritmos (alvos 05–06)."""
from k79 import *  # noqa: F401,F403

DOT = r"\dot{x}"
DDOT = r"\ddot{x}"


def P_EQ4():
    return [("m", MAS), (DDOT, ACC), ("+", WH), ("b", HEAT), (DOT, VEL), ("+", WH), ("k", KM), ("x", X),
            ("=", WH), ("F_0", FC), (r"\cos", WH), (r"\omega", VEL), ("t", WH)]


class PB1(Base):
    ANTES = "COMO VOCÊ VIU NO ENSINO MÉDIO"

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # B1-1 · A BANCADA COM MOTOR: A EQUAÇÃO (alvo 05)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B1-1")
        COL["x"] = 1.4                      # final: coluna a x = 1,4 nas cenas com bancada (≥ 0,45 u da parede do cilindro)
        piso = -0.9
        DY = piso                          # v3: conjunto 0,9 u mais baixo
        ig = integ(W_BAT, tmax=80.0, nome="B1-1 ω=5 do repouso")
        bc, ap, rots = bancada_viva(self, piso, ig, nome="B1-1 bancada")
        self.add(rots)
        self.emenda("A BANCADA COM MOTOR", keep=(rots,), entra=(ap.ver(), *E(rots, ritmo=0.4)), rt=0.7)

        # rótulo do suporte: D cos ωt (laranja/violeta) + marcas do curso ±D sob o suporte
        rD = rot([("D", X), (r"\cos", WH), (r"\omega", VEL), ("t", WH)], -7.25, 1.78 + DY, size=26, ha="left")
        marc = VGroup(
            seg((SUP_X - RP, 1.22 + DY), (SUP_X - RP, 1.36 + DY), X, 1.8), seg((SUP_X + RP, 1.22 + DY), (SUP_X + RP, 1.36 + DY), X, 1.8),
            seg((SUP_X - RP, 1.29 + DY), (SUP_X + RP, 1.29 + DY), X, 1.4),
        )
        cur_s = Dot(P3(SUP_X, 1.29 + DY), radius=0.05, color=X)
        cur_s.add_updater(lambda m: m.move_to(P3(SUP_X + bc.ds(), 1.29 + DY)))
        hst = Line(P3(SUP_X, 1.29 + DY), P3(SUP_X, 1.0 + DY), stroke_width=1.4, color=X).set_stroke(opacity=0.7)
        hst.add_updater(lambda m: m.put_start_and_end_on(P3(SUP_X + bc.ds(), 1.29 + DY), P3(SUP_X + bc.ds(), 1.02 + DY)))
        lmot = tx("MOTOR", -6.35, -0.85 + DY, size=15, cor=VEL, ha="left")

        # painel sob a bancada: mão (azul) e bloco (laranja) em janela que rola (1 u = 1 s; 1 u = 10 cm)
        # v3: sem painel sob a bancada (alvo 05): o conjunto fica centrado na vertical
        pj = jm = jb = lj_m = lj_b = VGroup()

        # Gatilho 0 (B1-1.p1): "o motor gira"
        self.b()
        self.add(cur_s, hst)
        self.play(*E(marc, ritmo=0.4), GrowFromCenter(cur_s), Create(hst), caneta(pend_txt(rD), ritmo=0.45),
                  caneta(pend_txt(lmot), ritmo=0.45), run_time=1.0)
        self._reg_pena(rD)

        # setas vivas em cima do bloco: mola (azul-gelo) e amortecedor (HEAT); comprimentos ∝ força do instante
        ESC_K, ESC_B = 0.55, 2.4               # u/N (a força do amortecedor é pequena: escala própria)

        def f_mola():
            return K * (D * math.cos(bc.ang()) - bc.xm())

        def f_amort():
            return -B * bc.v()

        y_k, y_b = 1.15 + DY, 2.15 + DY
        sk = SetaViva(lambda: ((bc.xbloco(), y_k), (bc.xbloco() + ESC_K * f_mola(), y_k)), KM, w=3.4)
        sb = SetaViva(lambda: ((bc.xbloco(), y_b), (bc.xbloco() + ESC_B * f_amort(), y_b)), HEAT, w=3.4)
        lk_ = rot([("k", KM), ("(", WH), ("D", X), (r"\cos", WH), (r"\omega", VEL), ("t", WH), ("-", WH), ("x", X), (")", WH)],
                  -5.0, y_k + 0.20, size=22)
        lk_.add_updater(lambda m: m.move_to(P3(bc.xbloco(), y_k + 0.4)))
        lb_ = rot([("-", WH), ("b", HEAT), (DOT, VEL)], -5.0, y_b + 0.20, size=22)
        lb_.add_updater(lambda m: m.move_to(P3(bc.xbloco(), y_b + 0.27)))
        hk = Line(P3(0, 0), P3(0, 0), stroke_width=1.2, color=DIM)
        hk.add_updater(lambda m: m.put_start_and_end_on(P3(bc.xbloco(), 0.82 + DY), P3(bc.xbloco(), y_k)).set_stroke(opacity=0.55))   # final: a tracejada para na altura da bancada (≤ piso + 1,15 u)

        # Gatilho 1 (B1-1.1): MOLA: k(D cos ωt − x); D cos ωt voa do rótulo do suporte
        self.b()
        pm = [("k", KM), ("(", WH), ("D", X), (r"\cos", WH), (r"\omega", VEL), ("t", WH), ("-", WH), ("x", X), (")", WH)]
        l1 = col(LIN[0] - 0.9, [("@MOLA:", WH)] + pm)
        self.add(sk, hk)
        self.play(Create(hk), *E(lk_, ritmo=0.5), caneta(pend_txt(l1[0]), ritmo=0.5), run_time=1.0)
        self._reg_pena(l1[0])
        voo = ii(pm, 2) + ii(pm, 3) + ii(pm, 4) + ii(pm, 5)
        self.escreve(l1[1], voos=[(rD, voo)], ritmo=0.7, nota="D cos ωt do suporte")
        ja_escrita(l1)

        # Gatilho 2 (B1-1.2): AMORTECEDOR: −b ẋ
        self.b()
        l2 = col(LIN[1] - 0.9, [("@AMORTECEDOR:", WH), ("-", WH), ("b", HEAT), (DOT, VEL)])
        self.add(sb)
        self.play(*E(lb_, ritmo=0.5), run_time=0.6)
        self.esc(l2)

        # Gatilho 3 (B1-1.3): m ẍ = kD cos ωt − kx − bẋ
        self.b()
        p3 = [("m", MAS), (DDOT, ACC), ("=", WH), ("k", KM), ("D", X), (r"\cos", WH), (r"\omega", VEL), ("t", WH),
              ("-", WH), ("k", KM), ("x", X), ("-", WH), ("b", HEAT), (DOT, VEL)]
        l3 = col(LIN[2] - 0.9, p3)
        self.esc(l3)
        self.degrau("B1-1.3", "segunda lei: mẍ = kD cos ωt − kx − bẋ")

        # Gatilho 4 (B1-1.4): −kx e −bẋ atravessam a igualdade (glyph map) → mẍ + bẋ + kx = F₀ cos ωt
        self.b()
        p4 = P_EQ4()
        l4 = col(LIN[3] - 0.9, p4)
        I3 = lambda k: ii(p3, k)  # noqa: E731
        I4 = lambda k: ii(p4, k)  # noqa: E731
        mapa = [(I3(0), I4(0)), (I3(1), I4(1)), (I3(2), I4(8)), (I3(3) + I3(4), I4(9)), (I3(5), I4(10)),
                (I3(6), I4(11)), (I3(7), I4(12)), (I3(8), I4(5)), (I3(9), I4(6)), (I3(10), I4(7)),
                (I3(11), I4(2)), (I3(12), I4(3)), (I3(13), I4(4))]
        self.gm("B1-1.3→1.4", l3, l4, mapa, rt=1.6, copia=True)
        self.degrau("B1-1.4", "−kx e −bẋ atravessam: mẍ + bẋ + kx = F₀ cos ωt")

        # Gatilho 5 (B1-1.5): F₀ = kD + chave azul sob kD na linha 3
        self.b()
        l5 = col(LIN[4] - 0.9, [("F_0", FC), ("=", WH), ("k", KM), ("D", X)])
        g_kd = VGroup(*[l3[0][i] for i in I3(3) + I3(4)])
        x0_, x1_ = g_kd.get_left()[0] - 0.03, g_kd.get_right()[0] + 0.03
        yb_ = g_kd.get_bottom()[1] - 0.07
        ch = VMobject().set_points_as_corners([P3(x0_, yb_ + 0.06), P3(x0_, yb_), P3(x1_, yb_), P3(x1_, yb_ + 0.06)]).set_stroke(FC, 2.2)
        self.play(Create(ch), run_time=0.4)
        self.esc(l5)
        self.degrau("B1-1.5", "F₀ = kD (a força chega pela mola)")
        self.marca("05_B1-1_bancada_equacao")
        self._fecha(antes=0.6)

        # ═══════════════════════════════════════════════════════════════════════
        # B1-2 · EQUAÇÃO COM SEGUNDO MEMBRO: x = x_h + x_p
        # ═══════════════════════════════════════════════════════════════════════
        for m in (l1, l2, l3, l5, ch, sk, sb, lk_, lb_, hk, rD, marc, cur_s, hst, lmot, pj, jm, jb, lj_m, lj_b):
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in (l1, l2, l3, l5, ch, sk, sb, lk_, lb_, hk, rD, marc, cur_s, hst, lmot, pj, jm, jb, lj_m, lj_b)], run_time=0.4)
        self.remove(l1, l2, l3, l5, ch, sk, sb, lk_, lb_, hk, rD, marc, cur_s, hst, lmot, pj, jm, jb, lj_m, lj_b)
        COL["x"] = 0.6
        self.an("B1-2")
        self.persiste(l4, rots)
        self.titulo("EQUAÇÃO COM SEGUNDO MEMBRO", rt=0.6, extra=(l4.animate.shift(UP * (2.95 - (LIN[3] - 0.9))),))

        # cenário dos painéis: partida do repouso com ω = 4 rad/s; x_p = estacionário; x_h = x − x_p
        ig4 = integ(W_B41, tmax=40.0, nome="B1-2 ω=4")
        fxp = lambda t: xp(t, W_B41) * 100   # noqa: E731  (cm)
        fxh = lambda t: ig4.x(t) * 100 - fxp(t)   # noqa: E731
        fx = lambda t: ig4.x(t) * 100   # noqa: E731
        SY = 0.15                             # 1 u ≈ 6,7 cm
        Y_H, Y_P, Y_S = 1.6, -0.4, -2.4

        def pan(oy, nome, cor):
            g = painel_eixos(-7.0, oy, 6.0, 0.95, rot_x="t", roty=((nome, cor),))
            return g

        pH, pP, pS = pan(Y_H, "x_h", X1), pan(Y_P, "x_p", X2), pan(Y_S, "x", X)
        mais = rot([("+", WH)], -7.2, (Y_H + Y_P) / 2, size=30)
        igual = rot([("=", WH)], -7.2, (Y_P + Y_S) / 2, size=30)

        # Gatilho 0 (B1-2.1): L[x] = mẍ + bẋ + kx  (o lado esquerdo voa da equação)
        self.b()
        pL = [("L", WH), ("[", WH), ("x", X), ("]", WH), ("=", WH)] + P_EQ4()[:8]
        n1 = poe(Fm(pL), 2.25)
        self.escreve(n1, voos=[(VGroup(*[l4[0][i] for i in ii(P_EQ4(), 0) + ii(P_EQ4(), 1) + ii(P_EQ4(), 2) + ii(P_EQ4(), 3)
                                         + ii(P_EQ4(), 4) + ii(P_EQ4(), 5) + ii(P_EQ4(), 6) + ii(P_EQ4(), 7)]),
                               sum([ii(pL, k) for k in range(5, 13)], []))], ritmo=0.6, nota="lado esquerdo")

        # Gatilho 1 (B1-2.2): L[x_h] = 0 + painel x_h traçado por cursor
        self.b()
        n2 = poe(Fm([("L", WH), ("[", WH), ("x_h", X1), ("]", WH), ("=0", WH)]), 1.5)
        self.sai(rots, aps=(ap,))
        tH = TempoSim(self)
        tHl = lambda: min(tH(), 6.0)   # noqa: E731  (v3: o traço desenhado fica; não esvazia)
        cH = curva_cursor(fxh, tHl, -7.0, Y_H, 1.0, SY, X1, 6.0, w=3.2)
        cur0 = varredor(self, lambda: -7.0 + (tH() % 6.0), Y_H + 0.95, Y_H - 0.95)
        self.add(pH, cH, cur0)
        self.play(*E(pH, ritmo=0.35), run_time=0.6)
        self.esc(n2)

        # Gatilho 2 (B1-2.3): L[x_p] = F₀ cos ωt + painel x_p
        self.b()
        n3 = poe(Fm([("L", WH), ("[", WH), ("x_p", X2), ("]", WH), ("=", WH), ("F_0", FC), (r"\cos", WH), (r"\omega", VEL), ("t", WH)]), 0.75)
        tP = TempoSim(self)
        tPl = lambda: min(tP(), 6.0)   # noqa: E731
        cP = curva_cursor(fxp, tPl, -7.0, Y_P, 1.0, SY, X2, 6.0, w=3.6)
        self.remove(cur0)
        cur1 = varredor(self, lambda: -7.0 + (tP() % 6.0), Y_P + 0.95, Y_P - 0.95)   # v3: o cursor fica no painel que está falando
        self.add(pP, cP, cur1)
        self.play(*E(pP, ritmo=0.35), run_time=0.6)
        self.esc(n3)

        # Gatilho 3 (B1-2.4): L[x_h + x_p] = 0 + F₀ cos ωt
        self.b()
        n4 = poe(Fm([("L", WH), ("[", WH), ("x_h", X1), ("+", WH), ("x_p", X2), ("]", WH), ("=0+", WH),
                     ("F_0", FC), (r"\cos", WH), (r"\omega", VEL), ("t", WH)]), 0.0)
        self.esc(n4)
        self.degrau("B1-2.4", "linearidade: L[x_h + x_p] = 0 + F₀ cos ωt")

        # Gatilho 4 (B1-2.p1): "É como uma receita" — a soma traçada por cursor no 3º painel
        self.b()
        tS = TempoSim(self)
        tSl = lambda: min(tS(), 6.0)   # noqa: E731  (v3: x_h e x_p ficam inteiros enquanto a soma se traça)
        cS = curva_cursor(fx, tSl, -7.0, Y_S, 1.0, SY, X, 6.0, w=4.0)
        self.remove(cur1)
        cur = varredor(self, lambda: -7.0 + (tS() % 6.0), Y_S + 0.95, Y_S - 0.95)
        self.add(pS, cS, cur)
        self.play(*E(pS, mais, igual, ritmo=0.35), run_time=0.7)

        # Gatilho 5 (B1-2.5): x = x_h + x_p em moldura turquesa
        self.b()
        n5 = poe(Fm([("x", X), ("=", WH), ("x_h", X1), ("+", WH), ("x_p", X2)]), -0.75)
        mol = moldura(n5.get_left()[0] - 0.22, n5.get_bottom()[1] - 0.17, n5.get_right()[0] + 0.22, n5.get_top()[1] + 0.17, MOLD)
        self.esc(n5, reserva=0.6)
        self.play(Create(mol), run_time=0.5)
        self.degrau("B1-2.5", "toda solução: x = x_h + x_p")
        self._fecha(antes=0.6)

        # ═══════════════════════════════════════════════════════════════════════
        # B1-3 · DOIS RITMOS: O PRÓPRIO MORRE, O DO MOTOR FICA (alvo 06)
        # ═══════════════════════════════════════════════════════════════════════
        sai_ = [l4, n1, n2, n3, n4, pS, cS, cur, mais, igual, pH, cH, pP, cP]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.an("B1-3")
        self.persiste(n5, mol)
        self.titulo("DOIS RITMOS", rt=0.6)
        OY_H, OY_P = 1.0, -2.0
        SY3 = 0.22                            # 1 u ≈ 4,5 cm
        qH = painel_eixos(-7.0, OY_H, 6.0, 0.95, rot_x=None, roty=(("x_h", X1),))
        qP = painel_eixos(-7.0, OY_P, 6.0, 0.95, rot_x=None, roty=(("x_p", X2),))
        tk_ = VGroup(ticks_fundo(-7.0, OY_P - 1.0, [1, 2, 3, 4, 5, 6], 1.0, unit="s"), ticks_fundo(-7.0, OY_H - 1.0, [1, 2, 3, 4, 5, 6], 1.0, unit="s"))
        env = VGroup(
            pct(np.linspace(0, 6, 60) - 7.0, OY_H + SY3 * 3.9 * np.exp(-GAMMA * np.linspace(0, 6, 60)), HEAT, w=2.2),
            pct(np.linspace(0, 6, 60) - 7.0, OY_H - SY3 * 3.9 * np.exp(-GAMMA * np.linspace(0, 6, 60)), HEAT, w=2.2),
        )
        fh = lambda t: 3.9 * math.exp(-GAMMA * t) * math.cos(WD * t)   # noqa: E731 (cm, x_h livre com B = 3,9 cm)
        fp = lambda t: xp(t, W_B41) * 100   # noqa: E731
        lab_h = linha([("@RITMO PRÓPRIO:", VEL), (r"\omega_d", VEL)], size=28.5, tsize=20.6)
        poe_em(lab_h, -3.6, OY_H + 1.05, "left")
        lab_p = linha([("@RITMO DO MOTOR:", VEL), (r"\omega", VEL)], size=28.5, tsize=20.6)
        poe_em(lab_p, -3.6, OY_P + 1.05, "left")
        tq = TempoSim(self)
        loop = lambda: tq() % 7.0   # noqa: E731
        c3h = curva_cursor(fh, loop, -7.0, OY_H, 1.0, SY3, X1, 6.0, w=3.4)
        c3h.set_stroke(opacity=1)
        c3p = curva_cursor(fp, loop, -7.0, OY_P, 1.0, SY3, X2, 6.0, w=3.8)
        cur3 = varredor(self, lambda: -7.0 + min(6.0, loop()), OY_H + 0.95, OY_H - 0.95)   # final: cursor só no painel lido (começa no x_h)
        self.add(qH, qP, c3h, c3p, cur3)
        self.play(*E(qH, qP, tk_, ritmo=0.35), run_time=0.7)

        # Gatilho 0 (B1-3.1): x_h = B e^{−γt} cos(ω_d t + φ₀)  (x_h voa do painel)
        self.b()
        ph = [("x_h", X1), ("=", WH), ("B", X1), ("e^{-", WH), (r"\gamma", HEAT), ("t}", WH), (r"\cos", WH), ("(", WH),
              (r"\omega_d", VEL), ("t", WH), ("+", WH), (r"\varphi_0", ANG), (")", WH)]
        h1 = poe(Fm([("x_h", X1), ("=", WH), ("B", X1), (r"e^{-\gamma t}", [WH, WH, HEAT, WH]), (r"\cos", WH), ("(", WH),
                     (r"\omega_d", VEL), ("t", WH), ("+", WH), (r"\varphi_0", ANG), (")", WH)]), 2.25)
        self.add(env)
        self.play(*E(env, ritmo=0.4), *E(lab_h, ritmo=0.4), run_time=0.8)
        self.escreve(h1, voos=[(qH[3], [0, 1])], ritmo=0.6, nota="x_h do painel")

        # Gatilho 1 (B1-3.2): TRANSIENTE: MORRE
        self.b()
        h2 = col(LIN[3] + 1.25, [("@TRANSIENTE: MORRE", HEAT)])
        self.esc(h2)

        # Gatilho 2 (B1-3.3): x_p: ESTACIONÁRIO, FICA
        self.b()
        h3 = col(0.75, [("x_p", X2), (":", WH), ("@ESTACIONÁRIO, FICA", WH)])
        cur3.clear_updaters()
        self.remove(cur3)
        cur3 = varredor(self, lambda: -7.0 + min(6.0, loop()), OY_P + 0.95, OY_P - 0.95)   # o cursor passa ao painel do x_p
        self.add(cur3)
        self.play(*E(lab_p, ritmo=0.4), run_time=0.6)
        self.esc(h3)
        self.ate_t(self.t + 5.0)
        self.marca("06_B1-3_dois_ritmos")
        self.encerra(rt=0.4)
