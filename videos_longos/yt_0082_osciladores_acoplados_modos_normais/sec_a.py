"""yt_0082 · PA = A1 bem-vindos, título e retomada · R1 como você viu no ensino médio (alvos 04–05)."""
from p82 import *  # noqa: F401,F403


class PA(C82):
    CANTO = False

    def corpo(self):
        self.a1()
        self.r1()

    # ═══════════════════ A1 · BEM-VINDOS, TÍTULO E RETOMADA (alvo 04) ═══════════════════
    def a1(self):
        self.an("A1")
        lg = self.logo(4.2).move_to(P3(0.0, 2.2))
        bv = pend_txt(ta("BEM-VINDOS AO PARALLAX LAB", 20, WH).move_to(P3(0.0, 1.0)))
        cb = caneta(bv, ritmo=0.3)
        self.play(FadeOut(self.wm), FadeIn(lg), cb, run_time=min(1.4, cb.tot))
        self._reg_pena(bv)
        self.remove(self.wm)

        # Gatilho 0 (A.1): título + NESTE VÍDEO
        self.b()
        ep = pend_txt(ta("FÍSICA II · EP. 10", 20, TURQ).move_to(P3(0.0, 1.55)))
        t1 = pend_txt(ta("DOIS OSCILADORES ACOPLADOS", 40, WH).move_to(P3(0.0, 0.70)))
        t2 = pend_txt(ta("E MODOS NORMAIS", 40, WH).move_to(P3(0.0, -0.05)))
        nv = pend_txt(ta("NESTE VÍDEO: DOIS RITMOS POR TRÁS DE QUALQUER BAGUNÇA", 18, GEO).move_to(P3(0.0, -1.00)))
        self.play(FadeOut(bv), FadeOut(lg), run_time=0.35)
        self.remove(bv, lg)
        self.wm.set_opacity(0.45)
        self.play(FadeIn(self.wm), caneta(ep, ritmo=0.35), caneta(t1, ritmo=0.32), caneta(t2, ritmo=0.32), run_time=1.4)
        self._reg_pena(ep); self._reg_pena(t1); self._reg_pena(t2)
        self.pena(nv, ritmo=0.35)
        self.wait(2.2)
        self.play(FadeOut(ep), FadeOut(t1), FadeOut(t2), FadeOut(nv), run_time=0.4)
        self.remove(ep, t1, t2, nv)

        # retomada: um bloco só (parede, mola, bloco em −5) em MHS de 6 cm, painel x(t) traçado por cursor
        mov, bc = self.bancada(1.0, 0.0, 0.0, nome="A1 um bloco")
        bc.s2.set_value(0.0)
        bc.al.set_value(0.0)
        bc.atualiza()
        self.add(bc)
        pn = PainelT(-7.0, -2.0, 1.6)
        self.add(self.h1)
        cb1 = caneta(pend_txt(self.h1), ritmo=0.18)
        self.play(cb1, bc.al.animate.set_value(1.0), *E(pn, ritmo=0.35), run_time=1.0)
        self.titulo(TITULOS["A1"], rt=0.6)
        self.pena(bc.lm1, bc.lk1, ritmo=0.4)
        rt = max(0.8, min(1.6, self.tb() - self.t - 0.2))
        self.play(*mov.leva(6.0, 0.0, rt=rt), run_time=rt)

        # Gatilho 1 (A.2): um bloco, uma mola, um ritmo (solta em MHS: κ = 0, o bloco 2 nem existe ainda)
        self.b()
        mov.solta(Integ(6.0, 0.0, kap=0.0, tmax=30.0, nome="A1 um bloco 6 cm"))
        c1 = pn.curva(mov.f1, mov.tau, X1, w=3.4, chave=mov.chave)
        cu = pn.cursor(mov.tau)
        self.add(c1, cu)
        self.esc(L(["@UM BLOCO, UMA MOLA, UM RITMO:", w_, "=", RQ(k_, "/", m_)], 1.0))

        # Gatilho 2 (A.3): entram a mola do meio, o bloco 2 e a parede direita; a bancada para no equilíbrio
        self.b()
        c1.clear_updaters()
        cu.clear_updaters()
        self.play(*mov.leva(0.0, 0.0, rt=0.9), FadeOut(cu), run_time=0.9)
        self.remove(cu)
        self.play(bc.s2.animate.set_value(1.0), run_time=1.0)
        self.pena(bc.lkap, bc.lm2, bc.lk2, ritmo=0.4)
        self.esc(L("DOIS BLOCOS PRESOS: OSCILADORES ACOPLADOS", 0.25))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("04_A1_retomada")
        self._fecha(antes=0.5)

    # ═══════════════════ R1 · COMO VOCÊ VIU NO ENSINO MÉDIO (alvo 05) ═══════════════════
    def r1(self):
        self.an("R1")
        sai_ = self.snap() + [m for m in (self.h1, self.h2) if m is not None and m in self.mobjects]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.h2 = None
        card = RoundedRectangle(corner_radius=0.15, width=9.2, height=4.1).set_stroke(GEO, 2.2).set_fill(CARD, 0.96).move_to(P3(0.0, 0.55))
        tit = tx("COMO VOCÊ VIU NO ENSINO MÉDIO", 0.0, 2.15, size=20, cor=GEO)
        self.play(DrawBorderThenFill(card), run_time=0.5)
        XT = -3.1
        ys = [1.3, 0.45, -0.4]
        t0 = self.tc()

        # Gatilho 0 (R.1): bloco numa mola (o bloquinho oscila de verdade, ω = 4 rad/s)
        self.b()
        self.pena(tit, ritmo=0.35)
        bq = Square(0.35).set_fill(BLOCO, 1).set_stroke(MAS, 2.0)
        mq = Mola(n=4, amp=0.07, w=1.6, e=0.03)
        pq = Rectangle(width=0.06, height=0.45).set_fill(STEEL, 1).set_stroke(width=0).move_to(P3(-4.48, ys[0]))
        bq.add_updater(lambda m: m.move_to(P3(-3.92 + 0.07 * math.cos(4 * (self.tc() - t0)), ys[0])))
        mq.add_updater(lambda m: m.desenha(-4.45, bq.get_left()[0], ys[0], cor=MOLA_T, w=1.6))
        bq.update(); mq.update()
        self.play(FadeIn(pq), Create(mq), DrawBorderThenFill(bq), run_time=0.5)
        self.esc(L(["@UM BLOCO NUMA MOLA:", T_, "=", r"2\pi", RQ(m_, "/", k_)], ys[0], x=XT))

        # Gatilho 1 (R.2): duas setas de tamanhos diferentes e um reloginho violeta (mesmo período)
        self.b()
        s_a = SetaF((-4.45, ys[1] + 0.12), (-3.95, ys[1] + 0.12), X1, w=2.6, ponta=0.12, larg=0.11)
        s_b = SetaF((-4.45, ys[1] - 0.12), (-4.2, ys[1] - 0.12), X1, w=2.6, ponta=0.12, larg=0.11)
        rel = Circle(radius=0.2).set_stroke(VEL, 2.0).move_to(P3(-3.6, ys[1]))
        pt = Line(P3(-3.6, ys[1]), P3(-3.6, ys[1] + 0.15), stroke_width=2.2, color=VEL)
        pt.add_updater(lambda m: m.put_start_and_end_on(P3(-3.6, ys[1]), P3(-3.6 + 0.15 * math.sin(4 * (self.tc() - t0)), ys[1] + 0.15 * math.cos(4 * (self.tc() - t0)))))
        pt.update()
        self.play(Create(s_a), Create(s_b), Create(rel), Create(pt), run_time=0.6)
        self.esc(L("O PERÍODO NÃO DEPENDE DA AMPLITUDE", ys[1], x=XT))

        # Gatilho 2 (R.3): dois blocos com um "?"
        self.b()
        d1 = Square(0.25).set_fill(BLOCO, 1).set_stroke(MAS, 1.8).move_to(P3(-4.25, ys[2]))
        d2 = Square(0.25).set_fill(BLOCO, 1).set_stroke(MAS, 1.8).move_to(P3(-3.85, ys[2]))
        lq = Line(P3(-4.125, ys[2]), P3(-3.975, ys[2]), stroke_width=1.6, color=MOLA_T)
        qm = tx("?", -3.5, ys[2], size=18, cor=TURQ)
        self.play(DrawBorderThenFill(d1), DrawBorderThenFill(d2), Create(lq), run_time=0.5)
        self.pena(qm, ritmo=0.4)
        self.esc(L("DOIS BLOCOS PRESOS UM NO OUTRO? NÃO APARECE", ys[2], x=XT))

        # Gatilho 3 (R.4): selo ENSINO SUPERIOR + pergunta
        self.b()
        ses = selo(0.0, -2.3, "ENSINO SUPERIOR", TURQ, size=16.5)
        self.play(*E(ses, ritmo=0.35), run_time=0.8)
        self.esc(tx("DOIS BLOCOS, TRÊS MOLAS: QUANTOS RITMOS?", 0.0, -2.95, size=22, cor=WH))
        self.ponte_log("R1 cartão ENSINO MÉDIO + selo ENSINO SUPERIOR")
        self.ate_t(self.alvo / FPS - 1.6)
        self.marca("05_R1_ensino_medio")
        self._fecha(antes=1.2)
        sai_ = self.snap()
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        # o cabeçalho do vídeo volta antes do B1-1 (mesmo estado do 1º quadro do PB1)
        self.h1 = self._canto(txt(TOPO, 12.6, color=DIM, op=0.85, bold=True), 4.12)
        self.add(self.h1)
        cb = caneta(pend_txt(self.h1), ritmo=0.18)
        self.play(cb, run_time=0.6)
        self.wait(1 / FPS)
