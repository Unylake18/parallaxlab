"""yt_0076 · PA = A1 bem-vindos, título e retomada · R1 como você viu no ensino médio (alvos 03, 04)."""
from k76 import *  # noqa: F401,F403
from k76 import _base_y  # noqa: F401


class PA(Base):
    CANTO = False

    def corpo(self):
        # ── A1 ───────────────────────────────────────────────────────────────────────────────────────────
        self.an("A1")
        lg = self.logo(4.4)
        lg.move_to(P3(0, 2.3 + lg.height / 2))
        bv = pend_txt(ta("BEM-VINDOS AO PARALLAX LAB", 20, WH).move_to(P3(0, 1.55)))
        cb = caneta(bv, ritmo=0.35)
        self.play(FadeOut(self.wm), FadeIn(lg), cb, run_time=cb.tot)
        self._reg_pena(bv)
        self.remove(self.wm)
        self.b()
        ep = pend_txt(ta("FÍSICA II · EP. 04", 18, TURQ).move_to(P3(0, 1.55)))
        tt = pend_txt(ta("PEQUENAS OSCILAÇÕES EM TORNO DE UM MÍNIMO", 36, WH).move_to(P3(0, 0.8)))
        nv = pend_txt(ta("NESTE VÍDEO: TODO VALE, DE PERTO, É UMA PARÁBOLA", 20, DIM).move_to(P3(0, 0.05)))
        self.play(FadeOut(bv), run_time=0.3)
        self.remove(bv)
        self.pena(ep, tt, ritmo=0.45)
        self.pena(nv, ritmo=0.45)
        self.b()
        ic = Ap(self, lambda: [{"t": "mola2d", "x0": -6.6, "x1": -5.3, "y": -1.6, "s": 0.6, "ext": 0.9},
                               {"t": "pendulo", "x": -2.5, "y": -0.8, "L": 1.4, "th": 20, "r": 0.16, "mat": "bola", "sup": True, "fio": 0.015},
                               {"t": "torcao", "x": 1.2, "y": -2.6, "R": 0.6, "Lf": 1.5, "th": 25, "s": 1},
                               {"t": "tuboU", "x0": 4.6, "x1": 5.6, "yb": -2.4, "top": -0.8, "yl": -1.15, "yr": -1.45, "raio": 0.14}])
        self.play(ic.ver(), run_time=0.8)
        f = linha([(r"\omega^2", VEL), ("=", WH), ("@RESTAURAÇÃO / INÉRCIA", WH)], size=33.6, tsize=19.0)
        poe_em(f, 0, -3.25, "center")
        f._coluna = False
        self.gat("e a frequência sempre saiu")
        self.pena(f, ritmo=0.8)
        self.wait(0.6)
        self.marca("03_A1_bem_vindos")
        self._fecha(antes=0.7)
        # ── R1 ───────────────────────────────────────────────────────────────────────────────────────────
        card = RoundedRectangle(corner_radius=0.15, width=9.0, height=3.35).set_stroke(GEO, 2.2).set_fill(CARD, 1).move_to(P3(0, 0.425))
        sem = selo(-3.2, 2.1, "ENSINO MÉDIO", GEO)
        self.wm.set_opacity(0.45)
        self.play(*[FadeOut(m) for m in (lg, ep, tt, nv, f)], ic.some(), *E(self.h1, ritmo=0.15), FadeIn(self.wm), DrawBorderThenFill(card), *E(sem), run_time=0.7)
        self.remove(lg, ep, tt, nv, f)
        ic.tira()
        self.an("R1")
        self.titulo("COMO VOCÊ VIU NO ENSINO MÉDIO", rt=0.3)
        self.b()
        xs = np.linspace(-4.1, -3.1, 50)
        g1 = VGroup(pc(xs, 1.25 + 0.9 * (xs + 3.6) ** 2, GEO, 2.8), bolinha(-3.6, 1.37, 0.12))
        r1 = pend_txt(ta("BOLA NO FUNDO DO VALE: EQUILÍBRIO ESTÁVEL", 21, WH))
        r1.move_to(P3(0, 1.35)).align_to(P3(-2.8, 0), LEFT)
        self.play(*E(g1), caneta(r1, ritmo=0.5), run_time=caneta(r1.copy(), ritmo=0.5).tot)
        self._reg_pena(r1)
        self.b()
        g2 = VGroup(pc(xs, 0.65 - 0.9 * (xs + 3.6) ** 2, GEO, 2.8), bolinha(-3.6, 0.77, 0.12))
        r2 = pend_txt(ta("BOLA NO TOPO DO MORRO: INSTÁVEL", 21, WH))
        r2.move_to(P3(0, 0.55)).align_to(P3(-2.8, 0), LEFT)
        self.play(*E(g2), caneta(r2, ritmo=0.6), run_time=caneta(r2.copy(), ritmo=0.6).tot)
        self._reg_pena(r2)
        self.b()
        g3 = VGroup(mola(-4.2, -3.6, -0.45, n=5, amp=0.1), Square(side_length=0.4).set_stroke(MAS, 2.2).set_fill(BLOCO, 1).move_to(P3(-3.4, -0.45)))
        r3 = linha([("@MHS:", WH), ("F", FC), ("=-", WH), ("k", KM), ("x", X), ("@(MOLA)", WH)], size=36, tsize=19.6)
        poe_em(r3, -2.8, -0.6)
        self.play(*E(g3), run_time=0.6)
        self.pena(r3)
        self.b()
        ses = selo(2.6, -1.25, "ENSINO SUPERIOR", TURQ)
        dq = pend_txt(ta("POR QUE TODO VALE VIRA MOLA? E QUEM É O k?", 22, TURQ).move_to(P3(0, -2.15)))
        self.play(*E(ses), run_time=0.5)
        self.pena(dq, ritmo=0.5)
        self.wait(1.0)
        self.marca("04_R1_ensino_medio")
        self.ate_t(self.alvo / FPS - 2.0)
        cg = VGroup(card, sem, g1, r1, g2, r2, g3, r3, ses)
        self.play(FadeOut(dq, rate_func=lambda a: min(1.0, 2.5 * a)), cg.animate.scale(0.89).move_to(P3(3.3, 0.8)), run_time=1.0)      # vai para a direita sem passar de x = 7,4 nem cair abaixo de 18 px
        self.encerra()
