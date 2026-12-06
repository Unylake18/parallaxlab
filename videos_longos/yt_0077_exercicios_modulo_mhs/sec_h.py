r"""yt_0077 · PH = H1 e se a bolinha rolar? (alvo 01). Equação completa; mesmo raio efetivo nos dois (R − r), razão de períodos √(7/5)."""
from k77x import *  # noqa: F401,F403

G = math.radians


class PH(Exe):
    CANTO = False

    def corpo(self):
        R, YC, XS = 3.0, 3.6, 3.6                       # alvo v3: calhas de raio 3 u, fundo em y = 0,6
        ths, Ps = rk_periodo(lambda a: -9.8 * math.sin(a), G(15), None)
        thr, Pr = rk_periodo(lambda a: -(5 / 7) * 9.8 * math.sin(a), G(15), None)
        TS, TR = 2.4, 2.4 * Pr / Ps
        print(f"[periodos] H1 desliza {Ps:.5f} rola {Pr:.5f} razão {Pr / Ps:.5f}; tela {TS:.4f} / {TR:.4f} s")
        a, b = Cic(self, TS, on=False), Cic(self, TR, on=False)
        ta_, tb_ = (lambda: ths(a.fase())), (lambda: thr(b.fase()))
        pb = lambda: (-XS + (R - 0.25) * math.sin(ta_()), YC - (R - 0.25) * math.cos(ta_()))
        pe = lambda: (XS + (R - 0.3) * math.sin(tb_()), YC - (R - 0.3) * math.cos(tb_()))
        fx = lambda: 35 - math.degrees((R - 0.3) / 0.3 * (tb_() - G(9)))
        ap = Ap(self, lambda: [*[{"t": "calha", "cx": x, "cy": YC, "R": R, "a0": -38, "a1": 38, "e": 0.18, "d": 0.9} for x in (-XS, XS)],
                               bl(*pb(), 0.5, 0.5, 0.5, mat="aco", rz=r4(math.degrees(ta_()), 3)), esf(*pe(), 0.3, faixa=fx())], alpha=1.0)
        self.registra("H1", lambda: (ta_(), tb_()))
        self.an("H1")
        self.gat("na da esquerda um bloquinho")
        ld = T(-XS, -0.05, "DESLIZA", GEO, 18, "center")
        lr = T(XS, -0.05, "ROLA", GEO, 18, "center")
        self.play(cr(ld), run_time=0.8)
        a.segue(0.0)
        self.gat("na da direita uma bolinha")
        self.play(cr(lr), run_time=0.8)
        b.segue(0.0)
        self.b()
        f1 = M(0, -0.95, r"‹DESLIZA SEM ATRITO: ›«V|\omega^2»=«A|g»/«G|R»", 28, "center")
        self.pena(pend_txt(f1))
        self.b()
        tt = T(0, 3.72, "E SE A BOLINHA ROLAR EM VEZ DE DESLIZAR?", WH, 30, "center")
        if tt.get_right()[0] > 5.4:
            tt.scale(5.4 / tt.get_right()[0])
        self.pena(pend_txt(tt), ritmo=0.5)
        # as duas param e voltam à largada comum de 15°
        self.ate_t(self.t_gat("A gente solta as duas juntas") - 5.2)
        self.ate_fase(a, 0.0)
        self.ate_fase(b, 0.0)
        self.gat("solta as duas juntas")
        a.segue(0.0)
        b.segue(0.0)
        t0 = self.tc()
        # gatilho 3 no instante em que o bloquinho já passou adiante (≥ 15° de fase)
        self.b()
        df = math.degrees(a.fase() - b.fase())
        print(f"[H1] descompasso no gatilho 3: {df:.1f}° de fase, {self.tc() - t0:.2f} s depois da largada")
        # congela quando o bloquinho está perto de −4° e a bolinha perto de 9°
        melhor, qm = 1e9, 0
        for q in range(0, 90):
            fa, fb = a.fase() + PI2 * q / FPS / TS, b.fase() + PI2 * q / FPS / TR
            e = abs(math.degrees(ths(fa)) + 4) + abs(math.degrees(thr(fb)) - 9)
            if e < melhor - 0.5:
                melhor, qm = e, q
        self.wait(max(qm, 1) / FPS)
        a.pausa()
        b.pausa()
        pq = T(0, -1.95, "QUEM É MAIS LENTA, E QUANTO?", ANG, 26, "center")
        self.pena(pend_txt(pq), ritmo=0.5)
        self.wait(1.0)
        self.marca("01_H1_bolinha_rola")
        a.segue()
        b.segue()
        self.encerra()
