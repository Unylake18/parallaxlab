"""yt_0082 · PH = H1 gancho: em fase, em espelho, um jeito qualquer e a pergunta (alvos 01–03)."""
from p82 import *  # noqa: F401,F403


class PH(C82):
    CANTO = False

    def corpo(self):
        self.an("H1")
        mov, bc = self.bancada(1.0, 0.0, 0.0, nome="H1 bancada", rot=False)
        bc.al.set_value(0.0)
        bc.atualiza()
        pn = PainelT(-7.0, -2.0, 1.6)
        lg = legenda_x()
        caixa = RoundedRectangle(corner_radius=0.1, width=3.0, height=1.2).set_stroke(GEO, 2.0).set_fill(SELO_F, 1).move_to(P3(4.5, 1.6))
        self.add(bc)
        self.play(bc.al.animate.set_value(1.0), *E(pn, ritmo=0.35), *E(lg, ritmo=0.4), DrawBorderThenFill(caixa), run_time=1.6)
        cu = pn.cursor(mov.tau)
        self.add(cu)

        tempos = [
            ((6.0, 6.0), True, "EM FASE", [("@1,57 s POR VOLTA", VEL)], "JUNTOS: UM VAIVÉM PERFEITO", "01_H1_em_fase"),
            ((6.0, -6.0), False, "EM ESPELHO", [("@0,785 s POR VOLTA", VEL)], "EM ESPELHO: O RITMO DOBRA", "02_H1_espelho"),
            ((6.0, 2.0), False, "UM JEITO QUALQUER", [("6" + CM, X1), ("@E", WH), ("2" + CM, X2)], "UM JEITO QUALQUER: BAGUNÇA", None),
        ]
        velhos = []
        for i, ((a, b), dash, mtit, msub, lin, alvo) in enumerate(tempos):
            # puxa (devagar, até o gatilho) e solta no gatilho do palco
            if velhos:
                self.sai(*velhos, rt=0.4)
            rt = max(0.8, min(2.0, self.tb() - self.t - 0.1))
            self.play(*mov.leva(a, b, rt=rt), run_time=rt)
            self.b()                                   # H.p1 / H.p2 / H.p3
            c1 = pn.curva(mov.f1, mov.tau, X1, w=3.4, chave=mov.chave)
            c2 = pn.curva(mov.f2, mov.tau, X2, w=(2.8 if dash else 3.6), dash=(0.16 if dash else None), chave=mov.chave)
            self.add(c1, c2)
            self.bring_to_front(cu)
            mov.solta(Integ(a, b, tmax=40.0, nome=f"H1 tempo {i + 1}: {a:g}/{b:g}"))
            t1 = tx(mtit, 4.5, 1.88, size=19, cor=WH)
            t2 = linha(msub, size=28, tsize=16.0)
            poe_em(t2, 4.5, 1.30, "center")
            t2._coluna = False
            self.pena(t1, ritmo=0.4)
            self.pena(t2, ritmo=0.4)
            self.b()                                   # H.1 / H.2 / H.3
            l_ = tx(lin, 3.5, -0.8, size=22, cor=WH)
            self.esc(l_, reserva=(2.6 if i < 2 else 1.0))
            if alvo:
                self.marca(alvo)
            velhos = [t1, t2, l_, c1, c2]
            self.c_ult = (c1, c2)

        # Gatilho 6 (H.4): a pergunta no topo
        self.b()
        q = tx("QUANTOS RITMOS ESSE SISTEMA TEM?", 0.0, 3.05, size=26, cor=WH)
        self.esc(q)
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("03_H1_bagunca_pergunta")
        self._fecha(antes=0.5)
        sai_ = self.snap()
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.wait(1 / FPS)
