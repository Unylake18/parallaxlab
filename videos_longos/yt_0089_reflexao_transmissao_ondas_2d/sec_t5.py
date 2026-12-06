"""yt_0089 · PT5 = B3-5 duas fontes: onde a água fica parada (alvos 19–20). Cuba Three.js com duas fontes em fase
(d = 12 cm = 2λ), câmera baixa 18° → de cima (1 u = 4,0 cm); Manim por cima: F₁, F₂, chave d, P sobre a faixa parada,
r₁ e r₂, e as quatro linhas paradas (hipérboles Δr = ±3,0 e ±9,0 cm) traçadas por cursor, recortadas na cuba."""
from c89col import *  # noqa: F401,F403

F1, F2 = np.array([-5.5, -2.2]), np.array([-2.5, -2.2])
PP_ = np.array([-5.03, 1.52])
RECT = (-7.6, -0.4, -2.2, 3.3)
ESC = 4.0                       # cm por u
LEG_B = "ALTURA AMPLIADA 2× · CÂMERA LENTA 10×"
LEG_C = "VISTA DE CIMA · CUBA · 1 u = 4,0 cm · CÂMERA LENTA 10×"


def hiperbole(dr_cm, n=500):
    """Ramo de r₂ − r₁ = Δr (em cm) com y ≥ −2,2, do vértice para fora; recortado na cuba. Lista de pontos (u)."""
    c = 1.5
    a = abs(dr_cm) / ESC / 2
    sg = -1.0 if dr_cm > 0 else 1.0           # Δr > 0: mais perto de F₁ (esquerda)
    pts = []
    if a < 1e-9:
        for y in np.linspace(-2.2, 3.3, n):
            pts.append(P3(-4.0, y))
        return pts
    b = math.sqrt(c * c - a * a)
    for s in np.linspace(0, 3.2, n):
        x = -4.0 + sg * a * math.cosh(s)
        y = -2.2 + b * math.sinh(s)
        if not (RECT[0] < x < RECT[1] and y < RECT[3]):
            break
        pts.append(P3(x, y))
    return pts


class LinhaCursor(VMobject):
    """Curva tracejada traçada por um cursor (fração 0→1 do comprimento)."""

    def __init__(self, pts, cor, w=2.0, op=1.0, dash=(0.12, 0.08)):
        super().__init__()
        p = np.array([[q[0], q[1]] for q in pts])
        self.p, self.cor, self.w, self.op, self.dash = p, cor, w, op, dash
        self.s = np.r_[0, np.cumsum(np.hypot(np.diff(p[:, 0]), np.diff(p[:, 1])))]
        self.fr = ValueTracker(0.0)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        L_ = self.s[-1] * self.fr.get_value()
        self.clear_points()
        a, first = 0.0, True
        dl, gp_ = self.dash
        while a < L_ - 1e-6:
            b = min(L_, a + dl)
            tt = np.linspace(a, b, 5)
            q = np.column_stack([np.interp(tt, self.s, self.p[:, 0]), np.interp(tt, self.s, self.p[:, 1])])
            if first:
                self.set_points_as_corners([P3(*r) for r in q])
                first = False
            else:
                self.start_new_path(P3(*q[0]))
                self.add_points_as_corners([P3(*r) for r in q[1:]])
            a += dl + gp_
        if first:
            self.set_points_as_corners([P3(*self.p[0]), P3(*self.p[0]) + RIGHT * 1e-4])
            self.set_stroke(self.cor, self.w, 0)
            return self
        self.set_stroke(self.cor, self.w, self.op)
        return self


