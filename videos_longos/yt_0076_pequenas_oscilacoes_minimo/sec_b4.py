"""yt_0076 · PB4 = B4-1 Lennard-Jones · B4-2 a curvatura do fundo · B4-3 massa reduzida · B4-4 números (alvos 17–20)."""
from k76 import *  # noqa: F401,F403
from k76 import _base_y  # noqa: F401

OX, OY, SX, SY, RB0 = -7.0, 0.0, 5.0, 3.0, 0.8           # handoff final M1/M3: r de 0,8 a 2 R0 em x −7…−1; −U0 em y = −3
XR0 = OX + (1 - RB0) * SX
R_INI = brentq(lambda r: LJ(r) - 0.75, 0.8, 1.0)
RR = np.linspace(R_INI, 2.0, 500)
R0 = ("R_0", X)


def lx(lam):
    return -7 + 4.5 * math.log10(lam / 0.4)


class PB4(Base):
    ANTES = "O PÊNDULO QUE DÁ A VOLTA"

    def corpo(self):
        # ── B4-1 · Lennard-Jones ─────────────────────────────────────────────────────────────────────────
        self.an("B4-1")
        rv = ValueTracker(1.0)
        mlj = Mov(self, "lj", niveis_lj((-0.7,))[0][1], nome="B4-1 LJ", tmax=40, ligado=False)
        on = {"v": False}
        r_ = lambda: mlj() if on["v"] else rv.get_value()
        XA = -5.2
        xb = lambda: XA + 2.5 * r_()
        ap = Ap(self, lambda: [{"t": "helice", "a": [XA + 0.35, 2.2], "b": [xb() - 0.35, 2.2], "r": 0.1, "n": 8, "fio": 0.014, "mat": "aco"},
                               {"t": "esfera", "x": XA, "y": 2.2, "r": 0.35, "mat": "bola"}, {"t": "esfera", "x": xb(), "y": 2.2, "r": 0.35, "mat": "bola"}])
        a1, a2 = aro(lambda: (XA, 2.2), 0.37, ap), aro(lambda: (xb(), 2.2), 0.37, ap)
        ax = eixo_u(OX, OY, 6.2, 2.4, [("r", X)], y0=-3.3)
        cv = pc(OX + (RR - RB0) * SX, OY + LJ(RR) * SY, UPOT, 4.4)
        self.add(a1, a2)
        self.troca("DOIS ÁTOMOS: O POÇO DE LENNARD-JONES", keep=(a1, a2), extra=(ap.ver(), *E(ax), Create(cv)), rt=1.0)
        ch = always_redraw(lambda: chave_h(XA, xb(), 2.75, X))
        rr = rot([("r", X)], 0, 0)
        rr.add_updater(lambda m: m.move_to(P3((XA + xb()) / 2, 3.12)))
        rr.update(0)
        self.add(ch)
        self.rotulos(rr)
        cur = segue_f(bolinha(0, 0, 0.12), lambda: (OX + (r_() - RB0) * SX, OY + float(LJ(r_())) * SY))
        self.play(*E(cur), run_time=0.4)
        lr = tracejado((XR0, OY), (XR0, OY - SY), X, 1.8, 1)
        rR = rot([R0], XR0 + 0.25, OY + 0.2, 26.4)
        self.b()
        self.play(Create(lr), run_time=0.4)
        self.rotulos(rR, ritmo=0.3)
        l1p = [("U(r)", UPOT), ("=", WH), ("U_0", UPOT), ("[(", WH), R0, ("/", WH), ("r", X), (")^{12}-2(", WH), R0, ("/", WH), ("r", X), (")^{6}]", WH)]
        l1 = col(0, l1p)
        self.escreve(l1, voos=[(rR, ii(l1p, 4)), (rR, ii(l1p, 8))], ritmo=0.8, nota="R0")
        self.b()
        self.esc(col(1, [("(", WH), R0, ("/", WH), ("r", X), (")^{12}", WH), ("@: REPULSÃO DE PERTO", WH)]), extra=(rv.animate.set_value(0.91),), rmax=0.9)
        self.b()
        self.esc(col(2, [("-2(", WH), R0, ("/", WH), ("r", X), (")^{6}", WH), ("@: ATRAÇÃO DE LONGE", WH)]), extra=(rv.animate.set_value(1.5),), rmax=0.9)
        self.ate_t(self.tb() - 1.6)
        self.play(rv.animate.set_value(mlj.ig.x0), run_time=1.5)
        self.b()
        mlj.solta()
        on["v"] = True
        lu = tracejado((OX, OY - SY), (XR0, OY - SY), UPOT, 1.8, 1)
        rU = rot([("-", UPOT), ("U_0", UPOT)], OX + 0.2, OY - SY + 0.18, 26.4, "left")
        self.esc(col(3, [("U(R_0)", UPOT), ("=-", WH), ("U_0", UPOT), ("@(FUNDO);", WH), (r"U(\infty)", UPOT), ("=0", WH)]), extra=(Create(lu), caneta(pend_txt(rU))))
        self.ate_quando(mlj, 1.0, self.alvo / FPS - 0.3)
        self.marca("17_B4-1_lennard_jones")
        # ── B4-2 · a curvatura do fundo ──────────────────────────────────────────────────────────────────
        self.an("B4-2")
        rp = np.linspace(0.9, 1.12, 200)
        par = pct(OX + (rp - RB0) * SX, OY + (-1 + 36 * (rp - 1) ** 2) * SY, KM, 3.0).set_z_index(1)
        self.troca("A CURVATURA DO FUNDO", keep=(ax, cv), extra=(LaggedStart(*[Create(d) for d in par], lag_ratio=0.05),), rt=0.8)
        # inset: o fundo do poço de perto (r = R0 ± 5 %)
        IX, IY, IW, IH = 3.9, -2.35, 6.8, 2.4                    # M3: inset 1,2× mais largo e mais alto
        jan = Rectangle(width=0.1 * SX, height=0.4).set_stroke(MOLD, 2.4).move_to(P3(XR0, OY - SY + 0.15))
        cxi = Rectangle(width=IW, height=IH).set_stroke(MOLD, 2.2).set_fill(CARD, 1).move_to(P3(IX, IY)).set_z_index(-1)
        ui = np.linspace(-0.05, 0.05, 200)
        yi = lambda v: IY - IH / 2 + 0.2 + v / 0.125 * 1.9
        cvi = pc(IX + ui / 0.05 * 2.75, yi(LJ(1 + ui) + 1), UPOT, 4.4)
        pri = pct(IX + ui / 0.05 * 2.75, yi(36 * ui ** 2), KM, 3.0).set_z_index(1)
        ligi = VGroup(pct([XR0 + 0.25, IX - IW / 2], [OY - SY + 0.35, IY + IH / 2], GEO, 1.6, 0.7), pct([XR0 + 0.25, IX - IW / 2], [OY - SY - 0.05, IY - IH / 2], GEO, 1.6, 0.7))
        rti = tx("DE PERTO: A PARÁBOLA", IX, IY + IH / 2 - 0.3, 20, GEO)
        P_ = lambda a, b, n, m: [("U_0", UPOT), (f"({a}", WH), ("R_0^{12}", X), ("/", WH), ("r^{%d}" % n, X), (b, WH), ("R_0^{6}", X), ("/", WH), ("r^{%d}" % m, X), (")", WH)]
        self.b()
        l1 = col(0, [("U'", UPOT), ("=", WH), *P_("-12", "+12", 13, 7)])
        self.esc(l1)
        self.degrau("B4-2.1", "U' com as duas parcelas")
        self.b()
        self.esc(col(1, [("U'(R_0)", UPOT), ("=", WH), ("U_0", UPOT), ("(-12+12)/", WH), R0, ("=0", WH), (r"\ \ \checkmark", TURQ), ("@FUNDO", TURQ)]))
        self.degrau("B4-2.2", "U'(R0) = U0(−12 + 12)/R0 = 0 ✓")
        self.b()
        l3 = col(2, [("U''", UPOT), ("=", WH), *P_("156", "-84", 14, 8)])
        self.esc(l3)
        self.degrau("B4-2.3", "U'' com as duas parcelas")
        self.b()
        l4p = [("U''(R_0)", UPOT), ("=(156-84)", WH), ("U_0", UPOT), ("/", WH), ("R_0^2", X), ("=72", WH), ("U_0", UPOT), ("/", WH), ("R_0^2", X)]
        l4 = col(3, l4p)
        self.esc(l4, rmax=0.8)
        self.degrau("B4-2.4", "U''(R0) = (156 − 84)U0/R0² = 72U0/R0²")
        self.b()
        l5p = [("k_{ef}", KM), ("=", WH), ("72", WH), ("U_0", UPOT), ("/", WH), ("R_0^2", X)]
        l5 = col(4, l5p)
        self.escreve(l5, voos=[(VGroup(*[l4[0][i] for k in (5, 6, 7, 8) for i in ii(l4p, k)][1:]), [i for k in (2, 3, 4, 5) for i in ii(l5p, k)])], nota="72U0/R0²")
        self.play(Create(moldura(0.45, -1.02, 3.7, -0.07)), run_time=0.8)
        self.play(Create(jan), *[a for g_ in ligi for a in E(g_)], DrawBorderThenFill(cxi), run_time=0.8)
        self.play(Create(cvi), *E(pri), caneta(pend_txt(rti), ritmo=0.5), run_time=1.2)
        self.degrau("B4-2.5", "k_ef = 72U0/R0² em moldura")
        self.ate_t(self.alvo / FPS - 0.4)
        self.marca("18_B4-2_curvatura_LJ")
        # ── B4-3 · massa reduzida ────────────────────────────────────────────────────────────────────────
        self.an("B4-3")
        A_, T_ = 0.6, 2.0
        f1, f2 = 2.0 / 3.4 * 0 + 1.4 / 3.4, 2.0 / 3.4          # m1 d1 = m2 d2: |d1|/|d2| = 1,4/2,0 (razão inversa das massas)
        st = {"t0": self.tc() + 0.9}
        qx = lambda: A_ * math.sin(2 * math.pi * max(0.0, self.tc() - st["t0"]) / T_)
        X1_, X2_, CM = lambda: -6.0 - f1 * qx(), lambda: -2.6 + f2 * qx(), -4.6
        ap3 = Ap(self, lambda: [{"t": "helice", "a": [X1_() + 0.45, 1.0], "b": [X2_() - 0.25, 1.0], "r": 0.1, "n": 8, "fio": 0.014},
                                {"t": "esfera", "x": X1_(), "y": 1.0, "r": 0.45, "mat": "bola"}, {"t": "esfera", "x": X2_(), "y": 1.0, "r": 0.25, "mat": "bola"}])
        apm = Ap(self, lambda: [{"t": "bloco", "x": -7.0, "y": -1.5, "w": 0.16, "h": 1.1, "mat": "acoesc"},
                                {"t": "helice", "a": [-6.92, -1.5], "b": [-4.87 + qx(), -1.5], "r": 0.1, "n": 8, "fio": 0.014},
                                {"t": "esfera", "x": -4.6 + qx(), "y": -1.5, "r": 0.27, "mat": "bola"}])
        s_ = selo_em()
        b1, b2 = aro(lambda: (X1_(), 1.0), 0.47, ap3), aro(lambda: (X2_(), 1.0), 0.27, ap3)
        self.add(b1, b2)
        self.troca("OS DOIS SE MEXEM: MASSA REDUZIDA", keep=(b1, b2), extra=(ap3.ver(), *E(s_, ritmo=0.5)), rt=0.8)
        print(f"[ponte] selo B4-3 {self.t:.2f}")
        rm1, rm2 = rot([("m_1", MAS)], -6.0, 1.75), rot([("m_2", MAS)], -2.6, 1.55)
        rm1.add_updater(lambda m: m.move_to(P3(X1_(), 1.8)))
        rm2.add_updater(lambda m: m.move_to(P3(X2_(), 1.6)))
        cm = ponto_cm(CM, 1.0, 0.13)
        s1 = SetaF((0, 0), (1, 0), X, w=3.0, ponta=0.16, larg=0.14)
        s2 = SetaF((0, 0), (1, 0), X, w=3.0, ponta=0.16, larg=0.14)
        s1.add_updater(lambda m: m.poe((X1_(), 0.3), (X1_() - 0.385 * qx() / A_, 0.3)))
        s2.add_updater(lambda m: m.poe((X2_(), 0.5), (X2_() + 0.55 * qx() / A_, 0.5)))
        self.add(s1, s2)
        self.play(*E(cm), run_time=0.4)
        self.rotulos(rm1, rm2)
        self.b()
        l1p = [("m_1", MAS), (r"\ddot{x}_1", ACC), ("=+", WH), ("k", KM), ("X", X), (r"\qquad", WH), ("m_2", MAS), (r"\ddot{x}_2", ACC), ("=-", WH), ("k", KM), ("X", X)]
        l1 = col(0, l1p)
        self.escreve(l1, voos=[(rm1, ii(l1p, 0)), (rm2, ii(l1p, 6))], nota="m1, m2")
        self.degrau("B4-3.1", "m1 ẍ1 = +kX; m2 ẍ2 = −kX")
        self.b()
        self.esc(col(1, [(r"\ddot{X}", ACC), ("=", WH), (r"\ddot{x}_2", ACC), ("-", WH), (r"\ddot{x}_1", ACC), ("=-", WH), ("k", KM), ("X", X), ("(1/", WH), ("m_1", MAS), ("+1/", WH), ("m_2", MAS), (")", WH)]))
        self.degrau("B4-3.2", "Ẍ = ẍ2 − ẍ1 = −kX(1/m1 + 1/m2)")
        self.b()
        self.esc(col(2, [(r"\mu", MAS), (r"\ddot{X}", ACC), ("=-", WH), ("k", KM), ("X", X), (r",\quad", WH), (r"\mu", MAS), ("=", WH), ("m_1m_2", MAS), ("/(", WH), ("m_1", MAS), ("+", WH), ("m_2", MAS), (")", WH)]))
        self.degrau("B4-3.3", "μẌ = −kX, μ = m1m2/(m1 + m2)")
        self.b()
        rcm = tx("CM PARADO", CM + 0.15, 0.5, 20, DIM)
        bm = aro(lambda: (-4.6 + qx(), -1.5), 0.29, apm)
        rmu = rot([(r"\mu", MAS)], -4.6, -2.2, 26.4)
        rmu.add_updater(lambda m: m.move_to(P3(-4.6 + qx(), -2.15)))
        self.add(bm)
        self.play(apm.ver(), caneta(pend_txt(rcm), ritmo=0.6), caneta(pend_txt(rmu)), run_time=1.0)
        self.b()
        self.esc(col(3, [("@MASSAS IGUAIS:", WH), (r"\mu", MAS), ("=", WH), PM, ("/2", WH)]))
        self.b()
        self.esc(col(4, [("m_2", MAS), (r"\gg", WH), ("m_1", MAS), ("@(PAREDE):", WH), (r"\mu", MAS), (r"\to", WH), ("m_1", MAS)]))
        n = math.floor((self.alvo / FPS - 0.3 - st["t0"] - 0.25 * T_) / T_)
        self.ate_t(st["t0"] + (n + 0.25) * T_)
        self.marca("19_B4-3_massa_reduzida")
        # ── B4-4 · números ───────────────────────────────────────────────────────────────────────────────
        self.an("B4-4")
        st4 = {"t0": self.tc()}
        d4 = lambda a, T: a * math.sin(2 * math.pi * (self.tc() - st4["t0"]) / T)
        arg = Ap(self, lambda: [{"t": "helice", "a": [-5.71 - d4(.1, 2.4), 1.8], "b": [-3.69 + d4(.1, 2.4), 1.8], "r": 0.08, "n": 7, "fio": 0.012},
                                {"t": "esfera", "x": -6.05 - d4(.1, 2.4), "y": 1.8, "r": 0.34, "mat": "bola"}, {"t": "esfera", "x": -3.35 + d4(.1, 2.4), "y": 1.8, "r": 0.34, "mat": "bola"}])
        dC, dO = (lambda: d4(.07, .6) * 16 / 28), (lambda: d4(.07, .6) * 12 / 28)
        co = Ap(self, lambda: [{"t": "helice", "a": [-5.27 - dC(), 1.8], "b": [-4.3 + dO(), 1.8], "r": 0.08, "n": 6, "fio": 0.014},
                               {"t": "esfera", "x": -5.55 - dC(), "y": 1.8, "r": 0.28, "mat": "bola"}, {"t": "esfera", "x": -4.0 + dO(), "y": 1.8, "r": 0.30, "mat": "bola"}])
        aa = [aro(lambda: (-6.05 - d4(.1, 2.4), 1.8), 0.36, arg), aro(lambda: (-3.35 + d4(.1, 2.4), 1.8), 0.36, arg)]
        ac = [aro(lambda: (-5.55 - dC(), 1.8), 0.30, co), aro(lambda: (-4.0 + dO(), 1.8), 0.32, co)]
        card = RoundedRectangle(corner_radius=0.1, width=5.5, height=1.75).set_stroke(GEO, 2.0).set_fill(CARD, 1).move_to(P3(-7.0 + 2.75, -1.1))

        def dados(tit, u0, r0, m_):
            return VGroup(tx(tit, -6.75, -0.5, 20, ha="left"), poe_em(Fm([("U_0", UPOT), (u0, WH), (r"\quad", WH), R0, (r0, WH)], size=26, caneta=False), -6.75, -1.1),
                          poe_em(Fm([m_[0], (m_[1], WH)], size=26, caneta=False), -6.75, -1.72))
        dA = dados("ARGÔNIO", r"=1{,}68\cdot10^{-21}\,\mathrm{J}", r"=3{,}82\cdot10^{-10}\,\mathrm{m}", (PM, r"=6{,}63\cdot10^{-26}\,\mathrm{kg}"))
        dCO = dados("CO", r"\approx1{,}6\cdot10^{-18}\,\mathrm{J}", r"\approx1{,}1\cdot10^{-10}\,\mathrm{m}", ((r"\mu", MAS), r"=6{,}86\,\mathrm{u}"))
        rAr = [poe_em(Fm([(r"\mathrm{Ar}", GEO)], size=28, caneta=False), x, 1.05, "center") for x in (-6.05, -3.35)]
        self.add(*aa)
        self.troca("NÚMEROS: ARGÔNIO E MONÓXIDO DE CARBONO", keep=aa, extra=(arg.ver(), DrawBorderThenFill(card)), rt=0.8)
        self.rotulos(*rAr)
        for x_ in dA:
            pend_txt(x_)
        self.pena(*dA, ritmo=0.5)
        self.b()
        self.esc(col(0, [("k", KM), (r"=72\cdot", WH), (r"1{,}68\cdot10^{-21}", UPOT), ("/(", WH), (r"3{,}82\cdot10^{-10}", X), (r")^2", WH), (r"=0{,}829\,\mathrm{N/m}", WH)]))
        self.degrau("B4-4.1", "k = 72·1,68e−21/(3,82e−10)² = 0,829 N/m")
        self.b()
        self.esc(col(1, [(r"\mu", MAS), ("=", WH), PM, (r"/2=3{,}32\cdot10^{-26}\,\mathrm{kg}", WH)]), rmin=0.4)
        self.degrau("B4-4.2", "μ = m/2 = 3,32e−26 kg")
        self.b()
        self.esc(col(2, [("f", VEL), (r"=\tfrac{1}{2\pi}", WH), RZ([("k", KM), ("/", WH), (r"\mu", MAS)]), (r"=7{,}96\cdot10^{11}\,\mathrm{Hz}", WH)]))
        self.degrau("B4-4.3", "f = (1/2π)√(k/μ) = 7,96e11 Hz")
        self.b()
        for m in aa:
            m.clear_updaters()
        self.add(*ac)
        self.play(arg.some(), *[FadeOut(m) for m in (*aa, *rAr, dA)], co.ver(), run_time=0.8)
        self.remove(*aa, *rAr, dA)
        arg.tira()
        self.rotulos(tx("C", -5.55, 1.15, 22), tx("O", -4.0, 1.15, 22))
        for x_ in dCO:
            pend_txt(x_)
        self.pena(*dCO, ritmo=0.5)
        self.b()
        l4 = col(3, [("@CO:", WH), ("k", KM), (r"\approx9{,}5\cdot10^{3}\,\mathrm{N/m},", WH)])
        self.esc(l4, rmin=0.3)
        self.b()
        self.esc(poe(Fm([("f", VEL), (r"\approx1{,}4\cdot10^{14}\,\mathrm{Hz}", WH)]), LIN[3], l4.get_right()[0] + 0.3), rmin=0.4)
        self.b()
        x0, x1, YB = lx(0.4), lx(0.75), -2.85
        cores = ("#8F5BFF", "#4F7BFF", "#3FE08B", "#FFE14D", "#FF9A3D", "#FF4D4D")
        esp = VGroup(*[Rectangle(width=(x1 - x0) / 6, height=0.25, stroke_width=0).set_fill(c, 1).move_to(P3(x0 + (i + .5) * (x1 - x0) / 6, YB)) for i, c in enumerate(cores)],
                     Rectangle(width=7.0 - x1, height=0.25, stroke_width=0).set_fill(LIMA, 0.55).move_to(P3((x1 + 7.0) / 2, YB)))

        def sobre(pares, x, y=-2.55, cor=None, size=26, tsize=17.6):
            t = linha(pares, size=size, tsize=tsize)
            t._coluna = False
            t.move_to(P3(x, 0)).shift(UP * (y - _base_y(t)))
            return t
        # eixo λ rotulado (escala log): seta, marcas decimais e λ
        ticks = VGroup(*[seg((lx(v), YB - 0.125), (lx(v), YB - 0.22), WH, 2.2) for v in (1, 10, 100)])
        rtk = [sobre([(s, WH)], lx(v), -3.43, size=26) for v, s in ((1, r"1\,\mu\mathrm{m}"), (10, r"10\,\mu\mathrm{m}"), (100, r"100\,\mu\mathrm{m}"))]
        rlb = sobre([(r"\lambda", LIMA)], 6.95, -3.4, size=30)
        sl_ = seta((6.0, -3.32), (6.7, -3.32), LIMA, w=2.6, ponta=0.16, larg=0.14)
        self.esc(col(4, [(r"\lambda", LIMA), ("=", WH), ("c", WH), ("/", WH), ("f", VEL), (r"\approx2\,\mu\mathrm{m}", WH), ("@: INFRAVERMELHO", LIMA)]), rmax=0.9,
                 extra=(*[GrowFromEdge(r_, LEFT) for r_ in esp], *E(ticks, sl_), caneta(rlb), *[caneta(r_) for r_ in rtk]))      # a régua nasce junto com a linha do λ (1,2 s até "tem comprimento de onda" na voz real)
        rot_esp = (sobre([("@VISÍVEL", WH)], (x0 + x1) / 2), sobre([("@INFRAVERMELHO", LIMA), (r"\to", LIMA)], 2.2))
        marc = [(seg((lx(v), YB - 0.125), (lx(v), YB + 0.2), WH, 2.6), sobre(p_, lx(v) + dx)) for v, p_, dx in (
            (2.0, [("@CO ~ 2", WH), (r"\mu\mathrm{m}", WH)], -0.15), (4.7, [("@MEDIDO 4,7", WH), (r"\mu\mathrm{m}", WH)], 0.25), (380, [(r"\mathrm{Ar}_2", WH), ("@~ 0,4 mm", WH)], 0.2))]
        for i, fr in enumerate(("tem comprimento de onda", "a medida real", "mas a ideia é exatamente essa")):
            self.gat(fr)
            self.play(Create(marc[i][0]), run_time=0.3)
            self.rotulos(marc[i][1])
            if i == 0:
                self.rotulos(*rot_esp, ritmo=0.5)
        self.ate_t(self.alvo / FPS - 0.6)
        self.marca("20_B4-4_numeros")
        self.encerra()
