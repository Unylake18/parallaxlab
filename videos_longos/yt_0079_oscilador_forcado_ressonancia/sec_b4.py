"""yt_0079 · PB4 = B4-1 solução completa · B4-2 o motor apaga a memória · B4-3 cresce e satura · B4-4 batimento que morre (alvos 15–18)."""
from k79 import *  # noqa: F401,F403


class PB4(Base):
    ANTES = "ONDE FICA O PICO"

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # B4-1 · A SOLUÇÃO COMPLETA: TRANSIENTE + ESTACIONÁRIO (alvo 15)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B4-1")
        ig4 = integ(W_B41, tmax=40.0, nome="B4-1 ω=4 do repouso")
        fp = lambda t: xp(t, W_B41) * 100   # noqa: E731 (cm)
        fx = lambda t: ig4.x(t) * 100   # noqa: E731
        fh = lambda t: fx(t) - fp(t)   # noqa: E731
        SY, SX, TM = 0.18, 0.5, 13.0                       # 1 u ≈ 5,6 cm; 1 u = 2 s
        Ys = (1.8, -0.2, -2.2)                             # final: painéis 0,2 u mais baixos (selo × x_h ≥ 12 px)
        pans = VGroup(*[painel_eixos(-7.0, y, 6.6, 0.75, hneg=0.75, rot_x="t", roty=((nm, c),))
                        for y, nm, c in zip(Ys, ("x_h", "x_p", "x"), (X1, X2, X))])
        sinais = VGroup(rot([("+", WH)], -7.3, 0.8, size=30), rot([("=", WH)], -7.3, -1.2, size=30))
        sl = selo_em(0.0)
        tA = TempoSim(self)
        tB = TempoSim(self)
        tB.muda(0.0)
        tAl = lambda: tA() % (TM + 1.5)   # noqa: E731
        tBl = lambda: tB() % (TM + 1.5)   # noqa: E731
        ch = curva_cursor(fh, tAl, -7.0, Ys[0], SX, SY, X1, TM, w=3.0, n=700)
        env = VGroup(*[pct(-7.0 + SX * np.linspace(0, TM, 70), Ys[0] + sg * SY * 3.35 * np.exp(-GAMMA * np.linspace(0, TM, 70)), HEAT, w=2.0, op=0.8)
                       for sg in (1, -1)])
        cp = curva_cursor(fp, tAl, -7.0, Ys[1], SX, SY, X2, TM, w=3.6, n=700)
        cs = curva_cursor(fx, tBl, -7.0, Ys[2], SX, SY, X, TM, w=4.0, n=700)
        vr1 = VGroup(*[varredor(self, lambda: -7.0 + SX * min(TM, tAl()), y + 0.75, y - 0.75) for y in Ys])   # v3: a barra fica em cada painel, não atravessa os três
        self.add(pans, ch, cp, cs, *vr1)
        self.emenda("A SOLUÇÃO COMPLETA", keep=(pans, ch, cp, cs, *vr1), entra=(*E(pans, sinais, ritmo=0.35), *E(sl, ritmo=0.35)), rt=0.7)
        self.add(sinais)
        self.play(*E(env, ritmo=0.4), run_time=0.6)
        self.ponte_log("B4-1 selo O QUE O ENSINO MÉDIO NÃO MOSTRA")

        # Gatilho 0 (B4-1.1): x = B e^{−γt} cos(ω_d t + φ₀) + A cos(ωt − δ) (duas sublinhas)
        self.b()
        a1 = col(LIN[0] - 0.25, [("x", X), ("=", WH), ("B", X1), (r"e^{-\gamma t}", [WH, WH, HEAT, WH]), (r"\cos", WH), ("(", WH), (r"\omega_d", VEL),
                                 ("t", WH), ("+", WH), (r"\varphi_0", ANG), (")", WH)])
        a1b = poe(Fm([("+", WH), ("A", X2), (r"\cos", WH), ("(", WH), (r"\omega", VEL), ("t", WH), ("-", WH), (r"\delta", ANG), (")", WH)]), LIN[1] - 0.25, COLX + 0.55)
        self.esc(a1, reserva=1.2)
        self.esc(a1b)

        # Gatilho 1 (B4-1.2): B, φ₀: CONDIÇÕES INICIAIS
        self.b()
        a2 = col(LIN[2], [("B", X1), (",", WH), (r"\varphi_0", ANG), (":", WH), ("@CONDIÇÕES INICIAIS", WH)])
        self.esc(a2)

        # Gatilho 2 (B4-1.3): A, δ: SÓ O MOTOR E O OSCILADOR
        self.b()
        a3 = col(LIN[3], [("A", X2), (",", WH), (r"\delta", ANG), (":", WH), ("@SÓ O MOTOR E O OSCILADOR", WH)])
        self.esc(a3)

        # Gatilho 3 (B4-1.p1): "a soma" — os três refazem juntos, com um cursor que liga os painéis
        self.b()
        tA.segs = [(self.tc(), 0.0, 1.0, math.inf)]
        tB.segs = [(self.tc(), 0.0, 1.0, math.inf)]
        self.ate_t(min(self.alvo / FPS - 0.5, self.t + TM))
        self.marca("15_B4-1_solucao_completa")
        self._fecha(antes=0.5)
        # ═══════════════════════════════════════════════════════════════════════
        # B4-2 · O MOTOR APAGA A MEMÓRIA (alvo 16)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B4-2")
        SX2, SY2, TM2 = 0.532, 1.0 / 6.5, 25.0              # 25 s em 13,3 u; 1 u = 6,5 cm
        OY2, HY2 = 0.3, 2.0                                  # v3: painel sobe 0,3 u; eixo de tempo desenhado na base (y = −1,7)
        p2_ = painel_eixos(-7.0, OY2, 13.3, HY2, hneg=HY2, rot_x=None, roty=(("x", X),))
        tk2 = ticks_fundo(-7.0, OY2 - HY2, [5, 10, 15, 20, 25], SX2, unit="s")
        CIS = [(0.0, 0.0, X, "REPOUSO"), (0.10, 0.0, TURQ, "10 cm"), (-0.05, 0.5, GEO, "−5 cm")]
        igs = [integ(W_B41, x0=x0, v0=v0, tmax=30.0, nome=f"B4-2 {nm}") for x0, v0, _, nm in CIS]
        t2 = TempoSim(self)
        t2.muda(0.0)
        t2l = lambda: t2() % (TM2 + 2.0)   # noqa: E731
        cs2 = [curva_cursor(lambda t, ig=ig: ig.x(t) * 100, t2l, -7.0, OY2, SX2, SY2, c, TM2, w=3.0, n=1400) for ig, (_, _, c, _) in zip(igs, CIS)]
        rots2 = VGroup()
        for i, (_, _, c, nm) in enumerate(CIS):
            yl = 2.05 - 0.40 * i
            rots2.add(pilula(VGroup(seg((4.4, yl), (4.9, yl), c, 3.0), tx(nm, 5.05, yl, size=16, cor=c, ha="left")), px_=0.12, py_=0.08))   # final: pílula escura opaca acima do cursor
        gam = col(3.1, [(r"\gamma", HEAT), ("=", WH), ("b", HEAT), ("/", WH), ("2", WH), ("m", MAS), ("=", WH), ("0{,}40", HEAT), ("/", WH), ("(2", WH),
                         (r"\cdot", WH), ("0{,}50", MAS), (")", WH), ("=", WH), ("0{,}40", HEAT), (r"\ \mathrm{s}^{-1}", WH)], x=-7.0)
        gam._coluna = False
        regua = VGroup(*[VGroup(tx(pc_, -7.0 + 2.5 * k * SX2, OY2 + HY2 + 0.28, size=16, cor=HEAT),
                                tracejado((-7.0 + 2.5 * k * SX2, OY2 - HY2), (-7.0 + 2.5 * k * SX2, OY2 + HY2 + 0.02), HEAT, 1.4, 0.55))
                         for k, pc_ in zip((1, 2, 3, 4), ("37 %", "14 %", "5 %", "2 %"))])   # v3: valores presos a tracejados em t = 2,5; 5; 7,5; 10 s
        vr2 = varredor(self, lambda: -7.0 + SX2 * min(TM2, t2l()), OY2 + HY2, OY2 - HY2)
        self.add(p2_, *cs2, vr2)
        self.emenda("O MOTOR APAGA A MEMÓRIA", keep=(p2_, *cs2, vr2), entra=(*E(p2_, tk2, ritmo=0.35),), rt=0.7)

        # Gatilho 0 (B4-2.p1): "três jeitos diferentes" — os três traços começam juntos
        self.b()
        t2.segs = [(self.tc(), 0.0, 1.0, math.inf)]
        self.play(*E(rots2, ritmo=0.45), run_time=0.8)
        self.esc(gam, rmax=0.8)
        self.degrau("B4-2.0", "γ = b/2m = 0,40/(2·0,50) = 0,40 s⁻¹")

        # Gatilho 1 (B4-2.1): e^{−γt}: 37 % EM 2,5 s · 2 % EM 10 s; a régua em linha separada, mais baixa
        self.b()
        self.play(FadeOut(gam), run_time=0.3)
        self.remove(gam)
        b1 = linha([(r"e^{-\gamma t}", [WH, WH, HEAT, WH]), ("@: 37 % EM 2,5 s · 2 % EM 10 s", WH)])
        poe_em(b1, -3.3, -2.85, "center")
        b1._coluna = False
        self.play(*E(regua, ritmo=0.4), run_time=0.8)
        self.esc(b1)
        gv = linha([(r"\gamma", HEAT), ("=", WH), ("0{,}40", HEAT), (r"\ \mathrm{s}^{-1}", WH)], size=28.5)   # final: o valor de γ fica à vista (acima do painel, fora do cursor)
        poe_em(gv, 4.4, 2.75, "left")
        gv._coluna = False
        self.esc(gv)
        self.degrau("B4-2.1", "e^{−γt}: 37 % em 2,5 s, 2 % em 10 s")

        # Gatilho 2 (B4-2.2): DEPOIS, SÓ O ESTACIONÁRIO
        self.b()
        b2 = linha("DEPOIS, SÓ O ESTACIONÁRIO")
        poe_em(b2, 2.9, -2.85, "center")
        b2._coluna = False
        self.esc(b2)
        print(f"[din] B4-2 dif aos 20 s: {max(abs(igs[0].x(20) - igs[1].x(20)), abs(igs[0].x(20) - igs[2].x(20))) * 1000:.4f} mm")
        self.ate_t(min(self.alvo / FPS - 0.5, t2.segs[0][0] + TM2 - 0.2))
        self.marca("16_B4-2_memoria")
        self._fecha(antes=0.5)

        # ═══════════════════════════════════════════════════════════════════════
        # B4-3 · NO RITMO, PARTINDO DO REPOUSO: CRESCE E SATURA (alvo 17)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B4-3")
        OY3 = 0.35
        SX3, SY3, TM3 = 1.06, 1.0 / 7.4, 12.5               # 12,5 s em 13,3 u; 1 u = 7 cm
        igR = integ(W0, tmax=30.0, nome="B4-3 ressonância do repouso")
        p3_ = painel_eixos(-7.0, OY3, 13.3, 2.2, hneg=2.2, rot_x=None, roty=(("x", X),))
        tk3 = ticks_fundo(-7.0, OY3 - 2.2, [2, 4, 6, 8, 10, 12], SX3, unit="s")   # v3: eixo na base (y = −1,85)
        sl3 = selo_em(0.0)
        Am = amp(W0) * 100
        ts_ = np.linspace(0, TM3, 120)
        envl = VGroup(*[pct(-7.0 + ts_ * SX3, OY3 + sg * SY3 * Am * (1 - np.exp(-GAMMA * ts_)), X1, w=2.2, op=0.9) for sg in (1, -1)])
        t3 = TempoSim(self)
        t3.muda(0.0)
        t3l = lambda: t3() % (TM3 + 2.0)   # noqa: E731
        c3 = curva_cursor(lambda t: igR.x(t) * 100, t3l, -7.0, OY3, SX3, SY3, X, TM3, w=3.2, n=1500)
        vr3 = varredor(self, lambda: -7.0 + SX3 * min(TM3, t3l()), OY3 + 2.2, OY3 - 2.2)
        self.add(p3_, c3, vr3)
        self.emenda("NO RITMO, DO REPOUSO", keep=(p3_, c3, vr3), entra=(*E(p3_, tk3, ritmo=0.35), *E(sl3, ritmo=0.35)), rt=0.7)
        self.ponte_log("B4-3 selo O QUE O ENSINO MÉDIO NÃO MOSTRA")

        # Gatilho 0 (B4-3.1): ENVELOPE: (F₀/bω₀)(1 − e^{−γt}) — o traço cresce em 0,5×
        self.b()
        t3.segs = [(self.tc(), 0.0, 0.5, math.inf)]
        self.play(*E(envl, ritmo=0.4), run_time=1.0)
        c1 = linha([("@ENVELOPE:", WH), ("(", WH), ("F_0", FC), ("/", WH), ("b", HEAT), (r"\omega_0", VEL), (")", WH), ("(1-", WH),
                    (r"e^{-\gamma t}", [WH, WH, HEAT, WH]), (")", WH)])
        poe_em(c1, 0.0, -2.85, "center")
        c1._coluna = False
        self.esc(c1)

        # Gatilho 1 (B4-3.2): COMEÇO: 6,3 cm/s, COMO SEM ATRITO — um texto só — e a reta inicial tangente (GEO)
        self.b()
        reta = pct(-7.0 + np.array([0, 1.0]) * SX3, OY3 + np.array([0, 6.325 * 1.0]) * SY3, GEO, w=2.2, op=0.9)
        c2 = linha("COMEÇO: 6,3 cm/s, COMO SEM ATRITO")
        poe_em(c2, 0.0, -3.5, "center")
        c2._coluna = False
        self.play(*E(reta, ritmo=0.4), run_time=0.6)
        self.esc(c2)

        # Gatilho 2 (B4-3.p1): "Mas quanto maior a amplitude" — a reta segue e se separa do envelope
        self.b()
        reta2 = pct(-7.0 + np.array([1.0, 2.7]) * SX3, OY3 + np.array([6.325, 6.325 * 2.7]) * SY3, GEO, w=2.2, op=0.9)
        self.play(*E(reta2, ritmo=0.4), run_time=1.0)

        # Gatilho 3 (B4-3.p2): "satura" — linha de 15,8 cm acende (mesma cor do envelope), o rótulo acima, em x ≈ 4
        self.b()
        l158 = tracejado((-7.0, OY3 + Am * SY3), (6.2, OY3 + Am * SY3), X1, 2.2, 0.9)
        r158 = rot([("15{,}8", X1), (r"\ \mathrm{cm}", X1)], 4.0, OY3 + Am * SY3 + 0.32, size=29)
        self.play(Create(l158), run_time=0.7)
        self.rotulos(r158, ritmo=0.5)
        self.marca("17_B4-3_cresce_satura")
        self._fecha(antes=0.5)

        # ═══════════════════════════════════════════════════════════════════════
        # B4-4 · FORA DO RITMO: O BATIMENTO QUE MORRE (alvo 18)
        # v2: dois painéis, cada um traçado UMA vez, na ordem da fala: SEM ATRITO (batimento puro, #F2A65E) em cima
        # e COM ATRITO (#D2823A, linhas tracejadas do estacionário) embaixo; as duas frases só depois da curva que as prova
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B4-4")
        SX4, SY4, TM4 = 0.532, 0.75 / 10.7, 25.0            # 25 s em 13,3 u; mesma escala nos dois painéis (pico 10,7 cm = 0,75 u)
        OA, OB = 1.3, -1.15                              # v3: painéis mais altos (hy 0,8) e afastados (0,85 u entre eles)
        ig5 = integ(W_BAT, tmax=30.0, nome="B4-4 ω=5 do repouso")
        ig50 = integ(W_BAT, b=0.0, tmax=30.0, nome="B4-4 ω=5 sem atrito")
        pA = painel_eixos(-7.0, OA, 13.3, 0.8, hneg=0.8, rot_x=None, roty=(("x", X1),))
        pB = painel_eixos(-7.0, OB, 13.3, 0.8, hneg=0.8, rot_x=None, roty=(("x", X),))
        tk4 = ticks_fundo(-7.0, OB - 0.8, [5, 10, 15, 20, 25], SX4, unit="s")   # v3: eixo só na base do painel de baixo (y = −1,95)
        tA = TempoSim(self)
        tA.muda(0.0)
        tB = TempoSim(self)
        tB.muda(0.0)
        c4a = curva_cursor(lambda t: ig50.x(t) * 100, tA, -7.0, OA, SX4, SY4, X1, TM4, w=3.2, n=1600)
        c4b = curva_cursor(lambda t: ig5.x(t) * 100, tB, -7.0, OB, SX4, SY4, X, TM4, w=3.4, n=1600)
        Am5 = amp(W_BAT) * 100
        est_l = VGroup(*[tracejado((-7.0, OB + sg * Am5 * SY4), (-7.0 + TM4 * SX4, OB + sg * Am5 * SY4), X, 1.6, 0.6) for sg in (1, -1)])
        lA = tx("SEM ATRITO", -6.3, OA + 1.02, size=17, cor=X1, ha="left")
        lB = tx("COM ATRITO", -6.3, OB + 1.02, size=17, cor=X, ha="left")
        lE = tx("ESTACIONÁRIO", 4.0, -0.15, size=17, cor=X, ha="left")
        pk50 = max(abs(ig50.x(t)) for t in np.linspace(0, TM4, 1500)) * 100
        env_a = VGroup(*[tracejado((-7.0, OA + sg * pk50 * SY4), (-7.0 + TM4 * SX4, OA + sg * pk50 * SY4), X1, 1.5, 0.6, dash=0.06) for sg in (1, -1)])   # v3: envoltória tracejada do SEM ATRITO
        sl4 = selo_em(-4.0)
        t_v4 = [None]

        def x_v4():
            if t_v4[0] is None:
                return -7.0 + SX4 * min(TM4, tA())
            return -7.0 + 13.3 * (((self.tc() - t_v4[0]) / 8.0) % 1.0)
        vr4 = varredor(self, x_v4, OA + 0.8, OB - 0.8)
        self.add(pA, pB, c4a, c4b, vr4)
        self.emenda("FORA DO RITMO: BATIMENTO", keep=(pA, pB, c4a, c4b, vr4), entra=(*E(pA, pB, tk4, ritmo=0.35), *E(sl4, env_a, ritmo=0.35), caneta(pend_txt(lA), ritmo=0.4)), rt=0.7)
        t_ini = self.tc()
        tA.segs = [(t_ini, 0.0, 2.0, math.inf)]          # a curva SEM atrito se traça (2×: 25 s em 12,5 s)
        self.add(lA)

        # Gatilho 0 (B4-4.1): TRANSIENTE + ESTACIONÁRIO = BATIMENTO — só depois que a curva sem atrito terminou
        self.b()
        self.ate_t(t_ini + TM4 / 2.0 + 0.3)
        t_v4[0] = self.tc()
        d1 = linha("TRANSIENTE + ESTACIONÁRIO = BATIMENTO")
        poe_em(d1, 0.0, -2.95, "center")
        d1._coluna = False
        self.esc(d1)

        # Gatilho 1 (B4-4.2): "a parte do ritmo próprio vai morrendo": a curva COM atrito se traça (uma vez), e só depois a conclusão
        self.b()
        tB.segs = [(self.tc(), 0.0, 2.0, math.inf)]
        self.rotulos(lB, ritmo=0.45)
        self.play(*E(est_l, lE, ritmo=0.4), run_time=0.8)
        t_fim = tB.segs[0][0] + TM4 / 2.0
        self.ate_t(min(self.alvo / FPS - 3.0, t_fim + 0.3))
        d2 = linha([("@O ATRITO MATA O BATIMENTO", HEAT)])
        poe_em(d2, 0.0, -3.5, "center")
        d2._coluna = False
        self.esc(d2, reserva=0.4)
        print(f"[din] B4-4 estacionário: {ig5.amp_final(20) * 100:.3f} cm (fórmula {amp(W_BAT) * 100:.3f})")
        self.marca("18_B4-4_batimento")
        self.encerra(rt=0.4)
