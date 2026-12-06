"""yt_0090 · PB4 = B4-1 quem leva a energia é o grupo (barras K/U por conta + contorno da média num período) ·
B4-2 por que o nome é dispersão (palco extra-largo 12 m, cadeia × corda lisa, ciclo de 10 s) (alvos 15–16)."""
from p90 import *  # noqa: F401,F403
from p90 import _base_y  # noqa: F401

K04 = 2 * math.pi / 0.40
YB = -1.8
CONT_C = "#E8EEF8"          # contorno da média num período: branco fino (o ciano é só K e o ponto do grupo)


class Barras(VGroup):
    """Uma barra por conta (K ciano embaixo, U magenta em cima), de y = −2,05 para cima, largura 4 px a 1080p,
    e o contorno liso ciano = energia média num período (½ m ω² |ψ|², somada nos trens). Atualiza no lugar."""

    def __init__(self, cena, cad, esc, k0=K04):
        super().__init__()
        self._c = (lambda c_: (lambda: c_))(cena)
        self.cad, self.esc, self.k0 = cad, esc, k0
        n = len(cad.xb)
        self.hw = 3.0 / 120.0
        self.bk = VGroup(*[VMobject().set_fill(CIA, 1).set_stroke(width=0) for _ in range(n)])
        self.bu = VGroup(*[VMobject().set_fill(MAG, 1).set_stroke(width=0) for _ in range(n)])
        self.cont = VMobject().set_stroke(CONT_C, 2.0, 0.95)
        self.cont.joint_type = LineJointType.ROUND
        self.al = ValueTracker(1.0)
        self.add(self.bk, self.bu, self.cont)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        cad = self.cad
        t, xs, y, envs, yd, yb = cad.ult
        K, U = cm.energia_por_conta(y, yd)
        Kb, Ub = np.interp(cad.xb, xs, K), np.interp(cad.xb, xs, U)
        a = self.al.get_value()
        bx = cad.X(cad.xb)
        for i in range(len(cad.xb)):
            x0, x1 = bx[i] - self.hw, bx[i] + self.hw
            h1 = YB + self.esc * Kb[i]
            h2 = h1 + self.esc * Ub[i]
            self.bk[i].set_points_as_corners([P3(x0, YB), P3(x1, YB), P3(x1, max(YB + 1e-4, h1)), P3(x0, max(YB + 1e-4, h1)), P3(x0, YB)]).set_fill(CIA, a)
            self.bu[i].set_points_as_corners([P3(x0, h1), P3(x1, h1), P3(x1, max(h1 + 1e-4, h2)), P3(x0, max(h1 + 1e-4, h2)), P3(x0, h1)]).set_fill(MAG, a)
        xg = np.linspace(0, cad.pal.metros, 241)
        Em = np.interp(xg, xs, cm.energia_media(np.sqrt(sum(e ** 2 for e in envs)), self.k0))
        self.cont.set_points_as_corners(np.c_[cad.X(xg), YB + self.esc * Em, np.zeros(len(xg))]).set_stroke(CONT_C, 2.0, 0.95 * a)
        c_ = self._c()
        if c_ is not None and getattr(c_, "_em_play", False):
            q = int(round(c_.tc() * FPS))
            if c_._din_q.get("barras") != q:
                c_._din_q["barras"] = q
                vivos = sum(1 for e in envs if e.max() > 1e-6)
                c_.log_din.append(("energia", c_.lote, c_._aid, q, r4(t, 5), vivos, float(np.sum(K + U)),
                                   r4(float(xg[np.argmax(Em)]), 4), r4(float(Em.max()), 7)))
        return self


