"""yt_0074 · PB2 = B2-1 amplitude pela largada · B2-2 fase pelo quadrante · B2-3 círculo de referência · B2-4 hélice (Three.js) ·
B2-5 plano de fase · B2-6 diferença de fase (alvos 11–16). v2: origens, centros e equilíbrios em cruzamentos (G1), uma escala por cena com o
bloco na vertical do ponto (G3), zero sobreposição medida (G4); hélice com câmera oblíqua parada e parede com o cosseno."""
from k74 import *  # noqa: F401,F403
from k74 import _base_y  # noqa: F401

EQ = -4
TV2 = 4.0                    # período de vídeo dos ponteiros e bancadas do bloco 2 (s): leitura calma
W2 = 2 * PI / TV2


def C(i, pares, s=28, x=COLX):
    return L(pares, LIN[i], x=x, s=s)


def SN(p=""):
    return r"\,\mathrm{sen}" + p


def u_de_px(p, W=960, H=540):
    return (p[0] / W * 16 - 8, 4.5 - p[1] / H * 9)


def triangulo(tx, ty, lbl=True):
    g = VGroup(seg((tx, ty), (tx + 1.5, ty), X, 4.0), seg((tx + 1.5, ty), (tx + 1.5, ty - 2.0), X, 4.0), seg((tx, ty), (tx + 1.5, ty - 2.0), X, 5.6),
               VMobject().set_points_as_corners([P3(tx + 1.3, ty), P3(tx + 1.3, ty - 0.2), P3(tx + 1.5, ty - 0.2)]).set_stroke(WH, 1.4))
    if lbl:
        a = Fm([("x_0", X), (r"=1{,}5", WH)], size=24, caneta=False)
        a.move_to(P3(tx + 0.75, 0)).shift(UP * (ty + 0.18 - _base_y(a)))
        b = Fm([("v_0", VEL), ("/", WH), (r"\omega", VEL), (r"=2{,}0", WH)], size=24, caneta=False)
        b.shift(RIGHT * (tx + 1.65 - b.get_left()[0]) + UP * (ty - 1.1 - _base_y(b)))
        c = Fm([("A", X), (r"=2{,}5", WH)], size=24, caneta=False)
        c.shift(RIGHT * (tx + 0.25 - c.get_right()[0]) + UP * (ty - 1.4 - _base_y(c)))
        g.add(a, b, c)
    return g


