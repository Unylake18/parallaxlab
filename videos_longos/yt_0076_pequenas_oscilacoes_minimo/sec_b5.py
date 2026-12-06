"""yt_0076 · PB5 = B5-1 o vale torto · B5-2 o vale achatado · B5-3 o microscópio de força atômica (alvos 21–23)."""
from k76 import *  # noqa: F401,F403
from k76 import _base_y  # noqa: F401

OX, OY, SXR, SYU = -7.0, -3.0, 20.0, 8.0          # handoff final M1: eixo em y = −3, poço 1,8× mais alto


class PB5(Base):
    ANTES = "NÚMEROS: ARGÔNIO E MONÓXIDO DE CARBONO"

    def corpo(self):
        # ── B5-1 · o vale torto ──────────────────────────────────────────────────────────────────────────
        self.an("B5-1")
        xr = lambda r: OX + (r - 0.92) * SXR
        yu = lambda u: OY + (u + 1) * SYU
        # origem do gráfico no cruzamento da retícula: o alvo põe o eixo r em y = −2,6 e o fundo do poço (−U0) sobre ele
        ax = eixo_u(OX, OY, 6.2, 5.4, [("r", X)])
        rr = np.linspace(0.925, 1.225, 500)
        cv = pc(xr(rr), yu(LJ(rr)), UPOT, 4.4)
        rp = np.linspace(0.93, 1.07, 200)
        par = pct(xr(rp), OY + 36 * (rp - 1) ** 2 * SYU, KM, 2.8).set_z_index(1)
        l0 = tracejado((xr(1), OY), (xr(1), OY + 5.0), X, 1.5, 0.6)
        r0 = rot([("R_0", X)], xr(1), OY - 0.45, 26.4)
        s_ = selo_em()
        self.troca("O VALE TORTO: DILATAÇÃO TÉRMICA", extra=(*E(ax), Create(cv), *E(s_, ritmo=0.5), Create(l0)), rt=1.0)
        print(f"[ponte] selo B5-1 {self.t:.2f}")
        self.rotulos(r0)
        self.gat("o que a parábola esquece")
        self.play(LaggedStart(*[Create(d) for d in par], lag_ratio=0.05), run_time=1.0)
        X5 = 1.6
        self.b()
        l1 = col(0, [("U", UPOT), (r"\approx-", WH), ("U_0", UPOT), ("+36", WH), ("U_0", UPOT), ("x^2", X), ("/", WH), ("R_0^2", X), ("-252", WH), ("U_0", UPOT), ("x^3", X), ("/", WH), ("R_0^3", X)], X5)
        self.esc(l1, reserva=1.4)
        l1b = L([("x", X), ("=", WH), ("r", X), ("-", WH), ("R_0", X)], 2.0, X5)
        self.pena(l1b)
        self.b()
        self.esc(L([("@CÚBICO < 0: ESTICAR É MAIS FÁCIL", WH)], 1.3, X5))
        niv = niveis_lj()
        gr = []
        for En, a, b, rm in niv:
            y = yu(En)
            gr.append((seg((xr(a), y), (xr(b), y), WH, 2.4), VGroup(Dot(P3(xr(a), y), radius=0.07, color=X), Dot(P3(xr(b), y), radius=0.07, color=X)), Dot(P3(xr(rm), y), radius=0.11, color=X).set_z_index(4)))
            print(f"[nivel] E = {En:.2f} U0: r_min = {a:.4f}, r_max = {b:.4f}, <r> = {rm:.4f} R0 (quadratura)")

        def nivel(i):
            self.play(Create(gr[i][0]), *E(gr[i][1]), run_time=0.7)
            self.play(*E(gr[i][2]), run_time=0.4)
        self.gat("os átomos se afastam mais")
        nivel(0)
        # legenda: pontos de volta × ⟨r⟩
        leg = [Dot(P3(1.7, -1.75), radius=0.07, color=X), tx("PONTOS DE VOLTA", 2.0, -1.75, 20, WH, ha="left"), Dot(P3(1.7, -2.25), radius=0.11, color=X),
               poe_em(linha([(r"\langle r\rangle", X), ("@: DISTÂNCIA MÉDIA", WH)], size=28, tsize=17.2), 2.0, -2.33)]
        leg[3]._coluna = False
        self.play(*E(*leg, ritmo=0.5), run_time=1.0)
        self.b()
        self.esc(L([("@MAIS ENERGIA", WH), (AR, WH), (r"\langle r\rangle", X), ("@MAIOR", WH)], 0.55, X5), extra=(Create(gr[1][0]), *E(gr[1][1], gr[1][2])), rmax=0.8)
        self.b()
        l4p = [(r"\langle r\rangle", X), (r":\ 1{,}0015\,", WH), ("R_0", X), (r"\to1{,}016\,", WH), ("R_0", X), (r"\to1{,}054\,", WH), ("R_0", X)]
        nivel(2)
        self.esc(L(l4p, -0.2, X5))
        pts = [gr[i][2].get_center() for i in range(3)]
        lg = VMobject().set_points_as_corners(pts).set_stroke(X, 2.2)
        self.play(Create(lg), run_time=1.0)
        self.b()
        self.esc(L([(AR, WH), ("@DILATAÇÃO TÉRMICA", WH)], -0.95, X5))
        self.ate_t(self.alvo / FPS - 0.6)
        self.marca("21_B5-1_vale_torto")
        # ── B5-2 · o vale achatado ───────────────────────────────────────────────────────────────────────
        self.an("B5-2")
        YM = 1.2
        pre = ValueTracker(0.0)
        m1 = Mov(self, "quart", 0.8, nome="B5-2 frouxas", tmax=120, esc=2.0, ligado=False)
        m2 = Mov(self, "quartpre", 0.8, nome="B5-2 pré-tensão", tmax=60, esc=2.0, ligado=False)
        fs = {"f": 0}
        puxa = ValueTracker(0.0)
        y_ = lambda: [0.8 * puxa.get_value(), m1(), m2()][fs["f"]] if fs["f"] else 0.8 * puxa.get_value()
        xw = lambda: 3.0 + 0.3 * pre.get_value()
        ap = Ap(self, lambda: [{"t": "bloco", "x": -4.0 - xw(), "y": YM, "w": 0.16, "h": 1.2, "mat": "acoesc"}, {"t": "bloco", "x": -4.0 + xw(), "y": YM, "w": 0.16, "h": 1.2, "mat": "acoesc"},
                               {"t": "helice", "a": [-3.92 - xw(), YM], "b": [-4.0, YM + y_()], "r": 0.1, "n": 9, "fio": 0.014},
                               {"t": "helice", "a": [-4.08 + xw(), YM], "b": [-4.0, YM + y_()], "r": 0.1, "n": 9, "fio": 0.014},
                               {"t": "esfera", "x": -4.0, "y": YM + y_(), "r": 0.25, "mat": "bola"}])
        ar = aro(lambda: (-4.0, YM + y_()), 0.27, ap)
        eq = tracejado((-7, YM), (-1, YM), WH, 1.5, 0.5)
        ox, oy = -4.0, -3.0
        ax2 = eixo_u(ox, oy, 3.4, 2.2, [("y", X)], x0=-3.4)
        self.add(ar)
        self.troca("O VALE ACHATADO", keep=(ar,), extra=(ap.ver(), Create(eq), *E(ax2)), rt=0.8)
        self.b()
        l1 = col(0, [("U", UPOT), ("=", WH), ("k", KM), (r"(\sqrt{a^2+y^2}-a)^2", [WH, WH, WH, GEO, GEO, WH, X, X, WH, GEO, WH, WH])])
        cha = always_redraw(lambda: chave_h(-3.92 - xw(), -4.0, -0.02, GEO, cima=False))
        ra = rot([("a", GEO)], 0, 0)
        ra.add_updater(lambda m: m.move_to(P3((-7.92 - xw()) / 2, -0.4)))
        ra.update(0)

        def _cy(m):
            m.become(chave_v(-3.5, YM, YM + y_(), X, lado=1).set_stroke(opacity=1 if abs(y_()) > 0.12 else 0))
        chy = chave_v(-3.5, YM, YM + 0.01, X, lado=1)
        chy.add_updater(_cy)
        ry = rot([("y", X)], 0, 0)
        ry.add_updater(lambda m: m.move_to(P3(-3.1, YM + 0.28 * y_())).set_opacity(min(1.0, max(0.0, (abs(y_()) - 0.12) / 0.15))))
        self.add(cha)
        self.play(puxa.animate.set_value(1.0), caneta(pend_txt(ra)), run_time=0.9)
        _cy(chy)
        self.add(chy)
        ry.update(0)
        self.rotulos(ry)
        self.esc(l1)
        self.degrau("B5-2.1", "U = k(√(a² + y²) − a)²")
        self.b()
        yy = np.linspace(-2.2, 2.2, 300)
        cq = pc(ox + 1.4 * yy, oy + 0.085 * yy ** 4, UPOT, 4.4)
        cp = pct(ox + 1.4 * yy, oy + 0.4 * yy ** 2, KM, 2.6, 0.7)
        self.esc(col(1, [(r"\approx", WH), ("k", KM), ("y^4", X), ("/(4", WH), ("a^2", GEO), (r");\qquad", WH), ("U''(0)", UPOT), ("=0", WH)]), extra=(Create(cq), *E(cp)), rmax=0.9)
        self.degrau("B5-2.2", "≈ k y⁴/(4a²); U''(0) = 0")
        self.b()
        fs["f"] = 1
        m1.solta()
        self.esc(col(2, [("F", FC), (r"\propto -", WH), ("y^3", X), ("@: NÃO É MHS (", WH), ("T", VEL), (r"\propto 1/", WH), ("A", X), ("@)", WH)]), rmax=0.8)
        self.ate_quando(m1, 0.8, self.tb() - 0.05, t_min=self.tb() - 5.0)
        m1.para()
        self.b()
        cq2 = pc(ox + 1.4 * yy, oy + 0.05 * yy ** 4 + 0.17 * yy ** 2, UPOT, 4.4)
        self.esc(col(3, [("@PRÉ-ESTICADAS:", WH), ("U''(0)", UPOT), ("=2", WH), ("k", KM), ("(1-", WH), ("l_0", GEO), ("/", WH), ("a", GEO), (")>0", WH)]),
                 extra=(pre.animate.set_value(1.0), Transform(cq, cq2)), rmax=0.8)
        fs["f"] = 2
        m2.solta()
        self.ate_quando(m2, 0.8, self.alvo / FPS - 0.3)
        self.marca("22_B5-2_vale_achatado")
        # ── B5-3 · o microscópio de força atômica ────────────────────────────────────────────────────────
        self.an("B5-3")
        t0 = self.tc()
        d_ = lambda: 0.2 * math.sin(2 * math.pi * (self.tc() - t0) / 1.2)
        LH = 3.3
        ap3 = Ap(self, lambda: [{"t": "bloco", "x": -6.8, "y": 1.0, "w": 0.8, "h": 0.6, "mat": "acoesc"},
                                {"t": "bloco", "x": -4.75, "y": 1.0, "w": LH, "h": 0.08, "d": 0.4, "mat": "regua", "ang": math.atan(d_() / 3.2)},
                                {"t": "cone", "x": -3.2, "y": 0.72 + d_(), "r": 0.14, "h": 0.5},
                                *[{"t": "esfera", "x": -6.8 + 0.45 * i, "y": -0.15 - 0.05 * math.sin(i * 1.3), "r": 0.2, "mat": "bola"} for i in range(13)]])
        dup = VGroup(seta((-2.75, 0.8), (-2.75, 1.2), X, w=2.8, ponta=0.16, larg=0.14), seta((-2.75, 0.8), (-2.75, 0.4), X, w=2.8, ponta=0.16, larg=0.14))
        self.troca("MEDIR A CURVATURA: MICROSCÓPIO DE FORÇA ATÔMICA", extra=(ap3.ver(), *E(dup)), rt=0.8)
        oy = -2.9
        axm = eixo_u(ox, oy, 3.4, 1.9, [("y", X)], x0=-3.4)
        yy = np.linspace(-1.9, 1.9, 300)
        ch = pct(ox + 1.4 * yy, oy + 0.45 * yy ** 2, KM, 3.2).set_z_index(2)
        cs = pc(ox + 1.4 * yy, oy + 0.45 * (1 - 5 / 1000) * yy ** 2, WH, 6.0)      # M8: fiel, 0,5 % mais aberta
        X5 = 1.0
        self.gat("é assim que funciona o microscópio")
        self.play(*E(axm), run_time=0.5)
        self.b()
        self.esc(col(0, [("k_{ef}", KM), ("=", WH), ("k", KM), ("-", WH), ("k_{sup}", KM)], X5), extra=(LaggedStart(*[Create(x) for x in ch], lag_ratio=0.05), *E(pct([-1.0, -0.55], [-1.35, -1.35], KM, 3.2, passo=0.07), ritmo=0.5), caneta(pend_txt(tx("HASTE", -0.4, -1.35, 20, KM, ha="left")))), rmax=0.8)
        self.degrau("B5-3.1", "k_ef = k − k_sup")
        self.b()
        self.esc(col(1, [("f", VEL), ("=", WH), ("f_0", VEL), RZ([("1", WH), ("-", WH), ("k_{sup}", KM), ("/", WH), ("k", KM)])], X5),
                 extra=(Create(cs), Create(seg((-1.0, -1.8), (-0.55, -1.8), WH, 6.0)), caneta(pend_txt(tx("HASTE + SUPERFÍCIE", -0.4, -1.8, 20, WH, ha="left")), ritmo=0.6)), rmax=0.8)
        self.degrau("B5-3.2", "f = f0√(1 − k_sup/k)")
        self.b()
        self.esc(col(2, [("k", KM), (r"=1000\,\mathrm{N/m},\ ", WH), ("k_{sup}", KM), (r"=5\,\mathrm{N/m}", WH), ("@: −0,25 % (−250 Hz)", WH)], X5))
        self.degrau("B5-3.3", "números e −0,25 %")
        t_f = linha([("@100 000 Hz", VEL), (r"\to", VEL), ("@99 750 Hz", VEL)], size=28, tsize=17.6)
        t_f.move_to(P3(-1.9, 2.4))
        t_f._coluna = False
        self.pena(t_f, ritmo=0.6)
        n = math.floor((self.alvo / FPS - 0.4 - t0) / 0.6)
        self.ate_t(t0 + 0.6 * n)
        self.marca("23_B5-3_afm")
        self.encerra()
