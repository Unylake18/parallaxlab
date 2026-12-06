"""yt_0074 · PH = H1 a roda, o bloco e o desenho (gancho) (alvo v2 01). Sem cabeçalho e sem fórmula; tudo em cruzamentos da grade."""
from k74 import *  # noqa: F401,F403
from k74 import _base_y  # noqa: F401


class PH(Base):
    CANTO = False

    def corpo(self):
        self.an("H1")
        rx, ry, R = -4, 1, 1.5                 # roda de raio 1,5 u com centro em cruzamento; equilíbrio do bloco na mesma vertical
        yan = -1                                # anteparo (trilho da sombra)
        self.cruz("H1 centro da roda", rx, ry)
        self.cruz("H1 anteparo (y) / equilíbrio do bloco (x)", rx, yan)
        Tv = 2.0
        w = 2 * PI / Tv
        t0 = self.tc()
        th0 = math.radians(35)
        th = lambda: th0 + w * (self.tc() - t0)
        px_ = lambda: rx + R * math.cos(th())
        py_ = lambda: ry + R * math.sin(th())
        luz = VGroup(*[SetaF((xx, 3.7), (xx, 2.8), LUZ, w=2.6, ponta=0.22, larg=0.17) for xx in (rx - 1, rx, rx + 1)],
                     txt("LUZ", 17, LUZ, bold=False).move_to(P3(rx + 1.55, 3.3)))
        roda = VGroup(Circle(radius=R).set_stroke(STEEL, 4.6).move_to(P3(rx, ry)), Dot(P3(rx, ry), radius=0.08, color=STEEL))
        braco = always_redraw(lambda: VGroup(seg((rx, ry), (px_(), py_()), STEEL, 2.6), Dot(P3(px_(), py_()), radius=0.13, color=ANG)))
        trilho = seg((rx - 2, yan), (rx + 2, yan), STEEL, 3.0)
        sombra = always_redraw(lambda: VGroup(seg((px_() - 0.12, yan), (px_() + 0.12, yan), ANG, 11),
                                              DashedLine(P3(px_(), py_() - 0.14), P3(px_(), yan + 0.06), dash_length=0.05).set_stroke(ANG, 1.6, 0.75)))
        piso_b = -3
        bk = Bancada(piso=piso_b, parede=-7, eq=rx, s=1.0, rot_m=None, rot_k=None, eq_lbl=False, xfim=-1.5, borda=2.6)
        self.oscila(bk, R, w, th0, t0=t0, nome="H1 bloco")
        self.sync = []
        guia = always_redraw(lambda: DashedLine(P3(px_(), yan - 0.06), P3(px_(), piso_b + 1.0), dash_length=0.06).set_stroke(WH, 1.6, 0.7))
        guia.add_updater(lambda m, dt: dt > 0 and self.sync.append((round(self.tc(), 3), px_(), bk.xc())))
        self.add(roda, braco)
        self.play(FadeIn(luz), FadeIn(roda), run_time=0.6)
        self.gb("a sombra do pino indo e voltando no chão")
        self.add(sombra, bk, guia)
        self.play(Create(trilho), run_time=0.5)
        self.gb("Junta dois vaivéns desses, um de lado e outro de frente")
        painel = Rectangle(width=4, height=4).set_stroke(GEO, 2.0, 0.9).set_fill(opacity=0).move_to(P3(3, 0))
        self.cruz("H1 painel Lissajous (cantos)", 1, -2)
        self.play(Create(painel), run_time=0.4)
        tg = self.tc()
        T_des = 17.2
        tau = lambda: min(2 * PI, 2 * PI * max(0.0, self.tc() - tg) / T_des)
        fig = always_redraw(lambda: curva_par(lambda s: (3 + 1.7 * math.cos(2 * s), 1.7 * math.cos(3 * s + PI / 4)), 0, max(1e-3, tau()), X, w=3.4,
                                              n=max(8, int(600 * tau() / (2 * PI)))))
        pen = always_redraw(lambda: Dot(P3(3 + 1.7 * math.cos(2 * tau()), 1.7 * math.cos(3 * tau() + PI / 4)), radius=0.1, color=WH))
        self.add(fig, pen)
        self.gb("Coincidência")
        co = txt("COINCIDÊNCIA?", 34.5, WH)
        co.move_to(P3(0, 2.9)).align_to(P3(COLX, 0), LEFT)
        self.pena(co, ritmo=0.4)
        self.corre_ate(lambda: abs(((th() - math.radians(35) + PI) % (2 * PI)) - PI) < 1e-6, tmax=Tv + 0.2)
        print(f"[h1] figura 2:3 em {tau() / (2 * PI):.2f} do traço")
        self.folga(luz[-1], luz[2], "H1 LUZ × seta", modo="traco")
        self.folga(co, painel, "H1 COINCIDÊNCIA? × painel", modo="caixa")
        self.folga(luz, roda, "H1 setas de luz × roda", modo="pontos")
        self.marca("01_H1_roda_bloco_desenho")
        err = max(abs(a_ - b_) for _, a_, b_ in self.sync) * 120
        print(f"[mhs] H1 sombra × bloco: mesmo x a cada quadro, erro máx {err:.3f} px em {len(self.sync)} quadros")
        self._fecha(antes=0.4)
        for m in (braco, sombra, guia, fig, pen):
            m.clear_updaters()
        self.limpa(rt=0.4)
