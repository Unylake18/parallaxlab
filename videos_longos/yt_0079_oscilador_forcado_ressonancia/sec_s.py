"""yt_0079 · PS = S1 síntese · S2 CTA (dois tempos) e gancho: fator de qualidade, largura e energia (alvos 22–23)."""
from k79 import *  # noqa: F401,F403

WU = W0 / 3.0


class PS(Base):
    ANTES = "A RESSONÂNCIA EM TODO CANTO"

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # S1 · SÍNTESE (alvo 22)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("S1")
        AX, AY, SYA = -7.0, -0.8, 3.2 / 8.0                  # final: painel do A 0,2 u mais alto → folga eixo do A × topo do δ = 0,5 u
        DX, DY, SYD = -7.0, -3.0, 1.45 / PI                 # v3: folga de 0,5 u entre o eixo do A e o topo do δ
        pa = painel_eixos(AX, AY, 6.2, 3.4, hneg=0.0, rot_x=r"\omega", roty=(("A", X),))
        pd = painel_eixos(DX, DY, 6.2, 1.5, hneg=0.0, rot_x=r"\omega", roty=((r"\delta", ANG),))
        halo(pd[3]); pd[3].set_z_index(8)
        pa[4].set_color(VEL); pd[4].set_color(VEL)
        l0 = VGroup(tracejado((AX + 3, AY), (AX + 3, AY + 3.3), VEL, 1.5, 0.7), tracejado((DX + 3, DY), (DX + 3, DY + 1.5), VEL, 1.5, 0.7))
        rk = rot([("15{,}8", X), (r"\ \mathrm{cm}", X)], AX + 4.0, AY + amp(W0) / D * SYA, size=22)
        pk = pilula(rk, px_=0.12, py_=0.07)                  # final: pílula escura opaca acima do cursor (z 7/8)
        cw = ValueTracker(0.0)
        ws = np.linspace(0, 2 * W0, 900)
        ya = np.array([amp(w) / D for w in ws]) * SYA
        yd = np.array([atraso(w) for w in ws]) * SYD

        def mk(ox, oy, ys_, cor):
            m = VMobject().set_stroke(cor, 4.0)

            def up(mm):
                k = int(np.searchsorted(ws, cw.get_value()))
                if k < 2:
                    mm.set_points_as_corners([P3(ox, oy), P3(ox + 1e-4, oy)]).set_stroke(opacity=0)
                    return
                mm.set_points_as_corners([P3(ox + a / WU, oy + b) for a, b in zip(ws[:k], ys_[:k])]).set_stroke(opacity=1)
            m.add_updater(up)
            up(m)
            return m
        ca, cd = mk(AX, AY, ya, X), mk(DX, DY, yd, X)
        self.add(pa, pd, ca, cd)
        t_c0 = self.tc()
        cw.add_updater(lambda m: m.set_value(min(2 * W0, 2 * W0 * (self.tc() - t_c0) / 3.0)))
        self.add(cw)
        self.emenda("SÍNTESE", keep=(pa, pd, ca, cd), entra=(*E(pa, pd, l0, ritmo=0.35),), rt=0.7)
        self.play(*E(pk, ritmo=0.45), run_time=0.7)
        t_vs = self.tc()
        self.add(varredor(self, lambda: AX + 0.06 + 5.94 * (((self.tc() - t_vs) / 6.0) % 1.0), AY + 3.4, DY, cor=VEL))   # v3: nasce em ω ≥ 0 e termina no último ponto
        t_s1 = self.tc()

        def ws1():
            return W0 * (1.0 + 0.85 * math.sin(0.35 * (self.tc() - t_s1) - 1.57))
        dA = Dot(radius=0.07, color=VEL)
        dA.add_updater(lambda m: m.move_to(P3(AX + ws1() / WU, AY + amp(ws1()) / D * SYA)))
        dD = Dot(radius=0.07, color=VEL)
        dD.add_updater(lambda m: m.move_to(P3(DX + ws1() / WU, DY + atraso(ws1()) * SYD)))
        lv = Line(P3(0, 0), P3(0, 1), stroke_width=1.2, color=VEL).set_stroke(opacity=0.45)
        lv.add_updater(lambda m: m.put_start_and_end_on(P3(AX + ws1() / WU, DY), P3(AX + ws1() / WU, AY + amp(ws1()) / D * SYA)))
        self.add(lv, dA, dD)
        self.play(GrowFromCenter(dA), GrowFromCenter(dD), run_time=0.4)

        # Gatilho 0 (S.1): x = x_h + x_p
        self.b()
        s1 = col(2.4, [("x", X), ("=", WH), ("x_h", X1), ("+", WH), ("x_p", X2)])
        self.esc(s1)

        # Gatilho 1 (S.2): A = F₀/√((k − mω²)² + (bω)²)
        self.b()
        s2 = col(1.3, [("A", X), ("=", WH), ("F_0", FC), ("/", WH),
                       RZ([("(", WH), ("k", KM), ("-", WH), ("m", MAS), (r"\omega", VEL), ("^2", WH), (")", WH), ("^2", WH), ("+", WH),
                           ("(", WH), ("b", HEAT), (r"\omega", VEL), (")", WH), ("^2", WH)])])
        self.esc(s2)

        # Gatilho 2 (S.3): DEVAGAR: JUNTO · RÁPIDO: OPOSTO / NO RITMO: UM QUARTO DE VOLTA
        self.b()
        s3a = col(0.2, [("@DEVAGAR: JUNTO · RÁPIDO: OPOSTO", WH)])
        s3b = col(-0.8, [("@NO RITMO: UM QUARTO DE VOLTA", ANG)])
        self.esc(s3a, reserva=1.2)
        self.esc(s3b)
        self.marca("22_S1_sintese")
        self._fecha(antes=0.5)

        # ═══════════════════════════════════════════════════════════════════════
        # S2 · CTA (DOIS TEMPOS) E GANCHO (alvo 23)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("S2")
        sai = self.snap() + [m for m in (self.h1, self.h2, self.wm) if m in self.mobjects]
        for m in sai:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai], run_time=0.45)
        self.remove(*sai)
        self.h2 = None

        CL = P3(0.0, 0.90)
        logo = self.logo(5.6).move_to(CL)
        aneis = VGroup(*[
            DashedVMobject(Circle(radius=r).move_to(CL), num_dashes=48).set_stroke(GEO, 2.5, opacity=op)
            for r, op in ((2.10, 0.85), (2.45, 0.60))
        ])
        ins = VGroup(txt("INSCREVA-SE PARA ACOMPANHAR", 36, WH), txt("OS PRÓXIMOS VÍDEOS", 36, WH)).arrange(DOWN, buff=0.14).move_to(P3(0.0, -2.55))
        self.play(FadeIn(logo, scale=0.96), *E(*aneis, ritmo=0.35), *[caneta(pend_txt(t_), ritmo=0.25) for t_ in ins], run_time=0.9)
        print(f"[cta] {self.lote} {self.t:.2f} CTA sozinho")

        self.gat("ressonância é só a taça quebrando")
        self.play(FadeOut(logo), FadeOut(aneis), FadeOut(ins), run_time=0.4)
        self.remove(logo, aneis, ins)
        PX, PY, SY = -3.0, -2.0, 0.75
        pp = painel_eixos(PX, PY, 6.2, 4.0, hneg=0.0, rot_x=r"\omega", roty=(("A", X),))
        pp[4].set_color(VEL)
        l0p = tracejado((PX + 3, PY), (PX + 3, PY + 3.9), VEL, 1.5, 0.6)
        r0p = rot([(r"\omega_0", VEL)], PX + 3, PY - 0.3, size=22)
        fams = [(0.7, 0.45), (0.4, 0.6), (0.2, 1.0)]
        cvs, setas = [], VGroup()
        for c_, op in fams:
            bb = b_fam(c_)
            wv = np.linspace(0.02, 2 * W0, 700)
            yv = np.array([amp(w, bb) / D for w in wv])
            cvs.append(pc(PX + wv / WU, PY + yv * SY, X, w=3.4 if c_ == 0.2 else 2.6, op=op))
            k = int(np.argmax(yv))
            meia = yv[k] / 2
            il = int(np.argmin(np.abs(yv[:k] - meia)))
            ir = k + int(np.argmin(np.abs(yv[k:] - meia)))
            yh = PY + meia * SY
            x0_, x1_ = PX + wv[il] / WU, PX + wv[ir] / WU
            xm_ = (x0_ + x1_) / 2
            if c_ == 0.7:
                continue
            setas.add(VGroup(SetaF((xm_, yh), (x0_, yh), WH, w=2.0, ponta=0.12, larg=0.1), SetaF((xm_, yh), (x1_, yh), WH, w=2.0, ponta=0.12, larg=0.1)))
        q = tx("POR QUE MENOS ATRITO DEIXA O PICO MAIS FINO?", 0.0, 3.0, size=26, cor=WH)
        self.wm.set_opacity(0.45)
        self.add(pp)
        self.play(FadeIn(self.wm), *E(pp, l0p, r0p, ritmo=0.35), *[Create(c) for c in cvs], caneta(pend_txt(q), ritmo=0.2), run_time=1.1)
        self._reg_pena(q)

        # Gatilho 0 (S2): "Com menos atrito, o pico não fica só mais alto: ele fica mais fino." — setinhas na meia altura, sem número
        self.b()
        self.play(Indicate(cvs[-1], color=X, scale_factor=1.03), *E(setas, ritmo=0.4), run_time=1.2)
        t_s2 = self.tc()

        def ws2():
            return W0 * (1.0 + 0.6 * math.sin(0.45 * (self.tc() - t_s2)))
        dots = VGroup()
        for c_, op in fams:
            bb = b_fam(c_)
            d_ = Dot(radius=0.06, color=VEL).set_opacity(op)
            d_.add_updater(lambda m, bb=bb: m.move_to(P3(PX + ws2() / WU, PY + amp(ws2(), bb) / D * SY)))
            dots.add(d_)
        self.add(dots, varredor(self, lambda: PX + 0.06 + 5.94 * (((self.tc() - t_s2) / 6.0) % 1.0), PY, PY + 4.0, cor=VEL))
        self.gat("No próximo vídeo")
        cart = selo(0.0, -3.3, "PRÓXIMO VÍDEO: FATOR DE QUALIDADE, LARGURA E ENERGIA", TURQ, size=20.6)
        self.play(*E(cart, ritmo=0.35), run_time=0.9)
        self.ate_t(self.alvo / FPS - 0.5)
        self.marca("23_S2_gancho")
        self._fecha()
