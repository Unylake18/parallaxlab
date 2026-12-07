"""yt_0092 · PS = S1 síntese (alvo 16): a cuba Three.js do gancho volta, sobe até a vista de cima exata e a água vira o
mapa de intensidade (troca exata para o mapa 2D do Manim) · S2 prévia dos batimentos e CTA (alvo 17)."""
from cuba3d import *  # noqa: F401,F403
from sec_h import EL1


class PS(C92P):
    ANTES = TIT["B4-2"]

    def corpo(self):
        self.s1()
        self.s2()

    # ═══════════════════ S1 (alvo 16) ═══════════════════
    def s1(self):
        self.an("S1")
        t0 = self.tc()
        est = {"Tsobe": None}
        DUR = 4.5

        def prog():
            if est["Tsobe"] is None:
                return 0.0
            return min(1.0, max(0.0, (self.tc() - est["Tsobe"]) / DUR))

        def spec():
            p = prog()
            mix = suave((p - 0.55) / 0.45)
            return {"t": round(self.tc() - t0, 4), "cam": camera_s1(round(p, 4), EL1), "mix": round(mix, 3)}
        cam3 = Cuba3D(self, spec)
        fontes = [(F1, 0.0, 1.0), (F2, 0.0, 1.0)]
        vals = {"Q": "4", "R": "1", "P": "0"}

        def pt(q):
            p = BOIAS[q]
            s = spec()
            return proj(s["cam"], p[0], h_agua(p, self.tc() - t0) * (1 - s["mix"]), -p[1])
        off = {"Q": (0.67, 0.0), "R": (0.0, 0.40), "P": (-0.67, 0.0)}
        rots = {}
        for q in "QRP":
            m = txt(f"{q} {vals[q]}", 17.0, ANG, up=False)
            m._coluna = False
            m.add_updater((lambda q_: (lambda mm: mm.move_to(P3(*(pt(q_) + np.array(off[q_]))))))(q))
            rots[q] = m
        # S1.1 + p1 · as três boias com os números (3D) e as três linhas
        Ys = [-1.35, -1.85, -2.35]
        PQ = [[("Q:\\ ", ANG), DR, (r"=0\Rightarrow 4", WH)], [("R:\\ ", ANG), DR, (r"=2{,}0\ \mathrm{cm}\Rightarrow 1", WH)],
              [("P:\\ ", ANG), DR, (r"=3{,}0\ \mathrm{cm}\Rightarrow 0", WH)]]
        Lq = [poe(linha(p), y) for p, y in zip(PQ, Ys)]
        self.b()
        self.add(cam3)
        est["Tsobe"] = self.tc()
        self.titulo(TIT["S1"], rt=0.8, extra=(cam3.al.animate.set_value(1.0),))
        est["Tsobe"] = self.tc()
        self.rotulos(*rots.values(), ritmo=0.3)
        self.ate_t(est["Tsobe"] + 3.3)              # a coluna só entra quando a cuba já saiu da direita da tela
        self.escs(*Lq, rmax=0.6, rmin=0.2, reserva=1.1)
        self.degrau("S1.1", "a cuba do gancho volta (Three.js); Q 4, R 1, P 0; câmera sobe à vista de cima e a água vira o mapa")
        self.ate_t(min(est["Tsobe"] + DUR + 0.05, self.tb() - 0.85))
        # troca exata 3D → mapa 2D (vista de cima afim e exata: cantos em (−7,2; −3,4) e (−0,8; 3,3))
        cx = borda_cuba()
        cx.set_fill(opacity=0)
        mapa = Mapa(0.0)
        mapa.R.set_value(9.5)
        agua = Agua(self, fontes, w=1.5, op=0.3)
        boias = {q: Boia(BOIAS[q], yfun=(lambda q_: (lambda: y_ponto(BOIAS[q_], self.tc(), fontes) / 2))(q)) for q in "QRP"}
        self.add(mapa, cx)
        for q in "QRP":
            rots[q].clear_updaters()
        self.play(cam3.al.animate.set_value(0.0), FadeIn(agua), *[GrowFromCenter(b) for b in boias.values()], run_time=0.8)
        self.remove(cam3)
        print(f"[s1] troca 3D → 2D em {self.t:.2f} s")
        # S1.2 + p2 · δ = 2πΔr/λ
        L2 = poe(linha([dl_, ("=2", ANG), (r"\pi", ANG), DR, ("/", ANG), la_]), 2.5)
        self.linha_b(L2, rmax=1.1)
        self.degrau("S1.2", "δ = 2πΔr/λ")
        # S1.3 + p3 · A_res e I
        L3a = poe(linha([ARES, ("=2A\\left|\\cos", X), ("\\frac{\\delta}{2}", ANG), ("\\right|", X)]), 1.6)
        L3b = poe(linha([II, ("=4", WH), I0, ("\\cos^2", WH), ("\\frac{\\delta}{2}", ANG)]), 0.7)
        self.b()
        self.escs(L3a, L3b, rmax=1.1, reserva=1.4)
        g = VGroup(L2, L3a, L3b)
        x0, x1 = g.get_left()[0] - 0.2, max(g.get_right()[0], 4.6) + 0.25
        y0, y1 = g.get_bottom()[1] - 0.18, g.get_top()[1] + 0.18
        md = VGroup(moldura(x0, y0, x1, y1, cor=MOLD, w=2.0), moldura(x0 - 0.08, y0 - 0.08, x1 + 0.08, y1 + 0.08, cor=MOLD, w=1.2).set_stroke(opacity=0.6))
        self.play(Create(md), run_time=0.7)
        self.degrau("S1.3", "A_res = 2A|cos(δ/2)| · I = 4I₀cos²(δ/2); moldura dupla")
        # S1.4 + p4 · ⟨I⟩ = I₁ + I₂ (faixa)
        L4 = poe(linha([(r"\langle I\rangle", CI), ("=", WH), ("I_1", CI), ("+", WH), ("I_2", CI)]), -0.32)
        self.b()
        fx = Rectangle(width=6.9, height=0.58).move_to(P3(0.6 + 3.45, -0.32 + 0.02)).set_stroke(CI, 1.2, 0.7).set_fill(CI, 0.10)
        fx.set_z_index(-1)
        self.play(FadeIn(fx), run_time=0.4)
        self.escs(L4, rmax=1.1)
        self.degrau("S1.4", "⟨I⟩ = I₁ + I₂ (faixa ciano)")
        # p5 · faixa do mínimo diferente de zero
        self.b()
        f5 = rmix([("@AMPLITUDES DIFERENTES: O MÍNIMO NÃO É ZERO", GEO)], COLX, -2.88, tsize=15.0, ha="left")
        self.rotulos(f5, ritmo=0.3)
        self.degrau("S1.p5", "faixa: amplitudes diferentes, o mínimo não é zero")
        # p6 · frase final
        self.b()
        f6 = txt("QUEM MANDA É A DIFERENÇA DE FASE", 20.5, WH, up=False)
        poe_em(f6, COLX, -3.40, "left")
        f6._coluna = False
        self.rotulos(f6, ritmo=0.35)
        self.degrau("S1.p6", "quem manda é a diferença de fase")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("16_S1_sintese")
        self.fecha_ancora(keep=())

    # ═══════════════════ S2 (alvo 17) ═══════════════════
    def s2(self):
        self.an("S2")
        rect = (-7.2, 0.25, -0.8, 3.3)
        G1, G2 = np.array([-6.0, 0.5]), np.array([-2.0, 0.5])
        fontes = [(G1, 0.0, 1.0), (G2, 0.0, 1.02)]
        cx = borda_cuba(rect)
        ag = Agua(self, fontes, rect=rect, w=2.0, op=0.8)
        p1, p2 = pino(G1), pino(G2)
        l1 = rmix([("F_1", WH), ("@ · ", GEO), ("f", VEL)], G1[0] + 0.85, G1[1] + 0.0, tsize=14.0)
        l2 = rmix([("F_2", WH), ("@ · ", GEO), (r"f+\Delta f", VEL)], G2[0] - 1.0, G2[1] + 0.0, tsize=14.0)
        BXp = np.array([-4.0, 2.4])
        boia = Boia(BXp, yfun=lambda: y_ponto(BXp, self.tc(), fontes) / 2)
        OX, OY, LL = -7.0, -1.75, 6.2
        eixo = seg((OX, OY), (OX + LL, OY), DIM, 1.4)
        Tb, Tc = LL, LL / 12.0

        def yb(s):
            return 1.05 * math.cos(math.pi * s / Tb) * math.cos(2 * math.pi * s / Tc)

        def env(s):
            return 1.05 * abs(math.cos(math.pi * s / Tb))
        cur = CursorT(self, LL / 6.0, LL)
        cv = Curva(yb, cur, OX, OY, 1, 1, LL, X, w=2.6, n=900)
        e1 = Curva(env, cur, OX, OY, 1, 1, LL, X2, w=1.6, dash=(0.10, 0.08), n=300)
        e2 = Curva(lambda s: -env(s), cur, OX, OY, 1, 1, LL, X2, w=1.6, dash=(0.10, 0.08), n=300)
        lb = legenda("A BOIA SOBE E DESCE, E O TAMANHO DA SUBIDA PULSA", OX, OY + 1.55)
        # S2.p1 · prévia: F₂ um pouco mais rápida; a subida pulsa
        self.b()
        ag.al.set_value(0.0)
        self.add(ag)
        self.titulo(TIT["S2"], rt=0.8, extra=(DrawBorderThenFill(cx), ag.al.animate.set_value(1.0), GrowFromCenter(p1[1]), GrowFromCenter(p2[1]),
                                               Create(p1[0]), Create(p2[0]), GrowFromCenter(boia), Create(eixo)))
        fl1, fl2 = com_fundo(l1), com_fundo(l2)
        self.play(FadeIn(fl1), FadeIn(fl2), run_time=0.3)
        self.rotulos(l1, l2, lb, ritmo=0.3)
        cur.liga()
        self.add(cv, e1, e2)
        self.degrau("S2.p1", "F₂ 2 % mais rápida; gráfico da boia (esquema) com envelope que pulsa, por cursor")
        # S2.p2 · cartão PRÓXIMO VÍDEO · BATIMENTOS e CTA
        self.b()
        card = RoundedRectangle(corner_radius=0.15, width=6.4, height=2.6).move_to(P3(3.8, 0.7)).set_stroke(TURQ, 2.0).set_fill(CARD, 0.96)
        c1 = ta("PRÓXIMO VÍDEO", 16, TURQ).move_to(P3(3.8, 1.5))
        c2 = ta("BATIMENTOS", 38, WH).move_to(P3(3.8, 0.7))
        c3 = ta("A DIFERENÇA DE FASE CRESCE COM O TEMPO", 17, GEO, minimo=17).move_to(P3(3.8, -0.15))
        cta = ta("CURTA · COMPARTILHE · INSCREVA-SE", 18, WH).move_to(P3(3.8, -2.0))
        for m in (c1, c2, c3, cta):
            m._coluna = False
        self.play(DrawBorderThenFill(card), run_time=0.6)
        self.rotulos(c1, c2, c3, ritmo=0.3)
        self.rotulos(cta, ritmo=0.3)
        self.degrau("S2.p2", "cartão PRÓXIMO VÍDEO · BATIMENTOS e CTA")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("17_S2_cta_batimentos")
        self.ate_t(self.alvo / FPS)
