"""yt_0073 · PB5 (v2) = B5-1 e se a mola estiver pendurada? · B5-2 a suspensão do carro (alvos v2 16, 17)."""
from k73 import *  # noqa: F401,F403
from k73 import _base_y  # noqa: F401

DL_ = r"\Delta L"
SQ_KM = (r"\sqrt{k/m}", [WH, WH, KM, WH, MAS])
DX, DY, ROAD = -0.45, -0.6, -1
W1, W2, RW, YW = -5.55 + DX, -2.25 + DX, 0.5, 0.1 + DY


def chaikin(pts, it=1):
    P = np.asarray(pts, float)
    for _ in range(it):
        Q = []
        for a, b in zip(P, np.roll(P, -1, 0)):
            Q += [0.75 * a + 0.25 * b, 0.25 * a + 0.75 * b]
        P = np.asarray(Q)
    return P


def arco(cx_, r_=0.66, yb=0.42 + DY):
    t0 = np.arcsin((yb - YW) / r_)
    th = np.linspace(t0, np.pi - t0, 14)
    return [(cx_ + r_ * np.cos(a_), YW + r_ * np.sin(a_)) for a_ in th]


def carro_pts(dy=0.0):
    topo = [(-6.95, .45), (-7.0, 1.05), (-6.8, 1.3), (-5.9, 1.36), (-5.25, 1.42), (-4.7, 1.98), (-4.4, 2.06), (-3.05, 2.06), (-2.75, 1.98), (-2.1, 1.45),
            (-1.15, 1.3), (-.82, 1.12), (-.78, .62), (-.92, .42)]
    topo = [(x_ + DX, y_ + DY) for x_, y_ in topo]
    base = arco(W2) + arco(W1)
    pts = topo + [(-1.6 + DX, .42 + DY)] + base[:14] + [(-4.85 + DX, .42 + DY)] + base[14:] + [(-6.3 + DX, .42 + DY)]
    return [(x_, y_ + dy) for x_, y_ in pts]


def poli(pts, **kw):
    return Polygon(*[P3(x, y) for x, y in pts], **kw)


def dd(x, y):
    return P3(x + DX, y + DY)


