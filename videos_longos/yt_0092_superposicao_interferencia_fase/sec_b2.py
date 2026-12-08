"""yt_0092 · PB2 = B2-1 a soma em cada ponto (alvos 07, 08) · B2-2 intensidade 4-3-2-1-0 (alvo 09) ·
B2-3 o mapa da cuba inteira e longe das fontes (alvos 10, 11)."""
from sec_b1 import *  # noqa: F401,F403
from sec_b1 import tabela_pronta, COL_B, GOX, GOY, GL, WG  # noqa: F401
from k92 import _base_y  # noqa: F401

DEX = 2 * math.pi / 3          # δ de exemplo (fasores e gráfico do B2-1)


class Losango(VGroup):
    """Fasores com losango, refeitos a cada quadro a partir de .d (δ); centro c, raio R."""

    def __init__(self, c, d=DEX, R=1.15):
        super().__init__()
        self.c, self.R = np.asarray(c, float), R
        self.d = ValueTracker(d)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        d = max(0.0, self.d.get_value())
        f = fasores_losango(self.c, d, R=self.R)
        if d < 0.25:
            f["arc"].set_stroke(opacity=0)
            f["ld"].set_opacity(0)
        s = f["s"]
        if np.linalg.norm(s - self.c) < 0.12:
            f["vr"].set_opacity(0)
            f["lr"].set_opacity(0)
        novo = VGroup(f["circ"], f["los"], f["v1"], f["v2"], f["vr"], f["arc"], f["ld"], f["la1"], f["la2"], f["lr"])
        if not self.submobjects:
            self.add(*novo.submobjects)
        else:
            for a, b in zip(self.submobjects, novo.submobjects):
                a.become(b)
        for x in self.get_family():
            x._coluna = False
        return self


class Fileira(VGroup):
    """Fileira de cinco boias numa linha: a soma é uma onda que anda (κ = 2π/1,9 u⁻¹, ω da tela), com envelope
    2A|cos(δ/2)| e δ crescendo de 0 a 2π ao longo da fileira. Cada boia sobe até o seu teto (régua âmbar)."""

    def __init__(self, cena, ox=-6.9, oy=1.75, L_=6.0, a=0.62):
        super().__init__()
        self._cn = (lambda c_: (lambda: c_))(cena)
        self.ox, self.oy, self.L, self.a = ox, oy, L_, a
        self.t0 = cena.tc()
        xs = np.linspace(0, L_, 400)
        env = a * 2 * np.abs(np.cos(np.pi * xs / L_))
        self.env = VGroup(pct(ox + xs, oy + env, X2, w=1.6, op=0.9, passo=0.08), pct(ox + xs, oy - env, X2, w=1.6, op=0.9, passo=0.08))
        self.eixo = seg((ox, oy), (ox + L_, oy), DIM, 1.2)
        self.onda = VMobject()
        self.xj = [L_ * (j + 0.5) / 5 for j in range(5)]
        self.reg = VGroup(*[seg((ox + x, oy - self.amp(x)), (ox + x, oy + self.amp(x)), ANG, 2.0, 0.8) for x in self.xj])
        self.bs = VGroup(*[Boia(np.array([ox + x, oy]), r=0.11) for x in self.xj])
        self.add(self.eixo, self.env, self.reg, self.onda, self.bs)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def amp(self, x):
        return self.a * 2 * abs(math.cos(math.pi * x / self.L))

    def y(self, x, t):
        return self.a * 2 * math.cos(math.pi * x / self.L) * math.cos(OMT * t - 2 * math.pi * x / 1.9)

    def atualiza(self):
        t = self._cn().tc() - self.t0
        xs = np.linspace(0, self.L, 360)
        self.onda.set_points_as_corners([P3(self.ox + x, self.oy + self.y(x, t)) for x in xs]).set_stroke(X, 4.0)
        self.onda.joint_type = LineJointType.ROUND
        for b, x in zip(self.bs, self.xj):
            b.move_to(P3(self.ox + x, self.oy + self.y(x, t)))
        return self


