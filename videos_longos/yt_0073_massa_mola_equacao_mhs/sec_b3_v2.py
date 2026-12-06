"""yt_0073 · PB3 (v2) = B3-1 período e frequência · B3-2 cadê a amplitude (isocronismo) · B3-3 massa e mola (alvos v2 11, 12, 11b)."""
from k73 import *  # noqa: F401,F403
from k73 import _base_y  # noqa: F401

CK = (r"\ \checkmark", TURQ)
SQ_KM = (r"\sqrt{k/m}", [WH, WH, KM, WH, MAS])
SQ_MK = (r"\sqrt{m/k}", [WH, WH, MAS, WH, KM])


class PB3(Base):
    ANTES = "POR QUE DUAS CONSTANTES"

    def troca(self, aid, sai, titulo=None, antes=0.5, entra=()):
        self._fecha(antes=antes)
        self.play(*[FadeOut(m) for m in sai], *entra, run_time=0.45)
        for m in sai:
            for x_ in m.get_family():
                x_.clear_updaters()
        self.remove(*sai)
        self.an(aid)
        if titulo:
            self.titulo(titulo, rt=0.3)

    def corpo(self):
        # ── B3-1 · período e frequência (alvo 11) ────────────────────────────────────────────────────────
        b = Bancada(piso=1, eq=EQ, d=1.0, eq_lbl=False)
        ox, oy, Lg = -7, -2, 6
        ex = eixos(ox, oy, Lg)
        cv = curva(ox, oy, Lg, lambda s: math.cos(PI * s / 2), X, w=4.6, n=240)
        pk = VGroup(ponto(ox, oy + 1), ponto(ox + 4, oy + 1)).set_z_index(4)
        self.an("B3-1")
        self.titulo("PERÍODO E FREQUÊNCIA", rt=0.3)
        self.add(b)
        self.play(FadeIn(b), FadeIn(ex), FadeIn(cv), FadeIn(pk), run_time=0.5)
        Tv = 4.0
        rel = self.relogio(2 * PI / Tv)
        self.osc_rel(b, 1.0, rel, nome="B3-1")
        s_pt = lambda: (rel.fase() % (2 * PI)) / (PI / 2)
        pt = always_redraw(lambda: ponto(ox + s_pt(), oy + math.cos(PI * s_pt() / 2), 0.075, X).set_z_index(3))
        self.sync = []
        pt.add_updater(lambda m: self.sync.append((round(self.tc(), 3), b.d.get_value(), math.cos(PI * s_pt() / 2))))
        self.add(pt)
        self.gb("o cosseno se repete toda vez")
        l1 = L([("@O", WH), (r"\cos", WH), ("@SE REPETE A CADA", WH), (r"2\pi", WH)], LIN[0])
        self.pena(l1)
        self.gb("o argumento tem que ter andado")
        l2 = L([(r"\omega", VEL), ("(t+", WH), ("T", VEL), (")+", WH), (r"\phi", ANG), ("=", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (r"+2\pi", WH)], LIN[1])
        self.pena(l2)
        self.degrau("B3-1.2", "ω(t + T) + φ = ωt + φ + 2π")
        chT = chave_h(ox, ox + 4, oy + 1.3, VEL)
        lbT = linha([("T", VEL), ("@= 4 QUADRADINHOS", DIM)], size=FS(20), tsize=TS(15), caneta=False)
        lbT.move_to(P3(ox + 2, 0)).shift(UP * (oy + 1.6 - _base_y(lbT)))
        self.gp("o phi cancela dos dois lados")
        self.play(Create(chT), FadeIn(lbT), run_time=0.7)
        print(f"[grade] B3-1 chave T: de x = {ox:.2f} a {ox + 4:.2f} u = 4 quadradinhos (1 u = T/4)")
        self.gb("ômega vezes o período igual a dois pi")
        l3 = L([(r"\omega", VEL), ("T", VEL), (r"=2\pi\Rightarrow", WH), ("T", VEL), (r"=2\pi/", WH), (r"\omega", VEL)], LIN[2])
        self.pena(l3)
        self.degrau("B3-1.3", "ωT = 2π ⇒ T = 2π/ω")
        self.gb("o período é dois pi vezes a raiz")
        Q = L([("T", VEL), (r"=2\pi/", WH), SQ_KM], LIN[3])
        R = L([("T", VEL), (r"=2\pi", WH), SQ_MK], LIN[3])
        self.gm("B3-1.3→ω vira √(k/m)", l3, Q, [([6], [0]), ([7], [1]), ([8], [2]), ([9], [3]), ([10], [4]), ([11], [5, 6, 7, 8, 9])], rt=1.0, copia=True)
        self.gm("B3-1.4 1/√(k/m) → √(m/k)", Q, R, [([0], [0]), ([1], [1]), ([2], [2]), ([3], [3]), ([4], []), ([5], [4]), ([6], [5]), ([7], [8]), ([8], [7]), ([9], [6])],
                rt=1.4)
        self.degrau("B3-1.4", "T = 2π/√(k/m) → T = 2π √(m/k) (glyph map)")
        cfa, cff, cok = cartao_v2([("T", VEL), (r"=2\pi", WH), SQ_MK])
        self.gp("e aí está ela")
        self.play(FadeIn(cfa), FadeIn(cff), run_time=0.5)
        self.pena(cok)
        print(f"[ponte] ✓ B3-1.4 {self.t:.2f}")
        self.gb("a frequência é o inverso")
        l5 = L([("f", VEL), ("=1/", WH), ("T", VEL), ("=", WH), (r"\omega", VEL), (r"/2\pi\qquad[", WH), ("f", VEL), (r"]=1/\mathrm{s}=\mathrm{Hz}", WH)], LIN[4])
        self.pena(l5)
        self.gb("ele é dois pi vezes a frequência")
        l6 = L([(r"\omega", VEL), (r"=2\pi", WH), ("f", VEL)], LIN[5])
        self.pena(l6)
        self.pausa_antes(rel, 2 * PI, 0.0, self.alvo / FPS - 1.2)
        self.marca("11_B3-1_periodo")
        print(f"[sincronia] B3-1 bloco × ponto: erro máx {max(abs(a_ - c_) for _, a_, c_ in self.sync) * 120:.3f} px em {len(self.sync)} quadros")
        # ── B3-2 · cadê a amplitude? (alvo 12) ───────────────────────────────────────────────────────────
        par = Rectangle(width=0.16, height=5, stroke_width=0).set_fill(STEEL, 1).move_to(P3(-7.08, 0.5))
        teq = tracejado((-6, -2.25), (-6, 3.1)).set_z_index(-2)
        trio = []
        for piso, A, cor in [(2, 0.5, X1), (0, 1.0, X), (-2, 1.5, X2)]:
            bb = Bancada(piso=piso, eq=-6, d=A, rot_k=None, eq_lbl=False, xfim=-3.5, n=7, eq_linha=False, hpar=0.01)
            bb.par.set_opacity(0)
            ch = chave_h(-6, -6 + A, piso - 0.2, cor, cima=False)
            trio.append((bb, A, cor, ch))
        ox2, oy2, L2 = -3, 0, 3.0
        ex2 = eixos(ox2, oy2, L2, h=1.6, roty=None, rot=None)
        lt2 = MathTex("t", font_size=FS(20)).set_color(WH).move_to(P3(ox2 + L2 + 0.1, oy2 - 0.45))
        cvs = [curva(ox2, oy2, L2, lambda s, A=A: A * math.cos(PI * s / 2), cor, w=3.9, n=200) for _, A, cor, _ in trio]
        lz = VGroup(txt("MESMOS ZEROS,", TS(12), DIM, bold=False).move_to(P3(-0.9, 0.62)), txt("A CADA 2 QUADRADINHOS", TS(12), DIM, bold=False).move_to(P3(-0.9, 0.3)))
        palco2 = [par, teq, *[x for bb, _, _, ch in trio for x in (bb, ch)], ex2, lt2, *cvs, lz]
        self.troca("B3-2", [b, ex, cv, pk, pt, chT, lbT, l1, l2, l3, l5, l6, cfa, cff, cok], "O PUXÃO NÃO IMPORTA", antes=0.5,
                   entra=[FadeIn(m) for m in palco2])
        b.remove_updater(b._osc)
        self.add(*palco2)
        sl = selo_topo()
        self.gb("olha a fórmula do período")
        m1 = L([("T", VEL), (r"=2\pi", WH), SQ_MK, ("@: CADÊ O", WH), ("A", X), ("?", WH)], LINS[0])
        self.escreve(m1, voos=[(R[0], list(range(0, 9)))], nota="T = 2π√(m/k) da B3-1.4", extra=[FadeIn(sl, run_time=0.5)])
        self.play(FadeOut(R), run_time=0.3)
        self.remove(R)
        self.gb("puxa o dobro")
        m2 = L([("@PUXÃO", WH), (r"\times 2\Rightarrow", WH), ("F", FC), (r"\times 2\Rightarrow", WH), ("a", ACC), (r"\times 2", WH)], LINS[1])
        self.pena(m2)
        self.gb("ele tem o dobro do caminho")
        m3 = L([("@CAMINHO", WH), (r"\times 2", WH), ("@COM ACELERAÇÃO", WH), (r"\times 2\Rightarrow", WH), ("@MESMO TEMPO", WH)], LINS[2], s=26)
        self.pena(m3)
        # palco #34: os três soltos juntos; três cursores; os zeros comuns aparecem quando os cursores passam
        Tv = 4.0
        rel2 = None
        zs = [ponto(ox2 + 1, oy2).set_z_index(5), ponto(ox2 + 3, oy2).set_z_index(5)]
        self.gp("chegam juntos")
        rel2 = self.relogio(2 * PI / Tv)
        for bb, A, _, _ in trio:
            self.osc_rel(bb, A, rel2, nome=f"B3-2 A={A}")
        s2 = lambda: (rel2.fase() % (2 * PI)) / (PI / 2)
        self.sync2 = []
        curs = []
        for (bb, A, cor, _) in trio:
            c_ = always_redraw(lambda A=A, cor=cor: ponto(ox2 + min(s2(), L2), oy2 + A * math.cos(PI * min(s2(), L2) / 2), 0.075, cor)
                               .set_opacity(1 if s2() <= L2 else 0).set_z_index(4))
            c_.add_updater(lambda m, bb=bb, A=A: self.sync2.append((round(self.tc(), 3), bb.d.get_value(), A * math.cos(PI * s2() / 2))))
            curs.append(c_)
        self.add(*curs)
        vistos = [False, False]

        def zeros(m):
            for i_, tz in enumerate((1, 3)):
                if not vistos[i_] and tz <= s2() <= tz + 0.3:
                    vistos[i_] = True
                    self.add(zs[i_])
                    print(f"[palco] B3-2 zero t = {tz} aparece em {self.tc():.2f}")
        self.clk.add_updater(zeros)
        self.gb("se a posição resolve a equação")
        m4 = L([("d^2(2", WH), ("x", X), (")/dt^2=2(-", WH), (r"\omega^2", VEL), (r"\,x", X), (")=-", WH), (r"\omega^2", VEL), ("(2", WH), ("x", X), (")", WH), CK], LINS[3])
        self.pena(m4)
        print(f"[ponte] selo B3-2.4 {self.t:.2f} (selo no topo da coluna desde B3-2.1, G5)")
        self.degrau("B3-2.4", "d²(2x)/dt² = 2(−ω²x) = −ω²(2x) ✔")
        self.gb("isso tem nome isocronismo")
        m5, mo = moldura_em(COLX, LINS[4], [("@ISOCRONISMO:", MOLD), ("T", VEL), ("@NÃO DEPENDE DE", WH), ("A", X)], s=28)
        self.pena(m5, extra=[Create(mo, run_time=1.0)])
        self.pausa_antes(rel2, 2 * PI, 0.0, self.t_gat("bloco de um quilo mola de dez newtons"))
        self.gb("bloco de um quilo mola de dez newtons")
        m6a = L([("m", MAS), (r"=1{,}0\ \mathrm{kg},\quad ", WH), ("k", KM), (r"=10\ \mathrm{N/m}:", WH)], LINS[5] - 0.25, s=26)
        m6b = L([("T", VEL), (r"=2\pi\sqrt{1{,}0/10}=2\pi\sqrt{0{,}10}\approx 2\pi\cdot 0{,}316\approx 1{,}99\ \mathrm{s}", WH)], LINS[6] - 0.25, s=26)
        a_ = caneta(m6a, ritmo=0.7)
        b_ = caneta(m6b, atraso=a_.tot + 0.6, ritmo=0.7)
        self.play(a_, b_, run_time=b_.tot)
        self._reg_pena(m6a)
        self._reg_pena(m6b)
        self.degrau("B3-2.6", "m = 1,0 kg, k = 10 N/m: T = 2π√(1,0/10) = 2π√0,10 ≈ 2π·0,316 ≈ 1,99 s (2 linhas, 1 gatilho)")
        self.clk.remove_updater(zeros)
        self.marca("12_B3-2_isocronismo")
        print(f"[sincronia] B3-2 três blocos × três cursores: erro máx {max(abs(a_ - c_) for _, a_, c_ in self.sync2) * 120:.3f} px em {len(self.sync2)} amostras")
        # ── B3-3 · massa e mola (alvo 11b) ───────────────────────────────────────────────────────────────
        bA = Bancada(piso=1, eq=EQ, d=1.0, eq_lbl=False)
        bB = Bancada(piso=-2, eq=EQ, d=1.0, s=1.5, rot_m="4m", borda=5.0, eq_lbl=False, hpar=2)
        lA = txt("IDA E VOLTA EM T", TS(12), DIM, bold=False)
        lA.shift(RIGHT * (-0.5 - lA.get_left()[0]) + UP * (1.5 - lA.get_center()[1]))
        lB = txt("IDA E VOLTA EM 2T", TS(12), DIM, bold=False)
        lB.shift(RIGHT * (-0.5 - lB.get_left()[0]) + UP * (-1.25 - lB.get_center()[1]))
        sai = [par, teq, *[x for bb, _, _, ch in trio for x in (bb, ch)], ex2, lt2, *cvs, lz, *zs, *curs, sl, m1, m2, m3, m4, m5, mo, m6a, m6b]
        self.troca("B3-3", sai, "MASSA E MOLA", antes=0.5, entra=[FadeIn(bA), FadeIn(bB), FadeIn(lA), FadeIn(lB)])
        self.add(bA, bB)
        self.gb("aquela mola de duzentos newtons")
        n1 = L([("k", KM), (r"=200\ \mathrm{N/m},\quad ", WH), ("m", MAS), (r"=0{,}50\ \mathrm{kg}", WH)], LIN[0])
        self.pena(n1)
        self.gb("duzentos dividido por meio")
        n2 = L([(r"\omega", VEL), (r"=\sqrt{200/0{,}50}=\sqrt{400}=20\ \mathrm{rad/s}", WH)], LIN[1])
        self.pena(n2)
        self.degrau("B3-3.2", "ω = √(200/0,50) = √400 = 20 rad/s")
        self.gb("dividindo por dois pi")
        n3 = L([("f", VEL), (r"=20/2\pi\approx 20/6{,}28\approx 3{,}18\ \mathrm{Hz}", WH)], LIN[2])
        self.pena(n3)
        self.degrau("B3-3.3", "f = 20/2π ≈ 20/6,28 ≈ 3,18 Hz")
        self.gb("e o período é o inverso")
        n4 = L([("T", VEL), ("=1/", WH), ("f", VEL), (r"\approx 0{,}314\ \mathrm{s}", WH)], LIN[3])
        self.pena(n4)
        self.gb("quadruplica a massa e o período só dobra")
        n5 = L([("m", MAS), (r"\times 4\Rightarrow", WH), ("T", VEL), (r"\times 2;\quad ", WH), ("k", KM), (r"\times 4\Rightarrow", WH), ("T", VEL), (r"\div 2", WH)], LIN[4])
        self.pena(n5)
        self.marca("11b_B3-3_massa_mola")
        Tm = 1.6
        self.gp("massa deixa lento")
        rA, rB = self.relogio(2 * PI / Tm), self.relogio(2 * PI / (2 * Tm))
        self.osc_rel(bA, 1.0, rA, nome="B3-3 m")
        self.osc_rel(bB, 1.0, rB, nome="B3-3 4m")
        t_sw = self.t_gat("mola dura deixa rápido")
        self.pausa_antes(rB, 2 * PI, 0.0, t_sw)
        rA.pausa()
        print(f"[mhs] B3-3 4m: {rB.fase() / (2 * PI):.3f} ciclo enquanto m faz {rA.fase() / (2 * PI):.3f} (razão 1 : 2 exata, T_m = {Tm} s)")
        bC = Bancada(piso=-2, eq=EQ, d=1.0, rot_k="4k", eq_lbl=False, molaw=5.8, hpar=2)
        lC = txt("IDA E VOLTA EM T/2", TS(12), DIM, bold=False)
        lC.shift(RIGHT * (-0.5 - lC.get_left()[0]) + UP * (-1.25 - lC.get_center()[1]))
        self.gp("mola dura deixa rápido")
        self.play(FadeOut(bB), FadeIn(bC), FadeOut(lB), FadeIn(lC), run_time=0.6)
        bB.clear_updaters()
        self.remove(bB)
        self.add(bC)
        rA2, rC = self.relogio(2 * PI / Tm), self.relogio(2 * PI / (Tm / 2))
        self.osc_rel(bA, 1.0, rA2, nome="B3-3 m")
        self.osc_rel(bC, 1.0, rC, nome="B3-3 4k")
        self.wait(2 * Tm)
        print(f"[mhs] B3-3 4k: {rC.fase() / (2 * PI):.3f} ciclos enquanto m faz {rA2.fase() / (2 * PI):.3f} (razão 2 : 1 exata)")
        self.sai_fim()

    def sai_fim(self, rt=0.4):
        self._fecha(antes=rt)
        self.limpa(rt=rt)
