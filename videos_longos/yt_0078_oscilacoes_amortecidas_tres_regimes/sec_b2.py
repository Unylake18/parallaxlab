"""yt_0078 · PB2 = B2-1 o chute exponencial · B2-2 um discriminante, três regimes (alvos 08–09) · v3.
v3: caneta no ritmo da fala (esc_fala) + laços de física: B2-1 o cursor varre exponencial, envoltória e produto;
B2-2 os três mini-gráficos são traçados um após o outro e o cursor repete o trio."""
from v3util import *  # noqa: F401,F403
from v4b import ticks_v4  # noqa: E402


class PB2(Base):
    ANTES = "A ENERGIA ESCORRE"

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # B2-1 · O CHUTE EXPONENCIAL (alvo 08)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B2-1")
        tt = np.linspace(0.0, 5.5, 360)
        SXC, AT, AB = 1.2, 1.4, 1.3          # v4: gráficos 1,2× em t e 1,4×/1,3× em amplitude (menos tela vazia)
        eix_top = painel_eixos(-7.0, 1.0, 6.6, 1.5, hneg=0.2, rot_x="t", roty=(("e^{rt}", WH),))
        cur_top = pc(-7.0 + SXC * tt, 1.0 + AT * np.exp(-0.6 * tt), WH, w=3.8)
        tit_top = poe_em(linha([("r", WH), ("@ REAL, NEGATIVO", GEO)], size=24, tsize=15.0), -4.2, 2.85, "center")

        # laço v3: o cursor varre as três candidatas (exponencial → envoltória → produto), 3 × 2 s
        bot_on = [False]
        vr = Varre(self, [
            dict(fun=lambda t: math.exp(-0.6 * t), ox=-7.0, oy=1.0, sx=SXC, sy=AT, tmax=5.5),
            dict(fun=lambda t: math.exp(-0.35 * t), ox=-7.0, oy=-2.0, sx=SXC, sy=AB, tmax=5.5, ok=lambda: bot_on[0]),
            dict(fun=lambda t: math.exp(-0.35 * t) * math.cos(4.0 * t), ox=-7.0, oy=-2.0, sx=SXC, sy=AB, tmax=5.5,
                 ok=lambda: bot_on[0]),
        ], dur=2.0, pausa=0.4, cor=TURQ)
        self.add(vr.g)

        entra_cena(self, "O CHUTE EXPONENCIAL", extra=(*E(eix_top, cur_top, tit_top, ritmo=0.35), vr.ver()), rt=0.65)
        vr.t0 = self.tc()

        # Gatilho 1 (B2-1.1): x = e^{rt}
        self.b()
        l1_1 = col(0, [("x", X), ("=e^{rt}", WH)])
        self.esc_fala(l1_1)
        self.degrau("B2-1.1", "x = e^{rt}")

        # Gatilho 2 (B2-1.2): ẋ = r e^{rt}   ẍ = r² e^{rt}
        self.b()
        l1_2 = col(1, [(r"\dot{x}", VEL), (r"=re^{rt}\quad", WH), (r"\ddot{x}", ACC), ("=r^2e^{rt}", WH)])
        self.esc_fala(l1_2)
        self.degrau("B2-1.2", "x' = r e^{rt}, x'' = r^2 e^{rt}")

        # Gatilho 3 (B2-1.3): r² e^{rt} + 2γ r e^{rt} + ω₀² e^{rt} = 0
        self.b()
        p1_3 = [("r^2e^{rt}+2", WH), (r"\gamma", HEAT), ("re^{rt}+", WH), (r"\omega_0^2", VEL), ("e^{rt}=0", WH)]
        l1_3 = col(2, p1_3)
        self.esc_fala(l1_3)
        self.degrau("B2-1.3", "substituicao na EDO")

        # Gatilho 4 (B2-1.4): e^{rt}(r² + 2γ r + ω₀²) = 0 (TransformByGlyphMap a partir de B2-1.3)
        self.b()
        p1_4 = [("e^{rt}(r^2+2", WH), (r"\gamma", HEAT), ("r+", WH), (r"\omega_0^2", VEL), (")=0", WH)]
        l1_4 = col(3, p1_4)
        mp_14 = [
            (ii(p1_3, 0)[2:5], ii(p1_4, 0)[0:3]),
            (ii(p1_3, 0)[0:2], ii(p1_4, 0)[4:6]),
            (ii(p1_3, 0)[5:7], ii(p1_4, 0)[6:8]),
            (ii(p1_3, 1), ii(p1_4, 1)),
            ([ii(p1_3, 2)[0]], [ii(p1_4, 2)[0]]),
            ([ii(p1_3, 2)[-1]], [ii(p1_4, 2)[1]]),
            (ii(p1_3, 3), ii(p1_4, 3)),
            (ii(p1_3, 4)[3:5], ii(p1_4, 4)[1:3]),
        ]
        rt14 = max(0.8, self.ritmo_gat()["t_pena"] - 0.5)          # o glyph map ocupa a fala; os símbolos novos entram na caneta
        t_a = self.t
        self.gm("B2-1.3->1.4", l1_3, l1_4, mp_14, copia=True, rt=rt14)
        rlog(self, self.t - t_a)
        self.degrau("B2-1.4", "evidencia de e^{rt}")

        # Gatilho 5 (B2-1.5): e^{rt} riscado (e^{rt} ≠ 0) → r² + 2γ r + ω₀² = 0 (TransformByGlyphMap)
        self.b()
        t_a = self.t
        rk = risco(l1_4, ii(p1_4, 0)[0:3], cor=HEAT)
        nota_nz = pend_txt(Fm([(r"e^{rt}\neq 0", HEAT)], size=23, caneta=False))
        poe_em(nota_nz, l1_4.get_right()[0] + 0.30, LIN[3] - BASE_DY, "left")
        if nota_nz.get_right()[0] > XMAX:
            nota_nz.shift(LEFT * (nota_nz.get_right()[0] - XMAX))
        t_rk = max(1.0, 0.35 * self.ritmo_gat()["t_pena"])
        self.play(Create(rk), caneta(nota_nz, ritmo=t_rk / caneta(nota_nz.copy(), ritmo=1.0).tot), run_time=t_rk)

        p1_5 = [("r^2+2", WH), (r"\gamma", HEAT), ("r+", WH), (r"\omega_0^2", VEL), ("=0", WH)]
        l1_5 = col(4, p1_5)
        mp_15 = [
            (ii(p1_4, 0)[4:8], ii(p1_5, 0)),
            (ii(p1_4, 1), ii(p1_5, 1)),
            (ii(p1_4, 2), ii(p1_5, 2)),
            (ii(p1_4, 3), ii(p1_5, 3)),
            (ii(p1_4, 4)[1:3], ii(p1_5, 4)),
        ]
        self.gm("B2-1.4->1.5", l1_4, l1_5, mp_15, copia=True, rt=max(1.0, 0.55 * self.ritmo_gat()["t_pena"]))
        rlog(self, self.t - t_a)
        self.degrau("B2-1.5", "e^{rt} riscado -> equacao caracteristica")

        # Gatilho 6 (B2-1.6): EQUAÇÃO CARACTERÍSTICA + painel de baixo (r COM PARTE IMAGINÁRIA)
        self.b()
        l1_6 = col(5, "EQUAÇÃO CARACTERÍSTICA")
        eix_bot = painel_eixos(-7.0, -2.0, 6.6, 1.3, hneg=1.3, rot_x="t", roty=(("x", X),))
        cur_bot = pc(-7.0 + SXC * tt, -2.0 + AB * np.exp(-0.35 * tt) * np.cos(4.0 * tt), X, w=3.8)
        env_p = pct(-7.0 + SXC * tt, -2.0 + AB * np.exp(-0.35 * tt), HEAT, w=2.0, op=0.85, passo=0.12)
        env_m = pct(-7.0 + SXC * tt, -2.0 - AB * np.exp(-0.35 * tt), HEAT, w=2.0, op=0.85, passo=0.12)
        tit_bot = poe_em(linha([("r", WH), ("@ COM PARTE IMAGINÁRIA", GEO)], size=24, tsize=15.0), -4.2, -0.40, "center")
        bot_on[0] = True                                       # a partir do próximo slot o cursor também varre o painel de baixo
        self.esc_fala(l1_6, extra=(*E(eix_bot, cur_bot, env_p, env_m, tit_bot, ritmo=0.35),))

        self.marca("08_B2-1_chute_exponencial")
        para_lacos(self, vr)

        # ═══════════════════════════════════════════════════════════════════════
        # B2-2 · UM DISCRIMINANTE, TRÊS REGIMES (alvo 09)
        # ═══════════════════════════════════════════════════════════════════════
        sai_cena(self)
        self.an("B2-2")
        caixa_d = moldura(-4.6, 1.0, -2.6, 2.0, MOLD, w=2.2)
        disc_txt = Fm([(r"\gamma^2", HEAT), ("-", WH), (r"\omega_0^2", VEL)], size=30, caneta=False).move_to(P3(-3.6, 1.50))
        # v3: os três mini-gráficos já existem desde a entrada (metade vazia ocupada pelo laço): traçados um após o outro
        # pelo cursor e depois varridos em laço; a árvore (linhas, sinais, nomes) só entra no gatilho 4
        tt_m = np.linspace(0.0, 1.8, 220)
        regs = [
            (-6.3, "< 0", "SUBCRÍTICO", lambda t: math.exp(-1.2 * t) * math.cos(9.0 * t)),
            (-3.6, "= 0", "CRÍTICO", lambda t: (1.0 + 4.0 * t) * math.exp(-4.0 * t)),
            (-0.9, "> 0", "SUPERCRÍTICO", lambda t: math.exp(-1.0 * t)),
        ]
        rr = Rel(self, taxa=1.0)
        eixos_m = VGroup(*[painel_eixos(xc - 1.0, -2.0, 2.0, 0.95, hneg=0.8, rot_x=None, roty=None) for xc, _, _, _ in regs])
        curvas, trilhas = [], []
        for k, (xc, sig, nome, f_y) in enumerate(regs):
            tau_k = (lambda kk: (lambda: min(1.8, max(0.0, (rr() - 2.0 * kk) * 0.9))))(k)
            curvas.append(curva_cursor(f_y, tau_k, xc - 1.0, -2.0, 2.0 / 1.8, 0.95, X, 1.8, w=3.4, n=220))
            trilhas.append(dict(fun=f_y, ox=xc - 1.0, oy=-2.0, sx=2.0 / 1.8, sy=0.95, tmax=1.8))
        vr2 = Varre(self, trilhas, dur=2.0, pausa=0.5, cor=TURQ)
        self.add(*curvas, vr2.g)
        entra_cena(self, "UM DISCRIMINANTE, TRÊS REGIMES",
                   extra=(Create(caixa_d), *E(disc_txt, eixos_m, ritmo=0.4), vr2.ver()), rt=0.25)   # v4: voz real, o 1º gatilho cai a 0,15 s do início da âncora (atraso ≤ 0,2 s)
        rr.liga(1.0)
        vr2.t0 = self.tc() + 6.2

        Y_L1, Y_A, Y_B, Y_C = 2.3, 1.30, 0.40, -0.55
        Y_TOP, Y_3, Y_4, Y_5A, Y_5B, Y_5C = 2.3, 1.45, 0.70, -0.05, -0.80, -1.55

        # Gatilho 1 (B2-2.1): Bhaskara com o 4 dentro da raiz
        self.b()
        l2_1 = LX(
            r"r=\frac{-2\gamma\pm\sqrt{4\gamma^2-4\omega_0^2}}{2}",
            Y_L1,
            regras=[(r"\gamma", HEAT, None), (r"\omega", VEL, None)],
            idx={10: HEAT, 14: VEL, 15: VEL},
            size=M_COL,
        )
        self.esc_fala(l2_1)
        self.degrau("B2-2.1", "Bhaskara com 4 dentro da raiz")

        # Gatilho 2 (B2-2.2): conta inteira, 3 degraus no mesmo gatilho (a, b na caneta; c por glyph map)
        self.b()
        raiz_g = lambda: RZ([(r"\gamma^2", HEAT), ("-", WH), (r"\omega_0^2", VEL)], size=M_COL)
        p2a = [RZ([("4", WH), (r"\gamma^2", HEAT), ("-4", WH), (r"\omega_0^2", VEL)], size=M_COL), ("=2", WH), raiz_g()]
        l2_a = L(p2a, Y_A)
        p2b = [("r=(-2", WH), (r"\gamma", HEAT), (r"\pm 2", WH), raiz_g(), (")/2", WH)]
        l2_b = L(p2b, Y_B)
        # tempo fixo do trecho: risco 0,6 s + glyph map 1,15 s (também ocupam a fala)
        esc_n(self, [(l2_a, 1.0), (l2_b, 1.0)], fixo=1.75)
        self.degrau("B2-2.2a", "sqrt(4g^2-4w0^2) = 2 sqrt(g^2-w0^2)")
        self.degrau("B2-2.2b", "r = (-2g ± 2 sqrt(g^2-w0^2))/2")
        p2c = [("r=-", WH), (r"\gamma", HEAT), (r"\pm", WH), raiz_g()]
        l2_c = L(p2c, Y_C)
        rk_a = risco(l2_b, [ii(p2b, 2)[1]], cor=HEAT)
        rk_b = risco(l2_b, [ii(p2b, 4)[-1]], cor=HEAT)
        self.play(Create(rk_a), Create(rk_b), run_time=0.6)
        mp_22 = [
            ([0, 1], [0, 1]),
            ([3], [2]),
            (ii(p2b, 1), ii(p2c, 1)),
            ([ii(p2b, 2)[0]], ii(p2c, 2)),
            (ii(p2b, 3), ii(p2c, 3)),
        ]
        self.gm("B2-2.2b->c", l2_b, l2_c, mp_22, copia=True, extra=(FadeOut(rk_a), FadeOut(rk_b)))
        self.remove(rk_a, rk_b)
        rlog(self, 1.75)
        self.degrau("B2-2.2c", "r = -g ± sqrt(g^2-w0^2) (os 2 cancelam)")

        # Gatilho 3 (B2-2.3): o resultado sobe, o rascunho sai; γ² − ω₀²: QUEM GANHA A DISPUTA
        self.b()
        self.play(FadeOut(l2_1), FadeOut(l2_a), FadeOut(l2_b), l2_c.animate.shift(UP * (Y_TOP - Y_C)), run_time=0.6)
        self.remove(l2_1, l2_a, l2_b)
        rlog(self, 0.6)
        l2_3 = L([(r"\gamma^2", HEAT), ("-", WH), (r"\omega_0^2", VEL), ("@: QUEM GANHA A DISPUTA", WH)], Y_3)
        self.esc_fala(l2_3, tpena=max(0.8, self.ritmo_gat()["t_pena"] - 0.6))

        # Gatilho 4 (B2-2.4): selo EM + linha dos 3 regimes + árvore; os 3 mini-gráficos são traçados um após o outro
        self.b()
        sl = selo_em(0.0)
        l2_4 = L([(r"\gamma", HEAT), ("<", WH), (r"\omega_0", VEL), (r"\;\cdot\;", WH),
                  (r"\gamma", HEAT), ("=", WH), (r"\omega_0", VEL), (r"\;\cdot\;", WH),
                  (r"\gamma", HEAT), (">", WH), (r"\omega_0", VEL)], Y_4)
        arvore = VGroup()
        for xc, sig, nome, f_y in regs:
            arvore.add(seg((-3.6, 1.0), (xc, 0.0), GEO, 2.0))
            arvore.add(Fm([(sig, WH)], size=25, caneta=False).move_to(P3(xc, -0.30)))
            arvore.add(tx(nome, xc, -3.0, size=16, cor=WH))
        self.esc_fala(l2_4, extra=(*E(sl, arvore, ritmo=0.32),))
        self.ponte_log("B2-2.4 selo O QUE O ENSINO MÉDIO NÃO MOSTRA (y=+3,05)")

        # Gatilho 5 (B2-2.5): γ = ω₀ ⇒ b/2m = √(k/m) → b_c = 2m√(k/m) → b_c = 2√(km)
        self.b()
        l5a = L([(r"\gamma", HEAT), ("=", WH), (r"\omega_0", VEL), (r"\Rightarrow", WH), ("b", HEAT), ("/2", WH),
                 ("m", MAS), ("=", WH), RZ([("k", KM), ("/", WH), ("m", MAS)], size=M_COL)], Y_5A)
        p5b = [("b_c", HEAT), ("=2", WH), ("m", MAS), RZ([("k", KM), ("/", WH), ("m", MAS)], size=M_COL)]
        l5b = L(p5b, Y_5B)
        esc_n(self, [(l5a, 1.0), (l5b, 1.0)], fixo=1.15)
        self.degrau("B2-2.5a", "g = w0 => b/2m = sqrt(k/m)")
        self.degrau("B2-2.5b", "b_c = 2m sqrt(k/m)")
        p5c = [("b_c", HEAT), ("=2", WH), RZ([("k", KM), ("m", MAS)], size=M_COL)]
        l5c = L(p5c, Y_5C)
        mp_25 = [
            (ii(p5b, 0), ii(p5c, 0)),
            (ii(p5b, 1), ii(p5c, 1)),
            (ii(p5b, 2), [ii(p5c, 2)[3]]),
            (ii(p5b, 3)[0:3], ii(p5c, 2)[0:3]),
        ]
        self.gm("B2-2.5b->c", l5b, l5c, mp_25, copia=True)
        rlog(self, 1.15)
        self.degrau("B2-2.5c", "b_c = 2 sqrt(km)")

        self.marca("09_B2-2_tres_regimes")
        para_lacos(self, vr2)
        self.encerra()
