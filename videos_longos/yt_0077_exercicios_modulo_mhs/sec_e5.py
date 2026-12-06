r"""yt_0077 · PE5 = E5-1 queda e colisão · E5-2 o equilíbrio mudou (alvos v3 10, 11). 1 u = 16,7 cm (6 u/m).
Tela: queda 5 × mais lenta; MHS com T = 3,9 s (físico 0,487 s: 8,0 × mais lento)."""
from k77x import *  # noqa: F401,F403

ESC = 6.0                              # u por metro
W5 = math.sqrt(400 / 2.4)
VC = math.sqrt(2 * 9.8 * 0.40)
V0 = 2.2 * VC / 2.4
D5 = 2.2 * 9.8 / 400
A5 = math.hypot(D5, V0 / W5)
DL, RA, V0W = ESC * D5, ESC * A5, ESC * V0 / W5
F0 = -math.acos(-D5 / A5)              # fase da largada (y para baixo): cos φ = −Δ/A, sen φ < 0 (descendo)
TQ = math.sqrt(2 * 0.40 / 9.8)
HP = 0.08                              # espessura do prato (no fundo do curso ele encosta na base sem atravessar)


class PE5(Exe):
    ANTES = "EXERCÍCIO 4 · A ESFERA QUE SAI DO PRATO"

    def corpo(self):
        tit = "EXERCÍCIO 5 · O AÇOUGUEIRO"
        # ── E5-1 · balança: chão −2,0, prato −0,5, carne a h = 2,4 u acima ──────────────────────────────
        XC, CHAO, YP = -4.5, -2.0, -0.5
        YN = YP - DL
        YCN = YP + HP / 2 + 2.4 + 0.3                 # centro da carne parada no alto
        tq = ValueTracker(0.0)                        # tempo físico da queda
        c = Cic(self, 3.9, f0=F0, on=False)
        yp = lambda: YN - RA * math.cos(c.fase())     # prato (y de tela)
        caiu = lambda: tq.get_value() >= TQ - 1e-9
        ypv = lambda: yp() if caiu() else YP
        yc = lambda: yp() + HP / 2 + 0.3 if caiu() else YCN - ESC * 4.9 * tq.get_value() ** 2
        bal = Ap(self, lambda: [bl(XC, CHAO - 0.06, 2.8, 0.12), hel([XC, CHAO], [XC, ypv() - HP / 2], 0.3, 4), bl(XC, ypv(), 1.7, HP, 1.0, mat="aco")])
        car = Ap(self, lambda: [bl(XC, yc(), 1.0, 0.6, 0.7, mat="carne")])
        bd = segue_f(Bd(0, 0, 1.02, 0.62), lambda: (XC, yc()))
        lc = preso(M(XC + 0.7, YCN - 0.08, "«M|m_c»", 18), lambda: (XC + 0.55, yc() + 0.19) if caiu() else (XC, yc()))   # pousada: (XC + 1,25; prato + 0,45)
        lp = preso(M(XC + 1.05, YP - 0.1, "«M|m_p»", 18), lambda: (XC, ypv()))
        lk = M(XC - 0.75, CHAO + 0.8, "«K|k»", 22, "center")
        ch = Cv(XC - 1.15, YP + HP / 2, YCN - 0.3, GEO, "«G|h»", 20)
        card = Cartao("10")
        self.ancora("E5-1", "10", tit, novos=(bd, lc, lp, lk, ch, card), aps=(bal, car))
        D = card.ls[0]
        self.registra("E5", lambda: (ypv(), yc(), c.fase()))
        lv, lV = M(0, 0, "«V|v»", 20), M(0, 0, "«V|V»", 20)
        # v nasce na base da carne (x = XC), crescendo com a velocidade da queda até 0,9 u; "v" à direita (+0,2 u)
        sv = Din(lambda: seta_lbl(XC, yc() - 0.32, -0.9 * tq.get_value() / TQ, VEL, lv, vert=True, gap=0.2), al=1.0)
        self.b()
        self.add(sv)
        self.lin(0, tq.animate(run_time=TQ * 5, rate_func=linear).set_value(TQ - 1e-6),
                 voa=[(trecho(card.ls[1], "0{,}40"), "0{,}40")])
        self.gat("Agora a colisão")
        self.play(sv.some(), FadeOut(ch), run_time=0.3)
        self.b()
        sV = Din(lambda: seta_lbl(XC + 1.9, yc() + 0.3, A5 * W5 * math.sin(c.fase()) / VC, VEL, lV, vert=True), al=1.0)
        tq.set_value(TQ + 1e-3)
        c.segue()
        self.add(sV)
        self.lin(1)
        self.ate_t(self.tb() - 4.5)
        self.ate_fase(c, F0 % PI2)
        c.pausa(F0)
        self.bt(2, gm=1, voa=[])
        # a carne volta ao alto, como referência de h (alvo 10)
        self.ate_t(self.tb() - 1.4)
        self.play(car.some(), FadeOut(bd), FadeOut(lc), sV.some(), run_time=0.4)
        for m in (bd, lc):
            m.clear_updaters()
        self.remove(bd, lc)
        tq.set_value(0.0)
        bd2 = Bd(XC, YCN, 1.02, 0.62)
        lc2 = M(XC + 0.7, YCN - 0.08, "«M|m_c»", 18)
        sv2 = Din(lambda: seta_lbl(XC, YCN - 0.32, -0.9, VEL, lv, vert=True, gap=0.2))
        self.play(car.ver(), *self.mostra(bd2, lc2, sv2), FadeIn(ch), run_time=0.5)
        self.bt(3)
        self.marca("10_E5-1_queda_colisao")
        # ── E5-2 · cena refeita: aparato à esquerda, círculo grande à direita ───────────────────────────
        X2, CH2, YP2 = -6.0, -1.5, 0.0
        YN2 = YP2 - DL
        CCX, CCY = -2.0, YN2                           # centro do círculo na altura do equilíbrio novo (projeção horizontal exata)
        yq = lambda: YN2 - RA * math.cos(c.fase())
        ap = Ap(self, lambda: [bl(X2, CH2 - 0.06, 2.4, 0.12), hel([X2, CH2], [X2, yq() - HP / 2], 0.26, 4), bl(X2, yq(), 1.5, HP, 1.0, mat="aco"),
                               bl(X2, yq() + HP / 2 + 0.27, 0.9, 0.54, 0.6, mat="carne")])
        bd3 = segue_f(Bd(0, 0, 0.92, 0.56), lambda: (X2, yq() + HP / 2 + 0.27))
        ant = VGroup(Tr(-7.1, YP2, -4.6, YP2, GEO, op=0.6), T(-4.55, YP2 + 0.2, "EQ. ANTIGO", GEO, 11, minimo=14))
        self.ancora("E5-2", "11", novos=(bd3, ant, Cartao("11")), aps=(ap,))
        D = next(m for m in self.snap() if isinstance(m, Cartao)).ls[0]
        self.registra("E5-2", lambda: (yq(), yq() + HP / 2 + 0.27, c.fase()))
        nov = VGroup(Tr(-7.1, YN2, -4.6, YN2, op=0.9), T(-4.55, YN2 - 0.2, "EQ. NOVO", WH, 11, minimo=14))
        self.bt(0, FadeIn(nov))
        self.bt(1, voa=[(trecho(D, "400"), "400")])
        chy = VGroup(Cv(-7.0, YN2, YP2, X), M(-7.5, (YN2 + YP2) / 2 - 0.08, "«X|y_0»", 16, "center"))
        sVi = S(X2 + 0.8, YP2 + 0.33, 0, -0.8, VEL, 2.6, 0.35)
        lVi = M(X2 + 0.8, YP2 + 0.55, "«V|V»", 20, "center")
        self.bt(2, FadeIn(chy), NasceS(sVi), cr(lVi))
        self.bt(3)
        self.bt(4)
        # triângulo y0, v0/ω, A no círculo de eixo vertical; giro anti-horário com y para baixo ⇒ descendo, o ponteiro fica à esquerda
        px_, py_ = CCX - V0W, CCY + DL
        tri = VGroup(seg((CCX, CCY), (CCX, py_), X, 3.2), seg((CCX, py_), (px_, py_), VEL, 3.2))
        ltri = VGroup(M(CCX + 0.14, CCY + DL / 2 - 0.08, "«X|y_0»", 15), M(CCX - V0W / 2, py_ + 0.24, r"«V|v_0/\omega»", 15, "center"),
                      M(CCX - 0.75, CCY - 0.3, "«X|A»", 17, "center"))
        cir = circulo(CCX, CCY, RA, lambda: math.degrees(c.fase()), ref=-90, arco=False, lw=2.6)
        tcv = T(CCX, CCY - RA - 0.3, "CÍRCULO COM EIXO VERTICAL", DIM, 10, "center", minimo=14)
        self.bt(5, *self.mostra(cir, tri, ltri), cr(tcv, 0.4))
        self.b()
        c.segue(F0)
        prj = Din(lambda: Tr(X2 + 0.8, yq(), CCX + RA * math.sin(c.fase()), yq(), op=0.6))
        self.lin(6, *self.mostra(prj), *[FadeOut(m, run_time=0.3) for m in (tri, ltri, sVi, lVi, chy)])
        self.ate_t(self.tb() - 1.0)
        self.b()
        self.lin(7)
        self.ate_fase(c, F0 % PI2)
        c.pausa(F0)
        self.play(prj.some(), *[FadeIn(m) for m in (tri, ltri, sVi, lVi, chy)], run_time=0.5)
        self.marca("11_E5-2_novo_equilibrio")
        self.encerra()
