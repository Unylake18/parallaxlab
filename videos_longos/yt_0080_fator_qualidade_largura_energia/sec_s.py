"""yt_0080 · PS = S1 síntese · S2 CTA em dois tempos e desafio do diapasão (alvos 26–27)."""
from u80 import *  # noqa: F401,F403
from sec_b1 import m_, k_, b_, v_, A_, w_, w0_  # noqa: F401

Q_ = ("Q", WH)


def mold_de(l):
    return moldura(l.get_left()[0] - 0.14, l.get_bottom()[1] - 0.15, l.get_right()[0] + 0.14, l.get_top()[1] + 0.13)


def etiqueta_q(x, y, s_, size=16):
    t = tx(s_, x, y, size=size, cor=WH)
    r = moldura(x - t.width / 2 - 0.18, y - 0.23, x + t.width / 2 + 0.18, y + 0.23)
    return VGroup(r, t)


class PS(Base):
    ANTES = "O PREÇO DA SELETIVIDADE"
    CANTO = True

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # S1 · SÍNTESE (alvo 26)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("S1")
        iga = integ_estac(W0, B_AGUA, tmax=200.0, D_=D_H1, nome="S1 água")
        igr = integ_estac(W0, B_AR, tmax=200.0, D_=D_H1, nome="S1 ar")
        ba, apa, ra = bancada_viva(self, 2.0, iga, nome="S1 água", D_=D_H1, liq="ÁGUA", esc=0.5, ox=-5.0)
        br, apr, rr_ = bancada_viva(self, 0.0, igr, nome="S1 ar", D_=D_H1, liq="AR", esc=0.5, ox=-5.0)
        qa = etiqueta_q(-1.2, 2.25, "Q = 7,9")
        qr = etiqueta_q(-1.2, 0.25, "Q = 31,6")
        pz = PainelP(-7.0, -3.0, z=1.0, h=2.1)
        ez = pz.eixos(ticks=False)
        cur = ValueTracker(0.05)
        cA = pz.curva(B_AGUA, cur.get_value, KC, w=3.4, norm=1.8)
        cR = pz.curva(B_AR, cur.get_value, AR_C, w=3.0, norm=1.8)
        self.add(ra, rr_, cA, cR)
        self.titulo("SÍNTESE", rt=0.7, extra=(apa.ver(), apr.ver(), *E(ra, rr_, ez, ritmo=0.4)))
        self.play(*E(qa, qr, ritmo=0.3), run_time=0.8)
        wm, wp = wpm(B_AGUA)
        chv = VGroup(regua_h(pz.x(wm), pz.x(wp), pz.oy + 0.9, VEL, w=2.0, pt=0.1),
                     rot([(DW, VEL), "=", ("0{,}80", VEL)], pz.x(wp) + 0.9, pz.oy + 0.9, size=20))
        trs = VGroup(tracejado((pz.x(wm), pz.oy + 0.9), (pz.x(wm), pz.oy), VEL, 1.4, 0.85, dash=0.07),
                     tracejado((pz.x(wp), pz.oy + 0.9), (pz.x(wp), pz.oy), VEL, 1.4, 0.85, dash=0.07))
        y = LIN

        # Gatilho 0 (S.1)
        self.b()
        s1 = col(0, [r"\langle", ("F", KC), ("v", KC), r"\rangle", "=", r"\langle", b_, v_, "^2", r"\rangle", "=", HALF, b_, w_, "^2", A_, "^2"])
        self.esc(s1, extra=(cur.animate(rate_func=linear).set_value(2 * W0 + 0.6),))
        vr = varredura(self, pz.x, lambda v: pz.oy + pm(v, B_AGUA) / pmax(B_AGUA) * 1.8, W0 - 1.4, W0 + 1.4, pz.oy)
        self.add(vr)
        self.play(*[Create(t) for t in trs], *E(chv, ritmo=0.45), FadeIn(vr), run_time=0.8)

        # Gatilho 1 (S.2)
        self.b()
        s2 = col(1, [(DW, VEL), "=", b_, "/", m_, r"\qquad", (DW, VEL), r"\cdot", (TE, VEL), "=", "1"])
        self.esc(s2)

        # Gatilho 2 (S.3)
        self.b()
        s3 = col(2, [Q_, "=", m_, w0_, "/", b_, "=", ("A(", X), w0_, (")", X), "/", ("A(0)", X), "=", w0_, "/", (DW, VEL)])
        self.esc(s3)
        self.play(Create(mold_de(s3)), run_time=0.5)
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("26_S1_sintese")
        self._fecha(antes=0.5)

        # ═══════════════════════════════════════════════════════════════════════
        # S2 · CTA (DOIS TEMPOS) E DESAFIO (alvo 27)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("S2")
        sai_ = self.snap() + [m for m in (self.h1, self.h2, self.wm) if m in self.mobjects]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], *[a.some() for a in self.aps], run_time=0.45)
        self.remove(*sai_)
        for a in list(self.aps):
            a.tira()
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
        # aneis giram devagar enquanto o CTA está sozinho (a tela não fica parada)
        aneis.add_updater(lambda m, dt: m.rotate(0.45 * dt, about_point=CL))

        # Gatilho 0 (S2): o desafio do diapasão (o CTA sai inteiro antes)
        self.b()
        aneis.clear_updaters()
        self.play(FadeOut(logo), FadeOut(aneis), FadeOut(ins), run_time=0.4)
        self.remove(logo, aneis, ins)
        xd = -5.0
        dia = VGroup(
            VMobject().set_points_as_corners([P3(xd - 0.32, 1.4), P3(xd - 0.32, -0.75), P3(xd + 0.32, -0.75), P3(xd + 0.32, 1.4)]).set_stroke(GEO, 9),
            seg((xd, -0.75), (xd, -1.65), GEO, 4.0),
        )
        rd = tx("440 Hz · Q = 1.000", xd, -2.05, size=17, cor=WH)
        PX, PY = -2.0, -1.0
        pn = painel_eixos(PX, PY, 6.3, 1.25, hneg=1.25, rot_x="t", roty=None)
        rr = Rel(self, taxa=1.0, tmax=6.0)
        cv = curva_t(lambda t: math.exp(-0.18 * t) * math.cos(2 * math.pi * 7.0 * t), rr, PX, PY, 1.0, 1.1, X, 6.0, w=1.8, n=2000)
        ts = np.linspace(0, 6, 120)
        env = pct(PX + ts, PY + 1.1 * np.exp(-0.18 * ts), WH, w=1.4, op=0.7)
        q1 = tx("QUANTAS IDAS E VOLTAS ATÉ A ENERGIA CAIR A 37 %?", 0.6, 2.6, size=22, cor=WH)
        q2 = tx("E EM QUANTO TEMPO?", 0.6, 2.0, size=22, cor=WH)
        resp = tx("RESPONDA NOS COMENTÁRIOS", 0.0, -3.0, size=20, cor=TURQ)
        self.wm.set_opacity(0.45)
        self.add(cv)
        self.play(FadeIn(self.wm), *E(dia, rd, ritmo=0.4), *E(pn, ritmo=0.35), run_time=1.0)
        t_v = self.tc()
        dia[0].add_updater(lambda m: m.set_points_as_corners([
            P3(xd - 0.32 - 0.04 * math.sin(2 * math.pi * 5 * (self.tc() - t_v)), 1.4), P3(xd - 0.32, -0.75),
            P3(xd + 0.32, -0.75), P3(xd + 0.32 + 0.04 * math.sin(2 * math.pi * 5 * (self.tc() - t_v)), 1.4)]))
        rr.liga()
        self.play(*E(env, ritmo=0.5), run_time=0.8)
        self.pena(q1, ritmo=0.35)
        self.pena(q2, ritmo=0.35)
        self.pena(resp, ritmo=0.4)
        # vibração visível do diapasão (as hastes tremem) durante a prévia
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("27_S2_desafio")
