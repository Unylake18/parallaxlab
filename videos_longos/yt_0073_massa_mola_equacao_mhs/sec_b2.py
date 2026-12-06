"""yt_0073 · PB2 (v2) = B2-1 a roda das derivadas · B2-2 a solução geral · B2-3 por que duas constantes (alvos v2 08, 09, 10)."""
from k73 import *  # noqa: F401,F403
from k73 import _base_y  # noqa: F401

SEN = r"\mathrm{sen}"
CK = (r"\ \checkmark", TURQ)
D2 = ("d^2x/dt^2", ACC)
SQ_KM = (r"\sqrt{k/m}", [WH, WH, KM, WH, MAS])


def painel(px_, py_, nome, f, dxn, dyn):
    r = RoundedRectangle(corner_radius=0.08, width=2.0, height=1.0).set_stroke("#1A4A58", 1.7).set_fill(CARD, 1).move_to(P3(px_, py_))
    t = np.linspace(0, 2 * np.pi, 120)
    c = VMobject().set_points_as_corners([P3(px_ - 0.85 + 1.7 * s / (2 * np.pi), py_ + 0.32 * f(s)) for s in t]).set_stroke(X, 3.0)
    ax = seg((px_ - 0.85, py_), (px_ + 0.85, py_), DIM, 1.1)
    lb = MathTex(nome, font_size=FS(20)).set_color(WH)
    lb.move_to(P3(px_ + dxn, 0)).shift(UP * (py_ + dyn - _base_y(Fm([(nome, WH)], size=FS(20), caneta=False)) + lb.get_center()[1] - lb.get_center()[1]))
    lb.move_to(P3(px_ + dxn, py_ + dyn + 0.1))
    return VGroup(r, ax, c, lb)


def seta_arco(p1, p2, cor, w, rad=-0.3):
    """seta como a FancyArrowPatch arc3 do alvo: Bézier quadrática com o controle a rad·|p1p2| da corda."""
    p1, p2 = np.array([*p1, 0.0]), np.array([*p2, 0.0])
    d = p2 - p1
    ctrl = (p1 + p2) / 2 + rad * np.array([d[1], -d[0], 0.0])
    ts = np.linspace(0, 1, 40)
    pts = [(1 - t) ** 2 * p1 + 2 * (1 - t) * t * ctrl + t ** 2 * p2 for t in ts]
    u = pts[-1] - pts[-3]
    u = u / np.linalg.norm(u)
    n = np.array([-u[1], u[0], 0.0])
    L_, W_ = 0.24, 0.2
    base = pts[-1] - u * L_
    corpo = VMobject().set_points_as_corners([*pts[:-3], base]).set_stroke(cor, w)
    ponta = Polygon(pts[-1], base + n * W_ / 2, base - n * W_ / 2).set_stroke(cor, 0.5).set_fill(cor, 1)
    mid = 0.25 * p1 + 0.5 * ctrl + 0.25 * p2
    return VGroup(corpo, ponta), mid


