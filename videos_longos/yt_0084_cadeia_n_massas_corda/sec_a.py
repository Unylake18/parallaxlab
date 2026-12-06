"""yt_0084 · PA = A1 bem-vindos, título e retomada (bancada do T1, modos (1, 1) e (1, −1)) · R1 como você viu no ensino
médio (alvos 03–05)."""
from p84 import *  # noqa: F401,F403
from p84 import _nglifos  # noqa: F401


class PA(C84):
    CANTO = False

    def corpo(self):
        self.a1()
        self.r1()

    # ═══════════════════ A1 · BEM-VINDOS, TÍTULO E RETOMADA (alvos 03–04) ═══════════════════
    def a1(self):
        self.an("A1")
        lg = self.logo(4.2).move_to(P3(0.0, 1.6))
        bv = pend_txt(ta("BEM-VINDOS AO PARALLAX LAB", 20, WH).move_to(P3(0.0, 0.4)))
        cb = caneta(bv, ritmo=0.3)
        self.play(FadeOut(self.wm), FadeIn(lg), cb, run_time=min(1.4, cb.tot))
        self._reg_pena(bv)
        self.remove(self.wm)

        # Gatilho 0 (A.1): título + NESTE VÍDEO (some em ~3 s; o cabeçalho encolhe para o canto)
        self.b()
        lg2 = self.logo(5.2)
        lg2.move_to(P3(0.0, 1.3 + lg2.height / 2))
        ep = pend_txt(ta("FÍSICA II · EP. 12", 20, TURQ).move_to(P3(0.0, 0.55)))
        t1 = pend_txt(ta("CADEIA DE N MASSAS E A CORDA", 38, WH).move_to(P3(0.0, -0.15)))
        nv = pend_txt(ta("NESTE VÍDEO: DE DUAS CONTAS A UMA CORDA", 20, GEO).move_to(P3(0.0, -0.85)))
        self.play(FadeOut(bv), Transform(lg, lg2), run_time=0.5)
        self.remove(bv)
        self.play(caneta(ep, ritmo=0.35), caneta(t1, ritmo=0.3), run_time=1.3)
        self._reg_pena(ep); self._reg_pena(t1)
        self.pena(nv, ritmo=0.35)
        self.ate_t(self.t + 2.6)
        self.marca("03_A1_titulo")
        self.play(FadeOut(lg), FadeOut(ep), FadeOut(t1), FadeOut(nv), run_time=0.45)
        self.remove(lg, ep, t1, nv)
        self.wm.set_opacity(0.45)
        self.add(self.h1)
        self.play(FadeIn(self.wm), caneta(pend_txt(self.h1), ritmo=0.18), run_time=0.8)
        def bancada_modo(piso, sgn, w, nome):
            mov = Mov(self, 0.0, 0.0)
            bc = Banc(self, piso, mov.d1, mov.d2, rot=True, num=False, nome=nome, meio="fraca", kw=1.7)
            bc.al.set_value(0.0)
            bc.atualiza()
            self.add(bc)
            setas = VGroup()
            for qual, cor, sg in ((1, X1, 1), (2, X2, sgn)):
                s_ = SetaViva((lambda q_, s__: (lambda: (((bc.xb1() if q_ == 1 else bc.xb2()) - 0.25 * s__, piso + 1.15),
                                                      ((bc.xb1() if q_ == 1 else bc.xb2()) + 0.25 * s__, piso + 1.15))))(qual, sg),
                              cor, w=3.0, ponta=0.2, larg=0.17)
                setas.add(s_)
            return mov, bc, setas

        # a bancada em fase entra junto com o cabeçalho e já balança (a tela não fica vazia depois do título)
        mf, bF, sF = bancada_modo(1.0, 1, W1T, "A1 modo em fase (1, 1)")
        mf.solta(ExatoT1(6.0, 0.0, "A1 modo em fase 6 cm, ω = 4,0"))
        self.titulo(TITULOS["A1"], rt=0.6, extra=(bF.al.animate(run_time=0.8).set_value(1.0),))
        self.pena(*bF.rots, ritmo=0.35)
        tF = tx("MESMO LADO: A MOLA DO MEIO NEM TRABALHA", 3.6, 1.75, size=19, cor=WH, minimo=17.0)
        tF._coluna = False
        self.pena(tF, ritmo=0.5)

        # Gatilho 1 (A.2): em fase, ω₁ = 4,0 rad/s
        self.b()
        self.play(*[Create(s_) for s_ in sF], run_time=0.5)
        lF = linha([(r"\omega_1", VEL), (r"=4{,}0" + RADS, VEL), ("@  EM FASE", GEO)], tsize=T_COL)
        poe_em(lF, -3.5, 0.15, "center")
        lF._coluna = False
        self.esc(lF)
        self.degrau("A.2", "modo em fase: ω₁ = 4,0 rad/s")
        # Gatilho 2 (A.3): em oposição, ω₂ = 8,0 rad/s
        self.b()
        mo, bO, sO = bancada_modo(-2.3, -1, W2T, "A1 modo em oposição (1, −1)")
        self.play(bO.al.animate.set_value(1.0), run_time=0.7)
        mo.solta(ExatoT1(0.0, 6.0, "A1 modo em oposição 6 cm, ω = 8,0"))
        self.pena(*bO.rots, ritmo=0.35)
        tO = tx("SENTIDOS OPOSTOS: A MOLA DO MEIO ESTICA", 3.6, -1.55, size=19, cor=WH, minimo=17.0)
        tO._coluna = False
        self.pena(tO, ritmo=0.5)
        self.play(*[Create(s_) for s_ in sO], run_time=0.5)
        lO = linha([(r"\omega_2", VEL), (r"=8{,}0" + RADS, VEL), ("@  EM OPOSIÇÃO", GEO)], tsize=T_COL)
        poe_em(lO, -3.5, -3.15, "center")
        lO._coluna = False
        self.esc(lO)
        self.degrau("A.3", "modo em oposição: ω₂ = 8,0 rad/s")
        # Gatilho 3 (A.4)
        self.b()
        fr = tx("DOIS GRAUS DE LIBERDADE, DOIS MODOS", 3.6, -0.3, size=22, cor=WH)
        fr._coluna = False
        self.esc(fr, reserva=3.0)
        self.degrau("A.4", "dois graus de liberdade, dois modos")
        self.ate_t(self.alvo / FPS - 2.6)
        self.marca("04_A1_retomada")
        # os rótulos ω₁ = 4,0 e ω₂ = 8,0 ficam guardados pequenos no canto inferior esquerdo (até o ✓ do B1-3.6)
        gd = guardados()
        ps = gd._pares
        g1 = VGroup(*[gd[0][i] for i in ii(ps, 0, 24) + ii(ps, 1, 24)])
        g2 = VGroup(*[gd[0][i] for i in ii(ps, 3, 24) + ii(ps, 4, 24)])
        sai_ = [m for m in self.snap()]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(TransformFromCopy(lF[0], g1), TransformFromCopy(lO[0], g2), *[FadeOut(m) for m in sai_], run_time=1.0)
        self.remove(*sai_, g1, g2)
        ja_escrita(gd)
        self.add(gd)
        self.persiste(gd)
        self.gd = gd
        self._fecha(antes=0.0)

    # ═══════════════════ R1 · COMO VOCÊ VIU NO ENSINO MÉDIO (alvo 05) ═══════════════════
    def r1(self):
        self.an("R1")
        card = RoundedRectangle(corner_radius=0.15, width=8.8, height=4.4).set_stroke(GEO, 1.8).set_fill(CARD, 0.96).move_to(P3(0.0, 0.4))
        sm = selo(-3.0, 2.6, "ENSINO MÉDIO", GEO, size=15.5)
        card.set_z_index(-1)
        tt = tx("COMO VOCÊ VIU NO ENSINO MÉDIO", 0.0, 2.0, size=22, cor=WH)
        tt._coluna = False
        tt.set_z_index(1)
        sai_h2 = [FadeOut(self.h2)] if self.h2 is not None else []
        # cartão e selo nascem JUNTO com o primeiro texto (nenhuma moldura vazia)
        self.pena(sm[1], tt, ritmo=0.3, extra=(DrawBorderThenFill(card), Create(sm[0]), *sai_h2))
        if self.h2 is not None:
            self.remove(self.h2)
            self.h2 = None
        XT = -2.8
        # Gatilho 0 (R.1): três senos com 1, 2, 3 barrigas e f_n = n v/2L
        self.b()
        ic1 = VGroup(seg((-3.95, 1.1), (-3.05, 1.1), DIM, 1.2), *[onda_icone(-3.95, -3.05, 1.1, n, amp=0.12, w=2.0) for n in (1, 2, 3)])
        self.play(*E(ic1, ritmo=0.3), run_time=0.8)
        l1 = linha([("f_n", VEL), "=", r"n\,", ("v", VEL), r"/\,2", L_, ("@   (n = 1, 2, 3, …)", GEO)])
        poe_em(l1, XT, 0.95, "left")
        l1._coluna = False
        self.esc(l1)
        self.degrau("R.1", "f_n = n v/2L (n = 1, 2, 3, …)")
        # Gatilho 1 (R.2): fio com F_T e v = √(F_T/μ) DADA PRONTA
        self.b()
        ic2 = VGroup(seg((-3.9, 0.0), (-3.1, 0.0), STEEL, 2.6))
        rF = rot([FT_], -3.5, 0.22, size=22)
        rF._coluna = False
        self.play(*E(ic2, ritmo=0.3), run_time=0.4)
        self.pena(rF, ritmo=0.35)
        l2 = linha([("v", VEL), "=", RZ([FT_, "/", mu_]), ("@   DADA PRONTA", GEO)])
        poe_em(l2, XT, -0.05, "left")
        l2._coluna = False
        self.esc(l2)
        self.degrau("R.2", "v = √(F_T/μ) dada pronta")
        # Gatilho 2 (R.3): violão e ONDA ESTACIONÁRIA: NÓS NAS PONTAS
        self.b()
        vb, cv = violao_traco(-3.55, -1.15, s=0.26, cor=WH, w=1.8)
        self.play(*[Create(e) for e in vb], Create(cv), run_time=0.8)
        l3 = tx("ONDA ESTACIONÁRIA: NÓS NAS PONTAS", XT, -1.05, size=24, cor=X, ha="left")
        l3._coluna = False
        self.esc(l3)
        self.degrau("R.3", "onda estacionária: nós nas pontas")
        # Gatilho 3 (R.4): selo ENSINO SUPERIOR e a pergunta
        self.b()
        ses = selo(0.0, -2.3, "ENSINO SUPERIOR", TURQ, size=15.5)
        q = linha(["@DE ONDE VEM O ", ("n", WH), "@? E A RAIZ?"], tsize=24 * 0.84)
        poe_em(q, 0.0, -3.05, "center")
        q._coluna = False
        self.pena(ses[1], ritmo=0.3, extra=(Create(ses[0]),))            # o selo nasce junto com o texto
        self.esc(q, reserva=3.2)
        self.ponte_log("R1 cartão ENSINO MÉDIO + selo ENSINO SUPERIOR")
        self.degrau("R.4", "ENSINO SUPERIOR: de onde vem o n? e a raiz?")
        self.ate_t(self.alvo / FPS - 2.4)
        self.marca("05_R1_ensino_medio")
        # o cartão encolhe para o slot do canto inferior direito e some antes do B1-1
        tudo = [m for m in self.snap() if m is not self.gd]
        for m in tudo:
            for x in m.get_family():
                x.clear_updaters()
        grupo = Group(*tudo)
        alvo_box = RoundedRectangle(corner_radius=0.08, width=1.95, height=1.28).move_to(P3(5.3 + 0.975, -2.3 - 0.64))
        self.play(grupo.animate.scale(alvo_box.width / card.width).move_to(alvo_box.get_center()), run_time=0.9)
        self.play(FadeOut(grupo), run_time=0.4)
        self.remove(*tudo)
        self._fecha(antes=0.0)
        self.wait(1 / FPS)
