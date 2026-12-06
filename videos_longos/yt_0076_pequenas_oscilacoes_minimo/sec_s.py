"""yt_0076 · PS = S1 síntese · S2 CTA e gancho (alvos 24, 25)."""
from k76 import *  # noqa: F401,F403
from k76 import _base_y  # noqa: F401


class PS(Base):
    ANTES = "MEDIR A CURVATURA: MICROSCÓPIO DE FORÇA ATÔMICA"

    def corpo(self):
        # ── S1 ───────────────────────────────────────────────────────────────────────────────────────────
        self.an("S1")
        u = np.linspace(-1.5, 1.5, 200)
        rel = VGroup(*[pc(cx + u, 1.0 + (0.5 * t * u ** 2 if t else 0.12 * u ** 4), UPOT, 4.2) for cx, t in ((-5.0, 1), (0.0, -1), (5.0, 0))])
        nom = [pend_txt(tx(s, cx, 2.6, 17)) for s, cx in (("VALE", -5.0), ("TOPO", 0.0), ("ACHATADO", 5.0))]
        t0 = self.tc()
        q1 = lambda: 0.6 * math.sin(2 * math.pi * (self.tc() - t0) / 2.4)
        b1 = segue_f(bolinha(0, 0), lambda: (-5.0 + q1(), 1.0 + 0.5 * q1() ** 2 + 0.17))
        fg = {"t": None}
        q2 = lambda: 0.02 * math.exp(2.2 * max(0.0, self.tc() - fg["t"])) if fg["t"] is not None else 0.02
        b2 = segue_f(bolinha(0, 0), lambda: (min(1.4, q2()), 1.0 - 0.5 * min(1.4, q2()) ** 2 + 0.17))
        m3 = Mov(self, "quart", 0.8, nome="S1 achatado", tmax=90, esc=2.0)
        b3 = segue_f(bolinha(0, 0), lambda: (5.0 + m3(), 1.0 + 0.12 * m3() ** 4 + 0.17))
        self.add(b1, b2, b3)
        self.troca("SÍNTESE", keep=(b1, b2, b3), extra=(Create(rel), *E(b1, b2, b3)), rt=0.9)
        self.pena(*nom, ritmo=0.6)
        self.b()
        f1 = poe_em(Fm([("k_{ef}", KM), ("=", WH), ("U''(x_0)", UPOT)], size=38.4), 0, -0.85, "center")
        self.pena(f1)
        self.b()
        f2 = poe_em(Fm([(r"\omega^2", VEL), ("=", WH), ("U''(q_0)", UPOT), ("/", WH), ("M_{ef}", MAS)], size=38.4), 0, -1.62, "center")
        self.pena(f2)
        self.b()
        f3 = poe_em(linha([("U''", UPOT), (">0", WH), ("@: OSCILA   ·", WH), ("U''", UPOT), ("<0", WH), ("@: FOGE   ·", WH), ("U''", UPOT), ("=0", WH), ("@: NÃO É MHS", WH)], size=31, tsize=19.0), 0, -2.4, "center")
        fg["t"] = self.tc() + 1.5
        self.pena(f3)
        # o alvo 24 tem a bolinha do topo a 0,35 u: a fuga recomeça antes da marca
        self.ate_t(self.t + 2.0)
        b2.set_opacity(0)
        fg["t"] = None
        self.play(b2.animate.set_opacity(1), run_time=0.3)
        t35 = math.log(0.35 / 0.02) / 2.2
        fg["t"] = self.alvo / FPS - 0.2 - t35
        n = math.floor((self.alvo / FPS - 0.2 - t0) / 1.2)
        self.ate_t(self.alvo / FPS - 0.2)
        self.marca("24_S1_sintese")
        # ── S2 · CTA (sozinho) e prévia ──────────────────────────────────────────────────────────────────
        self._fecha()
        self.an("S2")
        for m in (b1, b2, b3):
            m.clear_updaters()
        sai = self.snap() + [m for m in (self.h1, self.h2, self.wm) if m in self.mobjects]
        CL = P3(0, 0.9)
        logo = self.logo(5.6).move_to(CL)
        aneis = VGroup(*[DashedVMobject(Circle(radius=r).move_to(CL), num_dashes=48).set_stroke(GEO, 2.6, opacity=o) for r, o in ((2.1, 0.85), (2.45, 0.6))])
        ins = VGroup(txt("INSCREVA-SE PARA ACOMPANHAR", 40, WH), txt("OS PRÓXIMOS VÍDEOS", 40, WH)).arrange(DOWN, buff=0.12).move_to(P3(0, -2.6))
        self.play(*[FadeOut(m) for m in sai], run_time=0.4)
        self.remove(*sai)
        self.h2 = None
        self.play(FadeIn(logo, scale=0.96), *E(*aneis), *[caneta(pend_txt(t_), ritmo=0.25) for t_ in ins], run_time=0.8)
        print(f"[cta] {self.lote} {self.t:.2f} (sozinho)")
        self.gat("e fica um desafio")
        a0 = math.radians(40)
        md = Mov(self, "calha", -a0, nome="S2 desliza", tmax=40, ligado=False)
        mr = Mov(self, "rola", -a0, nome="S2 rola", tmax=40, ligado=False)
        R_, r_ = 1.8, 0.17
        pos = lambda cx, a: (cx + R_ * math.sin(a), 1.5 - R_ * math.cos(a))
        ap = Ap(self, lambda: [{"t": "calha", "cx": -3.5, "cy": 1.5, "R": 2.0, "a0": -60, "a1": 60, "esp": 0.06},
                               {"t": "conta", "x": pos(-3.5, md())[0], "y": pos(-3.5, md())[1], "r": r_, "ang": md()}])
        def faixa():        # faixa pintada no diâmetro: gira −φR/r (rolamento sem escorregar)
            x_, y_ = pos(3.5, mr())
            g_ = -mr() * R_ / r_
            c_, s_ = 0.155 * math.cos(g_), 0.155 * math.sin(g_)
            return {"t": "barra", "a": [x_ - c_, y_ - s_, 0.2], "b": [x_ + c_, y_ + s_, 0.2], "r": 0.022, "mat": "ambar"}
        ap2 = Ap(self, lambda: [{"t": "calha", "cx": 3.5, "cy": 1.5, "R": 2.0, "a0": -60, "a1": 60, "esp": 0.06},
                                {"t": "esfera", "x": pos(3.5, mr())[0], "y": pos(3.5, mr())[1], "r": r_, "mat": "bola"}, faixa()])
        self.wm.set_opacity(0.45)
        ar = aro(lambda: pos(-3.5, md()), 0.19, ap)
        self.add(ar)
        self.play(FadeOut(logo), FadeOut(aneis), FadeOut(ins), FadeIn(self.wm), ap.ver(), run_time=0.6)
        self.remove(logo, aneis, ins)
        self.rotulos(tx("DESLIZA", -3.5, -1.0, 17))
        md.solta()
        self.b()
        self.ate_quando(md, -a0, self.t + 1.5, t_min=self.t)
        md.para()
        md.ac = 0.0
        ar2 = aro(lambda: pos(3.5, mr()), 0.19, ap2)
        self.add(ar2)
        rl = pend_txt(tx("ROLA", 3.5, -1.0, 17))
        self.play(ap2.ver(), caneta(rl), run_time=0.8)
        md.segue()
        mr.solta()
        qq = pend_txt(ta("E SE A BOLINHA ROLAR EM VEZ DE DESLIZAR?", 30, WH).move_to(P3(0, 2.6)))
        self.gat("ela oscila no mesmo ritmo")
        self.pena(qq, ritmo=0.45)
        cx = RoundedRectangle(corner_radius=0.1, width=6.0, height=0.95).set_stroke(TURQ, 2.2).set_fill(CARD, 1).move_to(P3(0, -2.625))
        p1 = pend_txt(ta("PRÓXIMO VÍDEO", 13, TURQ).move_to(P3(0, -2.4)))
        p2 = pend_txt(ta("EXERCÍCIOS DO MÓDULO", 19, WH).move_to(P3(0, -2.8)))
        self.gat("no próximo vídeo")
        self.play(DrawBorderThenFill(cx), run_time=0.4)
        self.pena(p1, p2, ritmo=0.45)
        self.ate_quando(md, -math.radians(22), self.alvo / FPS - 0.2, t_min=self.alvo / FPS - 1.5)
        self.marca("25_S2_gancho_rolar")
        self._fecha()
