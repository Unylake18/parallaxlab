"""yt_0088 · PS = S1 síntese (alvo 20) · S2 CTA e prévia (alvo 21)."""
from a88 import *  # noqa: F401,F403
from a88 import _casa, _base_y  # noqa: F401
from sec_b3 import EixoT  # noqa: F401

WS = 2.0                     # ω visual dos mini-desenhos do S1 (rad/s)


class Rel2:
    """Relógio visual do S1 (vem do relógio da cena)."""

    def __init__(self, cena, w=WS):
        self._c = (lambda c_: (lambda: c_))(cena)
        self.w = w

    def __call__(self):
        return self._c().tc() * self.w

    def rel(self):
        return self()


class PS(C88P):
    ANTES = TIT["B5-1"]

    def corpo(self):
        self.s1()
        self.s2()

    # ═══════════════════ S1 · SÍNTESE (alvo 20) ═══════════════════
    def s1(self):
        self.an("S1")
        ph = Rel2(self)
        XS = -2.75
        KS = 1.5                                   # k visual (λ ≈ 4,2 u)
        xs_ = np.linspace(-7.25, -3.0, 220)
        # 1 · ponto no cruzamento descendente: F_y e ∂y/∂t para cima (P > 0)
        xb = -7.25 + (math.pi / 2) / KS
        d1 = VMobject().set_stroke(STEEL, 2.4)
        d1.add_updater(lambda m: m.set_points_as_corners([P3(float(x), 1.5 + 0.5 * math.cos(KS * (x + 7.25) - ph())) for x in xs_]))
        d1.update()
        by = lambda: 1.5 + 0.5 * math.cos(KS * (xb + 7.25) - ph())
        sn = lambda: math.sin(KS * (xb + 7.25) - ph())
        bol = Circle(radius=0.11).set_fill(CONTA, 1).set_stroke(MAS, 1.3).set_z_index(5)
        bol.add_updater(lambda m: m.move_to(P3(xb, by())))
        sF = SetaViva(lambda: ((xb - 0.2, by()), (xb - 0.2, by() + 0.75 * sn())), FC, w=2.0, ponta=0.13, larg=0.11)
        sV = SetaViva(lambda: ((xb + 0.2, by()), (xb + 0.2, by() + 0.75 * sn())), VEL, w=2.0, ponta=0.13, larg=0.11)
        # 2 · u_K e u_U coincidindo, andando
        et = type("E", (), {})()
        et.m0, et.m1, et.X, et.rel = -7.25, -3.0, (lambda xs: np.asarray(xs, float)), ph
        eix2 = seg((-7.25, -0.5), (-3.0, -0.5), DIM, 1.4)
        fu = lambda xs, t: 1.2 * np.sin(KS * (np.asarray(xs, float) + 7.25) - t) ** 2
        cK = CurvaX(et, fu, -0.5, 1.0, CI, w=2.6, trk=ValueTracker(4.25))
        cU = CurvaX(et, fu, -0.5, 1.0, MAG, w=1.8, dash=True, trk=ValueTracker(4.25))
        # 3 · corda com mão, chave λ e medidor
        x3 = np.linspace(-6.5, -3.0, 200)
        d3 = VMobject().set_stroke(STEEL, 2.4)
        d3.add_updater(lambda m: m.set_points_as_corners([P3(float(x), -1.75 + 0.45 * math.cos(2.0 * (x + 6.5) - ph())) for x in x3]))
        d3.update()
        mao3 = RoundedRectangle(corner_radius=0.09, width=0.36, height=0.36).set_fill(PEG, 1).set_stroke(GEO, 1.3)
        mao3.add_updater(lambda m: m.move_to(P3(-6.75, -1.75 + 0.45 * math.cos(-ph()))))
        chl = chave_h(-6.5, -6.5 + 2 * math.pi / 2.0, -1.1, LIMA, para_baixo=False, w=1.8)

        def fr3():
            t = self.tc()
            e = PMAXV / 2 * t - PMAXV / (4 * math.pi) * math.sin(2 * math.pi * t)
            return (e % (PMAXV * 8)) / (PMAXV * 8)
        med3 = Medidor(-7.25, -2.5, 1.0, fr3, rot=(), w=0.14)

        def etiqueta(s_, y):
            t = ta(s_, 15.5, GEO, bold=True, minimo=21.0)
            poe_em(t, XS, y + 0.62, "left")
            t._coluna = False
            return t
        # S.1
        self.b()
        e1 = etiqueta("FORÇA × VELOCIDADE", 1.5)
        L1 = linha([P_, "=-", FT_, ("(", WH)] + dyx(")") + [("(", WH)] + dyt(")"), size=M_COL)
        poe(L1, 1.5, XS)
        self.titulo_e(TIT["S1"], L1, ritmo=0.8, extra=(caneta(pend_txt(e1), ritmo=0.5),))
        self.add(d1, bol, sF, sV)
        self.degrau("S.1", "P = −F_T(∂y/∂x)(∂y/∂t): força × velocidade")
        # S.2
        self.b()
        e2 = etiqueta("CINÉTICA = POTENCIAL", 0.0)
        L2 = Fm([UK_, "=", UU_, (r"\ \cdot\ ", WH), U_, "=", mu_, (r"\,", WH)] + dyt2() + [(r"\ \cdot\ ", WH), P_, "=", v_, (r"\cdot u", WH)], size=M_COL)
        poe(L2, 0.0, XS)
        self.add(eix2, cK, cU)
        self.rotulos(e2, ritmo=0.5)
        self.escs(L2, rmax=2.0)
        self.degrau("S.2", "u_K = u_U · u = μ (∂y/∂t)² · P = v·u")
        # S.3
        self.b()
        e3 = etiqueta("P MÉDIA E ENERGIA POR BATIDA", -1.5)
        L3 = Fm([PMED_, (r"=\frac{1}{2}\,", WH), mu_, v_, om_, ("^2", WH), A_, (r"^2\ \cdot\ ", WH), ("I", CI), "=", PMED_, "/", ("S", GEO)], size=M_COL)
        poe(L3, -1.5, XS)
        self.add(d3, mao3, chl, med3)
        self.rotulos(e3, ritmo=0.5)
        self.escs(L3, rmax=3.0, reserva=1.4)
        self.degrau("S.3", "P_méd = ½ μ v ω² A² · I = P_méd / S")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("20_S1_sintese")
        self.fecha_ancora(keep=(), antes=0.45)

    # ═══════════════════ S2 · CTA E PRÉVIA (alvo 21) ═══════════════════
    def s2(self):
        self.an("S2")
        XC = -1.0                     # o bico congela a 1,0 m da emenda (x = −3,0 u)
        rel = Relogio(self, t=0.0).liga(de=0.0)
        c0 = XC - 1.4
        yf = lambda xs, t: tri(np.asarray(xs, float) - (c0 + t))
        fina = Corda(self, yf, rel, m0=-2.0, m1=0.0, xa=-6.0, sx=3.0, yc=1.0, sy=15.0, passo=1 / 6, r=0.09, mao=False, nome="S2")
        grossa = VGroup(seg((0.0, 1.0), (6.0, 1.0), STEEL, 4.0),
                        *[Circle(radius=0.14).set_fill(CONTA, 1).set_stroke(MAS, 2.2).move_to(P3(float(x), 1.0)).set_z_index(5) for x in np.arange(0.5, 6.001, 0.5)])
        emenda = tracejado((0.0, 0.5), (0.0, 1.5), GEO, 1.0, 0.7, dash=0.1)
        bar = BarrasU(fina, lambda xs, t: MU1 * V1 ** 2 * tri_p(np.asarray(xs, float) - (c0 + t)) ** 2, base=-1.5, esc=12.5, larg=0.2)
        card = ta("PRÓXIMO VÍDEO · REFLEXÃO, TRANSMISSÃO E ONDAS EM 2D", 16, TURQ).move_to(P3(0.0, 2.75))
        card._coluna = False
        q = ta("QUANDO A CORDA MUDA, PARA ONDE VAI A ENERGIA?", 26, WH).move_to(P3(0.0, -2.4))
        q._coluna = False
        sv = seta_v(-2.25, 2.25, 1.0)
        self.add(fina, bar)
        self.b()
        if self.h2 is not None:
            velho = self.h2
            self.play(FadeOut(velho), run_time=0.3)
            self.remove(velho)
            self.h2 = None
        self.play(*nasce_corda(fina), Create(grossa), Create(emenda), run_time=1.4)
        self.rotulos(card, ritmo=0.35)
        self.play(Create(sv), run_time=0.4)
        self.ate_t(self.t + max(0.0, (XC - c0) - rel()))
        self.congela(rel, em=XC - c0)
        self.play(bar.gr.animate(rate_func=smooth).set_value(1.0), run_time=0.8)
        self.rotulos(q, ritmo=0.6)
        self.degrau("S2.1", "cartão PRÓXIMO VÍDEO + pergunta; pulso congelado a 1,0 m da emenda")
        self.ate_t(self.alvo / FPS - 2.0)
        self.marca("21_S2_cta")
