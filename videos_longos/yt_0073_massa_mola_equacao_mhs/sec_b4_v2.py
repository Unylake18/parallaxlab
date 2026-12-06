"""yt_0073 · PB4 (v2) = B4-1 x, v e a no mesmo gráfico · B4-2 quem vem antes de quem · B4-3 números (alvos v2 13, 14, 15)."""
from k73 import *  # noqa: F401,F403
from k73 import _base_y  # noqa: F401

SEN = r"\mathrm{sen}"
CK = (r"\ \checkmark", TURQ)


def rot_pontas(ox, oy, L_, fs):
    g = VGroup()
    for f, cor, nome in fs:
        r = MathTex(nome, font_size=FS(19)).set_color(cor)
        r.shift(RIGHT * (ox + L_ + 0.12 - r.get_left()[0]) + UP * (oy + f(L_) - r.get_center()[1]))
        g.add(r)
    return g


def lt_(ox, oy, L_):
    r = MathTex("t", font_size=FS(20)).set_color(WH)
    return r.move_to(P3(ox + L_ + 0.25, oy - 0.45))


class PB4(Base):
    ANTES = "MASSA E MOLA"

    def troca(self, aid, sai, titulo=None, antes=0.5, entra=(), up=True):
        self._fecha(antes=antes)
        self.play(*[FadeOut(m) for m in sai], *entra, run_time=0.45)
        for m in sai:
            for x_ in m.get_family():
                x_.clear_updaters()
        self.remove(*sai)
        self.an(aid)
        if titulo:
            self.titulo(titulo, rt=0.3, up=up)

    def corpo(self):
        Tv = 4.0
        w = 2 * PI / Tv
        # ── B4-1 · x, v e a no mesmo gráfico (alvo 13) ───────────────────────────────────────────────────
        b = Bancada(piso=1, eq=EQ, eq_lbl=False)
        ox, oy, Lg = -7, -2, 6.25
        ex = eixos(ox, oy, Lg, roty=None, rot=None)
        ltt = lt_(ox, oy, Lg)
        fx = lambda s: math.cos(PI * s / 2)
        fv = lambda s: -math.sin(PI * s / 2)
        fa = lambda s: -math.cos(PI * s / 2)
        cx_, cv_, ca_ = curva(ox, oy, Lg, fx, X, w=4.6, n=250), curva(ox, oy, Lg, fv, VEL, w=3.6, n=250), curva(ox, oy, Lg, fa, ACC, w=3.6, n=250)
        rp = rot_pontas(ox, oy, Lg, [(fx, X, "x"), (fv, VEL, "v"), (fa, ACC, "a")])
        self.an("B4-1")
        self.titulo("RELAÇÃO ENTRE x, v E a", rt=0.3, up=False)
        self.add(b)
        self.play(FadeIn(b), FadeIn(ex), FadeIn(ltt), run_time=0.5)
        rel = self.relogio(w)
        self.osc_rel(b, 1.0, rel, nome="B4-1")
        s_cur = lambda: (rel.fase() % (2 * PI)) / (PI / 2)
        self.ncur = 1
        cur = always_redraw(lambda: VGroup(seg((ox + s_cur(), oy - 1.25), (ox + s_cur(), oy + 1.25), WH, 2.0).set_z_index(-1),
                                           ponto(ox + s_cur(), oy + fx(s_cur()), 0.075, X),
                                           *([ponto(ox + s_cur(), oy + fv(s_cur()), 0.075, VEL)] if self.ncur >= 2 else []),
                                           *([ponto(ox + s_cur(), oy + fa(s_cur()), 0.075, ACC)] if self.ncur >= 3 else [])))
        self.sync = []
        cur.add_updater(lambda m: self.sync.append((round(self.tc(), 3), b.d.get_value(), fx(s_cur()))))
        vv = Vet(lambda: b.xc(), 2.45, lambda: -math.sin(rel.fase()), VEL, [("v", VEL)], size=FS(20), pares_neg=[("v", VEL)])
        va = Vet(lambda: b.xc(), 2.95, lambda: -math.cos(rel.fase()), ACC, [("a", ACC)], size=FS(20))
        self.add(cur)
        self.gb("a posição é o cosseno")
        l1 = L([("x(t)", X), ("=", WH), ("A", X), (r"\,\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (")", WH)], LIN[0])
        self.pena(l1, extra=[Create(cx_, run_time=1.5), FadeIn(rp[0], run_time=0.5)])
        self.gb("a velocidade é a primeira derivada")
        l2 = L([("v(t)", VEL), ("=-", WH), ("A", X), (r"\omega", VEL), (r"\," + SEN + "(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (")", WH)], LIN[1])
        self.add(vv)
        self.ncur = 2
        self.pena(l2, extra=[Create(cv_, run_time=1.5), FadeIn(rp[1], run_time=0.5)])
        pic = linha([("@PICOS:", DIM), (r"A,\ A\omega,\ A\omega^2", DIM), ("@(ESCALAS NORMALIZADAS)", DIM)], size=FS(13), tsize=TS(11), caneta=False)
        pic.shift(RIGHT * (ox - pic.get_left()[0]) + UP * (-3.5 - pic.get_center()[1]))
        self.gp("derivando mais uma vez fecha o trio")
        self.add(va)
        self.ncur = 3
        self.play(Create(ca_), FadeIn(rp[2]), FadeIn(pic), run_time=1.5)
        self.gb("e a aceleração a segunda")
        l3 = L([("a(t)", ACC), ("=-", WH), ("A", X), (r"\omega^2", VEL), (r"\,\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (")=-", WH),
                (r"\omega^2", VEL), (r"\,x(t)", X)], LIN[2])
        self.pena(l3)
        # pausa (1): na ponta, antes do gatilho
        self.pausa_antes(rel, 2 * PI, 0.0, self.t_gat("o bloco está no afastamento máximo") - 0.3)
        self.gb("o bloco está no afastamento máximo")
        l4 = L([("@NA PONTA", WH), (r"\ (", WH), ("x", X), (r"=\pm", WH), ("A", X), (r"):\ ", WH), ("v", VEL), (r"=0,\ |", WH), ("a", ACC), ("|=", WH), ("A", X), (r"\omega^2", VEL)],
               LIN[3], s=27)
        self.pena(l4)
        self.wait(2.0)
        rel.segue()
        # pausa (2): no centro, indo para a esquerda
        self.pausa_antes(rel, 2 * PI, PI / 2, self.t_gat("a mola está relaxada") - 0.3)
        vv.rp.become(vet_lbl([("v", VEL), (r"_{\max}", VEL)], size=FS(20)))
        vv.rn.become(vet_lbl([("v", VEL), (r"_{\max}", VEL)], size=FS(20)))
        vv.atualiza()
        self.gb("a mola está relaxada")
        l5 = L([("@NO CENTRO", WH), (r"\ (", WH), ("x", X), ("=0", WH), (r"):\ |", WH), ("v", VEL), ("|=", WH), ("A", X), (r"\omega", VEL), (r",\ ", WH), ("a", ACC), ("=0", WH)],
               LIN[4], s=27)
        self.pena(l5)
        self.wait(1.0)
        self.marca("13_B4-1_x_v_a")
        print(f"[sincronia] B4-1 pausa 2: bloco d = {b.d.get_value():+.4f}, cursor t = {s_cur():.4f} (T/4), v = {-math.sin(rel.fase()):+.3f}, a = {-math.cos(rel.fase()):+.4f}")
        lc = linha([("@CENTRO:", DIM), (r"a=0,\ |v|", DIM), ("@MÁXIMA", DIM)], size=FS(14), tsize=TS(12), caneta=False)
        lc.shift(RIGHT * (ox + 1.15 - lc.get_left()[0]) + UP * (oy + 1.5 - lc.get_center()[1]))
        self.gp("parece contraditório né")
        self.play(FadeIn(lc), run_time=0.5)
        self.wait(1.5)
        rel.segue()
        self.pausa_antes(rel, 2 * PI, 0.0, self.t_gat("a mola passou o caminho inteiro acelerando") - 0.1)
        vv.rp.become(vet_lbl([("v", VEL)], size=FS(20)))
        vv.rn.become(vet_lbl([("v", VEL)], size=FS(20)))
        self.gp("a mola passou o caminho inteiro acelerando")
        rel.segue()
        self.ate_fase(rel, rel.fase() - (rel.fase() % (2 * PI)) + PI / 2)
        self.gp("daí em diante ela começa a frear")
        rel.segue()
        # ── B4-2 · quem vem antes de quem (alvo 14) ──────────────────────────────────────────────────────
        ox2, oy2, L2 = -7, 0, 6.25
        ex2 = eixos(ox2, oy2, L2, h=1.5, roty=None, rot=None)
        lt2 = lt_(ox2, oy2, L2)
        gx_ = lambda s: 1.2 * math.cos(PI * s / 2)
        gv_ = lambda s: -1.2 * math.sin(PI * s / 2)
        ga_ = lambda s: -1.2 * math.cos(PI * s / 2)
        g2 = [curva(ox2, oy2, L2, gx_, X, w=4.6, n=250), curva(ox2, oy2, L2, gv_, VEL, w=3.6, n=250), curva(ox2, oy2, L2, ga_, ACC, w=3.6, n=250)]
        rp2 = rot_pontas(ox2, oy2, L2, [(gx_, X, "x"), (gv_, VEL, "v"), (ga_, ACC, "a")])
        sc = ValueTracker(0.0)
        cur2 = always_redraw(lambda: VGroup(seg((ox2 + sc.get_value(), oy2 - 1.5), (ox2 + sc.get_value(), oy2 + 1.5), WH, 2.0).set_z_index(-1),
                                            ponto(ox2 + sc.get_value(), oy2 + gx_(sc.get_value()), 0.075, X),
                                            ponto(ox2 + sc.get_value(), oy2 + gv_(sc.get_value()), 0.075, VEL),
                                            ponto(ox2 + sc.get_value(), oy2 + ga_(sc.get_value()), 0.075, ACC)))
        self.ate_t(self.alvo / FPS - 1.0)
        rel.pausa()
        print(f"[sincronia] B4-1 bloco × cursor: erro máx {max(abs(a_ - c_) for _, a_, c_ in self.sync) * 120:.3f} px em {len(self.sync)} quadros")
        self.troca("B4-2", [b, ex, ltt, cx_, cv_, ca_, rp, cur, vv, va, pic, lc, l1, l2, l3, l4, l5], None, antes=0.5,
                   entra=[*self.titulo_anims("QUEM VEM ANTES DE QUEM"), FadeIn(ex2), FadeIn(lt2), *[FadeIn(c) for c in g2], FadeIn(rp2), FadeIn(sc)])
        self.add(cur2, sc)
        sl = selo_topo()
        self.gp("repara que as três curvas têm o mesmo formato")
        self.play(sc.animate.set_value(3.0), FadeIn(sl), run_time=3.0, rate_func=linear)
        print(f"[ponte] selo B4-2 início {self.t:.2f}")
        self.gp("aqui elas são a mesma curva andando no tempo")
        self.play(sc.animate.set_value(4.0), run_time=1.0, rate_func=linear)
        self.gb("usa a fórmula do cosseno da soma")
        n1 = L([(r"\cos(\theta+\pi/2)=\cos\theta\,\cos(\pi/2)-" + SEN + r"\,\theta\," + SEN + r"(\pi/2)", WH)], LINS[0], s=27)
        self.pena(n1)
        self.gb("o cosseno de pi sobre dois é zero")
        n2 = L([(r"=\cos\theta\cdot 0-" + SEN + r"\,\theta\cdot 1=-" + SEN + r"\,\theta", WH)], LINS[1], s=27)
        self.pena(n2)
        self.degrau("B4-2.2", "= cos θ · 0 − sen θ · 1 = −sen θ (cos(π/2) = 0 e sen(π/2) = 1 substituídos)")
        self.gb("então a velocidade é amplitude vezes ômega")
        n3 = L([("v(t)", VEL), ("=", WH), ("A", X), (r"\omega", VEL), (r"\,\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (r"+\pi/2)", WH)], LINS[2])
        self.pena(n3)
        self.gb("e o menos cosseno é um cosseno com pi a mais")
        n4 = L([(r"-\cos\theta=\cos(\theta+\pi)", WH)], LINS[3])
        self.pena(n4)
        self.gb("a aceleração fica com pi a mais")
        n5 = L([("a(t)", ACC), ("=", WH), ("A", X), (r"\omega^2", VEL), (r"\,\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (r"+\pi)", WH)], LINS[4])
        c1 = chave_h(ox2 + 3, ox2 + 4, oy2 + 1.5, WH, [(r"T/4=\pi/2", WH)], size=FS(19))
        dts1 = VGroup(DashedLine(P3(ox2 + 4, oy2), P3(ox2 + 4, oy2 + 1.2), dash_length=0.05).set_stroke(X, 1.5))
        self.pena(n5, extra=self.agenda("agora olha isso no gráfico", Create(c1[:2]), FadeIn(c1[2]), Create(dts1), rt=0.7))
        self.gb("a velocidade chega ao pico um quarto de período")
        n6, mo = moldura_em(COLX, LINS[5], [("v", VEL), ("@ADIANTADA DE", WH), (r"\pi/2\ \cdot", WH), ("a", ACC), ("@OPOSTA A", WH), ("x", X)], s=26)
        nt1 = linha([("@PICO DE", DIM), ("v", VEL), (r"\to", DIM), ("1", DIM), ("@QUADRADINHO", DIM), (r"\to", DIM), ("@PICO DE", DIM), ("x", X)], size=FS(14), tsize=TS(12), caneta=False)
        nt1.shift(RIGHT * (ox2 - nt1.get_left()[0]) + UP * (-2.6 - nt1.get_center()[1]))
        nt2 = linha([("x", X), ("@E", DIM), ("a", ACC), ("@SEMPRE OPOSTOS", DIM)], size=FS(14), tsize=TS(12), caneta=False)
        nt2.shift(RIGHT * (ox2 - nt2.get_left()[0]) + UP * (-3.0 - nt2.get_center()[1]))
        self.pena(n6, extra=[Create(mo, run_time=1.0), FadeIn(nt1, run_time=0.8)])
        c2 = chave_h(ox2 + 4, ox2 + 6, oy2 - 1.5, WH, [(r"T/2=\pi", WH)], cima=False, size=FS(19))
        dts2 = VGroup(DashedLine(P3(ox2 + 4, oy2), P3(ox2 + 4, oy2 - 1.2), dash_length=0.05).set_stroke(X, 1.5),
                      DashedLine(P3(ox2 + 6, oy2), P3(ox2 + 6, oy2 - 1.2), dash_length=0.05).set_stroke(ACC, 1.5))
        self.gp("e a aceleração está sempre do lado oposto da posição")
        self.play(sc.animate.set_value(6.0), run_time=2.0, rate_func=linear)
        self.play(Create(c2[:2]), FadeIn(c2[2]), Create(dts2), FadeIn(nt2), run_time=0.7)
        print("[grade] B4-2 chaves: T/4 de t = 3 a 4 (1 quadradinho, pico de v → pico de x); T/2 de t = 4 a 6 (2 quadradinhos, pico de x → pico de a)")
        self.wait(1.0)
        self.marca("14_B4-2_defasagens")
        # ── B4-3 · números (alvo 15) ─────────────────────────────────────────────────────────────────────
        b3 = Bancada(piso=0, eq=EQ, d=1.0, eq_lbl=False, rot_k=None)
        lk = Fm([("k", KM), (r"=200\,\mathrm{N/m}", WH)], size=FS(22), caneta=False)
        lk.move_to(P3((PAREDE + EQ + 0.5) / 2, 0.88))
        lm = Fm([("m", MAS), (r"=0{,}50\ \mathrm{kg}", WH)], size=FS(18), caneta=False)
        lm.shift(RIGHT * (-2.35 - lm.get_left()[0]) + UP * (0.38 - _base_y(lm)))
        vA = SetaF((EQ, 1.45), (EQ + 1, 1.45), X, w=3.6)
        lA = linha([("A", X), ("@0,020 m (AMPLIADO)", X)], size=FS(18), tsize=TS(14), caneta=False)
        lA.shift(RIGHT * (EQ + 1.14 - lA.get_left()[0]) + UP * (1.35 - _base_y(lA)))
        sai = [ex2, lt2, *g2, rp2, cur2, sc, sl, c1, c2, dts1, dts2, nt1, nt2, n1, n2, n3, n4, n5, n6, mo]
        self.troca("B4-3", sai, "QUASE UMA GRAVIDADE", antes=0.5, entra=[FadeIn(b3), FadeIn(lk), FadeIn(lm)])
        self.add(b3)
        self.gb("e puxa só dois centímetros")
        q1 = L([("A", X), (r"=0{,}020\ \mathrm{m},\quad ", WH), (r"\omega", VEL), (r"=20\ \mathrm{rad/s}", WH)], LIN[0])
        self.pena(q1, extra=[Create(vA, run_time=0.6), FadeIn(lA, run_time=0.6)])
        self.gb("a velocidade máxima é amplitude vezes ômega")
        q2 = L([(r"v_{\max}", VEL), ("=", WH), ("A", X), (r"\omega", VEL), (r"=0{,}020\cdot 20=0{,}40\ \mathrm{m/s}", WH)], LIN[1])
        self.pena(q2)
        self.gb("a aceleração máxima amplitude vezes ômega ao quadrado")
        q3a = L([(r"a_{\max}", ACC), ("=", WH), ("A", X), (r"\omega^2", VEL), (r"=0{,}020\cdot 20^2", WH)], LIN[2])
        q3b = L([(r"=0{,}020\cdot 400=8{,}0\ \mathrm{m/s^2}", WH)], LIN[3])
        LA, LG = 1.3, 1.3 * 9.8 / 8.0
        traco = seg((EQ + 1, 1.9), (EQ + 1, 2.7), WH, 1.6)
        sa = SetaF((EQ + 1, 2.55), (EQ + 1 - LA, 2.55), ACC, w=3.6)
        la = Fm([(r"a_{\max}=8{,}0\ \mathrm{m/s^2}", ACC)], size=FS(18), caneta=False)
        la.shift(RIGHT * (EQ + 1 - LA - 0.14 - la.get_right()[0]) + UP * (2.45 - _base_y(la)))
        a_ = caneta(q3a)
        b_ = caneta(q3b, atraso=a_.tot + 0.6)
        self.play(a_, b_, Create(traco, run_time=0.5), Create(sa, run_time=0.8), FadeIn(la, run_time=0.8), run_time=b_.tot)
        self._reg_pena(q3a)
        self._reg_pena(q3b)
        self.degrau("B4-3.3", "a_max = Aω² = 0,020·20² = 0,020·400 = 8,0 m/s² (2 linhas, 1 gatilho)")
        self.gb("é quase uma gravidade inteira")
        q4 = L([(r"8{,}0/9{,}8\approx 0{,}82\,", WH), ("g", ACC)], LIN[4])
        sg = SetaF((EQ + 1, 2.05), (EQ + 1 - LG, 2.05), ACC, w=2.6)
        lg = Fm([(r"g=9{,}8\ \mathrm{m/s^2}", ACC)], size=FS(18), caneta=False)
        lg.shift(RIGHT * (EQ + 1 - LG - 0.14 - lg.get_right()[0]) + UP * (1.95 - _base_y(lg)))
        self.pena(q4, extra=[Create(sg, run_time=0.8), FadeIn(lg, run_time=0.8)])
        print(f"[sincronia] B4-3 setas: a_max {LA} u / g {LG:.3f} u = {LA / LG:.3f} = 8,0/9,8 = {8.0 / 9.8:.3f}")
        self.gb("a força máxima da mola é a constante")
        q5 = L([(r"F_{\max}", FC), ("=", WH), ("k", KM), ("A", X), (r"=200\cdot 0{,}020=4{,}0\ \mathrm{N}", WH)], LIN[5])
        self.pena(q5)
        self.gb("e massa vezes aceleração máxima")
        q6 = L([("=", WH), ("m", MAS), (r"\,a_{\max}", ACC), (r"=0{,}50\cdot 8{,}0=4{,}0\ \mathrm{N}", WH), CK], LIN[6])
        self.pena(q6)
        self.wait(1.0)
        self.marca("15_B4-3_numeros")
        self.sai_fim()

    def sai_fim(self, rt=0.4):
        self._fecha(antes=rt)
        self.limpa(rt=rt)
