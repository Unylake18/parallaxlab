"""yt_0089 · PB1 = B1-1 ponta presa: a corda de mentira (alvo 05) · B1-2 ponta solta: o anel na haste (alvo 06)."""
from c89col import *  # noqa: F401,F403

YC, XP, SX, SYP = 1.5, -2.5, 1.5, 15.0      # eixo, ponta (parede/haste), escalas do palco padrão
XM1 = 2.5 / SX                              # corda de mentira até x ≈ 0 u (1,67 m depois da ponta)


def fg(nome, arg):
    return [(nome, X), ("(", WH)] + arg + [(")", WH)]


def a_xvt(sx="x", s="-"):
    return [(sx + s, WH), vv_, ("t", WH)]


class ZoomAnel(VGroup):
    """Zoom da ponta solta (segue o anel): a corda chega sempre deitada; traço âmbar da tangente horizontal."""

    def __init__(self, cd, cx, cy, r, gx=3.75, gy=37.5):
        super().__init__()
        self._cd = (lambda c_: (lambda: c_))(cd)
        self.c, self.r, self.gx, self.gy = P3(cx, cy), r, gx, gy
        self.disco = zoom_disco(cx, cy, r)
        self.haste = Line(self.c + DOWN * r * 0.86, self.c + UP * r * 0.86, stroke_width=2.4, color=GEO)
        self.corda = VMobject().set_stroke(STEEL, 2.6)
        self.corda.joint_type = LineJointType.ROUND
        self.tg = Line(self.c, self.c + LEFT * 0.62, stroke_width=3.0, color=ANG)
        self.anel = Circle(radius=0.10).move_to(self.c).set_stroke(GEO, 2.6).set_fill(opacity=0)
        self.add(self.disco, self.haste, self.corda, self.tg, self.anel)
        self.xs = np.linspace(-0.40, 0.0, 120)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        cd = self._cd()
        t = cd.rel()
        ys = cd.ys(self.xs, t)
        y0 = float(cd.ys(np.array([0.0]), t)[0])
        X = self.c[0] + self.gx * self.xs
        Y = self.c[1] + self.gy * (ys - y0)
        ok = np.hypot(X - self.c[0], Y - self.c[1]) < self.r * 0.96
        pts = [P3(a, b) for a, b, k in zip(X, Y, ok) if k]
        if len(pts) < 2:
            pts = [self.c, self.c + LEFT * 1e-3]
        self.corda.set_points_as_corners(pts)
        return self


