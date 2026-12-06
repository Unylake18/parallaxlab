"""yt_0087 · PS = S1 síntese (alvo 24) · S2 CTA e prévia (alvo 25)."""
from p87 import *  # noqa: F401,F403
from p87 import _casa, _base_y  # noqa: F401

XS1 = -2.6
CX = -4.6


def Lc(pares, y, x=XS1):
    return poe(linha(pares), y, x)


class PS(C87P):
    ANTES = TITULOS["B5-1"]

    def corpo(self):
        self.s1()
        self.s2()

    # ═══════════════════ S1 · SÍNTESE (alvo 24) ═══════════════════
    def s1(self):
        self.an("S1")
        t0 = self.tc()
        eq = Fm(EQ, size=40)
        eq.move_to(P3(0, 2.5))
        eq._coluna = False
        mo = moldura(eq.get_left()[0] - 0.3, eq.get_bottom()[1] - 0.24, eq.get_right()[0] + 0.3, eq.get_top()[1] + 0.24, cor=MOLD)
        self.b()          # S.1 (1ª frase da âncora): a equação e o título nascem no gatilho
        self.titulo_e(TITULOS["S1"], eq, ritmo=0.32)
        self.play(Create(mo), run_time=0.6)
        # mini-desenhos ANIMADOS (v3): cristas deslizam · o pedaço Δx respira · a senoide anda
        Y1, Y2, Y3 = 0.8, -0.4, -1.6
        d1 = VGroup()
        cr = [Line(LEFT, RIGHT).set_stroke(X, 2.4) for _ in range(4)]
        for c_ in cr:
            d1.add(c_)
        d1.add(DashedLine(P3(CX - 1.0, Y1 - 0.05), P3(CX + 0.9, Y1 - 0.05), dash_length=0.08, stroke_width=1.8, color=X1C))
        d1.add(DashedLine(P3(CX + 0.15, Y1 - 0.42), P3(CX + 0.15, Y1 + 0.42), dash_length=0.08, stroke_width=1.8, color=VEL))

        def up_d1(m):
            ph = ((self.tc() - t0) * 0.34) % 0.5
            for k, c_ in enumerate(cr):
                x0 = CX - 1.1 + 0.5 * k + ph
                al = float(min(1.0, max(0.0, (x0 - (CX - 0.95)) / 0.25), max(0.0, ((CX + 0.55) - x0) / 0.25)))
                c_.put_start_and_end_on(P3(x0, Y1 - 0.35), P3(x0 + 0.4, Y1 + 0.35)).set_stroke(X, 2.4, al)
        d1.add_updater(up_d1)
        up_d1(d1)
        uu = np.linspace(CX - 0.9, CX + 0.9, 60)
        curv = VMobject().set_stroke(STEEL, 2.2)
        peca = VMobject().set_stroke(MAS, 5.0)
        f1 = SetaF((0, 0), (1, 0), FC, w=2.0, ponta=0.13, larg=0.11)
        f2 = SetaF((0, 0), (1, 0), FC, w=2.0, ponta=0.13, larg=0.11)

        def g2(u, ph):
            return Y2 - 0.3 + 0.45 * ((u - CX + 0.9) / 1.8) ** 2 + 0.05 * math.sin(2 * math.pi * ph)

        def up_d2(m):
            t_ = self.tc() - t0
            ph = t_ / 3.5
            w = 0.35 + 0.12 * math.sin(2 * math.pi * t_ / 2.4)          # o pedaço Δx respira
            curv.set_points_as_corners([P3(u, g2(u, ph)) for u in uu])
            us = np.linspace(CX - w, CX + w, 24)
            peca.set_points_as_corners([P3(u, g2(u, ph)) for u in us])
            f1.poe((CX - w, g2(CX - w, ph)), (CX - w - 0.45, g2(CX - w, ph) - 0.08))
            f2.poe((CX + w, g2(CX + w, ph)), (CX + w + 0.45, g2(CX + w, ph) + 0.2))
        d2 = VGroup(curv, peca, f1, f2)
        d2.add_updater(up_d2)
        up_d2(d2)
        sen = VMobject().set_stroke(STEEL, 2.2)
        sen.add_updater(lambda m: m.set_points_as_corners([P3(u, Y3 + 0.22 * math.cos(math.pi * (u - CX + 0.9) / 0.9 - math.pi * (self.tc() - t0)))
                                                           for u in np.linspace(CX - 0.9, CX + 0.9, 80)]))
        sen.update()
        chl = chave_h(CX - 0.9, CX + 0.9, Y3 - 0.34, LIM)
        rl = rot_m([la_], CX, Y3 - 0.78, size=20, ha="center")
        # S.1 · o desenho do terreno (cristas deslizando) nasce com a linha
        L1 = Lc([y_, r"(x,t):\ ", (PT + "/" + PT + " t", VEL), ("@ É A CONTA, ", WH), (PT + "/" + PT + " x", WH), ("@ É A FOTO", WH)], Y1)
        self.play(Create(d1), run_time=0.8)
        self.escs(L1, rmax=1.5)
        self.degrau("S.1", "y(x,t): ∂/∂t é a conta, ∂/∂x é a foto")
        # S.2 · o pedaço Δx respira com as duas forças
        self.b()
        L2 = Lc([("@ACELERAÇÃO = ", ACC), "(", FT_, "/", mu_, ")", ("@ × CURVATURA", WH)], Y2)
        self.play(Create(d2), run_time=0.9)
        self.escs(L2, rmax=1.5)
        self.degrau("S.2", "aceleração = (F_T/μ) × curvatura")
        # S.3 · a senoide anda com a chave λ
        self.b()
        L3 = Lc([v_, "=", RZ([FT_, "/", mu_]), r"\quad", v_, "=", la_, fv_, "=", om_, "/", k_], Y3)
        self.play(Create(sen), run_time=0.6)
        self.add(sen)
        self.play(Create(chl), run_time=0.4)
        self.rotulos(rl, ritmo=0.35)
        self.escs(L3, rmax=1.5)
        self.degrau("S.3", "v = √(F_T/μ) · v = λf = ω/k")
        self.marca_fim("24_S1_sintese")
        self.fecha_ancora(keep=())

    # ═══════════════════ S2 · CTA E PRÉVIA (alvo 25) ═══════════════════
    def s2(self):
        self.an("S2")
        rel = Relogio(self, t=-0.5)
        cd = Corda(self, lambda xs, t: seno_mao(xs, t), rel, m0=0.0, m1=8.0, xa=-6.0, sx=1.5, yc=0.25, nome="S2")
        med_box = Rectangle(width=0.3, height=1.0).set_stroke(UPOT, 1.6).set_fill(CARD, 1).move_to(P3(-6.95, 1.7))
        med = Rectangle(width=0.26, height=0.5).set_stroke(width=0).set_fill(UPOT, 0.95)

        def up_med(m):
            t = rel()
            nivel = 0.55 + 0.35 * math.cos(2 * W1 * t)        # esvazia e enche a cada batida (2× por período)
            h = max(0.02, 0.96 * nivel)
            m.stretch_to_fit_height(h).move_to(P3(-6.95, 1.22 + h / 2))
        med.add_updater(up_med)
        up_med(med)
        st = {"n": None, "tj": -9.0}

        def xz():
            t = rel()
            if st["n"] is None:
                st["n"] = math.ceil((0.6 * K1 - math.pi / 2 - W1 * t) / math.pi)
                st["tj"] = t
            lim = min(7.6, V1 * (t + 0.5) - 0.2)
            x = (math.pi / 2 + st["n"] * math.pi + W1 * t) / K1
            if x > lim:                       # volta para o cruzamento mais à esquerda (≥ 0,6 m) e corre a corda inteira de novo
                passo = math.pi / K1
                k = math.ceil((x - lim) / passo - 1e-9) if lim < 7.6 - 1e-9 else math.floor((x - 0.6) / passo)
                k = max(k, 1)
                st["n"] -= k
                st["tj"] = t
                x -= k * math.pi / K1
            return x, lim
        pz = Dot(radius=0.09, color=UPOT)

        def up_pz(m):
            x, lim = xz()
            op = float(min(1.0, max(0.0, (lim - x) / 0.3), max(0.0, (rel() - st["tj"]) / 0.3)))
            m.move_to(cd.pt(x)).set_opacity(op if x >= 0.3 else 0.0)
            if os.environ.get("DBG_PZ") and int(self.tc() * 15) % 15 == 0:
                print(f"[pz] t={rel():.2f} x={x:.2f} lim={lim:.2f} op={op:.2f} centro={m.get_center()[:2]} fill={m.get_fill_opacity():.2f}")
        pz.add_updater(up_pz)
        self.add(cd)
        # S2.1 · cartão PRÓXIMO VÍDEO + pergunta (1ª frase da âncora)
        self.b()
        rel.liga(de=-0.5)
        self.play(FadeOut(self.h1), FadeOut(self.h2), *nasce_corda(cd), run_time=1.0)
        self.remove(self.h1, self.h2)
        self.h2 = None
        self.play(DrawBorderThenFill(med_box), run_time=0.4)
        self.add(med)
        up_pz(pz)
        self.add(pz)
        pv = ta("PRÓXIMO VÍDEO · ENERGIA E POTÊNCIA DE UMA ONDA", 16, TURQ).move_to(P3(0, 2.6))
        q = ta("SE NENHUMA CONTA SAI DO LUGAR, QUEM LEVA A ENERGIA?", 26, WH).move_to(P3(0, -2.0))
        for m in (pv, q):
            m._coluna = False
        self.pena(pv, ritmo=0.45)
        self.escs(q, rmax=1.0, reserva=8.0)
        self.degrau("S2.1", "cartão PRÓXIMO VÍDEO + pergunta")
        self.marca_fim("25_S2_cta", antes=1.5)
        self.fecha_ancora(keep=())
