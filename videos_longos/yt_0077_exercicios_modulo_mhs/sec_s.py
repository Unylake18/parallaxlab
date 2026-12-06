r"""yt_0077 · PS = S1 a receita, de volta · S2 gancho e CTA (alvos 30, 31)."""
from k77x import *  # noqa: F401,F403
from sec_a import receita

TAGS = ["E3 · E4 · E6 · E7 · E10 · E11", "E4 · E5 · E8 · E9", "E1 · E2 · E4 · E8 · E9 · E12", "TODOS"]


class PS(Exe):
    ANTES = "EXERCÍCIO 12 · SUPERPOSIÇÃO"

    def corpo(self):
        # ── S1 ───────────────────────────────────────────────────────────────────────────────────────────
        self.an("S1")
        card, lins = receita()
        self.troca("A RECEITA, DE VOLTA", extra=[FadeIn(m) for m in (card, *[x for ln in lins for x in ln])], rt=0.8)
        for i, tg in enumerate(TAGS):
            self.b()
            self.play(cr(T(6.3, 1.75 - 1.15 * i + 0.2, tg, TURQ, 14, "right", minimo=17), 0.6), run_time=1.8)
        self.marca("30_S1_receita_de_volta")
        # ── S2 ───────────────────────────────────────────────────────────────────────────────────────────
        self._fecha(antes=0.6)
        c = Cic(self, 2.4, on=False)
        t0 = [0.0]
        xa = lambda: -1.6 + 1.3 * math.cos(c.fase())

        def am():
            s = max(0.0, self.tc() - t0[0])
            return 1.3 * math.exp(-0.32 * s) if s < 12 else 0.0

        xo = lambda: -1.6 + (am() if c.on else 1.3) * math.cos(c.fase())
        esc = ValueTracker(1.0)

        def banc(y, xb, oleo):
            o = [bl(-4.99, y + 0.5, 0.16, 1.0, 0.8), bl(-1.6, y - 0.04, 6.8, 0.08, 0.8), hel([-4.9, y + 0.28], [xb - 0.28, y + 0.28], 0.11), bl(xb, y + 0.28, 0.56, 0.56, 0.5, mat="placa")]
            if oleo:
                xp = xb + 2.85                                        # pistão preso à haste do bloco
                o += [bl(2.55, y + 0.28, 3.0, 0.5, 0.5, mat="oleo"), {"t": "barra", "a": [r4(xb + 0.28), y + 0.28, 0], "b": [r4(xp), y + 0.28, 0], "r": 0.03}, bl(xp, y + 0.28, 0.06, 0.44, 0.44, mat="aco")]
            return o
        a1 = Ap(self, lambda: banc(1.4, xa(), False))
        a2 = Ap(self, lambda: banc(-1.0, xo(), True))
        bd = [segue_f(Bd(0, 0, 0.58, 0.58), f) for f in (lambda: (xa(), 1.68), lambda: (xo(), -0.72))]
        mk = VGroup(*[seg((-1.6 + s * 1.3, y + 0.75), (-1.6 + s * 1.3, y + 0.9), X, 2.2) for y in (1.4, -1.0) for s in (-1, 1)])
        ol = T(2.6, -0.15, "ÓLEO", GEO, 11, "center")
        sai = [*self.snap(), self.h1, self.h2]
        self.play(*[FadeOut(m) for m in sai], a1.ver(), a2.ver(), *[FadeIn(m) for m in (*bd, ol)], run_time=0.6)
        self.remove(*sai)
        self.h2 = None
        self.an("S2")
        self.registra("S2", lambda: (xa() + 1.6, xo() + 1.6))
        self.gat("a de cima balança")
        c.segue(0.0)
        t0[0] = self.tc()
        l1 = T(4.2, 1.68, "NO AR: SEMPRE IGUAL", DIM, 13)
        self.play(cr(l1, 0.5), run_time=1.0)
        self.gat("vai perdendo fôlego")
        l2 = T(4.2, -0.72, "VAI PARANDO", DIM, 13)
        self.play(cr(l2, 0.5), run_time=0.8)
        self.b()
        q = T(0, 3.6, "E QUANDO A ENERGIA VAZA?", WH, 32, "center")
        self.pena(pend_txt(q), ritmo=0.6)
        self.b()
        cx = caixa(-3.4, -3.3, 3.4, -2.3, TURQ, 1.6)
        p1, p2 = T(0, -2.55, "PRÓXIMO VÍDEO", TURQ, 13, "center"), T(0, -2.95, "OSCILAÇÕES AMORTECIDAS", WH, 19, "center")
        self.play(FadeIn(cx), run_time=0.3)
        self.pena(pend_txt(p1), pend_txt(p2), ritmo=0.45)
        self.marca("31_S2_gancho_amortecido")
        # CTA sozinho, depois a prévia das duas bancadas
        self.gat("se esse vídeo te ajudou")
        CL = P3(0, 0.9)
        logo = self.logo(5.6).move_to(CL)
        aneis = VGroup(*[DashedVMobject(Circle(radius=r).move_to(CL), num_dashes=48).set_stroke(GEO, 2.6, opacity=o) for r, o in ((2.1, 0.85), (2.45, 0.6))])
        ins = VGroup(txt("INSCREVA-SE E ATIVE O SININHO", 40, WH), txt("PARA ACOMPANHAR OS PRÓXIMOS VÍDEOS", 30, WH)).arrange(DOWN, buff=0.16).move_to(P3(0, -2.6))
        sai = [*self.snap(), self.wm]
        for m in sai:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai], a1.some(), a2.some(), run_time=0.4)
        self.remove(*sai)
        self.play(FadeIn(logo, scale=0.96), FadeIn(aneis), FadeIn(ins, shift=0.1 * UP), run_time=0.5)
        print(f"[cta] {self.lote} {self.t:.2f} (sozinho)")
        self.ate_t(self.alvo / FPS - 3.6)
        t0[0] = self.tc() + 0.6
        self.wm.set_opacity(0.45)
        Z = 0.6                                                           # prévia pequena

        def peq(o):
            return {k: (r4(v * Z) if k in ("x", "y", "w", "h", "r", "d") else [r4(q * Z) for q in v] if k in ("a", "b") else v) for k, v in o.items()}
        p1_ = Ap(self, lambda: [peq(o) for o in banc(1.4, xa(), False)])
        p2_ = Ap(self, lambda: [peq(o) for o in banc(-1.0, xo(), True)])
        b2 = [segue_f(Bd(0, 0, 0.58 * Z, 0.58 * Z), f) for f in (lambda: (xa() * Z, 1.68 * Z), lambda: (xo() * Z, -0.72 * Z))]
        c.segue(0.0)
        self.play(FadeOut(logo), FadeOut(aneis), FadeOut(ins), FadeIn(self.wm), p1_.ver(), p2_.ver(), *[FadeIn(m) for m in b2], run_time=0.6)
        self.remove(logo, aneis, ins)
        self._fecha()
