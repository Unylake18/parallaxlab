"""yt_0088 · PH = H1 quem leva a energia numa onda? (alvo 01). Palco largo (x −6…+6, eixo y = 1,0, 5×); a mão liga com
envelope; medidor ENTREGUE PELA MÃO; congela no primeiro t ímpar ≥ 7,0 s; barras de energia por conta; volta o filme."""
from a88 import *  # noqa: F401,F403
from a88 import _casa, _base_y  # noqa: F401

EF = 1.0           # energia que enche o medidor (J)


def tim(t_rel):
    """Primeiro t ímpar ≥ max(7,0; t_rel)."""
    n = math.ceil(max(7.0, t_rel))
    return float(n if n % 2 == 1 else n + 1)


class PH(C88P):
    CANTO = False

    def corpo(self):
        self.an("H1")
        rel = Relogio(self, t=-0.5).liga(de=-0.5)
        cd = corda_larga(self, y_env, rel, nome="H1")
        bar = BarrasU(cd, u_of(vy_env), base=-1.5, esc=25.3, larg=0.22, sweep=True)
        med = Medidor(-7.0, -1.5, 2.0, lambda: e_mao(rel()) / EF)
        med.al.set_value(0.0)
        lg = leg(LEG5, -6.0, -3.1)
        self.add(cd, bar, med)
        self.play(*nasce_corda(cd), run_time=1.6)
        self.rotulos(lg, ritmo=0.35)
        lin = {"m": None}

        def frase(pares):
            if lin["m"] is not None:
                self.play(FadeOut(lin["m"]), run_time=0.3)
                self.remove(lin["m"])
            m = poe_em(linha(pares), 0.0, -2.6, "center")
            lin["m"] = m
            self.escs(m, rmax=4.5)

        # H.1 · o medidor do trabalho da mão
        self.b()
        self.play(med.al.animate.set_value(1.0), run_time=0.6)
        rm = [ta(s, 11, GEO, bold=False, minimo=18.5).move_to(P3(-7.0, -1.76 - 0.30 * i)) for i, s in enumerate(("ENTREGUE", "PELA MÃO"))]
        for r in rm:
            r._coluna = False
        self.rotulos(*rm, ritmo=0.4)
        frase([("@A MÃO TRABALHA: A ENERGIA VAI PELA CORDA", WH)])
        self.degrau("H.1", "medidor ENTREGUE PELA MÃO sobe em degraus")
        # H.2 · congela no primeiro t ímpar ≥ 7,0 s
        self.b()
        t_star = tim(rel())
        falta = t_star - rel()
        if falta > 0:
            self.ate_t(self.t + falta)
        self.congela(rel, em=t_star)
        print(f"[h1] congelado em t = {rel():.3f} s")
        tsw = max(1.2, min(8.0, self.tb() - self.t - 6.0))
        self.play(bar.gr.animate(rate_func=linear).set_value(1.0), run_time=tsw)
        frase([("@CONGELA: A BARRA É A ENERGIA DE CADA PEDAÇO", WH)])
        self.degrau("H.2", "congela e nascem as barras (u_K ciano, u_U magenta)")
        # H.3 · crista: u = 0; meio: u MÁXIMO
        self.b()
        a1, a2 = cd.anel(1.0, ANG), cd.anel(1.5, ANG)
        self.play(Create(a1), Create(a2), run_time=0.5)
        r0 = rot_m([("u=0", WH)], 0.0, 1.0 + 15 * A1 + 0.30, size=22, ha="center")
        r0.move_to(P3(float(cd.X(1.0)), r0.get_center()[1]))
        rM = rot_m([("u", WH)], float(cd.X(1.5)) + 0.35, 1.28, size=22, ha="left")
        rM2 = ta("MÁXIMO", 14, WH, bold=True).move_to(P3(0, 0))
        rM2.move_to(P3(rM.get_right()[0] + 0.12 + rM2.width / 2, rM.get_center()[1] + 0.02))
        rM2._coluna = False
        self.rotulos(r0, ritmo=0.5)
        self.rotulos(rM, rM2, ritmo=0.5)
        frase([("@NO TOPO DA CRISTA: ", WH), ("u=0", WH)])
        self.degrau("H.3", "crista u = 0 · meio u MÁXIMO")
        self.ate_t(self.tb() - 1.8)
        self.marca("01_H1_quem_leva")
        # H.p1 · volta o filme: as barras andam com a onda
        self.b()
        sai(self, r0, rM, rM2, a2)
        self.solta(rel)
        xa = float(cd.X(1.0)) - 0.36
        sa = VGroup(SetaF((xa, 1.0 + 0.25), (xa, 1.0 + 1.0), ANG, w=2.0, ponta=0.14, larg=0.12),
                    SetaF((xa, 1.0 - 0.25), (xa, 1.0 - 1.0), ANG, w=2.0, ponta=0.14, larg=0.12))
        self.play(Create(sa), run_time=0.6)
        self.degrau("H.p1", "volta o filme: barras andam, cada conta só sobe e desce")
        # H.4 · a pergunta sobe
        self.b()
        sai(self, lin["m"], a1, sa)
        q = pend_txt(topo_txt("QUEM LEVA A ENERGIA NUMA ONDA?", 24, y=3.05))
        self.escs(q, rmax=2.0, reserva=3.0)
        self.degrau("H.4", "a pergunta sobe para o topo")
        self.fecha_ancora(keep=())
