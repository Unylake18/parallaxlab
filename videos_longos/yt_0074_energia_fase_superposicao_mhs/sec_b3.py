"""yt_0074 · PB3 = B3-1 soma de ponteiros · B3-2 lei dos cossenos · B3-3 batimentos · B3-4 a elipse · B3-5 o círculo = dois MHS ·
B3-6 Lissajous e o harmonógrafo (Three.js) (alvos 17–23). v2: centros e origens em cruzamentos (G1), quadro equilibrado (G2), rótulos junto
do seu traço e zero sobreposição medida (G4); harmonógrafo limpo (papel só em x, caneta só em y, ≤ 6 laços)."""
from k74 import *  # noqa: F401,F403
from k74 import _base_y  # noqa: F401

TV3 = 4.0
W3 = 2 * PI / TV3


def C(i, pares, s=28, x=COLX):
    return L(pares, LIN[i], x=x, s=s)


def SN(p=""):
    return r"\,\mathrm{sen}" + p


def u_de_px(p, W=960, H=540):
    return (p[0] / W * 16 - 8, 4.5 - p[1] / H * 9)


def plano_xy(ox, oy, A, B):
    g = VGroup(seg((ox - A - 0.6, oy), (ox + A + 0.4, oy), X, 2.0, 0.8), seg((ox, oy - B - 0.6), (ox, oy + B + 0.7), X, 2.0, 0.8))
    g.add(MathTex("x", font_size=28).set_color(X).move_to(P3(ox + A + 0.3, oy + 0.3)))      # v3 (M3): 0,3 u para dentro, longe da mola vertical
    g.add(MathTex("y", font_size=28).set_color(X).next_to(P3(ox + 0.12, oy + B + 0.8), RIGHT, buff=0))
    return g


def bloco_x(x, y, cor=MAS):
    return RoundedRectangle(corner_radius=0.04, width=0.36, height=0.3).set_stroke(cor, 2.0).set_fill(BLOCO, 1).move_to(P3(x, y))


def bloco_y(x, y, cor=MAS):
    return RoundedRectangle(corner_radius=0.04, width=0.3, height=0.36).set_stroke(cor, 2.0).set_fill(BLOCO, 1).move_to(P3(x, y))


