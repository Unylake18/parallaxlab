"""yt_0078 · PB1 = B1-1 a força do amortecedor · B1-2 a equação: duas taxas · B1-3 a energia escorre (alvos 05–07).
v2 (2026-12-02): UMA bancada só (água, piso y = −3) parada no mesmo lugar de B1-1 a B1-3; emendas sem sobreposição
(sai tudo, depois entra o novo); setas v e F_b sempre ligadas; E(t) traçada por cursor t sincronizado com o bloco."""
from k78 import *  # noqa: F401,F403
from k78 import _base_y  # noqa: F401
from v3a import *  # noqa: F401,F403


class PB1(Base):
    ANTES = "COMO VOCÊ VIU NO ENSINO MÉDIO"

    def emenda(self, tit, keep=(), keep3d=(), entra=(), rt=0.65):
        """Emenda v2: o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra; o que continua fica parado."""
        fam = {id(x) for k in keep for x in k.get_family()}
        for k_ in keep:
            self.persiste(k_)   # v4: o que fica parado de uma âncora para a seguinte não conta como sobreposição
        sai = [m for m in self.snap() if id(m) not in fam]
        velhos = [a for a in self.aps if a not in keep3d and a.al.get_value() > 0]
        if sai or velhos:
            for m in sai:
                for x in m.get_family():
                    x.clear_updaters()
            self.play(*[FadeOut(m) for m in sai], *[a.some() for a in velhos], run_time=0.4)
            self.remove(*sai)
            for a in velhos:
                a.tira()
        self.titulo(tit, rt=rt, extra=entra)

    def corpo(self):
        # ── bancada única da ÁGUA (mesmo lugar de B1-1 a B1-3) ──────────────────
        piso, eq, s = -3.0, -4.6, 0.80
        cil = (-3.5, -1.6)
        PO = 0.95                       # pistão no meio da camisa (nunca sai dela)
        yc = piso + s / 2
        ig_ag = integ_liq("ÁGUA", tmax=8.0)
        ESC_AG = 6.0                    # 0,10 m → 0,60 u de deslocamento na bancada

        # ═══════════════════════════════════════════════════════════════════════
        # B1-1 · A FORÇA DO AMORTECEDOR (alvo 05)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B1-1")
        # Oscilação viscosa suave (EDO RK4 com baixo amortecimento e ω reduzido para leitura didática de v e F_b)
        ig_b1 = IntegAmort(gamma=0.006, w0=1.65, x0=0.06, v0=0.0, tmax=85.0, nome="B1-1 demo")
        tau_b1 = TempoSim(self, taxa=1.0)

        def d_b1():
            return ig_b1.x(tau_b1()) * 10.0     # amplitude 0,60 u

        def v_b1():
            return ig_b1.v(tau_b1()) * 10.0     # velocidade em u/s (máx ~0,99 u/s)

        est = {"m": "osc"}
        hold = ValueTracker(0.0)
        th = ValueTracker(0.0)                  # cursor t "preso" (repasse do B1-3)
        st3 = {"tr": 0.0, "ta": 0.0, "rate": 0.0, "hold": False}

        lac3 = [None]
        lac2 = [None]

        def tau3():
            if st3["hold"]:
                return th.get_value()
            if lac3[0] is not None:
                return lac3[0].tau()
            raw = st3["ta"] + st3["rate"] * (self.tc() - st3["tr"])
            if raw >= 3.0 and st3["rate"] > 0:
                # v3: ao fim da 1ª passada (1×) o ciclo recomeça sozinho a 0,5× (bloco volta em 0,5 s; curva já desenhada)
                t_ini = st3["tr"] + (3.0 - st3["ta"]) / st3["rate"]
                lac3[0] = LacoV3(self, per=3.0, esc=0.5, t0=t_ini - 6.0)
                return lac3[0].tau()
            return min(3.0, max(0.0, raw))

        def set3(rate, ta=None):
            ta_ = tau3() if ta is None else ta
            st3.update(tr=self.tc(), ta=ta_, rate=rate, hold=False)

        def D():
            m_ = est["m"]
            if m_ == "osc":
                return d_b1()
            if m_ == "hold":
                return hold.get_value()
            if m_ == "laco":
                return lac2[0].x(ig_ag, ESC_AG)
            if lac3[0] is not None:
                return lac3[0].x(ig_ag, ESC_AG)
            return ig_ag.x(tau3()) * ESC_AG

        ap_b = Ap(self, lambda: [
            o_bancada_a(piso, eq=eq, d=D(), s=s, liq="ÁGUA", parede=-7.4, cil=cil, pist_off=PO)
        ])
        # v3: equilíbrio ATRÁS do bloco (o trecho que o bloco cobre some)
        leq = eq_atras(self, eq, piso, s, lambda: eq + D(), topo=0.30, base=0.30)
        lm = Fm([("m", MAS)], size=26, caneta=False)
        lm.add_updater(lambda m: m.move_to(P3(eq + D(), yc)))
        lk = Fm([("k", KM)], size=26, caneta=False)
        lk.add_updater(lambda m: m.move_to(P3((-7.4 + eq + D() - s / 2) / 2, piso + s + 0.25)))
        lb = Fm([("b", HEAT)], size=26, caneta=False).move_to(P3(cil[1] + 0.80, yc))

        lm.update(0)
        lk.update(0)   # v4: posiciona os rótulos antes do 1º quadro (sem 'm' e 'k' empilhados na origem)
        self.add(leq, lm, lk, lb)
        self.emenda("A FORÇA DO AMORTECEDOR", keep=(leq, lm, lk, lb),
                    entra=(ap_b.ver(), leq.al.animate.set_value(1.0), *E(lm, lk, lb, ritmo=0.4)), rt=0.65)

        # v4 (P2-4): o zoom do pistão (moldura + cones + furinhos) já entra junto da bancada: o terço superior não fica vazio;
        # o título do zoom continua escrito no gatilho 1.
        FX0, FX1, FY0, FY1 = -4.0, 0.0, -1.2, 1.8
        XZ = (FX0 + FX1) / 2 + 0.0          # centro do zoom em x (−4,5)
        mold_z = moldura(FX0, FY0, FX1, FY1, MOLD, w=2.2)
        tit_z = pend_txt(tx("PISTÃO COM FURINHOS", XZ, 1.52, size=15, cor=GEO))
        ap_zoom = Ap(self, lambda: [o_pistao_zoom(dp=d_b1() * 0.65, liq="ÁGUA", x0=-3.7, x1=-0.3, y0=-0.95, y1=1.25)])

        def mk_cone(xc_):
            ln = Line(P3(cil[0] + PO + d_b1(), yc + 0.30), P3(xc_, FY0), stroke_width=1.5, color=MOLD).set_stroke(opacity=0.75)
            ln.add_updater(lambda m: m.put_start_and_end_on(P3(cil[0] + PO + d_b1(), yc + 0.30), P3(xc_, FY0)))
            return ln

        cones = VGroup(mk_cone(FX0), mk_cone(FX1))
        # Setinhas finas da água passando pelos 3 furos (sentido oposto ao movimento do pistão, proporcionais a v)
        fluxo = VGroup()
        for fy in (-0.45, 0.15, 0.75):
            sf = SetaF((XZ + 0.35, fy), (XZ - 0.55, fy), WH, w=2.0, ponta=0.14, larg=0.11)
            sf._fluxo = True
            fluxo.add(sf)

        def up_fluxo(g):
            vv = v_b1()
            xp = XZ + d_b1() * 0.65
            comp = float(np.clip(-vv * 0.85, -0.95, 0.95))
            vis = abs(comp) > 0.06
            for sf, fy in zip(g, (-0.45, 0.15, 0.75)):
                if vis:
                    sg = 1 if comp > 0 else -1
                    x_a = xp - sg * 0.30
                    x_b = x_a + comp
                    sf.poe((x_a, fy), (x_b, fy))
                    sf.set_opacity(0.92)
                else:
                    sf.set_opacity(0.0)

        fluxo.add_updater(up_fluxo)
        up_fluxo(fluxo)
        self.add(fluxo)
        self.play(ap_zoom.ver(), FadeIn(cones), Create(mold_z), run_time=1.2)
        self.b()
        self.play(caneta(tit_z, ritmo=rit_gat(self, tit_z, tpena=tp_gat(self))), run_time=max(0.8, tp_gat(self) - 1.2))
        self._reg_pena(tit_z)

        # Gatilho 2 (B1-1.1): F_b = -b v + setas v e F_b SEMPRE ligadas (comprimento ∝ |v|, zero nos extremos)
        self.b()
        ya = piso + s + 0.34
        liga = ValueTracker(0.0)
        sv = SetaF((eq, ya), (eq + 0.5, ya), VEL, w=3.2, ponta=0.19, larg=0.15)
        rv = Fm([("v", VEL)], size=26, caneta=False)
        sf_b = SetaF((-2.2, ya), (-2.7, ya), HEAT, w=3.2, ponta=0.19, larg=0.15)
        rf_b = Fm([("F_b", HEAT)], size=26, caneta=False)

        ult_sg = [1]

        def up_setas_b1(_):
            # v4 (P2-4): comprimento ∝ |v| com MÍNIMO de 0,25 u (sinal do último movimento nos extremos) e rótulo FIXO
            # em cima da origem da seta (não anda com a ponta).
            vv, dd, a = v_b1(), D(), liga.get_value()
            if abs(vv) > 0.02:
                ult_sg[0] = 1 if vv > 0 else -1
            Lv = ult_sg[0] * max(0.25, min(0.72, abs(vv) * 0.70))
            Lf = -Lv * 0.92
            xv0 = eq + dd
            xf0 = cil[0] + PO + dd
            sv.poe((xv0, ya), (xv0 + Lv, ya)).set_opacity(a)
            sf_b.poe((xf0, ya), (xf0 + Lf, ya)).set_opacity(a)
            for rot_, x0_, L_ in ((rv, xv0, Lv), (rf_b, xf0, Lf)):
                rot_.move_to(P3(x0_, ya + 0.30))
                rot_.set_opacity(a)

        grp_setas = VGroup(sv, rv, sf_b, rf_b)
        grp_setas.add_updater(up_setas_b1)
        up_setas_b1(grp_setas)
        self.add(grp_setas)

        l1_1 = col(0, [("F_b", HEAT), ("=-", WH), ("b", HEAT), (r"\,v", VEL)])
        self.esc_fala(l1_1, extra=(liga.animate.set_value(1.0),))

        # Gatilho 3 (B1-1.2)
        self.b()
        l1_2 = col(1, "SINAL: SEMPRE CONTRA A VELOCIDADE")
        self.esc_fala(l1_2)

        # Gatilho 4 (B1-1.3)
        self.b()
        l1_3 = col(2, [("b", HEAT), ("@: CONSTANTE DE AMORTECIMENTO", WH)])
        self.esc_fala(l1_3)

        # Gatilho 5 (B1-1.4)
        self.b()
        l1_4 = col(3, [(r"[b]=\mathrm{N/(m/s)}=\mathrm{kg/s}", WH)])
        self.esc_fala(l1_4)

        # Gatilho 6 (B1-1.5) — checa largura para nunca passar de x = 7,6
        self.b()
        l1_5 = col(4, "VALE PARA FLUIDO VISCOSO E VELOCIDADE PEQUENA")
        if l1_5.get_right()[0] > XMAX:
            l1_5a = col(4, "VALE PARA FLUIDO VISCOSO")
            l1_5b = col(5, "E VELOCIDADE PEQUENA")
            self.esc_fala(l1_5a, l1_5b)
        else:
            self.esc_fala(l1_5)

        # Espera o pico de velocidade positiva (v grande para a direita, F_b grande para a esquerda, como o alvo 05!)
        for _ in range(int(5.5 * FPS)):
            env_ = 0.6 * math.exp(-0.006 * tau_b1())
            if v_b1() > 0.80 * 1.65 * env_ and abs(d_b1()) < 0.45 * env_:
                break
            self.wait(1 / FPS)
        self.marca("05_B1-1_forca_amortecedor")
        self._fecha(antes=0.65)

        # ═══════════════════════════════════════════════════════════════════════
        # B1-2 · A EQUAÇÃO: DUAS TAXAS (alvo 06) — a MESMA bancada, parada
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B1-2")
        hold.set_value(d_b1())
        est["m"] = "hold"
        d2 = 0.60
        yA2 = piso + s + 0.55
        al2 = ValueTracker(0.0)
        sM = SetaF((eq, yA2), (eq - 0.5, yA2), FC, w=3.0, ponta=0.18, larg=0.14)
        rM = Fm([("-k", FC), ("x", FC)], size=23, caneta=False)
        sA = SetaF((-2.55, yA2), (-3.0, yA2), HEAT, w=3.0, ponta=0.18, larg=0.14)
        rA = Fm([("-b", HEAT), (r"\dot{x}", HEAT)], size=23, caneta=False)

        def up_setas_b12(_):
            a_ = al2.get_value()
            xx = D()
            vv = lac2[0].v(ig_ag) * ESC_AG * 0.5 if lac2[0] is not None else 0.0     # u por s de TELA
            Lm = float(np.clip(-xx * 1.30, -1.1, 1.1))
            La = float(np.clip(-vv * 0.62, -0.85, 0.85))
            x0m, x0a = eq + xx - s / 2, cil[0] + PO + xx
            sM.poe((x0m, yA2), (x0m + Lm, yA2)).set_opacity(a_)
            sA.poe((x0a, yA2), (x0a + La, yA2)).set_opacity(a_)
            for rot_, x0_, L_ in ((rM, x0m, Lm), (rA, x0a, La)):
                # rótulo ACIMA do meio da seta (nunca bate na parede nem no bloco)
                rot_.move_to(P3(x0_ + L_ / 2, yA2 + 0.34))
                rot_.set_opacity(a_ * min(1.0, abs(L_) / 0.25))

        arr2 = VGroup(sM, rM, sA, rA)
        arr2.add_updater(up_setas_b12)
        up_setas_b12(arr2)
        self.add(arr2)
        self.emenda("A EQUAÇÃO: DUAS TAXAS", keep=(leq, lm, lk, lb, arr2), keep3d=(ap_b,),
                    entra=(hold.animate.set_value(d2), al2.animate.set_value(1.0)), rt=0.65)
        # v3 (laço): a bancada da água solta de novo e oscila enquanto a fala segue; F_mola e F_b ligadas
        est["m"] = "laco"
        lac2[0] = LacoV3(self, per=3.0, esc=0.5)

        # Gatilho 1 (B1-2.1): m ẍ = -kx - bẋ (m, k, b voam da bancada!)
        self.b()
        p2_1 = [("m", MAS), (r"\ddot{x}", ACC), ("=-", WH), ("k", KM), ("x", X), ("-", WH), ("b", HEAT), (r"\dot{x}", VEL)]
        l2_1 = col(0, p2_1)
        n_voo = len(ii(p2_1, 0)) + len(ii(p2_1, 3)) + len(ii(p2_1, 6))
        r_21 = rit_n(self, len(l2_1[0]) - n_voo, tp_gat(self), atraso=0.12)
        self.escreve(l2_1, voos=[(lm, ii(p2_1, 0)), (lk, ii(p2_1, 3)), (lb, ii(p2_1, 6))], nota="m,k,b da bancada", ritmo=r_21, rt_voo=1.6)
        self.degrau("B1-2.1", "m x'' = -kx - bx'")

        # Gatilho 2 (B1-2.2): ẍ + (b/m) ẋ + (k/m) x = 0
        self.b()
        p2_2 = [(r"\ddot{x}", ACC), ("+(", WH), ("b", HEAT), ("/", WH), ("m", MAS), (r")\, ", WH), (r"\dot{x}", VEL),
                ("+(", WH), ("k", KM), ("/", WH), ("m", MAS), (r")\, ", WH), ("x", X), ("=0", WH)]
        l2_2 = col(1, p2_2)
        self.esc_fala(l2_2)
        self.degrau("B1-2.2", "dividir por m")

        # Gatilho 3 (B1-2.3): γ = b / 2m
        self.b()
        l2_3 = col(2, [(r"\gamma", HEAT), ("=", WH), ("b", HEAT), ("/2", WH), ("m", MAS)])
        self.esc_fala(l2_3)
        self.degrau("B1-2.3", "gamma = b/2m")

        # Gatilho 4 (B1-2.4): ω₀² = k / m
        self.b()
        l2_4 = col(3, [(r"\omega_0^2", VEL), ("=", WH), ("k", KM), ("/", WH), ("m", MAS)])
        self.esc_fala(l2_4)
        self.degrau("B1-2.4", "omega0^2 = k/m")

        # Gatilho 5 (B1-2.5): ẍ + 2γ ẋ + ω₀² x = 0 por TransformByGlyphMap a partir de B1-2.2 + balança parada
        self.b()
        p2_5 = [(r"\ddot{x}", ACC), ("+2", WH), (r"\gamma", HEAT), (r"\dot{x}", VEL), ("+", WH), (r"\omega_0^2", VEL), ("x", X), ("=0", WH)]
        l2_5 = col(4, p2_5)
        mp_25 = [
            (ii(p2_2, 0), ii(p2_5, 0)),                                  # ẍ -> ẍ
            ([ii(p2_2, 1)[0]], [ii(p2_5, 1)[0]]),                        # + -> +
            (ii(p2_2, 2) + ii(p2_2, 3) + ii(p2_2, 4), ii(p2_5, 2)),      # b/m -> γ
            (ii(p2_2, 6), ii(p2_5, 3)),                                  # ẋ -> ẋ
            ([ii(p2_2, 7)[0]], ii(p2_5, 4)),                             # + -> +
            (ii(p2_2, 8) + ii(p2_2, 9) + ii(p2_2, 10), ii(p2_5, 5)),     # k/m -> ω₀²
            (ii(p2_2, 12), ii(p2_5, 6)),                                 # x -> x
            (ii(p2_2, 13), ii(p2_5, 7)),                                 # =0 -> =0
        ]
        ap_bal = Ap(self, lambda: [o_balanca(cx=-4.4, y=0.95, span=1.2)])
        bw0 = pend_txt(Fm([(r"\omega_0", VEL)], size=26, caneta=False).move_to(P3(-5.6, 0.68)))
        bgam = pend_txt(Fm([(r"\gamma", HEAT)], size=26, caneta=False).move_to(P3(-3.2, 0.68)))
        log_gat(self, tp_gat(self))
        self.gm("B1-2.2->2.5", l2_2, l2_5, mp_25, rt=max(1.2, 0.6 * tp_gat(self)), copia=True,
                extra=(ap_bal.ver(), caneta(bw0, ritmo=rit_n(self, 1, tp_gat(self), log=False)), caneta(bgam, ritmo=rit_n(self, 1, tp_gat(self), log=False))))
        self.degrau("B1-2.5", "x'' + 2 gamma x' + omega0^2 x = 0 (glyph map)")

        # Gatilho 6 (B1-2.6): [γ] = [ω₀] = 1/s
        self.b()
        l2_6 = col(5, [(r"[\gamma]=[\omega_0]=1/\mathrm{s}", WH)])
        self.esc_fala(l2_6)

        self.marca("06_B1-2_equacao")
        fecha_laco(self, lac2[0], self.alvo / FPS - 0.65)
        hold.set_value(D())
        est["m"] = "hold"
        self._fecha(antes=0.65)

        # ═══════════════════════════════════════════════════════════════════════
        # B1-3 · A ENERGIA ESCORRE (alvo 07 — escada + barra K/U + mini-cartão ✓ linha 2)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B1-3")
        ox3, oy3, sx3, sy3 = -7.0, 0.0, 2.0, 20.0          # 0..3 s → 6 u; 0..0,10 J → 2,0 u (origem em cruzamento inteiro)
        eix3 = painel_eixos(ox3, oy3, 6.3, 2.2, hneg=0.1, rot_x="t", roty=(("E", WH),))
        tks3 = ticks_eixo(ox3, oy3, [1, 2, 3], sx3)
        lbl_e0 = ta("0,10 J", 13.5, DIM, bold=False, minimo=17.0)
        lbl_e0.move_to(P3(0, oy3 + 2.0)).align_to(P3(ox3 - 0.10, 0), RIGHT)

        def E_t(t):
            k_, u_ = ig_ag.energia(t)
            return k_ + u_

        # Curva TRAÇADA pelo cursor t (nunca pronta): fica no máximo já percorrido
        mx = [0.0]

        def tau_max():
            mx[0] = max(mx[0], tau3())
            return mx[0]

        cur_e = curva_cursor(E_t, tau_max, ox3, oy3, sx3, sy3, WH, 3.0, w=3.8)
        tz3 = ig_ag.zeros_v(tmax=3.0)
        pts_v0 = VGroup(*[
            ponto(ox3 + t_ * sx3, oy3 + E_t(t_) * sy3, r=0.075, cor=X)
            for t_ in tz3 if t_ <= 3.01
        ])

        # Cursor vertical no painel E(t) + ponto sobre a curva
        cur_lin = tracejado((ox3, oy3), (ox3, oy3 + 2.2), GEO, 1.3, 0.75, dash=0.08)
        cur_lin.add_updater(lambda m: m.move_to(P3(ox3 + tau3() * sx3, oy3 + 1.1)))
        cur_dot = ponto(ox3, oy3 + E_t(0.0) * sy3, r=0.075, cor=TURQ)
        cur_dot.add_updater(lambda m: m.move_to(P3(ox3 + tau3() * sx3, oy3 + E_t(tau3()) * sy3)))

        # Barra empilhada U (magenta) + K (ciano), base y = piso, alt máx 2,0 u (fora da camisa do amortecedor)
        xb_u = 0.0
        mold_e = DashedVMobject(Rectangle(width=0.40, height=2.0).set_stroke(DIM, 1.4), num_dashes=28).move_to(P3(xb_u + 0.20, piso + 1.0))
        bar_u = Rectangle(width=0.40, height=0.02, stroke_width=0).set_fill(UPOT, 1.0)
        bar_k = Rectangle(width=0.40, height=0.02, stroke_width=0).set_fill(KC, 1.0)
        lbl_u = Fm([("U", UPOT)], size=22, caneta=False)
        lbl_k = Fm([("K", KC)], size=22, caneta=False)

        def up_barras(_):
            kk, uu = ig_ag.energia(tau3())
            hu = max(0.008, uu * sy3)
            hk = max(0.008, kk * sy3)
            bar_u.stretch_to_fit_height(hu).move_to(P3(xb_u + 0.20, piso + hu / 2))
            bar_k.stretch_to_fit_height(hk).move_to(P3(xb_u + 0.20, piso + hu + hk / 2))
            yu = piso + max(0.12, hu / 2)
            yk = max(yu + 0.34, piso + hu + hk / 2)     # separação vertical limpa entre U e K
            lbl_u.move_to(P3(xb_u - 0.30, yu))
            lbl_k.move_to(P3(xb_u - 0.30, yk))
            q = round(self.tc() * FPS)
            tt_ = tau3()
            if not self.log_din or self.log_din[-1][1] != q or self.log_din[-1][2] != "B1-3 água":
                self.log_din.append((self.lote, q, "B1-3 água", r4(GAM["ÁGUA"], 5), r4(W0, 5), r4(X0_H1, 5), 0.0, r4(tt_, 5), r4(ig_ag.x(tt_), 6), r4(ig_ag.v(tt_), 6)))

        grp_bar = VGroup(mold_e, bar_u, bar_k, lbl_u, lbl_k)
        grp_bar.add_updater(up_barras)
        up_barras(grp_bar)

        self.add(eix3, tks3, lbl_e0, cur_e, cur_lin, cur_dot, grp_bar)
        self.emenda(
            "A ENERGIA ESCORRE",
            keep=(leq, lm, lk, lb, eix3, tks3, lbl_e0, cur_e, cur_lin, cur_dot, grp_bar), keep3d=(ap_b,),
            entra=(*E(eix3, tks3, lbl_e0, ritmo=0.35), Create(mold_e), Create(cur_lin), GrowFromCenter(cur_dot)),
            rt=0.75,
        )
        # solta o bloco de x₀ = 10 cm (0,60 u, onde a bancada já estava) e o cursor t começa a correr em 1×
        est["m"] = "agua"
        set3(1.0, 0.0)

        # Coluna começa em LIN[1] = 1,75 (slot do mini-cartão no topo direito!)
        # Gatilho 1 (B1-3.1)
        self.b()
        l3_1 = col(1, [(r"E=\frac{1}{2}", WH), ("m", MAS), (r"\dot{x}^2", VEL), (r"+\frac{1}{2}", WH), ("k", KM), ("x^2", X)])
        self.esc_fala(l3_1)
        self.degrau("B1-3.1", "E = 1/2 m x'^2 + 1/2 k x^2")

        # Gatilho 2 (B1-3.2)
        self.b()
        p3_2 = [("dE/dt=", WH), ("m", MAS), (r"\dot{x}", VEL), (r"\ddot{x}", ACC), ("+", WH), ("k", KM), ("x", X), (r"\dot{x}", VEL)]
        l3_2 = col(2, p3_2)
        self.esc_fala(l3_2)
        self.degrau("B1-3.2", "dE/dt = m x' x'' + k x x'")

        # Gatilho 3 (B1-3.3): evidência de ẋ (TransformByGlyphMap a partir de cópia de B1-3.2)
        self.b()
        p3_3 = [("dE/dt=", WH), (r"\dot{x}", VEL), ("(", WH), ("m", MAS), (r"\ddot{x}", ACC), ("+", WH), ("k", KM), ("x", X), (")", WH)]
        l3_3 = col(3, p3_3)
        mp_33 = [
            (ii(p3_2, 0), ii(p3_3, 0)),                         # dE/dt=
            (ii(p3_2, 2) + ii(p3_2, 7), ii(p3_3, 1)),           # ẋ, ẋ -> ẋ em evidência
            (ii(p3_2, 1), ii(p3_3, 3)),                         # m
            (ii(p3_2, 3), ii(p3_3, 4)),                         # ẍ
            (ii(p3_2, 4), ii(p3_3, 5)),                         # +
            (ii(p3_2, 5), ii(p3_3, 6)),                         # k
            (ii(p3_2, 6), ii(p3_3, 7)),                         # x
        ]
        log_gat(self, tp_gat(self))
        self.gm("B1-3.2->3.3", l3_2, l3_3, mp_33, rt=max(1.2, 0.6 * tp_gat(self)), copia=True)
        self.degrau("B1-3.3", "dE/dt = x'(m x'' + kx)")

        # Gatilho 4 (B1-3.4): m ẍ + k x = -b ẋ (voa o parêntese m ẍ + kx da linha anterior!)
        self.b()
        p3_4 = [("m", MAS), (r"\ddot{x}", ACC), ("+", WH), ("k", KM), ("x", X), ("=-", WH), ("b", HEAT), (r"\dot{x}", VEL)]
        l3_4 = col(4, p3_4)
        src_par = VGroup(*[l3_3[0][j] for j in (ii(p3_3, 3) + ii(p3_3, 4) + ii(p3_3, 5) + ii(p3_3, 6) + ii(p3_3, 7))])
        dst_idx = ii(p3_4, 0) + ii(p3_4, 1) + ii(p3_4, 2) + ii(p3_4, 3) + ii(p3_4, 4)
        r_34 = rit_n(self, len(l3_4[0]) - len(dst_idx), tp_gat(self), atraso=0.12)
        self.escreve(l3_4, voos=[(src_par, dst_idx)], nota="m x'' + kx da 2a lei", ritmo=r_34, rt_voo=1.6)
        self.degrau("B1-3.4", "m x'' + kx = -b x'")

        # Gatilho 5 (B1-3.5): dE/dt = -b ẋ² = -b v² ≤ 0 + mini-cartão ENSINO MÉDIO (✓ na linha 2)
        self.b()
        l3_5 = col(5, [("dE/dt=-", WH), ("b", HEAT), (r"\dot{x}^2", VEL), ("=-", WH), ("b", HEAT), ("v^2", VEL), (r"\leq 0", WH)])
        mc_g, mc_ok = mini_cartao_em(1)
        self.esc_fala(l3_5)
        self.play(DrawBorderThenFill(mc_g[0]), *[caneta(pend_txt(t_), ritmo=0.14) for t_ in mc_g[1:]], run_time=0.6)
        self.play(Create(mc_ok), run_time=0.35)
        self.ponte_log("B1-3.5 mini-cartão ENSINO MÉDIO linha 2 ✓")
        self.degrau("B1-3.5", "dE/dt = -b x'^2 = -b v^2 <= 0")
        t_mc_on = self.tc()

        # Gatilho 6 (B1-3.6): ZERA ONDE v = 0: A ESCADA + pontinhos laranja nos degraus planos
        self.b()
        l3_6 = col(6, [("@ZERA ONDE ", WH), ("v", VEL), ("=0", WH), ("@: A ESCADA", WH)])
        self.esc_fala(l3_6, extra=(LaggedStart(*[GrowFromCenter(pt) for pt in pts_v0], lag_ratio=0.10),))

        # v3 (laço): o ciclo recomeça sozinho a 0,5× (bloco volta em 0,5 s, curva já desenhada, cursor revarre).
        # Espera uma passada com tau ≥ 1,30 s (degrau plano da escada) para a marca 07.
        for _ in range(int(9.5 * FPS)):
            if lac3[0] is not None and lac3[0].fase()[0] == "run" and lac3[0].tau() >= 1.30 and lac3[0].tau() < 1.6:
                break
            self.wait(1 / FPS)
        self.marca("07_B1-3_energia_escada")
        # Mantém o mini-cartão pelo menos ~3,5 s e depois faz FadeOut antes de encerrar
        espera_mc = max(0.3, 3.5 - (self.tc() - t_mc_on))
        self.wait(min(espera_mc, max(0.3, self.resta() - 0.9)))
        if lac3[0] is not None:
            fecha_laco(self, lac3[0], self.alvo / FPS - 0.3 - 0.45)
        self.play(FadeOut(mc_g), FadeOut(mc_ok), run_time=0.4)
        self.remove(mc_g, mc_ok)
        self.encerra()
