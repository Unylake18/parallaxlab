"""yt_0090 · PB1 = B1-1 a corda de contas de verdade (lupa) · B1-2 tenta uma senoide · B1-3 a relação de dispersão ·
B1-4 a velocidade de fase depende de λ (alvos 05–08). Palco estreito: 3,0 m de x = −7,0 a −0,6 u, eixo y = 1,5, ampliado 4×."""
from p90 import *  # noqa: F401,F403
from p90 import _base_y, _nglifos  # noqa: F401

LAM_R1 = 0.8
K_R1 = 2 * math.pi / LAM_R1
LEG_B11 = "VISTA DE CIMA · MESA LISA · FIO LEVE, MASSA NAS CONTAS · AMPLIADO 4×"
LUPA_C, LUPA_R = (-3.8, -1.35), 1.8


def forma_b11(xs):
    xs = np.asarray(xs, float)
    return 0.06 * np.sin(2 * math.pi * xs / 1.6) * np.exp(-((xs - 1.5) / 1.4) ** 2)


class FaseR1(Motor):
    """Senoide λ = 0,80 m do R1: anda como corda lisa (ω = v k) até 'vira', depois com o ω(k) da cadeia (fase contínua)."""

    def __init__(self, t_vira=1e9):
        super().__init__(None)
        self.t_vira = t_vira
        self.xb = np.round(np.arange(0.0, 3.0 + 1e-9, 0.02), 6)

    def em(self, t):
        wl, wc_ = V * K_R1, float(wc(K_R1))
        ph = wl * t if t <= self.t_vira else wl * self.t_vira + wc_ * (t - self.t_vira)
        y = AMP * np.cos(K_R1 * self.xb - ph)
        return self.xb, y, [], np.zeros_like(y)


