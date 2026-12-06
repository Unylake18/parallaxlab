r"""yt_0077 · PE12 = E12-1 ponteiros · E12-2 violino · E12-3 Lissajous (alvos 27–29)."""
from k77x import *  # noqa: F401,F403

G = math.radians


class PE12(Exe):
    ANTES = "EXERCÍCIO 11 · PEQUENAS OSCILAÇÕES"

    def corpo(self):
        tit = "EXERCÍCIO 12 · SUPERPOSIÇÃO"
        # ── E12-1 ────────────────────────────────────────────────────────────────────────────────────────
        OX, OY, R = -4.6, 1.6, 1.6
        c = Cic(self, 3.0, on=False)
        al = lambda: math.degrees(c.fase())
        ex = VGroup(seg((OX - 0.6, OY), (OX + 2.4, OY), DIM, 1.6), seg((OX, OY - 2.9), (OX, OY + 0.6), DIM, 1.4)).set_z_index(-1)
        g = ValueTracker(0.0)                     # giro: o diagrama recua (menor e mais baixo) para a soma não passar do cabeçalho nem das curvas
        ox, oy, rr = (lambda: OX + 0.6 * g.get_value()), (lambda: OY - 0.8 * g.get_value()), (lambda: R * (1 - 0.4 * g.get_value()))
        pt = lambda a, r=1.0: (ox() + rr() * r * math.cos(G(a + al())), oy() + rr() * r * math.sin(G(a + al())))
        TO, TY = -7.0, -1.9
        tt = np.linspace(0, 6.0, 500)
        w = 2 * math.pi / 3
        et = VGroup(seg((TO, TY), (TO + 6.3, TY), DIM, 1.6), M(TO + 6.62, TY - 0.32, "t", 16))
        c1 = pc(TO + tt, TY + 0.45 * np.cos(w * tt - math.pi / 6), X1, 2.6)
        c2 = pc(TO + tt, TY + 0.45 * np.sin(w * tt), X2, 2.6)
        cs = pc(TO + tt, TY + 0.45 * math.sqrt(3) * np.cos(w * tt - math.pi / 3), X, 4.2)
        self.ancora("E12-1", "27", tit, novos=(et, ex), rt=0.3)
        self.registra("E12-1", lambda: (c.fase(),))
        self.bt(0, Create(c1, run_time=2.0), Create(c2, run_time=2.0))
        s1 = Din(lambda: S(ox(), oy(), pt(-30)[0] - ox(), pt(-30)[1] - oy(), X1, 2.8, 0.3))
        s2 = Din(lambda: S(ox(), oy(), pt(-90)[0] - ox(), pt(-90)[1] - oy(), X2, 2.8, 0.3))
        l1 = M(pt(-30)[0] + 0.15, pt(-30)[1], "«X1|x_1»", 17)
        l2 = M(OX - 0.15, OY - R - 0.1, "«X2|x_2»", 17, "right")
        self.bt(1, *self.mostra(s1, s2), cr(l1), cr(l2))
        p1, ps = pt(-30), (pt(-30)[0], pt(-30)[1] - R)
        hx = VGroup(Tr(*p1, p1[0], OY, X1, 1.2, 0.8), seg((OX, OY), (p1[0], OY), X1, 5.0))
        self.bt(2, FadeIn(hx))
        vx = VGroup(Tr(*p1, OX, p1[1], X1, 1.2, 0.8), seg((OX - 0.07, OY), (OX - 0.07, p1[1]), X1, 5.0), seg((OX + 0.07, OY), (OX + 0.07, OY - R), X2, 5.0))
        self.bt(3, FadeOut(hx, run_time=0.4), FadeIn(vx))
        par = Din(lambda: VGroup(Tr(*pt(-30), pt(-30)[0] + pt(-90)[0] - ox(), pt(-30)[1] + pt(-90)[1] - oy(), X2, 1.2, 1.0),
                                 Tr(*pt(-90), pt(-30)[0] + pt(-90)[0] - ox(), pt(-30)[1] + pt(-90)[1] - oy(), X1, 1.2, 1.0)))
        ss = Din(lambda: S(ox(), oy(), pt(-60, math.sqrt(3))[0] - ox(), pt(-60, math.sqrt(3))[1] - oy(), X, 4.0, 0.4))
        arc = Ar(OX, OY, 0.55, 0, -60, ANG, 2.0)
        l60 = M(OX + 0.86, OY - 0.96, "«P|-60°»", 15, "center")
        l3 = M(ps[0] + 0.15, ps[1] - 0.2, r"«X|\sqrt{3}»", 17)
        self.bt(4, FadeOut(vx, run_time=0.4), *self.mostra(par, ss), Create(arc), cr(l60, atraso=0.6), cr(l3, atraso=0.6))
        self.bt(5, Create(cs, run_time=2.0))
        self.b()
        cur = Din(lambda: VGroup(*[Pt(TO + (c.fase() / PI2 * 3.0) % 6.0, TY + y, cor, 0.07) for y, cor in (
            (0.45 * math.cos(c.fase() - math.pi / 6), X1), (0.45 * math.sin(c.fase()), X2), (0.45 * math.sqrt(3) * math.cos(c.fase() - math.pi / 3), X))]))
        rots = (arc, l60, l1, l2, l3)
        self.lin(6, *[FadeOut(m, run_time=0.4) for m in (*rots, ex)], g.animate(run_time=1.0).set_value(1.0))
        c.segue(0.0)
        self.add(cur)
        self.play(cur.ver(), run_time=0.4)
        self.ate_t(self.alvo / FPS - 5.0)
        self.ate_fase(c, 0.0)
        self.play(cur.some(), g.animate.set_value(0.0), run_time=0.6)
        self.play(*[FadeIn(m) for m in (*rots, ex)], run_time=0.5)
        self.marca("27_E12-1_ponteiros")
        # ── E12-2 · violino ──────────────────────────────────────────────────────────────────────────────
        cv = ValueTracker(0.0)
        ap = Ap(self, lambda: [{"t": "violino", "x": -5.4, "y": 0.75, "s": 0.72, "th": -12, "v": 2, "crav": r4(cv.get_value(), 1)},
                               bl(-2.0, 1.0, 0.95, 1.2, 0.6, mat="dino2"), bl(-2.0, 0.9, 0.5, 0.5, 0.08, mat="placa", z=0.33)])   # alto-falante com aresta: caixa + placa frontal
        l440 = M(-2.0, 2.02, r"440\,Hz", 19, "center")
        lla = T(-4.3, -0.35, "CORDA LÁ", GEO, 12, "center")
        TY = -2.1
        t_ = np.linspace(0, 6.0, 2400)

        def som(n):
            env = np.abs(np.cos(math.pi * n * t_ / 6))
            return pc(TO + t_, TY + 0.5 * env * np.cos(2 * math.pi * 40 * t_ / 6), X, 1.4), VGroup(*[pct(TO + t_, TY + s * 0.5 * env, WH, 1.6, 1.0, 0.07) for s in (1, -1)])
        e3 = VGroup(seg((TO, TY), (TO + 6.3, TY), DIM, 1.4), M(TO + 6.4, TY - 0.1, "t", 16))
        self.ancora("E12-2", "28", novos=(l440, lla), aps=(ap,))
        s3, v3 = som(3)
        self.bt(0, FadeIn(e3), Create(s3, run_time=3.0, rate_func=linear))
        leg = T(-6.9, TY + 0.85, "1 s DE SOM: 3 PULSOS", DIM, 11)
        self.bt(1, Create(v3, run_time=2.0), cr(leg))
        self.bt(2)
        self.bt(3, cv.animate(run_time=1.6).set_value(40.0))
        s4, v4 = som(4)
        leg4 = T(-6.9, TY + 0.85, "1 s DE SOM: 4 PULSOS", DIM, 11)
        fo = [FadeOut(m, run_time=0.4) for m in (s3, v3, leg)]
        self.bt(4, *fo, Create(s4, rate_func=linear, run_time=2.6), Create(v4, run_time=2.6), cr(leg4, atraso=0.4))
        self.bt(5)
        self.bt(6, cv.animate(run_time=2.4).set_value(0.0))
        self.marca("28_E12-2_violino")
        # ── E12-3 · Lissajous (círculos de referência com giro anti-horário: x = sen ωt = cos(ωt − π/2)) ───
        QX, QY, A = -3.6, -0.5, 1.5
        qd = VGroup(Rectangle(width=2 * A, height=2 * A).set_stroke(GEO, 1.3, 0.6).move_to(P3(QX, QY)), seg((QX - A, QY), (QX + A, QY), DIM, 1.1), seg((QX, QY - A), (QX, QY + A), DIM, 1.1))
        cx, cy, r = QX, QY + A + 1.0, 0.8
        dx, dy = QX - A - 1.2, QY
        k = ValueTracker(0.0)
        wt = k.get_value
        P_ = lambda: (QX + A * math.sin(wt()), QY + A * math.cos(2 * wt()))

        def circs():
            t1, t2 = wt() - math.pi / 2, 2 * wt() + math.pi / 2
            a, b = (cx + r * math.cos(t1), cy + r * math.sin(t1)), (dx + r * math.cos(t2), dy + r * math.sin(t2))
            # a projeção do círculo de y usa a altura r·sen(t2) na escala do quadro (A): a linha liga o ponteiro ao ponto
            return VGroup(Ci(cx, cy, r, lw=1.1, op=1.0), Ci(dx, dy, r, lw=1.1, op=1.0), Tr(*a, *P_(), X1, 1.2, 0.6), Tr(*b, *P_(), X2, 1.2, 0.6),
                          S(cx, cy, a[0] - cx, a[1] - cy, X1, 2.2, 0.22), S(dx, dy, b[0] - dx, b[1] - dy, X2, 2.2, 0.22), Pt(*P_(), WH, 0.07))
        cs_ = Din(circs)
        lw = [M(cx + r + 0.1, cy + 0.2, r"«V|\omega»", 16), M(dx - 0.2, dy + r + 0.12, r"«V|2\omega»", 16, "center")]
        lb = M(QX, QY - A - 0.45, r"(\mathrm{b})", 17, "center")

        def fig():
            n = np.linspace(0, min(PI2, max(0.0, wt())), 200)
            return pc(QX + A * np.sin(n), QY + A * np.cos(2 * n), X, 4.2)
        fg = Din(fig)
        self.ancora("E12-3", "29", novos=(qd, *lw, lb), aps=(cs_, fg))
        self.registra("E12-3", lambda: (P_()[0] - QX, P_()[1] - QY, wt()))
        self.bt(0, k.animate(run_time=7.0, rate_func=linear).set_value(PI2))
        self.bt(1)
        self.bt(2, gm=1)
        self.bt(3, gm=2)
        se = VGroup(S(QX - 0.9 - 0.16, QY + 0.75 - 0.2, -0.17, -0.3, X, 1.6, 0.25), S(QX - 0.72, QY + 1.2, 0.26, 0.2, X, 1.6, 0.25))
        self.bt(4, FadeIn(se))
        self.gat("acompanhando o vaivém")
        self.play(k.animate(rate_func=linear).set_value(2 * PI2), run_time=5.0)
        IX, IY, AI = -1.3, 1.9, 0.7
        n = np.linspace(0, PI2, 400)
        ins = VGroup(Rectangle(width=2 * AI, height=2 * AI).set_stroke(GEO, 1.2, 0.5).move_to(P3(IX, IY)), M(IX, IY - AI - 0.36, r"(\mathrm{a})", 16, "center"))
        f8 = pc(IX + AI * np.cos(n), IY + AI * np.sin(2 * n), X, 2.9)
        self.bt(5, FadeIn(ins), Create(f8, run_time=3.0, rate_func=linear))
        self.bt(6)
        self.bt(7, k.animate(run_time=1.0, rate_func=linear).set_value(2 * PI2 + 0.35))
        self.marca("29_E12-3_lissajous")
        self.encerra()
