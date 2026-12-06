"""yt_0083 · PB2 = B2-1 a energia de cada bloco · B2-2 e a mola do meio? · B2-3 o ritmo da troca (alvos 11–13, v3: painel nasce com a fala)."""
from p83 import *  # noqa: F401,F403

H21 = 2.4          # altura do painel de energia do B2-1 (= E)
H23 = 3.6          # altura do painel do B2-3 (= E)
MEIO = r"\frac{1}{2}"
PAG21 = 49.0       # B2-1: o painel cobre a âncora inteira (7 u = 49 s), sem laço nem reinício
PAG23 = 40.0       # B2-3: idem (7 u = 40 s)


class PB2(C83):
    ANTES = TITULOS["B1-6"]

    def corpo(self):
        self.b21()
        self.b22()
        self.b23()

    # ═══════════════════ B2-1 · A ENERGIA DE CADA BLOCO (alvo 11) ═══════════════════
    def b21(self):
        self.an("B2-1")
        mov, bc = self.bancada(1.0, 6.0, 0.0, nome="B2-1 bancada viva")
        br = self.barras(bc, mov)
        for x in (bc, br):
            x.al.set_value(0.0)
            x.atualiza()
        self.add(bc, br)
        sx = 7.0 / PAG21
        pn = PainelPag(-7.0, -3.0, H21 + 0.15, st=sx, L_=7.0, pag=PAG21, hneg=0.0)
        ig = Exato(nome="B2-1 exato 6/0")
        tp = lambda: min(mov.tau(), PAG21 - 0.1)
        e1 = lambda t: ig.e1(np.asarray(t))
        e2 = lambda t: ig.e2(np.asarray(t))
        a1 = pn.area(lambda t: 0 * np.asarray(t), lambda t: H21 * e1(t), tp, X1, op=0.25)
        a2 = pn.area(lambda t: 0 * np.asarray(t), lambda t: H21 * e2(t), tp, X2, op=0.25)
        k1 = pn.curva(lambda t: H21 * e1(t), tp, X1, w=2.2, sy=1.0, n=1400)
        k2 = pn.curva(lambda t: H21 * e2(t), tp, X2, w=2.2, sy=1.0, n=1400)
        lE = pn.curva(lambda t: H21 + 0 * np.asarray(t), tp, WH, w=1.8, op=0.9, dash=0.16, sy=1.0)
        cur = cursor_v(pn.xt, tp, -3.0, -0.55)
        rE = Fm(["E"], size=26, caneta=False).move_to(P3(-6.75, -0.35))
        r1 = Fm([("E_1", X1)], size=26, caneta=False).move_to(P3(-6.6, -2.5))
        r2 = Fm([("E_2", X2)], size=26, caneta=False).move_to(P3(-6.0, -1.7))
        rS = Fm([("E_1", X1), "+", ("E_2", X2)], size=26, caneta=False).move_to(P3(-1.0, -0.2))
        for r_ in (rE, r1, r2, rS):
            r_._coluna = False
        # a bancada solta no título: os eixos, a ondinha e as duas áreas já nascem com o cursor
        self.add(a1, a2, k1, k2, lE, cur)
        mov.solta(ig)
        self.palco("B2-1 E1/E2", self.t, self.t, PAG21, min(PAG21 - 0.1, self.alvo / FPS - self.t))
        self.titulo(TITULOS["B2-1"], rt=0.6, extra=(bc.al.animate.set_value(1.0), br.al.animate.set_value(1.0), *E(pn, ritmo=0.3)))
        self.pena(*bc.rots, ritmo=0.4)

        # Gatilho 0 (B2-1.1)
        self.b()
        self.esc(col(0, ["@MHS:", "E", "=", MEIO, m_, (r"\omega^2", VEL), (r"(\mathrm{amplitude})^2", X)]), rmax=4.0)
        self.pena(rE, ritmo=0.4)
        self.degrau("B2-1.1", "E = ½ m ω² (amplitude)²")
        # Gatilho 1 (B2-1.2)
        self.b()
        self.esc(col(1, ["E_1", r"\approx", MEIO, m_, (r"\bar{\omega}^2", VEL), ("A_1^2", X), "=", MEIO, m_, (r"\bar{\omega}^2", VEL),
                          ("A^2", X), *W(r"\cos^2(\Delta\omega t/2)")]), rmax=4.0)
        self.pena(r1, ritmo=0.4)
        self.degrau("B2-1.2", "E₁ ≈ ½ m ω̄² A₁² = ½ m ω̄² A² cos²(Δωt/2)")
        # Gatilho 2 (B2-1.3)
        self.b()
        self.esc(col(2, ["E_2", r"\approx", MEIO, m_, (r"\bar{\omega}^2", VEL), ("A_2^2", X), "=", MEIO, m_, (r"\bar{\omega}^2", VEL),
                          ("A^2", X), *W(r"\mathrm{sen}^2(\Delta\omega t/2)")]), rmax=4.0)
        self.pena(r2, ritmo=0.4)
        self.degrau("B2-1.3", "E₂ ≈ ½ m ω̄² A₂² = ½ m ω̄² A² sen²(Δωt/2)")

        # Gatilho 3 (B2-1.p1): E total ao lado de E₁ + E₂ (a linha branca e a pilha de áreas)
        self.b()
        self.pena(rS, ritmo=0.5)
        self.degrau("B2-1.p1", "painel E₁ + E₂ empilhado (exato, com a ondinha −κ x₁ x₂) ao lado de E total")

        # Gatilho 4 (B2-1.4)
        self.b()
        self.esc(col(3, ["E_1", "+", "E_2", r"\approx", MEIO, m_, (r"\bar{\omega}^2", VEL), ("A^2", X), r"(\cos^2+\mathrm{sen}^2)", "=",
                          MEIO, m_, (r"\bar{\omega}^2", VEL), ("A^2", X)]), rmax=4.0)
        self.degrau("B2-1.4", "E₁ + E₂ ≈ ½ m ω̄² A² (cos² + sen²) = ½ m ω̄² A²")
        self.fim_ancora("11_B2-1_energia_cada_bloco")

    # ═══════════════════ B2-2 · E A MOLA DO MEIO? (alvo 12) ═══════════════════
    def b22(self):
        self.an("B2-2")
        mov, bc = self.bancada(1.0, 6.0, 0.0, nome="B2-2 bancada (congelada no puxão)")
        br = self.barras(bc, mov)
        ek = lambda: 0.5 * KAP * (mov.d1() - mov.d2()) ** 2 / (0.5 * (KPAR + KAP) * A_CM ** 2)
        for x in (bc, br):
            x.al.set_value(0.0)
            x.atualiza()
        self.add(bc, br)
        # Gatilho 0 (B2-2.p1): é a 1ª frase da âncora: o gatilho vem antes do título
        self.b()
        self.titulo(TITULOS["B2-2"], rt=0.4, extra=(bc.al.animate.set_value(1.0), br.al.animate.set_value(1.0)))
        # moldura azul-gelo na mola do meio + barra pequena E_κ (começa em 1/9 de E)
        mol = RoundedRectangle(corner_radius=0.1, width=1.6, height=0.85).set_stroke(KM, 2.2).set_fill(opacity=0).move_to(P3(-3.5, 1.475))

        def up_mol(m):
            xa, xb = bc.xb1() + HB + 0.06, bc.xb2() - HB - 0.06
            m.stretch_to_fit_width(max(0.4, xb - xa))
            m.move_to(P3((xa + xb) / 2, 1.475))
        mol.add_updater(up_mol)
        up_mol(mol)
        xk, y0k, Hk, wk = -3.5, 2.05, 1.15, 0.34
        bk = Rectangle(width=wk, height=Hk).set_stroke(KM, 2.4).set_fill(BLOCO, 0.55).move_to(P3(xk, y0k + Hk / 2))
        mk = Rectangle(width=wk - 0.07, height=0.01).set_stroke(width=0).set_fill(WH, 0.92)

        def up_mk(m):
            f = float(min(1.0, max(0.0, ek())))
            hh = max(0.004, (Hk - 0.07) * f)
            m.stretch_to_fit_height(hh)
            m.move_to(P3(xk, y0k + 0.035 + hh / 2))
        mk.add_updater(up_mk)
        up_mk(mk)
        rk = Fm([(r"E_\kappa", WH)], size=24, caneta=False)
        rk.move_to(P3(xk + wk / 2 + 0.12 + rk.width / 2, y0k + Hk - 0.22))
        rk._coluna = False
        nota = tx("A MOLA DO MEIO GUARDA NO MÁXIMO 1/9 DE E (NO PUXÃO)", -3.5, -0.6, size=14, cor=DIM)
        nota._coluna = False
        self.play(Create(mol), DrawBorderThenFill(bk), run_time=0.7)
        self.add(mk)
        self.pena(rk, *bc.rots, ritmo=0.4)
        self.pena(nota, ritmo=0.35)
        self.degrau("B2-2.p1", "moldura na mola do meio; barra E_κ em 1/9")

        # Gatilho 1 (B2-2.1): E = ½ k A² + ½ κ A² = ½ (k + κ) A² = 16,2 mJ
        self.b()
        self.esc(col(0, ["E", "=", MEIO, k_, ("A^2", X), "+", MEIO, K_, ("A^2", X), "=", MEIO, "(", k_, "+", K_, ")", ("A^2", X),
                          "=", r"16{,}2" + MJ]), reserva=1.0)
        self.degrau("B2-2.1", "E = ½kA² + ½κA² = ½(k + κ)A² = 16,2 mJ")
        # a bancada solta e nasce o painel de E_κ(t) (a mola do meio guarda no máximo 1/9 de E): eixos e curva juntos, por cursor
        pk = PainelT(-7.0, -3.0, 0.5, cmu=1.0 / 10.8, st=0.5, L_=7.0, roty=None, marcas=())
        pk.remove(pk.eixos)
        pk.eixos = painel_eixos(-7.0, -3.0, 7.0, 1.5, hneg=0.0, rot_x="t", roty=None)
        for x_ in pk.eixos.get_family():
            x_._eixo = True
        pk.add(pk.eixos)
        fk = lambda t: 0.5 * KAP * (mov.f1(t) - mov.f2(t)) ** 2 / (0.5 * (KPAR + KAP) * A_CM ** 2)
        ck = pk.curva(fk, mov.tau, KM, w=2.8, n=800)
        r19 = tracejado((-7.0, -1.8), (0.0, -1.8), WH, 1.4, 0.7, dash=0.12)
        t19 = tx("1/9 DE E", -0.55, -1.55, size=17, cor=DIM, minimo=17.0)
        rKt = Fm([(r"E_\kappa", KM)], size=26, caneta=False).move_to(P3(-6.65, -1.25))
        for t_ in (t19, rKt):
            t_._coluna = False
        self.add(ck)
        mov.solta(Exato(nome="B2-2 exato 6/0 (solta depois do B2-2.1)"))
        self.palco("B2-2 Ek", self.t, self.t, 999.0, self.alvo / FPS - self.t)
        self.play(*E(pk, ritmo=0.3), *E(r19, ritmo=0.3), run_time=0.6)
        self.pena(t19, rKt, ritmo=0.4)

        # Gatilho 2 (B2-2.2)
        self.b()
        self.esc(col(1, [MEIO, K_, "(", x1_, "-", x2_, ")^2", "=", MEIO, K_, ("x_1^2", X1), "+", MEIO, K_, ("x_2^2", X2), "-", K_, x1_, x2_]))
        self.degrau("B2-2.2", "½κ(x₁ − x₂)² = ½κx₁² + ½κx₂² − κx₁x₂")
        # Gatilho 3 (B2-2.3): duas sublinhas, mesmo gatilho
        self.b()
        self.escs(col(2, ["E_1", "+", "E_2", "-", K_, x1_, x2_, "=", "E"]),
                  col(3, ["E_i", "=", MEIO, m_, ("v_i^2", VEL), "+", MEIO, "(", k_, "+", K_, ")", ("x_i^2", X)]))
        self.degrau("B2-2.3", "E₁ + E₂ − κx₁x₂ = E; Eᵢ = ½ m vᵢ² + ½ (k + κ) xᵢ² (exato)")
        # Gatilho 4 (B2-2.4)
        self.b()
        self.esc(col(4, [r"\langle", x1_, x2_, r"\rangle", "=", "0", ("@(QUADRATURA)", ANG)]))
        self.degrau("B2-2.4", "⟨x₁ x₂⟩ = 0")
        self.fim_ancora("12_B2-2_mola_do_meio")

    # ═══════════════════ B2-3 · O RITMO DA TROCA (alvo 13) ═══════════════════
    def b23(self):
        self.an("B2-3")
        ig = Exato(nome="B2-3 energias exatas")
        rel = Rel(self)
        sx = 7.0 / PAG23
        tauc = lambda: min(rel(), PAG23 - 0.1)
        pn = PainelPag(-7.0, -2.6, H23 + 0.3, st=sx, L_=7.0, pag=PAG23, hneg=0.0)
        c1 = pn.curva(lambda t: H23 * ig.e1(t), tauc, X1, w=3.2, sy=1.0, n=900)
        c2 = pn.curva(lambda t: H23 * ig.e2(t), tauc, X2, w=3.2, sy=1.0, n=900)
        lE = pn.curva(lambda t: H23 + 0 * np.asarray(t), tauc, WH, w=1.6, op=0.7, dash=0.16, sy=1.0)
        cur = cursor_v(pn.xt, tauc, -2.6, 1.0)
        rE = Fm(["E"], size=26, caneta=False).move_to(P3(-6.8, 1.45))
        r1 = Fm([("E_1", X1)], size=26, caneta=False).move_to(P3(-7 + TP * sx, -2.3))
        r2 = Fm([("E_2", X2)], size=26, caneta=False).move_to(P3(-7 + TV * sx, -2.3))
        for r_ in (rE, r1, r2):
            r_._coluna = False
        # eixo de 7 u fixo desde o início; E₁(t) e E₂(t) nascem com o cursor
        self.add(c1, c2, lE, cur)
        rel.liga()
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} painel de energia 0 → {PAG23:.0f} s (1×, 7 u fixos)")
        self.palco("B2-3 E1/E2", self.t, self.t, PAG23, self.alvo / FPS - self.t)
        self.titulo(TITULOS["B2-3"], rt=0.6, extra=(*E(pn, ritmo=0.3),))
        self.pena(rE, ritmo=0.4)

        # Gatilho 0 (B2-3.1)
        self.b()
        self.esc(col(1, [*W(r"\cos^2(\Delta\omega t/2)"), "=", MEIO, *W(r"(1+\cos \Delta\omega t)")]), rmax=4.0)
        self.degrau("B2-3.1", "cos²(Δωt/2) = ½(1 + cos Δωt)")
        # Gatilho 1 (B2-3.2): período da troca + chave violeta 2π/Δω de 0 a 13,31 s
        self.b()
        ch = chave_h(-7.0, -7.0 + TV * sx, -2.6 + H23 + 0.15, VEL, rot_=[r"2\pi/", dw_], size=26, para_baixo=False, w=2.2, h=0.12)
        ch[1]._coluna = False
        self.play(Create(ch[0]), run_time=0.6)
        self.pena(ch[1], ritmo=0.45)
        self.esc(col(2, ["@PERÍODO DA TROCA:", r"2\pi/", dw_]), rmax=4.0)
        self.degrau("B2-3.2", "período da troca 2π/Δω")
        if rel() > TP + 0.5:
            self.pena(r1, ritmo=0.4)
        # Gatilho 2 (B2-3.3)
        self.b()
        self.esc(col(3, [("f_{troca}", VEL), "=", dw_, r"/2\pi", "=", ("f_2", VEL), "-", ("f_1", VEL)]), rmax=4.0)
        self.degrau("B2-3.3", "f_troca = Δω/2π = f₂ − f₁")
        if r1 not in self.mobjects:
            self.pena(r1, ritmo=0.4)
        # Gatilho 3 (B2-3.4): mini-cartão ENSINO MÉDIO com ✓ na linha 3 (f_bat = f₂ − f₁)
        self.b()
        lin = linha([("f_{bat}", VEL), "=", ("f_2", VEL), "-", ("f_1", VEL)], size=26, caneta=False)
        card, chk = mini_em([lin], oks=(), novos=(0,))
        entra_card(self, card)
        self.play(Create(chk[0]), run_time=0.5)
        self.ponte_log("mini-cartão ENSINO MÉDIO: ✓ na linha 3 (f_bat = f₂ − f₁)")
        self.ate_t(self.t + 2.4)
        self.marca("13_B2-3_ritmo_troca")
        self.play(FadeOut(card), FadeOut(chk), run_time=0.45)
        self.remove(card, chk)
        if r2 not in self.mobjects and rel() > TV:
            self.pena(r2, ritmo=0.4)
        # Gatilho 4 (B2-3.5): o número da bancada (duas sublinhas)
        self.b()
        if r2 not in self.mobjects:
            self.ate_t(self.t + max(0.0, TV - rel()) + 0.2)
            self.pena(r2, ritmo=0.4)
        self.escs(col(4, ["@BANCADA:", ("f_2", VEL), "-", ("f_1", VEL), r"\approx 0{,}075" + HZ]),
                  col(5, "UMA TROCA A CADA 13,3 s"))
        self.degrau("B2-3.5", "f₂ − f₁ ≈ 0,075 Hz → uma troca a cada 13,3 s")
        self.ate_t(self.alvo / FPS - 0.6)
        self.fecha_ancora()