class PB4(C90P):
    ANTES = TITULOS["B3-3"]

    def corpo(self):
        self.b41()
        self.b42()

    # ═══════════════════ B4-1 · QUEM LEVA A ENERGIA (alvo 15) ═══════════════════
    def b41(self):
        self.an("B4-1")
        T_OFF = 7.15                     # o trem do alvo 15 está no meio do palco na marca
        rel = Relogio(self, t=T_OFF).liga()
        mot = mot_fila(0.40, 0.50, -0.5, 6.5, n=8)
        cad = Cadeia(self, LARGO.copia(y=1.5), mot, rel, mao=True, nome="B4-1 cadeia")
        pts = Pontos(self, cad, vphi(0.40), ntrens=8, auto=(0.3, -0.2), nome="B4-1")
        # escala: o maior pico instantâneo (≈ 2× o contorno) fica em ≈ −0,8 (alvo 15)
        P = cm.Pacote(0.40, 0.50, 2.5)
        xs, y, env, yd = P.em(3.0)
        K, U = cm.energia_por_conta(y, yd)
        esc = 1.4 * 1.25 / float((K + U).max())
        bar = Barras(self, cad, esc)
        base = Line(P3(-7.0, YB), P3(7.0, YB), stroke_width=1.2, color=GEO).set_stroke(opacity=0.8)
        ten = tg("ENERGIA POR CONTA", 0, -2.07, size=12.5, ha="left")
        tku = linha([("K", CIA), ("@ CINÉTICA   ", GEO), ("U", MAG), ("@ DO FIO", GEO)], size=20, tsize=12.5)
        poe_em(tku, 0, -2.07, "left")
        tku._coluna = False
        tco = tg("CONTORNO = MÉDIA NUM PERÍODO", 0, -1.0, size=12.0, cor=CONT_C, ha="left")
        lig = Line(ORIGIN, UP).set_stroke(CONT_C, 1.2, 0.0)

        def up_tco(m):
            d = pts.visivel("ciano")
            if d is None:
                m.set_opacity(0)
                lig.set_stroke(opacity=0)
                return
            pk = np.asarray(bar.cont.points)[:, :2]
            ip = int(np.argmax(pk[:, 1]))
            px_, py_ = float(pk[ip, 0]), float(pk[ip, 1])
            op = min(1.0, d.get_fill_opacity())
            x = min(7.5 - m.width, px_ + 0.75)
            m.move_to(P3(x + m.width / 2, py_ + 0.42)).set_opacity(op)
            lig.put_start_and_end_on(P3(px_ + 0.04, py_ + 0.03), P3(x + 0.10, py_ + 0.30)).set_stroke(CONT_C, 1.2, 0.9 * op)
            c = min(4.2, max(-5.6, d.get_center()[0]))
            poe_em(tku, c + 0.35, -2.07, "left")
            poe_em(ten, c - 1.95, -2.07, "left")
            for q in (tku, ten):
                q.set_opacity(op)
        lg = leg(LEG4, -7.6, -3.55)
        # B4-1.1 · onde está a energia? (barras e contorno nascem com a 1ª linha)
        self.b()
        full = Lcent([("@A ENERGIA ANDA COM ", WH), vg_, ("@   ·   SINAL = GRUPO", WH)], -2.75)
        La = poe_em(linha([("@A ENERGIA ANDA COM ", WH), vg_]), full.get_left()[0], -2.75, "left")
        Lb = poe_em(linha([("@·   SINAL = GRUPO", WH)]), La.get_right()[0] + 0.30, -2.75, "left")
        for m in (La, Lb):
            m._coluna = False
        self.add(cad, pts)
        self.titulo_e(TITULOS["B4-1"], La, antes=(cad.nasce(0.5), Create(base)))
        bar.al.set_value(0.0)
        self.add(bar)
        self.play(bar.al.animate.set_value(1.0), run_time=0.8)
        up_tco(tco)
        self.rotulos(ten, tku, ritmo=0.4)
        tco.add_updater(up_tco)
        self.add(lig)
        self.rotulos(tco, ritmo=0.4)
        self.rotulos(lg, ritmo=0.3)
        self.degrau("B4-1.1", "a energia anda com v_g: barras K/U por conta pulsam; o contorno (média num período) anda com o ponto ciano")
        # B4-1.2 · sinal = grupo
        self.b()
        self.escs(Lb, rmax=1.4)
        self.degrau("B4-1.2", "sinal = grupo")
        # B4-1.3 · v_φ pode passar de c; o sinal não + cartão do raio X
        self.b()
        L3 = Lcent([vf_, ("@ PODE PASSAR DE ", WH), c_, ("@; O SINAL NÃO", WH)], -3.30, x=0.1)
        box = RoundedRectangle(corner_radius=0.08, width=3.5, height=0.62).set_stroke(GEO, 1.3).set_fill(CARD, 0.96)
        box.move_to(P3(5.75, -3.24)).set_z_index(25)
        tc_ = linha([("@RAIO X NO VIDRO: ", WH), vf_, ">", c_, ("@ · ", WH), vg_, "<", c_], size=19, tsize=12.0)
        centro(tc_, 5.75, -3.30)
        tc_.set_z_index(26)
        self.escs(L3, rmax=1.3, reserva=3.0)
        self.play(DrawBorderThenFill(box), run_time=0.5)
        self.rotulos(tc_, ritmo=0.45)
        self.degrau("B4-1.3", "v_φ pode passar de c; o sinal não · cartão: raio X no vidro, v_φ > c, v_g < c")
        self.marca_fim("15_B4-1_energia_grupo", antes=1.0)
        self.fecha_ancora(keep=())

    # ═══════════════════ B4-2 · POR QUE O NOME É DISPERSÃO (alvo 16) ═══════════════════
    def b42(self):
        self.an("B4-2")
        t_ini = self.tc()

        def tau():
            return (self.tc() - t_ini) % 10.0

        def tfis():
            u = tau()
            return 0.0 if u >= 9.75 else min(u, 8.0)
        pA = XL
        pB = XL.copia(y=-0.7)
        PA_ = cm.Pacote(0.40, 0.25, 1.0, L=60.0, amp=AMP)
        PB_ = cm.Pacote(0.40, 0.25, 1.0, rel="lisa", dx=0.02, L=60.0, amp=AMP)
        mA = Motor(lambda t: (lambda r: (r[0], r[1], [r[2]], r[3]))(PA_.em(t)), AMP)
        mB = Motor(lambda t: (lambda r: (r[0], r[1], [r[2]], r[3]))(PB_.em(t)), AMP)
        cA = Cadeia(self, pA, mA, tfis, nome="B4-2 cadeia")
        cB = Cadeia(self, pB, mB, tfis, lisa=True, mf=0, r_lisa=0.03, w_lisa=1.6, nome="B4-2 lisa")
        cB.mistura_fio = False
        envA = Envoltoria(cA, w=1.3, op=0.75)

        def al_ciclo():
            u = tau()
            if u < 9.5:
                return 1.0
            if u < 9.75:
                return 1.0 - (u - 9.5) / 0.25
            return (u - 9.75) / 0.25
        for c in (cA, cB):
            c.add_updater(lambda m: m.al.set_value(al_ciclo()), index=0)
        envA.add_updater(lambda m: m.al.set_value(al_ciclo()), index=0)
        sai = VGroup()
        for pp in (pA, pB):
            X_ = float(pp.X(1.0))
            sai.add(DashedLine(P3(X_, pp.y - 0.5), P3(X_, pp.y + 0.5), dash_length=0.06, dashed_ratio=0.45).set_stroke(GEO, 1.0, 0.6))
        tsai = tg("SAÍDA", float(pA.X(1.0)), pA.y - 0.75, size=12.0)
        tA = tg("CADEIA", -7.6, 2.75, size=13.0, ha="left")
        tB = tg("CORDA LISA", -7.6, 0.35, size=13.0, ha="left")
        relog = VGroup(*[tg(f"t = {v / 10:.1f} s".replace(".", ","), -7.6, 2.42, size=12.5, ha="left") for v in range(81)])
        for m in relog:
            m.set_opacity(0)

        def up_relog(g):
            k = int(round(tfis() * 10))
            for i, m in enumerate(g):
                m.set_opacity(al_ciclo() if i == k else 0.0)
        relog.add_updater(up_relog)
        # chave: largura do trem de cima (±2σ da energia), só no fim do ciclo (8,0 s → 9,5 s)
        ch = VGroup(VMobject(), Line(ORIGIN, UP))
        tch = tg("MAIS LARGO E MAIS BAIXO", 0, 2.75, size=12.5, cor=X1)

        def up_ch(m):
            t, xs, y, envs, yd, yb = cA.ult
            w2 = envs[0] ** 2
            xm = float((xs * w2).sum() / w2.sum())
            sg = float(np.sqrt((w2 * (xs - xm) ** 2).sum() / w2.sum()))
            x0, x1 = float(pA.X(xm - 2 * sg)), float(pA.X(xm + 2 * sg))
            u = tau()
            op = 1.0 if 8.0 <= u < 9.5 else (max(0.0, 1 - (u - 9.5) / 0.25) if 9.5 <= u < 9.75 else 0.0)
            yy = 2.42
            m[0].set_points_as_corners([P3(x0, yy - 0.14), P3(x0, yy), P3(x1, yy), P3(x1, yy - 0.14)]).set_stroke(X1, 1.8, op)
            m[1].put_start_and_end_on(P3((x0 + x1) / 2, yy), P3((x0 + x1) / 2, yy + 0.11)).set_stroke(X1, 1.8, op)
            tch.move_to(P3((x0 + x1) / 2, yy + 0.30)).set_opacity(op)
            if getattr(self, "_em_play", False):
                q = int(round(self.tc() * FPS))
                if self._din_q.get("b42") != q:
                    self._din_q["b42"] = q
                    tB_, xsB, yB_, envB, _, _ = cB.ult
                    w2b = envB[0] ** 2
                    xmb = float((xsB * w2b).sum() / w2b.sum())
                    sgb = float(np.sqrt((w2b * (xsB - xmb) ** 2).sum() / w2b.sum()))
                    self.log_din.append(("b42", self.lote, self._aid, q, r4(t, 4), r4(sg, 5), r4(sgb, 5), r4(xm, 4), r4(xmb, 4)))
        ch.add_updater(up_ch)
        tch.add_updater(lambda m: None)
        lg = leg("VISTA DE CIMA · 12 m DE CORDA · AMPLIADO 8×", -7.6, -3.42)
        # B4-2.1 · cada pedaço do grupo tem seu v_g (os dois trens saem juntos de x = 1,0 m)
        self.b()
        full = Lcent([("@CADA PEDAÇO DO GRUPO TEM SEU ", WH), vg_, ("@  ·  O GRUPO SE ESPALHA", WH)], -2.2)
        La = poe_em(linha([("@CADA PEDAÇO DO GRUPO TEM SEU ", WH), vg_]), full.get_left()[0], -2.2, "left")
        Lb = poe_em(linha([("@·  O GRUPO SE ESPALHA", WH)]), La.get_right()[0] + 0.25, -2.2, "left")
        Lc3 = Lcent([("@CORDA LISA: NÃO SE ESPALHA", WH)], -2.85)
        for m in (La, Lb):
            m._coluna = False
        self.add(cA, cB, envA, ch, tch, relog)
        self.titulo_e(TITULOS["B4-2"], La, antes=(cA.nasce(0.5), cB.nasce(0.5)))
        self.play(*[Create(s) for s in sai], run_time=0.4)
        self.rotulos(tsai, tA, tB, lg, ritmo=0.3)
        self.degrau("B4-2.1", "cada pedaço do grupo tem seu v_g (trem estreito σ = 0,25 m, palco 12 m, ciclo de 10 s)")
        # B4-2.2 · o grupo se espalha
        self.b()
        self.escs(Lb, rmax=1.4)
        self.degrau("B4-2.2", "o grupo se espalha (em 8 s, 4,6× mais largo)")
        # B4-2.3 · corda lisa: não se espalha
        self.b()
        self.escs(Lc3, rmax=1.4)
        self.degrau("B4-2.3", "corda lisa: não se espalha")
        # B4-2.p1 · cartão da fibra óptica
        self.b()
        box = RoundedRectangle(corner_radius=0.08, width=3.2, height=0.62).set_stroke(GEO, 1.3).set_fill(CARD, 0.96)
        box.move_to(P3(5.9, -3.29)).set_z_index(25)
        tf = tg("FIBRA ÓPTICA: O PULSO ALARGA", 5.9, -3.35, size=12.5, cor=WH)
        tf.set_z_index(26)
        self.play(DrawBorderThenFill(box), run_time=0.5)
        self.rotulos(tf, ritmo=0.45)
        self.degrau("B4-2.p1", "cartão: fibra óptica, o pulso alarga")
        # marca no fim de um ciclo (t = 8,0 s de física), antes do fim da âncora
        fim = self.alvo / FPS - 1.0
        tt = self.tc()
        while True:
            u = (tt - t_ini) % 10.0
            if 8.05 <= u < 9.4 and tt <= fim:
                break
            tt += 1 / FPS
            if tt > fim:
                tt = fim
                break
        self.ate_t(tt)
        self.marca("16_B4-2_grupo_espalha")
        self.fecha_ancora(keep=())
