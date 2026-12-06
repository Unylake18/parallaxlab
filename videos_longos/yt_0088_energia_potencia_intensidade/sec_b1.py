"""yt_0088 · PB1 = B1-1 o lado esquerdo puxa o direito (alvo 05) · B1-2 potência = força × velocidade (alvo 06) ·
B1-3 a energia só vai para a frente (alvo 07). Palco padrão: corda x −7…−1, eixo y = 1,5, 15 u/m."""
from a88 import *  # noqa: F401,F403
from a88 import _casa, _base_y  # noqa: F401

PER_P = 4.6                         # período de repetição dos pulsos do B1-3 (s)


def P_tp(tp):
    """P (W) que atravessa x = 2,0 m, em função do tempo desde a entrada do pulso (centro em −0,3 + tp)."""
    return float(FT1 * V1 * tri_p(np.array([2.0 - (-0.3 + tp)]))[0] ** 2)


def P_pulso_2(t):
    return P_tp(t % PER_P)


class PB1(C88P):
    ANTES = TIT["R1"]

    def corpo(self):
        self.b11()
        self.b12()
        self.b13()

    # ═══════════════════ B1-1 · O LADO ESQUERDO PUXA O DIREITO (alvo 05) ═══════════════════
    def b11(self):
        self.an("B1-1")
        col = Coluna(self, COL_YS)
        SC = 1.3
        par = lambda u: SC * (0.09 * ((-4.0 + (np.asarray(u, float) + 4.0) / SC) + 6.5) ** 2 - 0.9)   # u = x na tela
        ue = np.linspace(-7.0, -1.5, 300)
        x0p = -4.0
        y0p = float(par(x0p))
        sl = 0.18 * (-4.0 + 6.5)                    # inclinação (a mesma, a escala é igual nos dois eixos)
        ang = math.atan(sl)
        esq = pc(ue[ue <= x0p], par(ue[ue <= x0p]), STEEL, w=3.2, op=0.45)
        dir_ = pc(ue[ue >= x0p], par(ue[ue >= x0p]), STEEL, w=3.2)
        corte = tracejado((x0p, -2.5), (x0p, 2.25), GEO, 1.4, 0.8, dash=0.12)
        rp = linha([("@PONTO ", GEO), ("x", WH)], size=24, tsize=15.6)
        poe_em(rp, x0p, 2.45, "center")
        rp._coluna = False
        bol = Circle(radius=0.09).set_fill(CONTA, 1).set_stroke(MAS, 1.3).move_to(P3(x0p, y0p)).set_z_index(6)
        lg = leg("TRECHO AMPLIADO, SEM ESCALA", -7.0, -3.1)
        # contas ao longo da curva (a vizinha do ponto fica a ≥ 0,25 u dele) e uma conta termina a curva em x = −1,5
        xb = list(np.arange(-6.85, -1.6, 0.55)) + [-1.5]
        contas = VGroup(*[Circle(radius=0.085).set_fill(CONTA, 1).set_stroke(MAS, 1.3).move_to(P3(float(u), float(par(u)))).set_z_index(5)
                          for u in xb if abs(u - x0p) > 0.45])
        self.titulo(TIT["B1-1"], rt=1.2, extra=(Create(esq), Create(dir_)))
        self.rotulos(lg, ritmo=0.35)
        self.play(Create(corte), GrowFromCenter(bol), run_time=1.0)
        self.play(*E(rp, ritmo=0.45), run_time=1.2)
        self._reg_pena(rp)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in contas], lag_ratio=0.35), run_time=max(2.0, self.tb() - self.t - 1.0))
        # B1-1.p1 · a força que o lado esquerdo faz no direito
        self.b()
        Lf = 2.0
        fx, fy = -Lf * math.cos(ang), -Lf * math.sin(ang)
        sFT = SetaF((x0p, y0p), (x0p + fx, y0p + fy), FC, w=2.8, ponta=0.22, larg=0.18).set_z_index(7)
        rFT = rot_m([FT_], x0p + fx - 0.25, y0p + fy - 0.25, size=24, ha="right")
        sFx = SetaF((x0p, y0p), (x0p + fx, y0p), FC, w=2.0, ponta=0.16, larg=0.13).set_z_index(6)
        rFx = rot_m([Fx_], x0p + fx / 2, y0p + 0.22, size=22, ha="center")
        sFy = SetaF((x0p, y0p), (x0p, y0p + fy), FC, w=2.2, ponta=0.17, larg=0.14).set_z_index(7)
        rFy = rot_m([Fy_], x0p + 0.30, y0p + fy * 0.78, size=22, ha="left")
        guia = tracejado((x0p + fx, y0p), (x0p + fx, y0p + fy), FC, 1.2, 0.7, dash=0.09)
        self.esp([Create(sFT)], E(rFT, ritmo=0.5), [Create(sFx), Create(guia)], E(rFx, ritmo=0.5), [Create(sFy)], E(rFy, ritmo=0.5), reserva=0.8)
        self.degrau("B1-1.p1", "F_T para trás e para baixo; componentes F_x e F_y")
        # B1-1.1
        self.b()
        L1 = Fm([Fy_, "=-", FT_, r"\,\mathrm{sen}\,", th_])
        col.escreve(L1, rmax=10.0)
        self.degrau("B1-1.1", "F_y = −F_T sen θ")
        # B1-1.p2 + B1-1.2 · o triângulo da inclinação (fora da curva) e o tg θ que voa
        self.b()
        W_ = 1.3
        tx_, ty_ = x0p, y0p - 0.30
        h1 = seg((tx_, ty_), (tx_ + W_, ty_), GEO, 1.9)
        h2 = seg((tx_ + W_, ty_), (tx_ + W_, ty_ + sl * W_), X, 2.4)
        h3 = tracejado((tx_, ty_), (tx_ + W_, ty_ + sl * W_), WH, 1.2, 0.8, dash=0.09)
        arco = Arc(radius=0.55, start_angle=0, angle=ang, arc_center=P3(tx_, ty_)).set_stroke(ANG, 2.0)
        rth = rot_m([th_], tx_ + 0.98, ty_ + 0.12, size=22, ha="left")
        rtg = rot_m([(r"\mathrm{tg}\,", WH), th_, ("=", WH)] + dyx(), tx_ + W_ + 0.25, ty_ + sl * W_ / 2 - 0.12, size=22, ha="left")
        self.play(Create(h1), Create(h2), Create(h3), Create(arco), run_time=1.4)
        self.rotulos(rth, rtg, ritmo=0.5)
        L2 = Fm([(r"\mathrm{sen}\,", WH), th_, (r"\approx\mathrm{tg}\,", WH), th_, ("=", WH)] + dyx())
        col._lugar(L2)
        self.voaA(L2, [rtg], nota="tg θ voa do triângulo")
        self.degrau("B1-1.2", "sen θ ≈ tg θ = ∂y/∂x (tg θ voa)")
        # B1-1.3
        self.b()
        L3 = Fm([Fy_, "=-", FT_, r"\,"] + dyx())
        col.escreve(L3, rmax=4.5)
        self.degrau("B1-1.3", "F_y = −F_T ∂y/∂x")
        # B1-1.4
        self.b()
        L4 = Fm(dyx() + [(r"=0{,}20:\ \mathrm{sen}\,", WH), th_, (r"=0{,}196\ \ (2\,\%)", WH)])
        col.escreve(L4, rmax=3.6, reserva=1.4)
        self.degrau("B1-1.4", "∂y/∂x = 0,20: sen θ = 0,196 (2 %)")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("05_B1-1_forca_transversal")
        self.fecha_ancora(keep=(), antes=0.45)

    # ═══════════════════ B1-2 · POTÊNCIA = FORÇA × VELOCIDADE (alvo 06) ═══════════════════
    def b12(self):
        self.an("B1-2")
        col = Coluna(self, COL_SLOT)
        rel = Relogio(self, t=0.0).liga(de=0.0)
        cd = corda_padrao(self, y_reg, rel, nome="B1-2")
        self.add(cd)
        lg = leg(LEG10 + " · P NO PONTO x = 1,5 m", -7.0, -3.1)
        XM = 1.5
        px_ = float(cd.X(XM))
        an_ = cd.anel(XM, ANG)
        guia = tracejado((px_, 0.25), (px_, 2.5), GEO, 1.1, 0.7, dash=0.11)
        def sk():
            return math.sin(K1 * XM - W1 * rel())
        FY = lambda: (0.5 / (2 * K1 * A1)) * (2 * K1 * A1 * sk())            # F_y = −F_T ∂y/∂x = 2 k A sen(...)  (N) · escala livre
        VYv = lambda: (0.5 / (W1 * A1)) * (W1 * A1 * sk())
        py = lambda: float(cd.pt(XM)[1])
        sF = SetaViva(lambda: ((px_ - 0.17, py()), (px_ - 0.17, py() + FY())), FC, w=2.2, ponta=0.15, larg=0.12)
        sV = SetaViva(lambda: ((px_ + 0.17, py()), (px_ + 0.17, py() + VYv())), VEL, w=2.2, ponta=0.15, larg=0.12)
        sF.set_z_index(8)
        sV.set_z_index(8)
        rF = rot_m([Fy_], 0, 0, size=22, ha="center")
        rV = rot_m(dyt(), 0, 0, size=22, ha="center")
        vis = ValueTracker(0.0)
        RotVivo.segue(rF, lambda: (px_ - 0.17 - 0.15 - 0.45, py() + FY() / 2), vis=vis)
        RotVivo.segue(rV, lambda: (px_ + 0.17 + 0.15 + 0.55, py() + VYv() / 2), vis=vis)
        Pv = lambda: 25.0 * MU1 * V1 * (W1 * A1 * sk()) ** 2
        sP = SetaViva(lambda: ((px_ + 0.30, 2.9), (px_ + 0.30 + max(Pv(), 0.02), 2.9)), CI, w=2.4, ponta=0.18, larg=0.15)
        rP = rot_m([P_], 0, 0, size=24, ha="center")
        visP = ValueTracker(0.0)
        RotVivo.segue(rP, lambda: (px_ + 0.62 + max(Pv(), 0.02), 2.78), vis=visP)
        pan = painel_pt(-7.0, -2.25, 6.0, 1.5)
        tau0 = {"t": 0.0}
        curP = pan.curva(lambda t: MU1 * V1 * (W1 * A1 * math.sin(K1 * XM - W1 * t)) ** 2, lambda: rel() - tau0["t"], 1.0, 25.0, 6.0, cor=CI, w=3.0)
        pt = Dot(radius=0.06, color=CI).set_z_index(9)
        pt.add_updater(lambda m: m.move_to(curP.ponta()).set_opacity(0.0 if rel() - tau0["t"] <= 1e-3 or rel() - tau0["t"] >= 6.0 else 1.0))
        # B1-2.1 (1ª frase da âncora: título e P = F_y v_y juntos)
        self.b()
        L1 = Fm([P_, "=", Fy_, r"\,", ("v_y", VEL)])
        col._lugar(L1)
        self.titulo_e(TIT["B1-2"], L1, ritmo=0.9, extra=(*nasce_corda(cd),))
        self.play(Create(an_), Create(guia), run_time=0.7)
        self.rotulos(lg, ritmo=0.35)
        self.degrau("B1-2.1", "P = F_y v_y")
        # B1-2.2 + B1-2.p1
        self.b()
        L2 = Fm([("v_y", VEL), "="] + dyt())
        tau0["t"] = rel()
        self.add(sF, sV, rF, rV, vis)
        self.play(vis.animate.set_value(1.0), run_time=0.7)
        self.add(pt)
        self.play(*entra_painel(pan, ritmo=0.45), run_time=1.0)
        self.add(curP)
        self.add(sP, rP, visP)
        self.play(visP.animate.set_value(1.0), run_time=0.5)
        col.escreve(L2, rmax=1.8, reserva=1.0)
        self.degrau("B1-2.2", "v_y = ∂y/∂t; setas F_y e ∂y/∂t; painel P × t")
        # B1-2.3 · P(x,t) = −F_T (∂y/∂x)(∂y/∂t) → slot
        self.b()
        L3 = Fm([P_, "(x,t)=-", FT_, r"\,("] + dyx(")") + [("(", WH)] + dyt(")"))
        col._lugar(L3)
        self.voaA(L3, [L1, L2], nota="F_y e v_y viram as derivadas")
        self.sobe_slot(L3)
        col.libera(L3)
        self.persiste(L3)
        self.slot = L3
        self.degrau("B1-2.3", "P(x,t) = −F_T (∂y/∂x)(∂y/∂t) vai ao slot")
        # B1-2.4
        self.b()
        L4 = linha([P_, "=0", ("@ ONDE ", WH)] + dyx() + ["=0", ("@ OU ", WH)] + dyt() + ["=0"])
        col.escreve(L4, rmax=3.2, reserva=1.4)
        self.degrau("B1-2.4", "P = 0 onde ∂y/∂x = 0 ou ∂y/∂t = 0")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("06_B1-2_potencia")
        # a emenda para o B1-3 deixa só o slot (moldura + fórmula)
        mo_slot = [m for m in self.mobjects if isinstance(m, RoundedRectangle) and abs(m.get_center()[1] - SLOT_Y) < 0.1][0]
        self.slot_mo = mo_slot
        self.fecha_ancora(keep=(self.slot, mo_slot), antes=0.45)

    # ═══════════════════ B1-3 · A ENERGIA SÓ VAI PARA A FRENTE (alvo 07) ═══════════════════
    def b13(self):
        self.an("B1-3")
        col = Coluna(self, COL_SLOT)
        rel = Relogio(self, t=-0.6).liga(de=-0.6)
        go = {"t0": None}
        tpf = lambda: ((rel() - go["t0"]) % PER_P) if go["t0"] is not None else -1.0
        cpf = lambda: -0.3 + tpf() if go["t0"] is not None else -9.0
        cd = corda_padrao(self, lambda xs, t: tri(np.asarray(xs, float) - cpf()), rel, mao=False, nome="B1-3")
        lg = leg(LEG10 + " · P NO PONTO x = 2,0 m", -7.0, -3.1)
        an_ = cd.anel(2.0, ANG)
        pan = painel_pt(-7.0, -2.25, 6.0, 1.5)
        curP = pan.curva(P_tp, lambda: max(0.0, tpf()), 1.0, 12.5, PER_P, cor=CI, w=3.0, n=500)
        lab = Fm([("0{,}080\\,\\mathrm{W}", WH)], size=24, caneta=False)
        poe_em(lab, -7.0 + 1.7, -2.25 + 1.0 + 0.16, "center")
        lab._coluna = False
        ja_escrita(lab)
        lab.add_updater(lambda m: m.set_opacity(1.0 if tpf() > 2.0 else 0.0))
        hl = tracejado((-7.0 + 0.4, -2.25 + 1.0), (-7.0 + 1.4, -2.25 + 1.0), CI, 1.1, 0.7, dash=0.09)
        hl.add_updater(lambda m: m.set_stroke(CI, 1.1, 0.7 if tpf() > 2.0 else 0.0))
        ja_escrita(hl)
        pt = Dot(radius=0.06, color=CI).set_z_index(9)
        pt.add_updater(lambda m: m.move_to(curP.ponta()).set_opacity(0.0 if tpf() <= 1e-3 or tpf() >= PER_P - 1e-3 else 1.0))
        sv = SetaViva(lambda: ((float(cd.X(cpf())) + 0.6, 1.5 + 15 * HQ + 0.25), (float(cd.X(cpf())) + 1.6, 1.5 + 15 * HQ + 0.25))
                      if 0.2 <= cpf() <= 3.2 else None, VEL, w=2.2, ponta=0.17, larg=0.14)
        rvv = rot_m([v_], 0, 0, size=22, ha="center")
        RotVivo.segue(rvv, lambda: ((float(cd.X(cpf())) + 1.95, 1.5 + 15 * HQ + 0.15)))
        rvv.add_updater(lambda m: m.set_opacity(1.0 if 0.2 <= cpf() <= 3.2 else 0.0))
        ja_escrita(rvv)
        # B1-3.1 + B1-3.p1 · a mão sai, o pulso entra, painel traça P
        self.b()
        go["t0"] = rel()          # o pulso já anda desde o 1º quadro (N4 = 0)
        L1 = Fm([y_, "=", ("f", X), "(x-", v_, "t)"])
        col._lugar(L1)
        self.add(cd)
        self.titulo_e(TIT["B1-3"], L1, ritmo=0.9, extra=(FadeIn(cd), Create(an_), *entra_painel(pan, ritmo=0.4), caneta(pend_txt(lg), ritmo=0.3)))
        self.add(sv, rvv)
        self.add(curP, pt, lab, hl)
        self.degrau("B1-3.1", "y = f(x − vt)")
        # B1-3.2
        self.b()
        L2 = Fm(dyt() + [r"=", ("f'", X), r"\cdot(-", v_, r")\ \ ;\ \ "] + dyx() + ["=", ("f'", X), r"\cdot 1"])
        col.escreve(L2, rmax=4.5)
        self.degrau("B1-3.2", "regra da cadeia")
        # B1-3.3
        self.b()
        L3 = Fm(dyt() + ["=-", v_, r"\,"] + dyx())
        col.escreve(L3, rmax=4.5)
        self.degrau("B1-3.3", "∂y/∂t = −v ∂y/∂x")
        # B1-3.4 · os dois menos se cancelam (glyph map)
        self.b()
        L4a = Fm([P_, "=-", FT_, r"\,("] + dyx(")") + [("(-", WH), v_, r"\,"] + dyx(")"))
        L4b = Fm([(r"\ \ =", WH), FT_, r"\,", v_, r"\,("] + dyx(")^2") + [r"\geq 0"])
        col.escreve(L4a, rmax=1.8, reserva=2.2)
        col._lugar(L4b)
        self.gmA("B1-3.4", L4a, L4b, copia=True, rt=1.3)
        self.degrau("B1-3.4", "P = F_T v (∂y/∂x)² ≥ 0")
        # B1-3.5 · a rampa
        self.b()
        L5 = linha([("@RAMPA: ", WH), P_, r"=2{,}0\cdot 1{,}0\cdot (0{,}20)^2=0{,}080\,\mathrm{W}"])
        col.escreve(L5, rmax=3.2, reserva=6.0)
        self.degrau("B1-3.5", "rampa: P = 0,080 W")
        # marca: bico em x = 2,15 m (t ≡ 1,85 mod período)
        t_fim = self.alvo / FPS - 0.9
        cands = []
        for k in range(0, 40):
            tt = self.t + 0.0 + (k / FPS)
            r_ = rel() + (tt - self.t)
            if abs(((r_ - 1.85 + PER_P / 2) % PER_P) - PER_P / 2) < 0.5 / FPS and tt <= t_fim:
                cands.append(tt)
        # procura o instante, depois do fim da conta, em que o bico passa por 2,15 m
        dt_ = (2.45 - tpf()) % PER_P
        alvo_t = self.t + dt_
        while alvo_t > t_fim - 0.0:
            alvo_t -= PER_P
        if alvo_t > self.t:
            self.ate_t(alvo_t)
        self.marca("07_B1-3_pulso_P")
        self.fecha_ancora(keep=())
