"""yt_0092 · PB4 = B4-1 amplitudes diferentes, fio de aço (Moysés cap. 5 P6; alvo 14) · B4-2 fone de cancelamento (alvo 15)."""
from a92 import *  # noqa: F401,F403

# ── B4-1 · fio (vista de cima) ──
FY, FX0, FX1 = 2.45, -6.55, -0.95
KF = 2 * math.pi / 2.2          # número de onda na tela (u⁻¹)
MM = 0.11                       # u por mm de deslocamento (fora de escala, dito na legenda)
OF = np.array([-4.2, -1.45])    # origem dos fasores
SF = 0.45                       # u por mm nos fasores
A_MM = 2.0
ARES2 = (r"A_{\mathrm{res}}^2", X)


class Fio(VGroup):
    """Fio de aço com contas rosa sobre y = y₁ + y₂ (Problema 6): y₁ = A cos(kx − ωt + π/6), y₂ = 2A sen(ωt − kx)."""

    def __init__(self, cena):
        super().__init__()
        self._cn = (lambda c_: (lambda: c_))(cena)
        self.t0 = cena.tc()
        self.c1, self.c2, self.fio = VMobject(), VMobject(), VMobject()
        self.xs_c = np.arange(FX0 + 0.12, FX1, 0.24)
        self.contas = VGroup(*[Circle(radius=0.055).set_fill(BLOCO, 1).set_stroke(MAS, 1.6) for _ in self.xs_c])
        self.al = ValueTracker(1.0)
        self.add(self.c1, self.c2, self.fio, self.contas)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    @staticmethod
    def y1(x, t):
        return A_MM * np.cos(KF * (x - FX0) - OMT * t + math.pi / 6)

    @staticmethod
    def y2(x, t):
        return 2 * A_MM * np.sin(OMT * t - KF * (x - FX0))

    def atualiza(self):
        t = self._cn().tc() - self.t0
        xs = np.linspace(FX0, FX1, 260)
        a = self.al.get_value()
        for m, f, cor, w, op in ((self.c1, self.y1, X1, 1.6, 0.75), (self.c2, self.y2, X2, 1.6, 0.75)):
            m.set_points_as_corners([P3(x, FY + MM * f(x, t)) for x in xs]).set_stroke(cor, w, op * a)
        ys = self.y1(xs, t) + self.y2(xs, t)
        self.fio.set_points_as_corners([P3(x, FY + MM * y) for x, y in zip(xs, ys)]).set_stroke(STEEL, 2.6, a)
        yc = self.y1(self.xs_c, t) + self.y2(self.xs_c, t)
        for c, x, y in zip(self.contas, self.xs_c, yc):
            c.move_to(P3(x, FY + MM * y))
        return self


def gerador(x, y, cor, nome):
    b = RoundedRectangle(corner_radius=0.06, width=0.52, height=0.44).move_to(P3(x, y)).set_fill(BLOCO, 1).set_stroke(cor, 2.0)
    bt = Circle(radius=0.08).move_to(P3(x, y)).set_fill(cor, 1).set_stroke(width=0)
    t = txt(nome, 12.5, cor, up=False)
    t._coluna = False
    t._mini_cartao = True
    return VGroup(b, bt), t


