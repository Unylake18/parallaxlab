r"""yt_0077 · PE8 = E8-1 do gráfico ao φ · E8-2 depois de T/4 (alvos 15, 16). E8-1: 1 u = 0,10 m e 1 u = 0,10 J; U = ½·10·x²."""
from k77x import *  # noqa: F401,F403


class PE8(Exe):
    ANTES = "EXERCÍCIO 7 · O DENSÍMETRO"

    def corpo(self):
        # ── E8-1 ─────────────────────────────────────────────────────────────────────────────────────────
        OX, OY = -3.8, -2.0
        ax = Eixo2(OX, OY, -3.0, 2.95, 0, 2.6, "«X|x»", "«U|U»")
        xx = np.linspace(-0.24, 0.24, 300)
        par = pc(OX + xx * 10, OY + 5 * xx ** 2 * 10, UPOT, 3.9)
        card = Cartao("15")
        self.ancora("E8-1", "15", "EXERCÍCIO 8 · ENERGIA E FASE", novos=(ax, card), extra=(Create(par),), rt=1.0)
        D = card.ls
        lE = seg((OX - 2.6, OY + 2.0), (OX + 2.6, OY + 2.0), WH, 2.4)
        self.bt(0, Create(lE), cr(M(OX + 2.72, OY + 1.9, r"E=0{,}200\,J", 15)),
                voa=[(trecho(D[1], "0{,}140"), "0{,}140"), (trecho(D[1], "0{,}060"), "0{,}060")])
        ret = VGroup(*[Tr(OX + s * 2, OY, OX + s * 2, OY + 2.0, X, 1.2, 1.0) for s in (-1, 1)], *[Pt(OX + s * 2, OY + 2, X, 0.07) for s in (-1, 1)])
        mA = Marcas(OY, [OX - 2.0, OX + 2.0], ["-«X|A»", "«X|A»"], 15)
        mA[1].shift(0.12 * LEFT)
        mA[3].shift(0.14 * RIGHT)
        self.bt(1, FadeIn(ret), FadeIn(mA))
        u1 = VGroup(seg((OX + 1.0, OY), (OX + 1.0, OY + 0.5), UPOT, 6.5), M(OX + 1.0, OY - 0.42, "«X|A/2»", 14, "center"))
        self.bt(2, FadeIn(u1))
        b4 = VGroup(seg((OX + 1.414, OY), (OX + 1.414, OY + 1.0), UPOT, 6.5), seg((OX + 1.414, OY + 1.0), (OX + 1.414, OY + 2.0), KC, 6.5),
                    T(OX + 1.56, OY + 0.85, "", WH, 12) if False else M(OX + 2.1, OY + 0.95, "«KC|K»=«U|U»", 14),
                    seg((OX + 1.414, OY - 0.08), (OX + 1.414, OY + 0.08), DIM, 1.8), M(OX + 1.414, OY - 0.42, r"«X|A/\sqrt{2}»", 14, "center"))
        self.bt(3, FadeIn(b4), FadeOut(u1, run_time=0.4))
        x0 = -1.673
        b5 = VGroup(seg((OX + x0, OY), (OX + x0, OY + 1.4), UPOT, 6.5), seg((OX + x0, OY + 1.4), (OX + x0, OY + 2.0), KC, 6.5),
                    M(OX + x0 + 0.13, OY + 0.6, "«U|U_0»", 16), M(OX + x0 + 0.13, OY + 1.6, "«KC|K_0»", 16),
                    seg((OX + x0, OY - 0.08), (OX + x0, OY + 0.08), DIM, 1.8), M(OX + x0 + 0.05, OY - 0.42, "«X|x_0»", 15, "center"))
        self.bt(4, FadeIn(b5), voa=[])
        CX, CY, R0 = -6.0, 2.0, 0.9
        an = ValueTracker(0.0)
        cir = circulo(CX, CY, R0, lambda: an.get_value(), arc_r=0.38)
        self.bt(5, *self.mostra(cir))
        self.bt(6, an.animate(run_time=1.8).set_value(math.degrees(-math.acos(-0.8367))))
        self.play(cr(M(CX + 1.2, CY - 0.62, "«P|-147°»", 16)))
        g_ = math.radians(33.2)
        fan = Tr(CX, CY, CX + R0 * math.cos(g_), CY + R0 * math.sin(g_), X, 1.6, 0.7)
        ris = VGroup(seg((CX + 0.3, CY + 0.1), (CX + 0.75, CY + 0.55), ANG, 2.4), seg((CX + 0.3, CY + 0.55), (CX + 0.75, CY + 0.1), ANG, 2.4))
        self.bt(7, FadeIn(fan))
        self.play(Create(ris[0]), Create(ris[1]), run_time=0.6)
        self.marca("15_E8-1_grafico_phi")
        # ── E8-2 ─────────────────────────────────────────────────────────────────────────────────────────
        CX, CY, R0 = -3.8, 0.2, 2.0
        base = VGroup(Ci(CX, CY, R0), seg((CX - R0 - 0.4, CY), (CX + R0 + 0.4, CY), DIM, 1.4))
        pon = lambda a, cor=X, lw=2.4: S(CX, CY, R0 * math.cos(math.radians(a)), R0 * math.sin(math.radians(a)), cor, lw, 0.28)
        amb = lambda a: seg((CX, CY), (CX + R0 * math.cos(math.radians(a)), CY + R0 * math.sin(math.radians(a))), ANG, 1.9, 0.8)
        g0 = amb(30)
        gi = ValueTracker(0.0)

        def um(a0):
            a = math.radians(a0 + gi.get_value())
            x, y = CX + R0 * math.cos(a), CY + R0 * math.sin(a)
            g = VGroup(pon(a0 + gi.get_value()))
            if abs(y - CY) > 0.05 and abs(a0 + gi.get_value()) > 0:
                g.add(Tr(x, y, x, CY, X, 1.2, 0.6))
            return g
        p1 = Din(lambda: um(30))
        self.ancora("E8-2", "16", novos=(base,), aps=(p1,))
        self.bt(0, FadeIn(g0), gi.animate(run_time=3.0, rate_func=linear).set_value(90.0))
        arc = Ar(CX, CY, 0.65, 30, 120, ANG, 2.0)
        self.play(Create(arc), cr(M(CX, CY + 0.8, "«P|90°»", 16, "center")), run_time=0.8)
        self.bt(1)
        self.bt(2, gm=1)
        outros = VGroup(*[amb(a) for a in (-30, 150, -150)])
        self.bt(3, FadeIn(outros), cr(M(CX + R0 * 0.87 + 0.15, CY + R0 * 0.5, r"«P|\pi/6»", 15)))
        self.bt(4)
        bx, by = -0.95, -2.3
        bar = VGroup(Rt(bx, by + 1.125, 0.36, 2.25, KC), Rt(bx, by + 2.625, 0.36, 0.75, UPOT), M(bx, by - 0.4, "«KC|K»", 16, "center"), M(bx, by + 3.15, "«U|U»", 16, "center"))
        self.bt(5, FadeIn(bar))
        gi.set_value(90.0)
        g2 = ValueTracker(0.0)

        def tres():
            g = VGroup()
            for a0 in (-30, 150, -150):
                a = math.radians(a0 + g2.get_value())
                x, y = CX + R0 * math.cos(a), CY + R0 * math.sin(a)
                g.add(pon(a0 + g2.get_value()))
                if abs(y - CY) > 0.05:
                    g.add(Tr(x, y, x, CY, X, 1.2, 0.6))
            return g
        p3 = Din(tres)
        som = VGroup(*[seg((CX + s, CY - 0.1), (CX + s, CY + 0.1), X, 4) for s in (-1, 1)], M(CX + 1.34, CY - 0.36, "«X|A/2»", 16, "center"), M(CX - 1.38, CY - 0.36, "-«X|A/2»", 16, "center"))
        leg = VGroup(poe_em(lin_m(r"‹D|QUATRO LARGADAS (ÂMBAR)›", 19, caneta=False), CX, -2.45, "center"),
                     poe_em(lin_m(r"‹D|DEPOIS DE ›«V|T»/4‹D| (LARANJA)›", 19, caneta=False), CX, -2.85, "center"))
        self.bt(6, *self.mostra(p3), g2.animate(run_time=3.0, rate_func=linear).set_value(90.0), cr(leg[0], 0.35), cr(leg[1], 0.35, atraso=0.8))
        self.play(FadeIn(som), run_time=0.5)
        self.marca("16_E8-2_quarto_periodo")
        self.encerra()
