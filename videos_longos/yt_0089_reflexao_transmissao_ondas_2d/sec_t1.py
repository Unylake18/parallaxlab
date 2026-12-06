"""yt_0089 · PT1 = B3-1 da corda para a água: frentes de onda (alvos 13–14). Cuba Three.js como fundo (câmera baixa 22° →
de cima 90° em 3 s, sem girar), Manim por cima: crista destacada, raios lima, chave λ₁, régua → frentes retas.
Água: f = 5,0 Hz, v = 0,30 m/s, λ = 6,0 cm, câmera lenta 10× (tw = t/10), altura ampliada 4×. Vista de cima: 1 u = 6,0 cm."""
from c89col import *  # noqa: F401,F403

SRC = P3(-4.2, 0.4)
RECT = (-7.6, -0.8, -2.9, 3.3)
LEG_B = "ALTURA AMPLIADA 2× · CÂMERA LENTA 10×"
LEG_C = "VISTA DE CIMA · CUBA DE ONDAS · 1 u = 6,0 cm · ALTURA AMPLIADA 2× · CÂMERA LENTA 10×"


def circ_recortado(c, r, rect, n=220):
    """Pontos de um círculo recortados no retângulo (lista de trechos)."""
    th = np.linspace(0, 2 * np.pi, n)
    X_, Y_ = c[0] + r * np.cos(th), c[1] + r * np.sin(th)
    ok = (X_ > rect[0] + 0.02) & (X_ < rect[1] - 0.02) & (Y_ > rect[2] + 0.02) & (Y_ < rect[3] - 0.02)
    trechos, cur = [], []
    for x, y, k in zip(X_, Y_, ok):
        if k:
            cur.append(P3(x, y))
        elif cur:
            trechos.append(cur)
            cur = []
    if cur:
        if trechos and ok[0]:
            trechos[0] = cur + trechos[0]
        else:
            trechos.append(cur)
    return trechos


class CristaViva(VMobject):
    """Crista destacada que anda com a água (r = 5·tw − 0,25 + n, em u) com troca suave na faixa 1,6–3,4 u."""

    def __init__(self, tw, k_off, cor=X, w=6.0):
        super().__init__()
        self._tw = (lambda f: (lambda: f))(tw)
        self.k_off, self.cor, self.w = k_off, cor, w
        self.al = ValueTracker(1.0)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def raio(self):
        tw = self._tw()()
        return (5.0 * tw - 0.25) % 1.0 + self.k_off

    def atualiza(self):
        r = self.raio()
        op = float(np.clip((r - 1.7) / 0.3, 0, 1) * np.clip((2.85 - r) / 0.3, 0, 1)) * self.al.get_value()
        self.clear_points()
        tr = circ_recortado(SRC, r, RECT) if op > 0.01 else []
        first = True
        for t_ in tr:
            if len(t_) < 2:
                continue
            if first:
                self.set_points_as_corners(t_)
                first = False
            else:
                self.start_new_path(t_[0])
                self.add_points_as_corners(t_[1:])
        if first:
            self.set_points_as_corners([SRC, SRC + RIGHT * 1e-4])
            self.set_stroke(self.cor, self.w, 0)
            return self
        self.set_stroke(self.cor, self.w, op)
        return self


