"""yt_0084 · PB4 = B4-1 encher a corda de contas · B4-2 a conta do limite · B4-3 a fórmula do ensino médio, deduzida ·
B4-4 o que a corda ganha e o que a cadeia guarda (alvos 20–23). Fio fixo: L = 1,0 m, F_T = 2,0 N, μ = 2,0 kg/m,
a = L/(N+1), m = μa, ω₀ = (N+1) rad/s."""
from p84 import *  # noqa: F401,F403
from p84 import _nglifos  # noqa: F401
from sec_b3 import fim_painel, legenda_amp  # noqa: F401

YF = 1.5
MOST = {3: ("25 cm", "500 g"), 7: ("12,5 cm", "250 g"), 15: ("6,3 cm", "125 g"), 47: ("2,1 cm", "42 g")}
W1N = {3: "3{,}06", 7: "3{,}12", 15: "3{,}137", 47: "3{,}141"}
XS1 = {3: 3.0, 7: 4.25, 15: 5.5, 47: 6.75}


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


def mostrador(N):
    a_s, m_s = MOST[N]
    g = VGroup(ta(f"N = {N}", 15, WH, minimo=17.0), ta(f"a = {a_s}", 13, GEO, bold=False, minimo=17.0),
               ta(f"m = {m_s}", 13, MAS, bold=False, minimo=17.0))
    for t_, y in zip(g, (2.6, 2.25, 1.95)):
        t_.move_to(P3(0, y)).align_to(P3(-0.72, 0), LEFT)
        t_._coluna = False
    return g