class Triangulo(VGroup):
    """Ponteiro A (π/6) e ponteiro 2A ponta com cauda a π/6 + δ₁₂; resultante; arco âmbar de δ₁₂ na junta."""

    def __init__(self, d12=math.pi / 3, res=True):
        super().__init__()
        self.d = ValueTracker(d12)
        self.res = res
        self.v1 = seta(OF, OF + [1, 0], X1, w=3.4, ponta=0.2, larg=0.16)
        self.v2 = seta(OF, OF + [1, 0], X2, w=3.4, ponta=0.2, larg=0.16)
        self.vr = seta(OF, OF + [1, 0], X, w=4.6, ponta=0.24, larg=0.19)
        self.arc = VMobject()
        self.guia = VMobject()
        self.add(self.guia, self.arc, self.v1, self.v2, self.vr)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def pontos(self):
        a1 = math.pi / 6
        a2 = a1 + self.d.get_value()
        p1 = OF + SF * A_MM * np.array([math.cos(a1), math.sin(a1)])
        p2 = p1 + SF * 2 * A_MM * np.array([math.cos(a2), math.sin(a2)])
        return p1, p2, a1, a2

    def ares_mm(self):
        p1, p2, _, _ = self.pontos()
        return float(np.linalg.norm(p2 - OF)) / SF

    def atualiza(self):
        p1, p2, a1, a2 = self.pontos()
        self.v1.poe(OF, p1)
        self.v2.poe(p1, p2)
        if self.res and np.linalg.norm(p2 - OF) > 0.15:
            self.vr.poe(OF, p2)
            self.vr.set_opacity(1)
        else:
            self.vr.set_opacity(0)
        self.guia.become(tracejado(p1, p1 + 0.55 * np.array([math.cos(a1), math.sin(a1)]), GEO, w=1.2, op=0.7, dash=0.06))
        dd = (a2 - a1) % (2 * math.pi)
        self.arc.become(Arc(radius=0.36, start_angle=a1, angle=max(dd, 1e-3), arc_center=P3(*p1)).set_stroke(ANG, 2.4, 1 if dd > 0.05 else 0))
        return self


