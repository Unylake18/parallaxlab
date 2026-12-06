r"""yt_0077 · PE3 = E3 o bloquinho que não pode escorregar (alvo 07). Tela: A = 1,0 u, T = 3,0 s (físico 0,314 s: 9,55 × mais lento)."""
from k77x import *  # noqa: F401,F403

EQ, P, HM = -4.0, -1.0, 0.9


class PE3(Exe):
    ANTES = "EXERCÍCIO 2 · NÃO PERCA O BARCO"

    def corpo(self):
        c = Cic(self, 3.0, on=False)
        d = lambda: math.cos(c.fase())
        xb = lambda: EQ + d()
        ap = Ap(self, lambda: [bl(-7.09, P + 0.95, 0.18, 1.9), bl(-3.79, P - 0.05, 6.78, 0.1), hel([-7.0, P + HM / 2], [xb() - 0.75, P + HM / 2], 0.2, 8),
                               bl(xb(), P + HM / 2, 1.5, HM, 1.0, mat="placa"), bl(xb(), P + HM + 0.3, 0.6, 0.6, 0.5, mat="aco")])
        b1 = segue_f(Bd(0, 0, 1.52, HM + 0.02), lambda: (xb(), P + HM / 2))
        b2 = segue_f(Bd(0, 0, 0.62, 0.62, lw=1.3), lambda: (xb(), P + HM + 0.3))
        lM = preso(M(xb() + 0.95, P + 0.35, "«M|M»", 22), lambda: (xb(), P))
        lm = preso(M(xb() + 0.45, P + HM + 0.22, "«M|m»", 18), lambda: (xb(), P))
        lk = M(-5.5, P + HM / 2 + 0.5, "«K|k»", 22, "center")
        leq = Tr(EQ, P - 0.3, EQ, P + 2.1, op=0.6)
        card = Cartao("07")
        self.ancora("E3", "07", "EXERCÍCIO 3 · O BLOQUINHO QUE NÃO PODE ESCORREGAR", novos=(b1, b2, lM, lm, lk, leq, card), aps=(ap,))
        D = card.ls[0]
        c.segue()
        lf, la = M(0, 0, "«F|f»", 20), M(0, 0, "«A|a»", 20)
        sf = Din(lambda: seta_lbl(xb() - 0.3 * np.sign(d()), P + HM + 0.45, -0.8 * d(), FC, lf))
        sa = Din(lambda: seta_lbl(xb() - 0.3 * np.sign(d()), P + HM + 0.15, -0.8 * d(), ACC, la))
        self.registra("E3", lambda: (d(), -0.8 * d()))
        self.ate_t(self.tb(0) - 3.0)
        self.ate_fase(c, 0.0)
        ext = T(EQ + 1.0, P + HM + 0.95, "NO EXTREMO", DIM, 13, "center")
        chA = VGroup(Tr(EQ + 1, P - 0.3, EQ + 1, P - 0.1, X, op=0.9), Ch(EQ, EQ + 1, P - 0.3, X, "«X|A»", False, 18))
        self.bt(0, *self.mostra(sf, sa, chA), cr(ext))
        self.bt(1)
        self.bt(2, voa=[(chA[1][-1], "A")])
        self.bt(3, gm=2)
        self.bt(4, voa=[(trecho(D, "200"), "200")])
        self.bt(5, voa=[(trecho(D, "0{,}40", 1), "0{,}40")])
        self.b()
        c.segue()
        self.lin(6, FadeOut(ext, run_time=0.3))
        self.ate_t(self.alvo / FPS - 4.4)
        self.ate_fase(c, 0.0)
        ext2 = T(EQ + 1.0, P + HM + 0.95, "NO EXTREMO", DIM, 13, "center")
        self.play(cr(ext2))
        self.marca("07_E3_bloquinho")
        self.encerra()
