"""yt_0073 · PS (v2) = S1 síntese · S2 CTA e gancho (prévia da roda) (alvos v2 18, 19)."""
from k73 import *  # noqa: F401,F403
from k73 import _base_y  # noqa: F401

SQ_KM = (r"\sqrt{k/m}", [WH, WH, KM, WH, MAS])
SQ_MK = (r"\sqrt{m/k}", [WH, WH, MAS, WH, KM])
LUZ = "#FFF3C4"


class PS(Base):
    ANTES = "A SUSPENSÃO DO CARRO"

    def corpo(self):
        # ── S1 · síntese (alvo 18 v3: bancada e gráfico vivos desde o 1º quadro; três linhas com o rótulo em cima) ──
        self.an("S1")
        bk1 = Bancada(piso=1, eq=EQ, d=1.0, eq_lbl=False)
        ox, oy, Lg = -7, -2, 6
        ex1 = eixos(ox, oy, Lg)
        cv1 = curva(ox, oy, Lg, lambda s_: math.cos(PI * s_ / 2), X, w=4.6, n=240)
        rel1 = self.relogio(2 * PI / 4.0)
        s1c = lambda: (rel1.fase() % (2 * PI)) / (PI / 2)              # cursor em t ∈ [0, 4): um período, mesmo x do bloco
        self.osc_rel(bk1, 1.0, rel1, nome="S1")
        cur1 = always_redraw(lambda: ponto(ox + s1c(), oy + math.cos(PI * s1c() / 2)).set_z_index(3))
        self.sync = []
        cur1.add_updater(lambda m: self.sync.append((round(self.tc(), 3), bk1.d.get_value(), math.cos(PI * s1c() / 2))))
        self.add(bk1, cur1)
        self.play(*self.titulo_anims("SÍNTESE"), FadeIn(bk1), FadeIn(ex1), FadeIn(cv1), FadeIn(cur1), run_time=0.4)

        def par(rot_, pares, yb):
            r = poe(txt(rot_, TS(19), DIM, bold=False), yb + 0.8)
            f = L(pares, yb, s=34)                                   # L encaixa em x ≤ 7,0 (G12)
            return r, f
        self.gb("uma força que puxa de volta")
        r1, f1 = par("FORÇA QUE PUXA DE VOLTA", [("a", ACC), ("=-", WH), (r"\omega^2", VEL), (r"\,x", X)], 1.5)
        self.pena(r1, f1, ritmo=0.8)
        self.gb("a resposta é sempre um cosseno")
        r2, f2 = par("RESPOSTA", [("x", X), ("=", WH), ("A", X), (r"\,\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (r"),\quad", WH), (r"\omega", VEL),
                                  ("=", WH), SQ_KM], 0)
        self.pena(r2, f2, ritmo=0.8)
        self.gb("e o ritmo não depende do puxão")
        r3, f3 = par("RITMO, SEM A AMPLITUDE", [("T", VEL), (r"=2\pi", WH), SQ_MK], -1.5)
        self.pena(r3, f3, ritmo=0.8)
        alvo1 = math.ceil(rel1.fase() / (2 * PI) + 1e-9) * 2 * PI
        self.corre_ate(lambda: rel1.fase() >= alvo1 - 1e-6, tmax=4.5)      # final: só espera o bloco chegar à ponta (o relógio NÃO pausa; a bancada segue viva)
        self.wait(1.0)
        self.marca("18_S1_sintese")
        print(f"[sincronia] S1 bloco × cursor: erro máx {max(abs(a_ - c_) for _, a_, c_ in self.sync) * 120:.3f} px em {len(self.sync)} quadros")
        # ── S2 · CTA (sozinho) e prévia (alvo 19) ────────────────────────────────────────────────────────
        self._fecha()
        self.an("S2")
        self.gp("se inscreve no parallax lab")
        sai = self.snap() + [m for m in (self.h1, self.h2, self.wm) if m in self.mobjects]
        CL = P3(0, 0.9)
        logo = self.logo(5.6).move_to(CL)
        aneis = VGroup(*[DashedVMobject(Circle(radius=r).move_to(CL), num_dashes=48).set_stroke(GEO, 2.6, opacity=o) for r, o in ((2.1, 0.85), (2.45, 0.6))])
        ins = VGroup(txt("INSCREVA-SE PARA ACOMPANHAR", 40, WH), txt("OS PRÓXIMOS VÍDEOS", 40, WH)).arrange(DOWN, buff=0.12).move_to(P3(0, -2.6))
        self.play(*[FadeOut(m) for m in sai], FadeIn(logo, scale=0.96), FadeIn(aneis), FadeIn(ins, shift=0.1 * UP), run_time=0.5)
        self.remove(*sai)
        self.h2 = None
        print(f"[cta] {self.lote} {self.t:.2f} (sozinho)")
        rx, ry, R = -5, 1, 1.0
        Tv = 2.0
        w = 2 * PI / Tv
        t35 = None
        th0 = {"v": 0.0}
        th = lambda: th0["v"] + w * (self.tc() - t0)
        px_ = lambda: rx + R * math.cos(th())
        py_ = lambda: ry + R * math.sin(th())
        # palco #49: sai o CTA; a roda gira com o pino
        self.gp("uma roda girando sempre no mesmo ritmo")
        t0 = self.tc()
        th0["v"] = math.radians(35) - w * (round((self.t_gat("os dois andam juntinhos") + 6.0) * FPS) / FPS - t0)      # o pino passa por 35° num quadro exato, depois do 2º gatilho
        th0["v"] = th0["v"] % (2 * PI)
        roda = VGroup(Circle(radius=R).set_stroke(STEEL, 4.2).move_to(P3(rx, ry)), Dot(P3(rx, ry), radius=0.07, color=STEEL))
        braco = always_redraw(lambda: VGroup(seg((rx, ry), (px_(), py_()), STEEL, 2.2), Dot(P3(px_(), py_()), radius=0.11, color=ANG).set_z_index(3)))
        giro = CurvedArrow(P3(rx + 1.3 * math.cos(math.radians(-20)), ry + 1.3 * math.sin(math.radians(-20))),
                           P3(rx + 1.3 * math.cos(math.radians(60)), ry + 1.3 * math.sin(math.radians(60))), angle=1.3, tip_length=0.2, stroke_width=2.0, color=WH)
        giro.set_stroke(opacity=0.8)
        # v3 C5: a bancada entra junto da roda, apagada e com o bloco parado no centro; oscila a partir da sombra (#50); acende no #51
        bk = Bancada(piso=-3, eq=rx, rot_m=None, rot_k=None, eq_lbl=False, xfim=-2, hpar=1.5)
        ph, op = ValueTracker(0.0), ValueTracker(0.0)

        def upb(m):
            m.d.set_value(ph.get_value() * R * math.cos(th()))
            m.set_opacity(op.get_value())
            if ph.get_value() >= 1.0:
                self.mhs.append((self.lote, self._aid, round(self.tc(), 4), "S2 bloco × sombra", m.xc(), px_()))
        bk._osc = upb
        bk.add_updater(upb)
        upb(bk)
        for x_ in bk.submobjects:
            x_.update(0)
        self.wm.set_opacity(0.45)
        self.add(roda, braco, self.wm, ph, op, bk)
        self.play(FadeOut(logo), FadeOut(aneis), FadeOut(ins), FadeIn(self.wm), Create(roda), Create(giro), op.animate.set_value(0.5), run_time=0.6)
        self.remove(logo, aneis, ins)
        # palco #50: a luz, o anteparo e a sombra andando
        luz = VGroup(*[SetaF((xx, 3.2), (xx, 2.7), LUZ, w=2.0, ponta=0.16, larg=0.13) for xx in (rx - 1.0, rx, rx + 1.0)])
        lluz = txt("LUZ", TS(19), LUZ, bold=False)
        lluz.shift(RIGHT * (rx + 1.3 - lluz.get_left()[0]) + UP * (3.0 - lluz.get_center()[1]))
        anteparo = seg((rx - 1.5, -0.5), (rx + 1.5, -0.5), STEEL, 2.8)
        sombra = always_redraw(lambda: VGroup(Ellipse(width=0.3, height=0.1, stroke_width=0).set_fill("#0A0F14", 1).move_to(P3(px_(), -0.5)).set_z_index(2),
                                              DashedLine(P3(px_(), py_() - 0.12), P3(px_(), -0.45), dash_length=0.05).set_stroke(ANG, 1.4, 0.6)))
        self.gp("e uma lâmpada lá em cima")
        self.add(sombra)
        self.play(Create(luz), FadeIn(lluz), Create(anteparo), ph.animate.set_value(1.0), run_time=0.7)
        lsom = txt("SOMBRA", TS(19), DIM, bold=False).move_to(P3(0, -0.82))
        lsom.add_updater(lambda m: m.align_to(P3(px_() + 0.32, 0), LEFT))
        lsom.update(0)
        self.gb("a sombra do pino no chão vai e volta")
        self.add(lsom)
        self.play(FadeIn(lsom), run_time=0.5)
        # palco #51: a bancada (já em fase com a sombra) acende, com a tracejada vertical
        guia = always_redraw(lambda: DashedLine(P3(px_(), -0.6), P3(px_(), -1.9), dash_length=0.06).set_stroke(WH, 1.4, 0.6))
        self.gp("agora coloca o nosso bloco do lado")
        self.add(guia)
        self.play(op.animate.set_value(1.0), run_time=0.6)
        self.gb("os dois andam juntinhos")
        co = txt("COINCIDÊNCIA?", TS(40), WH).move_to(P3(3.0, 1.0))
        self.pena(co, ritmo=0.4)
        self.gat("no próximo vídeo")
        cx = RoundedRectangle(corner_radius=0.1, width=7, height=1).set_stroke(TURQ, 2.2).set_fill(CARD, 1).move_to(P3(3.0, -2.0)).set_z_index(-1)      # final M1: atrás do texto
        p1 = txt("PRÓXIMO VÍDEO", TS(13), TURQ).move_to(P3(3.0, -1.78))
        p2 = txt("ENERGIA, FASE E O CÍRCULO POR TRÁS DO MHS", TS(17), WH).move_to(P3(3.0, -2.18))
        self.pena(p1, p2, ritmo=0.45, extra=[DrawBorderThenFill(cx, run_time=0.4)])     # final M1: a caixa nasce com o 1º glifo
        self.corre_ate(lambda: abs(((th() - math.radians(35) + PI) % (2 * PI)) - PI) < 1e-4, tmax=Tv + 0.3)
        self.marca("19_S2_gancho_roda")
        err = max(abs(a_ - b_) for (_, _, _, nm, a_, b_) in self.mhs if nm == "S2 bloco × sombra") * 120
        print(f"[mhs] S2 sombra × bloco: mesmo x a cada quadro, erro máx {err:.3f} px")
        self._fecha()