class PB2(Base):
    ANTES = "POR QUE PEQUENAS OSCILAÇÕES"

    def troca(self, *keep, rt=0.4):
        self._fecha(antes=rt)
        self.limpa(*keep, rt=rt)

    def corpo(self):
        self.sync = []
        self.b21()
        self.b22()
        self.b23()
        self.b24()
        self.b25()
        self.b26()
        for nome in sorted(set(n for n, *_ in self.sync)):
            e, te = max((abs(v), t) for n, t, v in self.sync if n == nome)
            print(f"[sincronia] {nome} amostras={sum(1 for n, *_ in self.sync if n == nome)} erro_max={e:.3f}px (t={te:.2f})")

    # ── B2-1 · amplitude pela largada ────────────────────────────────────────────────────────────────────
    def b21(self):
        self.an("B2-1")
        self.titulo("O CASO GERAL: AMPLITUDE PELA LARGADA", rt=0.3)
        b = Bancada(piso=0, parede=-7, eq=EQ, xfim=-1, d=0.75)
        self.cruz("B2-1 equilíbrio / piso", EQ, 0)
        vx0 = Vet(EQ, 2.0, 0.75, X, [("x_0", X)], w=3.2)
        self.play(FadeIn(b), run_time=0.6)
        self.gb("A largada dá a posição inicial e a velocidade inicial")
        l1 = C(0, [("x", X), ("(0)=", WH), ("x_0", X), (r",\ \ ", WH), ("v", VEL), ("(0)=", WH), ("v_0", VEL)])
        vv0 = Vet(EQ + 0.75, 2.5, 0.9, VEL, [("v_0", VEL)], g0=0.0, w=3.2)
        self.add(vv0)
        self.play(GrowFromPoint(vx0, P3(EQ, 2.0)), vv0.g.animate.set_value(1.0), run_time=0.7)
        # §3b (final): o bloco larga de x0 com v0 e oscila com a amplitude nova (2,5 cm = 1,25 u); x0 e v0 ficam marcando a largada
        relb = self.relogio(W2)
        self.osc_rel(b, 1.25, relb, -math.acos(0.6), nome="B2-1 bloco (larga de x0 com v0; A = 2,5 cm)")
        self.pena(l1)
        self.gb("a energia na largada é a mesma energia lá na ponta")
        l2 = C(1, [(r"\tfrac{1}{2}", WH), ("k", KM), (r"\,x_0^2", X), (r"+\tfrac{1}{2}", WH), ("m", MAS), (r"\,v_0^2", VEL), (r"=\tfrac{1}{2}", WH), ("k", KM),
                   (r"\,A^2", X)], s=26)
        self.pena(l2)
        self.gb("Divide tudo pela metade da constante da mola")
        l3 = C(2, [("A^2", X), ("=", WH), ("x_0^2", X), ("+(", WH), ("m", MAS), ("/", WH), ("k", KM), (r")\,", WH), ("v_0^2", VEL)], s=26)
        self.gm("B2-1.2→1.3 divide por ½k", l2.copy(), l3,
                [(gp(l2, 8), gp(l3, 0)), (gp(l2, 6, sub=slice(0, 1)), gp(l3, 1)), (gp(l2, 2), gp(l3, 2)), (gp(l2, 3, sub=slice(0, 1)), gp(l3, 3, sub=slice(0, 1))),
                 (gp(l2, 4), gp(l3, 4)), (gp(l2, 7), gp(l3, 6)), (gp(l2, 5), gp(l3, 8))], rt=1.4, copia=True)
        self.degrau("B2-1.3", "A² = x0² + (m/k) v0² (glyph map: divide por ½k)")
        self.gb("a amplitude é a raiz da posição inicial ao quadrado")
        mo, l4 = molda(3, [("A", X), ("=", WH), (r"\sqrt{x_0^2+v_0^2/\omega^2}", [WH, WH, X, X, X, WH, VEL, VEL, VEL, WH, VEL, VEL])], 4.1, s=26, dy0=0.45, dy1=0.6)
        self.play(Create(mo), run_time=0.5)
        self.pena(l4)
        self.gb("A velocidade inicial sobre ômega dá dois centímetros")
        l5 = C(4, [("x_0", X), (r"=0{,}015\ \mathrm{m},\ \ ", WH), ("v_0", VEL), ("/", WH), (r"\omega", VEL), (r"=0{,}40/20=0{,}020\ \mathrm{m}", WH)], s=24)
        self.pena(l5)
        self.degrau("B2-1.5", "v0/ω = 0,40/20 = 0,020 m (antes dos quadrados)")
        self.gb("soma os quadrados dos dois catetos")
        tri = triangulo(-5, -1)
        self.cruz("B2-1 vértice do triângulo (1 u = 1 cm)", -5, -1)
        esc = MathTex(r"1\ \mathrm{u}=1\ \mathrm{cm}", font_size=19).set_color(DIM).move_to(P3(-4.25, -3.4))
        l6 = C(5, [("A^2", X), (r"=0{,}000225+0{,}000400=0{,}000625", WH)], s=24)
        self.tri_g = VGroup(*tri[:4])
        self.pena(l6, extra=(Create(self.tri_g), FadeIn(tri[4:]), FadeIn(esc)))
        self.degrau("B2-1.6", "A² = 0,000225 + 0,000400 = 0,000625 (antes da raiz)")
        self.folga(tri[4], b.pis, "B2-1 rótulo x0 × piso", modo="traco")
        self.folga(tri[6], tri[2], "B2-1 rótulo A × hipotenusa", modo="traco")
        self.folga(tri[5], tri[1], "B2-1 rótulo v0/ω × cateto", modo="traco")
        self.tri = tri
        self.gb("dois vírgula cinco centímetros")
        l7 = C(6, [("A", X), (r"=0{,}025\ \mathrm{m}=2{,}5\ \mathrm{cm}", WH)], s=26)
        self.pena(l7)
        self.degrau("B2-1.7", "A = 0,025 m = 2,5 cm")
        self.gb("a posição é a posição inicial vezes o cosseno")
        l8 = C(7, [("x", X), ("(t)=", WH), ("x_0", X), (r"\cos", WH), (r"\omega", VEL), ("t+(", WH), ("v_0", VEL), ("/", WH), (r"\omega", VEL), (")", WH), (SN(), WH),
                   (r"\,\omega", VEL), ("t", WH)], s=24)
        self.pena(l8)
        self.wait(1.0)
        self.pausa_antes(relb, 2 * PI, 0.0, self.t)                    # a marca com o bloco na largada (x0, indo para a direita)
        self.marca("11_B2-1_amplitude_largada")
        relb.segue()
        self.troca(self.tri_g)

    # ── B2-2 · a fase pelo quadrante ─────────────────────────────────────────────────────────────────────
    def b22(self):
        self.an("B2-2")
        self.titulo("A FASE PELO QUADRANTE", rt=0.3)
        so = selo(3.4, 3.3, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ, size=12.2, w=5.4)
        ox, oy = -5, -1                       # o triângulo do B2-1 já está com o vértice aqui (alvo v2 12)
        self.cruz("B2-2 origem dos eixos", ox, oy)
        tri = self.tri
        eix = VGroup(seg((ox - 2, oy), (ox + 2, oy), DIM, 2.0), seg((ox, oy + 2), (ox, oy - 2.2), DIM, 2.0))
        qs = VGroup(*[txt(n_, 17, DIM).move_to(P3(ox + dx, oy + dy)) for n_, dx, dy in (("I", 1.75, 0.35), ("II", -1.75, 0.35), ("III", -1.75, -0.35), ("IV", 1.75, -0.35))])
        self.play(FadeIn(so), Create(eix), FadeIn(qs), run_time=0.8)
        print(f"[ponte] selo B2-2 {self.t:.2f}")
        self.gb("Põe t igual a zero na posição e na velocidade")
        l1 = C(0, [("x_0", X), ("=", WH), ("A", X), (r"\cos", WH), (r"\phi", ANG), (r",\ \ ", WH), ("v_0", VEL), ("=-", WH), ("A", X), (r"\,\omega", VEL), (SN(), WH),
                   (r"\,\phi", ANG)], s=26)
        self.pena(l1)
        self.gb("O cosseno de phi é um vírgula cinco sobre dois vírgula cinco")
        l2 = C(1, [(r"\cos", WH), (r"\phi", ANG), ("=", WH), ("x_0", X), ("/", WH), ("A", X), (r"=0{,}015/0{,}025=0{,}6", WH)], s=26)
        self.pena(l2)
        self.degrau("B2-2.2", "cos φ = 0,6 (separado)")
        self.gb("o seno de phi é menos dois sobre dois vírgula cinco")
        l3 = C(2, [(SN(), WH), (r"\phi", ANG), ("=-", WH), ("v_0", VEL), ("/(", WH), ("A", X), (r"\omega", VEL), (r")=-0{,}020/0{,}025=-0{,}8", WH)], s=26)
        self.pena(l3)
        self.degrau("B2-2.3", "sen φ = −0,8 (separado)")
        self.gb("o ângulo mora no quarto quadrante")
        l4 = C(3, [(r"\cos", WH), (r"\phi", ANG), (r">0,\ ", WH), (SN(), WH), (r"\phi", ANG), (r"<0\ \Rightarrow\ ", WH), ("@4º QUADRANTE", WH)], s=26)
        ar = arco(ox, oy, 0.55, 0.0, -math.atan2(2.0, 1.5), ANG, 3.0)
        lph = MathTex(r"\phi", font_size=30).set_color(ANG).move_to(P3(ox + 0.85, oy - 0.38))
        self.pena(l4)
        self.play(Create(ar), FadeIn(lph), run_time=0.6)
        self.degrau("B2-2.4", "quadrante antes do ângulo")
        self.gb("phi vale menos zero vírgula nove dois sete radiano")
        l5 = C(4, [(r"\phi", ANG), (r"\approx -0{,}927\ \mathrm{rad}\approx -53{,}1^{\circ}", WH)], s=26)
        calc = RoundedRectangle(corner_radius=0.1, width=4.6, height=0.7).set_stroke(STEEL, 2.2).set_fill("#1C2630", 1).move_to(P3(-5.2, 2.35))
        ct = MathTex(r"\tan^{-1}(-4/3)=-53{,}1^{\circ}", font_size=29).set_color(WH).move_to(P3(-5.2, 2.35))
        self.pena(l5)
        self.play(FadeIn(calc), FadeIn(ct), run_time=0.5)
        self.degrau("B2-2.5", "φ ≈ −0,927 rad ≈ −53,1°")
        self.gb("A tangente dá menos quatro terços")
        l6 = C(5, [(r"\tan", WH), (r"\phi", ANG), ("=-", WH), ("v_0", VEL), ("/(", WH), (r"\omega", VEL), ("x_0", X), (")=-4/3", WH), ("@: SÓ A TANGENTE NÃO DECIDE", WH)],
               s=22)
        fant = VGroup(DashedLine(P3(ox, oy), P3(ox - 1.5, oy + 2.0), dash_length=0.1), DashedLine(P3(ox - 1.5, oy + 2.0), P3(ox - 1.5, oy), dash_length=0.1)
                      ).set_stroke(X, 2.6, 0.4)
        xis = MathTex(r"\boldsymbol{\times}", font_size=34).set_color(RISCO).move_to(P3(ox - 1.5, oy + 2.32))
        nao = linha([("@NÃO:", DIM), (r"\cos\phi>0", DIM)], size=28, tsize=15)
        nao.move_to(P3(ox - 1.5, oy + 2.75))
        self.pena(l6)
        self.play(Create(fant), run_time=0.6)
        self.play(FadeIn(xis), caneta(nao), run_time=0.8)
        nao._esc = True
        self.folga(nao, calc, "B2-2 'NÃO: cos φ > 0' × calculadora", modo="caixa")
        self.folga(xis, fant, "B2-2 ✗ × fantasma", modo="traco")
        self.folga(qs[3], tri[1], "B2-2 rótulo IV × cateto", modo="traco")
        self.folga(qs[1], fant, "B2-2 rótulo II × fantasma", modo="traco")
        self.gb("a equação do movimento fica completa")
        mo, l7 = molda(6, [("x", X), (r"(t)=0{,}025\cos(20t-0{,}927)", WH)], 5.0, s=26)
        self.play(Create(mo), run_time=0.5)
        self.pena(l7)
        self.wait(1.0)
        self.marca("12_B2-2_fase_quadrante")
        self.troca()

    # ── B2-3 · o círculo de referência ───────────────────────────────────────────────────────────────────
    def b23(self):
        self.an("B2-3")
        self.titulo("O CÍRCULO DE REFERÊNCIA", rt=0.3)
        cx, cy, R, yr = -3, 1, 1.6, -1
        self.cruz("B2-3 centro do círculo", cx, cy)
        self.cruz("B2-3 trilho (y) / equilíbrio (x)", cx, yr)
        rel = self.relogio(W2)
        th0 = math.radians(40)
        th = lambda: th0 + rel.fase()
        q = lambda: (cx + R * math.cos(th()), cy + R * math.sin(th()))
        circ = circ_trac(cx, cy, R, X, 2.0, 0.8)
        eixo = seg((cx - 2.2, cy), (cx + 2.2, cy), DIM, 1.6, 0.7)
        trilho = seg((cx - 2.2, yr), (cx + 2.2, yr), STEEL, 2.8)
        pont = always_redraw(lambda: VGroup(SetaF((cx, cy), q(), X, w=4.0, ponta=0.22, larg=0.18), ponto(*q(), r=0.09)))
        lQ = always_redraw(lambda: MathTex("Q", font_size=29).set_color(WH).move_to(P3(q()[0] + 0.3 * math.cos(th()) + 0.12, q()[1] + 0.3 * math.sin(th()) + 0.1)))
        arc_ = always_redraw(lambda: arco(cx, cy, 0.45, 0.0, (th() % (2 * PI)), ANG, 2.6))
        lth = always_redraw(lambda: MathTex(r"\theta", font_size=28).set_color(ANG).move_to(P3(cx + 0.68 * math.cos((th() % (2 * PI)) / 2),
                                                                                                  cy + 0.68 * math.sin((th() % (2 * PI)) / 2))))
        piso_b = -3
        b = Bancada(piso=piso_b, parede=-7, eq=cx, s=0.6, rot_m=None, rot_k=None, eq_lbl=False, xfim=-0.5, borda=2.4)
        guia = always_redraw(lambda: DashedLine(P3(q()[0], q()[1]), P3(q()[0], piso_b + 0.6), dash_length=0.07).set_stroke(WH, 1.4, 0.75))
        P_ = always_redraw(lambda: VGroup(Dot(P3(q()[0], yr), radius=0.1, color=X), MathTex("P", font_size=26).set_color(X).move_to(P3(q()[0] + 0.24, yr - 0.62))))
        self.osc_rel(b, R, rel, th0, nome="B2-3 bloco")
        P_.add_updater(lambda m, dt: dt > 0 and self.sync.append(("B2-3 Q × sombra × bloco", self.tc(), (q()[0] - b.xc()) * 120)))
        self.play(Create(circ), Create(eixo), Create(trilho), run_time=0.8)
        self.add(pont, lQ, arc_, lth)
        self.gb("com velocidade angular igual ao nosso ômega")
        l1 = C(0, [("Q", WH), ("@: MCU DE RAIO", WH), (r"\ A", X), (r",\ \ ", WH), (r"\theta", ANG), ("=", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG)], s=26)
        self.pena(l1)
        self.gb("as coordenadas dele são a amplitude vezes o cosseno")
        l2 = C(1, [("Q", WH), ("=(", WH), ("A", X), (r"\cos", WH), (r"\theta", ANG), (r",\ ", WH), ("A", X), (SN(), WH), (r"\,\theta", ANG), (")", WH)], s=26)
        self.pena(l2)
        self.gat("acende a lâmpada lá em cima")
        self.add(b, guia, P_)
        self.gb("ela é a amplitude vezes o cosseno de ômega t mais phi")
        l3 = C(2, [("@SOMBRA:", WH), ("x", X), ("=", WH), ("A", X), (r"\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (")", WH)], s=26)
        self.pena(l3)
        self.degrau("B2-3.3", "projeção da posição")
        tv = lambda: (-math.sin(th()), math.cos(th()))
        vQ = always_redraw(lambda: VGroup(SetaF(q(), (q()[0] + tv()[0], q()[1] + tv()[1]), VEL, w=3.2),
                                          MathTex("v_Q", font_size=25).set_color(VEL).move_to(P3(q()[0] + 1.3 * tv()[0], q()[1] + 1.3 * tv()[1] + 0.05))))
        sgn = lambda v_: 1 if v_ >= 0 else -1
        vS = always_redraw(lambda: VGroup(SetaF((q()[0], yr + 0.18), (q()[0] + tv()[0], yr + 0.18), VEL, w=3.2, ponta=0.16, larg=0.13),
                                          MathTex("v", font_size=25).set_color(VEL).move_to(P3(q()[0] + tv()[0] + 0.2 * sgn(tv()[0]), yr + 0.24)).set_opacity(
                                              1 if abs(tv()[0]) > 0.15 else 0)))
        self.gb("A sombra dessa seta é menos ômega vezes a amplitude vezes o seno")
        l4 = C(3, [("|v_Q|=", VEL), (r"\omega", VEL), ("A", X), ("@, TANGENTE", WH), (r"\Rightarrow", WH), ("@SOMBRA:", WH), ("-", WH), (r"\omega", VEL), ("A", X),
                   (SN("("), WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (")=", WH), ("v", VEL)], s=20)
        self.add(vQ, vS)
        self.pena(l4)
        self.degrau("B2-3.4", "projeção da velocidade")
        ru = lambda: ((cx - q()[0]) / R, (cy - q()[1]) / R)                    # unitário de Q para o centro
        off = lambda: (-ru()[1] * 0.28, ru()[0] * 0.28)                        # a_Q deslocada 0,28 u do raio (folga ≥ 12 px das pontas)
        aQ = always_redraw(lambda: VGroup(SetaF((q()[0] + off()[0], q()[1] + off()[1]), (q()[0] + off()[0] + 0.8 * ru()[0], q()[1] + off()[1] + 0.8 * ru()[1]), ACC, w=3.2),
                                          MathTex("a_Q", font_size=25).set_color(ACC).move_to(
                                              P3(q()[0] + 1.9 * off()[0] + 0.45 * ru()[0], q()[1] + 1.9 * off()[1] + 0.45 * ru()[1]))))
        aS = always_redraw(lambda: VGroup(SetaF((q()[0], yr - 0.18), (q()[0] + 0.8 * ru()[0], yr - 0.18), ACC, w=3.2, ponta=0.16, larg=0.13),
                                          MathTex("a", font_size=25).set_color(ACC).move_to(P3(q()[0] + 0.8 * ru()[0] + 0.2 * sgn(ru()[0]), yr - 0.26)).set_opacity(
                                              1 if abs(ru()[0]) > 0.15 else 0)))
        self.gb("A aceleração do movimento circular aponta para o centro")
        l5 = C(4, [("|a_Q|=", ACC), (r"\omega^2", VEL), ("A", X), ("@, PARA O CENTRO", WH)], s=26)
        self.add(aQ)
        self.pena(l5)
        self.gb("A sombra dela é menos ômega ao quadrado vezes a posição")
        l6 = C(5, [("@SOMBRA:", WH), ("-", WH), (r"\omega^2", VEL), ("A", X), (r"\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (")=-", WH), (r"\omega^2", VEL),
                   ("x", X), ("=", WH), ("a", ACC)], s=24)
        self.add(aS)
        self.pena(l6)
        self.degrau("B2-3.6", "projeção da aceleração")
        self.gb("o MHS é a sombra de um movimento circular uniforme")
        mo, l7 = molda(6, [("@MHS = SOMBRA DO MCU;", WH), (r"\ \phi", ANG), ("@= ÂNGULO EM", WH), (r"\ t=0", WH)], 7.35, s=24)
        self.play(Create(mo), run_time=0.5)
        self.pena(l7)
        cg, cfs, (xok, yok) = cartao_em(-7.5, 3.3, [[("@MHS = PROJEÇÃO DO MCU", WH)]], escala=0.85)
        self.folga(cg[0], circ, "B2-3 cartão × círculo de referência", modo="caixa")
        self.play(FadeIn(cg), run_time=0.5)
        ok = check(xok, yok[0])
        self.pena(ok)
        print(f"[ponte] ✓ B2-3.7 {self.t:.2f}")
        self.pausa_antes(rel, 2 * PI, 0.0, self.alvo / FPS - 1.2)     # Q de volta a 40°
        self.folga(aQ[0], pont[0], "B2-3 seta a_Q × ponteiro (Q a 40°, traço a traço)", modo="pontos")
        self.folga(aQ[1], pont[0], "B2-3 rótulo a_Q × ponteiro", modo="traco")
        self.folga(vQ[1], vQ[0], "B2-3 rótulo v_Q × seta", modo="traco")
        self.folga(P_[1], aS[0], "B2-3 rótulo P × sombra de a", modo="traco")
        self.folga(lQ, vQ[0], "B2-3 rótulo Q × seta v_Q", modo="traco")
        self.marca("13_B2-3_circulo_referencia")
        # §3b (final): a física continua se movendo no tempo extra da fala
        rel.segue()
        self.troca()

    # ── B2-4 · hélice do tempo (Three.js) ────────────────────────────────────────────────────────────────
    def b24(self):
        self.an("B2-4")
        tl = json.loads((AQUI / "threejs" / "helice" / "timeline.json").read_text(encoding="utf-8"))
        HP = 1080 if config.pixel_height >= 1080 else 540          # final 1080p: pontos dos quadros 1920×1080 (mesmo fps do render)
        pts = json.loads((AQUI / "threejs" / "helice" / f"pontos_{HP}.json").read_text(encoding="utf-8"))
        t0 = self._q0 / FPS
        ox, oy, A, Pp = tl["ox"], tl["oy"], tl["A"], tl["P"]
        self.cruz("B2-4 origem (centro do ponteiro em t = 0)", ox, oy)
        self.cruz("B2-4 piso quadriculado (y)", None, tl["piso_y"])
        self.titulo("A HÉLICE DO TEMPO", rt=0.3)
        img = self.camada3d("helice", tl["n_quadros"], t0=t0)
        self.reticula(0.25, rt=0.5)
        self.add(img)
        k = lambda: str(max(0, min(tl["n_quadros"] - 1, round((self.tc() - t0) * FPS))))
        pu = lambda nome: u_de_px(pts[k()][nome], W=HP * 16 // 9, H=HP)
        vis = lambda: suave((self.tc() - t0 - tl["s_rot"]) / (tl["s_obl"] - tl["s_rot"]))
        lx = always_redraw(lambda: MathTex("x", font_size=29).set_color(X).move_to(P3(pu("xtopo")[0] + 0.22, pu("xtopo")[1] + 0.1)))
        lt = always_redraw(lambda: MathTex("t", font_size=29).set_color(WH).move_to(P3(pu("t1")[0] + 0.25, pu("t1")[1])).set_opacity(
            min(1.0, abs(pu("t1")[0] - pu("origem")[0]) / 1.5)))
        lA = always_redraw(lambda: MathTex("A", font_size=29).set_color(X).move_to(P3(pu("raio0")[0] - 0.32, pu("raio0")[1])))
        lQ = always_redraw(lambda: MathTex("Q", font_size=27).set_color(WH).move_to(P3(pu("Q")[0] + 0.25, pu("Q")[1] + 0.22)))
        lT = always_redraw(lambda: MathTex("T", font_size=30).set_color(VEL).move_to(P3(pu("chaveT")[0], pu("chaveT")[1] - 0.3)).set_opacity(
            vis() if pts[k()]["sq"] >= Pp else 0.0))
        self.add(lx, lt, lA, lQ, lT)
        self.gb("Deixa o ponteiro girando")
        self.gb("Agora vai girando a câmera para o lado")
        nota = txt("DE FRENTE: CÍRCULO · DE LADO: COSSENO", 20.5, WH)      # v3 (M4): ≥ 20 px
        nota.move_to(P3(0, 3.2)).align_to(P3(-7.68, 0), LEFT)
        self.pena(nota, ritmo=0.5)
        # oblíqua parada (3 s): a hélice lê como mola; quadro do alvo 14 no meio da parada
        q_obl = round(t0 * FPS) + tl["q_obl_meio"]
        if q_obl > self.nq:
            self.wait((q_obl - self.nq - 8) / FPS)
        um = txt("UMA VOLTA DO PONTEIRO = UM PERÍODO", 20.5, WH)
        um.move_to(P3(0, 2.65)).align_to(P3(-7.68, 0), LEFT)
        self.pena(um, ritmo=0.35)
        if q_obl > self.nq:
            self.wait((q_obl - self.nq) / FPS)
        print(f"[3d] B2-4 oblíqua parada: quadro local {tl['q_obl_meio']} (elevação {pts[str(tl['q_obl_meio'])]['elev_graus']}°, "
              f"azimute {pts[str(tl['q_obl_meio'])]['azimute_graus']}°) t={self.t:.2f}")
        self.marca("14_B2-4_helice_threejs")
        # parada lateral: a câmera fica exatamente de lado; o Manim põe os eixos x(t) e o cosseno por cima e corta para o 2D
        q_stop = round(t0 * FPS) + tl["q_stop"]
        if q_stop > self.nq:
            self.wait((q_stop - self.nq) / FPS)
        print(f"[3d] B2-4 parada da câmera no quadro local {tl['q_stop']} (azimute {pts[str(tl['q_stop'])]['azimute_graus']}°) t={self.t:.2f}")
        Tq = tl["T"]
        sq_now = lambda: (self.tc() - t0 - tl["s_mov"]) / Tq * Pp           # posição de Q no eixo t (u), sem parar
        L_ = tl["voltas"] * Pp
        ex = eixos(ox, oy, L_ + 0.4, h=1.7, roty=None, rot=None)
        cv = curva(ox, oy, L_, lambda s: A * math.cos(2 * PI * s / Pp), X, w=3.6)
        chv = chave_h(ox, ox + Pp, oy - A - 0.45, ANG, None, cima=False)
        self.play(Create(ex), Create(cv), run_time=0.6)
        for m in (lx, lt, lA, lQ, lT):
            m.clear_updaters()
        self.remove(img)
        lA.move_to(P3(ox - 0.32, oy + A / 2))
        img.clear_updaters()
        lT.move_to(P3(ox + Pp / 2, oy - A - 0.45 - 0.42)).set_opacity(1)
        sm_ = lambda: sq_now() % L_
        pt2 = always_redraw(lambda: VGroup(ponto(ox + sm_(), oy + A * math.cos(2 * PI * sm_() / Pp), 0.09),
                                           SetaF((ox + sm_(), oy), (ox + sm_(), oy + A * math.cos(2 * PI * sm_() / Pp)), X, w=3.0, ponta=0.16, larg=0.13)))
        lQ.add_updater(lambda m: m.move_to(P3(ox + sm_() + 0.25, oy + A * math.cos(2 * PI * sm_() / Pp) + 0.22)))
        self.add(chv, pt2)
        self.reticula(1.0, rt=0.5)
        print(f"[3d] B2-4 corte para o 2D t={self.t:.2f}; o ponto segue percorrendo o cosseno")
        self.gb("O ângulo do ponteiro, ômega t mais phi, tem até nome")
        fa = linha([(r"\omega", VEL), ("t+", WH), (r"\phi", ANG), ("@= FASE", WH)], size=M_COL * 28 / 30, tsize=T_COL * 28 / 30)
        poe(fa, 1.4, x=COLX)
        self.pena(fa)
        self.folga(fa, cv, "B2-4 linha da fase × cosseno", modo="traco")
        self.folga(um, nota, "B2-4 textos do topo", modo="caixa")
        self.folga(lT, chv, "B2-4 rótulo T × chave", modo="traco")
        self.wait(1.0)
        self.troca()

    # ── B2-5 · o plano de fase ───────────────────────────────────────────────────────────────────────────
    def b25(self):
        self.an("B2-5")
        self.titulo("O PLANO DE FASE", rt=0.3)
        so = selo(3.4, 3.3, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ, size=12.2, w=5.4)
        ox, oy = -4, -1
        self.cruz("B2-5 origem do plano de fase", ox, oy)
        ax = VGroup(seg((ox - 2.6, oy), (ox + 2.6, oy), X, 2.2), SetaF((ox + 2.55, oy), (ox + 2.75, oy), X, w=2.2, ponta=0.18, larg=0.15),
                    seg((ox, oy - 2.4), (ox, oy + 2.4), VEL, 2.2), SetaF((ox, oy + 2.35), (ox, oy + 2.55), VEL, w=2.2, ponta=0.18, larg=0.15))
        lx = MathTex("x", font_size=29).set_color(X).move_to(P3(ox + 2.95, oy))
        lv = Fm([("v", VEL), ("/", WH), (r"\omega", VEL)], size=28, caneta=False)
        lv.next_to(P3(ox + 0.18, oy + 2.55), RIGHT, buff=0)
        Ar = ValueTracker(1.6)                  # 1 u = 1,25 cm nos dois eixos: 2 cm → 1,6 u; 2,5 cm → 2,0 u
        rel = self.relogio(W2)
        th0 = math.radians(-60)
        th = lambda: th0 + rel.fase()
        p = lambda: (ox + Ar.get_value() * math.cos(th()), oy - Ar.get_value() * math.sin(th()))      # (x, v/ω) = (A cos θ, −A sen θ): horário
        circ = always_redraw(lambda: Circle(radius=Ar.get_value()).move_to(P3(ox, oy)).set_stroke(X, 3.6))
        pont = always_redraw(lambda: VGroup(SetaF((ox, oy), p(), X, w=3.2), ponto(*p(), r=0.1)))

        def raio_pos():
            ux, uy = (p()[0] - ox) / Ar.get_value(), (p()[1] - oy) / Ar.get_value()
            nx, ny = uy, -ux                    # perpendicular ao raio, para fora do sentido de giro
            return P3(ox + 0.5 * (p()[0] - ox) + 0.33 * nx, oy + 0.5 * (p()[1] - oy) + 0.33 * ny)
        rlb = txt("RAIO", 13.4, WH)
        rlb.add_updater(lambda m: m.move_to(raio_pos()))
        piso_b = 2
        b = Bancada(piso=piso_b, parede=-7, eq=ox, s=0.5, rot_m=None, rot_k=None, eq_lbl=False, eq_linha=False, xfim=-1.5, borda=2.0, molaw=2.6)
        self.cruz("B2-5 bancada: equilíbrio na vertical do eixo / piso", ox, piso_b)

        def osc_amp(m):
            m.d.set_value(p()[0] - ox)          # mesma escala: o bloco fica na vertical do ponto (G3)
        b._osc = osc_amp
        b.add_updater(osc_amp)
        guia = always_redraw(lambda: DashedLine(P3(p()[0], p()[1] + 0.12), P3(p()[0], piso_b), dash_length=0.07).set_stroke(WH, 1.2, 0.6))
        pont.add_updater(lambda m, dt: dt > 0 and self.sync.append(("B2-5 ponto × bloco (mesma vertical)", self.tc(), (p()[0] - b.xc()) * 120)))
        hor = curva_seta((ox + 2.3 * math.cos(math.radians(75)), oy + 2.3 * math.sin(math.radians(75))),
                         (ox + 2.3 * math.cos(math.radians(30)), oy + 2.3 * math.sin(math.radians(30))), ANG, ang=-0.3)
        lho = txt("HORÁRIO", 10.5, ANG)
        lho.move_to(P3(0, oy + 2.0)).align_to(P3(ox + 2.55, 0), LEFT)
        self.play(FadeIn(so), Create(ax), FadeIn(lx), FadeIn(lv), run_time=0.7)
        print(f"[ponte] selo B2-5 {self.t:.2f}")
        self.add(b, guia)
        self.gb("desenha a posição contra a velocidade dividida por ômega")
        l1 = C(0, [("x", X), ("=", WH), ("A", X), (r"\cos", WH), (r"\theta", ANG), (r",\ \ ", WH), ("v", VEL), ("/", WH), (r"\omega", VEL), ("=-", WH), ("A", X),
                   (SN(), WH), (r"\,\theta", ANG)], s=26)
        self.add(pont)
        self.pena(l1)
        self.gb("Soma os quadrados")
        l2 = C(1, [("x^2", X), ("+(", WH), ("v", VEL), ("/", WH), (r"\omega", VEL), (")^2=", WH), ("A^2", X), (r"(\cos^2", WH), (r"\theta", ANG), ("+", WH), (SN("^2"), WH),
                   (r"\theta", ANG), (")=", WH), ("A^2", X)], s=24)
        self.pena(l2)
        self.degrau("B2-5.2", "x² + (v/ω)² = A²")
        self.gb("anda num círculo de raio igual à amplitude")
        l3 = C(2, [("@CÍRCULO DE RAIO", WH), (r"\ A", X), ("@, SENTIDO HORÁRIO", WH)], s=26)
        self.add(circ)
        self.play(Create(circ), run_time=0.8)
        self.add(rlb)
        self.play(FadeIn(hor), FadeIn(lho), run_time=0.4)
        self.pena(l3)
        print("[grade] B2-5 plano de fase: escalas iguais (1 u = 1,25 cm nos dois eixos), círculo redondo; bloco com o mesmo x do ponto")
        self.gb("a energia total é meio da constante da mola vezes a posição ao quadrado")
        l4 = C(3, [("E", WH), (r"=\tfrac{1}{2}", WH), ("k", KM), ("x^2", X), (r"+\tfrac{1}{2}", WH), ("m", MAS), ("v^2", VEL), (r"=\tfrac{1}{2}", WH), ("k", KM), ("[", WH),
                   ("x^2", X), ("+(", WH), ("v", VEL), ("/", WH), (r"\omega", VEL), (")^2]", WH)], s=24)
        self.pena(l4)
        self.degrau("B2-5.4", "E = ½ k [x² + (v/ω)²]")
        self.gb("a energia é o tamanho do círculo")
        mo, l5 = molda(4, [("E", WH), (r"=\tfrac{1}{2}", WH), ("k", KM), (r"\,(\mathrm{RAIO})^2", WH)], 4.3)
        velho = circ_trac(ox, oy, 1.6, WH, 2.0, 0.7)
        self.play(Create(mo), run_time=0.4)
        self.pena(l5)
        self.add(velho)
        self.play(Ar.animate.set_value(2.0), run_time=1.2)
        self.gb("o círculo vira uma elipse")
        l6 = C(5, [("@NO PLANO (", WH), ("x", X), (",", WH), ("v", VEL), ("@): ELIPSE DE SEMIEIXOS", WH), (r"\ A", X), ("@E", WH), (r"\omega", VEL), ("A", X)], s=22)
        self.pena(l6)
        self.pausa_antes(rel, 2 * PI, math.radians(30) - th0, self.alvo / FPS - 1.2)     # ponto a −30° (θ = 30°)
        self.folga(rlb, pont[0], "B2-5 RAIO × seta do raio", modo="traco")
        self.folga(rlb, pont[1], "B2-5 RAIO × ponto", modo="caixa")
        self.folga(lho, hor, "B2-5 HORÁRIO × seta", modo="traco")
        self.folga(lv, b, "B2-5 rótulo v/ω × bancada", modo="caixa")
        self.marca("15_B2-5_plano_fase")
        # §3b (final): a física continua se movendo no tempo extra da fala
        rel.segue()
        self.troca()

    # ── B2-6 · diferença de fase ─────────────────────────────────────────────────────────────────────────
    def b26(self):
        self.an("B2-6")
        self.titulo("DIFERENÇA DE FASE", rt=0.3)
        rel = self.relogio(W2)
        dph = ValueTracker(0.0)
        th = lambda: rel.fase()
        Ab = 0.6
        eqb = -5
        bks = []
        for yb, cor in ((2, X1), (0, X2)):
            bk = Bancada(piso=yb, parede=-7, eq=eqb, s=0.6, rot_m=None, rot_k=None, eq_lbl=False, xfim=-3.6, borda=2.6, molaw=2.6, hpar=1.0)
            bk.blo.set_stroke(cor, 2.6)
            bks.append(bk)
            self.cruz(f"B2-6 bancada (equilíbrio, piso {yb})", eqb, yb)
        self.osc_rel(bks[0], Ab, rel, 0.0, nome="B2-6 x1")

        def up2(m):
            m.d.set_value(Ab * math.cos(th() + dph.get_value()))
        bks[1].add_updater(up2)
        bks[1]._osc = up2
        cx, cy, R = -2, 1, 1.4                  # círculo ×1,4 com centro em cruzamento
        self.cruz("B2-6 centro do círculo", cx, cy)
        cir = circ_trac(cx, cy, R, DIM, 1.8, 0.8)
        p1 = lambda: (cx + R * math.cos(th()), cy + R * math.sin(th()))
        p2 = lambda: (cx + R * math.cos(th() + dph.get_value()), cy + R * math.sin(th() + dph.get_value()))
        ponts = always_redraw(lambda: VGroup(SetaF((cx, cy), p1(), X1, w=3.6), SetaF((cx, cy), p2(), X2, w=3.6)))
        arc_ = always_redraw(lambda: VGroup(arco(cx, cy, 0.45, th() % (2 * PI), th() % (2 * PI) + dph.get_value(), ANG, 2.6),
                                            MathTex(r"\Delta\phi", font_size=26).set_color(ANG).move_to(
                                                P3(cx + 0.78 * math.cos(th() + dph.get_value() / 2), cy + 0.78 * math.sin(th() + dph.get_value() / 2))).set_opacity(
                                                1 if dph.get_value() > 0.3 else 0)))
        o = (-7, -2)
        self.cruz("B2-6 origem x1, x2 (t)", *o)
        ex = eixos(*o, 6.0, h=1.0, roty=None, rot=None)
        lt = MathTex("t", font_size=28).set_color(WH).move_to(P3(o[0] + 6.45, o[1] + 0.28))
        c1 = curva(*o, 6.0, lambda t: 0.85 * math.cos(PI * t / 2), X1, w=3.4)
        c2 = always_redraw(lambda: curva(*o, 6.0, lambda t: 0.85 * math.cos(PI * t / 2 + dph.get_value()), X2, w=3.4))
        y1f = o[1] + 0.85 * math.cos(3 * PI)
        lx1 = MathTex("x_1", font_size=28).set_color(X1).move_to(P3(-0.15, y1f))

        def pos_x2(m):
            y2 = o[1] + 0.85 * math.cos(3 * PI + dph.get_value())
            if abs(y2 - y1f) < 0.4:
                y2 = y1f + 0.4
            m.move_to(P3(-0.15, y2))
        lx2 = MathTex("x_2", font_size=28).set_color(X2)
        lx2.add_updater(pos_x2)
        pos_x2(lx2)
        tu = lambda: (th() / (PI / 2)) % 4.0
        cur = always_redraw(lambda: VGroup(ponto(o[0] + tu(), o[1] + 0.85 * math.cos(th()), 0.08, X1),
                                           ponto(o[0] + tu(), o[1] + 0.85 * math.cos(th() + dph.get_value()), 0.08, X2)))
        cur.add_updater(lambda m, dt: dt > 0 and self.sync.append(("B2-6 ponteiros × curvas × blocos", self.tc(),
                                                                   (0.85 * math.cos(th() + dph.get_value()) / 0.85 * Ab - bks[1].d.get_value()) * 120)))
        selos = [selo_m(1.45 + i * 1.9, 3.3, [(r"\Delta\phi", ANG), ("=" + s_, WH)], STEEL, size=20, w=1.7) for i, s_ in enumerate(["0", r"\pi/2", r"\pi"])]
        self.play(FadeIn(bks[0]), FadeIn(bks[1]), Create(cir), Create(ex), FadeIn(lt), run_time=0.7)
        self.gb("mesma mola, mesma massa, só a largada diferente")
        l1 = C(0, [("x_1", X1), ("=", WH), ("A", X), (r"\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi_1", ANG), (r"),\ ", WH), ("x_2", X2), ("=", WH), ("A", X),
                   (r"\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi_2", ANG), (")", WH)], s=24)
        self.add(ponts, arc_)
        self.play(Create(c1), FadeIn(lx1), run_time=0.8)
        self.add(c2, cur, lx2)
        self.pena(l1)
        self.gb("o ângulo entre eles nunca muda")
        l2 = C(1, [(r"\Delta\phi", ANG), ("=", WH), (r"\phi_2", ANG), ("-", WH), (r"\phi_1", ANG), ("@= CONSTANTE", WH)], s=26)
        self.play(dph.animate.set_value(PI / 3), run_time=1.0)
        self.pena(l2)

        def estado(i, val):
            self.play(dph.animate.set_value(val), run_time=1.0)
            for sl in selos:
                if sl in self.mobjects:
                    self.remove(sl)
            for j, sl in enumerate(selos):
                s2 = sl.copy()
                s2[0].set_stroke(ANG if j == i else STEEL, 2.5)
                self.add(s2)
                selos[j] = s2
            print(f"[estado] B2-6 Δφ = {val:.4f} t={self.t:.2f}")
        self.play(*[FadeIn(s_) for s_ in selos], run_time=0.4)
        self.gb("Diferença zero: estão em fase")
        l3 = C(2, [(r"\Delta\phi", ANG), ("=0", WH), ("@: EM FASE", WH)], s=26)
        estado(0, 0.0)
        self.pena(l3)
        self.gb("Diferença de meio pi: estão em quadratura")
        l4 = C(3, [(r"\Delta\phi", ANG), (r"=\pi/2", WH), ("@: QUADRATURA (", WH), ("T", VEL), ("/4)", WH)], s=26)
        estado(1, PI / 2)
        chv = chave_h(-4.0, -3.0, -0.85, ANG, [("T", VEL), ("/4", WH)], size=22)
        self.pena(l4)
        self.play(FadeIn(chv), run_time=0.4)
        print("[grade] B2-6 quadratura: x2 adiantado de 1 quadradinho = T/4 (pico de x2 em t = 3 u, de x1 em t = 4 u)")
        self.pausa_antes(rel, 2 * PI, 0.0, self.t_gat("Diferença de pi: oposição de fase") - 1.0)
        self.folga(lx1, c1, "B2-6 legenda x1 × curva x1 (junto)", modo="traco")
        self.folga(lx2, lx1, "B2-6 legenda x2 × legenda x1", modo="caixa")
        self.folga(chv, bks[1], "B2-6 chave T/4 × bancada de baixo", modo="caixa")
        self.folga(selos[0], bks[0], "B2-6 selos × bancada de cima", modo="caixa")
        self.marca("16_B2-6_diferenca_fase")
        rel.segue()
        self.gb("Diferença de pi: oposição de fase")
        l5 = C(4, [(r"\Delta\phi", ANG), (r"=\pi", WH), ("@: OPOSIÇÃO,", WH), (r"\ x_2", X2), ("=-", WH), ("x_1", X1)], s=26)
        self.play(FadeOut(chv), run_time=0.3)
        self.remove(chv)
        estado(2, PI)
        self.pena(l5)
        self.wait(1.0)
        self._fecha(antes=0.4)
        self.limpa(rt=0.4)
