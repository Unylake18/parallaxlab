"""yt_0080 · PB4 = B4-1 lorentziana · B4-2 cordilheira (Three.js) · B4-3 rádio · B4-4 o preço da seletividade (alvos 20–25)."""
from u80 import *  # noqa: F401,F403
from sec_b1 import LS, m_, k_, b_, F0_, v_, A_, w_, w0_  # noqa: F401
from k80_cord2 import *  # noqa: E402,F401,F403
from k80_cord2 import C2_F0, C2_K, C2_M, C2_W0, c2_X, c2_Y, c2_wpm  # noqa: E402

PMX = (r"P_{\mathrm{m\acute{a}x}}", KC)
Q_ = ("Q", WH)


def mold_de(l):
    return moldura(l.get_left()[0] - 0.14, l.get_bottom()[1] - 0.15, l.get_right()[0] + 0.14, l.get_top()[1] + 0.13)


class PB4(Base):
    ANTES = "QUANDO APROPRIADO"

    def corpo(self):
        self.b41()
        self.b42()
        self.b43()
        self.b44()

    # ═══════════════════════════════════════════════════════════════════════
    # B4-1 · PERTO DO PICO, A MESMA FORMA (alvo 20)
    # ═══════════════════════════════════════════════════════════════════════
    def b41(self):
        self.an("B4-1")
        O = (-7.0, -2.0)
        xw = lambda v: -4.0 + (v - W0) / 0.2      # noqa: E731
        ex = painel_eixos(*O, 6.3, 3.3, hneg=0.0, rot_x=None, roty=((PMT, KC), ("/", WH), PMX))
        rx = rot([(W, VEL), "-", w0_], 0.05, O[1] + 0.3, size=22)
        tk = VGroup()
        for d_, s_ in ((-0.6, "−0,6"), (0.0, "0"), (0.6, "+0,6")):
            tk.add(seg((xw(W0 + d_), O[1] - 0.07), (xw(W0 + d_), O[1] + 0.07), DIM, 1.5), tx(s_, xw(W0 + d_), O[1] - 0.3, size=14, cor=DIM, bold=False, minimo=17.0))
        cur = ValueTracker(W0 - 0.6)
        g2 = (B_AR / (2 * M)) ** 2
        cE = curva_w(lambda v: pm(v, B_AR) / pmax(B_AR), cur.get_value, xw, O[1], 3.0, KC, W0 - 0.6, W0 + 0.6, w=3.8, n=800)
        self.add(cE)
        self.titulo("PERTO DO PICO, A MESMA FORMA", rt=0.7, extra=(*E(ex, rx, tk, ritmo=0.35),))
        self.play(cur.animate.set_value(W0 + 0.6), run_time=2.6, rate_func=linear)
        vr = varredura(self, xw, lambda v: O[1] + pm(v, B_AR) / pmax(B_AR) * 3.0, W0 - 0.55, W0 + 0.55, O[1])
        self.add(vr)
        lar = tx("AR · Q = 31,6", -2.0, 1.45, size=14, cor=AR_C, ha="left", minimo=17.0)
        lex = tx("EXATA", -1.95, 1.05, size=14, cor=KC, ha="left", minimo=17.0)
        amo1 = seg((-2.65, 1.05), (-2.05, 1.05), KC, 3.4)
        amo2 = tracejado((-2.65, 0.65), (-2.05, 0.65), WH, 2.2, 0.95, dash=0.1)
        self.play(*E(lar, lex, ritmo=0.45), Create(amo1), FadeIn(vr), run_time=0.7)
        y = LIN

        # Gatilho 0 (B4-1.1): duas sublinhas
        self.b()
        l1a = col(0, [k_, "/", w_, "-", m_, w_, "=", m_, "(", (r"\omega_0^2", VEL), "-", (W + "^2", VEL), ")", "/", w_])
        l1b = L(["=", m_, "(", w0_, "-", w_, ")", "(", w0_, "+", w_, ")", "/", w_], y[1], x=COLX + 0.08)
        self.esc(l1a, rmax=2.0)
        self.esc(l1b, rmax=2.0)
        self.degrau("B4-1.1", "k/ω − mω = m(ω₀² − ω²)/ω = m(ω₀ − ω)(ω₀ + ω)/ω")

        # Gatilho 1 (B4-1.2): chave (ω₀ + ω)/ω ≈ 2
        self.b()
        g = l1b[0]
        p1b = ["=", m_, "(", w0_, "-", w_, ")", "(", w0_, "+", w_, ")", "/", w_]
        alvo = VGroup(*[g[i] for i in I(p1b, 7, 8, 9, 10, 11, 12, 13)])
        ch = chave_h(alvo.get_left()[0], alvo.get_right()[0], alvo.get_bottom()[1] - 0.1, VEL, rot_=[(r"\approx", VEL), ("2", VEL)], size=20)
        self.play(*E(ch, ritmo=0.5), run_time=0.7)
        l2 = col(2, [w_, r"\approx", w0_, ":", r"\;", r"\approx", "2", m_, "(", w0_, "-", w_, ")"])
        self.esc(l2)
        self.play(FadeOut(ch), run_time=0.35)
        self.remove(ch)
        self.degrau("B4-1.2", "ω ≈ ω₀: (ω₀ + ω)/ω ≈ 2 ⇒ ≈ 2m(ω₀ − ω)")

        # Gatilho 2 (B4-1.3): a lorentziana desenha por cima
        self.b()
        l3 = col(3, [(PMT, KC), r"\approx", PMX, r"\cdot", "(", b_, "/2", m_, ")^2", "/", "[(", w_, "-", w0_, ")^2", "+", "(", b_, "/2", m_, ")^2]"])
        curL = ValueTracker(W0 - 0.6)
        cL = curva_w(lambda v: g2 / ((v - W0) ** 2 + g2), curL.get_value, xw, O[1], 3.0, WH, W0 - 0.6, W0 + 0.6, w=2.0, n=800)
        # tracejado vivo: a lorentziana em traço branco interrompido (DashedVMobject recalculado)
        cLd = VMobject()

        def up_d(m):
            cL.update()
            m.become(DashedVMobject(cL, num_dashes=60, dashed_ratio=0.55).set_stroke(WH, 2.2, 0.95))
        cLd.add_updater(up_d)
        llo = tx("LORENTZIANA", -1.95, 0.65, size=14, cor=WH, ha="left", minimo=17.0)
        self.add(cLd)
        # a conta é escrita enquanto a lorentziana é traçada por cursor (mesmo trecho da fala)
        self.esc(l3, extra=(curL.animate(rate_func=linear).set_value(W0 + 0.6), *E(llo, ritmo=0.45), Create(amo2)))
        cLd.clear_updaters()
        self.degrau("B4-1.3", "lorentziana (Breit-Wigner)")

        # Gatilho 3 (B4-1.4): meia potência em ω₀ ± b/2m
        self.b()
        hb = B_AR / (2 * M)
        trs = VGroup(tracejado((xw(W0 - hb), O[1] + 1.5), (xw(W0 - hb), O[1]), VEL, 1.5, 0.85, dash=0.07),
                     tracejado((xw(W0 + hb), O[1] + 1.5), (xw(W0 + hb), O[1]), VEL, 1.5, 0.85, dash=0.07))
        e_ar = abs(pm(W0 + hb, B_AR) / pmax(B_AR) - 0.5) / 0.5 * 100
        hba = B_AGUA / (2 * M)
        e_ag = abs(pm(W0 + hba, B_AGUA) / pmax(B_AGUA) - 0.5) / 0.5 * 100
        print(f"[din] B4-1 erro da lorentziana na meia potência: ar {e_ar:.2f} %, água {e_ag:.2f} %")
        ler = tx("ERRO NA MEIA POTÊNCIA: AR 0,8 % · ÁGUA 3,2 %", -4.0, -3.2, size=14, cor=GEO, minimo=17.0)
        l4 = col(4, [("@MEIA POTÊNCIA:", WH), w0_, r"\pm", b_, "/2", m_])
        self.play(*[Create(t) for t in trs], run_time=0.6)
        self.esc(l4)
        self.play(*E(ler, ritmo=0.45), run_time=0.8)
        self.degrau("B4-1.4", "meia potência em ω₀ ± b/2m")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("20_B4-1_lorentziana")
        self.fecha_ancora()

    # ═══════════════════════════════════════════════════════════════════════
    # B4-2 · A CORDILHEIRA DA RESSONÂNCIA (Three.js; alvos 21–23)
    # ═══════════════════════════════════════════════════════════════════════
    def b42(self):
        self.an("B4-2")
        ph = ValueTracker(0.0)
        t0m = self.tc()
        bmv = lambda: b_marc(self.tc() - t0m, ph.get_value())       # noqa: E731  (b do marcador: o mesmo parâmetro b da fala)
        self.add(ph)
        ap = Ap(self, lambda: [o_cord2(ph.get_value(), bmv())])
        tl = []

        def log_tl(m):
            q = round(self.tc() * FPS)
            if ap.al.get_value() > 0.001 and (not tl or tl[-1]["q"] != q):
                tl.append({"q": q, "ph": round(ph.get_value(), 5), "bm": round(bmv(), 4),
                           "pts_px": {k: [round(a_, 3) for a_ in px(p)] for k, p in pontos2(ph.get_value(), bmv()).items()}})
        lg = Mobject()
        lg.add_updater(log_tl)
        self.add(lg)
        cache = {"k": None, "v": None}

        def pt(nome):
            k = (round(self.tc() * FPS), round(ph.get_value(), 4))
            if cache["k"] != k:
                cache["k"], cache["v"] = k, pontos2(ph.get_value(), bmv())
            return cache["v"][nome]
        opx = lambda: op2(ph.get_value())                           # noqa: E731

        def preso(m, nome, dx, dy, chave, ancora="c"):
            def up(mm):
                p = pt(nome)
                if ancora == "l":
                    mm.move_to(P3(p[0] + dx + mm.width / 2, p[1] + dy))
                elif ancora == "r":
                    mm.move_to(P3(p[0] + dx - mm.width / 2, p[1] + dy))
                else:
                    mm.move_to(P3(p[0] + dx, p[1] + dy))
                mm.set_opacity(ap.al.get_value() * min(1.0, opx()[chave]))
            m.add_updater(up)
            up(m)
            return m
        rw = preso(Fm([(r"\omega/\omega_0", VEL)], size=22, caneta=False), "eixo_w", 0.85, 0.0, "ax_w")
        rp = preso(Fm([(PMT, KC)], size=22, caneta=False), "eixo_p", 0.0, 0.28, "ax_p")
        rb = Fm([b_], size=22, caneta=False)

        def up_rb(mm):
            p = pt("eixo_b")
            php = ph.get_value()
            f = min(1.0, max(0.0, php - 1.0))
            g = max(0.0, 1.0 - php)                      # de frente: à esquerda do eixo, acima do tick 0,1
            mm.move_to(P3(p[0] + 0.3 * (1 - f) * (1 - g), p[1] + 0.3 * f))
            mm.set_opacity(ap.al.get_value() * min(1.0, php * 2))        # de frente o eixo b não existe: ticks à direita
        rb.add_updater(up_rb)
        up_rb(rb)
        # valores de b no eixo (laranja-vermelho, 14 px): de frente 2,0…0,1 à esquerda do eixo; de lado 0,1…1,0 sob o eixo
        ticks = VGroup()
        for b_v in (2.0, 1.2, 0.8, 0.4, 0.2, 0.1):          # régua à direita: valor de b na altura da base de cada perfil, fio ≤ 0,3 u
            t_ = tx(f"{b_v:.1f}".replace(".", ","), 0, 0, size=11, cor=HEAT, minimo=14.0)
            preso(t_, f"tkr_{b_v}", 0.38, 0.0, "prof", "l")
            fio_t = Line(P3(0, 0, 0), P3(1, 0, 0), stroke_width=1.0, color=HEAT)
            fio_t.add_updater(lambda m, b_v=b_v: (m.put_start_and_end_on(P3(pt(f"tkr_{b_v}")[0] + 0.04, pt(f"tkr_{b_v}")[1]), P3(pt(f"tkr_{b_v}")[0] + 0.34, pt(f"tkr_{b_v}")[1])),
                                                  m.set_stroke(HEAT, 1.0, ap.al.get_value() * opx()["prof"])))
            ticks.add(t_, fio_t)
        rb_f = Fm([b_], size=22, caneta=False)
        preso(rb_f, "tkr_0.1", 0.55, 0.36, "prof")
        ticks.add(rb_f)
        for b_v in (0.1, 0.2, 0.4, 0.6, 0.8, 1.0):
            t_ = tx(f"{b_v:.1f}".replace(".", ","), 0, 0, size=13, cor=HEAT, minimo=17.0)
            preso(t_, f"tkl_{b_v}", 0.0, -0.3, "tk_l")
            ticks.add(t_)
        # rótulos de frente: ÁGUA e AR (≥ 0,15 u da curva, ligados por fio fino), 0,80 W à esquerda do pico do ar
        lar = linha([("@AR", AR_C), b_, "=", ("0{,}10", HEAT)], size=22, tsize=15.5)
        lag = linha([("@ÁGUA", KC), b_, "=", ("0{,}40", HEAT)], size=22, tsize=15.5)
        lar._coluna = lag._coluna = False
        preso(lar, "pico_ar", 0.55, -0.55, "prof", "l")
        preso(lag, "pico_agua", 0.9, 0.3, "prof", "l")
        fio_ag = Line(P3(0, 0, 0), P3(1, 0, 0), stroke_width=1.2, color=KC)
        fio_ag.add_updater(lambda m: (m.put_start_and_end_on(P3(pt("pico_agua")[0] + 0.08, pt("pico_agua")[1] + 0.04), P3(pt("pico_agua")[0] + 0.85, pt("pico_agua")[1] + 0.3)),
                                      m.set_stroke(KC, 1.2, ap.al.get_value() * opx()["prof"])))
        l80 = tx("0,80 W", 0, 0, size=13, cor=GEO, minimo=17.0)
        preso(l80, "pico_ar", -0.45, 0.0, "prof", "r")
        fio80 = Line(P3(0, 0, 0), P3(1, 0, 0), stroke_width=1.2, color=GEO)
        fio80.add_updater(lambda m: (m.put_start_and_end_on(P3(pt("pico_ar")[0] - 0.4, pt("pico_ar")[1]), P3(pt("pico_ar")[0] - 0.1, pt("pico_ar")[1])),
                                     m.set_stroke(GEO, 1.2, ap.al.get_value() * opx()["prof"])))
        # rótulo do marcador (cinza claro, 16 px), colado ao marcador de cada vista
        lmk = tx("b = 2,00", 0, 0, size=15, cor="#D0D8E8", minimo=17.0)
        vis_mk = ValueTracker(1.0)            # rótulos do marcador somem 0,3 s antes de cada giro e voltam 0,3 s depois
        self.add(vis_mk)
        ult = {"s": None}

        def up_mk(mm):
            php = ph.get_value()
            b = bmv()
            if 0.5 <= php < 1.5:
                s_ = f"b = {b:.2f} · ⟨P⟩ = {c2_Y(C2_F0 ** 2 / (2 * b)) * C2_PT / 3:.2f} W".replace(".", ",")
            else:
                s_ = f"b = {b:.2f}".replace(".", ",")
            if s_ != ult["s"] and (round(self.tc() * FPS) % 3 == 0 or ult["s"] is None):
                ult["s"] = s_
                mm.become(tx(s_, 0, 0, size=15, cor="#D0D8E8" if php < 1.5 else WH, minimo=17.0))
                mm._esc = True
            if php < 0.5:
                p = pt("mk_start"); mm.move_to(P3(-6.15 - mm.width / 2, p[1]))      # à esquerda do eixo ⟨P⟩, na altura do marcador
            elif php < 1.5:
                p = pt("mk_crest"); mm.move_to(P3(p[0] + 0.2 + mm.width / 2, p[1] + 0.28))
            else:
                p = pt("mk_wm"); mm.move_to(P3(-6.15 - mm.width / 2, p[1]))       # à esquerda do eixo b
            mm.set_opacity(ap.al.get_value() * 0.95 * vis_mk.get_value())
        lmk.add_updater(up_mk)
        self.add(rw, rp, rb, lmk, ticks, fio_ag, fio80, l80)
        self.titulo("A CORDILHEIRA DA RESSONÂNCIA", rt=0.7, extra=(ap.ver(), self.semret_op.animate.set_value(1.0), *E(lar, lag, ritmo=0.4)))
        self.add(lar, lag)
        rot_vista = {"v": None}

        def vista(txt_, extra=()):
            novo = tx(txt_, -6.8, 3.05, size=15, cor=GEO, ha="left")
            if rot_vista["v"] is not None:
                self.play(FadeOut(rot_vista["v"]), run_time=0.25)
                self.remove(rot_vista["v"])
            self.play(caneta(pend_txt(novo), ritmo=0.45), *extra, run_time=0.8)
            rot_vista["v"] = novo

        def gira(para, extra=()):
            self.play(vis_mk.animate.set_value(0.0), run_time=0.3)
            self.play(ph.animate.set_value(para), *extra, run_time=2.4, rate_func=linear)
            self.play(vis_mk.animate.set_value(1.0), run_time=0.3)
            print(f"[3d-parada] B4-2 {['frente', 'lado', 'cima'][int(para)]} em {self.t:.2f} s")

        # Gatilho 0 (B4-2.p1): de frente
        self.b()
        vista("DE FRENTE")
        self.ate_t(self.tb() - 1.3)
        self.marca("21_B4-2_frente")

        # Gatilho 1 (B4-2.p2): de lado
        self.b()
        self.play(FadeOut(lar), FadeOut(lag), FadeOut(fio_ag), FadeOut(fio80), FadeOut(l80), run_time=0.4)
        self.remove(lar, lag, fio_ag, fio80, l80)
        gira(1.0)
        # rótulos ligados por fio fino (≤ pontos da crista em b = 0,10 e 0,40); uma só seta para as linhas ω ≠ ω₀
        c01, c04 = pontos2(1.0, 0.5)["crest_01"], pontos2(1.0, 0.5)["crest_04"]
        cam1 = cam2(1.0)
        pw = proj2(c2_X(0.9), c2_Y(c2_pm(0.9 * C2_W0, 0.6)), c2_Z(0.6), 1.0)
        l_ar = linha([("@b", AR_C), "=", ("0{,}10", HEAT), ("@(ar)", AR_C)], size=20, tsize=14.5)
        poe_em(l_ar, c01[0] + 0.55, c01[1] + 0.35, "left")
        l_ag = linha([("@b", KC), "=", ("0{,}40", HEAT), ("@(água)", KC)], size=20, tsize=14.5)
        poe_em(l_ag, c04[0] + 0.9, c04[1] + 1.4, "left")
        l_om = linha([(W, VEL), r"\neq", (W_0, VEL)], size=20)
        poe_em(l_om, pw[0] + 0.9, pw[1] + 1.0, "left")
        lcr = linha([("@CRISTA", WH), r"\propto", "1/", b_], size=24, tsize=17.2)
        poe_em(lcr, -1.7, -1.35, "left")
        for l_ in (l_ar, l_ag, l_om, lcr):
            l_._coluna = False
        fios = VGroup(Line(P3(c01[0] + 0.05, c01[1] + 0.03), P3(l_ar.get_left()[0] - 0.05, l_ar.get_center()[1] - 0.02), stroke_width=1.0, color=AR_C),
                      Line(P3(c04[0] + 0.05, c04[1] + 0.03), P3(l_ag.get_left()[0] - 0.05, l_ag.get_bottom()[1] + 0.02), stroke_width=1.0, color=KC),
                      Line(P3(pw[0], pw[1] + 0.03), P3(l_om.get_left()[0] - 0.05, l_om.get_bottom()[1] + 0.02), stroke_width=1.0, color=DIM))
        vista("DE LADO", extra=(*E(l_ar, l_ag, l_om, lcr, ritmo=0.45), *[Create(f_) for f_ in fios]))
        self.ate_t(self.tb() - 1.3)
        self.marca("22_B4-2_lado")

        # Gatilho 2 (B4-2.p3): de cima — réguas Δω nascem da crista para fora
        self.b()
        self.play(FadeOut(l_ar), FadeOut(l_ag), FadeOut(l_om), FadeOut(lcr), FadeOut(fios), run_time=0.4)
        self.remove(l_ar, l_ag, l_om, lcr, fios)
        self.play(FadeOut(rot_vista["v"]), run_time=0.25)
        self.remove(rot_vista["v"])
        vista_de_cima = tx("DE CIMA", -6.8, 3.05, size=15, cor=GEO, ha="left")
        gira(2.0, extra=(caneta(pend_txt(vista_de_cima), ritmo=0.45),))
        rot_vista["v"] = vista_de_cima
        pts = pontos2(2.0, 1.0)
        gg = ValueTracker(0.0)
        reguas, rlabs = VGroup(), VGroup()
        for bq in (1.5, 0.6):
            c0, a0, a1 = pts[f"cr_{bq}"], pts[f"wm_{bq}"], pts[f"wp_{bq}"]
            sd = SetaViva(lambda c0=c0, a1=a1: ((c0[0], c0[1]), (c0[0] + (a1[0] - c0[0]) * max(0.02, gg.get_value()), c0[1])), WH, w=2.2, ponta=0.14, larg=0.11)
            se = SetaViva(lambda c0=c0, a0=a0: ((c0[0], c0[1]), (c0[0] + (a0[0] - c0[0]) * max(0.02, gg.get_value()), c0[1])), WH, w=2.2, ponta=0.14, larg=0.11)
            reguas.add(sd, se)
            lab = linha([(DW, VEL), "=", (f"{bq / M:.1f}".replace(".", "{,}"), VEL), (r"\,\mathrm{rad/s}", VEL), (r"\;(", WH), b_, "=", (f"{bq:.1f}".replace(".", "{,}"), HEAT), (")", WH)], size=20)
            # fora do V e das curvas de nível: depois do maior entre o V e a curva de nível 0,05 W
            s2 = C2_F0 ** 2 * bq / (2 * 0.05) - bq * bq
            sx_ = math.sqrt(max(0.0, s2)); rr_ = math.sqrt(sx_ * sx_ + 4 * C2_M * C2_K)
            xc = c2_X((sx_ + rr_) / (2 * C2_M) / C2_W0) if s2 > 0 else 0.0
            xv = c2_X(c2_wpm(bq)[1] / C2_W0)
            xl = -3.0 + max(xc, xv) + 0.3
            poe_em(lab, xl, a1[1] - 0.06, "left")
            lab._coluna = False
            rlabs.add(lab)
        # rótulos 0,05 · 0,20 · 0,80 W sobre as próprias curvas de nível (12 px, cinza, junto ao topo de cada contorno)
        lniv = VGroup()
        for L_, b_top in ((0.05, 1.55), (0.20, 0.40), (0.80, 0.10)):
            pc_ = proj2(0.0, 0.0, c2_Z(b_top), 2.0)
            t_ = tx(f"{L_:.2f} W".replace(".", ","), 0, 0, size=11, cor=GEO, minimo=14.0)
            if L_ == 0.05:
                t_.move_to(P3(pc_[0], pc_[1] + 0.24))
            elif L_ == 0.20:
                t_.move_to(P3(pc_[0] + 0.1 + t_.width / 2, pc_[1] + 0.2))
            else:
                t_.move_to(P3(pc_[0], pc_[1] - 0.3))
            lniv.add(t_)
        self.add(reguas)
        self.play(gg.animate(rate_func=smooth).set_value(1.0), *E(rlabs, lniv, ritmo=0.3), run_time=0.8)
        for r in reguas:
            r.clear_updaters()
        y = LIN

        # Gatilho 3 (B4-2.1)
        self.b()
        l1 = col(0, [(r"\omega_\pm", VEL), "=", RZ([(r"\omega_0^2", VEL), "+", "(", b_, "/2", m_, ")^2"]), r"\pm", b_, "/2", m_])
        self.esc(l1)
        self.degrau("B4-2.1", "ω± = √(ω₀² + (b/2m)²) ± b/2m")

        # Gatilho 4 (B4-2.2)
        self.b()
        l2 = col(1, [(r"\omega_+", VEL), "-", (r"\omega_-", VEL), "=", b_, "/", m_])
        self.esc(l2)
        self.play(Create(mold_de(l2)), run_time=0.5)
        self.degrau("B4-2.2", "ω₊ − ω₋ = b/m")
        self.ate_t(self.alvo / FPS - 1.6)
        self.marca("23_B4-2_de_cima")
        if os.environ.get("SO_AUDITORIA") == "1":
            (AQUI / "threejs" / "timeline.json").write_text(json.dumps(
                {"fps": FPS, "lote": "PB4", "ancora": "B4-2", "fonte": "k80_cord2.pontos2 (mesma projeção do cena.html/cordilheira2)",
                 "quadros": tl}, ensure_ascii=False), encoding="utf-8")
        self._fecha(antes=0.45)
        sai_ = [m for m in self.snap()]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], ap.some(), self.semret_op.animate.set_value(0.0), run_time=0.4)
        self.remove(*sai_)
        ap.tira()
        self.wait(1 / FPS)


    # ═══════════════════════════════════════════════════════════════════════
    # B4-3 · RÁDIO: SELETIVIDADE (alvo 24)
    # ═══════════════════════════════════════════════════════════════════════
    def b43(self):
        self.an("B4-3")
        fx = lambda f: -7.0 + (f - 900.0) * 0.03      # noqa: E731
        reg = VGroup(seg((-7.0, 0.0), (-1.0, 0.0), DIM, 1.8))
        for f, s_ in ((900, "900"), (1000, "1.000"), (1100, "1.100 kHz")):
            reg.add(tx(s_, fx(f), -0.42, size=14, cor=DIM, bold=False, minimo=17.0))
        sint = lambda f, q: 1.0 / (1.0 + q * q * (f / 1000.0 - 1000.0 / f) ** 2)    # noqa: E731
        H200, H50 = 2.4, 1.2          # picos de alturas diferentes (mesmo ω₀ = 1.000 kHz, mesma unidade de escala)
        cur = ValueTracker(900.0)
        c50 = curva_w(lambda f: sint(f, 50), cur.get_value, fx, 0.0, H50, KC, 900.0, 1100.0, w=3.0, op=0.55, n=1600)
        c200 = curva_w(lambda f: sint(f, 200), cur.get_value, fx, 0.0, H200, KC, 900.0, 1100.0, w=3.4, n=1600)
        self.add(c50, c200)
        self.titulo("RÁDIO: SELETIVIDADE", rt=0.7, extra=(*E(reg, ritmo=0.35),))
        y = LIN
        Lc, Rc, Cc = MAS, HEAT, KM

        # Gatilho 0 (B4-3.1): o gráfico já nasce (cursor ω) enquanto a conta Q = f₀/Δf entra na coluna
        self.b()
        l1 = col(0, [Q_, "=", ("f_0", VEL), "/", (r"\Delta f", VEL)])
        self.play(cur.animate.set_value(1100.0), run_time=2.6, rate_func=linear)
        self.esc(l1)
        self.degrau("B4-3.1", "Q = f₀/Δf (o 2π corta)")
        q200 = tx("Q = 200", fx(1000) + 0.55, H200 - 0.1, size=14, cor=KC, ha="left", minimo=17.0)
        q50 = tx("Q = 50", fx(1000) + 0.95, H50 + 0.45, size=14, cor=KC, ha="left", minimo=17.0)
        f200 = Line(P3(fx(1000) + 0.06, H200 - 0.04), P3(fx(1000) + 0.5, H200 - 0.1), stroke_width=1.0, color=KC)
        f50 = Line(P3(fx(1000) + 0.06, H50 + 0.02), P3(fx(1000) + 0.9, H50 + 0.4), stroke_width=1.0, color=KC)
        self.play(*E(q200, q50, ritmo=0.4), Create(f200), Create(f50), run_time=0.7)

        # Gatilho 1 (B4-3.p1): as estações (21 tracinhos turquesa) e as quatro vizinhas
        self.b()
        est = VGroup(*[seg((fx(f), -0.13), (fx(f), 0.13), TURQ, 2.0) for f in range(900, 1101, 10)])
        self.play(LaggedStart(*[Create(s_) for s_ in est], lag_ratio=0.08), run_time=1.6)
        pts, rps = VGroup(), VGroup()
        for q, hh in ((50, H50), (200, H200)):
            for f in (990, 1010):
                pts.add(ponto(fx(f), sint(f, q) * hh, 0.06))
                if q == 200:
                    fio = tracejado((fx(f), sint(f, q) * hh - 0.06), (fx(f) + (-0.45 if f == 990 else 0.45), -0.78), WH, 1.2, 0.7, dash=0.06)
                    lab = tx(f"{100 * sint(f, q):.0f} %", fx(f) + (-0.62 if f == 990 else 0.62), -0.82, size=13, cor=WH, minimo=17.0)
                    rps.add(fio)
                else:
                    lab = tx(f"{100 * sint(f, q):.0f} %", fx(f) + (-0.42 if f == 990 else 0.42), sint(f, q) * hh + 0.12, size=13, cor=WH, minimo=17.0)
                rps.add(lab)
        print(f"[din] B4-3 vizinhas: Q=50 {sint(990, 50) * 100:.1f} % / {sint(1010, 50) * 100:.1f} %; Q=200 {sint(990, 200) * 100:.1f} % / {sint(1010, 200) * 100:.1f} %")
        self.play(*[GrowFromCenter(p) for p in pts], *E(rps, ritmo=0.4), run_time=0.8)

        # Gatilho 2 (B4-3.2)
        self.b()
        l2 = col(1, [("@AM:", WH), ("1.000", VEL), (r"\,\mathrm{kHz}", VEL), "/", ("10", VEL), (r"\,\mathrm{kHz}", VEL), r"\;\Rightarrow\;", Q_, r"\gtrsim", "100"])
        self.esc(l2)
        self.degrau("B4-3.2", "AM: 1.000 kHz / 10 kHz ⇒ Q ≳ 100")

        # Gatilho 3 (B4-3.3): tradução mecânica ↔ elétrica + ícones (mesma altura de traço, y = −2,5)
        self.b()
        l3 = col(2, [m_, r"\to", ("L", Lc), r"\;\cdot\;", b_, r"\to", ("R", Rc), r"\;\cdot\;", k_, r"\to", ("1/C", Cc)])
        tr = VGroup()
        for xc, a, bb_, cb in ((-6.2, "m", "L", Lc), (-4.0, "b", "R", Rc), (-1.8, "k", "1/C", Cc)):
            ca = MAS if a == "m" else (HEAT if a == "b" else KM)
            tr.add(rot([(a, ca)], xc - 0.55, -1.6, size=26), SetaF((xc - 0.32, -1.6), (xc + 0.12, -1.6), GEO, w=1.8, ponta=0.13, larg=0.1),
                   rot([(bb_, cb)], xc + 0.45, -1.6, size=26))
        YI = -2.5
        tt = np.linspace(0, 1, 200)
        bob = pc(-6.7 + 1.0 * tt + 0.08 * np.cos(2 * PI * 5 * tt) - 0.08, YI + 0.147 * np.sin(2 * PI * 5 * tt), Lc, w=2.4)
        zz = [(-4.5 + 0.1 * i, YI + (0.16 if i % 2 else -0.16) * (0 < i < 9)) for i in range(10)]
        res = VMobject().set_points_as_corners([P3(a, b) for a, b in zz]).set_stroke(Rc, 2.4)
        cap = VGroup(seg((-2.5, YI), (-2.02, YI), Cc, 2.4), seg((-2.02, YI - 0.16), (-2.02, YI + 0.16), Cc, 2.4),
                     seg((-1.78, YI - 0.16), (-1.78, YI + 0.16), Cc, 2.4), seg((-1.78, YI), (-1.3, YI), Cc, 2.4))
        self.esc(l3)
        self.play(*E(tr, ritmo=0.45), Create(bob), Create(res), *[Create(c) for c in cap], run_time=1.2)
        self.degrau("B4-3.3", "m → L, b → R, k → 1/C")

        # Gatilho 4 (B4-3.4): troca termo a termo por glyph map; ✓ linha 3 do mini-cartão
        self.b()
        p4a = [Q_, "=", RZ([k_, m_]), "/", b_, r"\;\to"]
        l4a = col(3, p4a)
        self.esc(l4a, rmax=2.0)
        p4b = [Q_, "=", "(1/", ("R", Rc), ")", RZ([("L", Lc), "/", ("C", Cc)])]
        l4b = L(p4b, y[3], x=l4a.get_right()[0] + 0.18)
        sa, sb = I(p4a, 2), I(p4b, 5)
        mp = [(I(p4a, 0), I(p4b, 0)), (I(p4a, 1), I(p4b, 1)), (I(p4a, 4), I(p4b, 3)), (sa[:2], sb[:2]), ([sa[3]], [sb[2]]), ([sa[2]], [sb[4]])]
        self.gm("B4-3.4 m→L, b→R, k→1/C", l4a, l4b, mp, rt=1.4, copia=True)
        cart, chk = mini_cartao_em(2, oks=(0, 1))
        self.play(*E(cart, ritmo=0.25), run_time=0.8)
        self.play(Create(chk), run_time=0.5)
        self.ponte_log("mini-cartão ✓ linha 3 (RÁDIO: UMA FREQUÊNCIA) no B4-3.4")
        self.degrau("B4-3.4", "Q = √(km)/b → Q = (1/R)√(L/C)")
        self.wait(1.4)
        self.marca("24_B4-3_radio")
        self.wait(1.6)
        self.sai(cart, chk)
        self.fecha_ancora()

    # ═══════════════════════════════════════════════════════════════════════
    # B4-4 · O PREÇO DA SELETIVIDADE (alvo 25)
    # ═══════════════════════════════════════════════════════════════════════
    def b44(self):
        self.an("B4-4")
        sl = selo_em(-4.0)
        XC = (-6.2, -3.5, -0.8)
        HW = 1.15                      # meia largura do cartão (2,3 u): −7,35…−5,05 · −4,65…−2,35 · −1,95…0,35
        YT, YB = 1.3, -3.15
        lq = lambda xc, q: xc - HW + 0.3 + (2 * HW - 0.6) * math.log10(q / 0.1) / 6.0    # noqa: E731
        fichas, marcas, tracos = VGroup(), [], []
        cena_ = self

        class Ciclo:
            """Cada ficha é solta de novo a cada 5 s (a resposta livre recomeça): τ de 0 a 1 em 4 s."""
            t0 = None

            def __call__(s):
                return 0.0 if s.t0 is None else min(1.0, ((cena_.tc() - s.t0) % 5.0) / 4.0)
        rr = Ciclo()
        nomes = ("SUSPENSÃO", "BANCADA COM ÁGUA", "QUARTZO 32.768 Hz")
        qtxt = ("Q ≈ ½", "Q = 7,9", "Q ~ DEZENAS DE MILHARES")
        rod = (("VOLTA DE UMA VEZ",), ("OSCILA ALGUMAS", "VEZES"), ("TOCA MILHARES", "DE VOLTAS"))
        for i, xc in enumerate(XC):
            g = VGroup(RoundedRectangle(corner_radius=0.10, width=2 * HW, height=YT - YB).set_stroke(GEO, 1.8).set_fill(CARD, 0.75).move_to(P3(xc, (YT + YB) / 2)))
            g.add(tx(nomes[i], xc, YT - 0.25, size=14, cor=WH, minimo=17.0))
            g.add(self.icone(i, xc, 0.15, 1.0))
            if i == 2:
                g.add(tx("Q ~ DEZENAS", xc, -0.82, size=14, cor=WH, minimo=17.0), tx("DE MILHARES", xc, -1.05, size=14, cor=WH, minimo=17.0))
            else:
                g.add(tx(qtxt[i], xc, -0.95, size=16, cor=WH, minimo=17.0))
            r0, r1 = xc - HW + 0.3, xc + HW - 0.3
            regua = VGroup(seg((r0, -1.4), (r1, -1.4), DIM, 1.5))
            for kk in range(7):
                xx = r0 + (r1 - r0) * kk / 6
                regua.add(seg((xx, -1.46), (xx, -1.34), DIM, 1.2))
            regua.add(rot([("Q", DIM), "=", ("0{,}1", DIM)], r0 + 0.32, -1.64, size=17))
            regua.add(rot([("Q", DIM), "=", ("10^5", DIM)], r1 - 0.32, -1.64, size=17))
            g.add(regua)
            qv = (0.5, 7.9, 1.0)[i]
            mk = seg((lq(xc, qv), -1.47), (lq(xc, qv), -1.26), TURQ, 3.2)
            marcas.append(mk)
            g.add(mk)
            # mini x(t) laranja traçado por cursor (τ de 0 a 1 = largura da ficha)
            if i == 0:
                fz = lambda u: (1 + 8 * u) * math.exp(-8 * u)      # noqa: E731
            elif i == 1:
                q = qf(B_AGUA)
                fz = lambda u, q=q: math.exp(-math.pi * 3 * u / q * 1.0) * math.cos(2 * math.pi * 3 * u)    # noqa: E731
            else:
                fz = lambda u: math.cos(2 * math.pi * 30 * u)      # noqa: E731
            ax_ = seg((r0, -2.2), (r1, -2.2), DIM, 1.2, 0.7)
            cv = curva_t(fz, rr, r0, -2.2, (r1 - r0), 0.35, X, 1.0, w=1.8 if i == 2 else 2.2, n=1400 if i == 2 else 500)
            g.add(ax_, cv)
            tracos.append(cv)
            for kk, lin_ in enumerate(rod[i]):
                g.add(tx(lin_, xc, -2.8 - 0.2 * kk, size=12, cor=GEO, minimo=17.0))
            fichas.add(g)
        self.titulo("O PREÇO DA SELETIVIDADE", rt=0.7, extra=(*E(sl, ritmo=0.35),))
        self.add(*tracos)
        self.play(*E(*[VGroup(*[s_ for s_ in g if s_ not in tracos]) for g in fichas], ritmo=0.3), run_time=1.6)
        rr.t0 = self.tc()
        self.ponte_log("selo O QUE O ENSINO MÉDIO NÃO MOSTRA (B4-4)")
        y = LS

        # Gatilho 0 (B4-4.1): Δω·τ_E = 1 + linha de baixo
        self.b()
        l1 = L([(DW, VEL), r"\cdot", (TE, VEL), "=", "1"], y[0])
        self.esc(l1)
        lb = linha([("@PICO FINO", WH), r"\Leftrightarrow", ("@DEMORA PARA RESPONDER E PARA PARAR", WH)], tsize=20.5)
        poe_em(lb, 0.0, -3.5, "center")
        lb._coluna = False
        self.pena(lb, ritmo=0.45)
        self.degrau("B4-4.1", "Δω·τ_E = 1: pico fino ⇔ tempo longo")

        # Gatilho 1 (B4-4.2)
        self.b()
        l2 = L([("@QUARTZO: 32.768 Hz =", WH), ("2^{15}", WH)], y[1])
        self.esc(l2)
        self.degrau("B4-4.2", "32.768 Hz = 2¹⁵")

        # Gatilho 2 (B4-4.p1): a marca do quartzo corre até 3·10⁴
        self.b()
        xq = XC[2]
        qq = ValueTracker(1.0)
        mk = marcas[2]
        mk.add_updater(lambda m: m.put_start_and_end_on(P3(lq(xq, qq.get_value()), -1.47), P3(lq(xq, qq.get_value()), -1.26)))
        self.play(qq.animate.set_value(3e4), run_time=2.0, rate_func=lambda t: smooth(t))
        mk.clear_updaters()

        # Gatilho 3 (B4-4.3)
        self.b()
        l3 = L([("@SUSPENSÃO:", WH), Q_, r"\approx", "1/2"], y[2])
        self.esc(l3)
        self.degrau("B4-4.3", "suspensão: Q ≈ ½ (crítico)")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("25_B4-4_preco_seletividade")
        self.encerra(rt=0.4)

    def icone(self, i, xc, yc, k=1.0):
        if i == 0:      # suspensão: carroceria, mola + amortecedor, roda
            g = VGroup(RoundedRectangle(corner_radius=0.05 * k, width=1.3 * k, height=0.16 * k).set_stroke(GEO, 1.8).set_fill(STEEL, 0.6).move_to(P3(xc, yc + 0.55 * k)))
            zz = [(xc - 0.25 * k + (0.1 if q % 2 else -0.1) * k * (0 < q < 8), yc + (0.47 - 0.07 * q) * k) for q in range(9)]
            g.add(VMobject().set_points_as_corners([P3(a, b) for a, b in zz]).set_stroke(KM, 2.0))
            g.add(Rectangle(width=0.14 * k, height=0.32 * k).set_stroke(GEO, 1.6).move_to(P3(xc + 0.22 * k, yc + 0.28 * k)))
            g.add(seg((xc + 0.22 * k, yc + 0.47 * k), (xc + 0.22 * k, yc + 0.44 * k), GEO, 1.6), seg((xc + 0.22 * k, yc + 0.12 * k), (xc + 0.22 * k, yc - 0.1 * k), GEO, 1.6))
            g.add(seg((xc - 0.25 * k, yc - 0.1 * k), (xc + 0.22 * k, yc - 0.1 * k), GEO, 1.8))
            g.add(Circle(radius=0.36 * k).set_stroke(GEO, 2.4).move_to(P3(xc, yc - 0.5 * k)), Circle(radius=0.1 * k).set_stroke(GEO, 1.8).move_to(P3(xc, yc - 0.5 * k)))
            g.add(seg((xc, yc - 0.1 * k), (xc, yc - 0.4 * k), GEO, 1.6))
            return g
        if i == 1:      # bancada com água (mini)
            zz = [(xc - 1.0 + 0.06 * q, yc + (0.1 if q % 2 else -0.1) * (0 < q < 8)) for q in range(9)]
            g = VGroup(VMobject().set_points_as_corners([P3(a, b) for a, b in zz]).set_stroke(STEEL, 2.0))
            g.add(RoundedRectangle(corner_radius=0.05, width=0.6, height=0.6).set_stroke(MAS, 2.2).set_fill(BLOCO, 1).move_to(P3(xc - 0.25, yc)))
            g.add(Rectangle(width=0.7, height=0.34).set_stroke(STEEL, 1.6).set_fill(AGUA_C, 0.35).move_to(P3(xc + 0.6, yc)))
            g.add(seg((xc + 0.05, yc), (xc + 0.25, yc), STEEL, 2.0))
            return g
        g = VGroup(VMobject().set_points_as_corners([P3(xc - 0.28, yc + 0.6), P3(xc - 0.28, yc - 0.35), P3(xc + 0.28, yc - 0.35), P3(xc + 0.28, yc + 0.6)]).set_stroke(GEO, 7))
        g.add(seg((xc, yc - 0.35), (xc, yc - 0.7), GEO, 2.4))
        return g
