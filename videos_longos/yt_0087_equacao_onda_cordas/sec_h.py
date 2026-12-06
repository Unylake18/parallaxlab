"""yt_0087 · PH = H1 quem acelera numa onda? (alvo 01). Palco do gancho: corda de −1,3 a +1,3 m centrada em x = 0
(1 u = 0,20 m), eixo em y = 0,3, deslocamento 15 u/m (AMPLIADO 3×), contas a cada 0,10 m. O pulso triangular de quinas
arredondadas (janela triangular de 10 cm) entra pela esquerda a 1,0 m/s; congela com o bico em x = 0; as setas verdes
(0,08 u por m/s²) saem da fórmula exata a cada quadro."""
from p87 import *  # noqa: F401,F403
from p87 import _casa, _base_y  # noqa: F401

PH_PER = 3.4          # o pulso atravessa a corda e volta a entrar (−1,7 → +1,7 m)


def c_h(t):
    return -1.7 + (t % PH_PER)


def y_h(xs, t):
    c = c_h(t)
    xs = np.asarray(xs, float)
    return tri(xs - c) + tri(xs - (c - PH_PER)) + tri(xs - (c + PH_PER))


def a_h(xs, t):
    c = c_h(t)
    xs = np.asarray(xs, float)
    return FT1 / MU1 * (tri_pp(xs - c) + tri_pp(xs - (c - PH_PER)) + tri_pp(xs - (c + PH_PER)))


class PH(C87P):
    CANTO = False

    def corpo(self):
        self.an("H1")
        st = {"on": False}
        rel = Relogio(self, t=0.0)

        def yf(xs, t):
            return y_h(xs, t) if st["on"] else np.zeros_like(np.asarray(xs, float))

        def af(xs, t):
            return a_h(xs, t) if st["on"] else np.zeros_like(np.asarray(xs, float))
        cd = Corda(self, yf, rel, m0=-1.3, m1=1.3, xa=-6.5, sx=5.0, yc=0.3, passo=0.1, r=0.10, mao=False,
                   acel=(af, 0.08), nome="H1")
        cd.aa.set_value(0.0)
        lg = leg("VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 3×", -6.5, -1.35)
        self.add(cd)
        self.play(*nasce_corda(cd), run_time=2.0)
        self.rotulos(lg, ritmo=0.4)
        lin = {"m": None}

        def frase(m):
            if lin["m"] is not None:
                self.play(FadeOut(lin["m"]), run_time=0.3)
                self.remove(lin["m"])
            lin["m"] = m
            self.escs(m, rmax=2.4)

        def L(pares):
            m = linha(pares)
            m.move_to(P3(0, -2.4))
            m.shift(UP * (-2.4 - BASE_DY - _base_y(m)))
            return m
        # H.1 · o pulso sai correndo
        self.b()
        st["on"] = True
        rel.liga(de=0.0)
        sv = seta_v(3.2, 1.6, 1.2)
        rv = rot_m([v_, (r"=1{,}0\ \mathrm{m/s}", VEL)], 4.55, 1.52, size=22)
        self.play(Create(sv), run_time=0.4)
        self.rotulos(rv, ritmo=0.4)
        frase(L([("@UM PULSO ANDANDO NUMA CORDA", WH)]))
        self.degrau("H.1", "um pulso triangular anda a 1,0 m/s")
        # H.2 · congela com o bico em x = 0 e as setas da aceleração crescem
        self.b()
        dt_ = (-c_h(rel())) % PH_PER
        self.ate_t(self.t + dt_)
        self.congela(rel, em=rel() - c_h(rel()))
        print(f"[h1] bico em x = {c_h(rel()):+.4f} m no congelamento")
        self.play(cd.aa.animate.set_value(1.0), run_time=0.4)
        frase(L([("@CONGELA: A SETA VERDE É A ACELERAÇÃO DE CADA CONTA", WH)]))
        self.degrau("H.2", "congela: setas = aceleração (0,08 u por m/s²)")
        # H.3 · as rampas: aceleração zero
        self.b()
        ans = [cd.anel(x, ANG) for x in (-0.2, 0.2)]
        self.play(*[Create(a_) for a_ in ans], run_time=0.5)
        ya = 0.3 + SY * float(tri(0.2))
        r0a = rot_m([("a=0", ACC)], -1.0, ya + 0.58, size=22, ha="center")
        r0b = rot_m([("a=0", ACC)], 1.0, ya + 0.58, size=22, ha="center")
        r8 = rot_m([(r"a=-8{,}0\ \mathrm{m/s^2}", ACC)], 0.0, 0.3 + SY * float(tri(0.0)) + 0.46, size=21, ha="center")
        r4a = rot_m([("+4{,}0", ACC)], -1.6, -0.62, size=20, ha="right")
        r4b = rot_m([("+4{,}0", ACC)], 1.6, -0.62, size=20, ha="left")
        # os rótulos nascem escalonados (nunca mais de ~1,5 s sem pixel mudando durante o congelamento)
        gap = max(0.3, min(1.6, (self.tb() - self.t - 6.0) / 4))
        frase(L([("@NAS RAMPAS: ", WH), ("a=0", ACC)]))
        self.wait(gap)
        self.rotulos(r0a, ritmo=0.5)
        self.wait(gap)
        self.rotulos(r0b, ritmo=0.5)
        self.wait(gap)
        self.rotulos(r8, ritmo=0.6)
        self.wait(gap)
        self.rotulos(r4a, ritmo=0.5)
        self.rotulos(r4b, ritmo=0.5)
        self.degrau("H.3", "nas rampas: a = 0; bico −8,0; base +4,0")
        self.ate_t(self.tb() - 1.2)
        self.marca("01_H1_quem_acelera")
        self.play(*[FadeOut(m) for m in (*ans, r0a, r0b, r8, r4a, r4b)], run_time=0.4)
        for m in ans:
            m.clear_updaters()
        self.remove(*ans, r0a, r0b, r8, r4a, r4b)
        # H.p1 · volta o filme: as setas andam com as quinas
        self.b()
        self.solta(rel)
        self.ate_t(self.tb() - 0.6)
        self.play(FadeOut(lin["m"]), run_time=0.3)
        self.remove(lin["m"])
        lin["m"] = None
        # H.4 · a pergunta nasce em y = −2,4 e sobe para o topo
        self.b()
        q = L([("@QUEM ACELERA NUMA ONDA?", WH)])
        self.escs(q, rmax=1.0, reserva=4.0)
        q2 = topo_txt("QUEM ACELERA NUMA ONDA?", 24)
        self.play(Transform(q, q2), run_time=1.0)
        self.degrau("H.4", "a pergunta sobe para o topo")
        self.fecha_ancora(keep=())
