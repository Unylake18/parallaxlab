"""yt_0082 · PB1 = B1-1 montagem · B1-2 forças no bloco 1 · B1-3 forças no bloco 2 e o sistema · B1-4 acopladas (alvos 06–09)."""
from p82 import *  # noqa: F401,F403

# linhas da conta (peças)
P21 = [F_(r"F_{\mathrm{esq}}"), "=", "-", k_, r"\,", x1_]
P23 = [F_(r"F_{\mathrm{meio}}"), "=", "+", K_, r"\,", "(", x2_, "-", x1_, ")"]
P24 = [m_, r"\,", a1_, "=", "-", k_, r"\,", x1_, "+", K_, r"\,", "(", x2_, "-", x1_, ")"]
P31 = [F_(r"F_{\mathrm{meio}}"), "=", "-", K_, r"\,", "(", x2_, "-", x1_, ")"]
P32 = [F_(r"F_{\mathrm{dir}}"), "=", "-", k_, r"\,", x2_]
P33 = [m_, r"\,", a2_, "=", "-", k_, r"\,", x2_, "-", K_, r"\,", "(", x2_, "-", x1_, ")"]
YB4 = [2.5, 1.75, 1.0, 0.3, -0.4, -1.15, -1.9]


class PB1(C82):
    def corpo(self):
        self.b11()
        self.b12()
        self.b13()
        self.b14()

    # ═══════════════════ B1-1 · A MONTAGEM (alvo 06) ═══════════════════
    def b11(self):
        self.an("B1-1")
        mov, bc = self.bancada(1.0, 0.0, 0.0, nome="B1 bancada")
        self.mov, self.bc = mov, bc
        bc.al.set_value(0.0)
        bc.atualiza()
        self.add(bc)
        self.titulo(TITULOS["B1-1"], rt=0.7, extra=(bc.al.animate.set_value(1.0),))
        self.pena(*bc.rots, ritmo=0.5)
        # a ficha de valores entra quando a fala diz os números (m, k, κ voam dos rótulos)
        self.gat("Os números da nossa bancada são estes")
        PV = [m_, "=", r"0{,}50" + KG, r"\quad\cdot\quad", k_, "=", r"8{,}0" + NM, r"\quad\cdot\quad", K_, "=", r"12" + NM]
        ficha = Fm(PV, size=27)
        poe_em(ficha, -3.5, -0.4 - 0.1, "center")
        ficha._coluna = False
        self.escreve(ficha, voos=[(bc.lm1, I(PV, 0)), (bc.lk1, I(PV, 4)), (bc.lkap, I(PV, 8))], ritmo=0.9, nota="m, k, κ da bancada")
        self.ficha = ficha

        # Gatilho 0 (B1-1.1)
        self.b()
        l1 = col(0, [x1_, ",", r"\ ", x2_, "@: DESLOCAMENTOS A PARTIR DO EQUILÍBRIO"])
        e1 = rot([x1_, "=", "0"], EQ1, 0.46, size=24)
        e2 = rot([x2_, "=", "0"], EQ2, 0.46, size=24)
        for e in (e1, e2):
            e._coluna = False
        self.pena(e1, e2, ritmo=0.5)
        self.esc(l1)

        # Gatilho 1 (B1-1.p1): congela um instante: x₁ = 3 cm, x₂ = 6 cm
        self.b()
        g = ValueTracker(0.0)
        s1 = SetaViva(lambda: ((EQ1, 2.55), (EQ1 + mov.v1.get_value() / U_CM, 2.55)), X1, w=3.2, ponta=0.15, larg=0.14, minimo=0.02)
        s2 = SetaViva(lambda: ((EQ2, 2.55), (EQ2 + mov.v2.get_value() / U_CM, 2.55)), X2, w=3.2, ponta=0.15, larg=0.14, minimo=0.02)
        self.add(s1, s2)
        self.play(*mov.leva(3.0, 6.0, rt=1.4), run_time=1.4)
        r1 = rot([x1_], EQ1 + 0.25 + 0.14, 2.55 - 0.09, size=26, ha="left")
        r2 = rot([x2_], EQ2 + 0.5 + 0.14, 2.55 - 0.09, size=26, ha="left")
        for r_ in (r1, r2):
            pend_txt(r_)._coluna = False
        self.pena(r1, r2, ritmo=0.5)
        self.degrau("B1-1.p1", "instante congelado x₁ = 3 cm, x₂ = 6 cm")
        bc.vivo.update({"1": 1.0, "2": 1.0})  # os dois blocos pulsam enquanto o instante está congelado (sem tela parada)

        # Gatilho 2 (B1-1.2)
        self.b()
        bc.vivo.update({"1": 0.0, "2": 0.0, "m": 1.0})  # pulsa a mola do meio
        self.esc(col(1, "NO EQUILÍBRIO, AS TRÊS MOLAS RELAXADAS"))

        # Gatilho 3 (B1-1.3)
        self.b()
        self.esc(col(2, "2 COORDENADAS = 2 GRAUS DE LIBERDADE"))
        bc.vivo["m"] = 0.0
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("06_B1-1_montagem")
        self.fecha_ancora(keep=(bc, *bc.rots))

    # ═══════════════════ B1-2 · FORÇAS NO BLOCO 1 (alvo 07) ═══════════════════
    def b12(self):
        self.an("B1-2")
        bc, mov = self.bc, self.mov
        # v2: a bancada fica no topo e SOLTA; as forças moram no DCL ampliado embaixo (1 u = 0,15 N)
        self.titulo(TITULOS["B1-2"], rt=0.9, extra=tuple(mov.leva(0.0, 0.0, rt=0.9)))
        dl = Dcl(-3.5, -1.5)
        lup = Lupa(bc, 1, dl)
        leg = tx("SETAS: 1 u = 0,15 N", -3.5, -2.42, size=14, cor=GEO, bold=False, minimo=17.0)
        leg._coluna = False
        xe = dl.cx() - dl.w / 2          # face esquerda
        xd = dl.cx() + dl.w / 2          # face direita

        # Gatilho 0 (B1-2.1): os blocos deslizam até x₁ = 3, x₂ = 6 cm; o DCL nasce; −k x₁ (1,6 u) para a esquerda
        self.b()
        g1 = ValueTracker(0.0)
        sa = seta_dcl(dl, -dl.w / 2, 0.0, -1, 0.24 / ESC_N, g1)
        ra = forca_dcl_rotulo(["-", k_, x1_], xe - 1.6 - 0.14, dl.cy() - 0.09, "right")
        self.add(lup)
        self.play(*mov.leva(3.0, 6.0, rt=0.8), DrawBorderThenFill(dl.blk), lup.al.animate.set_value(1.0), run_time=0.8)
        self.pena(dl.mrot, ritmo=0.5)
        self.add(sa)
        self.play(g1.animate.set_value(1.0), bc.luz1.animate.set_value(1.0), *E(leg, ritmo=0.4), run_time=1.0)
        bc.vivo["1"] = 1.0
        self.pena(ra, ritmo=0.5)
        l1 = col(0, P21)
        self.voa_esc(l1, [(bc.lk1, I(P21, 3))], nota="k do rótulo")
        self.play(bc.luz1.animate.set_value(0.0), run_time=0.6)
        self.degrau("B1-2.1", "F_esq = −k x₁")

        # Gatilho 1 (B1-2.2): alongamento do meio + chave de 3 cm sobre a mola do meio
        self.b()
        bc.vivo["1"] = 0.0
        ch = chave_h(bc.xb1() + HB, bc.xb2() - HB, 2.3, KM, rot_=[x2_, "-", x1_, "=", "3" + CM], size=24, para_baixo=False, h=0.1)
        ch[-1]._coluna = False
        self.play(Create(ch[0]), run_time=0.6)
        bc.vivo["m"] = 1.0
        self.pena(ch[1], ritmo=0.5)
        self.esc(col(1, ["@ALONGAMENTO DO MEIO =", x2_, "-", x1_]))
        self.degrau("B1-2.2", "alongamento x₂ − x₁")

        # Gatilho 2 (B1-2.3): F_meio = +κ(x₂ − x₁) (κ voa) + seta de 2,4 u para a direita no DCL
        self.b()
        g2 = ValueTracker(0.0)
        sb = seta_dcl(dl, dl.w / 2, 0.0, 1, KAP * 0.03 / ESC_N, g2)
        rb = forca_dcl_rotulo(["+", K_, "(", x2_, "-", x1_, ")"], xd + 2.4, dl.cy() - 0.46, "center")
        self.add(sb)
        self.play(g2.animate.set_value(1.0), bc.luzm.animate.set_value(1.0), run_time=1.0)
        self.pena(rb, ritmo=0.5)
        l3 = col(2, P23)
        self.voa_esc(l3, [(bc.lkap, I(P23, 3))], nota="κ do rótulo")
        self.play(bc.luzm.animate.set_value(0.0), run_time=0.6)
        self.degrau("B1-2.3", "F_meio = +κ(x₂ − x₁)")

        # Gatilho 3 (B1-2.4): m ẍ₁ = … + chave pequena ẍ₁: ACELERAÇÃO DO BLOCO 1
        self.b()
        bc.vivo["m"] = 1.0
        l4 = col(3, P24)
        self.esc(l4, reserva=3.5)
        bc.vivo["1"] = 1.0
        ia = I(P24, 2)
        br = Brace(VGroup(*[l4[0][i] for i in ia]), DOWN, buff=0.06, sharpness=2.2).set_color(ACC).set_stroke(width=0)
        rl = linha([a1_, "@: ACELERAÇÃO DO BLOCO 1"], size=26, tsize=15.6)
        rl._coluna = False
        poe_em(rl, br.get_center()[0] - 0.2, br.get_bottom()[1] - 0.32, "left")
        self.play(GrowFromCenter(br), run_time=0.5)
        self.pena(rl, ritmo=0.5)
        self.degrau("B1-2.4", "m ẍ₁ = −k x₁ + κ(x₂ − x₁)")
        self.l24, self.leg, self.ch = l4, leg, ch
        self.dcl1 = (dl, sa, ra, sb, rb, lup, g1, g2)
        self.ate_t(self.alvo / FPS - 1.0)
        bc.vivo = {"1": 0.0, "m": 0.0, "2": 0.0}
        self.marca("07_B1-2_forcas_bloco1")
        self.fecha_ancora(keep=(bc, *bc.rots, l4, leg, ch, dl, sa, ra, sb, rb, lup))

    # ═══════════════════ B1-3 · FORÇAS NO BLOCO 2 E O SISTEMA (alvo 08) ═══════════════════
    def b13(self):
        self.an("B1-3")
        bc, mov = self.bc, self.mov
        d1, sa1, ra1, sb1, rb1, lup1, g1_, g2_ = self.dcl1
        d2 = Dcl(-1.8, -1.5)
        lup2 = Lupa(bc, 2, d2)
        leg = self.leg
        ESC_P = KAP * 0.03 / ESC_N          # 2,4 u (par ação–reação)

        # Gatilho 0 (B1-3.1): o DCL 1 desliza para a esquerda; DCL 2 ao lado; par de setas iguais e opostas
        self.b()
        # (o bloco 1 recebe a seta do par na linha de cima; a do bloco 2, na de baixo: mesmo comprimento, sentidos opostos)
        self.sai(rb1, ra1, rt=0.3)
        gp = ValueTracker(0.0)
        ra1 = forca_dcl_rotulo(["-", k_, x1_], -6.5, -0.85, "center")
        sp2 = seta_dcl(d2, -d2.w / 2, -0.15, -1, ESC_P, gp)
        sb1.f = lambda: ((d1.cx() + d1.w / 2, d1.cy() + 0.15), (d1.cx() + d1.w / 2 + ESC_P, d1.cy() + 0.15))
        rp1 = forca_dcl_rotulo(["+", K_, "(", x2_, "-", x1_, ")"], -3.5, -0.85, "center")
        rp2 = forca_dcl_rotulo(["-", K_, "(", x2_, "-", x1_, ")"], -3.5, -2.10, "center")
        self.add(lup2)
        self.titulo(TITULOS["B1-3"], rt=0.9, extra=(d1.animate.shift(LEFT * 1.7),
                                                      leg.animate.move_to(P3(-6.0, -2.9)), lup2.al.animate.set_value(1.0)))
        self.play(DrawBorderThenFill(d2.blk), run_time=0.6)
        self.pena(d2.mrot, ritmo=0.5)
        self.add(sp2)
        self.play(gp.animate.set_value(1.0), bc.luzm.animate.set_value(1.0), run_time=1.0)
        bc.vivo["m"] = 1.0
        self.pena(ra1, rp1, rp2, ritmo=0.5)
        l1 = col(0, P31)
        self.voa_esc(l1, [(bc.lkap, I(P31, 3))], nota="κ do rótulo")
        self.play(bc.luzm.animate.set_value(0.0), run_time=0.6)
        self.degrau("B1-3.1", "F_meio = −κ(x₂ − x₁) (3ª lei)")

        # Gatilho 1 (B1-3.2): F_dir = −k x₂ (3,2 u): a mola da parede direita empurra o bloco 2 para a esquerda
        self.b()
        bc.vivo["m"] = 0.0
        g2 = ValueTracker(0.0)
        sk2 = SetaViva(lambda: ((d2.cx() + d2.w / 2, -2.38), (d2.cx() + d2.w / 2 - 3.2 * g2.get_value(), -2.38)), FC, w=3.6, ponta=0.19, larg=0.16).set_z_index(6)
        rk2 = forca_dcl_rotulo(["-", k_, x2_], d2.cx() + d2.w / 2 - 1.6, -2.78, "center")
        ligk = DashedLine(P3(d2.cx() + d2.w / 2, -1.95), P3(d2.cx() + d2.w / 2, -2.38), dash_length=0.06, stroke_width=1.3, color=GEO)
        ligk.set_stroke(opacity=0.7)
        self.add(sk2, ligk)
        self.play(g2.animate.set_value(1.0), bc.luz2.animate.set_value(1.0), run_time=1.0)
        bc.vivo["2"] = 1.0
        self.pena(rk2, ritmo=0.5)
        l2 = col(1, P32)
        self.voa_esc(l2, [(bc.lk2, I(P32, 3))], nota="k do rótulo")
        self.play(bc.luz2.animate.set_value(0.0), run_time=0.6)
        self.degrau("B1-3.2", "F_dir = −k x₂")

        # Gatilho 2 (B1-3.3)
        self.b()
        bc.vivo["2"] = 1.0
        bc.vivo["m"] = 1.0
        l3 = col(2, P33)
        self.esc(l3)
        self.degrau("B1-3.3", "m ẍ₂ = −k x₂ − κ(x₂ − x₁)")

        # Gatilho 3 (B1-3.4): a B1-2.4 desce, a B1-3.3 vem para baixo dela e a chave { abraça as duas
        self.b()
        bc.vivo = {"1": 0.0, "m": 0.0, "2": 0.0}
        s1 = self.l24
        s2 = l3.copy()
        X0 = 0.95
        alvo1 = s1.copy()
        poe(alvo1, -0.5, X0)
        poe(s2, -1.25, X0)
        ja_escrita(s2)
        s2._coluna = True
        self.play(s1.animate.move_to(alvo1.get_center()), TransformFromCopy(l3, s2, path_arc=-0.3), run_time=1.1)
        chv = Brace(VGroup(s1, s2), LEFT, buff=0.12, sharpness=1.6).set_color(WH)
        self.play(GrowFromCenter(chv), run_time=0.6)
        self.degrau("B1-3.4", "sistema das duas equações com chave")
        self.sist = VGroup(s1, s2, chv)
        # trecho final: a bancada de cima SOLTA do instante dos DCL (3 / 6 cm); os DCL ficam como imagem do instante inicial
        mov.solta(Integ(3.0, 6.0, tmax=40.0, nome="B1-3 solta de 3/6 (DCL = imagem do instante)"))
        self.ate_t(self.alvo / FPS - 1.9)
        self.marca("08_B1-3_sistema")
        self.play(*mov.leva(3.0, 6.0, rt=0.7), run_time=0.7)
        self.fecha_ancora(keep=(bc, *bc.rots, s1, s2, chv))

    # ═══════════════════ B1-4 · ACOPLADAS (alvo 09) ═══════════════════
    def b14(self):
        self.an("B1-4")
        bc, mov = self.bc, self.mov
        s1, s2, chv = self.sist
        # a bancada volta a andar (EDO completa a partir do instante congelado, do repouso) e o painel x(t) nasce
        pn, cs, cu, lg = self.painel_x(mov)
        self.add(cs, cu)
        mov.solta(Integ(3.0, 6.0, tmax=40.0, nome="B1-4 de 3/6"))
        self.titulo(TITULOS["B1-4"], rt=0.6, extra=(*E(pn, ritmo=0.35), *E(lg, ritmo=0.4)))

        # Gatilho 0 (B1-4.1): ẍ₁ depende de x₂ + sublinhado turquesa no termo κ(x₂ − x₁) da 1ª equação
        self.b()
        ik = I(P24, 9, 10, 11, 12, 13, 14, 15)
        gk = VGroup(*[s1[0][i] for i in ik])
        sub = Line(gk.get_corner(DL) + DOWN * 0.07, gk.get_corner(DR) + DOWN * 0.07, stroke_width=2.4, color=TURQ)
        self.play(Create(sub), run_time=0.6)
        self.esc(L([a1_, "@DEPENDE DE", x2_, "@: EQUAÇÕES ACOPLADAS"], YB4[0]))
        self.degrau("B1-4.1", "ẍ₁ depende de x₂")

        # Gatilho 1 (B1-4.p1): trava o bloco 2 no equilíbrio; o bloco 1 parte de 6 cm
        self.b()
        self.sai(s1, s2, chv, sub, rt=0.4)
        self.play(*mov.leva(6.0, 0.0, rt=0.9), run_time=0.9)
        self.play(bc.tv.animate.set_value(1.0), run_time=0.45)
        t_p2 = self.tb(4)
        Tt = 2 * math.pi / WT
        nper = max(1, math.ceil((t_p2 - self.t) / Tt - 0.15))
        tsolta = nper * Tt
        ig = Integ(6.0, 0.0, tmax=60.0, trava=tsolta, nome=f"B1-4 trava até {tsolta:.4f}")
        mov.solta(ig)
        vt = pn.vertical_em(tsolta, mov.tau, rotulo="TRAVA SOLTA")
        # x₂ só nasce depois da trava
        cs[1].clear_updaters()
        self.remove(cs[1])
        c2 = pn.curva(mov.f2, mov.tau, X2, w=3.6, chave=mov.chave, ini=lambda: tsolta)
        self.add(c2, vt)
        self.cs = VGroup(cs[0], c2)
        self.degrau("B1-4.p1", f"trava: ω = √40, T = {Tt:.4f} s; solta em τ = {tsolta:.4f} s ({nper} voltas)")

        # Gatilho 2 (B1-4.2)
        self.b()
        P42 = ["@TRAVANDO O BLOCO 2:", m_, a1_, "=", "-", "(", k_, "+", K_, ")", r"\,", x1_]
        self.esc(L(P42, YB4[1]))
        self.degrau("B1-4.2", "m ẍ₁ = −(k + κ) x₁")

        # Gatilho 3 (B1-4.3): três sublinhas
        self.b()
        a = L([w_, "=", RQ("(", k_, "+", K_, ")", "/", m_)], YB4[2])
        b = L(["=", RQ("(", r"8{,}0", "+", "12", ")", "/", r"0{,}50"), "=", RQ("20", "/", r"0{,}50")], YB4[3], x=COLX + SUB)
        c = L(["=", RQ("40"), r"\approx", r"6{,}3" + RADS], YB4[4], x=COLX + SUB)
        self.escs(a, b, c)
        self.degrau("B1-4.3", "ω = √((k+κ)/m) = √((8,0+12)/0,50) = √(20/0,50) = √40 ≈ 6,3 rad/s")

        # Gatilho 4 (B1-4.p2): a trava sai quando x₁ volta a 6 cm
        self.b()
        t_rel = self.t + (tsolta - mov.tau())
        self.ate_t(t_rel - 0.25)
        self.play(bc.tv.animate.set_value(0.0), run_time=0.5)
        self.degrau("B1-4.p2", f"trava sai em τ = {tsolta:.4f} s (x₁ = {ig.x1(tsolta):.3f} cm)")

        # Gatilho 5 (B1-4.4)
        self.b()
        self.esc(L("MAS O BLOCO 2 NÃO FICA PARADO", YB4[5]))

        # Gatilho 6 (B1-4.5)
        self.b()
        self.esc(L("4 CONSTANTES: 2 POSIÇÕES + 2 VELOCIDADES INICIAIS", YB4[6]))
        self.ate_t(self.alvo / FPS - 2.2)
        self.marca("09_B1-4_acopladas")
        # emenda com o PB2: tudo sai, a bancada volta a 6/2 e para; ficam os eixos do painel e a legenda
        self._fecha(antes=1.6)
        fica = {id(x) for k in (bc, *bc.rots, pn, lg) for x in k.get_family()}
        sai_ = [m for m in self.snap() if id(m) not in fica]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.play(*mov.leva(6.0, 2.0, rt=0.9), run_time=0.9)
        # troca pelos objetos do palco de emenda (idênticos aos que o PB2 cria no 1º quadro)
        self.remove(bc, *bc.rots, pn, lg)
        mov2, bc2, pn2, cs2, cu2, lg2 = palco_b1_b2(self)
        self.add(bc2, pn2, lg2)
        self.rots_ja(bc2)
        self.wait(1 / FPS)