class PB2(C92P):
    ANTES = TIT["B1-2"]

    def corpo(self):
        self.tab, self.cel = tabela_pronta(["dr", "d"])
        self.add(self.tab)
        self.persiste(self.tab)
        self.b21()
        self.b22()
        self.b23()

    # ═══════════════════ B2-1 (alvos 07, 08) ═══════════════════
    def b21(self):
        self.an("B2-1")
        col = Col(self, COL_B)
        # B2-1.1 + p1 · y = y₁ + y₂ = A[cos(ωt − k r₁) + cos(ωt − k r₂)] ; gráfico com a soma
        L1a = col.lin([("y", X), ("=", WH), ("y_1", X1), ("+", WH), ("y_2", X2)])
        L1b = col.lin([("=A[\\cos(", X), om_, ("t-", X), kk_, r1_, (")+\\cos(", X), om_, ("t-", X), kk_, r2_, (")]", X)])
        self.b()
        ex = eixos(GOX, GOY, GL, 1.45, hneg=1.45, rx="t")
        guias = VGroup(*[tracejado((GOX, GOY + k), (GOX + GL, GOY + k), GEO, w=0.9, op=0.35, dash=0.06) for k in (-1, 1)])
        self.titulo_e(TIT["B2-1"], L1a, ritmo=0.6, extra=(Create(ex[0]), Create(ex[1]), Create(ex[2]), Create(guias)))
        self.rotulos(ex[3], ex[4], ritmo=0.25)
        cur = CursorT(self, 1.5, GL)
        c1 = Curva(lambda s: math.cos(WG * s), cur, GOX, GOY, 1, 1, GL, X1, w=2.2, op=0.85, rola=True)
        c2 = Curva(lambda s: math.cos(WG * s - DEX), cur, GOX, GOY, 1, 1, GL, X2, w=2.2, op=0.85, rola=True)
        cs = Curva(lambda s: math.cos(WG * s) + math.cos(WG * s - DEX), cur, GOX, GOY, 1, 1, GL, X, w=4.4, rola=True)
        self.add(c1, c2, cs)
        self.escs(L1b, rmax=1.3)
        self.degrau("B2-1.1", "y = y₁ + y₂ = A[cos(ωt − k r₁) + cos(ωt − k r₂)]; gráfico: soma laranja cheio sobre y₁, y₂")
        # B2-1.2 + p2 · identidade: soma → produto (TransformByGlyphMap)
        self.b()
        A2 = Fm([("\\cos a+\\cos b", WH)])
        L2 = Fm([("\\cos a+\\cos b=2\\cos\\frac{a-b}{2}\\cdot\\cos\\frac{a+b}{2}", WH)])
        col.poe(L2)
        poe(A2, L2.get_left()[0] * 0 + _base_y(L2) + BASE_DY, COLX)
        A2.shift(UP * (_base_y(L2) - _base_y(A2)))
        self.pena(A2, ritmo=0.7)
        pa = pares_auto(A2, L2)
        self.gm("soma→produto", A2, L2, pa, rt=1.4)
        self.degrau("B2-1.2", "cos a + cos b = 2cos((a−b)/2)·cos((a+b)/2) (glyph map da soma para o produto)")
        # B2-1.3 + p3 · metade da diferença e média
        L3a = col.lin([("\\frac{a-b}{2}", ANG), ("=", WH), ("\\frac{\\delta}{2}", ANG)])
        L3b = col.lin([("\\frac{a+b}{2}", VEL), ("=", WH), om_, ("t-", WH), kk_, ("\\frac{r_1+r_2}{2}", GEO)])
        self.b()
        gl = list(L2[0])
        xs_ = sorted(range(len(gl)), key=lambda i: gl[i].get_center()[0])
        fr = [i for i in xs_ if gl[i].get_center()[0] > gl[xs_[0]].get_center()[0]]
        # frações: glifos entre o 1º e o 2º "cos" do lado direito (a − b sobre 2) e depois do 2º (a + b sobre 2)
        meio = (L2.get_left()[0] + L2.get_right()[0]) / 2
        dif = [i for i in range(len(gl)) if L2.get_left()[0] + 0.62 * L2.width > gl[i].get_center()[0] > L2.get_left()[0] + 0.47 * L2.width]
        med = [i for i in range(len(gl)) if gl[i].get_center()[0] > L2.get_left()[0] + 0.82 * L2.width]
        self.play(*[gl[i].animate.set_color(ANG) for i in dif], *[gl[i].animate.set_color(VEL) for i in med], run_time=0.6)
        self.escs(L3a, L3b, rmax=1.3)
        self.degrau("B2-1.3", "(a − b)/2 = δ/2 · (a + b)/2 = ωt − k(r₁ + r₂)/2 (destaque âmbar e violeta)")
        # B2-1.4 + p4 · moldura y = 2A cos(δ/2)·cos(ωt − k r̄) ; AMPLITUDE 2A|cos(δ/2)| ; envelope no gráfico
        L4 = col.lin([("y=2A\\cos", X), ("\\frac{\\delta}{2}", ANG), ("\\cdot\\cos(", X), om_, ("t-", X), kk_, ("\\bar r", GEO), (")", X)])
        L4b = col.lin([("@AMPLITUDE: ", WH), ("2A\\,|\\cos", X), ("\\frac{\\delta}{2}", ANG), ("|", X)])
        self.b()
        self.escs(L4, rmax=1.3, reserva=1.6)
        mo = moldura(L4.get_left()[0] - 0.14, L4.get_bottom()[1] - 0.12, L4.get_right()[0] + 0.14, L4.get_top()[1] + 0.12)
        envy = 2 * math.cos(DEX / 2)
        env = VGroup(tracejado((GOX, GOY + envy), (GOX + GL, GOY + envy), X2, w=1.8, op=0.9, dash=0.10),
                     tracejado((GOX, GOY - envy), (GOX + GL, GOY - envy), X2, w=1.8, op=0.9, dash=0.10))
        self.play(Create(mo), Create(env[0]), Create(env[1]), run_time=0.7)
        self.escs(L4b, rmax=1.3)
        self.remove(mo)
        L4.add(mo)                      # a moldura sobe e sai junto com a linha na rolagem
        self.degrau("B2-1.4", "moldura y = 2A cos(δ/2) cos(ωt − k r̄); AMPLITUDE 2A|cos(δ/2)|; envelope tracejado ±2A cos(δ/2)")
        # p8 · fileira de cinco boias (uma onda que anda, cada boia com o seu teto)
        self.b()
        fil = Fileira(self)
        lfil = rmix([("@ENVELOPE ", X2), (r"2A\,|\cos(\delta/2)|", X2), ("@ · ", GEO), dl_, ("@ CRESCE AO LONGO DA FILEIRA", GEO)], -6.9, 3.12, tsize=13.0, ha="left", leg_=True)
        self.play(Create(fil.eixo), *[Create(m) for m in fil.env], run_time=0.8)
        self.add(fil)
        self.play(*[GrowFromCenter(b) for b in fil.bs], *[Create(r) for r in fil.reg], run_time=0.7)
        self.rotulos(lfil, ritmo=0.3)
        self.degrau("B2-1.p8", "fileira de cinco boias: onda que anda, alturas 2A|cos(δ/2)| (δ de 0 a 2π)")
        self.ate_t(self.t + 5.0)
        self.marca("08_B2-1_fileira_de_boias")
        # B2-1.5 + p5 · ponteiros e losango ; A_res² = 2A²(1 + cos δ) = 4A²cos²(δ/2)
        L5 = col.lin([(r"A_{\mathrm{res}}^2", X), ("=2A^2(1+\\cos", WH), dl_, (")=4A^2\\cos^2", WH), ("\\frac{\\delta}{2}", ANG)])
        self.b()
        fil.clear_updaters()
        self.sai(fil, lfil, rt=0.4)
        los = Losango(np.array([-4.4, 1.2]), R=1.0)
        self.play(*[Create(m) for m in los.submobjects[:6]], run_time=0.9)
        self.add(los)
        self.escs(L5, rmax=1.3)
        self.degrau("B2-1.5", "ponteiros iguais separados por δ = 2π/3; losango; A_res² = 2A²(1 + cos δ) = 4A²cos²(δ/2)")
        # B2-1.6 + p6 · δ = 0 → 2A ; δ = π → 0
        L6 = col.lin([dl_, (r"=0\ \to\ 2A\qquad", WH), dl_, (r"=\pi\ \to\ 0", WH)])
        self.b()
        self.play(los.d.animate.set_value(0.0), run_time=1.2)
        self.wait(0.5)
        self.play(los.d.animate.set_value(math.pi), run_time=1.6)
        self.wait(0.5)
        self.play(los.d.animate.set_value(DEX), run_time=0.9)
        self.escs(L6, rmax=1.3)
        self.degrau("B2-1.6", "δ = 0 → 2A (ponteiros coincidem) · δ = π → 0 (opostos)")
        # B2-1.7 + p7 · coluna 2A cos(δ/2) da tabela, com as contas
        P7a = [(r"2\cdot 4{,}0\cdot\cos 0=", WH), ("8{,}0", X), (r"\qquad 2\cdot 4{,}0\cdot\cos\tfrac{\pi}{6}=", WH), ("6{,}9", X)]
        P7b = [(r"2\cdot 4{,}0\cdot\cos\tfrac{\pi}{4}=", WH), ("5{,}7", X), (r"\qquad 2\cdot 4{,}0\cdot\cos\tfrac{\pi}{3}=", WH), ("4{,}0", X)]
        P7c = [(r"2\cdot 4{,}0\cdot\cos\tfrac{\pi}{2}=", WH), ("0", X)]
        L7a, L7b, L7c = col.lin(P7a), col.lin(P7b), col.lin(P7c)
        self.b()
        ha = tab_cab("a")
        ca = [tab_cel("a", i) for i in range(5)]
        self.rotulos(ha, ritmo=0.35)
        r_ = self.ritmo_ate(L7a, L7b, L7c, extra_t=3.0, rmax=1.0)
        self.pena(L7a, ritmo=r_)
        self.rotulos(ca[0], ca[1], ritmo=0.4)
        self.pena(L7b, ritmo=r_)
        self.rotulos(ca[2], ca[3], ritmo=0.4)
        self.pena(L7c, ritmo=r_)
        self.rotulos(ca[4], ritmo=0.4)
        self.degrau("B2-1.7", "2·4,0·cos(δ/2): 8,0 · 6,9 · 5,7 · 4,0 · 0 mm na coluna e na tabela")
        # p7 · repara na quarta linha (2,0 cm → 4,0 mm = uma fonte só)
        self.b()
        hl = RoundedRectangle(corner_radius=0.08, width=6.8, height=0.46).move_to(P3(3.95, TAB_Y[3])).set_stroke(ANG, 2.0).set_fill(ANG, 0.10)
        hl.set_z_index(-1)
        self.play(Create(hl), run_time=0.6)
        self.degrau("B2-1.p7", "quarta linha em âmbar: Δr = 2,0 cm → 4,0 mm (igual a uma fonte só)")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("07_B2-1_soma_produto")
        self.sai(hl, rt=0.3)
        self.cel["a"] = ca
        self.tab.add(ha, *ca)
        self.fecha_ancora(keep=(self.tab,))

    # ═══════════════════ B2-2 (alvo 09) ═══════════════════
    def b22(self):
        self.an("B2-2")
        col = Col(self, COL_B)
        BX0, BY0, BW, BH = -6.6, -3.1, 1.0, 0.42
        def barra(i, v):
            r = Rectangle(width=0.56, height=max(0.02, BH * v)).set_stroke(CI, 1.2).set_fill(CI, 0.8)
            r.move_to(P3(BX0 + BW * i, BY0 + BH * v / 2))
            return r
        eixo_b = seg((BX0 - 0.5, BY0), (BX0 + 4.6, BY0), DIM, 1.5)
        lbx = VGroup(*[tx(s, BX0 + BW * i, BY0 - 0.25, size=13, cor=GEO) for i, s in enumerate(["0", "1,0", "1,5", "2,0", "3,0"])])
        ltb = rmix([(r"I/I_0", CI), ("@ PARA CADA Δr (cm)", GEO)], BX0 - 0.5, BY0 + 2.15, tsize=13.0, ha="left", leg_=True)
        # B2-2.1 + p1 · I = I₀(2cos(δ/2))² = 4I₀cos²(δ/2)
        L1 = col.lin([II, ("=", WH), I0, ("(2\\cos", WH), ("\\frac{\\delta}{2}", ANG), (")^2=4", WH), I0, ("\\cos^2", WH), ("\\frac{\\delta}{2}", ANG)])
        self.b()
        esc = BoiasEscada(self, [BX0 + BW * i for i in range(5)], -0.55)
        lesc = rmix([("@AS CINCO BOIAS DA TABELA (8,0 · 6,9 · 5,7 · 4,0 · 0 mm)", GEO)], BX0 - 0.5, -0.05, tsize=12.5, ha="left", leg_=True)
        self.titulo_e(TIT["B2-2"], L1, ritmo=0.7, extra=(Create(eixo_b), Create(esc.agua), *[Create(r) for r in esc.reg]))
        self.add(esc)
        self.rotulos(lesc, ritmo=0.2)
        self.rotulos(*lbx, ltb, ritmo=0.25)
        self.degrau("B2-2.1", "I ∝ A² ⇒ I = I₀(2cos(δ/2))² = 4I₀cos²(δ/2)")
        # B2-2.2 + p2 · δ = 0 e δ = π/3
        P2a = [dl_, (r"=0:\ 4\cdot 1=", WH), ("4", CI)]
        P2b = [dl_, (r"=\pi/3:\ 4\cdot(\tfrac{\sqrt3}{2})^2=4\cdot\tfrac34=", WH), ("3", CI)]
        L2a, L2b = col.lin(P2a), col.lin(P2b)
        self.b()
        bs = [barra(i, v) for i, v in enumerate([4, 3, 2, 1, 0])]
        lv = [tx(str(v), BX0 + BW * i, BY0 + BH * v + 0.22, size=15, cor=CI) for i, v in enumerate([4, 3, 2, 1, 0])]
        r_ = self.ritmo_ate(L2a, L2b, extra_t=1.6, rmax=1.2)
        self.pena(L2a, ritmo=r_)
        self.play(GrowFromEdge(bs[0], DOWN), run_time=0.5)
        self.rotulos(lv[0], ritmo=0.4)
        self.pena(L2b, ritmo=r_)
        self.play(GrowFromEdge(bs[1], DOWN), run_time=0.5)
        self.rotulos(lv[1], ritmo=0.4)
        self.degrau("B2-2.2", "δ = 0: 4·1 = 4 · δ = π/3: 4·(√3/2)² = 4·¾ = 3; barras crescem")
        # B2-2.3 + p3 · π/2 · 2π/3 · π
        P3a = [dl_, (r"=\pi/2:\ 4\cdot(\tfrac{\sqrt2}{2})^2=4\cdot\tfrac12=", WH), ("2", CI)]
        P3b = [dl_, (r"=2\pi/3:\ 4\cdot(\tfrac12)^2=4\cdot\tfrac14=", WH), ("1", CI)]
        P3c = [dl_, (r"=\pi:\ 4\cdot 0=", WH), ("0", CI)]
        L3a, L3b, L3c = col.lin(P3a), col.lin(P3b), col.lin(P3c)
        self.b()
        r_ = self.ritmo_ate(L3a, L3b, L3c, extra_t=1.2, rmin=0.3, rmax=1.0)
        for L_, i in ((L3a, 2), (L3b, 3), (L3c, 4)):
            self.pena(L_, ritmo=r_)
            self.play(GrowFromEdge(bs[i], DOWN), run_time=0.3) if i < 4 else None
        self.rotulos(lv[2], lv[3], lv[4], ritmo=0.3)
        self.degrau("B2-2.3", "π/2: 4·½ = 2 · 2π/3: 4·¼ = 1 · π: 4·0 = 0")
        # B2-2.4 + p4 · 4ª coluna I/I₀ (valores voam das contas) e moldura ciano do 4 e do 0
        self.b()
        hi = tab_cab("I")
        ci = [tab_cel("I", i) for i in range(5)]
        self.rotulos(hi, ritmo=0.3)
        fontes_ = [(L2a, P2a), (L2b, P2b), (L3a, P3a), (L3b, P3b), (L3c, P3c)]
        for i, (L_, P_) in enumerate(fontes_):
            src = VGroup(*[L_[0][j] for j in ii(P_, len(P_) - 1)]) if L_ in self.mobjects else lv[i]
            self.voa(src, ci[i], rt=0.5, arco=-0.35, nota=f"I/I₀ = {TAB_VAL['I'][i]} da coluna para a tabela")
        m4 = SurroundingRectangle(ci[0], buff=0.09, corner_radius=0.06).set_stroke(CI, 2.2)
        m0 = SurroundingRectangle(ci[4], buff=0.09, corner_radius=0.06).set_stroke(CI, 2.2)
        self.play(Create(m4), Create(m0), run_time=0.6)
        self.degrau("B2-2.4", "coluna I/I₀ = 4 · 3 · 2 · 1 · 0 (voo da coluna) com moldura ciano no 4 e no 0")
        # B2-2.5 + p5 · cartão volta com ✓ ; Δr = nλ ⇒ cos²(nπ) = 1 ⇒ 4I₀ ; (n+½)λ ⇒ 0
        P5a = [DR, ("=n", WH), la_, (r"\Rightarrow\cos^2(n\pi)=1\Rightarrow 4", WH), I0]
        P5b = [DR, (r"=(n+\tfrac12)", WH), la_, (r"\Rightarrow\cos^2((n+\tfrac12)\pi)=0", WH)]
        L5a, L5b = col.lin(P5a), col.lin(P5b)
        self.b()
        cd = cartao(-7.2, 3.15, k=0.8)
        self.play(DrawBorderThenFill(cd["box"]), run_time=0.6)
        self.rotulos(cd["tit"], cd["l1a"], cd["l1b"], cd["l2a"], cd["l2b"], ritmo=0.22)
        self.play(Create(cd["chk1"]), Create(cd["chk2"]), run_time=0.6)
        frase = txt("É A MESMA REGRA, AGORA COM A CONTA INTEIRA", 15.0, TURQ, up=False)
        poe_em(frase, -7.1, 0.35, "left")
        frase._coluna = False
        self.rotulos(frase, ritmo=0.3)
        self.ponte_log("cartão ENSINO MÉDIO volta com ✓ (2ª menção)")
        self.escs(L5a, L5b, rmax=1.2)
        self.degrau("B2-2.5", "Δr = nλ ⇒ cos²(nπ) = 1 ⇒ 4I₀ · Δr = (n + ½)λ ⇒ cos²((n + ½)π) = 0; cartão com ✓")
        # p6 · tudo o que existe entre o máximo e o zero (realce das linhas do meio)
        self.b()
        rm = RoundedRectangle(corner_radius=0.08, width=0.9, height=1.48).move_to(P3(TAB_X["I"], TAB_Y[2])).set_stroke(CI, 1.4, 0.8).set_fill(CI, 0.14)
        rb = RoundedRectangle(corner_radius=0.08, width=3.0, height=1.75).move_to(P3(BX0 + 2.0, BY0 + 0.9)).set_stroke(CI, 1.2, 0.6).set_fill(CI, 0.06)
        rm.set_z_index(-1)
        rb.set_z_index(-1)
        self.play(FadeIn(rm), FadeIn(rb), run_time=0.7)
        self.degrau("B2-2.p6", "realce do meio da escada (3, 2, 1)")
        # p7 · o máximo é quatro: a moldura do 4 pisca uma vez (só a cor)
        self.b()
        self.play(ci[0].animate.set_color(WH), m4.animate.set_stroke(WH, 3.0), run_time=0.35)
        self.play(ci[0].animate.set_color(CI), m4.animate.set_stroke(CI, 2.2), run_time=0.45)
        self.degrau("B2-2.p7", "o 4 pisca uma vez (cor)")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("09_B2-2_intensidade_escada")
        self.fecha_ancora(keep=())

    # ═══════════════════ B2-3 (alvos 10, 11) ═══════════════════
    def b23(self):
        self.an("B2-3")
        col = Col(self, LIN)
        fontes = [(F1, 0.0, 1.0), (F2, 0.0, 1.0)]
        cx = borda_cuba()
        mapa = Mapa(0.0)
        agua = Agua(self, fontes, w=1.5, op=0.3)
        p1, p2 = pino(F1, "F_1"), pino(F2, "F_2")
        bar, lbar = barra_escala()
        # p1 · o mapa nasce por cursor das fontes para fora
        self.b()
        self.add(mapa)
        self.titulo(TIT["B2-3"], rt=0.8, extra=(DrawBorderThenFill(cx), GrowFromCenter(p1[1]), GrowFromCenter(p2[1]), Create(p1[0]), Create(p2[0]),
                                                 mapa.nasce(rt=3.2)))
        self.rotulos(p1[2], p2[2], ritmo=0.3)
        self.degrau("B2-3.p1", "mapa de intensidade 4cos²(kΔr/2) nasce por cursor das fontes para fora")
        # p1 (2) · cada ponto tem a sua intensidade, de 0 a 4 (barra fina de escala)
        self.b()
        self.play(FadeIn(bar), run_time=0.5)
        self.rotulos(*lbar, ritmo=0.3)
        lg = legenda("MAPA RELATIVO: CLARO = 4 · ESCURO = 0 · CRISTAS ANDANDO POR CIMA", -7.2, -3.52)
        self.add(agua)
        self.play(agua.al.animate.set_value(1.0), run_time=0.8)
        self.rotulos(lg, ritmo=0.3)
        self.degrau("B2-3.p1b", "barra de escala I/I₀ 0 → 4 à direita da cuba")
        # B2-3.1 + p2 · hipérboles
        L1a = col.lin([DR, ("@ = CONST → HIPÉRBOLE", WH)])
        L1b = col.lin([("@→ MESMA FASE → MESMA INTENSIDADE", WH)])
        self.b()
        zeros = hip_familia([1.0, -1.0, 3.0, -3.0], GEO, 1.8, 0.95, (0.12, 0.08))
        maxs = hip_familia([0.0, 2.0, -2.0], WH, 1.0, 0.45, (0.07, 0.07))
        self.add(*zeros, *maxs)
        self.play(*[m.fr.animate(rate_func=linear).set_value(1.0) for m in zeros + maxs], run_time=3.0)
        self.escs(L1a, L1b, rmax=1.3)
        self.degrau("B2-3.1", "Δr = const → hipérbole; tracejadas GEO Δr = ±3,0 e ±9,0 cm (zeros), finas brancas 0, ±6,0 cm (máximos)")
        # p7 · alto-falantes (~8 s)
        self.b()
        caixa = RoundedRectangle(corner_radius=0.1, width=6.6, height=1.7).move_to(P3(3.95, -2.45)).set_stroke(GEO, 1.2).set_fill("#07161F", 0.92)
        fa = alto_falante(1.15, -2.15, nome="A")
        fb = alto_falante(1.15, -2.95 + 0.2, nome=None)
        fa = alto_falante(1.05, -2.05)
        fb = alto_falante(1.05, -2.85)
        la = rotulo_mu([(r"\mathrm{A}", WH)], 0.72, -2.05, size=22)
        lb_ = rotulo_mu([(r"\mathrm{B}", WH)], 0.72, -2.85, size=22)
        ondas = VGroup(*[Arc(radius=r, start_angle=-0.5, angle=1.0, arc_center=P3(1.45, -2.45)).set_stroke(GEO, 1.4, 0.6) for r in (0.35, 0.6, 0.85)])
        t1 = txt("QUINHENTOS HERTZ: SOMBRA", 17.6, WH, up=False)
        t2 = txt("MIL HERTZ: FORTE", 17.6, CI, up=False)
        poe_em(t1, 2.65, -2.25, "left")
        poe_em(t2, 2.65, -2.85, "left")
        for m in (t1, t2):
            m._coluna = False
        self.play(DrawBorderThenFill(caixa), *[Create(m) for m in (*fa, *fb)], run_time=0.7)
        self.play(*[Create(o) for o in ondas], run_time=0.5)
        self.rotulos(la, lb_, t1, t2, ritmo=0.3)
        self.degrau("B2-3.p7", "dois alto-falantes A e B: quinhentos hertz sombra · mil hertz forte (≈ 8 s)")
        self.wait(5.0)
        self.sai(caixa, fa, fb, la, lb_, ondas, t1, t2, rt=0.4)
        # p3 · as três boias do começo
        self.b()
        boias = {q: Boia(BOIAS[q], yfun=(lambda q_: (lambda: y_ponto(BOIAS[q_], self.tc(), fontes) / 2))(q)) for q in "QRP"}
        rb = {q: rot_boia(q, v) for q, v in (("Q", "4"), ("R", "1"), ("P", "0"))}
        self.play(*[GrowFromCenter(b) for b in boias.values()], run_time=0.6)
        self.rotulos(*rb.values(), ritmo=0.3)
        for q in "QRP":
            print(f"[mapa] {q} I/I₀ = {mapa.valor(BOIAS[q]):.4f}")
        self.degrau("B2-3.p3", "boias Q 4, R 1, P 0 sobre o mapa (valores exatos do mapa: ver [mapa])")
        # B2-3.2 + p3 · Q: Δr = 0 → 4I₀ · R: 2,0 cm → I₀ · P: 3,0 cm → 0 (2,0 e 3,0 voam das pílulas da cuba)
        self.b()
        pR = Fm([("R:\\ ", ANG), (r"17{,}0-15{,}0=", GEO), ("2{,}0", GEO), (r"\ \mathrm{cm}", GEO)], size=22, caneta=True)
        pP = Fm([("P:\\ ", ANG), (r"18{,}0-15{,}0=", GEO), ("3{,}0", GEO), (r"\ \mathrm{cm}", GEO)], size=22, caneta=True)
        poe_em(pR, -4.0, -0.35, "center")
        poe_em(pP, -4.0, -0.95, "center")
        fundos = VGroup(*[RoundedRectangle(corner_radius=0.1, width=m.width + 0.3, height=m.height + 0.2).move_to(m).set_fill("#06161F", 0.85).set_stroke(GEO, 0.8, 0.5) for m in (pR, pP)])
        for m in (pR, pP):
            m._coluna = False
        self.play(FadeIn(fundos), run_time=0.3)
        self.rotulos(pR, pP, ritmo=0.3)
        P2a = [("Q:\\ ", ANG), DR, (r"=0\ \to\ 4", WH), I0]
        P2b = [("R:\\ ", ANG), DR, ("=", WH), ("2{,}0", WH), (r"\ \mathrm{cm}\ \to\ ", WH), I0]
        P2c = [("P:\\ ", ANG), DR, ("=", WH), ("3{,}0", WH), (r"\ \mathrm{cm}\ \to\ 0", WH)]
        L2a, L2b, L2c = col.lin(P2a), col.lin(P2b), col.lin(P2c)
        r_ = self.ritmo_ate(L2a, L2b, L2c, extra_t=1.4, rmax=1.2)
        self.pena(L2a, ritmo=r_)
        ig = lambda m, P_, k: VGroup(*[m[0][j] for j in ii(P_, k, size=22 if m in (pR, pP) else M_COL)])
        self.escreve(L2b, voos=[(VGroup(*[pR[0][j] for j in ii([("R:\\ ", 0), (r"17{,}0-15{,}0=", 0), ("2{,}0", 0)], 2, size=22)]), ii(P2b, 3))], ritmo=r_, nota="2,0 cm da cuba")
        self.escreve(L2c, voos=[(VGroup(*[pP[0][j] for j in ii([("P:\\ ", 0), (r"18{,}0-15{,}0=", 0), ("3{,}0", 0)], 2, size=22)]), ii(P2c, 3))], ritmo=r_, nota="3,0 cm da cuba")
        self.degrau("B2-3.2", "Q: Δr = 0 → 4I₀ · R: Δr = 2,0 cm → I₀ · P: Δr = 3,0 cm → 0")
        self.ate_t(self.tb() - 1.0)
        self.marca("10_B2-3_mapa_da_cuba")
        # B2-3.3 + p4 · longe: Δr ≈ d sen θ ; máximos 0°, 30°
        L3a = col.lin([("@LONGE: ", WH), DR, (r"\approx ", WH), ("d", GEO), (r"\,\mathrm{sen}\,", WH), (r"\theta", ANG), (r"\qquad ", WH), ("d", GEO), ("=2", WH), la_])
        L3b = col.lin([("d", GEO), (r"\,\mathrm{sen}\,", WH), (r"\theta", ANG), ("=n", WH), la_, (r"\to\mathrm{sen}\,", WH), (r"\theta", ANG), (r"=n/2\to 0^\circ,\ 30^\circ", CI)])
        self.b()
        cc = np.array([-4.0, -2.8])
        RR = 3.3
        for z in zeros + maxs:
            z.clear_updaters()
        self.sai(*zeros, *maxs, *boias.values(), *rb.values(), pR, pP, fundos, lg, rt=0.4)
        self.titulo(TIT["B2-3b"], rt=0.6, extra=(mapa.al.animate.set_value(0.35),))
        semi = Arc(radius=RR, start_angle=0, angle=math.pi, arc_center=P3(*cc)).set_stroke(GEO, 1.6)

        def raio(deg, mx):
            a = math.radians(90 - deg)
            p = polar(cc, a, RR)
            return seg(cc, p, CI, 3.0) if mx else tracejado(cc, p, GEO, w=1.6, op=0.95, dash=0.12)

        def rotang(deg, cor):
            p = polar(cc, math.radians(90 - deg), RR + 0.36)
            t = txt(f"{deg:g}°".replace(".", ","), 14.5, cor, up=False).move_to(P3(*p))
            t._coluna = False
            return t
        rmax_ = VGroup(raio(0, 1), raio(30, 1), raio(-30, 1))
        chd = VGroup(seg((F1[0], -3.12), (F2[0], -3.12), GEO, 1.6), seg((F1[0], -3.02), (F1[0], -3.22), GEO, 1.6), seg((F2[0], -3.02), (F2[0], -3.22), GEO, 1.6))
        ld = rotulo_mu([("d", GEO), (r"=12\ \mathrm{cm}=2", GEO), la_], -4.0, -3.38, size=22)
        self.play(Create(semi), Create(chd), run_time=0.8)
        self.rotulos(ld, ritmo=0.3)
        self.play(*[Create(r) for r in rmax_], run_time=0.8)
        self.rotulos(rotang(0, CI), rotang(30, CI), ritmo=0.3)
        self.escs(L3a, L3b, rmax=1.3)
        self.degrau("B2-3.3", "longe: Δr ≈ d sen θ (d = 2λ); d sen θ = nλ → sen θ = n/2 → 0°, 30° (raios ciano sobre o mapa esmaecido)")
        # B2-3.4 + p5 · zeros 14,5° e 48,6°
        L4 = col.lin([("d", GEO), (r"\,\mathrm{sen}\,", WH), (r"\theta", ANG), (r"=(n+\tfrac12)", WH), la_, (r"\to\mathrm{sen}\,", WH), (r"\theta", ANG),
                      (r"=\tfrac14,\tfrac34\to 14{,}5^\circ,\ 48{,}6^\circ", GEO)])
        self.b()
        rz = VGroup(raio(14.48, 0), raio(-14.48, 0), raio(48.59, 0), raio(-48.59, 0))
        self.play(*[Create(r) for r in rz], run_time=0.8)
        self.rotulos(rotang(14.5, GEO), rotang(48.6, GEO), ritmo=0.3)
        self.escs(L4, rmax=1.3)
        self.degrau("B2-3.4", "d sen θ = (n + ½)λ → sen θ = ¼, ¾ → 14,5°, 48,6° (tracejados)")
        # p6 · Young, 1802 (retrato em uma linha)
        self.b()
        self.sai(*col.items[:5], rt=0.4)
        yx, yy = 1.0, 1.9
        luz = Dot(P3(yx, yy), radius=0.07, color=WH)
        ant = VGroup(seg((yx + 1.2, yy + 0.9), (yx + 1.2, yy + 0.22), GEO, 2.4), seg((yx + 1.2, yy + 0.12), (yx + 1.2, yy - 0.12), GEO, 2.4),
                     seg((yx + 1.2, yy - 0.22), (yx + 1.2, yy - 0.9), GEO, 2.4))
        tela_ = VGroup(*[Rectangle(width=0.12, height=0.16).move_to(P3(yx + 3.4, yy + 0.8 - 0.16 * j)).set_stroke(width=0)
                         .set_fill(CI, 0.9 * math.cos(math.pi * (j - 5) / 3.4) ** 2 + 0.05) for j in range(11)])
        fe = VGroup(*[Arc(radius=r, start_angle=-0.7, angle=1.4, arc_center=P3(yx + 1.2, yy + s_ * 0.17)).set_stroke(X, 1.2, 0.55) for r in (0.5, 0.95, 1.4, 1.85) for s_ in (1, -1)])
        ty = txt("THOMAS YOUNG, 1802: LUZ EM DUAS FENDAS → A LUZ É UMA ONDA", 15.0, WH, up=False)
        poe_em(ty, 0.6, 0.55, "left")
        ty._coluna = False
        self.play(GrowFromCenter(luz), *[Create(a) for a in ant], run_time=0.6)
        self.play(*[Create(a) for a in fe], run_time=0.8)
        self.play(LaggedStart(*[GrowFromCenter(r) for r in tela_], lag_ratio=0.06), run_time=0.8)
        self.rotulos(ty, ritmo=0.3)
        self.degrau("B2-3.p6", "retrato de Young: fonte, duas fendas, faixas claras e escuras; uma linha de texto")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("11_B2-3_longe_das_fontes")
        self.fecha_ancora(keep=())
