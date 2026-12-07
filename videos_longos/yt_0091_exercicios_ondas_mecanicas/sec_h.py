"""yt_0091 · PH = H1 · a onda acelera sozinha numa corda pendurada? (alvo 01).
Corda de 6,0 m pendurada em x = −4,5 (1 u = 1 m), pulso exato s(t) = g t²/4 em câmera lenta 0,25×; painel s × t em (1,0; −3,0)."""
from c91 import *  # noqa: F401,F403

TAXA = 0.25                 # câmera lenta (selo)
CICLO = 2.6                 # s físicos entre dois pulsos (o 1º desenha o gráfico; os seguintes só sobem pela corda)
XC, YB = -4.5, -3.0
OX, OY, SX = 1.0, -3.0, 3.5
T_TOP = t_pend(6.0)         # 1,565 s


def eventos(cena, lista):
    """Executa [(t_lote, função)] em ordem de tempo; função None = próximo gatilho em negrito (self.b())."""
    for t, f in sorted(lista, key=lambda e: e[0]):
        if f is None:
            cena.b()
        else:
            cena.ate_t(t)
            f()


class PH(Base):
    CANTO = False

    def corpo(self):
        self.an("H1")
        rel = Rel(self)

        def tp():                                          # tempo físico do pulso corrente (laço)
            return -1.0 if rel.t0 is None else rel() % CICLO

        def yf(s, t):
            sp = s_pend(tp())
            if tp() < 0 or sp > 6.4:
                return np.zeros_like(np.asarray(s, float))
            return 0.28 * np.exp(-((np.asarray(s, float) - sp) / 0.26) ** 2) * min(1.0, (6.4 - sp) / 0.4)
        cd = Corda(yf, rel, mapa_v(XC, YB, 1.0, 1.0), 0.0, 6.0, 0.5, r=0.075, wfio=2.6)
        th = teto(XC - 0.75, XC + 0.6, 3.0)
        self.grade("H1 corda (x, ponta, teto) / painel", XC, YB, 3.0, OX, OY)

        def pulso_ok():
            return tp() >= 0 and s_pend(tp()) <= 6.0

        pd = Dot(radius=0.11, color=X).set_stroke(WH, 1.4)
        pd.add_updater(lambda m: m.move_to(P3(XC + 0.28, YB + s_pend(max(tp(), 0)))).set_opacity(1.0 if pulso_ok() else 0.0))
        sp_ = SetaViva(lambda: ((XC + 0.5, YB + s_pend(tp()) - 0.25), (XC + 0.5, YB + s_pend(tp()) + 0.4)) if pulso_ok() else None,
                       X, w=2.8, ponta=0.16, larg=0.13)
        sp_._fluxo = True
        # painel s × t
        ax = eixos81(OX, OY, 5.7, 6.0, hneg=0.0, rx=r"t\ (\mathrm{s})", ry=None)
        ax.add(rotm(r"«G|s»\ (\mathrm{m})", OX - 0.12, 3.34, size=24, ha="right"))
        ts = VGroup(*[seg((OX - 0.07, OY + k), (OX + 0.07, OY + k), DIM, 1.4) for k in range(1, 7)])
        tl = VGroup(*[rot_txt(str(k), OX - 0.25, OY + k, cor=DIM, size=12.5) for k in range(1, 7)])
        tt = VGroup(*[seg((OX + SX * v, OY - 0.07), (OX + SX * v, OY + 0.07), DIM, 1.4) for v in (0.5, 1.0, 1.5)],
                     *[rot_txt(lb, OX + SX * v, OY - 0.3, cor=DIM, size=12.5) for v, lb in ((1.0, "1,0"), (1.5, "1,5"))])
        cur = curva_cursor(lambda t: s_pend(t), lambda: min(rel(), T_TOP) if rel.t0 is not None else 0.0, OX, OY, SX, 1.0, X, T_TOP, w=3.6)
        self.cur("s(t) do pulso", cur, 0)
        sel = selo_esc91("CÂMERA LENTA 0,25×", -7.4, -3.35)
        self.add(cd)
        self.play(*E(th, ritmo=0.3), nasce(cd, 1.6), run_time=1.6)
        self.play(*E(ax, ts, tl, tt, sel, ritmo=0.3), run_time=1.6)
        self.add(cur)
        self.log_din.append(("H1", "marcas", [round(t, 3) for t in H1_MARCAS]))

        # H.1 + H.p1: o tapinha; o pulso sobe marcando os metros e o gráfico nasce com ele
        cap1 = rot_txt("CORDA LIVRE DE 6,0 m · PULSO SOBE DA PONTA", 0.0, -3.38, cor=WH, size=16.5)
        cap2 = rot_txt("A CADA METRO, O INTERVALO ENCOLHE", 0.0, -3.38, cor=WH, size=16.5)
        perg = rot_txt("A ONDA ACELERA SOZINHA NUMA CORDA PENDURADA?", OX, 3.5, cor=WH, size=17.0, ha="left")

        def h1():
            rel.liga(taxa=TAXA)
            self.add(pd, sp_)
            self.pena(pend_txt(cap1), ritmo=0.45)

        marcas = []
        for k, tk in enumerate(H1_MARCAS, start=1):
            mk = seg((XC - 0.14, YB + k), (XC + 0.14, YB + k), GEO, 1.6)
            lb = rot_txt(f"{tk:.2f} s".replace(".", ","), XC - 0.3, YB + k - (0.14 if k == 6 else 0), cor=GEO, size=13.0, ha="right")
            dt = Dot(P3(OX + SX * tk, OY + k), radius=0.06, color=WH)
            marcas.append((mk, lb, dt))

        def marca_k(k):
            def f():
                mk, lb, dt = marcas[k]
                self.play(Create(mk), GrowFromCenter(dt), caneta(pend_txt(lb), ritmo=0.5), run_time=0.45)
                self._reg_pena(lb)
            return f

        # H.2: troca a legenda; a reta tracejada de "velocidade constante" aparece para comparar com a curva
        reta = DashedLine(P3(OX, OY), P3(OX + SX * T_TOP, OY + 6.0), dash_length=0.12).set_stroke(GEO, 1.8, 0.75)
        lre = rot_txt("SE A VELOCIDADE FOSSE CONSTANTE", OX + SX * T_TOP * 5.2 / 6 - 0.3, OY + 5.2, cor=GEO, size=12.5, ha="right")

        def h2():
            self.play(FadeOut(cap1), run_time=0.3)
            self.remove(cap1)
            self.play(caneta(pend_txt(cap2), ritmo=0.45), Create(reta), run_time=1.2)
            self._reg_pena(cap2)
            self.pena(pend_txt(lre), ritmo=0.5)

        def h3():
            self.play(FadeOut(cap2), run_time=0.3)
            self.remove(cap2)
            self.pena(pend_txt(perg), ritmo=0.4)

        t1, t2, t3 = self.tb(0), self.tb(1), self.tb(2)
        ev = [(t1 - 1e-3, None), (t1, h1), (t2 - 1e-3, None), (t2, h2), (t3 - 1e-3, None), (t3, h3)]
        ev += [(t1 + 0.1 + tk / TAXA, marca_k(k)) for k, tk in enumerate(H1_MARCAS)]
        eventos(self, ev)
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("01_H1")
        self.encerra(rt=0.4)