class PB2(Base):
    ANTES = "A EQUAÇÃO DO MHS"

    def corpo(self):
        # ── B2-1 · a roda das derivadas (alvo 08) ────────────────────────────────────────────────────────
        cx, cy = -4, 0.5
        pos = [(cx, cy + 2.0, r"\cos", lambda t: np.cos(t), 0, 0.62), (cx + 2.5, cy, "-" + SEN, lambda t: -np.sin(t), 0.5, 0.62),
               (cx, cy - 2.0, r"-\cos", lambda t: -np.cos(t), 0, -0.85), (cx - 2.5, cy, SEN, lambda t: np.sin(t), -0.5, 0.62)]
        pains = [painel(*p) for p in pos]
        TP, RP, BP, LP = [p[:2] for p in pos]
        cant = [((TP[0] + 1.15, TP[1]), (RP[0] - 0.5, RP[1] + 0.65)), ((RP[0] - 0.5, RP[1] - 0.65), (BP[0] + 1.15, BP[1])),
                ((BP[0] - 1.15, BP[1]), (LP[0] + 0.5, LP[1] - 0.65)), ((LP[0] + 0.5, LP[1] + 0.65), (TP[0] - 1.15, TP[1]))]

        def setas(acesas):
            g = VGroup()
            for i_, (p1, p2) in enumerate(cant):
                lit = i_ < acesas
                cor, w = (TURQ, 3.3) if lit else (DIM, 2.0)
                a_, mid = seta_arco(p1, p2, cor, w)
                u = mid - P3(cx, cy)
                u = u / np.linalg.norm(u)
                lb = MathTex("d/dt", font_size=FS(16)).set_color(cor).move_to(mid + 0.4 * u)
                g.add(VGroup(a_, lb))
            return g
        arcs = setas(0)
        self.an("B2-1")
        # entrada imediata (sem palco vazio): título, painéis e setas no mesmo play
        # final M1: cada painel nasce junto do seu conteúdo (curva e rótulo), no mesmo quadro
        self.titulo_anims("QUEM RESOLVE A EQUAÇÃO?")
        self.play(*[FadeIn(p[0]) for p in pains], *[Create(p[1]) for p in pains], *[Create(p[2]) for p in pains], *[FadeIn(p[3]) for p in pains],
                  *[Create(a[0]) for a in arcs], *[FadeIn(a[1]) for a in arcs], run_time=1.0)
        self.gb("qual função derivada duas vezes")
        l1 = L([("@QUEM, DERIVADO DUAS VEZES, VOLTA COM", WH), (r"-\omega^2", VEL), ("?", WH)], LIN[0], s=26)
        self.pena(l1)
        # palco #23 e #24: os dois candidatos que falham, no centro da roda
        ga = VGroup(seg((cx - 0.8, cy - 0.35), (cx + 0.8, cy - 0.35), DIM, 1.4),
                    VMobject().set_points_as_corners([P3(cx - 0.8 + 1.6 * u, cy - 0.35 + 0.7 * (math.exp(2.2 * u) - 1) / (math.exp(2.2) - 1)) for u in np.linspace(0, 1, 40)]).set_stroke(X, 3.0),
                    MathTex(r"(e^{t})''=e^{t}", font_size=FS(16)).set_color(WH).move_to(P3(cx, cy + 0.62)))
        gp_ = VGroup(seg((cx - 0.8, cy - 0.35), (cx + 0.8, cy - 0.35), DIM, 1.4),
                     VMobject().set_points_as_corners([P3(cx - 0.8 + 1.6 * u, cy - 0.35 + 0.7 * (2 * u - 1) ** 2) for u in np.linspace(0, 1, 40)]).set_stroke(X, 3.0),
                     MathTex(r"t^2\to 2\to 0", font_size=FS(16)).set_color(WH).move_to(P3(cx, cy + 0.62)))
        self.gp("exponencial real não serve")
        self.play(Create(ga[0]), Create(ga[1]), FadeIn(ga[2]), run_time=0.8)
        self.gp("polinômio também não")
        self.play(FadeOut(ga), Create(gp_[0]), Create(gp_[1]), FadeIn(gp_[2]), run_time=0.8)
        self.remove(ga)
        self.ate_t(self.t_gat("testa o cosseno de ômega t") - 0.5)
        self.play(FadeOut(gp_), run_time=0.4)
        self.remove(gp_)
        self.gb("testa o cosseno de ômega t")
        l2 = L([("x", X), (r"=\cos(", WH), (r"\omega", VEL), ("t)", WH)], LIN[1])
        self.pena(l2)
        self.gb("derivou uma vez")
        l3 = L([("dx/dt", VEL), ("=-", WH), (r"\omega", VEL), (r"\," + SEN + "(", WH), (r"\omega", VEL), ("t)", WH)], LIN[2])
        self.pena(l3)
        self.degrau("B2-1.3", "dx/dt = −ω sen(ωt) (ω da regra da cadeia)")
        self.gb("derivou de novo")
        l4 = L([D2, ("=-", WH), (r"\omega", VEL), (r"\cdot", WH), (r"\omega", VEL), (r"\,\cos(", WH), (r"\omega", VEL), ("t)", WH)], LIN[3])
        self.pena(l4)
        self.degrau("B2-1.4", "d²x/dt² = −ω·ω cos(ωt) (ω escrito antes de virar ω²)")
        self.gb("menos ômega ao quadrado vezes o cosseno")
        l5 = L([("=-", WH), (r"\omega^2", VEL), (r"\,\cos(", WH), (r"\omega", VEL), ("t)=-", WH), (r"\omega^2", VEL), (r"\,x", X), CK], LIN[4])
        self.pena(l5)
        self.degrau("B2-1.5", "= −ω² cos(ωt) = −ω² x ✔")
        self.gp("olha a roda na tela")
        a1 = setas(1)
        self.play(Transform(arcs[0], a1[0]), run_time=0.6)
        a2 = setas(2)
        ct = VGroup(txt("DUAS DERIVADAS", TS(19), TURQ), txt("= MEIA VOLTA", TS(19), TURQ)).arrange(DOWN, buff=0.12).move_to(P3(cx, cy))   # v3 G11: 19 pt, em 2 linhas entre os painéis
        self.play(Transform(arcs[1], a2[1]), FadeIn(ct), run_time=0.6)
        self.gb("o seno também funciona")
        l6 = L([("x", X), ("=" + SEN + "(", WH), (r"\omega", VEL), (r"t):\ ", WH), D2, ("=-", WH), (r"\omega^2", VEL),
                (r"\," + SEN + "(", WH), (r"\omega", VEL), ("t)", WH), CK], LIN[5], s=27)
        self.pena(l6)
        self.wait(1.0)
        self.marca("08_B2-1_roda_derivadas")
        # ── B2-2 · a solução geral (alvo 09) ─────────────────────────────────────────────────────────────
        b = Bancada(piso=1, eq=EQ, eq_lbl=False)
        ox, oy, Lg = -7, -2, 6
        ex = eixos(ox, oy, Lg)
        Av, phi = ValueTracker(0.6), ValueTracker(0.0)
        cv = always_redraw(lambda: curva(ox, oy, Lg, lambda s_: Av.get_value() * math.cos(PI * s_ / 2 + phi.get_value()), X, w=4.6, n=240))
        self.troca("B2-2", [*pains, arcs, ct, l1, l2, l3, l4, l5, l6], "A SOLUÇÃO GERAL", antes=0.5,
                   entra=[FadeIn(b), FadeIn(ex), FadeIn(cv)])
        self.add(b, Av, phi, cv)
        Tv = 4.0
        rel = self.relogio(2 * PI / Tv)

        def upb(m):
            v = Av.get_value() * math.cos(rel.fase() + phi.get_value())
            m.d.set_value(v)
            self.mhs.append((self.lote, self._aid, round(self.tc(), 4), "B2-2", m.xc(), m.eq + v))
        b._osc = upb
        b.add_updater(upb)
        s_pt = lambda: (rel.fase() % (2 * PI)) / (PI / 2)
        pt = always_redraw(lambda: ponto(ox + s_pt(), oy + Av.get_value() * math.cos(PI * s_pt() / 2 + phi.get_value())).set_z_index(3))
        self.sync = []
        pt.add_updater(lambda m: self.sync.append((round(self.tc(), 3), b.d.get_value(), Av.get_value() * math.cos(PI * s_pt() / 2 + phi.get_value()))))
        self.add(pt)
        self.gb("a posição é a amplitude vezes o cosseno")
        m1 = L([("x(t)", X), ("=", WH), ("A", X), (r"\,\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (")", WH)], LIN[0])
        self.pena(m1)
        self.gb("a primeira derivada")
        m2 = L([("dx/dt", VEL), ("=-", WH), ("A", X), (r"\omega", VEL), (r"\," + SEN + "(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (")", WH)], LIN[1])
        self.pena(m2)
        self.gb("a segunda")
        m3 = L([D2, ("=-", WH), ("A", X), (r"\omega^2", VEL), (r"\,\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (")", WH)], LIN[2])
        self.pena(m3)
        self.gb("e isso é menos ômega ao quadrado")
        m4 = L([("=-", WH), (r"\omega^2", VEL), (r"\cdot", WH), ("A", X), (r"\,\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (")=-", WH),
                (r"\omega^2", VEL), (r"\,x", X), CK], LIN[3])
        PH = PI / 6
        self.pena(m4, extra=self.agenda("vale para qualquer amplitude e qualquer phi", Av.animate.set_value(1.0), phi.animate.set_value(PH), rt=2.0))
        cfa, cff, cok = cartao_v2([("x", X), ("=", WH), ("A", X), (r"\,\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (")", WH)])
        self.gp("e olha o cartão do ensino médio ganhando o selo")
        self.play(FadeIn(cfa), FadeIn(cff), run_time=0.5)
        self.pena(cok)
        print(f"[ponte] ✓ B2-2.4 {self.t:.2f}")
        self.gb("a amplitude é o afastamento máximo")
        m5 = L([("A", X), ("@: AMPLITUDE (m)", WH)], LIN[4], s=27)
        chA = chave_v(ox - 0.2, oy, oy + 1, X, None, lado=-1)
        lA = MathTex("A", font_size=FS(22)).set_color(X)
        lA.shift(RIGHT * (ox - 0.45 - lA.get_right()[0]) + UP * (oy + 0.5 - lA.get_center()[1]))
        self.pena(m5, extra=[Create(chA, run_time=0.6), FadeIn(lA, run_time=0.6)])
        self.gb("ômega a raiz da constante")
        m6 = L([(r"\omega", VEL), ("=", WH), SQ_KM, ("@: FREQUÊNCIA ANGULAR (rad/s)", WH)], LIN[5], s=27)
        self.pena(m6)
        self.gb("o phi é a constante de fase")
        m7 = L([(r"\phi", ANG), ("@: CONSTANTE DE FASE (rad)", WH)], LIN[6], s=27)
        self.pena(m7)
        fant = curva_trac(ox, oy, Lg, lambda s_: math.cos(PI * s_ / 2), X, w=2.2, op=0.55)
        tpk = 4 - PH / (PI / 2)
        sph = SetaF((ox + 4, oy + 1.3), (ox + tpk, oy + 1.3), ANG, w=2.8, ponta=0.14, larg=0.12)
        lph = Fm([(r"\phi/\omega", ANG)], size=FS(19), caneta=False)
        lph.shift(RIGHT * (ox + 4.15 - lph.get_left()[0]) + UP * (oy + 1.2 - _base_y(lph)))
        dts = VGroup(DashedLine(P3(ox + tpk, oy), P3(ox + tpk, oy + 1), dash_length=0.04).set_stroke(X, 1.4),
                     DashedLine(P3(ox + 4, oy), P3(ox + 4, oy + 1), dash_length=0.04).set_stroke(X, 1.4, 0.6))
        ltr = linha([("@TRACEJADA:", DIM), (r"\phi", ANG), ("=0", DIM)], size=FS(13), tsize=TS(11), caneta=False)
        ltr.shift(RIGHT * (ox + 6.15 - ltr.get_left()[0]) + UP * (oy - 1.08 - _base_y(ltr)))
        self.gp("só desliza a curva para os lados")
        self.play(phi.animate.set_value(0.0), run_time=1.0)
        self.play(phi.animate.set_value(PH), FadeIn(fant), run_time=1.0)
        self.play(Create(dts), Create(sph), FadeIn(lph), FadeIn(ltr), run_time=0.6)
        self.pausa_antes(rel, 2 * PI, 0.0, self.alvo / FPS - 1.5)
        self.marca("09_B2-2_solucao_geral")
        print(f"[sincronia] B2-2 bloco × ponto: erro máx {max(abs(a_ - c_) for _, a_, c_ in self.sync) * 120:.3f} px em {len(self.sync)} quadros")
        V23 = [2.0 - 0.65 * k for k in range(9)]          # final M2: 9 vagas (a conta do v(0) em 2 linhas), sem invadir o rodapé
        # ── B2-3 · por que duas constantes (alvo 10) ─────────────────────────────────────────────────────
        bs, gs = [], []
        for piso in (1, -2):
            bb = Bancada(piso=piso, eq=-5, rot_k=None, eq_lbl=False, xfim=-3.5, n=8, hpar=1.5)
            gx, gy = -3, piso + 0.5
            gax = VGroup(seg((gx, gy), (gx + 3.25, gy), DIM, 1.7), seg((gx, gy - 0.75), (gx, gy + 0.75), DIM, 1.7))
            bs.append(bb)
            gs.append((gx, gy, gax))
        sai = [b, ex, cv, pt, chA, lA, fant, sph, lph, dts, ltr, m1, m2, m3, m4, m5, m6, m7, cfa, cff, cok]
        self.troca("B2-3", sai, "POR QUE DUAS CONSTANTES", antes=0.5, entra=[FadeIn(bb) for bb in bs] + [FadeIn(g[2]) for g in gs])
        b.remove_updater(upb)
        self.add(*bs)
        sl = selo_topo()
        # v3 C10: os dois minigráficos entram no 1º gatilho de palco, inteiros, com o cursor junto do bloco (parado até a soltura)
        f1 = lambda u: 0.6 * math.cos(PI * u / 1.5)
        f2 = lambda u: 0.6 * math.sin(PI * u / 1.5)
        trs = [curva(gs[k][0], gs[k][1], 3.0, f, X, w=3.6, n=150) for k, f in enumerate((f1, f2))]
        pre = [always_redraw(lambda k=k: ponto(gs[k][0], gs[k][1] + 0.6 * bs[k].d.get_value(), 0.08).set_z_index(3)) for k in range(2)]
        self.gp("o ensino médio não costuma mostrar")
        self.add(*pre)
        self.play(FadeIn(sl), *[Create(t_) for t_ in trs], run_time=0.8)
        print(f"[ponte] selo B2-3 início {self.t:.2f}")
        qs = VGroup(*[MathTex("?", font_size=FS(26)).set_color(WH).move_to(P3(-5, piso + 1.35)) for piso in (1, -2)])
        self.gp("a aceleração sozinha não diz de onde")
        self.play(FadeIn(qs), run_time=0.5)
        sv0 = SetaF((-5, -2 + 1.3), (-4.4, -2 + 1.3), VEL, w=3.2, ponta=0.15, larg=0.13)
        lv0 = Fm([("v_0", VEL)], size=FS(18), caneta=False)
        lv0.shift(RIGHT * (-4.26 - lv0.get_left()[0]) + UP * (-2 + 1.2 - _base_y(lv0)))
        self.gp("vamos ver dois jeitos de começar")
        self.play(FadeOut(qs), bs[0].d.animate.set_value(1.0), Create(sv0), FadeIn(lv0), run_time=1.0)
        self.remove(qs)
        TV = 2.0
        wv = 2 * PI / TV
        sync3 = []

        def solta(k, phi0, f):
            bb = bs[k]
            gx, gy, _ = gs[k]
            r_ = self.relogio(wv)
            A_ = 1.0

            def up(m):
                v = A_ * math.cos(r_.fase() + phi0)
                m.d.set_value(v)
                self.mhs.append((self.lote, self._aid, round(self.tc(), 4), f"B2-3 caso {k + 1}", m.xc(), m.eq + v))
            bb._osc = up
            bb.add_updater(up)
            su = lambda: (r_.fase() % (2 * PI)) / (2 * PI) * 3.0
            tr = trs[k]
            self.remove(pre[k])
            cur = always_redraw(lambda: ponto(gx + su(), gy + f(su()), 0.08).set_z_index(3))
            cur.add_updater(lambda m: sync3.append((k, round(self.tc(), 3), bb.d.get_value() * 0.6, f(su()))))
            self.add(cur)
            return r_, tr, cur
        self.gb("primeiro seguro o bloco na amplitude")
        n1 = L([("@SOLTO DO REPOUSO EM", WH), ("x", X), ("=", WH), ("A", X), ("@:", WH)], V23[0], s=25)
        self.pena(n1)
        r1_, tr1, cu1 = solta(0, 0.0, f1)
        self.gb("a posição em zero é a amplitude")
        n2 = L([("x(0)", X), ("=", WH), ("A", X), (r"\,\cos", WH), (r"\phi", ANG), ("=", WH), ("A", X), (r"\Rightarrow\cos", WH), (r"\phi", ANG),
                (r"=1\Rightarrow", WH), (r"\phi", ANG), ("=0", WH)], V23[1], s=25)
        self.pena(n2)
        self.gb("a velocidade no zero dá zero")
        n3 = L([("v(0)", VEL), ("=-", WH), ("A", X), (r"\omega", VEL), (r"\," + SEN + r"\,0=0", WH), CK, (r"\Rightarrow", WH), ("x", X), ("=", WH), ("A", X),
                (r"\,\cos(", WH), (r"\omega", VEL), ("t)", WH)], V23[2], s=25)
        self.pena(n3)
        self.gb("segundo jeito o bloco está parado no centro")
        n4 = L([("@PETELECO NO CENTRO,", WH), ("v_0", VEL), (">0", WH), ("@:", WH)], V23[3], s=25)
        self.pena(n4)
        self.play(FadeOut(sv0), FadeOut(lv0), run_time=0.3)
        self.remove(sv0, lv0)
        r2_, tr2, cu2 = solta(1, -PI / 2, f2)
        self.gb("posição zero no começo")
        n5 = L([("x(0)", X), ("=", WH), ("A", X), (r"\,\cos", WH), (r"\phi", ANG), (r"=0\Rightarrow", WH), (r"\phi", ANG), (r"=\pm\pi/2", WH)], V23[4], s=25)
        self.pena(n5)
        self.gb("ela tem que ser positiva")
        n6 = L([("v(0)", VEL), ("=-", WH), ("A", X), (r"\omega", VEL), (r"\," + SEN + r"\,", WH), (r"\phi", ANG), ("=", WH), ("v_0", VEL), (r">0", WH)], V23[5], s=25)
        n6b = L([(r"\Rightarrow" + SEN + r"\,", WH), (r"\phi", ANG), (r"<0\Rightarrow", WH), (r"\phi", ANG), (r"=-\pi/2", WH)], V23[6], s=25)
        self.pena2(n6, n6b)                    # final M2: duas linhas no mesmo gatilho
        self.gb("a amplitude vezes ômega é a velocidade")
        n7 = L([("A", X), (r"\omega", VEL), ("=", WH), ("v_0", VEL), (r"\Rightarrow", WH), ("A", X), ("=", WH), ("v_0", VEL), ("/", WH), (r"\omega", VEL)], V23[7], s=25)
        self.pena(n7)
        self.gb("e cosseno com menos pi sobre dois")
        n8 = L([("x", X), ("=(", WH), ("v_0", VEL), ("/", WH), (r"\omega", VEL), (r")\cos(", WH), (r"\omega", VEL), (r"t-\pi/2)=(", WH), ("v_0", VEL), ("/", WH),
                (r"\omega", VEL), (r")\," + SEN + "(", WH), (r"\omega", VEL), ("t)", WH)], V23[8], s=25)
        self.pena(n8)
        # os dois cursores param em t = 0 (como no alvo): mesmo instante de fase nos dois
        self.ate_fase(r1_, math.ceil(r1_.fase() / (2 * PI) + 1e-9) * 2 * PI)
        self.ate_fase(r2_, math.ceil(r2_.fase() / (2 * PI) + 1e-9) * 2 * PI)
        self.marca("10_B2-3_duas_constantes")
        e3 = max(abs(a_ - c_) for _, _, a_, c_ in sync3) * 120
        print(f"[sincronia] B2-3 blocos × cursores dos mini-gráficos (bloco escalado 0,6 u por 1 u): erro máx {e3:.3f} px em {len(sync3)} amostras")
        self.sai_fim()

    def sai_fim(self, rt=0.4):
        """final M3: a cena fica inteira até o último quadro do lote; o lote seguinte entra por corte seco (sem fade cruzado)."""
        self._fecha()
