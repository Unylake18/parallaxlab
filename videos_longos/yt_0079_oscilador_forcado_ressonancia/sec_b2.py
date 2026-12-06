"""yt_0079 · PB2 = B2-1 sem atrito: a tentativa · B2-2 devagar, rápido, no ritmo · B2-3 ressonância sem atrito (alvos 07–09)."""
from k79 import *  # noqa: F401,F403

DOT, DDOT = r"\dot{x}", r"\ddot{x}"
WU = W0 / 3.0                           # 1 u de ω = ω₀/3 (ω₀ em x = −4)


def I(p, *ks):
    return sum([ii(p, k) for k in ks], [])


class MiniBM(VGroup):
    """Miniatura bloco + mão: a mão (barra azul) anda D cos(ω_t t), o bloco anda C cos(ω_t t)."""

    def __init__(self, cena, x0, y0, razao, w_tela, amp=0.28):
        super().__init__()
        self.t0 = cena.tc()
        self.mao = Rectangle(width=0.07, height=0.5).set_stroke(width=0).set_fill(FC, 1)
        self.mola = VMobject().set_stroke(KM, 2.2)
        self.bl = Square(0.4).set_stroke(MAS, 2.4).set_fill(BLOCO, 1)
        self.chao = seg((x0 - 0.15, y0 - 0.27), (x0 + 1.75, y0 - 0.27), STEEL, 1.6)
        self.add(self.chao, self.mola, self.mao, self.bl)
        x0_, y0_ = x0, y0

        def up(m):
            ph = math.cos(w_tela * (cena.tc() - m.t0))
            xm = x0_ + amp * ph
            xb = x0_ + 1.35 + amp * razao * ph
            m.mao.move_to(P3(xm, y0_))
            m.bl.move_to(P3(xb, y0_))
            n = 9
            pts = [P3(xm + 0.04 + (xb - 0.2 - xm - 0.04) * i / n, y0_ + (0.0 if i in (0, n) else 0.09 * (-1) ** i)) for i in range(n + 1)]
            m.mola.set_points_as_corners(pts)
        self.add_updater(up)
        up(self)


