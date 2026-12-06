"""yt_0078 · PS v3 = S1 síntese · S2 CTA (dois tempos) e gancho do oscilador forçado (alvos 23–24).
v3: caneta no ritmo da fala (esc_fala), curvas por cursor + pontos em laço (S1), CTA com anéis e texto escritos ao longo da fala,
motor com partida suave e equilíbrio atrás do bloco (S2)."""
from k78 import *  # noqa: F401,F403
from perc import Percurso, pena_em  # noqa: E402


def _pt_ao_vivo(cena, t_ini, dur=0.4):
    return lambda m: m.set_opacity(float(suave((cena.tc() - t_ini) / dur)))


class PS(Base):
    ANTES = "O MAPA DAS RAÍZES"

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # S1 · SÍNTESE (alvo 23) — as três curvas nascem por cursor t; depois um ponto de cada regime percorre a curva em laço
        # ═══════════════════════════════════════════════════════════════════════
        self.an("S1")
        P_tau = Percurso(self, 0.0, lin=True)
        t_c0 = self.tc() + 0.75                       # as curvas começam a ser traçadas junto com o título
        P_tau.vai(3.0, 3.0, t0=t_c0)
        eixos = VGroup()
        curvas, pos_fn, nomes, regs = [], [], [], []
        for xc, nm, liq in (
            (-5.0, "SUBCRÍTICO", "ÁGUA"),
            (0.0, "CRÍTICO", "ÓLEO"),
            (5.0, "SUPERCRÍTICO", "MEL"),
        ):
            ig_ = integ_liq(liq, tmax=4.0)

            def f_(t, ig_=ig_):
                return ig_.x(t) / X0_H1

            ox_, oy_ = xc - 1.8, 1.2
            eixos.add(painel_eixos(ox_, oy_, 3.6, 0.9, hneg=0.9, rot_x=None, roty=None))
            curvas.append(curva_cursor(f_, lambda: P_tau(), ox_, oy_, 1.2, 0.85, LIQ_COR[liq], 3.0, w=3.6))
            pos_fn.append((ox_, oy_, f_, liq))
            nomes.append(pend_txt(tx(nm, xc, 0.04, size=16.5, cor=WH)))
            nomes.append(pend_txt(tx(liq, xc, -0.27, size=16.5, cor=LIQ_COR[liq])))

        # v4 (P2-6): o bloco da água oscila ao lado das fórmulas (à esquerda, y −2,5…−1,1), no mesmo laço dos pontos
        ig_w = integ_liq("ÁGUA", tmax=4.0)
        t_ini, lc = 1e9, (lambda: 0.0)                   # placeholders até o laço existir (o bloco começa parado)
        ap_s1 = Ap(self, lambda: [
            o_bancada_a(-2.6, eq=-6.0, d=ig_w.x(lc()) / X0_H1 * 0.45 * (1.0 if self.tc() >= t_ini else 0.0), s=0.62, liq="ÁGUA",
                        parede=-7.4, cil=(-4.8, -3.6), pist_off=0.75, xfim=-3.15),
        ])
        self.add(eixos, *curvas)
        self.troca("SÍNTESE", keep=(eixos, *curvas), extra=(*E(eixos, ritmo=0.35), *[caneta(n_, ritmo=0.4) for n_ in nomes], ap_s1.ver()), rt=0.75)
        for n_ in nomes:
            self._reg_pena(n_)

        # laço: um ponto por regime percorre a curva já traçada (T = 3 s + 0,5 s de pausa), até a emenda
        t_ini = t_c0 + 3.0
        t_end = self.alvo / FPS - 0.5
        W_ = max(1.0, t_end - t_ini)
        n_ = max(1, round(W_ / 3.5))
        lc = TauLaco(self, per=3.0, esc=3.0 / max(0.5, W_ / n_ - 0.5), pausa=0.5, t0=t_ini)
        lc.t_stop = t_end
        pontos = []
        for ox_, oy_, f_, liq in pos_fn:
            d_ = Dot(radius=0.075, color=LIQ_COR[liq]).set_z_index(12).set_opacity(0.0)
            d_.add_updater(lambda m, ox_=ox_, oy_=oy_, f_=f_: m.move_to(P3(ox_ + lc() * 1.2, oy_ + f_(lc()) * 0.85)))
            d_.add_updater(_pt_ao_vivo(self, t_ini))
            pontos.append(d_)
        self.add(*pontos)
        print(f"[laco] {self.lote} {self._aid} S1: {n_} ciclos de {lc.ciclo:.2f} s (esc {lc.esc:.3f}) de {t_ini:.2f} a {t_end:.2f}")

        # Gatilho 1 (S.1): ẍ + 2γ ẋ + ω₀² x = 0
        self.b()
        s1 = poe_em(Fm([(r"\ddot{x}", ACC), ("+2", WH), (r"\gamma", HEAT), (r"\dot{x}", VEL),
                        ("+", WH), (r"\omega_0^2", VEL), ("x", X), ("=0", WH)], size=34), 0.0, -1.75, "center")
        s1._coluna = False
        self.esc_fala(s1)

        # Gatilho 2 (S.2): r = -γ ± √(γ² - ω₀²)
        self.b()
        s2 = poe_em(Fm([("r=-", WH), (r"\gamma", HEAT), (r"\pm", WH),
                        RZ([(r"\gamma^2", HEAT), ("-", WH), (r"\omega_0^2", VEL)], size=34)], size=34), 0.0, -2.50, "center")
        s2._coluna = False
        self.esc_fala(s2)

        # Gatilho 3 (S.3): γ < ω₀ OSCILA · γ = ω₀ VOLTA MAIS RÁPIDO · γ > ω₀ ESCORRE
        self.b()
        s3 = linha([
            (r"\gamma", HEAT), ("<", WH), (r"\omega_0", VEL), ("@ OSCILA  · ", WH),
            (r"\gamma", HEAT), ("=", WH), (r"\omega_0", VEL), ("@ VOLTA MAIS RÁPIDO  · ", WH),
            (r"\gamma", HEAT), (">", WH), (r"\omega_0", VEL), ("@ ESCORRE", WH),
        ], size=28, tsize=17.6)
        poe_em(s3, 0.0, -3.25, "center")
        s3._coluna = False
        if s3.get_right()[0] > XMAX:
            s3a = linha([(r"\gamma", HEAT), ("<", WH), (r"\omega_0", VEL), ("@ OSCILA  · ", WH),
                         (r"\gamma", HEAT), ("=", WH), (r"\omega_0", VEL), ("@ VOLTA MAIS RÁPIDO", WH)], size=28, tsize=17.6)
            s3b = linha([(r"\gamma", HEAT), (">", WH), (r"\omega_0", VEL), ("@ ESCORRE", WH)], size=28, tsize=17.6)
            poe_em(s3a, 0.0, -3.05, "center"); s3a._coluna = False
            poe_em(s3b, 0.0, -3.50, "center"); s3b._coluna = False
            self.esc_fala(s3a, s3b)
        else:
            self.esc_fala(s3)

        self.marca("23_S1_sintese")
        self._fecha(antes=0.5)
        for d_ in pontos:
            d_.clear_updaters()
        for c_ in curvas:
            c_.clear_updaters()

        # ═══════════════════════════════════════════════════════════════════════
        # S2 · CTA (DOIS TEMPOS) E GANCHO DO PRÓXIMO VÍDEO (alvo 24)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("S2")
        sai = self.snap() + [m for m in (self.h1, self.h2, self.wm) if m in self.mobjects]
        self.play(*[FadeOut(m) for m in sai], ap_s1.some(), run_time=0.45)
        self.remove(*sai)
        ap_s1.tira()
        self.h2 = None

        # Tempo 1: CTA sozinho (logo + anéis + INSCREVA-SE; nunca sobreposto à prévia!) — anéis escritos devagar,
        # texto escrito ao longo de "se inscreve no Parallax Lab, ativa o sininho…"
        CL = P3(0.0, 0.90)
        logo = self.logo(5.6).move_to(CL)
        aneis = VGroup(*[
            DashedVMobject(Circle(radius=r).move_to(CL), num_dashes=48).set_stroke(GEO, 2.5, opacity=op)
            for r, op in ((2.10, 0.85), (2.45, 0.60))
        ])
        ins = VGroup(
            txt("INSCREVA-SE PARA ACOMPANHAR", 36, WH),
            txt("OS PRÓXIMOS VÍDEOS", 36, WH),
        ).arrange(DOWN, buff=0.14).move_to(P3(0.0, -2.55))
        for t_ in ins:
            pend_txt(t_)
        self.play(FadeIn(logo, scale=0.96), *[Create(a_) for a_ in aneis], run_time=3.0)
        print(f"[cta] {self.lote} {self.t:.2f} CTA sozinho")
        self.gat("se inscreve no parallax lab")
        # v4 (voz real): as duas linhas cabem até o gatilho "e antes de ir" (a voz fechou antes do estimado)
        _tg = self.t_gat("e antes de ir")
        _disp = (_tg - self.t - 0.05) if _tg else 6.9
        _d1 = max(0.8, min(3.5, _disp * 0.5))
        _d2 = max(0.8, min(3.4, _disp - _d1))
        pena_em(self, [ins[0]], _d1)
        pena_em(self, [ins[1]], _d2)

        # Espera até antes da pergunta do gancho
        self.gat("e antes de ir")
        # O CTA sai INTEIRO (0,4 s) e só depois entra a bancada com o motor à esquerda (sem sobreposição)
        self.play(FadeOut(logo), FadeOut(aneis), FadeOut(ins), run_time=0.4)
        self.remove(logo, aneis, ins)
        t_mot = self.tc()
        mot_on = [False]
        r_crank, L_biela = 0.36, 1.9
        mx_m, my_m = -4.0, -0.6          # motor à esquerda; centro do disco na altura do eixo da mola (piso −1,0 + s/2)

        def ang_m():
            """Ângulo do disco: parte do repouso (2,2 rad) e acelera suave até 3,2 rad/s em 1,5 s."""
            if not mot_on[0]:
                return 2.2 + ang_m.ult
            dt = max(0.0, self.tc() - t_mot)
            a_ = 3.2 * (dt * dt / 3.0 if dt < 1.5 else (dt - 0.75))
            ang_m.ult = a_
            return 2.2 + a_
        ang_m.ult = 0.0

        def x_sup():
            """Face esquerda do suporte móvel da mola, puxada pela biela do pino do disco."""
            a_ = ang_m()
            px_ = mx_m + r_crank * math.cos(a_)
            dy_ = r_crank * math.sin(a_)
            return px_ + math.sqrt(max(0.01, L_biela ** 2 - dy_ ** 2))

        def d_forc():
            return 0.30 * math.cos(ang_m() - 2.2 - 0.8)      # o bloco segue o empurrão, defasado

        ap_s2 = Ap(self, lambda: [
            o_bancada_a(-1.0, eq=0.0, d=d_forc(), s=0.80, liq="ÓLEO", parede=x_sup() + 0.18, cil=(1.2, 3.0), pist_off=0.90,
                        trilho0=mx_m + 0.65, xfim=3.44),
            o_motor(ang=ang_m(), x_alvo=x_sup(), mx=mx_m, my=my_m, R=0.55, r_crank=r_crank, esq=True),
        ])
        # equilíbrio ATRÁS do bloco: só os trechos fora da altura do bloco (−1,0…−0,2) ficam visíveis
        leq_s = VGroup(tracejado((0.0, -1.20), (0.0, -1.0), WH, 1.3, 0.72), tracejado((0.0, -0.2), (0.0, 0.12), WH, 1.3, 0.72))
        lbl_mot = pend_txt(tx("MOTOR", mx_m, 0.28, size=15, cor=GEO))

        self.wm.set_opacity(0.45)
        self.add(leq_s)
        self.play(
            FadeIn(self.wm), ap_s2.ver(), Create(leq_s), caneta(lbl_mot, ritmo=0.45),
            run_time=0.7,
        )
        self._reg_pena(lbl_mot)

        # Gatilho 1 (S2): "Mas e se alguém continuar empurrando..." — liga o motor + pergunta (escrita ao longo da fala)
        self.b()
        mot_on[0] = True
        t_mot = self.tc()
        qq = pend_txt(ta("E SE ALGUÉM EMPURRAR?", 32, WH).move_to(P3(0.0, 2.60)))
        self.esc_fala(qq)

        self.gat("no próximo vídeo")
        cart = selo(0.0, -2.60, "PRÓXIMO VÍDEO: OSCILADOR FORÇADO", TURQ, size=17.5)
        self.play(*E(cart, ritmo=0.35), run_time=0.8)

        # Alinha ângulo próximo de 2,2 rad (como no alvo 24) para a marca 24
        self.ate_t(self.alvo / FPS - 0.5)
        mot_on[0] = False
        self.marca("24_S2_gancho_forcado")
        self._fecha()
