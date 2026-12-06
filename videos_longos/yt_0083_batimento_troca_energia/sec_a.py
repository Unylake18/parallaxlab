"""yt_0083 · PA = A1 bem-vindos, título e retomada dos modos · R1 como você viu no ensino médio (alvos 03–04)."""
from p83 import *  # noqa: F401,F403


class PA(C83):
    CANTO = False

    def corpo(self):
        self.a1()
        self.r1()

    # ═══════════════════ A1 · BEM-VINDOS, TÍTULO E RETOMADA (alvo 03) ═══════════════════
    def a1(self):
        self.an("A1")
        lg = self.logo(4.2).move_to(P3(0.0, 1.6))
        bv = pend_txt(ta("BEM-VINDOS AO PARALLAX LAB", 20, WH).move_to(P3(0.0, 0.4)))
        cb = caneta(bv, ritmo=0.3)
        self.play(FadeOut(self.wm), FadeIn(lg), cb, run_time=min(1.4, cb.tot))
        self._reg_pena(bv)
        self.remove(self.wm)

        # Gatilho 0 (A.1): título + NESTE VÍDEO; o cabeçalho de duas linhas nasce no canto
        self.b()
        ep = pend_txt(ta("FÍSICA II · EP. 11", 18, TURQ).move_to(P3(0.0, 2.6)))
        t1 = pend_txt(ta("BATIMENTO COMO TROCA DE ENERGIA", 34, WH).move_to(P3(0.0, 1.95)))
        nv = pend_txt(ta("NESTE VÍDEO: DOIS JEITOS DE VER A MESMA TROCA", 20, DIM).move_to(P3(0.0, -3.0)))
        self.play(FadeOut(bv), FadeOut(lg), run_time=0.35)
        self.remove(bv, lg)
        self.wm.set_opacity(0.45)
        self.play(FadeIn(self.wm), caneta(ep, ritmo=0.35), caneta(t1, ritmo=0.32), run_time=1.4)
        self._reg_pena(ep); self._reg_pena(t1)
        self.pena(nv, ritmo=0.35)
        self.add(self.h1)
        self.play(caneta(pend_txt(self.h1), ritmo=0.18), run_time=0.8)
        self.titulo(TITULOS["A1"], rt=0.6)

        # as duas bancadas (0,8×, 5,6 u cada) entram junto com "lembra dos dois jeitos especiais": já balançando
        mf = Mov(self, 6.0, 6.0)
        mo = Mov(self, 6.0, -6.0)
        bF = Banc(self, -0.4, mf.d1, mf.d2, ox=-1.75, s=0.8, rot=True, num=False, nome="A1 em fase")
        bO = Banc(self, -0.4, mo.d1, mo.d2, ox=7.35, s=0.8, rot=True, num=False, nome="A1 em oposição")
        for bb in (bF, bO):
            bb.al.set_value(0.0)
            bb.atualiza()
            self.add(bb)
        eF = tx("OS DOIS JUNTOS: EM FASE", -4.6, -1.05, size=22, cor=WH)
        eO = tx("UM CONTRA O OUTRO: OPOSIÇÃO", 4.6, -1.05, size=22, cor=WH)
        fF = linha([w1_, "=", RQ(k_, "/", m_), "=", (r"4{,}00" + RADS, WH)], size=36)
        fO = linha([w2_, "=", RQ("(", k_, "+", "2", K_, ")/", m_), "=", (r"4{,}47" + RADS, WH)], size=36)
        poe_em(fF, -4.6, -1.95, "center")
        poe_em(fO, 4.6, -1.95, "center")
        for t_ in (eF, eO, fF, fO):
            t_._coluna = False
        self.ate_t(self.tb(1) - 6.5)
        self.play(bF.al.animate.set_value(1.0), bO.al.animate.set_value(1.0), run_time=1.0)
        mf.solta(Modo(6.0, W1, 1, "A1 modo em fase 6 cm"))
        mo.solta(Modo(6.0, W2, -1, "A1 modo em oposição 6 cm"))
        for t_ in bF.rots:
            self._reg_pena(t_)
        self.pena(*bF.rots, *bO.rots, ritmo=0.5)

        # Gatilho 1 (A.2): em fase: ω₁ = √(k/m)
        self.b()
        self.escs(eF, fF, reserva=0.5)
        self.degrau("A.2", "em fase: ω₁ = √(k/m) = 4,00 rad/s")

        # Gatilho 2 (A.3): em oposição: ω₂ = √((k + 2κ)/m)
        self.b()
        self.escs(eO, fO, reserva=1.0)
        self.degrau("A.3", "em oposição: ω₂ = √((k + 2κ)/m) = 4,47 rad/s")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("03_A1_titulo_modos")
        self._fecha(antes=0.5)

    # ═══════════════════ R1 · COMO VOCÊ VIU NO ENSINO MÉDIO (alvo 04) ═══════════════════
    def r1(self):
        self.an("R1")
        sai_ = self.snap()
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.titulo(TITULOS["R1"], rt=0.6, extra=[FadeOut(m) for m in sai_])
        self.remove(*sai_)
        card = RoundedRectangle(corner_radius=0.15, width=9.0, height=4.5).set_stroke(GEO, 2.2).set_fill(CARD, 0.96).move_to(P3(0.0, 0.25))
        emc = tx("ENSINO MÉDIO", -4.2, 2.1, size=17, cor=GEO, ha="left", minimo=17.0)
        emc._coluna = False
        XT = -2.4
        t0 = self.tc()
        dps = VGroup(diapasao(-3.9, 0.75, h=0.95), diapasao(-3.35, 0.75, h=0.95))
        self.play(DrawBorderThenFill(card), *E(dps, ritmo=0.9), run_time=2.4)
        self.pena(emc, ritmo=1.8)

        # Gatilho 0 (R.1): a 1ª linha, ao lado dos diapasões (grandes, 0,95 u)
        self.b()
        self.escs(L("DOIS SONS DE FREQUÊNCIAS PRÓXIMAS", 1.1, x=XT, tsize=22.0), rmax=5.0)
        # Gatilho 1 (R.2): o volume sobe e desce (curva do batimento, 0,9 u)
        self.b()
        tt = np.linspace(0, 1, 300)
        ic = pc(-3.95 + 0.9 * tt, -0.3 + 0.3 * np.cos(2 * np.pi * tt) * np.cos(40 * tt), X, w=2.8)
        self.play(Create(ic), run_time=1.6)
        self.escs(L("O VOLUME SOBE E DESCE: BATIMENTO", 0.1, x=XT, tsize=22.0), rmax=5.0)
        # Gatilho 2 (R.3): f_bat = f₂ − f₁
        self.b()
        fb = L([("f_{bat}", VEL), "=", ("f_2", VEL), "-", ("f_1", VEL)], -1.02, x=XT, size=44)
        self.escs(fb, rmax=7.0)
        # Gatilho 3 (R.4): selo ENSINO SUPERIOR (20 px)
        self.b()
        ses = selo(0.0, -2.75, "ENSINO SUPERIOR: QUEM BATE AQUI? E PARA ONDE VAI A ENERGIA?", TURQ, size=20.0, h=0.62)
        self.play(Create(ses[0]), run_time=0.5)
        self.esc(ses[1])
        self.ponte_log("R1 cartão ENSINO MÉDIO + selo ENSINO SUPERIOR")
        self.ate_t(self.alvo / FPS - 1.6)
        self.marca("04_R1_ensino_medio")
        self._fecha(antes=0.6)
        sai_ = self.snap()
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.wait(1 / FPS)