class PT5(C89P):
    ANTES = TIT["B3-4"]

    def corpo(self):
        self.an("B3-5")
        t0 = self.tq(0)
        T2 = self.tq(1)

        def tw():
            return max(0.0, (self.tc() - t0) / 10.0)

        def el():
            return 50.0 + 40.0 * suave((self.tc() - T2) / 3.0)

        est = {"T3": None, "T4": None}

        def spec():
            if est["T3"] is None:
                return {"c": "b35", "tw": round(tw(), 4), "el": round(el(), 2), "tr": None}
            mx = min(1.0, max(0.0, (self.tc() - est["T3"]) / 1.0))
            if est["T4"] is not None:                      # v-final: depois da escrita a água volta a andar sob as linhas nodais
                mx = min(mx, max(0.0, 1.0 - (self.tc() - est["T4"]) / 1.2))
            return {"c": "b35", "tw": round(tw(), 4), "el": 90.0, "tr": None, "mix": round(mx, 3)}
        cam = Camada3D(self, spec)
        lgb = legenda(LEG_B, -7.4, -3.25)
        col = Col(self, LIN)
        # B3-5.1 + p1 · duas fontes em fase, câmera baixa
        L1 = col.lin([("@DUAS FONTES EM FASE · ", WH), ("d", GEO), (r"=12\ \mathrm{cm}=2", WH), la_])
        self.b()
        self.add(cam)
        self.titulo_e(TIT["B3-5"], L1, ritmo=0.6, extra=(cam.al.animate.set_value(1.0), self.semret_op.animate.set_value(1.0)))
        self.rotulos(lgb, ritmo=0.3)
        self.degrau("B3-5.1", "duas fontes em fase, d = 12 cm = 2λ; câmera baixa 18°")
        self.ate_t(self.tb() - 1.2)
        self.marca("19_B3-5_duas_fontes_baixa")
        # B3-5.2 + p2 · a câmera sobe; F₁, F₂, d, P, r₁, r₂
        L2 = col.lin([DR, ("=", WH), ("r_2", GEO), ("-", WH), ("r_1", GEO)])
        self.b()
        sai(self, lgb, rt=0.3)
        self.ate_t(T2 + 3.0)
        lgc = legenda(LEG_C, 0.6, -3.35)
        fs = VGroup(Dot(P3(*F1), radius=0.07, color=WH), Dot(P3(*F2), radius=0.07, color=WH))
        lf1 = rotulo_mu([("F_1", WH)], F1[0] - 0.42, F1[1] + 0.02, size=24)
        lf2 = rotulo_mu([("F_2", WH)], F2[0] + 0.42, F2[1] + 0.02, size=24)
        chd = VGroup(Line(P3(F1[0], -2.42), P3(F2[0], -2.42), stroke_width=2.0, color=GEO),
                     Line(P3(F1[0], -2.30), P3(F1[0], -2.54), stroke_width=2.0, color=GEO),
                     Line(P3(F2[0], -2.30), P3(F2[0], -2.54), stroke_width=2.0, color=GEO))
        ld = rotulo_mu([("d", GEO), (r"=12\ \mathrm{cm}", GEO)], -4.0, -2.85, size=22)
        aP = Circle(radius=0.15).move_to(P3(*PP_)).set_stroke(ANG, 3.8).set_fill(opacity=0)
        lP = rotulo_mu([("P", ANG)], PP_[0] + 0.48, PP_[1] + 0.14, size=24)
        s1 = Line(P3(*F1), P3(*PP_) + 0.13 * normalize(P3(*(F1 - PP_))), stroke_width=2.0, color=GEO)
        s2 = Line(P3(*F2), P3(*PP_) + 0.13 * normalize(P3(*(F2 - PP_))), stroke_width=2.0, color=GEO)
        m1, m2 = (F1 + PP_) / 2, (F2 + PP_) / 2
        lr1 = rotulo_mu([("r_1", GEO), (r"=15{,}0\ \mathrm{cm}", GEO)], -6.55, -2.74, size=22)
        lr2 = rotulo_mu([("r_2", GEO), (r"=18{,}0\ \mathrm{cm}", GEO)], -1.3, -2.74, size=22)
        q1 = F1 + 0.12 * (PP_ - F1)
        q2 = F2 + 0.08 * (PP_ - F2)
        gui1 = Line(P3(-6.55, -2.55), P3(*q1), stroke_width=1.2, color=GEO).set_stroke(opacity=0.7)
        gui2 = Line(P3(-1.3, -2.55), P3(*q2), stroke_width=1.2, color=GEO).set_stroke(opacity=0.7)
        print(f"[fio] r1 {np.hypot(-6.55 - q1[0], -2.55 - q1[1]):.2f} u · r2 {np.hypot(-1.3 - q2[0], -2.55 - q2[1]):.2f} u (máx 1,6)")
        lmapa = legenda("CLARO = A ÁGUA SOBE E DESCE MUITO · ESCURO = FICA PARADA", -7.6, -3.38)
        def fundo(m):
            return RoundedRectangle(corner_radius=0.1, width=m.width + 0.22, height=m.height + 0.14).set_fill("#0B1B2B", 0.80).set_stroke(width=0).move_to(m)
        pills = VGroup(fundo(lP))
        self.play(GrowFromCenter(fs[0]), GrowFromCenter(fs[1]), Create(chd), run_time=0.6)
        self.rotulos(lf1, lf2, ld, lgc, ritmo=0.35)
        self.play(Create(aP), Create(s1), Create(s2), FadeIn(pills), Create(gui1), Create(gui2), run_time=0.7)
        self.rotulos(lP, lr1, lr2, ritmo=0.4)
        self.escs(L2, rmax=1.4)
        self.degrau("B3-5.2", "vista de cima: F₁, F₂, d, P, r₁ = 15,0 cm, r₂ = 18,0 cm; Δr = r₂ − r₁")
        # B3-5.3 · crista com crista
        L3 = col.lin([DR, ("=n", WH), la_, ("@: CRISTA COM CRISTA ", WH), (r"(n=0,\pm 1,\pm 2\ldots)", WH)])
        self.linha_b(L3, rmax=1.4)
        self.degrau("B3-5.3", "Δr = nλ: crista com crista")
        # B3-5.4 · crista com vale → parada
        L4 = col.lin([DR, (r"=(n+\tfrac{1}{2})", WH), la_, ("@: CRISTA COM VALE → PARADA", WH)])
        self.linha_b(L4, rmax=1.4)
        self.degrau("B3-5.4", "Δr = (n + ½)λ: crista com vale → parada")
        # B3-5.5 · P: 18,0 − 15,0 = 3,0 cm = λ/2 (18,0 e 15,0 voam dos segmentos)
        self.b()
        p5 = [("P:\\ ", ANG), DR, (r"=18{,}0-15{,}0=3{,}0\ \mathrm{cm}=", WH), la_, (r"/2\ \Rightarrow\ ", WH)]
        L5 = col.poe(linha(p5 + [("@PARADA", WH)]))
        fm = L5.submobjects[0]
        gl = glifos(L5)
        n0 = len(ii(p5, 0)) + len(ii(p5, 1))
        i18, i15 = list(range(n0 + 1, n0 + 5)), list(range(n0 + 6, n0 + 10))
        self.escreve(L5, voos=[(lr2[0][3:7], i18), (lr1[0][3:7], i15)], ritmo=self.ritmo_ate(L5, extra_t=1.0, rmax=1.4), nota="18,0 e 15,0 dos segmentos")
        self.degrau("B3-5.5", "P: Δr = 18,0 − 15,0 = 3,0 cm = λ/2 ⇒ parada")
        # B3-5.6 + p3 · quatro linhas paradas traçadas por cursor; crista com crista em branco fino
        self.b()
        est["T3"] = self.tc()
        self.wait(1.0)
        print(f"[cuba] B3-5 água dissolvida no mapa de amplitude média em {self.t:.2f} s")
        self.rotulos(lmapa, ritmo=0.25)
        nod = [LinhaCursor(hiperbole(d), "#F5F7FF", w=2.4, op=0.88) for d in (3.0, -3.0, 9.0, -9.0)]
        cri = [LinhaCursor(hiperbole(d), WH, w=1.2, op=0.5, dash=(0.08, 0.08)) for d in (0.0, 6.0, -6.0)]
        self.add(*nod, *cri)
        self.play(*[m.fr.animate(rate_func=linear).set_value(1.0) for m in nod + cri], run_time=3.0)
        L6 = col.lin([("|", WH), DR, (r"|\le ", WH), ("d", GEO), (r":\ (n+\tfrac{1}{2})\cdot 6{,}0\ \mathrm{cm}<12\ \mathrm{cm}\Rightarrow n=0,\,1", WH)])
        L6b = col.lin([DR, (r"=\pm 3{,}0\ \mathrm{e}\ \pm 9{,}0\ \mathrm{cm}\ \to\ ", WH), ("@4 LINHAS", WH)])
        self.escs(L6, L6b, rmax=1.4)
        self.degrau("B3-5.6", "|Δr| ≤ d: n = 0, 1 · Δr = ±3,0 e ±9,0 cm → 4 linhas; hipérboles traçadas por cursor")
        est["T4"] = self.tc()
        sai(self, lmapa, rt=0.4)
        print(f"[cuba] B3-5 a água volta a andar sob as linhas nodais em {self.t:.2f} s")
        self.ate_t(self.alvo / FPS - 2.0)
        self.marca("20_B3-5_duas_fontes_de_cima")
        self.play(cam.al.animate.set_value(0.0), self.semret_op.animate.set_value(0.0), run_time=0.6)
        self.fecha_ancora(keep=())
