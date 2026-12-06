"""yt_0075 · PS = S1 síntese · S2 CTA e gancho do vale (alvos 22, 23)."""
from k75 import *  # noqa: F401,F403
from k75 import _base_y  # noqa: F401
from k75_3d import TILT, o_torcao
from sec_b5 import fim_pb5


def icones_s1():
    """ícones do alvo 22 (camada Three.js), estáticos."""
    return lambda: [
        {"t": "mola2d", "x0": -7.0, "x1": -6.05, "y": -1.55, "s": 0.5, "ext": 0.9},
        o_suporte(-3.0, -0.25), o_pendulo(-3.0, -0.25, 1.75, 15, r=0.16),
        {"t": "placa", "x": 0, "y": -0.45, "th": 12, "pts": [[-.3, .17], [.3, .17], [.52, -.77], [.25, -1.5], [-.41, -1.35], [-.52, -.5]]},
        o_suporte(0, -0.15, 0.6), {"t": "barra", "a": [0, -0.12, 0.2], "b": [0, -0.45, 0.2], "r": 0.035, "mat": "acoesc"},
        o_torcao(3.0, -1.95, 0.75, 1.65 / math.cos(math.radians(TILT)), 25),
        {"t": "tuboU", "x0": 5.5, "x1": 6.5, "yb": -1.74, "top": -0.35, "yl": -0.95, "yr": -1.35, "raio": 0.16}]


