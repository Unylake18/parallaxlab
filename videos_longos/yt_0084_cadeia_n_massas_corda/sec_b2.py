"""yt_0084 · PB2 = B2-1 contas num fio esticado · B2-2 a matriz da corda · B2-3 o determinante 3 × 3 ·
B2-4 os três modos · B2-5 puxar o meio (alvos 11–15). Corda de 3 contas viva pela EDO da cadeia (RK4, h = 1/240 s)."""
from p84 import *  # noqa: F401,F403
from p84 import _nglifos  # noqa: F401

MIX = [(1, 0.45, 0.0), (2, 0.30, 1.0), (3, 0.15, 2.0)]     # B2-1 a B2-4: mistura dos três modos (amplitude ≤ 0,5 u)
YF = 1.5
FTa = CP(r"\frac{F_T}{a}", (("F", FC), ("T", FC), ("a", GEO)))
F2Ta = CP(r"\frac{2F_T}{a}", (("F", FC), ("T", FC), ("a", GEO)))
YS = [-1.25, -2.10, -2.95]                                   # B2-4: fios das três cordas pequenas
WS = ["3{,}06", "5{,}66", "7{,}39"]
VS = [r"\mathbf{v}_1=(1,\,\sqrt{2},\,1)", r"\mathbf{v}_2=(1,\,0,\,-1)", r"\mathbf{v}_3=(1,\,-\sqrt{2},\,1)"]


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


def legenda_amp(x0=-7.0, x1=-1.0, yf=YF):
    t = txt("ALTURA AMPLIADA 3×", 12.0, GEO, op=0.85, up=False).move_to(P3((x0 + x1) / 2, yf + 1.05))
    t._mini_cartao = True
    t._coluna = False
    return t


def cadj(cad, j):
    T = np.arange(len(cad.Y)) * cad.h
    return lambda ts: np.interp(np.asarray(ts, float), T, cad.Y[:, j])