class PB1(C90P):
    ANTES = TITULOS["R1"]

    def corpo(self):
        t0 = rel_de("PA", ANC["R1"]["dur"])
        print(f"[rel-ini] PB1 corda continua do R1 em t = {t0:.4f} s")
        self.rel = Relogio(self, t=t0).liga()
        self.fr1 = FaseR1()
        self.mot = mot_troca(self.fr1)
        self.cad = Cadeia(self, ESTREITO, self.mot, self.rel, lisa=True, mf=0, nome="B1 cadeia")
        self.mini = cartao_em(mini=True)
        self.add(self.cad, self.mini)
        self.persiste(self.cad, self.mini)
        self.b11()
        self.b12()
        self.b13()
        self.b14()

    # ═══════════════════ B1-1 · A CORDA DE CONTAS DE VERDADE (alvo 05) ═══════════════════
    def b11(self):
        self.an("B1-1")
        cad = self.cad
        # B1-1.p1 · o fio afina e as contas engordam (a massa vai para as contas)
        self.b()
        self.fr1.t_vira = self.rel()
        lg = leg(LEG_B11, -7.6, -3.42)
        self.titulo(TITULOS["B1-1"], rt=1.0, extra=(cad.mf.animate(rate_func=smooth).set_value(1.0),))
        self.rotulos(lg, ritmo=0.35)
        self.degrau("B1-1.p1", "a corda lisa vira cadeia: fio 2,2 → 1,5 px, contas 0,05 → 0,09 u com borda rosa")
        # B1-1.1 · μ = m/a (chave a e rótulo m)
        self.b()
        ytop = ESTREITO.y + ESTREITO.sy * AMP + 0.24
        xa0, xa1 = float(cad.X(0.5)), float(cad.X(0.6))
        ch = VGroup(VMobject().set_points_as_corners([P3(xa0, ytop - 0.12), P3(xa0, ytop), P3(xa1, ytop), P3(xa1, ytop - 0.12)]).set_stroke(GEO, 1.6))
        ra = rot_m([("a=0{,}10\\,\\mathrm{m}", GEO)], (xa0 + xa1) / 2, ytop + 0.12, size=19, ha="center")
        rm = rot_m([("m=0{,}20\\,\\mathrm{kg}", MAS)], float(cad.X(2.5)), ESTREITO.y - ESTREITO.sy * AMP - 0.42, size=19, ha="center")
        an_m = cad.anel(2.5, MAS, 1.4)
        self.play(Create(ch), Create(an_m), run_time=0.5)
        self.rotulos(ra, rm, ritmo=0.4)
        L1 = Lc([mu_, "=", m_, "/", a_, r"=0{,}20/0{,}10=2{,}0\,\mathrm{kg/m}"], LIN[0])
        self.escs(L1, rmax=1.8)
        self.degrau("B1-1.1", "μ = m/a = 0,20/0,10 = 2,0 kg/m")
        # B1-1.p2 · a lupa abre (a corda congela numa forma suave)
        self.b()
        forma = mot_func(lambda xs, t: forma_b11(xs), cad.xb)
        self.mot.usa(forma, self, rt=1.0)
        self.play(FadeOut(an_m), run_time=0.4)
        an_m.clear_updaters()
        self.remove(an_m)
        self.wait(0.6)
        cx, cy = LUPA_C
        lupa = Circle(radius=LUPA_R).set_fill(LUPA_F, 1).set_stroke(GEO, 1.6).move_to(P3(cx, cy))
        lupa.set_z_index(10)
        pj = cad.conta_pt(1.5)
        anj = Circle(radius=ESTREITO.r + 0.12).set_stroke(GEO, 1.3).move_to(pj)
        lig = Line(pj + DOWN * (ESTREITO.r + 0.12), P3(cx, cy + LUPA_R), stroke_width=1.0, color=GEO).set_stroke(opacity=0.5)
        self.play(Create(anj), run_time=0.4)
        self.play(Create(lig), GrowFromCenter(lupa), run_time=0.7)
        P_ = [P3(cx - 0.10 + 1.35 * a, cy + 1.35 * b + 0.05) for a, b in ((-1.0, -0.45), (0.0, 0.25), (1.0, -0.05))]
        fio = VMobject().set_points_as_corners(P_).set_stroke(STEEL, 2.4).set_z_index(11)
        bs = VGroup(*[Circle(radius=0.12).set_fill(WH, 1).set_stroke(MAS, 1.8).move_to(p).set_z_index(12) for p in P_])
        lj = VGroup(rot_m([("j-1", WH)], P_[0][0], P_[0][1] + 0.27, size=19, ha="center"),
                    rot_m([("j", WH)], P_[1][0], P_[1][1] + 0.24, size=19, ha="center"),
                    rot_m([("j+1", WH)], P_[2][0] + 0.30, P_[2][1] + 0.27, size=19, ha="center"))
        for m in lj:
            m.set_z_index(13)
        self.play(Create(fio), LaggedStart(*[GrowFromCenter(b) for b in bs], lag_ratio=0.25), run_time=0.9)
        self.rotulos(*lj, ritmo=0.4)
        u1 = (P_[2] - P_[1]) / np.linalg.norm(P_[2] - P_[1])
        u0 = (P_[0] - P_[1]) / np.linalg.norm(P_[0] - P_[1])
        F1 = SetaF(P_[1], P_[1] + 0.62 * u1, FC, w=2.6, ponta=0.15, larg=0.12).set_z_index(14)
        F0 = SetaF(P_[1], P_[1] + 0.62 * u0, FC, w=2.6, ponta=0.15, larg=0.12).set_z_index(14)
        rF1 = rot_m([FT_], P_[1][0] + 0.50, P_[1][1] + 0.16, size=19, ha="center")
        rF0 = rot_m([FT_], P_[1][0] - 0.72, P_[1][1] + 0.06, size=19, ha="center")
        for m in (rF1, rF0):
            m.set_z_index(14)
        self.play(Create(F1), Create(F0), run_time=0.6)
        self.rotulos(rF1, rF0, ritmo=0.4)
        h0 = tracejado((P_[0][0], P_[0][1]), (P_[1][0], P_[0][1]), GEO, 1.2, 0.8, dash=0.07).set_z_index(11)
        v0 = Line(P3(P_[1][0], P_[0][1]), P_[1], stroke_width=2.4, color=X).set_z_index(11)
        h1 = tracejado((P_[1][0], P_[1][1]), (P_[2][0], P_[1][1]), GEO, 1.2, 0.8, dash=0.07).set_z_index(11)
        v1 = Line(P3(P_[2][0], P_[1][1]), P_[2], stroke_width=2.4, color=X).set_z_index(11)
        rd0 = rot_m([yj_, "-", ("y_{j-1}", X)], P_[1][0] + 0.14, P_[0][1] + 0.34, size=18, ha="left")
        rd1 = rot_m([("y_{j+1}", X), "-", yj_], P_[2][0] - 0.38, P_[2][1] - 0.62, size=18, ha="center")
        ra_l = rot_m([a_], (P_[0][0] + P_[1][0]) / 2, P_[0][1] - 0.30, size=19, ha="center")
        for m in (rd0, rd1, ra_l):
            m.set_z_index(14)
        self.play(Create(h0), Create(v0), Create(h1), Create(v1), run_time=0.7)
        self.rotulos(rd0, rd1, ra_l, ritmo=0.4)
        self.lupa = VGroup(lupa, fio, bs, lj, F1, F0, rF1, rF0, h0, v0, h1, v1, rd0, rd1, ra_l)
        self.degrau("B1-1.p2", "a lupa abre: j−1, j, j+1, F_T nos dois fios, triângulo (cateto a GEO, desnível laranja)")
        # B1-1.2 · sen θ ≈ tg θ = DESNÍVEL / a (o desnível e o a voam do triângulo)
        self.b()
        L2 = Lc([(r"\mathrm{sen}\,\theta\approx\mathrm{tg}\,\theta=", WH), ("@DESNÍVEL", X), ("/", WH), a_], LIN[1])
        gl = glifos(L2)
        n0 = _nglifos(r"\mathrm{sen}\,\theta\approx\mathrm{tg}\,\theta=", M_COL)
        nd = len(glifos(L2[1]))
        voos = [(rd0, list(range(n0, n0 + nd))), (ra_l, [len(gl) - 1])]
        self.escreve(L2, voos=voos, ritmo=min(1.6, self.ritmo_ate(L2, extra_t=0.9)), nota="desnível e a do triângulo")
        self.degrau("B1-1.2", "sen θ ≈ tg θ = desnível / a")
        # B1-1.3 · F_y com as duas parcelas (componentes verticais na lupa)
        self.b()
        cy1, cy0 = -0.62 * u1[1] * -1, -0.62 * u0[1] * -1
        V1 = SetaF(P_[1] + RIGHT * 0.20, P_[1] + RIGHT * 0.20 + UP * 0.95 * u1[1], KM, w=1.6, ponta=0.11, larg=0.09).set_z_index(14)
        V0 = SetaF(P_[1] + LEFT * 0.117, P_[1] + LEFT * 0.117 + UP * 0.95 * u0[1], KM, w=1.6, ponta=0.11, larg=0.09).set_z_index(14)
        self.play(Create(V1), Create(V0), run_time=0.6)
        L3 = Lc([("F_y", FC), "=", FT_, "(", ("y_{j+1}", X), "-", yj_, ")", "/", a_, "-", FT_, "(", yj_, "-", ("y_{j-1}", X), ")", "/", a_], LIN[2])
        self.escs(L3, rmax=1.8)
        self.degrau("B1-1.3", "F_y = F_T(y_{j+1} − y_j)/a − F_T(y_j − y_{j−1})/a")
        # B1-1.4 · Newton: glyph map junta as parcelas (moldura turquesa)
        self.b()
        L4 = Lc([m_, (r"\ddot y_j", ACC), "=", "(", FT_, "/", a_, ")(", ("y_{j+1}", X), "-2", yj_, "+", ("y_{j-1}", X), ")"], LIN[3])
        self.gmA("B1-1.3→1.4", L3, L4, rt=1.3, copia=True)
        self.mold4 = self.moldura_de(L4)
        self.L4 = L4
        self.degrau("B1-1.4", "m ÿ_j = (F_T/a)(y_{j+1} − 2y_j + y_{j−1})")
        self.marca_fim("05_B1-1_conta_j", antes=1.0)
        self.fecha_ancora(keep=(self.cad, self.mini, L4, self.mold4))

    # ═══════════════════ B1-2 · TENTA UMA SENOIDE (alvo 06) ═══════════════════
    def b12(self):
        self.an("B1-2")
        cad = self.cad
        Y0, P = 2.25, 0.66
        yl = [Y0 - i * P for i in range(9)]
        # B1-2.1 · a equação sobe para o slot de cima; a cadeia faz uma senoide λ = 0,40 m
        self.b()
        L4, mo = self.L4, self.mold4
        g4 = VGroup(L4, mo)
        dy = 3.15 - _base_y(L4)
        self.mot.usa(mot_seno(0.40, xs=cad.xb), self, rt=1.0)
        k04_ = 2 * math.pi / 0.40
        w04_ = float(wc(k04_))
        gd = Guia(cad, lambda xs, t: AMP * np.cos(k04_ * xs - w04_ * t))
        self.add(gd)
        L1 = Lc([yj_, "=", A_, r"\cos(", k_, "x_j-", om_, "t)", r",\quad x_j=j", a_], yl[0])
        self.play(g4.animate.shift(UP * dy), run_time=0.5)
        aneis = VGroup(*[cad.anel(x, GEO, 1.0, dr=0.10) for x in (1.4, 1.5, 1.6)])
        self.titulo_e(TITULOS["B1-2"], L1, reserva=1.6)
        lg = linha([la_, ("@ = 0,40 m · QUATRO CONTAS POR COMPRIMENTO DE ONDA", GEO)], size=17, tsize=12.0)
        xb0, xb3 = float(cad.X(0.8)), float(cad.X(1.1))          # 4 contas consecutivas: x = 0,8; 0,9; 1,0; 1,1 m
        yb_ = ESTREITO.y - ESTREITO.sy * AMP - 0.30
        brk = chave_h(xb0 - 0.12, xb3 + 0.12, yb_, ANG, para_baixo=True, h=0.16, w=2.0)
        brk.set_z_index(6)
        poe_em(lg, (xb0 + xb3) / 2, yb_ - 0.52, "center")
        lg._coluna = False
        for x in lg:
            x._legenda, x._mini_cartao, x._coluna = True, True, False
        self.play(*[Create(a) for a in aneis], Create(brk), run_time=0.5)
        self.rotulos(lg, ritmo=0.35)
        self.degrau("B1-2.1", "y_j = A cos(k x_j − ωt), x_j = j a")
        # B1-2.2
        self.b()
        L2 = Lc([("y_{j\\pm1}", X), "=", A_, r"\cos(", k_, r"x_j\pm", k_, a_, "-", om_, "t)"], yl[1])
        self.escs(L2, rmax=1.8)
        self.degrau("B1-2.2", "y_{j±1} = A cos(k x_j ± k a − ωt)")
        # B1-2.3 · soma = 2 cos(ka) y_j (identidade ao lado)
        self.b()
        L3 = Lc([("y_{j+1}", X), "+", ("y_{j-1}", X), r"=2\cos(", k_, a_, r")\cdot", yj_], yl[2])
        idt = rot_m([(r"\leftarrow\ \cos(P+Q)+\cos(P-Q)=2\cos P\cos Q", WH)], L3.get_right()[0] + 0.25, yl[2], size=17)
        self.escs(L3, rmax=1.6, reserva=2.6)
        self.rotulos(idt, ritmo=0.5)
        self.degrau("B1-2.3", "y_{j+1} + y_{j−1} = 2 cos(ka) · y_j (identidade da soma de cossenos)")
        # B1-2.4
        self.b()
        L4b = Lc([(r"\ddot y_j", ACC), "=-", (r"\omega^2", VEL), yj_], yl[3])
        self.escs(L4b, rmax=1.8)
        self.degrau("B1-2.4", "ÿ_j = −ω² y_j")
        # B1-2.5 · substituição: os termos voam das linhas de cima; y_j dos dois lados
        self.b()
        L5 = Lc(["-", m_, (r"\omega^2", VEL), yj_, "=", "(", FT_, "/", a_, r")(2\cos", k_, a_, "-2)", yj_], yl[4])
        self.voaA(L5, [L4b, L4, L3], nota="substituição na equação da conta")
        g5 = glifos(L5)
        n_a = _nglifos("-m", M_COL) + _nglifos(r"\omega^2", M_COL)
        n_y = _nglifos("y_j", M_COL)
        iy1 = list(range(n_a, n_a + n_y))
        iy2 = list(range(len(g5) - n_y, len(g5)))
        rs = VGroup(risco(L5, iy1), risco(L5, iy2))
        self.wait(max(0.3, min(2.0, (self.tb() - self.t) * 0.3)))
        self.play(Create(rs[0]), Create(rs[1]), run_time=0.6)
        self.degrau("B1-2.5", "−m ω² y_j = (F_T/a)(2 cos ka − 2) y_j (y_j cancela)")
        # B1-2.6 · ω² isolado (glyph map: −m atravessa)
        self.b()
        L6 = Lc([(r"\omega^2", VEL), "=", "2", FT_, "/(", m_, a_, r")\,(1-\cos", k_, a_, ")"], yl[5])
        self.gmA("B1-2.5→2.6", L5, L6, rt=1.3, copia=True)
        self.degrau("B1-2.6", "ω² = (2F_T/(m a))(1 − cos ka)")
        # B1-2.7 · arco metade
        self.b()
        L7 = Lc([r"1-\cos", k_, a_, r"=2\,\mathrm{sen}^2(", k_, a_, "/2)"], yl[6])
        self.escs(L7, rmax=1.8)
        self.degrau("B1-2.7", "1 − cos ka = 2 sen²(ka/2)")
        # B1-2.8 · ω = 2ω₀ sen(ka/2) (moldura turquesa) + ω₀ = √(F_T/(m a)) = √(2,0/0,020) = 10 rad/s
        self.b()
        L8 = Lc([om_, "=2", om0_, (r"\,\mathrm{sen}(", WH), k_, a_, "/2)"], yl[7])
        L9 = Lc([om0_, "=", CP(r"\sqrt{\frac{F_T}{ma}}", regras=(("F", FC), ("T", FC), ("m", MAS), ("a", GEO))), "=",
                 (r"\sqrt{\frac{2{,}0}{0{,}020}}", WH), r"=10\,\mathrm{rad/s}"], yl[8] - 0.16)
        r = self.ritmo_ate(L8, L9, extra_t=0.8)
        self.pena(L8, ritmo=r)
        self.L8, self.mold8 = L8, self.moldura_de(L8)
        self.pena(L9, ritmo=r)
        self.degrau("B1-2.8", "ω = 2ω₀ sen(ka/2); ω₀ = √(F_T/(m a)) = √(2,0/0,020) = 10 rad/s")
        self.marca_fim("06_B1-2_senoide_cadeia", antes=1.0)
        self.fecha_ancora(keep=(self.cad, self.mini, L8, self.mold8))

    # ═══════════════════ B1-3 · A RELAÇÃO DE DISPERSÃO (alvo 07) ═══════════════════
    def b13(self):
        self.an("B1-3")
        cad = self.cad
        Y0, P = 2.0, 0.7
        yl = [Y0 - i * P for i in range(8)]
        pn = PainelWK()
        self.pn = pn
        kt = ValueTracker(0.0)
        arco = pn.arco(lambda: kt.get_value())
        cur = cursor_k(pn, lambda: kt.get_value())
        # B1-3.1 · o cursor k traça o arco
        self.b()
        g8 = VGroup(self.L8, self.mold8)
        dy = 3.15 - _base_y(self.L8)
        L1 = Lc([om_, "(", k_, ")", ("@  RELAÇÃO DE DISPERSÃO", WH)], yl[0])
        self.play(g8.animate.shift(UP * dy), run_time=0.5)
        self.titulo_e(TITULOS["B1-3"], L1, extra=tuple(pn.entra(ritmo=0.25)))
        self.add(arco, cur)
        lg = leg("VISTA DE CIMA · MESA LISA · AMPLIADO 4×", -7.6, -0.18)
        self.rotulos(lg, ritmo=0.35)
        self.play(kt.animate(rate_func=smooth).set_value(KPI), run_time=max(1.2, min(7.0, self.tb() - self.t - 0.9)))
        cur.clear_updaters()
        self.remove(cur)
        self.degrau("B1-3.1", "ω(k): relação de dispersão (arco traçado pelo cursor)")
        # B1-3.2 · a reta da corda lisa nasce da origem
        self.b()
        reta = pn.reta_lisa()
        self.play(Create(reta), run_time=1.4)
        rr = rot_m([om_, "=", v_, k_], float(pn.kx(7.5)), float(pn.wy(17.5)), size=19)
        self.rotulos(rr, ritmo=0.4)
        L2 = Lc([("@CORDA LISA: ", WH), om_, "=", v_, k_, ("@ (RETA)", WH)], yl[1])
        self.escs(L2, rmax=1.8)
        self.degrau("B1-3.2", "corda lisa: ω = v k (reta)")
        # B1-3.3 · o teto: ziguezague parado (λ = 0,20 m), chave lima λ = 2a
        self.b()
        teto = pn.teto()
        pt = Dot(pn.P(KPI, 20), radius=0.075, color=VEL).set_z_index(8)
        self.play(Create(teto), run_time=0.7)
        self.play(GrowFromCenter(pt), run_time=0.3)
        self.mot.usa(mot_seno(0.20, xs=cad.xb), self, rt=1.0)
        yt = ESTREITO.y + ESTREITO.sy * AMP + 0.30
        x0c, x1c = float(cad.X(1.0)), float(cad.X(1.2))
        chl = VMobject().set_points_as_corners([P3(x0c, yt - 0.12), P3(x0c, yt), P3(x1c, yt), P3(x1c, yt - 0.12)]).set_stroke(LIMA, 1.6)
        rl = rot_m([la_, "=2", a_, r"=0{,}20\,\mathrm{m}"], (x0c + x1c) / 2, yt + 0.13, size=19, ha="center")
        self.wait(0.6)
        self.play(Create(chl), run_time=0.4)
        self.rotulos(rl, ritmo=0.4)
        L3 = Lc([om_, r"\leq2", om0_, r"=20\,\mathrm{rad/s},\ \ ", la_, r"\geq2", a_, r"=0{,}20\,\mathrm{m}"], yl[2])
        self.escs(L3, rmax=1.8)
        self.degrau("B1-3.3", "ω ≤ 2ω₀ = 20 rad/s; λ ≥ 2a = 0,20 m (ziguezague parado)")
        # B1-3.4 · lupa retangular no começo do gráfico; a cadeia vai para λ = 2,0 m
        self.b()
        self.play(FadeOut(chl), FadeOut(rl), run_time=0.4)
        self.remove(chl, rl)
        self.mot.usa(mot_seno(2.0, xs=cad.xb), self, rt=1.2)
        r0 = Rectangle(width=float(pn.kx(5.0) - pn.kx(0)) + 0.1, height=float(pn.wy(5.6) - pn.wy(0)) + 0.1).set_stroke(GEO, 1.4).set_fill(opacity=0)
        r0.move_to(P3((float(pn.kx(0)) + float(pn.kx(5.0))) / 2, (float(pn.wy(0)) + float(pn.wy(5.6))) / 2))
        ix0, iy0, iw, ih = -3.05, -2.85, 1.95, 1.15
        ins = RoundedRectangle(corner_radius=0.06, width=iw, height=ih).set_fill(LUPA_F, 1).set_stroke(GEO, 1.4)
        ins.move_to(P3(ix0 + iw / 2, iy0 + ih / 2)).set_z_index(9)
        kk = np.linspace(0, 5.0, 80)
        sxi, syi = (iw - 0.2) / 5.0, (ih - 0.2) / 5.6
        ca = pc(ix0 + 0.1 + kk * sxi, iy0 + 0.1 + wc(kk) * syi, VEL, w=3.0).set_z_index(10)
        cr_ = DashedLine(P3(ix0 + 0.1, iy0 + 0.1), P3(ix0 + 0.1 + 5.0 * sxi, iy0 + 0.1 + 5.0 * syi), dash_length=0.09,
                         stroke_width=1.6, color=WH).set_stroke(opacity=0.85).set_z_index(10)
        l1 = Line(r0.get_corner(UR), ins.get_corner(UL), stroke_width=0.9, color=GEO).set_stroke(opacity=0.5)
        l2 = Line(r0.get_corner(DR), ins.get_corner(DL), stroke_width=0.9, color=GEO).set_stroke(opacity=0.5)
        self.play(Create(r0), run_time=0.5)
        self.play(Create(l1), Create(l2), GrowFromCenter(ins), run_time=0.6)
        self.play(Create(ca), Create(cr_), run_time=1.0)
        L4 = Lc([k_, a_, r"\ll1:\ \mathrm{sen}(", k_, a_, r"/2)\approx", k_, a_, "/2"], yl[3])
        self.escs(L4, rmax=1.8)
        self.degrau("B1-3.4", "ka ≪ 1: sen(ka/2) ≈ ka/2")
        # B1-3.5 · ω ≈ ω₀ a k; ω₀ a = √(F_T/(m a))·a = √(F_T/μ) = v (sublinha; o a entra na raiz)
        self.b()
        L5 = Lc([om_, r"\approx", om0_, a_, r"\cdot", k_], yl[4])
        L6a = Lc([om0_, a_, "=", RZ([FT_, "/(", m_, a_, ")"]), r"\cdot", a_, "="], yl[5])
        L6b = Fm([RZ([FT_, "/", mu_]), "=", v_])
        poe(L6b, yl[5], L6a.get_right()[0] + 0.12)
        r = self.ritmo_ate(L5, L6a, L6b, extra_t=1.2)
        self.pena(L5, ritmo=r)
        self.pena(L6a, ritmo=r)
        self.voaA(L6b, [L6a], ritmo=r, nota="o a entra na raiz; m/a vira μ")
        self.degrau("B1-3.5", "ω ≈ ω₀ a · k; ω₀ a = √(F_T/(m a))·a = √(F_T/μ) = v")
        # B1-3.6 · λ ≫ a: a cadeia vira a corda lisa
        self.b()
        L7 = Lc([la_, r"\gg", a_, ":", ("@  A CADEIA VIRA A CORDA LISA", TURQ)], yl[6])
        self.escs(L7, rmax=1.8)
        self.degrau("B1-3.6", "λ ≫ a: a cadeia vira a corda lisa")
        self.marca_fim("07_B1-3_relacao_dispersao", antes=1.0)
        arco.clear_updaters()
        self.arco, self.reta, self.teto_ = arco, reta, teto
        self.fecha_ancora(keep=(self.cad, self.mini, self.L8, self.mold8, pn, arco, reta, teto))

    # ═══════════════════ B1-4 · A VELOCIDADE DE FASE DEPENDE DE λ (alvo 08) ═══════════════════
    def b14(self):
        self.an("B1-4")
        cad, pn = self.cad, self.pn
        Y0, P = 2.0, 0.75
        yl = [Y0 - i * P for i in range(6)]
        st = {"lam": 2.0, "x0": 0.3, "t0": self.rel(), "on": False}

        def guia_f(xs, t):
            k = 2 * math.pi / st["lam"]
            return AMP * np.cos(k * xs - float(wc(k)) * t)
        guia = Guia(cad, lambda xs, t: guia_f(xs, t))
        amb = Circle(radius=ESTREITO.r + 0.075).set_stroke(ANG, 2.4).set_fill(opacity=0)
        amb.set_z_index(30)
        lisa = DashedLine(ORIGIN, UP, dash_length=0.08, dashed_ratio=0.5).set_stroke(WH, 1.4, 0.8)
        rlisa = tg("CORDA LISA · 1,0 m/s", 0, 0, size=12.0, cor=WH)
        TL = 2.6

        def ciclo():
            t = self.rel()
            u = (t - st["t0"]) % TL
            tb = t - u
            k = 2 * math.pi / st["lam"]
            w = float(wc(k))
            # crista (da guia) mais perto de x0 no começo do ciclo, seguida com v_φ; a linha da corda lisa parte dela a 1,0 m/s
            ph0 = w * tb
            n = round((k * st["x0"] - ph0) / (2 * math.pi))
            xc0 = (ph0 + 2 * math.pi * n) / k
            return u, xc0 + w / k * u, xc0 + V * u
        ys_g = ESTREITO.y

        def up_guia(m):
            m.al.set_value(1.0 if st["on"] else 0.0)

        def op_c(u):
            return float(min(1.0, u / 0.2, (TL - u) / 0.2))

        def up_amb(m):
            u, xa, xl = ciclo()
            if not st["on"] or xa > 3.0:
                m.set_opacity(0)
                return
            ib = int(np.argmin(np.abs(cad.xb - xa)))
            m.move_to(P3(float(cad.X(cad.xb[ib])), float(cad.Y(cad.ult[5][ib])))).set_stroke(ANG, 2.4, op_c(u))
            if getattr(self, "_em_play", False):
                q = int(round(self.tc() * FPS))
                if self._din_q.get("b14a") != q:
                    self._din_q["b14a"] = q
                    self.log_din.append(("b14", self.lote, self._aid, q, st["lam"], r4(self.rel(), 5), r4(xa, 5), r4(xl, 5)))

        def up_lisa(m):
            u, xa, xl = ciclo()
            if not st["on"] or xl > 3.0:
                m.set_stroke(opacity=0)
                return
            X_ = float(cad.X(xl))
            m.put_start_and_end_on(P3(X_, ys_g - 0.62), P3(X_, ys_g + 0.78))
            m.set_stroke(WH, 1.4, 0.8 * op_c(u))

        def up_rl(m):
            u, xa, xl = ciclo()
            if not st["on"] or xl > 3.0:
                m.set_opacity(0)
                return
            m.move_to(P3(float(cad.X(xl)), ys_g + 0.98))
            m.set_opacity(op_c(u))
        guia.add_updater(up_guia)
        amb.add_updater(up_amb)
        lisa.add_updater(up_lisa)
        rlisa.add_updater(up_rl)
        for m in (guia, amb, lisa, rlisa):
            m.update()
        k04 = 2 * math.pi / 0.40
        sec = Line(pn.P(0, 0), pn.P(k04, float(wc(k04))), stroke_width=2.2, color=ANG).set_z_index(6)
        spt = Dot(pn.P(k04, float(wc(k04))), radius=0.075, color=ANG).set_z_index(7)
        # B1-4.1 · v_φ = ω/k: a reta âmbar da origem ao ponto (λ = 0,40 m)
        self.b()
        L1 = Lc([vf_, "=", om_, "/", k_, "=2", om0_, (r"\,\mathrm{sen}(", WH), k_, a_, "/2)/", k_], yl[0])
        self.titulo_e(TITULOS["B1-4"], L1, extra=(Create(sec),))
        self.play(GrowFromCenter(spt), run_time=0.3)
        st["on"], st["t0"] = True, self.rel()
        self.add(guia, lisa, amb, rlisa)
        self.degrau("B1-4.1", "v_φ = ω/k = 2ω₀ sen(ka/2)/k (inclinação da reta da origem)")
        rotk = {}

        def lin_fase(lam_tex, num, den, res, y):
            pares = [la_, "=" + lam_tex + r"\,\mathrm{m}", r"\ \rightarrow\ ", vf_, "=", num, "/", den, r"\approx" + res + r"\,\mathrm{m/s}"]
            n = [_nglifos(p if isinstance(p, str) else p[0], M_COL) for p in pares]
            cum = np.cumsum([0] + n)
            return Lc(pares, y), list(range(int(cum[5]), int(cum[6]))), list(range(int(cum[7]), int(cum[8])))

        def troca(lam, ks, ws, i):
            k = 2 * math.pi / lam
            w = float(wc(k))
            st["lam"], st["t0"] = lam, self.rel()
            self.mot.usa(mot_seno(lam, xs=cad.xb), self, rt=0.8)
            nsec = Line(pn.P(0, 0), pn.P(k, w), stroke_width=2.2, color=ANG).set_z_index(6)
            self.play(Transform(sec, nsec), spt.animate.move_to(pn.P(k, w)), run_time=0.7)
            # números do painel em Space Grotesk: ω ao lado do ponto, k sob o eixo (15,7 é a própria marca)
            rw = ta(ws, 14, WH, bold=False, minimo=17.0)
            poe_em(rw, float(pn.kx(k)) - 0.12, float(pn.wy(w)) + 0.14, "right")
            rw._coluna = False
            if abs(k - KPI / 2) < 0.05:
                rk = pn.marcas[1]
                self.rotulos(rw, ritmo=0.35)
            else:
                rk = ta(ks, 14, WH, bold=False, minimo=17.0).move_to(P3(float(pn.kx(k)), pn.oy - 0.30))
                rk._coluna = False
                rotk[i] = rk
                self.rotulos(rw, rk, ritmo=0.35)
            rotk[f"w{i}"] = rw
            return rw, rk
        # B1-4.2 · λ = 2,0 m
        self.b()
        rw, rk = troca(2.0, "3,14", "3,13", 2)
        L2, inum, iden = lin_fase("2{,}0", "3{,}13", "3{,}14", "0{,}996", yl[1])
        self.escreve(L2, voos=[(rw, inum), (rk, iden)], ritmo=min(1.6, self.ritmo_ate(L2, extra_t=0.9)), nota="números do painel")
        self.degrau("B1-4.2", "λ = 2,0 m → v_φ = 3,13/3,14 ≈ 0,996 m/s")
        # B1-4.3 · λ = 0,40 m
        self.b()
        self.play(*[FadeOut(m) for m in (rotk.pop(2), rotk.pop("w2"))], run_time=0.3)
        rw, rk = troca(0.40, "15,7", "14,1", 3)
        L3, inum, iden = lin_fase("0{,}40", "14{,}1", "15{,}7", "0{,}90", yl[2])
        self.escreve(L3, voos=[(rw, inum), (rk, iden)], ritmo=min(1.6, self.ritmo_ate(L3, extra_t=0.9)), nota="números do painel")
        self.degrau("B1-4.3", "λ = 0,40 m → v_φ = 14,1/15,7 ≈ 0,90 m/s")
        # B1-4.4 · λ = 0,25 m
        self.b()
        self.play(FadeOut(rotk.pop("w3")), run_time=0.3)
        rw, rk = troca(0.25, "25,1", "19,0", 4)
        L4, inum, iden = lin_fase("0{,}25", "19{,}0", "25{,}1", "0{,}76", yl[3])
        self.escreve(L4, voos=[(rw, inum), (rk, iden)], ritmo=min(1.6, self.ritmo_ate(L4, extra_t=0.9)), nota="números do painel")
        self.degrau("B1-4.4", "λ = 0,25 m → v_φ = 19,0/25,1 ≈ 0,76 m/s")
        # B1-4.5 · dispersão (moldura turquesa) + ✗ no mini-cartão
        self.b()
        L5 = Lc([vf_, ("@ DEPENDE DE ", WH), la_, ("@: DISPERSÃO", WH)], yl[4])
        self.escs(L5, rmax=1.4, reserva=2.2)
        self.moldura_de(L5)
        x0, top, w, h = MINI
        xs_ = xis_vec(x0 + w - 0.26, top - 1.02 + 0.02, s=0.10, cor=ANG, w=3.0).set_z_index(27)
        self.play(Create(xs_), run_time=0.5)
        self.degrau("B1-4.5", "v_φ depende de λ: dispersão; ✗ âmbar na 2ª linha do mini-cartão")
        self.marca_fim("08_B1-4_velocidade_fase", antes=1.0)
        self.fecha_ancora(keep=())
        self.fecha_lote(self.rel())
