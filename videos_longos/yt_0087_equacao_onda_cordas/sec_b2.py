"""yt_0087 · PB2 = B2-1 a mão desenha uma senoide · B2-2 λ e T · B2-3 fonte × meio · B2-4 a fase · B2-5 o varal
(alvos 09–13)."""
from p87 import *  # noqa: F401,F403
from p87 import _casa, _base_y  # noqa: F401

LEG10 = "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×"
OX, OY = -7.0, -2.5          # v3 final: painéis em t com origem em (−7; −2,5)


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


class PB2(C87P):
    ANTES = TITULOS["B1-3"]

    def corpo(self):
        self.b21()
        self.b22()
        self.b23()
        self.b24()
        self.b25()

    # ═══════════════════ B2-1 · A MÃO DESENHA UMA SENOIDE (alvo 09) ═══════════════════
    def b21(self):
        self.an("B2-1")
        rel = Relogio(self, t=-0.5)
        self.rel = rel
        cd = Corda(self, lambda xs, t: seno_mao(xs, t), rel, nome="B2-1")
        self.cd = cd
        lg = leg(LEG10, -7.0, 0.35)
        self.lg = lg
        self.add(cd)
        self.titulo(TITULOS["B2-1"], rt=1.4, extra=(*nasce_corda(cd),))
        # B2-1.1 · a mão começa a bater (relógio em −0,5 s) + painel y × t
        self.b()
        rel.liga(de=-0.5)
        pn = Painel(OX, OY, 6.0, 0.9, rot_x="t", roty=(y_,), marcas=[(i, str(i)) for i in range(1, 7)])
        self.pn = pn
        ca = pn.curva(lambda t: A1 * math.cos(W1 * t), rel, 1.0, 12.0, 6.0, cor=ANG, w=2.8, tmin=-0.5)
        self.ca = ca
        pa = Dot(radius=0.06, color=ANG)
        pa.add_updater(lambda m: m.move_to(ca.ponta()).set_opacity(1.0 if -0.5 < rel() < 6.0 else 0.0))
        cur = pn.cursor(rel, 1.0, 6.0, tmin=-0.5, cor=GEO)
        rm = txt("MÃO (x = 0)", 12.0, ANG, up=False)
        poe_em(rm, OX + 4.6, OY + 1.42, "left")
        rm._mini_cartao = True
        self.add(cur, ca, pa)
        an0 = cd.anel(0.0, ANG)
        self.play(*entra_painel(pn), Create(an0), caneta(pend_txt(lg), ritmo=0.3), run_time=1.0)
        self._reg_pena(lg)
        L1 = Lc([y_, "(0,t)=", A_, r"\cos(", om_, "t)"], LIN[0])
        self.escs(L1, rm, rmax=1.6)
        self.degrau("B2-1.1", "y(0,t) = A cos ωt (mão em MHS desde t = −0,5 s)")
        # B2-1.p1 + B2-1.2 · a conta a 1,0 m (anel violeta) e a 2ª história, atrasada 1,0 s
        self.b()
        an1 = cd.anel(1.0, VEL)
        sh = {"s": None}

        def tau_v():
            return -0.5 if sh["s"] is None else rel() - sh["s"]
        cv = pn.curva(lambda t: 0.0 if t < 0.5 else A1 * math.cos(W1 * (t - 1.0)), tau_v, 1.0, 12.0, 6.0, cor=VEL, w=2.8, tmin=-0.5)
        pv = Dot(radius=0.06, color=VEL)
        pv.add_updater(lambda m: m.move_to(cv.ponta()).set_opacity(1.0 if -0.5 < tau_v() < 6.0 else 0.0))
        cur2 = pn.cursor(tau_v, 1.0, 6.0, tmin=-0.5, cor=GEO)
        rc = txt("CONTA EM x = 1,0 m", 12.0, VEL, up=False)
        poe_em(rc, OX + 4.6, OY + 1.12, "left")
        rc._mini_cartao = True
        self.play(Create(an1), run_time=0.5)
        self.rotulos(rc, ritmo=0.4)
        # a 2ª história começa num instante em que a fase da conta é a do início do gráfico (τ = −0,5 s, mod T)
        dt_ = (1.5 - rel()) % 2.0
        self.ate_t(self.t + dt_)
        sh["s"] = rel() - (-0.5)
        sh["s"] = round(sh["s"] / 2.0) * 2.0
        self.add(cur2, cv, pv)
        print(f"[b21] 2ª história desde t_rel = {rel():.3f} (deslocamento {sh['s']:.1f} s = {sh['s'] / 2:.0f} T)")
        self.ate_t(self.t + 3.7)
        ch = chave_h(OX + 2.0, OX + 3.0, OY + 0.80, GEO, para_baixo=False)
        rch = rot_m([("x/", GEO), v_, (r"=1{,}0\ \mathrm{s}", WH)], OX + 2.5, OY + 1.12, size=20, ha="center")
        self.play(Create(ch), run_time=0.4)
        self.rotulos(rch, ritmo=0.4)
        L2 = Lc([("@ATRASO: ", WH), ("x/", GEO), v_], LIN[1])
        self.voaA(L2, [rch], nota="x/v da chave do painel")
        self.degrau("B2-1.2", "atraso x/v = 1,0 s (chave do painel voa)")
        # B2-1.3 · a conta faz o que a mão fazia em t − x/v
        self.b()
        L3 = Lc([y_, "(x,t)=", A_, r"\cos[", om_, "(t-x/", v_, ")]"], LIN[2])
        self.voaA(L3, [L2], nota="x/v do ATRASO")
        self.degrau("B2-1.3", "y(x,t) = A cos[ω(t − x/v)]")
        # B2-1.4 · distribui o ω (glyph map)
        self.b()
        L4 = Lc(["=", A_, r"\cos(", om_, "t-(", om_, "/", v_, ")x)"], LIN[3])
        self.gmA("B2-1.4 distribui ω", L3, L4, copia=True, rt=1.3)
        self.degrau("B2-1.4", "= A cos(ωt − (ω/v)x)")
        # B2-1.5 · k = ω/v e y = A cos(kx − ωt) (glyph map trocando ω/v por k) + nota cos(−u) = cos u
        self.b()
        L5 = Lc([k_, "=", om_, "/", v_, r"\quad", y_, "=", A_, r"\cos(", k_, "x-", om_, "t)"], LIN[4])
        self.gmA("B2-1.5 ω/v → k", L4, L5, copia=True, rt=1.3)
        nt = rot_m([(r"\cos(-u)=\cos u", GEO)], COLX, -1.15 - 0.06, size=21)
        self.rotulos(nt, ritmo=0.5)
        self.degrau("B2-1.5", "k = ω/v · y = A cos(kx − ωt) · cos(−u) = cos u")
        self.marca_fim("09_B2-1_mao_atraso")
        self.fecha_ancora(keep=(cd, lg, pn, ca, self.h2))

    # ═══════════════════ B2-2 · λ E T (alvo 10) ═══════════════════
    def b22(self):
        self.an("B2-2")
        rel, cd = self.rel, self.cd
        self.titulo(TITULOS["B2-2"], rt=0.6)
        # congela com uma crista na mão (t múltiplo de T)
        tf = math.ceil((rel() + 0.05) / T1) * T1
        self.ate_t(self.t + (tf - rel()))
        self.congela(rel, em=tf)
        # B2-2.1 · λ = 2π/k (chave lima sobre duas cristas; λ voa da chave)
        self.b()
        yk = 1.5 + 0.75 + 0.27
        chl = chave_h(-7.0, -7.0 + 1.5 * 2.0, yk, LIM, para_baixo=False)
        rl = rot_m([la_, (r"=2{,}0\ \mathrm{m}", WH)], -7.0 + 1.5, yk + 0.32, size=22, ha="center")
        self.play(Create(chl), run_time=0.5)
        self.rotulos(rl, ritmo=0.4)
        L1 = Lc([k_, "(x+", la_, ")=", k_, r"x+2\pi\ \Rightarrow\ ", la_, r"=2\pi/", k_], LIN[0])
        self.voaA(L1, [rl], nota="λ da chave")
        self.degrau("B2-2.1", "k(x + λ) = kx + 2π ⇒ λ = 2π/k")
        # B2-2.2 · T = 2π/ω = 1/f (chave violeta no painel)
        self.b()
        cht = chave_h(OX, OX + 2.0, OY + 0.80, VEL, para_baixo=False)
        rt_ = rot_m([T_, (r"=2{,}0\ \mathrm{s}", WH)], OX + 1.0, OY + 1.12, size=22, ha="center")
        self.play(Create(cht), run_time=0.5)
        self.rotulos(rt_, ritmo=0.4)
        L2 = Lc([om_, "(t+", T_, ")=", om_, r"t+2\pi\ \Rightarrow\ ", T_, r"=2\pi/", om_, "=1/", fv_], LIN[1])
        self.voaA(L2, [rt_], nota="T da chave")
        self.degrau("B2-2.2", "ω(t + T) = ωt + 2π ⇒ T = 2π/ω = 1/f")
        # B2-2.3 · v = ω/k = (2π/T)/(2π/λ) → os 2π riscados → = λ/T
        self.b()
        L3a = Lc([v_, "=", om_, "/", k_, r"=(2\pi/", T_, r")/(2\pi/", la_, ")"], LIN[2])
        self.escs(L3a, reserva=4.0, rmax=1.2)
        gl = L3a[0]
        ips = [i for i in range(len(gl)) if _casa(gl[i], r"\pi")]
        i2s = [i - 1 for i in ips]
        rs = VGroup(*[risco(L3a, [a, b]) for a, b in zip(i2s, ips)])
        self.play(LaggedStart(*[Create(r) for r in rs], lag_ratio=0.3), run_time=0.7)
        L3b = Fm(["=", la_, "/", T_])
        L3b.shift(RIGHT * (L3a.get_right()[0] + 0.12 - L3b.get_left()[0]) + UP * (_base_y(L3a) - _base_y(L3b)))
        ila = [i for i in range(len(gl)) if _casa(gl[i], r"\lambda")]
        iT = [i for i in range(len(gl)) if _casa(gl[i], "T")]
        self.escreve(L3b, voos=[(gl[ila[-1]], [1]), (gl[iT[-1]], [3])], ritmo=0.6, nota="λ e T saem do quociente")
        self.degrau("B2-2.3", "v = ω/k = (2π/T)/(2π/λ) = λ/T (2π riscados)")
        # B2-2.4 · v = λ f ✓ (coluna e mini-cartão)
        self.b()
        L4 = Lc([v_, "=", la_, r"\,", fv_], LIN[3])
        self.escs(L4, reserva=2.2, rmax=1.4)
        ck = check_vec(L4.get_right()[0] + 0.45, LIN[3] - 0.02, s=0.24, cor=TURQ, w=3.6)
        mini, nov = card_mini(novos=(0,))
        for m in mini.get_family():
            if hasattr(m, "_tex") or hasattr(m, "_txt"):
                ja_escrita(m)
        self.play(DrawBorderThenFill(mini[0]), *E(*list(mini)[1:], ritmo=0.35), Create(ck), run_time=1.0)
        self.play(Create(nov), run_time=0.5)
        self.degrau("B2-2.4", "v = λ f ✓ (1ª fórmula do cartão)")
        # B2-2.5 · os números da bancada (duas sublinhas)
        self.b()
        L5a = Lc([fv_, r"=0{,}50\,\mathrm{Hz}\ \ ", T_, r"=2{,}0\,\mathrm{s}\ \ ", om_, r"=\pi\,\mathrm{rad/s}"], LIN[4])
        L5b = Lc([la_, r"=1{,}0/0{,}50=2{,}0\,\mathrm{m}\ \ ", k_, r"=\pi\,\mathrm{rad/m}"], LIN[5])
        self.escs(L5a, L5b, reserva=3.5, rmax=1.6)
        self.degrau("B2-2.5", "f = 0,50 Hz · T = 2,0 s · ω = π rad/s · λ = 1,0/0,50 = 2,0 m · k = π rad/m")
        self.wait(0.6)
        self.marca("10_B2-2_lambda_T")
        self.solta(rel)          # v3: descongela logo depois da última linha (a corda anda até o fim da âncora)
        self.fecha_ancora(keep=(cd, self.lg, self.h2), antes=0.5)

    # ═══════════════════ B2-3 · FONTE × MEIO (alvo 11) ═══════════════════
    def b23(self):
        self.an("B2-3")
        rel, cd = self.rel, self.cd
        # a 2ª corda nasce com a mesma mão: a mão dela começa quando a de cima passa pelo meio subindo
        st = {"ti": None}

        def y2(xs, t):
            if st["ti"] is None:
                return np.zeros_like(np.asarray(xs, float))
            return seno_mao(xs, t, k=K1 / 2, v=2.0, t_ini=st["ti"])
        cd2 = Corda(self, y2, rel, yc=-2.0, nome="B2-3b")      # v3: eixo em múltiplo de 0,25 u
        self.add(cd2)
        ti = rel() + ((-0.5 - rel()) % T1)
        if ti - rel() < 1.0:
            ti += T1
        st["ti"] = ti
        self.lg.clear_updaters()
        print(f"[b23] corda de 8,0 N: mão começa em t = {ti:.3f} (fase da de cima: {((ti + 0.5) % 2):.3f})")
        # B2-3.p1 + B2-3.1 (1ª frase da âncora: o título vem junto)
        self.b()
        self.titulo(TITULOS["B2-3"], rt=1.4, extra=(FadeOut(self.lg), *nasce_corda(cd2)))
        self.remove(self.lg)
        ft1 = rot_m([FT_, (r"=2{,}0\,\mathrm{N}", WH)], -0.8, 1.40, size=20)
        ft2 = rot_m([FT_, (r"=8{,}0\,\mathrm{N}", WH)], -0.8, -2.10, size=20)
        lg2 = leg(LEG10 + " · MESMA MÃO: 0,50 Hz", -7.0, -3.1)
        self.rotulos(ft1, ft2, lg2, ritmo=0.35)
        L1 = Lc([FT_, r"=8{,}0\,\mathrm{N}:\ ", v_, "=", RZ([(r"8{,}0/2{,}0", WH)]), r"=2{,}0\,\mathrm{m/s}"], LIN[0])
        self.escs(L1, rmax=1.6)
        self.degrau("B2-3.1", "F_T = 8,0 N: v = √(8,0/2,0) = 2,0 m/s")
        # B2-3.2 · f da mão, λ dobra (chaves lima)
        self.b()
        c1 = chave_h(-7.0, -7.0 + 1.5 * 2.0, 2.5, LIM, para_baixo=False)
        r1 = rot_m([la_, (r"=2{,}0\ \mathrm{m}", WH)], -5.5, 2.83, size=21, ha="center")
        c2 = chave_h(-7.0, -7.0 + 1.5 * 4.0, -1.1, LIM, para_baixo=False)
        r2 = rot_m([la_, (r"=4{,}0\ \mathrm{m}", WH)], -4.0, -0.77, size=21, ha="center")
        self.play(Create(c1), Create(c2), run_time=0.6)
        self.rotulos(r1, r2, ritmo=0.4)
        L2a = Lc([fv_, (r"=0{,}50\,\mathrm{Hz}", WH), ("@ (A MÃO)", GEO)], LIN[1])
        L2b = Lc([la_, r"=2{,}0/0{,}50=4{,}0\,\mathrm{m}"], LIN[2])
        self.escs(L2a, L2b, rmax=1.5)
        self.degrau("B2-3.2", "f = 0,50 Hz (a mão) · λ = 2,0/0,50 = 4,0 m")
        # B2-3.3
        self.b()
        L3 = Lc([fv_, ("@: DA FONTE · ", WH), v_, ("@: DO MEIO · ", WH), la_, "=", v_, "/", fv_], LIN[3])
        self.escs(L3, rmax=1.6)
        self.degrau("B2-3.3", "f: da fonte · v: do meio · λ = v/f")
        self.marca_fim("11_B2-3_fonte_meio")
        self.fecha_ancora(keep=(cd, self.h2))

    # ═══════════════════ B2-4 · A FASE (alvo 12) ═══════════════════
    def b24(self):
        self.an("B2-4")
        rel, cd = self.rel, self.cd
        lg = leg(LEG10, -7.0, -2.6)
        # B2-4.1 · a fase (1ª frase da âncora: o título vem junto)
        self.b()
        L1 = Lc([ph_, "(x,t)=", k_, "x-", om_, "t+", ph0_], LIN[0])
        self.titulo_e(TITULOS["B2-4"], L1, lg)
        self.degrau("B2-4.1", "φ(x,t) = kx − ωt + φ₀")
        # B2-4.2 · marcador âmbar grudado numa crista (fase constante)
        self.b()
        est = {"n": None}

        def xcr():
            t = rel()
            if est["n"] is None or V1 * t - est["n"] * LAM1 > 3.75:
                est["n"] = math.floor((V1 * t - 0.2) / LAM1)
            return V1 * t - est["n"] * LAM1

        def op_cr():
            x = xcr()
            return float(min(1.0, max(0.0, (x - 0.15) / 0.2), max(0.0, (3.75 - x) / 0.2)))
        mk = Dot(radius=0.075, color=ANG)
        sm = SetaF((0, 0), (0.6, 0), ANG, w=2.0, ponta=0.15, larg=0.12)

        def up_mk(m):
            x = xcr()
            p = P3(float(cd.X(x)), 1.5 + 0.75 + 0.25)
            m.move_to(p).set_opacity(op_cr())

        def up_sm(m):
            x = xcr()
            x0 = float(cd.X(x)) + 0.14
            m.poe((x0, 2.5), (x0 + 0.6, 2.5))
            m.set_opacity(op_cr())
        mk.add_updater(up_mk)
        sm.add_updater(up_sm)
        up_mk(mk)
        up_sm(sm)
        self.play(GrowFromCenter(mk), Create(sm), run_time=0.5)
        L2 = Lc([ph_, ("@ = CONST.: ", WH), k_, r"\,dx-", om_, r"\,dt=0"], LIN[1])
        self.escs(L2, rmax=1.6)
        self.degrau("B2-4.2", "φ constante: k dx − ω dt = 0")
        # B2-4.3
        self.b()
        L3 = Lc([("dx/dt=", WH), om_, "/", k_, "=", v_, ("@  VELOCIDADE DE FASE", GEO)], LIN[2])
        self.escs(L3, rmax=1.6)
        self.degrau("B2-4.3", "dx/dt = ω/k = v (velocidade de fase)")
        # B2-4.4 · Δφ = kΔx; anéis em 1, 2, 3 m e as chaves
        self.b()
        ans = [cd.anel(x, ANG) for x in (1.0, 2.0, 3.0)]
        c1 = chave_h(-7.0 + 1.5, -7.0 + 3.0, 0.35, GEO)
        r1 = rot_m([(r"\Delta x=", GEO), la_, (r"/2\to\pi", WH)], -4.75, 0.35 - 0.52, size=20, ha="center")
        c2 = chave_h(-7.0 + 1.5, -7.0 + 4.5, -0.75, GEO)
        r2 = rot_m([(r"\Delta x=", GEO), la_, (r"\to 2\pi", WH)], -4.0, -0.75 - 0.52, size=20, ha="center")
        self.play(*[Create(a_) for a_ in ans], run_time=0.5)
        self.play(Create(c1), run_time=0.4)
        self.rotulos(r1, ritmo=0.35)
        self.play(Create(c2), run_time=0.4)
        self.rotulos(r2, ritmo=0.35)
        L4 = Lc([r"\Delta", ph_, "=", k_, (r"\,\Delta x", GEO)], LIN[3])
        self.escs(L4, rmax=1.6)
        self.degrau("B2-4.4", "Δφ = k Δx: Δx = λ/2 → π · Δx = λ → 2π")
        # B2-4.5
        self.b()
        L5 = Lc([(r"\Delta x=0{,}50\,\mathrm{m}:\ ", GEO), r"\Delta", ph_, r"=\pi\cdot 0{,}50=\pi/2"], LIN[4])
        self.escs(L5, rmax=1.6)
        self.degrau("B2-4.5", "Δx = 0,50 m: Δφ = π · 0,50 = π/2")
        self.marca_fim("12_B2-4_fase")
        self.fecha_ancora(keep=(self.h2,))

    # ═══════════════════ B2-5 · O VARAL (alvo 13) ═══════════════════
    def b25(self):
        self.an("B2-5")
        rel = Relogio(self, t=0.0)
        FV, AV, VV = 2.00, 0.075, 12.0
        LV = VV / FV
        KV, WV = 2 * math.pi / LV, 2 * math.pi * FV
        XA, XB, YV, SXV, SYV = -7.25, -0.75, 2.25, 6.5 / 9.0, 8.0      # v3: postes e eixo em múltiplos de 0,25 u (N2)

        def yv(xs, t):
            return AV * np.cos(KV * np.asarray(xs, float) - WV * t)
        xs = np.linspace(0, 9.0, 700)
        postes = VGroup(seg((XA, -0.25), (XA, 2.75), GEO, 3.0), seg((XB, -0.25), (XB, 2.75), GEO, 3.0))
        fio = VMobject().set_stroke(STEEL, 2.3)
        fio.joint_type = LineJointType.ROUND
        mao = mao_box(XA, YV)
        anel = Circle(radius=0.17).set_stroke(VEL, 2.4).set_fill(opacity=0)
        rep = tracejado((XA, YV), (XB, YV), WH, 1.0, 0.30, dash=0.12)

        def up_v(m):
            t = rel()
            fio.set_points_as_corners([P3(XA + SXV * x, YV + SYV * y) for x, y in zip(xs, yv(xs, t))])
            p = P3(XA - 0.10, YV + SYV * float(yv(0.0, t)))
            mao.shift(p - mao.get_center())
            if getattr(self, "_em_play", False):
                q = int(round(self.tc() * FPS))
                if not self.log_din or self.log_din[-1][1] != q or self.log_din[-1][2] != "B2-5":
                    self.log_din.append((self.lote, q, "B2-5", r4(t, 5), [r4(float(yv(0.0, t)), 6), r4(float(yv(3.0, t)), 6)], [], [], None))
        varal = VGroup(rep, fio, mao)
        varal.add_updater(up_v)
        anel.add_updater(lambda m: m.move_to(P3(XA + SXV * 3.0, YV + SYV * float(yv(3.0, rel())))))
        rel.liga(de=0.0)
        up_v(varal)
        # B2-5.p1 · o varal entra (1ª frase da âncora)
        self.b()
        rots = rot_m([fv_, (r"=2{,}00\,\mathrm{Hz}\quad", WH), A_, (r"=7{,}5\,\mathrm{cm}\quad", WH), v_, (r"=12{,}0\,\mathrm{m/s}", WH)], -7.0, 0.30, size=21)
        self.add(varal)
        self.titulo(TITULOS["B2-5"], rt=1.0, extra=(Create(postes), Create(fio), FadeIn(mao)))
        self.rotulos(rots, ritmo=0.5)
        self.ate_t(self.tb() - 0.2)
        # B2-5.1 · λ = v/f (v e f voam dos rótulos)
        self.b()
        L1 = Lc([la_, "=", v_, "/", fv_, r"=12{,}0/2{,}00=6{,}00\,\mathrm{m}"], LIN[0])
        self.voaA(L1, [rots], nota="v e f do varal", faixa=(0, 5))
        self.degrau("B2-5.1", "λ = v/f = 12,0/2,00 = 6,00 m")
        # B2-5.2 · k e ω
        self.b()
        L2a = Lc([k_, r"=2\pi/6{,}00=1{,}05\,\mathrm{rad/m}"], LIN[1])
        L2b = Lc([om_, r"=2\pi\cdot 2{,}00=12{,}6\,\mathrm{rad/s}"], LIN[2])
        self.escs(L2a, L2b, rmax=1.5)
        self.degrau("B2-5.2", "k = 2π/6,00 = 1,05 rad/m · ω = 2π · 2,00 = 12,6 rad/s")
        # B2-5.3 · a função montada
        self.b()
        L3 = Lc([y_, r"=0{,}075\cos(1{,}05\,x-12{,}6\,t)"], LIN[3])
        self.escs(L3, rmax=1.6)
        self.degrau("B2-5.3", "y = 0,075 cos(1,05x − 12,6t)")
        # B2-5.4 · a conta a 3,00 m = λ/2: kx = π (anel, chave e o painel das duas histórias)
        self.b()
        ch = chave_h(XA, XA + SXV * 3.0, 1.2, GEO)
        rch = rot_m([(r"x=3{,}00\,\mathrm{m}", GEO)], XA + SXV * 1.5, 1.2 - 0.52, size=20, ha="center")
        self.play(Create(anel), Create(ch), run_time=0.5)
        self.rotulos(rch, ritmo=0.35)
        L4 = Lc([r"x=3{,}00\,\mathrm{m}=", la_, r"/2\ \Rightarrow\ ", k_, r"x=(2\pi/6{,}00)\cdot 3{,}00=\pi"], LIN[4])
        self.escs(L4, rmax=1.5)
        self.degrau("B2-5.4", "x = 3,00 m = λ/2 ⇒ kx = (2π/6,00)·3,00 = π")
        # B2-5.5 · y = −0,075 cos(12,6 t): o painel mostra as duas histórias em oposição
        self.b()
        pn = Painel(OX, OY, 6.0, 0.8, rot_x="t", roty=(y_,), marcas=[(1, "T/2"), (2, "T"), (3, "3T/2"), (4, "2T"), (5, "5T/2")])
        t0p = self.tc()

        def tau():
            return min(6.0, (self.tc() - t0p) / 0.9)
        ca = pn.curva(lambda u: 0.6 * math.cos(math.pi * u), tau, 1.0, 1.0, 6.0, cor=ANG, w=2.6)
        cb = pn.curva(lambda u: -0.6 * math.cos(math.pi * u), tau, 1.0, 1.0, 6.0, cor=VEL, w=2.6)
        r1 = txt("MÃO", 12.0, ANG, up=False)
        poe_em(r1, OX + 4.5, OY + 1.0, "left")
        r2 = txt("x = 3,00 m", 12.0, VEL, up=False)
        poe_em(r2, OX + 5.2, OY + 1.0, "left")
        for r_ in (r1, r2):
            r_._mini_cartao = True
        self.play(*entra_painel(pn), run_time=0.8)
        self.add(ca, cb)
        self.rotulos(r1, r2, ritmo=0.35)
        L5a = Lc([y_, r"=0{,}075\cos(\pi-12{,}6\,t)"], LIN[5])
        L5b = Lc([r"\ \ =-0{,}075\cos(12{,}6\,t)"], LIN[6])
        self.escs(L5a, L5b, rmax=1.6)
        self.degrau("B2-5.5", "y = 0,075 cos(π − 12,6t) = −0,075 cos(12,6t)")
        self.marca_fim("13_B2-5_varal")
        self.fecha_ancora(keep=())
