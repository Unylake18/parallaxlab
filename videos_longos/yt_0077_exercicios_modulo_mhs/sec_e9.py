r"""yt_0077 · PE9 = E9-1 as fases · E9-2 quando batem (alvos 17, 18). 1 u = 1,25 cm (A = 1,6 u).
Tela: da largada ao toque (π/120 s) em 5,0 s: 191 × mais lento."""
from k77x import *  # noqa: F401,F403

EQ, AU, P, YC, CY = -3.8, 1.6, -1.8, -1.64, 1.2


class PE9(Exe):
    ANTES = "EXERCÍCIO 8 · ENERGIA E FASE"

    def corpo(self):
        # ── E9-1 ─────────────────────────────────────────────────────────────────────────────────────────
        fi = ValueTracker(-60.0)                                     # fase da partícula 2 (graus)
        x2 = lambda: EQ + max(0.16, AU * math.cos(math.radians(fi.get_value())))
        x1 = lambda: 2 * EQ - x2()
        ap = Ap(self, lambda: [bl(-7.09, P + 0.7, 0.18, 1.4), bl(-0.51, P + 0.7, 0.18, 1.4), bl(EQ, P - 0.05, 6.6, 0.1),
                               hel([-7.0, YC], [x1() - 0.16, YC], 0.12), hel([x2() + 0.16, YC], [-0.6, YC], 0.12), esf(x1(), YC, 0.16), esf(x2(), YC, 0.16)])
        an = [segue_f(Ci(0, 0, 0.18, MAS, 1.3, 1.0), lambda f=f: (f(), YC)) for f in (x1, x2)]
        l12 = [preso(M(f(), YC - 0.55, f"«M|{n}»", 16, "center"), lambda f=f: (f(), YC)) for f, n in ((x1, 1), (x2, 2))]
        leq = Tr(EQ, P, EQ, P + 1.0, op=0.5)
        sv = [S(x1(), YC, -0.9, 0, VEL, 2.6, 0.3), S(x2(), YC, 0.9, 0, VEL, 2.6, 0.3)]
        lv = [M(x1() - 0.75, YC + 0.3, "«V|v_1»", 17, "center"), M(x2() + 0.75, YC + 0.3, "«V|v_2»", 17, "center")]
        card = Cartao("17")
        self.ancora("E9-1", "17", "EXERCÍCIO 9 · AS DUAS PARTÍCULAS", novos=(*an, *l12, leq, card), aps=(ap,))
        D = card.ls
        self.registra("E9", lambda: (x1() - EQ, x2() - EQ, fi.get_value()))
        self.gat("lança para fora")
        self.play(*[NasceS(s) for s in sv], *[cr(m) for m in lv], run_time=0.9)
        self.bt(0, voa=[(trecho(D[0], "100"), "100")])
        self.bt(1)
        self.bt(2)
        cb = Ci(EQ, CY, AU)
        pr = lambda p: (p[0], YC + 0.2)
        c2 = circulo(EQ, CY, AU, lambda: fi.get_value(), cor=X2, arc_r=0.5, proj=pr, pcor=X2)
        c1 = circulo(EQ, CY, AU, lambda: fi.get_value() + 180, cor=X1, arc_r=0.35, proj=pr, pcor=X1)
        l2 = M(EQ + 0.8 + 0.15, CY - 1.386 - 0.2, r"«P|-\pi/3»", 16)
        l1 = M(EQ - 0.8 - 0.15, CY + 1.386 + 0.1, r"«P|2\pi/3»", 16, "right")
        self.bt(3, *self.mostra(c2), cr(l2))
        self.bt(4, *self.mostra(c1), cr(l1))
        self.bt(5)
        self.bt(6)
        self.marca("17_E9-1_fases")
        # em todo instante, uma é o espelho da outra (da largada até perto do toque)
        self.play(*[FadeOut(m) for m in (*sv, *lv, l1, l2)], run_time=0.4)
        rest = self.resta() - 0.3
        self.play(fi.animate(rate_func=linear).set_value(min(78.0, -60 + 30 * rest)), run_time=min(4.6, rest))
        # ── E9-2 ─────────────────────────────────────────────────────────────────────────────────────────
        cir = Ci(EQ, CY, AU)
        fant = Tr(EQ, CY, EQ + AU * 0.5, CY - AU * 0.866, X2, 1.4, 0.7)
        pn = Din(lambda: VGroup(S(EQ, CY, AU * math.cos(math.radians(fi.get_value())), AU * math.sin(math.radians(fi.get_value())), X2, 3, 0.35),
                                S(EQ, CY, -AU * math.cos(math.radians(fi.get_value())), -AU * math.sin(math.radians(fi.get_value())), X1, 3, 0.35),
                                *([Ar(EQ, CY, 0.6, -60, fi.get_value(), ANG, 2.2)] if fi.get_value() > -59 else []), Pt(EQ, CY, GEO, 0.03)))
        self.remove(cb)
        self.ancora("E9-2", "18", novos=(cir, fant), aps=(pn,), keep=(*an,), keep3d=(ap,), extra=(fi.animate.set_value(-60.0),), rt=1.2)
        self.bt(0, fi.animate(run_time=5.0, rate_func=linear).set_value(90.0))
        toq = VGroup(seg((EQ, YC + 0.25), (EQ, YC + 0.5), GEO, 2.6), T(EQ, YC + 0.72, "TOQUE", GEO, 11, "center"))
        self.play(FadeIn(toq), run_time=0.3)
        print(f"[toque] t de tela {self.t:.2f}")
        self.bt(1, cr(M(EQ + 0.75, CY + 0.1, "«P|150°»", 17)))
        self.bt(2, gm=None)
        self.bt(3, cr(M(EQ + AU + 0.12, -0.32, "«P|150°/360°=5/12»", 15)))
        b1, b2 = Rt(-1.3, 0.1, 0.3, 1.0, WH, 0.85), Rt(-1.3, 1.1, 0.3, 1.0, WH, 0.55)
        b1.shift(0.45 * UP + 0.35 * RIGHT)
        b2.shift(0.45 * UP + 0.35 * RIGHT)
        self.bt(4, FadeIn(b1), FadeIn(b2), cr(M(-0.95, 2.2, "E", 18, "center")))
        self.bt(5)
        self.marca("18_E9-2_colisao")
        self.encerra()