class PB4(C84):
    ANTES = TITULOS["B3-4"]

    def corpo(self):
        self.pw = fim_painel()
        self.add(self.pw)
        self.persiste(self.pw)
        a3 = ArcoWN(3, 4.0, VEL, w=3.0)          # o arco N = 3 do B3-4, já inteiro, a 30 % de opacidade
        a3.nc.set_value(a3.nfim)
        a3.al.set_value(0.3)
        self.add(a3)
        self.persiste(a3)
        self.a3 = a3
        self.b41()
        self.b42()
        self.b43()
        self.b44()

    def corda_fio(self, N, n=1, sup=True, nome=""):
        f = Fonte(self, N)
        f.roda(cad_modo(N, n, N + 1.0, tmax=150.0, nome=nome or f"B4 fio fixo N={N} modo {n}"))
        cd = Corda(self, N, f, legenda=False, sup=sup, nome=nome or f"B4 corda N={N}")
        return f, cd

    # ═══════════════════ B4-1 · ENCHER A CORDA DE CONTAS (alvo 20) ═══════════════════
    def b41(self):
        self.an("B4-1")
        f, cd = self.corda_fio(3, nome="B4-1 corda N=3 modo 1 (fio fixo, ω0 = 4)")
        cd.al.set_value(0.0)
        cd.atualiza()
        self.add(cd)
        self.leg = legenda_amp()
        self.titulo(TITULOS["B4-1"], rt=0.6, extra=(cd.al.animate(run_time=0.8).set_value(1.0),))
        self.pena(self.leg, ritmo=0.4)
        self.palco("B4-1 corda N=3 + painel", self.t, self.t, 0, 0)

        # Gatilho 0 (B4-1.1): a = L/(N + 1), m = μa; o mostrador
        self.b()
        most = mostrador(3)
        self.pena(*most, ritmo=0.35)
        self.esc(Lc([a_, "=", L_, r"/(N+1)\qquad", m_, "=", mu_, a_], 2.5))
        self.degrau("B4-1.1", "a = L/(N + 1) · m = μa")
        # Gatilho 1 (B4-1.2): duas sublinhas
        self.b()
        self.escs(Lc([m_, a_, "=", mu_, ("a^2", GEO), "=", mu_, ("L^2", GEO), "/(N+1)^2"], 1.75),
                  Lc([w0_, "=", RZ([FT_, "/(", m_, a_, ")"]), "=(N+1)", RZ([FT_, "/(", mu_, ("L^2", GEO), ")"])], 1.0),
                  Lc(["=(N+1)\\cdot 1{,}0" + RADS], 0.3, x=COLX + 0.75))
        self.degrau("B4-1.2", "m a = μa² = μL²/(N + 1)²; ω₀ = √(F_T/m a) = (N + 1)√(F_T/μL²) = (N + 1)·1,0 rad/s")
        # Gatilho 2 (B4-1.3, N = 3): o arco de N = 3 e o 1º valor
        self.b()
        rw = Fm([(r"\omega_1", VEL)], size=M_COL, caneta=False)
        rw2 = txt(" (rad/s):", T_COL, GEO, up=False)
        poe_em(rw, COLX, -0.55, "left")
        poe_em(rw2, rw.get_right()[0] + 0.08, -0.55, "left")
        for t_ in (rw, rw2):
            t_._coluna = False
        self.arcos = {}
        self.arcos[3] = self.a3
        self.pena(rw, rw2, ritmo=0.35)
        self.valor(3)
        self.degrau("B4-1.3", "N = 3: ω₁ = 3,06 rad/s")
        self.cd, self.most, self.cd0 = cd, most, cd
        # Gatilhos 3–5 (B4-1.p1–p3): 7, 15, 47 contas
        for N, op_ant in ((7, 0.3), (15, 0.45), (47, 0.65)):
            self.b()
            self.troca_N(N)
            self.degrau(f"B4-1.p (N = {N})", f"fio fixo, N = {N}: ω₀ = {N + 1} rad/s, ω₁ = {wn(1, N, N + 1):.4f} rad/s")
        # Gatilho 6 (B4-1.4): a reta ω = nπv/L e → π
        self.b()
        rt_ = RetaWN()
        self.add(rt_)
        self.play(rt_.nc.animate(rate_func=linear).set_value(rt_.nfim), run_time=1.6)
        lr = Fm([w_, r"=n\pi", ("v", VEL), "/", L_], size=26, caneta=False)
        lr.move_to(P3(-2.6, -0.65))
        lr._coluna = False
        self.pena(lr, ritmo=0.4)
        self.esc(Lc([r"\rightarrow\ ", (r"\pi", VEL), "=3{,}1416"], -1.75))
        self.reta = rt_
        self.degrau("B4-1.4", "ω₁ → π = 3,1416; reta ω = nπv/L")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("20_B4-1_encher")
        keep = (self.pw, self.cd0, self.cd, self.leg, self.arcos[47], rt_)
        self.fecha_ancora(keep=keep)

    def valor(self, N):
        v = Fm([W1N[N]], size=M_COL, caneta=False)
        poe_em(v, XS1[N], -0.55, "center")
        n_ = ta(f"N = {N}", 13, DIM, bold=False, minimo=17.0).move_to(P3(XS1[N], -1.08))
        for t_ in (v, n_):
            t_._coluna = False
        self.pena(v, n_, ritmo=0.3)
        if N == 47:
            an_ = Circle(radius=0.16).set_stroke(TURQ, 2.2).set_fill(opacity=0).move_to(P3(OXW + SN, OYW + wn(1, 47, 48.0) * SW))
            rw_ = rot([(r"\omega_1", VEL)], OXW + SN - 0.38, OYW + wn(1, 47, 48.0) * SW + 0.28, size=22)
            rw_._coluna = False
            self.play(GrowFromCenter(an_), run_time=0.4)
            self.pena(rw_, ritmo=0.3)

    def troca_N(self, N):
        """A corda troca de N (fio fixo): as contas da nova nascem da esquerda para a direita; arco novo pelo cursor."""
        f2, c2 = self.corda_fio(N, sup=False, nome=f"B4-1 corda N={N} modo 1 (fio fixo, ω0 = {N + 1})")
        c2.nc.set_value(0.0)
        c2.alc.set_value(1.0)
        c2.atualiza()
        self.add(c2)
        novo = mostrador(N)
        for t_ in novo:
            pend_txt(t_)
        ops = {3: 0.3, 7: 0.45, 15: 0.65}
        anims = [self.cd.alc.animate.set_value(0.0), c2.nc.animate(rate_func=linear).set_value(float(N))]
        for Na, arc in self.arcos.items():
            anims += [arc.al.animate.set_value(ops[Na]), arc.alp.animate.set_value(0.0)]
        an = ArcoWN(N, N + 1.0, VEL, w=3.0)
        self.add(an)
        anims.append(an.nc.animate(rate_func=linear).set_value(an.nfim))
        anims += [FadeOut(m) for m in self.most]
        self.play(*anims, run_time=0.75)
        self.remove(*self.most)
        self.cd_ant = self.cd
        self.cd = c2
        self.arcos[N] = an
        self.pena(*novo, ritmo=0.22)
        self.most = novo
        self.valor(N)

    # ═══════════════════ B4-2 · A CONTA DO LIMITE (alvo 21) ═══════════════════
    def b42(self):
        self.an("B4-2")
        cd = self.cd
        sn = SenoCorda(cd, 1, X, w=2.6)
        self.add(sn)
        self.titulo(TITULOS["B4-2"], rt=0.6)
        self.play(sn.s.animate(rate_func=linear).set_value(1.0), run_time=0.6)
        # Gatilho 0 (B4-2.1)
        self.b()
        self.esc(Lc([r"n\ll N:\ \mathrm{sen}\,u\approx u", r"\quad", ("@u EM RADIANOS", GEO)], 2.5))
        self.degrau("B4-2.1", "n ≪ N: sen u ≈ u (u em radianos)")
        # Gatilho 1 (B4-2.2): com N + 1 = L/a como chave
        self.b()
        p2 = [(r"\omega_n", VEL), r"\approx 2", w0_, CP(r"\cdot\frac{n\pi}{2(N+1)}", ()), "=", w0_, a_, r"\cdot n\pi/", L_]
        l2 = Lc(p2, 1.75)
        self.esc(l2, reserva=2.2)
        x0_, y0_, x1_, _ = caixa_de([l2[0][i] for i in ii(p2, 3)], pad=0.02)
        ch = chave_h(x0_, x1_, y0_ - 0.1, GEO, txt_="N + 1 = L/a", tsize=17)
        ch[1]._coluna = False
        self.play(Create(ch[0]), run_time=0.4)
        self.pena(ch[1], ritmo=0.4)
        self.degrau("B4-2.2", "ω_n ≈ 2ω₀·nπ/2(N + 1) = ω₀ a·nπ/L (N + 1 = L/a)")
        # Gatilho 2 (B4-2.3): m = μa substituído e o a riscado (glyph map)
        self.b()
        pa = [w0_, a_, "=", RZ([FT_, a_, "/", m_]), "=", RZ([FT_, a_, "/(", mu_, a_, ")"])]
        la = Lc(pa, 0.45)
        self.pena(la, ritmo=0.5)
        gl = la[0]
        ia = [i for i in ii(pa, 5) if gl[i].get_fill_color().to_hex().upper() == ManimColor(GEO).to_hex().upper()]
        rs = VGroup(*[risco(la, [i]) for i in ia])
        self.play(*[Create(r_) for r_ in rs], run_time=0.5)
        self.wait(0.6)
        lb = Lc([w0_, a_, "=", RZ([FT_, a_, "/", m_]), "=", RZ([FT_, "/", mu_])], 0.45)
        self.play(FadeOut(rs), run_time=0.25)
        self.remove(rs)
        self.gmA("B4-2.3 o a some", la, lb, rt=1.0)
        self.degrau("B4-2.3", "ω₀ a = √(F_T a/m) = √(F_T a/(μa)) = √(F_T/μ)")
        # Gatilho 3 (B4-2.4): moldura
        self.b()
        l4 = Lc([(r"\omega_n", VEL), r"=\frac{n\pi}{L}", RZ([FT_, "/", mu_])], -0.45)
        self.esc(l4, reserva=2.0)
        mol = moldura(COLX - 0.15, l4.get_bottom()[1] - 0.14, l4.get_right()[0] + 0.25, l4.get_top()[1] + 0.14, TURQ)
        self.play(Create(mol), run_time=0.5)
        self.degrau("B4-2.4", "ω_n = (nπ/L)√(F_T/μ)")
        # Gatilho 4 (B4-2.5)
        self.b()
        self.esc(Lc([r"\mathrm{sen}(j\,", (r"\varphi_n", ANG), r")=\mathrm{sen}(n\pi", ("x_j", X), "/", L_, ")"], -1.35))
        self.degrau("B4-2.5", "sen(jφ_n) = sen(nπ x_j/L)")
        # Gatilho 5 (B4-2.p1): modo 2 e depois modo 3 (47 contas), cada um com o seu seno
        self.b()
        for n, dur in ((2, 3.6), (3, None)):
            nova = cad_modo(47, n, 48.0, tmax=60.0, nome=f"B4-2 N=47 modo {n}")
            fonte_n = (lambda c_, t0: (lambda: c_.y(self.tc() - t0)))(nova, self.tc())
            old = cd._fonte()
            mix = Fonte(self, 47)
            mix.f = old
            mix.poe(fonte_n, rt=0.6)
            cd._fonte = (lambda f_: (lambda: f_))(mix)
            print(f"[solta] {self.lote} {self._aid} {self.t:.2f} {nova.nome} N=47 w0=48 h={nova.h:.5f}")
            s2 = SenoCorda(cd, n, X, w=2.6)
            self.add(s2)
            self.play(FadeOut(sn), s2.s.animate(rate_func=linear).set_value(1.0), run_time=1.0)
            self.remove(sn)
            sn = s2
            if n == 2:
                self.wait(1.0)
                self.marca("21_B4-2_limite")
                self.wait(dur - 2.0)
        self.degrau("B4-2.p1", "47 contas: modo 2 e modo 3 com sen(nπx/L)")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════ B4-3 · A FÓRMULA DO ENSINO MÉDIO, DEDUZIDA (alvo 22) ═══════════════════
    def b43(self):
        self.an("B4-3")
        cg = cartao_em(grande=True)
        self.titulo(TITULOS["B4-3"], rt=0.45)
        self.ponte_log("B4-3 cartão ENSINO MÉDIO grande (canto superior esquerdo)")
        # Gatilho 0 (B4-3.1)
        self.b()
        l1 = Lc([("f_n", VEL), "=", (r"\dfrac{\omega_n}{2\pi}", VEL), "=", r"\dfrac{n}{2L}", RZ([FT_, "/", mu_])], 2.5)
        cts = [x for x in cg[1:]]
        r_ = self.ritmo_ate(l1, extra_t=0.1, reserva=2.6)
        self.pena(l1, *cts, ritmo=min(r_, 4.0), extra=(DrawBorderThenFill(cg[0]),))
        self.add(cg)
        self.degrau("B4-3.1", "f_n = ω_n/2π = (n/2L)√(F_T/μ)")
        # Gatilho 1 (B4-3.2): v = √(F_T/μ) → f_n = nv/2L; ✓ ✓ no cartão
        self.b()
        l2 = Lc([("v", VEL), "=", RZ([FT_, "/", mu_]), r"\ \rightarrow\ ", ("f_n", VEL), "=", (r"\dfrac{n\,v}{2L}", VEL)], 1.45)
        self.esc(l2, reserva=1.6, rmax=9.0)
        ck2 = VGroup(check_vec(l2.get_right()[0] + 0.3, 1.45, s=0.22), check_vec(l2.get_right()[0] + 0.62, 1.45, s=0.22))
        self.play(Create(cg.chks[0]), Create(cg.chks[1]), *[Create(c_) for c_ in ck2], run_time=0.6)
        cg.add(cg.chks[0], cg.chks[1])
        self.ponte_log("✓ ✓ nas linhas 1 e 2 do cartão (f_n = n v/2L, v = √(F_T/μ))")
        self.degrau("B4-3.2", "v = √(F_T/μ) → f_n = n v/2L")
        # Gatilho 2 (B4-3.3): λ_n = 2L/n; ✓ em NÓS NAS PONTAS
        self.b()
        l3 = Lc([(r"\lambda_n", LIMA), "=", (r"\dfrac{v}{f_n}", VEL), "=", r"\dfrac{2L}{n}"], 0.45)
        self.esc(l3, reserva=1.4, rmax=9.0)
        ck3 = check_vec(l3.get_right()[0] + 0.3, 0.45, s=0.22)
        self.play(Create(cg.chks[2]), Create(ck3), run_time=0.5)
        cg.add(cg.chks[2])
        self.ponte_log("✓ na linha 3 do cartão (NÓS NAS PONTAS: sen(nπx/L) zera em 0 e L)")
        self.degrau("B4-3.3", "λ_n = v/f_n = 2L/n")
        # Gatilho 3 (B4-3.p1): o contrabaixo gigante
        self.b()
        cx, cy, sc = -5.2, -2.15, 0.78
        vb, cordav = violao_traco(cx, cy, s=sc, cor=WH, w=2.4)
        lL = tx("L = 5,00 m", cx - 0.35, cy + 3.3 * sc, size=17, cor=GEO, ha="right", minimo=17.0)
        lm = Fm([mu_, r"=40{,}0\ \mathrm{g/m}"], size=26, caneta=False)
        lF = Fm([FT_, r"=1.600\ \mathrm{N}"], size=26, caneta=False)
        poe_em(lm, cx + 1.25, cy + 0.85, "left")
        poe_em(lF, cx + 1.25, cy + 0.3, "left")
        cham = tracejado((cx + 0.09, cy + 2.4 * sc), (cx + 1.2, cy + 0.95), DIM, 1.2, 0.9, dash=0.1)
        for t_ in (lL, lm, lF):
            t_._coluna = False
        self.play(*[Create(e) for e in vb], Create(cordav), Create(cham), run_time=1.2)
        self.pena(lL, lm, lF, ritmo=0.4)
        self.degrau("B4-3.p1", "contrabaixo gigante: L = 5,00 m, μ = 40,0 g/m, F_T = 1.600 N")
        # Gatilho 4 (B4-3.4): duas sublinhas
        self.b()
        self.escs(Lc([mu_, r"=40{,}0\ \mathrm{g/m}=0{,}0400\ \mathrm{kg/m}"], -0.4),
                  Lc([("v", VEL), "=", RZ([r"1600/0{,}0400"]), "=", RZ(["40000"]), "=200" + MS_], -1.15))
        self.degrau("B4-3.4", "μ = 0,0400 kg/m; v = √(1600/0,0400) = √40000 = 200 m/s")
        # Gatilho 5 (B4-3.5): duas sublinhas
        self.b()
        self.escs(Lc([("f_1", VEL), "=", r"\dfrac{200}{2\cdot 5{,}00}", r"=20{,}0" + HZ], -2.05),
                  Lc([("f_2", VEL), r"=40{,}0" + HZ + r"\qquad", ("f_3", VEL), r"=60{,}0" + HZ], -3.0))
        self.degrau("B4-3.5", "f₁ = 200/(2·5,00) = 20,0 Hz · f₂ = 40,0 · f₃ = 60,0 Hz")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("22_B4-3_ponte")
        self.cg = cg
        self.fecha_ancora(keep=(cg,))

    # ═══════════════════ B4-4 · O QUE A CORDA GANHA, O QUE A CADEIA GUARDA (alvo 23) ═══════════════════
    def b44(self):
        self.an("B4-4")
        cg = self.cg
        cm = cartao_em(grande=False)
        for c_ in cm.chks:
            cm.add(c_)
        ja_escrita(cm)
        a47 = ArcoWN(47, 48.0, VEL, w=3.0)
        rt_ = RetaWN()
        self.add(a47, rt_)
        lTeto = tx("↑ TETO: 96 rad/s, FORA DO GRÁFICO", -1.4, 0.12, size=12, cor=GEO, minimo=14.5, bold=False)
        lTeto._coluna = False
        pw = painel_wn()
        self.titulo(TITULOS["B4-4"], rt=0.6, extra=(Transform(cg, cm),))
        self.remove(cg)
        self.add(cm)
        self.play(*E(pw.grade, pw[1], *[m for m in pw[4] if not hasattr(m, "_txt")], ritmo=0.3), a47.tracar(rt=1.1),
                  rt_.nc.animate(rate_func=linear).set_value(rt_.nfim), run_time=1.1)
        self.pena(pw[2], pw[3], *[m for m in pw[4] if hasattr(m, "_txt")], ritmo=0.3)
        self.add(pw)
        self.pena(lTeto, ritmo=0.35)
        self.palco("B4-4 painel N=47 + mini-cartão", self.t, self.t, 0, 0)
        # Gatilho 0 (B4-4.1): selo e o erro (com as duas notas)
        self.b()
        sl = selo(-4.0, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", GEO, size=17.3)
        self.play(Create(sl[0]), run_time=0.4)
        self.pena(sl[1], ritmo=0.35)
        self.ponte_log("selo O QUE O ENSINO MÉDIO NÃO MOSTRA (borda GEO)")
        l1 = Lc(["@ERRO DO 1º MODO", r"\approx", r"\dfrac{\pi^2}{24(N+1)^2}"], 2.25)
        n1 = Fm([(r"\mathrm{N=3:\ 2{,}6\,\%\qquad N=47:\ 0{,}02\,\%}", GEO)], size=24, caneta=False)
        n2 = Fm([(r"\mathrm{sen}\,u\approx u-u^3/6\ \rightarrow\ \mathrm{erro}\approx u^2/6", GEO)], size=24, caneta=False)
        poe_em(n1, COLX + 0.3, 1.5, "left")
        poe_em(n2, COLX + 0.3, 1.07, "left")
        for t_ in (n1, n2):
            t_._coluna = False
        self.esc(l1, reserva=3.0)
        self.pena(n1, n2, ritmo=0.45)
        self.degrau("B4-4.1", "erro do 1º modo ≈ π²/24(N + 1)² (N = 3: 2,6 %; N = 47: 0,02 %; sen u ≈ u − u³/6)")
        # Gatilho 1 (B4-4.p1): ficha da corda de aço
        self.b()
        self.ficha_aco()
        # Gatilho 2 (B4-4.2)
        self.b()
        self.esc(Lc("CORDA: INFINITOS MODOS, ESCADA EXATA, SEM TETO", 0.35))
        self.degrau("B4-4.2", "corda: infinitos modos, escada exata, sem teto")
        # Gatilho 3 (B4-4.p2): ficha do cristal
        self.b()
        self.ficha_cristal()
        # Gatilho 4 (B4-4.3)
        self.b()
        self.esc(Lc("CRISTAL: CADEIA DE ÁTOMOS COM TETO", -0.45))
        self.degrau("B4-4.3", "cristal: cadeia de átomos com teto")
        # Gatilho 5 (B4-4.4): moldura turquesa
        self.b()
        l4 = poe(txt("A CORDA É A CADEIA VISTA DE LONGE", T_COL, TURQ, up=False), -1.45)
        self.esc(l4, reserva=2.2)
        mol = moldura(COLX - 0.15, -1.45 - 0.33, l4.get_right()[0] + 0.25, -1.45 + 0.35, TURQ)
        self.play(Create(mol), run_time=0.5)
        self.degrau("B4-4.4", "a corda é a cadeia vista de longe")
        self.fim_ancora("23_B4-4_corda_cristal")

    def ficha_aco(self):
        box = RoundedRectangle(corner_radius=0.1, width=3.1, height=1.85).set_fill(CARD, 0.96).set_stroke(GEO, 1.4).move_to(P3(-5.65, 1.725))
        t1 = tx("CORDA DE AÇO, 65 cm", -5.65, 2.4, size=17, cor=WH, minimo=17.0)
        dots = VGroup(*[Dot(P3(-6.9 + i * 0.1, 1.75), radius=0.035, color=WH).set_opacity(0.85) for i in range(26)])
        t2 = tx("≈ 2,6 BILHÕES DE ÁTOMOS", -5.65, 1.1, size=17, cor=GEO, minimo=17.0)
        for t_ in (t1, t2):
            t_._coluna = False
        self.play(DrawBorderThenFill(box), run_time=0.4)
        self.pena(t1, ritmo=0.35)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.06), run_time=0.9)
        self.pena(t2, ritmo=0.35)
        self.degrau("B4-4.p1", "ficha: corda de aço de 65 cm ≈ 2,6 bilhões de átomos em fila")

    def ficha_cristal(self):
        box = RoundedRectangle(corner_radius=0.1, width=3.1, height=1.85).set_fill(CARD, 0.96).set_stroke(GEO, 1.4).move_to(P3(-2.25, 1.725))
        t1 = tx("CRISTAL", -2.25, 2.4, size=17, cor=WH, minimo=17.0)
        rede = VGroup()
        for i in range(5):
            for jj in range(3):
                xx, yy = -3.3 + i * 0.5, 1.45 + jj * 0.27
                if i < 4:
                    m_ = Mola(n=3, amp=0.035, w=1.2, e=0.015)
                    m_.desenha(xx + 0.06, xx + 0.44, yy)
                    rede.add(m_)
        for i in range(5):
            for jj in range(3):
                rede.add(Dot(P3(-3.3 + i * 0.5, 1.45 + jj * 0.27), radius=0.06, color=WH).set_z_index(3))
        t2 = Fm([(r"f_{\mathrm{m\acute{a}x}}", VEL), r"\approx 5\times 10^{12}" + HZ], size=24, caneta=False)
        t2.move_to(P3(-2.25, 0.98))
        for t_ in (t1, t2):
            t_._coluna = False
        self.play(DrawBorderThenFill(box), run_time=0.4)
        self.pena(t1, ritmo=0.35)
        self.play(LaggedStart(*[Create(r_) if not isinstance(r_, Dot) else GrowFromCenter(r_) for r_ in rede], lag_ratio=0.02), run_time=1.0)
        self.pena(t2, ritmo=0.4)
        self.degrau("B4-4.p2", "ficha: cristal (rede de átomos e molas), f_máx ≈ 5 × 10¹² Hz")
