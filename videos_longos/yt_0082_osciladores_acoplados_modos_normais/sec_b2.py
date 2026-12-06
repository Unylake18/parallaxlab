"""yt_0082 · PB2 = B2-1 soma · B2-2 diferença · B2-3 coordenadas normais · B2-4 os dois ritmos (alvos 10–13)."""
from p82 import *  # noqa: F401,F403
from sec_b1 import P24, P33  # noqa: F401

PS1a = [m_, r"\,", a1_, "+", m_, r"\,", a2_, "=", "-", k_, r"\,", x1_, "+", K_, r"\,", "(", x2_, "-", x1_, ")"]
PS1b = ["-", k_, r"\,", x2_, "-", K_, r"\,", "(", x2_, "-", x1_, ")"]
PS3 = [m_, r"\,", "(", a1_, "+", a2_, ")", "=", "-", k_, r"\,", "(", x1_, "+", x2_, ")"]
PD1a = [m_, r"\,", a1_, "-", m_, r"\,", a2_, "=", "-", k_, r"\,", x1_, "+", K_, r"\,", "(", x2_, "-", x1_, ")"]
PD1b = ["+", k_, r"\,", x2_, "+", K_, r"\,", "(", x2_, "-", x1_, ")"]
PD2 = [m_, r"\,", "(", a1_, "-", a2_, ")", "=", "-", k_, r"\,", "(", x1_, "-", x2_, ")", "+", "2", K_, r"\,", "(", x2_, "-", x1_, ")"]
PD3 = ["2", K_, r"\,", "(", x2_, "-", x1_, ")", "=", "-", "2", K_, r"\,", "(", x1_, "-", x2_, ")"]
PD4 = [m_, r"\,", "(", a1_, "-", a2_, ")", "=", "-", "(", k_, "+", "2", K_, ")", r"\,", "(", x1_, "-", x2_, ")"]
# coordenadas normais
PQ1 = [q1_, "=", "(", x1_, "+", x2_, ")", "/", "2"]
PQ2 = [q2_, "=", "(", x1_, "-", x2_, ")", "/", "2"]
PQ3a = [m_, r"\,", "(", a1_, "+", a2_, ")", "/", "2", "=", "-", k_, r"\,", "(", x1_, "+", x2_, ")", "/", "2"]
PQ3 = [m_, r"\,", qa1_, "=", "-", k_, r"\,", q1_]
PQ4a = [m_, r"\,", "(", a1_, "-", a2_, ")", "/", "2", "=", "-", "(", k_, "+", "2", K_, ")", r"\,", "(", x1_, "-", x2_, ")", "/", "2"]
PQ4 = [m_, r"\,", qa2_, "=", "-", "(", k_, "+", "2", K_, ")", r"\,", q2_]
YB24 = [2.5, 1.75, 1.0, 0.3, -0.4, -1.15, -1.9]


def topo_sistema():
    e1 = Fm(P24, size=22)
    e2 = Fm(P33, size=22)
    poe_em(e1, 0.6, 3.2 - 0.08, "left")
    poe_em(e2, 0.6, 2.78 - 0.08, "left")
    for e in (e1, e2):
        e._coluna = False
    return e1, e2


def G(m, idx):
    return VGroup(*[m[0][i] for i in idx])


