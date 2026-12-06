"""yt_0086 · PB1 = B1-1 foto e filme · B1-2 o referencial que anda junto · B1-3 para que lado anda? ·
B1-4 a corda guarda a história da mão (alvos 07–10). Corda padrão: mão em x = −7,0, fio em y = 1,8, 2,2 m visíveis."""
from p86 import *  # noqa: F401,F403

XM, YF, LM = -7.0, 2.0, 2.2


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


class PB1(C86P):
    ANTES = TITULOS["R1"]

    def corpo(self):
        self.rel = Relogio(self)
        self.fonte = Fonte(self, v=1.0, rel=self.rel)
        self.cd = CordaV(self, self.fonte, xm=XM, yf=YF, Lm=LM, rot=(XM + 0.1, YF - 0.95 - 0.06), nome="B1 corda padrão")
        self.b11()
        self.b12()
        self.b13()
        self.b14()

    # ═══════════════════ B1-1 · FOTO E FILME (alvo 07) ═══════════════════
    def b11(self):
        self.an("B1-1")
        cd, fo, rel = self.cd, self.fonte, self.rel
        rel.liga(de=0.0)
        T_p1 = self.tq(1)
        T0r = self.agenda(fo, T_p1, 1.0)
        T0_cong = rel() + (T_p1 - self.tc()) - 1.0
        print(f"[congela-plano] B1-1 T0 = {T0_cong:.3f} (repetição desde {T0r:.3f}; múltiplo {(T0_cong - T0r) / 6:.3f})")
        cr = Crono(-1.0, 3.0, fo.tdisp, cor_fn=cor_crono(fo))
        cr.alfa(0.0)
        self.add(cd, cr)
        self.titulo(TITULOS["B1-1"], rt=0.6, extra=tuple(nasce_corda(self, cd)) + (UpdateFromAlphaFunc(cr, lambda m, a: m.alfa(a)),))
        self.pena(cd.rot, ritmo=0.4)
        self.palco("B1-1 corda padrão + cronômetro", self.t, self.t, 0, 0)

        # painéis (caixa, grade e eixos nascem no seu gatilho)
        pf = PainelG(-7.0, -3.0, 3.0, 1.5, passo=0.5, rot_x="x", marcas=((0, "0"), (1, "1"), (2, "2")), sx=1.5,
                     titulo="FOTO  (t = 1,0 s)", tit_xy=(-5.5, -1.0))
        pm = PainelG(-3.0, -3.0, 3.0, 1.5, passo=0.5, rot_x="t", marcas=((0, "0"), (1, "1"), (2, "2"), (3, "3")), sx=1.0,
                     titulo="FILME  (x = 1,0 m)", tit_xy=(-1.5, -1.0))

        # Gatilho 0 (B1-1.1)
        self.b()
        l1 = Lc([y_, "=", y_, "(", x_, r",\,", "t", ")"], LIN[0])
        self.esc(l1)
        self.degrau("B1-1.1", "y = y(x, t)")
        # Gatilho 1 (B1-1.p1): congela em t = 1,0 s; o cursor varre a FOTO
        self.b()
        self.congela(fo, T0_cong + 1.0)
        av_ = self.tb() - self.t - 0.3                  # final: painel + cursor cabem até o próximo gatilho (voz real)
        rp_ = min(0.9, 0.3 * av_)
        rc_ = max(0.8, min(2.6, av_ - rp_))
        self.play(*entra_painel(pf), run_time=rp_)
        cx = ValueTracker(0.0)
        t_f = T0_cong + 1.0
        cf = pf.curva(lambda xx: float(fo.y(np.array([xx]), t_f)[0]), cx.get_value, 6.0, 2.0)
        cur_f = pf.cursor(cx.get_value, 2.0)
        self.add(cf, cur_f)
        self.play(cx.animate(rate_func=linear).set_value(2.0), run_time=rc_)
        self.degrau("B1-1.p1", "congela em t = 1,0 s; FOTO traçada pelo cursor em x (pico em 1,5 m)")
        # Gatilho 2 (B1-1.2)
        self.b()
        l2 = Lc(["t", ("@FIXO", GEO), r"\rightarrow", ("@FOTO:", GEO), y_, "(", x_, r";\,1{,}0\ \mathrm{s})"], LIN[1])
        r2 = self.ritmo_ate(l2, extra_t=0.6)
        self.pena(l2, ritmo=min(1.2, r2))
        self.solta(fo)
        T_p2 = self.tq()
        T0_f = self.agenda(fo, T_p2 + 0.4, 0.0, cedo=False)
        print(f"[filme] {self.lote} B1-1 pulso do FILME com t = 0 no relógio {T0_f:.3f}")
        self.degrau("B1-1.2", "t fixo → FOTO: y(x; 1,0 s)")
        # Gatilho 3 (B1-1.p2): a conta em x = 1,0 m ganha o anel; o FILME nasce em tempo real
        self.b()
        an_ = cd.anel(1.0)
        an_.set_stroke(opacity=0)
        yv = 6.0 * float(fref(0.0))
        lig_f = VGroup(tracejado((-5.5, -3.0), (-5.5, -3.0 + yv), TURQ, 1.4, 0.9, dash=0.06), Dot(P3(-5.5, -3.0 + yv), radius=0.08, color=TURQ))
        lig_m = VGroup(tracejado((-2.0, -3.0), (-2.0, -3.0 + yv), TURQ, 1.4, 0.9, dash=0.06), Dot(P3(-2.0, -3.0 + yv), radius=0.08, color=TURQ))
        self.play(*entra_painel(pm), Create(lig_f[0]), GrowFromCenter(lig_f[1]), run_time=0.9)
        cm = pm.curva(lambda tt: float(fo.y(np.array([1.0]), T0_f + tt)[0]), lambda: rel() - T0_f, 6.0, 3.0)
        cur_m = pm.cursor(lambda: rel() - T0_f, 3.0)
        lig_m.add_updater(lambda m: [x.set_opacity(1.0 if (rel() - T0_f) >= 1.0 else 0.0) if not isinstance(x, DashedLine) else x.set_stroke(opacity=0.9 if (rel() - T0_f) >= 1.0 else 0.0) for x in m])
        lig_m.update()
        self.add(cm, cur_m, lig_m)
        self.degrau("B1-1.p2", "conta em x = 1,0 m marcada; FILME traçado em tempo real (pico em t = 0,5 s)")
        # Gatilho 4 (B1-1.3)
        self.b()
        l3 = Lc(["x", ("@FIXO", GEO), r"\rightarrow", ("@FILME:", GEO), y_, r"(1{,}0\ \mathrm{m};\,", "t", ")"], LIN[2])
        l3[0][0][0].set_fill(GEO)
        self.esc(l3, rmax=1.6)
        self.degrau("B1-1.3", "x fixo → FILME: y(1,0 m; t)")
        # marca: corda em t = 1,0 s com FOTO e FILME traçados
        self.marca_t(fo, 1.0, "07_B1-1_foto_filme")
        self.fecha_ancora(keep=(cd,), antes=0.45)

    # ═══════════════════ B1-2 · O REFERENCIAL QUE ANDA JUNTO (alvo 08) ═══════════════════
    def b12(self):
        self.an("B1-2")
        cd, fo, rel = self.cd, self.fonte, self.rel
        Ys = [2.5, 1.75, 1.0, 0.25, -0.5, -1.1, -1.85, -2.6]

        def x_o():
            return float(cd.X(fo.pico()))

        def al_o():
            td = fo.tdisp()
            return float(ss(td / 0.15) * (1 - ss((td - 1.35) / 0.15)))

        # Gatilho 0 (B1-2.1) com o título
        self.b()
        l1 = Lc([y_, "(", x_, r",\,0)=", f_, "(", x_, ")"], Ys[0])
        rs_ = cd.solta_anel()
        self.add(*rs_)
        self.titulo_e(TITULOS["B1-2"], l1, extra=tuple(FadeOut(r_) for r_ in rs_))
        self.degrau("B1-2.1", "y(x, 0) = f(x); a conta turquesa do B1-1 sai")
        # Gatilho 1 (B1-2.p1): eixos O′x′ presos ao pico + chave v t
        self.b()
        eix = VGroup(Line(P3(0, YF - 0.2), P3(0, YF + 0.8), stroke_width=2.0, color=TURQ),
                     SetaF((-0.2, YF), (1.2, YF), TURQ, w=2.0, ponta=0.14, larg=0.11))
        r_o = Fm([("O'", TURQ)], size=22, caneta=False)
        r_x = Fm([("x'", TURQ)], size=22, caneta=False)
        for m in (r_o, r_x):
            m._coluna = False

        def up_eix(m):
            xo, a = x_o(), al_o()
            m[0].put_start_and_end_on(P3(xo, YF - 0.2), P3(xo, YF + 0.8))
            m[0].set_stroke(opacity=a)
            m[1].poe((xo - 0.2, YF), (xo + 1.2, YF))
            m[1].set_opacity(a)
            r_o.move_to(P3(xo + 0.2, YF + 0.98)).set_opacity(a)
            r_x.move_to(P3(xo + 1.30, YF - 0.27)).set_opacity(a)
        eix.add_updater(up_eix)
        ch = VGroup()
        rvt = Fm([v_, r"\,t"], size=22, caneta=False)
        rvt._coluna = False

        def up_ch(m):
            xo, a = x_o(), al_o()
            x0 = float(cd.X(0.5))
            m.become(chave_h(x0, max(x0 + 0.02, xo), 1.4, GEO, w=1.8, h=0.12))
            m.set_stroke(opacity=a if xo - x0 > 0.06 else 0.0)
            rvt.move_to(P3((x0 + xo) / 2, 1.02)).set_opacity(a if xo - x0 > 0.45 else 0.0)
        ch.add_updater(up_ch)
        self.add(eix, ch, r_o, r_x, rvt)
        up_eix(eix)
        up_ch(ch)
        self.degrau("B1-2.p1", "eixos O′x′ presos ao pico; chave v t de x = 0,5 m até O′")
        # Gatilho 2 (B1-2.2)
        self.b()
        l2 = Lc([("@NO REFERENCIAL QUE ANDA:", GEO), y_, "=", f_, "(", xl_, ")"], Ys[1])
        self.esc(l2)
        self.degrau("B1-2.2", "no referencial que anda: y = f(x′)")
        # Gatilho 3 (B1-2.3): x′ = x − v t (v t voa da chave)
        self.b()
        l3 = Lc([xl_, "=", x_, "-", v_, r"\,t"], Ys[2])
        if rvt.get_fill_opacity() < 0.5:
            self.ate_t(self.t + 0.1)
        self.voaA(l3, [rvt], nota="v t da chave")
        self.degrau("B1-2.3", "x′ = x − v t (v t voa da chave)")
        # Gatilho 4 (B1-2.4): moldura
        self.b()
        l4 = Lc([y_, "(", x_, r",\,", "t", ")=", f_, "(", x_, "-", v_, r"\,t", ")"], Ys[3])
        r4_ = self.ritmo_ate(l4, extra_t=0.8)
        self.pena(l4, ritmo=min(1.4, r4_))
        mo4 = moldura(l4.get_left()[0] - 0.15, l4.get_bottom()[1] - 0.12, l4.get_right()[0] + 0.15, l4.get_top()[1] + 0.12)
        self.play(Create(mo4), run_time=0.6)
        self.degrau("B1-2.4", "y(x, t) = f(x − v t) emoldurada")
        # Gatilho 5 (B1-2.p2): sombra GEO 40 % do perfil de t = 0
        self.b()
        xs0 = np.linspace(0, LM, 300)
        som = pc(cd.X(xs0), cd.Y(fref(xs0)), GEO, 1.6, 0.4)
        self.play(Create(som), run_time=1.0)
        self.degrau("B1-2.p2", "sombra do perfil de t = 0; o perfil de agora é a sombra deslocada de v t")
        # Gatilho 6 (B1-2.5): f concreta (2 sublinhas)
        self.b()
        l5 = Lc([f_, "(", x_, ")=", A_, ("b^2", GEO), "/(", ("b^2", GEO), "+(", x_, r"-0{,}5)^2)"], Ys[4])
        l5b = Lc([A_, r"=0{,}15\ \mathrm{m}\quad", b_, r"=0{,}30\ \mathrm{m}"], Ys[5])
        self.escs(l5, l5b)
        self.degrau("B1-2.5", "f(x) = A b²/(b² + (x − 0,5)²) · A = 0,15 m · b = 0,30 m")
        # Gatilho 7 (B1-2.6): glyph map (o x vira x − 0,5 − 1,0 t)
        self.b()
        l6 = Lc([y_, "(", x_, r",\,", "t", ")=", A_, ("b^2", GEO), "/(", ("b^2", GEO), "+(", x_, r"-0{,}5-1{,}0\,", "t", ")^2)"], Ys[6])
        self.gmA("B1-2.6 x → x − 0,5 − 1,0 t", l5, l6, rt=1.3, copia=True)
        self.degrau("B1-2.6", "y(x, t) = A b²/(b² + (x − 0,5 − 1,0 t)²)")
        # Gatilho 8 (B1-2.7): pico e A/2 em t = 1,0 s
        self.b()
        self.agenda(fo, self.alvo / FPS - 1.6, 1.0)        # um pulso em t = 1,0 s perto do fim da fala (o alvo 08 mostra o pico em 1,5 m)
        l7 = Lc(["t", r"=1{,}0\ \mathrm{s}:", ("@PICO EM", X), ("x", GEO), (r"=1{,}5\ \mathrm{m}", X)], Ys[7])
        l7b = Lc([y_, r"(1{,}8\ \mathrm{m};\,1{,}0\ \mathrm{s})=", A_, "/2"], Ys[7], x=l7.get_right()[0] + 0.35)
        if l7b.get_right()[0] > XMAX:
            l7b = Lc([y_, r"(1{,}8\ \mathrm{m};\,1{,}0\ \mathrm{s})=", A_, "/2"], Ys[7] - 0.62, x=COLX)
        # marcador de A/2 na conta de x = 1,8 m (laranja), seguindo a conta, visível em torno de t = 1,0 s
        ib = int(np.argmin(np.abs(cd.xc - 1.8)))
        mk_d = Dot(P3(0, 0), radius=0.09, color=X)
        mk_l = tracejado((0, 0), (0, 1), X, 1.2, 0.9, dash=0.07)
        mk_r = Fm([A_, "/2"], size=22, caneta=False)
        mk_r._coluna = False

        def up_mk(m):
            td = fo.tdisp()
            a = float(ss((td - 0.7) / 0.15) * (1 - ss((td - 1.2) / 0.15)))
            p = cd.contas[ib].get_center()
            mk_d.move_to(p).set_opacity(a)
            xb = p[0]
            mk_l.become(tracejado((xb, YF), (xb, p[1] if abs(p[1] - YF) > 0.03 else YF + 0.03), X, 1.2, 0.9, dash=0.07))
            mk_l.set_stroke(opacity=0.9 * a)
            mk_r.move_to(p + P3(0.3, 0.3)).set_opacity(a)
        mk_d.add_updater(up_mk)
        up_mk(mk_d)
        self.add(mk_d, mk_l, mk_r)
        self.escs(l7, l7b)
        self.degrau("B1-2.7", "t = 1,0 s: pico em x = 1,5 m · y(1,8 m; 1,0 s) = A/2")
        self.marca_t(fo, 1.0, "08_B1-2_referencial")
        self.fecha_ancora(keep=(cd,), antes=0.45)

    # ═══════════════════ B1-3 · PARA QUE LADO ANDA? (alvo 09) ═══════════════════
    def b13(self):
        self.an("B1-3")
        cd, fo, rel = self.cd, self.fonte, self.rel
        XS = 4.6           # fonte virtual à direita (m)

        # Gatilho 0 (B1-3.1)
        self.b()
        l1 = Lc([x_, "-", v_, r"\,t=c", r"\ \rightarrow\ ", x_, "=c+", v_, r"\,t"], LIN[0])
        self.titulo_e(TITULOS["B1-3"], l1)
        self.degrau("B1-3.1", "x − v t = c → x = c + v t")
        # Gatilho 1 (B1-3.2): os pulsos da esquerda param de nascer
        T_p1 = self.tq(2)
        fo.corta_rep(ate=rel() + (T_p1 - self.tc()) - 4.0)
        self.b()
        l2 = Lc([y_, "=", g_, "(", x_, "+", v_, r"\,t", ")", ("@ANDA PARA", GEO), (r"-x", GEO)], LIN[1])
        self.esc(l2)
        self.degrau("B1-3.2", "y = g(x + v t) → anda para −x")
        # Gatilho 2 (B1-3.p1): pulso entrando pela direita, sem pegador; seta v para −x sobre a crista
        self.b()
        t_ult = max(t0 for t0, _, _, d, _ in fo.pulsos(rel()) if d == 1)
        t_livre = t_ult + 4.2
        t0r = max(rel() + 0.5, t_livre)
        h_r = h_lor(v=1.0)
        n_r = 0
        T_fim = rel() + (self.alvo / FPS - self.tc())
        tr = t0r
        while tr < T_fim + 4:
            fo.add(tr, h_r, T0=tr, dir_=-1, xsrc=XS)
            n_r += 1
            tr += 6.0
        print(f"[direita] {self.lote} B1-3 {n_r} pulsos da direita a partir de t0={t0r:.2f} (último da esquerda livre em {t_livre:.2f})")
        self.play(cd.am.animate.set_value(0.0), run_time=0.6)

        def xr_pico():
            t = rel()
            cands = [XS - (t - t0) for t0, h, T0, d, xs in fo.pulsos(t) if d == -1 and -0.6 <= XS - (t - t0) <= LM + 0.1]
            return min(cands) if cands else None

        def seta_esq():
            xp = xr_pico()
            if xp is None or xp < 0.35 or xp > LM - 0.1:
                return None
            xx = float(cd.X(xp))
            yy = YF + ESC * A_P + 0.38
            return ((xx + 0.45, yy), (xx - 0.45, yy))
        sv = SetaViva(seta_esq, VEL, w=2.6, ponta=0.16, larg=0.13)
        rv = seta_v_rot()

        def up_rv(m):
            r_ = seta_esq()
            if r_ is None:
                m.set_opacity(0.0)
                return
            m.move_to(P3(r_[1][0] - 0.28, r_[1][1])).set_opacity(1.0)
        rv.add_updater(up_rv)
        up_rv(rv)
        self.add(sv, rv)
        self.degrau("B1-3.p1", "pulso de mesma forma entra pela direita (g(x + v t)), sem pegador à esquerda")
        # Gatilho 3 (B1-3.3)
        self.b()
        l3 = Lc([y_, "=", A_, r"\,e^{-x^2/b^2}\,e^{-t^2}", ("@: NÃO ANDA", GEO)], LIN[2])
        self.esc(l3)
        self.degrau("B1-3.3", "y = A e^(−x²/b²) e^(−t²): não anda")
        # Gatilho 4 (B1-3.p2): miniatura da corcova que pisca
        self.b()
        OXc, OYc = -4.5, -2.5
        fio_c = seg((-6.5, OYc), (-2.5, OYc), STEEL, 1.8)
        tau0 = self.tc()

        def corc(m):
            tt = ((self.tc() - tau0) % 2.0) / 2.0 * 3.0 - 1.5
            s = np.linspace(-1.8, 1.8, 200)
            yv = 1.6 * math.exp(-tt * tt) * np.exp(-(s / 0.5) ** 2)
            k = yv > 0.03                                  # a corcova não pinta a linha de base
            if k.sum() < 4:
                m.set_points_as_corners([P3(OXc, OYc), P3(OXc + 1e-4, OYc)]).set_stroke(X, 3.0, 0.0)
                return
            m.set_points_smoothly([P3(OXc + a, OYc + b) for a, b in zip(s[k], yv[k])])
            m.set_stroke(X, 3.0, 1.0)
        cv = VMobject()
        corc(cv)
        cv.add_updater(corc)
        cruz = VGroup(seg((-3.40, -2.15), (-3.14, -2.41), GEO, 3.0), seg((-3.40, -2.41), (-3.14, -2.15), GEO, 3.0))   # final: junto do pé da corcova (≈ 35 px no beat)
        tcs = tx("CRESCE E SOME NO LUGAR", -4.5, -2.95, size=15, cor=GEO, bold=False, minimo=17.0)
        tcs._coluna = False
        self.play(Create(fio_c), Create(cv), run_time=0.7)
        self.play(*E(cruz, ritmo=0.4), run_time=0.4)
        self.pena(tcs, ritmo=0.45)
        self.degrau("B1-3.p2", "corcova A e^(−s²/b²) e^(−τ²) cresce e some no lugar (miniatura)")
        # Gatilho 5 (B1-3.4): o teste de ouro (moldura)
        self.b()
        l4 = Lc([("@ONDA PROGRESSIVA:", WH), "x", ("@E", WH), "t", ("@SÓ JUNTOS, EM", WH), x_, r"\mp", v_, r"\,t"], LIN[3])
        l4[1][0][0].set_fill(GEO)
        if l4.get_right()[0] > XMAX:
            l4 = Lc([("@ONDA PROGRESSIVA:", WH), x_, ("@E", WH), "t", ("@SÓ JUNTOS,", WH)], LIN[3])
        r4_ = self.ritmo_ate(l4, extra_t=0.8)
        self.pena(l4, ritmo=min(1.4, r4_))
        mo = moldura(l4.get_left()[0] - 0.15, l4.get_bottom()[1] - 0.12, min(7.62, l4.get_right()[0] + 0.15), l4.get_top()[1] + 0.12)
        self.play(Create(mo), run_time=0.6)
        self.degrau("B1-3.4", "onda progressiva: x e t só juntos, em x ∓ v t (moldura)")
        # marca: pulso da direita na corda
        t_m = None
        T_lim = self.alvo / FPS - 0.9
        for t0, h, T0, d, xs in fo.pulsos(rel() + 30):
            if d == -1:
                ts = self.tc() + (t0 + (XS - 1.3) - rel())
                if self.t + 0.1 < ts < T_lim:
                    t_m = ts
        if t_m:
            self.ate_t(t_m)
        else:
            self.ate_t(T_lim)
        self.marca("09_B1-3_sentido")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════ B1-4 · A CORDA GUARDA A HISTÓRIA DA MÃO (alvo 10) ═══════════════════
    def b14(self):
        self.an("B1-4")
        rel = Relogio(self).liga(de=0.0)
        fo = Fonte(self, v=1.0, rel=rel)
        self.fonte, self.rel = fo, rel
        cd = CordaV(self, fo, xm=XM, yf=YF, Lm=LM, rot=(XM + 0.1, YF - 0.95 - 0.06), nome="B1-4 corda mão torta")
        self.cd = cd
        T_p1 = self.tq(3)
        # pulsos de referência até a mão torta (o último sai da corda antes do B1-4.p1)
        self.agenda(fo, self.tc() + 4.6, 0.0)
        fo.corta_rep(ate=rel() + (T_p1 - self.tc()) - 4.0)          # final: sem trecho ≥ 6 s parado (voz real)
        self.add(cd)
        self.titulo(TITULOS["B1-4"], rt=0.6, extra=tuple(nasce_corda(self, cd)))
        self.pena(cd.rot, ritmo=0.4)
        pmao = PainelG(-7.0, -3.0, 4.0, 1.5, passo=0.5, rot_x="t", roty=(("y", X), (r"(0,\,", WH), ("t", WH), (")", WH)),
                       marcas=((0.5, "0,5"), (1.0, "1"), (1.5, "1,5"), (2.0, "2")), sx=2.0, titulo="MÃO", tit_xy=(-5.0, -1.0))

        # Gatilho 0 (B1-4.1)
        self.b()
        l1 = Lc([y_, r"(0,\,", "t", ")=", f_, "(-", v_, r"\,t", ")"], 2.5)
        self.esc(l1)
        self.degrau("B1-4.1", "y(0, t) = f(−v t)")
        # Gatilho 1 (B1-4.2): glyph map (tira −v em evidência) + 2ª sublinha
        self.b()
        a2 = Lc([f_, "(", x_, "-", v_, r"\,t", ")"], 1.75)
        self.pena(a2, ritmo=0.7)
        l2 = Lc([f_, "(", x_, "-", v_, r"\,t", ")=", f_, "(-", v_, r"\,(", "t", "-", x_, "/", v_, "))"], 1.75)
        # f ( x − v t ) → lado direito: f(−v(t − x/v)); o lado esquerdo renasce na caneta
        self.gm("B1-4.2 −v em evidência", a2, l2, [([0], [8]), ([1], [9]), ([2], [15]), ([3], [10]), ([4], [11]), ([5], [13]), ([6], [19])], rt=1.3)
        l2b = Lc(["=", y_, r"(0,\,", "t", "-", x_, "/", v_, ")"], 1.15)
        self.esc(l2b, rmax=1.4)
        self.degrau("B1-4.2", "f(x − v t) = f(−v (t − x/v)) · = y(0, t − x/v)")
        # Gatilho 2 (B1-4.3)
        self.b()
        l3 = Lc([("@ATRASO =", WH), x_, "/", v_], 0.3)
        self.esc(l3)
        self.degrau("B1-4.3", "atraso = x/v")
        # Gatilho 3 (B1-4.p1): a mão torta; o painel MÃO nasce com o cursor (pulsos tortos a cada 4 s)
        self.b()
        T_p2 = self.tq(4)
        c_p2 = rel() + (T_p2 - self.tc())
        t0s = []
        t0 = c_p2 - 2.0
        while t0 - 4.0 >= rel() + 0.6:
            t0 -= 4.0
        ht = h_torta(0.30, 0.5, 1.5)
        k = t0
        while k <= c_p2 - 2.0 + 1e-6:
            fo.add(k, ht, T0=k)
            t0s.append(k)
            k += 4.0
        self.t0_torta = t0s[-1]
        print(f"[torta] {self.lote} B1-4 pulsos tortos em t0 = {[round(a, 2) for a in t0s]} (congela em {c_p2:.2f})")

        def tau_m():
            t = rel()
            atuais = [a for a in t0s if a <= t + 1e-9]
            return (t - atuais[-1]) if atuais else -1.0
        self.play(*entra_painel(pmao), run_time=0.9)
        cmao = pmao.curva(lambda tt: float(ht(np.array([tt]))[0]), tau_m, 8.0, 2.0)
        cur = pmao.cursor(tau_m, 2.0)
        self.add(cmao, cur)
        self.degrau("B1-4.p1", "mão torta: sobe 0,15 m em 0,5 s, desce em 1,0 s; painel MÃO pelo cursor")
        # Gatilho 4 (B1-4.p2): congela em t = 2,0 s
        self.b()
        self.congela(fo, self.t0_torta + 2.0)
        P = lambda xm_: float(cd.X(xm_))
        AMB = ANG
        c05 = chave_h(P(1.5), P(2.0), 1.65, TURQ, rot_=[(r"0{,}5\ \mathrm{m}", TURQ)], size=22, w=1.8)
        c10 = chave_h(P(0.5), P(1.5), 1.65, AMB, rot_=[(r"1{,}0\ \mathrm{m}", AMB)], size=22, w=1.8)
        tt1 = np.linspace(0, 0.5, 40)
        sub = pc(pmao.ox + 2.0 * tt1, pmao.oy + 8.0 * ht(tt1), TURQ, 4.4)
        tt2 = np.linspace(0.5, 1.5, 60)
        des = pc(pmao.ox + 2.0 * tt2, pmao.oy + 8.0 * ht(tt2), AMB, 4.4)
        xr = np.linspace(1.5, 2.0, 40)
        fre = pc(cd.X(xr), cd.Y(fo.y(xr)), TURQ, 4.4)
        fre.set_z_index(3)
        xr2 = np.linspace(0.5, 1.5, 60)
        tra = pc(cd.X(xr2), cd.Y(fo.y(xr2)), AMB, 4.4)
        tra.set_z_index(3)
        t_sub = tx("SUBIDA", -6.10, -1.50, size=15, cor=TURQ, ha="left", minimo=17.0)
        t_des = tx("DESCIDA", -4.8, -1.85, size=15, cor=AMB, ha="left", minimo=17.0)
        t_fre = tx("FRENTE", P(1.75), 2.95, size=15, cor=TURQ, minimo=17.0)
        t_tra = tx("TRÁS", P(1.0), 2.95, size=15, cor=AMB, minimo=17.0)
        for m in (t_sub, t_des, t_fre, t_tra):
            m._coluna = False
        self.play(Create(sub), Create(des), Create(fre), Create(tra), *E(c05, c10, ritmo=0.4), run_time=0.8)
        self.pena(t_sub, t_des, t_fre, t_tra, ritmo=0.45)
        self.degrau("B1-4.p2", "congela em t = 2,0 s: frente 2,0 m, pico 1,5 m, cauda 0,5 m; subida ↔ frente em turquesa")
        # Gatilho 5 (B1-4.4): duas sublinhas
        self.b()
        l4 = Lc([("@SUBIDA:", TURQ), (r"0{,}5\ \mathrm{s}\ \rightarrow", TURQ), ("@FRENTE:", TURQ), (r"0{,}5\ \mathrm{m}", TURQ)], -0.45)
        l4b = Lc([("@DESCIDA:", AMB), (r"1{,}0\ \mathrm{s}\ \rightarrow", AMB), ("@TRÁS:", AMB), (r"1{,}0\ \mathrm{m}", AMB)], -1.05)
        self.escs(l4, l4b)
        self.degrau("B1-4.4", "subida 0,5 s → frente 0,5 m · descida 1,0 s → trás 1,0 m")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("10_B1-4_historia_mao")
        self.fecha_ancora(antes=0.45)