class PT1(C89P):
    ANTES = TIT["B2-6"]

    def corpo(self):
        self.an("B3-1")
        t0 = self.tq(0)
        T2 = self.tq(1)                       # B3-1.p2: a câmera sobe em 3 s
        est = {"tr": None}

        def tw():
            return max(0.0, (self.tc() - t0) / 10.0)

        def el():
            u = (self.tc() - T2) / 3.0
            return 50.0 + 40.0 * suave(u)

        def spec():
            return {"c": "b31", "tw": round(tw(), 4), "el": round(el(), 2), "tr": est["tr"]}
        cam = Camada3D(self, spec)
        lgb = legenda(LEG_B, -7.4, -3.2)
        col = Col(self, LIN)
        L1 = col.lin([("y", X), ("(x,z,t)", WH), ("@: A ÁGUA SOBE E DESCE", WH)])
        # B3-1.1 + p1 · a cuba nasce (câmera baixa); o véu esmaece a retícula
        self.b()
        self.add(cam)
        self.titulo_e(TIT["B3-1"], L1, ritmo=0.6, extra=(cam.al.animate.set_value(1.0), self.semret_op.animate.set_value(1.0)))
        self.rotulos(lgb, ritmo=0.3)
        self.degrau("B3-1.1", "cuba de ondas (Three.js), câmera baixa 22°; y(x,z,t): a água sobe e desce")
        self.ate_t(self.tb() - 1.2)
        self.marca("13_B3-1_cuba_camera_baixa")
        # B3-1.p2 · a câmera sobe até 90° em ~3 s, sem girar
        self.b()
        sai(self, lgb, rt=0.3)
        lgc = legenda(LEG_C, -7.6, -3.25)
        self.ate_t(T2 + 1.2)
        self.rotulos(lgc, ritmo=0.18)
        self.degrau("B3-1.p2", "câmera sobe até a vista de cima (1 u = 6,0 cm)")
        # B3-1.2 · frente de onda: a crista inteira
        L2 = col.lin([("@FRENTE DE ONDA: A CRISTA INTEIRA", WH)])
        L2b = col.lin([("@(FASE CONSTANTE)", WH)])
        self.b()
        cA, cB, cC = CristaViva(tw, 1.0), CristaViva(tw, 2.0), CristaViva(tw, 3.0)
        pf = pilula("FRENTE DE ONDA", -6.25, 2.95, size=13.0, cor=WH)
        self.play(Create(cA), Create(cB), Create(cC), run_time=0.6)
        self.add(cA, cB, cC)
        self.rotulos(pf[1], ritmo=0.4, extra=(FadeIn(pf[0]),))
        self.add(pf)
        self.escs(L2, L2b, rmax=1.4)
        self.degrau("B3-1.2", "crista destacada anda com a água; FRENTE DE ONDA")
        # B3-1.3 · raio perpendicular à frente
        L3 = col.lin([("@RAIO: PERPENDICULAR À FRENTE", LIM)])
        self.b()
        raios = VGroup(*[SetaF(SRC + 0.3 * P3(math.cos(a), math.sin(a)), SRC + 2.75 * P3(math.cos(a), math.sin(a)), LIM, w=2.4, ponta=0.18, larg=0.14)
                         for a in np.radians([0.0, 125.0, 235.0])])
        self.play(*[Create(r_) for r_ in raios], run_time=0.8)
        self.escs(L3, rmax=1.4)
        self.degrau("B3-1.3", "três raios lima saindo da fonte")
        # B3-1.4 · f, v e λ₁ = 6,0 cm; chave λ₁ entre r = 2 e 3 u
        L4 = col.lin([("f", VEL), (r"=5{,}0\ \mathrm{Hz}\ \cdot\ ", WH), ("v_1", VEL), (r"=0{,}30\ \mathrm{m/s}", WH)])
        L4b = col.lin([la1, ("=", WH), ("v_1", VEL), ("/", WH), ("f", VEL), (r"=0{,}30/5{,}0=0{,}060\ \mathrm{m}=6{,}0\ \mathrm{cm}", WH)])
        self.b()
        a = 0.0
        u_, n_ = P3(1.0, 0.0), P3(0.0, -1.0)
        p2, p3 = SRC + 2.0 * u_ + 0.24 * n_, SRC + 3.0 * u_ + 0.24 * n_
        chl = VGroup(Line(p2, p3, stroke_width=2.4, color=LIM), Line(p2 - 0.1 * n_, p2 + 0.1 * n_, stroke_width=2.4, color=LIM),
                     Line(p3 - 0.1 * n_, p3 + 0.1 * n_, stroke_width=2.4, color=LIM))
        ll = rotulo_mu([la1], 0, 0, size=24)
        ll.move_to((p2 + p3) / 2 + 0.36 * n_)
        fundo_l = RoundedRectangle(corner_radius=0.12, width=ll.width + 0.22, height=ll.height + 0.16).set_fill(PILULA, 0.85).set_stroke(width=0).move_to(ll)
        self.play(Create(chl), FadeIn(fundo_l), run_time=0.5)
        self.rotulos(ll, ritmo=0.4)
        self.escs(L4, L4b, rmax=1.4, reserva=1.6)
        tm = t0 + 0.5 + 2.0 * math.floor((self.tb() - 0.6 - t0 - 0.5) / 2.0)
        self.ate_t(max(self.t, tm))
        print(f"[cuba] B3-1 marca: crista destacada em r = {(5 * tw() - 0.25) % 1.0 + 2.0:.3f} u (alvo 2,0)")
        self.marca("14_B3-1_frentes_de_cima")
        # B3-1.5 + p3 · a fonte vira régua: frentes retas; raio horizontal
        L5 = col.lin([("@PONTO → CÍRCULOS · RÉGUA → RETAS", WH)])
        self.b()
        est["tr"] = math.ceil((round(tw(), 4) + 0.06) * 10.0 - 1e-6) / 10.0
        for m in (cA, cB, cC):
            m.clear_updaters()
        sai(self, cA, cB, cC, raios, chl, ll, fundo_l, pf, rt=0.4)
        rh = SetaF((-7.25, 0.4), (-4.0, 0.4), LIM, w=2.6, ponta=0.2, larg=0.15)
        self.play(Create(rh), run_time=0.7)
        self.escs(L5, rmax=1.4)
        self.degrau("B3-1.5", f"régua na borda esquerda (tr = {est['tr']:.1f} s real): frentes retas; raio horizontal")
        # saída: a cuba e o véu saem juntos (0,6 s)
        self.ate_t(self.alvo / FPS - 1.1)
        self.play(cam.al.animate.set_value(0.0), self.semret_op.animate.set_value(0.0), run_time=0.6)
        self.fecha_ancora(keep=())