class PB2(C82):
    ANTES = TITULOS["B1-4"]

    def corpo(self):
        mov, bc, pn, cs, cu, lg = palco_b1_b2(self)
        self.add(bc, pn, lg, cs, cu)
        self.rots_ja(bc)
        self.mov, self.bc, self.pn, self.cs, self.cu, self.lg = mov, bc, pn, cs, cu, lg
        self.b21()
        self.b22()
        self.b23()
        self.b24()

    # ═══════════════════ B2-1 · A SOMA (alvo 10) ═══════════════════
    def b21(self):
        self.an("B2-1")
        mov, bc = self.mov, self.bc
        mov.solta(Integ(6.0, 2.0, tmax=300.0, nome="B2 caso 6/2 do repouso"))
        self.titulo(TITULOS["B2-1"], rt=0.6)
        e1, e2 = topo_sistema()
        self.pena(e1, ritmo=0.55)
        self.pena(e2, ritmo=0.55)
        self.e1, self.e2 = e1, e2

        # Gatilho 0 (B2-1.1): soma lado com lado, duas sublinhas; os termos voam das equações do topo
        self.b()
        la = L(PS1a, 1.85)
        lb = L(PS1b, 1.15, x=COLX + 2.1)
        self.escreve(la, voos=[(G(e1, I(P24, 0, 2)), I(PS1a, 0, 2)), (G(e2, I(P33, 0, 2)), I(PS1a, 4, 6)),
                               (G(e1, I(P24, *range(4, 16))), I(PS1a, *range(8, 20)))], ritmo=0.9, nota="soma: termos das equações do topo")
        self.escreve(lb, voos=[(G(e2, I(P33, *range(4, 16))), I(PS1b, *range(0, 12)))], ritmo=0.9, nota="soma: 2ª equação")
        self.degrau("B2-1.1", "soma lado com lado, quatro termos")

        # Gatilho 1 (B2-1.2): os dois termos κ riscados juntos e somem
        self.b()
        ga = G(la, I(PS1a, *range(12, 20)))
        gb = G(lb, I(PS1b, *range(4, 12)))
        ra = Line(ga.get_corner(DL) + P3(-0.04, -0.02), ga.get_corner(UR) + P3(0.04, 0.02), stroke_width=2.8, color=TURQ)
        rb = Line(gb.get_corner(DL) + P3(-0.04, -0.02), gb.get_corner(UR) + P3(0.04, 0.02), stroke_width=2.8, color=TURQ)
        self.play(Create(ra), Create(rb), run_time=0.8)
        self.wait(1.2)
        self.play(FadeOut(VGroup(ga, ra)), FadeOut(VGroup(gb, rb)), run_time=0.7)
        print(f"[gm] {self.lote} {self._aid} {self.t:8.2f} mapa=cancela_kappa :: +κ(x₂−x₁) e −κ(x₂−x₁) riscados e retirados")
        self.degrau("B2-1.2", "+κ(x₂ − x₁) − κ(x₂ − x₁) = 0")

        # Gatilho 2 (B2-1.3)
        self.b()
        l3 = L(PS3, 0.25)
        self.esc(l3)
        self.degrau("B2-1.3", "m(ẍ₁ + ẍ₂) = −k(x₁ + x₂)")

        # Gatilho 3 (B2-1.p1): o ponto laranja da média
        self.b()
        self.play(bc.med.animate.set_value(1.0), run_time=0.7)

        # Gatilho 4 (B2-1.4)
        self.b()
        self.esc(L("A MOLA DO MEIO SUMIU", -0.5))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("10_B2-1_soma")
        self.fecha_ancora(keep=(bc, *bc.rots, self.pn, self.cs, self.cu, self.lg, e1, e2))

    # ═══════════════════ B2-2 · A DIFERENÇA (alvo 11) ═══════════════════
    def b22(self):
        self.an("B2-2")
        mov, bc, e1, e2 = self.mov, self.bc, self.e1, self.e2

        # Gatilho 0 (B2-2.1): a primeira menos a segunda (duas sublinhas)
        self.b()
        self.titulo(TITULOS["B2-2"], rt=0.6)
        la = L(PD1a, 1.85)
        lb = L(PD1b, 1.15, x=COLX + 2.1)
        self.escreve(la, voos=[(G(e1, I(P24, 0, 2)), I(PD1a, 0, 2)), (G(e2, I(P33, 0, 2)), I(PD1a, 4, 6)),
                               (G(e1, I(P24, *range(4, 16))), I(PD1a, *range(8, 20)))], ritmo=0.9, nota="diferença: 1ª equação")
        self.escreve(lb, voos=[(G(e2, I(P33, 5, 7)), I(PD1b, 1, 3)), (G(e2, I(P33, 9, *range(11, 16))), I(PD1b, 5, *range(7, 12)))],
                     ritmo=0.9, nota="diferença: 2ª equação com sinais trocados")
        self.degrau("B2-2.1", "1ª − 2ª: m ẍ₁ − m ẍ₂ = −k x₁ + κ(x₂ − x₁) + k x₂ + κ(x₂ − x₁)")

        # Gatilho 1 (B2-2.2)
        self.b()
        l2 = L(PD2, 0.4)
        self.esc(l2)
        self.degrau("B2-2.2", "m(ẍ₁ − ẍ₂) = −k(x₁ − x₂) + 2κ(x₂ − x₁)")

        # Gatilho 2 (B2-2.3): 2κ(x₂ − x₁) = −2κ(x₁ − x₂) (glyph map: o termo copia, troca a ordem e o sinal sai)
        self.b()
        l3 = L(PD3, -0.35)
        esq = Fm(PD3[:8], size=M_COL)
        esq.move_to(G(l3, I(PD3, *range(0, 8))).get_center())
        ja_escrita(esq)
        self.play(TransformFromCopy(G(l2, I(PD2, *range(15, 23))), esq, path_arc=-0.35), run_time=1.0)
        mapa = [(0, 10), (1, 11), (3, 13), (4, 16), (5, 15), (6, 14), (7, 17)]     # peças de PD3: (esq → dir)
        anims = []
        for a, b in mapa:
            src = VGroup(*[esq[0][i] for i in I(PD3, a)])
            dst = VGroup(*[l3[0][i] for i in I(PD3, b)])
            anims.append(TransformFromCopy(src, dst, path_arc=(-1.4 if a in (4, 6) else -0.3)))
        novos = VGroup(*[l3[0][i] for i in I(PD3, 8, 9)])
        novos._tex = "= −"
        self.play(*anims, caneta(pend_txt(novos), atraso=0.5, ritmo=0.8), run_time=1.6)
        for a_ in anims:
            self.remove(a_.mobject)
        self.remove(esq, novos)
        ja_escrita(l3)
        self.add(l3)
        self._reg_pena(l3, "pena-gm")
        print(f"[gm] {self.lote} {self._aid} {self.t:8.2f} mapa=troca_ordem :: 2κ(x₂−x₁) -> −2κ(x₁−x₂)")
        self.degrau("B2-2.3", "2κ(x₂ − x₁) = −2κ(x₁ − x₂)")

        # Gatilho 3 (B2-2.p1): leitor x₁ − x₂ ao vivo + mola do meio em laranja cheio
        self.b()
        ld = leitor(self, -3.5, 2.95, [x1_, "-", x2_, "="], lambda: mov.d1() - mov.d2(), size=26)
        ld._coluna = False
        self.add(ld)
        ld.set_opacity(0)
        self.play(ld.animate.set_opacity(1), bc.mx.animate.set_value(1.0), run_time=0.8)
        self.ld = ld

        # Gatilho 4 (B2-2.4)
        self.b()
        self.esc(L(PD4, -1.1))
        self.degrau("B2-2.4", "m(ẍ₁ − ẍ₂) = −(k + 2κ)(x₁ − x₂)")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("11_B2-2_diferenca")
        self.fecha_ancora(keep=(bc, *bc.rots, self.pn, self.cs, self.cu, self.lg, ld))

    # ═══════════════════ B2-3 · COORDENADAS NORMAIS (alvo 12) ═══════════════════
    def b23(self):
        self.an("B2-3")
        mov, bc, ld = self.mov, self.bc, self.ld
        self.titulo(TITULOS["B2-3"], rt=0.6)

        # Gatilho 0 (B2-3.1): q₁ = (x₁ + x₂)/2 com chave MÉDIA: CENTRO DE MASSA
        self.b()
        l1 = L(PQ1, 2.5)
        self.esc(l1, reserva=1.6)
        b1 = Brace(l1, RIGHT, buff=0.15, sharpness=2.4).set_color(TURQ)
        t1 = tx("MÉDIA: CENTRO DE MASSA", b1.get_right()[0] + 0.12, l1.get_center()[1], size=15, cor=TURQ, ha="left")
        self.play(GrowFromCenter(b1), run_time=0.4)
        self.pena(t1, ritmo=0.45)

        # Gatilho 1 (B2-3.2): q₂ = (x₁ − x₂)/2 com chave METADE DA DIFERENÇA; o leitor passa a mostrar q₂
        self.b()
        l2 = L(PQ2, 1.6)
        self.esc(l2, reserva=2.6)
        b2 = Brace(l2, RIGHT, buff=0.15, sharpness=2.4).set_color(TURQ)
        t2 = tx("METADE DA DIFERENÇA", b2.get_right()[0] + 0.12, l2.get_center()[1], size=15, cor=TURQ, ha="left")
        lq = leitor(self, -3.5, 2.95, [q2_, "="], lambda: (mov.d1() - mov.d2()) / 2, size=26)
        lq._coluna = False
        ld.clear_updaters()
        lq.set_opacity(0)
        self.add(lq)
        self.play(GrowFromCenter(b2), FadeOut(ld), lq.animate.set_opacity(1), bc.mx.animate.set_value(0.0), run_time=0.6)
        self.remove(ld)
        self.pena(t2, ritmo=0.45)
        self.lq = lq

        # Gatilho 2 (B2-3.p1): o painel x(t) sai e nascem os painéis q₁ e q₂ (traçados por cursor a partir de agora)
        self.b()
        self.sai(self.pn, self.cs, self.cu, self.lg, rt=0.4)
        t_nasce = mov.tau()
        sh = ShiftMov(mov, t_nasce)
        (p1, p2), cq, cuq, rq = self.paineis_q(sh)
        self.add(cq, cuq)
        self.play(*E(p1, p2, ritmo=0.35), *E(rq, ritmo=0.4), run_time=1.0)
        self.pq, self.cq, self.cuq, self.rq = VGroup(p1, p2), cq, cuq, rq
        self.sh = sh

        # Gatilho 3 (B2-3.3): a soma dividida por 2 vira m q̈₁ = −k q₁ (glyph map)
        self.b()
        y3 = 0.7
        a3 = L(PQ3a, y3)
        self.pena(a3, ritmo=0.45)
        self.wait(0.6)
        b3 = L(PQ3, y3)
        self.gm("divide_soma", a3, b3, [
            (I(PQ3a, 0), I(PQ3, 0)),
            (I(PQ3a, 2, 3, 4, 5, 6, 7, 8), I(PQ3, 2)),
            (I(PQ3a, 9), I(PQ3, 3)), (I(PQ3a, 10), I(PQ3, 4)), (I(PQ3a, 11), I(PQ3, 5)),
            (I(PQ3a, 13, 14, 15, 16, 17, 18, 19), I(PQ3, 7)),
        ], rt=1.3)
        self.degrau("B2-3.3", "(soma)/2: m q̈₁ = −k q₁")

        # Gatilho 4 (B2-3.4): a diferença dividida por 2 vira m q̈₂ = −(k + 2κ) q₂
        self.b()
        y4 = -0.05
        a4 = L(PQ4a, y4)
        self.pena(a4, ritmo=0.45)
        self.wait(0.6)
        b4 = L(PQ4, y4)
        self.gm("divide_diferenca", a4, b4, [
            (I(PQ4a, 0), I(PQ4, 0)),
            (I(PQ4a, 2, 3, 4, 5, 6, 7, 8), I(PQ4, 2)),
            (I(PQ4a, 9), I(PQ4, 3)), (I(PQ4a, 10), I(PQ4, 4)),
            (I(PQ4a, 11, 12, 13, 14, 15, 16), I(PQ4, 5, 6, 7, 8, 9, 10)),
            (I(PQ4a, 18, 19, 20, 21, 22, 23, 24), I(PQ4, 12)),
        ], rt=1.3)
        self.degrau("B2-3.4", "(diferença)/2: m q̈₂ = −(k + 2κ) q₂")

        # Gatilho 5 (B2-3.5)
        self.b()
        self.esc(L("DOIS MHS, CADA UM SOZINHO", -0.8))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("12_B2-3_coordenadas_normais")
        self.fecha_ancora(keep=(bc, *bc.rots, self.pq, self.cq, self.cuq, self.rq))

    # ═══════════════════ B2-4 · OS DOIS RITMOS (alvo 13) ═══════════════════
    def b24(self):
        self.an("B2-4")
        mov, bc = self.mov, self.bc
        self.titulo(TITULOS["B2-4"], rt=0.6)
        PV = [m_, "=", r"0{,}50" + KG, r"\quad\cdot\quad", k_, "=", r"8{,}0" + NM, r"\quad\cdot\quad", K_, "=", r"12" + NM]
        fv = Fm(PV, size=22)
        poe_em(fv, -3.5, 3.0 - 0.08, "center")
        fv._coluna = False
        self.pena(fv, ritmo=0.5)

        # Gatilho 0 (B2-4.1): ω₁ = √(k/m) = √(8,0/0,50) = √16 = 4 rad/s (k e m voam da ficha)
        self.b()
        P1 = [w1_, "=", RQ(k_, "/", m_), "=", RQ(r"8{,}0", "/", r"0{,}50"), "=", RQ("16"), "=", "4" + RADS]
        l1 = L(P1, YB24[0])
        rz = I(P1, 2)
        self.voa_esc(l1, [(G(fv, I(PV, 4)), [rz[2]]), (G(fv, I(PV, 0)), [rz[4]]),
                          (G(fv, I(PV, 6)[:3]), I(P1, 4)[2:5]), (G(fv, I(PV, 2)[:4]), I(P1, 4)[6:10])], nota="k, m e valores da ficha")
        self.degrau("B2-4.1", "ω₁ = √(k/m) = √(8,0/0,50) = √16 = 4 rad/s")

        # Gatilho 1 (B2-4.2)
        self.b()
        self.esc(L([T1_, "=", r"2\pi", "/", w1_, "=", r"2\pi", "/", "4", r"\approx", r"1{,}57" + SS], YB24[1]))
        self.degrau("B2-4.2", "T₁ = 2π/ω₁ = 2π/4 ≈ 1,57 s")

        # Gatilho 2 (B2-4.3): três sublinhas
        self.b()
        a = L([w2_, "=", RQ("(", k_, "+", "2", K_, ")", "/", m_)], YB24[2])
        b = L(["=", RQ("(", r"8{,}0", "+", r"2\cdot 12", ")", "/", r"0{,}50"), "=", RQ("32", "/", r"0{,}50")], YB24[3], x=COLX + SUB)
        c = L(["=", RQ("64"), "=", "8" + RADS], YB24[4], x=COLX + SUB)
        self.escs(a, b, c)
        self.degrau("B2-4.3", "ω₂ = √((k+2κ)/m) = √((8,0+2·12)/0,50) = √(32/0,50) = √64 = 8 rad/s")

        # Gatilho 3 (B2-4.4)
        self.b()
        self.esc(L([T2_, "=", r"2\pi", "/", "8", r"\approx", r"0{,}785" + SS], YB24[5]))
        self.degrau("B2-4.4", "T₂ = 2π/8 ≈ 0,785 s")
        # v2: a janela dos painéis q rola só até a crista de q₁ e q₂ coincidir com a margem esquerda (t₀ = n·π/2) e congela
        sh = self.sh
        s_p = sh.tau() + (self.tb(4) - self.t)
        n_ = math.floor((s_p - 0.05 - 3.0 + sh.tb) / (math.pi / 2))
        sh.sf = n_ * (math.pi / 2) - sh.tb + 3.0
        print(f"[congela] {self.lote} {self.t:.2f} janela dos painéis q congela em s = {sh.sf:.4f} (t₀ = {n_}·π/2 − tb = {sh.sf - 3.0:.4f} s)")

        # Gatilho 4 (B2-4.p1): chaves violeta crista a crista (janela já parada)
        self.b()
        T1, T2 = math.pi / 2, math.pi / 4
        c1 = chave_h(-7.0, -7.0 + T1 * 2.0, 0.2, VEL, rot_=None, para_baixo=False, h=0.1)
        c2 = chave_h(-7.0, -7.0 + T2 * 2.0, -2.2, VEL, rot_=None, para_baixo=False, h=0.08)
        rl1 = Fm([T1_, r"\approx", r"1{,}57" + SS], size=22, caneta=True)
        rl2 = Fm([T2_, r"\approx", r"0{,}785" + SS], size=22, caneta=True)
        for r_ in (rl1, rl2):
            r_._coluna = False
        poe_em(rl1, -7.0 + T1, 0.2 + 0.5 - 0.08, "center")
        poe_em(rl2, -7.0 + T2 * 2.0 + 0.3, -2.2 - 0.08, "left")
        self.play(Create(c1[0]), Create(c2[0]), run_time=0.6)
        self.pena(rl1, rl2, ritmo=0.45)

        # Gatilho 5 (B2-4.5)
        self.b()
        self.esc(L([w2_, "=", "2", r"\,", w1_], YB24[6]))
        self.degrau("B2-4.5", "ω₂ = 2 ω₁")
        self.ate_t(self.alvo / FPS - 2.4)
        self.marca("13_B2-4_dois_ritmos")
        # emenda com o PB3: tudo sai menos a bancada; ela volta ao equilíbrio e para (ponto da média aceso)
        self._fecha(antes=1.9)
        fica = {id(x) for k in (bc, *bc.rots) for x in k.get_family()}
        sai_ = [m for m in self.snap() if id(m) not in fica]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.play(*mov.leva(0.0, 0.0, rt=1.2), run_time=1.2)
        self.remove(bc, *bc.rots)
        mov2, bc2 = palco_b2_b3(self)
        self.add(bc2)
        self.rots_ja(bc2)
        self.wait(1 / FPS)
