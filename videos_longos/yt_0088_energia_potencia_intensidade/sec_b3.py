"""yt_0088 · PB3 = B3-1 potência da senoide (alvo 13) · B3-2 a média do sen² é ½ (alvo 14) · B3-3 os números da bancada
(alvo 15) · B3-4 as alavancas da potência (alvos 16–17)."""
from a88 import *  # noqa: F401,F403
from a88 import _casa, _base_y  # noqa: F401
from sec_b2 import UT_F, ESC_U, vivo_u  # noqa: F401

PM_FORM = [PMED_, (r"=\frac{1}{2}\,", WH), mu_, (r"\,", WH), v_, (r"\,", WH), om_, ("^2", WH), A_, ("^2", WH)]
PX_FORM = [PMAX_, "=", mu_, (r"\,", WH), v_, (r"\,", WH), om_, ("^2", WH), A_, ("^2", WH)]


class EixoT:
    """Eixo de tempo (s) para reaproveitar CurvaX nos painéis P × t."""

    def __init__(self, ox, L_):
        self.m0, self.m1, self.ox = 0.0, float(L_), ox

    def X(self, xs):
        return self.ox + np.asarray(xs, float)

    def rel(self):
        return 0.0


class Onda:
    """Senoide com amplitude, k e ω animáveis e fase integrada (continuidade ao mudar ω)."""

    def __init__(self, cena, amp=1.0, kk=K1, ww=W1):
        self.c = cena
        self.amp, self.kk, self.ww, self.ph = ValueTracker(amp), ValueTracker(kk), ValueTracker(ww), ValueTracker(0.0)
        self.last = cena.tc()
        self.holder = VGroup()
        self.holder.add_updater(self.up)
        cena.add(self.holder, self.amp, self.kk, self.ww, self.ph)

    def up(self, m):
        t = self.c.tc()
        dt = t - self.last
        self.last = t
        self.ph.set_value(self.ph.get_value() + self.ww.get_value() * dt)

    def y(self, xs, t=None):
        return A1 * self.amp.get_value() * np.cos(self.kk.get_value() * np.asarray(xs, float) - self.ph.get_value())


