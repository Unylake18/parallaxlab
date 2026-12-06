r"""yt_0077 · PE6 = E6-1 molas dos dois lados · E6-2 em série e mola cortada (alvos 12, 13)."""
from k77x import *  # noqa: F401,F403

TETO, CHAO = 3.0, -2.0


class PE6(Exe):
    ANTES = "EXERCÍCIO 5 · O AÇOUGUEIRO"

    def corpo(self):
        tit = "EXERCÍCIO 6 · QUEM É O k?"
        # ── E6-1 ─────────────────────────────────────────────────────────────────────────────────────────
        YEQ = 1.12                                              # equilíbrio; no quadro-alvo o bloco está 0,72 u abaixo (y = 0,4)
        amp = ValueTracker(0.0)
        c = Cic(self, 2.4, on=False)
        d = lambda: amp.get_value() * math.cos(c.fase())      # desvio para baixo (u)
        yb = lambda: YEQ - d()
        ap = Ap(self, lambda: [bl(-3.8, TETO + 0.08, 2.4, 0.16), bl(-3.8, CHAO - 0.06, 2.4, 0.12), hel([-3.8, TETO], [-3.8, yb() + 0.35], 0.2, 5),
                               hel([-3.8, yb() - 0.35], [-3.8, CHAO], 0.2, 5), bl(-3.8, yb(), 0.7, 0.7, 0.6, mat="placa")])
        bd = segue_f(Bd(0, 0, 0.72, 0.72), lambda: (-3.8, yb()))
        lm = preso(M(-3.8, YEQ - 0.12, "«M|m»", 22, "center"), lambda: (-3.8, yb()))
        fan = Bd(-3.8, YEQ, 0.72, 0.72, dash=True, op=0.6).set_z_index(-25)
        lk1, lk2 = M(-4.45, 1.85, "«K|k_1»", 22, "right"), M(-4.45, -1.0, "«K|k_2»", 22, "right")
        card = Cartao("12")
        self.ancora("E6-1", "12", tit, novos=(fan, bd, lm, lk1, lk2, card), aps=(ap,))
        D = card.ls[0]
        self.registra("E6-1", lambda: (d(),))
        ly, l1, l2 = M(0, 0, "«X|y»", 18), M(0, 0, "-«K|k_1»«X|y»", 17), M(0, 0, "-«K|k_2»«X|y»", 17)

        def fy():
            if abs(d()) < 0.03:
                return VGroup()
            return VGroup(S(-2.35, YEQ, 0, -d(), X, 2, 0.2), ly.copy().move_to(P3(-2.1, YEQ - d() / 2)))

        def f12(lbl, x, y0, k, ha):
            L_ = k * d() / 0.72
            if abs(L_) < 0.03:
                return VGroup()
            s = S(x, yb() + y0, 0, L_, FC, 2.4, 0.3)
            lb = lbl.copy().set_opacity(min(1, abs(L_) / 0.15))
            lb.move_to(P3(x + (0.22 + lb.width / 2) * ha, yb() + y0 + L_ * 0.7))
            return VGroup(s, lb)
        sy = Din(fy)
        s1 = Din(lambda: f12(l1, -3.3, 0.4, 0.5, 1))
        s2 = Din(lambda: f12(l2, -4.35, -0.35, 1.5, -1))
        self.bt(0, *self.mostra(sy), amp.animate(run_time=1.2).set_value(0.72))
        self.bt(1, *self.mostra(s1))
        self.bt(2, *self.mostra(s2))
        self.bt(3, voa=[(trecho(self.C[1].corpo, "k_1"), "k_1"), (trecho(self.C[2].corpo, "k_2"), "k_2")])
        self.b()
        c.segue(0.0)
        self.lin(4)
        self.bt(5)
        self.ate_t(self.alvo / FPS - 4.5)
        self.ate_fase(c, 0.0)
        self.marca("12_E6-1_dois_lados")
        # ── E6-2 ─────────────────────────────────────────────────────────────────────────────────────────
        YJ, YB = 0.7, -1.3
        am = ValueTracker(0.0)
        q = Cic(self, 3.0, on=False)
        e = lambda: am.get_value() * math.sin(q.fase())       # desvio do bloco (para baixo)
        yj, y2 = lambda: YJ - 0.75 * e(), lambda: YB - e()
        meia = ValueTracker(0.0)
        ap2 = Ap(self, lambda: [bl(-4.6, TETO + 0.08, 1.8, 0.16), hel([-4.6, TETO], [-4.6, yj() + 0.02], 0.2, 4),
                                hel([-4.6, yj() - 0.02], [-4.6, y2() + 0.35], 0.2, 3), bl(-4.6, y2(), 0.7, 0.7, 0.6, mat="placa")])
        bd2 = segue_f(Bd(0, 0, 0.72, 0.72), lambda: (-4.6, y2()))
        jun = segue_f(seg((-0.2, 0), (0.2, 0), WH, 2.6), lambda: (-4.6, yj()))
        lm2 = preso(M(-4.6, YB - 0.12, "«M|m»", 22, "center"), lambda: (-4.6, y2()))
        k1, k2 = M(-6.1, 1.75, "«K|k_1»", 22, "right"), M(-6.1, -0.3, "«K|k_2»", 22, "right")
        card2 = Cartao("13")
        self.ancora("E6-2", "13", novos=(bd2, jun, lm2, k1, k2, card2), aps=(ap2,))
        D = card2.ls[0]
        self.registra("E6-2", lambda: (YB - y2(), YJ - yj()))
        F1 = [S(-5.1, 1.5, 0, 0.6, FC, 2.2, 0.28), S(-5.1, -0.55, 0, 0.6, FC, 2.2, 0.28)]
        self.bt(0, *[NasceS(s) for s in F1], cr(M(-5.4, 1.7, "«F|F»", 17, "right")), cr(M(-5.4, -0.35, "«F|F»", 17, "right")))
        ch1 = Din(lambda: Cv(-3.95, yj(), TETO, X))
        ch2 = Din(lambda: Cv(-3.95, y2() + 0.35, yj(), X))
        ly1 = preso(M(-3.4, (YJ + TETO) / 2 - 0.1, "«X|y_1»", 17, "center"), lambda: (-3.4, yj() / 2))
        ly2 = preso(M(-3.4, (YB + 0.35 + YJ) / 2 - 0.1, "«X|y_2»", 17, "center"), lambda: (-3.4, (yj() + y2()) / 2))
        self.b()
        q.segue(0.0)
        am.set_value(0.0)
        self.lin(1, *self.mostra(ch1, ch2, ly1, ly2), am.animate(run_time=1.0).set_value(0.4), gm=0)
        self.bt(2, gm=1)
        self.bt(3, voa=[(trecho(D, "100"), "100"), (trecho(D, "300"), "300")])
        self.ate_t(self.tb() - 4.0)
        self.ate_fase(q, 0.0)
        am.set_value(0.0)
        self.b()
        BM = YB + 0.35                                         # mola cortada: mesmo teto e mesma base da principal
        YM = (TETO + BM) / 2
        um = Ap(self, lambda: [bl(-1.8, TETO + 0.08, 1.4, 0.16), hel([-1.8, TETO], [-1.8, BM], 0.2, 7)])
        corte = DashedLine(P3(-2.25, YM), P3(-1.35, YM), dash_length=0.08, stroke_width=2.4, color=ANG)
        self.lin(4, um.ver(), Create(corte), cr(T(-1.15, YM, "CORTE", ANG, 11, minimo=14), atraso=0.5))
        self.bt(5, cr(M(-2.15, (TETO + YM) / 2 - 0.1, "«K|2k»", 18, "right"), atraso=1.6), cr(M(-2.15, (YM + BM) / 2 - 0.1, "«K|2k»", 18, "right"), atraso=1.6),
                cr(T(-1.8, YB + 0.05, "MEIA MOLA", DIM, 11, "center", minimo=14)))
        self.bt(6)
        self.marca("13_E6-2_serie_cortada")
        self.encerra()