class PB4(C92P):
    ANTES = TIT["B3-2"]

    def corpo(self):
        self.b41()
        self.b42()

    # ═══════════════════ B4-1 (alvo 14) ═══════════════════
    def b41(self):
        self.an("B4-1")
        col = Col(self, [2.5, 1.62, 0.74, -0.14, -1.02, -1.9, -2.78])        # frações pedem mais que 0,75 u
        fio = Fio(self)
        g1, t1 = gerador(-7.12, 2.95, X1, "GERADOR 1 · A")
        g2, t2 = gerador(-7.12, 1.95, X2, "GERADOR 2 · 2A")
        poe_em(t1, -7.4, 3.30, "left")
        poe_em(t2, -7.4, 1.52, "left")
        hastes = VGroup(seg((-6.86, 2.95), (FX0, FY + 0.05), X1, 1.4, 0.8), seg((-6.86, 1.95), (FX0, FY - 0.05), X2, 1.4, 0.8))
        lfio = legenda("VISTA DE CIMA · DESLOCAMENTO FORA DE ESCALA · AS DUAS ONDAS NO MESMO SENTIDO", -6.55, 1.55 - 0.42)
        # B4-1.1 + p1 · o fio e os dois geradores
        L1a = col.lin([("@FIO DE AÇO: ", WH), (r"\varnothing\,1\ \mathrm{mm}\ \cdot\ ", WH), (r"\rho", MAS), (r"=8\ \mathrm{g/cm^3}", WH)])
        L1b = col.lin([FT, (r"=500\ \mathrm{N}\ \cdot\ ", WH), ("f", VEL), (r"=100\ \mathrm{Hz}", WH)])
        self.b()
        fio.al.set_value(0.0)
        self.add(fio)
        self.titulo_e(TIT["B4-1"], L1a, ritmo=0.6, extra=(fio.al.animate.set_value(1.0), DrawBorderThenFill(g1[0]), DrawBorderThenFill(g2[0]),
                                                       GrowFromCenter(g1[1]), GrowFromCenter(g2[1]), Create(hastes)))
        self.rotulos(t1, t2, lfio, ritmo=0.25)
        self.escs(L1b, rmax=1.2)
        self.degrau("B4-1.1", "fio de aço Ø 1 mm, ρ = 8 g/cm³, F_T = 500 N, f = 100 Hz; dois geradores na mesma ponta")
        # B4-1.2 + p2 · y₁, y₂, A = 2 mm
        L2a = col.lin([("y_1", X1), ("=A\\cos(", X1), kk_, ("x-", X1), om_, ("t+\\pi/6)", X1)])
        L2b = col.lin([("y_2", X2), ("=2A\\,\\mathrm{sen}(", X2), om_, ("t-", X2), kk_, ("x)", X2), (r"\qquad A=2\ \mathrm{mm}", WH)])
        self.b()
        self.escs(L2a, L2b, rmax=1.2)
        self.degrau("B4-1.2", "y₁ = A cos(kx − ωt + π/6) · y₂ = 2A sen(ωt − kx) · A = 2 mm")
        # B4-1.3 + p3 · seno → cosseno ; δ₁₂ = π/3 ; fasores e ângulo
        L3a = col.lin([(r"\mathrm{sen}(\omega t-kx)=\cos(kx-\omega t+\pi/2)", WH)])
        L3b = col.lin([(r"\delta_{12}", ANG), (r"=\pi/2-\pi/6=\pi/3", WH)])
        self.b()
        tri = Triangulo(res=False)
        self.add(tri)
        tri.set_opacity(0)
        self.play(tri.animate.set_opacity(1), run_time=0.01)
        p1, p2, a1, a2 = tri.pontos()
        la = rotulo_mu([("A", X1)], *(OF + (p1 - OF) / 2 + np.array([0.12, -0.30])), size=24)
        l2a = rotulo_mu([("2A", X2)], p1[0] + 0.40, (p1[1] + p2[1]) / 2, size=24)
        lpi = rotulo_mu([(r"\pi/3", ANG)], p1[0] - 0.30, p1[1] + 0.55, size=22)
        self.rotulos(la, l2a, lpi, ritmo=0.35)
        self.escs(L3a, L3b, rmax=1.2)
        self.degrau("B4-1.3", "sen(ωt − kx) = cos(kx − ωt + π/2) · δ₁₂ = π/2 − π/6 = π/3; ponteiros A e 2A ponta com cauda")
        # B4-1.4 + p4 · lei dos cossenos e resultante
        L4a = col.lin([ARES2, (r"=A^2+(2A)^2+2\cdot A\cdot 2A\cdot\cos(\pi/3)=7A^2", WH)])
        L4b = col.lin([ARES, (r"=\sqrt7\cdot 2\ \mathrm{mm}=5{,}3\ \mathrm{mm}", WH)])
        self.b()
        tri.res = True
        tri.vr.set_opacity(0)
        self.play(GrowFromPoint(tri.vr, P3(*OF)), run_time=0.5)
        lr = rotulo_mu([(r"\sqrt7\cdot 2\ \mathrm{mm}", X)], OF[0] - 0.05 + (p2[0] - OF[0]) / 2 - 0.82, OF[1] + (p2[1] - OF[1]) / 2 + 0.1, size=22)
        self.rotulos(lr, ritmo=0.35)
        self.escs(L4a, L4b, rmax=1.0, rmin=0.22)
        print(f"[fasor] A_res medido {tri.ares_mm():.4f} mm (√7·2 = {math.sqrt(7) * 2:.4f})")
        self.degrau("B4-1.4", "A_res² = A² + (2A)² + 2·A·2A·cos(π/3) = 7A² · A_res = √7·2 mm = 5,3 mm")
        # B4-1.5 + p5 · fase da resultante 71°
        L5a = col.lin([(r"\mathrm{tg}\,\delta", ANG), (r"=\frac{A\,\mathrm{sen}\frac{\pi}{6}+2A\,\mathrm{sen}\frac{\pi}{2}}{A\cos\frac{\pi}{6}+2A\cos\frac{\pi}{2}}", WH)])
        L5b = col.lin([(r"=\frac{\frac12+2}{\sqrt3/2}=\frac{5}{\sqrt3}\Rightarrow", WH), dl_, (r"=71^\circ", WH)])
        self.b()
        ang = math.atan2(p2[1] - OF[1], p2[0] - OF[0])
        print(f"[fasor] fase da resultante {math.degrees(ang):.2f}°")
        a71 = arco(OF, 0.55, 0, ang, ANG, 2.4)
        ref = tracejado(OF, OF + [1.2, 0], GEO, w=1.2, op=0.7, dash=0.07)
        l71 = rotulo_mu([(r"71^\circ", ANG)], OF[0] + 0.85, OF[1] + 0.38, size=22)
        self.play(Create(ref), Create(a71), run_time=0.6)
        self.rotulos(l71, ritmo=0.35)
        self.escs(L5a, L5b, rmax=1.0, rmin=0.22)
        self.degrau("B4-1.5", "tg δ = (A sen π/6 + 2A sen π/2)/(A cos π/6 + 2A cos π/2) = (½ + 2)/(√3/2) = 5/√3 ⇒ δ = 71°")
        # p10 · selo AMPLITUDES E FASES QUAISQUER
        self.b()
        se = selo(-2.05, -3.05, "AMPLITUDES E FASES QUAISQUER", TURQ, size=15.0)
        se[1]._coluna = False
        self.play(DrawBorderThenFill(se[0]), run_time=0.4)
        self.rotulos(se[1], ritmo=0.3)
        self.degrau("B4-1.p10", "selo: amplitudes e fases quaisquer")
        # B4-1.6 + p6 · μ = ρπd²/4
        L6a = col.lin([mu_, (r"=", WH), (r"\rho", MAS), (r"\pi d^2/4", WH)])
        L6b = col.lin([(r"=8000\cdot\pi\cdot(1{,}0\cdot 10^{-3})^2/4=6{,}3\ \mathrm{g/m}", WH)])
        self.b()
        self.escs(L6a, L6b, rmax=1.2)
        self.degrau("B4-1.6", "μ = ρπd²/4 = 8000·π·(1,0·10⁻³)²/4 = 6,3 g/m")
        # B4-1.7 + p7 · v = √(F_T/μ) = 282 m/s ; I = ½μvω²A_res² ≈ 9,8 W
        L7a = col.lin([("v", VEL), ("=", WH), RZ([FT, ("/", WH), mu_]), (r"=\sqrt{500/6{,}3\cdot 10^{-3}}=282\ \mathrm{m/s}", WH)])
        L7b = col.lin([II, (r"=\tfrac12", WH), mu_, ("v", VEL), om_, ("^2", WH), ARES2, (r"\approx 9{,}8\ \mathrm{W}", WH)])
        self.b()
        self.escs(L7a, L7b, rmax=1.2)
        self.degrau("B4-1.7", "v = √(F_T/μ) = √(500/6,3·10⁻³) = 282 m/s · I = ½μvω²A_res² ≈ 9,8 W")
        # B4-1.8 + p8 · ponteiros giram: δ₁₂ varre uma volta, A_res vai de 6 mm a 2 mm
        L8a = col.lin([(r"I_{\mathrm{m\acute{a}x}}", CI), (r"\propto(A+2A)^2=9A^2", WH)])
        L8b = col.lin([(r"I_{\mathrm{m\acute{i}n}}", CI), (r"\propto(2A-A)^2=A^2", WH), (r"\qquad", WH), ("@RAZÃO = 9", WH)])
        self.b()
        self.sai(la, l2a, lpi, lr, l71, a71, ref, rt=0.3)
        rd = Leitor([ARES, ("=", WH)], tri.ares_mm, r"\ \mathrm{mm}", -6.9, -0.25, cor=X)
        self.add(rd)                      # leitura viva (aparece com a régua do relógio)
        self.play(tri.d.animate(rate_func=smooth).set_value(2 * math.pi), run_time=1.6)
        self.wait(0.4)
        self.play(tri.d.animate(rate_func=smooth).set_value(3 * math.pi), run_time=2.0)
        self.wait(0.4)
        self.play(tri.d.animate(rate_func=smooth).set_value(math.pi / 3 + 2 * math.pi), run_time=1.2)
        self.escs(L8a, L8b, rmax=1.2)
        self.degrau("B4-1.8", "ponteiros giram: A_res 6 mm (δ₁₂ = 0) → 2 mm (δ₁₂ = π); I_máx ∝ 9A², I_mín ∝ A², razão 9")
        # B4-1.9 + p9 · o mínimo não é zero (menor valor tracejado)
        L9 = col.lin([("@AMPLITUDES DIFERENTES ", WH), (r"\Rightarrow", WH), ("@ O MÍNIMO NÃO É ZERO", WH)])
        self.b()
        self.play(tri.d.animate(rate_func=smooth).set_value(3 * math.pi), run_time=1.0)
        pm = OF + SF * 2.0 * np.array([math.cos(math.pi / 6 + math.pi), math.sin(math.pi / 6 + math.pi)])
        tmin = tracejado(OF, pm, X, w=3.0, op=1.0, dash=0.07)
        lmin = rotulo_mu([(r"2\ \mathrm{mm}", X)], pm[0] - 0.42, pm[1] - 0.12, size=22)
        self.play(Create(tmin), run_time=0.5)
        self.rotulos(lmin, ritmo=0.35)
        self.escs(L9, rmax=1.0, rmin=0.22)
        self.degrau("B4-1.9", "amplitudes diferentes ⇒ o mínimo não é zero; menor resultante (2 mm) tracejada")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("14_B4-1_fio_de_aco_amplitudes_diferentes")
        self.fecha_ancora(keep=())

    # ═══════════════════ B4-2 (alvo 15) ═══════════════════
    def b42(self):
        self.an("B4-2")
        col = Col(self, LIN)
        PX, PY, PL = -7.0, 2.05, 6.0
        g, eps = ValueTracker(1.0), ValueTracker(0.0)
        t0 = self.tc()
        cn = (lambda c_: (lambda: c_))(self)

        class Osc(VMobject):
            def __init__(s_, kind):
                super().__init__()
                s_.kind = kind
                s_.add_updater(lambda m: m.atualiza())
                s_.atualiza()

            def atualiza(s_):
                t = cn().tc() - t0
                xs = np.linspace(0, PL, 300)
                ph = 2 * math.pi * xs / 1.6 - OMT * t
                if s_.kind == "r":
                    y, cor, w = 0.7 * np.cos(ph), X2, 2.6
                elif s_.kind == "a":
                    y, cor, w = -0.7 * g.get_value() * np.cos(ph - eps.get_value()), X1, 2.6
                else:
                    y, cor, w = 0.7 * (np.cos(ph) - g.get_value() * np.cos(ph - eps.get_value())), X, 4.2
                s_.set_points_as_corners([P3(PX + a, PY + b) for a, b in zip(xs, y)]).set_stroke(cor, w)
                return s_
        eixo = seg((PX, PY), (PX + PL, PY), DIM, 1.4)
        lpn = rmix([("@RUÍDO", X2), ("@ · ANTIRRUÍDO", X1), ("@ · RESTO (SOMA)", X)], PX, PY + 1.0, tsize=13.0, ha="left", leg_=True)
        # p1 · ruído e antirruído
        self.b()
        orr, oa, osm = Osc("r"), Osc("a"), Osc("s")
        oa.set_stroke(opacity=0)
        osm.set_stroke(opacity=0)
        self.add(orr)
        self.titulo(TIT["B4-2"], rt=0.8, extra=(Create(eixo),))
        self.rotulos(lpn, ritmo=0.3)
        self.degrau("B4-2.p1", "ruído (laranja-escuro) andando")
        # B4-2.1 + p1 · antirruído: δ = π ⇒ soma = 0
        L1 = col.lin([("@ANTIRRUÍDO: ", WH), dl_, (r"=\pi\Rightarrow\mathrm{soma}=0", WH)])
        self.b()
        self.add(oa, osm)
        self.escs(L1, rmax=1.2)
        self.degrau("B4-2.1", "antirruído com meia volta de fase: soma = 0")
        # B4-2.2 + p2 · 90 % ⇒ resto 0,10 A ⇒ 1 %
        L2a = col.lin([("@AMPLITUDE 90 %: RESTO = ", WH), (r"1-0{,}9=0{,}10\,A", WH)])
        L2b = col.lin([(r"\Rightarrow ", WH), II, (r"=0{,}10^2=1\%", WH)])
        self.b()
        self.play(g.animate.set_value(0.9), run_time=1.0)
        self.escs(L2a, L2b, rmax=1.2)
        self.degrau("B4-2.2", "amplitude 90 %: resto 1 − 0,9 = 0,10 A ⇒ I = 1 %")
        # B4-2.3 + p3 · atraso Δt = 20 µs ⇒ ε = ωΔt
        L3 = col.lin([("@ATRASO ", WH), (r"\Delta t=20\ \mu\mathrm{s}\Rightarrow ", WH), (r"\varepsilon", ANG), ("=", WH), om_, (r"\Delta t", WH)])
        self.b()
        self.play(g.animate.set_value(1.0), run_time=0.8)
        self.escs(L3, rmax=1.2)
        self.degrau("B4-2.3", "atraso Δt = 20 µs ⇒ ε = ωΔt")
        # eixos do gráfico do fone (antes dos pontos)
        GX2, GY2, SXF, SY2 = -6.8, -3.05, 0.25, 0.85
        ax = VGroup(seg((GX2, GY2), (GX2 + 25 * SXF, GY2), DIM, 1.8), seg((GX2, GY2), (GX2, GY2 + 4.25 * SY2), DIM, 1.8))
        tk = VGroup(*[seg((GX2 + k * SXF, GY2 - 0.05), (GX2 + k * SXF, GY2 + 0.05), DIM, 1.4) for k in (0, 5, 10, 15, 20, 25)])
        tkl = [rotulo_mu([(str(k), GEO)], GX2 + k * SXF, GY2 - 0.27, size=20) for k in (0, 5, 10, 15, 20, 25)]
        lfk = rotulo_mu([(r"f\ (\mathrm{kHz})", GEO)], GX2 + 25 * SXF + 0.62, GY2 + 0.02, size=20)
        lyy = rotulo_mu([(r"I_{\mathrm{resto}}/I_{\mathrm{ru\acute{\i}do}}", CI)], GX2 + 1.05, GY2 + 4.25 * SY2 + 0.25, size=22)
        sem = tracejado((GX2, GY2 + SY2), (GX2 + 25 * SXF, GY2 + SY2), GEO, w=1.4, op=0.9, dash=0.10)
        lsem = rmix([("@SEM FONE", GEO)], GX2 + 25 * SXF + 0.12, GY2 + SY2 - 0.06, tsize=12.5, ha="left", leg_=True)

        def R(fk):
            return 4 * math.sin(math.pi * fk * 1e3 * 20e-6) ** 2

        def pto(fk):
            d = Circle(radius=0.09).move_to(P3(GX2 + fk * SXF, GY2 + R(fk) * SY2)).set_fill(BLOCO, 1).set_stroke(ANG, 2.2)
            d.set_z_index(6)
            return d
        # B4-2.4 + p4 · 1 kHz: ε = 0,13 rad ⇒ resto 0,13 A ⇒ 1,6 %
        L4a = col.lin([(r"1\ \mathrm{kHz}:\ ", WH), (r"\varepsilon", ANG), (r"=2\pi\cdot 1000\cdot 20\cdot 10^{-6}=0{,}13\ \mathrm{rad}", WH)])
        L4b = col.lin([(r"\Rightarrow\ ", WH), ("@RESTO ", WH), (r"2A\,\mathrm{sen}(\varepsilon/2)=0{,}13A\Rightarrow 1{,}6\%", WH)])
        self.b()
        self.play(eps.animate.set_value(0.1257), *[Create(m) for m in ax], *[Create(m) for m in tk], run_time=0.8)
        self.rotulos(*tkl, lfk, lyy, ritmo=0.2)
        p1k = pto(1)
        l1k = rmix([("@1 kHz: 1,6 %", ANG)], GX2 + 0.22, GY2 + 1.22, tsize=13.0, ha="left", leg_=True)
        g1k = seg((GX2 + 1 * SXF, GY2 + 0.12), (GX2 + 1 * SXF, GY2 + 1.08), ANG, 1.0, 0.7)
        self.play(GrowFromCenter(p1k), Create(g1k), run_time=0.4)
        self.rotulos(l1k, ritmo=0.3)
        self.escs(L4a, L4b, rmax=1.1)
        print(f"[fone] 1 kHz: resto {100 * R(1):.2f} % ; 10 kHz: {100 * R(10):.1f} % ; cruza 100 % em {1 / (6 * 20e-6) / 1e3:.2f} kHz")
        self.degrau("B4-2.4", "1 kHz: ε = 2π·1000·20·10⁻⁶ = 0,13 rad ⇒ resto 2A sen(ε/2) = 0,13A ⇒ 1,6 %")
        # B4-2.5 + p5 · 10 kHz: ε = 1,26 rad ⇒ 1,18A ⇒ 138 %
        L5a = col.lin([(r"10\ \mathrm{kHz}:\ ", WH), (r"\varepsilon", ANG), (r"=1{,}26\ \mathrm{rad}", WH)])
        L5b = col.lin([(r"\Rightarrow\ ", WH), ("@RESTO ", WH), (r"1{,}18A\Rightarrow 138\%", WH)])
        self.b()
        self.play(eps.animate.set_value(1.2566), run_time=1.2)
        p10 = pto(10)
        l10 = rmix([("@10 kHz: 138 %", ANG)], GX2 + 10 * SXF + 0.22, GY2 + R(10) * SY2 - 0.28, tsize=13.0, ha="left", leg_=True)
        self.play(GrowFromCenter(p10), Create(sem), run_time=0.5)
        self.rotulos(l10, lsem, ritmo=0.3)
        self.escs(L5a, L5b, rmax=1.1)
        self.degrau("B4-2.5", "10 kHz: ε = 1,26 rad ⇒ resto 1,18A ⇒ 138 % (pior que sem fone)")
        # B4-2.6 + p6 · curva inteira 4 sen²(πfΔt) com AJUDA e PIORA
        L6 = col.lin([(r"I_{\mathrm{resto}}/I_{\mathrm{ru\acute{\i}do}}", CI), (r"=4\,\mathrm{sen}^2(\pi f\Delta t)", WH)])
        self.b()
        cur = CursorT(self, 25 / 3.0, 25.0)
        cv = Curva(R, cur, GX2, GY2, SXF, SY2, 25.0, WH, w=3.2)
        self.add(cv)
        self.wait(3.1)
        fs = np.linspace(0, 25, 300)
        Rs = np.array([R(f) for f in fs])
        aj = Polygon(*[P3(GX2 + f * SXF, GY2 + min(r, 1) * SY2) for f, r in zip(fs, Rs)], P3(GX2 + 25 * SXF, GY2), P3(GX2, GY2)).set_stroke(width=0).set_fill(CI, 0.22)
        mk = Rs > 1
        fp = fs[mk]
        pi_ = Polygon(*[P3(GX2 + f * SXF, GY2 + R(f) * SY2) for f in fp], P3(GX2 + fp[-1] * SXF, GY2 + SY2), P3(GX2 + fp[0] * SXF, GY2 + SY2)).set_stroke(width=0).set_fill(HEAT, 0.26)
        for m in (aj, pi_):
            m.set_z_index(-1)
        laj = rmix([("@AJUDA", CI)], GX2 + 3.0 * SXF, GY2 + 0.55, tsize=14.0)
        lpi = rmix([("@PIORA", HEAT)], GX2 + 17.5 * SXF, GY2 + 2.0 * SY2, tsize=14.0)
        self.play(FadeIn(aj), FadeIn(pi_), run_time=0.8)
        self.rotulos(laj, lpi, ritmo=0.3)
        self.escs(L6, rmax=1.1)
        self.degrau("B4-2.6", "I_resto/I_ruído = 4 sen²(πfΔt): curva por cursor; AJUDA abaixo de 1 (ciano), PIORA acima (vermelho-laranja)")
        # p7 · ícone do fone: grave ajuda, agudo a espuma
        self.b()
        fo = fone_icone(-1.05, 0.85, s=0.55)
        lfo = rmix([("@GRAVE: AJUDA · AGUDO: A ESPUMA", GEO)], -1.75, 0.80, tsize=13.0, ha="right", leg_=True)
        self.play(*[Create(m) for m in fo], run_time=0.6)
        self.rotulos(lfo, ritmo=0.3)
        self.degrau("B4-2.p7", "ícone do fone: grave ajuda · agudo, a espuma")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("15_B4-2_fone_cancelamento")
        self.fecha_ancora(keep=())
