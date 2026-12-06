r"""yt_0077 · PE11 = E11-1 atalho · E11-2 mola com massa · E11-3 calha · E11-4 HCl (alvos 23–26)."""
from k77x import *  # noqa: F401,F403

G = math.radians


class PE11(Exe):
    ANTES = "EXERCÍCIO 10 · PÊNDULOS"

    def corpo(self):
        tit = "EXERCÍCIO 11 · PEQUENAS OSCILAÇÕES"
        # ── E11-1 ────────────────────────────────────────────────────────────────────────────────────────
        c = Cic(self, 2.4, on=False)
        u = lambda: math.cos(c.fase())
        FL = 0.5                                            # chão dos três aparatos (alvo v3 23)
        xb = lambda: -5.3 + 0.35 * u()
        pq = lambda x0, y0, r, g: (x0 + r * math.sin(G(g * u())), y0 - r * math.cos(G(g * u())))
        bq = lambda: pq(-1.0, FL + 1.7, 1.55, 12)
        ap = Ap(self, lambda: [bl(-7.07, FL + 0.8, 0.14, 1.6, 0.8), bl(-6.0, FL - 0.03, 2.3, 0.06, 0.8), hel([-7.0, FL + 0.3], [xb() - 0.3, FL + 0.3], 0.13, 3),
                               bl(xb(), FL + 0.3, 0.6, 0.6, 0.5, mat="placa"),
                               o_suporte(-3.5, 3.0), {"t": "pendulo", "x": -3.5, "y": 3.0, "L": 2.0, "th": r4(14 * u(), 3), "r": 0.15, "mat": "bola", "alpha": 1, "sup": False, "fio": 0.02},
                               {"t": "calha", "cx": -1.0, "cy": FL + 1.7, "R": 1.7, "a0": -40, "a1": 40, "e": 0.1, "d": 0.6}, esf(*bq(), 0.15)])
        bd = segue_f(Bd(0, 0, 0.62, 0.62), lambda: (xb(), FL + 0.3))
        ar = segue_f(Ci(0, 0, 0.17, MAS, 1.4, 1.0), lambda: pq(-3.5, 3.0, 2.0, 14))
        vt = Tr(-3.5, 3.0, -3.5, 0.65, op=0.5).set_z_index(-1)
        lq = [M(x, -0.45, f"q=«X|{q}»", 19, "center") for x, q in ((-6.0, "x"), (-3.5, r"\theta"), (-1.0, r"\theta"))]
        self.ancora("E11-1", "23", tit, novos=(bd, ar, vt, *lq), aps=(ap,))
        c.segue(0.0)
        self.bt(0)
        self.bt(1, gm=0)
        self.bt(2, gm=1)
        self.bt(3)
        self.bt(4)
        self.ate_t(self.tb() - 2.6)
        self.ate_fase(c, 0.0)
        tb = segue_f(Bd(0, 0, 0.64, 0.64, TURQ, 2.4), lambda: (xb(), FL + 0.3))
        fm = M(-6.0, -1.2, r"\frac{1}{2}«M|m»«V|\dot{x}»^2+\frac{1}{2}«K|k»«X|x»^2", 18, "center")
        self.bt(5, FadeIn(tb), cr(fm))
        self.marca("23_E11-1_atalho")
        # ── E11-2 (tela: T = 3,0 s; físico 0,329 s, 9,1 × mais lento) ─────────────────────────────────────
        P, PAR, XE = -1.0, -6.8, -2.4
        c2 = Cic(self, 3.0, on=False)
        xl = lambda: XE + 0.5 * math.sin(c2.fase())
        vv = lambda: math.cos(c2.fase())
        ap2 = Ap(self, lambda: [bl(PAR - 0.09, P + 0.65, 0.18, 1.3), bl((PAR - 0.5) / 2, P - 0.05, -0.5 - PAR, 0.1), hel([PAR, P + 0.35], [xl(), P + 0.35], 0.2, 10, fio=0.032),
                                bl(xl() + 0.35, P + 0.35, 0.7, 0.7, 0.63, mat="placa")])
        bd2 = segue_f(Bd(0, 0, 0.72, 0.72), lambda: (xl() + 0.35, P + 0.35))
        lm2 = preso(M(XE + 0.35, P + 0.23, "«M|m»", 20, "center"), lambda: (xl(), 0))
        lk2 = M(-5.4, P + 0.82, "«K|k»,«M|M»", 18, "center")
        card2 = Cartao("24")
        self.ancora("E11-2", "24", novos=(bd2, lm2, lk2, card2), aps=(ap2,))
        YV = P + 1.45
        self.registra("E11-2", lambda: (xl() - PAR, vv(), *[0.8 * vv() * i / 5 for i in range(1, 6)]))
        c2.segue(0.0)
        lv = M(0, 0, "«V|v»", 18)

        def ramp():
            g = VGroup()
            LL = xl() - PAR
            for i in range(1, 6):
                ln = 0.8 * vv() * i / 5
                if abs(ln) > 0.02:
                    g.add(S(PAR + LL * i / 5, YV, ln, 0, VEL, 2.0, 0.2))
            if abs(vv()) > 0.2:
                g.add(lv.copy().move_to(P3(xl() + 0.8 * vv() + 0.2 * np.sign(vv()), YV)))
            return g
        rp = Din(ramp)
        leg = VGroup(T(PAR + 0.1, YV + 0.62, "VELOCIDADE DE CADA PEDAÇO: CRESCE EM LINHA RETA", DIM, 10, minimo=14), T(PAR + 0.1, YV + 0.37, "ATÉ A DO BLOCO", DIM, 10, minimo=14))
        self.bt(0, *self.mostra(rp), cr(leg[0], 0.3), cr(leg[1], 0.3))
        self.ate_fase(c2, 0.0)
        xd = lambda: PAR + (xl() - PAR) * 2.6 / 4.4
        dm = VGroup(Bd(xd(), P + 0.35, 0.3, 0.52, MAS, 1.2), M(xd(), P + 0.7, "«M|dm»", 16, "center"))
        dm = preso(dm, lambda: (xd(), P + 0.35))
        chl = Din(lambda: Ch(PAR, xd(), P - 0.3, GEO, None, False))
        chL = Din(lambda: Ch(PAR, xl(), P - 0.9, GEO, None, False))
        ll_, lL_ = preso(M((PAR + xd()) / 2 + 0.25, P - 0.62, "«G|l»", 17, "center"), lambda: (xd() / 2, 0)), preso(M((PAR + XE) / 2 + 0.28, P - 1.28, "«G|L»", 17, "center"), lambda: (xl() / 2, 0))
        self.bt(1, *self.mostra(dm, chl, chL, ll_, lL_))
        self.bt(2)
        self.bt(3, gm=2)
        self.bt(4)
        self.b()
        c2.segue(0.0)
        self.lin(5, voa=[(trecho(card2.ls[0], "160"), "160"), (trecho(card2.ls[0], "0{,}40"), "0{,}40")])
        self.bt(6)
        self.bt(7)
        self.ate_t(self.alvo / FPS - 4.4)
        self.ate_fase(c2, 0.0)
        self.marca("24_E11-2_mola_com_massa")
        # ── E11-3 · a calha (tela: T rolando = 2,84 s, deslizando 2,40 s) ─────────────────────────────────
        CX_, CY_, RC, rb = -4.0, 2.5, 3.0, 0.35
        thr, Pr = rk_periodo(lambda a: -(5 / 7) * 9.8 * math.sin(a), G(16), None)
        ths, Ps = rk_periodo(lambda a: -9.8 * math.sin(a), G(16), None)
        TS = 2.4
        TR = TS * Pr / Ps
        print(f"[periodos] rola {Pr:.5f} desliza {Ps:.5f} razão {Pr / Ps:.5f}; tela {TR:.4f} / {TS:.4f}")
        c3 = Cic(self, TR, on=False)
        F12 = next(PI2 * k / 20000 for k in range(10001, 20000) if thr(PI2 * k / 20000) >= G(12))     # passa por 12° indo para a direita
        c3.pausa(F12)
        t3 = lambda: thr(c3.fase())
        b3 = lambda: (CX_ + (RC - rb) * math.sin(t3()), CY_ - (RC - rb) * math.cos(t3()))
        fx = lambda: 50 - math.degrees((RC - rb) / rb * (t3() - G(12)))
        pe = ValueTracker(1.0)
        ap3 = Ap(self, lambda: [{"t": "calha", "cx": CX_, "cy": CY_, "R": RC, "a0": -38, "a1": 38, "e": 0.16, "d": 0.9}, esf(*b3(), rb, faixa=fx())])
        ar3 = segue_f(Ci(0, 0, rb + 0.02, MAS, 1.3, 1.0), b3)
        vt3 = VGroup(Tr(CX_, CY_, CX_, CY_ - RC, GEO, op=0.5), Pt(CX_, CY_, GEO, 0.04))
        rad = Din(lambda: Tr(CX_, CY_, *b3(), WH, 1.2, 0.8))
        arco_c = DashedVMobject(Ar(CX_, CY_, RC - rb, -125, -55, GEO, 1.0, 0.6), num_dashes=40).set_stroke(GEO, 1.3, 0.6)
        ath = Din(lambda: Ar(CX_, CY_, 0.8, -90, -90 + math.degrees(t3()), ANG, 2.0))
        lth = M(CX_ + 0.45, CY_ - 0.95, r"«P|\theta»", 18, "center")
        lR = M(CX_ + 0.75, CY_ - 1.6, "«G|R-r»", 17)
        self.ancora("E11-3", "25", novos=(ar3, vt3, arco_c, Cartao("25")), aps=(ap3, rad, ath))
        self.registra("E11-3", lambda: (t3(), fx()))
        c3.segue(F12)
        self.ate_t(self.tb(0) - 2.2)
        c3.T = TR
        self.ate_fase(c3, F12)
        dv = lambda: (math.cos(t3()), math.sin(t3()))
        sv = S(b3()[0], b3()[1], 0.85 * dv()[0], 0.85 * dv()[1], VEL, 2.4, 0.28)
        lv3 = M(b3()[0] + 1.1, b3()[1] + 0.45, "«V|v»", 19)
        self.bt(0, NasceS(sv), cr(lv3), cr(lR), cr(lth))
        om = VGroup(Ar(*b3(), 0.575, 230, 110, VEL, 2.0), S(b3()[0] - 0.36, b3()[1] + 0.45, 0.16, 0.09, VEL, 2.0, 0.3))
        lom = M(b3()[0] - 0.75, b3()[1] + 0.3, r"«V|\Omega»", 18, "right")
        self.bt(1, Create(om[0]), FadeIn(om[1]), cr(lom), voa=[])
        self.bt(2)
        self.bt(3)
        self.bt(4, voa=[])
        self.bt(5, gm=4)
        # as duas calhas juntas, com o contador de idas e voltas
        cxs, cys, rs = -6.35, 2.75, 1.3
        s0 = [0.0]
        tS = lambda: ths(c4.fase())
        c4 = Cic(self, TS, on=False)
        ap4 = Ap(self, lambda: [{"t": "calha", "cx": cxs, "cy": cys, "R": rs, "a0": -38, "a1": 38, "e": 0.1, "d": 0.6},
                                bl(cxs + (rs - 0.11) * math.sin(tS()), cys - (rs - 0.11) * math.cos(tS()), 0.22, 0.22, 0.22, mat="aco", rz=r4(math.degrees(tS()), 3))])
        nums = [T(0, 0, str(k), WH, 19) for k in range(20)]
        rotS, rotR = T(cxs, 1.0, "DESLIZA", GEO, 13, "center"), T(cxs, 0.3, "ROLA", GEO, 13, "center")
        lig = [0.0]
        conta = Din(lambda: VGroup(nums[min(19, int((self.tc() - lig[0]) / TS))].copy().move_to(P3(cxs + 0.72, 1.0)),
                                   nums[min(19, int((self.tc() - lig[0]) / TR))].copy().move_to(P3(cxs + 0.72, 0.3))))
        self.ate_t(self.tb() - 1.2)
        self.play(*[FadeOut(m) for m in (sv, lv3, om, lom, lth)], run_time=0.4)
        c3.pausa(F12)
        self.b()
        # largada comum de 16°: a bolinha recomeça do extremo
        c3.segue(F12)
        self.lin(6, *self.mostra(ap4, rotS, rotR))
        self.ate_fase(c3, 0.0)
        c3.segue(0.0)
        c4.segue(0.0)
        lig[0] = self.tc()
        self.add(conta)
        self.play(conta.ver(), run_time=0.3)
        self.bt(7)
        self.ate_t(self.alvo / FPS - 4.6)
        self.ate_fase(c3, F12)
        self.play(*[FadeIn(m) for m in (sv, lv3, om, lom, lth)], ap4.some(), conta.some(), FadeOut(rotS), FadeOut(rotR), run_time=0.5)
        self.marca("25_E11-3_calha")
        # ── E11-4 · HCl ──────────────────────────────────────────────────────────────────────────────────
        c5 = Cic(self, 1.0, f0=PI2 * 0.25, on=True)
        v = lambda: 0.08 * math.cos(c5.fase())
        xC, xH = (lambda: -5.2 - v() / 35), (lambda: -3.2 + v())
        ap5 = Ap(self, lambda: [esf(xC(), 2.2, 0.55, "cl"), esf(xH(), 2.2, 0.22, "branco"), hel([xC() + 0.54, 2.2], [xH() - 0.22, 2.2], 0.08, 7, fio=0.014)])
        a5 = [segue_f(Ci(0, 0, r, MAS, 1.3, 1.0), lambda f=f: (f(), 2.2)) for f, r in ((xC, 0.57), (xH, 0.24))]
        l5 = [M(-5.2, 1.28, r"\mathrm{Cl}^-", 17, "center"), M(-3.2, 1.6, r"\mathrm{H}^+", 17, "center"), M(-4.05, 2.45, "«K|k»", 18, "center")]
        OX, OY = -6.6, -1.7
        ex = Eixo2(OX, OY, 0, 5.6, 0, 2.2, "«G|r»", "«U|U»")
        K9, r0 = 9e9 * 1.6e-19 ** 2, 1.28e-10
        B = K9 * r0 ** 9 / 10
        U0 = -K9 / r0 + B / r0 ** 10
        rr = np.linspace(1.02e-10, 2.7e-10, 400)
        ys = (-K9 / rr + B / rr ** 10 - U0) / abs(U0) * 4
        m_ = ys < 2.1
        cur = pc(OX + rr[m_] * 2e10, OY + ys[m_], UPOT, 3.9)
        self.ancora("E11-4", "26", novos=(*a5, *l5, ex, Cartao("26")), aps=(ap5,), extra=(Create(cur),))
        self.registra("E11-4", lambda: (xC() + 5.2, xH() + 3.2))
        mk = VGroup(seg((OX + 2.56, OY), (OX + 2.56, OY - 0.08), GEO, 2.1), M(OX + 2.56, OY - 0.45, "«G|r_0»", 16, "center"))
        self.bt(0, FadeIn(mk))
        self.bt(1, gm=0)
        self.bt(2)
        kk = 9 * K9 / r0 ** 3
        rp_ = np.linspace(r0 - 0.2e-10, r0 + 0.2e-10, 100)
        par = pct(OX + rp_ * 2e10, OY + 0.5 * kk * (rp_ - r0) ** 2 / abs(U0) * 4, WH, 1.9, 1.0, 0.05)
        self.bt(3, Create(par), gm=2)
        self.bt(4)
        self.bt(5)
        self.bt(6)
        self.bt(7)
        self.ate_fase(c5, PI2 * 0.25)
        self.marca("26_E11-4_HCl")
        c5.segue()
        self.encerra(rt=0.2)
