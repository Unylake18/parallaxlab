r"""yt_0077 · PE10 = E10-1 sino · E10-2 pêndulo com mola · E10-3 régua · E10-4 arame em V (alvos 19–22).
Pêndulos pela equação completa (RK4), período de tela = real × 1,5 (sino 2,82 s; mola 2,12 s; régua ≈ 2,3 s; V 1,87 s)."""
from k77x import *  # noqa: F401,F403

G = math.radians


class PE10(Exe):
    ANTES = "EXERCÍCIO 9 · AS DUAS PARTÍCULAS"

    def corpo(self):
        tit = "EXERCÍCIO 10 · PÊNDULOS"
        # ── E10-1 · sino (1 u = 0,30 m) ──────────────────────────────────────────────────────────────────
        PX_, PY_ = -4.0, 2.5
        th1, P1 = rk_periodo(lambda a: -9.8 / 0.882 * math.sin(a), G(10), None)
        c = Cic(self, 2.8, on=False)
        th = lambda: th1(c.fase())
        ap = Ap(self, lambda: [bl(PX_, PY_ + 0.3, 3.6, 0.3, 0.6, mat="madeira"),
                               {"t": "sino", "x": PX_, "y": PY_, "h": 2.7, "th": r4(math.degrees(th()), 3), "badalo": 2.94, "rb": 0.22, "corte": True, "haste_alpha": 0.6}])
        pt = lambda r, a: (PX_ + r * math.sin(a), PY_ - r * math.cos(a))
        aro_ = segue_f(Ci(0, 0, 0.24, MAS, 1.4, 1.0), lambda: pt(2.94, th()))
        cm = segue_f(Mais(0, 0), lambda: pt(2.0, th()))
        lcm = preso(T(pt(2.0, th())[0] + 0.35, pt(2.0, th())[1], "CM", WH, 11), lambda: pt(2.0, th()))
        ver = Tr(PX_, PY_, PX_, PY_ - 3.4, op=0.45)
        arc = Din(lambda: Ar(PX_, PY_, 0.7, -90, -90 + math.degrees(th()), ANG, 1.8))

        def cota(dd, off):
            def f():
                a = th()
                n = (-math.cos(a), -math.sin(a))
                x0, y0 = PX_ + off * n[0], PY_ + off * n[1]
                x1, y1 = x0 + dd * math.sin(a), y0 - dd * math.cos(a)
                t_ = lambda x, y: seg((x - 0.1 * n[0], y - 0.1 * n[1]), (x + 0.1 * n[0], y + 0.1 * n[1]), GEO, 2.1)
                return VGroup(seg((x0, y0), (x1, y1), GEO, 2.1), t_(x0, y0), t_(x1, y1))
            return f
        meio = lambda dd, off: lambda: (PX_ - off * math.cos(th()) + dd / 2 * math.sin(th()), PY_ - off * math.sin(th()) - dd / 2 * math.cos(th()))
        cd, ld = Cv(PX_ - 1.7, PY_ - 2.0, PY_, GEO), M(PX_ - 1.7 - 0.45, PY_ - 1.0 - 0.1, "«G|d»", 19, "center")     # chaves verticais (projeção), fora do sino
        cL, lL = Cv(PX_ - 2.4, PY_ - 2.94, PY_, GEO), M(PX_ - 2.4 - 0.45, PY_ - 1.47 - 0.1, "«G|L»", 19, "center")
        card = Cartao("19")
        self.ancora("E10-1", "19", tit, novos=(ver, aro_, cm, lcm, card), aps=(ap,))
        self.registra("E10-1", lambda: (th(), th()))
        D = card.ls
        c.segue(0.0)
        self.add(arc)
        self.bt(0, *self.mostra(cd, ld), arc.ver())
        self.bt(1, *self.mostra(cL, lL))
        self.bt(2)
        self.ate_t(self.tb() - 3.0)
        self.ate_fase(c, 0.0)
        self.bt(3, gm=2)
        self.b()
        c.segue()
        self.lin(4)
        self.bt(5)
        self.bt(6)
        self.ate_t(self.alvo / FPS - 4.0)
        self.ate_fase(c, 0.0)
        self.marca("19_E10-1_sino")
        # ── E10-2 · pêndulo com mola no meio (1 u = 25 cm) ────────────────────────────────────────────────
        VX, VY = -4.6, 2.6
        th2, P2 = rk_periodo(lambda a: -9.8 * math.sin(a) - 10 * math.sin(a) * math.cos(a), G(10), None)
        c2 = Cic(self, 2.1333333, on=False)
        am = ValueTracker(0.0)
        t2 = lambda: am.get_value() * th2(c2.fase())
        p2 = lambda r: (VX + r * math.sin(t2()), VY - r * math.cos(t2()))
        ap2 = Ap(self, lambda: [o_suporte(VX, VY), {"t": "pendulo", "x": VX, "y": VY, "L": 4.0, "th": r4(math.degrees(t2()), 3), "r": 0.24, "mat": "bola", "alpha": 1, "sup": False, "fio": 0.02},
                                bl(-1.1, VY - 2.0 * math.cos(G(10)), 0.18, 1.4), hel([p2(2)[0] + 0.03, p2(2)[1]], [-1.19, VY - 2.0 * math.cos(G(10))], 0.13)])
        ar2 = segue_f(Ci(0, 0, 0.26, MAS, 1.4, 1.0), lambda: p2(4.0))
        pin = segue_f(Pt(0, 0, GEO, 0.05), lambda: p2(2.0))
        ve2 = Tr(VX, VY, VX, VY - 4.45, op=0.6).set_z_index(-1)
        lk = M(-2.0, VY - 1.97 + 0.32, "«K|k»", 20, "center")
        self.ancora("E10-2", "20", novos=(ve2, ar2, pin, lk, Cartao("20")), aps=(ap2,))
        self.registra("E10-2", lambda: (t2(),))
        arc2 = Din(lambda: Ar(VX, VY, 1.0, -90, -90 + math.degrees(t2()), ANG, 2.0))
        lth = M(VX + 0.42, VY - 1.25, r"«P|\theta»", 20, "center")
        mg = M(0, 0, "«M|m»«A|g»", 16)
        sP = Din(lambda: VGroup(S(p2(4)[0], p2(4)[1] - 0.26, 0, -0.6, FC, 2.4, 0.26), mg.copy().move_to(P3(p2(4)[0] + 0.42, p2(4)[1] - 0.7))))
        self.bt(0, *self.mostra(arc2, sP), am.animate(run_time=1.4).set_value(1.0), cr(lth, atraso=1.0))
        a = G(10)
        mx, my, by = VX + 2 * math.sin(a), VY - 2 * math.cos(a), VY - 4 * math.cos(a)
        chs = VGroup(Ch(VX, mx, my - 0.35, X, None, False), M(VX + 0.95, my - 0.82, r"«X|(l/2)\theta»", 16), Cv(VX - 0.45, my, VY, GEO, "«G|l/2»", 16), Cv(VX - 1.15, by, VY, GEO, "«G|l»", 18))
        self.bt(1, FadeIn(chs))
        self.bt(2, voa=[(trecho(self.C[1].corpo, r"(l/2)\theta"), r"\theta")])
        self.bt(3, gm=2)
        self.bt(4, gm=3)
        self.bt(5)
        self.b()
        c2.segue(0.0)
        self.lin(6, FadeOut(chs), FadeOut(lth), sP.some())
        self.bt(7)
        self.ate_t(self.alvo / FPS - 4.5)
        self.ate_fase(c2, 0.0)
        self.play(FadeIn(chs), FadeIn(lth), sP.ver(), run_time=0.5)
        self.marca("20_E10-2_mola_no_meio")
        # ── E10-3 · a régua ──────────────────────────────────────────────────────────────────────────────
        LR = 2.6
        RX_, RY_ = -4.5, 2.5
        s = ValueTracker(0.45)
        th3, P3_ = rk_periodo(lambda a: -9.8 * math.sin(a), G(12), None)
        c3 = Cic(self, 2.4, on=False)
        t3 = lambda: th3(c3.fase())
        sU = lambda: s.get_value() * LR
        ap3 = Ap(self, lambda: [o_suporte(RX_, RY_, 0.8),
                                {"t": "regua", "x": r4(RX_ - (LR / 2 - sU()) * math.sin(t3())), "y": r4(RY_ + (LR / 2 - sU()) * math.cos(t3())), "th": r4(math.degrees(t3()), 3),
                                 "L": LR, "w": 0.22, "furos": [r4(LR / 2 - sU())]}])
        q3 = lambda: (RX_ + sU() * math.sin(t3()), RY_ - sU() * math.cos(t3()))
        cm3 = segue_f(Ci(0, 0, 0.09, "#081A22", 1.6, 1.0), q3)
        cm3 = segue_f(VGroup(Dot(P3(0, 0), radius=0.09, color="#081A22"), Ci(0, 0, 0.09, WH, 1.3, 1.0)), q3)
        lc3 = preso(T(q3()[0] + 0.35, q3()[1], "CM", WH, 11), q3)
        ls3 = preso(M(RX_ + 0.35, RY_ - 0.45, "«G|s»", 18), lambda: (RX_ + 0.5 * (q3()[0] - RX_), (RY_ + q3()[1]) / 2))
        ll3 = Cv(RX_ + 0.98, RY_ - 2.0, RY_ + 0.54, GEO, "«G|l»", 19, lado=1)
        OX, OY, SX = -6.8, -2.3, 10.0
        eix = Eixo2(OX, OY, 0, 5.4, 0, 2.0, "«G|s»", "«V|T»")
        Tf = lambda v: 2 * math.pi * np.sqrt((1 / 12 + v ** 2) / (9.8 * v))
        self.ancora("E10-3", "21", novos=(cm3, lc3, ls3, ll3), aps=(ap3,))
        self.registra("E10-3", lambda: (s.get_value(), t3()))
        c3.segue(0.0)
        self.bt(0)
        ss = np.linspace(0.07, 0.5, 300)
        cur = pc(OX + ss * SX, OY + (Tf(ss) - 1.2) * 2, VEL, 3.9)
        dot = segue_f(Pt(0, 0, WH, 0.07), lambda: (OX + s.get_value() * SX, OY + (float(Tf(s.get_value())) - 1.2) * 2))
        self.bt(1, FadeIn(eix), Create(cur, run_time=2.5), FadeIn(dot))
        self.bt(2)
        self.bt(3)
        sm = 1 / (2 * math.sqrt(3))
        tm = VGroup(Tr(OX + sm * SX, OY, OX + sm * SX, OY + (float(Tf(sm)) - 1.2) * 2, ANG, op=0.8), M(OX + sm * SX, OY - 0.42, "«G|s^{*}»", 15, "center"))
        self.bt(4, s.animate(run_time=3.0).set_value(sm))
        pm = Pt(OX + sm * SX, OY + (float(Tf(sm)) - 1.2) * 2, TURQ, 0.09).set_z_index(3)
        self.play(FadeIn(tm), FadeIn(pm), run_time=0.6)
        self.bt(5, gm=1)
        pp = VGroup(Pt(OX + 0.5 * SX, OY + (float(Tf(0.5)) - 1.2) * 2, GEO, 0.06), T(OX + 0.5 * SX + 0.1, OY + (float(Tf(0.5)) - 1.2) * 2 + 0.3, "PELA PONTA", GEO, 10, "right"),
                    M(OX + 0.5 * SX - 0.1, OY - 0.42, "«G|l/2»", 15, "center"), seg((OX + 0.5 * SX, OY - 0.06), (OX + 0.5 * SX, OY + 0.06), DIM, 1.8))
        self.bt(6, FadeIn(pp))
        self.bt(7)
        self.ate_t(self.alvo / FPS - 4.0)
        self.ate_fase(c3, 0.0)
        self.marca("21_E10-3_regua")
        # ── E10-4 · arame em V (1 u = 12,5 cm) ────────────────────────────────────────────────────────────
        AX, AY, LA = -4.4, 2.4, 4.0
        LE, DD = 4 * LA / (3 * math.sqrt(3)), LA * math.sqrt(3) / 4
        th4, P4 = rk_periodo(lambda a: -9.8 / 0.385 * math.sin(a), G(8), None)
        c4 = Cic(self, 1.8666667, f0=PI2 * 0.25, on=False)
        am4 = ValueTracker(0.0)
        t4 = lambda: am4.get_value() * th4(c4.fase())
        al4 = ValueTracker(0.0)
        p4 = lambda r, d_=0.0: (AX + r * math.sin(t4() + G(d_)), AY - r * math.cos(t4() + G(d_)))
        ap4 = Ap(self, lambda: [o_suporte(AX, AY, 0.7), *[{"t": "barra", "a": [AX, AY, 0], "b": [r4(p4(LA, d_)[0]), r4(p4(LA, d_)[1]), 0], "r": 0.045, "mat": "aco"} for d_ in (-30, 30)]])
        apS = Ap(self, lambda: [o_suporte(-1.6, AY), {"t": "pendulo", "x": -1.6, "y": AY, "L": r4(LE), "th": r4(math.degrees(t4()), 3), "r": 0.16, "mat": "bola", "alpha": 1, "sup": False, "fio": 0.02}])
        v4 = Tr(AX, AY, AX, AY - 3.9, op=0.4).set_z_index(-1)
        ll = preso(M(p4(2, -30)[0] - 0.3, p4(2, -30)[1] + 0.15, "«G|l»", 18, "right"), lambda: p4(2, -30))
        arc4 = Din(lambda: Ar(AX, AY, 0.65, -120 + math.degrees(t4()), -60 + math.degrees(t4()), ANG, 1.8))
        l60 = preso(M(AX - 0.36, AY - 1.35, "«P|60°»", 15, "center"), lambda: p4(0.8))
        bordas = VGroup()
        self.ancora("E10-4", "22", novos=(v4, ll, l60, Cartao("22")), aps=(ap4, arc4))
        self.registra("E10-4", lambda: (t4(), t4()))
        mB = [segue_f(Mais(0, 0, 0.08, GEO), lambda d_=d_: p4(LA / 2, d_)) for d_ in (-30, 30)]
        self.bt(0, *[FadeIn(m) for m in mB])
        lin4 = Din(lambda: Tr(*p4(LA / 2, -30), *p4(LA / 2, 30), WH, 1.1, 0.7))
        cm4 = segue_f(Mais(0, 0), lambda: p4(DD))
        lc4 = preso(T(p4(DD)[0] - 0.2, p4(DD)[1] - 0.3, "CM", WH, 11, "right"), lambda: p4(DD))
        chd = VGroup(Cv(AX + 0.3, AY - DD, AY - 0.05, GEO, None, lado=1), M(AX + 0.45, AY - DD + 0.13, "«G|d»", 16))
        self.bt(1, *self.mostra(lin4, cm4, lc4, chd))
        self.bt(2)
        self.bt(3, voa=[])
        self.bt(4, gm=3)
        self.bt(5)
        la = Din(lambda: VGroup(Tr(*p4(LE), -1.6 + LE * math.sin(t4()), AY - LE * math.cos(t4()), ANG, 1.2, 0.85), Pt(*p4(LE), ANG, 0.05)))
        arS = segue_f(Ci(0, 0, 0.18, MAS, 1.4, 1.0), lambda: (-1.6 + LE * math.sin(t4()), AY - LE * math.cos(t4())))
        chE = Cv(-0.98, AY - LE, AY, GEO, None, lado=1)
        leq = M(-0.72, AY - LE / 2 - 0.1, r"«G|l_{\mathrm{eq}}»", 15)
        self.bt(6, *self.mostra(apS, la, arS, chE), cr(leq))
        self.gat("Olha ele aqui do lado")
        self.play(FadeOut(chd), FadeOut(chE), FadeOut(leq), am4.animate.set_value(1.0), run_time=0.4)
        c4.segue(PI2 * 0.25)
        self.bt(7)
        self.ate_t(self.alvo / FPS - 3.6)
        self.ate_fase(c4, PI2 * 0.25)
        self.play(FadeIn(chd), FadeIn(chE), FadeIn(leq), run_time=0.4)
        self.marca("22_E10-4_arame_v")
        print(f"[periodos] sino {P1:.4f} mola {P2:.4f} V {P4:.4f}")
        self.encerra()
