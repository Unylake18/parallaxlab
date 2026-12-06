"""yt_0078 · PH = H1 gancho (água, óleo, mel; qual para primeiro?; congelado aos 2,1 s) (alvos 01–02)."""
from k78 import *  # noqa: F401,F403
from v3a import log_gat, rit_gat, tp_gat


class PH(Base):
    CANTO = False

    def corpo(self):
        self.an("H1")
        ig_a = integ_liq("ÁGUA", tmax=4.0)
        ig_o = integ_liq("ÓLEO", tmax=4.0)
        ig_m = integ_liq("MEL", tmax=4.0)
        tau_h = ValueTracker(0.0)
        solto = [False]
        t_solta = [0.0]
        taxa = [0.25]       # câmera lenta: definida no gatilho "solta" para congelar exatamente no gatilho da pergunta

        def up_tau(m):
            if solto[0]:
                tt = min(2.10, max(0.0, (self.tc() - t_solta[0]) * taxa[0]))
                m.set_value(tt)
                q = round(self.tc() * FPS)
                for nm, ig in (("H1 água", ig_a), ("H1 óleo", ig_o), ("H1 mel", ig_m)):
                    if not self.log_din or not any(r[1] == q and r[2] == nm for r in self.log_din[-6:]):
                        self.log_din.append((self.lote, q, nm, r4(ig.gamma, 5), r4(W0, 5), r4(X0_H1, 5), 0.0, r4(tt, 5), r4(ig.x(tt), 6), r4(ig.v(tt), 6)))

        tau_h.add_updater(up_tau)
        self.add(tau_h)

        # v2 (C1): pisos 2 / 0 / −2 e equilíbrio em x = −2; sem trava (riscos ciano fora)
        pisos = ((2.0, "ÁGUA", ig_a), (0.0, "ÓLEO", ig_o), (-2.0, "MEL", ig_m))
        ap_h = Ap(self, lambda: [
            o_bancada_a(
                piso, eq=-2.0, d=ig.x(tau_h.get_value()) * 12.0, s=0.70,
                liq=liq, parede=-7.4, cil=(-0.6, 2.6), pist_off=1.60,
            )
            for piso, liq, ig in pisos
        ])

        # equilíbrio: tracejado curto SOB o trilho (não atravessa o bloco) + rótulos na cor do líquido
        leqs = VGroup(*[tracejado((-2.0, p - 0.50), (-2.0, p - 0.12), WH, 1.3, 0.72) for p, _, _ in pisos])
        rots = VGroup(*[tx(liq, 3.6, p + 0.35, size=18, cor=LIQ_COR[liq], ha="left") for p, liq, _ in pisos])

        # v3: o cronômetro violeta existe desde o 1º quadro (alvo 01: t = 0,0 s antes de soltar)
        crono = pend_txt(tx("t = 0,0 s", 6.4, 3.0, size=20, cor=VEL))
        self.add(leqs, rots)
        self.play(ap_h.ver(), Create(leqs), *[caneta(pend_txt(r_), ritmo=0.35) for r_ in rots], caneta(crono, ritmo=0.35), run_time=0.8)

        # Gatilho 1 (H.1): MESMO BLOCO, MESMA MOLA, MESMO PUXÃO + cota 10 cm (equilíbrio → bloco)
        self.b()
        d0 = X0_H1 * 12.0
        cotas = VGroup()
        for p, _, _ in pisos:
            yc_ = p + 0.98
            cotas.add(
                seg((-2.0, yc_ - 0.14), (-2.0, yc_ + 0.14), WH, 1.8),
                seg((-2.0 + d0, yc_ - 0.14), (-2.0 + d0, yc_ + 0.14), WH, 1.8),
                SetaF((-2.0 + 0.30, yc_), (-2.0, yc_), WH, w=1.8, ponta=0.14, larg=0.12),
                SetaF((-2.0 + d0 - 0.30, yc_), (-2.0 + d0, yc_), WH, w=1.8, ponta=0.14, larg=0.12),
                seg((-2.0 + 0.28, yc_), (-2.0 + d0 - 0.28, yc_), WH, 1.8),
            )
        cota_t = VGroup(*[pend_txt(tx("10 cm", -2.0 + d0 / 2, p + 1.24, size=15, cor=WH)) for p, _, _ in pisos])
        self.add(cotas)
        h1 = pend_txt(tx("MESMO BLOCO, MESMA MOLA, MESMO PUXÃO", 0.0, -3.35, size=20, cor=WH))
        r_h1 = rit_gat(self, h1)
        r_ct = r_h1 * 0.5
        self.play(Create(cotas, run_time=2.0), *[caneta(c_, ritmo=r_ct) for c_ in cota_t], caneta(h1, atraso=0.1, ritmo=r_h1), run_time=tp_gat(self) + 0.1)
        for c_ in (*cota_t, h1):
            self._reg_pena(c_)

        # Gatilho 2 (H.2): SÓ MUDA O LÍQUIDO
        self.b()
        h2 = pend_txt(tx("SÓ MUDA O LÍQUIDO", 0.0, -3.35, size=20, cor=WH))
        r_h2 = rit_gat(self, h2)
        # v4 (P1-1): a legenda antiga sai inteira em 0,3 s e SÓ DEPOIS a caneta começa a nova (zero texto sobreposto)
        self.play(FadeOut(h1), run_time=0.3)
        self.remove(h1)
        self.play(caneta(h2, ritmo=r_h2))
        self._reg_pena(h2)

        # Gatilho 3 (H.p1): "Agora solta os três juntos." — câmera lenta: 2,1 s de física até o gatilho da pergunta
        self.b()
        self.play(FadeOut(cotas), *[FadeOut(c_) for c_ in cota_t], run_time=0.4)
        self.remove(cotas, *cota_t)
        solto[0] = True
        t_solta[0] = self.tc()
        taxa[0] = 2.10 / max(1.0, self.tb(3) - t_solta[0])
        print(f"[h1] câmera lenta: {taxa[0]:.3f}× (2,10 s de física em {self.tb(3) - t_solta[0]:.2f} s de tela)")
        # Cronômetro violeta com o TEMPO FÍSICO (t = 0,0 s → 2,1 s)
        self.remove(crono)
        crono = tx("t = 0,0 s", 6.4, 3.0, size=20, cor=VEL)
        self.add(crono)
        ult_txt = ["0,0"]

        def up_crono(m):
            s_ = f"{tau_h.get_value():.1f}".replace(".", ",")
            if s_ != ult_txt[0]:
                ult_txt[0] = s_
                m.become(tx(f"t = {s_} s", 6.4, 3.0, size=20, cor=VEL))

        crono.add_updater(up_crono)

        # marca 01 quando a física chega a 0,45 s
        self.ate_t(t_solta[0] + 0.45 / taxa[0])
        self.marca("01_H1_soltos")

        # Gatilho 4 (H.3): QUAL PARA PRIMEIRO? — congela exatamente aqui (2,10 s)
        self.b()
        solto[0] = False
        tau_h.set_value(2.10)
        up_crono(crono)
        crono.clear_updaters()
        print(f"[h1] congelado em t = {tau_h.get_value():.2f} s: água={ig_a.x(2.1)*100:.2f}cm (env={10*math.exp(-0.4*2.1):.2f}cm), óleo={ig_o.x(2.1)*100:.4f}cm, mel={ig_m.x(2.1)*100:.2f}cm")
        h3 = pend_txt(tx("QUAL PARA PRIMEIRO?", 0.0, -3.35, size=20, cor=WH))
        r_h3 = rit_gat(self, h3)
        self.play(FadeOut(h2), run_time=0.3)
        self.remove(h2)
        self.play(caneta(h3, ritmo=r_h3))
        self._reg_pena(h3)
        self.marca("02_H1_congelado_2s")
        self.encerra(rt=0.4)
