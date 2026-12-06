"""yt_0081 · PH = H1 · por que o segundo diapasão só canta se for igualzinho? (alvo 01)."""
from u81 import *  # noqa: F401,F403

PX_E, PX_D, PY = -5.0, 3.0, -3.0          # mini-painéis de amplitude (origens)
F_VIS = 2.0                               # frequência visual dos braços (câmera lenta)


def ondas_boca(cena, x0, y0, amp, lado=1, n=3, cor=WH):
    """Arcos de onda finos saindo da boca da caixa: raio cresce com o tempo, opacidade ∝ amplitude do braço."""
    g = VGroup(*[VMobject() for _ in range(n)])

    def up(m):
        a = max(0.0, min(1.0, amp()))
        t = cena.tc()
        for k, arc in enumerate(m):
            fr = (1.1 * t + k / n) % 1.0
            r = 0.3 + 0.9 * fr
            ang0 = 0 if lado > 0 else PI
            arc.become(Arc(radius=r, start_angle=ang0 - 0.55, angle=1.1, arc_center=P3(x0, y0)).set_stroke(cor, 1.6, 0.55 * a * (1 - fr)))
    g.add_updater(up)
    up(g)
    return g


class PH(Base):
    CANTO = False

    def corpo(self):
        self.an("H1")
        # rodada (1 ou 2): relógios das envoltórias e do canto dos braços
        self.r1 = Laco(self, 60.0, taxa=1.0, repete=False)
        self.r2 = Laco(self, 60.0, taxa=1.0, repete=False)
        clipe = {"on": False}
        mg = ValueTracker(-0.35)
        mal = ValueTracker(0.0)

        def rod():
            return self.r2 if self.r2.t0 is not None else self.r1

        def env_e():
            r = rod()
            return h1_esq(r._el()) if r.t0 is not None else 0.0

        def env_d():
            r = rod()
            return h1_dir(r._el(), clipe=(r is self.r2)) if r.t0 is not None else 0.0

        def spec():
            t = rod()._el()
            out = [o_diap(-4.0, -0.5, s=1.1, boca=1, a=0.08 * env_e() * math.sin(2 * math.pi * F_VIS * t)),
                   o_diap(4.0, -0.5, s=1.1, boca=-1, clipe=clipe["on"], a=-0.08 * env_d() * math.sin(2 * math.pi * F_VIS * t))]
            if mal.get_value() > 0.001:
                out.append(o_martelo(-5.16, 2.28, mg.get_value(), s=1.0, alpha=mal.get_value()))
            return out
        ap = Ap(self, spec)
        q1 = ta("QUANTAS IDAS E VOLTAS ATÉ A ENERGIA CAIR A 37 %? E EM QUANTO TEMPO?", 28, WH, up=False)
        q1.move_to(P3(0.0, 3.3))
        q2 = ta("POR QUE O SEGUNDO DIAPASÃO SÓ CANTA SE FOR IGUALZINHO?", 28, WH, up=False)
        q2.move_to(P3(0.0, 3.3))
        lE = tx("440 Hz", -4.0, -0.9, size=20, cor=WH)
        lD = tx("440 Hz", 4.0, -0.9, size=20, cor=WH)
        lD2 = tx("439 Hz", 4.0, -0.9, size=20, cor=WH)
        exE = eixos81(PX_E, PY, 2.6, 1.3, rx="t", ry="«X|A»")
        exD = eixos81(PX_D, PY, 2.6, 1.3, rx="t", ry="«X|A»")
        cE = curva_cursor(h1_esq, self.r1.mono, PX_E, PY, 1.0, 1.0, X, 2.4, w=3.0, n=300)
        cD = curva_cursor(lambda t: h1_dir(t), self.r1.mono, PX_D, PY, 1.0, 1.0, X, 2.4, w=3.0, n=300)
        cD2 = curva_cursor(lambda t: h1_dir(t, clipe=True), self.r2.mono, PX_D, PY, 1.0, 1.0, X, 2.4, w=3.0, n=300)
        self.cur("H1 A(t) esquerda", cE, 0)
        self.cur("H1 A(t) direita", cD, 0)
        self.cur("H1 A(t) direita com clipe", cD2, 3)
        lin1 = VGroup(tracejado((PX_D, PY + 1.0), (PX_D + 2.4, PY + 1.0), X1, 1.6, 0.7, dash=0.09),
                      txt("1ª RODADA", 12.4, X1, up=False).move_to(P3(PX_D + 2.5 + 0.5, PY + 1.0)))
        l215 = tx("21,5 %", PX_D + 3.0, PY + 0.4, size=17, cor=X)
        ond = ondas_boca(self, -2.75, -0.05, lambda: env_e(), lado=1)
        ond3 = ondas_boca(self, -4.0, 1.6, lambda: env_e(), lado=1, n=2)
        ond2 = ondas_boca(self, 2.75, -0.05, lambda: env_d() if clipe["on"] else 0.0, lado=-1)
        sel = selo_lento(0.0, 0.45, "CÂMERA LENTA")
        h11 = tx("O SEGUNDO CANTA SOZINHO", 0.0, 1.0, size=27, cor=WH)
        h12 = tx("COM UM CLIPE: 439 Hz", 0.0, 1.0, size=27, cor=ANG)
        self.add(cE, cD, cD2, ond, ond3, ond2)
        cq = caneta(pend_txt(q1), ritmo=0.22)
        self.play(ap.ver(), cq, *E(lE, lD, exE, exD, ritmo=0.35), run_time=max(1.2, cq.tot))
        self._reg_pena(q1)
        self.wait(1.4)
        self.play(q1.animate.set_opacity(0.45), run_time=0.5)

        def bate():
            self.play(mal.animate.set_value(1.0), run_time=0.3)
            self.play(mg.animate.set_value(0.6), run_time=0.28, rate_func=rush_into)

        def volta():
            self.play(mg.animate.set_value(-0.25), mal.animate.set_value(0.0), run_time=0.55, rate_func=rush_from)

        # Gatilho 0 (H.p1): bate só no primeiro — a envoltória da esquerda nasce no alto e cai; a da direita cresce do zero
        self.b()
        bate()
        self.r1.liga()
        volta()
        self.play(*E(sel, ritmo=0.5), run_time=0.5)
        # Gatilho 1 (H.1)
        self.b()
        self.pena(pend_txt(h11), ritmo=0.45)
        # Gatilho 2 (H.2): o clipe no braço do segundo; a etiqueta vira 439 Hz
        self.b()
        clipe["on"] = True
        self.ap_flash = True
        self.play(FadeOut(h11), FadeOut(lD), run_time=0.35)
        self.remove(h11, lD)
        self.pena(pend_txt(h12), pend_txt(lD2), ritmo=0.45)
        # Gatilho 3 (H.p2): bate de novo — o segundo, com o clipe, mal responde
        self.b()
        cD.clear_updaters()
        self.play(ReplacementTransform(cD, lin1[0]), *E(lin1[1], ritmo=0.5), run_time=0.7)
        bate()
        self.r2.liga()
        volta()
        self.wait(2.0)
        self.play(*E(l215, ritmo=0.5), run_time=0.6)
        # Gatilho 4 (H.3): a pergunta do topo se transforma na pergunta do vídeo
        self.b()
        ja_escrita(q2)
        self.play(q1.animate.set_opacity(1.0), run_time=0.25)
        self.play(TransformMatchingShapes(q1, q2), run_time=1.3)
        self._reg_pena(q2)
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("01_H1_clipe")
        ond.clear_updaters()
        ond3.clear_updaters()
        ond2.clear_updaters()
        self.encerra(rt=0.4)
