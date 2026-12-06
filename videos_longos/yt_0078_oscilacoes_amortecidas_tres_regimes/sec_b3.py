"""yt_0078 · PB3 = B3-1 envoltória · B3-2 quarto de círculo · B3-3 condições iniciais ·
B3-4 tempo de decaimento · B3-5 decremento logarítmico (alvos 10–14) · v3.
v3: caneta no ritmo da fala (esc_fala/esc_n) + laços de física (Laco/Alterna/Varre/Cursor): a curva nunca é redesenhada,
só bloco, ponto e cursor andam; bancada padrão (mesma largura do B1); equilíbrio só abaixo do bloco; 2ª curva do B3-3
tracejada; 0,2 ω₀ em branco; sem linha começando por '='."""
from v3util import *  # noqa: F401,F403
from v4b import ticks_v4  # noqa: E402


def segue(m, f):
    """Mantém m ancorado em f() por deslocamento relativo (compatível com a caneta glifo a glifo)."""
    m._ult = f()

    def up(mm):
        p = f()
        mm.shift(p - mm._ult)
        mm._ult = p

    m.add_updater(up)
    return m


def yl(k, y0=1.75, dy=0.70):
    return y0 - dy * k


class PB3(Base):
    ANTES = "UM DISCRIMINANTE, TRÊS REGIMES"

    def corpo(self):
        ig_ag = integ_liq("ÁGUA", tmax=8.0)
        ESC = BANC["esc"]                           # 0,10 m → 0,60 u na bancada (pistão sempre dentro da camisa)

        # ═══════════════════════════════════════════════════════════════════════
        # B3-1 · SUBCRÍTICO: O COSSENO DENTRO DA ENVOLTÓRIA (alvo 10)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B3-1")
        ox1, oy1, sy1 = -7.0, 1.0, 16.0             # origem (−7, 1); 1 u = 1 s; 10 cm = 1,6 u
        eix1 = painel_eixos(ox1, oy1, 6.2, 1.8, hneg=1.8, rot_x="t", roty=(("x", X),))
        tks1 = ticks_v4(ox1, oy1, [1, 2, 3, 4, 5, 6], 1.0)
        ts1 = np.linspace(0.0, 6.0, 600)
        xs1, _ = ig_ag.amostra(ts1)

        # laço: 1º ciclo a 0,5× (traça a curva uma única vez); depois a água solta de novo a 1× (≈ 6,5 s/ciclo)
        lc1 = Laco(self, per=6.0, escs=(0.5, 1.0), pausa=0.5)
        cur1c = curva_cursor(ig_ag.x, lc1.tau1, ox1, oy1, 1.0, sy1, X, 6.0, w=3.8, n=300)
        cs1 = Cursor(ig_ag.x, lc1.tau, ox1, oy1, 1.0, sy1, cor=TURQ)
        ap1 = Ap(self, lambda: [
            o_bancada_a(BANC["piso"], d=lc1.desl(lambda tt: ig_ag.x(tt) * ESC), liq="ÁGUA", **banc_args())
        ])
        leq1 = tracejado((BANC["eq"], BANC["piso"] - 0.24), (BANC["eq"], BANC["piso"] - 0.02), WH, 1.4, 0.7)   # só abaixo do bloco

        self.add(cur1c, cs1)
        entra_cena(self, "SUBCRÍTICO: O COSSENO DENTRO DA ENVOLTÓRIA",
                   extra=(ap1.ver(), cs1.ver(), *E(eix1, tks1, leq1, ritmo=0.35)), rt=0.7)
        lc1.t0 = self.tc()

        self.b()
        l1_1 = L([(r"\gamma", HEAT), ("<", WH), (r"\omega_0", VEL), (r"\Rightarrow", WH),
                  (r"\gamma^2", HEAT), ("-", WH), (r"\omega_0^2", VEL), ("<0", WH)], yl(0))
        self.esc_fala(l1_1)

        # Gatilho 2: a raiz de número negativo (conta inteira) → r = −γ ± iω_d
        self.b()
        raiz_a = RZ([(r"\gamma^2", HEAT), ("-", WH), (r"\omega_0^2", VEL)], size=M_COL)
        raiz_b = RZ([("-(", WH), (r"\omega_0^2", VEL), ("-", WH), (r"\gamma^2", HEAT), (")", WH)], size=M_COL)
        raiz_c = RZ([(r"\omega_0^2", VEL), ("-", WH), (r"\gamma^2", HEAT)], size=M_COL)
        l1_2a = L([raiz_a, ("=", WH), raiz_b, ("=i", WH), raiz_c], yl(1))
        l1_2 = L([("r=-", WH), (r"\gamma", HEAT), (r"\pm i", WH), (r"\omega_d", VEL)], yl(2))
        esc_n(self, [(l1_2a, 1.5), (l1_2, 0.8)])
        self.degrau("B3-1.2a", "sqrt(g^2-w0^2) = sqrt(-(w0^2-g^2)) = i sqrt(w0^2-g^2)")
        self.degrau("B3-1.2b", "r = -g ± i wd")

        self.b()
        l1_3 = L([(r"\omega_d", VEL), ("=", WH), RZ([(r"\omega_0^2", VEL), ("-", WH), (r"\gamma^2", HEAT)], size=M_COL)], yl(3))
        self.esc_fala(l1_3)

        self.b()
        l1_4 = L([(r"e^{i\theta}=\cos\theta+i\,\mathrm{sen}\,\theta", WH)], yl(4))
        self.esc_fala(l1_4)

        # Gatilho 5: e^{rt} = e^{−γt} e^{±iω_d t} → x(t) + envoltórias
        self.b()
        cores_e = [WH] * 14
        cores_e[6], cores_e[11], cores_e[12] = HEAT, VEL, VEL
        l1_5a = L([(r"e^{rt}=e^{-\gamma t}e^{\pm i\omega_d t}", cores_e)], yl(5))
        l1_5 = L([("x(t)", X), ("=", WH), ("A", X), (r"e^{-\gamma t}", [WH, WH, HEAT, WH]),
                  (r"\cos(", WH), (r"\omega_d", VEL), ("t+", WH), (r"\varphi", ANG), (")", WH)], yl(6))
        env_up = pct(ox1 + ts1, oy1 + 0.10 * np.exp(-GAM["ÁGUA"] * ts1) * sy1, HEAT, w=2.4, op=0.92, passo=0.14)
        env_dn = pct(ox1 + ts1, oy1 - 0.10 * np.exp(-GAM["ÁGUA"] * ts1) * sy1, HEAT, w=2.4, op=0.92, passo=0.14)
        rot_env = pend_txt(Fm([("A", HEAT), (r"e^{-\gamma t}", HEAT)], size=23, caneta=False).move_to(P3(ox1 + 1.55, oy1 + 1.45)))
        esc_n(self, [(l1_5a, 0.8), (l1_5, 1.2)], extras={1: (*E(env_up, env_dn, ritmo=0.4), caneta(rot_env, ritmo=0.5))})
        self.degrau("B3-1.5a", "e^{rt} = e^{-gt} e^{± i wd t}")

        # Gatilho 6: ENVOLTÓRIA + mini-cartão ENSINO MÉDIO (✓ na linha 1)
        self.b()
        l1_6 = L([("@ENVOLTÓRIA: ", WH), (r"\pm A", X), (r"e^{-\gamma t}", HEAT)], yl(7))
        mc1_g, mc1_ok = mini_cartao_em(0)
        self.esc_fala(l1_6, tpena=max(0.8, self.ritmo_gat()["t_pena"] - 0.95))
        self.play(DrawBorderThenFill(mc1_g[0]), *[caneta(pend_txt(t_), ritmo=0.14) for t_ in mc1_g[1:]], run_time=0.6)
        self.play(Create(mc1_ok), run_time=0.35)
        rlog(self, 0.95)
        self.ponte_log("B3-1.6 mini-cartão ENSINO MÉDIO linha 1 ✓")
        t_mc1 = self.tc()

        self.marca("10_B3-1_envoltoria")
        espera1 = max(0.3, 3.5 - (self.tc() - t_mc1))
        self.wait(min(espera1, max(0.3, self.resta() - 1.5)))
        self.play(FadeOut(mc1_g), FadeOut(mc1_ok), run_time=0.4)
        self.remove(mc1_g, mc1_ok)
        para_lacos(self, lc1)

        # ═══════════════════════════════════════════════════════════════════════
        # B3-2 · A FREQUÊNCIA TAMBÉM CAI (alvo 11 — quarto de círculo + selo)
        # ═══════════════════════════════════════════════════════════════════════
        sai_cena(self)
        self.an("B3-2")
        cx2, cy2, R2 = -6.0, -2.0, 3.9      # v4: quarto de círculo 1,3×
        arco2 = Arc(radius=R2, start_angle=0.0, angle=PI / 2, arc_center=P3(cx2, cy2)).set_stroke(VEL, 3.2)
        eh2 = seg((cx2, cy2), (cx2 + R2 + 0.45, cy2), DIM, 2.0)
        ev2 = seg((cx2, cy2), (cx2, cy2 + R2 + 0.45), DIM, 2.0)

        ang_t = ValueTracker(math.radians(82.0))
        al_tri = ValueTracker(0.0)
        cat_g = VMobject().set_stroke(HEAT, 4.2)
        cat_w = VMobject().set_stroke(VEL, 3.4)
        hip_w = VMobject().set_stroke(VEL, 2.2)
        pt2 = ponto(cx2, cy2 + R2, r=0.10, cor=WH)
        lbl_hip = pend_txt(Fm([(r"\omega_0", VEL)], size=24, caneta=False))
        lbl_g = pend_txt(Fm([(r"\gamma", HEAT)], size=26, caneta=False))
        lbl_w = pend_txt(Fm([(r"\omega_d", VEL)], size=26, caneta=False))

        def pos_tri():
            a = ang_t.get_value()
            return cx2 + R2 * math.cos(a), cy2 + R2 * math.sin(a)

        def up_tri(_):
            px_, py_ = pos_tri()
            al = al_tri.get_value()
            cat_g.set_points_as_corners([P3(cx2, cy2), P3(px_, cy2)]).set_stroke(HEAT, 4.2, al)
            cat_w.set_points_as_corners([P3(px_, cy2), P3(px_, py_)]).set_stroke(VEL, 3.4, al)
            hip_w.become(tracejado((cx2, cy2), (px_, py_), VEL, 2.2, 0.9, dash=0.12))
            hip_w.set_stroke(opacity=0.9 * al)
            pt2.move_to(P3(px_, py_)).set_opacity(al)

        grp_tri = VGroup(cat_g, cat_w, hip_w, pt2)
        grp_tri.add_updater(up_tri)
        up_tri(grp_tri)
        lbl_hip.move_to(P3(cx2 + R2 * math.cos(math.radians(82.0)) / 2 - 0.42, cy2 + R2 * math.sin(math.radians(82.0)) / 2 + 0.22))
        lbl_g.move_to(P3(cx2 + R2 * math.cos(math.radians(82.0)) / 2, cy2 - 0.34))
        lbl_w.move_to(P3(cx2 + R2 * math.cos(math.radians(82.0)) + 0.40, cy2 + R2 * math.sin(math.radians(82.0)) / 2))
        segue(lbl_hip, lambda: P3((cx2 + pos_tri()[0]) / 2 - 0.42, (cy2 + pos_tri()[1]) / 2 + 0.22))
        segue(lbl_g, lambda: P3((cx2 + pos_tri()[0]) / 2, cy2 - 0.34))
        segue(lbl_w, lambda: P3(pos_tri()[0] + 0.40, (cy2 + pos_tri()[1]) / 2))

        # laço v3: o ponto vai e volta em γ (0 → ω₀ → 0), 5 s por ida-e-volta, com ω_d mudando
        lz = {"on": False, "t0": 0.0, "phi": 0.0, "t_stop": None}

        def up_ang(m):
            if lz["on"]:
                t_ = self.tc() if lz["t_stop"] is None else min(self.tc(), lz["t_stop"])
                m.set_value(math.radians(45.0 + 45.0 * math.cos(2 * math.pi * (t_ - lz["t0"]) / 5.0 + lz["phi"])))

        ang_t.add_updater(up_ang)
        self.add(ang_t, grp_tri)

        def liga_laco():
            c_ = max(-1.0, min(1.0, (math.degrees(ang_t.get_value()) - 45.0) / 45.0))
            lz.update(on=True, t0=self.tc(), phi=math.acos(c_), t_stop=None)

        entra_cena(self, "A FREQUÊNCIA TAMBÉM CAI",
                   extra=(*E(arco2, eh2, ev2, ritmo=0.35), al_tri.animate.set_value(1.0),
                          caneta(lbl_g, ritmo=0.4), caneta(lbl_w, ritmo=0.4), caneta(lbl_hip, ritmo=0.4)), rt=0.7)
        liga_laco()                                         # o ponto já vai e volta em γ desde a entrada (a fala segue explicando)

        # Gatilho 1 (B3-2.1): selo EM + ω_d < ω₀
        self.b()
        sl2 = selo_em(0.0)
        l2_1 = L([(r"\omega_d", VEL), ("<", WH), (r"\omega_0", VEL)], yl(0))
        self.esc_fala(l2_1, extra=(*E(sl2, ritmo=0.35),))
        self.ponte_log("B3-2.1 selo O QUE O ENSINO MÉDIO NÃO MOSTRA (y=+3,05)")

        # Gatilho 2 (B3-2.2): ω_d² + γ² = ω₀²; o ponto desliza (1ª vez) mostrando Pitágoras; depois o laço
        self.b()
        l2_2 = L([(r"\omega_d^2", VEL), ("+", WH), (r"\gamma^2", HEAT), ("=", WH), (r"\omega_0^2", VEL)], yl(1))
        self.esc_fala(l2_2, tpena=max(0.8, self.ritmo_gat()["t_pena"] - 2.5))
        t_a = self.t
        lz["on"] = False                                    # o deslize de Pitágoras assume o ponto; depois o laço volta
        self.play(ang_t.animate.set_value(math.radians(40.0)), run_time=1.5)
        self.play(ang_t.animate.set_value(math.radians(55.0)), run_time=1.0)
        rlog(self, self.t - t_a)
        liga_laco()

        # Gatilho 3 (B3-2.3): ÁGUA, contas inteiras: ω₀² = 40; γ = 0,40, γ² = 0,16; ω_d = √(40 − 0,16)
        self.b()
        l2_3a = L([("@ÁGUA: ", WH), (r"\omega_0^2", VEL), ("=k/m=20/0{,}50=40", WH)], yl(2))
        a_ag = math.acos(0.063)
        a_02 = math.acos(0.20)
        p_ag = ponto(cx2 + R2 * math.cos(a_ag), cy2 + R2 * math.sin(a_ag), r=0.075, cor=LIQ_COR["ÁGUA"])
        t_ag = tx("ÁGUA", cx2 + R2 * math.cos(a_ag) + 0.14, cy2 + R2 * math.sin(a_ag) + 0.56, size=14, cor=LIQ_COR["ÁGUA"], ha="left")
        p_02 = ponto(cx2 + R2 * math.cos(a_02), cy2 + R2 * math.sin(a_02), r=0.075, cor=WH)
        t_02 = Fm([(r"0{,}2\,\omega_0", WH)], size=22, caneta=False)
        poe_em(t_02, cx2 + R2 * math.cos(a_02) + 0.28, cy2 + R2 * math.sin(a_02) + 0.30, "left")   # v4: 0,3 u acima do arco, à direita do ponto (fora da vertical de ω_d)
        l2_3b = L([(r"\gamma", HEAT), ("=", WH), ("b", HEAT), ("/2", WH), ("m", MAS), ("=0{,}40/1{,}0=0{,}40", WH),
                   (r"\Rightarrow", WH), (r"\gamma^2", HEAT), ("=0{,}16", WH)], yl(3))
        n_l = 4
        linhas3 = [(l2_3a, 1.2)]
        if l2_3b.get_right()[0] > XMAX:
            l2_3b = L([(r"\gamma", HEAT), ("=", WH), ("b", HEAT), ("/2", WH), ("m", MAS), ("=0{,}40/1{,}0=0{,}40", WH)], yl(3))
            l2_3b2 = L([(r"\Rightarrow", WH), (r"\gamma^2", HEAT), ("=0{,}16", WH)], yl(4))
            linhas3 += [(l2_3b, 1.3), (l2_3b2, 0.8)]
            n_l = 5
        else:
            linhas3 += [(l2_3b, 1.6)]
        l2_3c = L([(r"\omega_d", VEL), (r"=\sqrt{40-0{,}16}=6{,}312\,\mathrm{rad/s}", WH)], yl(n_l))
        linhas3 += [(l2_3c, 1.2)]
        esc_n(self, linhas3, extras={0: (GrowFromCenter(p_ag), GrowFromCenter(p_02),
                                         caneta(pend_txt(t_ag), ritmo=0.4), caneta(pend_txt(t_02), ritmo=0.4))})
        self.degrau("B3-2.3a", "w0^2 = k/m = 20/0,50 = 40")
        self.degrau("B3-2.3b", "g = b/2m = 0,40/1,0 = 0,40 => g^2 = 0,16")
        self.degrau("B3-2.3c", "wd = sqrt(40-0,16) = 6,312 rad/s")
        n_l += 1

        # Gatilho 4 (B3-2.4): ω₀ = 6,325 rad/s: 0,2 % MAIS LENTO
        self.b()
        l2_4 = L([(r"\omega_0", VEL), (r"=6{,}325\,\mathrm{rad/s}", WH), ("@: 0,2 % MAIS LENTO", WH)], yl(n_l))
        self.esc_fala(l2_4)
        self.degrau("B3-2.4", "0,2% mais lento")
        n_l += 1

        # Gatilho 5 (B3-2.5): γ → ω₀ ⇒ ω_d → 0 (o ponto desliza de novo até quase 0 e volta; o laço continua)
        self.b()
        l2_5 = L([(r"\gamma", HEAT), (r"\to", WH), (r"\omega_0", VEL), (r"\Rightarrow", WH), (r"\omega_d", VEL), (r"\to 0", WH)], yl(n_l))
        self.esc_fala(l2_5, tpena=max(0.8, self.ritmo_gat()["t_pena"] - 3.0))
        t_a = self.t
        lz["on"] = False
        self.play(ang_t.animate.set_value(math.radians(3.0)), run_time=1.6)
        self.wait(0.5)
        self.play(ang_t.animate.set_value(math.radians(55.0)), run_time=0.9)
        rlog(self, self.t - t_a)
        liga_laco()
        self.marca("11_B3-2_quarto_de_circulo")
        # o laço roda até 1,5 s antes da emenda; então termina o ciclo corrente (se faltar ≤ 1,5 s) ou congela
        lim2 = self.alvo / FPS - 0.45
        if (lim2 - 1.5) - self.tc() >= 1 / FPS:
            self.ate_t(lim2 - 1.5)
        falta2 = 5.0 - ((self.tc() - lz["t0"]) % 5.0)
        lz["t_stop"] = self.tc() + (falta2 if falta2 <= 1.5 else 0.0)
        if lz["t_stop"] - self.tc() >= 1 / FPS:
            self.ate_t(min(lz["t_stop"], lim2))
        ang_t.clear_updaters()

        # ═══════════════════════════════════════════════════════════════════════
        # B3-3 · CONDIÇÕES INICIAIS (alvo 12 — as duas partidas da água; bancada embaixo, alternando)
        # ═══════════════════════════════════════════════════════════════════════
        sai_cena(self)
        self.remove(ang_t)
        self.an("B3-3")
        ox3, oy3, sx3, sy3 = -7.0, 1.0, 2.0, 16.0          # origem (−7, 1); 0..3 s → 6 u; ±10 cm → ±1,6 u
        eix3 = painel_eixos(ox3, oy3, 6.3, 1.8, hneg=1.8, rot_x="t", roty=(("x", X),))
        tks3 = ticks_v4(ox3, oy3, [0.5, 1, 1.5, 2, 2.5, 3], sx3)
        ig_v0 = integ_liq("ÁGUA", x0=0.06, v0=0.0, tmax=4.0)
        ig_vp = integ_liq("ÁGUA", x0=0.06, v0=0.40, tmax=4.0)
        cr_a = Rel(self, taxa=1.0, tmax=3.0)
        cr_b = Rel(self, taxa=0.5, tmax=3.0)
        c_v0 = curva_cursor(ig_v0.x, cr_a, ox3, oy3, sx3, sy3, X, 3.0, w=3.8, n=300)
        c_vp = curva_trac(ig_vp.x, cr_b, ox3, oy3, sx3, sy3, X1, 3.0, w=3.4, n=300)      # 2ª partida TRACEJADA
        tan0 = seg((ox3, oy3 + 0.06 * sy3), (ox3 + 0.20, oy3 + 0.06 * sy3), WH, 2.2)
        tanp = seg((ox3, oy3 + 0.06 * sy3), (ox3 + 0.20, oy3 + 0.06 * sy3 + 0.40 * (0.20 / sx3) * sy3), WH, 2.2)
        x_fim = ox3 + 3.0 * sx3
        rv0 = Fm([(r"v_0 = 0", X)], size=22, caneta=False)
        poe_em(rv0, x_fim - 0.2, oy3 + 0.75, "right")
        rvp = Fm([(r"v_0 = 40\,\mathrm{cm/s}", X1)], size=22, caneta=False)
        poe_em(rvp, x_fim - 0.2, oy3 - 0.95, "right")

        # bancada da água embaixo: o bloco segue a fonte corrente (1ª partida → laço da A → 2ª partida → alternância)
        est = {"modo": "A1", "ts": -9.0, "prev": 0.0, "la": None, "al": None}

        def d_modo():
            m_ = est["modo"]
            if m_ == "A1":
                return ig_v0.x(cr_a()) * ESC
            if m_ == "Alaco":
                return est["la"].desl(lambda tt: ig_v0.x(tt) * ESC)
            if m_ == "B1":
                return ig_vp.x(cr_b()) * ESC
            al_ = est["al"]
            ig_ = ig_v0 if al_.qual() == 0 else ig_vp
            return al_.desl(lambda tt: ig_.x(tt) * ESC)

        def d_bloco():
            u = suave((self.tc() - est["ts"]) / 0.4)          # troca de partida: o bloco volta ao início em 0,4 s
            return d_modo() * u + est["prev"] * (1 - u) if u < 1.0 else d_modo()

        def muda_modo(novo, **k):
            est["prev"] = d_bloco()
            est.update(modo=novo, ts=self.tc(), **k)

        ap3 = Ap(self, lambda: [o_bancada_a(BANC["piso"], d=d_bloco(), liq="ÁGUA", **banc_args())])
        leq3 = tracejado((BANC["eq"], BANC["piso"] - 0.24), (BANC["eq"], BANC["piso"] - 0.02), WH, 1.4, 0.7)
        leg3 = pend_txt(tx("A MESMA BANCADA, SOLTA DE DOIS JEITOS", BANC["eq"] + 2.0, BANC["piso"] - 0.42, size=17, cor=WH))
        cs_a = Cursor(ig_v0.x, lambda: (est["la"].tau() if est["modo"] == "Alaco" else (est["al"].tau() if est["modo"] == "alt" else 0.0)),
                      ox3, oy3, sx3, sy3, cor=TURQ,
                      ligado=lambda: est["modo"] == "Alaco" or (est["modo"] == "alt" and est["al"].qual() == 0))
        cs_b = Cursor(ig_vp.x, lambda: (est["al"].tau() if est["modo"] == "alt" else 0.0), ox3, oy3, sx3, sy3, cor=TURQ,
                      ligado=lambda: est["modo"] == "alt" and est["al"].qual() == 1)

        self.add(c_v0, c_vp, cs_a, cs_b)
        entra_cena(self, "CONDIÇÕES INICIAIS",
                   extra=(*E(eix3, tks3, tan0, ritmo=0.35), ap3.ver(), cs_a.ver(), cs_b.ver(), Create(leq3),
                          caneta(leg3, ritmo=0.35)), rt=0.65)
        cr_a.liga(1.0)                                     # 1ª partida (v₀ = 0): curva traçada em 1×, bloco junto
        t_fim_a = self.tc() + 3.0 + 0.1
        self.ate_t(t_fim_a)
        self.pena(pend_txt(rv0), ritmo=0.45)
        muda_modo("Alaco", la=Laco(self, per=3.0, escs=(0.5,), pausa=0.5))      # a partida A repete, curva intacta

        # Gatilho 1 (B3-3.1): x = e^{-γt}[C₁ cos ω_d t + C₂ sen ω_d t]
        self.b()
        l3_1 = col(1, [("x=", WH), (r"e^{-\gamma t}", [WH, WH, HEAT, WH]), (r"[C_1\cos", WH), (r"\omega_d", VEL),
                       (r"t+C_2\,\mathrm{sen}\,", WH), (r"\omega_d", VEL), ("t]", WH)])
        self.esc_fala(l3_1)
        self.degrau("B3-3.1", "x = e^{-gt}[C1 cos wd t + C2 sen wd t]")

        self.b()
        l3_2 = col(2, [("x(0)=C_1=", WH), ("x_0", X)])
        self.esc_fala(l3_2)
        self.degrau("B3-3.2", "x(0) = C1 = x0")

        self.b()
        l3_3 = col(3, [(r"\dot{x}(0)=-", WH), (r"\gamma", HEAT), ("C_1+", WH), (r"\omega_d", VEL), ("C_2=", WH), ("v_0", VEL)])
        self.esc_fala(l3_3)
        self.degrau("B3-3.3", "x'(0) = -gamma C1 + wd C2 = v0")

        self.b()
        l3_4 = col(4, [("C_2=(", WH), ("v_0", VEL), ("+", WH), (r"\gamma", HEAT), ("x_0", X), (")/", WH), (r"\omega_d", VEL)])
        self.esc_fala(l3_4)
        self.degrau("B3-3.4", "C2 = (v0 + gamma x0)/wd")

        # Gatilho 5 (B3-3.5): fórmula final em duas sublinhas + a 2ª partida (v₀ = 40 cm/s) traçada por cursor, tracejada
        self.b()
        l3_5a = col(5, [("x(t)=", WH), (r"e^{-\gamma t}", [WH, WH, HEAT, WH]), ("[", WH), ("x_0", X), (r"\cos", WH), (r"\omega_d", VEL), ("t", WH)])
        l3_5b = LX(
            r"+\frac{v_0+\gamma x_0}{\omega_d}\,\mathrm{sen}\,\omega_d t]",
            LIN[6],
            regras=[("v", VEL, None), (r"\gamma", HEAT, None), ("x", X, None), (r"\omega", VEL, None)],
            x=COLX + 0.15,
        )
        muda_modo("B1")
        cr_b.liga(0.5)                                     # 2ª partida a 0,5×, bloco junto
        esc_n(self, [(l3_5a, 1.0), (l3_5b, 1.3)], extras={1: (*E(tanp, ritmo=0.45),)})
        self.degrau("B3-3.5", "formula geral subcritico com x0, v0")
        self.ate_t(cr_b.t0 + 6.0 + 0.1)
        self.pena(pend_txt(rvp), ritmo=0.45)
        muda_modo("alt", al=Alterna(self, per=3.0, escs=(0.5,), pausa=0.5))      # as duas partidas alternam na bancada

        self.marca("12_B3-3_condicoes_iniciais")
        para_lacos(self, est["al"])

        # ═══════════════════════════════════════════════════════════════════════
        # B3-4 · TEMPO DE DECAIMENTO: AMPLITUDE E ENERGIA (alvo 13)
        # ═══════════════════════════════════════════════════════════════════════
        sai_cena(self)
        self.an("B3-4")
        g_ag = GAM["ÁGUA"]
        ox4 = -7.0
        ts4 = np.linspace(0.0, 6.0, 500)
        AMP4 = 2.0                                  # v4: gráfico 1,25× (metade vazia no início)
        eix_a = painel_eixos(ox4, 1.0, 6.2, 2.2, hneg=0.1, rot_x="t", roty=(("A(t)", X),))
        cur_a = pc(ox4 + ts4, 1.0 + AMP4 * np.exp(-g_ag * ts4), X, w=3.8)

        # laço v3: o cursor percorre A(t) e Ē(t) juntos (6 s físicos a 0,75× ≈ 8 s por passada); passa por 1/γ e 1/2γ
        lc4 = Laco(self, per=6.0, escs=(0.75,), pausa=0.5)
        e_on = [False]
        cs4a = Cursor(lambda t: AMP4 * math.exp(-g_ag * t), lc4.tau, ox4, 1.0, 1.0, 1.0, cor=TURQ)
        cs4e = Cursor(lambda t: AMP4 * math.exp(-2.0 * g_ag * t), lc4.tau, ox4, -3.0, 1.0, 1.0, cor=TURQ, ligado=lambda: e_on[0])
        self.add(cs4a, cs4e)

        entra_cena(self, "TEMPO DE DECAIMENTO: AMPLITUDE E ENERGIA",
                   extra=(*E(eix_a, cur_a, ritmo=0.35), cs4a.ver(), cs4e.ver()), rt=0.65)
        lc4.t0 = self.tc()

        self.b()
        l4_1 = col(1, [("A(t)=", X), ("A_0", X), (r"e^{-\gamma t}", [WH, WH, HEAT, WH])])
        self.esc_fala(l4_1)

        self.b()
        l4_2 = col(2, [(r"\tau", VEL), ("=1/", WH), (r"\gamma", HEAT)])
        y1e_a = 1.0 + AMP4 / math.e
        la_v = tracejado((ox4 + 2.5, 1.0), (ox4 + 2.5, y1e_a), X, 1.8, 0.9, dash=0.08)
        la_h = tracejado((ox4, y1e_a), (ox4 + 2.5, y1e_a), X, 1.6, 0.85, dash=0.08)
        t1e_a = Fm([("A_0/e", X)], size=22, caneta=False)
        poe_em(t1e_a, ox4 + 0.18, y1e_a + 0.14, "left")
        self.esc_fala(l4_2, extra=(Create(la_v), Create(la_h), caneta(pend_txt(t1e_a), ritmo=0.45)))

        self.b()
        l4_3 = col(3, [("@ÁGUA: ", WH), (r"\tau", VEL), (r"=1/0{,}40=2{,}5\,\mathrm{s}", WH)])
        rt_tau = Fm([(r"\tau = 2{,}5\,\mathrm{s}", VEL)], size=23, caneta=False).move_to(P3(ox4 + 2.5, 2.30))
        self.esc_fala(l4_3, extra=(caneta(pend_txt(rt_tau), ritmo=0.45),))
        self.degrau("B3-4.3", "tau = 1/0,40 = 2,5 s")

        self.b()
        l4_4 = col(4, [(r"\bar{E}\approx\frac{1}{2}", WH), ("k", KM), ("A_0^2", X), (r"e^{-2\gamma t}", [WH, WH, WH, HEAT, WH])])
        eix_e = painel_eixos(ox4, -3.0, 6.2, 2.2, hneg=0.1, rot_x="t", roty=((r"\bar{E}", WH),))
        tks4 = ticks_v4(ox4, -3.0, [1, 2, 3, 4, 5, 6], 1.0)
        cur_em = pc(ox4 + ts4, -3.0 + AMP4 * np.exp(-2.0 * g_ag * ts4), WH, w=3.8)
        x4_i, v4_i = ig_ag.amostra(ts4)
        E4_i = (0.5 * M_BLOCO * v4_i ** 2 + 0.5 * K_MOLA * x4_i ** 2) / E0 * 1.6
        cur_esc = pc(ox4 + ts4, -3.0 + E4_i, WH, w=2.2, op=0.6)
        e_on[0] = True                                      # o cursor passa também a varrer a energia
        self.esc_fala(l4_4, extra=(*E(eix_e, tks4, cur_esc, cur_em, ritmo=0.35),))

        self.b()
        l4_5 = col(5, [("@ENERGIA: ", WH), ("1/(2", WH), (r"\gamma", HEAT), (r")=1/0{,}80=1{,}25\,\mathrm{s}", WH)])
        y1e_e = -3.0 + AMP4 / math.e
        le_v = tracejado((ox4 + 1.25, -3.0), (ox4 + 1.25, y1e_e), WH, 1.8, 0.9, dash=0.08)
        le_h = tracejado((ox4, y1e_e), (ox4 + 1.25, y1e_e), WH, 1.6, 0.85, dash=0.08)
        t1e_e = Fm([("E_0/e", WH)], size=22, caneta=False)
        poe_em(t1e_e, ox4 + 0.14, y1e_e + 0.14, "left")
        regua_t = tracejado((ox4 + 2.5, -3.0), (ox4 + 2.5, 1.0), GEO, 1.4, 0.75, dash=0.09)
        rt_e = Fm([(r"\tau_E", VEL), (r"=1{,}25\,\mathrm{s}", VEL)], size=22, caneta=False).move_to(P3(ox4 + 1.25, -0.55))
        self.esc_fala(l4_5, extra=(Create(le_v), Create(le_h), Create(regua_t), caneta(pend_txt(t1e_e), ritmo=0.45), caneta(pend_txt(rt_e), ritmo=0.45)))

        self.marca("13_B3-4_decaimento")
        para_lacos(self, lc4)

        # ═══════════════════════════════════════════════════════════════════════
        # B3-5 · DECREMENTO LOGARÍTMICO (alvo 14 — picos reais, cotas, x_n e x_{n+1} voando; varredura dos picos em laço)
        # ═══════════════════════════════════════════════════════════════════════
        sai_cena(self)
        self.an("B3-5")
        ox5, oy5, sy5 = -7.0, 0.0, 22.0
        eix5 = painel_eixos(ox5, oy5, 6.2, 2.4, hneg=2.4, rot_x="t", roty=(("x", X),))
        tks5 = ticks_v4(ox5, oy5, [1, 2, 3, 4, 5, 6], 1.0)
        cur5 = pc(ox5 + ts1, oy5 + xs1 * sy5, X, w=3.8)
        pks = ig_ag.picos_pos(5)                            # picos reais onde x' = 0!
        tp1, xp1 = pks[0]
        tp2, xp2 = pks[1]

        def cota_pico(tp, xp, rotulo):
            """Segmento vertical fino com duas setinhas ao lado do pico + guia tracejada do pico até ele."""
            xc = ox5 + tp + 0.45
            y1 = oy5 + xp * sy5
            guia = tracejado((ox5 + tp, y1), (xc, y1), X, 1.4, 0.8, dash=0.07)
            setas = VGroup(
                SetaF((xc, (oy5 + y1) / 2), (xc, y1), X, w=2.0, ponta=0.13, larg=0.11),
                SetaF((xc, (oy5 + y1) / 2), (xc, oy5), X, w=2.0, ponta=0.13, larg=0.11),
            )
            lab = Fm([(rotulo, X)], size=23, caneta=False)
            poe_em(lab, xc, y1 + 0.32, "center")
            return VGroup(guia, setas, lab)

        ch1 = cota_pico(tp1, xp1, "x_n")
        ch2 = cota_pico(tp2, xp2, "x_{n+1}")
        y_td = oy5 + xp1 * sy5 + 0.90
        bar_td = VGroup(
            seg((ox5 + tp1, y_td), (ox5 + tp2, y_td), VEL, 2.6),
            tracejado((ox5 + tp1, oy5 + xp1 * sy5 + 0.06), (ox5 + tp1, y_td), VEL, 1.3, 0.7, dash=0.07),
            tracejado((ox5 + tp2, oy5 + xp2 * sy5 + 0.06), (ox5 + tp2, y_td), VEL, 1.3, 0.7, dash=0.07),
        )
        lbl_td = Fm([("T_d", VEL)], size=24, caneta=False).move_to(P3(ox5 + (tp1 + tp2) / 2, y_td + 0.30))

        # laço v3: o cursor varre x(t) (6 s, ≈ 6,5 s por passada); anéis nos picos e x_k, razão ×0,67 conforme passa
        lc5 = Laco(self, per=6.0, escs=(1.0,), pausa=0.5)
        cs5 = Cursor(ig_ag.x, lc5.tau, ox5, oy5, 1.0, sy5, cor=TURQ)
        aneis = VGroup()
        for k_, (tpk, xpk) in enumerate(pks[:4]):
            an_ = Circle(radius=0.11, color=WH).set_stroke(WH, 2.2).set_fill(opacity=0).move_to(P3(ox5 + tpk, oy5 + xpk * sy5))
            an_._tpk = tpk
            an_.add_updater(lambda m: m.set_stroke(opacity=1.0 if lc5.tau() >= m._tpk else 0.0))
            aneis.add(an_)
        rots5 = VGroup()
        for k_ in (2, 3):                                  # x₃ e x₄ (x₁ e x₂ já têm as cotas); razão entre picos sucessivos
            tpk, xpk = pks[k_]
            lab_ = Fm([(f"x_{k_ + 1}", X)], size=21, caneta=False)
            poe_em(lab_, ox5 + tpk, oy5 + xpk * sy5 + 0.34, "center")
            lab_._tpk = tpk
            lab_.add_updater(lambda m: m.set_opacity(1.0 if lc5.tau() >= m._tpk else 0.0))
            rots5.add(lab_)

        self.add(cs5, aneis, rots5)

        entra_cena(self, "DECREMENTO LOGARÍTMICO",
                   extra=(*E(eix5, tks5, cur5, ch1, ch2, bar_td, lbl_td, ritmo=0.35), cs5.ver()), rt=0.7)
        lc5.t0 = self.tc()

        # Gatilho 1 (B3-5.1): x_{n+1} / x_n = e^{-γ T_d} (x_{n+1} e x_n voam das cotas!)
        self.b()
        p5_1 = [("x_{n+1}", X), ("/", WH), ("x_n", X), ("=", WH), (r"e^{-\gamma T_d}", [WH, WH, HEAT, VEL, VEL])]
        l5_1 = L(p5_1, yl(0))
        t_a = self.t
        rit_1 = 1.65 * self.ritmo_gat()["t_pena"] / max(0.5, caneta(l5_1.copy(), ritmo=1.0).tot)   # voo de 0,85 s é fixo: calibrado em 1,65
        self.escreve(l5_1, voos=[(ch2[-1], ii(p5_1, 0)), (ch1[-1], ii(p5_1, 2))], nota="x_n, x_{n+1} das cotas", ritmo=max(0.5, rit_1))
        rlog(self, self.t - t_a)

        self.b()
        l5_2 = L([(r"\delta=\ln(", WH), ("x_n", X), ("/", WH), ("x_{n+1}", X), (")=", WH), (r"\gamma", HEAT), ("T_d", VEL)], yl(1))
        self.esc_fala(l5_2)

        # Gatilho 3 (B3-5.3): T_d = 2π/ω_d = 2π/6,312 = 0,996 s; depois δ = 0,40 · 0,996 = 0,398
        self.b()
        l5_3a = L([("T_d", VEL), ("=2\\pi/", WH), (r"\omega_d", VEL), (r"=2\pi/6{,}312=0{,}996\,\mathrm{s}", WH)], yl(2))
        l5_3 = L([("@ÁGUA: ", WH), (r"\delta=0{,}40\cdot 0{,}996=0{,}398", WH)], yl(3))
        esc_n(self, [(l5_3a, 1.2), (l5_3, 1.0)])
        self.degrau("B3-5.3a", "Td = 2pi/wd = 2pi/6,312 = 0,996 s")
        self.degrau("B3-5.3b", "delta = 0,40 * 0,996 = 0,398")

        self.b()
        l5_4 = L([(r"e^{-0{,}398}=0{,}67", WH)], yl(4))
        self.esc_fala(l5_4)
        self.degrau("B3-5.4", "e^-0,398 = 0,67")

        # Gatilho 5 (B3-5.5): ln 2 / δ = 0,693/0,398 = 1,7 (uma linha só; o '=' preso ao termo anterior) + METADE EM 1,7 OSCILAÇÕES
        self.b()
        l5_5a = L([(r"\ln 2/\delta=0{,}693/0{,}398=1{,}7", WH)], yl(5))
        l5_5b = L([("@METADE EM 1,7 OSCILAÇÕES", WH)], yl(6))
        cnt = pend_txt(tx("1 · 0,67 · 0,45 · 0,30 …", -4.0, 3.05, size=17, cor=X))
        esc_n(self, [(l5_5a, 1.1), (l5_5b, 1.0)], extras={1: (caneta(cnt, ritmo=0.45),)})
        self.degrau("B3-5.5", "ln 2 / delta = 0,693/0,398 = 1,7 oscilacoes")

        self.marca("14_B3-5_decremento")
        para_lacos(self, lc5)
        self.encerra()
