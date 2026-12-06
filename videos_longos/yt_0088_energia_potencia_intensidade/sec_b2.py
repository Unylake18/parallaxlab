"""yt_0088 · PB2 = B2-1 energia de movimento (alvo 08) · B2-2 energia guardada (alvo 09) · B2-3 resposta do gancho
(alvos 10–11) · B2-4 o balanço de um pedaço (alvo 12)."""
from a88 import *  # noqa: F401,F403
from a88 import _casa, _base_y  # noqa: F401
from sec_h import EF, tim  # noqa: F401

UK_F = lambda xs, t: 0.5 * MU1 * vy_reg(xs, t) ** 2          # u_K (J/m)
UT_F = lambda xs, t: MU1 * vy_reg(xs, t) ** 2                # u (J/m)
ESC_U = 25.0                                                 # u por J/m no painel de energia


def vivo_u(cena, cd, fun, cor, dash=False, w=3.0, trk=0.0, esc=ESC_U, oy=-1.5, op=1.0):
    t = ValueTracker(trk)
    c = CurvaX(cd, fun, oy, esc, cor, w=w, trk=t, dash=dash, op=op)
    return c, t


class PB2(C88P):
    ANTES = TIT["B1-3"]

    def corpo(self):
        self.b21()
        self.b22()
        self.b23()
        self.b24()

    # ═══════════════════ B2-1 · A ENERGIA DE MOVIMENTO (alvo 08) ═══════════════════
    def b21(self):
        self.an("B2-1")
        col = Coluna(self, COL_YS)
        rel = Relogio(self, t=0.0).liga(de=0.0)
        cd = corda_padrao(self, y_reg, rel, nome="B2-1")
        self.add(cd)
        lg = leg(LEG10, -7.0, -3.1)
        xa, xb = 1.0, 1.0 + 1 / 6
        ped = pedaco(cd, xa, xb)
        X0, X1 = float(cd.X(xa)), float(cd.X(xb))
        ch = chave_sup(X0, X1, 2.5)
        rdx = rot_m([dx_], (X0 + X1) / 2, 2.76, size=22, ha="center")
        rdm = rot_m([dm_, "=", mu_, (r"\,", WH), dx_], X1 + 0.35, 2.73, size=22, ha="left")
        self.titulo(TIT["B2-1"], rt=1.2, extra=(*nasce_corda(cd),))
        self.rotulos(lg, ritmo=0.35)
        self.add(ped)
        self.play(Create(ch), run_time=0.8)
        self.rotulos(rdx, ritmo=0.5)
        self.play(Create(tracejado((X0, 0.4), (X0, 2.45), GEO, 1.0, 0.5, dash=0.1)), Create(tracejado((X1, 0.4), (X1, 2.45), GEO, 1.0, 0.5, dash=0.1)), run_time=0.8)
        # B2-1.1 · Δm = μ Δx
        self.b()
        L1 = Fm([dm_, "=", mu_, (r"\,", WH), dx_])
        col._lugar(L1)
        self.rotulos(rdm, ritmo=0.5)
        self.voaA(L1, [rdx], nota="Δx da chave")
        self.degrau("B2-1.1", "Δm = μ Δx")
        # B2-1.2 · ΔK = ½ Δm (∂y/∂t)²
        self.b()
        L2 = Fm([(r"\Delta K", CI), (r"=\frac{1}{2}\,", WH), dm_, (r"\,", WH)] + dyt2())
        col.escreve(L2, rmax=4.5)
        self.degrau("B2-1.2", "ΔK = ½ Δm (∂y/∂t)²")
        # B2-1.3 + B2-1.p1 · u_K e o painel de energia
        self.b()
        pan = painel_u_x()
        cur, trk = vivo_u(self, cd, UK_F, CI, w=3.2)
        ruk = rot_m([UK_], -1.0, -0.62, size=24, ha="center")
        L3 = Fm([UK_, "=", (r"\Delta K", CI), "/", dx_, (r"=\frac{1}{2}\,", WH), mu_, (r"\,", WH)] + dyt2())
        self.play(*entra_painel(pan, ritmo=0.45), run_time=1.0)
        self.add(cur, trk)
        L3p = col._lugar(L3)
        self.play(trk.animate(rate_func=linear).set_value(4.0), caneta(pend_txt(L3), ritmo=1.2), run_time=max(2.4, caneta(L3.copy(), ritmo=1.2).tot))
        self._reg_pena(L3)
        self.rotulos(ruk, ritmo=0.5)
        self.degrau("B2-1.3", "u_K = ΔK/Δx = ½ μ (∂y/∂t)²; painel u_K(x) anda com a onda")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("08_B2-1_cinetica")
        self.fecha_ancora(keep=(), antes=0.45)

    # ═══════════════════ B2-2 · A ENERGIA GUARDADA: A CORDA ESTICA (alvo 09) ═══════════════════
    def b22(self):
        self.an("B2-2")
        col = Coluna(self, COL_YS)
        ox, oy, dxx, dyy = -6.0, -0.25, 4.0, 1.5
        a_ = math.atan(dyy / dxx)
        rep = tracejado((ox, oy - 0.75), (ox + dxx, oy - 0.75), GEO, 2.0, 1.0, dash=0.18)
        rrp = linha([("@EM REPOUSO: ", GEO), dx_], size=24, tsize=15.6)
        poe_em(rrp, ox + dxx / 2, oy - 1.25, "center")
        rrp._coluna = False
        # o pedaço rosa nasce deitado no repouso e estica até o inclinado
        pe = Line(P3(ox, oy - 0.75), P3(ox + dxx, oy - 0.75), stroke_width=4.5, color=MAS).set_z_index(5)
        pe.set_stroke(MAS, 4.5)
        pe_f = Line(P3(ox, oy), P3(ox + dxx, oy + dyy), stroke_width=4.5, color=MAS, stroke_opacity=1).set_z_index(5)
        pts = VGroup(*[Circle(radius=0.1).set_fill(CONTA, 1).set_stroke(MAS, 1.4).move_to(P3(*p)).set_z_index(6) for p in ((ox, oy), (ox + dxx, oy + dyy))])
        lg = leg("TRECHO AMPLIADO, SEM ESCALA", -7.0, -3.1)
        self.titulo(TIT["B2-2"], rt=1.2, extra=(Create(rep), Create(pe), caneta(pend_txt(rrp), ritmo=0.35), caneta(pend_txt(lg), ritmo=0.3)))
        # B2-2.1 + p1 · o pedaço estica; triângulo; Δs = √(Δx² + Δy²)
        self.b()
        h1 = seg((ox, oy), (ox + dxx, oy), GEO, 1.7)
        h2 = seg((ox + dxx, oy), (ox + dxx, oy + dyy), X, 2.4)
        rdy = rot_m([("\\Delta y", X)], ox + dxx + 0.15, oy + dyy / 2 - 0.1, size=22, ha="left")
        rds = rot_m([("\\Delta s", GEO)], ox + dxx / 2 - 0.45, oy + dyy / 2 + 0.2, size=24, ha="center")
        rdx2 = rot_m([dx_], ox + dxx / 2, oy + 0.28, size=22, ha="center")
        sA = SetaF((ox, oy), (ox - 0.9 * math.cos(a_), oy - 0.9 * math.sin(a_)), FC, w=2.0, ponta=0.15, larg=0.13).set_z_index(7)
        sB = SetaF((ox + dxx, oy + dyy), (ox + dxx + 0.9 * math.cos(a_), oy + dyy + 0.9 * math.sin(a_)), FC, w=2.0, ponta=0.15, larg=0.13).set_z_index(7)
        rA = rot_m([FT_], ox - 0.95, oy - 0.55, size=22, ha="right")
        rB = rot_m([FT_], ox + dxx + 0.95, oy + dyy + 0.25, size=22, ha="left")
        self.play(Transform(pe, pe_f), run_time=1.0)
        self.add(pts)
        self.play(Create(h1), Create(h2), run_time=0.9)
        self.rotulos(rdx2, rdy, rds, ritmo=0.5)
        self.play(Create(sA), Create(sB), run_time=0.6)
        self.rotulos(rA, rB, ritmo=0.5)
        L1 = Fm([("\\Delta s", GEO), "="] + [RZ([(r"\Delta x", GEO), ("^2+", WH), (r"\Delta y", X), ("^2", WH)])])
        col._lugar(L1)
        self.voaA(L1, [rds, rdx2, rdy], nota="Δs, Δx e Δy do triângulo")
        self.degrau("B2-2.1", "Δs = √(Δx² + Δy²); o pedaço estica")
        # B2-2.2
        self.b()
        L2 = Fm([("=", WH), dx_, RZ([("1+(", WH), (D_ + " ", WH), y_, ("/" + D_ + " x", WH), (")^2", WH)])])
        col.escreve(L2, rmax=4.5)
        self.degrau("B2-2.2", "Δs = Δx √(1 + (∂y/∂x)²)")
        # B2-2.3
        self.b()
        L3 = Fm([(r"\approx", WH), dx_, (r"\,[1+\frac{1}{2}", WH)] + dyx2() + [("]", WH)])
        nota = Fm([(r"\sqrt{1+\varepsilon}\approx 1+\varepsilon/2", GEO)], size=22, caneta=True)
        poe_em(nota, 4.55, 1.0, "left")
        nota._coluna = False
        r3 = self.ritmo_ate(L3, rmax=10.0)
        col._lugar(L3)
        poe_em(nota, L3.get_right()[0] + 0.3, _base_y(L3), "left")
        self.play(caneta(L3, ritmo=r3), caneta(nota, ritmo=r3), run_time=max(caneta(L3.copy(), ritmo=r3).tot, caneta(nota.copy(), ritmo=r3).tot))
        self._reg_pena(L3)
        self._reg_pena(nota)
        col.anexa(L3, nota)
        self.degrau("B2-2.3", "Δs ≈ Δx [1 + ½ (∂y/∂x)²]; nota √(1+ε) ≈ 1+ε/2")
        # B2-2.4 · ΔU = F_T (Δs − Δx) / = ½ F_T (∂y/∂x)² Δx
        self.b()
        L4a = Fm([(r"\Delta U", MAG), "=", FT_, ("(", WH), ("\\Delta s", GEO), ("-", WH), dx_, (")", WH)])
        L4b = Fm([(r"\ \ =\frac{1}{2}\,", WH), FT_, (r"\,", WH)] + dyx2() + [dx_])
        col.escreve(L4a, L4b, rmax=9.0)
        self.degrau("B2-2.4", "ΔU = F_T (Δs − Δx) = ½ F_T (∂y/∂x)² Δx")
        # B2-2.5 · u_U
        self.b()
        L5 = Fm([UU_, r"=\frac{1}{2}\,", FT_, (r"\,", WH)] + dyx2())
        col.escreve(L5, rmax=9.0)
        self.degrau("B2-2.5", "u_U = ½ F_T (∂y/∂x)²")
        # B2-2.6
        self.b()
        L6 = Fm(dyx() + [(r"=0{,}20:\ \sqrt{1{,}04}=1{,}0198\approx 1{,}02", WH)])
        col.escreve(L6, rmax=3.6, reserva=1.4)
        self.degrau("B2-2.6", "∂y/∂x = 0,20: √1,04 = 1,0198 ≈ 1,02")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("09_B2-2_potencial")
        self.fecha_ancora(keep=(), antes=0.45)

    # ═══════════════════ B2-3 · A ENERGIA ANDA COM A ONDA (alvos 10–11) ═══════════════════
    def b23(self):
        self.an("B2-3")
        col = Coluna(self, COL_SLOT)
        rel = Relogio(self, t=0.0).liga(de=0.0)
        cd = corda_padrao(self, y_reg, rel, nome="B2-3")
        lg = leg(LEG10, -7.0, -3.1)
        pan = painel_u_x()
        cK, tK = vivo_u(self, cd, UK_F, CI, w=3.4)
        cU, tU = vivo_u(self, cd, UK_F, MAG, dash=True, w=2.4)
        cT, tT = vivo_u(self, cd, UT_F, WH, w=3.0)
        rkk = rot_m([UK_, "=", UU_], -0.8, -0.95, size=22, ha="left")
        ru = rot_m([U_], -0.8, -1.5 + ESC_U * MU1 * (W1 * A1) ** 2 - 0.1, size=24, ha="left")
        # B2-3.1 · ∂y/∂x = −(1/v) ∂y/∂t
        self.add(cd)
        self.titulo(TIT["B2-3"], rt=1.4, extra=(*nasce_corda(cd), *entra_painel(pan, ritmo=0.4), caneta(pend_txt(lg), ritmo=0.3)))
        self.add(cK, tK)
        self.b()
        L1a = Fm(dyx() + [CP(r"=-\frac{1}{v}\,", [("v", VEL)])] + dyt())
        L1b = Fm([(r"\Rightarrow\ ", WH), UU_, (r"=\frac{1}{2}\,", WH), CP(r"\frac{F_T}{v^2}", [("F", FC), ("T", FC), ("v", VEL)]), (r"\,", WH)] + dyt2())
        r0_ = self.ritmo_ate(L1a, L1b, rmax=4.5)
        col._lugar(L1a)
        self.play(tK.animate(rate_func=linear).set_value(4.0), caneta(pend_txt(L1a), ritmo=r0_), run_time=max(1.6, caneta(L1a.copy(), ritmo=r0_).tot))
        self._reg_pena(L1a)
        col._lugar(L1b)
        self.pena(L1b, ritmo=r0_)
        self.degrau("B2-3.1", "∂y/∂x = −(1/v) ∂y/∂t ⇒ u_U = ½ (F_T/v²)(∂y/∂t)²")
        # B2-3.2 + p1 · F_T/v² = μ; u_U = u_K, as duas curvas coincidem
        self.b()
        L2a = Fm([CP(r"\frac{F_T}{v^2}", [("F", FC), ("T", FC), ("v", VEL)]), "=", mu_])
        L2b = Fm([(r"\Rightarrow\ ", WH), UU_, (r"=\frac{1}{2}\,", WH), mu_, (r"\,", WH)] + dyt2() + [("=", WH), UK_])
        self.add(cU, tU)
        col._lugar(L2a)
        self.play(tU.animate(rate_func=linear).set_value(4.0), caneta(pend_txt(L2a), ritmo=0.9), run_time=max(2.4, caneta(L2a.copy(), ritmo=0.9).tot))
        self._reg_pena(L2a)
        self.rotulos(rkk, ritmo=0.5)
        col.escreve(L2b, rmax=1.8)
        self.degrau("B2-3.2", "F_T/v² = μ ⇒ u_U = u_K")
        # B2-3.3 · u = u_K + u_U = μ (∂y/∂t)²
        self.b()
        L3 = Fm([U_, "=", UK_, "+", UU_, "=", mu_, (r"\,", WH)] + dyt2())
        self.add(cT, tT)
        col._lugar(L3)
        self.play(tT.animate(rate_func=linear).set_value(4.0), caneta(pend_txt(L3), ritmo=1.0), run_time=max(2.0, caneta(L3.copy(), ritmo=1.0).tot))
        self._reg_pena(L3)
        self.rotulos(ru, ritmo=0.5)
        self.degrau("B2-3.3", "u = u_K + u_U = μ (∂y/∂t)²")
        # B2-3.4 · P = F_T v (∂y/∂x)² = μ v (∂y/∂t)² = v·u; só P = v·u sobe ao slot; volta o mini-cartão com ✓
        self.b()
        L4a = Fm([P_, "=", FT_, (r"\,", WH), v_, (r"\,", WH)] + dyx2())
        L4b = Fm([(r"\ \ =", WH), mu_, (r"\,", WH), v_, (r"\,", WH)] + dyt2() + [("=", WH), v_, (r"\cdot u", WH)])
        col.escreve(L4a, L4b, rmax=2.0, reserva=2.6)
        Ls = Fm([P_, "=", v_, (r"\cdot u", WH)])
        poe(Ls, SLOT_Y, COLX)
        self.voaA(Ls, [L4b], nota="P = v·u sobe ao slot")
        mo = moldura(Ls.get_left()[0] - 0.2, SLOT_Y - 0.38, Ls.get_right()[0] + 0.2, SLOT_Y + 0.42)
        self.play(Create(mo), run_time=0.6)
        self.persiste(Ls, mo)
        mini = card88_mini(ok=True)
        self.play(DrawBorderThenFill(mini[0]), *[caneta(pend_txt(m), ritmo=0.5) for m in mini[1:4]], run_time=1.2)
        for m in mini[1:4]:
            self._reg_pena(m)
        self.play(Create(mini[4]), run_time=0.4)
        self.ponte_log("mini-cartão volta com ✓ (2ª menção)")
        self.degrau("B2-3.4", "P = F_T v (∂y/∂x)² = μ v (∂y/∂t)² = v·u; slot P = v·u")
        self.ate_t(self.tb() - 2.0)
        self.marca("10_B2-3_energia_anda")
        # B2-3.p2 · o gancho resolvido: palco largo congelado em t = 7,0 s
        self.b()
        sob = [m for m in self.snap() if m not in (Ls, mo, mini)]
        for m in sob:
            for x in m.get_family():
                x.clear_updaters()
        rel2 = Relogio(self, t=5.0).liga(de=5.0)
        cd2 = corda_larga(self, y_env, rel2, nome="B2-3.p2")
        bar2 = BarrasU(cd2, u_of(vy_env), base=-1.5, esc=25.3, larg=0.22)
        cx0 = (Ls.get_center()[0])
        self.play(*[FadeOut(m) for m in sob], Ls.animate.shift(RIGHT * (0.0 - cx0)), mo.animate.shift(RIGHT * (0.0 - cx0)), run_time=0.6)
        self.remove(*sob)
        self.add(cd2, bar2)
        self.play(*nasce_corda(cd2), run_time=1.0)
        lg2 = leg(LEG5, -6.0, -3.1)
        self.rotulos(lg2, ritmo=0.4)
        falta = tim(rel2()) - rel2()
        if falta > 0:
            self.ate_t(self.t + falta)
        self.congela(rel2, em=tim(rel2()))
        self.play(bar2.gr.animate(rate_func=smooth).set_value(1.0), run_time=0.8)
        a1, a2 = cd2.anel(1.0, ANG), cd2.anel(1.5, ANG)
        r0 = rot_m([("u=0", WH)], float(cd2.X(1.0)), 1.0 + 15 * A1 + 0.30, size=22, ha="center")
        rM = rot_m([("u", WH)], float(cd2.X(1.5)) + 0.35, 1.28, size=22, ha="left")
        rM2 = ta("MÁXIMO", 14, WH, bold=True)
        rM2.move_to(P3(rM.get_right()[0] + 0.12 + rM2.width / 2, rM.get_center()[1] + 0.02))
        rM2._coluna = False
        fr = txt("NA CRISTA: CONTA PARADA E CORDA DEITADA", 17.6, WH, up=False)
        poe_em(fr, -1.0, -2.6, "center")
        fr._coluna = False
        self.esp([Create(a1), Create(a2)], E(r0, ritmo=0.6), E(rM, rM2, ritmo=0.6), E(fr, ritmo=0.7), reserva=3.4)
        self._reg_pena(fr)
        self.degrau("B2-3.p2", "gancho resolvido: crista u = 0, meio u MÁXIMO")
        self.ate_t(self.alvo / FPS - 2.2)
        self.marca("11_B2-3_gancho_resolvido")
        sai(self, a1, a2, r0, rM, rM2, fr, lg2, cd2, bar2)
        cd2.clear_updaters()
        bar2.clear_updaters()
        self.play(Ls.animate.shift(RIGHT * cx0), mo.animate.shift(RIGHT * cx0), run_time=0.5)
        self.slot, self.slot_mo = Ls, mo
        self.fecha_ancora(keep=(Ls, mo), antes=0.45)

    # ═══════════════════ B2-4 · O BALANÇO DE UM PEDAÇO (alvo 12) ═══════════════════
    def b24(self):
        self.an("B2-4")
        col = Coluna(self, COL_SLOT)
        rel = Relogio(self, t=0.0).liga(de=0.0)
        cd = corda_padrao(self, y_reg, rel, nome="B2-4")
        lg = leg(LEG10, -7.0, -3.1)
        xa, xb = 1.0, 1.5
        Xa, Xb = float(cd.X(xa)), float(cd.X(xb))
        ped = pedaco(cd, xa, xb)
        va = tracejado((Xa, 0.5), (Xa, 2.4), GEO, 1.0, 0.7, dash=0.1)
        vb = tracejado((Xb, 0.5), (Xb, 2.4), GEO, 1.0, 0.7, dash=0.1)
        rxa = rot_m([("x", WH)], Xa, 2.55, size=22, ha="center")
        rxb = rot_m([("x+", WH), dx_], Xb, 2.55, size=22, ha="center")
        PA_ = lambda: 25.0 * MU1 * V1 * vy_reg(xa, rel()) ** 2
        PB_ = lambda: 25.0 * MU1 * V1 * vy_reg(xb, rel()) ** 2
        sIn = SetaViva(lambda: ((Xa - PA_(), 0.25), (Xa, 0.25)), CI, w=2.4, ponta=0.16, larg=0.13, minimo=0.12)
        sOut = SetaViva(lambda: ((Xb, 0.25), (Xb + PB_(), 0.25)), CI, w=2.4, ponta=0.16, larg=0.13, minimo=0.12)
        rPa = rot_m([P_, ("(x)", WH)], Xa - 0.2, -0.28, size=22, ha="right")
        rPb = rot_m([P_, (r"(x+", WH), dx_, (")", WH)], Xb + 0.2, -0.28, size=22, ha="left")
        EREF = 0.0493 * 0.5 * 1.3

        def e_ped():
            xs = np.linspace(xa, xb, 40)
            return float((getattr(np, "trapezoid", None) or np.trapz)(UT_F(xs, rel()), xs) / EREF)
        bm = Medidor(-5.0, -2.25, 1.5, e_ped, rot=(), w=0.25, cor=WH)
        rbm = ta("ENERGIA DO PEDAÇO", 11, GEO, bold=False, minimo=17.0).move_to(P3(-5.0, -2.5))
        rbm._coluna = False
        # B2-4.1 + p1 · entra − sai = aumento
        self.add(cd)
        self.titulo(TIT["B2-4"], rt=1.2, extra=(*nasce_corda(cd),))
        self.rotulos(lg, ritmo=0.35)
        self.b()
        L1 = linha([("@ENTRA − SAI = AUMENTO", WH)])
        col._lugar(L1)
        self.pena(L1, ritmo=0.9)
        self.add(ped)
        self.play(Create(va), Create(vb), run_time=0.8)
        self.rotulos(rxa, rxb, ritmo=0.5)
        self.add(sIn, sOut)
        self.rotulos(rPa, rPb, ritmo=0.5)
        self.add(bm)
        self.play(Create(bm.cx), run_time=0.6)
        self.rotulos(rbm, ritmo=0.5)
        self.degrau("B2-4.1", "entra − sai = aumento; setas P(x), P(x+Δx); barrinha do pedaço")
        # B2-4.2
        self.b()
        L2 = Fm([("[", WH), P_, ("(x)-", WH), P_, ("(x+", WH), dx_, (")]\\,\\Delta t=\\Delta u\\cdot", WH), dx_])
        col.escreve(L2, rmax=4.5)
        self.degrau("B2-4.2", "[P(x) − P(x+Δx)] Δt = Δu · Δx")
        # B2-4.3
        self.b()
        L3a = Fm([(r"\div\,", WH), dx_, (r"\,\Delta t,\ \ \Delta\to 0:", WH)])
        L3b = Fm([(r"\partial u/\partial t=-\partial ", WH), P_, (r"/\partial x", WH)])
        col.escreve(L3a, L3b, rmax=4.5)
        self.degrau("B2-4.3", "÷ Δx Δt, Δ → 0: ∂u/∂t = −∂P/∂x")
        # B2-4.4
        self.b()
        L4a = Fm([("u=u(x-", WH), v_, ("t),\\ \\ ", WH), P_, ("=", WH), v_, (r"\cdot u", WH)])
        L4b = Fm([(r"\Rightarrow\ \partial u/\partial t=-", WH), v_, (r"\,u'=-\partial ", WH), P_, (r"/\partial x\ \checkmark", WH)])
        col.escreve(L4a, L4b, rmax=3.0, reserva=1.4)
        self.degrau("B2-4.4", "u = u(x − vt), P = v·u ⇒ ∂u/∂t = −v u′ = −∂P/∂x ✓")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("12_B2-4_balanco")
        self.fecha_ancora(keep=(), antes=0.45)
