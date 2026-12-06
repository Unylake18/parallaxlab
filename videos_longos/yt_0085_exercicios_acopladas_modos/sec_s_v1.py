"""yt_0085 · PS = S1 a receita de volta e o fim das oscilações · S2 CTA e prévia do próximo módulo (alvos 24–25)."""
from x85 import *  # noqa: F401,F403
from sec_a import faixas, receita, etiqueta  # noqa: F401

ONDE = ["EXERCÍCIOS 6 E 10", "EXERCÍCIOS 5, 6 E 7", "EXERCÍCIOS 3 E 4", "EXERCÍCIOS 5 E 10"]
ONDE_FALA = ["uma equação por massa", "os modos por soma", "a solução como soma", "e a conferência"]


class PS(Base):
    ANTES = "EXERCÍCIO 10 · POR QUE O CO₂ SEGURA O INFRAVERMELHO"

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # S1 · A RECEITA DE VOLTA (alvo 24)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("S1")
        card = RoundedRectangle(corner_radius=0.15, width=13.2, height=4.0).set_stroke(GEO, 1.4).set_fill(PANEL, 0.95).move_to(P3(0, 0.6))
        dic = Lm(r"«V|\dot{x}»=d«X|x»/dt\qquad«A|\ddot{x}»=d^2«X|x»/dt^2", size=30)
        dic._coluna = False
        poe_em(dic, -6.1, 1.95, "left")
        lin = receita([1.2 - 0.7 * i for i in range(4)])
        tags = []
        for i, s_ in enumerate(ONDE):
            t = ta(s_, 15.5, TURQ, minimo=0)
            t.move_to(P3(0, 1.2 - 0.7 * i)).align_to(P3(6.3 - (0.42 if i == 3 else 0), 0), RIGHT)
            g = VGroup(t)
            if i == 3:
                g.add(aviso_vec(6.12, 1.2 - 0.7 * i, s=0.28))
            tags.append(g)
        # miniatura viva da troca do exercício 4 no canto do cartão (a ideia do módulo: a energia passa pela mola fraca)
        rmi = Rel(self).liga()
        mini = Pend(self, lambda: tuple(0.05 * v for v in e4_x(rmi.tau())), ty=2.3, piv=(3.0, 4.0), Ls=(0.8, 0.8), r=0.12, mola="fina",
                    rot_k=False, tr=False, t0=2.5, t1=4.5, idx="MI")
        self.titulo("SÍNTESE", rt=0.5)
        # S1.1: o cartão da receita volta
        self.b()
        self.play(DrawBorderThenFill(card), mini.ap.ver(), run_time=0.5)
        self.play(caneta(pend_txt(dic), ritmo=0.4), *[GrowFromCenter(c) for c, _, _ in lin], run_time=1.2)
        self._reg_pena(dic)
        for c, n, l_ in lin:
            self.play(caneta(pend_txt(n), ritmo=0.5), caneta(pend_txt(l_), ritmo=0.25), run_time=0.9)
            self._reg_pena(l_)
        # as etiquetas acendem quando a voz cita cada passo
        for i, g in enumerate(tags):
            tg = self.t_gat(ONDE_FALA[i])
            if tg is not None and tg - self.t > 1 / FPS:
                self.wait(tg - self.t)
            self.play(caneta(pend_txt(g[0]), ritmo=0.35), *([Create(g[1])] if len(g) > 1 else []), run_time=0.7)
            self._reg_pena(g[0])
        # S1.2: as três faixas do ciclo de oscilações voltam
        self.b()
        fx0 = faixas(oks=(True, True, False), cor3=WH)
        self.play(LaggedStart(*[AnimationGroup(DrawBorderThenFill(f.r), caneta(pend_txt(f.t), ritmo=0.3),
                                               *([Create(f[2])] if len(f) > 2 else [])) for f in fx0], lag_ratio=0.4), run_time=1.8)
        for f in fx0:
            self._reg_pena(f.t)
        # S1.3: a terceira ganha o ✓ e a seta aponta para ONDAS MECÂNICAS (agora branco)
        self.b()
        f3 = faixas(oks=(True, True, True))[2]
        sa = seta((3.9, -2.5), (4.8, -2.5), GEO, w=2.4, ponta=0.18, larg=0.14)
        om = ta("ONDAS MECÂNICAS", 16.4, WH).move_to(P3(6.2, -2.5))
        self.play(Transform(fx0[2].r, f3.r), Transform(fx0[2].t, f3.t), Create(f3[2]), run_time=0.8)
        self.play(GrowArrow_(sa), caneta(pend_txt(om), ritmo=0.35), run_time=1.0)
        self._reg_pena(om)
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("24_S1_sintese")
        self._fecha(antes=0.45)
        sai_ = self.snap()
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], FadeOut(self.h1), FadeOut(self.h2), mini.ap.some(), run_time=0.4)
        self.remove(*sai_, self.h1, self.h2)
        mini.ap.tira()
        self.wait(1 / FPS)

        # ═══════════════════════════════════════════════════════════════════════
        # S2 · CTA E PRÉVIA DO PRÓXIMO MÓDULO (alvo 25)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("S2")
        N = S2_N
        X0, X1_ = -6.5, 6.5
        # o pulso (puxão gaussiano perto da ponta esquerda) anda pela EDO da cadeia; ω₀ escolhido para que, no quadro final,
        # ele esteja de novo a ~1/3 do fio, de pé e indo para a direita (duas idas e voltas completas = 192 contas)
        t_rel = self.tb(0)
        t_fim = self.alvo / FPS - 1.2
        w0 = 2 * 2 * (N + 1) / max(10.0, t_fim - t_rel)
        tab = s2_tab(j0=13, sig=4.0, amp=0.9, tmax=60.0, w0=w0)
        rm = Rel(self).liga()
        rp = Rel(self)
        w1 = 2 * w0 * math.sin(math.pi / (2 * (N + 1)))

        def ys():
            base = [0.12 * math.sin((j + 1) * math.pi / (N + 1)) * math.cos(3.0 * w1 * rm.tau()) for j in range(N)]
            if rp.t0 is None:
                return base
            p = tab(rp.tau())[:N]
            return [b + float(q) for b, q in zip(base, p)]
        ap = Ap(self, lambda: [o_contas(X0, X1_, 1.0, ys(), r=0.075, hp=0.9, fio=0.014, idx="K47")])
        tit = ta("PRÓXIMO MÓDULO · ONDAS MECÂNICAS", 18, TURQ).move_to(P3(0, 3.05))
        dx = (X1_ - X0) / (N + 1)

        def pico():
            s_ = 14 + w0 * rp.tau()           # o pulso que vai para a direita anda ω₀ contas por segundo
            per = 2 * (N + 1)
            s_ = s_ % per
            if s_ <= N + 1:
                return X0 + s_ * dx, 1
            return X0 + (per - s_) * dx, -1

        def seta_p():
            if rp.t0 is None or rp.tau() < 0.6:
                return None
            x, sg = pico()
            return (x - 0.6 * sg, 2.25), (x + 0.6 * sg, 2.25)
        sp = SetaViva(seta_p, VEL, w=3.2, ponta=0.18, larg=0.15)
        q1 = ta("QUAL EXERCÍCIO FOI O MAIS DIFÍCIL?", 30, WH).move_to(P3(0, -1.0))
        q2 = ta("CONTA NOS COMENTÁRIOS", 16, GEO).move_to(P3(0, -1.7))
        lg = self.logo(3.2)
        lg.move_to(P3(0, -3.1 + lg.height / 2))
        insc = ta("INSCREVA-SE", 15.0, GEO, minimo=0).move_to(P3(0, -3.4))
        self.play(ap.ver(), caneta(pend_txt(tit), ritmo=0.3), run_time=max(0.12, min(1.0, self.tb() - self.t)))
        self._reg_pena(tit)
        # S2.1: uma conta perto da ponta esquerda é puxada e solta; o pulso anda pela EDO da cadeia
        self.b()
        rp.liga()
        self.add(sp)
        self.log_din.append(("S2", "pulso", "EDO da cadeia N=47 (RK4 1/240 s)"))
        # S2.2: a pergunta para os comentários
        self.b()
        self.pena(pend_txt(q1), ritmo=0.35)
        self.pena(pend_txt(q2), ritmo=0.45)
        # S2.3: logo e INSCREVA-SE
        self.b()
        self.play(FadeIn(lg, scale=0.97), caneta(pend_txt(insc), ritmo=0.4), run_time=1.0)
        self._reg_pena(insc)
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("25_S2_cta")
        self.ate_t(self.alvo / FPS - 0.45)
