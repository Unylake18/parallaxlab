"""yt_0073 · PH (v2) = H1 gancho frio (três blocos, um compasso) · H2 trailer do curso inteiro (12 vinhetas + cartão) (alvos 01, 02_01–02_12, 03).
Vinhetas portadas de referencia/quadros_alvo_v1/vinhetas.py (mesma geometria), com o fenômeno animado de forma simples; cortes secos."""
from k73 import *  # noqa: F401,F403
from k73 import _base_y  # noqa: F401

AGUA, QUENTE, FRIO, VIDRO, PAPEL = "#7FC8FF", "#FF9A4D", "#5AA2FF", "#163541", "#0C2630"
RNG = np.random.default_rng(11)


def chaikin(pts, it=3, fechado=True):
    P = np.asarray(pts, float)
    for _ in range(it):
        Q = []
        n = len(P)
        rng_ = range(n) if fechado else range(n - 1)
        if not fechado:
            Q.append(P[0])
        for i in rng_:
            a, b = P[i], P[(i + 1) % n]
            Q += [0.75 * a + 0.25 * b, 0.25 * a + 0.75 * b]
        if not fechado:
            Q.append(P[-1])
        P = np.asarray(Q)
    return P


def linha_pts(P, cor, w=3.3, op=1.0):
    return VMobject().set_points_as_corners([P3(x, y) for x, y in P]).set_stroke(cor, w, op)


def forma(P, fc=None, ec=WH, w=3.3, fop=1.0, op=1.0):
    m = Polygon(*[P3(x, y) for x, y in P]).set_stroke(ec, w, op)
    return m.set_fill(fc, fop) if fc else m.set_fill(opacity=0)


def rret(x0, y0, w, h, fc=None, ec=None, sw=2.2, r=0.1, fop=1.0):
    m = RoundedRectangle(corner_radius=min(r, w / 2 - 1e-3, h / 2 - 1e-3), width=w, height=h).move_to(P3(x0 + w / 2, y0 + h / 2))
    m.set_stroke(ec or fc or WH, sw if ec else 0)
    return m.set_fill(fc, fop) if fc else m.set_fill(opacity=0)


def rot(s, x, y, cor=DIM, size=12, bold=False, linhas=None):
    if linhas:
        g = VGroup(*[txt(l_, size, cor, bold=bold) for l_ in linhas]).arrange(DOWN, buff=0.13)
        return g.move_to(P3(x, y))
    return txt(s, size, cor, bold=bold).move_to(P3(x, y))


def seta_v(x0, y0, dx, dy, cor, w=3.0, ponta=0.22, larg=0.18):
    return SetaF((x0, y0), (x0 + dx, y0 + dy), cor, w=w, ponta=ponta, larg=larg)


