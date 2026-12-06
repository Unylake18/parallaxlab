"""yt_0089 · PH = H1 saiu maior do que entrou? (alvo 01). Palco largo vista de cima (1 u = 0,35 m, 22,9 u/m, 8×):
bancada | corda leve, emenda em x = 0; trem de pulsos gaussianos (5,0 cm, largura 0,35 m) pela fórmula exata;
H.p2 congela 0,70 s depois do choque (refletido em −0,70 m, transmitido em +1,40 m); H.4 a pergunta sobe e o filme volta."""
from c89col import *  # noqa: F401,F403

YH, SXH, SYH = 0.1, 1 / 0.35, 22.9


def frase_c(pares):
    m = linha(pares)
    poe_em(m, 0.0, -2.5, "center")
    return m


class PH(C89P):
    CANTO = False

    def corpo(self):
        self.an("H1")
        T_p2 = self.tq(2)
        T_a = T_p2 - 0.7 + 0.30                      # chegada do pulso que congela logo depois do gatilho H.p2
        T_p1 = self.tq(1)
        k = max(1, int((T_a - (T_p1 + 3.0)) // 3.6))
        P = (T_a - (T_p1 + 3.0)) / k
        cheg = [T_a - i * P for i in range(0, k + 1)] + [T_a + i * P for i in range(1, 12)]
        rel = RelMax(self, t=0.0, tmax=T_a + 0.70).liga(de=self.t)
        cd = CordaE(self, y_emenda_pulsos("leve", cheg), rel, 0.0, SXH, YH, SYH, -2.3, 2.3, "media", "leve", passo=0.1, nome="H1", fade_u=0.7)
        re_ = RotVivo.segue(txt("EMENDA", 12.0, GEO, up=False), lambda: cd.pt(0.0)[:2], dy=-0.42)
        re_._mini_cartao = True
        m1 = rotulo_mu([(r"\mu=2{,}0\ \mathrm{kg/m}", MAS)], -3.6, 1.95)
        m2 = rotulo_mu([(r"\mu=0{,}50\ \mathrm{kg/m}", MAS)], 3.6, 1.95)
        sTe = SetaF((-6.65, YH), (-7.5, YH), FC, w=3.0, ponta=0.17, larg=0.14)
        sTd = SetaF((6.65, YH), (7.5, YH), FC, w=3.0, ponta=0.17, larg=0.14)
        lTe = rotulo_mu([FT, (r"=2{,}0\ \mathrm{N}", FC)], -6.85, YH - 0.42, size=22)
        lTd = rotulo_mu([FT, (r"=2{,}0\ \mathrm{N}", FC)], 6.85, YH - 0.42, size=22)
        lg = legenda(LEG8, -6.5, -1.43)
        sv1 = SetaF((-4.4, -0.62), (-3.2, -0.62), VEL, w=2.4, ponta=0.16, larg=0.13)
        lv1 = rotulo_mu([vv_, (r"=1{,}0\ \mathrm{m/s}", VEL)], -3.8, -0.95, size=22)
        lin = {"m": None}

        def frase(pares, rmax=2.2, reserva=0.15):
            if lin["m"] is not None:
                sai(self, lin["m"], rt=0.3)
            m = frase_c(pares)
            lin["m"] = m
            self.escs(m, rmax=rmax, reserva=reserva)
            return m
        # abertura: a corda nasce e os rótulos entram (a tela não fica parada antes do H.1)
        self.add(cd)
        self.play(nasce(cd), run_time=1.6)
        self.add(re_)
        self.play(Create(sTe), Create(sTd), run_time=0.6)
        self.rotulos(m1, m2, ritmo=0.45)
        # H.1 · uma emenda: corda média → corda leve
        self.b()
        frase([("@UMA EMENDA: CORDA MÉDIA → CORDA LEVE", WH)], rmax=1.6, reserva=6.0)
        self.rotulos(lTe, lTd, lg, ritmo=0.45)
        self.degrau("H.1", "uma emenda: corda média → corda leve")
        # H.p1 · o pulso sai da esquerda e chega na emenda (trem de pulsos, período P)
        self.b()
        self.play(Create(sv1), run_time=0.5)
        self.rotulos(lv1, ritmo=0.45)
        # v2: o pulso que entra ganha a medida 5,0 cm (seta dupla laranja) enquanto anda de −2,1 a −0,55 m
        def x_inc():
            t = rel()
            for c in cheg:
                xc = V0 * (t - c)
                if -2.1 <= xc <= -0.55:
                    return xc
            return None

        def seta_inc(sinal):
            def f():
                xc = x_inc()
                if xc is None:
                    return None
                X_ = float(cd.X(xc)) - 0.0
                ym = YH + SYH * A0 / 2
                return ((X_, ym), (X_, ym + sinal * SYH * A0 / 2 * 0.97))
            return SetaViva(f, X, w=2.0, ponta=0.13, larg=0.11)
        s5a, s5b = seta_inc(1), seta_inc(-1)
        l5 = rotulo_mu([(r"5{,}0\ \mathrm{cm}", X)], 0, 0, size=24)
        ja_escrita(l5)

        def up5(m):
            xc = x_inc()
            if xc is None:
                m.set_opacity(0)
                return
            m.set_opacity(1)
            m.move_to(P3(float(cd.X(xc)) - 1.75, YH + SYH * A0 * 0.55))
        l5.add_updater(up5)
        self.add(s5a, s5b, l5)
        print(f"[h1] trem de pulsos: período {P:.2f} s, chegadas {[round(c, 2) for c in cheg[:k + 1]]}")
        self.degrau("H.p1", "pulso entra pela esquerda a 1,0 m/s e se divide na emenda")
        # H.2 + H.p2 · congela 0,70 s depois do choque; medidas; volta 1,7 cm · passa 6,7 cm
        self.b()
        while self.t < T_a + 0.70 - 1e-6:
            self.wait(1 / FPS)
        print(f"[congela] {self.lote} H1 {self.t:.2f} t={rel() - T_a:.3f} s depois do choque")
        xr, xt = -0.70 * SXH, 1.40 * SXH
        hr, ht = SYH * A0 / 3, SYH * A0 * 4 / 3
        b1 = DashedLine(P3(xr - 0.9, YH), P3(xr + 0.9, YH), dash_length=0.08, stroke_width=1.4, color=GEO).set_stroke(opacity=0.8)
        b2 = DashedLine(P3(xt - 1.5, YH), P3(xt + 1.5, YH), dash_length=0.08, stroke_width=1.4, color=GEO).set_stroke(opacity=0.8)
        d1 = seta_dupla_v(xr, YH, YH + hr, XR, w=2.0)
        d2 = seta_dupla_v(xt, YH, YH + ht, XT, w=2.2)
        n1 = rotulo_mu([(r"1{,}7\ \mathrm{cm}", XR)], xr, YH + hr + 0.36, size=24)
        n2 = rotulo_mu([(r"6{,}7\ \mathrm{cm}", XT)], xt - 0.62, YH + 0.70, size=24)
        sv1b = SetaF((-1.2, -0.62), (-2.4, -0.62), VEL, w=2.4, ponta=0.16, larg=0.13)
        lv1b = rotulo_mu([vv_, (r"=1{,}0\ \mathrm{m/s}", VEL)], -1.8, -0.95, size=22)
        sv2 = SetaF((3.2, -0.62), (4.4, -0.62), VEL, w=2.4, ponta=0.16, larg=0.13)
        lv2 = rotulo_mu([vv_, (r"=2{,}0\ \mathrm{m/s}", VEL)], 3.8, -0.95, size=22)
        sai(self, sv1, lv1, s5a, s5b, l5, rt=0.3)
        self.play(Create(b1), Create(b2), Create(d1), Create(d2), Create(sv1b), Create(sv2), run_time=0.7)
        self.rotulos(n1, n2, lv1b, lv2, ritmo=0.4)
        if lin["m"] is not None:
            sai(self, lin["m"], rt=0.3)
        p2 = [("@VOLTA ", WH), (r"1{,}7\ \mathrm{cm}", XR), ("@ · PASSA ", WH), (r"6{,}7\ \mathrm{cm}", XT)]
        L2 = frase_c(p2)
        lin["m"] = L2
        g = L2.submobjects
        self.escreve(L2, voos=[(n1[0], list(range(len(glifos(g[0])), len(glifos(g[0])) + len(glifos(g[1]))))),
                               (n2[0], list(range(len(glifos(g[0])) + len(glifos(g[1])) + len(glifos(g[2])), len(glifos(L2)))))],
                     ritmo=0.7, nota="1,7 cm e 6,7 cm do desenho")
        self.degrau("H.2", "congelado 0,70 s depois do choque: volta 1,7 cm · passa 6,7 cm")
        # H.3 · entrou 5,0 cm e saiu 6,7 cm?
        self.b()
        frase([("@ENTROU 5,0 cm E SAIU 6,7 cm?", WH)], rmax=1.6, reserva=1.6)
        self.degrau("H.3", "entrou 5,0 cm e saiu 6,7 cm?")
        self.ate_t(self.tb() - 1.0)
        self.marca("01_H1_saiu_maior")
        # H.4 · a pergunta nasce embaixo e sobe para o topo; o filme volta
        self.b()
        sai(self, lin["m"], b1, b2, d1, d2, n1, n2, rt=0.35)
        lin["m"] = None
        q = frase_c([("@QUEM DECIDE O QUE VOLTA E O QUE PASSA?", WH)])
        self.escs(q, rmax=1.0, reserva=8.0)
        q2 = topo_txt("QUEM DECIDE O QUE VOLTA E O QUE PASSA?", 24, y=3.05)
        ja_escrita(q2)
        fz = rel()
        rel.tmax = math.inf
        rel.base, rel.t0 = fz, self.tc()
        print(f"[solta] {self.lote} H1 {self.t:.2f} relógio volta a andar em t={rel():.3f}")
        self.play(Transform(q, q2), run_time=1.0)
        self.degrau("H.4", "a pergunta sobe para o topo; o filme volta (trem de pulsos continua)")
        self.fecha_ancora(keep=())
