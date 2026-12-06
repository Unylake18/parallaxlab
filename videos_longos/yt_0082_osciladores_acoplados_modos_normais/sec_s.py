"""yt_0082 · PS = S1 síntese · S2 CTA e prévia do próximo (alvos 24–25)."""
from p82 import *  # noqa: F401,F403


class PS(C82):
    ANTES = TITULOS["B4-5"]

    def corpo(self):
        self.s1()
        self.s2()

    # ═══════════════════ S1 · SÍNTESE (alvo 24) ═══════════════════
    def s1(self):
        self.an("S1")
        mov, bc = self.bancada(1.0, 0.0, 0.0, nome="S1 bancada 6/2")
        bc.al.set_value(0.0)
        bc.atualiza()
        self.add(bc)
        sh = ShiftMov(mov, 0.0)
        (p1, p2), cq, cuq, rq = self.paineis_q(sh)
        self.add(cq, cuq)
        self.titulo(TITULOS["S1"], rt=0.7, extra=(bc.al.animate.set_value(1.0), *E(p1, p2, ritmo=0.3), *E(rq, ritmo=0.4)))
        self.play(*mov.leva(6.0, 2.0, rt=0.6), bc.med.animate.set_value(1.0), *[caneta(pend_txt(r_), ritmo=0.3) for r_ in bc.rots], run_time=0.6)
        for r_ in bc.rots:
            self._reg_pena(r_)
        mov.solta(Integ(6.0, 2.0, tmax=60.0, nome="S1 caso 6/2"))

        # Gatilho 0 (S.1)
        self.b()
        self.esc(L([q1_, "=", "(", x1_, "+", x2_, ")/2", r"\quad\cdot\quad", q2_, "=", "(", x1_, "-", x2_, ")/2"], 2.5))

        # Gatilho 1 (S.2)
        self.b()
        self.esc(L([w1_, "=", RQ(k_, "/", m_), r"\quad\cdot\quad", w2_, "=", RQ("(", k_, "+", "2", K_, ")", "/", m_)], 1.75))

        # Gatilho 2 (S.3)
        self.b()
        self.esc(L("QUALQUER MOVIMENTO = MODO 1 + MODO 2", 1.0))

        # Gatilho 3 (S.4)
        self.b()
        self.esc(tx("DOIS RITMOS. O RESTO É SOMA.", 3.9, -2.75, size=26, cor=TURQ))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("24_S1_sintese")
        self._fecha(antes=0.5)

    # ═══════════════════ S2 · CTA E PRÉVIA (alvo 25) ═══════════════════
    def s2(self):
        self.an("S2")
        sai_ = self.snap() + [m for m in (self.h1, self.h2, self.wm) if m is not None and m in self.mobjects]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], self.semret_op.animate.set_value(1.0), run_time=0.45)
        self.remove(*sai_)
        self.h2 = None

        # Gatilho 0 (S2.1): CTA padrão, sozinho, sobre o fundo sem retícula
        self.b()
        CL = P3(0.0, 0.90)
        logo = self.logo(5.6).move_to(CL)
        aneis = VGroup(*[DashedVMobject(Circle(radius=r).move_to(CL), num_dashes=n_).set_stroke(GEO, 3.2, opacity=op)
                         for r, op, n_ in ((2.10, 0.95, 36), (2.45, 0.75, 44), (2.80, 0.55, 52))])
        ins = VGroup(txt("INSCREVA-SE PARA ACOMPANHAR", 36, WH), txt("OS PRÓXIMOS VÍDEOS", 36, WH)).arrange(DOWN, buff=0.14).move_to(P3(0.0, -2.55))
        self.play(FadeIn(logo, scale=0.96), *E(*aneis, ritmo=0.35), *[caneta(pend_txt(t_), ritmo=0.25) for t_ in ins], run_time=0.9)
        print(f"[cta] {self.lote} {self.t:.2f} CTA sozinho")
        for a_, w_ in zip(aneis, (0.9, -0.7, 0.5)):
            a_.add_updater(lambda m, dt, w_=w_: m.rotate(w_ * dt, about_point=CL))

        # Gatilho 1 (S2.2): o CTA sai; a retícula volta e nasce a prévia (mola do meio fraca, só o bloco 1 puxado)
        self.b()
        for a_ in aneis:
            a_.clear_updaters()
        self.play(FadeOut(logo), FadeOut(aneis), FadeOut(ins), run_time=0.4)
        self.remove(logo, aneis, ins)
        mov, bc = self.bancada(1.0, 6.0, 0.0, nome="S2 prévia κ fraca", fraca=True, n_meio=4)
        bc.al.set_value(0.0)
        bc.atualiza()
        self.add(bc)
        st = 6.0 / 7.5
        pn = PainelT(-7.0, -2.0, 1.6, st=st)
        c1 = pn.curva(mov.f1, mov.tau, X1, w=3.0, chave=mov.chave, n=700)
        c2 = pn.curva(mov.f2, mov.tau, X2, w=3.0, chave=mov.chave, n=700)
        cu = pn.cursor(mov.tau)
        lg = legenda_x()
        esc = tx("1 u = 1,25 s", -2.9, -2.55, size=14, cor=DIM, ha="left", bold=False, minimo=17.0)
        nv = tx("NO PRÓXIMO VÍDEO", 3.5, 2.6, size=16, cor=TURQ)
        self.wm.set_opacity(0.45)
        self.add(c1, c2, cu)
        self.play(self.semret_op.animate.set_value(0.0), FadeIn(self.wm), bc.al.animate.set_value(1.0), *E(pn, lg, ritmo=0.35), run_time=1.0)
        self.pena(nv, *bc.rots, esc, ritmo=0.4)
        mov.solta(Integ(6.0, 0.0, kap=1.0, tmax=60.0, nome="S2 κ = 1,0 N/m, 6/0"))

        # Gatilho 2 (S2.3): a pergunta (nenhuma resposta)
        self.b()
        q1 = tx("PARA ONDE FOI O MOVIMENTO", 3.5, 0.9, size=24, cor=WH)
        q2 = tx("DO PRIMEIRO BLOCO?", 3.5, 0.3, size=24, cor=WH)
        self.pena(q1, ritmo=0.45)
        self.pena(q2, ritmo=0.45)
        self.ate_t(self.alvo / FPS - 0.6)
        self.marca("25_S2_previa")