class PB3(Base):
    ANTES = "DIFERENÇA DE FASE"

    def troca(self, *keep, rt=0.4):
        self._fecha(antes=rt)
        self.limpa(*keep, rt=rt)

    def corpo(self):
        self.sync = []
        self.b31()
        self.b32()
        self.b33()
        self.b34()
        self.b35()
        self.b36()
        for nome in sorted(set(n for n, *_ in self.sync)):
            e, te = max((abs(v), t) for n, t, v in self.sync if n == nome)
            print(f"[sincronia] {nome} amostras={sum(1 for n, *_ in self.sync if n == nome)} erro_max={e:.3f}px (t={te:.2f})")

    def bancadas_xy(self, ox, oy, A, B, pxy):
        """dois blocos curtos sobre trilhos com mola: x embaixo do plano, y à direita; cada um na vertical/horizontal do ponto."""
        yt = oy - B - 0.65                    # trilho do bloco x
        xt = ox + A + 0.8                     # trilho do bloco y
        tri_x = VGroup(seg((ox - A - 0.7, yt - 0.15), (ox + A + 0.4, yt - 0.15), STEEL, 2.4), seg((ox - A - 0.7, yt - 0.15), (ox - A - 0.7, yt + 0.25), STEEL, 3.0))
        tri_y = VGroup(seg((xt + 0.15, oy - B - 0.4), (xt + 0.15, oy + B + 0.4), STEEL, 2.4), seg((xt + 0.15, oy - B - 0.4), (xt - 0.25, oy - B - 0.4), STEEL, 3.0))
        bx = always_redraw(lambda: VGroup(mola(ox - A - 0.7, pxy()[0] - 0.18, yt, n=8, amp=0.08, w=2.2), bloco_x(pxy()[0], yt)))
        by = always_redraw(lambda: VGroup(mola(oy - B - 0.4, pxy()[1] - 0.18, xt, n=8, amp=0.08, w=2.2, vertical=True), bloco_y(xt, pxy()[1])))
        gx = always_redraw(lambda: DashedLine(P3(pxy()[0], pxy()[1]), P3(pxy()[0], yt + 0.15), dash_length=0.06).set_stroke(WH, 1.1, 0.45))
        gy = always_redraw(lambda: DashedLine(P3(pxy()[0], pxy()[1]), P3(xt - 0.15, pxy()[1]), dash_length=0.06).set_stroke(WH, 1.1, 0.45))
        return VGroup(tri_x, tri_y), bx, by, gx, gy

    # ── B3-1 · soma de ponteiros ─────────────────────────────────────────────────────────────────────────
    def b31(self):
        self.an("B3-1")
        self.titulo("SUPERPOSIÇÃO: SOMA DE PONTEIROS", rt=0.3)
        ox, oy = -4, 0                         # diagrama ×1,5 centrado na metade esquerda (G2)
        self.cruz("B3-1 origem dos ponteiros", ox, oy)
        a1, r1, a2, r2 = math.radians(20), 1.95, math.radians(85), 1.5
        rel = self.relogio(W3)
        th = lambda: rel.fase()
        eix = VGroup(seg((ox - 3.0, oy), (ox + 3.0, oy), DIM, 1.8), seg((ox, oy - 3.0), (ox, oy + 3.0), DIM, 1.8))
        ff = lambda: fasores(ox, oy, a1 + th(), r1, a2 + th(), r2, w=3.6, ponta=0.22, larg=0.18)
        fas = always_redraw(lambda: ff()[0])
        rot = always_redraw(lambda: VGroup(
            MathTex("A_1", font_size=27).set_color(X1).move_to(P3(ox + 0.5 * r1 * math.cos(a1 + th()) + 0.32 * math.sin(a1 + th()),
                                                                   oy + 0.5 * r1 * math.sin(a1 + th()) - 0.32 * math.cos(a1 + th()))),
            MathTex("A_2", font_size=27).set_color(X2).move_to(P3(ff()[1][0] + 0.5 * r2 * math.cos(a2 + th()) + 0.32 * math.sin(a2 + th()),
                                                                   ff()[1][1] + 0.5 * r2 * math.sin(a2 + th()) - 0.32 * math.cos(a2 + th()))),
            MathTex("A", font_size=30).set_color(X).move_to(P3(ox + 0.5 * (ff()[2][0] - ox) - 0.32 * (ff()[2][1] - oy) / max(0.3, math.hypot(ff()[2][0] - ox, ff()[2][1] - oy)),
                                                                oy + 0.5 * (ff()[2][1] - oy) + 0.32 * (ff()[2][0] - ox) / max(0.3, math.hypot(ff()[2][0] - ox, ff()[2][1] - oy))))))
        # sombras: a da soma no eixo; as das parcelas em faixas 0,5 u e 1,0 u abaixo, para não se sobreporem
        sombras = always_redraw(lambda: VGroup(
            DashedLine(P3(ff()[2][0], oy), P3(*ff()[2]), dash_length=0.06).set_stroke(X, 1.4, 0.7),
            Dot(P3(ff()[2][0], oy), radius=0.09, color=X),
            Dot(P3(ox + r1 * math.cos(a1 + th()), oy - 0.5), radius=0.07, color=X1),
            Dot(P3(ox + r2 * math.cos(a2 + th()), oy - 1.0), radius=0.07, color=X2)))
        faixas = VGroup(*[DashedLine(P3(ox - 3.0, oy + dy), P3(ox + 3.0, oy + dy), dash_length=0.08).set_stroke(c, 1.2, 0.45) for dy, c in ((-0.5, X1), (-1.0, X2))],
                        MathTex("x", font_size=26).set_color(X).move_to(P3(ox - 3.3, oy)),
                        MathTex("x_1", font_size=24).set_color(X1).move_to(P3(ox - 3.3, oy - 0.5)),
                        MathTex("x_2", font_size=24).set_color(X2).move_to(P3(ox - 3.3, oy - 1.0)))
        o2 = (1, -2)                           # as três curvas embaixo à direita (a coluna tem só três linhas)
        self.cruz("B3-1 origem das curvas", *o2)
        ex = eixos(*o2, 6.0, h=1.2, roty=(("x", X),))
        k = 0.35
        c1 = curva(*o2, 6.0, lambda t: k * r1 * math.cos(PI * t / 2 + a1), X1, w=2.6)
        c2 = curva(*o2, 6.0, lambda t: k * r2 * math.cos(PI * t / 2 + a2), X2, w=2.6)
        cs = curva(*o2, 6.0, lambda t: k * (r1 * math.cos(PI * t / 2 + a1) + r2 * math.cos(PI * t / 2 + a2)), X, w=4.4)
        tu = lambda: (th() / (PI / 2)) % 4.0
        cur = always_redraw(lambda: VGroup(*[Dot(P3(o2[0] + tu(), o2[1] + k * v), radius=0.07, color=c) for v, c in (
            (r1 * math.cos(a1 + th()), X1), (r2 * math.cos(a2 + th()), X2), (r1 * math.cos(a1 + th()) + r2 * math.cos(a2 + th()), X))]))
        cur.add_updater(lambda m, dt: dt > 0 and self.sync.append(("B3-1 fasores × curvas", self.tc(), (m[2].get_center()[1] - (o2[1] + k * (ff()[2][0] - ox))) * 120)))
        self.play(Create(eix), Create(ex), FadeIn(faixas), run_time=0.6)
        self.add(fas, rot, sombras)
        self.gb("Se cada movimento obedece à mesma equação")
        l1 = C(0, [("x_1''", X1), ("=-", WH), (r"\omega^2", VEL), ("x_1", X1), (r",\ \ ", WH), ("x_2''", X2), ("=-", WH), (r"\omega^2", VEL), ("x_2", X2)])
        self.play(Create(c1), Create(c2), run_time=1.0)
        self.pena(l1)
        self.gb("a derivada segunda da soma é a soma das derivadas segundas")
        l2 = C(1, [("(", WH), ("x_1", X1), ("+", WH), ("x_2", X2), (")''=-", WH), (r"\omega^2", VEL), ("(", WH), ("x_1", X1), ("+", WH), ("x_2", X2), (")", WH)])
        self.pena(l2)
        self.degrau("B3-1.2", "linearidade")
        self.gb("a soma das sombras é a sombra da soma dos ponteiros")
        mo, l3 = molda(2, [("@SOMA DE MHS = SOMA DE PONTEIROS", WH)], 6.4)
        self.play(Create(cs), Create(mo), run_time=0.8)
        self.add(cur)
        self.pena(l3)
        self.pausa_antes(rel, 2 * PI, 0.0, self.alvo / FPS - 1.2)
        self.folga(rot[0], fas[0], "B3-1 rótulo A1 × seta A1", modo="traco")
        self.folga(rot[1], fas[1], "B3-1 rótulo A2 × seta A2", modo="traco")
        self.folga(rot[2], fas[2], "B3-1 rótulo A × resultante", modo="traco")
        self.folga(ex[-2], mo, "B3-1 rótulo x das curvas × moldura", modo="caixa")
        self.marca("17_B3-1_soma_ponteiros")
        # §3b (final): a física continua se movendo no tempo extra da fala
        rel.segue()
        self.troca()

    # ── B3-2 · lei dos cossenos ──────────────────────────────────────────────────────────────────────────
    def b32(self):
        self.an("B3-2")
        self.titulo("A AMPLITUDE DA SOMA", rt=0.3)
        so = selo(3.4, 3.3, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ, size=12.2, w=5.4)
        ox, oy = -6, 0                         # triângulo de fasores ×1,5 (A1 = 3 u, A2 = 2,4 u)
        self.cruz("B3-2 origem dos fasores", ox, oy)
        a1, r1, a2, r2 = math.radians(15), 3.0, math.radians(80), 2.4
        fas, p1, p2 = fasores(ox, oy, a1, r1, a2, r2, w=3.8, ponta=0.24, larg=0.2)
        eix = seg((ox - 0.3, oy), (p2[0] + 0.8, oy), DIM, 1.8)
        n1 = (math.sin(a1), -math.cos(a1))
        lab = VGroup(MathTex("A_1", font_size=30).set_color(X1).move_to(P3((ox + p1[0]) / 2 + 0.35 * n1[0], (oy + p1[1]) / 2 + 0.35 * n1[1])),
                     MathTex("A_2", font_size=30).set_color(X2).move_to(P3(p1[0] + 0.5 * (p2[0] - p1[0]) - 0.42, p1[1] + 0.5 * (p2[1] - p1[1]) + 0.05)),
                     MathTex("A", font_size=32).set_color(X).move_to(P3((ox + p2[0]) / 2 - 0.4, (oy + p2[1]) / 2 + 0.4)))
        Xd = VGroup(DashedLine(P3(ox, oy - 0.45), P3(p2[0], oy - 0.45), dash_length=0.08).set_stroke(X, 1.8),
                    MathTex("X", font_size=28).set_color(X).move_to(P3((ox + p2[0]) / 2, oy - 0.78)))
        Yd = VGroup(DashedLine(P3(ox - 0.45, oy), P3(ox - 0.45, p2[1]), dash_length=0.08).set_stroke(X, 1.8),
                    MathTex("Y", font_size=28).set_color(X).move_to(P3(ox - 0.78, (oy + p2[1]) / 2)))
        prol = DashedLine(P3(*p1), P3(p1[0] + 1.0 * math.cos(a1), p1[1] + 1.0 * math.sin(a1)), dash_length=0.05).set_stroke(X1, 1.4, 0.8)
        adp = VGroup(arco(p1[0], p1[1], 0.55, a1, a2, ANG, 2.6),
                     MathTex(r"\Delta\phi", font_size=26).set_color(ANG).move_to(P3(p1[0] + 0.9 * math.cos((a1 + a2) / 2), p1[1] + 0.9 * math.sin((a1 + a2) / 2))))
        self.play(FadeIn(so), Create(eix), run_time=0.5)
        print(f"[ponte] selo B3-2 {self.t:.2f}")
        self.play(Create(fas[0]), run_time=0.3)
        self.play(Create(fas[1]), run_time=0.3)
        self.play(Create(fas[2]), FadeIn(lab), Create(prol), Create(adp), run_time=0.5)
        self.gb("Escreve as duas, cada uma com a sua fase")
        l1 = C(0, [("x_1", X1), ("+", WH), ("x_2", X2), ("=", WH), ("A_1", X1), (r"\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi_1", ANG), (")+", WH), ("A_2", X2),
                   (r"\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi_2", ANG), (")", WH)], s=22)
        self.pena(l1)
        # B3-2.2 é longa: duas sublinhas (mesmo gatilho), tamanho 20
        self.gb("abre o cosseno da soma nas duas")
        l2a = C(1, [("=(", WH), ("A_1", X1), (r"\cos", WH), (r"\phi_1", ANG), ("+", WH), ("A_2", X2), (r"\cos", WH), (r"\phi_2", ANG), (r")\cos", WH), (r"\omega", VEL),
                    ("t", WH)], s=20)
        l2b = C(2, [("-(", WH), ("A_1", X1), (SN(), WH), (r"\phi_1", ANG), ("+", WH), ("A_2", X2), (SN(), WH), (r"\phi_2", ANG), (")", WH), (SN(), WH), (r"\omega", VEL),
                    ("t", WH)], s=20, x=COLX + 0.35)
        self.pena(l2a)
        self.pena(l2b)
        print("[sublinha] B3-2.2 quebrada em duas (LIN 1 e 2), tamanho 20; as linhas seguintes descem uma posição")
        self.degrau("B3-2.2", "cosseno da soma aberto nas duas parcelas")
        self.gb("E um MHS só, com amplitude e fase próprias")
        l3 = C(3, [("=", WH), ("X", X), (r"\cos", WH), (r"\omega", VEL), ("t-", WH), ("Y", X), (SN(), WH), (r"\omega", VEL), ("t=", WH), ("A", X), (r"\cos", WH),
                   (r"\phi", ANG), (r"\cos", WH), (r"\omega", VEL), ("t-", WH), ("A", X), (SN(), WH), (r"\phi", ANG), (SN(), WH), (r"\omega", VEL), ("t", WH)], s=20)
        self.play(Create(Xd), Create(Yd), run_time=0.6)
        self.pena(l3)
        self.degrau("B3-2.3", "forma X cos − Y sen comparada com A cos(ωt + φ)")
        self.gb("a amplitude é a hipotenusa dessas duas componentes")
        l4 = C(4, [("A", X), (r"\cos", WH), (r"\phi", ANG), ("=", WH), ("X", X), (r",\ ", WH), ("A", X), (SN(), WH), (r"\phi", ANG), ("=", WH), ("Y", X), (r"\Rightarrow", WH),
                   ("A^2", X), ("=", WH), ("X^2", X), ("+", WH), ("Y^2", X), (r",\ \tan", WH), (r"\phi", ANG), ("=", WH), ("Y", X), ("/", WH), ("X", X)], s=20)
        self.pena(l4)
        self.degrau("B3-2.4", "comparação termo a termo")
        self.gb("abrindo os quadrados")
        l5 = C(5, [("A^2", X), ("=", WH), ("A_1^2", X1), ("+", WH), ("A_2^2", X2), ("+2", WH), ("A_1", X1), ("A_2", X2), (r"(\cos", WH), (r"\phi_1", ANG), (r"\cos", WH),
                   (r"\phi_2", ANG), ("+", WH), (SN(), WH), (r"\phi_1", ANG), (SN(), WH), (r"\phi_2", ANG), (")", WH)], s=20)
        self.pena(l5)
        self.degrau("B3-2.5", "termo cruzado")
        self.gb("A amplitude ao quadrado é a soma dos quadrados")
        mo, l6 = molda(6, [("A^2", X), ("=", WH), ("A_1^2", X1), ("+", WH), ("A_2^2", X2), ("+2", WH), ("A_1", X1), ("A_2", X2), (r"\cos(", WH), (r"\phi_2", ANG), ("-", WH),
                           (r"\phi_1", ANG), (")", WH)], 6.0, s=26)
        self.play(Create(mo), run_time=0.4)
        self.pena(l6)
        self.degrau("B3-2.6", "lei dos cossenos")
        self.gb("em fase, as amplitudes somam e dá sete")
        l7 = C(7, [("@3 E 4 CM:", WH), (r"\ \Delta\phi", ANG), (r"=0\to 7;\ \ ", WH), (r"\Delta\phi", ANG), (r"=\pi/2\to 5;\ \ ", WH), (r"\Delta\phi", ANG),
                   (r"=\pi\to 1", WH)], s=22)
        # três legendas pequenas (sem caixas) e a curva resultante x = A cos(ωt + φ) ao lado
        legs = VGroup()
        for i, (dp, val, dt_) in enumerate([(0, "7", "0"), (PI / 2, "5", r"\pi/2"), (PI, "1", r"\pi")]):
            cx_ = -6 + 2 * i
            f_, _, _ = fasores(cx_ - 0.35 if dp != PI else cx_ + 0.15, -1.75, 0.0, 0.45, dp, 0.6, w=2.6, ponta=0.13, larg=0.11)
            if dp == PI:
                f_[2].set_opacity(0)
            lb = Fm([(r"\Delta\phi", ANG), ("=" + dt_, WH), (r"\to", WH), (val, X)], size=22, caneta=False).move_to(P3(cx_, -2.3))
            legs.add(VGroup(f_, lb))
        o3 = (-7, -3)
        self.cruz("B3-2 origem da curva resultante", *o3)
        ex3 = eixos(*o3, 4.5, h=0.45, roty=None, rot=None)
        cr = curva(*o3, 4.5, lambda t: 0.4 * math.cos(PI * t / 2 + math.atan2(4, 3)), X, w=3.6)
        lcr = Fm([("x", X), ("=", WH), ("A", X), (r"\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (")", WH)], size=22, caneta=False)
        lcr.next_to(P3(o3[0] + 4.85, o3[1]), RIGHT, buff=0.05)
        self.pena(l7, extra=(FadeIn(legs), Create(ex3), Create(cr), FadeIn(lcr)))
        self.degrau("B3-2.7", "3 e 4 cm: 7, 5, 1")
        for i_, (n_, a_, b_) in enumerate([("A1", lab[0], fas[0]), ("A2", lab[1], fas[1]), ("A", lab[2], fas[2])]):
            self.folga(a_, b_, f"B3-2 rótulo {n_} × seu vetor", modo="traco")
        self.folga(lab[1], fas[2], "B3-2 rótulo A2 × resultante", modo="traco")
        self.folga(adp[1], fas[1], "B3-2 Δφ × A2", modo="traco")
        self.folga(adp[1], prol, "B3-2 Δφ × prolongamento de A1", modo="traco")
        self.folga(Xd[1], legs, "B3-2 rótulo X × legendas", modo="caixa")
        self.folga(lcr, l7, "B3-2 rótulo da curva × linha da coluna", modo="caixa")
        self.wait(1.0)
        self.marca("18_B3-2_lei_cossenos")
        # §3b (final): a física continua se movendo no tempo extra da fala
        t0d = self.tc()
        sd = lambda: ((self.tc() - t0d) * 1.0) % 4.5
        dcr = always_redraw(lambda: ponto(o3[0] + sd(), o3[1] + 0.4 * math.cos(PI * sd() / 2 + math.atan2(4, 3)), 0.08, X))
        self.add(dcr)
        self.troca()

    # ── B3-3 · batimentos ────────────────────────────────────────────────────────────────────────────────
    def b33(self):
        self.an("B3-3")
        self.titulo("FREQUÊNCIAS PRÓXIMAS: BATIMENTOS", rt=0.3)
        ox, oy, r = -7, 1, 2.1                 # v3 (M5): fasores ×1,5, base (A1) sobre o eixo horizontal, origem em cruzamento
        self.cruz("B3-3 origem dos ponteiros", ox, oy)
        rel = self.relogio(W3)
        eps0 = math.radians(60)
        dw = 2 * PI / 22.0                       # o escuro ultrapassa o claro uma vez a cada 22 s
        th = lambda: 0.0                       # referencial que gira com A1: A1 fica no eixo, A2 ultrapassa devagar
        eps = lambda: eps0 + dw * rel.fase() / W3
        ff = lambda: fasores(ox, oy, th(), r, th() + eps(), r, w=3.6, ponta=0.22, larg=0.18)
        fas = always_redraw(lambda: ff()[0])
        eixf = seg((ox - 0.3, oy), (ox + 2 * r + 0.5, oy), DIM, 1.6, 0.7)
        dia = VGroup()
        for xx in (-1, 0):                       # diapasões: U com cabo, em inteiros
            u_ = VMobject().set_points_as_corners([P3(xx - 0.16, 1.4), P3(xx - 0.16, 0.25), P3(xx + 0.16, 0.25), P3(xx + 0.16, 1.4)]).set_stroke(STEEL, 4.0)
            dia.add(u_, seg((xx, 0.25), (xx, -0.4), STEEL, 4.6))
            self.cruz(f"B3-3 diapasão em x = {xx}", xx, 0)
        yb = -3
        w1, w2 = 2 * PI * 10.0 / 6, 2 * PI * 11.0 / 6
        x0w = -6
        self.cruz("B3-3 faixa de tempo (início, eixo)", x0w, yb)
        f1 = lambda tt: 0.3 * math.cos(w1 * tt)
        f2 = lambda tt: 0.3 * math.cos(w2 * tt)
        eixo = seg((x0w, yb), (0, yb), DIM, 1.8)
        c1 = curva_par(lambda tt: (x0w + tt, yb + f1(tt)), 0, 6, X1, w=1.6, n=1200, op=0.5)
        c2 = curva_par(lambda tt: (x0w + tt, yb + f2(tt)), 0, 6, X2, w=1.6, n=1200, op=0.5)
        cs = curva_par(lambda tt: (x0w + tt, yb + f1(tt) + f2(tt)), 0, 6, X, w=3.4, n=1600)
        env = VGroup(*[DashedVMobject(curva_par(lambda tt, s_=s_: (x0w + tt, yb + s_ * 0.6 * abs(math.cos((w2 - w1) * tt / 2))), 0, 6, X2, w=2.2, n=600),
                                      num_dashes=90, dashed_ratio=0.35).set_stroke(X2, 2.2) for s_ in (1, -1)])
        l439 = MathTex(r"439\ \mathrm{Hz}", font_size=22).set_color(X1)
        l441 = MathTex(r"441\ \mathrm{Hz}", font_size=22).set_color(X2)
        l439.next_to(P3(x0w - 0.22, yb + 0.25), LEFT, buff=0)
        l441.next_to(P3(x0w - 0.22, yb - 0.15), LEFT, buff=0)
        chv = chave_h(x0w, 0, -2.0, WH, [(r"1\ \mathrm{s}", WH)], size=23)
        # sincronia (registro): |resultante| / 2 = |envelope| no instante correspondente da faixa
        fas.add_updater(lambda m, dt: dt > 0 and self._aid == "B3-3" and self.sync.append(
            ("B3-3 fasores × envelope", self.tc(), (abs(math.cos(eps() / 2)) - math.hypot(ff()[2][0] - ox, ff()[2][1] - oy) / (2 * r)) * 120)))
        self.add(fas)
        self.play(Create(eixf), FadeIn(dia), Create(eixo), run_time=0.6)
        self.gb("Duas oscilações de mesma amplitude")
        l1 = C(0, [("x", X), ("=", WH), ("A", X), (r"\cos", WH), (r"\omega_1", VEL), ("t+", WH), ("A", X), (r"\cos", WH), (r"\omega_2", VEL), ("t", WH)])
        self.play(Create(c1), Create(c2), FadeIn(l439), FadeIn(l441), run_time=1.2)
        self.pena(l1)
        self.gb("soma de cossenos vira produto")
        l2 = C(1, [(r"\cos", WH), (r"\alpha", ANG), (r"+\cos", WH), (r"\beta", ANG), (r"=2\cos((", WH), (r"\alpha", ANG), ("-", WH), (r"\beta", ANG), (r")/2)\cos((", WH),
                   (r"\alpha", ANG), ("+", WH), (r"\beta", ANG), (")/2)", WH)], s=22)
        self.pena(l2)
        self.gb("fica uma oscilação rápida, na frequência média")
        l3 = C(2, [("x", X), ("=2", WH), ("A", X), (r"\cos(\Delta", WH), (r"\omega", VEL), (r"t/2)\cdot\cos(", WH), (r"\bar\omega", VEL), (r"t),\ ", WH),
                   (r"\bar\omega", VEL), ("=(", WH), (r"\omega_1", VEL), ("+", WH), (r"\omega_2", VEL), (")/2", WH)], s=22)
        self.play(Create(cs), run_time=1.2)
        self.play(Create(env), run_time=0.8)
        self.pena(l3)
        self.degrau("B3-3.3", "soma em produto aplicada")
        self.gb("com a diferença das frequências")
        l4 = C(3, [("f_{bat}", VEL), ("=|", WH), ("f_1", VEL), ("-", WH), ("f_2", VEL), ("|", WH)])
        self.pena(l4)
        self.gb("Você ouve o lá de quatrocentos e quarenta")
        l5 = C(4, [("@439 HZ E 441 HZ:", WH), (r"\ \bar\omega", VEL), (r"\to 440\ \mathrm{Hz},\ ", WH), ("f_{bat}", VEL), (r"=2\ \mathrm{Hz}", WH)], s=24)
        self.play(FadeIn(chv), run_time=0.4)
        self.pena(l5)
        self.folga(chv, l5, "B3-3 chave 1 s × linha 439/441", modo="caixa")
        self.folga(l439, c1, "B3-3 rótulo 439 Hz × curva 439 (junto)", modo="traco")
        self.folga(l441, l439, "B3-3 rótulos 439 × 441", modo="caixa")
        self.folga(chv, env, "B3-3 chave × envoltória", modo="traco")
        self.folga(dia, fas, "B3-3 diapasões × ponteiros (quadro da marca)", modo="pontos")
        self.folga(chv, VGroup(Circle(radius=r).move_to(P3(ox + r, oy))), "B3-3 chave × alcance máximo da ponta de A2", modo="pontos")
        print(f"[m5] B3-3 lados do triângulo de fasores: A1 = A2 = {r * 120:.0f} px; resultante = {math.hypot(ff()[2][0] - ox, ff()[2][1] - oy) * 120:.0f} px")
        self.wait(1.0)
        self.marca("19_B3-3_batimentos")
        self.troca()

    # ── B3-4 · a elipse ──────────────────────────────────────────────────────────────────────────────────
    def b34(self):
        self.an("B3-4")
        self.titulo("DIREÇÕES PERPENDICULARES: A ELIPSE", rt=0.3)
        ox, oy, A, B = -3, -1, 1.5, 1.1
        self.cruz("B3-4 origem do plano x–y", ox, oy)
        pl = plano_xy(ox, oy, A, B)
        pl[1].put_start_and_end_on(P3(ox, oy - B - 0.6), P3(ox, oy + B + 0.4))
        pl[-1].move_to(P3(ox + 0.25, oy + B + 0.15))     # y abaixo do círculo de referência do x
        dl = ValueTracker(PI / 4)
        rel = self.relogio(W3)
        th = lambda: rel.fase()
        pxy = lambda: (ox + A * math.cos(th()), oy + B * math.cos(th() + dl.get_value()))
        trilhos, bx, by, gx, gy = self.bancadas_xy(ox, oy, A, B, pxy)
        pt = always_redraw(lambda: Dot(P3(*pxy()), radius=0.1, color=X))
        pt.add_updater(lambda m, dt: dt > 0 and self.sync.append(("B3-4 ponto × blocos", self.tc(), max(abs(m.get_center()[0] - bx[1].get_center()[0]),
                                                                                                           abs(m.get_center()[1] - by[1].get_center()[1])) * 120)))
        dtx = {0: "0", 1: r"\pi/4", 2: r"\pi/2", 3: r"3\pi/4", 4: r"\pi"}
        lbd = always_redraw(lambda: Fm([(r"\delta", ANG), ("=" + dtx.get(round(dl.get_value() / (PI / 4)), ""), WH)], size=30, caneta=False).move_to(P3(-0.6, 1.9)))
        self.play(Create(pl), FadeIn(trilhos), run_time=0.6)
        self.add(gx, gy, bx, by, pt, lbd)
        self.gb("Mesmo ômega nos dois, e uma defasagem delta")
        self.ate("Dá para construir a curva com dois círculos")
        l1 = C(0, [("x", X), ("=", WH), ("A", X), (r"\cos", WH), (r"\omega", VEL), (r"t,\ \ ", WH), ("y", X), ("=", WH), ("B", X), (r"\cos(", WH), (r"\omega", VEL), ("t+", WH),
                   (r"\delta", ANG), (")", WH)])
        self.pena(l1)
        # construção ponto a ponto com dois círculos de referência de raio verdadeiro (A e B), ligados ao plano por tracejados
        self.gat("Dá para construir a curva com dois círculos")
        rel.pausa()
        cxx, cxy = ox, 2                       # círculo do x: acima, ângulo zero para +x
        cyx, cyy = -6, oy                      # círculo do y: à esquerda, ângulo zero para +y
        self.cruz("B3-4 centro do círculo de referência do x", cxx, cxy)
        self.cruz("B3-4 centro do círculo de referência do y", cyx, cyy)
        cir = VGroup(circ_trac(cxx, cxy, A, DIM, 1.4, 0.8), circ_trac(cyx, cyy, B, DIM, 1.4, 0.8))
        self.play(Create(cir), run_time=0.6)
        constr = VGroup()
        dlv = PI / 4
        for n in range(8):
            a = n * PI / 4
            px_, py_ = ox + A * math.cos(a), oy + B * math.cos(a + dlv)
            qx_ = (cxx + A * math.cos(a), cxy + A * math.sin(a))
            qy_ = (cyx - B * math.sin(a + dlv), cyy + B * math.cos(a + dlv))
            pp = VGroup(SetaF((cxx, cxy), qx_, X, w=2.6, ponta=0.14, larg=0.12), SetaF((cyx, cyy), qy_, X, w=2.6, ponta=0.14, larg=0.12))
            lin = VGroup(DashedLine(P3(*qx_), P3(px_, py_), dash_length=0.05).set_stroke(DIM, 1.2, 0.6),
                         DashedLine(P3(*qy_), P3(px_, py_), dash_length=0.05).set_stroke(DIM, 1.2, 0.6))
            dot = VGroup(Dot(P3(px_, py_), radius=0.06, color=WH),
                         MathTex(str(n), font_size=24).set_color(WH).move_to(P3(px_ + 0.2 * math.cos(a + 0.6), py_ + 0.2 * math.sin(a + 0.6) + 0.06)))
            self.add(pp)
            self.play(Create(lin), FadeIn(dot), run_time=0.45)
            self.remove(pp)
            constr.add(lin, dot)
        elipse = curva_par(lambda s: (ox + A * math.cos(s), oy + B * math.cos(s + dlv)), 0, 2 * PI, X, w=3.4)
        pfinal = always_redraw(lambda: VGroup(SetaF((cxx, cxy), (cxx + A * math.cos(th()), cxy + A * math.sin(th())), X, w=2.6, ponta=0.14, larg=0.12),
                                              SetaF((cyx, cyy), (cyx - B * math.sin(th() + dl.get_value()), cyy + B * math.cos(th() + dl.get_value())), X, w=2.6,
                                                    ponta=0.14, larg=0.12)))
        self.add(pfinal)
        rel.segue()
        self.play(Create(elipse), run_time=1.2)
        self.gb("Abre o cosseno da soma no y")
        l2 = C(1, [("y", X), ("/", WH), ("B", X), (r"=\cos", WH), (r"\omega", VEL), (r"t\cos", WH), (r"\delta", ANG), ("-", WH), (SN(), WH), (r"\omega", VEL), ("t", WH),
                   (SN(), WH), (r"\delta", ANG)])
        self.pena(l2)
        self.gb("passa esse pedaço para o lado de lá")
        l3 = C(2, [("y", X), ("/", WH), ("B", X), ("-(", WH), ("x", X), ("/", WH), ("A", X), (r")\cos", WH), (r"\delta", ANG), ("=-", WH), (SN(), WH), (r"\omega", VEL),
                   ("t", WH), (SN(), WH), (r"\delta", ANG)])
        self.gm("B3-4.2→4.3 o termo passa para o outro lado", l2.copy(), l3,
                [(gp(l2, 0), gp(l3, 0)), (gp(l2, 1), gp(l3, 1)), (gp(l2, 2), gp(l3, 2)),
                 (gp(l2, 3, sub=slice(1, 4)) + gp(l2, 4) + gp(l2, 5, sub=slice(0, 1)), gp(l3, 4) + gp(l3, 5) + gp(l3, 6)),
                 (gp(l2, 5, sub=slice(1, 4)), gp(l3, 7, sub=slice(1, 4))), (gp(l2, 6), gp(l3, 8)), (gp(l2, 3, sub=slice(0, 1)), gp(l3, 9, sub=slice(0, 1))),
                 (gp(l2, 7), gp(l3, 9, sub=slice(1, 2))), (gp(l2, 8), gp(l3, 10)), (gp(l2, 9), gp(l3, 11)), (gp(l2, 10), gp(l3, 12)), (gp(l2, 11), gp(l3, 13)),
                 (gp(l2, 12), gp(l3, 14))], rt=1.5, copia=True)
        self.degrau("B3-4.3", "o termo (x/A) cos δ passa para o outro lado (glyph map)")
        self.gb("eleva ao quadrado")
        l4 = C(3, [("(", WH), ("y", X), ("/", WH), ("B", X), ("-(", WH), ("x", X), ("/", WH), ("A", X), (r")\cos", WH), (r"\delta", ANG), (")^2=(1-", WH), ("x^2", X), ("/", WH),
                   ("A^2", X), (")", WH), (SN("^2"), WH), (r"\delta", ANG)], s=26)
        self.pena(l4)
        self.degrau("B3-4.4", "eleva ao quadrado; sen² ωt = 1 − x²/A²")
        self.gb("equação de uma elipse")
        mo, l5 = molda(4, [("x^2", X), ("/", WH), ("A^2", X), ("+", WH), ("y^2", X), ("/", WH), ("B^2", X), ("-2", WH), ("x", X), ("y", X), (r"\cos", WH), (r"\delta", ANG),
                           ("/(", WH), ("A", X), ("B", X), (")=", WH), (SN("^2"), WH), (r"\delta", ANG)], 6.6, s=26, dy0=0.45, dy1=0.6)
        self.play(Create(mo), run_time=0.4)
        self.pena(l5)
        self.degrau("B3-4.5", "elipse")
        self.gb("Delta zero: a elipse amassa numa reta")
        l6 = C(5, [(r"\delta", ANG), ("=0", WH), ("@: RETA;", WH), (r"\ \delta", ANG), (r"=\pi/2", WH), ("@: ELIPSE NOS EIXOS;", WH), (r"\ \delta", ANG), (r"=\pi", WH),
                   ("@: RETA", WH)], s=22)
        self.pena(l6)
        for n_, m_ in (("numeral 0", constr[1][1]), ("numeral 4", constr[9][1])):
            self.folga(m_, elipse, f"B3-4 {n_} × elipse", modo="traco")
        self.folga(lbd, cir[0], "B3-4 δ × círculo do x", modo="traco")
        self.folga(lbd, trilhos, "B3-4 δ × trilho do bloco y", modo="traco")
        self.folga(cir[0], pl[-1], "B3-4 círculo do x × rótulo y", modo="traco")
        self.folga(pl[2], trilhos, "B3-4 rótulo x × trilho/mola vertical (M3)", modo="traco")
        self.folga(pl[2], by, "B3-4 rótulo x × bloco y e mola vertical (M3)", modo="traco")
        self.wait(0.6)
        self.marca("20_B3-4_elipse")
        # sequência de δ: 0, π/4, π/2 (horário), 3π/4, π
        self.play(FadeOut(cir), FadeOut(constr), FadeOut(pfinal), FadeOut(elipse), run_time=0.5)
        pfinal.clear_updaters()
        self.remove(cir, constr, pfinal, elipse)
        fig = always_redraw(lambda: curva_par(lambda s: (ox + A * math.cos(s), oy + B * math.cos(s + dl.get_value())), 0, 2 * PI, X, w=3.4))
        self.add(fig)
        seta_h = lh = None
        for kk in range(5):
            alvo = kk * PI / 4
            self.play(dl.animate.set_value(alvo), run_time=0.8)
            print(f"[estado] B3-4 δ = {alvo:.4f} t={self.t:.2f}")
            if kk == 2:
                seta_h = curva_seta((ox + 0.9, oy + B + 0.3), (ox + A + 0.3, oy + 0.6), ANG, ang=-0.6, w=2.4)
                lh = txt("HORÁRIO", 10.5, ANG).move_to(P3(ox + A + 0.15, oy + B + 0.5))
                self.play(FadeIn(seta_h), FadeIn(lh), run_time=0.4)
                print("[sentido] B3-4 δ = π/2: x = A cos θ, y = −B sen θ ⇒ horário")
            if kk == 3 and seta_h is not None:
                self.play(FadeOut(seta_h), FadeOut(lh), run_time=0.3)
                self.remove(seta_h, lh)
            room = max(0.0, (self.alvo / FPS - 1.2 - self.t - 0.8 * (4 - kk)) / (5 - kk))
            self.wait(min(4.0, room))
        self.troca()

    # ── B3-5 · o círculo é a soma de dois MHS ────────────────────────────────────────────────────────────
    def b35(self):
        self.an("B3-5")
        self.titulo("O CÍRCULO É A SOMA DE DOIS MHS", rt=0.3)
        ox, oy, A = -3, -0.5, 1.5
        ox, oy = -3, -1
        self.cruz("B3-5 origem do plano x–y", ox, oy)
        pl = plano_xy(ox, oy, A, A)
        rel = self.relogio(W3)
        th = lambda: math.radians(50) + rel.fase()
        pxy = lambda: (ox + A * math.cos(th()), oy + A * math.cos(th() - PI / 2))
        trilhos, bx, by, gx, gy = self.bancadas_xy(ox, oy, A, A, pxy)
        rastro = VMobject().set_stroke(X, 4.2)
        hist = []

        def up(m, dt):
            hist.append(P3(*pxy()))
            if len(hist) > 1:
                m.set_points_as_corners(hist[-int(TV3 * FPS) - 2:])
        rastro.add_updater(up)
        pt = always_redraw(lambda: Dot(P3(*pxy()), radius=0.1, color=X))
        # as duas projeções: o x no eixo horizontal e o y no eixo vertical, cada uma um MHS
        projx = always_redraw(lambda: Dot(P3(pxy()[0], oy), radius=0.08, color=X1))
        projy = always_redraw(lambda: Dot(P3(ox, pxy()[1]), radius=0.08, color=X2))
        ld = Fm([(r"\delta", ANG), (r"=-\pi/2", WH)], size=30, caneta=False).move_to(P3(ox - A - 0.5, oy + A + 0.55))
        self.play(Create(pl), FadeIn(trilhos), FadeIn(ld), run_time=0.6)
        self.add(gx, gy, bx, by, rastro, pt, projx, projy)
        self.gb("Mesma amplitude nos dois, e uma defasagem de menos meio pi")
        l1 = C(0, [("A", X), ("=", WH), ("B", X), (r",\ \ ", WH), (r"\delta", ANG), (r"=-\pi/2:\ \ ", WH), ("y", X), ("=", WH), ("A", X), (SN(), WH), (r"\,\omega", VEL), ("t", WH)])
        self.pena(l1)
        self.gb("x ao quadrado mais y ao quadrado dá a amplitude ao quadrado")
        mo, l2 = molda(1, [("x^2", X), ("+", WH), ("y^2", X), ("=", WH), ("A^2", X), ("@: MCU = DOIS MHS EM QUADRATURA", WH)], 7.35, s=26, dy0=0.45, dy1=0.6)
        ref = circ_trac(ox, oy, A, WH, 2.0, 0.7)
        pref = always_redraw(lambda: SetaF((ox, oy), pxy(), WH, w=2.6, ponta=0.15, larg=0.12))
        anti = curva_seta((ox + A + 0.3, oy + 0.6), (ox + 0.6, oy + A + 0.35), ANG, ang=0.6, w=2.4)
        la = txt("ANTI-HORÁRIO", 10.5, ANG).move_to(P3(ox + A + 0.35, oy + A + 0.45))
        self.play(Create(mo), run_time=0.4)
        self.pena(l2)
        self.play(Create(ref), FadeIn(anti), FadeIn(la), run_time=0.8)
        self.add(pref)
        print("[sentido] B3-5 δ = −π/2: (A cos θ, A sen θ) ⇒ anti-horário; o círculo de referência do B2-3 coincide")
        self.pausa_antes(rel, 2 * PI, 0.0, self.alvo / FPS - 1.2)
        self.folga(la, anti, "B3-5 ANTI-HORÁRIO × seta", modo="traco")
        self.folga(ld, pl, "B3-5 δ × eixos", modo="traco")
        self.folga(la, pl[-1], "B3-5 ANTI-HORÁRIO × rótulo y", modo="caixa")
        self.folga(pl[2], trilhos, "B3-5 rótulo x × trilho/mola vertical (M3)", modo="traco")
        self.folga(pl[2], by, "B3-5 rótulo x × bloco y e mola vertical (M3)", modo="traco")
        self.marca("21_B3-5_circulo_dois_mhs")
        # §3b (final): a física continua se movendo no tempo extra da fala
        rel.segue()
        self.troca()

    # ── B3-6 · Lissajous e o harmonógrafo ────────────────────────────────────────────────────────────────
    def b36(self):
        self.an("B3-6")
        self.titulo("LISSAJOUS", rt=0.3)
        rat = [(1, 1), (1, 2), (2, 3)]
        dls = [(0, "0"), (PI / 4, r"\pi/4"), (PI / 2, r"\pi/2")]
        figs, labs = [], VGroup()
        a = 0.72
        for i, (p, q) in enumerate(rat):
            for j, (d_, dt_) in enumerate(dls):
                cx, cy = -6 + 2 * j, 2 - 2 * i              # centros nos cruzamentos
                figs.append(curva_par(lambda s, p=p, q=q, d_=d_, cx=cx, cy=cy: (cx + a * math.cos(p * s), cy + a * math.cos(q * s + d_)), 0, 2 * PI, X, w=3.0, n=800))
                if i == 0:
                    labs.add(Fm([(r"\delta", ANG), ("=" + dt_, WH)], size=27, caneta=False).move_to(P3(cx, 3.0)))
                if j == 0:
                    labs.add(MathTex(f"{p}:{q}", font_size=30).set_color(VEL).move_to(P3(cx - 1.25, cy)))
        self.cruz("B3-6 grade 3 × 3: centros (−6…−2; 2…−2)", -6, 2)
        self.play(FadeIn(labs), run_time=0.4)
        for f in figs:
            self.play(Create(f), run_time=0.4)
        # §3b (final): um ponto percorre cada figura (os dois MHS de cada uma), sem parar
        t0g = self.tc()
        pts9 = always_redraw(lambda: VGroup(*[ponto(-6 + 2 * j + a * math.cos(p * W3 * (self.tc() - t0g)), 2 - 2 * i + a * math.cos(q * W3 * (self.tc() - t0g) + d_), 0.06, WH)
                                             for i, (p, q) in enumerate(rat) for j, (d_, _) in enumerate(dls)]))
        self.add(pts9)
        self.gb("Uma frequência no x, outra no y")
        l1 = C(0, [("x", X), ("=", WH), ("A", X), (r"\cos(", WH), (r"\omega_1", VEL), (r"t),\ \ ", WH), ("y", X), ("=", WH), ("B", X), (r"\cos(", WH), (r"\omega_2", VEL), ("t+", WH),
                   (r"\delta", ANG), (")", WH)])
        self.pena(l1)
        self.gb("a figura fecha e se repete para sempre")
        l2 = C(1, [(r"\omega_1", VEL), ("/", WH), (r"\omega_2", VEL), ("@RACIONAL", WH), (r"\Rightarrow", WH), ("@A FIGURA FECHA", WH)])
        self.pena(l2)
        self.gb("conta os toques nas bordas")
        l3 = C(2, [("@TOQUES NAS BORDAS:", WH), (r"\ \omega_2", VEL), ("/", WH), (r"\omega_1", VEL), ("=2/1", WH)])
        cx, cy = -2, 0
        toques = VGroup(*[Dot(P3(mx, my), radius=0.07, color=WH) for mx, my in
                          [(cx - 0.5 * a * 1.414, cy + a), (cx + 0.5 * a * 1.414, cy + a), (cx - a, cy), (cx + a, cy)]])
        quad = DashedVMobject(Rectangle(width=2 * a + 0.3, height=2 * a + 0.3).move_to(P3(cx, cy)), num_dashes=40).set_stroke(WH, 1.4, 0.6)
        self.pena(l3, extra=(Create(quad), FadeIn(toques)))
        self.folga(labs[0], figs[0], "B3-6 rótulo δ × figura", modo="traco")
        self.folga(labs[1], figs[0], "B3-6 rótulo 1:1 × figura", modo="traco")
        self.wait(1.0)
        self.marca("22_B3-6_lissajous_grade")
        # (2) harmonógrafo (Three.js), máquina limpa
        tl = json.loads((AQUI / "threejs" / "harmonografo" / "timeline.json").read_text(encoding="utf-8"))
        HP = 1080 if config.pixel_height >= 1080 else 540          # final 1080p: pontos dos quadros 1920×1080 (mesmo fps do render)
        pts = json.loads((AQUI / "threejs" / "harmonografo" / f"pontos_{HP}.json").read_text(encoding="utf-8"))
        t0 = self._q0 / FPS
        self.ate_t(t0 + tl["s_ini"] - 0.6)
        self.limpa(rt=0.4)
        self.titulo("O HARMONÓGRAFO", rt=0.2)
        self.cruz("B3-6 papel 6 × 4 u (canto inferior esquerdo)", tl["papel"][0], tl["papel"][1])
        self.cruz("B3-6 mesa (canto inferior esquerdo)", tl["mesa"][0], tl["mesa"][1])
        img = self.camada3d("harmonografo", tl["n_quadros"], t0=t0, kmin=round(tl["s_ini"] * FPS))
        self.add(img)
        self.reticula(0.25, rt=0.4)
        k = lambda: str(max(round(tl["s_ini"] * FPS), min(tl["n_quadros"] - 1, round((self.tc() - t0) * FPS))))
        pu = lambda nome: u_de_px(pts.get(k(), pts[str(tl["q_fim"])])[nome], W=HP * 16 // 9, H=HP)
        el = lambda: pts.get(k(), pts[str(tl["q_fim"])])["elev_graus"]
        op = lambda: min(1.0, max(0.0, (el() - 70) / 15))
        # rótulos colados às peças (≤ 0,3 u): PAPEL ↔ na borda esquerda do papel, CANETA ↕ ao lado da caneta
        lp = always_redraw(lambda: VGroup(txt("PAPEL", 12.2, STEEL).move_to(P3(pu("papel_esq")[0] - 0.75, pu("papel_esq")[1] + 0.25)),
                                          DoubleArrow(P3(pu("papel_esq")[0] - 1.25, pu("papel_esq")[1] - 0.1), P3(pu("papel_esq")[0] - 0.25, pu("papel_esq")[1] - 0.1),
                                                      buff=0, stroke_width=2.4, tip_length=0.14).set_color(STEEL)).set_opacity(op()))
        # CANETA ↕ colada à guia da caneta (x = 0), entre o papel e o trilho de cima: não cobre o traço
        lc = always_redraw(lambda: VGroup(txt("CANETA", 12.2, STEEL).next_to(P3(pu("guia_topo")[0] + 0.5, pu("guia_topo")[1] - 0.85), RIGHT, buff=0),
                                          DoubleArrow(P3(pu("guia_topo")[0] + 0.25, pu("guia_topo")[1] - 1.15), P3(pu("guia_topo")[0] + 0.25, pu("guia_topo")[1] - 0.55),
                                                      buff=0, stroke_width=2.4, tip_length=0.12).set_color(STEEL)).set_opacity(op()))
        l23 = always_redraw(lambda: MathTex("2:3", font_size=36).set_color(VEL).move_to(P3(7.0, 0)).set_opacity(op()))
        self.add(lp, lc, l23)
        q_fim = round(t0 * FPS) + tl["q_fim"]
        if q_fim > self.nq:
            self.wait((q_fim - self.nq) / FPS)
        print(f"[3d] B3-6 quadro final do harmonógrafo (de cima, elevação {pts[str(tl['q_fim'])]['elev_graus']}°) t={self.t:.2f}")
        self.folga(lp[0], VGroup(seg(pu("papel_esq"), (pu("papel_esq")[0], pu("papel_esq")[1] + 0.01), WH, 1)), "B3-6 PAPEL × borda do papel (colado ≤ 36 px)",
                   modo="traco")
        self.folga(lc[1], VGroup(seg((pu("guia_topo")[0], pu("guia_topo")[1] - 1.5), (pu("guia_topo")[0], pu("guia_topo")[1]), WH, 1)), "B3-6 seta CANETA × guia da caneta (colado ≤ 36 px)", modo="traco")
        self.marca("23_B3-6_harmonografo_threejs")
        self._fecha(antes=0.8)
        for m in (lp, lc, l23, img):
            m.clear_updaters()
        self.limpa(rt=0.4)
        self.reticula(1.0, rt=0.4)
