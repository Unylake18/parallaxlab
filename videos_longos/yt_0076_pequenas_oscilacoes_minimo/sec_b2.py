"""yt_0076 · PB2 = B2-1 Taylor · B2-2 a mola escondida · B2-3 de perto · B2-4 a conta no arame · B2-5 a tigela de verdade (alvos 08–12)."""
from k76 import *  # noqa: F401,F403
from k76 import _base_y  # noqa: F401
from sec_b1 import CARTAO, OXU, OYU

XS2 = np.linspace(-6.6, -1.45, 300)
U0P, U1P, U2P, U3P = ("U(x_0)", UPOT), ("U'(x_0)", UPOT), ("U''(x_0)", UPOT), ("U'''(x_0)", UPOT)
D1, D2, D3 = ("(x-x_0)", X), ("(x-x_0)^2", X), ("(x-x_0)^3", X)
EIX = [["#F2A65E", "x"], ["#B8692E", "y"]]


def liss(t):
    return 0.10 * math.cos(2 * math.pi * t / TX), 0.045 * math.cos(2 * math.pi * t / TY + math.pi / 4)


class PB2(Base):
    ANTES = "O DIAGRAMA DE ENERGIA"

    def corpo(self):
        # ── B2-1 · Taylor ────────────────────────────────────────────────────────────────────────────────
        self.an("B2-1")
        ax = eixo_u(OXU, OYU, 6.2, 5.4, [("x", X)])
        c2 = pc(XS2, U2(XS2), UPOT, 4.4)
        self.troca("A SÉRIE DE TAYLOR NO FUNDO", extra=(*E(ax), Create(c2)), rt=0.8)
        self.gat("a gente usa a ferramenta")
        t0 = tracejado((-4, OYU), (-4, U2(-4)), X, 1.8, 1)
        r0 = rot([("x_0", X)], -4.12, OYU - 0.45)
        rx = rot([("x", X)], -2.62, OYU - 0.45)
        self.play(Create(t0), GrowFromCenter(Dot(P3(-4, U2(-4)), radius=0.08, color=X)), run_time=0.6)
        self.rotulos(r0)
        self.b()
        ch = chave_h(-4, -2.8, OYU - 0.2, X, cima=False)[0]
        rc = rot([("x-x_0", X)], -3.4, OYU - 0.45, 26.4)
        tx_ = tracejado((-2.8, OYU), (-2.8, U2(-2.8)), X, 1.8, 0.8)
        l1p = [("x", X), ("=", WH), ("x_0", X), ("+", WH), D1]
        self.esc(col(0, l1p), extra=(Create(ch), Create(tx_), caneta(pend_txt(rc)), caneta(pend_txt(rx))))
        l1 = self.mobjects[-1]
        self.b()
        l2 = col(1, [("U(x)", UPOT), ("=", WH), U0P, ("+", WH), U1P, D1])
        self.esc(l2)
        self.degrau("B2-1.2", "U(x) = U(x0) + U'(x0)(x − x0) …")
        self.b()
        l3 = col(2, [(r"+\tfrac{1}{2}", WH), U2P, D2, (r"+\tfrac{1}{6}", WH), U3P, D3, (r"+\ldots", WH)])
        self.esc(l3)
        self.degrau("B2-1.3", "… + ½U''(x0)(x − x0)² + (1/6)U'''(x0)(x − x0)³ + …")
        self.b()
        xe, xd = l3.get_left()[0], l3.get_right()[0]
        cm = VMobject().set_points_as_corners([P3(xe, 0.72), P3(xe, 0.66), P3(xd, 0.66), P3(xd, 0.72)]).set_stroke(WH, 1.8)
        rm = tx("CADA VEZ MENORES", (xe + xd) / 2, 0.5, 19, WH)
        self.play(Create(cm), run_time=0.6)
        self.rotulos(rm)
        self.b()
        l4 = col(3, [U1P, ("=0", WH)])
        self.esc(l4)
        self.degrau("B2-1.4", "U'(x0) = 0 (linha própria)")
        self.b()
        rs = risco(l2, range(11, 23))
        self.play(Create(rs), *[l2[0][i].animate.set_opacity(0.45) for i in range(11, 23)], run_time=0.7)
        self.b()
        l5 = col(4, [("U(x)", UPOT), (r"\approx", WH), U0P, (r"+\tfrac{1}{2}", WH), U2P, D2])
        self.escreve(l5, voos=[(VGroup(*l2[0][0:4]), range(0, 4)), (VGroup(*l2[0][5:10]), range(5, 10)), (VGroup(*l3[0][0:18]), range(10, 28))], rt_voo=1.4, nota="Taylor")
        self.degrau("B2-1.5", "U(x) ≈ U(x0) + ½U''(x0)(x − x0)² (termos que sobraram voam)")
        self.wait(1.0)
        self.marca("08_B2-1_taylor")
        # o termo linear some por glyph map e a linha fecha o espaço
        self.ate_t(self.t + 1.0)
        l2b = col(1, [("U(x)", UPOT), ("=", WH), U0P])
        self.play(FadeOut(rs), run_time=0.3)
        self.remove(rs)
        self.gm("B2-1.p2 termo linear some", l2, l2b, [([i], [i]) for i in range(10)] + [(list(range(10, 23)), [])], rt=1.0)
        # ── B2-2 · a mola escondida ──────────────────────────────────────────────────────────────────────
        self.an("B2-2")
        m = Mov(self, "U2", -4 + 0.55, nome="B2-2", tmax=80)
        bo = segue_f(bolinha(0, 0), lambda: (m(), U2(m()) + 0.17))
        mola_ = Ap(self, lambda: [{"t": "mola2d", "x0": -6.1, "x1": -4.6, "y": 2.3, "s": 0.55, "ext": 1.3, "d": m() + 4}])
        self.troca("A MOLA ESCONDIDA", keep=(ax, c2, l5), extra=(l5.animate.shift(UP * (LIN[0] - LIN[4])), *E(bo), mola_.ver()), rt=0.8)
        xp = np.linspace(-5.9, -2.1, 200)
        par = pct(xp, U2(-4) + SYB * 0.43 * (xp + 4) ** 2, KM, 3.2).set_z_index(1)
        self.gat("é a mesma forma")
        self.play(LaggedStart(*[Create(p) for p in par], lag_ratio=0.05), run_time=1.0)
        rc = tx("CURVATURA", -4, U2(-4) - 0.34, 20)
        self.b()
        l6 = col(1, [("U(x)", UPOT), (r"\approx", WH), U0P, (r"+\tfrac{1}{2}", WH), ("k_{ef}", KM), D2])
        self.gm("B2-2.1 U'' → k_ef", l5, l6, [([i], [i]) for i in range(14)] + [(list(range(14, 21)), [14, 15, 16])] + [([21 + i], [17 + i]) for i in range(7)], copia=True, rt=1.4)
        self.add(l5)
        self.b()
        l7 = col(2, [("k_{ef}", KM), ("=", WH), U2P])
        self.escreve(l7, voos=[(VGroup(*l6[0][14:17]), range(0, 3)), (VGroup(*l5[0][14:21]), range(4, 11))], rt_voo=1.2, nota="k_ef = U''")
        self.degrau("B2-2.2", "k_ef = U''(x0) (linha própria, duas cores)")
        self.rotulos(rc)
        self.gat("vale aberto curvatura pequena")
        cg, fs, (xok, yok) = cartao_em(4.3, -2.0, CARTAO, escala=0.6)
        oks = [check(xok, y, size=17) for y in yok[:2]]
        for o_ in oks:
            o_._caneta = False
        self.play(*E(cg, ritmo=0.4), *E(*oks), run_time=0.8)
        self.b()
        l8 = col(3, [("F", FC), ("=-d", WH), ("U", UPOT), ("/d", WH), ("x", X), (r"\approx-", WH), U2P, D1])
        self.esc(l8, rmax=0.8)
        self.degrau("B2-2.3", "F = −dU/dx ≈ −U''(x0)(x − x0)")
        kk = VGroup(*l7[0][0:1]).copy()
        ok3 = pend_txt(check(xok, yok[2], size=17))
        self.play(kk.animate.move_to(fs[2][0][3]).scale(0.8), run_time=1.0)
        self.remove(kk)
        self.pena(ok3)
        print(f"[ponte] ✓ linha 3 (B2-2.3), o k voa para o cartão {self.t:.2f}")
        self.b()
        l9 = col(4, [PM, (r"\ddot{x}", ACC), ("=-", WH), U2P, D1])
        self.esc(l9)
        self.degrau("B2-2.4", "m ẍ = −U''(x0)(x − x0)")
        self.b()
        l10 = col(5, [(r"\omega", VEL), ("=", WH), RZ([U2P, ("/", WH), ("m", MAS)])])
        self.esc(l10)
        self.degrau("B2-2.5", "ω = √(U''(x0)/m) em moldura")
        self.play(Create(moldura(0.45, -1.78, 4.0, -0.83)), run_time=0.7)
        self.ate_quando(m, -4.0, self.alvo / FPS - 0.3)
        self.marca("09_B2-2_mola_escondida")
        # ── B2-3 · de perto, todo vale é parábola ────────────────────────────────────────────────────────
        self.an("B2-3")
        xm = np.linspace(-0.28, 0.26, 400)
        ox, oy, e_, ey_ = -4.0, -1.0, 12.0, 15.6           # M7: curva 1,3× mais alta (x já ocupa a largura toda)
        cv = pc(ox + xm * e_, oy + hb(xm) * ey_, UPOT, 5.0)
        pr = pct(ox + xm * e_, oy + xm ** 2 / (2 * RX) * ey_, KM, 3.2)
        self.b()
        self.troca("DE PERTO, TODO VALE É PARÁBOLA", extra=(Create(cv), *E(pr)), rt=0.8)
        lg = [pct([-6.9, -6.4], [-2.4, -2.4], KM, 3.2, passo=0.09), tx("PARÁBOLA", -6.2, -2.4, 22, KM, ha="left"),
              seg((-6.9, -2.9), (-6.4, -2.9), UPOT, 5.0), tx("VALE TORTO", -6.2, -2.9, 22, UPOT, ha="left")]
        self.play(*E(*lg, ritmo=0.5), run_time=0.8)
        ALT = {0.28: 1.15, 0.07: 1.26, 0.0175: 0.74}        # altura das janelas sobre a curva (alvo v2)
        CXP = (1.75, 4.05, 6.35)                             # painéis: o alvo (2,1/4,4/6,7) passava de x = 7,4; deslocados 0,35 u

        def painel(i, z_, a_):
            cx = CXP[i]
            q = Rectangle(width=2.0, height=2.9).set_stroke(MOLD if i == 2 else "#3E7F7A", 2.4).move_to(P3(cx, 0.85))
            u = np.linspace(-a_, a_, 300)
            sc, sy = 1.0 / a_, 2.5 / max(hb(a_), hb(-a_))
            return VGroup(q, pc(cx + u * sc, -0.5 + hb(u) * sy, UPOT, 4.2), pct(cx + u * sc, -0.5 + u ** 2 / (2 * RX) * sy, KM, 3.0)), tx(f"×{z_}", cx, 2.55, 26, WH)
        pn = [painel(i, z, a) for i, (z, a) in enumerate(((1, 0.28), (4, 0.07), (16, 0.0175)))]

        def abre(i, jan=None):
            g, r = pn[i]
            self.play(*([TransformFromCopy(jan, g[0])] if jan is not None else [Create(g[0])]), caneta(pend_txt(r)), run_time=0.6)
            self.play(Create(g[1]), *E(g[2]), run_time=0.9)
        abre(0)
        for i, a_, cor, w_ in ((1, 0.07, "#3E7F7A", 2.2), (2, 0.0175, MOLD, 3.0)):
            self.b()
            jan = Rectangle(width=2 * a_ * e_, height=ALT[a_]).set_stroke(cor, w_).move_to(P3(ox, oy - 0.1 + ALT[a_] / 2))
            lig = pct([ox + a_ * e_, CXP[i]], [oy - 0.1, -0.6], GEO, 1.6, 0.7, passo=0.06)     # M7: tracejado da janela ao painel
            lig._livre = True
            self.play(Create(jan), run_time=0.6)             # a janela nasce sobre a curva
            self.play(*E(lig), run_time=0.5)
            abre(i, jan)
        print("[zoom] B2-3 meia-larguras 0,28 / 0,07 / 0,0175 m → fatores exatos ×1, ×4, ×16 (escala vertical pela altura máxima do trecho)")
        self.b()
        s_ = selo_em()
        self.play(*E(s_, ritmo=0.5), run_time=0.8)
        print(f"[ponte] selo B2-3 {self.t:.2f}")
        self.b()
        k1 = linha([("@DE PERTO: PARÁBOLA", WH), (AR, WH), ("@QUASE TUDO VIBRA IGUAL", WH)], size=29, tsize=18.2)
        k1.move_to(P3(4.05, -1.55))
        self.esc(k1)
        self.b()
        k2 = linha([("@PEQUENO:", WH), ("|", WH), ("x-x_0", X), (r"|\ll 3", WH), ("U''", UPOT), ("/|", WH), ("U" + 3 * chr(39), UPOT), ("|", WH)])
        poe_em(k2, 4.05, -2.5, "center")
        self.esc(k2)
        self.marca("10_B2-3_de_perto")
        # ── B2-4 · a conta no arame ──────────────────────────────────────────────────────────────────────
        self.an("B2-4")
        ox, oy, dyU = -4.0, -2.3, 1.45
        xa = np.linspace(-0.30, 0.26, 51)
        al_w = ValueTracker(1.0)
        ma = Mov(self, "arame", 0.05, nome="B2-4 arame", tmax=70)
        mc = Mov(self, "calha", math.asin(0.10), nome="B2-4 calha", tmax=60, ligado=False)
        fase = {"calha": False}

        def pos():
            if fase["calha"]:
                a = mc()
                return ox + 5 * math.sin(a), oy + 5 - 5 * math.cos(a), a
            x = ma()
            return ox + 10 * x, oy + 10 * hb(x) + 0.02, math.atan(hp(x))
        ap = Ap(self, lambda: [{"t": "tubo", "pts": [[r4(ox + x * 10), r4(oy + hb(x) * 10)] for x in xa], "r": 0.035, "mat": "aco", "alpha": al_w.get_value()},
                               {"t": "conta", "x": pos()[0], "y": pos()[1], "r": 0.18, "ang": pos()[2]}])
        ar = aro(lambda: pos()[:2], 0.2, ap)
        self.troca("A CONTA NO ARAME", extra=(ap.ver(), *E(ar)), rt=0.6)
        hh = hb(0.26) * 10
        ch = chave_v(ox + 2.82, oy, oy + hh, GEO, lado=1)
        rh = rot([("h(x)", GEO)], ox + 3.38, oy + hh / 2 - 0.08, 28.8)
        linb = tracejado((ox, oy), (ox + 2.66, oy), GEO, 1.4, 0.6)
        self.gat("dobrado no formato do fundo da tigela")
        self.play(Create(ch), Create(linb), run_time=0.8)
        self.rotulos(rh)
        self.b()
        cu = pc(ox + xa * 10, oy + hb(xa) * 10 + dyU, UPOT, 4.2)
        ru = rot([("U", UPOT), ("=", WH), PM, PG, ("h", GEO)], -7.0, oy + hb(-0.30) * 10 + dyU + 0.45, 28.8, "left")
        pU = lambda: (pos()[0], oy + dyU + 10 * hb((pos()[0] - ox) / 10))
        dU_ = segue_f(Dot(radius=0.1, color=UPOT), pU)
        lU = pct([0, 0], [0, 1], UPOT, 1.8, 0.9, passo=0.05)

        def _lU(m):
            a, b = pos()[1] + 0.28, pU()[1] - 0.12
            m.become(pct([pos()[0]] * 2, [a, b], UPOT, 1.8, 0.9, passo=0.05))
        _lU(lU)
        l1p = [("U", UPOT), ("=", WH), PM, PG, ("h(x)", GEO)]
        l1 = col(0, l1p)
        self.escreve(l1, voos=[(rh, ii(l1p, 4))], extra=(Create(cu), caneta(pend_txt(ru), ritmo=0.6)), nota="h(x)")
        self.play(*E(dU_, lU), run_time=0.5)
        self.add(lU)
        lU.add_updater(_lU)
        self.b()
        l2 = col(1, [("K", KC), (r"=\tfrac{1}{2}", WH), PM, ("(1+", WH), ("h'^2", GEO), (")", WH), (r"\dot{x}^2", VEL)])
        self.esc(l2)
        self.b()
        l2b = Fm([(r"\approx\tfrac{1}{2}", WH), PM, (r"\dot{x}^2", VEL)])
        poe(l2b, LIN[1], l2.get_right()[0] + 0.1)
        self.esc(l2b, rmin=0.25)
        self.b()
        l3 = col(2, [("U''", UPOT), ("=", WH), PM, PG, ("h''(x_0)", GEO)])
        self.esc(l3, rmin=0.25)
        self.degrau("B2-4.3", "U'' = m g h''(x0)")
        self.b()
        l4p = [(r"\omega^2", VEL), ("=", WH), PM, PG, ("h''(x_0)", GEO), ("/", WH), PM]
        l4 = col(3, l4p)
        self.escreve(l4, voos=[(VGroup(*l3[0][3:]), [i for k in (2, 3, 4) for i in ii(l4p, k)])], nota="mgh''")
        r_ = [risco(l4, ii(l4p, 2)), risco(l4, ii(l4p, 6))]
        self.play(*[Create(r) for r in r_], run_time=0.6)
        l4bp = [("=", WH), PG, ("h''(x_0)", GEO)]
        l4b = poe(Fm(l4bp), LIN[3], l4.get_right()[0] + 0.12)
        a_ = ii(l4p, 3) + ii(l4p, 4)
        b_ = ii(l4bp, 1) + ii(l4bp, 2)
        self.gm("B2-4.4 m cancela", l4, l4b, [(ii(l4p, 1), [0])] + [([i], [j]) for i, j in zip(a_, b_)], copia=True, rt=1.2)
        self.add(l4)
        self.degrau("B2-4.4", "ω² = m g h''(x0)/m = g h''(x0) (m cancela por glyph map)")
        self.ate_quando(ma, 0.05, self.tb(5) - 1.2)
        # a calha redonda entra; a conta passa a correr nela (solta do extremo, sem salto)
        mc.solta()
        fase["calha"] = True
        ang = np.linspace(-math.radians(33), math.radians(27), 100)
        arc = pct(ox + 5 * np.sin(ang), oy + 5 - 5 * np.cos(ang), GEO, 2.2, 0.7)
        self.play(*E(arc), al_w.animate.set_value(0.3), run_time=0.8)
        self.b()
        self.esc(col(4, [("@CALHA DE RAIO R:", WH), ("h''(0)=1/R", GEO), (AR, WH), (r"\omega^2", VEL), ("=", WH), PG, ("/", WH), ("R", GEO)]))
        self.degrau("B2-4.5", "h''(0) = 1/R ⇒ ω² = g/R")
        self.b()
        fio = pct([ox, ox], [oy + 5, oy], GEO, 1.9, 0.75)
        fio0 = fio.copy()

        def _fio(m_):
            m_.become(fio0.copy().rotate(mc(), about_point=P3(ox, oy + 5)))
        gh = DashedVMobject(Circle(radius=0.26).set_stroke(MAS, 2.0, 0.8), num_dashes=16)
        segue_f(gh, lambda: pos()[:2])
        rp = tx("PÊNDULO DE COMPRIMENTO R", ox + 0.6, oy + 5.05, 18, ha="left")
        _fio(fio)
        self.play(*E(fio, gh), caneta(pend_txt(rp), ritmo=0.5), run_time=0.9)
        self.add(fio)
        fio.add_updater(_fio)
        self.b()
        l6 = col(5, [("R", GEO), (r"=0{,}50\,\mathrm{m}:\ ", WH), ("T", VEL), (r"=2\pi", WH), RZ([("0{,}50", WH), ("/", WH), ("9{,}8", WH)]), (r"=1{,}42\,\mathrm{s}", WH)])
        self.esc(l6)
        self.degrau("B2-4.6", "T = 2π√(0,50/9,8) = 1,42 s")
        self.b()
        self.play(al_w.animate.set_value(1.0), run_time=1.0)
        self.ate_quando(mc, math.radians(5.7), self.alvo / FPS - 0.4)
        self.marca("11_B2-4_conta_arame")
        # ── B2-5 · a tigela de verdade (Three.js) ────────────────────────────────────────────────────────
        self.an("B2-5")
        st = {"t0": None, "eix": False, "tl": None, "fim": None}
        t_ini = self.tc()
        t_par = self.tb(1)
        c_ = lambda: suave((self.tc() - t_ini) / (t_par - 0.1 - t_ini))

        def gelo():
            if st["tl"] is None:
                return 0.0, 0.0
            tt = self.tc() - st["tl"]
            if tt < 0.8:                                # puxado até o ponto de partida, na diagonal
                k = suave(tt / 0.8)
                return liss(0)[0] * k, liss(0)[1] * k
            tt -= 0.8
            return liss(tt if st["fim"] is None else min(tt, st["fim"]))

        def traco():
            if st["tl"] is None:
                return None
            tt = min(self.tc() - st["tl"] - 0.8, 2 * TX)
            if tt <= 0.05:
                return None
            n = max(3, int(tt / (2 * TX) * 300))
            return [[r4(v, 5) for v in liss(tt * k / n)] for k in range(n + 1)]
        tig = Ap(self, lambda: [o_tigela(gelo(), c_(), EIX if st["eix"] else None, traco(), eg=0.05 - 0.01 * c_())])
        self.troca("A TIGELA DE VERDADE", extra=(tig.ver(), self.semret_op.animate.set_value(1.0)), rt=0.8)
        X5 = 1.6
        self.b()
        st["eix"] = True
        self.esc(col(0, [("@DUAS CURVATURAS:", WH), ("1/R_x", GEO), ("@E", WH), ("1/R_y", GEO)], X5))
        self.b()
        print(f"[tigela] câmera parada de cima em t = {self.t:.3f} s (c = {c_():.4f}) no 2º gatilho do B2-5")
        ex, ey = (-2.15, 0.9), (-4.0, 2.68)
        lx, ly = rot([("x", X1)], ex[0] + 0.3, ex[1], 28.8, "left"), rot([("y", X2)], ey[0] - 0.15, ey[1], 28.8)
        self.esc(col(1, [(r"\omega_x^2", VEL), ("=", WH), PG, ("/", WH), ("R_x", GEO), (r"\qquad", WH), (r"\omega_y^2", VEL), ("=", WH), PG, ("/", WH), ("R_y", GEO)], X5),
                 extra=(caneta(pend_txt(lx)), caneta(pend_txt(ly))), rmin=0.45)
        self.b()
        self.esc(col(2, [("R_x", GEO), (r"=0{,}50\,\mathrm{m}:\ ", WH), (r"1{,}42\,\mathrm{s}", VEL), (r"\ \ ", WH), ("R_y", GEO), (r"=0{,}22\,\mathrm{m}:\ ", WH), (r"0{,}95\,\mathrm{s}", VEL)], X5))
        # lupa 2D do fundo (alvo v2): caixa 5,8 × 1,96 em (−4,15; −2,6), 17 u/m
        LX, LY, SC = -4.15, -2.6, 17.0
        cx_ = Rectangle(width=5.8, height=1.96).set_stroke(GEO, 2.2).set_fill(CARD, 1).move_to(P3(LX, LY)).set_z_index(-1)
        ex_ = VGroup(seg((LX - 2.8, LY), (LX + 2.8, LY), X1, 2.2), seg((LX, LY - 0.92), (LX, LY + 0.92), X2, 2.2))
        rl = [rot([("x", X1)], LX + 2.55, LY + 0.14, 26.4), rot([("y", X2)], LX + 0.26, LY + 0.38, 26.4)]
        fd = [tx("O FUNDO", LX + 3.05, LY + 0.15, 18, DIM, ha="left"), tx("DE PERTO", LX + 3.05, LY - 0.25, 18, DIM, ha="left")]
        lig = VGroup(pct([-4.45, LX - 2.9], [0.8, LY + 0.98], GEO, 1.6, 0.7), pct([-3.55, LX + 2.9], [0.8, LY + 0.98], GEO, 1.6, 0.7))
        self.gat("um segundo e quatro e menos de um segundo")
        self.play(DrawBorderThenFill(cx_), *[a for g_ in lig for a in E(g_)], run_time=0.8)
        self.play(*E(ex_, *rl, *fd), run_time=0.8)
        self.gat("a razão é três para dois")
        st["tl"] = self.tc()
        print(f"[tigela] Lissajous: T_x = {TX:.4f} s, T_y = {TY:.4f} s, razão {TX / TY:.4f}; fecha em {2 * TX:.4f} s; início t = {self.tc() + 0.8:.3f}")
        trl = VMobject().set_stroke(X, 3.6)
        trl.joint_type = LineJointType.ROUND

        def _trl(m):                 # o mesmo traço, ao mesmo tempo, na lupa (y da tigela aponta para a câmera: para baixo na vista de cima)
            tt = min(self.tc() - st["tl"] - 0.8, 2 * TX)
            n_ = max(2, int(400 * max(0.005, tt) / (2 * TX)))
            m.set_points_as_corners([P3(LX + liss(max(0.005, tt) * k / n_)[0] * SC, LY - liss(max(0.005, tt) * k / n_)[1] * SC) for k in range(n_ + 1)])
            m.set_stroke(X, 3.6, 1 if tt > 0.02 else 0)
        trl.add_updater(_trl)
        _trl(trl)
        pl = segue_f(Dot(radius=0.1, color=WH), lambda: (LX + gelo()[0] * SC, LY - gelo()[1] * SC))
        self.add(trl)
        self.play(*E(pl), run_time=0.2)
        self.b()
        self.esc(col(3, [("@RAZÃO 3 : 2", WH), (AR, WH), ("@LISSAJOUS", WH)], X5), rmax=0.8)
        # para no fundo: em τ = 3T_x/4 (mod 2T_x) a figura passa por (0, 0)
        n = math.floor((self.alvo / FPS - 0.6 - st["tl"] - 0.8 - 0.75 * TX) / (2 * TX))
        st["fim"] = 0.75 * TX + 2 * TX * n
        self.ate_t(st["tl"] + 0.8 + st["fim"] + 0.1)
        print(f"[tigela] gelo parado no fundo: x = {gelo()[0]:.6f} m, y = {gelo()[1]:.6f} m em t = {self.t:.3f}")
        self.marca("12_B2-5_tigela_cima")
        self.encerra(rt=0.4)
