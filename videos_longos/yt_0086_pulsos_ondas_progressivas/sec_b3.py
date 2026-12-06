"""yt_0086 · PB3 (preview v2, alvos v3) = B3-1 a velocidade é do meio · B3-2 o palpite das unidades · B3-3 o empurrão da mão ·
B3-4 o sinal no poço da mina · B3-5 o bloco de ferro (alvos 13–18)."""
from p86 import *  # noqa: F401,F403


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


class PB3(C86P):
    ANTES = TITULOS["B2-2"]

    def corpo(self):
        self.b31()
        self.b32()
        self.b33()
        self.b34()
        self.b35()

    # ═══════════════════ B3-1 · A VELOCIDADE É DO MEIO (alvo 13 v3) ═══════════════════
    def b31(self):
        self.an("B3-1")
        rel = Relogio(self).liga(de=0.0)
        self.rel = rel
        YS = (2.0, 0.0, -2.0)
        VS = (1.0, 2.0, 0.5)
        fos, cds, t0s = [], [], [[], [], []]
        for i, (y0, v) in enumerate(zip(YS, VS)):
            fo = Fonte(self, v=v, rel=rel)
            cd = CordaV(self, fo, xm=-7.0, yf=y0, Lm=2.2, r=0.10 if i == 2 else 0.07, fade=0.15,
                        rot=(-6.9, y0 - 0.95 - 0.06) if i == 2 else None, nome=f"B3-1 corda {i + 1}")
            fos.append(fo)
            cds.append(cd)
        self.fos, self.cds = fos, cds

        def crono_val(i):
            def f():
                c = rel()
                at = [a for a in t0s[i] if c >= a - 0.3]
                return min(2.0 / VS[i], max(0.0, c - at[-1])) if at else 0.0
            return f
        crs = [Crono(2.4, y0 + 0.1, crono_val(i), pref="") for i, y0 in enumerate(YS)]
        labs = [Fm([FT_, r"=2{,}0\ \mathrm{N}\quad", mu_, r"=2{,}0\ \mathrm{kg/m}"], size=20, caneta=False),
                Fm([FT_, r"=8{,}0\ \mathrm{N}\quad", mu_, r"=2{,}0\ \mathrm{kg/m}"], size=20, caneta=False),
                Fm([FT_, r"=2{,}0\ \mathrm{N}\quad", mu_, r"=8{,}0\ \mathrm{kg/m}"], size=20, caneta=False)]
        for lb, y0 in zip(labs, YS):
            poe_em(lb, -0.1, y0 + 0.45, "left")
            lb._coluna = False
        chegs = VGroup(*[tracejado((-1.0, y0 - 0.3), (-1.0, y0 + 0.6), GEO, 1.5, 0.8, dash=0.09) for y0 in YS])
        r2m = tx("2,0 m", -1.0, 2.95, size=15, cor=GEO, bold=False, minimo=17.0)
        r2m._coluna = False
        for c in crs:
            c.alfa(0.0)
        self.add(*cds, *crs)
        nas = [a for cd in cds for a in nasce_corda(self, cd)]

        def c_de(T):
            return rel() + (T - self.tc())

        # Gatilho 0 (B3-1.1) com o título; as cordas nascem junto
        self.b()
        l1 = Lc([("@FORMA E TAMANHO NÃO MUDAM", WH), v_], 2.5, x=3.6)
        l1b = None
        if l1.get_right()[0] > XMAX:
            l1 = Lc([("@FORMA E TAMANHO", WH)], 2.5, x=3.6)
            l1b = Lc([("@NÃO MUDAM", WH), v_], 2.5 - 0.42, x=3.6)
        self.titulo_e(TITULOS["B3-1"], l1, ritmo=0.9, extra=tuple(nas) + tuple(UpdateFromAlphaFunc(c, lambda m, a: m.alfa(a)) for c in crs))
        if l1b is not None:
            self.pena(l1b, ritmo=0.9)
        self.play(Create(chegs), run_time=0.5)
        self.pena(*labs, r2m, cds[2].rot, ritmo=0.3)
        self.palco("B3-1 três cordas + chegada em 2,0 m + cronômetros", self.t, self.t, 0, 0)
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
        l2 = Lc([r"4\times", FT_, r"\rightarrow 2\times", v_], 1.75, x=3.6)
        self.esc(l2)
        self.degrau("B3-1.2", "4 × F_T → 2 × v")
        # Gatilho 4 (B3-1.p3): corda 3 (μ = 8,0 kg/m)
        self.b()
        h3 = h_lor(A_P, B_P, 0.5, s1=4.0, s2=6.0)
        t03 = c_de(self.t) + 2.5
        fos[2].add(t03, h3, T0=t03)
        t0s[2].append(t03)
        self.degrau("B3-1.p3", f"corda 3 (μ = 8,0 kg/m, v = 0,50 m/s): t0 = {t03:.2f}, chegada em 4,0 s")
        # Gatilho 5 (B3-1.3)
        self.b()
        l3 = Lc([r"4\times", mu_, r"\rightarrow", v_, "/2"], 1.0, x=3.6)
        self.esc(l3, rmax=1.4)
        self.degrau("B3-1.3", "4 × μ → v/2")
        # a tela continua viva: pulsos de referência nas três cordas até a corrida final
        T_end = round((self.alvo / FPS - 3.5) * FPS) / FPS                    # instante da parada (t = 1,0 s da corrida)
        T_race = T_end - 1.0                                                  # os três picos passam pela mão juntos
        n_rep = 0
        tc_now = self.tc()
        for i, (fo, per) in enumerate(zip(fos, (6.0, 3.0, 9.0))):
            tt = c_de(tc_now) + (4.0 if i == 0 else 2.0 if i == 1 else 8.0)
            lim = c_de(T_race) - (7.2 if i == 0 else 5.6 if i == 1 else 12.5)
            while tt <= lim:
                if tt >= fo.ultimo_t0() + (6.0 if i != 2 else 9.0) - 1e-9:
                    fo.add(tt, h3 if i == 2 else fo.href, T0=tt)
                    t0s[i].append(tt)
                    n_rep += 1
                tt += per
        print(f"[repete] {self.lote} B3-1 {n_rep} pulsos de referência extras até a corrida (T_race = {T_race:.2f} s do lote)")
        # a corrida: as três mãos largam juntas; parada em t = 1,0 s (picos em 1,0 / 2,0 / 0,5 m)
        self.ate_t(T_race - 5.0)
        cr_race = c_de(T_race)
        crt = Crono(-2.2, 3.05, lambda: max(0.0, rel() - cr_race), pref="t=")
        crt.alfa(0.0)
        self.add(crt)
        self.play(*[UpdateFromAlphaFunc(c, lambda m, a: m.alfa(1 - a)) for c in crs], UpdateFromAlphaFunc(crt, lambda m, a: m.alfa(a)), run_time=0.5)
        self.remove(*crs)
        for fo, v in zip(fos, VS):
            fo.add(cr_race, h_lor(A_P, B_P, v, s1=4.0, s2=6.0), T0=cr_race)
        vlabs = [Fm([v_, ("=" + s_ + r"\ \mathrm{m/s}", WH)], size=24, caneta=False) for s_ in ("1{,}0", "2{,}0", "0{,}50")]
        for lb, y0 in zip(vlabs, YS):
            poe_em(lb, -0.1, y0 - 0.16, "left")
            lb._coluna = False
        self.pena(*vlabs, ritmo=0.5)
        self.ate_t(T_end)
        self.congela(fos[0], c_de(T_end))
        print(f"[marca-t] 13 picos na corrida: {[round(1.0 * v, 2) for v in VS]} m (t = 1,0 s)")
        setas = []
        for cd, v, y0 in zip(cds, VS, YS):
            xpk = float(cd.X(1.0 * v))
            setas.append(seta((xpk - 0.25 * v, y0 + 0.85), (xpk + 0.25 * v, y0 + 0.85), VEL, w=2.4, ponta=min(0.16, 0.5 * v), larg=0.12))
        self.play(*[Create(s_) for s_ in setas], run_time=0.5)
        self.ate_t(T_end + 1.6)
        self.marca("13_B3-1_tres_cordas")
        self.solta(fos[0])
        # emenda: a corda 1 fica no lugar (já em y = 2,0, x = −7,0); o resto sai
        self.ate_t(self.alvo / FPS - 0.45)
        cd1 = cds[0]
        sai_ = [m for m in self.snap() if m is not cd1]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.45)
        self.remove(*sai_)
        self.persiste(cd1)
        self.cd, self.fonte = cd1, fos[0]

    # ═══════════════════ B3-2 · O PALPITE DAS UNIDADES (alvo 14 v3) ═══════════════════
    def b32(self):
        self.an("B3-2")
        cd, fo, rel = self.cd, self.fonte, self.rel
        self.agenda(fo, self.tc() + 6.0, 1.0, cedo=False)
        # Gatilho 0 (B3-2.1) com o título
        self.b()
        l1 = Lc(["[", FT_, r"]=\mathrm{kg\cdot m/s^2}", r"\qquad[", mu_, r"]=\mathrm{kg/m}"], 2.5)
        self.titulo_e(TITULOS["B3-2"], l1)
        rm = rot_mesa(-6.9, 1.05 - 0.06)
        self.pena(rm, ritmo=0.4)
        self.degrau("B3-2.1", "[F_T] = kg·m/s² · [μ] = kg/m")
        # Gatilho 1 (B3-2.2): glyph map + kg cortando; depois a raiz (m²/s² → m/s) no mesmo gatilho
        self.b()
        P2 = ["[", FT_, "/", mu_, "]=(", r"\mathrm{kg}", r"\cdot\mathrm{m/s^2})/(", r"\mathrm{kg}", r"/\mathrm{m})=\mathrm{m^2/s^2}"]
        l2 = Lc(P2, 1.75)
        self.gmA("B3-2.2 divisão", l1, l2, rt=1.3, copia=True)
        rk = VGroup(risco(l2, ii(P2, 5)), risco(l2, ii(P2, 7)))
        self.play(Create(rk), run_time=0.6)
        tr = self.t_gat("A raiz disso")
        if tr is not None and tr > self.t + 0.2:
            self.ate_t(tr)
        P3_ = ["[", RZ([FT_, "/", mu_]), r"]=", RZ([r"\mathrm{m^2/s^2}"]), r"=\mathrm{m/s}"]
        l3 = Lc(P3_, 1.0)
        r3 = self.ritmo_ate(l3, extra_t=0.5)
        self.pena(l3, ritmo=min(1.5, r3))
        self.degrau("B3-2.2", "[F_T/μ] = (kg·m/s²)/(kg/m) = m²/s² (kg corta) → [√(F_T/μ)] = √(m²/s²) = m/s")
        # Gatilho 2 (B3-2.3)
        self.b()
        l4 = Lc([v_, r"=C\,", RZ([FT_, "/", mu_])], 0.25)
        self.esc(l4)
        self.degrau("B3-2.3", "v = C √(F_T/μ)")
        # Gatilho 3 (B3-2.4)
        self.b()
        l5 = Lc([r"3\times\,", "t", r"\ \rightarrow\ ", v_, r"/3\ \rightarrow\ ", FT_, "/9"], -0.5)
        self.esc(l5)
        self.degrau("B3-2.4", "3 × t → v/3 → F_T/9")
        self.marca_t(fo, 1.0, "14_B3-2_unidades")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════ B3-3 · O EMPURRÃO DA MÃO (alvos 15, 16 v3) ═══════════════════
    def b33(self):
        self.an("B3-3")
        X3, Y3 = -6.0, 1.0
        Y9 = [2.5, 1.85, 1.2, 0.55, -0.1, -0.75, -1.4, -2.05, -2.7]
        rel = Relogio(self).liga(de=0.0)
        fo = FonteRampa(self, rel, v=0.5, vy=0.15, T0=1e9, tg=2.4, hold=1.0)
        cd = CordaV(self, fo, xm=X3, yf=Y3, Lm=2.0, rot=None, nome="B3-3 rampa viva")
        cd.alx = (lambda f_: (lambda: f_.alfa()))(fo)
        rm = rot_mesa(X3, 3.0 - 0.06)
        self.add(cd)
        self.titulo(TITULOS["B3-3"], rt=0.6, extra=tuple(nasce_corda(self, cd)))
        UV = 3.0

        def tl():
            return fo.tl()

        def xP():
            return X3 + UV * fo.v * tl()

        def yh():
            return Y3 + UV * fo.vy * tl()
        # Gatilho 0 (B3-3.p1): a mão sobe com v_y constante; a rampa cresce do zero até v t = 1,2 m, segura e recomeça
        self.b()
        fo.T0 = rel()
        print(f"[rampa] {self.lote} T0={fo.T0:.3f} (relógio físico); laço de 2,4 s de crescimento + 1,0 s de pausa")
        self.pena(rm, ritmo=0.4)
        setas = VGroup()
        for xc_ in cd.xc[:-1]:
            def f(xc_=xc_):
                if xc_ >= fo.v * tl() - 0.05 or fo.alfa() < 0.2:
                    return None
                p = cd.pt(xc_)
                return ((p[0], p[1] + 0.1), (p[0], p[1] + 0.45))
            setas.add(SetaViva(f, VY, w=2.0, ponta=0.12, larg=0.10))
        rP = Fm([("P", WH)], size=24, caneta=False)
        rP._coluna = False
        rP.add_updater(lambda m: m.move_to(P3(xP() + 0.12, Y3 - 0.32)).set_opacity(fo.alfa() if tl() > 0.05 else 0.0))
        rP.update()
        sv = SetaViva(lambda: None if tl() < 0.1 or fo.alfa() < 0.3 else ((xP() + 0.25, Y3 + 0.32), (xP() + 0.95, Y3 + 0.32)), VEL, w=2.6, ponta=0.16, larg=0.13)
        rv = seta_v_rot()
        rv.add_updater(lambda m: m.move_to(P3(xP() + 1.2, Y3 + 0.32)).set_opacity(1.0 if (tl() >= 0.1 and fo.alfa() >= 0.3) else 0.0))
        self.add(setas, rP, sv, rv)
        self.degrau("B3-3.p1", "mão com v_y constante: rampa reta cresce até o bico P (1,2 m), segura e recomeça em laço")
        # Gatilho 1 (B3-3.p2): congela 1,2 s com a rampa completa; os dois triângulos acendem com a mesma orientação
        self.b()
        per = fo.tg + fo.hold
        dt_ate = (fo.tg - fo.fase()) % per
        self.ate_t(round((self.tc() + dt_ate) * FPS) / FPS)
        self.congela(fo, rel())
        ac = ValueTracker(0.0)
        tri_r = Polygon(P3(X3, Y3), P3(X3, Y3 + 0.1), P3(X3 + 0.1, Y3)).set_fill(X, 0.22).set_stroke(X, 1.6)

        def up_tri(m):
            m.set_points_as_corners([P3(X3, yh()), P3(X3, Y3), P3(max(X3 + 0.02, xP()), Y3), P3(X3, yh())])
            al = fo.alfa() * ac.get_value()
            m.set_fill(X, 0.22 * al).set_stroke(X, 1.6, al)
        tri_r.add_updater(up_tri)
        up_tri(tri_r)
        pt_a = SetaF((-6.75, Y3), (-6.75, Y3 + 1.08), VY, w=1.6, ponta=0.13, larg=0.10)
        pt_b = SetaF((-6.75, Y3 + 1.08), (-6.75, Y3), VY, w=1.6, ponta=0.13, larg=0.10)
        r_vyt = Fm([vy_, r"\,t"], size=22, caneta=False)
        r_vt = Fm([v_, r"\,t"], size=22, caneta=False)
        ch_vt = chave_h(X3, X3 + 1.2, Y3 - 0.4, GEO, w=1.8)
        cota = VMobject()

        def up_cota(m):
            a_ = fo.alfa() * ac.get_value()
            h_ = max(0.04, yh() - Y3)
            pt_a.poe((-6.75, Y3 + h_ / 2), (-6.75, Y3 + h_))
            pt_b.poe((-6.75, Y3 + h_ / 2), (-6.75, Y3))
            pt_a.set_opacity(a_ if h_ > 0.1 else 0.0)
            pt_b.set_opacity(a_ if h_ > 0.1 else 0.0)
            r_vyt.move_to(P3(-6.9 - r_vyt.width / 2, Y3 + h_ / 2))
            ch_vt.become(chave_h(X3, max(X3 + 0.05, xP()), Y3 - 0.4, GEO, w=1.8))
            ch_vt.set_stroke(GEO, 1.8, a_ if xP() - X3 > 0.2 else 0.0)
            r_vt.move_to(P3((X3 + xP()) / 2, Y3 - 0.82))
            if getattr(r_vyt, "_vis", False):
                r_vyt.set_opacity(a_ if h_ > 0.1 else 0.0)
                r_vt.set_opacity(a_ if xP() - X3 > 0.45 else 0.0)
        cota.add_updater(up_cota)
        up_cota(cota)
        for m in (r_vyt, r_vt):
            m._coluna = False
        FX0, FX1, FY0 = -3.0, -6.0, -2.75
        FY1 = FY0 + 0.30 * (FX0 - FX1)
        tri_f = Polygon(P3(FX0, FY0), P3(FX1, FY0), P3(FX1, FY1)).set_fill(FC, 0.12).set_stroke(FC, 1.2, 0.7)
        s_FT = seta((FX0, FY0), (FX1, FY0), FC, w=3.0, ponta=0.2, larg=0.16)
        s_Fy = seta((FX1, FY0), (FX1, FY1), FC, w=3.0, ponta=0.18, larg=0.15)
        r_FT = Fm([FT_], size=24, caneta=False).move_to(P3((FX0 + FX1) / 2, FY0 - 0.42))
        r_Fy = Fm([Fy_], size=24, caneta=False)
        poe_em(r_Fy, FX1 - 0.3, (FY0 + FY1) / 2, "right")
        t_tri = txt("FORÇAS DA MÃO NA CORDA", 12.6, GEO, op=0.95, bold=False, up=False)
        poe_em(t_tri, -6.0, -1.5, "left")
        nota = linha([("@INCLINAÇÃO PEQUENA: TENSÃO", GEO), (r"\approx", GEO), FT_], size=22, tsize=13.0)
        poe_em(nota, -6.0, -0.6, "left")
        for m in (r_FT, r_Fy, t_tri, nota):
            m._coluna = False
        self.add(tri_r, cota, pt_a, pt_b, ch_vt)
        cns = [caneta(pend_txt(m), ritmo=0.25) for m in (r_vyt, r_vt, r_FT, r_Fy, t_tri)]
        for m in (r_vyt, r_vt):
            m._vis = True
        rt_ = max(1.3, max(c_.tot for c_ in cns))
        self.play(DrawBorderThenFill(tri_f), Create(s_FT), Create(s_Fy), ac.animate(rate_func=linear).set_value(1.0), *cns, run_time=rt_)
        for m in (r_vyt, r_vt, r_FT, r_Fy, t_tri):
            self._reg_pena(m)
        self.solta(fo)
        self.pena(nota, ritmo=0.45)
        self.degrau("B3-3.p2", "congela com a rampa completa: triângulos (v_y t, v t) e (F_y, F_T) com a mesma orientação; o laço continua")
        # Gatilho 2 (B3-3.1): termos voam dos triângulos; t cortados na própria linha
        self.b()
        P1a = [Fy_, "/", FT_, "=", vy_, r"\,", "t", "/", v_, r"\,", "t"]
        P1b = P1a + ["=", vy_, "/", v_]
        l1 = Lc(P1a, Y9[0])
        self.voaA(l1, [r_Fy, r_FT, r_vyt, r_vt], nota="F_y, F_T, v_y t, v t dos triângulos", ritmo=min(1.6, self.ritmo_ate(l1, extra_t=2.8)))
        self.ate_t(self.tb() - 2.3)          # final: o glyph map + riscos gastam ~2,2 s (voz real)
        l1b = Lc(P1b, Y9[0])
        l1b = self.gmA("B3-3.1 corta os t", l1, l1b, rt=1.1)
        rk1 = VGroup(*[risco(l1b, ii(P1b, k)) for k in (6, 10)])
        self.play(Create(rk1), run_time=0.5)
        self.marca("15_B3-3_triangulos")
        self.degrau("B3-3.1", "F_y/F_T = v_y t/v t = v_y/v (t cortados ali mesmo, glyph map)")
        # Gatilho 3 (B3-3.2)
        self.b()
        l2 = Lc([Fy_, "=", FT_, r"\,", vy_, "/", v_], Y9[1])
        self.esc(l2)
        self.degrau("B3-3.2", "F_y = F_T v_y/v")
        # Gatilho 4 (B3-3.3)
        self.b()
        l3 = Lc([("@IMPULSO:", GEO), Fy_, r"\,t=", FT_, r"\,(", vy_, "/", v_, r")\,t"], Y9[2])
        self.esc(l3)
        self.degrau("B3-3.3", "impulso: F_y t = F_T (v_y/v) t")
        # Gatilho 5 (B3-3.4): μ v t voa da rampa
        self.b()
        l4 = Lc([("@MOMENTO:", GEO), "(", mu_, r"\,", v_, r"\,t)\,", vy_], Y9[3])
        self.voaA(l4, [r_vt], nota="v t da rampa (massa = μ · comprimento)")
        self.degrau("B3-3.4", "momento: (μ v t) v_y")
        # Gatilho 6 (B3-3.5)
        self.b()
        P5 = [FT_, r"\,(", vy_, "/", v_, r")\,", "t", "=", mu_, r"\,", v_, r"\,", "t", r"\,", vy_]
        l5 = Lc(P5, Y9[4])
        self.esc(l5)
        self.degrau("B3-3.5", "F_T (v_y/v) t = μ v t v_y")
        # Gatilho 7 (B3-3.6): v_y e t cortam → F_T/v = μ v → v² = F_T/μ (tudo no mesmo gatilho)
        self.b()
        rk = VGroup(*[risco(l5, ii(P5, k)) for k in (2, 6, 12, 14)])
        self.play(Create(rk), run_time=0.7)
        l6 = Lc([FT_, "/", v_, "=", mu_, r"\,", v_], Y9[5])
        self.gmA("B3-3.6a corta v_y e t", l5, l6, rt=1.1, copia=True)
        self.degrau("B3-3.6a", "F_T/v = μ v (v_y e t cortam)")
        l7 = Lc([("v^2", VEL), "=", FT_, "/", mu_], Y9[6])
        self.gmA("B3-3.6b v² = F_T/μ", l6, l7, rt=1.1, copia=True)
        self.degrau("B3-3.6", "v² = F_T/μ")
        # Gatilho 8 (B3-3.7): moldura + mini-cartão com ✓ na linha 3
        self.b()
        l8 = Lc([v_, "=", RZ([FT_, "/", mu_]), r"\ \rightarrow\ C=1"], Y9[7])
        r8 = self.ritmo_ate(l8, extra_t=2.4)
        self.pena(l8, ritmo=min(1.3, r8))
        ck = check_vec(l8.get_right()[0] + 0.32, Y9[7] - 0.02, s=0.24, cor=TURQ, w=3.4)
        mo = moldura(l8.get_left()[0] - 0.15, l8.get_bottom()[1] - 0.13, ck.get_right()[0] + 0.15, l8.get_top()[1] + 0.12)
        self.play(Create(ck), Create(mo), run_time=0.6)
        card, nov = mini_em(-2.7, -1.2, oks=(1,), novos=(2,), esc=0.82)
        self.play(*E(card, ritmo=0.35), run_time=0.9)
        self.play(Create(nov), run_time=0.5)
        self.ponte_log("✓ linha 3 (v = √(F_T/μ)) no mini-cartão em (−2,7; −1,2), mantendo o ✓ da linha 2")
        self.degrau("B3-3.7", "v = √(F_T/μ) → C = 1 ✓")
        # Gatilho 9 (B3-3.8)
        self.b()
        l9 = Lc([RZ([r"2{,}0/2{,}0"]), r"=1{,}0\ \mathrm{m/s}\qquad", RZ([r"8{,}0/2{,}0"]), r"=2{,}0\ \mathrm{m/s}"], Y9[8])
        if l9.get_right()[0] > XMAX:
            l9 = Lc([RZ([r"2{,}0/2{,}0"]), r"=1{,}0\ \mathrm{m/s}"], Y9[8])
            l9b = Lc([RZ([r"8{,}0/2{,}0"]), r"=2{,}0\ \mathrm{m/s}"], Y9[8], x=l9.get_right()[0] + 0.5)
            self.escs(l9, l9b)
        else:
            self.esc(l9)
        self.degrau("B3-3.8", "√(2,0/2,0) = 1,0 m/s · √(8,0/2,0) = 2,0 m/s")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("16_B3-3_raiz")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════ B3-4 · O SINAL NO POÇO DA MINA (alvo 17 v3) ═══════════════════
    def b34(self):
        self.an("B3-4")
        YB, YT, XC = -2.3, 3.0, -4.0
        TS_UP, HOLD = 3.0, 0.8                     # cada subida leva 3,0 s de vídeo (câmera lenta); o cronômetro mostra o tempo físico
        per = TS_UP + HOLD
        T_start = [None]

        def ph():
            if T_start[0] is None:
                return -1.0
            return (self.tc() - T_start[0]) % per

        def lateral(ys):
            f = ph()
            if f < 0 or f >= TS_UP:
                return np.zeros_like(ys)
            yc = YB + (YT - YB) * f / TS_UP
            w = 1.0 - float(ss((yc - YT) / 0.7))
            return 0.25 * w * np.exp(-((ys - yc) / 0.3) ** 2)
        ys_ = np.linspace(YB, YT, 220)
        corda = VMobject().set_stroke(STEEL, 2.2)
        corda.add_updater(lambda m: m.set_points_smoothly([P3(XC + a, b) for a, b in zip(lateral(ys_), ys_)]))
        corda.update()
        paredes = VGroup(seg((-6.0, -3.0), (-6.0, YT), GEO, 1.8, 0.7), seg((-2.0, -3.0), (-2.0, YT), GEO, 1.8, 0.7),
                         seg((-6.5, YT), (-1.5, YT), GEO, 2.2, 0.9))
        caixa = RoundedRectangle(corner_radius=0.05, width=0.8, height=0.7).set_fill(BLOCO, 1).set_stroke(MAS, 2.2).move_to(P3(XC, -2.65))
        rm = Fm([m_, r"=20{,}0\ \mathrm{kg}"], size=22, caneta=False)
        poe_em(rm, -4.6, -2.65 - 0.07, "right")
        rc0 = txt("CORDA:", 13.5, GEO, up=False)
        poe_em(rc0, -7.6, 2.45, "left")
        rc = Fm([("m_c", MAS), (r"=2{,}00\ \mathrm{kg}", WH)], size=22, caneta=False)
        poe_em(rc, -7.6, 2.12, "left")
        rc0._coluna = False
        rc._coluna = False
        XCOTA = -1.4          # cota (traço com setas nas pontas e traços de chamada), afastada da parede para não parecer outra parede
        ch = VGroup(SetaF((XCOTA, (YB + YT) / 2), (XCOTA, YT), GEO, w=1.8, ponta=0.16, larg=0.12),
                    SetaF((XCOTA, (YB + YT) / 2), (XCOTA, YB), GEO, w=1.8, ponta=0.16, larg=0.12),
                    seg((-1.5, YT), (XCOTA + 0.15, YT), GEO, 1.6), seg((-2.0, YB), (XCOTA + 0.15, YB), GEO, 1.0, 0.5))
        rL = Fm([r"L=80{,}0\ \mathrm{m}"], size=22, caneta=False).move_to(P3(-0.55, 0.35))
        sv = seta((-3.55, 0.6), (-3.55, 1.4), VEL, w=2.6, ponta=0.16, larg=0.13)
        rv = seta_v_rot().move_to(P3(-3.32, 1.0))

        def crv():
            f = ph()
            return 0.0 if f < 0 else 0.904 * min(1.0, f / TS_UP)
        cr = Crono(-2.75, 0.0, crv, nd=2, pref="")
        cr.alfa(0.0)
        for m in (rm, rL, rv):
            m._coluna = False
        self.add(cr)
        self.titulo(TITULOS["B3-4"], rt=0.6, extra=(Create(paredes), Create(corda), DrawBorderThenFill(caixa),
                                                     UpdateFromAlphaFunc(cr, lambda m, a: m.alfa(a))))
        self.palco("B3-4 poço, corda de 80,0 m, caixa", self.t, self.t, 0, 0)
        # Gatilho 0 (B3-4.1)
        self.b()
        l1 = Lc([FT_, "=", m_, r"g=20{,}0\cdot 9{,}80=196\ \mathrm{N}"], LIN[0])
        self.pena(l1, ritmo=0.9)
        self.play(*E(ch, sv, ritmo=0.4), run_time=0.5)
        self.pena(rm, rc0, rc, rL, rv, ritmo=0.35)
        T_arr = round((self.alvo / FPS - 1.2) * FPS) / FPS          # a chegada ao topo (cronômetro em 0,90 s) cai perto do fim da âncora
        T_start[0] = T_arr - TS_UP - per * math.floor((T_arr - TS_UP - (self.tc() + 0.2)) / per)       # o pulso sobe em laço desde o 1º gatilho
        print(f"[poço] {self.lote} pulso em laço desde {T_start[0]:.2f} s do lote: sobe 80,0 m em 3,0 s de vídeo (0,904 s físicos), segura 0,8 s")
        self.degrau("B3-4.1", "F_T = m g = 20,0 · 9,80 = 196 N")
        # Gatilho 1 (B3-4.2)
        self.b()
        l2 = Lc([mu_, "=", ("m_c", MAS), r"/L=2{,}00/80{,}0=0{,}0250\ \mathrm{kg/m}"], LIN[1])
        self.esc(l2)
        self.degrau("B3-4.2", "μ = m_c/L = 2,00/80,0 = 0,0250 kg/m")
        # Gatilho 2 (B3-4.3)
        self.b()
        l3 = Lc([v_, "=", RZ([r"196/0{,}0250"]), "=", RZ(["7840"]), r"=88{,}5\ \mathrm{m/s}"], LIN[2])
        self.esc(l3)
        self.degrau("B3-4.3", "v = √(196/0,0250) = √7840 = 88,5 m/s")
        # Gatilho 3 (B3-4.p1): quem está no fundo sacode a corda; o pulso sobe em laço até o fim da cena
        self.b()
        self.degrau("B3-4.p1", "quem está no fundo sacode a corda: o pulso continua subindo em laço (3,0 s por subida)")
        # Gatilho 4 (B3-4.4)
        self.b()
        l4 = Lc(["t", r"=L/", v_, r"=80{,}0/88{,}5=0{,}904\ \mathrm{s}\ \approx\ 0{,}90\ \mathrm{s}"], LIN[3])
        self.esc(l4)
        ck = check_vec(l4.get_right()[0] + 0.3, LIN[3] - 0.02, s=0.22)
        self.play(Create(ck), run_time=0.35)
        self.degrau("B3-4.4", "t = L/v = 80,0/88,5 = 0,904 s ≈ 0,90 s ✓")
        self.ate_t(T_arr)
        self.marca("17_B3-4_mina")
        self.ate_t(self.alvo / FPS - 0.5)
        self.fecha_ancora(antes=0.45)

    # ═══════════════════ B3-5 · O BLOCO DE FERRO (alvo 18 v3) ═══════════════════
    def b35(self):
        self.an("B3-5")
        XW, XPOL, YW = -7.0, -2.25, 2.0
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
        xcs = np.arange(-6.6, -2.39, 0.4)
        contas = VGroup(*[Circle(radius=0.06).set_fill(CONTA, 1).set_stroke(WH, 1.2) for _ in xcs])
        contas.add_updater(lambda m: [c.move_to(P3(a, YW + b)) for c, a, b in zip(m, xcs, y_fio(xcs))])
        contas.update()
        parede = Rectangle(width=0.16, height=1.6).set_fill(STEEL, 1).set_stroke(STEEL, 1).move_to(P3(-7.08, 2.0))
        polia = Circle(radius=0.25).set_stroke(GEO, 1.8).move_to(P3(XPOL, 1.75))
        eixo_p = Dot(P3(XPOL, 1.75), radius=0.04, color=GEO)
        fio_v = seg((-2.0, 1.75), (-2.0, -0.6), STEEL, 2.2)
        bloco = Rectangle(width=1.0, height=1.2).set_fill(BLOCO, 1).set_stroke(MAS, 2.2).move_to(P3(-2.0, -1.2))
        bloco.set_z_index(5)
        r_rho = Fm([rho_], size=26, caneta=False).move_to(P3(-2.0, -1.2)).set_z_index(6)
        # tanque fixo (x −3…−1, y −3…−1); a água sobe de −2,0 a −1,0 (2/3 do bloco ficam dentro)
        niv = ValueTracker(-2.0)
        agua = Rectangle(width=2.0, height=1.0).set_fill(FC, 0.18).set_stroke(width=0)
        agua.add_updater(lambda m: m.stretch_to_fit_height(max(0.01, niv.get_value() + 3.0)).move_to(P3(-2.0, -3.0 + (niv.get_value() + 3.0) / 2)))
        agua.update()
        tanque = VMobject().set_points_as_corners([P3(-3.0, -1.0), P3(-3.0, -3.0), P3(-1.0, -3.0), P3(-1.0, -1.0)]).set_stroke(GEO, 1.6)
        nivel = seg((-3.0, -2.0), (-1.0, -2.0), FC, 1.6)
        nivel.add_updater(lambda m: m.put_start_and_end_on(P3(-3.0, niv.get_value()), P3(-1.0, niv.get_value())))
        r_ra = Fm([rhoa_], size=22, caneta=False)
        poe_em(r_ra, -0.75, -2.7, "left")
        r_ra.set_z_index(6)
        for m in (r_rho, r_ra):
            m._coluna = False
        cache = {}

        def most_m(p):
            s = f"{p:.1f}".replace(".", "{,}")
            if s not in cache:
                cache[s] = Fm([v_, (r":\ " + s + r"\ \%", VEL)], size=26, caneta=False).move_to(P3(-4.6, 2.7))
            return cache[s]
        most = most_m(100.0).copy()
        most._coluna = False
        most.add_updater(lambda m: m.become(most_m(100 * math.sqrt(1 - (2 / 3) * u_de(self.tc()) * RAZ))))
        self.titulo(TITULOS["B3-5"], rt=0.6, extra=(DrawBorderThenFill(parede), Create(fio), Create(polia), Create(fio_v),
                                                     DrawBorderThenFill(bloco), Create(tanque), FadeIn(agua)))
        self.add(contas, eixo_p, nivel)
        self.play(*E(contas, ritmo=0.3), run_time=0.5)
        self.pena(r_rho, r_ra, ritmo=0.4)
        self.add(most)
        self.palco("B3-5 fio com pulsos (2,0 u/s), polia, bloco, tanque", self.t, self.t, 0, 0)
        # Gatilho 0 (B3-5.p1): a água sobe e o bloco mergulha 2/3
        self.b()
        self.ate_t(T_r0)
        print(f"[balde] {self.lote} água sobe de {T_r0:.2f} a {T_r1:.2f} s do lote; pulsos a cada 3,2 s (2,0 → 1,91 u/s)")
        self.play(niv.animate(rate_func=smooth).set_value(-1.0), run_time=T_r1 - T_r0)
        most.clear_updaters()
        fim = linha([v_, (r":\ 100\ \%\ \rightarrow\ 95{,}5\ \%", VEL)], size=26)
        fim.move_to(P3(-4.6, 2.7))
        fim._coluna = False
        ja_escrita(fim)
        self.play(TransformMatchingShapes(most, fim), run_time=0.6)
        self.remove(most)
        self.add(fim)
        c23 = chave_v(-0.8, -1.8, -1.0, GEO, None, lado=1, w=1.6)
        r23 = Fm([r"2/3"], size=19, caneta=False).move_to(P3(-0.35, -1.4))
        sP = seta((-2.0, -1.8), (-2.0, -2.75), FC, w=3.0, ponta=0.2, larg=0.16)
        sT = seta((-1.75, -0.6), (-1.75, 0.25), FC, w=3.0, ponta=0.2, larg=0.16)
        sE = seta((-2.3, -1.75), (-2.3, -1.2), FC, w=2.6, ponta=0.15, larg=0.13)
        for s_ in (sP, sT, sE):
            s_.set_z_index(8)
        rP_ = Fm([P_], size=22, caneta=False)
        poe_em(rP_, -1.82, -2.72, "left")
        rT_ = Fm([FTl_], size=22, caneta=False)
        poe_em(rT_, -1.52, -0.25, "left")
        rE_ = Fm([E_], size=22, caneta=False)
        poe_em(rE_, -2.65, -1.55, "right")
        for m in (r23, rP_, rT_, rE_):
            m._coluna = False
            m.set_z_index(9)
        self.play(*E(c23, ritmo=0.4), Create(sP), Create(sT), Create(sE), run_time=0.7)
        self.pena(r23, rP_, rT_, rE_, ritmo=0.35)
        self.degrau("B3-5.p1", "a água sobe: 2/3 do bloco dentro; v cai para 95,5 %; P = F_T′ + E")
        # Gatilho 1 (B3-5.1)
        self.b()
        l1 = Lc([vl_, "/", v_, "=", RZ([FTl_, "/", FT_]), r"=0{,}955"], 2.5)
        self.esc(l1)
        self.degrau("B3-5.1", "v′/v = √(F_T′/F_T) = 0,955")
        # Gatilho 2 (B3-5.2): duas linhas, SEM riscos
        self.b()
        l2a = Lc([FT_, "=", rho_, r"\,V\,g"], 1.8)
        l2b = Lc([FTl_, "=", rho_, r"\,V\,g-", rhoa_, r"\,(2/3)\,V\,g"], 1.1)
        self.escs(l2a, l2b)
        self.degrau("B3-5.2", "F_T = ρ V g · F_T′ = ρ V g − ρ_água (2/3) V g (sem riscos)")
        # Gatilho 3 (B3-5.3): a razão, com V e g riscados nela; depois = 1 − (2/3) ρ_água/ρ = 0,955² = 0,912
        self.b()
        P3r = [FTl_, "/", FT_, "=(", rho_, r"\,", "V", r"\,", "g", "-", rhoa_, r"\,(2/3)\,", "V", r"\,", "g", r")\,/\,(", rho_, r"\,", "V", r"\,", "g", ")"]
        l3a = Lc(P3r, 0.4)
        self.esc(l3a, rmax=2.0)
        ks = [i for i, p_ in enumerate(P3r) if p_ in ("V", "g")]
        rk = VGroup(*[risco(l3a, ii(P3r, k)) for k in ks])
        self.play(Create(rk), run_time=0.8)
        l3b = Lc([r"=1-(2/3)\,", rhoa_, "/", rho_, r"=0{,}955^2=0{,}912"], -0.3)
        self.esc(l3b)
        self.degrau("B3-5.3", "F_T′/F_T = (ρVg − ρ_água(2/3)Vg)/(ρVg), V e g riscados nela · = 1 − (2/3) ρ_água/ρ = 0,955² = 0,912")
        # Gatilho 4 (B3-5.4)
        self.b()
        l4 = Lc([r"(2/3)\,", rhoa_, "/", rho_, r"=0{,}088\ \rightarrow\ ", rho_, r"=7{,}6\,", rhoa_], -1.0)
        self.esc(l4)
        self.degrau("B3-5.4", "(2/3) ρ_água/ρ = 0,088 → ρ = 7,6 ρ_água")
        # Gatilho 5 (B3-5.5): moldura
        self.b()
        l5 = Lc([rho_, r"\approx 7{,}6\ \mathrm{g/cm^3}", ("@: FERRO", WH)], -1.75)
        r5 = self.ritmo_ate(l5, extra_t=0.8)
        self.pena(l5, ritmo=min(1.3, r5))
        mo = moldura(l5.get_left()[0] - 0.15, l5.get_bottom()[1] - 0.13, l5.get_right()[0] + 0.15, l5.get_top()[1] + 0.12)
        self.play(Create(mo), run_time=0.6)
        self.degrau("B3-5.5", "ρ ≈ 7,6 g/cm³: ferro (moldura)")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("18_B3-5_bloco")
        self.fecha_ancora(antes=0.45)