class PB1(C89P):
    ANTES = TIT["R1"]

    def corpo(self):
        self.b11()
        self.b12()

    def palco_ponta(self, cheg, solta, nome):
        rel = Relogio(self, t=0.0).liga(de=self.t)
        yf = y_ponta_pulsos(cheg, solta=solta)
        cd = CordaE(self, yf, rel, XP, SX, YC, SYP, -3.0, 0.0, esq="media", dir_=None, passo=1 / 6, nome=nome, no_=False)
        return rel, yf, cd

    # ═══════════════════ B1-1 · PONTA PRESA: A CORDA DE MENTIRA (alvo 05) ═══════════════════
    def b11(self):
        self.an("B1-1")
        T_a = self.tq(5) + 0.8                      # os dois chegam juntos na parede logo depois do B1-1.5
        T_m = self.alvo / FPS - 1.0                  # marca: refletido invertido a 1,47 m da parede
        P = (T_m - 1.47 - T_a)
        P = P / max(1, round(P / 7.0))
        cheg = [T_a + k * P for k in range(-8, 3)]
        cheg = [c for c in cheg if c > self.t + 3.0 or c < self.t - 6.5]
        rel, yf, cd = self.palco_ponta(cheg, False, "B1-1")
        par = parede_v(XP, YC, h=2.5, lado=1)
        x0 = tx("x = 0", XP + 0.05, YC - 1.55, size=15, cor=GEO)
        x0._coluna = False
        lg = legenda(LEG10, -7.0, -0.62)
        mc = mini_em("esq", oks=())
        col = Col(self, LIN)
        L1 = col.lin([("@PONTA PRESA: ", WH), yy_, ("(0,t)=0", WH)])
        # B1-1.1 · a corda presa numa parede
        self.b()
        self.add(cd)
        self.titulo_e(TIT["B1-1"], L1, ritmo=0.6, extra=(nasce(cd), DrawBorderThenFill(par[0]), Create(par[1])))
        self.rotulos(x0, lg, ritmo=0.35)
        self.play(*entra_cartao(mc, ritmo=0.12), run_time=1.0)
        self.add(mc)
        self.degrau("B1-1.1", "y(0,t) = 0")
        # B1-1.2 · solução geral
        L2 = col.lin([yy_, ("=", WH)] + fg("f", a_xvt()) + [("+", WH)] + fg("g", a_xvt(s="+")))
        self.linha_b(L2, rmax=1.6)
        self.degrau("B1-1.2", "y = f(x − vt) + g(x + vt)")
        # B1-1.3 · em x = 0
        L3 = col.lin([yy_, ("(0,t)=", WH)] + fg("f", [("-", WH), vv_, ("t", WH)]) + [("+", WH)] + fg("g", [vv_, ("t", WH)]) + [("=0", WH)])
        self.linha_b(L3, rmax=1.6)
        self.degrau("B1-1.3", "y(0,t) = f(−vt) + g(vt) = 0")
        # B1-1.4 · g(vt) = −f(−vt) · u = vt: g(u) = −f(−u)
        L4 = col.lin(fg("g", [vv_, ("t", WH)]) + [("=-", WH)] + fg("f", [("-", WH), vv_, ("t", WH)]))
        L4b = col.lin([("u=", WH), vv_, ("t:\\ ", WH)] + fg("g", [("u", WH)]) + [("=-", WH)] + fg("f", [("-u", WH)]))
        self.linha_b(L4, L4b, rmax=1.6)
        self.degrau("B1-1.4", "g(vt) = −f(−vt) · u = vt: g(u) = −f(−u)")
        # B1-1.p1 · nasce a corda de mentira com o pulso-imagem invertido
        self.b()
        cm = CurvaF(cd, yf, 0.0, XM1, GEO, w=1.7, op=0.55, dash=(0.10, 0.08))
        yim = y_imagem(cheg, solta=False)
        ci = CurvaF(cd, yf, 0.0, XM1, XR, w=2.2, op=0.95, dash=(0.10, 0.08), mask=lambda xs, t: np.abs(yim(xs, t)) > 0.0035)
        rcm = tx("CORDA DE MENTIRA", -1.25, 2.95, size=14, cor=GEO)
        rcm._coluna = False
        self.play(Create(cm), Create(ci), run_time=0.9)
        self.add(cm, ci)
        self.rotulos(rcm, ritmo=0.4)
        self.degrau("B1-1.p1", "corda de mentira (espelho, sem quina) com o pulso-imagem invertido")
        # B1-1.5 + p2 · os dois chegam juntos e se anulam na parede
        L5 = col.lin([yy_, ("=", WH)] + fg("f", a_xvt()) + [("-", WH)] + fg("f", [("-x-", WH), vv_, ("t", WH)]))
        self.linha_b(L5, rmax=1.6)
        self.degrau("B1-1.5", "y = f(x − vt) − f(−x − vt); encontro na parede (y = 0 sempre)")
        # B1-1.6 · espelhado e de cabeça para baixo; ✓ 1
        L6 = col.lin([("@ESPELHADO E DE CABEÇA PARA BAIXO", WH)])
        self.linha_b(L6, rmax=1.4, reserva=2.6)
        self.play(mc.chk[0].animate.set_stroke(opacity=1.0), run_time=0.5)
        self.ponte_log("✓ linha 1 (ponta presa: volta invertido)")
        self.degrau("B1-1.6", "espelhado e de cabeça para baixo · ✓ 1")
        self.fim_ancora("05_B1-1_corda_de_mentira", keep=(mc,))
        self.mc = mc

    # ═══════════════════ B1-2 · PONTA SOLTA: O ANEL NA HASTE (alvo 06) ═══════════════════
    def b12(self):
        self.an("B1-2")
        mc = self.mc
        T_m = self.alvo / FPS - 1.2                  # marca: instante do encontro (anel em 2A)
        T_1 = self.tq(4) + 1.2                       # primeiro encontro depois do B1-2.p1
        n = max(1, round((T_m - T_1) / 6.5))
        P = (T_m - T_1) / n
        cheg = [T_m - k * P for k in range(0, 12)]
        cheg = [c for c in cheg if c > self.t + 3.2 or c < self.t - 6.5]
        rel, yf, cd = self.palco_ponta(cheg, True, "B1-2")
        hs = haste_v(XP, YC + 0.2, h=3.3)
        an = anel_mob(0.16)
        an.add_updater(lambda m: m.move_to(cd.pt(0.0)))
        sT = SetaViva(lambda: ((XP - 0.2, cd.pt(0.0)[1]), (XP - 1.25, cd.pt(0.0)[1])), FC, w=3.0, ponta=0.16, larg=0.13)
        rT = rotulo_mu([FT], XP - 0.85, 0.0, size=24)
        rT.add_updater(lambda m: m.move_to(P3(XP - 0.62, cd.pt(0.0)[1] + 0.62)))
        lg = legenda(LEG10, -7.0, -0.62)
        col = Col(self, LIN)
        L1 = col.lin([("@ANEL SEM MASSA: ", WH), ("F_y", FC), ("=0", WH)])
        # B1-2.1 · o anel levinho na haste
        self.b()
        self.add(cd, an)
        self.titulo_e(TIT["B1-2"], L1, ritmo=0.6, extra=(nasce(cd), FadeIn(hs), GrowFromCenter(an)))
        self.add(sT)
        ja_escrita(rT)
        self.rotulos(lg, ritmo=0.35)
        self.play(caneta(pend_txt(rT), ritmo=0.5), run_time=0.6)
        self.degrau("B1-2.1", "anel sem massa: F_y = 0; seta F_T no anel")
        # B1-2.2 · F_y = −F_T ∂y/∂x = 0 ⇒ ∂y/∂x = 0; zoom da tangente
        L2 = col.lin([("F_y", FC), ("=-", WH), FT] + dydx(sfx=r"\,(0,t)=0"))
        L2b = col.lin([(r"\Rightarrow\ ", WH)] + dydx(sfx=r"\,(0,t)=0"))
        self.b()
        zn = ZoomAnel(cd, -1.65, -2.25, 0.9)
        lz = tx("A CORDA CHEGA DEITADA", -1.65, -3.36, size=14, cor=GEO)
        lz._coluna = False
        self.play(GrowFromCenter(zn.disco), run_time=0.5)
        self.add(zn)
        self.rotulos(lz, ritmo=0.35)
        self.escs(L2, L2b, rmax=1.6)
        self.degrau("B1-2.2", "F_y = −F_T ∂y/∂x(0,t) = 0 ⇒ ∂y/∂x(0,t) = 0; zoom da tangente")
        # B1-2.3 · f′(−vt) + g′(vt) = 0
        L3 = col.lin(fg("f'", [("-", WH), vv_, ("t", WH)]) + [("+", WH)] + fg("g'", [vv_, ("t", WH)]) + [("=0", WH)])
        self.linha_b(L3, rmax=1.6)
        self.degrau("B1-2.3", "f′(−vt) + g′(vt) = 0")
        # B1-2.4 · g′(u) = −f′(−u) ⇒ g(u) = +f(−u) (regra da cadeia)
        L4 = col.lin(fg("g'", [("u", WH)]) + [("=-", WH)] + fg("f'", [("-u", WH)]))
        L4b = col.lin([(r"\Rightarrow\ ", WH)] + fg("g", [("u", WH)]) + [("=+", WH)] + fg("f", [("-u", WH)]))
        self.linha_b(L4, L4b, rmax=1.6)
        self.degrau("B1-2.4", "g′(u) = −f′(−u) ⇒ g(u) = +f(−u)")
        # B1-2.p1 · a corda de mentira com o pulso de pé; o anel sobe a 2A
        self.b()
        cmz = CurvaF(cd, yf, 0.0, XM1, GEO, w=1.7, op=0.55, dash=(0.10, 0.08))
        yim = y_imagem(cheg, solta=True)
        ci = CurvaF(cd, yf, 0.0, XM1, XR, w=2.2, op=0.95, dash=(0.10, 0.08), mask=lambda xs, t: np.abs(yim(xs, t)) > 0.0035)
        rcm = tx("CORDA DE MENTIRA", -0.95, 0.42, size=14, cor=GEO)
        rcm._coluna = False
        y2a = YC + SYP * 2 * A0
        s2 = seta_dupla_v(-0.35, YC, y2a, X, w=2.0)
        guia = DashedLine(P3(XP + 0.2, y2a), P3(-0.2, y2a), dash_length=0.05, stroke_width=1.2, color=GEO).set_stroke(opacity=0.6)
        r2 = rotulo_mu([("2A", X)], -0.02, (YC + y2a) / 2, size=24)
        self.play(Create(cmz), Create(ci), run_time=0.9)
        self.add(cmz, ci)
        self.play(Create(s2), Create(guia), run_time=0.6)
        self.rotulos(rcm, r2, ritmo=0.4)
        self.degrau("B1-2.p1", "corda de mentira com o pulso de pé; anel sobe a 2A")
        # B1-2.5 · espelhado e de pé; ✓ 2
        L5 = col.lin([("@ESPELHADO E DE PÉ", WH)])
        self.linha_b(L5, rmax=1.4, reserva=3.0)
        self.play(mc.chk[1].animate.set_stroke(opacity=1.0), run_time=0.5)
        self.ponte_log("✓ linha 2 (ponta solta: volta de pé)")
        self.degrau("B1-2.5", "espelhado e de pé · ✓ 2")
        self.ate_t(T_m)
        print(f"[encontro] anel em {float(cd.ys(np.array([0.0]))[0]) * 100:.3f} cm (2A = {2 * A0 * 100:.1f} cm)")
        self.marca("06_B1-2_anel_na_haste")
        self.fecha_ancora(keep=())
