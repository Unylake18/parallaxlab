"""yt_0083 · PS = S1 síntese · S2 CTA e prévia do próximo (alvos 23–24)."""
from p83 import *  # noqa: F401,F403


class PS(C83):
    ANTES = TITULOS["B4-4"]

    def corpo(self):
        self.s1()
        self.s2()

    # ═══════════════════ S1 · SÍNTESE (alvo 23) ═══════════════════
    def s1(self):
        self.an("S1")
        mov, bc = self.bancada(1.0, 6.0, 0.0, nome="S1 bancada viva")
        br = self.barras(bc, mov)
        for x in (bc, br):
            x.al.set_value(0.0)
            x.atualiza()
        self.add(bc, br)
        p1 = PainelPag(-7.0, -0.6, 0.8, pag=TV)
        p2 = PainelPag(-7.0, -2.6, 0.8, pag=TV)
        rx1 = Fm([x1_], size=26, caneta=False).move_to(P3(-7.45, -0.6))
        rx2 = Fm([x2_], size=26, caneta=False).move_to(P3(-7.45, -2.6))
        tau = mov.tau
        cs = [p1.curva(mov.f1, tau, X1, w=3.2), p2.curva(mov.f2, tau, X2, w=3.2),
              env_pag(p1, lambda t: A_CM * np.cos(DW * np.asarray(t) / 2), tau, X1),
              env_pag(p2, lambda t: A_CM * np.sin(DW * np.asarray(t) / 2), tau, X2)]
        cur = cursor_v(p1.xt, tau, -3.45, 0.25)
        for r_ in (rx1, rx2):
            r_._coluna = False
        self.add(*cs, cur)
        mov.rel.taxa = 13.2 / max(20.0, self.alvo / FPS - self.t - 1.0)
        mov.solta(Exato(nome="S1 exato 6/0"))
        self.palco("S1 x1/x2", self.t, self.t, TV, 13.2)
        self.titulo(TITULOS["S1"], rt=0.6, extra=(bc.al.animate.set_value(1.0), br.al.animate.set_value(1.0), *E(p1, p2, ritmo=0.3)))
        self.pena(*bc.rots, rx1, rx2, ritmo=0.35)

        # Gatilho 0 (S.1): duas sublinhas
        self.b()
        self.escs(col(0, [x1_, "=", A_, *W(r"\cos(\Delta\omega t/2)\,\cos \bar{\omega}t")]),
                  col(1, [x2_, "=", A_, *W(r"\mathrm{sen}(\Delta\omega t/2)\,\mathrm{sen}\,\bar{\omega}t")]))
        # Gatilho 1 (S.2)
        self.b()
        self.esc(col(3, ["E_1", r"\approx", "E", *W(r"\cos^2(\Delta\omega t/2)"), r",\quad", "E_2", r"\approx", "E",
                          *W(r"\mathrm{sen}^2(\Delta\omega t/2)")]))
        # Gatilho 2 (S.3): Δω = ω₂ − ω₁ = κ/(m ω̄), emoldurado
        self.b()
        l3 = poe(Fm([dw_, "=", w2_, "-", w1_, "=", K_, "/(", m_, wb_, ")"], size=34), LIN[5] - 0.02, COLX + 0.2)
        self.esc(l3, reserva=2.0)
        mol = moldura(COLX, LIN[5] - 0.45, l3.get_right()[0] + 0.3, LIN[5] + 0.5)
        self.play(Create(mol), run_time=0.6)
        self.fim_ancora("23_S1_sintese", antes=0.5)

    # ═══════════════════ S2 · CTA E PRÉVIA (alvo 24) ═══════════════════
    def s2(self):
        self.an("S2")
        sai_ = self.snap() + [m for m in (self.h1, self.h2, self.wm) if m is not None and m in self.mobjects]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], self.semret_op.animate.set_value(1.0), run_time=0.45)
        self.remove(*sai_)
        self.h2 = None
        # CTA padrão, sozinho, sobre o fundo sem retícula
        CL = P3(0.0, 0.90)
        logo = self.logo(5.6).move_to(CL)
        aneis = VGroup(*[DashedVMobject(Circle(radius=r).move_to(CL), num_dashes=48).set_stroke(GEO, 2.5, opacity=op)
                         for r, op in ((2.10, 0.85), (2.45, 0.60))])
        ins = VGroup(txt("INSCREVA-SE PARA ACOMPANHAR", 36, WH), txt("OS PRÓXIMOS VÍDEOS", 36, WH)).arrange(DOWN, buff=0.14).move_to(P3(0.0, -2.55))
        self.play(FadeIn(logo, scale=0.96), *E(*aneis, ritmo=0.35), *[caneta(pend_txt(t_), ritmo=0.25) for t_ in ins], run_time=0.9)
        print(f"[cta] {self.lote} {self.t:.2f} CTA sozinho")
        aneis.add_updater(lambda m, dt: m.rotate(0.45 * dt, about_point=CL))

        # Gatilho 0 (S2.1): o CTA sai; a retícula volta e nasce a prévia (fileira de cinco blocos, molas iguais)
        self.b()
        aneis.clear_updaters()
        self.play(FadeOut(logo), FadeOut(aneis), FadeOut(ins), run_time=0.4)
        self.remove(logo, aneis, ins)
        # EDO de 5 massas, 6 molas iguais (k = 8,0 N/m), m = 0,5 kg; o 1º puxado 6 cm
        N, k, m = 5, 8.0, 0.5
        h = 1 / 240
        T_ = 30.0
        n = int(T_ / h)
        Y = np.zeros((n + 1, 2 * N))
        Y[0, 0] = 6.0

        def f(y):
            x, v = y[:N], y[N:]
            xe = np.r_[0.0, x, 0.0]
            a = (k * (xe[:-2] - x) + k * (xe[2:] - x)) / m
            return np.r_[v, a]
        y = Y[0].copy()
        for i in range(n):
            k1 = f(y); k2 = f(y + h / 2 * k1); k3 = f(y + h / 2 * k2); k4 = f(y + h * k3)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            Y[i + 1] = y
        En = 0.5 * m * Y[:, N:] ** 2 + k * Y[:, :N] ** 2
        En = En / En.max()
        print(f"[dinamica] S2 prévia: 5 massas, 6 molas k = {k} N/m (todas iguais), m = {m} kg, RK4 h = {h:.5f}")
        rel = Rel(self, tmax=T_ - 0.1)
        ji = lambda: int(round(rel() / h))
        xs0 = np.linspace(-4.8, 4.8, 5)
        piso = -0.3
        fixo = VGroup(chao(-6.3, 6.3, piso), parede(-6.0, piso, -1, h=1.4), parede(6.0, piso, 1, h=1.4))
        molas = [Mola(n=8, amp=0.12, w=2.4, e=0.05) for _ in range(N + 1)]
        blocos = [bloco_mob(0.7) for _ in range(N)]
        bordas = [RoundedRectangle(corner_radius=0.08, width=0.84, height=0.84).set_stroke(WH, 4.0, 0).set_fill(opacity=0) for _ in range(N)]
        cj = VGroup(*molas, *blocos, *bordas)

        def up(mm):
            j = ji()
            xb = xs0 + Y[j, :N] / 12.0
            ext = [-6.0] + [v for x_ in xb for v in (x_ - 0.35, x_ + 0.35)] + [6.0]
            for i in range(N + 1):
                molas[i].desenha(ext[2 * i], ext[2 * i + 1], piso + 0.35)
            for i in range(N):
                blocos[i].move_to(P3(xb[i], piso + 0.35))
                bordas[i].move_to(P3(xb[i], piso + 0.35)).set_stroke(WH, 4.0, 0.85 * float(En[j, i]))
        cj.add_updater(up)
        up(cj)
        nv = tx("PRÓXIMO VÍDEO", 0.0, 2.6, size=16, cor=TURQ)
        nv._coluna = False
        self.wm.set_opacity(0.45)
        self.play(self.semret_op.animate.set_value(0.0), FadeIn(self.wm), Create(fixo), FadeIn(cj), run_time=0.9)
        self.pena(nv, ritmo=0.4)
        rel.liga()
        q = tx("E SE FOSSEM TRÊS MASSAS? E CEM?", 0.0, -1.5, size=30, cor=WH)
        q._coluna = False
        self.esc(q, reserva=2.5)
        self.ate_t(self.alvo / FPS - 0.6)
        self.marca("24_S2_previa")
