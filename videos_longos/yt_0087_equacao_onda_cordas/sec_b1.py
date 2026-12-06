"""yt_0087 · PB1 = B1-1 a onda é um terreno (v3: CASCATA em planta oblíqua no Manim) · B1-2 dois cortes, duas derivadas
parciais · B1-3 segundas derivadas: aceleração e curvatura (alvos 05–08).
v3: some a cena Three.js. Projeção X = −7,0 + 1,25 x + 0,5 t, Y = −2,5 + 0,75 t + 7 y (origem em cruzamento da retícula);
cinco fotos da corda (t = 0…4 s) de trás para a frente com preenchimento opaco (oclusão); eixos x (frente) e t (lateral)."""
from p87 import *  # noqa: F401,F403
from p87 import _casa, _base_y  # noqa: F401

SC = 12.0          # u por metro de deslocamento nos painéis
SX = 1.5           # u por metro (ou por segundo) nos painéis
PX0, PY0, PY1 = -7.0, 1.0, -2.0


class PB1(C87P):
    ANTES = TITULOS["R1"]

    def corpo(self):
        self.mini, _ = card_mini()
        self.add(self.mini)
        self.persiste(self.mini)
        self.b11()
        self.b12()
        self.b13()

    def fotos_em(self, cas, periodo, rt=0.7, ate=None):
        """Faz as fotos nascerem uma a uma (t = 0 → 4, a mais próxima primeiro), uma a cada 'periodo' s, sem ficar parado."""
        for t in range(5):
            self.play(*cas.nasce(t, rt), run_time=rt)
            self.add(cas.fotos[t])
            if t < 4:
                self.wait(max(1 / FPS, periodo - rt))

    # ═══════════════════ B1-1 · A ONDA É UM TERRENO (alvo 05) ═══════════════════
    def b11(self):
        self.an("B1-1")
        rf = AQUI / "qa_ped" / "PA_rel_fim.json"
        t_ini = json.loads(rf.read_text(encoding="utf-8"))["rel"] if rf.exists() else -0.5 + ANC["R1"]["dur"]
        print(f"[rel-ini] PB1 corda continua do R1 em t = {t_ini:.4f} s")
        rel = Relogio(self, t=t_ini).liga()
        cd = Corda(self, lambda xs, t: seno_mao(xs, t), rel, mao=False, nome="B1-1 corda")
        self.add(cd)
        eixos = cascata_eixos()
        self.eixos_c = eixos
        cas = Cascata(f_pulso)
        # B1-1.1 · duas variáveis: o mini-cartão sai, a corda sobe e sai, nascem os eixos da cascata
        self.b()
        # v3 final: a corda de abertura fica no eixo y = 1,5 (cristas ≤ +2,5 u, longe do título) e esmaece enquanto os eixos nascem
        sobe = cd.al.animate(rate_func=smooth).set_value(0.3)
        L1 = poe(linha([y_, "(x,t)", ("@  DUAS VARIÁVEIS", WH)]), LIN[0])
        mini = self.mini
        self.titulo(TITULOS["B1-1"], rt=1.2, extra=(sobe, FadeOut(mini)))
        self.remove(mini)
        self.play(*E(eixos[0], eixos[2], ritmo=0.3), run_time=0.8)
        self.rotulos(eixos[1], eixos[3], eixos[4], ritmo=0.3)
        self.escs(L1, rmax=1.6)
        self.degrau("B1-1.1", "y(x,t): duas variáveis")
        # B1-1.2 + B1-1.p1 · fotos empilhadas, uma por instante
        self.b()
        L2 = poe(linha([("@CADA ", WH), "t", ("@: UMA FOTO DA CORDA", WH)]), LIN[1])
        tot = max(7.0, self.tb() - self.t - 1.4)
        self.play(caneta(pend_txt(L2), ritmo=1.0), cd.al.animate(rate_func=lambda a: min(1.0, 3 * a)).set_value(0.0),
                  *cas.nasce(0, 0.8), run_time=max(caneta(L2.copy()).tot, 0.8))
        self.remove(cd)
        self.add(cas.fotos[0])
        self._reg_pena(L2)
        per = (tot - 0.8) / 4
        for t in range(1, 5):
            self.wait(max(1 / FPS, per - 0.7))
            self.play(*cas.nasce(t, 0.7), run_time=0.7)
            self.add(cas.fotos[t])
        self.degrau("B1-1.2", "cada t: uma foto da corda (as fotos empilham, t = 0 → 4 s)")
        # B1-1.3 · a crista no chão: x = x₀ + vt (tracejada violeta) e o rótulo INCLINAÇÃO = v
        self.b()
        c0 = P3(*[float(v) for v in cproj(0.5, 0.0)])
        c1 = P3(*[float(v) for v in cproj(4.0, 3.5)])
        crista = DashedLine(c0, c1, dash_length=0.16, dashed_ratio=0.62, stroke_width=3.0, color=VEL).set_z_index(70)
        self.play(Create(crista), run_time=max(2.2, min(5.0, (self.tb() - self.t) * 0.35)))
        ri = linha([("@INCLINAÇÃO = ", VEL), v_], size=26, tsize=15.4)
        poe_em(ri, 0.6, -0.5, "left")
        ri._coluna = False
        self.rotulos(ri, ritmo=0.5)
        L3 = poe(linha([("@CRISTA NO CHÃO: ", WH), "x=", ("x_0", GEO), "+", v_, "t"]), LIN[2])
        self.escs(L3, rmax=2.6)
        self.degrau("B1-1.3", "crista no chão: x = x₀ + vt")
        self.ate_t(self.tb() - 1.0)
        self.marca("05_B1-1_terreno_pulso")
        # B1-1.4 + B1-1.p2 · a mão balançando: cristas paralelas (a cascata troca para a senoide)
        self.b()
        self.play(FadeOut(cas.todas()), FadeOut(crista), FadeOut(ri), run_time=0.4)
        self.remove(cas.todas(), crista, ri)
        cas2 = Cascata(f_seno)
        L4 = poe(linha([("@SENOIDE: CRISTAS PARALELAS", WH)]), LIN[3])
        self.play(caneta(pend_txt(L4), ritmo=1.0), *cas2.nasce(0, 0.7), run_time=max(caneta(L4.copy()).tot, 0.7))
        self.add(cas2.fotos[0])
        self._reg_pena(L4)
        per2 = max(0.9, (self.alvo / FPS - 1.3 - self.t) / 4)
        for t in range(1, 5):
            self.wait(max(1 / FPS, per2 - 0.7))
            self.play(*cas2.nasce(t, 0.7), run_time=0.7)
            self.add(cas2.fotos[t])
        self.degrau("B1-1.4", "senoide: cristas paralelas")
        self.cas = cas2
        self.ate_t(self.alvo / FPS - 0.9)
        self.fecha_ancora(keep=(cas2.todas(), eixos))

    # ═══════════════════ B1-2 · DOIS CORTES, DUAS DERIVADAS PARCIAIS (alvos 06–07) ═══════════════════
    def b12(self):
        self.an("B1-2")
        cas, eixos = self.cas, self.eixos_c
        # B1-2.1 · corte em t fixo: a foto (1ª frase: o título vem junto)
        self.b()
        L1 = poe(linha(dx1() + [("@: ", WH), "t", ("@ PARADO → INCLINAÇÃO DA CORDA", WH)]), LIN[0])
        ct2 = cas.realce(1)
        ex_, ey_ = cproj(4.0, 1.0, f_seno(4.0, 1.0))
        rft = ta("FOTO t = 1,0 s", 18, X1C, minimo=17.0)
        poe_em(rft, float(ex_) + 0.6, float(ey_) + 0.12, "left")
        rft._coluna = False
        self.titulo(TITULOS["B1-2"], rt=0.8)
        self.play(Create(ct2), run_time=1.4)
        self.rotulos(rft, ritmo=0.4)
        self.escs(L1, rmax=1.6)
        self.degrau("B1-2.1", "∂y/∂x: t parado → inclinação da corda")
        # B1-2.2 · corte em x fixo: a história de uma conta (cruza as 5 fotos, um ponto em cada)
        self.b()
        cx2, pts = cas.corte_x(1.0)
        rcx = ta("CONTA x = 1,0 m", 18, VEL, minimo=17.0)
        rcx.move_to(P3(-3.75, 1.25))
        rcx._coluna = False
        self.play(Create(cx2), run_time=1.6)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in pts], lag_ratio=0.2), run_time=0.8)
        self.rotulos(rcx, ritmo=0.4)
        L2 = poe(linha([DYDT, ("@: ", WH), "x", ("@ PARADO → VELOCIDADE DA CONTA", WH)]), LIN[1])
        self.escs(L2, rmax=1.6)
        self.degrau("B1-2.2", "∂y/∂t: x parado → velocidade da conta")
        self.ate_t(self.tb() - 0.9)
        self.marca("06_B1-2_dois_cortes_3d")
        # B1-2.3 + B1-2.p1 · sai a cascata; as duas curvas voam para os painéis 2D
        self.b()
        mk = [(SX * i, str(i)) for i in range(1, 5)]
        p1 = Painel(PX0, PY0, 6.0, 0.9, rot_x="x", roty=(y_,), marcas=mk, titulo="FOTO EM t = 1,0 s")
        p2 = Painel(PX0, PY1, 6.0, 0.9, rot_x="t", roty=(y_,), marcas=mk, titulo="UMA CONTA EM x = 1,0 m")
        xs = np.linspace(0, 4, 241)
        c1 = pc(PX0 + SX * xs, PY0 + SC * A1 * np.cos(K1 * xs - W1 * 1.0), X1C, 3.0)
        c2 = pc(PX0 + SX * xs, PY1 + SC * A1 * np.cos(K1 * 1.0 - W1 * xs), VEL, 3.0)
        sai_ = [cas.todas(), eixos, pts, rft, rcx]
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.play(*entra_painel(p1), *entra_painel(p2), Transform(ct2, c1), Transform(cx2, c2), run_time=1.3)
        self.remove(ct2, cx2)
        self.add(c1, c2)
        t0 = self.tc()
        def x_tg():
            return 1.5 + 1.1 * math.sin(2 * math.pi * (self.tc() - t0) / 14.0)

        def seg_tg():
            x = x_tg()
            y = A1 * math.cos(K1 * x - W1)
            sl = -K1 * A1 * math.sin(K1 * x - W1) * SC / SX
            n = math.hypot(1, sl)
            p = np.array([PX0 + SX * x, PY0 + SC * y])
            d = np.array([1, sl]) / n * 0.55
            return p, d
        tg1 = Line(LEFT, RIGHT).set_stroke(ANG, 2.4)
        tg1.add_updater(lambda m: m.put_start_and_end_on(P3(*(seg_tg()[0] - seg_tg()[1])), P3(*(seg_tg()[0] + seg_tg()[1]))))
        d1 = Dot(radius=0.07, color=ANG)
        d1.add_updater(lambda m: m.move_to(P3(*seg_tg()[0])))

        def t_c():
            return (self.tc() - t0) % 4.0

        def seg_c():
            t = t_c()
            y = A1 * math.cos(K1 - W1 * t)
            sl = W1 * A1 * math.sin(K1 - W1 * t) * SC / SX
            n = math.hypot(1, sl)
            p = np.array([PX0 + SX * t, PY1 + SC * y])
            d = np.array([1, sl]) / n * 0.6
            return p, d
        op_c = lambda: float(min(1.0, t_c() / 0.25, (4.0 - t_c()) / 0.25))
        tg2 = Line(LEFT, RIGHT).set_stroke(VEL, 2.4)
        tg2.add_updater(lambda m: m.put_start_and_end_on(P3(*(seg_c()[0] - seg_c()[1])), P3(*(seg_c()[0] + seg_c()[1]))).set_stroke(opacity=0.85 * op_c()))
        d2 = Dot(radius=0.08, color=VEL)
        d2.add_updater(lambda m: m.move_to(P3(*seg_c()[0])).set_opacity(op_c()))
        for m in (tg1, d1, tg2, d2):
            m.update()
        self.play(Create(tg1), GrowFromCenter(d1), Create(tg2), GrowFromCenter(d2), run_time=0.6)
        self.add(tg1, d1, tg2, d2)
        L3 = poe(linha([(PT, WH), ("@ = “SÓ ESTA VARIÁVEL MEXE”", WH)]), LIN[2])
        self.escs(L3, rmax=1.6)
        self.degrau("B1-2.3", "∂ = só esta variável mexe")
        self.marca_fim("07_B1-2_derivadas_parciais")
        self.p1, self.p2, self.c1, self.c2, self.d2, self.t0c = p1, p2, c1, c2, d2, t0
        self.fecha_ancora(keep=(p1, p2, c1, c2, d2, self.mini))

    # ═══════════════════ B1-3 · ACELERAÇÃO E CURVATURA (alvo 08) ═══════════════════
    def b13(self):
        self.an("B1-3")
        p1, p2, c1, c2, d2, t0 = self.p1, self.p2, self.c1, self.c2, self.d2, self.t0c
        xs = np.linspace(0, 4, 241)
        yl = lambda x: 0.05 * np.exp(-((np.asarray(x) - 2.0) / 0.45) ** 2)
        c1n = pc(PX0 + SX * xs, PY0 + SC * yl(xs), X1C, 3.0)
        n1 = txt("FOTO DA CORDA", 12.6, GEO, up=False)
        poe_em(n1, p1.tit[0].get_left()[0], p1.tit[0].get_bottom()[1] + 0.0, "left")
        n2 = txt("UMA CONTA: ACELERAÇÃO", 12.6, GEO, up=False)
        poe_em(n2, p2.tit[0].get_left()[0], p2.tit[0].get_bottom()[1] + 0.0, "left")
        for m in (n1, n2):
            m._coluna = False
            m._mini_cartao = True

        def t_c():
            return (self.tc() - t0) % 4.0

        def fa():
            t = t_c()
            if min(t, 4.0 - t) < 0.2:
                return None
            y = SC * A1 * math.cos(K1 - W1 * t)
            p = (PX0 + SX * t, PY1 + y)
            return (p, (p[0], p[1] - 1.0 * y))
        sa = SetaViva(fa, ACC, w=2.4, ponta=0.16, larg=0.13)
        fixas = VGroup()
        for tu in (1.0, 2.0):
            te = tu + 0.2           # v3: folga ≥ 12 px do número da marca do eixo
            y = SC * A1 * math.cos(K1 - W1 * te)
            fixas.add(SetaF((PX0 + SX * te, PY1 + y), (PX0 + SX * te, PY1 + y - 0.6 * np.sign(y)), ACC, w=2.2, ponta=0.15, larg=0.12))
        # B1-3.1 · aceleração da conta (1ª frase: o título vem junto)
        self.b()
        L1 = poe(linha([D2YDT2, "=", ac_, ("@: ACELERAÇÃO DA CONTA", WH)]), LIN[0])
        self.titulo(TITULOS["B1-3"], rt=0.8, extra=(FadeOut(p2.tit), caneta(pend_txt(n2), ritmo=0.3)))
        self.remove(p2.tit)
        self.add(sa)
        self.play(*[Create(f) for f in fixas], run_time=0.6)
        self.escs(L1, rmax=1.6)
        self.degrau("B1-3.1", "∂²y/∂t² = a_y: aceleração da conta")
        # B1-3.2 · curvatura: a foto vira um pulso suave com as setas
        self.b()
        self.play(FadeOut(p1.tit), Transform(c1, c1n), run_time=1.0)
        self.remove(p1.tit)
        self.rotulos(n1, ritmo=0.3)
        st = VGroup()
        for xu, sg in ((3.0, -1), (1.75, 1), (4.25, 1)):
            yy0 = PY0 + SC * float(yl(xu / SX))
            st.add(SetaF((PX0 + xu, yy0 + 0.12 * sg), (PX0 + xu, yy0 + 0.62 * sg), ACC, w=2.2, ponta=0.15, larg=0.12))
        self.play(LaggedStart(*[Create(s_) for s_ in st], lag_ratio=0.25), run_time=0.9)
        L2 = poe(linha(dx2() + [("@: CURVATURA DA CORDA", WH)]), LIN[1])
        self.escs(L2, rmax=1.6)
        self.degrau("B1-3.2", "∂²y/∂x²: curvatura da corda")
        # B1-3.3 · trecho reto: curvatura zero
        self.b()
        z0 = rot_m([(r"\approx 0", ACC)], PX0 + 0.6, PY0 + 0.32, size=22, ha="center")
        self.rotulos(z0, ritmo=0.4)
        L3 = poe(linha([("@RETA → ", WH)] + dx2("=0")), LIN[2])
        self.escs(L3, rmax=1.6)
        self.degrau("B1-3.3", "reta → ∂²y/∂x² = 0")
        # marca com o ponto móvel longe dos números do eixo (t_c entre 0,55 e 0,85 s: seta para baixo, entre as marcas 0 e 1)
        lim_ = self.alvo / FPS - 0.9
        ts_ = [lim_ - k / FPS for k in range(0, int(5 * FPS)) if 0.55 <= (((lim_ - k / FPS) - t0) % 4.0) <= 0.85 and lim_ - k / FPS > self.t]
        if ts_:
            self.ate_t(ts_[0])
        self.marca("08_B1-3_curvatura")
        self.fecha_ancora(keep=())
