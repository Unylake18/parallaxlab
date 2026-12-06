"""yt_0090 · PH = H1 a crista que foge do grupo (alvo 01). Palco largo: 6,0 m de x = −7,0 a +7,0 u, eixo y = 0,6,
ampliado 4×. Trem longo (λ = 2,0 m, σ = 1,5 m, x₀ = −4,5 m) e depois a fila de trens curtos (λ = 0,40 m, σ = 0,50 m,
x₀ = −1,5 m, D = 6,5 m), tudo pela soma exata dos modos (cadeia_modos.py v2)."""
from p90 import *  # noqa: F401,F403
from p90 import _base_y  # noqa: F401

T0L = 8.0          # o trem longo parte (relógio da âncora): a mão começa a mexer ≈ 8,3 s, o rabo sai ≈ 20,8 s
FASE_C = 2.62      # fase da portadora do trem curto: a crista seguida morre a ≈ 5,4 m, 7,9 s depois do lançamento
DT_MORTE = 7.93


class MotH1(Motor):
    def __init__(self, t0L, t0S, fase=FASE_C):
        super().__init__(None)
        self.L = cm.Pacote(2.0, 1.5, -4.5, "cadeia", AE, 60.0, AMP, -20.0)
        self.F = FilaMao(0.40, 0.50, -1.5, 6.5, n=8, fase=fase)
        self.xs = self.F.xs
        self.t0L, self.t0S = t0L, t0S
        self.f = self._f

    def _f(self, t):
        xs = self.xs
        z = np.zeros_like(xs)
        y = z.copy()
        e0 = z
        if t >= self.t0L:
            xl, yl, el, _ = self.L.em(t - self.t0L)
            y = y + np.interp(xs, xl, yl, left=0.0, right=0.0)
            e0 = np.interp(xs, xl, el, left=0.0, right=0.0)
        if t >= self.t0S:
            _, yf, ef, _ = self.F.em(t - self.t0S)
            y = y + yf
            envs = [e0] + list(ef)
        else:
            envs = [e0] + [z] * 8
        return xs, y, envs, z


class PH(C90P):
    def corpo(self):
        self.an("H1")
        a = ANC["H1"]
        tH3 = a["t"][a["gatilhos"][2][1]] - LEAD
        t0S = tH3 + 1.6 - DT_MORTE           # a mão manda o 1º trem curto logo depois do H.2 (≈ 23,2 s)
        rel = Relogio(self, t=0.0).liga()
        mot = MotH1(T0L, t0S)
        self.mot = mot
        cad = Cadeia(self, LARGO, mot, rel, mao=True, nome="H1 cadeia")
        pts = Pontos(self, cad, vg(0.40) * 0 + vphi(0.40), ntrens=9, auto=(0.3, -0.2), auto_de=2, vert=True, nome="H1")
        lg = leg(LEG4, -7.6, -3.42)
        self.add(cad, pts)
        self.titulo(TITULOS["H1"], rt=1.2, extra=(cad.nasce(1.4),))
        self.rotulos(lg, ritmo=0.35)
        lin = {"m": None}

        def frase(pares, reserva=0.15, rmax=2.0):
            if lin["m"] is not None:
                self.play(FadeOut(lin["m"]), run_time=0.3)
                self.remove(lin["m"])
            m = Lcent(pares, -2.4)
            lin["m"] = m
            self.escs(m, rmax=rmax, reserva=reserva)
            return m
        # H.1 · trem de ondas longas: crista e grupo juntos
        self.b()
        frase([("@ONDAS LONGAS: CRISTA E GRUPO JUNTOS", WH)], rmax=1.2)
        self.degrau("H.1", "trem longo λ = 2,0 m: crista (âmbar) e grupo (ciano) juntos")
        # o ponto âmbar do trem longo nasce quando o grupo já está no palco
        self.ate_t(T0L + 5.0)
        xc, xcs, hcs = cristas_do_trem(mot, 0, rel(), larg=1.2)
        pts.nasce(0, xc, "trem longo (crista mais alta)", vph=vphi(2.0))
        # H.2 · trem curto (1º da fila)
        self.b()
        frase([("@ONDAS CURTAS", WH)], rmax=1.0)
        self.degrau("H.2", "trem curto λ = 0,40 m (1º da fila, D = 6,5 m)")
        # âmbar do 1º trem curto: a crista que morre na frente logo depois do H.3
        self.ate_t(t0S + 2.6)
        t_ = rel()
        xc, xcs, hcs = cristas_do_trem(mot, 1, t_, larg=1.3)
        alvo_m = tH3 + 1.6
        prev = preve_morte(mot, 1, t_, [x for x, h in zip(xcs, hcs) if h > 0.3 * AMP], vphi(0.40))
        boas = [p for p in prev if p[2] <= 5.9] or prev
        x_esc, t_m, x_m = min(boas, key=lambda p: abs(p[1] - alvo_m))
        print(f"[h1] crista escolhida x0={x_esc:.3f} m morre em t={t_m:.2f} s (alvo {alvo_m:.2f}) em x={x_m:.2f} m")
        pts.nasce(1, x_esc, "1º trem curto", vph=vphi(0.40))
        # H.3 · a crista ultrapassa o grupo e some na frente
        self.b()
        frase([("@A CRISTA ULTRAPASSA O GRUPO E SOME NA FRENTE", WH)], rmax=0.36)
        self.degrau("H.3", "a crista âmbar ultrapassa o grupo e some na frente (anel)")
        self.ate_t(max(self.t + 1 / FPS, t_m + 0.15))
        self.marca("01_H1_crista_foge")
        # H.p1 · nasce outra crista lá atrás (ponto âmbar novo na traseira)
        self.b()
        t_ = rel()
        cs = [(i, centro_v(*mot.em(t_)[:1], mot.em(t_)[2][i])) for i in range(1, 9)]
        i_m, xc_m = min(cs, key=lambda c: abs(c[1] - 3.0))
        _, xcs, hcs = cristas_do_trem(mot, i_m, t_, larg=1.1)
        tras = [x for x in xcs if x < xc_m - 0.35]
        x_t = max(tras) if tras else xc_m - 0.55
        pts.nasce(i_m, x_t, "H.p1 crista nova na traseira", vph=vphi(0.40))
        self.degrau("H.p1", f"crista nova na traseira do trem {i_m} ganha um ponto âmbar")
        # H.4 · a pergunta nasce embaixo e sobe para o topo
        self.b()
        q = Lcent([("@" + PERGUNTA, WH)], -2.4, size=M_COL, tsize=T_COL * 1.04)
        if lin["m"] is not None:
            self.play(FadeOut(lin["m"]), run_time=0.3)
            self.remove(lin["m"])
            lin["m"] = None
        self.escs(q, rmax=0.8, reserva=4.0)
        self.play(q.animate.shift(UP * (3.05 - _base_y(q) - 0.0) + DOWN * 0.08), run_time=1.0)
        self.degrau("H.4", "a crista fugiu do grupo: qual é a velocidade da onda? (sobe para o topo)")
        # fila de trens curtos até o fim; tudo sai junto com o cabeçalho (o título do A1 abre sem cabeçalho)
        self._fecha(antes=0.45)
        sai_ = [m for m in self.snap()]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], FadeOut(self.h1), FadeOut(self.h2), run_time=0.4)
        self.remove(*sai_, self.h1, self.h2)
        self.h2 = None
        self.wait(1 / FPS)
