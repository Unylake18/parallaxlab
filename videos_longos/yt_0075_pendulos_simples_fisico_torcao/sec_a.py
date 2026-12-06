"""yt_0075 · PA = A1 bem-vindos, título e retomada · R1 como você viu no ensino médio (alvos 03, 04)."""
from k75 import *  # noqa: F401,F403
from k75 import _base_y  # noqa: F401
from sec_h import fim_ph

RAIZ_LG = RZ([("L", GEO), ("/", WH), ("g", ACC)])


class PA(Base):
    CANTO = False

    def corpo(self):
        # ── A1 · bem-vindos ──────────────────────────────────────────────────────────────────────────────
        pend_h, objs_h = fim_ph(self)
        self.add(*objs_h)
        self.an("A1")
        lg = self.logo(4.4)
        lg.move_to(P3(0, 2.3 + lg.height / 2))
        bv = ta("BEM-VINDOS AO PARALLAX LAB", 20, WH).move_to(P3(0, 1.55))
        bv._caneta, bv._esc = True, False
        # troca cruzada: o gancho sai enquanto o logo entra (palco nunca vazio, v2 §1)
        cbv = caneta(bv, ritmo=0.35, atraso=0.3)
        self.play(FadeOut(self.wm), *[FadeOut(m) for m in objs_h], *[p_.al.animate.set_value(0.0) for p_ in pend_h], FadeIn(lg), cbv, run_time=cbv.tot)
        self._reg_pena(bv)
        self.remove(self.wm, *objs_h)
        self.tira(*[p_.f3d for p_ in pend_h])
        self.gb("hoje é dia de pêndulo")
        ep = ta("FÍSICA II · EP. 03", 18, TURQ).move_to(P3(0, 1.55))
        tt = ta("PÊNDULOS: SIMPLES, FÍSICO E DE TORÇÃO", 40, WH).move_to(P3(0, 0.8))
        nv = ta("NESTE VÍDEO: QUEM FAZ O PAPEL DA MOLA", 20, DIM).move_to(P3(0, 0.05))
        for m in (ep, tt, nv):
            m._caneta, m._esc = True, False
        self.play(FadeOut(bv), run_time=0.3)
        self.remove(bv)
        self.pena(ep, tt, ritmo=0.45)
        self.pena(nv, ritmo=0.5)
        # retomada: a bancada massa–mola pequena (Three.js) e a = −ω² x
        d = ValueTracker(0.0)
        al = ValueTracker(0.0)
        fm = lambda: [o_alfa({"t": "mola2d", "x0": -4.6, "x1": -2.45, "y": -2.25, "s": 0.7, "ext": 1.7, "d": r4(d.get_value())}, al.get_value())]
        self.ap(fm)
        caixa = always_redraw(lambda: RoundedRectangle(corner_radius=0.04, width=0.7, height=0.7).set_stroke(MAS, 2.0, al.get_value()).move_to(P3(-2.1 + d.get_value(), -2.25)))
        lm = always_redraw(lambda: Fm([("m", MAS)], size=26.4, caneta=False).move_to(P3(-2.1 + d.get_value(), -2.25)).set_opacity(al.get_value()))
        lk = Fm([("k", KM)], size=28.8, caneta=False).move_to(P3(-3.52, -1.6))
        self.gb("uma força que puxa de volta na proporção do afastamento")
        self.add(caixa, lm)
        self.play(al.animate.set_value(1.0), FadeIn(lk), run_time=0.7)
        t0 = self.tc()
        d.add_updater(lambda m: m.set_value(0.35 * math.sin(2 * math.pi * (self.tc() - t0) / 1.6)))
        self.add(d)
        fa = poe_em(Fm([("a", ACC), ("=-", WH), (r"\omega^2", VEL), ("x", X)], size=38.4), 0.6, -2.25 - 0.1)
        self.pena(fa)
        self.ate_t(t0 + 4.8)
        d.clear_updaters()
        self.play(d.animate.set_value(0.0), run_time=0.4)
        self.marca("03_A1_bem_vindos")
        # ── R1 · como você viu no ensino médio ───────────────────────────────────────────────────────────
        self._fecha(antes=0.7)
        card = RoundedRectangle(corner_radius=0.15, width=8.4, height=4.6).set_stroke(GEO, 2.4).set_fill(CARD, 0.96).move_to(P3(0, -2.1 + 2.3))
        sem = selo(-2.9, 2.5, "ENSINO MÉDIO", GEO)
        self.wm.set_opacity(0.45)
        # troca cruzada: a retomada sai enquanto o cartão do ensino médio entra (palco nunca vazio)
        self.play(*[FadeOut(m) for m in (lg, ep, tt, nv, caixa, lm, lk, fa)], al.animate.set_value(0.0),
                  FadeIn(self.h1), FadeIn(self.wm), DrawBorderThenFill(card), FadeIn(sem), run_time=0.7)
        self.remove(lg, ep, tt, nv, caixa, lm, lk, fa)
        self.tira(fm)
        self.an("R1")
        self.titulo("COMO VOCÊ VIU NO ENSINO MÉDIO", rt=0.3)
        self.gb("o período é dois pi raiz do comprimento do fio sobre a aceleração da gravidade")
        r1 = Fm([("T", VEL), (r"=2\pi", WH), RAIZ_LG], size=48)
        r1.shift(RIGHT * (0 - r1.get_center()[0]) + UP * (1.15 - 0.12 - _base_y(r1)))
        self.pena(r1)
        self.gb("a primeira o período não depende da massa")
        r2 = ta("NÃO DEPENDE DA MASSA", 24, WH).move_to(P3(0, 0.05))
        r2._caneta, r2._esc = True, False
        self.pena(r2, ritmo=0.6)
        self.gb("a segunda não depende da amplitude")
        r3 = ta("NÃO DEPENDE DA AMPLITUDE", 24, WH).move_to(P3(0, -0.85))
        r3._caneta, r3._esc = True, False
        self.pena(r3, ritmo=0.6)
        self.gb("então hoje a pergunta tem duas partes")
        ses = selo(2.2, -2.1, "ENSINO SUPERIOR", TURQ)
        dq = ta("DE ONDE ISSO VEM? E ATÉ ONDE VALE?", 22, TURQ).move_to(P3(0, -2.85))
        dq._caneta, dq._esc = True, False
        self.play(FadeIn(ses), run_time=0.4)
        self.pena(dq, ritmo=0.5)
        self.wait(1.0)
        self.marca("04_R1_ensino_medio")
        # o cartão encolhe para o canto superior direito e some antes do B1-1
        self.ate_t(self.alvo / FPS - 2.2)
        cg = VGroup(card, sem, r1, r2, r3, ses, dq)
        self.play(FadeOut(dq), cg.animate.scale(0.45).move_to(P3(6.0, 2.6)), run_time=1.0)
        self.wait(0.4)
        self._fecha(antes=0.4)
        self.limpa(rt=0.4)
