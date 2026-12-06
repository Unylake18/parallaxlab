r"""yt_0077 · PE7 = E7 o densímetro (alvo 14). Fora de escala; MHS com T = 2,20 s de tela (tempo real)."""
from k77x import *  # noqa: F401,F403

DX, SUP = -4.4, 0.6


class PE7(Exe):
    ANTES = "EXERCÍCIO 6 · QUEM É O k?"

    def corpo(self):
        am = ValueTracker(0.0)
        c = Cic(self, 2.2, on=False)
        dy = lambda: -am.get_value() * math.cos(c.fase())

        def objs():
            v = dy()
            vid = [bl(x, -0.6, 0.06, 3.2, 1.7, mat="aco", alpha=0.55) for x in (-6.63, -2.17)]
            return [{"t": "agua", "x0": -6.6, "x1": -2.2, "y": SUP, "yb": -2.15}, *vid, bl(-4.4, -2.18, 4.5, 0.06, 1.7, mat="aco", alpha=0.55),
                    *[{"t": "barra", "a": [DX, r4(a + v), 0.3], "b": [DX, r4(b + v), 0.3], "r": r, "mat": m}
                      for a, b, r, m in ((-1.6, -0.3, 0.4, "branco"), (-1.62, -1.15, 0.41, "acoesc"), (-0.3, 2.6, 0.1, "branco"))]]
        ap = Ap(self, objs)
        ris = preso(VGroup(*[seg((DX - 0.1, 0.1 + 0.3 * i), (DX + 0.1, 0.1 + 0.3 * i), "#33465A", 1.6) for i in range(9)]), lambda: (DX, dy()))
        sup = T(-2.3, SUP + 0.25, "SUPERFÍCIE", GEO, 10, "right", minimo=14)
        fora = T(-2.3, 2.75, "FORA DE ESCALA", DIM, 10, "right", minimo=14)
        lA = VGroup(M(DX - 0.75, 1.9, "«G|A»", 17, "right"), seg((DX - 0.65, 1.96), (DX - 0.1, 1.96), GEO, 1.2))   # "A" ligado à haste por um traço
        ey = VGroup(S(-6.95, SUP, 0, -0.8, X, 2.0, 0.25), M(-6.95, SUP - 1.15, "«X|y»", 17, "center"))
        card = Cartao("14")
        self.ancora("E7", "14", "EXERCÍCIO 7 · O DENSÍMETRO", novos=(ris, sup, fora, lA, ey, card), aps=(ap,))
        D = card.ls
        self.registra("E7", lambda: (dy(), c.fase()))
        mk = preso(DashedLine(P3(DX - 0.55, SUP), P3(DX + 0.55, SUP), dash_length=0.07, stroke_width=1.9, color=WH), lambda: (DX, dy()))
        lmk = VGroup(T(0, 0.11, "MARCA DO", WH, 10, "right", minimo=14), T(0, -0.13, "EQUILÍBRIO", WH, 10, "right", minimo=14))
        lmk.move_to(P3(DX - 0.75 - lmk.width / 2, SUP))
        preso(lmk, lambda: (DX, dy()))
        self.bt(0, Create(mk), cr(lmk, 0.3))
        ly, le = M(0, 0, "«X|y»", 17), M(0, 0, r"«F|\rho gAy»", 16)

        def extra():
            v = dy()
            if abs(v) < 0.06:
                return VGroup()
            g = VGroup(Cv(DX + 0.45, min(SUP, SUP + v), max(SUP, SUP + v), X, None, lado=1), ly.copy().move_to(P3(DX + 0.82, SUP + v / 2)),
                       S(DX + 0.62, -1.62 + v, 0, -0.9 * v / 0.35, FC, 2.4, 0.26), le.copy().move_to(P3(DX + 1.22, -1.62 + v - 0.45 * v / 0.35)))
            if v < 0:
                g.add(Bd(DX, SUP + v / 2, 0.26, -v, X, 1.4))
            return g
        ex = Din(extra)
        self.bt(1, *self.mostra(ex), am.animate(run_time=1.6).set_value(0.35))
        self.bt(2, gm=1)
        self.b()
        self.lin(3, gm=2)
        ro = acha(self.C[3].corpo, r"\rho", 0), acha(self.C[3].corpo, r"\rho", 1)
        gl = glifos(self.C[3].corpo)
        rs = VGroup()
        for ix in ro:
            g = VGroup(*[gl[k] for k in ix])
            rs.add(Line(g.get_corner(DL) + P3(-0.06, -0.03), g.get_corner(UR) + P3(0.06, 0.03), stroke_width=2.4, color=WH))
        self.play(*[Create(r) for r in rs], run_time=0.6)
        self._col_na_tela.append(rs)
        self.bt(4, voa=[(trecho(D[0], "0{,}50"), "0{,}50"), (trecho(D[0], "60"), "60")])
        self.b()
        c.segue(0.0)
        self.lin(5)
        self.bt(6)
        self.b()
        self.lin(7)
        self.ate_t(self.alvo / FPS - 4.0)
        self.ate_fase(c, 0.0)
        self.marca("14_E7_densimetro")
        self.encerra()
