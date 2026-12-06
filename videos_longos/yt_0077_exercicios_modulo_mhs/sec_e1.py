r"""yt_0077 · PE1 = E1-1 lendo a equação · E1-2 o instante t = 1 s (alvos 04, 05). 1 u = 4 cm."""
from k77x import *  # noqa: F401,F403

EQ, AU = -4.0, 1.85
TIT = "EXERCÍCIO 1 · LENDO A EQUAÇÃO"


class PE1(Exe):
    ANTES = "A RECEITA"

    def corpo(self):
        # ── E1-1 ─────────────────────────────────────────────────────────────────────────────────────────
        P = -0.5
        c = Cic(self, 3.0, f0=-2.42, on=False)
        xb = lambda: EQ + AU * math.cos(c.fase())
        ap = Ap(self, lambda: banc3(P, -7.0, xb(), s=1.0))
        bd = segue_f(Bd(0, 0, 1.02, 1.02), lambda: (xb(), P + 0.5))
        lm = preso(M(xb(), P + 0.38, "«M|m»", 24, "center"), lambda: (xb(), P + 0.5))
        eixo = VGroup(seg((EQ - AU - 0.3, P - 0.55), (EQ + AU + 0.4, P - 0.55), DIM, 1.8),
                      Marcas(P - 0.55, [EQ - AU, EQ, EQ + AU], ["-«X|A»", "0", "«X|A»"]), M(EQ + AU + 0.7, P - 0.67, "«X|x»", 20))
        leq = Tr(EQ, P - 0.3, EQ, P + 1.9)
        lk = M(-5.5, P + 1.2, "«K|k»", 22, "center")
        card = Cartao("04")
        self.ancora("E1-1", "04", TIT, novos=(bd, lm, eixo, leq, lk, card), aps=(ap,))
        self.registra("E1-1", lambda: (xb(), c.fase()))
        D = card.ls
        c.segue()
        self.bt(0, voa=[(trecho(D[1], r"7{,}40\,cm"), r"7{,}40\,cm"), (trecho(D[1], r"4{,}16\,rad/s"), r"4{,}16\,rad/s"),
                        (trecho(D[1], r"2{,}42"), r"2{,}42")])
        self.bt(1)
        self.ate_fase(c, 0.0)
        self.bt(2)
        self.bt(3, voa=[(trecho(D[0], r"1{,}50"), r"1{,}50")])
        c.segue()
        self.bt(4)
        self.bt(5)
        self.bt(6)
        self.ate_fase(c, (-math.acos(0.9 / AU)) % PI2)
        self.marca("04_E1-1_lendo_equacao")
        # ── E1-2 ─────────────────────────────────────────────────────────────────────────────────────────
        P2 = -2.0
        CY = 1.5
        SB = 0.75
        tt = ValueTracker(0.0)
        fs = lambda: 4.16 * tt.get_value() - 2.42
        x2 = lambda: EQ + AU * math.cos(fs())
        ap2 = Ap(self, lambda: banc3(P2, -7.0, x2(), s=SB))
        bd2 = segue_f(Bd(0, 0, SB + 0.02, SB + 0.02), lambda: (x2(), P2 + SB / 2))
        lm2 = preso(M(x2(), P2 + SB / 2 - 0.1, "«M|m»", 22, "center"), lambda: (x2(), P2 + SB / 2))
        eixo2 = VGroup(seg((EQ - AU - 0.3, P2 - 0.5), (EQ + AU + 0.4, P2 - 0.5), DIM, 1.8),
                       Marcas(P2 - 0.5, [EQ - AU, EQ, EQ + AU], ["-«X|A»", "0", "«X|A»"], 15))
        leq2 = Tr(EQ, P2 - 0.3, EQ, P2 + 1.2, op=0.5)
        cir = circulo(EQ, CY, AU, lambda: math.degrees(fs()), arc_r=0.5, proj=lambda p: (p[0], P2 + SB))
        self.ancora("E1-2", "05", novos=(bd2, lm2, eixo2, leq2), aps=(ap2, cir))
        self.registra("E1-2", lambda: (x2(), fs()))
        self.bt(0, tt.animate(run_time=4.0, rate_func=linear).set_value(1.0))
        self.play(cr(M(EQ + 0.5, CY + 0.55, "«P|99{,}7°»", 17)))
        self.bt(1)
        xb1 = x2()
        sv = S(xb1, P2 + SB + 0.02, -1.0, 0, VEL, 2.6, 0.4)
        self.bt(2, NasceS(sv), cr(M(xb1 - 1.3, P2 + SB + 0.15, "«V|v»", 20, "right"), atraso=0.5))
        sa = S(xb1 + SB / 2, P2 + 0.52, 0.7, 0, ACC, 2.6, 0.4)
        self.bt(3, NasceS(sa), cr(M(xb1 + SB / 2 + 0.85, P2 + 0.42, "«A|a»", 20), atraso=0.5))
        sf = S(xb1 + SB / 2, P2 + 0.2, 0.7, 0, FC, 2.6, 0.4)
        self.bt(4, NasceS(sf), cr(M(xb1 + SB / 2 + 0.85, P2 + 0.1, "«F|F»", 20), atraso=0.5))
        self.bt(5)
        a = fs()
        st = S(EQ + AU * math.cos(a), CY + AU * math.sin(a), -0.75 * math.sin(a), 0.75 * math.cos(a), VEL, 2.2, 0.3)
        self.bt(6, NasceS(st))
        self.marca("05_E1-2_instante")
        self.encerra()
