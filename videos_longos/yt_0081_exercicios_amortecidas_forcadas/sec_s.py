"""yt_0081 · PS = S1 a receita, de volta · S2 CTA em dois tempos e prévia dos osciladores acoplados (alvos 27–28)."""
from u81 import *  # noqa: F401,F403
from sec_a import receita_cartao, etiqueta, REC_Y_S1

TAGS = [["RATO", "Q = 10", "CUBO", "ATRITO SECO", "MÃO"],
        ["OITO CICLOS", "RATO", "TRÊS VEZES O ATRITO", "TRANCO CRÍTICO", "CUBO"],
        ["GOTINHA", "MÃO", "EMPURRÃO"],
        ["OITO CICLOS", "Q = 10", "QUEM PAGA A CONTA", "DIAPASÕES"]]
# palavra da fala em que cada etiqueta acende (None = distribuída ao longo da frase)
TAGS_FALA = [["o rato", "o fator de qualidade dez", "o cubo", "o atrito seco", "e a mão"],
             [None] * 5,
             ["a gotinha", "a mão e", "o empurrão"],
             ["o primeiro exercício", "o do fator de qualidade dez", "o motor", None]]


class PS(Base):
    ANTES = "EXERCÍCIO 12 · O DIAPASÃO: POR QUE O SEGUNDO SÓ CANTA SE FOR IGUALZINHO"

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # S1 · A RECEITA, DE VOLTA (alvo 27)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("S1")
        card, eq, lin = receita_cartao(s1=True)
        for _, _, l_ in lin:
            ja_escrita(l_)
        ja_escrita(eq)
        for c, n, l_ in lin:
            ja_escrita(n)
        self.titulo("A RECEITA, DE VOLTA", rt=0.6,
                    extra=(DrawBorderThenFill(card), *E(eq, ritmo=0.25), *[GrowFromCenter(c) for c, _, _ in lin],
                           *E(*[n for _, n, _ in lin], *[l_ for _, _, l_ in lin], ritmo=0.12)))
        df = Lm(r"«V|\Delta f»=«V|f_0»/Q", size=32)
        df._coluna = False
        df.move_to(P3(4.5, 2.3))
        mdf = moldura(3.0, 1.85, 6.0, 2.75, cor=TURQ)

        def tags(i):
            y = REC_Y_S1[i] - 0.6
            es = [etiqueta(s_, cor=TURQ, size=12.6) for s_ in TAGS[i]]
            x = -6.0
            for e in es:
                e.move_to(P3(x + e.w / 2, y))
                x += e.w
            t_fim = self.tb(self._ib) - 0.5 if self._ib < len(ANC[self._aid]["gatilhos"]) else self.alvo / FPS - 1.5
            n = len(es)
            for k, e in enumerate(es):
                fr = TAGS_FALA[i][k]
                tg = self.t_gat(fr) if fr else None
                if tg is None:
                    tg = self.t + (t_fim - self.t) * (k + 1) / (n + 1)
                if tg - self.t > 1 / FPS:
                    self.wait(tg - self.t)
                self.play(DrawBorderThenFill(e.r), caneta(pend_txt(e.t), ritmo=0.3), run_time=0.4)
                self._reg_pena(e.t)
        # Gatilhos 0–3 (S.1–S.4): as etiquetas dos exercícios acendem sob cada pergunta
        for i in range(4):
            self.b()
            tags(i)
        # Gatilho 4 (S.5): Δf = f₀/Q em moldura turquesa
        self.b()
        self.pena(pend_txt(df), ritmo=min(2.4, max(0.7, (self.alvo / FPS - 2.5 - self.t) / caneta(df.copy()).tot)))
        self.play(Create(mdf), run_time=0.5)
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("27_S1_receita_volta")
        self._fecha(antes=0.45)

        # ═══════════════════════════════════════════════════════════════════════
        # S2 · CTA (DOIS TEMPOS) E PRÉVIA (alvo 28)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("S2")
        sai_ = self.snap() + [m for m in (self.h1, self.h2, self.wm) if m in self.mobjects]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], *[a.some() for a in self.aps], run_time=0.45)
        self.remove(*sai_)
        for a in list(self.aps):
            a.tira()
        self.h2 = None
        CL = P3(0.0, 0.90)
        logo = self.logo(5.6).move_to(CL)
        aneis = VGroup(*[
            DashedVMobject(Circle(radius=r).move_to(CL), num_dashes=48).set_stroke(GEO, 2.5, opacity=op)
            for r, op in ((2.10, 0.85), (2.45, 0.60))
        ])
        ins = VGroup(txt("INSCREVA-SE PARA ACOMPANHAR", 36, WH), txt("OS PRÓXIMOS VÍDEOS", 36, WH)).arrange(DOWN, buff=0.14).move_to(P3(0.0, -2.55))
        self.play(FadeIn(logo, scale=0.96), *E(*aneis, ritmo=0.35), *[caneta(pend_txt(t_), ritmo=0.25) for t_ in ins], run_time=0.9)
        print(f"[cta] {self.lote} {self.t:.2f} CTA sozinho")
        base_an, t_an = aneis.copy(), self.tc()
        aneis.add_updater(lambda m: m.become(base_an.copy().rotate(0.3 * (self.tc() - t_an), about_point=CL)))
        # a prévia entra quando a voz apresenta os pêndulos ("E olha esses dois pêndulos")
        tp = self.t_gat("E olha esses dois pêndulos")
        if tp is not None and tp - self.t > 1 / FPS:
            self.wait(tp - self.t)
        aneis.clear_updaters()
        self.play(FadeOut(logo), FadeOut(aneis), FadeOut(ins), run_time=0.4)
        self.remove(logo, aneis, ins)
        lc = Laco(self, 60.0, taxa=1.0, repete=False)
        th = {"v": (0.0, 0.0)}

        def ths():
            return s2_th(lc._el()) if lc.t0 is not None else (S2_TH0, 0.0)
        ap = Ap(self, lambda: [o_pend(*ths())])
        q = tx("E SE DOIS OSCILADORES ESTIVEREM LIGADOS?", 0.0, 3.3, size=30, cor=WH)
        cardf = RoundedRectangle(corner_radius=0.12, width=10.0, height=1.0).set_stroke(TURQ, 2.0).set_fill(PANEL, 0.97).move_to(P3(0, -3.0))
        tcard = tx("VAMOS VER NO MÓDULO DE OSCILADORES ACOPLADOS", 0.0, -3.0, size=24, cor=WH)
        self.wm.set_opacity(0.45)
        self.play(FadeIn(self.wm), ap.ver(), run_time=0.7)
        # Gatilho 0 (S2.1): um começa balançando, o outro parado; a energia passa de um para o outro — a pergunta
        self.b()
        lc.liga()
        self.pena(pend_txt(q), ritmo=0.4)
        # Gatilho 1 (S2.2): o cartão
        self.b()
        self.play(DrawBorderThenFill(cardf), run_time=0.5)
        self.pena(pend_txt(tcard), ritmo=0.4)
        self.ate_t(self.alvo / FPS - 0.8)
        self.marca("28_S2_previa_acoplados")

