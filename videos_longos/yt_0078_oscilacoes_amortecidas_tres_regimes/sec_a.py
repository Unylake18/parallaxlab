"""yt_0078 · PA = A1 bem-vindos, título e retomada · R1 como você viu no ensino médio (alvos 03–04)."""
from k78 import *  # noqa: F401,F403
from v3a import *  # noqa: F401,F403


class PA(Base):
    CANTO = False

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # A1 · BEM-VINDOS, TÍTULO E RETOMADA (alvo 03)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("A1")
        lg = self.logo(4.2).move_to(P3(0.0, 2.55))
        bv = pend_txt(ta("BEM-VINDOS AO PARALLAX LAB", 20, WH).move_to(P3(0.0, 1.55)))
        cb = caneta(bv, ritmo=0.35)
        self.play(FadeOut(self.wm), FadeIn(lg), cb, run_time=cb.tot)
        self._reg_pena(bv)
        self.remove(self.wm)

        # Gatilho 1 (A.1): título + NESTE VÍDEO — v3: a bancada (MHS, sem amortecedor) já oscila ao lado do título
        self.b()
        t_mhs = self.tc()
        amort_on = [False]
        slide_v = ValueTracker(3.5)
        eq_a, piso_a, s_a = -2.0, -3.0, 0.70

        def d_mhs():
            return 0.95 * math.cos(W0 * 0.55 * (self.tc() - t_mhs))

        ap_a1 = Ap(self, lambda: [
            o_bancada_a(
                piso_a, eq=eq_a, d=d_mhs(), s=s_a, liq="ÁGUA", parede=-5.6,
                cil=(-0.6, 2.6), com_amort=amort_on[0], amort_slide=slide_v.get_value(), pist_off=1.60,
            )
        ])
        leq_a = eq_atras(self, eq_a, piso_a, s_a, lambda: eq_a + d_mhs(), topo=0.50, base=0.30)
        ep = pend_txt(ta("FÍSICA II · EP. 06", 20, TURQ).move_to(P3(0.0, 2.15)))
        t1 = pend_txt(ta("OSCILAÇÕES AMORTECIDAS:", 40, WH).move_to(P3(0.0, 1.25)))
        t2 = pend_txt(ta("OS TRÊS REGIMES", 40, WH).move_to(P3(0.0, 0.50)))
        nv = pend_txt(ta("NESTE VÍDEO: COMO, E DE QUANTOS JEITOS, UMA OSCILAÇÃO PARA", 18, GEO).move_to(P3(0.0, -0.45)))
        self.add(slide_v, leq_a)
        self.play(FadeOut(bv), FadeOut(lg), FadeIn(self.wm.set_opacity(0.45)), ap_a1.ver(), leq_a.al.animate.set_value(1.0), run_time=0.5)
        self.remove(bv, lg)
        tp0 = tp_gat(self)
        log_gat(self, tp0)
        self.play(caneta(ep, ritmo=0.3), caneta(t1, ritmo=0.3), caneta(t2, ritmo=0.3), run_time=0.62 * tp0)
        self._reg_pena(ep); self._reg_pena(t1); self._reg_pena(t2)
        self.play(caneta(nv, ritmo=0.3), run_time=0.38 * tp0)
        self._reg_pena(nv)
        self.marca("03_A1_titulo")

        # Gatilho 2 (A.2): retomada — o MHS sem fim + ẍ + ω₀² x = 0; no fim o amortecedor encaixa
        self.b()
        eq_mhs = Fm([(r"\ddot{x}", ACC), ("+", WH), (r"\omega_0^2", VEL), ("x", X), ("=0", WH)], size=40)
        eq_mhs.move_to(P3(0.0, 0.35))
        # o título sai inteiro (0,4 s) e só depois a equação é escrita (a bancada fica parada no lugar e oscilando)
        self.play(FadeOut(ep), FadeOut(t1), FadeOut(t2), FadeOut(nv), run_time=0.4)
        self.remove(ep, t1, t2, nv)
        tp1 = tp_gat(self)
        log_gat(self, tp1)
        self.play(caneta(eq_mhs, ritmo=0.45), run_time=min(tp1, 5.5))
        self._reg_pena(eq_mhs)

        # O bloco segue oscilando; perto do fim da âncora o amortecedor encaixa no bloco
        self.ate_t(min(self.alvo / FPS - 3.4, self.t + 4.0))
        amort_on[0] = True
        self.play(slide_v.animate.set_value(0.0), run_time=1.1, rate_func=smooth)
        self._fecha(antes=1.3)

        # ═══════════════════════════════════════════════════════════════════════
        # R1 · COMO VOCÊ VIU NO ENSINO MÉDIO (alvo 04)
        # v2 (B1): bancada e equação saem inteiras (0,4 s) e só depois nasce o cartão
        # ═══════════════════════════════════════════════════════════════════════
        for x in eq_mhs.get_family():
            x.clear_updaters()
        self.play(FadeOut(eq_mhs), FadeOut(leq_a), ap_a1.some(), run_time=0.4)
        self.remove(eq_mhs, leq_a)
        ap_a1.tira()
        card = RoundedRectangle(corner_radius=0.14, width=8.0, height=4.0).set_stroke(GEO, 2.0).set_fill(CARD, 0.96).move_to(P3(0.0, 0.50))
        tag_em = tx("ENSINO MÉDIO", -3.70, 2.15, size=14.5, cor=GEO, ha="left")
        self.play(*E(self.h1, ritmo=0.18), DrawBorderThenFill(card), *E(tag_em, ritmo=0.35), run_time=0.8)

        self.an("R1")
        self.titulo("COMO VOCÊ VIU NO ENSINO MÉDIO", rt=0.35)

        # Gatilho 1 (R.1): COM ATRITO, A AMPLITUDE DIMINUI + desenhinho curva que apaga
        self.b()
        tt_r = np.linspace(0.0, 1.0, 80)
        ic1 = pc(-3.5 + 0.9 * tt_r, 1.50 + 0.26 * np.exp(-3.0 * tt_r) * np.cos(14.0 * tt_r), X, w=2.8)
        r1 = pend_txt(tx(EM_LINHAS[0], -2.2, 1.50, size=19, cor=WH, ha="left"))
        log_gat(self, tp_gat(self))
        self.play(Create(ic1), caneta(r1, ritmo=0.45), run_time=tp_gat(self))
        self._reg_pena(r1)

        # Gatilho 2 (R.2): A ENERGIA MECÂNICA NÃO SE CONSERVA + barrinha K+U que encolhe
        self.b()
        yb0 = 0.50 - 0.28
        ic2 = VGroup(*[
            Rectangle(width=0.21, height=h_, stroke_width=0).set_fill(KC, 1.0).move_to(P3(-3.5 + 0.105 + 0.27 * i, yb0 + h_ / 2))
            for i, h_ in enumerate((0.56, 0.38, 0.20))
        ])
        r2 = pend_txt(tx(EM_LINHAS[1], -2.2, 0.50, size=19, cor=WH, ha="left"))
        log_gat(self, tp_gat(self))
        self.play(LaggedStart(*[GrowFromEdge(b_, DOWN) for b_ in ic2], lag_ratio=0.9), caneta(r2, ritmo=0.45), run_time=tp_gat(self))
        self._reg_pena(r2)

        # Gatilho 3 (R.3): O AMORTECEDOR TIRA O BALANÇO DO CARRO + silhueta do carro com mola
        self.b()
        yc3 = -0.50
        carro_ic = VGroup(
            RoundedRectangle(corner_radius=0.05, width=0.95, height=0.20).set_stroke(STEEL, 2.0).set_fill(STEEL, 0.35).move_to(P3(-3.05, yc3 + 0.12)),
            RoundedRectangle(corner_radius=0.05, width=0.48, height=0.17).set_stroke(STEEL, 2.0).set_fill(STEEL, 0.20).move_to(P3(-3.00, yc3 + 0.31)),
            Circle(radius=0.13).set_stroke(WH, 2.2).set_fill(CARD, 1.0).move_to(P3(-3.30, yc3 - 0.12)),
            Circle(radius=0.13).set_stroke(WH, 2.2).set_fill(CARD, 1.0).move_to(P3(-2.80, yc3 - 0.12)),
        )
        ic3 = VGroup(carro_ic)
        r3 = pend_txt(tx(EM_LINHAS[2], -2.2, -0.50, size=19, cor=WH, ha="left"))
        log_gat(self, tp_gat(self))
        self.play(Create(ic3), caneta(r3, ritmo=0.45), run_time=tp_gat(self))
        self._reg_pena(r3)

        # Gatilho 4 (R.4): selo ENSINO SUPERIOR
        self.b()
        ses = selo(0.0, -2.30, "ENSINO SUPERIOR: COMO ELA DIMINUI? E POR QUE EXISTEM TRÊS JEITOS DE PARAR?", TURQ, size=16.5)
        if ses.width > 14.8:
            ses = selo(0.0, -2.30, "ENSINO SUPERIOR: COMO DIMINUI? POR QUE TRÊS JEITOS DE PARAR?", TURQ, size=16.5)
        log_gat(self, tp_gat(self))
        self.play(*E(ses, ritmo=0.35), run_time=tp_gat(self))
        self.ponte_log("R1 cartão ENSINO MÉDIO + selo ENSINO SUPERIOR")
        self.marca("04_R1_ensino_medio")

        # v2 (E-R1): sem encolher; tudo sai em FadeOut no fim do R1 (o mini-cartão só volta no B1-3.5)
        self.encerra(rt=0.4)
