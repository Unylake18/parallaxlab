"""yt_0083 · PB3 = B3-1 a mola do meio é um motor · B3-2 noventa graus atrás · B3-3 a fase vira · B3-4 mola mais fraca,
troca mais lenta · B3-5 só passa tudo no mesmo ritmo (alvos 14–18, v3: palco vivo, escalas mínimas, sem reinício)."""
from p83 import *  # noqa: F401,F403

MEIO = r"\frac{1}{2}"
P_ = ("P", POT)
PM_ = (r"\langle P\rangle", POT)


def tx_larg(s, x, y, cor, larg, size=17, **k):
    """Texto centrado que cabe em `larg` u (encolhe se passar, sem ficar abaixo de ~16 px)."""
    t = tx(s, x, y, size=size, cor=cor, **k)
    if t.width > larg:
        t.scale(larg / t.width)
    t._coluna = False
    return t


class PB3(C83):
    ANTES = TITULOS["B2-3"]

    def corpo(self):
        self.b31()
        self.b32()
        self.b33()
        self.b34()
        self.b35()

    # ═══════════════════ B3-1 · A MOLA DO MEIO É UM MOTOR (alvo 14) ═══════════════════
    def b31(self):
        self.an("B3-1")
        mov, bc = self.bancada(1.0, 6.0, 0.0, nome="B3-1 bancada viva")
        bc.al.set_value(0.0)
        bc.atualiza()
        self.add(bc)
        # P₂(t) = F₂ v₂ sob a bancada, por cursor (rola depois de 14 s); 15 mW ↔ 0,9 u
        pn = PainelT(-7.0, -2.0, 1.0, cmu=15.0 / 0.9, st=0.5, L_=7.0, roty=(("P_2", POT), (r"\,\mathrm{(mW)}", DIM)), marcas=((15, "15"), (-15, "−15")))
        cP = pn.curva(lambda t: KAP * (mov.f1(t) - mov.f2(t)) * mov.ig.v2(t) / 10.0, mov.tau, POT, w=2.8, n=800)
        cur = pn.cursor(mov.tau)
        nota = tx("P₂ POSITIVA: O BLOCO 1 ENTREGA ENERGIA AO BLOCO 2", -3.5, -3.4, size=17, cor=DIM, minimo=17.0)
        nota._coluna = False
        nota2 = tx("O MOTOR DO BLOCO 2 É O BLOCO 1", -3.5, -0.3, size=17, cor=DIM, minimo=17.0)
        nota2._coluna = False
        self.add(cP, cur)
        mov.solta(Exato(nome="B3-1 exato 6/0"))
        self.palco("B3-1 P2", self.t, self.t, 999.0, self.alvo / FPS - self.t)
        self.titulo(TITULOS["B3-1"], rt=0.6, extra=(bc.al.animate.set_value(1.0), *E(pn, ritmo=0.3)))
        self.pena(*bc.rots, ritmo=0.4)
        self.pena(nota, ritmo=0.5)

        # Gatilho 0 (B3-1.1): F₂ = κ(x₁ − x₂) (κ voa da mola do meio)
        self.b()
        P0 = [F2_, "=", K_, "(", x1_, "-", x2_, ")"]
        l0 = col(0, P0)
        self.voa_esc(l0, [(bc.lkap, I(P0, 2))], nota="κ da mola do meio")
        self.pena(nota2, ritmo=0.4)
        self.degrau("B3-1.1", "F₂ = κ(x₁ − x₂)")
        # Gatilho 1 (B3-1.2)
        self.b()
        self.esc(col(1, [P_, "=", ("F", FC), ("v", VEL)]), rmax=4.0)
        self.degrau("B3-1.2", "P = F v")

        # Gatilho 2 (B3-1.p1): as duas setas no bloco 2 (força azul em y = 0,55; velocidade violeta em y = 2,3), 1 u no máximo
        self.b()
        gF, gV = ValueTracker(0.0), ValueTracker(0.0)
        fF = lambda: (mov.d1() - mov.d2()) / A_CM * gF.get_value()
        fV = lambda: float(mov.ig.v2(mov.tau())) / (A_CM * WB) * gV.get_value()
        sF = seta_viva_x(bc.xb2, 0.55, fF, FC, w=3.4, ponta=0.2, larg=0.17)
        sV = seta_viva_x(bc.xb2, 2.3, fV, VEL, w=3.4, ponta=0.2, larg=0.17)
        rF = Fm([F2_], size=26, caneta=False)
        rV = Fm([v2_], size=26, caneta=False)
        rF.add_updater(lambda m: m.move_to(P3(bc.xb2() + fF() + 0.32 * (1 if fF() >= 0 else -1), 0.55)).set_opacity(min(1.0, 4 * abs(fF()))))
        rV.add_updater(lambda m: m.move_to(P3(bc.xb2() + fV() + 0.32 * (1 if fV() >= 0 else -1), 2.3)).set_opacity(min(1.0, 4 * abs(fV()))))
        for r_ in (rF, rV):
            r_._coluna = False
        self.add(sF, sV, rF, rV)
        self.play(gF.animate.set_value(1.0), gV.animate.set_value(1.0), run_time=0.9)
        self.degrau("B3-1.p1", "setas F₂ (azul) e v₂ (violeta) no bloco 2")
        # Gatilho 3 (B3-1.3)
        self.b()
        self.esc(col(2, [("P_2", POT), "=", F2_, v2_, "=", K_, x1_, v2_, "-", K_, x2_, v2_]), rmax=4.0)
        self.degrau("B3-1.3", "P₂ = F₂ v₂ = κx₁v₂ − κx₂v₂")
        # Gatilho 4 (B3-1.4): duas sublinhas
        self.b()
        self.escs(col(3, [K_, x2_, v2_, "=", r"\frac{d}{dt}", "(", MEIO, K_, ("x_2^2", X2), ")"]),
                  col(4, [("@SÓ ENCHE E ESVAZIA A MOLA", DIM)]))
        self.degrau("B3-1.4", "κx₂v₂ = d/dt(½κx₂²): só enche e esvazia a mola")
        # Gatilho 5 (B3-1.5)
        self.b()
        self.esc(col(5, ["@COM O", "E_i", "@DE ANTES:", r"dE_2/dt", "=", K_, x1_, v2_, ("@(EXATO)", TURQ)]), rmax=4.0)
        self.degrau("B3-1.5", "com o Eᵢ de antes: dE₂/dt = κ x₁ v₂ (exato)")
        self.fim_ancora("14_B3-1_mola_motor")

    # ═══════════════════ B3-2 · NOVENTA GRAUS ATRÁS (alvo 15) ═══════════════════
    def b32(self):
        self.an("B3-2")
        st = 2.0
        ig = Exato(nome="B3-2 exato")
        rel = Rel(self, tmax=3.05)
        mov, bc = self.bancada(2.0, 6.0, 0.0, nome="B3-2 bancada 0,6×", ox=-3.0, s=0.6, rot=False, num=False)
        bc.al.set_value(0.0)
        bc.atualiza()
        self.add(bc)
        cmu1 = 6.0 / 0.9
        p1 = PainelPag(-7.0, -0.6, 1.1, st=st, cmu=cmu1, L_=6.2, pag=99.0)
        sv = 0.6 / (WB * 6.0 * math.sin(DW * 3.0 / 2))      # u por cm/s (v₂ no fim da janela ≈ 0,6 u)
        p2 = PainelPag(-7.0, -2.75, 0.8, st=st, L_=6.2, pag=99.0)
        rx = linha([x1_, "@,", x2_], size=26, tsize=17.5)
        poe_em(rx, -6.85, 0.55, "left")
        rv = Fm([v2_], size=26, caneta=False).move_to(P3(-6.72, -1.85))
        c1 = p1.curva(ig.x1, rel, X1, w=3.2)
        c2 = p1.curva(ig.x2, rel, X2, w=3.2)
        cv = p2.curva(ig.v2, rel, VEL, w=3.2, sy=sv)
        cur = cursor_v(p1.xt, rel, -3.55, 0.55)
        for r_ in (rx, rv):
            r_._coluna = False
        # setas F₂ e v₂ da bancada (sempre para o mesmo lado no começo do movimento)
        fF = lambda: (mov.d1() - mov.d2()) / A_CM
        fV = lambda: float(mov.ig.v2(mov.tau())) / (A_CM * WB) if mov.ig is not None else 0.0
        sF = seta_viva_x(bc.xb2, 2.7, fF, FC, w=3.2, ponta=0.18, larg=0.16)
        sV = seta_viva_x(bc.xb2, 3.05, fV, VEL, w=3.2, ponta=0.18, larg=0.16)
        rF2 = Fm([F2_], size=24, caneta=False)
        rV2 = Fm([v2_], size=24, caneta=False)
        rF2.add_updater(lambda m: m.move_to(P3(bc.xb2() + fF() + 0.32 * (1 if fF() >= 0 else -1), 2.7)).set_opacity(min(1.0, 4 * abs(fF()))))
        rV2.add_updater(lambda m: m.move_to(P3(bc.xb2() + fV() + 0.32 * (1 if fV() >= 0 else -1), 3.05)).set_opacity(min(1.0, 4 * abs(fV()))))
        for r_ in (rF2, rV2):
            r_._coluna = False
        rot_m = tx_larg("FORÇA E VELOCIDADE NO MESMO SENTIDO", -5.2, 1.5, DIM, 4.3, size=17, minimo=17.0)
        # a bancada solta e os gráficos nascem juntos no título
        rel.liga()
        mov.solta(Exato(nome="B3-2 bancada 0,6× exato"))
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} painel de três ciclos 0 → 3 s (1×)")
        self.palco("B3-2 x1/x2/v2", self.t, self.t, 99.0, 3.05)
        self.add(c1, c2, cv, cur, sF, sV, rF2, rV2)
        self.titulo(TITULOS["B3-2"], rt=0.6, extra=(bc.al.animate.set_value(1.0), *E(p1, p2, ritmo=0.3)))
        self.pena(rx, rv, ritmo=0.4)

        # Gatilho 0 (B3-2.1)
        self.b()
        self.pena(rot_m, ritmo=0.4)
        self.esc(col(0, [x1_, r"\propto", *W(r"\cos \bar{\omega}t"), r",\quad", x2_, r"\propto", *W(r"\mathrm{sen}\,\bar{\omega}t=\cos(\bar{\omega}t-90^\circ)")]), rmax=4.0)
        self.degrau("B3-2.1", "x₁ ∝ cos ω̄t, x₂ ∝ sen ω̄t = cos(ω̄t − 90°)")
        # Gatilho 1 (B3-2.2)
        self.b()
        self.esc(col(1, [v2_, r"\propto", *W(r"\cos \bar{\omega}t"), "@: EM FASE COM", x1_]), rmax=4.0)
        self.degrau("B3-2.2", "v₂ ∝ cos ω̄t: em fase com x₁")

        # Gatilho 2 (B3-2.p1): fios âmbar nos picos de x₁ a partir do segundo + seta 90°
        self.b()
        fios = VGroup()
        for n in (1, 2):
            tp_ = n * 2 * math.pi / WB
            fios.add(Line(P3(-7 + tp_ * st, -3.55), P3(-7 + tp_ * st, 0.4), stroke_width=2.0, color=ANG).set_stroke(opacity=0.85))
        t1 = 2 * math.pi / WB
        t2 = t1 + math.pi / 2 / WB
        s90 = SetaF((-7 + t1 * st, 0.48), (-7 + t2 * st, 0.48), ANG, w=2.6, ponta=0.14, larg=0.13)
        r90 = tx("90°", -7 + (t1 + 0.2) * st, 0.78, size=17, cor=ANG, minimo=17.0)
        r90._coluna = False
        self.play(*[Create(f_) for f_ in fios], Create(s90), run_time=0.8)
        self.pena(r90, ritmo=0.4)
        self.degrau("B3-2.p1", "fios âmbar nos picos de x₁ (2º e 3º) e seta 90°")
        # Gatilho 3 (B3-2.3): duas sublinhas
        self.b()
        l3b = col(3, ["=", MEIO, K_, wb_, A1_, A2_, r">0"], x=COLX + SUB)
        self.escs(col(2, [r"\langle", K_, x1_, v2_, r"\rangle", "=", K_, wb_, A1_, A2_, r"\langle\cos^2\rangle"]), l3b)
        self.degrau("B3-2.3", "⟨κx₁v₂⟩ = κω̄A₁A₂⟨cos²⟩ = ½κω̄A₁A₂ > 0")
        # Gatilho 4 (B3-2.4)
        self.b()
        self.esc(col(4, "FORÇA EM FASE COM A VELOCIDADE: SÓ DEPOSITA"), rmax=4.0)
        self.degrau("B3-2.4", "força em fase com a velocidade: só deposita")
        self.fim_ancora("15_B3-2_noventa_graus")

    # ═══════════════════ B3-3 · A FASE VIRA E A ENERGIA VOLTA (alvo 16) ═══════════════════
    def b33(self):
        self.an("B3-3")
        ig = Exato(nome="B3-3 exato")
        rel = Rel(self)
        ys1, ys2 = 1.9, 0.6
        q1 = PainelPag(-7.0, ys1, 0.45, cmu=6.0 / 0.45, pag=TV, rot_x=None)
        q2 = PainelPag(-7.0, ys2, 0.45, cmu=6.0 / 0.45, pag=TV, rot_x=None)
        r1 = Fm([x1_], size=24, caneta=False).move_to(P3(-7.42, ys1))
        r2 = Fm([x2_], size=24, caneta=False).move_to(P3(-7.42, ys2))
        Pmax = 0.25 * KAP * WB * (A_CM / 100) ** 2
        sP = 1.1 / Pmax
        pp = PainelPag(-7.0, -1.6, 1.3, pag=TV)
        rP = Fm([PM_], size=26, caneta=False).move_to(P3(-6.55, -0.1))
        fP = lambda t: Pmax * np.sin(DW * np.asarray(t))
        c1 = q1.curva(ig.x1, rel, X1, w=2.4)
        c2 = q2.curva(ig.x2, rel, X2, w=2.4)
        e1 = env_pag(q1, lambda t: A_CM * np.cos(DW * np.asarray(t) / 2), rel, X1, sinal=True, w=1.5)
        e2 = env_pag(q2, lambda t: A_CM * np.sin(DW * np.asarray(t) / 2), rel, X2, sinal=True, w=1.5)
        cP = pp.curva(fP, rel, POT, w=3.6, sy=sP)
        aP = pp.area(lambda t: 0 * np.asarray(t), lambda t: fP(t) * sP, rel, POT, op=0.15)
        cur = cursor_v(q1.xt, rel, -2.9, 2.4)
        for r_ in (r1, r2, rP):
            r_._coluna = False
        # os eixos nascem com a 1ª curva: o tempo corre em câmera lenta desde o título, de modo que o zero da envoltória
        # (6,65 s) caia no gatilho B3-3.p1 (a página de 13,3 s nunca reinicia dentro da âncora)
        g_p1 = self.tb(3)
        self.add(e1, e2, c1, c2, aP, cP, cur)
        taxa = TP / max(14.0, g_p1 - self.t - 0.3)
        rel.liga(taxa=taxa)
        self.t_rel33 = self.t
        self.palco("B3-3 x1/x2/P", self.t, self.t, TV, taxa * (self.alvo / FPS - self.t))
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} painéis x₁, x₂, ⟨P⟩ em câmera lenta (taxa {taxa:.3f}); zero da envoltória no B3-3.p1")
        # Gatilho 0 (B3-3.1): é a 1ª frase da âncora: o gatilho vem antes do título
        self.b()
        self.titulo(TITULOS["B3-3"], rt=0.45, extra=(*E(q1, q2, pp, ritmo=0.3),))
        self.pena(r1, r2, rP, ritmo=0.3)
        fa = tx_larg("ANTES: O 2 ESTÁ 90° ATRÁS DO 1", -5.25, 2.85, ANG, 3.5, size=17, minimo=16.0)
        self.pena(fa, ritmo=0.5)
        self.esc(col(0, [A1_, A2_, "=", ("A^2", X), *W(r"\cos(\Delta\omega t/2)\,\mathrm{sen}(\Delta\omega t/2)"), "=", MEIO, ("A^2", X),
                          *W(r"\mathrm{sen}\,\Delta\omega t")]), reserva=0.3, rmax=4.0)
        self.degrau("B3-3.1", "A₁A₂ = A² cos sen = ½A² sen Δωt")
        # Gatilho 1 (B3-3.2): ⟨P⟩ ≈ ¼ κ ω̄ A² sen Δωt
        self.b()
        self.l332 = col(1, [PM_, r"\approx", r"\frac{1}{4}", K_, wb_, ("A^2", X), *W(r"\mathrm{sen}\,\Delta\omega t")])
        self.esc(self.l332, reserva=0.6, rmax=4.0)
        d12 = tx("DO 1 PARA O 2", -5.34, -2.05, size=14, cor=POT)
        d12._coluna = False
        self.pena(d12, ritmo=0.4)
        self.degrau("B3-3.2", "⟨P⟩ ≈ ¼ κω̄A² sen Δωt")
        # Gatilho 2 (B3-3.3)
        self.b()
        self.esc(col(2, ["@DEPOIS DA PASSAGEM,", (r"A_1<0", X), ("@: AGORA O 1 ESTÁ 90° ATRÁS", ANG)]), rmax=4.0)
        self.degrau("B3-3.3", "depois da passagem A₁ < 0: o 1 fica 90° atrás")
        # Gatilho 3 (B3-3.p1): passou do zero — tracejado âmbar em 6,65 s e a faixa DEPOIS
        self.b()
        tl_p1 = q1.loc(rel())[1]
        tz = DashedLine(P3(-7 + TP * 0.5, -2.9), P3(-7 + TP * 0.5, 2.4), dash_length=0.1, dashed_ratio=0.5, stroke_width=2.0, color=ANG)
        fd = tx_larg("DEPOIS: O 1 ESTÁ 90° ATRÁS DO 2", -1.75, 2.85, ANG, 3.5, size=17, minimo=16.0)
        self.play(Create(tz), run_time=0.5)
        self.pena(fd, ritmo=0.5)
        self.degrau("B3-3.p1", f"zero da envoltória em 6,65 s (τ local no gatilho = {tl_p1:.2f} s): agora o 1 está atrás")
        # Gatilho 4 (B3-3.4)
        self.b()
        d21 = tx("DO 2 PARA O 1", -2.0, -1.15, size=14, cor=POT)
        d21._coluna = False
        self.pena(d21, ritmo=0.4)
        self.esc(col(3, [PM_, "<", "0", "@: A ENERGIA VOLTA"]), reserva=4.6, rmax=4.0)
        self.degrau("B3-3.4", "⟨P⟩ < 0: a energia volta")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("16_B3-3_fase_vira")
        self.fecha_ancora(keep=(self.l332,))

    # ═══════════════════ B3-4 · MOLA MAIS FRACA, TROCA MAIS LENTA (alvo 17) ═══════════════════
    def b34(self):
        self.an("B3-4")
        lem = self.l332
        # C1: a linha ⟨P⟩ da coluna (B3-3) continua na coluna (x = 0,6) e desce para a última linha; nunca vai para o palco
        # C2: palco da esquerda: bancada viva + barras + E₂(t) = E sen²(Δωt/2) do 0, eixo de 13,3 s fixo, tangente de 2,4 u correndo
        mov, bc = self.bancada(1.0, 6.0, 0.0, nome="B3-4 bancada viva")
        br = self.barras(bc, mov)
        for x in (bc, br):
            x.al.set_value(0.0)
            x.atualiza()
        self.add(bc, br)
        pn = PainelPag(-7.0, -3.2, 3.1, st=7.0 / TV, L_=7.0, pag=TV, hneg=0.0)
        tau34 = lambda: min(mov.tau(), TV - 0.05)
        fE2 = lambda t: 3.0 * np.sin(DW * np.asarray(t) / 2) ** 2
        cE2 = pn.curva(fE2, tau34, X2, w=3.0, sy=1.0, n=900)
        tg = Line(ORIGIN, RIGHT, stroke_width=3.0, color=ANG)
        tl = tx("dE₂/dt = A POTÊNCIA", -3.5, -0.9, size=17, cor=ANG, minimo=17.0)
        tl._coluna = False

        def up_tg(m):
            tt = tau34()
            if tt < 0.05:
                m.put_start_and_end_on(P3(-7.0, -3.2), P3(-7.0 + 1e-3, -3.2)).set_stroke(ANG, 3.0, 0.0)
                tl.set_opacity(0.0)
                return
            x0 = pn.ox + tt * pn.st
            y0 = pn.oy + float(fE2(tt))
            sl = 3.0 * 0.5 * DW * math.sin(DW * tt) / pn.st
            hx = 1.2 / math.hypot(1.0, sl)
            if x0 + hx > 0.25:
                xa, xb = x0 - 2 * hx, x0
            elif x0 - hx < -7.0:
                xa, xb = x0, x0 + 2 * hx
            else:
                xa, xb = x0 - hx, x0 + hx
            m.put_start_and_end_on(P3(xa, y0 + sl * (xa - x0)), P3(xb, y0 + sl * (xb - x0))).set_stroke(ANG, 3.0, 0.95)
            wl = tl.width
            cy_ = y0 + 0.5 if sl >= 0 else max(pn.oy + 0.25, y0 - 0.5)
            desl = 1.7 if (sl < 0 and y0 - 0.5 < pn.oy + 0.25) else 0.1
            cx_ = min(-0.2 - wl / 2, max(-6.9 + wl / 2, x0 - wl / 2 - desl))
            tl.move_to(P3(cx_, cy_)).set_opacity(1.0)
        tg.add_updater(up_tg)
        up_tg(tg)
        rE2 = Fm([("E_2", X2)], size=26, caneta=False).move_to(P3(-6.7, -0.25))
        rE2._coluna = False
        self.add(cE2, tg, tl)
        # a cena corre em câmera lenta: o cursor chega a 13,3 s no gatilho das três molas (o eixo é fixo, sem reinício)
        mov.rel.taxa = (TV - 0.05) / max(30.0, self.tb(6) - self.t - 0.6)
        mov.solta(Exato(nome="B3-4 exato 6/0"))
        self.palco("B3-4 E2", self.t, self.t, TV, TV - 0.05)
        self.titulo(TITULOS["B3-4"], rt=0.6, extra=(lem.animate.shift(UP * (LIN[7] - LIN[1])), bc.al.animate.set_value(1.0), br.al.animate.set_value(1.0),
                                                     *E(pn, ritmo=0.3)))
        lem._coluna = True
        self.pena(*bc.rots, rE2, ritmo=0.4)

        # Gatilho 0 (B3-4.1): leitura da energia (aproximada)
        self.b()
        self.esc(col(0, ["E_2", r"\approx", "E", *W(r"\,\mathrm{sen}^2(\Delta\omega t/2)"), r"\ \Rightarrow\ ", r"dE_2/dt", "=", MEIO, "E",
                          *W(r"\,\Delta\omega\,\mathrm{sen}\,\Delta\omega t")]), rmax=4.0)
        self.degrau("B3-4.1", "E₂ ≈ E sen²(Δωt/2) ⇒ dE₂/dt = ½ E Δω sen Δωt")
        # Gatilho 1 (B3-4.2): iguala com ⟨P⟩ (o ¼ κ ω̄ A² voa do B3-3.2)
        self.b()
        P1 = [MEIO, "E", dw_, "=", r"\frac{1}{4}", K_, wb_, ("A^2", X), r",\ ", "E", r"\approx", MEIO, m_, (r"\bar{\omega}^2", VEL), ("A^2", X),
              r"\Rightarrow", dw_, r"\approx", K_, "/(", m_, wb_, ")"]
        l1 = col(1, P1)
        n_pm = len(MathTex(r"\langle P\rangle\approx", font_size=M_COL)[0])
        n_q = len(MathTex(r"\frac{1}{4}\kappa\bar{\omega}A^2", font_size=M_COL)[0])
        src = VGroup(*[lem[0][i] for i in range(n_pm, n_pm + n_q)])
        self.voa_esc(l1, [(src, I(P1, 4, 5, 6, 7))], ritmo=self.ritmo_ate(l1, extra_t=1.6, rmax=4.0), nota="¼ κ ω̄ A² do B3-3.2")
        self.play(FadeOut(lem), run_time=0.4)
        self.remove(lem)
        self.degrau("B3-4.2", "½EΔω = ¼κω̄A², E ≈ ½mω̄²A² ⇒ Δω ≈ κ/(mω̄)")
        # Gatilho 2 (B3-4.3): leitura dos modos (exata): o k/m risca
        self.b()
        P2 = [(r"\omega_2^2", VEL), "-", (r"\omega_1^2", VEL), "=", "(", k_, "+", "2", K_, ")/", m_, "-", k_, "/", m_]
        l2 = col(2, P2)
        self.esc(l2, reserva=2.4, rmax=4.0)
        rz = [risco(l2, I(P2, 5), HEAT), risco(l2, I(P2, 11, 12, 13, 14), HEAT)]
        self.play(*[Create(r_) for r_ in rz], run_time=0.6)
        fim2 = Fm(["=", "2", K_, "/", m_])
        poe_em(fim2, l2.get_right()[0] + 0.14, LIN[2] - BASE_DY, "left")
        self.pena(fim2, ritmo=0.6)
        self.degrau("B3-4.3", "ω₂² − ω₁² = (k + 2κ)/m − k/m = 2κ/m (k/m risca)")
        # Gatilho 3 (B3-4.4): duas sublinhas
        self.b()
        P4b = [r"\Rightarrow", dw_, r"\cdot", "2", wb_, "=", "2", K_, "/", m_]
        l4b = col(4, P4b)
        self.escs(col(3, ["(", w2_, "-", w1_, ")(", w2_, "+", w1_, ")", "=", "2", K_, "/", m_]), l4b)
        self.degrau("B3-4.4", "(ω₂ − ω₁)(ω₂ + ω₁) = 2κ/m ⇒ Δω·2ω̄ = 2κ/m")
        # Gatilho 4 (B3-4.5): o 2 corta → Δω = κ/(m ω̄), emoldurado, EXATO
        self.b()
        rz2 = [risco(l4b, I(P4b, 3), HEAT), risco(l4b, I(P4b, 6), HEAT)]
        self.play(*[Create(r_) for r_ in rz2], run_time=0.6)
        l5 = col(5, [dw_, "=", K_, "/(", m_, wb_, ")"], x=COLX + 0.2)
        self.esc(l5, reserva=1.6, rmax=4.0)
        mol = moldura(COLX, LIN[5] - 0.36, l5.get_right()[0] + 0.3, LIN[5] + 0.40)
        ex = tx("EXATO", l5.get_right()[0] + 0.85, LIN[5] - 0.02, size=17, cor=TURQ, minimo=17.0)
        self.play(Create(mol), run_time=0.5)
        self.pena(ex, ritmo=0.4)
        self.l345 = l5
        self.degrau("B3-4.5", "Δω = κ/(mω̄) (exato)")
        # Gatilho 5 (B3-4.6)
        self.b()
        l6 = col(6, [K_, r"=1{,}0:\ ", dw_, r"=1{,}0/(0{,}50\cdot 4{,}24)\approx 0{,}472" + RADS])
        self.esc(l6, reserva=1.0, rmax=4.0)
        ck = check_vec(l6.get_right()[0] + 0.3, LIN[6] - 0.02, s=0.2, cor=TURQ, w=3.2)
        self.play(Create(ck), run_time=0.4)
        self.degrau("B3-4.6", "κ = 1,0: Δω ≈ 0,472 rad/s ✓")

        # still do alvo 17: o palco da esquerda (bancada + barras + E₂(t) com a tangente) logo antes das três molas
        self.ate_t(self.tb() - 0.5)
        self.marca("17_B3-4_mola_fraca_lenta")
        # Gatilho 6 (B3-4.p1): três molas do meio — o palco da esquerda dá lugar às três bancadas (0,6×), que soltam juntas
        self.b()
        velho = [bc, br, pn, cE2, tg, tl, rE2, *bc.rots]
        for m in velho:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in velho], run_time=0.5)
        self.remove(*velho)
        bs = []
        for i, (kp, tps) in enumerate(((0.5, "12,9 s"), (1.0, "6,65 s"), (2.0, "3,49 s"))):
            y = 1.85 - 1.9 * i
            mv, b_ = self.bancada(y, 6.0, 0.0, nome=f"B3-4 κ = {kp}", ox=-3.0, s=0.6, rot=False, num=False, kw=(kp / 1.0) ** 0.5)
            br_ = BarrasE(b_, mv.e1, mv.e2, rot=False)
            rk = linha([K_, "=", (f"{str(kp).replace('.', '{,}')}" + NM, KM)], size=26, caneta=False)
            poe_em(rk, -1.4, y + 0.62, "center")
            rt_ = tx(tps, -1.4, y + 0.12, size=20, cor=VEL)
            for x in (b_, br_):
                x.al.set_value(0.0)
                x.atualiza()
            for t_ in (rk, rt_):
                t_._coluna = False
            bs.append((mv, b_, br_, rk, rt_, kp))
            self.add(b_, br_)
        self.play(*[x.al.animate.set_value(1.0) for _, b_, br_, *_ in bs for x in (b_, br_)], run_time=0.7)
        for mv, *_, kp in bs:
            mv.solta(Exato(kap=kp, nome=f"B3-4 exato κ = {kp}"))
        self.pena(*[b[3] for b in bs], *[b[4] for b in bs], ritmo=0.4)
        self.degrau("B3-4.p1", "três molas do meio: κ = 0,5 / 1,0 / 2,0 N/m (passagens 12,9 / 6,65 / 3,49 s)")
        # Gatilho 7 (B3-4.7)
        self.b()
        self.esc(col(7, ["@ACOPLAMENTO FRACO:", dw_, r"\ll", wb_, "@(AQUI ≈ 11 %)"]), rmax=4.0)
        self.degrau("B3-4.7", "acoplamento fraco: Δω ≪ ω̄ (≈ 11 %)")
        self.ate_t(self.alvo / FPS - 0.5)
        self.fecha_ancora()

    # ═══════════════════ B3-5 · SÓ PASSA TUDO NO MESMO RITMO (alvo 18) ═══════════════════
    def b35(self):
        self.an("B3-5")
        S5, OX5 = 0.9, -0.5
        mA, bA = self.bancada(0.5, 6.0, 0.0, nome="B3-5 0,50/0,50", ox=OX5, s=S5, mlbl=("m_1", "m_2"))
        mB, bB = self.bancada(-2.5, 6.0, 0.0, nome="B3-5 0,50/0,60", ox=OX5, s=S5, mlbl=("m_1", "m_2"))
        igB = Integ(6.0, 0.0, m2=0.60, tmax=200.0, nome="B3-5 RK4 m₂ = 0,60 kg")
        igC = Integ(6.0, 0.0, m2=0.55, tmax=200.0, nome="B3-5 RK4 m₂ = 0,55 kg")
        emaxB = float(igB.e2(igB.T).max())
        emaxC = float(igC.e2(igC.T).max())
        print(f"[dinamica] B3-5 máximo da energia do bloco 2: 0,60 kg = {emaxB * 100:.1f} %; 0,55 kg = {emaxC * 100:.1f} % (RK4, 200 s)")
        brA, brB = BarrasE(bA, mA.e1, mA.e2, rot=False), BarrasE(bB, mB.e1, mB.e2, rot=False)
        for x in (bA, bB, brA, brB):
            x.al.set_value(0.0)
            x.atualiza()
        self.add(bA, bB, brA, brB)
        xc = OX5 + S5 * (-3.5)
        eA = tx("0,50 kg E 0,50 kg", xc, -0.12, size=17, cor=WH, minimo=17.0)
        eB = tx("0,50 kg E 0,50 kg", xc, -3.1, size=17, cor=WH, minimo=17.0)
        eB2 = tx("0,50 kg E 0,60 kg", xc, -3.1, size=17, cor=WH, minimo=17.0)
        sim = tx("SIMULAÇÃO", xc, -3.43, size=17, cor=DIM, minimo=17.0)
        for t_ in (eA, eB, eB2, sim):
            t_._coluna = False
        # as bancadas já se mexem desde o título (o de cima 0,50/0,50 solta no título)
        mA.solta(Exato(nome="B3-5 exato iguais"))
        self.titulo(TITULOS["B3-5"], rt=0.6, extra=[x.al.animate.set_value(1.0) for x in (bA, bB, brA, brB)])
        self.pena(*bA.rots, *bB.rots, ritmo=0.35)
        self.pena(eA, eB, ritmo=0.35)

        # Gatilho 0 (B3-5.1)
        self.b()
        self.esc(col(0, ["@BLOCO 1,", ("m_1", MAS), r"=0{,}50" + KG + ":", RQ("(", k_, "+", K_, ")/", ("m_1", MAS)), r"\approx 4{,}24" + RADS]), rmax=4.0)
        self.degrau("B3-5.1", "ritmo próprio do bloco 1: √((k + κ)/m₁) ≈ 4,24 rad/s")
        # Gatilho 1 (B3-5.p1): troca o bloco 2 de baixo por 0,60 kg (maior, borda mais grossa)
        self.b()
        self.play(bB.m2s.animate.set_value(1.2 ** (1 / 3)), bB.borda2.animate.set_value(1.5), Transform(eB, eB2), run_time=0.9)
        self.degrau("B3-5.p1", "bloco 2 de baixo: 0,60 kg")
        # Gatilho 2 (B3-5.2)
        self.b()
        self.esc(col(1, ["@BLOCO 2,", ("m_2", MAS), r"=0{,}60" + KG + ":", RQ("(", k_, "+", K_, ")/", ("m_2", MAS)), r"\approx 3{,}87" + RADS]), rmax=4.0)
        self.degrau("B3-5.2", "ritmo próprio do bloco 2 (0,60 kg): ≈ 3,87 rad/s")
        # Gatilho 3 (B3-5.p2): solta a de baixo (RK4 com m₂ = 0,60 kg)
        self.b()
        mB.solta(igB)
        self.pena(sim, ritmo=0.4)
        self.degrau("B3-5.p2", "as duas bancadas soltam juntas (baixo pela EDO, RK4)")
        # Gatilho 4 (B3-5.3): passa no máximo 54 % — tracejado branco no máximo
        self.b()
        x2b, y0b, Hb = bB.P(EQ2), bB.piso + 1.05 * S5, 1.15 * S5
        ymx = y0b + 0.035 + (Hb - 0.07) * emaxB
        tr = DashedLine(P3(x2b - 0.38, ymx), P3(x2b + 0.38, ymx), dash_length=0.07, dashed_ratio=0.5, stroke_width=2.0, color=WH)
        r54 = tx(f"{round(emaxB * 100):d} %", x2b + 0.72, ymx, size=17, cor=WH, minimo=17.0)
        r54._coluna = False
        self.play(Create(tr), run_time=0.5)
        self.pena(r54, ritmo=0.4)
        self.esc(col(2, f"PASSA NO MÁXIMO ≈ {round(emaxB * 100):d} %  (0,55 kg: ≈ {round(emaxC * 100):d} %)"), rmax=4.0)
        self.degrau("B3-5.3", f"máximo {emaxB * 100:.1f} % (0,55 kg: {emaxC * 100:.1f} %)")
        # Gatilho 5 (B3-5.4)
        self.b()
        self.esc(col(3, [("@TROCA COMPLETA EXIGE O MESMO RITMO", ANG)]), rmax=4.0)
        self.degrau("B3-5.4", "troca completa exige o mesmo ritmo")
        self.fim_ancora("18_B3-5_mesmo_ritmo")