class PH(Base):
    CANTO = False

    def corpo(self):
        # ── H1 · três blocos, um compasso (alvo v2 01; C2) ───────────────────────────────────────────────
        self.an("H1")
        trio = []
        for piso, A, cor, nome in [(1, 0.5, X1, "PUXÃO 1"), (-1, 1.0, X, "PUXÃO 2"), (-3, 1.5, X2, "PUXÃO 3")]:
            bb = Bancada(piso=piso, parede=-7, eq=-1, rot_k=None, eq_lbl=False, xfim=3, hpar=1.5)
            trio.append((bb, A, cor, nome, piso))
        for bb, *_ in trio:
            self.add(bb)
        self.play(*[FadeIn(bb) for bb, *_ in trio], run_time=0.6)
        self.gb("a massa é a mesma")
        h = txt("MESMA MASSA, MESMA MOLA", TS(30), WH).move_to(P3(0, 3.0))
        self.pena(h, ritmo=0.6)
        self.gb("um eu puxei um pouquinho")
        h2 = txt("PUXÕES: 1, 2 E 3", TS(30), X).move_to(P3(0, 3.0))
        self.play(FadeOut(h), run_time=0.2)
        self.remove(h)
        nomes = VGroup(*[txt(n_, TS(17), c_) for _, _, c_, n_, p_ in trio])
        for nm, (_, _, _, _, p_) in zip(nomes, trio):
            nm.shift(RIGHT * (4 - nm.get_left()[0]) + UP * (p_ + 0.5 - nm.get_center()[1]))
        chs = VGroup(*[chave_h(-1, -1 + A, p_ - 0.22, c_, cima=False) for _, A, c_, _, p_ in trio])
        fant = VGroup(*[DashedVMobject(RoundedRectangle(corner_radius=0.06, width=1, height=1).move_to(P3(-1 + A, p_ + 0.5)), num_dashes=22).set_stroke(MAS, 1.9, 0.45)
                        for _, A, _, _, p_ in trio]).set_z_index(-1)
        self.pena(h2, ritmo=0.6, extra=[*[bb.d.animate(run_time=1.6).set_value(A) for bb, A, *_ in trio], FadeIn(nomes, run_time=0.8), Create(chs, run_time=1.2)])
        self.add(fant)
        self.gb("quem chega primeiro no meio")
        h3 = txt("QUEM CHEGA PRIMEIRO?", TS(30), WH).move_to(P3(0, 3.0))
        self.play(FadeOut(h2), run_time=0.2)
        self.remove(h2)
        self.pena(h3, ritmo=0.6)
        t_solta = self.t_gat("solta")
        for k_, n_ in enumerate(("3", "2", "1")):
            self.ate_t(t_solta - 3.0 + k_)
            c_ = MathTex(n_, font_size=FS(22)).set_color(DIM).move_to(P3(4.6, 3.0))
            self.add(c_)
            self.wait(0.6)
            self.remove(c_)
        # palco #1: soltos juntos
        Tv = 2.0
        self.gp("solta")
        st = {"base": 0.0, "t0": self.tc(), "r": 1.0}      # tempo do MHS: câmera lenta = taxa 0,25 (só a taxa muda)
        tmf = lambda: st["base"] + st["r"] * (self.tc() - st["t0"])

        def taxa(r):
            st["base"], st["t0"], st["r"] = tmf(), self.tc(), r
        w = 2 * PI / Tv
        for bb, A, *_ in trio:
            self.oscila(bb, A, w, 0.0, nome=f"H1 A={A}", taxa=tmf)

        def setav(bb, A, p_):
            def f():
                v = -0.7 * A * math.sin(w * tmf())
                x0, y0 = bb.xc(), p_ + 1.3
                g = VGroup()
                if abs(v) > 0.03:
                    g.add(SetaF((x0, y0), (x0 + v, y0), VEL, w=3.4, ponta=0.18, larg=0.15))
                lv = MathTex("v", font_size=FS(18)).set_color(VEL)
                if v <= 0:
                    lv.shift(RIGHT * (x0 + 0.14 - lv.get_left()[0]) + UP * (p_ + 1.2 - lv.get_bottom()[1] - 0.0))
                else:
                    lv.shift(RIGHT * (x0 - 0.14 - lv.get_right()[0]) + UP * (p_ + 1.2 - lv.get_bottom()[1]))
                g.add(lv)
                return g
            return f
        vs = VGroup(*[always_redraw(setav(bb, A, p_)) for bb, A, _, _, p_ in trio])
        eqs = [bb.leq for bb, *_ in trio]
        self.cruz = []

        def pisca(m):        # passagem simultânea pelo centro: a linha troca de opacidade por 1–2 quadros (sem brilho)
            ph = (w * tmf() - PI / 2) / PI
            on = tmf() > 0.1 and abs(ph - round(ph)) * (Tv / 2) <= st["r"] / FPS * 1.01
            for e in eqs:
                e.set_stroke(opacity=1.0 if on else 0.75, width=2.4 if on else 1.6)
        trio[0][0].add_updater(pisca)
        sinais = [1, 1, 1]

        def cruza(m):
            xs_ = [bb.d.get_value() for bb, *_ in trio]
            for i_, x_ in enumerate(xs_):
                s_ = 1 if x_ > 0 else -1
                if s_ != sinais[i_]:
                    self.cruz.append((i_, int(round(self.tc() * FPS)), round(tmf(), 4)))
                    sinais[i_] = s_
        trio[2][0].add_updater(cruza)
        # palco #2: no 1º cruzamento, as setas v (∝ A) nascem coladas aos blocos e as chaves de amplitude saem
        self.gp("empate")
        self.corre_ate(lambda: tmf() >= Tv / 4 - 1e-6, tmax=2)
        self.add(vs)
        self.play(FadeOut(chs), run_time=0.4)
        self.remove(chs)
        self.ate_t(t_solta + 2 * Tv)
        # câmera lenta (0,25×) na terceira chegada ao centro: só a taxa do tempo do MHS muda
        taxa(0.25)
        self.corre_ate(lambda: tmf() >= 2 * Tv + Tv / 4 - 1e-6, tmax=4)
        self.marca("01_H1_tres_blocos")
        self.wait(1.4)
        taxa(1.0)
        self.gp("isso não é truque de animação")
        self.play(FadeOut(nomes), run_time=0.5)
        self.remove(nomes)
        # ── H2 · trailer ─────────────────────────────────────────────────────────────────────────────────
        self._fecha()
        self.an("H2")
        self.gp("olha só para onde esse bloco vai levar a gente")
        sai13 = [trio[0][0], trio[2][0], vs[0], vs[2], fant[0], fant[2]]
        self.play(*[FadeOut(m) for m in sai13], run_time=0.5)
        for m in sai13:
            m.clear_updaters()
        self.remove(*sai13)
        por = {}
        for i_, q_, tmv in self.cruz:
            por.setdefault(i_, []).append((q_, tmv))
        print("[mhs] H1 passagens por x = 0 (quadro do lote, tempo do MHS):")
        for k_ in range(min(len(v) for v in por.values())):
            qs = [por[i_][k_][0] for i_ in range(3) if k_ < len(por.get(i_, []))]
            print(f"[mhs] H1 passagem {k_ + 1}: quadros {qs} -> {'MESMO QUADRO' if len(set(qs)) == 1 else 'DIFERENTES'}")
        vin = [
            ("um pêndulo que desenha sozinho", "OSCILAÇÕES E ONDAS", "UM PÊNDULO QUE DESENHA", self.v_harmonografo),
            ("uma taça de cristal que quebra", "OSCILAÇÕES E ONDAS", "POR QUE UMA TAÇA QUEBRA COM UM SOM?", self.v_taca),
            ("dois pêndulos que ficam passando", "OSCILAÇÕES E ONDAS", "DOIS PÊNDULOS QUE PASSAM A BOLA", self.v_pendulos),
            ("uma onda que viaja sem que a corda", "OSCILAÇÕES E ONDAS", "A ONDA ANDA. A CORDA NÃO.", self.v_corda),
            ("por que um violão só toca", "OSCILAÇÕES E ONDAS", "POR QUE O VIOLÃO SÓ TOCA CERTAS NOTAS?", self.v_harmonicos),
            ("o estrondo de um avião supersônico", "OSCILAÇÕES E ONDAS", "O ESTRONDO DO AVIÃO SUPERSÔNICO", self.v_mach),
            ("como um navio de aço", "FLUIDOS", "COMO UM NAVIO DE AÇO FLUTUA?", self.v_navio),
            ("por que o filete da torneira afina", "FLUIDOS", "POR QUE O FILETE DA TORNEIRA AFINA?", self.v_filete),
            ("o que é temperatura lá no fundo", "CALOR E TERMODINÂMICA", "O QUE É TEMPERATURA, LÁ NO FUNDO?", self.v_temperatura),
            ("por que a bomba de bicicleta esquenta", "CALOR E TERMODINÂMICA", "POR QUE A BOMBA DE BICICLETA ESQUENTA?", self.v_bomba),
            ("por que nenhum motor do mundo", "CALOR E TERMODINÂMICA", "POR QUE NENHUM MOTOR CHEGA A 100%?", self.v_motor),
            ("por que o metal parece mais frio", "CALOR E TERMODINÂMICA", "POR QUE O METAL PARECE MAIS FRIO QUE A MADEIRA?", self.v_metal),
        ]
        for i_, (fr, ato, perg, fn) in enumerate(vin):
            t_prox = self.t_gat(vin[i_ + 1][0]) if i_ + 1 < len(vin) else self.t_gat("isso é física dois")
            self.gb(fr)
            self.corta()                                    # corte seco
            for bb, *_ in trio:
                self.para(bb)
            self.add(txt(ato, TS(19), TURQ).move_to(P3(0, 4.12)).align_to(P3(-7.68, 0), LEFT).set_z_index(40))
            q = txt(perg, TS(30), WH).move_to(P3(0, 3.05))
            print(f"[vinheta] {i_ + 1:02d} {self.t:.2f} {ato} · {perg}")
            fn(q, t_prox)
            self.marca(f"02_{i_ + 1:02d}_vinheta")
        # cartão final do trailer (alvo 03): a bancadinha entra aqui e segue no A1
        self.gb("isso é física dois")
        self.corta()
        c1 = txt("FÍSICA II", TS(66), WH).move_to(P3(0, 1.5))
        c2 = txt("OSCILAÇÕES · ONDAS · FLUIDOS · TERMODINÂMICA", TS(26), WH).move_to(P3(0, 0.5))
        c3 = txt("DO BLOCO NA MOLA AO MOTOR TÉRMICO", TS(26), TURQ).move_to(P3(0, -0.25))
        c4 = txt("13 MÓDULOS · TEORIA E EXERCÍCIOS", TS(16), DIM, bold=False).move_to(P3(0, -1.0))
        print(f"[trailer] altura de FÍSICA II = {c1.height * 120:.1f} px a 1080p")
        bk = self.bancadinha()
        self.add(bk)
        self.pena(c1, ritmo=0.6, extra=[FadeIn(bk, run_time=0.5)])
        self.pena(c2, c3, ritmo=0.4)
        self.pena(c4, ritmo=0.4)
        self.wait(1.0)
        self.marca("03_H2_cartao_curso")
        self._fecha()          # final: o cartão fica até o último quadro; o PA o recebe inteiro e o apaga quando o logo entra (sem palco vazio)

    def sai_fim(self, rt=0.4):
        self._fecha(antes=rt)
        self.limpa(rt=rt)

    # ── vinhetas (cada uma ocupa a tela inteira até o próximo gatilho) ────────────────────────────────────
    def _rel(self):
        t0 = self.tc()
        return lambda: self.tc() - t0

    def _fecha_vin(self, t_prox):
        self.ate_t(t_prox)

    def v_harmonografo(self, q, t_prox):
        pn = rret(-4.1, -3.35, 8.2, 5.7, fc=PAPEL, ec=GEO, sw=1.7, r=0.12)
        t = np.linspace(0, 120, 6000)
        d = np.exp(-np.log(1 / 0.15) * t / 120)              # termina em 15 % da amplitude, perto do centro
        xs, ys = 3.3 * d * np.sin(3 * t + PI / 4), -0.5 + 2.35 * d * np.sin(2 * t)
        tl = self._rel()
        dur = max(1.0, t_prox - self.tc() - 0.6)
        k = lambda: max(2, min(len(t), int(len(t) * tl() / dur)))
        PIV = (5.0, 2.0)
        tr = always_redraw(lambda: VMobject().set_points_as_corners([P3(a, b) for a, b in zip(xs[:k()], ys[:k()])]).set_stroke(X1, 1.4, 0.95))
        pen = always_redraw(lambda: VGroup(seg((xs[k() - 1], ys[k() - 1]), PIV, STEEL, 3.0),
                                           Circle(radius=0.11).set_stroke(X1, 2.6).set_fill(WH, 1).move_to(P3(xs[k() - 1], ys[k() - 1])),
                                           Circle(radius=0.08).set_stroke(GEO, 1.9).set_fill(STEEL, 1).move_to(P3(*PIV))))
        self.add(pn, tr, pen)
        self.pena(q, ritmo=0.45)
        self._fecha_vin(t_prox)

    def v_taca(self, q, t_prox):
        cx = 2.2

        def taca_pts(esc):
            L_ = [(cx - 1.15 * esc, 1.75), (cx - 1.22 * esc, 1.0), (cx - 1.05 * esc, 0.1), (cx - 0.55, -0.45), (cx - 0.1, -0.62)]
            R_ = [(2 * cx - x_, y_) for x_, y_ in L_[::-1]]
            return chaikin(L_ + R_, 4, False)
        tl = self._rel()
        amp = lambda: 0.09 * min(1.0, tl() / 6.0)
        esc = lambda: 1 + amp() * math.sin(2 * PI * tl() / 0.5)
        corpo = always_redraw(lambda: VGroup(forma(taca_pts(esc()), fc=VIDRO, ec=STEEL, w=3.6, fop=0.85)))
        borda = always_redraw(lambda: Ellipse(width=2.3 * esc(), height=0.32 * (2 - esc())).set_stroke(STEEL, 3.0).set_fill("#1C4150", 1).move_to(P3(cx, 1.75)))
        alt = VGroup(*[DashedVMobject(linha_pts(taca_pts(e_), WH, 1.7, 0.55), num_dashes=40).set_stroke(WH, 1.7, 0.55) for e_ in (1.09, 0.91)])
        haste = Rectangle(width=0.16, height=1.95, stroke_width=0).set_fill(STEEL, 1).move_to(P3(cx, -2.55 + 0.975))
        base = Ellipse(width=1.9, height=0.34).set_stroke(STEEL, 3.3).set_fill(VIDRO, 1).move_to(P3(cx, -2.6))
        sx, sy = -5.2, 0.2
        cx_ = rret(sx - 0.9, sy - 1.0, 0.8, 2.0, fc=BLOCO, ec=STEEL, sw=3.0)
        cone = Polygon(P3(sx - 0.1, sy - 0.5), P3(sx + 0.5, sy - 1.05), P3(sx + 0.5, sy + 1.05), P3(sx - 0.1, sy + 0.5)).set_stroke(STEEL, 3.0).set_fill("#22303C", 1)
        arcos = [Arc(radius=r, start_angle=-28 * DEGREES, angle=56 * DEGREES, arc_center=P3(sx + 0.5, sy)).set_stroke(WH, 2.5, 0.85 - 0.1 * k_)
                 for k_, r in enumerate(np.arange(1.0, 5.0, 0.65))]
        self.add(cx_, cone, haste, base, alt, corpo, borda)
        self.pena(q, ritmo=0.45)
        for a_ in arcos:
            self.play(Create(a_), run_time=0.35)
        self._fecha_vin(t_prox)

    def v_pendulos(self, q, t_prox):
        sup = Rectangle(width=8.4, height=0.18, stroke_width=0).set_fill(STEEL, 1).move_to(P3(0, 2.14))
        hach = VGroup(*[seg((xh, 2.23), (xh + 0.22, 2.45), STEEL, 1.7) for xh in np.arange(-4.1, 4.2, 0.35)])
        Lp, piv = 4.0, [(-1.9, 2.05), (1.9, 2.05)]
        tl = self._rel()
        dur = max(1.0, t_prox - self.tc() - 0.8)
        w0, Om, th0 = 2 * PI / 1.3, (PI / 2) / dur, math.radians(20)
        ang = lambda: (th0 * math.cos(Om * tl()) * math.cos(w0 * tl()), th0 * math.sin(Om * tl()) * math.sin(w0 * tl()))

        def cena():
            a1, a2 = ang()
            bobs = [(px_ + Lp * math.sin(a_), py_ - Lp * math.cos(a_)) for (px_, py_), a_ in zip(piv, (a1, a2))]
            g = VGroup()
            for (px_, py_), (bx_, by_) in zip(piv, bobs):
                g.add(seg((px_, py_), (bx_, by_), GEO, 2.5), Dot(P3(px_, py_), radius=0.07, color=STEEL),
                      Circle(radius=0.38).set_stroke(MAS, 3.6).set_fill(BLOCO, 1).move_to(P3(bx_, by_)))
            f_ = 0.5
            a1p = (piv[0][0] + f_ * (bobs[0][0] - piv[0][0]), piv[0][1] + f_ * (bobs[0][1] - piv[0][1]))
            a2p = (piv[1][0] + f_ * (bobs[1][0] - piv[1][0]), piv[1][1] + f_ * (bobs[1][1] - piv[1][1]))
            tt_ = np.linspace(0, 1, 31)
            off_ = np.r_[0, 0, [0.11 * (-1) ** i for i in range(27)], 0, 0]
            dxs, dys = a2p[0] - a1p[0], a2p[1] - a1p[1]
            nrm = math.hypot(dxs, dys)
            g.add(linha_pts(list(zip(a1p[0] + dxs * tt_ - dys / nrm * off_, a1p[1] + dys * tt_ + dxs / nrm * off_)), STEEL, 2.5))
            return g
        pd = always_redraw(cena)
        en = CurvedArrow(P3(-1.9 + 1.2, -2.6), P3(1.9 - 0.2, -2.6), angle=0.4, tip_length=0.25, stroke_width=3.0, color=ANG)
        en.get_tip().set_fill(ANG, 1)
        le = txt("ENERGIA", TS(16), ANG).move_to(P3(0, -3.05))
        self.add(sup, hach, pd)
        self.pena(q, ritmo=0.45)
        self.play(Create(en), FadeIn(le), run_time=0.8)
        self._fecha_vin(t_prox)

    def v_corda(self, q, t_prox):
        paredes = VGroup(*[Rectangle(width=0.18, height=2.2, stroke_width=0).set_fill(STEEL, 1).move_to(P3(xp, -2.6 + 1.1)) for xp in (-6.9, 6.9)])
        xs = np.linspace(-6.8, 6.8, 49)
        ia = int(np.argmin(abs(xs - (-0.1))))
        tl = self._rel()
        dur = max(1.0, t_prox - self.tc() - 0.3)
        x0 = lambda: -5.0 + 7.5 * min(1.0, tl() / dur)
        f = lambda x: -1.4 + 1.6 * math.exp(-((x - x0()) / 1.05) ** 2)

        def cena():
            xx = np.linspace(-6.8, 6.8, 300)
            g = VGroup(linha_pts([(a, f(a)) for a in xx], GEO, 2.0))
            for k_, x_ in enumerate(xs):
                g.add(Dot(P3(x_, f(x_)), radius=0.15 if k_ == ia else 0.1, color=ANG if k_ == ia else WH).set_z_index(2 if k_ == ia else 1))
            return g
        cd = always_redraw(cena)
        dupla = DoubleArrow(P3(xs[ia], -1.45), P3(xs[ia], 0.25), buff=0, stroke_width=2.5, tip_length=0.2, color=ANG).set_z_index(0)
        sf = seta_v(2.6, 0.55, 1.8, 0, WH, w=3.3)
        l1 = rot("A FORMA ANDA", 3.5, 0.95, DIM, TS(14))
        l2 = rot("A CONTA SÓ SOBE E DESCE", xs[ia], -2.0, ANG, TS(14))
        self.add(paredes, dupla, cd)
        self.pena(q, ritmo=0.45, extra=[Create(sf, run_time=0.6), FadeIn(l1, run_time=0.6), FadeIn(l2, run_time=0.6)])
        self._fecha_vin(t_prox)

    def v_harmonicos(self, q, t_prox):
        xL, xR = -5.4, 5.8
        tl = self._rel()
        w1 = 2 * PI / 1.2
        g_all = []
        for n_, yc in ((1, 1.45), (2, -0.35), (3, -2.15)):
            xx = np.linspace(xL, xR, 300)
            env = 0.62 * np.sin(n_ * PI * (xx - xL) / (xR - xL))
            faixa = Polygon(*[P3(a, yc + abs(e)) for a, e in zip(xx, env)], *[P3(a, yc - abs(e)) for a, e in zip(xx[::-1], env[::-1])]).set_stroke(width=0).set_fill(X, 0.10)
            sombra = linha_pts(list(zip(xx, yc - env)), X, 2.0, 0.45)
            corda = always_redraw(lambda n_=n_, yc=yc, xx=xx, env=env: linha_pts(list(zip(xx, yc + env * math.cos(n_ * w1 * tl()))), X, 3.6))
            nos = VGroup(*[Dot(P3(xL + k_ * (xR - xL) / n_, yc), radius=0.08, color=WH) for k_ in range(n_ + 1)])
            post = VGroup(*[Rectangle(width=0.14, height=0.8, stroke_width=0).set_fill(STEEL, 1).move_to(P3(xp, yc)) for xp in (xL, xR)])
            lb = txt(f"{n_}º", TS(20), DIM)
            lb.shift(RIGHT * (xL - 0.5 - lb.get_right()[0]) + UP * (yc - lb.get_center()[1]))
            g_all.append(VGroup(faixa, sombra, post, nos, lb, corda))
        nota = rot("PONTOS BRANCOS: OS NÓS, ONDE A CORDA NÃO SE MEXE", (xL + xR) / 2, -3.2, DIM, TS(13))
        self.add(g_all[0])
        self.pena(q, ritmo=0.45)
        self.wait(0.6)
        self.add(g_all[1])
        self.play(FadeIn(g_all[1][:5]), run_time=0.4)
        self.wait(0.8)
        self.add(g_all[2])
        self.play(FadeIn(g_all[2][:5]), FadeIn(nota), run_time=0.4)
        self._fecha_vin(t_prox)

    def v_mach(self, q, t_prox):
        gy, vs, vf = -0.4, 0.42, 0.95
        tl = self._rel()
        U = 0.7                                  # 1 unidade de tempo da geometria do alvo = 0,7 s de vídeo
        tip0 = 4.2 - 7 * vf
        tip = lambda: tip0 + vf * min(7.0, tl() / U)
        mu = math.asin(vs / vf)
        dxm = min(6.6, 2.6 / math.tan(mu))
        pl = [(.75, 0), (.45, .07), (.0, .1), (-.15, .62), (-.35, .62), (-.3, .1), (-.75, .09), (-.85, .3), (-.95, .3), (-.92, .07), (-1.0, 0)]
        pl = pl + [(x_, -y_) for x_, y_ in pl[::-1][1:-1]]

        def cena():
            tu = min(7.0, tl() / U)
            g = VGroup()
            for k_ in range(0, int(tu) + 1):
                r = vs * (tu - k_)
                if r > 0.02:
                    g.add(Circle(radius=r).set_stroke(WH, 1.8, max(0.25, 0.85 - 0.065 * (tu - k_))).move_to(P3(tip0 + vf * k_, gy)))
            ext = min(dxm, vf * tu)
            for sg in (1, -1):
                g.add(seg((tip(), gy), (tip() - ext, gy + sg * ext * math.tan(mu)), FC, 3.6))
            g.add(Polygon(*[P3(tip() - 0.5 + x_ * 0.675, gy + y_ * 0.675) for x_, y_ in pl]).set_stroke(WH, 2.0).set_fill(GEO, 1))
            return g
        cn = always_redraw(cena)
        rk, ck = vs * 7, 4.2 - vf * 7
        an_ = math.radians(-60)
        pk = (ck + rk * math.cos(an_), gy + rk * math.sin(an_))
        sfn = seta_v(pk[0] + 0.9, pk[1] - 0.35, -0.8, 0.3, DIM, w=1.7, ponta=0.14, larg=0.11)
        nota = txt("FRENTES DE SOM DEIXADAS PARA TRÁS", TS(13), DIM, bold=False)
        nota.shift(RIGHT * (pk[0] + 1.0 - nota.get_left()[0]) + UP * (pk[1] - 0.4 - nota.get_center()[1]))
        self.add(cn)
        self.pena(q, ritmo=0.45)
        self.ate_t(min(t_prox - 1.0, self.tc() + 7 * U - 0.8))
        self.play(Create(sfn), FadeIn(nota), run_time=0.6)
        self._fecha_vin(t_prox)

    def v_navio(self, q, t_prox):
        xw = np.linspace(-8, 8, 400)
        yw = 0.05 * np.sin(3 * xw)
        agua = Polygon(*[P3(a, b) for a, b in zip(xw, yw)], P3(8, -3.55), P3(-8, -3.55)).set_stroke(width=0).set_fill(AGUA, 0.08)
        casco = [(-2.6, 1.0), (-2.45, -.4), (-2.0, -1.45), (-1.0, -1.85), (1.0, -1.85), (2.0, -1.45), (2.45, -.4), (2.6, 1.0)]
        P = chaikin(casco, 3, True)
        xc_ = max(abs(x_) for x_, y_ in P if abs(y_) < 0.08) + 0.04
        lagua = VGroup(linha_pts([(a, b) for a, b in zip(xw, yw) if a < -xc_], AGUA, 2.8), linha_pts([(a, b) for a, b in zip(xw, yw) if a > xc_], AGUA, 2.8))
        hull = forma(P, fc=BLOCO, ec=STEEL, w=3.6)
        cab = VGroup(Rectangle(width=2.6, height=0.75).set_stroke(STEEL, 2.8).set_fill("#24313E", 1).move_to(P3(0, 1.375)),
                     Rectangle(width=1.4, height=0.45).set_stroke(STEEL, 2.8).set_fill("#24313E", 1).move_to(P3(0, 1.975)),
                     *[Rectangle(width=0.24, height=0.22, stroke_width=0).set_fill("#4D6A7A", 1).move_to(P3(xj, 1.36)) for xj in (-1.0, -0.5, 0, 0.5, 1.0)],
                     seg((0, 2.2), (0, 2.55), STEEL, 2.8))
        setas = []
        for t_ in np.linspace(0.08, 0.92, 13):
            i_ = int(t_ * (len(P) - 1))
            x_, y_ = P[i_]
            if y_ > -0.05 or abs(x_) > 2.7:
                continue
            j_ = min(i_ + 1, len(P) - 1)
            tx, ty = P[j_] - P[i_]
            n_ = math.hypot(tx, ty)
            nx, ny = ty / n_, -tx / n_
            if nx * x_ + ny * (y_ + 0.6) < 0:
                nx, ny = -nx, -ny
            Lr = 0.25 + 0.3 * (-y_)
            setas.append((y_, seta_v(x_ + nx * (Lr + 0.08), y_ + ny * (Lr + 0.08), -nx * Lr, -ny * Lr, FC, w=2.8, ponta=0.16, larg=0.13)))
        setas.sort(key=lambda s_: -s_[0])
        emp = seta_v(0, -1.4, 0, 1.9, FC, w=6.0, ponta=0.32, larg=0.28)
        lemp = txt("EMPUXO", TS(15), FC)
        lemp.shift(RIGHT * (0.3 - lemp.get_left()[0]) + UP * (-0.6 - lemp.get_center()[1]))
        nota = txt("A ÁGUA EMPURRA MAIS ONDE É MAIS FUNDO", TS(14), DIM, bold=False).move_to(P3(0, -3.15))
        self.add(agua, hull, cab, lagua)
        self.pena(q, ritmo=0.45)
        for _, s_ in setas:
            self.play(Create(s_), run_time=0.22)
        self.play(FadeIn(nota), run_time=0.4)
        self.ate_t(min(t_prox - 1.4, self.tc() + 2.0))
        self.play(Create(emp), FadeIn(lemp), run_time=0.8)
        self._fecha_vin(t_prox)

    def v_filete(self, q, t_prox):
        cano = [(-4.35, 2.25), (-1.0, 2.25), (-.25, 2.2), (.2, 1.85), (.25, 1.45), (-.25, 1.45), (-.3, 1.7), (-.6, 1.85), (-1.0, 1.9), (-4.35, 1.9)]
        tor = VGroup(Rectangle(width=0.25, height=1.1, stroke_width=0).set_fill(STEEL, 1).move_to(P3(-4.475, 2.1)),
                     forma(chaikin(cano, 2, True), fc="#2A3A48", ec=STEEL, w=3.0),
                     Rectangle(width=0.14, height=0.3, stroke_width=0).set_fill(STEEL, 1).move_to(P3(-2.03, 2.4)),
                     rret(-2.55, 2.52, 1.05, 0.14, fc=STEEL, r=0.07))
        pia = VGroup(seg((-1.6, -3.0), (1.6, -3.0), STEEL, 3.6),
                     *[Arc(radius=0.25, start_angle=(0 if sg > 0 else PI / 2), angle=PI / 2, arc_center=P3(sg * 0.32, -3.0)).stretch(0.8, 1).set_stroke(AGUA, 2.2)
                       for sg in (-1, 1)])
        y0 = 1.45
        yy = np.linspace(y0, -3.0, 200)
        vv = np.sqrt(1 + 5.0 * (y0 - yy))
        ww = 0.5 / np.sqrt(vv)
        tl = self._rel()
        cresce = lambda: min(1.0, tl() / 1.5)

        def jato():
            n = max(2, int(len(yy) * cresce()))
            return Polygon(*[P3(-w_ / 2, y_) for w_, y_ in zip(ww[:n], yy[:n])], *[P3(w_ / 2, y_) for w_, y_ in zip(ww[:n][::-1], yy[:n][::-1])]).set_stroke(width=0).set_fill(AGUA, 0.9)
        jt = always_redraw(jato)
        fat = VGroup()
        for yf in (0.52, -2.5):
            k_ = int(np.argmin(abs(yy - yf)))
            el = Ellipse(width=ww[k_] + 0.1, height=0.12).set_stroke(WH, 2.2).move_to(P3(0, yf))
            la = txt("ÁREA", TS(11), DIM, bold=False)
            la.shift(RIGHT * (-(ww[k_] + 0.1) / 2 - 0.2 - la.get_right()[0]) + UP * (yf - la.get_center()[1]))
            fat.add(el, la)
        pts, yt, vt = [], y0 - 0.2, 0.45
        for _ in range(6):
            pts.append(Dot(P3(0, yt), radius=0.055, color=WH).set_z_index(3))
            yt -= vt
            vt += 0.1
        nota = txt("UM PONTO A CADA MESMO INTERVALO DE TEMPO", TS(12), DIM, bold=False)
        nota.shift(RIGHT * (0.45 - nota.get_left()[0]) + UP * (-0.4 - nota.get_center()[1]))
        self.add(tor, pia, jt)
        self.pena(q, ritmo=0.45)
        for p_ in pts:
            self.add(p_)
            self.play(FadeIn(p_), run_time=0.3)
        self.play(FadeIn(nota), Create(fat[0]), Create(fat[2]), FadeIn(fat[1]), FadeIn(fat[3]), run_time=0.6)
        self._fecha_vin(t_prox)

    def _moleculas(self, x0, x1, y0, y1, nx, ny, vel, tl, jit=0.3, borda=0.4, ytopo=None, ganho=None):
        """grade nx × ny com sorteio de ±jit, a ≥ borda das paredes, afastamento mínimo 0,7 u; setas curtas que não saem da caixa."""
        pos = []
        gx_ = np.linspace(x0 + borda + jit, x1 - borda - jit, nx)
        gy_ = np.linspace(y0 + borda + jit, y1 - borda - jit, ny)
        for xg in gx_:
            for yg in gy_:
                for _ in range(200):
                    p_ = (xg + RNG.uniform(-jit, jit), yg + RNG.uniform(-jit, jit))
                    if all(math.hypot(p_[0] - q_[0], p_[1] - q_[1]) > 0.7 for q_ in pos):
                        break
                pos.append(p_)
        dirs = [RNG.uniform(0, 2 * PI) for _ in pos]
        lens = [min(vel * RNG.uniform(0.75, 1.15), borda - 0.05) for _ in pos]
        rapidez = 1.4

        def refl(u, a, b):
            L_ = max(1e-3, b - a)
            m = (u - a) % (2 * L_)
            return a + (m if m <= L_ else 2 * L_ - m), (1 if m <= L_ else -1)

        def cena():
            g = VGroup()
            yt_ = ytopo() if ytopo else y1
            k = ganho() if ganho else 1.0
            for (px_, py_), a_, l_ in zip(pos, dirs, lens):
                s_ = rapidez * l_ * k
                xx, sx = refl(px_ + s_ * math.cos(a_) * tl(), x0 + borda, x1 - borda)
                yy_, sy = refl(py_ + s_ * math.sin(a_) * tl(), y0 + borda, max(y0 + borda + 0.05, yt_ - borda))
                dx, dy = l_ * math.cos(a_) * sx, l_ * math.sin(a_) * sy
                g.add(seta_v(xx, yy_, dx, dy, WH, w=1.8, ponta=0.13, larg=0.1), Dot(P3(xx, yy_), radius=0.09, color=WH))
            return g
        return always_redraw(cena)

    def v_temperatura(self, q, t_prox):
        tl = self._rel()
        objs = VGroup()
        for x0, cor, vel, niv in ((-6.6, FRIO, 0.32, 0.8), (0.6, QUENTE, 0.8, 2.4)):
            objs.add(rret(x0, -2.9, 4.6, 4.9, fc="#0A1E28", ec=cor, sw=3.3, r=0.18))
            objs.add(self._moleculas(x0, x0 + 4.6, -2.9, 2.0, 4, 3, vel * 1.4, tl, jit=0.3, borda=0.55))
            xt, yb = x0 + 5.3, -2.55
            objs.add(rret(xt - 0.13, yb, 0.26, 3.0, fc="#0A1E28", ec=GEO, sw=2.2, r=0.13), Circle(radius=0.26).set_stroke(GEO, 2.2).set_fill(cor, 1).move_to(P3(xt, yb)),
                     rret(xt - 0.06, yb, 0.12, niv, fc=cor, r=0.06), *[seg((xt + 0.13, yb + 0.5 * k_), (xt + 0.25, yb + 0.5 * k_), GEO, 1.4) for k_ in range(1, 6)])
        objs.add(rot("FRIO: DEVAGAR", -4.3, -3.3, FRIO, TS(19), bold=True), rot("QUENTE: RÁPIDO", 2.9, -3.3, QUENTE, TS(19), bold=True))
        self.add(objs)
        self.pena(q, ritmo=0.45)
        self._fecha_vin(t_prox)

    def v_bomba(self, q, t_prox):
        bx0, bx1, yb, yt_ = -5.2, -3.6, -3.0, 1.2
        tl = self._rel()
        dur = max(1.0, t_prox - self.tc() - 1.2)
        u = lambda: min(1.0, tl() / dur)
        yp = lambda: 0.0 - 0.5 * u()      # o pistão desce de 0,6 a −0,5 (alvo)
        cil = rret(bx0, yb, bx1 - bx0, yt_ - yb, fc="#0A1E28", ec=STEEL, sw=3.6, r=0.12)
        pist = always_redraw(lambda: VGroup(rret(bx0, yb, bx1 - bx0, yp() - yb, fc=QUENTE, r=0.1, fop=0.06 + 0.12 * u()),
                                            Rectangle(width=bx1 - bx0 - 0.1, height=0.18, stroke_width=0).set_fill(STEEL, 1).move_to(P3((bx0 + bx1) / 2, yp() + 0.09)),
                                            Rectangle(width=0.14, height=2.2, stroke_width=0).set_fill(STEEL, 1).move_to(P3((bx0 + bx1) / 2, yp() + 0.18 + 1.1)),
                                            rret(bx0 - 0.5, yp() + 2.43, bx1 - bx0 + 1.0, 0.28, fc=STEEL, r=0.14)))
        mol = self._moleculas(bx0, bx1, yb, -0.5, 2, 3, 0.3, tl, jit=0.08, borda=0.42, ytopo=yp, ganho=lambda: 1.0 + 0.6 * u())
        sd = seta_v(bx1 + 0.55, 2.3, 0, -1.2, WH, w=3.6)
        tx_, ty_ = -1.2, -1.5
        mang = linha_pts(chaikin([(bx1, -2.7), (-2.7, -2.8), (-2.1, -2.55), (tx_ - 0.55, ty_ - 0.62)], 3, False), STEEL, 4.6)
        pneu = VGroup(Circle(radius=0.95).set_stroke("#3A4652", 16), Circle(radius=0.72).set_stroke(STEEL, 2.2),
                      *[seg((tx_, ty_), (tx_ + 0.7 * math.cos(math.radians(a_)), ty_ + 0.7 * math.sin(math.radians(a_))), STEEL, 1.1, 0.7) for a_ in range(0, 360, 30)],
                      Dot(P3(tx_, ty_), radius=0.1, color=STEEL))
        pneu[0].move_to(P3(tx_, ty_))
        pneu[1].move_to(P3(tx_, ty_))
        ox_, oy_ = 1.3, -2.9
        eix = VGroup(seta_v(ox_, oy_, 5.8, 0, DIM, w=2.2, ponta=0.18, larg=0.15), seta_v(ox_, oy_, 0, 5.2, DIM, w=2.2, ponta=0.18, larg=0.15),
                     MathTex("P", font_size=34).move_to(P3(ox_ - 0.42, oy_ + 4.95)), MathTex("V", font_size=34).move_to(P3(ox_ + 5.45, oy_ - 0.35)))      # final M4/G12: V antes de x = 7,0
        Vv = np.linspace(5.0, 1.25, 200)
        Pp = 0.55 * (5.0 / Vv) ** 1.4
        Pi = 0.55 * 5.0 / Vv
        iso = DashedVMobject(linha_pts(list(zip(ox_ + Vv, oy_ + Pi)), WH, 1.7, 0.5), num_dashes=40).set_stroke(WH, 1.7, 0.5)
        cpv = always_redraw(lambda: linha_pts(list(zip(ox_ + Vv[:max(2, int(200 * u()))], oy_ + Pp[:max(2, int(200 * u()))])), QUENTE, 4.2))
        l1 = rot("", ox_ + 3.4, oy_ + 2.4, QUENTE, TS(19), bold=True, linhas=["APERTANDO RÁPIDO:", "O GÁS ESQUENTA"])
        l2 = txt("SEM ESQUENTAR (TRACEJADA)", TS(19), DIM, bold=False)          # final M4: 19 pt, sob o eixo V (sobre as curvas não cabe)
        l2.shift(RIGHT * (ox_ + 0.2 - l2.get_left()[0]) + UP * (oy_ - 0.4 - l2.get_center()[1]))
        self.add(cil, pist, mol, mang, pneu, eix, iso, cpv)
        self.pena(q, ritmo=0.45, extra=[Create(sd, run_time=0.5), FadeIn(l1, run_time=0.6), FadeIn(l2, run_time=0.6)])
        self._fecha_vin(t_prox)

    def v_motor(self, q, t_prox):
        ox_, oy_ = -6.8, -2.9
        eix = VGroup(seta_v(ox_, oy_, 5.5, 0, DIM, w=2.2, ponta=0.18, larg=0.15), seta_v(ox_, oy_, 0, 5.2, DIM, w=2.2, ponta=0.18, larg=0.15),
                     MathTex("P", font_size=34).move_to(P3(ox_ - 0.42, oy_ + 4.95)), MathTex("V", font_size=34).move_to(P3(ox_ + 5.5, oy_ - 0.35)))
        PA_, PB_, PC_, PD_ = (.8, 4.2), (3.2, 3.3), (4.7, .8), (2.0, 1.25)

        def lado(p0, p1, sag, n=80):
            t_ = np.linspace(0, 1, n)
            x_ = p0[0] + (p1[0] - p0[0]) * t_
            y_ = p0[1] + (p1[1] - p0[1]) * t_
            nx, ny = -(p1[1] - p0[1]), p1[0] - p0[0]
            n_ = math.hypot(nx, ny)
            return x_ + sag * np.sin(PI * t_) * nx / n_, y_ + sag * np.sin(PI * t_) * ny / n_
        lados, trilha = VGroup(), []
        for p0, p1, sag, c_ in ((PA_, PB_, -.35, QUENTE), (PB_, PC_, -.2, WH), (PC_, PD_, -.35, FRIO), (PD_, PA_, -.2, WH)):
            x_, y_ = lado(p0, p1, sag)
            lados.add(linha_pts(list(zip(ox_ + x_, oy_ + y_)), c_, 4.2))
            m_ = 40
            tx, ty = x_[m_ + 1] - x_[m_ - 1], y_[m_ + 1] - y_[m_ - 1]
            nt = math.hypot(tx, ty)
            lados.add(seta_v(ox_ + x_[m_] - 0.17 * tx / nt, oy_ + y_[m_] - 0.17 * ty / nt, 0.34 * tx / nt, 0.34 * ty / nt, c_, w=4.2, ponta=0.26, larg=0.24))
            trilha += list(zip(ox_ + x_, oy_ + y_))
        tl = self._rel()
        pt = always_redraw(lambda: Dot(P3(*trilha[int((tl() / 3.2 * len(trilha)) % len(trilha))]), radius=0.11, color=ANG))
        hx, hy = 3.6, 1.9
        fq = VGroup(rret(hx - 1.9, hy - 0.45, 3.8, 0.9, fc=QUENTE, ec=QUENTE, sw=3.0, r=0.15, fop=0.22), rot("FONTE QUENTE", hx, hy, QUENTE, TS(19), bold=True))
        ff = VGroup(rret(hx - 1.9, -3.05, 3.8, 0.9, fc=FRIO, ec=FRIO, sw=3.0, r=0.15, fop=0.22), rot("FONTE FRIA", hx, -2.6, FRIO, TS(19), bold=True))
        mot = VGroup(Circle(radius=0.62).set_stroke(STEEL, 3.6).set_fill(BLOCO, 1).move_to(P3(hx, -0.35)),
                     *[seg((hx + 0.25 * math.cos(math.radians(a_)), -0.35 + 0.25 * math.sin(math.radians(a_))), (hx + 0.5 * math.cos(math.radians(a_)), -0.35 + 0.5 * math.sin(math.radians(a_))), STEEL, 3.0)
                       for a_ in range(0, 360, 45)], Dot(P3(hx, -0.35), radius=0.2, color=STEEL))

        def larga(x, y, dx, dy, w_, cor):
            L_ = math.hypot(dx, dy)
            u = np.array([dx / L_, dy / L_, 0.0])
            n = np.array([-u[1], u[0], 0.0])
            p0 = P3(x, y)
            hl, hw = 0.32, w_ * 1.7
            b = p0 + u * (L_ - hl)
            pts = [p0 + n * w_ / 2, b + n * w_ / 2, b + n * hw / 2, p0 + u * L_, b - n * hw / 2, b - n * w_ / 2, p0 - n * w_ / 2]
            return Polygon(*pts).set_stroke(width=0).set_fill(cor, 1)
        sq = larga(hx, hy - 0.47, 0, -1.08, 0.6, QUENTE)          # Q quente = W + Q frio: 0,6 = 0,25 + 0,35
        sfr = larga(hx, -1.0, 0, -1.12, 0.35, FRIO)
        stb = larga(hx + 0.65, -0.35, 1.7, 0, 0.25, WH)
        ltb = rot("TRABALHO", hx + 1.45, 0.14, WH, TS(19), bold=True)
        lsb = VGroup(txt("SEMPRE SOBRA", TS(19), FRIO, bold=False), txt("CALOR PERDIDO", TS(19), FRIO, bold=False)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        lsb.shift(RIGHT * (hx + 0.45 - lsb.get_left()[0]) + UP * (-1.55 - lsb.get_center()[1]))          # final M4: 19 pt em 2 linhas
        self.add(eix, lados, pt, fq, ff, mot)
        self.pena(q, ritmo=0.45, extra=[DrawBorderThenFill(sq, run_time=0.6)])
        self.play(DrawBorderThenFill(stb), FadeIn(ltb), run_time=0.6)
        self.play(DrawBorderThenFill(sfr), FadeIn(lsb), run_time=0.6)
        self._fecha_vin(t_prox)

    def v_metal(self, q, t_prox):
        objs, setas = VGroup(), []
        for x0, nome, tipo in ((-6.2, "AÇO", 0), (1.0, "MADEIRA", 1)):
            objs.add(rret(x0, -2.5, 5.2, 0.9, fc="#4E5866" if tipo == 0 else "#6B4A2E", ec=GEO, sw=2.2, r=0.08))
            if tipo == 0:
                objs.add(*[seg((x0 + 0.15, yl), (x0 + 5.05, yl), "#7A8696", 1.1, 0.6) for yl in np.linspace(-2.35, -1.75, 6)])
            else:
                xx = np.linspace(x0 + 0.1, x0 + 5.1, 120)
                objs.add(*[linha_pts(list(zip(xx, yl + 0.05 * np.sin(1.6 * xx + k_))), "#8C6640", 1.4) for k_, yl in enumerate(np.linspace(-2.32, -1.78, 5))])
            objs.add(rot(nome, x0 + 2.6, -2.95, DIM, TS(19), bold=True))
            fx = x0 + 2.6
            dedo = [(fx - .42, 2.0), (fx - .42, -1.0), (fx - .3, -1.45), (fx, -1.58), (fx + .3, -1.45), (fx + .42, -1.0), (fx + .42, 2.0)]
            Pd = chaikin(dedo, 3, False)
            objs.add(Polygon(*[P3(a, b) for a, b in Pd]).set_stroke(width=0).set_fill("#0E2530", 1), linha_pts(Pd, WH, 2.8),
                     rret(fx - 0.22, 1.0, 0.44, 0.55, ec=WH, sw=1.7, r=0.15).set_stroke(opacity=0.6))
            for k_ in ((-1, 0, 1) if tipo == 0 else (0,)):
                y0_ = -1.55 if k_ == 0 else -1.35
                setas.append(seta_v(fx + 0.28 * k_, y0_, 0, -0.75 if tipo == 0 else -0.4, QUENTE, w=4.7 if tipo == 0 else 2.5, ponta=0.22, larg=0.2))
            objs.add(rot("", fx + 1.6, -0.6, QUENTE, TS(19), linhas=["O CALOR", "FOGE RÁPIDO" if tipo == 0 else "FOGE DEVAGAR"]))
        objs.add(rot("OS DOIS NA MESMA TEMPERATURA", 0, -3.1, DIM, TS(15), bold=True))
        self.add(objs)
        self.pena(q, ritmo=0.45)
        self.play(*[Create(s_) for s_ in setas], run_time=1.0)
        self._fecha_vin(t_prox)
