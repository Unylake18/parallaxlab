"""yt_0083 · PH = H1 gancho v2: mola do meio FORTE (os blocos viram um só) → troca por uma FRACA → puxão e soltura no gatilho 3 (alvos 01a, 01b, 02).
Bancada 1,4× centrada (paredes ±4,9 u, piso −0,5); o relógio sobe em tempo real desde a soltura (≈ 15 s): t = 6,7 s cai em ≈ 21,7 s."""
from p83 import *  # noqa: F401,F403

S_H, OX_H, PISO_H = 1.4, 4.9, -0.5


class PH(C83):
    CANTO = False

    def corpo(self):
        self.an("H1")
        mov, bc = self.bancada(PISO_H, 0.0, 0.0, nome="H1 bancada", meio="forte", ox=OX_H, s=S_H)
        br = self.barras(bc, mov)
        self.add(bc, br)
        q1 = tx("PARA ONDE FOI O MOVIMENTO DO PRIMEIRO BLOCO?", 0.0, 3.55, size=26, cor=WH)
        q1._coluna = False
        lf = tx("MOLA DO MEIO FORTE: OS DOIS BLOCOS VIRAM UM SÓ", 0.0, -1.55, size=20, cor=GEO)
        lf._coluna = False
        relo = relogio_txt(self, 0.0, -2.5, lambda: mov.tau() if isinstance(mov.ig, Exato) else 0.0, cor=VEL, size=40)
        self.add(relo)
        relo.set_opacity(0.0)
        # passo 1: a mola FORTE (aço, 9 espiras): os dois blocos andam juntos (modo em fase)
        mov.solta(ModoE(6.0, W1, 1, "H1 modo em fase (mola forte)"))
        rs = (bc.lm1, bc.lm2, bc.lk1, bc.lk2, bc.n1, bc.n2)
        r0 = self.ritmo_ate(q1, lf, *rs, reserva=0.25, rmin=0.3, rmax=1.0)
        self.pena(q1, lf, *rs, ritmo=r0)
        relo.set_opacity(1.0)
        self.marca("01a_H1_forte")

        # Gatilho 0 (H.p1): a mola do meio forte sai e entra a fraca (azul-gelo, 16 espiras); os blocos vão ao repouso
        self.b()
        lt = tx("TROCA A MOLA DO MEIO POR UMA FRACA", 0.0, -1.55, size=20, cor=KM)
        lt._coluna = False
        self.play(*mov.leva(0.0, 0.0, rt=1.6), bc.forte.animate(rate_func=smooth).set_value(0.0), FadeOut(lf), run_time=1.6)
        self.remove(lf)
        self.play(bc.fraca.animate(rate_func=smooth).set_value(1.0), run_time=1.5)
        self.pena(bc.lkap, lt, ritmo=0.5)
        self.degrau("H.p1", "mola do meio forte → fraca (κ = 1,0 N/m)")

        # Gatilho 1 (H.p2): o bloco 1 é puxado devagar a +6 cm (bloco 2 parado) e fica segurado
        self.b()
        xb = lambda: bc.xb1()
        s6 = SetaF((bc.P(EQ1), PISO_H - 0.62), (bc.P(EQ1 + 0.5), PISO_H - 0.62), X1, w=3.2, ponta=0.17, larg=0.15)
        r6 = rot([("6" + r"\ \mathrm{cm}", X1)], bc.P(EQ1 + 0.5) + 0.18, PISO_H - 0.62 + 0.0, size=30, ha="left")
        r6._coluna = False
        self.play(*mov.leva(6.0, 0.0, rt=3.4), Create(s6), run_time=3.4)
        self.pena(r6, ritmo=0.5)
        self.marca("01b_H1_fraca")

        # Gatilho 2 (H.1): solta; o relógio corre
        self.b()
        l1 = tx("O BLOCO 1 VAI PARANDO, O BLOCO 2 VAI ACORDANDO", 0.0, -3.3, size=22, cor=WH)
        l1._coluna = False
        lm = tx("MOLA DO MEIO FRACA", 0.0, -1.55, size=20, cor=KM)
        lm._coluna = False
        t_solta = self.t
        mov.solta(Exato(nome="H1 exato 6/0"))
        self.play(FadeOut(lt), FadeOut(s6), FadeOut(r6), run_time=0.35)
        self.remove(lt, s6, r6)
        self.degrau("H.p2", "soltura do bloco 1; relógio correndo em tempo real")
        self.pena(lm, ritmo=0.6)
        self.esc(l1, reserva=1.0)

        # Gatilho 3 (H.2): t = 6,7 s: tudo no bloco 2
        self.b()
        l2 = tx("EM 6,7 s: TUDO NO BLOCO 2", 0.0, -3.3, size=22, cor=WH)
        l2._coluna = False
        self.play(FadeOut(l1), run_time=0.35)
        self.remove(l1)
        self.pena(l2, ritmo=0.5)
        if t_solta + TP > self.t:
            self.ate_t(t_solta + TP)
        self.marca("02_H1_passagem")
        # Gatilho 4 (H.3)
        self.b()
        l3 = tx("EM 13,3 s: TUDO DE VOLTA NO BLOCO 1", 0.0, -3.3, size=22, cor=WH)
        l3._coluna = False
        self.play(FadeOut(l2), run_time=0.35)
        self.remove(l2)
        self.esc(l3)
        # Gatilho 5 (H.4): a linha do topo se transforma
        self.b()
        q2 = tx("COMO A ENERGIA PASSA INTEIRA PARA O VIZINHO E VOLTA?", 0.0, 3.55, size=26, cor=WH)
        q2._coluna = False
        ja_escrita(q2)
        self.play(TransformMatchingShapes(q1, q2), l3.animate.set_color(DIM), run_time=1.2)
        self.remove(q1)
        self.add(q2)
        self.ponte_log("H.4: a pergunta do topo se transforma")
        self.ate_t(self.alvo / FPS - 0.6)
        self._fecha(antes=0.5)
        sai_ = self.snap()
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.wait(1 / FPS)
