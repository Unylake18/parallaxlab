"""yt_0080 · PB3 = B3-1 reservatório · B3-2 conta do Q · B3-3 três caras · B3-4 quando apropriado (alvos 15–19)."""
from u80 import *  # noqa: F401,F403
from k80 import _nglifos  # noqa: F401
from sec_b1 import LS, m_, k_, b_, F0_, v_, A_, w_, w0_, ig_res  # noqa: F401

PMX = (r"P_{\mathrm{m\acute{a}x}}", KC)
GAM = (r"\gamma", HEAT)
Q_ = ("Q", WH)


def etiqueta_q(x, y, s_, size=17):
    """Etiqueta Q em moldura turquesa (centro x, y)."""
    t = tx(s_, x, y, size=size, cor=WH)
    r = moldura(x - t.width / 2 - 0.18, y - 0.24, x + t.width / 2 + 0.18, y + 0.24)
    return VGroup(r, t)


def mold_de(l):
    return moldura(l.get_left()[0] - 0.14, l.get_bottom()[1] - 0.15, l.get_right()[0] + 0.14, l.get_top()[1] + 0.13)


class PB3(Base):
    ANTES = "LARGURA VEZES TEMPO"

    def corpo(self):
        self.lembE = canto_lembrete(["E", "=", HALF, k_, A_, "^2"])
        self.add(self.lembE)
        self.persiste(self.lembE)
        self.b31()
        self.b32()
        self.b33()
        self.b34()

    # ═══════════════════════════════════════════════════════════════════════
    # B3-1 · O FATOR DE QUALIDADE (alvo 15)
    # ═══════════════════════════════════════════════════════════════════════
    def b31(self):
        self.an("B3-1")
        ig = ig_res()
        bc, ap, rots = bancada_viva(self, 1.0, ig, nome="B3-1 água ω₀")
        self.add(rots)
        self.titulo("O FATOR DE QUALIDADE", rt=0.7, extra=(ap.ver(), *E(rots, ritmo=0.4)))
        y = LIN

        # Gatilho 0 (B3-1.1): duas sublinhas
        self.b()
        l1a = col(0, [Q_, "=", "2", r"\pi", r"\times", ("@ENERGIA GUARDADA", WH)])
        l1b = L([r"\div", ("@ENERGIA PERDIDA POR CICLO", HEAT)], y[1], x=COLX + 0.62)
        self.esc(l1a, rmax=2.0)
        self.esc(l1b, rmax=2.0)
        self.degrau("B3-1.1", "Q = 2π × guardada ÷ perdida por ciclo")

        # Gatilho 1 (B3-1.p1): o reservatório; fatias por volta do motor
        self.b()
        y0, y1 = -3.15, -1.2
        hn = 0.25 / 0.20 * 1.52
        cont = Rectangle(width=1.0, height=y1 - y0).set_stroke(WH, 2.2).set_fill(opacity=0).move_to(P3(-4.0, (y0 + y1) / 2))
        nivel = Rectangle(width=0.92, height=hn).set_stroke(width=0).set_fill(WH, 0.85).move_to(P3(-4.0, y0 + 0.04 + hn / 2))
        lg = tx("GUARDADA 0,25 J", -4.0, y1 + 0.52, size=14, cor=WH, minimo=17.0)
        lmo = tx("MOTOR", -5.75, -1.3, size=14, cor=KC, minimo=17.0)
        lam = tx("AMORTECEDOR", -2.25, -1.3, size=14, cor=HEAT, minimo=17.0)
        leg = tx("0,20 J POR VOLTA ENTRA E SAI", -4.0, -3.5, size=13, cor=GEO, minimo=17.0)
        fy = y0 + 0.04 + 1.52 / 2
        fc = Rectangle(width=0.5, height=1.52).set_stroke(width=0).set_fill(KC, 0.9)
        fh = Rectangle(width=0.5, height=1.52).set_stroke(width=0).set_fill(HEAT, 0.9)
        setas = VGroup(SetaF((-5.4, fy), (-4.8, fy), KC, w=2.2, ponta=0.14, larg=0.11), SetaF((-3.2, fy), (-2.6, fy), HEAT, w=2.2, ponta=0.14, larg=0.11))
        t0 = {"v": None}

        def fase():
            if t0["v"] is None:
                return 0, 0.0
            s_ = self.tc() - t0["v"]
            return int(s_ // T0), (s_ % T0) / 0.9

        def up_c(m):
            n, u = fase()
            u = min(1.0, u)
            e = suave(u)
            m.move_to(P3(-6.0 + 2.0 * e, fy)).set_fill(KC, 0.9 * (1 - max(0.0, (u - 0.75) / 0.25)) if t0["v"] is not None else 0)

        def up_h(m):
            n, u = fase()
            u = min(1.0, u)
            e = suave(u)
            m.move_to(P3(-4.0 + 2.0 * e, fy)).set_fill(HEAT, 0.9 * min(1.0, u / 0.25) * (1 - max(0.0, (u - 0.85) / 0.15)) if t0["v"] is not None else 0)
        fc.add_updater(up_c)
        fh.add_updater(up_h)
        cnt = tx("VOLTA 1", -4.0, -0.98, size=16, cor=VEL)
        ult = {"n": 1}

        def up_n(m):
            n, _ = fase()
            if n + 1 != ult["n"]:
                ult["n"] = n + 1
                m.become(tx(f"VOLTA {n + 1}", -4.0, -0.98, size=16, cor=VEL))
                m._esc = True
        self.play(Create(cont), FadeIn(nivel), *E(lg, ritmo=0.45), run_time=0.9)
        self.add(fh, fc)
        t0["v"] = self.tc()
        self.play(*E(lmo, lam, setas, cnt, ritmo=0.45), run_time=0.9)
        cnt.add_updater(up_n)
        self.play(*E(leg, ritmo=0.45), run_time=0.8)
        self.reserv = VGroup(cont, nivel, lg, lmo, lam, leg, fc, fh, setas, cnt)

        # Gatilho 2 (B3-1.2): E = ½kA² voa do canto
        self.b()
        p2 = ["E", "=", HALF, k_, A_, "^2"]
        l2 = col(2, p2)
        self.voa(self.lembE, l2, rt=0.9, nota="E = ½kA² do canto (B1-5.5)")
        self.remove(self.lembE)
        self._reg_pena(l2)
        self.degrau("B3-1.2", "E = ½kA² (constante na ressonância)")

        # Gatilho 3 (B3-1.3): duas sublinhas
        self.b()
        l3a = col(3, [("@PERDA", HEAT), "=", (PMT, KC), r"\cdot", ("T", VEL), "=", HALF, b_, (r"\omega_0^2", VEL), A_, "^2", r"\cdot", "2", r"\pi", "/", w0_])
        l3b = L(["=", r"\pi", b_, w0_, A_, "^2"], y[4], x=COLX + 0.08)
        self.esc(l3a, rmax=2.0)
        self.esc(l3b, rmax=2.0)
        self.degrau("B3-1.3", "perda = ⟨P⟩·T = ½bω₀²A²·2π/ω₀ = πbω₀A²")

        # Gatilho 4 (B3-1.4)
        self.b()
        l4 = col(5, [("@ÁGUA:", AGUA_C), "E", "=", HALF, r"\cdot", ("20", KM), r"\cdot", ("0{,}158", X), "^2", "=", ("0{,}25", WH), r"\,\mathrm{J}"])
        self.esc(l4)
        self.degrau("B3-1.4", "água: E = ½·20·0,158² = 0,25 J")

        # Gatilho 5 (B3-1.5)
        self.b()
        l5 = col(6, [("@ÁGUA: PERDA", HEAT), "=", ("0{,}20", KC), (r"\,\mathrm{W}", KC), r"\cdot", ("0{,}99", VEL), (r"\,\mathrm{s}", VEL), "=", ("0{,}20", HEAT), (r"\,\mathrm{J}", HEAT)])
        self.esc(l5)
        self.degrau("B3-1.5", "água: perda = 0,20 W · 0,99 s = 0,20 J")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("15_B3-1_definicao_Q")
        self.fecha_ancora()

    # ═══════════════════════════════════════════════════════════════════════
    # B3-2 · A CONTA DO Q (alvo 16)
    # ═══════════════════════════════════════════════════════════════════════
    def b32(self):
        self.an("B3-2")
        # bancadas do gancho (curso D = 0,5 cm: com 2 cm o ar no ritmo passaria de 63 cm e o bloco atravessaria o cilindro)
        iga = integ_estac(W0, B_AGUA, tmax=200.0, D_=D_H1, nome="B3-2 água ω₀ D=0,5")
        igr = integ_estac(W0, B_AR, tmax=200.0, D_=D_H1, nome="B3-2 ar ω₀ D=0,5")
        ba, apa, ra = bancada_viva(self, 1.0, iga, nome="B3-2 água", D_=D_H1, liq="ÁGUA")
        br, apr, rr_ = bancada_viva(self, -2.0, igr, nome="B3-2 ar", D_=D_H1, liq="AR")
        self.add(ra, rr_)
        self.titulo("A CONTA DO Q", rt=0.7, extra=(apa.ver(), apr.ver(), *E(ra, rr_, ritmo=0.4)))
        y = LIN

        # Gatilho 0 (B3-2.1)
        self.b()
        p1 = [Q_, "=", "2", r"\pi", r"\cdot", HALF, k_, A_, "^2", "/", "(", r"\pi", b_, w0_, A_, "^2", ")"]
        l1 = col(0, p1)
        self.esc(l1)
        self.degrau("B3-2.1", "Q = 2π·½kA² / (πbω₀A²)")

        # Gatilho 1 (B3-2.2): 2π·½ com π vira 1; A² riscado (glyph map)
        self.b()
        riscos = [risco(l1, I(p1, 7, 8)), risco(l1, I(p1, 14, 15)), risco(l1, I(p1, 2, 3, 4, 5), cor=WH), risco(l1, I(p1, 11), cor=WH)]
        self.play(*[Create(r) for r in riscos], run_time=0.7)
        p2 = [Q_, "=", k_, "/", "(", b_, w0_, ")"]
        l2 = col(1, p2)
        mp = [(I(p1, 0), I(p2, 0)), (I(p1, 1), I(p2, 1)), (I(p1, 6), I(p2, 2)), (I(p1, 9), I(p2, 3)), (I(p1, 10), I(p2, 4)),
              (I(p1, 12), I(p2, 5)), (I(p1, 13), I(p2, 6)), (I(p1, 16), I(p2, 7))]
        self.gm("B3-2.1→2.2 2π·½/π = 1, A² cancela", l1, l2, mp, rt=1.3, copia=True)
        self.degrau("B3-2.2", "Q = k/(bω₀)")

        # Gatilho 2 (B3-2.3)
        self.b()
        l3 = col(2, [k_, "=", m_, (r"\omega_0^2", VEL), r"\;\Rightarrow\;", Q_, "=", m_, w0_, "/", b_])
        self.esc(l3)
        self.degrau("B3-2.3", "k = mω₀² ⇒ Q = mω₀/b")

        # Gatilho 3 (B3-2.4)
        self.b()
        l4 = col(3, [Q_, "=", RZ([k_, m_]), "/", b_])
        self.esc(l4)
        self.play(Create(mold_de(l4)), run_time=0.5)
        self.degrau("B3-2.4", "Q = √(km)/b")

        # Gatilho 4 (B3-2.5)
        self.b()
        l5 = col(4, [("@ÁGUA:", AGUA_C), Q_, "=", RZ([("20", KM), r"\cdot", ("0{,}50", MAS)]), "/", ("0{,}40", HEAT), "=",
                     r"\sqrt{10}", "/", ("0{,}40", HEAT), "=", ("7{,}9", WH)])
        self.esc(l5, reserva=0.85)
        qa = etiqueta_q(-4.0, 1.0 + 1.35, "Q = 7,9")
        self.play(*E(qa, ritmo=0.45), run_time=0.7)
        self.degrau("B3-2.5", "água: √10/0,40 = 7,9")

        # Gatilho 5 (B3-2.6)
        self.b()
        l6 = col(5, [("@AR:", AR_C), Q_, "=", r"\sqrt{10}", "/", ("0{,}10", HEAT), "=", ("31{,}6", WH)])
        self.esc(l6)
        qr = etiqueta_q(-4.0, -2.0 + 1.35, "Q = 31,6")
        self.play(*E(qr, ritmo=0.45), run_time=0.7)
        self.degrau("B3-2.6", "ar: √10/0,10 = 31,6")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("16_B3-2_conta_Q")
        self.fecha_ancora()

    # ═══════════════════════════════════════════════════════════════════════
    # B3-3 · AS TRÊS CARAS DO Q (alvos 17–18)
    # ═══════════════════════════════════════════════════════════════════════
    def b33(self):
        self.an("B3-3")
        OA = (-6.0, -3.0)
        eA = painel_eixos(*OA, 5.3, 5.15, hneg=0.0, rot_x=W, roty=(("A", X),))
        eA[-1].set_color(VEL)
        self.titulo("AS TRÊS CARAS DO Q", rt=0.7, extra=(*E(eA, ritmo=0.3),))
        y = LIN
        A0 = amp(0.0, B_AGUA)
        Ar = amp(W0, B_AGUA)

        # Gatilho 0 (B3-3.p1): primeira cara, ALTURA
        self.b()
        sxa = 2.5 / W0
        sya = 1 / 0.032
        curA = ValueTracker(0.0)
        cA = curva_w(lambda v: amp(v, B_AGUA), curA.get_value, lambda v: OA[0] + v * sxa, OA[1], sya, X, 0.0, 2 * W0, w=3.6, n=900)
        mw = VGroup(seg((OA[0] + 2.5, OA[1] - 0.07), (OA[0] + 2.5, OA[1] + 0.07), DIM, 1.6),
                    Fm([(W_0, VEL)], size=24, caneta=False).move_to(P3(OA[0] + 2.5, OA[1] - 0.32)))
        self.add(cA)
        self.play(*E(mw, ritmo=0.35), curA.animate.set_value(2 * W0), run_time=1.4, rate_func=linear)
        yA0, yAr = OA[1] + A0 * sya, OA[1] + Ar * sya
        mk = VGroup(tracejado((OA[0], yAr), (OA[0] + 2.5, yAr), X, 1.3, 0.7), seg((OA[0] - 0.07, yA0), (OA[0] + 0.07, yA0), X, 2.0))
        rA0 = rot([("A(0)", X), "=", ("2", X), (r"\,\mathrm{cm}", X)], OA[0] - 0.12, yA0 + 0.42, size=20, ha="right")
        rAr = rot([("A(", X), w0_, (")", X), "=", ("15{,}8", X), (r"\,\mathrm{cm}", X)], OA[0] + 3.85, yAr + 0.05, size=22)
        lalt = tx("ALTURA", -2.5, 3.2, size=17, cor=WH)
        qalt = etiqueta_q(-2.5, 2.65, "Q", size=19)
        vrA = varredura(self, lambda v: OA[0] + v * sxa, lambda v: OA[1] + amp(v, B_AGUA) * sya, 0.35 * W0, 1.65 * W0, OA[1])
        self.add(vrA)
        seta_alt = SetaF((OA[0] + 2.5 + 0.05, yAr + 0.1), (-2.5 - 0.12, 2.5), WH, w=1.4, ponta=0.1, larg=0.08)
        self.play(*[Create(x) for x in mk], *E(rA0, rAr, lalt, qalt, ritmo=0.3), Create(seta_alt), FadeIn(vrA), run_time=0.8)
        palcoA = VGroup(eA, mw, cA, mk, rA0, rAr, lalt, qalt, vrA, seta_alt)

        # Gatilho 1 (B3-3.1): duas sublinhas
        self.b()
        l1a = col(0, [Q_, "=", ("A(", X), w0_, (")", X), "/", ("A(0)", X), "=", "(", F0_, "/", b_, w0_, ")", "/", "(", F0_, "/", k_, ")"])
        l1b = L(["=", k_, "/", "(", b_, w0_, ")"], y[1], x=COLX + 0.08)
        self.esc(l1a, rmax=2.0)
        self.esc(l1b, rmax=2.0)
        self.degrau("B3-3.1", "Q = A(ω₀)/A(0) = (F₀/bω₀)/(F₀/k) = k/(bω₀)")

        # Gatilho 2 (B3-3.2): 15,8 cm e 2 cm voam das marcas; ✓ linha 1 do mini-cartão
        self.b()
        p2 = [("@ÁGUA:", AGUA_C), ("15{,}8", X), (r"\,\mathrm{cm}", X), "/", ("2", X), (r"\,\mathrm{cm}", X), "=", ("7{,}9", WH)]
        l2 = col(2, p2)
        gl = glifos(l2)
        nt = len(glifos(l2[0]))
        i158 = list(range(nt, nt + _nglifos("15{,}8", M_COL) + _nglifos(r"\,\mathrm{cm}", M_COL)))
        k2 = nt + len(i158) + 1
        i2 = list(range(k2, k2 + 1 + _nglifos(r"\,\mathrm{cm}", M_COL)))
        self.escreve(l2, voos=[(VGroup(*rAr[0][-6:]), i158), (VGroup(*rA0[0][-3:]), i2)], ritmo=0.6, nota="15,8 cm e 2 cm das marcas")
        cart, chk = mini_cartao_em(0, oks=(1,))
        self.play(*E(cart, ritmo=0.25), run_time=0.8)
        self.play(Create(chk), run_time=0.5)
        self.ponte_log("mini-cartão ✓ linha 1 (AMPLITUDE MÁXIMA) no B3-3.2")
        self.degrau("B3-3.2", "água: 15,8 cm / 2 cm = 7,9")
        self.wait(1.4)
        self.marca("17_B3-3_cara_altura")
        self.wait(1.6)
        self.sai(cart, chk)

        # Gatilho 3 (B3-3.p2): segunda cara, LARGURA (a altura sai inteira e vira miniatura)
        self.b()
        miniA = self.miniatura(-7.0, -3.0, "ALTURA", "A")
        self.sai(palcoA)
        pl = PainelP(-6.0, -3.0, L_=5.4, z=1.0, h=3.6)
        eL = pl.eixos(ticks=False)
        apx = rot([(r"\approx", DIM)], pl.ox + 0.15, pl.oy, size=22)
        mwl = pl.marca_w0()
        curL = ValueTracker(0.05)
        cL = pl.curva(B_AGUA, curL.get_value, KC, w=3.6, norm=3.2)
        self.add(cL)
        self.play(*E(eL, apx, mwl, miniA, ritmo=0.3), curL.animate.set_value(2 * W0 + 0.6), run_time=1.4, rate_func=linear)
        wm, wp = wpm(B_AGUA)
        yh = pl.oy + 1.6
        trs = VGroup(tracejado((pl.x(wm), yh), (pl.x(wm), pl.oy), VEL, 1.4, 0.85, dash=0.07),
                     tracejado((pl.x(wp), yh), (pl.x(wp), pl.oy), VEL, 1.4, 0.85, dash=0.07))
        chL = chave_h(pl.x(wm), pl.x(wp), yh, VEL, rot_=[(DW, VEL)], size=22, para_baixo=False)
        llar = tx("LARGURA", -2.5, 3.2, size=17, cor=WH)
        qlar = etiqueta_q(-2.5, 2.65, "Q", size=19)
        self.play(*[Create(t) for t in trs], *E(chL, llar, qlar, ritmo=0.3), run_time=0.7)
        vrL = varredura(self, pl.x, lambda v: pl.oy + pm(v, B_AGUA) / pmax(B_AGUA) * 3.2, W0 - 1.4, W0 + 1.4, pl.oy)
        self.add(vrL)
        self.play(FadeIn(vrL), run_time=0.3)
        seta_lar = SetaF((pl.x(W0) + 0.05, pl.oy + 3.3), (-2.5 - 0.12, 2.5), WH, w=1.4, ponta=0.1, larg=0.08)
        self.play(Create(seta_lar), run_time=0.5)
        palcoL = VGroup(eL, apx, mwl, cL, trs, chL, llar, qlar, vrL, seta_lar)

        # Gatilho 4 (B3-3.3): Δω voa da chave
        self.b()
        p3 = [Q_, "=", w0_, "/", (DW, VEL), "=", w0_, "/", "(", b_, "/", m_, ")", "=", m_, w0_, "/", b_]
        l3 = col(3, p3)
        self.escreve(l3, voos=[(chL[1], I(p3, 4))], ritmo=0.6, nota="Δω da chave")
        self.degrau("B3-3.3", "Q = ω₀/Δω = ω₀/(b/m) = mω₀/b")

        # Gatilho 5 (B3-3.4)
        self.b()
        l4 = col(4, [("@ÁGUA:", AGUA_C), ("6{,}32", VEL), "/", ("0{,}80", VEL), "=", ("7{,}9", WH)])
        self.esc(l4)
        self.degrau("B3-3.4", "água: 6,32/0,80 = 7,9")

        # Gatilho 6 (B3-3.p3): terceira cara, TEMPO (a largura sai e vira miniatura)
        self.b()
        miniL = self.miniatura(-7.0, -1.0, "LARGURA", "P")
        self.sai(palcoL)
        self.play(*E(miniL, ritmo=0.4), run_time=0.7)
        sxn = 1 / 6.7                 # 1 u = 6,7 idas e voltas
        taxa = 2.0                    # cursor em 2× (o ar precisa de 32 voltas)
        palcoT = VGroup()
        rr = Rel(self, taxa=taxa, tmax=5.6 / sxn * T0)
        for b_v, oy, cor, nome, qq in ((B_AGUA, 1.0, AGUA_C, "ÁGUA", "Q = 7,9"), (B_AR, -2.0, AR_C, "AR", "Q = 31,6")):
            eT = painel_eixos(-6.0, oy, 5.85, 1.15, hneg=1.15, rot_x=None, roty=None)
            wd = math.sqrt(W0 ** 2 - (b_v / (2 * M)) ** 2)
            lv = integ_livre(1.0, b_v, tmax=5.7 / sxn * T0 + 1)
            cT = curva_t(lambda t, lv=lv: lv.x(t), rr, -6.0, oy, sxn / T0, 1.05, cor, 5.6 / sxn * T0, w=2.0, n=2600)
            ts = np.linspace(0, 5.6 / sxn * T0, 200)
            env = pct(-6.0 + ts * sxn / T0, oy + 1.05 * np.exp(-(b_v / (2 * M)) * ts), WH, w=1.4, op=0.7)
            qn = qf(b_v)
            xq = -6.0 + qn * sxn
            vq = tracejado((xq, oy - 1.15), (xq, oy + 1.15), VEL, 1.5, 0.9, dash=0.08)
            l4p = tx("4 %", xq + 0.45, oy + 0.55, size=14, cor=WH, minimo=17.0)
            lt = tx(f"{nome}  {qq}", -5.3, oy + 1.38, size=15, cor=cor)
            self.add(cT)
            palcoT.add(eT, cT, env, vq, l4p, lt)
            self.play(*E(eT, lt, ritmo=0.4), *E(env, ritmo=0.5), run_time=0.7)
            palcoT._vq = getattr(palcoT, "_vq", []) + [(vq, l4p)]
            print(f"[din] B3-3 livre b={b_v}: após Q voltas a amplitude é {lv.x(qn * 2 * math.pi / wd) * 100:.2f} % (e^-π = 4,32 %)")
        lid = tx("IDAS E VOLTAS", -3.0, -3.42, size=14, cor=WH, minimo=17.0)
        ltem = tx("TEMPO", -1.0, 3.4 - 0.1, size=17, cor=WH)
        qtem = etiqueta_q(-1.0, 2.75, "Q", size=19)
        rr.liga()
        self.play(*E(lid, ltem, qtem, ritmo=0.45), run_time=0.8)
        xq0 = -6.0 + qf(B_AGUA) * sxn
        seta_tem = SetaF((xq0 + 0.05, 1.0 + 1.15), (-1.0 - 0.1, 2.5), WH, w=1.4, ponta=0.1, larg=0.08)
        self.play(Create(seta_tem), run_time=0.5)
        palcoT.add(lid, ltem, qtem, seta_tem)

        # Gatilho 7 (B3-3.5)
        self.b()
        l5 = col(5, [GAM, r"\cdot", Q_, ("T_0", VEL), "=", "(", w0_, "/", "2", Q_, ")", r"\cdot", "(", Q_, r"\cdot", "2", r"\pi", "/", w0_, ")", "=", r"\pi"])
        self.esc(l5)
        self.degrau("B3-3.5", "γ = ω₀/2Q, T₀ = 2π/ω₀ ⇒ γ·QT₀ = π")

        # Gatilho 8 (B3-3.6): marcas em n = Q
        self.b()
        self.play(*[Create(v) for v, _ in palcoT._vq], *E(*[l for _, l in palcoT._vq], ritmo=0.45), run_time=0.8)
        l6 = col(6, [("@EM Q IDAS E VOLTAS: AMPLITUDE", WH), (r"\times", HEAT), (r"e^{-\pi}", HEAT), r"\approx", ("4", X), (r"\,\%", X)])
        self.esc(l6)
        self.degrau("B3-3.6", "depois de Q idas e voltas: × e^{−π} ≈ 4 %")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("18_B3-3_cara_tempo")
        self.fecha_ancora()

    def miniatura(self, cx, cy, rotulo, tipo):
        """Miniatura de 1 u (lembrete) da cara anterior, centrada em (cx, cy)."""
        box = Square(1.0).set_stroke(GEO, 1.6).set_fill(CARD, 0.6).move_to(P3(cx, cy))
        ws = np.linspace(0.6 * W0, 1.4 * W0, 120)
        if tipo == "A":
            ys = np.array([amp(v, B_AGUA) for v in np.linspace(0.05, 2 * W0, 120)])
            cor = X
        else:
            ys = np.array([pm(v, B_AGUA) for v in ws])
            cor = KC
        ys = ys / ys.max()
        xs = cx - 0.42 + 0.84 * np.linspace(0, 1, 120)
        c = pc(xs, cy - 0.38 + 0.72 * ys, cor, w=2.2)
        t = tx(rotulo, cx, cy + 0.68, size=13, cor=GEO, minimo=17.0)
        return VGroup(box, c, t)

    # ═══════════════════════════════════════════════════════════════════════
    # B3-4 · QUANDO APROPRIADO (alvo 19)
    # ═══════════════════════════════════════════════════════════════════════
    def b34(self):
        self.an("B3-4")
        sl = selo_em(-4.0)
        xr0, xr1, yr = -7.0, -1.0, -2.0
        lq = lambda q: xr0 + (xr1 - xr0) * math.log10(q / 0.3) / math.log10(100 / 0.3)    # noqa: E731
        reg = VGroup(seg((xr0, yr), (xr1, yr), DIM, 2.0))
        for q, s_ in ((1, "1"), (10, "10"), (100, "100")):
            reg.add(seg((lq(q), yr - 0.08), (lq(q), yr + 0.08), DIM, 1.6), tx(s_, lq(q), yr - 0.32, size=14, cor=DIM, bold=False, minimo=17.0))
        for q in (0.5, 2, 5, 20, 50):
            reg.add(seg((lq(q), yr - 0.06), (lq(q), yr + 0.06), DIM, 1.4))
        lreg = tx("RÉGUA DE Q (ESCALA LOG)", -4.0, yr - 0.72, size=13, cor=GEO, minimo=17.0)
        mag = VGroup(seg((lq(7.9), yr - 0.13), (lq(7.9), yr + 0.13), AGUA_C, 2.6), tx("ÁGUA 7,9", lq(7.9), yr - 0.32 - 0.0, size=13, cor=AGUA_C, minimo=17.0).shift(UP * 0.0))
        mag[1].move_to(P3(lq(7.9) - 0.05, yr + 0.36))
        mar = VGroup(seg((lq(31.6), yr - 0.13), (lq(31.6), yr + 0.13), AR_C, 2.6))
        mar.add(tx("AR 31,6", lq(31.6) + 0.05, yr + 0.36, size=13, cor=AR_C, minimo=17.0))
        self.titulo("QUANDO APROPRIADO", rt=0.7, extra=(*E(sl, ritmo=0.35), *E(reg, ritmo=0.35)))
        self.play(*E(lreg, mag, mar, ritmo=0.45), run_time=0.9)
        self.ponte_log("selo O QUE O ENSINO MÉDIO NÃO MOSTRA (B3-4)")
        y = LS

        # Gatilho 0 (B3-4.1)
        self.b()
        l1 = L([GAM, "/", w0_, "=", "(", b_, "/2", m_, ")", "/", w0_, "=", "1", "/", "(2", Q_, ")"], y[0])
        self.esc(l1)
        self.degrau("B3-4.1", "γ/ω₀ = (b/2m)/ω₀ = 1/(2Q)")

        # Gatilho 1 (B3-4.2)
        self.b()
        l2 = L([(r"\omega_d", VEL), "=", w0_, RZ(["1", "-", "1", "/", "4", ("Q", WH), "^2"])], y[1])
        self.esc(l2)
        self.degrau("B3-4.2", "ω_d = ω₀√(1 − 1/4Q²)")

        # Gatilho 2 (B3-4.3)
        self.b()
        l3 = L([(r"\omega_{\mathrm{pico}}", VEL), "=", w0_, RZ(["1", "-", "1", "/", "2", ("Q", WH), "^2"])], y[2])
        self.esc(l3)
        self.degrau("B3-4.3", "ω_pico = ω₀√(1 − 1/2Q²)")

        # Gatilho 3 (B3-4.4): crítico e sem pico + marcas na régua
        self.b()
        l4 = L([("@CRÍTICO:", WH), Q_, "=", HALF, r"\;\cdot\;", ("@SEM PICO:", WH), Q_, r"\le", "1", "/", r"\sqrt{2}", r"\approx", ("0{,}71", WH)], y[3])
        self.esc(l4, reserva=0.95)
        mcr = VGroup(seg((lq(0.5), yr - 0.13), (lq(0.5), yr + 0.13), WH, 2.4), tx("½ CRÍTICO", lq(0.5) - 0.05, yr + 0.36, size=13, cor=WH, minimo=17.0))
        msp = VGroup(seg((lq(0.707), yr - 0.13), (lq(0.707), yr + 0.13), WH, 2.4), tx("0,71 SEM PICO", lq(0.707) + 0.35, yr + 0.68, size=13, cor=WH, minimo=17.0))
        self.play(*E(mcr, msp, ritmo=0.45), run_time=0.8)
        self.degrau("B3-4.4", "crítico Q = ½; sem pico Q ≤ 0,71")

        # Gatilho 4 (B3-4.p1): a tabela nasce linha a linha
        self.b()
        XC = [-7.2, -5.5, -3.4, -1.5]
        cab = VGroup(tx("Q", XC[0], 2.15, size=14, cor=GEO, minimo=17.0), tx("PERDA NO 1º CICLO", XC[1], 2.15, size=13, cor=GEO, minimo=17.0),
                     rot([("2", GEO), (r"\pi", GEO), ("/", GEO), ("Q", GEO)], XC[2], 2.15, size=20),
                     rot([(r"\omega_{\mathrm{pico}}", GEO), ("/", GEO), (r"\omega_0", GEO)], XC[3], 2.15, size=20))
        lin_cab = seg((-7.6, 1.85), (-0.6, 1.85), GEO, 1.2, 0.6)
        self.play(*E(cab, ritmo=0.45), Create(lin_cab), run_time=0.9)
        # marcador da régua (tracinho vertical branco de 0,3 u) e caixa teal que ANDAM de uma linha para outra (leitura da tabela)
        rows = []
        st = {"t0": self.tc(), "yb": None, "xm": None}
        caixa = moldura(-7.6, -0.24, -0.6, 0.24, cor=TURQ)
        caixa.set_stroke(opacity=0)
        mkr = seg((lq(100), yr - 0.15), (lq(100), yr + 0.15), WH, 3.0)
        mkr.set_stroke(opacity=0)

        def anda(m, dt):
            if not rows:
                return
            i = int((self.tc() - st["t0"]) / 2.6) % len(rows)
            yy, qq = rows[i]
            a = 1 - math.exp(-6 * dt)
            st["yb"] = yy if st["yb"] is None else st["yb"] + (yy - st["yb"]) * a
            xq = lq(qq)
            st["xm"] = xq if st["xm"] is None else st["xm"] + (xq - st["xm"]) * a
            caixa.move_to(P3(-4.1, st["yb"])).set_stroke(TURQ, 2.2, 1)
            mkr.put_start_and_end_on(P3(st["xm"], yr - 0.15), P3(st["xm"], yr + 0.15)).set_stroke(WH, 3.0, 1)
        drv = Mobject()
        drv.add_updater(anda)
        self.add(drv, caixa, mkr)
        dados = [("100", "6,1 %", "6,3 %", "1,000"), ("31,6", "18 %", "20 %", "1,000"), ("7,9", "55 %", "79 %", "0,996"), ("1", "100 %", "628 %", "0,71")]
        YS = [1.45, 0.85, 0.25, -0.35]
        linhas = []
        QS = (100, 31.623, 7.906, 1.0)

        def escreve_linha(k):
            a, b, c, d = dados[k]
            ln = VGroup(*[tx(s_, x_, YS[k], size=15, cor=WH, bold=False) for s_, x_ in zip((a, b, c, d), XC)])
            linhas.append(ln)
            rows.append((YS[k], QS[k]))
            self.play(*E(ln, ritmo=0.4), run_time=0.8)
        escreve_linha(0)
        st["t0"] = self.tc() - 0.01
        escreve_linha(1)
        for q in (100, 31.623, 7.906, 1.0):
            print(f"[din] B3-4 Q={q}: perda real 1º ciclo livre {100 * (1 - math.exp(-2 * math.pi / q)):.1f} %; 2π/Q {100 * 2 * math.pi / q:.1f} %; "
                  f"ω_pico/ω₀ {math.sqrt(max(0, 1 - 1 / (2 * q * q))):.3f}")

        # Gatilho 5 (B3-4.p2): com Q oito já desvia — a linha da água acende em turquesa
        self.b()
        escreve_linha(2)
        st["t0"] = self.tc() - 2 * 2.6

        # Gatilho 6 (B3-4.p3): passa de uns dez — faixa turquesa Q 10..100
        self.b()
        fx = Rectangle(width=lq(100) - lq(10), height=0.16).set_stroke(width=0).set_fill(TURQ, 0.55).move_to(P3((lq(10) + lq(100)) / 2, yr))
        lfx = tx("Q GRANDE: TUDO BATE", (lq(10) + lq(100)) / 2, yr + 0.72, size=14, cor=TURQ, minimo=17.0)
        self.play(GrowFromEdge(fx, LEFT), *E(lfx, ritmo=0.45), run_time=0.9)
        escreve_linha(3)
        st["t0"] = self.tc() - 3 * 2.6

        # Gatilho 7 (B3-4.5)
        self.b()
        l5 = L([("@LARGURA:", WH), (DW, VEL), "=", w0_, "/", Q_, ("@VALE SEMPRE", TURQ)], y[4])
        self.esc(l5)
        self.degrau("B3-4.5", "Δω = ω₀/Q vale sempre")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("19_B3-4_quando_apropriado")
        self.fecha_ancora()
