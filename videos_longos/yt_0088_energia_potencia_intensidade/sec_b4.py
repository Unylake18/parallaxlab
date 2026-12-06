"""yt_0088 · PB4 = B4-1 exemplo: alguém sacudindo um varal (alvo 18). Postes em x = −7,0 e −1,0 (9 m ⇒ 2/3 u/m),
deslocamento 20/3 u/m (AMPLIADO 10× exato), eixo y = 1,0; medidor P_méd em x = −0,5."""
from a88 import *  # noqa: F401,F403
from a88 import _casa, _base_y  # noqa: F401

V3, W3, A3 = 12.0, 4 * math.pi, 0.075
K3 = W3 / V3
SXV, SYV = 6.0 / 9.0, 20.0 / 3.0
PMAX3, PMED3 = 3.00 * W3 ** 2 * A3 ** 2, 0.5 * 3.00 * W3 ** 2 * A3 ** 2


class Varal(VMobject):
    """Fio do varal vivo: y = a·A3·cos(k x − ω t); cf = fração nascida (da mão para a direita)."""

    def __init__(self, rel, amp, cf, w=2.4, cor=STEEL):
        super().__init__()
        self._rel = (lambda r_: (lambda: r_))(rel)
        self.amp, self.cf, self.w, self.cor = amp, cf, w, cor
        self.xg = np.linspace(0, 9.0, 600)
        self.joint_type = LineJointType.ROUND
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def y(self, xs):
        return 1.0 + SYV * self.amp.get_value() * A3 * np.cos(K3 * xs - W3 * self._rel()())

    def atualiza(self):
        k = max(2, int(len(self.xg) * self.cf.get_value()))
        xs = self.xg[:k]
        self.set_points_as_corners([P3(-7.0 + SXV * float(x), float(y)) for x, y in zip(xs, self.y(xs))])
        self.set_stroke(self.cor, self.w, 1.0 if self.cf.get_value() > 0.002 else 0.0)
        return self


class PB4(C88P):
    ANTES = TIT["B3-4"]

    def corpo(self):
        self.an("B4-1")
        col = Coluna(self, COL_YS)
        rel = Relogio(self, t=0.0).liga(de=0.0)
        amp, cf = ValueTracker(1.0), ValueTracker(0.0)
        fio = Varal(rel, amp, cf)
        postes = VGroup(*[seg((xp, 0.0), (xp, 2.0), STEEL, 5.0) for xp in (-7.0, -1.0)])
        mao = mao_box(-7.0, 1.0)
        mao.add_updater(lambda m: m.shift(UP * (float(fio.y(np.array([0.0]))[0]) - m[0].get_center()[1])))
        lg = leg("VARAL LONGO (9 m À MOSTRA) · DESLOCAMENTO AMPLIADO 10×", -7.0, -3.4)
        rmu = rot_m([mu_, (r"=0{,}250\,\mathrm{kg/m}\quad", WH), FT_, (r"=36{,}0\,\mathrm{N}\quad", WH), ("f", VEL), (r"=2{,}00\,\mathrm{Hz}\quad", WH), A_, (r"=7{,}5\,\mathrm{cm}", WH)], -6.9, -1.0, size=21, ha="left")
        med = Medidor(-0.5, -2.5, 2.0, lambda: (amp.get_value()) ** 2, rot=(), w=0.2)
        rpm = rot_m([PMED_], -0.5, -2.82, size=22, ha="center")
        ref = tracejado((-0.66, -0.5), (-0.34, -0.5), CI, 1.2, 0.9, dash=0.06)
        # B4-1.p1 · o varal nasce
        contas = VGroup(*[Circle(radius=0.09).set_fill(CONTA, 1).set_stroke(MAS, 1.2).set_z_index(4) for _ in range(18)])

        def up_c(m):
            xs = 0.5 * np.arange(1, 19)
            ys = fio.y(xs)
            k = cf.get_value()
            for i, c in enumerate(m):
                vis = 1.0 if xs[i] / 9.0 <= k else 0.0
                c.move_to(P3(-7.0 + SXV * float(xs[i]), float(ys[i])))
                c.set_fill(CONTA, vis).set_stroke(MAS, 1.2, vis)
        contas.add_updater(up_c)
        up_c(contas)
        med.al.set_value(0.0)
        self.add(fio, contas, med, cf, amp)
        self.b()
        self.titulo(TIT["B4-1"], rt=1.2, extra=(*[Create(p) for p in postes], FadeIn(mao), med.al.animate.set_value(1.0), cf.animate(rate_func=linear).set_value(1.0), caneta(pend_txt(lg), ritmo=0.3)))
        self.degrau("B4-1.p1", "o varal nasce entre os postes")
        self.play(Create(ref), run_time=0.5)
        self.rotulos(rmu, rpm, ritmo=0.45)
        # B4-1.1 · v = √(36,0/0,250) = √144 = 12,0 m/s
        self.b()
        L1 = Fm([v_, "=", RZ([(r"36{,}0/0{,}250", WH)]), (r"=\sqrt{144}=12{,}0\,\mathrm{m/s}", WH)])
        col._lugar(L1)
        self.voaA(L1, [rmu], nota="números do varal")
        self.degrau("B4-1.1", "v = √(36,0/0,250) = √144 = 12,0 m/s")
        # B4-1.2 · μ v = 3,00 kg/s; ω = 4π rad/s
        self.b()
        L2a = Fm([mu_, (r"\,", WH), v_, (r"=0{,}250\cdot 12{,}0=3{,}00\,\mathrm{kg/s}", WH)])
        L2b = Fm([om_, (r"=4\pi\ \mathrm{rad/s}", WH)])
        col.escreve(L2a, L2b, rmax=4.5)
        self.degrau("B4-1.2", "μ v = 3,00 kg/s · ω = 4π rad/s")
        # B4-1.3 · P_máx
        self.b()
        L3a = Fm([PMAX_, (r"=3{,}00\cdot(4\pi)^2\cdot(0{,}075)^2", WH)])
        L3b = Fm([(r"\ \ =3{,}00\cdot 157{,}9\cdot 0{,}005625=2{,}66\,\mathrm{W}", WH)])
        col.escreve(L3a, L3b, rmax=4.5)
        self.degrau("B4-1.3", "P_máx = 3,00 · 157,9 · 0,005625 = 2,66 W")
        # B4-1.4 · P_méd
        self.b()
        L4 = Fm([PMED_, (r"=\frac{1}{2}\cdot 2{,}66=1{,}33\,\mathrm{W}", WH)])
        col.escreve(L4, rmax=4.5)
        self.degrau("B4-1.4", "P_méd = ½ · 2,66 = 1,33 W")
        # B4-1.5 + p2 · a pessoa cansa: A ÷ 10, P ÷ 100
        self.b()
        L5 = Fm([A_, (r"\div 10\to", WH), P_, (r"\div 100=13{,}3\,\mathrm{mW}", WH)])
        # curva de antes, tracejada e apagada (retrato no instante)
        xs0 = fio.xg
        ys0 = fio.y(xs0)
        antes = pct(-7.0 + SXV * xs0, ys0, STEEL, w=1.4, op=0.35, passo=0.12)
        self.add(antes)
        col._lugar(L5)
        self.play(amp.animate(rate_func=smooth).set_value(0.1), caneta(pend_txt(L5), ritmo=1.0), run_time=2.2)
        self._reg_pena(L5)
        self.degrau("B4-1.5", "A ÷ 10 → P ÷ 100 = 13,3 mW")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("18_B4-1_varal")
        self.fecha_ancora(keep=(), antes=0.45)
