"""yt_0076 · PB1 = B1-1 a força é a inclinação · B1-2 três equilíbrios · B1-3 o diagrama de energia (alvos 05–07)."""
from k76 import *  # noqa: F401,F403
from k76 import _base_y  # noqa: F401

OXU, OYU = -7.0, -3.0
XS = np.linspace(-7, -0.95, 500)
CARTAO = [[("@VALE: ESTÁVEL", WH)], [("@TOPO: INSTÁVEL", WH)], [("F", FC), ("=-", WH), ("k", KM), ("x", X)]]


def curva_u1(off=0.0):
    return pc(XS, U1(XS) + off, UPOT, 4.4)


class PB1(Base):
    ANTES = "COMO VOCÊ VIU NO ENSINO MÉDIO"

    def corpo(self):
        # ── B1-1 · a força é a inclinação ────────────────────────────────────────────────────────────────
        self.an("B1-1")
        ax = eixo_u(OXU, OYU, 6.2, 5.4, [("x", X)])
        off = ValueTracker(0.0)
        cv = curva_u1()
        cv.add_updater(lambda m: m.move_to(P3(m.get_center()[0], self._cy0 + off.get_value())))
        self._cy0 = cv.get_center()[1]
        self.troca("O GRÁFICO DA ENERGIA", extra=(*E(ax), Create(cv)), rt=1.0)
        self.b()
        self.esc(col(0, [("U(x)", UPOT), ("@: ENERGIA POTENCIAL", WH)]), rmax=1.0)
        xc = ValueTracker(-6.6)
        yb = lambda: float(U1(xc.get_value())) + off.get_value()
        bo = segue_f(bolinha(0, 0), lambda: (xc.get_value(), yb() + 0.17))

        def _tan(m):
            sl = dU1(xc.get_value())
            d = 0.6 / math.hypot(1, sl)
            m.put_start_and_end_on(P3(xc.get_value() - d, yb() - d * sl), P3(xc.get_value() + d, yb() + d * sl))
        tan = Line(ORIGIN, RIGHT, stroke_width=2.2, color=WH)
        tan.add_updater(_tan)
        _tan(tan)
        gF = ValueTracker(0.0)
        sF = VGroup(SetaF((0, 0), (1, 0), FC, w=4.4, ponta=0.22, larg=0.2), Fm([("F", FC)], size=31, caneta=False))

        def _sF(m):
            x, y, d = xc.get_value(), yb() + 0.17, -0.72 * dU1(xc.get_value()) * gF.get_value()      # final: U1 1,25× mais íngreme
            vis = abs(d) > 0.12
            m[0].poe((x, y), (x + (d if vis else 0.0), y))
            m[1].move_to(P3(x + d + (0.26 if d > 0 else -0.26), y + (0.26 if d > 0 else 0.0))).set_opacity(min(1.0, max(0.0, (abs(d) - 0.75) / 0.2)))
        sF.add_updater(_sF)
        _sF(sF)
        self.b()
        self.add(tan)
        self.add(sF)
        self.play(*E(bo), Create(tan), gF.animate.set_value(1.0), run_time=0.6)
        l2p = [("F", FC), ("=-", WH), ("d", WH), ("U", UPOT), ("/", WH), ("d", WH), ("x", X)]
        l2 = col(1, l2p)
        self.escreve(l2, voos=[(ax[-1], ii(l2p, 3))], nota="U")
        self.gat("olha o cursor andando")
        self.play(xc.animate.set_value(-5.9), run_time=1.2, rate_func=smooth)
        self.b()
        l3 = col(2, [("@INCLINAÇÃO +", WH), (AR, WH), ("@F PARA TRÁS", WH)])
        self.play(xc.animate.set_value(-4.7), caneta(l3), run_time=3.4, rate_func=linear)
        self._reg_pena(l3)
        self.play(xc.animate.set_value(-3.3), run_time=3.2, rate_func=smooth)
        self.b()
        self.play(xc.animate.set_value(-2.5), run_time=1.6, rate_func=rate_functions.ease_in_out_sine)
        self.gat("e um detalhe que confunde")
        self.play(xc.animate.set_value(-4.7), run_time=2.4, rate_func=smooth)
        self.b()
        self.esc(col(3, [("U", UPOT), ("@+ CONSTANTE: MESMA FORÇA", WH)]), rmax=0.7, extra=(off.animate.set_value(0.5),))
        self.wait(2.2)
        self.play(off.animate.set_value(0.0), run_time=1.0)
        self.marca("05_B1-1_forca_inclinacao")
        # ── B1-2 · três equilíbrios ──────────────────────────────────────────────────────────────────────
        self.an("B1-2")
        cv.clear_updaters()
        self.troca("TRÊS EQUILÍBRIOS", keep=(ax, cv))
        self.b()
        tg = VGroup(*[seg((x - w, float(U1(x))), (x + w, float(U1(x))), WH, 2.0) for x, w in ((-2.5, 0.5), (-4.0, 0.5), (-1.2, 0.3))])
        bv, bt, bp = [bolinha(x, float(U1(x)) + 0.17) for x in (-2.5, -4.0, -1.2)]
        self.esc(col(0, [("@EQUILÍBRIO:", WH), ("d", WH), ("U", UPOT), ("/d", WH), ("x", X), ("=0", WH)]), extra=(Create(tg), *E(bv, bt, bp)), rmax=0.8)
        U2P = [("d^2", WH), ("U", UPOT), ("/d", WH), ("x^2", X)]
        self.b()
        mv = Mov(self, "U1", -2.5 + 0.22, nome="B1-2 vale", tmax=20)
        segue_f(bv, lambda: (mv(), float(U1(mv())) + 0.17))
        s1 = VGroup(*[seta((-2.5 + s * 0.55, float(U1(-2.5)) + 0.7), (-2.5 + s * 0.55 - s * 0.35, float(U1(-2.5)) + 0.7), FC, w=3.0, ponta=0.15, larg=0.13) for s in (-1, 1)])
        e1 = tx("ESTÁVEL", -2.5, float(U1(-2.5)) - 0.5, 20)
        self.esc(col(1, [("@VALE:", WH), *U2P, (">0", WH), (AR, WH), ("@ESTÁVEL", WH)]), extra=(*E(s1), caneta(pend_txt(e1), ritmo=0.6)), rmax=0.8)
        self.ate_quando(mv, -2.5, self.tb() - 0.1, t_min=self.tb() - 2.0)
        mv.para()
        self.b()
        yT = float(U1(-4.0))
        s2 = VGroup(*[seta((-4 + s * 0.55, yT + 0.55), (-4 + s * 0.9, yT + 0.55), FC, w=3.0, ponta=0.15, larg=0.13) for s in (-1, 1)])
        e2 = tx("INSTÁVEL", -4.0, yT + 1.1, 20)
        self.esc(col(2, [("@TOPO:", WH), *U2P, ("<0", WH), (AR, WH), ("@INSTÁVEL", WH)]), extra=(*E(s2), caneta(pend_txt(e2), ritmo=0.6)), rmax=0.8)
        self.b()
        mt = Mov(self, "U1", -4.06, nome="B1-2 topo", tmax=20)
        segue_f(bt, lambda: (mt(), float(U1(mt())) + 0.17))
        self.ate_t(self.tb() - 0.8)
        bt.clear_updaters()
        n_bt = bolinha(-4.0, yT + 0.17)
        self.play(FadeOut(bt), *E(n_bt), run_time=0.6)
        self.remove(bt)
        self.b()
        e3 = tx("INDIFERENTE", -0.92, float(U1(-1.2)) - 0.5, 20)
        self.esc(col(3, [("@PLANO: INDIFERENTE", WH)]), extra=(bp.animate.shift(0.25 * RIGHT), caneta(pend_txt(e3), ritmo=0.6)), rmax=0.8)
        self.play(bp.animate.shift(0.25 * LEFT), run_time=1.0)
        self.b()
        cg, _, (xok, yok) = cartao_em(4.3, -1.0, CARTAO, escala=0.85)
        self.play(*E(cg, ritmo=0.4), run_time=0.8)
        oks = [pend_txt(check(xok, y)) for y in yok[:2]]
        self.pena(*oks)
        print(f"[ponte] ✓ linhas 1 e 2 (B1-2.5) {self.t:.2f}")
        self.wait(0.8)
        self.marca("06_B1-2_equilibrios")
        # ── B1-3 · o diagrama de energia ─────────────────────────────────────────────────────────────────
        self.an("B1-3")
        ax3 = eixo_u(OXU, OYU, 6.2, 5.4, [("x", X)])
        xs2 = np.linspace(-6.6, -1.45, 300)
        c2 = pc(xs2, U2(xs2), UPOT, 4.4)
        E_ = SYB * 0.5 + Y0B
        xa = brentq(lambda x: U2(x) - E_, -6.6, -4)
        xb = brentq(lambda x: U2(x) - E_, -4, -1.45)
        m3 = Mov(self, "U2", xa, nome="B1-3", tmax=60)
        b3 = segue_f(bolinha(0, 0), lambda: (m3(), U2(m3()) + 0.17))
        self.troca("O DIAGRAMA DE ENERGIA", extra=(*E(ax3), Create(c2), *E(b3)), rt=0.8)
        self.b()
        lE = seg((-6.8, E_), (-1.0, E_), WH, 2.8)
        rE = rot([("E", WH)], -0.85, E_ - 0.1, 26.4, "left")
        self.esc(col(0, [("E", WH), (r"=\tfrac{1}{2}", WH), PM, ("v^2", VEL), ("+", WH), ("U(x)", UPOT)]), extra=(Create(lE), caneta(pend_txt(rE))), rmax=0.9)
        km = E_ - U2(-4.0)

        gK = ValueTracker(0.0)

        def _pos():
            x = m3()
            k = max(0.0, E_ - U2(x))
            return x, U2(x) + min(0.36, 0.6 * k), k
        bar = Line(ORIGIN, UP, stroke_width=6.5, color=KC)

        def _bar(m):                # barra K na vertical da bolinha, da bolinha até a reta E
            x, y, k = _pos()
            m.put_start_and_end_on(P3(x, y), P3(x, max(y + 0.004, E_ - 0.02)))
        bar.add_updater(_bar)
        _bar(bar)
        rK = Fm([("K", KC)], size=31, caneta=False)
        rK.add_updater(lambda m: m.move_to(P3(_pos()[0] - 0.32, (U2(_pos()[0]) + E_) / 2 + 0.1)).set_opacity(gK.get_value() * min(1.0, max(0.0, (_pos()[2] - 0.9) / 0.3))))
        rK.update(0)
        self.add(rK)
        self.b()
        self.add(bar)
        self.esc(col(1, [("K", KC), ("=", WH), ("E", WH), ("-", WH), ("U(x)", UPOT), (r"\geq 0", WH)]), extra=(Create(bar), gK.animate.set_value(1.0)), rmax=0.8)
        self.b()
        fx = VGroup()
        for a, b in ((-6.9, xa), (xb, -0.95)):
            fx.add(Rectangle(width=b - a, height=5.4, stroke_width=0).set_fill(GEO, 0.13).move_to(P3((a + b) / 2, OYU + 0.02 + 2.7)))
        fx.set_z_index(-1)
        rp = tx("U > E: PROIBIDO", -6.4, 2.3, 20, ha="left")
        fx.set_fill(opacity=0)
        self.add(fx)
        self.play(fx.animate.set_fill(opacity=0.13), caneta(pend_txt(rp), ritmo=0.6), run_time=1.6)
        self.b()
        self.esc(col(2, [("v", VEL), (r"=\pm", WH), RZ([("(2/", WH), ("m", MAS), (")(", WH), ("E", WH), ("-", WH), ("U", UPOT), (")", WH)])]))
        self.b()
        pv = VGroup(*[Dot(P3(x, E_), radius=0.1, color=X) for x in (xa, xb)], *[tracejado((x, OYU), (x, E_), X, 1.6, 0.9) for x in (xa, xb)])
        self.esc(col(3, [("U", UPOT), ("=", WH), ("E", WH), ("@: PONTO DE VOLTA", WH)]), extra=E(pv), rmax=0.9)
        self.ate_quando(m3, -3.3, self.alvo / FPS - 0.4, t_min=self.alvo / FPS - 5.4)
        self.marca("07_B1-3_diagrama_energia")
        self.encerra()
