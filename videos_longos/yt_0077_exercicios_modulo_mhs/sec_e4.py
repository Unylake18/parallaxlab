r"""yt_0077 · PE4 = E4-1 onde a esfera solta · E4-2 quando e com que velocidade (alvos 08, 09). 1 u = 10 cm.
Tela: movimento desacelerado 12 × (solta em 0,220 s → 2,64 s de tela)."""
from k77x import *  # noqa: F401,F403

XM, CH, YE = -5.2, -2.2, 0.4
W4, FAT = math.sqrt(185 / 1.775), 12.0
YSD = 98 / W4 ** 2                     # g/ω² em u (0,094 m)
YA, YS = YE - 1.5, YE + YSD
T_S = math.acos(-YSD / 1.5) / W4
CX4 = -2.5


class PE4(Exe):
    ANTES = "EXERCÍCIO 3 · O BLOQUINHO QUE NÃO PODE ESCORREGAR"

    def corpo(self):
        # ── E4-1 ─────────────────────────────────────────────────────────────────────────────────────────
        tit = "EXERCÍCIO 4 · A ESFERA QUE SAI DO PRATO"
        t = ValueTracker(0.0)
        y = lambda: YE - 1.5 * math.cos(W4 * t.get_value())

        def ys():                       # esfera: junto da bandeja até t_solta; depois, lançamento vertical livre
            s = t.get_value() - T_S
            if s <= 1e-9:
                return y() + 0.27
            return YS + 0.27 + 10 * (W4 * 0.15 * math.sin(W4 * T_S) * s - 4.9 * s * s)
        ap = Ap(self, lambda: [bl(XM, CH - 0.06, 2.0, 0.12), hel([XM, CH], [XM, y() - 0.06], 0.26, 8), bl(XM, y(), 1.6, 0.1, 1.0, mat="aco"), esf(XM, ys(), 0.22)])
        bB = segue_f(Bd(0, 0, 1.62, 0.12, lw=1.2), lambda: (XM, y()))
        bE = segue_f(Ci(0, 0, 0.24, MAS, 1.4, 1.0), lambda: (XM, ys()))
        fant = Bd(XM, YA, 1.62, 0.12, dash=True, op=0.55)
        eq1 = VGroup(Tr(-7.1, YE, -3.6, YE, op=0.8), T(-3.5, YE, "EQUILÍBRIO", WH, 11))
        ey = VGroup(seg((-6.75, YA - 0.2), (-6.75, YE + 1.75), DIM, 1.8), S(-6.75, YE + 1.6, 0, 0.35, X, 2.0, 0.25), M(-6.6, YE + 1.85, "«X|y»", 18))
        for yy, r in ((YA, "-«X|A»"), (YE, "0"), (YE + 1.5, "«X|A»")):
            ey.add(seg((-6.85, yy), (-6.65, yy), DIM, 1.8), M(-6.95, yy - 0.1 + (0.34 if r == "0" else 0), r, 15, "right"))
        card = Cartao("08")
        self.ancora("E4-1", "08", tit, novos=(bB, bE, fant, eq1, ey, card), aps=(ap,))
        D = card.ls
        self.registra("E4", lambda: (y(), ys(), t.get_value()))
        FX, FY = -1.5, 2.2
        dg = Ap(self, lambda: [esf(FX, FY, 0.3)])
        corpo_ = Ci(FX, FY, 0.32, MAS, 1.4, 1.0)
        sN, sP = S(FX, FY + 0.32, 0, 0.62, FC, 2.4, 0.26), S(FX, FY - 0.32, 0, -0.62, FC, 2.4, 0.26)
        self.b()
        self.lin(0, dg.ver(), FadeIn(corpo_), NasceS(sN), NasceS(sP), cr(M(FX + 0.2, FY + 0.72, "«F|N»", 17)), cr(M(FX + 0.2, FY - 0.92, "«M|m»«A|g»", 17)),
                 cr(T(FX - 0.62, FY + 0.05, "NA ESFERA", DIM, 11, "right", minimo=14)))
        self.bt(1, t.animate(run_time=T_S * FAT, rate_func=linear).set_value(T_S))
        self.bt(2, voa=[(trecho(D[0], "185"), "185")])
        mk = DashedLine(P3(-6.75, YS), P3(-3.6, YS), dash_length=0.09, stroke_width=1.9, color=ANG)
        lmk = M(-3.5, YS - 0.1, r"«X|y»=«A|g»/«V|\omega^2»", 17)
        self.bt(3, Create(mk), cr(lmk), FadeIn(Cv(-6.35, YE, YS, X)))
        self.bt(4)
        self.bt(5, FadeIn(Cv(-4.05, YA, YS, GEO, r"«G|0{,}244\,m»", 15, 1)))
        self.bt(6)
        self.marca("08_E4-1_esfera_onde")
        # ── E4-2 ─────────────────────────────────────────────────────────────────────────────────────────
        card2 = Cartao("09")
        eq2 = VGroup(Tr(-7.1, YE, -3.9, YE, op=0.8), T(-7.1, YE + 0.2, "EQUILÍBRIO", WH, 11))
        mk2 = DashedLine(P3(-6.75, YS), P3(-0.9, YS), dash_length=0.09, stroke_width=1.6, color=ANG).set_stroke(opacity=0.7)
        cir = circulo(CX4, YE, 1.5, lambda: math.degrees(W4 * t.get_value()), ref=-90, arc_r=0.5, proj=lambda p: (XM + 0.8, p[1]))
        eixc = Tr(CX4, YE - 1.65, CX4, YE + 1.65, GEO, op=0.35)
        self.ancora("E4-2", "09", novos=(eq2, card2, eixc), aps=(cir,), keep=(bB, bE, fant), keep3d=(ap,),
                    extra=(t.animate.set_value(0.0),), rt=1.4)
        D = card2.ls
        tc = VGroup(T(0, 0, "CÍRCULO COM EIXO VERTICAL", DIM, 10, "center", minimo=14), T(0, -0.24, "COMEÇA EMBAIXO", DIM, 10, "center", minimo=14))
        tc.move_to(P3(CX4, YE - 2.13))
        self.bt(0, cr(tc[0], 0.4), cr(tc[1], 0.4))
        self.bt(1, gm=0, voa=[(trecho(D[0], "0{,}150"), "0{,}150")])
        self.bt(2, t.animate(run_time=T_S * FAT, rate_func=linear).set_value(T_S), Create(mk2, run_time=2.4))
        self.play(cr(M(CX4 + 0.25, YE - 0.85, "«P|128{,}8°»", 16)))
        self.bt(3, voa=[(trecho(D[0], "104{,}2"), "104{,}2")])
        self.bt(4)
        sv = S(XM + 0.4, YS + 0.3, 0, 0.7, VEL, 2.4, 0.26)
        lv = M(XM + 0.58, YS + 0.75, "«V|v»", 17)
        self.bt(5, NasceS(sv), cr(lv))
        self.bt(6)
        fim_ = Ci(XM, YS + 1.0, 0.24, MAS, 1.3, 0.7, dash=True)
        traj = Tr(XM, YS + 0.52, XM, YS + 0.76, VEL, op=0.8)
        self.bt(7, FadeIn(fim_), FadeIn(traj), FadeIn(Cv(XM - 0.45, YS + 0.27, YS + 1.0, GEO, r"«G|0{,}073\,m»", 15)))
        self.marca("09_E4-2_esfera_quando")
        # voo livre (a bandeja segue o MHS até o topo); corta no topo da esfera, antes de ela cair
        ts = W4 * 0.15 * math.sin(W4 * T_S) / 9.8
        self.play(FadeOut(sv), FadeOut(lv), FadeOut(traj), run_time=0.3)
        self.play(t.animate(rate_func=linear).set_value(T_S + ts), run_time=ts * FAT)
        self.encerra()
