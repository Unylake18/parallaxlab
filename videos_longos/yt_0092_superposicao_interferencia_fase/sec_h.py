"""yt_0092 · PH = H1 três boias, três alturas (alvo 01): cuba Three.js (campo de altura) com três boias; réguas âmbar,
rótulos e a pergunta no Manim, presos às boias pela mesma projeção da câmera (cuba3d.proj)."""
from cuba3d import *  # noqa: F401,F403

EL0, EL1 = 26.0, 34.0
AMP_MM = {"Q": 8.0, "R": 4.0, "P": 0.0}


class Regua(VGroup):
    """Régua âmbar fina ao lado da boia: de −amp a +amp (projetada), traços nas pontas e no meio; rótulo."""

    def __init__(self, nome, campo, dx=0.32):
        super().__init__()
        self.nome, self.campo, self.dx = nome, campo, dx
        self.p = BOIAS[nome]
        self.amp = 2 * HA * AMP_MM[nome] / 8.0
        self.linha, self.t1, self.t2, self.t0 = VMobject(), VMobject(), VMobject(), VMobject()
        self.add(self.linha, self.t1, self.t2, self.t0)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def ext(self):
        cam = self.campo()["cam"]
        X, Z = self.p[0] + self.dx, -self.p[1]
        return proj(cam, X, self.amp, Z), proj(cam, X, -self.amp, Z), proj(cam, X, 0.0, Z)

    def atualiza(self):
        a, b, c = self.ext()
        self.linha.become(Line(P3(*a), P3(*b), stroke_width=2.6, color=ANG))
        for m, q in ((self.t1, a), (self.t2, b)):
            m.become(Line(P3(q[0] - 0.08, q[1]), P3(q[0] + 0.08, q[1]), stroke_width=2.6, color=ANG))
        self.t0.become(Line(P3(c[0] - 0.05, c[1]), P3(c[0] + 0.05, c[1]), stroke_width=1.6, color=ANG).set_stroke(opacity=0.7))
        return self


class PH(C92P):
    CANTO = False

    def corpo(self):
        self.an("H1")
        t0 = self.tc()
        est = {"T1": None}

        def el():
            if est["T1"] is None:
                return EL0
            return EL0 + (EL1 - EL0) * suave((self.tc() - est["T1"]) / 5.0)

        def spec():
            return {"t": round(self.tc() - t0, 4), "cam": camera(round(el(), 3)), "mix": 0}
        self.spec = spec
        cam3 = Cuba3D(self, spec)
        se = selo(0.0, 3.25, "DUAS ONDAS · QUANTO A ÁGUA SOBE?", TURQ, size=19.0)
        se[1]._coluna = False
        lg = legenda("ALTURA AMPLIADA 1,5× · CÂMERA LENTA 10×", -7.4, -3.5)

        def pt(nome, dy=0.0, dx=0.0):
            p = BOIAS[nome]
            return proj(spec()["cam"], p[0] + dx, h_agua(p, self.tc() - t0) + dy, -p[1])

        def rot_vivo(s, cor, f, size=17.0):
            m = txt(s, size, cor, up=False)
            m._coluna = False
            m.add_updater(lambda mm: mm.move_to(P3(*f())))
            return m
        # H1.p1 · câmera baixa, duas pontinhas, três boias; a câmera sobe um pouco
        self.b()
        est["T1"] = self.tc()
        self.add(cam3)
        self.play(cam3.al.animate.set_value(1.0), DrawBorderThenFill(se[0]), run_time=1.0)
        self.rotulos(se[1], lg, ritmo=0.3)
        self.degrau("H1.p1", "cuba Three.js: duas pontinhas em fase, três boias no arco de 5,0 u; câmera 26° → 34° em 5 s")
        # H1.p2 · régua de Q (8,0 mm, o dobro)
        self.b()
        rq = Regua("Q", spec, dx=0.34)
        lq = rot_vivo("Q", ANG, lambda: pt("Q", dy=0.0) + np.array([0.0, 0.42]))
        vq = rot_vivo("8,0 mm", ANG, lambda: rq.ext()[2] + np.array([0.62, 0.0]))
        self.play(Create(rq), run_time=0.6)
        self.rotulos(lq, vq, ritmo=0.35)
        self.degrau("H1.p2", "régua âmbar de Q: ±8,0 mm (o dobro de uma fonte só)")
        # H1.p3 · régua de R (4,0 mm)
        self.b()
        rr = Regua("R", spec, dx=0.30)
        lr = rot_vivo("R", ANG, lambda: pt("R") + np.array([0.0, 0.42]))
        vr = rot_vivo("4,0 mm", ANG, lambda: rr.ext()[1] + np.array([0.05, -0.30]))
        fvr = com_fundo(vr, pad=(0.10, 0.05), op=0.75)
        fvr.add_updater(lambda m: m.move_to(vr))
        self.play(Create(rr), FadeIn(fvr), run_time=0.6)
        self.rotulos(lr, vr, ritmo=0.35)
        self.degrau("H1.p3", "régua de R: ±4,0 mm (igual a uma fonte só)")
        # H1.p4 · P parada (0)
        self.b()
        lp = rot_vivo("P", ANG, lambda: pt("P") + np.array([-0.05, 0.42]))
        vp = rot_vivo("0", ANG, lambda: pt("P") + np.array([-0.48, 0.0]))
        self.rotulos(lp, vp, ritmo=0.35)
        self.degrau("H1.p4", "P parada: 0")
        for q in "QRP":
            print(f"[regua] {q} amplitude mundo {2 * HA * AMP_MM[q] / 8.0:.5f} u ({AMP_MM[q]} mm)")
        self.ate_t(self.tb() - 1.0)
        self.marca("01_H1_tres_boias")
        # H1.p5 · a pergunta
        self.b()
        pq = txt("QUEM DECIDE QUANTO CADA BOIA SOBE?", 26.0, WH, up=False)
        pq.move_to(P3(0.0, -2.85))
        pq._coluna = False
        fp = com_fundo(pq, pad=(0.3, 0.16), op=0.8)
        self.play(FadeIn(fp), run_time=0.3)
        self.rotulos(pq, ritmo=0.4)
        self.degrau("H1.p5", "pergunta em maiúsculas")
        self.ate_t(self.alvo / FPS - 0.6)
        self.play(*[FadeOut(m) for m in self.snap() if m is not cam3], cam3.al.animate.set_value(0.0), run_time=0.45)
        for m in self.snap():
            for x in m.get_family():
                x.clear_updaters()
        self.remove(*self.snap())
