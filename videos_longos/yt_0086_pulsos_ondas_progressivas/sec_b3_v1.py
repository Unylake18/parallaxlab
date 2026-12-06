"""yt_0086 · PB3 = B3-1 a velocidade é do meio · B3-2 o palpite das unidades · B3-3 o empurrão da mão ·
B3-4 o sinal no poço da mina · B3-5 o bloco de ferro (alvos 13–18)."""
from p86 import *  # noqa: F401,F403

XM, YF, LM = -7.0, 1.8, 2.2


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


def h_episodio(vy=0.30, ts=1.2):
    """Mão com v_y constante por ts segundos e volta com a mesma velocidade (rampa que nasce de novo a cada episódio)."""
    amp = vy * ts

    def h(tau):
        t = np.asarray(tau, float)
        return np.where(t <= 0, 0.0, np.where(t <= ts, vy * t, np.where(t <= 2 * ts, amp - vy * (t - ts), 0.0)))
    h.sup = (0.0, 2 * ts)
    return h


class PB3(C86P):
    ANTES = TITULOS["B2-2"]

    def corpo(self):
        self.b31()
        self.b32()
        self.b33()
        self.b34()
        self.b35()

    # ═══════════════════ B3-1 · A VELOCIDADE É DO MEIO (alvo 13) ═══════════════════
    def b31(self):
        self.an("B3-1")
        rel = Relogio(self).liga(de=0.0)
        self.rel = rel
        YS = (2.0, 0.3, -1.4)
        VS = (1.0, 2.0, 0.5)
        fos, cds, t0s = [], [], [[], [], []]
        for i, (y0, v) in enumerate(zip(YS, VS)):
            fo = Fonte(self, v=v, rel=rel)
            cd = CordaV(self, fo, xm=-6.5, yf=y0, Lm=2.6, r=0.10 if i == 2 else 0.07, fade=0.15,
                        rot=(-6.4, y0 - 0.95 - 0.06) if i == 2 else None, nome=f"B3-1 corda {i + 1}")
            fos.append(fo)
            cds.append(cd)
        self.fos, self.cds = fos, cds

        def crono_val(i):
            def f():
                c = rel()
                at = [a for a in t0s[i] if c >= a - 0.3]
                return min(2.0 / VS[i], max(0.0, c - at[-1])) if at else 0.0
            return f
        crs = [Crono(2.6, y0 + 0.1, crono_val(i), pref="") for i, y0 in enumerate(YS)]
        labs = [Fm([FT_, r"=2{,}0\ \mathrm{N}\quad", mu_, r"=2{,}0\ \mathrm{kg/m}"], size=22, caneta=False),
                Fm([FT_, r"=8{,}0\ \mathrm{N}"], size=22, caneta=False),
                Fm([mu_, r"=8{,}0\ \mathrm{kg/m}"], size=22, caneta=False)]
        for lb, y0 in zip(labs, YS):
            poe_em(lb, -6.5, y0 + 0.66, "left")
            lb._coluna = False
        chegs = VGroup(*[tracejado((-0.5, y0 - 0.3), (-0.5, y0 + 0.6), GEO, 1.5, 0.8, dash=0.09) for y0 in YS])
        r2m = tx("2,0 m", -0.5, 2.95, size=15, cor=GEO, bold=False, minimo=17.0)
        r2m._coluna = False
        for c in crs:
            c.alfa(0.0)
        self.add(*cds, *crs)
        nas = [a for cd in cds for a in nasce_corda(self, cd)]

        def c_de(T):
            return rel() + (T - self.tc())

        # Gatilho 0 (B3-1.1) com o título; as cordas nascem junto
        self.b()
        l1 = Lc([("@FORMA E TAMANHO: MESMA", WH), v_], 2.5, x=4.2)
        l1b = None
        if l1.get_right()[0] > XMAX:
            l1 = Lc([("@FORMA E TAMANHO:", WH)], 2.5, x=4.2)
            l1b = Lc([("@MESMA", WH), v_], 2.5 - 0.42, x=4.2)
        self.titulo_e(TITULOS["B3-1"], l1, ritmo=0.9, extra=tuple(nas) + tuple(UpdateFromAlphaFunc(c, lambda m, a: m.alfa(a)) for c in crs))
        if l1b is not None:
            self.pena(l1b, ritmo=0.9)
        self.play(Create(chegs), run_time=0.5)
        self.pena(*labs, r2m, cds[2].rot, ritmo=0.3)
        self.palco("B3-1 três cordas + chegada em 2,0 m + cronômetros", self.t, self.t, 0, 0)
        self.degrau("B3-1.1", "forma e tamanho: mesma v")
        # Gatilho 1 (B3-1.p1): pulso estreito e baixo, depois largo e alto, na corda 1
        self.b()
        t0n = c_de(self.t) + 1.7
        t0w = t0n + 6.5
        fos[0].add(t0n, h_lor(0.08, 0.15, 1.0), T0=t0n)
        fos[0].add(t0w, h_lor(0.20, 0.45, 1.0), T0=t0w)
        t0s[0] += [t0n, t0w]
        self.degrau("B3-1.p1", f"corda 1: estreito (A 0,08 m, b 0,15 m) t0 = {t0n:.2f}; largo (A 0,20 m, b 0,45 m) t0 = {t0w:.2f}; chegada em 2,0 m a 2,0 s")
        # Gatilho 2 (B3-1.p2): corda 2 (8,0 N)
        self.b()
        t02 = c_de(self.t) + 1.6
        fos[1].add(t02, fos[1].href, T0=t02)
        t0s[1].append(t02)
        self.degrau("B3-1.p2", f"corda 2 (F_T = 8,0 N, v = 2,0 m/s): t0 = {t02:.2f}, chegada em 1,0 s")
        # Gatilho 3 (B3-1.2)
        self.b()
        l2 = Lc([r"4\times", FT_, r"\rightarrow 2\times", v_], 1.75, x=4.2)
        self.esc(l2)
        self.degrau("B3-1.2", "4 × F_T → 2 × v")
        # Gatilho 4 (B3-1.p3): corda 3 (μ = 8,0 kg/m)
        self.b()
        h3 = h_lor(A_P, B_P, 0.5, s1=4.0, s2=7.0)
        t03 = c_de(self.t) + 2.5
        fos[2].add(t03, h3, T0=t03)
        t0s[2].append(t03)
        self.degrau("B3-1.p3", f"corda 3 (μ = 8,0 kg/m, v = 0,50 m/s): t0 = {t03:.2f}, chegada em 4,0 s")
        # Gatilho 5 (B3-1.3)
        self.b()
        l3 = Lc([r"4\times", mu_, r"\rightarrow", v_, "/2"], 1.0, x=4.2)
        self.esc(l3, rmax=1.4)
        self.degrau("B3-1.3", "4 × μ → v/2")
        # chegada simultânea: as três mãos repetem o pulso de referência, com saídas escalonadas (2,0 / 1,0 / 4,0 s)
        T_m = self.alvo / FPS - 1.0
        cm = c_de(T_m)
        livres = (t0w + 2.0 + 3.0, t02 + 1.0 + 2.0, t03 + 4.0 + 3.0)
        for i, (fo, v) in enumerate(zip(fos, VS)):
            t0f = cm - 2.0 / v
            pre = 4.2 if i == 2 else 3.3 / v
            if t0f - pre >= max(livres[i], c_de(self.t) + 0.2):
                fo.add(t0f, h3 if i == 2 else fo.href, T0=t0f)
                t0s[i].append(t0f)
                print(f"[chegada] {self.lote} corda {i + 1}: t0 = {t0f:.2f}, pico em 2,0 m em {cm:.2f}")
            else:
                print(f"[chegada] AVISO corda {i + 1}: sem tempo para o pulso final (t0 {t0f:.2f}, livre {livres[i]:.2f})")
        self.ate_t(T_m)
        print(f"[marca-t] 13 picos: " + ", ".join(f"{float(np.argmax(cd.ys(cd.xc)) + 1) * 0.1:.2f} m" for cd in cds))
        self.marca("13_B3-1_tres_cordas")
        # emenda: a corda 1 fica e vai para a posição padrão; o resto sai
        self.ate_t(self.alvo / FPS - 0.45)
        cd1 = cds[0]
        sai_ = [m for m in self.snap() if m is not cd1]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        rep_n = tracejado((XM, YF), (XM + ESC * LM, YF), WH, 1.2, 0.25, dash=0.12)
        self.play(*[FadeOut(m) for m in sai_], cd1.dx.animate.set_value(-0.5), cd1.dy.animate.set_value(-0.2),
                  cd1.nc.animate.set_value(22.0), cd1.cf.animate.set_value(2.2 / 2.6), cd1.ar.animate.set_value(0.0), Create(rep_n), run_time=0.45)
        self.remove(*sai_)
        self.persiste(cd1, rep_n)
        self.cd, self.fonte, self.rep_n = cd1, fos[0], rep_n

    # ═══════════════════ B3-2 · O PALPITE DAS UNIDADES (alvo 14) ═══════════════════
    def b32(self):
        self.an("B3-2")
        cd, fo, rel = self.cd, self.fonte, self.rel
        self.agenda(fo, self.tc() + 5.0, 1.0)
        # Gatilho 0 (B3-2.1) com o título
        self.b()
        l1 = Lc(["[", FT_, r"]=\mathrm{kg\cdot m/s^2}", r"\qquad[", mu_, r"]=\mathrm{kg/m}"], LIN[0])
        self.titulo_e(TITULOS["B3-2"], l1)
        self.degrau("B3-2.1", "[F_T] = kg·m/s² · [μ] = kg/m")
        # Gatilho 1 (B3-2.2): glyph map + kg cortando
        self.b()
        P2 = ["[", FT_, "/", mu_, "]=(", r"\mathrm{kg}", r"\cdot\mathrm{m/s^2})/(", r"\mathrm{kg}", r"/\mathrm{m})=\mathrm{m^2/s^2}"]
        l2 = Lc(P2, LIN[1])
        self.gmA("B3-2.2 divisão", l1, l2, rt=1.3, copia=True)
        rk = VGroup(risco(l2, ii(P2, 5)), risco(l2, ii(P2, 7)))
        self.play(Create(rk), run_time=0.6)
        self.degrau("B3-2.2", "[F_T/μ] = (kg·m/s²)/(kg/m) = m²/s² (kg corta)")
        # Gatilho 2 (B3-2.3)
        self.b()
        l3 = Lc([v_, r"=C\,", RZ([FT_, "/", mu_])], LIN[2])
        self.esc(l3)
        self.degrau("B3-2.3", "v = C √(F_T/μ)")
        # Gatilho 3 (B3-2.4)
        self.b()
        l4 = Lc([r"3\times\,", "t", r"\ \rightarrow\ ", v_, r"/3\ \rightarrow\ ", FT_, "/9"], LIN[3])
        self.esc(l4)
        self.degrau("B3-2.4", "3 × t → v/3 → F_T/9")
        self.marca_t(fo, 1.0, "14_B3-2_unidades")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════ B3-3 · O EMPURRÃO DA MÃO (alvos 15, 16) ═══════════════════
    def b33(self):
        self.an("B3-3")
        X3, Y3 = -6.75, 1.2
        rel = Relogio(self).liga(de=0.0)
        fo = Fonte(self, v=1.0, rel=rel)
        cd = CordaV(self, fo, xm=X3, yf=Y3, Lm=LM, rot=(X3, 2.9), nome="B3-3 rampa")
        self.add(cd)
        self.titulo(TITULOS["B3-3"], rt=0.6, extra=tuple(nasce_corda(self, cd, rt=0.6)))

        def c_de(T):
            return rel() + (T - self.tc())
        # Gatilho 0 (B3-3.p1): a mão passa a subir com v_y constante (episódios a cada 6 s; o último congela em 1,2 s)
        self.b()
        T_p2 = self.tq(1)
        cp2 = c_de(T_p2)
        he = h_episodio(0.30, 1.2)
        t0 = cp2 - 1.2
        eps = []
        while t0 >= c_de(self.t) + 0.1:
            eps.append(t0)
            t0 -= 6.0
        for a in eps:
            fo.add(a, he, T0=a)
        t_ult = max(eps)
        print(f"[rampa] {self.lote} episódios em t0 = {sorted(round(a, 2) for a in eps)}; congela em {cp2:.2f}")
        self.pena(cd.rot, ritmo=0.4)

        def vy_de(xx):
            dt = 1e-3
            t = rel()
            return float((fo.y(np.array([xx]), t + dt)[0] - fo.y(np.array([xx]), t - dt)[0]) / (2 * dt))

        setas = VGroup()
        for xc_ in cd.xc[:-1]:
            def f(xc_=xc_):
                vy = vy_de(xc_)
                if abs(vy) < 0.03:
                    return None
                p = cd.pt(xc_)
                s_ = np.sign(vy)
                return ((p[0], p[1] + 0.11 * s_), (p[0], p[1] + 0.11 * s_ + 1.0 * vy))
            setas.add(SetaViva(f, VY, w=2.0, ponta=0.12, larg=0.10))

        def ep_atual():
            t = rel()
            at = [a for a in eps if t >= a]
            return max(at) if at else None

        def xP():
            a = ep_atual()
            if a is None:
                return None
            xp = rel() - a
            return xp if 0.05 < xp < LM - 0.15 else None
        rP = Fm([("P", WH)], size=24, caneta=False)
        rP._coluna = False
        rP.add_updater(lambda m: m.move_to(P3(float(cd.X(xP())) + 0.12, Y3 - 0.32)).set_opacity(1.0) if xP() is not None else m.set_opacity(0.0))
        sv = SetaViva(lambda: None if xP() is None else ((float(cd.X(xP())) + 0.25, Y3 + 0.32), (float(cd.X(xP())) + 0.95, Y3 + 0.32)), VEL, w=2.6, ponta=0.16, larg=0.13)
        rv = seta_v_rot()
        rv.add_updater(lambda m: m.move_to(P3(float(cd.X(xP())) + 1.2, Y3 + 0.32)).set_opacity(1.0) if xP() is not None else m.set_opacity(0.0))
        self.add(setas, rP, sv, rv)
        self.degrau("B3-3.p1", "mão com v_y = 0,30 m/s constante: rampa reta até o bico P (episódios de 1,2 s)")
        # Gatilho 1 (B3-3.p2): congela em t = 1,2 s; os dois triângulos acendem com a mesma orientação
        self.b()
        self.congela(fo, t_ult + 1.2)
        xh, yh = X3, float(cd.Y(0.36))
        xp_, yp_ = float(cd.X(1.2)), Y3
        tri_r = Polygon(P3(xh, yh), P3(xh, yp_), P3(xp_, yp_)).set_fill(X, 0.22).set_stroke(X, 1.6)
        ch_vy = chave_v(-7.10, yp_, yh, X, None, lado=-1, w=1.8)
        r_vyt = Fm([vy_, r"\,t"], size=22, caneta=False)
        r_vyt.move_to(P3(-7.35, yh + 0.33))
        ch_vt = chave_h(xh, xp_, yp_ - 0.35, GEO, w=1.8)
        r_vt = Fm([v_, r"\,t"], size=22, caneta=False)
        r_vt.move_to(P3((xh + xp_) / 2, yp_ - 0.78))
        FX0, FX1, FY0 = -3.4, -6.0, -2.6
        FY1 = FY0 + 0.30 * (FX0 - FX1)          # paralela à rampa: F_y/F_T = v_y/v = 0,30
        tri_f = Polygon(P3(FX0, FY0), P3(FX1, FY0), P3(FX1, FY1)).set_fill(FC, 0.12).set_stroke(FC, 1.2, 0.7)
        s_FT = seta((FX0, FY0), (FX1, FY0), FC, w=3.0, ponta=0.2, larg=0.16)
        s_Fy = seta((FX1, FY0), (FX1, FY1), FC, w=3.0, ponta=0.18, larg=0.15)
        r_FT = Fm([FT_], size=24, caneta=False).move_to(P3((FX0 + FX1) / 2, FY0 - 0.32))
        r_Fy = Fm([Fy_], size=24, caneta=False).move_to(P3(FX1 - 0.38, (FY0 + FY1) / 2))
        t_tri = tx("FORÇAS DA MÃO NA CORDA", (FX0 + FX1) / 2, FY1 + 0.42, size=15, cor=GEO, bold=False, minimo=17.0)
        nota = linha([("@INCLINAÇÃO PEQUENA: TENSÃO", GEO), (r"\approx", GEO), FT_], size=22, tsize=13.0)
        poe_em(nota, -6.9, -0.75, "left")
        for m in (r_vyt, r_vt, r_FT, r_Fy, t_tri, nota):
            m._coluna = False
        self.play(DrawBorderThenFill(tri_r), DrawBorderThenFill(tri_f), Create(s_FT), Create(s_Fy), *E(ch_vy, ch_vt, ritmo=0.4), run_time=1.0)
        self.pena(r_vyt, r_vt, r_FT, r_Fy, t_tri, ritmo=0.35)
        self.pena(nota, ritmo=0.45)
        self.degrau("B3-3.p2", "congela em t = 1,2 s: rampa (v_y t, v t) e forças (F_T, F_y) semelhantes, mesma orientação")
        # Gatilho 2 (B3-3.1): termos voam dos triângulos
        self.b()
        l1 = Lc([Fy_, "/", FT_, "=", vy_, r"\,t\,/\,", v_, r"\,t"], LIN[0])
        self.voaA(l1, [r_Fy, r_FT, r_vyt, r_vt], nota="F_y, F_T, v_y t, v t dos triângulos")
        self.ate_t(self.tb() - 0.6)
        self.marca("15_B3-3_triangulos")
        self.degrau("B3-3.1", "F_y/F_T = v_y t/v t")
        # Gatilho 3 (B3-3.2)
        self.b()
        l2 = Lc([Fy_, "=", FT_, r"\,", vy_, "/", v_], LIN[1])
        self.esc(l2)
        self.degrau("B3-3.2", "F_y = F_T v_y/v")
        # Gatilho 4 (B3-3.3)
        self.b()
        l3 = Lc([("@IMPULSO:", GEO), Fy_, r"\,t=", FT_, r"\,(", vy_, "/", v_, r")\,t"], LIN[2])
        self.esc(l3)
        self.degrau("B3-3.3", "impulso: F_y t = F_T (v_y/v) t")
        # Gatilho 5 (B3-3.4): μ v t voa da rampa
        self.b()
        l4 = Lc([("@MOMENTO:", GEO), "(", mu_, r"\,", v_, r"\,t)\,", vy_], LIN[3])
        self.voaA(l4, [r_vt], nota="v t da rampa (massa = μ · comprimento)")
        self.degrau("B3-3.4", "momento: (μ v t) v_y")
        # Gatilho 6 (B3-3.5)
        self.b()
        P5 = [FT_, r"\,(", vy_, "/", v_, r")\,", "t", "=", mu_, r"\,", v_, r"\,", "t", r"\,", vy_]
        l5 = Lc(P5, LIN[4])
        self.esc(l5)
        self.degrau("B3-3.5", "F_T (v_y/v) t = μ v t v_y")
        # Gatilho 7 (B3-3.6): v_y e t cortam; glyph map
        self.b()
        rk = VGroup(*[risco(l5, ii(P5, k)) for k in (2, 6, 12, 14)])
        self.play(Create(rk), run_time=0.7)
        l6 = Lc([("v^2", VEL), "=", FT_, "/", mu_], LIN[5])
        self.gmA("B3-3.6 v² = F_T/μ", l5, l6, rt=1.2, copia=True)
        self.degrau("B3-3.6", "v² = F_T/μ (v_y e t cortam)")
        # Gatilho 8 (B3-3.7): moldura + mini-cartão com ✓ na linha 3
        self.b()
        l7 = Lc([v_, "=", RZ([FT_, "/", mu_]), r"\ \rightarrow\ C=1"], LIN[6])
        r7 = self.ritmo_ate(l7, extra_t=2.4)
        self.pena(l7, ritmo=min(1.3, r7))
        ck = check_vec(l7.get_right()[0] + 0.32, LIN[6] - 0.02, s=0.24, cor=TURQ, w=3.4)
        mo = moldura(l7.get_left()[0] - 0.15, l7.get_bottom()[1] - 0.13, ck.get_right()[0] + 0.15, l7.get_top()[1] + 0.12)
        self.play(Create(ck), Create(mo), run_time=0.6)
        card, nov = mini_em(-2.8, -1.5, oks=(1,), novos=(2,))
        self.play(*E(card, ritmo=0.35), run_time=0.9)
        self.play(Create(nov), run_time=0.5)
        self.ponte_log("✓ linha 3 (v = √(F_T/μ)) no mini-cartão em (−2,8; −1,5), mantendo o ✓ da linha 2")
        self.degrau("B3-3.7", "v = √(F_T/μ) → C = 1 ✓")
        # Gatilho 9 (B3-3.8)
        self.b()
        l8 = Lc([RZ([r"2{,}0/2{,}0"]), r"=1{,}0\ \mathrm{m/s}\qquad", RZ([r"8{,}0/2{,}0"]), r"=2{,}0\ \mathrm{m/s}"], LIN[7])
        if l8.get_right()[0] > XMAX:
            l8 = Lc([RZ([r"2{,}0/2{,}0"]), r"=1{,}0\ \mathrm{m/s}"], LIN[7])
            l8b = Lc([RZ([r"8{,}0/2{,}0"]), r"=2{,}0\ \mathrm{m/s}"], LIN[7], x=l8.get_right()[0] + 0.5)
            self.escs(l8, l8b)
        else:
            self.esc(l8)
        self.degrau("B3-3.8", "√(2,0/2,0) = 1,0 m/s · √(8,0/2,0) = 2,0 m/s")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("16_B3-3_raiz")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════ B3-4 · O SINAL NO POÇO DA MINA (alvo 17) ═══════════════════
    def b34(self):
        self.an("B3-4")
        YB, YT, XC = -2.6, 2.9, -4.0
        VEL_T = (YT - YB) / 0.904
        sacs = []

        def lateral(ys):
            t = self.tc()
            out = np.zeros_like(ys)
            for ts in sacs:
                yc = YB + VEL_T * (t - ts)
                if yc < YB - 1.2 or yc > YT + 1.0:
                    continue
                w = 1.0 - float(ss((yc - YT) / 0.7))
                out += 0.25 * w * np.exp(-((ys - yc) / 0.3) ** 2)
            return out
        ys_ = np.linspace(YB, YT, 220)
        corda = VMobject().set_stroke(STEEL, 2.2)

        def up_c(m):
            m.set_points_smoothly([P3(XC + a, b) for a, b in zip(lateral(ys_), ys_)])
        corda.add_updater(up_c)
        up_c(corda)
        paredes = VGroup(seg((-5.2, -3.3), (-5.2, YT), GEO, 1.8, 0.7), seg((-2.8, -3.3), (-2.8, YT), GEO, 1.8, 0.7),
                         seg((-5.8, YT), (-2.2, YT), GEO, 2.2, 0.9))
        caixa = RoundedRectangle(corner_radius=0.05, width=0.8, height=0.7).set_fill(BLOCO, 1).set_stroke(MAS, 2.2).move_to(P3(XC, -2.95))
        rm = Fm([m_, r"=20{,}0\ \mathrm{kg}"], size=22, caneta=False)
        poe_em(rm, -6.9, -3.05 - 0.07, "left")
        rc = linha([("@CORDA:", GEO), (r"2{,}00\ \mathrm{kg}", MAS)], size=22, tsize=13.5)
        poe_em(rc, -6.9, 2.2 - 0.07, "left")
        ch = chave_v(-2.4, YB, YT, GEO, None, lado=1, w=1.8)
        r80 = Fm([r"80{,}0\ \mathrm{m}"], size=22, caneta=False).move_to(P3(-1.75, 0.15))
        sv = seta((-3.55, 0.6), (-3.55, 1.4), VEL, w=2.6, ponta=0.16, larg=0.13)
        rv = seta_v_rot().move_to(P3(-3.32, 1.0))

        def crv():
            t = self.tc()
            at = [a for a in sacs if t >= a - 0.05]
            return min(0.904, max(0.0, t - at[-1])) if at else 0.0
        cr = Crono(-1.2, 2.6, crv, nd=2, pref="")
        cr.alfa(0.0)
        for m in (rm, rc, r80, rv):
            m._coluna = False
        self.add(cr)
        self.titulo(TITULOS["B3-4"], rt=0.6, extra=(Create(paredes), Create(corda), DrawBorderThenFill(caixa),
                                                     UpdateFromAlphaFunc(cr, lambda m, a: m.alfa(a))))
        self.palco("B3-4 poço, corda de 80,0 m, caixa", self.t, self.t, 0, 0)
        # Gatilhos 0–2 (B3-4.1 a B3-4.3)
        self.b()
        l1 = Lc([FT_, "=", m_, r"g=20{,}0\cdot 9{,}80=196\ \mathrm{N}"], LIN[0])
        self.pena(l1, ritmo=0.9)
        self.play(*E(ch, sv, ritmo=0.4), run_time=0.5)
        self.pena(rm, rc, r80, rv, ritmo=0.35)
        self.degrau("B3-4.1", "F_T = m g = 20,0 · 9,80 = 196 N")
        self.b()
        l2 = Lc([mu_, r"=2{,}00/80{,}0=0{,}0250\ \mathrm{kg/m}"], LIN[1])
        self.esc(l2)
        self.degrau("B3-4.2", "μ = 2,00/80,0 = 0,0250 kg/m")
        self.b()
        l3 = Lc([v_, "=", RZ([r"196/0{,}0250"]), "=", RZ(["7840"]), r"=88{,}5\ \mathrm{m/s}"], LIN[2])
        self.esc(l3)
        self.degrau("B3-4.3", "v = √(196/0,0250) = √7840 = 88,5 m/s")
        # Gatilho 3 (B3-4.p1): três sacudidas no fundo, uma a cada 2,5 s
        self.b()
        t1 = self.tc() + 0.3
        sacs += [t1, t1 + 2.5, t1 + 5.0]
        print(f"[poço] {self.lote} sacudidas em {[round(a, 2) for a in sacs]} s do lote; chegada em +0,904 s")
        self.degrau("B3-4.p1", "três sacudidas no fundo; o sinal sobe 80,0 m em 0,90 s")
        # Gatilho 4 (B3-4.4)
        self.b()
        l4 = Lc(["t", r"=80{,}0/88{,}5=0{,}904\ \mathrm{s}"], LIN[3])
        self.esc(l4)
        self.degrau("B3-4.4", "t = 80,0/88,5 = 0,904 s")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("17_B3-4_mina")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════ B3-5 · O BLOCO DE FERRO (alvo 18) ═══════════════════
    def b35(self):
        self.an("B3-5")
        XW, XPOL, YW = -7.04, -1.95, 1.8
        RAZ = 1.0 / 7.57
        T_r0 = self.t_gat("Aí você sobe um balde") or (self.tc() + 6.0)
        T_r1 = T_r0 + 4.0
        g_t = np.arange(0.0, self.alvo / FPS + 20.0, 1 / 120)

        def u_de(t):
            return float(ss((t - T_r0) / (T_r1 - T_r0)))
        vel = np.array([2.0 * math.sqrt(1 - (2 / 3) * u_de(t) * RAZ) for t in g_t])
        S = np.r_[0, np.cumsum((vel[1:] + vel[:-1]) / 2 / 120)]
        nasc = [self.tc() + 0.3 + 3.2 * k for k in range(40)]
        xs_f = np.linspace(XW, XPOL, 260)

        def y_fio(xs):
            t = self.tc()
            St = float(np.interp(t, g_t, S))
            out = np.zeros_like(xs)
            for tb in nasc:
                if tb > t + 0.5:
                    break
                xc = XW - 0.6 + St - float(np.interp(tb, g_t, S))
                if xc > XPOL + 0.4:
                    continue
                w = float(ss((XPOL - 0.15 - xc) / 0.8))
                out += 0.3 * w * 0.0625 / (0.0625 + (xs - xc) ** 2)
            return out * ss((xs - XW) / 0.05)
        fio = VMobject().set_stroke(STEEL, 2.2)
        fio.add_updater(lambda m: m.set_points_smoothly([P3(a, YW + b) for a, b in zip(xs_f, y_fio(xs_f))]))
        fio.update()
        xcs = np.arange(-6.7, -2.29, 0.4)
        contas = VGroup(*[Circle(radius=0.06).set_fill(CONTA, 1).set_stroke(WH, 1.2) for _ in xcs])
        contas.add_updater(lambda m: [c.move_to(P3(a, YW + b)) for c, a, b in zip(m, xcs, y_fio(xcs))])
        contas.update()
        parede = Rectangle(width=0.16, height=1.6).set_fill(STEEL, 1).set_stroke(STEEL, 1).move_to(P3(-7.12, 1.8))
        polia = Circle(radius=0.25).set_stroke(GEO, 2.0).move_to(P3(XPOL, 1.55))
        eixo_p = Dot(P3(XPOL, 1.55), radius=0.04, color=GEO)
        fio_v = seg((-1.7, 1.55), (-1.7, -0.6), STEEL, 2.2)
        bloco = Rectangle(width=0.9, height=1.2).set_fill(BLOCO, 1).set_stroke(MAS, 2.2).move_to(P3(-1.7, -1.2))
        bloco.set_z_index(5)
        r_rho = Fm([rho_], size=26, caneta=False).move_to(P3(-1.7, -1.2)).set_z_index(6)
        dyb = ValueTracker(-0.9)
        agua = Rectangle(width=2.5, height=1.6).set_fill(FC, 0.18).set_stroke(width=0)
        balde = VMobject().set_points_as_corners([P3(-2.8, -1.0), P3(-2.8, -2.6), P3(-0.3, -2.6), P3(-0.3, -1.0)]).set_stroke(GEO, 1.8)
        nivel = seg((-2.8, -1.0), (-0.3, -1.0), FC, 1.6)
        r_ra = Fm([rhoa_], size=22, caneta=False)
        bal = VGroup(agua, balde, nivel)
        agua.move_to(P3(-1.55, -1.8))

        def up_b(m):
            m.move_to(P3(-1.55, -1.8 + dyb.get_value()))
            r_ra.move_to(P3(-3.35, -2.0 + dyb.get_value()))
        bal.add_updater(up_b)
        up_b(bal)
        for m in (r_rho, r_ra):
            m._coluna = False
        cache = {}

        def most_m(p):
            s = f"{p:.1f}".replace(".", "{,}")
            if s not in cache:
                cache[s] = Fm([v_, (r":\ " + s + r"\ \%", VEL)], size=26, caneta=False).move_to(P3(-4.6, 2.5))
            return cache[s]
        most = most_m(100.0).copy()
        most._coluna = False
        most.add_updater(lambda m: m.become(most_m(100 * math.sqrt(1 - (2 / 3) * u_de(self.tc()) * RAZ))))
        self.titulo(TITULOS["B3-5"], rt=0.6, extra=(DrawBorderThenFill(parede), Create(fio), Create(polia), Create(fio_v),
                                                     DrawBorderThenFill(bloco), Create(balde), FadeIn(agua), Create(nivel)))
        self.add(contas, eixo_p, bal)
        self.play(*E(contas, ritmo=0.3), run_time=0.5)
        self.pena(r_rho, r_ra, ritmo=0.4)
        self.add(most)
        self.palco("B3-5 fio com pulsos (2,0 u/s), polia, bloco, balde", self.t, self.t, 0, 0)
        # Gatilho 0 (B3-5.p1): o balde sobe e cobre 2/3 do bloco
        self.b()
        self.ate_t(T_r0)
        print(f"[balde] {self.lote} sobe de {T_r0:.2f} a {T_r1:.2f} s do lote; pulsos a cada 3,2 s (2,0 → 1,91 u/s)")
        self.play(dyb.animate(rate_func=smooth).set_value(0.0), run_time=T_r1 - T_r0)
        most.clear_updaters()
        fim = linha([v_, (r":\ 100\ \%\ \rightarrow\ 95{,}5\ \%", VEL)], size=26)
        fim.move_to(P3(-4.6, 2.5))
        fim._coluna = False
        ja_escrita(fim)
        self.play(TransformMatchingShapes(most, fim), run_time=0.6)
        self.remove(most)
        self.add(fim)
        c23 = chave_v(-1.05, -1.8, -1.0, GEO, None, lado=1, w=1.6)
        r23 = Fm([r"2/3"], size=19, caneta=False).move_to(P3(-0.66, -1.4))
        sP = seta((-1.7, -1.8), (-1.7, -3.2), FC, w=3.0, ponta=0.2, larg=0.16)
        sT = seta((-1.58, -0.6), (-1.58, -0.6 + 1.4 * 0.912), FC, w=3.0, ponta=0.2, larg=0.16)
        sE = seta((-2.0, -1.62), (-2.0, -1.62 + 1.4 * 0.088), FC, w=2.6, ponta=0.11, larg=0.12)
        for s_ in (sP, sT, sE):
            s_.set_z_index(8)
        rP = Fm([P_], size=22, caneta=False).move_to(P3(-1.42, -3.0))
        rT = Fm([FTl_], size=22, caneta=False).move_to(P3(-1.18, 0.2))
        rE = Fm([E_], size=22, caneta=False).move_to(P3(-2.32, -1.5))
        for m in (r23, rP, rT, rE):
            m._coluna = False
            m.set_z_index(9)
        self.play(*E(c23, ritmo=0.4), Create(sP), Create(sT), Create(sE), run_time=0.7)
        self.pena(r23, rP, rT, rE, ritmo=0.35)
        self.degrau("B3-5.p1", "balde sobe: 2/3 do bloco na água; v cai para 95,5 %; P = F_T′ + E (E = 8,8 % de P)")
        # Gatilho 1 (B3-5.1)
        self.b()
        l1 = Lc([vl_, "/", v_, "=", RZ([FTl_, "/", FT_]), r"=0{,}955"], 2.5)
        self.esc(l1)
        self.degrau("B3-5.1", "v′/v = √(F_T′/F_T) = 0,955")
        # Gatilho 2 (B3-5.2): duas sublinhas
        self.b()
        L2a = [FT_, "=", rho_, r"\,", "V", r"\,", "g"]
        L2b = [FTl_, "=", rho_, r"\,", "V", r"\,", "g", "-", rhoa_, r"\,(2/3)\,", "V", r"\,", "g"]
        l2a = Lc(L2a, 1.8)
        l2b = Lc(L2b, 1.2)
        self.escs(l2a, l2b)
        self.degrau("B3-5.2", "F_T = ρ V g · F_T′ = ρ V g − ρ_água (2/3) V g")
        # Gatilho 3 (B3-5.3): V e g riscados; razão
        self.b()
        rk = VGroup(*[risco(l2a, ii(L2a, k)) for k in (4, 6)], *[risco(l2b, ii(L2b, k)) for k in (4, 6, 10, 12)])
        self.play(Create(rk), run_time=0.7)
        l3 = Lc([FTl_, "/", FT_, r"=1-(2/3)\,", rhoa_, "/", rho_, r"=0{,}955^2=0{,}912"], 0.45)
        self.esc(l3)
        self.degrau("B3-5.3", "F_T′/F_T = 1 − (2/3) ρ_água/ρ = 0,955² = 0,912 (V e g riscados)")
        # Gatilho 4 (B3-5.4)
        self.b()
        l4 = Lc([r"(2/3)\,", rhoa_, "/", rho_, r"=0{,}088\ \rightarrow\ ", rho_, r"=7{,}6\,", rhoa_], -0.3)
        self.esc(l4)
        self.degrau("B3-5.4", "(2/3) ρ_água/ρ = 0,088 → ρ = 7,6 ρ_água")
        # Gatilho 5 (B3-5.5): moldura
        self.b()
        l5 = Lc([rho_, r"\approx 7{,}6\ \mathrm{g/cm^3}", ("@: FERRO", WH)], -1.05)
        r5 = self.ritmo_ate(l5, extra_t=0.8)
        self.pena(l5, ritmo=min(1.3, r5))
        mo = moldura(l5.get_left()[0] - 0.15, l5.get_bottom()[1] - 0.13, l5.get_right()[0] + 0.15, l5.get_top()[1] + 0.12)
        self.play(Create(mo), run_time=0.6)
        self.degrau("B3-5.5", "ρ ≈ 7,6 g/cm³: ferro (moldura)")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("18_B3-5_bloco")
        self.fecha_ancora(antes=0.45)