class PB2(C84):
    ANTES = TITULOS["B1-4"]

    def corpo(self):
        self.b21()
        self.b22()
        self.b23()
        self.b24()
        self.b25()

    # ═══════════════════ B2-1 · CONTAS NUM FIO ESTICADO (alvo 11) ═══════════════════
    def b21(self):
        self.an("B2-1")
        self.fonte = Fonte(self, 3)
        self.fonte.roda(cad_mistura(3, 4.0, MIX, tmax=260.0, nome="B2 mistura 0,45·v1 + 0,30·v2 (1 rad) + 0,15·v3 (2 rad)"))
        cd = Corda(self, 3, self.fonte, legenda=False, nome="B2 corda N=3")
        cd.al.set_value(0.0)
        cd.atualiza()
        self.add(cd)
        self.cd = cd
        self.leg = legenda_amp()
        cd.al.set_value(1.0)
        cd.atualiza()
        val1 = Fm([(r"a=0{,}25\ \mathrm{m}", GEO), r"\quad", (r"m=0{,}50\ \mathrm{kg}", MAS), r"\quad", (r"F_T=2{,}0\ \mathrm{N}", FC)], size=26, caneta=False)
        poe_em(val1, COLX, 3.05, "left")
        val1._coluna = False
        self.titulo(TITULOS["B2-1"], rt=0.6, extra=(*E(val1, ritmo=0.35),))
        self.pena(self.leg, ritmo=0.4)
        self.add(val1)
        self.palco("B2-1 corda N=3 (mistura)", self.t, self.t, 0, 0)

        # Gatilho 0 (B2-1.p1): o zoom abre (conta j no pico, as vizinhas mais baixas)
        self.b()
        box = RoundedRectangle(corner_radius=0.1, width=6.6, height=3.15).set_fill("#071A22", 0.85).set_stroke(DIM, 1.2)
        box.move_to(P3(-3.9, -1.875))
        # a corda de cima CONGELA na foto (alturas 0,25 / 0,55 / 0,10 u); a lupa é essa foto ampliada (mesmas alturas relativas)
        FOTO = np.array([0.25, 0.55, 0.10])
        self.fonte.pose(FOTO / ESC3, rt=0.5)
        KZ = 3.5
        zx, zy = [-6.4, -4.0, -1.6], [-1.0 + KZ * (h - 0.55) for h in FOTO]
        xj, yj = float(cd.xs[1]), YF + 0.55
        circ = Circle(radius=0.34).set_stroke(DIM, 1.6).set_fill(opacity=0).move_to(P3(xj, yj))
        cha1 = tracejado((xj - 0.3, yj - 0.17), (-7.2, -0.3), GEO, 1.2, 0.7, dash=0.1)
        cha2 = tracejado((xj + 0.3, yj - 0.17), (-0.6, -0.3), GEO, 1.2, 0.7, dash=0.1)
        lj = rot([("j", WH)], xj + 0.6, yj + 0.05, size=24)
        lj._coluna = False
        self.lupa = [circ, cha1, cha2, lj]
        fio_z = pc(zx, zy, STEEL, w=2.6)
        zc = VGroup(*[Circle(radius=0.2).set_fill(CONTA, 1).set_stroke(MAS, 2.2).move_to(P3(x, y)) for x, y in zip(zx, zy)])
        zc.set_z_index(4)
        rj = VGroup(*[rot([(s_, WH)], x, y + (0.34 if s_ == "j" else -0.48), size=24) for s_, x, y in zip(("j-1", "j", "j+1"), zx, zy)])
        tri_a = tracejado((zx[0], zy[0]), (zx[1], zy[0]), GEO, 1.6, 0.9, dash=0.1)
        tri_y = seg((zx[1], zy[0]), (zx[1], zy[1]), X, 2.4)
        la = rot([a_], -5.2, zy[0] - 0.36, size=26)
        ldy = rot([("y_j-y_{j-1}", X)], zx[1] - 0.14, zy[0] + 0.22, size=26, ha="right")
        ang = math.atan2(zy[1] - zy[0], zx[1] - zx[0])
        arc = Arc(radius=0.62, start_angle=0.0, angle=ang, arc_center=P3(zx[0], zy[0])).set_stroke(ANG, 2.0)
        lth = rot([th_], zx[0] + 0.82, zy[0] + 0.17, size=26)
        d1 = np.array([zx[0] - zx[1], zy[0] - zy[1]]); d1 /= np.linalg.norm(d1)
        d2 = np.array([zx[2] - zx[1], zy[2] - zy[1]]); d2 /= np.linalg.norm(d2)
        s1 = seta((zx[1] + 0.22 * d1[0], zy[1] + 0.22 * d1[1]), (zx[1] + 1.3 * d1[0], zy[1] + 1.3 * d1[1]), FC, w=3.4)
        s2 = seta((zx[1] + 0.22 * d2[0], zy[1] + 0.22 * d2[1]), (zx[1] + 1.3 * d2[0], zy[1] + 1.3 * d2[1]), FC, w=3.4)
        lf1 = rot([FT_], zx[1] - 1.2, zy[1] - 0.12, size=26)
        lf2 = rot([FT_], zx[1] + 1.15, zy[1] + 0.02, size=26)
        for r_ in (*rj, la, ldy, lth, lf1, lf2):
            r_._coluna = False
        self.play(DrawBorderThenFill(box), Create(circ), Create(cha1), Create(cha2), run_time=0.6)
        self.pena(lj, ritmo=0.35)
        cps = [cd.contas[i].copy() for i in range(3)]
        self.play(*[TransformFromCopy(c_, z_) for c_, z_ in zip(cps, zc)], Create(fio_z), run_time=1.1)
        self.remove(*cps)
        self.pena(*rj, ritmo=0.4)
        self.play(Create(s1), Create(s2), run_time=0.6)
        self.pena(lf1, lf2, ritmo=0.4)
        self.play(Create(tri_a), Create(tri_y), Create(arc), run_time=0.8)
        self.pena(la, ldy, lth, ritmo=0.4)
        self.degrau("B2-1.p1", "zoom: conta j no pico, F_T para baixo dos dois lados, triângulo a × (y_j − y_{j−1}), θ")

        # Gatilho 1 (B2-1.1)
        self.b()
        self.esc(Lc([("F", FC), "=", "-", FT_, SEN, th_, r"\approx", "-", FT_, TG, th_], 2.5))
        self.degrau("B2-1.1", "F = −F_T sen θ ≈ −F_T tg θ")
        # Gatilho 2 (B2-1.2): tg θ voa do triângulo
        self.b()
        l2 = Lc([TG, th_, "=", "(", ("y_j-y_{j-1}", X), ")", "/", a_], 1.75)
        self.voaA(l2, [lth, ldy, la], nota="tg θ do triângulo")
        self.degrau("B2-1.2", "tg θ = (y_j − y_{j−1})/a")
        # Gatilho 3 (B2-1.3)
        self.b()
        l3 = Lc([("F_j", FC), "=", FTa, "(", ("y_{j+1}-y_j", X), ")", "-", FTa, "(", ("y_j-y_{j-1}", X), ")"], 1.05)
        self.esc(l3)
        self.degrau("B2-1.3", "F_j = (F_T/a)(y_{j+1} − y_j) − (F_T/a)(y_j − y_{j−1})")
        # Gatilho 4 (B2-1.4): glyph map (os dois y_j viram −2y_j)
        self.b()
        l4 = Lc([("F_j", FC), "=", FTa, "(", ("y_{j+1}-2y_j+y_{j-1}", X), ")"], 0.15)
        self.gmA("B2-1.4 junta", l3, l4, rt=1.4, copia=True)
        self.degrau("B2-1.4", "F_j = (F_T/a)(y_{j+1} − 2y_j + y_{j−1})")
        # Gatilho 5 (B2-1.5): a média das vizinhas
        self.b()
        p5 = [("F_j", FC), "=", F2Ta, r"\Big[", (r"\frac{y_{j+1}+y_{j-1}}{2}", X), "-", ("y_j", X), r"\Big]"]
        l5 = Lc(p5, -0.8)
        self.esc(l5, reserva=2.6)
        x0_, y0_, x1_, _ = caixa_de([l5[0][i] for i in ii(p5, 4)], pad=0.02)
        ch = chave_h(x0_, x1_, y0_ - 0.14, X, txt_="MÉDIA DAS VIZINHAS", tsize=17)
        ch[1]._coluna = False
        self.play(Create(ch[0]), run_time=0.5)
        self.pena(ch[1], ritmo=0.4)
        self.degrau("B2-1.5", "F_j = (2F_T/a)[(y_{j+1} + y_{j−1})/2 − y_j]")
        # a lupa fecha no fim da âncora e a corda de cima volta a andar
        self.marca("11_B2-1_forca_tensao")
        self.fonte.roda(cad_mistura(3, 4.0, MIX, tmax=260.0, nome="B2 mistura (volta a andar depois da lupa)"), rt=0.6)
        sai_l = [m for m in self.snap() if m not in (cd, self.leg)]
        for m in sai_l:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_l], run_time=0.5)
        self.remove(*sai_l)
        self.fecha_ancora(keep=(cd, self.leg), antes=0.45)

    # ═══════════════════ B2-2 · TRÊS CONTAS: A MATRIZ DA CORDA (alvo 12) ═══════════════════
    def b22(self):
        self.an("B2-2")
        cd = self.cd
        vy = VetorY(cd)
        vy.al.set_value(0.0)
        vy.atualiza()
        self.add(vy)
        lvy = txt("VETOR y", 12.0, GEO, up=False)
        lvy._mini_cartao = True
        lvy._coluna = False
        lvy.move_to(P3(-6.9 + lvy.width / 2, -1.45))
        l123 = [ta(s_, 15, WH, bold=False, minimo=17.0).move_to(P3(x, -3.1)) for s_, x in zip("123", vy.xs)]
        for t_ in l123:
            t_._coluna = False
        self.vy, self.vyl = vy, [lvy, *l123]
        self.titulo(TITULOS["B2-2"], rt=0.6, extra=(vy.al.animate(run_time=0.5).set_value(1.0), *[caneta(pend_txt(m_), ritmo=0.2) for m_ in (lvy, *l123)]))
        # Gatilho 0 (B2-2.1): a equação de cada conta; números e pontas y₀ = y₄ = 0 na tela
        self.b()
        l1 = Lc([m_, (r"\ddot y_j", ACC), "=", FTa, "(", ("y_{j+1}-2y_j+y_{j-1}", X), ")"], 2.5)
        self.esc(l1, reserva=2.4)
        nums = [ta(s_, 15, WH, bold=False, minimo=17.0).move_to(P3(x, YF - 0.85)) for s_, x in zip("123", cd.xs)]
        y0l = rot([("y_0=0", GEO)], -7.05, YF - 1.15, size=24)
        y4l = rot([("y_4=0", GEO)], -0.95, YF - 1.15, size=24)
        for t_ in (*nums, y0l, y4l):
            t_._coluna = False
        self.pena(*nums, y0l, y4l, ritmo=0.35)
        self.degrau("B2-2.1", "m ÿ_j = (F_T/a)(y_{j+1} − 2y_j + y_{j−1}), y₀ = y₄ = 0")
        # Gatilho 1 (B2-2.2): a matriz tridiagonal (2 e −1 voam da linha de cima)
        self.b()
        esq = Fm([(r"\ddot{\mathbf{y}}", ACC), "=", "-", w02_], caneta=False)
        mt = Mtx([["2", "-1", "0"], ["-1", "2", "-1"], ["0", "-1", "2"]])
        dir_ = Fm([(r"\mathbf{y}", X)], caneta=False)
        f2 = fila([esq, mt, dir_], 1.2, tex=r"\ddot y = -\omega_0^2 [[2,-1,0],[-1,2,-1],[0,-1,2]] y")
        n0 = len(glifos(esq))
        self.voaA(f2, [l1], nota="2 e −1 da equação da conta", faixa=(n0, n0 + len(glifos(mt))))
        self.degrau("B2-2.2", "ÿ = −ω₀² T₃ y")
        # Gatilho 2 (B2-2.3): os valores na tela e ω₀² = 16 s⁻²
        self.b()
        val = Fm([(r"a=0{,}25\ \mathrm{m}", GEO), r"\quad", (r"m=0{,}50\ \mathrm{kg}", MAS), r"\quad", (r"F_T=2{,}0\ \mathrm{N}", FC)], size=26, caneta=False)
        poe_em(val, -6.9, -0.5, "left")
        val._coluna = False
        self.pena(val, ritmo=0.45)
        self.esc(Lc([w02_, "=", FT_, "/(", m_, a_, ")", "=", r"2{,}0/(0{,}50\cdot 0{,}25)", "=", r"16\ \mathrm{s^{-2}}"], -0.3))
        self.degrau("B2-2.3", "ω₀² = F_T/(m a) = 2,0/(0,50·0,25) = 16 s⁻²")
        # Gatilho 3 (B2-2.4): o modo na equação da conta (duas sublinhas se não couber)
        self.b()
        a4 = Lc([("y_j", X), "=", ("A_j", X), r"\cos", (r"\omega t", VEL), r"\ \Rightarrow"], -1.1)
        b4 = Lc(["(2-", w2_, "/", w02_, r")\,", ("A_j", X), "-", ("A_{j-1}", X), "-", ("A_{j+1}", X), "=0"], -1.1 - SUB * 0.9, x=COLX + 0.4)
        self.escs(a4, b4)
        self.degrau("B2-2.4", "y_j = A_j cos ωt ⇒ (2 − ω²/ω₀²) A_j − A_{j−1} − A_{j+1} = 0")
        # Gatilho 4 (B2-2.5): c = 2 − ω²/ω₀², emoldurado
        self.b()
        l5 = Lc(["c=2-", w2_, "/", w02_], -2.75)
        self.esc(l5, reserva=2.4)
        mol = moldura(COLX - 0.15, -2.75 - 0.52, l5.get_right()[0] + 0.22, -2.75 + 0.36, TURQ)
        self.play(Create(mol), run_time=0.6)
        self.degrau("B2-2.5", "c = 2 − ω²/ω₀²")
        self.fim_ancora("12_B2-2_matriz3", keep=(cd, self.leg, self.vy, *self.vyl))

    # ═══════════════════ B2-3 · O DETERMINANTE TRÊS POR TRÊS (alvo 13) ═══════════════════
    def b23(self):
        self.an("B2-3")
        cd = self.cd
        self.titulo(TITULOS["B2-3"], rt=0.6)
        # Gatilho 0 (B2-3.1): o determinante só com as barras
        self.b()
        dt = Mtx([["c", "-1", "0"], ["-1", "c", "-1"], ["0", "-1", "c"]], br="|")
        f1 = fila([dt, Fm(["=0"], caneta=False)], 1.93, tex="|c -1 0; -1 c -1; 0 -1 c| = 0")
        self.esc(f1)
        self.degrau("B2-3.1", "det [[c, −1, 0], [−1, c, −1], [0, −1, c]] = 0")
        # Gatilho 1 (B2-3.2): expansão pela 1ª linha com os dois menores destacados
        self.b()
        E_ = dt.get_entries()

        def realce(k, menores):
            r_ = SurroundingRectangle(E_[k], buff=0.07, corner_radius=0.04).set_stroke(WH, 1.6).set_fill(opacity=0)
            ms = VGroup()
            for grp in menores:
                x0, y0, x1, y1 = caixa_de([E_[i] for i in grp], pad=0.1)
                ms.add(Rectangle(width=x1 - x0, height=y1 - y0).move_to(P3((x0 + x1) / 2, (y0 + y1) / 2)).set_fill(GEO, 0.15).set_stroke(width=0))
            return r_, ms
        r1, m1 = realce(0, [[4, 5, 7, 8]])
        r2, m2 = realce(1, [[3, 6], [5, 8]])
        l2 = Lc([r"c\cdot(c\cdot c-1)", r"-(-1)\cdot((-1)\cdot c-0)", "+0=0"], 0.7)
        g = l2[0]
        n1 = _nglifos(r"c\cdot(c\cdot c-1)", M_COL)
        h1, h2 = VGroup(*g[:n1]), VGroup(*g[n1:])
        h1._tex, h2._tex = r"c·(c·c − 1)", r"− (−1)·((−1)·c − 0) + 0 = 0"
        r = self.ritmo_ate(l2, extra_t=2.0)
        self.play(Create(r1), FadeIn(m1), run_time=0.5)
        self.pena(pend_txt(h1), ritmo=r)
        self.play(ReplacementTransform(r1, r2), FadeOut(m1), FadeIn(m2), run_time=0.5)
        self.pena(pend_txt(h2), ritmo=r)
        ja_escrita(l2)
        self.add(l2)
        self.play(FadeOut(r2), FadeOut(m2), run_time=0.4)
        self.degrau("B2-3.2", "c·(c·c − 1) − (−1)·((−1)·c − 0) + 0 = 0 (menores destacados)")
        # Gatilho 2 (B2-3.3)
        self.b()
        self.esc(Lc(["c^3-c-c=c^3-2c=c\\,(c^2-2)=0"], 0.05))
        self.degrau("B2-3.3", "c³ − c − c = c³ − 2c = c(c² − 2) = 0")
        # Gatilho 3 (B2-3.4)
        self.b()
        self.esc(Lc([r"c=\sqrt{2}\ \ \cdot\ \ c=0\ \ \cdot\ \ c=-\sqrt{2}"], -0.6))
        self.degrau("B2-3.4", "c = √2 · 0 · −√2")
        # Gatilho 4 (B2-3.5): ω² = ω₀²(2 − c) e as três sublinhas
        self.b()
        ls = [Lc([w2_, "=", w02_, "(2-c)"], -1.42)]
        for i, (a_s, b_s) in enumerate(((r"16(2-\sqrt{2})=9{,}37", "3{,}06"), (r"16\cdot 2=32", "5{,}66"), (r"16(2+\sqrt{2})=54{,}6", "7{,}39"))):
            ls.append(Lc([(r"\omega_%d^2" % (i + 1), VEL), "=" + a_s + r"\ \rightarrow\ ", (r"\omega_%d" % (i + 1), VEL), "=" + b_s + RADS], -2.07 - 0.6 * i))
        self.escs(*ls)
        self.degrau("B2-3.5", "ω² = ω₀²(2 − c); ω₁ = 3,06, ω₂ = 5,66, ω₃ = 7,39 rad/s")
        self.fim_ancora("13_B2-3_det3", keep=(cd, self.leg))

    # ═══════════════════ B2-4 · OS TRÊS MODOS DE TRÊS CONTAS (alvo 14) ═══════════════════
    def b24(self):
        self.an("B2-4")
        cd = self.cd
        self.titulo(TITULOS["B2-4"], rt=0.6)
        vlab = [None]
        self.peq = []

        def modo(n, linha_pares, y):
            self.b()
            self.fonte.roda(cad_modo(3, n, 4.0, tmax=160.0, nome=f"B2-4 modo {n} (4 cm)"), rt=0.6)
            novo = Fm([(VS[n - 1], X)], caneta=False)
            poe_em(novo, -4.0, 0.25, "center")
            novo._coluna = False
            if vlab[0] is not None:
                self.play(FadeOut(vlab[0]), run_time=0.3)
                self.remove(vlab[0])
            vlab[0] = novo
            fp = Fonte(self, 3)
            fp.roda(cad_modo(3, n, 4.0, tmax=120.0, nome=f"B2-4 pequena modo {n}"))
            cp = Corda(self, 3, fp, x0=-6.6, x1=-3.0, yf=YS[n - 1], esc=0.32 / 4.0, r=0.09, hsup=0.35, legenda=False,
                       wfio=1.6, nome=f"B2-4 pequena n={n}")
            cp.al.set_value(0.0)
            cp.atualiza()
            self.add(cp)
            wl = rot([(r"\omega_%d" % n, VEL), ("=" + WS[n - 1], VEL)], -2.72, YS[n - 1] - 0.02, size=26, ha="left")
            wl._coluna = False
            self.play(cp.al.animate.set_value(1.0), run_time=0.6)
            self.pena(novo, wl, ritmo=0.4)
            self.esc(Lc(linha_pares, y))
            self.peq.append((cp, wl))

        modo(1, [r"c=\sqrt{2}:\ ", ("A_2", X), "=c", ("A_1", X), r"\ \rightarrow\ ", (VS[0], X)], 2.5)
        self.degrau("B2-4.1", "c = √2: A₂ = c A₁ → v₁ = (1, √2, 1)")
        modo(2, [r"c=0:\ ", ("A_2", X), "=0,\\ ", ("A_3", X), "=-", ("A_1", X), r"\ \rightarrow\ ", (VS[1], X)], 1.75)
        self.degrau("B2-4.2", "c = 0: A₂ = 0, A₃ = −A₁ → v₂ = (1, 0, −1)")
        modo(3, [r"c=-\sqrt{2}:\ ", (VS[2], X)], 1.0)
        self.degrau("B2-4.3", "c = −√2: v₃ = (1, −√2, 1)")
        # Gatilho 3 (B2-4.4): a frase; a corda grande volta ao modo 1 para comparar com as fotos
        self.b()
        self.fonte.roda(cad_modo(3, 1, 4.0, tmax=120.0, nome="B2-4 modo 1 de novo"), rt=0.6)
        novo = Fm([(VS[0], X)], caneta=False)
        poe_em(novo, -4.0, 0.25, "center")
        novo._coluna = False
        self.play(FadeOut(vlab[0]), run_time=0.3)
        self.remove(vlab[0])
        self.pena(novo, ritmo=0.4)
        fr = tx("MAIS DOBRAS, MAIS FORÇA, MAIS FREQUÊNCIA", 3.4, -0.1, size=22, cor=WH)
        fr._coluna = False
        self.esc(fr)
        self.degrau("B2-4.4", "MAIS DOBRAS, MAIS FORÇA, MAIS FREQUÊNCIA")
        self.fim_ancora("14_B2-4_modos3", keep=(cd, self.leg))

    # ═══════════════════ B2-5 · PADRÕES PERPENDICULARES: PUXAR O MEIO (alvo 15) ═══════════════════
    def b25(self):
        self.an("B2-5")
        self.titulo(TITULOS["B2-5"], rt=0.6)
        # Gatilho 0 (B2-5.1): os três produtos escalares (duas sublinhas)
        self.b()
        self.escs(Lc([(r"\mathbf{v}_1\cdot\mathbf{v}_2=1+0-1=0", X)], 2.5),
                  Lc([(r"\mathbf{v}_1\cdot\mathbf{v}_3=1-2+1=0\quad \mathbf{v}_2\cdot\mathbf{v}_3=0", X)], 2.5 - SUB * 0.9))
        self.degrau("B2-5.1", "v₁·v₂ = 0, v₁·v₃ = 1 − 2 + 1 = 0, v₂·v₃ = 0")
        # Gatilho 1 (B2-5.p1): a conta do meio é puxada 4 cm para cima por uma seta, fica um instante no alto e é solta
        self.b()
        xm = float(self.cd.xs[1])
        fant = DashedVMobject(Circle(radius=0.13).move_to(P3(xm, YF + 0.72)), num_dashes=14).set_stroke(X, 1.6, 0.9)
        puxa = SetaF((xm + 0.45, YF), (xm + 0.45, YF + 0.05), X, w=3.2, ponta=0.2, larg=0.17)
        tpx = txt("PUXA 4 cm", 12.0, X, up=False)
        tpx.move_to(P3(0, YF - 0.3)).align_to(P3(xm + 0.33, 0), RIGHT)      # à esquerda da seta, abaixo da linha do fio, longe da conta 3
        tpx._mini_cartao = True
        tpx._coluna = False
        tt0 = self.tc()
        self.fonte.poe(lambda: np.array([0.0, 4.0 * suave((self.tc() - tt0) / 1.0), 0.0]), 0.3)
        puxa.add_updater(lambda m: m.poe((xm + 0.45, YF), (xm + 0.45, YF + 0.05 + 0.67 * suave((self.tc() - tt0) / 1.0))))
        self.add(puxa)
        self.play(Create(fant), run_time=0.4)
        self.pena(tpx, ritmo=0.35)
        self.wait(max(0.1, 1.5 - (self.tc() - tt0)))          # termina de subir (1,5 s) e fica 0,5 s parada no alto
        puxa.clear_updaters()
        puxa.poe((xm + 0.45, YF), (xm + 0.45, YF + 0.72))
        # a soltura: seta e rótulo saem; o fantasma fica como legenda `t = 0` a 35 %
        t0l = txt("t = 0", 12.0, X, up=False)
        t0l._mini_cartao = True
        t0l._coluna = False
        t0l.move_to(P3(0, YF + 0.72)).align_to(P3(xm + 0.26, 0), LEFT)
        t0l.set_opacity(0.35)
        self.pena(t0l, ritmo=0.25, extra=(FadeOut(puxa), FadeOut(tpx), fant.animate.set_stroke(X, 1.6, 0.35)))
        self.remove(puxa, tpx)
        t0l.set_opacity(0.35)
        cad = Cadeia(3, 4.0, [0.0, 4.0, 0.0], tmax=70.0, nome="B2-5 meio puxado 4 cm, solto do repouso")
        self.fonte.roda(cad)
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} B2-5 a conta do meio é solta (4 cm)")
        tau = self.fonte.tau
        p1 = PainelT(-7.0, -1.5, 0.75, cmu=4.0 / 0.75, st=1.0, L_=6.0, roty=None, marcas=())
        p2 = PainelT(-7.0, -3.0, 0.58, cmu=4.0 / 0.75, st=1.0, L_=6.0, roty=None, marcas=())
        for pn_, lb_, cc_ in ((p1, "y_2", X), (p2, "y_1=y_3", X1)):
            r_ = Fm([(lb_, cc_)], size=26, caneta=False).rotate(PI / 2).move_to(P3(pn_.ox - 0.3, pn_.oy))
            r_._coluna = False
            r_._w0 = r_.width
            pn_.add(r_)
        c1 = p1.curva(cadj(cad, 1), tau, X, w=3.0, n=420)
        c2 = p2.curva(cadj(cad, 0), tau, X1, w=3.0, n=420)
        c3 = p2.curva(cadj(cad, 2), tau, X1, w=1.4, op=0.9, n=420)
        cu1, cu2 = p1.cursor(tau), p2.cursor(tau, h=0.58)
        for x_ in (*p1.eixos[-1:], *p2.eixos[-1:]):
            x_._coluna = False
        self.add(c1, c2, c3, cu1, cu2)
        self.play(*E(p1, p2, ritmo=0.3), run_time=0.8)
        self.palco("B2-5 y2/y1=y3", self.t, self.t, 6.0, 999.0)
        self.degrau("B2-5.p1", "gesto: seta puxa o meio 4 cm, para no alto, solta; y₂ e y₁ = y₃ traçados a partir da soltura (1 u = 1 s, rola)")
        # Gatilho 2 (B2-5.2)
        self.b()
        self.esc(Lc([(r"\mathbf{y}(0)=(0,1,0)=", X), (r"\alpha_1", WH), (r"\mathbf{v}_1+", X), (r"\alpha_2", WH), (r"\mathbf{v}_2+", X),
                     (r"\alpha_3", WH), (r"\mathbf{v}_3", X)], 1.0))
        self.degrau("B2-5.2", "y(0) = (0, 1, 0) = α₁v₁ + α₂v₂ + α₃v₃")
        # Gatilho 3 (B2-5.3)
        self.b()
        self.esc(Lc([(r"\alpha_n", WH), "=", (r"(\mathbf{y}(0)\cdot\mathbf{v}_n)/(\mathbf{v}_n\cdot\mathbf{v}_n)", X)], 0.25))
        self.degrau("B2-5.3", "α_n = (y(0)·v_n)/(v_n·v_n)")
        # Gatilho 4 (B2-5.4): os três α e as barras
        self.b()
        self.esc(Lc([r"\alpha_1=\sqrt{2}/4\quad \alpha_2=0\quad \alpha_3=-\sqrt{2}/4"], -0.5), reserva=2.2)
        mold = moldura(3.9, -3.55, 7.3, -1.75, DIM, w=1.6)
        self.play(Create(mold), run_time=0.4)
        labs = VGroup()
        for i, cc in enumerate((math.sqrt(2) / 4, 0.0, -math.sqrt(2) / 4)):
            x_ = 4.6 + i * 1.1
            base_ = seg((x_ - 0.35, -2.65), (x_ + 0.35, -2.65), DIM, 1.4)
            l_ = rot([(r"\alpha_%d" % (i + 1), WH)], x_, -3.35, size=26)
            l_._coluna = False
            labs.add(l_)
            if cc:
                h_ = abs(cc) * 1.6
                b_ = Rectangle(width=0.4, height=h_).set_fill(X, 0.9).set_stroke(width=0).move_to(P3(x_, -2.65 + np.sign(cc) * h_ / 2))
                self.play(Create(base_), GrowFromEdge(b_, DOWN if cc > 0 else UP), run_time=0.7)
            else:
                b_ = Rectangle(width=0.4, height=0.04).set_fill(opacity=0).set_stroke(X, 1.4).move_to(P3(x_, -2.65))
                self.play(Create(base_), Create(b_), run_time=0.5)
            self.pena(l_, ritmo=0.3)
        self.degrau("B2-5.4", "α₁ = √2/4, α₂ = 0, α₃ = −√2/4 (barras)")
        # Gatilho 5 (B2-5.5): ω₃/ω₁ = 1 + √2 = 2,41 e a chave NÃO É INTEIRO
        self.b()
        p5 = [(r"\omega_3/\omega_1", VEL), "=", r"1+\sqrt{2}=2{,}41"]
        l5 = Lc(p5, -1.25)
        self.esc(l5, reserva=2.6)
        x0_, y0_, x1_, _ = caixa_de([l5[0][i] for i in ii(p5, 2)], pad=0.02)
        ch = chave_h(x0_, x1_, y0_ - 0.12, WH, txt_="NÃO É INTEIRO", tsize=17)
        ch[1]._coluna = False
        self.play(Create(ch[0]), run_time=0.5)
        self.pena(ch[1], ritmo=0.4)
        self.degrau("B2-5.5", "ω₃/ω₁ = 1 + √2 = 2,41 (não inteiro)")
        self.fim_ancora("15_B2-5_meio_puxado")
