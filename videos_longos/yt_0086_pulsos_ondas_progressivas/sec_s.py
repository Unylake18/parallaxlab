"""yt_0086 · PS (preview v2, alvos v3) = S1 síntese · S2 CTA e prévia: fila de pulsos / onda periódica na corda larga e, no desafio,
a corda pendurada no teto com o pulso subindo e `v ?` (alvos 21–22)."""
from p86 import *  # noqa: F401,F403


class PS(C86P):
    ANTES = TITULOS["B4-2"]

    def corpo(self):
        self.s1()
        self.s2()

    # ═══════════════════ S1 · SÍNTESE (alvo 21 v3) ═══════════════════
    def s1(self):
        self.an("S1")
        self.titulo(TITULOS["S1"], rt=0.6)
        t0 = self.tc()
        # mini-desenhos vivos em x ≈ −5 (o pulso ganha uma setinha v)
        pul = VMobject().set_stroke(X, 2.6)
        eixo = VGroup(Line(P3(0, 1.5), P3(0, 2.3), stroke_width=1.6, color=TURQ))

        def up_p(m):
            c = -5.3 + 0.6 * (((self.tc() - t0) * 0.5) % 1.0)
            s = np.linspace(-5.5, -4.5, 90)
            m.set_points_smoothly([P3(a, 1.8 + 0.35 * 0.04 / (0.04 + (a - c) ** 2)) for a in s])
            eixo[0].put_start_and_end_on(P3(c, 1.55), P3(c, 2.3))
        pul.add_updater(up_p)
        up_p(pul)
        sv_p = seta((-4.4, 2.05), (-3.85, 2.05), VEL, w=1.8, ponta=0.12, larg=0.10)
        rv_p = seta_v_rot(size=20).move_to(P3(-3.62, 2.0))
        reg = VGroup(seg((-5.5, 0.3), (-4.5, 0.3), GEO, 1.6), *[seg((x, 0.23), (x, 0.37), GEO, 1.4) for x in (-5.5, -5.0, -4.5)])
        cr = VGroup(Circle(radius=0.17).set_stroke(GEO, 1.8).move_to(P3(-5.0, 0.75)))
        pont = Line(P3(-5.0, 0.75), P3(-5.0, 0.87), stroke_width=1.8, color=GEO)
        pont.add_updater(lambda m: m.put_start_and_end_on(P3(-5.0, 0.75), P3(-5.0 + 0.12 * math.sin(2 * math.pi * (self.tc() - t0) / 3), 0.75 + 0.12 * math.cos(2 * math.pi * (self.tc() - t0) / 3))))
        conta = Circle(radius=0.1).set_fill(CONTA, 1).set_stroke(TURQ, 2.2)

        def yb():
            return -1.0 + 0.22 * math.sin(2 * math.pi * (self.tc() - t0) / 2.0)
        conta.add_updater(lambda m: m.move_to(P3(-5.0, yb())))
        sv = SetaViva(lambda: None if abs(math.cos(2 * math.pi * (self.tc() - t0) / 2.0)) < 0.1 else
                      ((-4.75, yb()), (-4.75, yb() + 0.45 * math.cos(2 * math.pi * (self.tc() - t0) / 2.0))), VY, w=2.2, ponta=0.12, larg=0.1)
        ls = [linha([("@ONDA = FORMA QUE ANDA:", WH), y_, "=", f_, "(", x_, "-", v_, r"\,t", ")"]),
              linha([v_, ("@É DO MEIO:", WH), v_, "=", RZ([FT_, "/", mu_])]),
              linha([("@A CONTA SÓ SOBE E DESCE:", WH), vy_, "=-", v_, r"\,\partial", y_, r"/\partial", x_])]
        for l_, y in zip(ls, (2.0, 0.5, -1.0)):
            poe(l_, y + 0.12, -3.0)
        for i in range(3):
            self.b()
            if i == 0:
                self.play(Create(pul), Create(eixo), Create(sv_p), run_time=0.6)
                self.add(pul, eixo, sv_p)
                self.pena(rv_p, ritmo=0.4)
            elif i == 1:
                self.play(Create(reg), Create(cr), Create(pont), run_time=0.6)
                self.add(reg, cr, pont)
            else:
                self.play(GrowFromCenter(conta), Create(sv), run_time=0.6)
                self.add(conta, sv)
            self.esc(ls[i], rmax=1.6)
            self.degrau(f"S.{i + 1}", ls[i]._tex[:60])
        tg = self.t_gat("Foi a forma")
        if tg:
            self.ate_t(tg)
        resp = linha([("@O QUE ANDA?", TURQ), ("@ANDA A FORMA", TURQ)], tsize=21.0)
        resp.move_to(P3(0, -2.5))
        resp[1].shift(RIGHT * 0.25)
        resp.move_to(P3(0, -2.5))
        resp._coluna = False
        self.esc(resp, rmax=1.4)
        self.ate_t(self.alvo / FPS - 0.9)
        self.marca("21_S1_sintese")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════ S2 · CTA E PRÉVIA (alvo 22 v3) ═══════════════════
    def s2(self):
        self.an("S2")
        sai_ = [m for m in (self.h1, self.h2) if m is not None and m in self.mobjects]
        rel = Relogio(self).liga(de=0.0)
        fo = Fonte(self, v=1.0, rel=rel)
        fo.href = h_lor(A_P, B_P, 1.0, s1=1.6, s2=2.6)
        cd = CordaV(self, fo, xm=-6.5, yf=1.2, Lm=4.5, fade=0.15, nome="S2 corda larga")
        self.add(cd)
        # Gatilho 0 (S2.1): fila de pulsos (um por segundo), depois a mão oscila sem parar
        self.b()
        nas = nasce_corda(self, cd)
        self.play(*[FadeOut(m) for m in sai_], *nas, run_time=0.9)
        self.remove(*sai_)
        self.h2 = None
        T0 = rel() + 0.5 / 1.0 + 2.6 * 0.3 + 0.2
        fo.repete(T0, 1.0)
        tsw = self.t_gat("depois um balanço contínuo")
        if tsw:
            self.ate_t(tsw)
        c_sw = rel()
        fo.corta_rep(ate=c_sw + 0.5 + 0.78)
        fo.add(c_sw, h_seno(0.12, 1.0), T0=c_sw)
        print(f"[s2] {self.lote} fila de pulsos (1 por segundo) até {c_sw:.2f}; depois a mão oscila 0,12 sen(2πt)")
        self.degrau("S2.p", "pulsos a cada 1,0 s; depois a mão oscila sem parar (onda periódica, sem fórmula)")
        # "No próximo vídeo": a corda larga sai e entram o cartão PRÓXIMO VÍDEO e a corda pendurada no teto
        tn = self.t_gat("No próximo vídeo")
        if tn:
            self.ate_t(tn + 1.2)
        for x in cd.get_family():
            x.clear_updaters()
        XC, YT = -4.0, 3.0
        teto = VGroup(seg((-6.0, YT), (-2.0, YT), GEO, 2.2), *[seg((k, YT), (k + 0.18, YT + 0.22), GEO, 1.0, 0.6) for k in np.arange(-5.9, -2.0, 0.25)])
        ys_c = np.arange(2.75, -3.01, -0.25)
        T_s = [None]
        PERIODO, SUBE = 4.5, 4.0

        def amp(y):
            if T_s[0] is None:
                return 0.0
            f = (self.tc() - T_s[0]) % PERIODO
            if f >= SUBE:
                return 0.0
            yc = -3.0 + 6.4 * f / SUBE
            return 0.35 * math.exp(-((y - yc) / 0.35) ** 2)
        fio_p = VMobject().set_stroke(STEEL, 2.0)
        yy_f = np.linspace(-3.0, YT, 300)
        fio_p.add_updater(lambda m: m.set_points_smoothly([P3(XC + amp(y), y) for y in yy_f]))
        fio_p.update()
        bol = VGroup(*[Circle(radius=0.07).set_fill(CONTA, 1).set_stroke(WH, 1.2) for _ in ys_c])
        bol.add_updater(lambda m: [c.move_to(P3(XC + amp(y), y)) for c, y in zip(m, ys_c)])
        bol.update()
        sv_c = seta((-3.3, -0.9), (-3.3, -0.1), VEL, w=2.0, ponta=0.16, larg=0.13)
        rv_c = Fm([("v", VEL), (r"\ ?", VEL)], size=24, caneta=False).move_to(P3(-2.9, -0.6))
        rv_c._coluna = False
        nv = tx("PRÓXIMO VÍDEO · EQUAÇÃO DE ONDA EM CORDAS", 2.5, 1.0, size=20, cor=TURQ)
        nv._coluna = False
        self.play(FadeOut(cd), Create(teto), Create(fio_p), run_time=0.9)
        self.remove(cd)
        self.add(bol)
        self.play(*E(bol, ritmo=0.3), run_time=0.8)
        T_s[0] = self.tc()
        self.pena(nv, ritmo=0.4)
        self.ponte_log("cartão PRÓXIMO VÍDEO (exceção permitida da série numerada)")
        td = self.t_gat("fica um desafio")
        if td:
            self.ate_t(td)
        self.play(*E(sv_c, ritmo=0.4), run_time=0.4)
        self.pena(rv_c, ritmo=0.4)
        d1 = tx("UMA CORDA PENDURADA NO TETO:", 2.5, -0.1, size=28, cor=WH)
        d2 = tx("O PULSO QUE SOBE ACELERA OU FREIA?", 2.5, -0.9, size=28, cor=WH)
        for m in (d1, d2):
            m._coluna = False
        self.pena(d1, d2, ritmo=0.5)
        print(f"[cta] {self.lote} {self.t:.2f} desafio na tela (resposta nunca escrita nem dita)")
        self.degrau("S2.1", "cartão PRÓXIMO VÍDEO + desafio (corda pendurada, pulso subindo, v ?)")
        k0 = math.ceil((self.tc() + 0.1 - T_s[0] - 2.0) / PERIODO)
        tm = T_s[0] + 2.0 + PERIODO * k0
        if tm > self.alvo / FPS - 0.5:
            tm -= PERIODO
        self.ate_t(round(tm * FPS) / FPS)
        self.marca("22_S2_cta")
        self.ate_t(self.alvo / FPS - 0.3)
        self._fecha()
