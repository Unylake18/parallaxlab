r"""yt_0077 · PE2 = E2 não perca o barco (alvo 06). 1 u = 12,5 cm; T de tela = 3,5 s (tempo real)."""
from k77x import *  # noqa: F401,F403

AU, XA, CX = 1.6, -3.9, -1.5


class PE2(Exe):
    ANTES = "EXERCÍCIO 1 · LENDO A EQUAÇÃO"

    def corpo(self):
        c = Cic(self, 3.5, on=False)
        yb = lambda: AU * math.cos(c.fase())
        cais = Ap(self, lambda: [{"t": "cais", "x0": -7.2, "x1": -6.1, "y": AU, "yb": -2.15}])
        mar = Ap(self, lambda: [{"t": "agua", "x0": -6.1, "x1": -4.2, "y": r4(yb() - 0.42), "yb": -2.15},
                                {"t": "barco", "x": -5.15, "y": r4(yb()), "w": 1.3, "h": 0.62}])
        eixo = VGroup(seg((XA, -AU - 0.2), (XA, AU + 0.3), X, 2.0))
        for v, r in ((AU, r"+20\,cm"), (AU / 2, r"+10\,cm"), (0, "0"), (-AU, r"-20\,cm")):
            eixo.add(seg((XA - 0.08, v), (XA + 0.08, v), X, 2.0), M(XA + 0.18, v - 0.1 + (0.14 if v == 0 else 0), r, 15))
        lx = M(XA - 0.3, AU + 0.25, "«X|x»", 18, "right")
        tcais = Tr(-6.1, AU, XA, AU, GEO, op=0.5)
        tconv = Tr(-4.5, 0, XA, 0, WH, op=0.6)
        tconv.add_updater(lambda m: m.set_y(yb()))
        zona = Rt(XA, 0.75 * AU, 0.26, AU / 2, TURQ, 0.35).set_z_index(-1)
        tz = T(XA, AU + 0.55, "ZONA DE EMBARQUE", TURQ, 11, "center")
        cir = circulo(CX, 0, AU, lambda: math.degrees(c.fase()) % 360, ref=90, arc_r=0.45, proj=lambda p: (XA, p[1]))
        eixc = VGroup(Tr(CX, 0, CX, AU + 0.2, GEO, op=0.5), M(CX + 0.1, AU + 0.25, "«P|0°»", 15))
        th = M(CX - 0.15, 0.6, r"«P|\theta»", 17, "right")
        card = Cartao("06")
        self.ancora("E2", "06", "EXERCÍCIO 2 · NÃO PERCA O BARCO", novos=(eixo, lx, tcais, tconv, card), aps=(cais, mar))
        self.registra("E2", lambda: (yb(), c.fase()))
        c.segue()
        self.gat("no topo o convés alinha")
        self.ate_fase(c, 0.0)
        self.wait(1.0)
        c.segue()
        self.bt(0, *self.mostra(cir, eixc), cr(th))
        self.bt(1, FadeIn(zona), cr(tz))
        arco = Ar(CX, 0, AU, 30, 150, TURQ, 4)
        raios = VGroup(*[Tr(CX, 0, CX + s * AU * math.sin(math.radians(60)), AU * 0.5, TURQ, 1.2, 1.0) for s in (-1, 1)])
        self.bt(2, Create(arco, run_time=1.2), FadeIn(raios))
        self.bt(3, cr(T(CX, -AU - 0.35, "120° DE 360°", TURQ, 13, "center")))
        self.bt(4, voa=[(trecho(card.ls[0], "3{,}5"), "3{,}5")])
        self.bt(5)
        self.ate_t(self.alvo / FPS - 5.5)
        self.ate_fase(c, math.radians(40))
        self.marca("06_E2_barco")
        self.encerra()