class PB3(C88P):
    ANTES = TIT["B2-4"]

    def corpo(self):
        self.b31()
        self.b32()
        self.b33()
        self.b34()

    # ═══════════════════ B3-1 · A POTÊNCIA DA SENOIDE (alvo 13) ═══════════════════
    def b31(self):
        self.an("B3-1")
        col = Coluna(self, COL_YS)
        rel = Relogio(self, t=0.0).liga(de=0.0)
        cd = corda_padrao(self, y_reg, rel, nome="B3-1")
        lg = leg(LEG10, -7.0, -3.1)
        self.add(cd)
        self.titulo(TIT["B3-1"], rt=1.2, extra=(*nasce_corda(cd), caneta(pend_txt(lg), ritmo=0.3)))
        # B3-1.1
        self.b()
        L1 = Fm([y_, "=", A_, r"\cos"] + arg())
        col.escreve(L1, rmax=4.5)
        self.degrau("B3-1.1", "y = A cos(kx − ωt)")
        # B3-1.2
        self.b()
        L2a = Fm(dyx() + [("=-", WH), k_, A_] + sen())
        L2b = Fm(dyt() + [("=", WH), om_, A_] + sen())
        col.escreve(L2a, L2b, rmax=4.5)
        self.degrau("B3-1.2", "∂y/∂x = −kA sen(kx−ωt) · ∂y/∂t = ωA sen(kx−ωt)")
        # B3-1.3
        self.b()
        L3a = Fm([P_, "=-", FT_, ("(-", WH), k_, A_, (r"\,\mathrm{sen})(", WH), om_, A_, (r"\,\mathrm{sen})", WH)])
        L3b = Fm([(r"\ \ =", WH), FT_, (r"\,", WH), k_, om_, A_, ("^2", WH)] + sen("^2"))
        r_ = self.ritmo_ate(L3a, L3b, rmax=4.5)
        col._lugar(L3a)
        self.voaA(L3a, [L2a, L2b], ritmo=r_, nota="derivadas entram na potência")
        col._lugar(L3b)
        self.pena(L3b, ritmo=r_)
        self.degrau("B3-1.3", "P = −F_T (−kA sen)(ωA sen) = F_T k ω A² sen²")
        # B3-1.4
        self.b()
        L4 = Fm([FT_, (r"\,", WH), k_, "=", mu_, v_, ("^2\\cdot", WH), om_, "/", v_, "=", mu_, (r"\,", WH), v_, om_])
        col.escreve(L4, rmax=4.5)
        self.degrau("B3-1.4", "F_T k = μ v² · ω/v = μ v ω")
        # B3-1.5 · P(x,t) emoldurada
        self.b()
        L5 = Fm([P_, "(x,t)=", mu_, (r"\,", WH), v_, (r"\,", WH), om_, ("^2", WH), A_, ("^2", WH)] + sen("^2"))
        col.escreve(L5, rmax=3.0, reserva=2.0)
        mo = moldura(L5.get_left()[0] - 0.2, L5.get_center()[1] - 0.4, L5.get_right()[0] + 0.2, L5.get_center()[1] + 0.42)
        self.play(Create(mo), run_time=0.6)
        self.degrau("B3-1.5", "P(x,t) = μ v ω² A² sen²(kx−ωt) emoldurada")
        self.ate_t(self.alvo / FPS - 2.4)
        self.marca("13_B3-1_senoide")
        alvo_c = poe(L5.copy(), SLOT_Y, COLX).get_center()
        dv = alvo_c - L5.get_center()
        sai(self, *[m for m in col.items if m is not L5], rt=0.4)
        self.play(L5.animate.shift(dv), mo.animate.shift(dv), run_time=0.7)
        self.slot, self.slot_mo = L5, mo
        self.persiste(L5, mo)
        self.fecha_ancora(keep=(L5, mo), antes=0.45)

    # ═══════════════════ B3-2 · A MÉDIA DO SENO AO QUADRADO (alvo 14) ═══════════════════
    def b32(self):
        self.an("B3-2")
        col = Coluna(self, COL_SLOT)
        rel = Relogio(self, t=0.0).liga(de=0.0)
        cd = corda_padrao(self, y_reg, rel, nome="B3-2", yc=2.0)
        lg = leg(LEG10, -7.0, -3.3)
        an_ = cd.anel(0.0, CI)
        rma = linha([P_, ("@ NA MÃO ", WH), ("(x=0)", WH)], size=24, tsize=15.6)
        poe_em(rma, -6.4, 0.78, "left")
        rma._coluna = False
        OY, HH = -2.5, 2.0
        pan = Painel(-7.0, OY, 6.0, 2.5, hneg=0.0, rot_x="t", roty=((r"P/P_{\mathrm{m\acute{a}x}}", CI),),
                     marcas=tuple((i, str(i)) for i in range(1, 7)), marcas_y=((HH, "1"), (HH / 2, "½")))
        et = EixoT(-7.0, 6.0)
        c1t = ValueTracker(0.0)
        c2t = ValueTracker(0.0)
        c1 = CurvaX(et, lambda xs, t: np.sin(W1 * np.asarray(xs, float)) ** 2, OY, HH, CI, w=3.2, trk=c1t, n=361)
        c2 = CurvaX(et, lambda xs, t: np.cos(W1 * np.asarray(xs, float)) ** 2, OY, HH, GEO, w=1.5, trk=c2t, dash=False, n=361, op=0.6)
        ch = chave_sup(-7.0 + 0.5, -7.0 + 2.5, OY + HH + 0.3, VEL, w=2.2)
        rch = rot_m([("T", VEL), (r"=2{,}0\,\mathrm{s}", WH)], -7.0 + 2.9, OY + HH + 0.30, size=22, ha="left")
        self.add(cd)
        # B3-2.1 + p1 · a potência que a mão entrega
        self.b()
        L1 = Fm([P_, "(0,t)=", PMAX_, (r"\,\mathrm{sen}^2(", WH), om_, ("t)\\geq 0", WH)])
        col._lugar(L1)
        self.titulo_e(TIT["B3-2"], L1, ritmo=0.9, extra=(*nasce_corda(cd), *entra_painel(pan, ritmo=0.4), Create(an_), caneta(pend_txt(lg), ritmo=0.3)))
        self.rotulos(rma, ritmo=0.4)
        self.add(c1, c1t)
        self.play(c1t.animate(rate_func=linear).set_value(6.0), run_time=6.0)
        self.play(Create(ch), run_time=0.6)
        self.rotulos(rch, ritmo=0.5)
        self.degrau("B3-2.1", "P(0,t) = P_máx sen²(ωt) ≥ 0; cursor traça sen²; T = 2,0 s")
        # B3-2.2
        self.b()
        L2 = Fm(PX_FORM)
        col.escreve(L2, rmax=4.5)
        self.degrau("B3-2.2", "P_máx = μ v ω² A²")
        # B3-2.3
        self.b()
        L3 = Fm([(r"\mathrm{sen}^2+\cos^2=1\Rightarrow\langle\mathrm{sen}^2\rangle+\langle\cos^2\rangle=1", WH)])
        col.escreve(L3, rmax=4.5)
        self.degrau("B3-2.3", "sen² + cos² = 1 ⇒ médias somam 1")
        # B3-2.4 + p2 · cos² por cima e a faixa constante
        self.b()
        L4 = Fm([(r"\langle\mathrm{sen}^2\rangle=\langle\cos^2\rangle\Rightarrow\langle\mathrm{sen}^2\rangle=\frac{1}{2}", WH)])
        self.add(c2, c2t)
        col._lugar(L4)
        self.play(c2t.animate(rate_func=linear).set_value(6.0), caneta(pend_txt(L4), ritmo=1.2), run_time=6.0)
        self._reg_pena(L4)
        faixa = seg((-7.0, OY + HH), (-1.0, OY + HH), WH, 1.2, 0.85)
        self.play(Create(faixa), run_time=0.8)
        self.degrau("B3-2.4", "⟨sen²⟩ = ⟨cos²⟩ = ½; cos² tracejado e faixa constante")
        # B3-2.5 · linha do ½ e a fórmula de P_méd substitui a do slot
        self.b()
        meia = VGroup(*[tracejado((-7.0 + 0.25 + 0.5 * n + 0.15, OY + HH / 2), (-7.0 + 0.25 + 0.5 * (n + 1) - 0.15, OY + HH / 2), WH, 1.6, 0.9, dash=0.07) for n in range(11)])
        rme = Fm([(r"\frac{1}{2}", WH)], size=24, caneta=False)
        poe_em(rme, -0.75, OY + HH / 2 - 0.12, "left")
        rme._coluna = False
        self.play(Create(meia), run_time=0.8)
        L5 = Fm(PM_FORM)
        col.escreve(L5, rmax=4.5, reserva=2.8)
        dst = poe(L5.copy(), SLOT_Y, COLX)
        dv = dst.get_center() - L5.get_center()
        mo2 = moldura(dst.get_left()[0] - 0.2, SLOT_Y - 0.38, dst.get_right()[0] + 0.2, SLOT_Y + 0.42)
        self.play(FadeOut(self.slot), FadeOut(self.slot_mo), L5.animate.shift(dv), Create(mo2), run_time=1.0)
        self.remove(self.slot, self.slot_mo)
        col.libera(L5)
        self.slot, self.slot_mo = L5, mo2
        self.persiste(L5, mo2)
        self.degrau("B3-2.5", "P_méd = ½ μ v ω² A² (slot)")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("14_B3-2_media")
        self.fecha_ancora(keep=(L5, mo2), antes=0.45)

    # ═══════════════════ B3-3 · OS NÚMEROS DA BANCADA (alvo 15) ═══════════════════
    def b33(self):
        self.an("B3-3")
        col = Coluna(self, COL_SLOT)
        rel = Relogio(self, t=0.0).liga(de=0.0)
        cd = corda_padrao(self, y_reg, rel, nome="B3-3")
        lg = leg(LEG10, -7.0, -3.1)
        pan = painel_u_x(x1=-1.75)
        cT, tT = vivo_u(self, cd, UT_F, WH, w=3.2, trk=0.0)
        tp1 = {"t": None}

        def frac_m():
            if tp1["t"] is None:
                return 0.0
            t = rel() - tp1["t"]
            return (PMAXV / 2 * t - PMAXV / (4 * W1) * math.sin(2 * W1 * t)) / 0.5

        med = Medidor(-0.35, -1.5, 2.0, frac_m, cima=True)
        rm = [ta(s, 11, GEO, bold=False, minimo=17.0).move_to(P3(-0.35, 0.92 - 0.30 * i)) for i, s in enumerate(("ENTREGUE", "PELA MÃO"))]
        for r in rm:
            r._coluna = False
        self.add(cd, med)
        self.titulo(TIT["B3-3"], rt=1.2, extra=(*nasce_corda(cd), *entra_painel(pan, ritmo=0.4), caneta(pend_txt(lg), ritmo=0.3), *[caneta(pend_txt(r), ritmo=0.4) for r in rm]))
        self.add(cT, tT)
        # B3-3.1
        self.b()
        L1 = Fm([mu_, (r"\,", WH), v_, (r"=2{,}0\cdot 1{,}0=2{,}0\,\mathrm{kg/s}", WH)])
        col._lugar(L1)
        self.play(tT.animate(rate_func=linear).set_value(3.5), caneta(pend_txt(L1), ritmo=1.0), run_time=max(1.6, caneta(L1.copy(), ritmo=1.0).tot))
        self._reg_pena(L1)
        self.degrau("B3-3.1", "μ v = 2,0 · 1,0 = 2,0 kg/s")
        # B3-3.2
        self.b()
        L2 = Fm([om_, ("^2", WH), A_, ("^2=", WH), (r"\pi^2\cdot(0{,}050)^2=0{,}0247\,\mathrm{m^2/s^2}", WH)])
        col.escreve(L2, rmax=4.5)
        self.degrau("B3-3.2", "ω² A² = π² · (0,050)² = 0,0247 m²/s²")
        # B3-3.3
        self.b()
        L3a = Fm([PMAX_, (r"=2{,}0\cdot 0{,}0247=0{,}0493\,\mathrm{W}", WH)])
        L3b = Fm([PMED_, (r"=0{,}0247\,\mathrm{W}", WH)])
        col.escreve(L3a, L3b, rmax=4.5)
        self.degrau("B3-3.3", "P_máx = 0,0493 W · P_méd = 0,0247 W")
        # B3-3.4
        self.b()
        L4 = Fm([UMED_, (r"=\frac{1}{2}\,", WH), mu_, om_, ("^2", WH), A_, (r"^2=0{,}0247\,\mathrm{J/m}", WH)])
        col.escreve(L4, rmax=4.5)
        self.degrau("B3-3.4", "u_méd = ½ μ ω² A² = 0,0247 J/m")
        # B3-3.5 + p1 · uma batida
        self.b()
        a0, a1 = 0.5, 2.5
        X0, X1 = float(cd.X(a0)), float(cd.X(a1))
        chl = chave_sup(X0, X1, 2.5, LIMA, w=2.2)
        rl = rot_m([la_, (r"=2{,}0\,\mathrm{m}", WH)], (X0 + X1) / 2, 2.82, size=22, ha="center")
        area = VMobject().set_stroke(width=0)
        xsA = np.linspace(a0, a1, 120)

        def upa(m):
            ys = UT_F(xsA, rel())
            pts = [P3(float(cd.X(x)), -1.5 + ESC_U * float(y)) for x, y in zip(xsA, ys)]
            m.set_points_as_corners([P3(X0, -1.5)] + pts + [P3(X1, -1.5), P3(X0, -1.5)]).set_fill(WH, 0.15).set_stroke(width=0)
        area.add_updater(upa)
        upa(area)
        rJ = rot_m([("0{,}0493\\,\\mathrm{J}", WH)], (X0 + X1) / 2, -2.05, size=24, ha="center")
        self.play(Create(chl), run_time=0.8)
        self.rotulos(rl, ritmo=0.5)
        self.add(area)
        self.play(*E(rJ, ritmo=0.5), run_time=0.8)
        L5a = linha([("@UMA BATIDA: ", WH), PMED_, (r"\cdot", WH), ("T", VEL), (r"=0{,}0493\,\mathrm{J}", WH)])
        L5b = Fm([(r"\ \ =", WH), UMED_, (r"\cdot", WH), la_])
        tp1["t"] = rel()
        col._lugar(L5a)
        self.voaA(L5a, [rJ], nota="0,0493 J da área")
        col.escreve(L5b, rmax=1.8, reserva=3.0)
        # degrau duplo do medidor: dois traços e a chave com o mesmo valor
        t0 = tp1["t"]
        self.ate_t(self.t + 2.2)
        ya, yb = -1.5 + 0.025, -1.5 + 0.025 + 1.95 * (PMAXV * 2 / 2 * 1.0 / 0.5) / 1.0 * 0.5
        yb = -1.5 + 0.025 + 1.95 * (PMAXV / 0.5)
        trs = VGroup(seg((-0.51, ya), (-0.19, ya), WH, 1.6), seg((-0.51, yb), (-0.19, yb), WH, 1.6)).set_z_index(8)
        chv = chave_v(-0.57, ya, yb, WH, lado=-1)
        rv = rot_m([("0{,}0493\\,\\mathrm{J}", WH)], -0.62, (ya + yb) / 2 + 0.28, size=19, ha="right")
        self.play(Create(trs), Create(chv), run_time=0.7)
        self.rotulos(rv, ritmo=0.5)
        self.degrau("B3-3.5", "uma batida: P_méd · T = 0,0493 J = u_méd · λ")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("15_B3-3_bancada")
        self.fecha_ancora(keep=(self.slot, self.slot_mo), antes=0.45)

    # ═══════════════════ B3-4 · AS ALAVANCAS DA POTÊNCIA (alvos 16–17) ═══════════════════
    def b34(self):
        self.an("B3-4")
        col = Coluna(self, COL_SLOT)
        rel = Relogio(self, t=0.0).liga(de=0.0)
        on = Onda(self)
        cd = corda_padrao(self, lambda xs, t: on.y(xs, t), rel, nome="B3-4")
        lg = leg(LEG10, -7.0, -3.3)
        BB, ESC = -2.5, 0.35
        eixoB = seg((-6.75, BB), (-1.25, BB), DIM, 1.4)
        rtB = linha([PMED_, ("@ (EM UNIDADES DO ORIGINAL)", GEO)], size=24, tsize=15.6)
        poe_em(rtB, -6.75, BB + 2.0, "left")
        rtB._coluna = False
        fatores = [(1, "ORIG", -6.0), (4, "2A", -4.5), (4, "2f", -3.0), (2, "4FT", -1.5)]
        rotB = {
            "ORIG": ta("ORIGINAL", 11, GEO, bold=True, minimo=17.0),
            "2A": rot_m([("2", WH), A_], 0, 0, size=22, ha="center"),
            "2f": rot_m([("2", WH), fv_], 0, 0, size=22, ha="center"),
            "4FT": rot_m([("4", WH), FT_], 0, 0, size=22, ha="center"),
        }

        def barra(i):
            r, nome, xb = fatores[i]
            b = Rectangle(width=0.5, height=ESC * r).set_fill(CI, 0 if i == 0 else 1).set_stroke(CI, 1.4 if i == 0 else 0)
            b.move_to(P3(xb, BB + ESC * r / 2))
            if i == 0:
                b = tracejado_ret(xb - 0.25, BB, xb + 0.25, BB + ESC * r)
            rf = rot_m([(r"\times %d" % r, WH)], xb, BB + ESC * r + 0.18, size=22, ha="center")
            rb = rotB[nome]
            poe_em(rb, xb, BB - 0.30, "center") if nome != "ORIG" else rb.move_to(P3(xb, BB - 0.22))
            rb._coluna = False
            return b, rf, rb
        self.add(cd)
        # B3-4.1 · μ v = √(μ F_T) e a troca do slot
        self.b()
        L1 = Fm([mu_, (r"\,", WH), v_, "=", RZ([mu_, FT_])])
        col._lugar(L1)
        self.titulo_e(TIT["B3-4"], L1, ritmo=0.9, extra=(*nasce_corda(cd), caneta(pend_txt(lg), ritmo=0.3)))
        novo, mo_n = slot_expr([PMED_, (r"=\frac{1}{2}\,", WH), RZ([mu_, FT_]), (r"\,", WH), om_, ("^2", WH), A_, ("^2", WH)])
        self.play(ReplacementTransform(self.slot, novo), ReplacementTransform(self.slot_mo, mo_n), run_time=1.0)
        self.add(novo, mo_n)
        self.slot, self.slot_mo = novo, mo_n
        self.persiste(novo, mo_n)
        b0 = barra(0)
        self.play(Create(eixoB), Create(b0[0]), run_time=0.8)
        self.rotulos(rtB, b0[2], ritmo=0.45)
        self.rotulos(b0[1], ritmo=0.4)
        self.degrau("B3-4.1", "μ v = √(μ F_T); slot troca")
        # B3-4.2a + p1 · 2A → ×4
        self.b()
        L2a = Fm([("2", WH), A_, (r"\to\times 4", WH)])
        col._lugar(L2a)
        b1 = barra(1)
        self.play(on.amp.animate(rate_func=smooth).set_value(2.0), caneta(pend_txt(L2a), ritmo=0.9), run_time=1.6)
        self._reg_pena(L2a)
        self.play(GrowFromEdge(b1[0], DOWN), run_time=0.8)
        self.rotulos(b1[1], b1[2], ritmo=0.45)
        self.degrau("B3-4.2a", "2A → ×4")
        # B3-4.2b + p2 · 2f → ×4
        self.b()
        L2b = Fm([(r"\cdot\ ", WH), ("2", WH), fv_, (r"\to\times 4", WH)])
        poe_em(L2b, L2a.get_right()[0] + 0.25, _base_y(L2a), "left")
        col.anexa(L2a, L2b)
        b2 = barra(2)
        self.play(on.amp.animate(rate_func=smooth).set_value(1.0), on.kk.animate(rate_func=smooth).set_value(2 * K1),
                  on.ww.animate(rate_func=smooth).set_value(2 * W1), caneta(pend_txt(L2b), ritmo=0.9), run_time=1.8)
        self._reg_pena(L2b)
        self.play(GrowFromEdge(b2[0], DOWN), run_time=0.8)
        self.rotulos(b2[1], b2[2], ritmo=0.45)
        self.degrau("B3-4.2b", "2f → ×4 (λ = 1,0 m)")
        # B3-4.3 + p3 · 4F_T → v×2 → ×2
        self.b()
        L3 = Fm([("4", WH), FT_, (r"\to", WH), v_, (r"\times 2\to\times 2", WH)])
        col._lugar(L3)
        b3 = barra(3)
        r8 = rot_m([FT_, (r"=8{,}0\,\mathrm{N}", WH)], -5.4, 2.98, size=22, ha="left")
        ru = linha([UMED_, ("@ IGUAL", WH)], size=24, tsize=17.6)
        poe_em(ru, -3.6, 2.98, "left")
        ru2 = linha([("@ANDA 2× MAIS RÁPIDO", WH)], size=24, tsize=17.6)
        poe_em(ru2, -3.6, 2.58, "left")
        ru._coluna = False
        ru2._coluna = False
        self.play(on.kk.animate(rate_func=smooth).set_value(K1 / 2), on.ww.animate(rate_func=smooth).set_value(W1), caneta(pend_txt(L3), ritmo=0.9), run_time=2.0)
        self._reg_pena(L3)
        self.rotulos(r8, ru, ru2, ritmo=0.5)
        self.play(GrowFromEdge(b3[0], DOWN), run_time=0.8)
        self.rotulos(b3[1], b3[2], ritmo=0.45)
        self.degrau("B3-4.3", "4F_T → v × 2 → ×2 (λ = 4,0 m)")
        self.ate_t(self.tb() - 3.0)
        self.marca("16_B3-4_alavancas")
        # B3-4.p4 · quatro cordas iguais a 10 Hz
        self.b()
        sai(self, cd, eixoB, b0[0], b0[1], b0[2], rtB, b1[0], b1[1], b1[2], b2[0], b2[1], b2[2], b3[0], b3[1], b3[2], r8, ru, ru2, lg)
        col.limpa()
        col = Coluna(self, [0.6, -0.4, -1.4, -2.4])
        cab = ta("QUATRO CORDAS IGUAIS · 10 Hz", 16, GEO).move_to(P3(-4.5, 2.6))
        cab._coluna = False
        dados = [("i", 10, 1.0), ("ii", 40, 1.0), ("iii", 10, 4.0), ("iv", 20, 2.0)]
        self.play(*E(cab, ritmo=0.4), run_time=0.8)
        fio = []
        for i, (n, Fv, Av) in enumerate(dados):
            yy = [1.75, 0.5, -0.75, -2.0][i]
            lam = 0.9 * math.sqrt(Fv / 10)
            xs_ = np.linspace(-6.5, -2.75, 300)
            m = VMobject().set_stroke(STEEL, 2.2)
            m.joint_type = LineJointType.ROUND

            def up(mm, yy=yy, lam=lam, Av=Av):
                ph = 2 * math.pi * 0.5 * self.tc()
                mm.set_points_as_corners([P3(float(x), yy + 0.1 * Av * math.cos(2 * math.pi * (x + 6.5) / lam - ph)) for x in xs_])
            m.add_updater(up)
            up(m)
            m._yy = yy
            rn = rot_m([(r"\mathrm{(" + n + ")}", WH)], -7.25, yy - 0.1, size=22, ha="left")
            eq = tracejado((-6.5, yy), (-2.75, yy), WH, 1.0, 0.35, dash=0.12)
            self.add(eq)
            rF = ta("%d N" % Fv, 13, FC, bold=True, minimo=17.0)
            rA = ta(("%.1f mm" % Av).replace(".", ","), 13, X, bold=True, minimo=17.0)
            rF.move_to(P3(-2.5 + rF.width / 2, yy + 0.18))
            rA.move_to(P3(-2.5 + rA.width / 2, yy - 0.18))
            for r in (rF, rA):
                r._coluna = False
            fio.append((m, rn, rF, rA, yy, Fv, Av))
        self.play(*[FadeIn(f[0]) for f in fio], run_time=1.0)
        self.add(*[f[0] for f in fio])
        for f in fio:
            self.rotulos(f[1], f[2], f[3], ritmo=0.4)
        self.degrau("B3-4.p4", "quatro cordinhas: λ ∝ √F_T, amplitudes em escala")
        # B3-4.4 · as barras e a razão
        self.b()
        L4 = Fm([RZ([FT_]), (r"\cdot", WH), A_, (r"^2:\ 1\ \cdot\ 2\ \cdot\ 16\ \cdot\ 4\sqrt{2}\approx 5{,}7", WH)])
        col._lugar(L4)
        bars = []
        for (m, rn, rF, rA, yy, Fv, Av), rl_ in zip(fio, ("1×", "2×", "16×", "5,7×")):
            r = math.sqrt(Fv) * Av ** 2 / math.sqrt(10)
            b = Rectangle(width=0.055 * r, height=0.28).set_fill(CI, 1).set_stroke(width=0).move_to(P3(-1.5 + 0.055 * r / 2, yy))
            t_ = ta(rl_, 13, WH, bold=True, minimo=17.0)
            t_.move_to(P3(-1.5 + 0.055 * r + 0.1 + t_.width / 2, yy))
            t_._coluna = False
            bars.append((b, t_))
        self.play(*[GrowFromEdge(b, LEFT) for b, _ in bars], caneta(pend_txt(L4), ritmo=1.0), run_time=max(1.6, caneta(L4.copy(), ritmo=1.0).tot))
        self._reg_pena(L4)
        self.rotulos(*[t for _, t in bars], ritmo=0.4)
        self.degrau("B3-4.4", "√F_T · A²: 1 · 2 · 16 · 4√2 ≈ 5,7")
        # B3-4.5
        self.b()
        L5 = Fm([(r"\mathrm{(iii)}>\mathrm{(iv)}>\mathrm{(ii)}>\mathrm{(i)}", WH)])
        col.escreve(L5, rmax=3.2, reserva=1.6)
        self.degrau("B3-4.5", "(iii) > (iv) > (ii) > (i)")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("17_B3-4_quatro_cordas")
        self.fecha_ancora(keep=(), antes=0.45)
