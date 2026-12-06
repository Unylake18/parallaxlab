"""yt_0087 · PB4 = B4-1 qualquer forma que anda? · B4-2 a velocidade sai da equação · B4-3 a senoide: cada conta faz
um MHS · B4-4 o sinal no poço da mina (alvos 19–22)."""
from p87 import *  # noqa: F401,F403
from p87 import _casa, _base_y  # noqa: F401
from sec_b3 import slot_eq, LINS

LINS43 = [2.0, 1.2, 0.4, -0.4, -1.2, -2.0]     # B4-3: seis linhas, passo 0,8

LEG10 = "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×"
PER = 3.8          # trem de pulsos: sempre há um pulso com o centro dentro da janela de 4,0 m (nunca corda reta)


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


def c_pulso(t, x0=-0.6):
    return x0 + (t % PER)


def y_pulso(xs, t):
    c = c_pulso(t)
    xs = np.asarray(xs, float)
    return lomb(xs - c) + lomb(xs - (c - PER)) + lomb(xs - (c + PER))


def idx_forma(m, sym):
    gl = m[0] if isinstance(m, MathTex) else glifos(m)
    return [i for i in range(len(gl)) if _casa(gl[i], sym)]


class PB4(C87P):
    ANTES = TITULOS["B3-5"]

    def corpo(self):
        self.slot = slot_eq()
        self.add(self.slot)
        self.persiste(self.slot)
        self.b41()
        self.b42()
        self.b43()
        self.b44()

    def seta_pico(self, cd, cfun, y=0.75, dx=0.9, cor=VEL):
        def f():
            c = cfun(cd.rel())
            if not (0.0 <= c <= 3.6):
                return None
            x0 = float(cd.X(c)) + 0.35
            return ((x0, y), (x0 + dx, y))
        return SetaViva(f, cor, w=2.4, ponta=0.17, larg=0.14)

    # ═══════════════════ B4-1 · QUALQUER FORMA QUE ANDA? (alvo 19) ═══════════════════
    def b41(self):
        self.an("B4-1")
        rel = Relogio(self, t=0.0)
        self.rel = rel
        cd = Corda(self, y_pulso, rel, yc=-0.5, sy=20.0, mao=False, nome="B4-1")
        self.cd = cd
        lg = leg(LEG10, -7.0, -3.1)
        self.lg = lg
        self.add(cd)
        rel.liga(de=0.0)
        sp = self.seta_pico(cd, c_pulso)
        self.sp = sp
        self.titulo(TITULOS["B4-1"], rt=1.4, extra=(*nasce_corda(cd),))
        self.add(sp)
        self.rotulos(lg, ritmo=0.35)
        # B4-1.1 · u = x − vt e as duas derivadas de u (duas sublinhas)
        self.b()
        L1a = Lc([y_, "=", f_, "(u),\\ \\ u=x-", v_, "t"], LINS[0])
        L1b = Lc([PT + " u/" + PT + " t=-", v_, r"\quad " + PT + " u/" + PT + " x=1"], LINS[1])
        self.escs(L1a, L1b, rmax=1.5)
        self.degrau("B4-1.1", "y = f(u), u = x − vt · ∂u/∂t = −v · ∂u/∂x = 1")
        # B4-1.2 · regra da cadeia no tempo
        self.b()
        L2 = Lc([DYDT, "=", ("f'", X), "(u)(-", v_, r")\quad", D2YDT2, "=", ("v^2", VEL), ("f''", X), "(u)"], LINS[2])
        self.escs(L2, rmax=1.5)
        self.degrau("B4-1.2", "∂y/∂t = f′(u)(−v) · ∂²y/∂t² = v² f″(u)")
        # B4-1.3 · no espaço
        self.b()
        L3 = Lc(dx1("=") + [("f'", X), r"(u)\cdot 1\quad"] + dx2("=") + [("f''", X), "(u)"], LINS[3])
        self.escs(L3, rmax=1.5)
        self.degrau("B4-1.3", "∂y/∂x = f′(u)·1 · ∂²y/∂x² = f″(u)")
        # B4-1.4 · substitui na equação de onda (os termos voam das linhas de cima)
        self.b()
        L4 = Lc([("v^2", VEL), ("f''", X), "=(", FT_, "/", mu_, r")\,", ("f''", X)], LINS[4])
        gl2, gl3 = L2[0], L3[0]
        i_v = idx_forma(L2, "v")[-1]
        i_f2 = [i for i in range(len(gl2)) if _casa(gl2[i], "f")][-1]
        i_f3 = [i for i in range(len(gl3)) if _casa(gl3[i], "f")][-1]
        n4 = len(L4[0])
        self.escreve(L4, voos=[(VGroup(gl2[i_v], gl2[i_v + 1]), [0, 1]), (VGroup(*gl2[i_f2:i_f2 + 3]), [2, 3, 4]),
                               (VGroup(*gl3[i_f3:i_f3 + 3]), [n4 - 3, n4 - 2, n4 - 1])], ritmo=0.8, nota="v²f″ do tempo, f″ do espaço")
        self.degrau("B4-1.4", "v² f″ = (F_T/μ) f″")
        self.L4 = L4
        self.marca_fim("19_B4-1_regra_cadeia")
        self.fecha_ancora(keep=(self.slot, cd, lg, sp, L4))

    # ═══════════════════ B4-2 · A VELOCIDADE SAI DA EQUAÇÃO (alvo 20) ═══════════════════
    def b42(self):
        self.an("B4-2")
        cd, rel, L4 = self.cd, self.rel, self.L4
        # B4-2.1 · o f″ riscado em par → v² = F_T/μ ⇒ v = √(F_T/μ) ✓ (o mini-cartão volta) · 1ª frase: título junto
        self.b()
        self.titulo(TITULOS["B4-2"], rt=0.6, extra=(L4.animate.shift(UP * (LINS[0] - LINS[4])),))
        gl = L4[0]
        i_f = [i for i in range(len(gl)) if _casa(gl[i], "f")]
        rs = VGroup(risco(L4, [i_f[0], i_f[0] + 1, i_f[0] + 2], cor=WH), risco(L4, [i_f[-1], i_f[-1] + 1, i_f[-1] + 2], cor=WH))
        self.play(LaggedStart(*[Create(r) for r in rs], lag_ratio=0.25), run_time=0.7)
        L1 = Lc([("v^2", VEL), "=", FT_, "/", mu_, r"\ \Rightarrow\ ", v_, "=", RZ([FT_, "/", mu_])], LINS[1])
        self.gmA("B4-2.1 f″ riscado", L4, L1, copia=True, rt=1.2)
        mini, nov = card_mini(oks=(0,), novos=(1,))
        self.play(*E(mini, ritmo=0.35), run_time=1.0)
        self.mini = mini
        ck = check_vec(L1.get_right()[0] + 0.45, LINS[1] - 0.02, s=0.24, cor=TURQ, w=3.6)
        self.play(Create(ck), Create(nov), run_time=0.7)
        self.degrau("B4-2.1", "f″ riscado: v² = F_T/μ ⇒ v = √(F_T/μ) ✓")
        # B4-2.2
        self.b()
        L2 = Lc([RZ([(r"2{,}0/2{,}0", WH)]), r"=1{,}0\,\mathrm{m/s}"], LINS[2])
        self.escs(L2, rmax=1.6)
        self.degrau("B4-2.2", "√(2,0/2,0) = 1,0 m/s")
        # B4-2.3 + B4-2.p1 · g(x + vt): um pulso indo para a esquerda
        self.b()
        tg0 = rel()
        xr = 4.9

        def c2f(t):
            return xr - V1 * (t - tg0)

        def y2(xs, t):
            s = np.zeros_like(np.asarray(xs, float))
            c2 = c2f(t)
            xs_ = np.asarray(xs, float)
            return s - 0.8 * lomb(xs_ - c2, 0.25)
        f0 = cd._yf()
        cd._yf = (lambda f_: (lambda: f_))(lambda xs, t: f0(xs, t) + (y2(xs, t) if t >= tg0 else 0.0))

        def fg():
            c = c2f(rel())
            if not (0.4 <= c <= 4.0):
                return None
            x0 = float(cd.X(c)) - 0.35
            return ((x0, -1.65), (x0 - 0.9, -1.65))
        sg = SetaViva(fg, VEL, w=2.4, ponta=0.17, larg=0.14)
        rf = Fm([f_, "(x-", v_, "t)"], size=22, caneta=False)
        rg = Fm([g_, "(x+", v_, "t)"], size=22, caneta=False)
        for r_ in (rf, rg):
            r_._coluna = False

        def up_rf(m):
            c = c_pulso(rel())
            m.move_to(P3(float(cd.X(min(max(c, 0.35), 3.6))), 1.05)).set_opacity(1.0 if 0.0 <= c <= 3.8 else 0.0)

        def up_rg(m):
            c = c2f(rel())
            m.move_to(P3(float(cd.X(min(max(c, 0.4), 3.65))), -2.0)).set_opacity(1.0 if 0.2 <= c <= 4.0 else 0.0)
        rf.add_updater(up_rf)
        rg.add_updater(up_rg)
        up_rf(rf)
        up_rg(rg)
        self.add(sg)
        self.rotulos(rf, rg, ritmo=0.4)
        L3 = Lc([g_, "(x+", v_, "t)", ("@: MESMO ", WH), ("v^2", VEL)], LINS[3])
        self.escs(L3, rmax=1.6)
        self.degrau("B4-2.3", "g(x + vt): mesmo v²")
        # B4-2.4
        self.b()
        L4b = Lc([("@QUALQUER FORMA, NOS DOIS SENTIDOS", WH)], LINS[4])
        self.escs(L4b, rmax=1.6)
        self.degrau("B4-2.4", "qualquer forma, nos dois sentidos")
        # marca: os dois pulsos inteiros na corda (f indo para a direita, g para a esquerda), perto do fim
        best = None
        for k in range(1, int(6.0 * FPS)):
            ts = self.alvo / FPS - 0.9 - k / FPS
            tr = rel() + (ts - self.t)
            cf, cg = c_pulso(tr), c2f(tr)
            if ts > self.t and 0.8 <= cf <= 2.0 and 2.4 <= cg <= 3.4:
                best = ts
                break
        if best:
            self.ate_t(best)
        self.marca("20_B4-2_velocidade")
        self.fecha_ancora(keep=(self.slot,))

    # ═══════════════════ B4-3 · A SENOIDE: CADA CONTA FAZ UM MHS (alvo 21) ═══════════════════
    def b43(self):
        self.an("B4-3")
        rel = Relogio(self, t=-0.5)
        cd = Corda(self, lambda xs, t: seno_mao(xs, t), rel, yc=-0.5, sy=20.0, nome="B4-3",
                   acel=(lambda xs, t: -W1 ** 2 * seno_mao(xs, t), 1.4))
        lg = leg(LEG10, -7.0, -3.1)
        self.add(cd)
        # B4-3.1 · a senoide (1ª frase: o título vem junto)
        self.b()
        rel.liga(de=-0.5)
        L1 = Lc([y_, "=", A_, r"\cos(", k_, "x-", om_, "t+", ph0_, ")"], LINS43[0])
        an1 = cd.anel(1.0, ANG)
        self.titulo_e(TITULOS["B4-3"], L1, lg, extra=(*nasce_corda(cd), Create(an1)))
        self.degrau("B4-3.1", "y = A cos(kx − ωt + φ₀)")
        # B4-3.2 · ∂²y/∂t² = −ω² y: as setas verdes nascem em todas as contas
        self.b()
        self.play(cd.aa.animate.set_value(1.0), run_time=0.8)
        L2 = Lc([D2YDT2, "=-", (r"\omega^2", VEL), y_], LINS43[1])
        self.escs(L2, rmax=1.6)
        self.degrau("B4-3.2", "∂²y/∂t² = −ω² y")
        # B4-3.3
        self.b()
        L3 = Lc(dx2("=-") + [("k^2", LIM), y_], LINS43[2])
        self.escs(L3, rmax=1.6)
        self.degrau("B4-3.3", "∂²y/∂x² = −k² y")
        # B4-3.4 · substitui; o y cancela (riscado) · duas sublinhas
        self.b()
        L4a = Lc(["-", (r"\omega^2", VEL), y_, "=(", FT_, "/", mu_, ")(-", ("k^2", LIM), y_, ")"], LINS43[3])
        self.voaA(L4a, [L2, L3], nota="−ω²y e −k²y", ritmo=0.8)
        iy = [i for i in range(len(L4a[0])) if _casa(L4a[0][i], "y")]
        rs = VGroup(*[risco(L4a, [i], cor=WH) for i in iy])
        self.play(LaggedStart(*[Create(r) for r in rs], lag_ratio=0.3), run_time=0.6)
        L4b = Lc([(r"\omega^2", VEL), "/", ("k^2", LIM), "=", FT_, "/", mu_, r"\Rightarrow ", om_, "/", k_, "=", RZ([FT_, "/", mu_]), "=", v_], LINS43[4])
        self.escs(L4b, rmax=1.4)
        self.degrau("B4-3.4", "−ω²y = (F_T/μ)(−k²y) · ω²/k² = F_T/μ ⇒ ω/k = √(F_T/μ) = v")
        # B4-3.5 · velocidade da conta ≪ velocidade da onda
        self.b()
        L5 = Lc([(r"v_{y,\mathrm{m\acute{a}x}}", VEL), "=", om_, A_, r"=\pi\cdot 0{,}050=0{,}16\,\mathrm{m/s}\ll ", v_, r"=1{,}0\,\mathrm{m/s}"], LINS43[5])
        nt = leg("VELOCIDADE DA CONTA ≠ VELOCIDADE DA ONDA", COLX, -2.7, op=0.9)
        self.escs(L5, rmax=1.4, reserva=2.4)
        self.rotulos(nt, ritmo=0.4)
        self.degrau("B4-3.5", "v_y,máx = ωA = π·0,050 = 0,16 m/s ≪ v = 1,0 m/s")
        self.marca_fim("21_B4-3_senoide_mhs")
        self.fecha_ancora(keep=())

    # ═══════════════════ B4-4 · O SINAL NO POÇO DA MINA (alvo 22) ═══════════════════
    def b44(self):
        self.an("B4-4")
        t0 = self.tc()
        YT, YB, XC = 3.0, -2.25, -4.5          # v3: poço, viga e mão em múltiplos de 0,25 u (N2)
        LU = YT - YB
        LAMU = LU / 1.81

        def xs_corda(ys):
            ys = np.asarray(ys, float)
            s = YT - ys
            env = ss(s / 0.35) * ss((LU - s) / 0.25)
            ph = 2 * math.pi * (s / LAMU) + 2 * math.pi * 0.25 * (self.tc() - t0)
            return XC + 0.35 * env * np.sin(ph)
        yy = np.linspace(YT, YB, 400)
        poco = Rectangle(width=2.0, height=6.25).set_stroke(GEO, 1.6).set_fill("#0A1A22", 1).move_to(P3(-4.5, -0.125))
        viga = seg((-6.25, YT), (-2.75, YT), GEO, 3.0)
        fio = VMobject().set_stroke(STEEL, 2.4)
        fio.add_updater(lambda m: m.set_points_as_corners([P3(x, y) for x, y in zip(xs_corda(yy), yy)]))
        fio.update()
        cx = Rectangle(width=0.9, height=0.8).set_fill(BLOCO, 1).set_stroke(MAS, 2.0).move_to(P3(XC, -2.75))
        rcx = rot_m([(r"20{,}0\,\mathrm{kg}", MAS)], XC, -2.83, size=21, ha="center")
        mao = mao_box(XC + 0.75, -2.0)

        def up_mao(m):
            y_m = -2.0
            xm = float(xs_corda(np.array([y_m]))[0])
            m.shift(P3(xm + 0.34, y_m) - m.get_center())
        mao.add_updater(up_mao)
        up_mao(mao)
        # B4-4.p1 · poço, corda e caixa (1ª frase: o título vem junto)
        self.b()
        self.titulo(TITULOS["B4-4"], rt=1.2, extra=(DrawBorderThenFill(poco), Create(viga)))
        self.play(Create(fio), DrawBorderThenFill(cx), run_time=0.9)
        self.add(fio)
        self.play(FadeIn(mao), run_time=0.4)
        c80 = chave_v(-5.75, YB, YT, GEO, lado=-1)
        r80 = rot_m([(r"80{,}0\,\mathrm{m}", GEO)], -5.95, 0.3, size=20, ha="right")
        rmc = rot_m([(r"m_{\mathrm{corda}}=2{,}00\,\mathrm{kg}", MAS)], -2.5, -0.6, size=20)
        rf = rot_m([fv_, (r"=2{,}00\,\mathrm{Hz}", WH)], -2.5, -1.3, size=20)
        self.play(Create(c80), run_time=0.5)
        self.rotulos(rcx, r80, rmc, rf, ritmo=0.4)
        # B4-4.1 · F_T = m_caixa g
        self.b()
        L1 = Lc([FT_, "=", (r"m_{\mathrm{caixa}}", MAS), r"\,", ("g", ACC), r"=20{,}0\cdot 9{,}80=196\,\mathrm{N}"], LIN[0])
        self.voaA(L1, [rcx], nota="20,0 da caixa")
        self.degrau("B4-4.1", "F_T = m_caixa g = 20,0·9,80 = 196 N")
        # B4-4.2 · μ = m/L
        self.b()
        L2 = Lc([mu_, r"=2{,}00/80{,}0=0{,}0250\,\mathrm{kg/m}"], LIN[1])
        self.voaA(L2, [rmc, r80], nota="2,00 e 80,0 do desenho")
        self.degrau("B4-4.2", "μ = 2,00/80,0 = 0,0250 kg/m")
        # B4-4.3
        self.b()
        L3 = Lc([v_, "=", RZ([(r"196/0{,}0250", WH)]), "=", RZ([("7840", WH)]), r"=88{,}5\,\mathrm{m/s}"], LIN[2])
        self.escs(L3, rmax=1.6)
        self.degrau("B4-4.3", "v = √(196/0,0250) = √7840 = 88,5 m/s")
        # B4-4.4 · λ (chave lima ao lado do poço)
        self.b()
        cl = chave_v(-2.75, YT - LAMU, YT, LIM, lado=1)
        rl = rot_m([la_, (r"=44{,}3\,\mathrm{m}", WH)], -2.45, YT - LAMU / 2 - 0.08, size=20)
        self.play(Create(cl), run_time=0.5)
        self.rotulos(rl, ritmo=0.4)
        L4 = Lc([la_, "=", v_, "/", fv_, r"=88{,}5/2{,}00=44{,}3\,\mathrm{m}"], LIN[3])
        self.escs(L4, rmax=1.6)
        self.degrau("B4-4.4", "λ = v/f = 88,5/2,00 = 44,3 m")
        # B4-4.5
        self.b()
        L5 = Lc([r"80{,}0/44{,}3=1{,}81", ("@  COMPRIMENTOS DE ONDA", WH)], LIN[4])
        self.escs(L5, rmax=1.6)
        self.degrau("B4-4.5", "80,0/44,3 = 1,81 comprimentos de onda")
        self.marca_fim("22_B4-4_mina")
        self.fecha_ancora(keep=())