class PB5(Base):
    ANTES = "QUASE UMA GRAVIDADE"

    def corpo(self):
        # ── B5-1 · e se a mola estiver pendurada? (alvo 16) ──────────────────────────────────────────────
        XS = (-6, -4, -2)
        TOPO_M, LR, DLv, YV = 3, 2, 1, 0.5
        yr, ye = TOPO_M - LR, TOPO_M - LR - DLv
        teto = Rectangle(width=6, height=0.16, stroke_width=0).set_fill(STEEL, 1).move_to(P3(-4, 3.08))
        m0 = mola(TOPO_M, yr, XS[0], n=8, amp=0.14, vertical=True)
        nomes = VGroup(*[txt(n_, TS(19), DIM, bold=False).move_to(P3(xc, -2.1)) for xc, n_ in zip(XS, ("RELAXADA", "EQUILÍBRIO", "OSCILANDO"))])
        trel = DashedLine(P3(-6.5, yr), P3(-3.5, yr), dash_length=0.06).set_stroke(GEO, 1.7).set_z_index(-2)
        self.an("B5-1")
        self.play(*self.titulo_anims("E SE A MOLA ESTIVER PENDURADA?"), FadeIn(teto), Create(m0), Create(trel), FadeIn(nomes[0]), run_time=0.7)

        def bloco(xc, ytop):
            r = RoundedRectangle(corner_radius=0.06, width=1, height=1).set_stroke(MAS, 3.3).set_fill(BLOCO, 1).move_to(P3(xc, ytop - 0.5))
            lb = MathTex("m", font_size=FS(24)).set_color(MAS).move_to(P3(xc, ytop - 0.5))
            return VGroup(r, lb)
        m1 = mola(TOPO_M, ye, XS[1], n=8, amp=0.14, vertical=True)
        b1 = bloco(XS[1], ye)
        chDL = chave_v(-3.3, ye, yr, GEO, None, lado=1)
        lDL = MathTex(DL_, font_size=FS(20)).set_color(GEO)
        lDL.shift(RIGHT * (-3.05 - lDL.get_left()[0]) + UP * ((ye + yr) / 2 - lDL.get_center()[1]))
        sk = SetaF((-4.3, ye), (-4.3, ye + 0.85), FC, w=3.6, ponta=0.18, larg=0.15)
        lk = Fm([("k", KM), (DL_, GEO)], size=FS(18), caneta=False)
        lk.shift(RIGHT * (-4.45 - lk.get_right()[0]) + UP * (ye + 0.32 - _base_y(lk)))
        sg = SetaF((-4.3, ye - 1), (-4.3, ye - 1.7), FC, w=3.6, ponta=0.18, larg=0.15)
        lg = Fm([("m", MAS), ("g", ACC)], size=FS(18), caneta=False)
        lg.shift(RIGHT * (-4.55 - lg.get_right()[0]) + UP * (ye - 1.55 - _base_y(lg)))
        self.gb("pendura o bloco")
        n1 = L([("@EQUILÍBRIO:", WH), ("k", KM), (DL_, GEO), ("=", WH), ("m", MAS), ("g", ACC), (r"\Rightarrow", WH), (DL_, GEO), ("=", WH), ("m", MAS), ("g", ACC),
                ("/", WH), ("k", KM)], LIN[0], s=27)
        self.play(Create(m1), FadeIn(nomes[1]), run_time=0.6)            # C18: a mola nasce antes do bloco
        self.play(FadeIn(b1), run_time=0.4)
        self.pena(n1, extra=[Create(chDL, run_time=0.6), FadeIn(lDL, run_time=0.6), Create(sk, run_time=0.6), FadeIn(lk, run_time=0.6),
                             Create(sg, run_time=0.6), FadeIn(lg, run_time=0.6)])
        print("[sincronia] B5-1 kΔL e mg: setas de 0,85 u e 0,7 u (do alvo v2)")
        teq = DashedLine(P3(-4.5, ye), P3(-1.4, ye), dash_length=0.06).set_stroke(WH, 1.7, 0.8).set_z_index(-2)
        yv = ValueTracker(YV)
        osc = {"rel": None}
        # v3 C3: mola e bloco leem o MESMO y, calculado do relógio no próprio quadro (ponta da mola = topo do bloco)
        yval = lambda: YV * math.cos(osc["rel"].fase()) if osc["rel"] is not None else YV
        m2 = always_redraw(lambda: mola(TOPO_M, ye - yval(), XS[2], n=8, amp=0.14, vertical=True))
        b2 = always_redraw(lambda: bloco(XS[2], ye - yval()))
        chy = chave_v(-1.25, ye - YV, ye, X, None, lado=1)
        ly = MathTex("y", font_size=FS(20)).set_color(X)
        ly.shift(RIGHT * (-1.0 - ly.get_left()[0]) + UP * (ye - YV / 2 - ly.get_center()[1]))
        self.gb("medir a posição a partir desse novo equilíbrio")
        n2 = L([("y", X), ("@PARA BAIXO, A PARTIR DO EQUILÍBRIO", WH)], LIN[1], s=27)
        self.add(m2)
        self.pena(n2, extra=[Create(teq, run_time=0.6), FadeIn(nomes[2], run_time=0.6), FadeIn(m2, run_time=0.6)])
        self.add(b2)
        self.play(FadeIn(b2), Create(chy), FadeIn(ly), run_time=0.6)
        self.gb("força resultante o peso para baixo")
        o3 = L([(r"\Sigma F", FC), ("=", WH), ("m", MAS), ("g", ACC), ("-", WH), ("k", KM), ("(", WH), (DL_, GEO), ("+", WH), ("y", X), (")", WH)], LIN[2])
        self.pena(o3)
        self.gb("distribui a constante da mola")
        o4 = L([("=", WH), ("m", MAS), ("g", ACC), ("-", WH), ("k", KM), (DL_, GEO), ("-", WH), ("k", KM), ("y", X)], LIN[3])
        self.pena(o4)
        self.degrau("B5-1.4", "= mg − kΔL − ky")
        self.gb("o peso e a força da mola no equilíbrio se cancelam")
        o5 = L([("=-", WH), ("k", KM), ("y", X), (r"\qquad(", WH), ("m", MAS), ("g", ACC), ("-", WH), ("k", KM), (DL_, GEO), ("=0)", WH)], LIN[4])
        self.gm("B5-1.4→1.5 mg e −kΔL se anulam", o4, o5,
                [([0], [0]), ([7], [1]), ([8], [2]), ([9], [3]), ([1], [5]), ([2], [6]), ([3], [7]), ([4], [8]), ([5], [9]), ([6], [10])], rt=1.4, copia=True)
        self.degrau("B5-1.5", "= −ky (mg − kΔL = 0), glyph map")
        self.gb("mesma equação mesmo ômega")
        # v3 C2: a moldura fica só com MESMO ω = √(k/m); a frase vira texto simples na vaga LIN[7]
        o6, mo = moldura_em(COLX, LIN[5], [("@MESMO", WH), (r"\omega", VEL), ("=", WH), SQ_KM], s=25)
        o7 = L([("@A GRAVIDADE SÓ MUDA O CENTRO", WH)], LIN[7], s=27)
        self.pena(o6, o7, extra=[Create(mo, run_time=1.0)])
        self.wait(0.6)
        self.marca("16_B5-1_mola_vertical")
        self.gp("desce o centro do vaivém")
        Tv = 2.0
        rel = self.relogio(2 * PI / Tv)
        osc["rel"] = rel
        self.folga = 0.0

        def folga(m):          # Q-PAREDE (v3 C3): ponta da mola × topo do bloco, em px a 1080p
            self.folga = max(self.folga, abs(m2.points[-1][1] - b2[0].get_top()[1]) * 120)
        self.clk.add_updater(folga)
        self.play(FadeOut(chy), FadeOut(ly), run_time=0.3)
        yv.add_updater(lambda m: m.set_value(YV * math.cos(rel.fase())))
        yv.add_updater(lambda m: self.mhs.append((self.lote, self._aid, round(self.tc(), 4), "B5-1 vertical (em torno de y = 0)", m.get_value(), YV * math.cos(rel.fase()))))
        self.add(yv)
        # ── B5-2 · a suspensão do carro (alvo 17) ────────────────────────────────────────────────────────
        self.ate_t(self.alvo / FPS - 0.6)
        yv.clear_updaters()
        self.clk.remove_updater(folga)
        print(f"[parede] B5-1 folga mola–bloco máx {self.folga:.2f} px (1080p; o traço de 3,3 px do bloco fica centrado na borda)")
        estrada = seg((-7.5, ROAD), (0.3, ROAD), STEEL, 3.0)
        dy = ValueTracker(0.3)
        corpo0 = poli(chaikin(carro_pts(0.0)), stroke_width=3.3).set_stroke(MAS, 3.3).set_fill(BLOCO, 1)
        janelas0 = VGroup(*[poli(chaikin([(x_ + DX, y_ + DY) for x_, y_ in j])).set_stroke(GEO, 1.8).set_fill("#16303C", 1) for j in
                            ([(-5.05, 1.5), (-4.6, 1.92), (-3.98, 1.94), (-3.98, 1.5)], [(-3.8, 1.5), (-3.8, 1.94), (-3.0, 1.92), (-2.42, 1.5)])])
        porta0 = seg((-3.89 + DX, 0.55 + DY), (-3.89 + DX, 1.5 + DY), GEO, 1.4, 0.7)
        mac0 = VGroup(*[RoundedRectangle(corner_radius=0.03, width=0.3, height=0.07, stroke_width=0).set_fill(GEO, 1).move_to(dd(xh + 0.15, 1.215)) for xh in (-4.45, -3.2)])
        farol0 = RoundedRectangle(corner_radius=0.05, width=0.2, height=0.16, stroke_width=0).set_fill(WH, 1).move_to(dd(-0.9, 1.03))
        lant0 = RoundedRectangle(corner_radius=0.05, width=0.14, height=0.2, stroke_width=0).set_fill(MAS, 1).move_to(dd(-6.91, 1.05))
        carro = VGroup(corpo0, janelas0, porta0, mac0, farol0, lant0)
        carro.shift(UP * 0.3)
        c_ref = carro.get_center() - UP * 0.3
        carro.add_updater(lambda m: m.move_to(c_ref + UP * dy.get_value()))
        cab = VGroup(*[VGroup(Circle(radius=0.13, stroke_width=0).set_fill(GEO, 1).move_to(dd(hx, 1.7)),
                              RoundedRectangle(corner_radius=0.06, width=0.34, height=0.12, stroke_width=0).set_fill(GEO, 1).move_to(dd(hx, 1.56)))
                       for hx in (-4.75, -4.3, -3.45, -3.0)])
        rodas = VGroup()
        for wx in (W1, W2):
            rodas.add(Circle(radius=RW).set_stroke(STEEL, 3.6).set_fill("#141A22", 1).move_to(P3(wx, YW)),
                      Circle(radius=0.27).set_stroke(GEO, 2.2).set_fill("#1B232E", 1).move_to(P3(wx, YW)))
        jan = always_redraw(lambda: VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.34, height=0.72 + DY + 0.04 + dy.get_value() - YW).set_stroke(GEO, 1.4)
                                             .set_fill("#0A1016", 1).move_to(P3(wx, (YW + 0.72 + DY + 0.04 + dy.get_value()) / 2)) for wx in (W1, W2)]).set_z_index(3))
        molas = always_redraw(lambda: VGroup(*[mola(YW + 0.04, 0.72 + DY + dy.get_value(), wx, n=5, amp=0.1, vertical=True, w=2.8) for wx in (W1, W2)]).set_z_index(4))
        cubos = VGroup(*[Dot(P3(wx, YW), radius=0.07, color=GEO) for wx in (W1, W2)]).set_z_index(5)
        sai = [teto, m0, trel, nomes, m1, b1, chDL, lDL, sk, lk, sg, lg, teq, m2, b2, yv, n1, n2, o3, o4, o5, o6, o7, mo]
        self.troca("B5-2", sai, "A SUSPENSÃO DO CARRO", antes=0.5, entra=[Create(estrada), FadeIn(carro), FadeIn(rodas),
                                                         FadeIn(jan), FadeIn(molas), FadeIn(cubos)])
        self.add(dy, carro, rodas, jan, molas, cubos)
        self.gb("quatro pessoas entram num carro")
        cab.shift(UP * 0.3)
        c_cab = cab.get_center() - UP * 0.3
        cab.add_updater(lambda m: m.move_to(c_cab + UP * dy.get_value()))
        o1 = L([(r"+300\ \mathrm{kg}\Rightarrow", WH), ("@O CARRO DESCE", WH), (r"3{,}0\ \mathrm{cm}", WH)], LIN[0], s=27)
        self.add(cab)
        self.play(FadeIn(cab), run_time=0.6)
        fant = DashedVMobject(poli(chaikin(carro_pts(0.3))), num_dashes=70).set_stroke(MAS, 1.7, 0.45).set_z_index(-1)
        self.pena(o1, extra=[dy.animate(run_time=1.2).set_value(0.0)])
        ch3 = chave_v(-0.5, 0.42 + DY, 0.72 + DY, GEO, None, lado=1)
        l3 = MathTex(r"3{,}0\ \mathrm{cm}", font_size=FS(17)).set_color(GEO)
        l3.shift(RIGHT * (-0.25 - l3.get_left()[0]) + UP * (0.57 + DY - l3.get_center()[1]))
        l3b = txt("(AMPLIADO)", TS(19), DIM, bold=False)
        l3b.shift(RIGHT * (-0.5 - l3b.get_left()[0]) + UP * (-0.42 - l3b.get_center()[1]))        # v3: abaixo da chave, sem encostar
        self.play(Create(fant), Create(ch3), FadeIn(l3), FadeIn(l3b), run_time=0.7)
        self.gb("peso dividido pela deformação")
        o2 = L([("k", KM), ("=", WH), ("m", MAS), ("g", ACC), ("/", WH), (DL_, GEO), (r"=300\cdot 9{,}8/0{,}030", WH)], LIN[1])
        self.pena(o2)
        self.gb("dá noventa e oito mil newtons por metro")
        o3 = L([(r"=2940/0{,}030=98\,000\ \mathrm{N/m}", WH)], LIN[2])
        self.pena(o3)
        self.degrau("B5-2.3", "= 2940 / 0,030 = 98 000 N/m (2940 intermediário)")
        self.gb("mil e duzentos quilos de carro")
        o4 = L([("@MASSA SOBRE AS MOLAS:", WH), (r"1200+300", MAS)], LIN[3], s=27)
        o4b = L([(r"=1500\ \mathrm{kg}", MAS)], LIN[4], s=27)
        self.pena2(o4, o4b)                    # final M2: duas linhas no mesmo gatilho
        self.gb("raiz da constante sobre a massa")
        o5 = L([(r"\omega", VEL), (r"=\sqrt{98\,000/1500}=\sqrt{65{,}3}", WH)], LIN[5])
        o5b = L([(r"\approx 8{,}08\ \mathrm{rad/s}", WH)], LIN[6])
        self.pena2(o5, o5b)                    # final M2: duas linhas no mesmo gatilho
        self.gb("isso dá mais ou menos uma vez e um terço")
        o6 = L([("f", VEL), (r"=8{,}08/2\pi\approx 1{,}29\ \mathrm{Hz};\quad ", WH), ("T", VEL), (r"\approx 0{,}78\ \mathrm{s}", WH)], LIN[7])
        self.pena(o6)
        self.marca("17_B5-2_carro")
        # palco #46: a lombada entra pela direita, passa sob a roda dianteira, o carro sobe e balança a 1,29 Hz (tempo de vídeo)
        xl = ValueTracker(0.6)
        lomb = always_redraw(lambda: Polygon(*[P3(xl.get_value() + 0.55 * math.cos(t), ROAD + 0.3 * math.sin(t)) for t in np.linspace(0, PI, 30)])
                             .set_stroke(STEEL, 1.2).set_fill(STEEL, 0.9).set_opacity(1 if xl.get_value() > -7.2 else 0).set_z_index(-1))   # v3 C11: atrás do pneu
        self.gp("quem já passou numa lombada conhece esse balanço")
        self.add(xl, lomb)
        f_c, A_c = 1.29, 0.12
        st = {"t0": None}
        v_l = 3.0

        def balanco(m):
            if st["t0"] is None and xl.get_value() <= W2:
                st["t0"] = self.tc()
                print(f"[palco] B5-2 lombada sob a roda dianteira em {self.tc():.2f}; balanço a {f_c} Hz")
            if st["t0"] is not None:
                v = A_c * math.sin(2 * PI * f_c * (self.tc() - st["t0"]))
                m.set_value(v)
                self.mhs.append((self.lote, self._aid, round(self.tc(), 4), "B5-2 carro (1,29 Hz)", v, A_c * math.sin(2 * PI * f_c * (self.tc() - st["t0"]))))
        dy.add_updater(balanco)
        self.play(xl.animate.set_value(-7.9), run_time=(0.6 + 7.9) / v_l, rate_func=linear)
        self.remove(lomb)
        # v3 N1 · palco #47a: o balanço continua sem decair (a lombada já passou)
        self.gp("só que se fosse só a mola o carro ia ficar balançando")
        # palco #47: o balanço para; corte seco para a âncora seguinte no fim
        self.gp("quem impede isso é o amortecedor")
        dy.clear_updaters()
        print(f"[mhs] B5-2 carro: balançou a {f_c} Hz (T = {1 / f_c:.3f} s de vídeo) sem decair até o palco #47")
        self.play(dy.animate.set_value(0.0), run_time=0.6, rate_func=smooth)
        print("[palco] B5-2 #47: o balanço para; corte seco no fim da âncora")