class PB2(Base):
    ANTES = "DOIS RITMOS"

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # B2-1 · SEM ATRITO: A TENTATIVA (alvo 07)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B2-1")
        COL["x"] = 1.4                          # final: coluna a x = 1,4 (≥ 0,45 u da parede do cilindro)
        C2 = F0 / (K - M * 4.0)                 # ω = 2: C = 2,47 cm (estacionário sem atrito)
        ig = integ(2.0, b=0.0, x0=C2, v0=0.0, tmax=60.0, nome="B2-1 b=0 ω=2 estacionário")
        bc, ap, rots = bancada_viva(self, -0.5, ig, amort_op=1.0, nome="B2-1 bancada")   # v3: centrada na vertical
        self.add(rots)
        leg = tx("SEM ATRITO, POR ENQUANTO", -4.5, -1.2, size=18, cor=GEO)
        self.emenda("SEM ATRITO: A TENTATIVA", keep=(rots,), entra=(ap.ver(), *E(rots, ritmo=0.4)), rt=0.7)

        # Gatilho 0 (B2-1.1): b = 0 — o amortecedor apaga a 18 %
        self.b()
        p1 = [("b", HEAT), ("=0:", WH), ("m", MAS), (DDOT, ACC), ("+", WH), ("k", KM), ("x", X), ("=", WH),
              ("F_0", FC), (r"\cos", WH), (r"\omega", VEL), ("t", WH)]
        l1 = col(0, p1)
        self.play(bc.aop.animate.set_value(0.18), caneta(pend_txt(leg), ritmo=0.45), run_time=1.0)
        self._reg_pena(leg)
        self.esc(l1)

        # Gatilho 1 (B2-1.2): x_p = C cos ωt
        self.b()
        p2 = [("x_p", X2), ("=", WH), ("C", X), (r"\cos", WH), (r"\omega", VEL), ("t", WH)]
        l2 = col(1, p2)
        self.esc(l2)

        # Gatilho 2 (B2-1.3): ẍ_p = −ω² C cos ωt
        self.b()
        p3 = [(r"\ddot{x}_p", ACC), ("=-", WH), (r"\omega", VEL), ("^2", WH), ("C", X), (r"\cos", WH), (r"\omega", VEL), ("t", WH)]
        l3 = col(2, p3)
        self.esc(l3)
        self.degrau("B2-1.3", "deriva duas vezes: ẍ_p = −ω² C cos ωt")

        # Gatilho 3 (B2-1.4): (k − mω²) C cos ωt = F₀ cos ωt
        self.b()
        p4 = [("(", WH), ("k", KM), ("-", WH), ("m", MAS), (r"\omega", VEL), ("^2", WH), (")", WH), ("C", X), (r"\cos", WH),
              (r"\omega", VEL), ("t", WH), ("=", WH), ("F_0", FC), (r"\cos", WH), (r"\omega", VEL), ("t", WH)]
        l4 = col(3, p4)
        self.esc(l4)
        self.degrau("B2-1.4", "substitui e junta: (k − mω²) C cos ωt = F₀ cos ωt")

        # Gatilho 4 (B2-1.5): C = F₀/(k − mω²)
        self.b()
        p5 = [("C", X), ("=", WH), ("F_0", FC), ("/", WH), ("(", WH), ("k", KM), ("-", WH), ("m", MAS), (r"\omega", VEL), ("^2", WH), (")", WH)]
        l5 = col(4, p5)
        self.esc(l5)
        self.degrau("B2-1.5", "iguala os coeficientes: C = F₀/(k − mω²)")

        # Gatilho 5 (B2-1.6): C = (F₀/m)/(ω₀² − ω²) com a chave k/m = ω₀²
        self.b()
        p6 = [("C", X), ("=", WH), ("(", WH), ("F_0", FC), ("/", WH), ("m", MAS), (")", WH), ("/", WH), ("(", WH),
              (r"\omega_0", VEL), ("^2", WH), ("-", WH), (r"\omega", VEL), ("^2", WH), (")", WH)]
        l6 = col(5, p6)
        chv = rot([("k", KM), ("/", WH), ("m", MAS), ("=", WH), (r"\omega_0", VEL), ("^2", WH)], 1.4, -2.1, size=29, ha="left")
        chv.set_color(GEO)
        for g, c in zip(chv[0], [KM, WH, MAS, WH, VEL, VEL, WH]):
            g.set_fill(c, 0.8)
        self.esc(l6, reserva=1.0)
        self.rotulos(chv, ritmo=0.5)
        self.degrau("B2-1.6", "divide por m: C = (F₀/m)/(ω₀² − ω²), k/m = ω₀²")
        self.marca("07_B2-1_tentativa")
        self._fecha(antes=0.6)

        # ═══════════════════════════════════════════════════════════════════════
        # B2-2 · DEVAGAR SEGUE, RÁPIDO SE OPÕE, NO RITMO EXPLODE (alvo 08)
        # ═══════════════════════════════════════════════════════════════════════
        COL["x"] = 0.6
        self.an("B2-2")
        OX, OY = -7.0, 0.0
        eix = VGroup(
            seg((OX, OY), (OX + 7.05, OY), DIM, 2.0),
            SetaF((OX + 7.0, OY), (OX + 7.3, OY), DIM, w=2.0, ponta=0.16, larg=0.13),
            seg((OX, OY - 2.5), (OX, OY + 2.5), DIM, 2.0),
        )
        ry = rot([("C", X), ("/", WH), ("D", X)], OX + 0.2, OY + 2.62, size=24, ha="left")
        rx = rot([(r"\omega", VEL)], OX + 7.3, OY + 0.3, size=24)
        assin = tracejado((OX + 3.0, OY - 2.5), (OX + 3.0, OY + 2.5), VEL, 1.8, 0.85)
        rw0 = rot([(r"\omega_0", VEL)], OX + 3.25, OY - 0.32, size=24)
        tk1 = VGroup(seg((OX - 0.06, OY + 1), (OX + 0.06, OY + 1), DIM, 1.5), tx("1", OX - 0.22, OY + 1, size=17, cor=DIM, minimo=20.4))
        self.add(eix, ry, rx)
        self.emenda("DEVAGAR, RÁPIDO, NO RITMO", keep=(eix, ry, rx), entra=(*E(eix, ry, rx, ritmo=0.35),), rt=0.7)
        self.play(Create(assin), *E(rw0, tk1, ritmo=0.4), run_time=0.7)

        def cd(w):
            return 1.0 / (1.0 - (w / W0) ** 2)

        def ramo(w0_, w1_):
            ws = np.linspace(w0_, w1_, 400)
            ys = np.array([cd(w) for w in ws])
            ok = np.abs(ys) <= 2.45
            return ws[ok], ys[ok]

        cur_w = ValueTracker(0.0)

        def curva_w(w0_, w1_, cor=X, w=4.0):
            ws, ys = ramo(w0_, w1_)
            m = VMobject().set_stroke(cor, w)
            m.joint_type = LineJointType.ROUND
            mx = {"w": -1.0}

            def up(mm):
                mx["w"] = max(mx["w"], cur_w.get_value())
                wl = mx["w"]
                k = int(np.searchsorted(ws, wl))
                if k < 2:
                    mm.set_points_as_corners([P3(OX + ws[0] / WU, OY + ys[0]), P3(OX + ws[0] / WU + 1e-4, OY + ys[0])]).set_stroke(opacity=0)
                    return
                mm.set_points_as_corners([P3(OX + a / WU, OY + b) for a, b in zip(ws[:k], ys[:k])]).set_stroke(opacity=1)
            m.add_updater(up)
            up(m)
            return m

        ca = curva_w(0.0, W0 * 0.999)
        cb = curva_w(W0 * 1.001, 7.05 * WU)
        cur = Dot(P3(OX, OY + 1), radius=0.07, color=VEL)
        def up_cur(m):
            v = cd(cur_w.get_value())
            m.move_to(P3(OX + min(7.0, cur_w.get_value() / WU), OY + float(np.clip(v, -2.45, 2.45))))
            m.set_opacity(1.0 if abs(v) <= 2.45 else 0.0)
        cur.add_updater(up_cur)
        self.add(ca, cb)
        xD, yD = OX + 2.0 / WU, OY + cd(2.0)
        xR, yR = OX + 15.0 / WU, OY + cd(15.0)
        dD = Dot(P3(xD, yD), radius=0.08, color=WH)
        dR = Dot(P3(xR, yR), radius=0.08, color=WH)
        lD = tx("DEVAGAR", xD + 0.1, yD - 0.55, size=17, cor=WH)   # v3: abaixo do ponto, fora da curva que sobe
        lR = tx("RÁPIDO", xR - 0.95, yR - 0.5, size=17, cor=WH)

        # Gatilho 0 (B2-2.1): ω ≪ ω₀: C = F₀/(k − mω²) → mω² riscado → C ≈ F₀/k = D
        self.b()
        self.add(cur)
        self.play(cur_w.animate.set_value(2.0), run_time=1.2, rate_func=linear)
        pa = [(r"\omega", VEL), (r"\ll", WH), (r"\omega_0", VEL), (":", WH), ("C", X), ("=", WH), ("F_0", FC), ("/", WH), ("(", WH),
              ("k", KM), ("-", WH), ("m", MAS), (r"\omega", VEL), ("^2", WH), (")", WH)]
        a1 = col(0, pa)
        self.pena(a1, ritmo=0.6)
        rs = risco(a1, I(pa, 10, 11, 12, 13))
        self.play(Create(rs), GrowFromCenter(dD), caneta(pend_txt(lD), ritmo=0.45), run_time=0.7)
        self._reg_pena(lD)
        pb = [(r"\omega", VEL), (r"\ll", WH), (r"\omega_0", VEL), (":", WH), ("C", X), (r"\approx", WH), ("F_0", FC), ("/", WH),
              ("k", KM), ("=", WH), ("D", X)]
        b1 = col(0, pb)
        self.gm("B2-2.1 risca mω²", a1, b1, [(I(pa, k), I(pb, j)) for k, j in ((0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (9, 8))],
                rt=1.1, extra=(FadeOut(rs),))
        self.remove(rs)
        self.degrau("B2-2.1", "ω ≪ ω₀: mω² desprezado → C ≈ F₀/k = D")
        mD = MiniBM(self, -6.55, -1.0, cd(2.0), 1.6)   # final: miniatura fora da curva (abaixo do eixo, à esquerda da assíntota)
        self.add(mD)
        self.play(FadeIn(mD), run_time=0.5)

        # Gatilho 1 (B2-2.2): JUNTO COM A FORÇA
        self.b()
        a2 = col(1, [("@JUNTO COM A FORÇA", WH)])
        self.esc(a2)

        # Gatilho 2 (B2-2.p1): "a mola manda" — pisca a mola da miniatura
        self.b()
        self.play(Indicate(mD.mola, color=KM, scale_factor=1.25), run_time=1.0)

        # Gatilho 3 (B2-2.3): ω ≫ ω₀: k riscado → C ≈ −F₀/(mω²)
        self.b()
        self.play(cur_w.animate.set_value(W0 * 0.995), run_time=1.4, rate_func=linear)
        cur_w.set_value(W0 * 1.005)
        self.play(cur_w.animate.set_value(15.0), run_time=1.6, rate_func=linear)
        pc_ = [(r"\omega", VEL), (r"\gg", WH), (r"\omega_0", VEL), (":", WH), ("C", X), ("=", WH), ("F_0", FC), ("/", WH), ("(", WH),
               ("k", KM), ("-", WH), ("m", MAS), (r"\omega", VEL), ("^2", WH), (")", WH)]
        a3 = col(2, pc_)
        self.pena(a3, ritmo=0.6)
        rs3 = risco(a3, I(pc_, 9))
        self.play(Create(rs3), GrowFromCenter(dR), caneta(pend_txt(lR), ritmo=0.45), run_time=0.7)
        self._reg_pena(lR)
        pd = [(r"\omega", VEL), (r"\gg", WH), (r"\omega_0", VEL), (":", WH), ("C", X), (r"\approx", WH), ("-", WH), ("F_0", FC), ("/", WH),
              ("(", WH), ("m", MAS), (r"\omega", VEL), ("^2", WH), (")", WH)]
        b3 = col(2, pd)
        self.gm("B2-2.3 risca k", a3, b3, [(I(pc_, k), I(pd, j)) for k, j in ((0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (10, 6), (6, 7), (7, 8),
                                                                              (8, 9), (11, 10), (12, 11), (13, 12), (14, 13))],
                rt=1.1, extra=(FadeOut(rs3),))
        self.remove(rs3)
        self.degrau("B2-2.3", "ω ≫ ω₀: k desprezado → C ≈ −F₀/(mω²)")
        mR = MiniBM(self, -1.9, -1.5, -0.5, 6.0)   # final: miniatura fora do traço
        self.add(mR)
        self.play(FadeIn(mR), run_time=0.5)

        # Gatilho 4 (B2-2.4): AO CONTRÁRIO, E PEQUENO
        self.b()
        a4 = col(3, [("@AO CONTRÁRIO, E PEQUENO", WH)])
        self.esc(a4)

        # Gatilho 5 (B2-2.p2): "a inércia manda" — pisca o bloco da miniatura
        self.b()
        self.play(Indicate(mR.bl, color=MAS, scale_factor=1.3), run_time=1.0)

        # Gatilho 6 (B2-2.5): ω → ω₀: |C| → ∞ (cursor sobe pela assíntota)
        self.b()
        a5 = col(4, [(r"\omega", VEL), (r"\to", WH), (r"\omega_0", VEL), (":", WH), ("|", WH), ("C", X), ("|", WH), (r"\to", WH), (r"\infty", WH)])
        self.play(cur_w.animate.set_value(W0 * 0.93), run_time=1.0, rate_func=smooth)
        self.esc(a5)
        self.marca("08_B2-2_tres_limites")
        self._fecha(antes=0.6)

        # ═══════════════════════════════════════════════════════════════════════
        # B2-3 · RESSONÂNCIA SEM ATRITO: CRESCE EM LINHA RETA (alvo 09)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B2-3")
        QX, QY, SYc = -7.0, -1.0, 1.0 / 20.0        # 1 u = 1 s; 1 u = 20 cm
        pq = painel_eixos(QX, QY, 6.6, 2.1, hneg=2.1, rot_x=None, roty=(("x", X),))
        tkq = ticks_fundo(QX, QY - 2.1, [1, 2, 3, 4, 5, 6], 1.0, unit="s")   # final: eixo de tempo desenhado na base do painel (como nos B4), números a 0,3 u
        esc_l = tx("1 u = 20 cm", QX + 0.2, QY + 2.15, size=16, cor=DIM, ha="left")
        esc_l.move_to(P3(-5.4, 1.45))
        tr = TempoSim(self)
        lin = lambda t: F0 / (2 * M * W0) * t * math.sin(W0 * t) * 100   # noqa: E731 (cm)
        st = {"f": lin}
        tloop = lambda: tr() % 8.0   # noqa: E731
        cq = curva_cursor(lambda t: st["f"](t), tloop, QX, QY, 1.0, SYc, X, 6.5, w=3.4, n=900)
        cur23 = varredor(self, lambda: QX + min(6.5, tloop()), QY - 2.1, QY + 2.1)
        self.add(pq, tkq, cq, cur23)
        self.emenda("RESSONÂNCIA SEM ATRITO", keep=(pq, tkq, cq, cur23), entra=(*E(pq, tkq, ritmo=0.35), caneta(pend_txt(esc_l), ritmo=0.4)), rt=0.7)
        self.add(esc_l)

        # Gatilho 0 (B2-3.1): x(0) = 0, ẋ(0) = 0
        self.b()
        q1 = col(3.3, [("x", X), ("(0)=0,", WH), (r"\dot{x}", VEL), ("(0)=0", WH)])
        self.esc(q1)

        # Gatilho 1 (B2-3.2): x = (F₀/m)(cos ωt − cos ω₀t)/(ω₀² − ω²)
        self.b()
        q2p = [("x", X), ("=", WH), ("(", WH), ("F_0", FC), ("/", WH), ("m", MAS), (")", WH), (r"\,", WH),
               (r"\dfrac{\cos\omega t-\cos\omega_0 t}{\omega_0^2-\omega^2}", [WH, WH, WH, VEL, WH, WH, WH, WH, WH, VEL, VEL, WH, WH, VEL, WH, VEL, WH, VEL, WH])]
        q2 = col(2.15, q2p)
        self.esc(q2)
        self.degrau("B2-3.2", "resposta do repouso: x = (F₀/m)(cos ωt − cos ω₀t)/(ω₀² − ω²)")

        # Gatilho 2 (B2-3.3): ω → ω₀: (F₀/m)·(−t sen ω₀t)/(−2ω₀) + chave "derivada em ω, em cima e embaixo"
        self.b()
        q3p = [(r"\omega", VEL), (r"\to", WH), (r"\omega_0", VEL), (":", WH), ("(", WH), ("F_0", FC), ("/", WH), ("m", MAS), (")", WH),
               (r"\,", WH), (r"\dfrac{-t\,\mathrm{sen}\,\omega_0 t}{-2\omega_0}", [WH, WH, WH, WH, WH, VEL, VEL, WH, WH, WH, WH, VEL, VEL])]
        q3 = col(1.0, q3p)
        nota = linha([("@DERIVADA EM", GEO), (r"\omega", VEL), ("@, EM CIMA E EMBAIXO", GEO)], size=28.5, tsize=20.6)
        poe_em(nota, COLX, 0.12, "left")
        self.esc(q3, reserva=1.0)
        self.rotulos(nota, ritmo=0.45)
        self.degrau("B2-3.3", "limite: deriva em ω em cima e embaixo")

        # Gatilho 3 (B2-3.4): os dois menos se cancelam (glyph map) → x = (F₀/2mω₀) t sen ω₀t (moldura)
        self.b()
        q3bp = q3p[:-1] + [(r"\dfrac{t\,\mathrm{sen}\,\omega_0 t}{2\omega_0}", [WH, WH, WH, WH, VEL, VEL, WH, WH, WH, VEL, VEL])]
        q3b = col(1.0, q3bp)
        n0 = len(q3[0]) - 13
        mp = [([i], [i]) for i in range(n0)]
        # fração: [−, t, s, e, n, ω, 0, t, barra, −, 2, ω, 0] → [t, s, e, n, ω, 0, t, barra, 2, ω, 0]
        ordem_a = list(range(n0, n0 + 13))
        alvo = list(range(n0, n0 + 11))
        sobr = [ordem_a[1:9], ordem_a[10:13]]
        mp += [([a], [b]) for a, b in zip(sobr[0] + sobr[1], alvo)]
        self.play(FadeOut(nota), run_time=0.3)
        self.remove(nota)
        self.gm("B2-3.3 menos cancelam", q3, q3b, mp, rt=1.0)
        self.degrau("B2-3.3b", "os dois sinais de menos se cancelam")
        q4 = col(3, [("x", X), ("=", WH), (r"\dfrac{F_0}{2m\omega_0}", [FC, FC, WH, WH, MAS, VEL, VEL]), (r"\, t\,\mathrm{sen}\,\omega_0 t", [WH, WH, WH, WH, VEL, VEL, WH])])
        q4.shift(DOWN * (q4.get_center()[1] - (-0.1)))
        m4 = moldura(0.45, -0.6, max(4.6, q4.get_right()[0] + 0.2), 0.45, MOLD)   # v3: folga 0,15 acima e 0,3 abaixo
        self.esc(q4, reserva=0.8)
        self.play(Create(m4), run_time=0.5)
        self.degrau("B2-3.4", "x = (F₀/2mω₀) t sen ω₀t")

        # Gatilho 4 (B2-3.p1): "cresce em linha reta" — envelope tracejado ± 6,3 cm/s · t e traço novo
        self.b()
        ts_ = np.linspace(0, 6.5, 40)
        envl = VGroup(pct(QX + ts_, QY + 6.325 * ts_ * SYc, WH, w=2.0, op=0.75), pct(QX + ts_, QY - 6.325 * ts_ * SYc, WH, w=2.0, op=0.75))
        tr.segs = [(self.tc(), 0.0, 1.0, math.inf)]
        self.add(envl)
        self.play(*E(envl, ritmo=0.4), run_time=1.0)

        # Gatilho 5 (B2-3.5): 0,40/(2·0,50·6,32) → = 0,063 m/s = 6,3 cm/s
        self.b()
        q5 = col(4, [(r"\dfrac{F_0}{2m\omega_0}", [FC, FC, WH, WH, MAS, VEL, VEL]), ("=", WH),
                                       (r"\dfrac{0{,}40}{2\cdot 0{,}50\cdot 6{,}32}", None)])
        q5.shift(DOWN * (q5.get_center()[1] - (-1.3)))
        q6 = col(5, [("=0{,}063", WH), (r"\ \mathrm{m/s}", WH), ("=", WH), ("6{,}3", X), (r"\ \mathrm{cm/s}", X)])
        q6.shift(DOWN * (q6.get_center()[1] - (-2.45)))
        self.esc(q5, reserva=1.4)
        self.esc(q6)
        self.degrau("B2-3.5", "F₀/2mω₀ = 0,40/(2·0,50·6,32) = 0,063 m/s = 6,3 cm/s")

        # Gatilho 6 (B2-3.p2): "fora do ritmo" — batimento, ω = 5 do repouso, sem atrito (~5 s)
        self.b()
        ig5 = integ(W_BAT, b=0.0, tmax=20.0, nome="B2-3 batimento b=0 ω=5")
        rb = tx("FORA DO RITMO", QX + 5.2, QY + 1.75, size=16, cor=VEL)
        self.play(FadeOut(envl), run_time=0.3)
        self.remove(envl)
        st["f"] = lambda t: ig5.x(t) * 100
        tr.segs = [(self.tc(), 0.0, 1.0, math.inf)]
        self.rotulos(rb, ritmo=0.45)

        # Gatilho 7 (B2-3.p3): "se o crescimento não para nunca" — volta o traço linear
        self.b()
        self.play(FadeOut(rb), run_time=0.3)
        self.remove(rb)
        st["f"] = lin
        tr.segs = [(self.tc(), 0.0, 1.0, math.inf)]
        self.add(envl)
        self.play(*E(envl, ritmo=0.4), run_time=0.8)
        self.ate_t(min(self.alvo / FPS - 0.4, self.t + 6.6))
        self.marca("09_B2-3_cresce_linear")
        self.encerra(rt=0.4)