class PS(Base):
    ANTES = "SEM PÊNDULO NENHUM: A ÁGUA NO TUBO EM U"

    def corpo(self):
        ag, fu, al, ov, ls = fim_pb5(self)
        self.add(*ov, *ls)
        # ── S1 · síntese ─────────────────────────────────────────────────────────────────────────────────
        self.an("S1")
        for m in ov:
            m.clear_updaters()
        itens = [("MOLA", [("k", KM), ("/", WH), ("m", MAS)]), ("SIMPLES", [("g", ACC), ("/", WH), ("L", GEO)]),
                 ("FÍSICO", [("m", MAS), ("g", ACC), ("d", GEO), ("/", WH), ("I", MAS)]),
                 ("TORÇÃO", [(r"\kappa", KM), ("/", WH), ("I", MAS)]), ("TUBO EM U", [("2", WH), ("g", ACC), ("/", WH), ("l", GEO)])]
        al_i = ValueTracker(0.0)
        fic = icones_s1()
        self.ap(lambda: [o_alfa(dict(o), al_i.get_value()) for o in fic()] if al_i.get_value() > 0.001 else [])
        nomes = [ta(nm, 15, DIM).move_to(P3(-6.0 + 3.0 * i, 1.3)) for i, (nm, _) in enumerate(itens)]
        # palco novo já no 1º quadro: os cinco sistemas e os nomes entram junto com o título (v2 §1)
        self.titulo("SÍNTESE", rt=0.9, extra=(*[FadeOut(m) for m in (*ov, *ls)], al.animate.set_value(0.0), al_i.animate.set_value(1.0),
                                              *[FadeIn(n) for n in nomes]))
        self.remove(*ov, *ls)
        self.tira(fu)
        f1 = Fm([(r"\omega^2", VEL)], size=48)
        t1 = ta("= RESTAURAÇÃO / INÉRCIA", 34, WH)
        t1.shift(UP * (0 - _base_y(t1)))
        f1.shift(UP * (0 - _base_y(f1)) + RIGHT * (t1.get_left()[0] - 0.16 - f1.get_right()[0]))
        s1 = VGroup(f1, t1)
        s1.shift(RIGHT * (0 - s1.get_center()[0]) + UP * (2.6 - 0.15))
        s1._caneta, s1._esc, s1._em_caneta = True, False, False
        f1._caneta = t1._caneta = False
        self.gb("ômega ao quadrado é quem puxa de volta dividido por quem resiste")
        self.pena(s1, ritmo=0.6)
        self.gb("a mola sobre a massa")
        for i, (nm, pares) in enumerate(itens):
            x_ = -6.0 + 3.0 * i
            f = poe_em(Fm(pares, size=43.2), x_, 0.45 - 0.12, ha="center")
            self.pena(f, ritmo=0.8)
            self.wait(1.2)
        self.gb("desvio pequeno")
        s3 = linha([("@DESVIO PEQUENO:", TURQ), (SEN, TURQ), (TH, TURQ), (r"\approx", TURQ), (TH, TURQ), ("@· REGIME ELÁSTICO", TURQ)], size=32.4, tsize=21.8)
        s3.move_to(P3(0, -3.05))
        self.pena(s3, ritmo=0.6)
        self.wait(1.0)
        self.marca("22_S1_sintese")
        # ── S2 · CTA (sozinho) e prévia ──────────────────────────────────────────────────────────────────
        self._fecha(antes=0.0)
        self.an("S2")
        self.ap3d.clear()
        sai = self.snap() + [m for m in (self.h1, self.h2, self.wm) if m in self.mobjects]
        CL = P3(0, 0.9)
        logo = self.logo(5.6).move_to(CL)
        aneis = VGroup(*[DashedVMobject(Circle(radius=r).move_to(CL), num_dashes=48).set_stroke(GEO, 2.6, opacity=o) for r, o in ((2.1, 0.85), (2.45, 0.6))])
        ins = VGroup(txt("INSCREVA-SE PARA ACOMPANHAR", 40, WH), txt("OS PRÓXIMOS VÍDEOS", 40, WH)).arrange(DOWN, buff=0.12).move_to(P3(0, -2.6))
        self.play(*[FadeOut(m) for m in sai], run_time=0.4)
        self.remove(*sai)
        self.h2 = None
        self.play(FadeIn(logo, scale=0.96), FadeIn(aneis), FadeIn(ins, shift=0.1 * UP), run_time=0.5)
        print(f"[cta] {self.lote} {self.t:.2f} (sozinho)")
        self.gat("e repara numa coisa estranha")
        # prévia, uma por vez: o pêndulo entra no mesmo play em que o CTA sai (palco nunca vazio)
        p = Pend(self, -5.6, 2.6, 2.2, th=8.0, r=0.18, alpha=0.0, nome="S2 pêndulo")
        self.ap(p.f3d)
        self.add(p.aro)
        self.wm.set_opacity(0.45)
        self.play(FadeOut(logo), FadeOut(aneis), FadeOut(ins), FadeIn(self.wm), p.al.animate.set_value(1.0), Create(p.vert), run_time=0.6)
        self.remove(logo, aneis, ins)
        p.solta(8.0, 2 * math.pi / 1.8, tmax=60)
        t0 = self.tc()
        at = ValueTracker(0.0)
        zt = lambda: 0.1 * math.cos(2 * math.pi * (self.clk.get_value() - t0) / 1.0)
        self.ap(lambda: [o_alfa({"t": "tuboU", "x0": -2.3, "x1": -1.1, "yb": 0.0, "top": 1.6, "yl": r4(0.5 + zt()), "yr": r4(0.5 - zt()), "raio": 0.2},
                                at.get_value())] if at.get_value() > 0.001 else [])
        self.gat("a água no tubo também")
        self.play(at.animate.set_value(1.0), run_time=0.6)
        aT = ValueTracker(0.0)
        A_, B_, XM = 0.55 / 1.2, 0.25, 1.7
        xb = lambda: XM + 0.25 * math.cos(2 * math.pi * (self.clk.get_value() - t0) / 1.4)
        self.ap(lambda: [o_alfa({"t": "tigela", "x0": 0.4, "x1": 3.6, "xm": XM, "a": A_, "b": B_, "yb": -1.2, "xb": r4(xb()), "rb": 0.15},
                                aT.get_value())] if aT.get_value() > 0.001 else [])
        self.gb("empurra de leve e ela também faz movimento harmônico simples")
        self.play(aT.animate.set_value(1.0), run_time=0.6)
        qq = ta("POR QUE O FUNDO DE TODO VALE VIRA MOLA?", 32, WH).move_to(P3(0, 3.0))
        qq._caneta, qq._esc = True, False
        self.gat("por que o fundo de todo vale")
        self.pena(qq, ritmo=0.45)
        cx = RoundedRectangle(corner_radius=0.1, width=6.8, height=1.0).set_stroke(TURQ, 2.2).set_fill(CARD, 1).move_to(P3(0, -2.5))
        p1 = ta("PRÓXIMO VÍDEO", 13, TURQ).move_to(P3(0, -2.25))
        p2 = ta("PEQUENAS OSCILAÇÕES EM TORNO DE UM MÍNIMO", 17, WH).move_to(P3(0, -2.65))
        for m in (p1, p2):
            m._caneta, m._esc = True, False
        self.gat("no próximo vídeo")
        self.play(DrawBorderThenFill(cx), run_time=0.4)
        self.pena(p1, p2, ritmo=0.45)
        self.wait(1.0)
        self.marca("23_S2_gancho_vale")
        self._fecha()
