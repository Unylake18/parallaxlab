"""yt_0080 · PB2 = B2-1 meia potência · B2-2 água e ar (zoom) · B2-3 largura × tempo (alvos 12–14)."""
from u80 import *  # noqa: F401,F403
from sec_b1 import LS, m_, k_, b_, F0_, v_, A_, w_, w0_  # noqa: F401

PMX = (r"P_{\mathrm{m\acute{a}x}}", KC)
VMX = (r"v_{\mathrm{m\acute{a}x}}", VEL)
GAM = (r"\gamma", HEAT)


def painel_herdado(cena):
    """Painel ⟨P⟩(ω) do fim do B1-6 (idêntico: eixos, marcas, ω₀ e a curva da água completa)."""
    pp = PainelP(-7.0, -2.0)
    eixos, ticks = pp.eixos(ticks=False), pp.ticks()
    mw0 = pp.marca_w0()
    cur = ValueTracker(2 * W0 + 0.6)
    cP = pp.curva(B_AGUA, cur.get_value, KC, w=3.8)
    return pp, eixos, ticks, mw0, cP


class PB2(Base):
    ANTES = "A CURVA DA POTÊNCIA"

    def corpo(self):
        self.lembE = canto_lembrete(["E", "=", HALF, k_, A_, "^2"])
        self.pp, self.eixos, self.ticks, self.mw0, self.cP = painel_herdado(self)
        self.add(self.eixos, self.ticks, self.mw0, self.cP, self.lembE)
        self.persiste(self.eixos, self.ticks, self.mw0, self.cP, self.lembE)
        self.b21()
        self.b22()
        self.b23()

    # ═══════════════════════════════════════════════════════════════════════
    # B2-1 · A LARGURA DA RESSONÂNCIA (alvo 12)
    # ═══════════════════════════════════════════════════════════════════════
    def b21(self):
        self.an("B2-1")
        pp = self.pp
        # ω₀ sai de baixo do eixo (os pontilhados de ω₋ e ω₊ descem até a seta e ficariam a 0,05 u do rótulo): fica acima do eixo, à esquerda da curva
        lab_old = self.mw0[1]
        self.mw0.remove(lab_old)
        lab_w0 = rot([(W_0, VEL)], pp.x(W0) - 0.95, pp.oy + 0.3, size=22)
        self.titulo("A LARGURA DA RESSONÂNCIA", rt=0.7, extra=(FadeOut(lab_old), *E(lab_w0, ritmo=0.4)))
        self.remove(lab_old)
        self.w0lab = lab_w0
        wm, wp = wpm(B_AGUA)
        yh = pp.oy + 0.5 * pmax(B_AGUA) * pp.sy

        # ponto de operação do motor varrendo o ritmo (física, sem efeito): tela viva enquanto a fala espera a primeira linha
        vr21 = varredura(self, pp.x, lambda v: pp.oy + pm(v, B_AGUA) * pp.sy, 0.85 * W0, 1.15 * W0, pp.oy, per=14.0)
        self.add(vr21)
        # Gatilho 0 (B2-1.p1): linha de meia potência; pontos violeta nos cruzamentos, tracejados até o eixo
        self.b()
        lh = tracejado((-7.0, yh), (-1.0, yh), WH, 1.5, 0.75)
        lhr = rot([PMX, "/2"], -0.45, yh + 0.02, size=22)
        self.play(Create(lh), *E(lhr, ritmo=0.45), run_time=1.0)
        pts = VGroup(ponto(pp.x(wm), yh, 0.07, VEL), ponto(pp.x(wp), yh, 0.07, VEL))
        yr_ = pp.oy - 0.62
        trs = VGroup(tracejado((pp.x(wm), yh), (pp.x(wm), yr_ - 0.12), VEL, 1.5, 0.85, dash=0.08),
                     tracejado((pp.x(wp), yh), (pp.x(wp), yr_ - 0.12), VEL, 1.5, 0.85, dash=0.08))
        lpm = VGroup(rot([(r"\omega_-", VEL)], pp.x(wm) - 0.28, yr_, size=22), rot([(r"\omega_+", VEL)], pp.x(wp) + 0.28, yr_, size=22))
        self.play(*[GrowFromCenter(p) for p in pts], run_time=0.5)
        self.play(*[Create(t) for t in trs], *E(lpm, ritmo=0.5), run_time=0.8)
        self.half = (lh, lhr)
        y = LIN

        # Gatilho 1 (B2-1.1)
        self.b()
        l1 = col(0, [(PMT, KC), "=", PMX, "/2"])
        self.esc(l1)
        self.degrau("B2-1.1", "⟨P⟩ = P_máx/2")

        # Gatilho 2 (B2-1.2)
        self.b()
        l2 = col(1, ["2[(", m_, w_, "-", k_, "/", w_, ")^2+", b_, "^2]", "=", "4", b_, "^2"])
        self.esc(l2)
        self.degrau("B2-1.2", "frações cruzadas: 2[(mω − k/ω)² + b²] = 4b²")

        # Gatilho 3 (B2-1.3)
        self.b()
        l3 = col(2, ["(", m_, w_, "-", k_, "/", w_, ")^2", "=", b_, "^2", r"\;\Rightarrow\;", m_, w_, "-", k_, "/", w_, "=", r"\pm", b_])
        self.esc(l3)
        self.degrau("B2-1.3", "(mω − k/ω)² = b² ⇒ mω − k/ω = ±b")

        # Gatilho 4 (B2-1.4)
        self.b()
        l4 = col(3, [m_, w_, "^2", r"\mp", b_, w_, "-", k_, "=", "0"])
        self.esc(l4)
        self.degrau("B2-1.4", "× ω: mω² ∓ bω − k = 0 (sinal de cima dá ω₊)")

        # Gatilho 5 (B2-1.5)
        self.b()
        l5 = col(4, [(r"\omega_\pm", VEL), "=", "(", r"\pm", b_, "+", RZ([b_, "^2", "+", "4", m_, k_]), ")", "/", "2", m_])
        self.esc(l5)
        self.degrau("B2-1.5", "Bhaskara, raiz positiva")

        # Gatilho 6 (B2-1.6)
        self.b()
        l6 = col(5, [(DW, VEL), "=", (r"\omega_+", VEL), "-", (r"\omega_-", VEL), "=", "2", b_, "/", "2", m_, "=", b_, "/", m_])
        self.remove(vr21)
        self.esc(l6)
        mold = moldura(l6.get_left()[0] - 0.14, l6.get_bottom()[1] - 0.15, l6.get_right()[0] + 0.14, l6.get_top()[1] + 0.13)
        # seta dupla <-> branca na altura de Pmáx/2, de ω₋ a ω₊, nasce do centro (ω₀) para fora; Δω violeta junto à ponta direita
        gd = ValueTracker(0.0)
        xc0 = pp.x(W0)
        sd = SetaViva(lambda: ((xc0, yr_), (xc0 + (pp.x(wp) - xc0) * max(0.02, gd.get_value()), yr_)), WH, w=3.0, ponta=0.15, larg=0.14)
        se = SetaViva(lambda: ((xc0, yr_), (xc0 + (pp.x(wm) - xc0) * max(0.02, gd.get_value()), yr_)), WH, w=3.0, ponta=0.15, larg=0.14)
        ldw = rot([(DW, VEL)], xc0, yr_ - 0.36, size=24)
        self.add(sd, se)
        self.play(Create(mold), gd.animate(rate_func=smooth).set_value(1.0), *E(ldw, ritmo=0.4), run_time=0.9)
        sd.clear_updaters()
        se.clear_updaters()
        self.degrau("B2-1.6", "Δω = 2b/2m = b/m")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("12_B2-1_meia_potencia")
        self.fecha_ancora(keep=(self.eixos, self.ticks, self.mw0, self.cP, self.lembE, lh, lab_w0))

    # ═══════════════════════════════════════════════════════════════════════
    # B2-2 · ÁGUA E AR NA MESMA RÉGUA (alvo 13)
    # ═══════════════════════════════════════════════════════════════════════
    def b22(self):
        self.an("B2-2")
        pp = self.pp
        lh = self.half[0]
        # zoom do eixo ω (1,5 s; ω₀ parado em x = −4); as marcas em W saem
        lab_w0b = rot([(W_0, VEL)], pp.x(W0), pp.oy - 0.32, size=24)
        self.titulo("ÁGUA E AR NA MESMA RÉGUA", rt=0.7, extra=(FadeOut(self.ticks), FadeOut(self.w0lab), *E(lab_w0b, ritmo=0.4), pp.z.animate(run_time=0.7, rate_func=smooth).set_value(0.45)))
        self.remove(self.ticks, self.w0lab)
        self.play(pp.z.animate.set_value(1.0), run_time=0.8, rate_func=smooth)
        y = LIN

        # Gatilho 0 (B2-2.1): produto ω₊ω₋ com a diferença de quadrados escrita
        self.b()
        l1 = col(0, [(r"\omega_+", VEL), r"\cdot", (r"\omega_-", VEL), "=", "[(", b_, "^2", "+", "4", m_, k_, ")", "-", b_, "^2", "]", "/", "4", m_, "^2",
                     "=", k_, "/", m_, "=", (r"\omega_0^2", VEL)])
        self.esc(l1)
        self.degrau("B2-2.1", "ω₊ω₋ = [(b² + 4mk) − b²]/4m² = k/m = ω₀²")

        # Gatilho 1 (B2-2.2)
        self.b()
        l2 = col(1, [("@ÁGUA:", AGUA_C), (DW, VEL), "=", ("0{,}40", HEAT), "/", ("0{,}50", MAS), "=", ("0{,}80", VEL), (r"\,\mathrm{rad/s}", VEL)])
        self.esc(l2)
        self.degrau("B2-2.2", "água: Δω = 0,40/0,50 = 0,80 rad/s")

        # Gatilho 2 (B2-2.3)
        self.b()
        l3 = col(2, [(r"\omega_-", VEL), "=", ("5{,}94", VEL), (r"\,\mathrm{rad/s}", VEL), r"\;\cdot\;", (r"\omega_+", VEL), "=", ("6{,}74", VEL), (r"\,\mathrm{rad/s}", VEL)])
        self.esc(l3)
        self.degrau("B2-2.3", "ω₋ = 5,94 · ω₊ = 6,74 rad/s")

        # Gatilho 3 (B2-2.p1): entra a curva do ar (na própria altura), tracejados nos quatro ω±, 5,94 e 6,74 sob o eixo
        self.b()
        cur = ValueTracker(0.05)
        cAr = pp.curva(B_AR, cur.get_value, AR_C, w=3.2, norm=3.2)
        self.add(cAr)
        lagua = tx("ÁGUA", -5.6, -0.05, size=16, cor=KC)
        lar = tx("AR", -3.25, 1.05, size=16, cor=AR_C)
        lcada = tx("ÁGUA E AR: PRÓPRIA ALTURA", -4.0, 2.4, size=15, cor=WH)
        trs = VGroup()
        for b_v, fim, cor_ in ((B_AGUA, pp.oy - 0.3, KC), (B_AR, pp.oy - 0.85, AR_C)):
            for wv in wpm(b_v):
                trs.add(tracejado((pp.x(wv), lh.get_center()[1]), (pp.x(wv), fim), cor_, 1.4, 0.85, dash=0.08))
        nums = VGroup(tx("5,94", pp.x(wpm(B_AGUA)[0]), pp.oy - 0.5, size=15, cor=KC, minimo=17.0),
                      tx("6,74", pp.x(wpm(B_AGUA)[1]), pp.oy - 0.5, size=15, cor=KC, minimo=17.0))
        ar_m = linha([("6{,}225", AR_C)], size=18)
        ar_p = linha([("6{,}425", AR_C)], size=18)
        poe_em(ar_m, pp.x(wpm(B_AR)[0]) - 0.04, pp.oy - 1.0, "right")
        poe_em(ar_p, pp.x(wpm(B_AR)[1]) + 0.04, pp.oy - 1.0, "left")
        ar_m._coluna = ar_p._coluna = False
        nums.add(ar_m, ar_p)
        self.play(cur.animate.set_value(2 * W0 + 0.6), *E(lcada, ritmo=0.3), *[Create(t) for t in trs], *E(lagua, lar, nums, ritmo=0.3),
                  run_time=min(1.8, max(0.8, self.tb() - self.t - 0.1)), rate_func=linear)

        # Gatilho 4 (B2-2.4)
        self.b()
        l4 = col(3, [("@AR:", AR_C), (DW, VEL), "=", ("0{,}10", HEAT), "/", ("0{,}50", MAS), "=", ("0{,}20", VEL), (r"\,\mathrm{rad/s}", VEL)])
        self.esc(l4)
        self.degrau("B2-2.4", "ar: Δω = 0,10/0,50 = 0,20 rad/s (4× mais estreita)")

        # Gatilho 5 (B2-2.p2): a bancada do começo — vertical âmbar em 0,95 ω₀
        self.b()
        # o motor "erra o ritmo": a marca âmbar desliza em câmera lenta de ω₀ até 0,95 ω₀ ao longo do trecho da fala
        wf = ValueTracker(W0)
        vf = Line(P3(pp.x(W0), pp.oy), P3(pp.x(W0), pp.oy + 3.55), stroke_width=2.0, color=ANG).set_stroke(opacity=0.95)
        vf.add_updater(lambda m: m.put_start_and_end_on(P3(pp.x(wf.get_value()), pp.oy), P3(pp.x(wf.get_value()), pp.oy + 3.55)))
        lf = tx("5 % FORA", pp.x(W0) - 0.45, pp.oy + 3.9, size=16, cor=ANG)
        lf.add_updater(lambda m: m.move_to(P3(pp.x(wf.get_value()) - 0.45 - (pp.x(W0) - pp.x(wf.get_value())) * 0.0, pp.oy + 3.9)))
        self.add(vf)
        self.play(Create(vf), *E(lf, ritmo=0.45), run_time=0.9)
        self.play(wf.animate(rate_func=smooth).set_value(W95), run_time=max(1.0, self.tb() - self.t - 0.4))
        vf.clear_updaters()
        lf.clear_updaters()
        x95 = pp.x(W95)
        print(f"[din] B2-2 em 0,95ω₀: água {pm(W95, B_AGUA) / pmax(B_AGUA) * 100:.1f} % da potência; ar {pm(W95, B_AR) / pmax(B_AR) * 100:.1f} %")

        # Gatilho 6 (B2-2.5): duas sublinhas
        self.b()
        VT = (r"v_{\text{m\'ax}}", VEL)
        l5a = col(4, [VT, "=", w_, A_, r"\;\Rightarrow\;", (r"\text{na meia pot\^encia:}", WH)])
        l5b = col(5, [VT, "=", "(", (r"v_{\text{m\'ax, no pico}}", VEL), ")", "/", r"\sqrt{2}", r"\approx", "71", r"\,\%"])
        self.esc(l5a, rmax=2.0)
        self.esc(l5b, rmax=2.0)
        self.degrau("B2-2.5", "⟨P⟩ ∝ v_máx² ⇒ meia potência = v_máx/√2 ≈ 71 %")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("13_B2-2_agua_ar")
        self.fecha_ancora(keep=(self.lembE,))

    # ═══════════════════════════════════════════════════════════════════════
    # B2-3 · LARGURA VEZES TEMPO (alvo 14)
    # ═══════════════════════════════════════════════════════════════════════
    def b23(self):
        self.an("B2-3")
        O1 = (-7.0, 0.0)
        e1 = painel_eixos(*O1, 6.3, 2.0, hneg=0.0, rot_x="t", roty=(("E", WH),))
        pz = PainelP(-7.0, -3.0, z=1.0, h=2.15)
        e2 = pz.eixos(ticks=False)
        cur = ValueTracker(0.05)
        cA = pz.curva(B_AGUA, cur.get_value, KC, w=3.4, norm=1.8)
        cR = pz.curva(B_AR, cur.get_value, AR_C, w=3.0, norm=1.8)
        self.add(cA, cR)
        self.titulo("LARGURA VEZES TEMPO", rt=0.7, extra=(*E(e1, e2, ritmo=0.35), cur.animate(run_time=0.7, rate_func=linear).set_value(W0 - 1.6)))
        trs = VGroup()
        for b_v, cc in ((B_AGUA, KC), (B_AR, AR_C)):
            for wv in wpm(b_v):
                trs.add(tracejado((pz.x(wv), pz.oy + (0.9 if b_v == B_AGUA else 1.3)), (pz.x(wv), pz.oy), cc, 1.4, 0.85, dash=0.07))
        fa = linha([("@ÁGUA", KC), (DW, KC), "=", ("0{,}80", KC)], size=24, tsize=15.5)
        fr = linha([("@AR", AR_C), (DW, AR_C), "=", ("0{,}20", AR_C)], size=24, tsize=15.5)
        poe_em(fa, -2.0, -1.4, "left")
        poe_em(fr, -2.0, -1.8, "left")
        fa._coluna = fr._coluna = False

        def larg_r(b_v, r_):
            """ω₋ e ω₊ onde ⟨P⟩ = r·P_máx: m ω² ∓ s ω − k = 0 com s = b √(1/r − 1)."""
            s_ = b_v * math.sqrt(1 / r_ - 1)
            rr_ = math.sqrt(s_ * s_ + 4 * M * K)
            return (-s_ + rr_) / (2 * M), (s_ + rr_) / (2 * M)
        reg_w = VGroup(regua_h(pz.x(wpm(B_AGUA)[0]), pz.x(wpm(B_AGUA)[1]), pz.oy + 0.9, KC, w=2.0, pt=0.1))
        a_r, b_r = larg_r(B_AR, 0.72)
        reg_w.add(regua_h(pz.x(a_r), pz.x(b_r), pz.oy + 1.3, AR_C, w=2.0, pt=0.1))
        y = LS

        # Gatilho 0 (B2-3.p1): desliga o motor — as energias livres caem por cursor t
        self.b()
        sx, sy = 1.0, 1.8
        rr = Rel(self, tmax=6.0)
        curvas, envs = VGroup(), VGroup()
        for b_v, cor in ((B_AGUA, KC), (B_AR, AR_C)):
            lv = integ_livre(xp(0.0, W0, b_v), b_v, tmax=8.0, v0=vp(0.0, W0, b_v))
            E0 = lv.energia(0.0)
            curvas.add(curva_t(lambda t, b_v=b_v: math.exp(-(b_v / M) * t), rr, *O1, sx, sy, cor, 6.0, w=3.6, n=400))
            curvas.add(curva_t(lambda t, lv=lv, E0=E0: lv.energia(t) / E0, rr, *O1, sx, sy, cor, 6.0, w=1.2, op=0.5, n=900))
            print(f"[din] B2-3 livre b={b_v}: E(τ_E)/E0 = {lv.energia(tau_e(b_v)) / E0:.4f} (e⁻¹ = 0,3679); τ_E = {tau_e(b_v):.3f} s")
        lmot = tx("MOTOR DESLIGADO", -5.2, 2.18, size=15, cor=WH)
        self.add(curvas)
        rr.liga()
        self.play(*E(lmot, ritmo=0.45), cur.animate(rate_func=linear).set_value(2 * W0 + 0.6), run_time=2.2)
        self.play(*[Create(t) for t in trs], *E(fa, fr, ritmo=0.45), *[Create(s_) for s_ in reg_w], run_time=0.9)

        # Gatilho 1 (B2-3.1)
        self.b()
        l1 = L([("@LIVRE: AMPLITUDE", WH), r"\propto", ("e^{-", WH), GAM, ("t}", WH), ",", GAM, "=", b_, "/2", m_], y[0])
        self.esc(l1)
        self.degrau("B2-3.1", "livre: amplitude ∝ e^{−γt}, γ = b/2m")

        # Gatilho 2 (B2-3.2)
        self.b()
        l2 = L(["E", r"\propto", ("@AMPLITUDE", X), ("^2", X), r"\propto", ("e^{-2", WH), GAM, ("t}", WH), "=", ("e^{-(", WH), b_, "/", m_, (")t}", WH)], y[1])
        self.esc(l2)
        self.degrau("B2-3.2", "E ∝ amplitude² ∝ e^{−2γt} = e^{−(b/m)t}")

        # Gatilho 3 (B2-3.3): τ_E = m/b; pontos violeta a 37 %
        self.b()
        l3 = L([(TE, VEL), "=", m_, "/", b_, ("@ÁGUA 1,25 s · AR 5,0 s", WH)], y[2])
        self.esc(l3)
        pts, labs = VGroup(), VGroup()
        for b_v, s_ in ((B_AGUA, "1,25 s"), (B_AR, "5,0 s")):
            xt = O1[0] + tau_e(b_v) * sx
            pts.add(ponto(xt, O1[1] + math.exp(-1) * sy, 0.07, VEL))
            pts.add(tracejado((xt, O1[1] + math.exp(-1) * sy), (xt, O1[1]), VEL, 1.3, 0.8, dash=0.07))
            labs.add(rot([(TE, VEL), "=", (s_.replace(",", "{,}").replace(" s", r"\,\mathrm{s}"), VEL)], xt, O1[1] - 0.36, size=20))
        l37 = tx("37 %", O1[0] + tau_e(B_AGUA) * sx + 0.42, O1[1] + math.exp(-1) * sy + 0.22, size=14, cor=VEL, minimo=17.0)
        l37b = tx("37 %", O1[0] + tau_e(B_AR) * sx + 0.42, O1[1] + math.exp(-1) * sy + 0.22, size=14, cor=VEL, minimo=17.0)
        self.play(*[GrowFromCenter(p) if isinstance(p, Dot) else Create(p) for p in pts], *E(labs, l37, l37b, ritmo=0.45), run_time=1.0)
        self.degrau("B2-3.3", "τ_E = m/b")

        # Gatilho 4 (B2-3.4)
        self.b()
        l4 = L([(DW, VEL), r"\cdot", (TE, VEL), "=", "(", b_, "/", m_, ")", r"\cdot", "(", m_, "/", b_, ")", "=", "1"], y[3])
        self.esc(l4)
        mold = moldura(l4.get_left()[0] - 0.14, l4.get_bottom()[1] - 0.15, l4.get_right()[0] + 0.14, l4.get_top()[1] + 0.13)
        self.play(Create(mold), run_time=0.5)
        self.degrau("B2-3.4", "Δω·τ_E = 1")
        # tempo passando no decaimento livre (física, sem efeito): o ponto desce pela curva da água até o gatilho do selo
        tg = self.t_gat("que o ensino médio não mostra")
        if tg is not None and tg - self.t > 1.0:
            ttr = ValueTracker(0.0)
            pdec = Dot(radius=0.065, color=WH).set_z_index(6)
            pdec.add_updater(lambda m: m.move_to(P3(O1[0] + ttr.get_value() * sx, O1[1] + math.exp(-(B_AGUA / M) * ttr.get_value()) * sy)))
            pdec.move_to(P3(O1[0], O1[1] + sy))
            self.add(pdec)
            self.play(ttr.animate(rate_func=linear).set_value(5.0), run_time=max(0.5, tg - self.t - 0.05))
            pdec.clear_updaters()
            self.remove(pdec)
        self.gat("que o ensino médio não mostra")
        sl = selo_em(-4.0)
        self.play(*E(sl, ritmo=0.35), run_time=0.9)
        self.ponte_log("selo O QUE O ENSINO MÉDIO NÃO MOSTRA (B2-3)")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("14_B2-3_largura_tempo")
        self.fecha_ancora(keep=(self.lembE,), antes=0.45)
