"""yt_0088 · PB5 = B5-1 da potência para a intensidade (alvo 19). Corda encolhida (x −7…−3, eixo y = 1,5, com contas),
seta P_méd; tubo embaixo (x −6,5…−2,5, y −2,5…−1,0) com frentes planas andando; seção S e seta I."""
from a88 import *  # noqa: F401,F403
from a88 import _casa, _base_y  # noqa: F401


class PB5(C88P):
    ANTES = TIT["B4-1"]

    def corpo(self):
        self.an("B5-1")
        col = Coluna(self, COL_YS)
        rel = Relogio(self, t=0.0).liga(de=0.0)
        cd = Corda(self, y_reg, rel, m0=0.0, m1=4.0, xa=-7.0, sx=1.5, yc=1.5, sy=15.0, passo=1 / 6, r=0.085, mao=False, nome="B5-1")
        lg = leg("TUBO: FRENTES PLANAS, ÁREA CONSTANTE", -7.0, -3.1)
        XM = 1.5
        px_ = float(cd.X(XM))
        an_ = cd.anel(XM, ANG)
        sP = SetaF((px_, 0.55), (px_, -0.95), CI, w=2.6, ponta=0.2, larg=0.17)
        rP = rot_m([PMED_], px_ + 0.25, -0.15, size=24, ha="left")
        # tubo
        x0t, x1t, yb, yt_ = -6.5, -2.5, -2.5, -1.0
        yc_ = (yb + yt_) / 2
        hh = yt_ - yb
        tub = VGroup(seg((x0t, yb), (x1t, yb), GEO, 1.8), seg((x0t, yt_), (x1t, yt_), GEO, 1.8),
                     Ellipse(width=0.7, height=hh).set_stroke(GEO, 1.8).set_fill(opacity=0).move_to(P3(x1t, yc_)),
                     DashedVMobject(Ellipse(width=0.7, height=hh).set_stroke(GEO, 1.3).set_fill(opacity=0).move_to(P3(x0t, yc_)), num_dashes=24))
        frentes = VGroup(*[Ellipse(width=0.7, height=hh - 0.12).set_stroke(WH, 1.1, 0.0).set_fill(opacity=0) for _ in range(8)])
        vis_f = ValueTracker(0.0)
        L_ = x1t - x0t - 0.4

        def up_f(m):
            for i, e in enumerate(m):
                d = (i * 0.5 + 0.8 * self.tc()) % (8 * 0.5)
                x = x0t + 0.3 + d
                if x > x1t - 0.35:
                    e.set_stroke(WH, 1.1, 0.0)
                    continue
                e.move_to(P3(x, yc_))
                fade = min(1.0, (x - x0t) / 0.5, (x1t - 0.35 - x) / 0.5)
                e.set_stroke(WH, 1.1, 0.55 * max(0.0, fade) * vis_f.get_value())
        frentes.add_updater(up_f)
        up_f(frentes)
        secS = Ellipse(width=0.7, height=hh).set_fill(GEO, 0.2).set_stroke(GEO, 1.8).move_to(P3(-3.5, yc_))
        rS = rot_m([("S", GEO)], -3.5, yt_ + 0.2, size=24, ha="center")
        sI = SetaF((-4.25, yc_), (-2.75, yc_), CI, w=2.4, ponta=0.18, larg=0.15)
        rI = rot_m([("I", CI)], -2.6, yc_ + 0.25, size=24, ha="left")
        self.add(cd)
        # B5-1.1 · numa corda a energia passa por um ponto
        self.b()
        L1 = linha([("@CORDA: ", WH), PMED_, ("@ ATRAVESSA UM PONTO", WH)])
        col._lugar(L1)
        self.titulo_e(TIT["B5-1"], L1, ritmo=0.9, extra=(*nasce_corda(cd), caneta(pend_txt(lg), ritmo=0.3)))
        self.play(Create(an_), Create(sP), run_time=0.7)
        self.rotulos(rP, ritmo=0.5)
        self.degrau("B5-1.1", "corda: P_méd atravessa um ponto")
        # B5-1.2 + p1 · o tubo e as frentes planas
        self.b()
        L2 = linha([("@3D: ", WH), ("I", CI), ("=", WH), PMED_, ("/", WH), ("S", GEO), (r"\ \ (\mathrm{W/m^2})", WH)])
        self.add(frentes, vis_f)
        self.play(*[Create(t) for t in tub], run_time=1.0)
        self.play(vis_f.animate.set_value(1.0), run_time=0.8)
        col.escreve(L2, rmax=2.0, reserva=1.6)
        self.play(FadeIn(secS), run_time=0.5)
        self.rotulos(rS, ritmo=0.5)
        self.play(Create(sI), run_time=0.6)
        self.rotulos(rI, ritmo=0.5)
        self.degrau("B5-1.2", "I = P_méd / S; tubo, seção S e seta I")
        # B5-1.3
        self.b()
        L3a = Fm([PMED_, (r"=1{,}0\,\mathrm{mW}\ \cdot\ ", WH), ("S", GEO), (r"=2{,}0\,\mathrm{cm^2}", WH)])
        L3b = Fm([("S", GEO), (r"=2{,}0\cdot 10^{-4}\,\mathrm{m^2}", WH)])
        col.escreve(L3a, L3b, rmax=4.5)
        self.degrau("B5-1.3", "P_méd = 1,0 mW · S = 2,0 cm² = 2,0·10⁻⁴ m²")
        # B5-1.4
        self.b()
        L4 = Fm([("I", CI), (r"=1{,}0\cdot 10^{-3}/2{,}0\cdot 10^{-4}=5{,}0\,\mathrm{W/m^2}", WH)])
        col.escreve(L4, rmax=4.5)
        self.degrau("B5-1.4", "I = 5,0 W/m²")
        # B5-1.5
        self.b()
        L5 = linha([("@ONDAS MECÂNICAS: ", WH), ("I", CI), (r"\propto", WH), A_, ("^2", WH), om_, ("^2", WH)])
        col.escreve(L5, rmax=3.2, reserva=1.6)
        self.degrau("B5-1.5", "ondas mecânicas: I ∝ A² ω²")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("19_B5-1_intensidade")
        self.fecha_ancora(keep=(), antes=0.45)
