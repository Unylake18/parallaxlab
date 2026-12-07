"""yt_0092 · PA = A1 bem-vindos, título, neste vídeo e retomada (alvos 02, 03) · R1 ensino médio (alvo 04)."""
from a92 import *  # noqa: F401,F403


class Ponteiros(VGroup):
    """Dois ponteiros (y₁ claro, y₂ escuro) somados ponta com cauda, girando juntos em ω; resultante laranja cheio;
    arco âmbar do ângulo entre eles, na junta."""

    def __init__(self, cena, c, R=1.05, delta=1.2):
        super().__init__()
        self._cn = (lambda c_: (lambda: c_))(cena)
        self.c, self.R, self.delta = np.asarray(c, float), R, delta
        self.t0 = cena.tc()
        self.circ = DashedVMobject(Circle(radius=1.24 * R).move_to(P3(*c)), num_dashes=56, dashed_ratio=0.45).set_stroke(GEO, 1.0, 0.45)
        self.v1 = seta(c, c + [R, 0], X1, w=3.2, ponta=0.2, larg=0.16)
        self.v2 = seta(c, c + [R, 0], X2, w=3.2, ponta=0.2, larg=0.16)
        self.vr = seta(c, c + [R, 0], X, w=4.4, ponta=0.24, larg=0.19)
        self.arc = VMobject()
        self.guia = VMobject()
        self.al_arc = ValueTracker(0.0)
        self.add(self.circ, self.guia, self.arc, self.v1, self.v2, self.vr)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        a1 = math.pi / 2 + 0.3 + OMT * 0.25 * (self._cn().tc() - self.t0)
        a2 = a1 - self.delta
        p1 = polar(self.c, a1, self.R * 0.62)
        p2 = p1 + self.R * 0.62 * np.array([math.cos(a2), math.sin(a2)])
        self.v1.poe(self.c, p1)
        self.v2.poe(p1, p2)
        self.vr.poe(self.c, p2)
        al = self.al_arc.get_value()
        self.guia.become(tracejado(p1, p1 + 0.5 * np.array([math.cos(a1), math.sin(a1)]), GEO, w=1.2, op=0.7 * al, dash=0.06))
        self.arc.become(Arc(radius=0.34, start_angle=a2, angle=self.delta, arc_center=P3(*p1)).set_stroke(ANG, 2.6, al))
        return self


class PA(C92P):
    CANTO = False

    def corpo(self):
        self.a1()
        self.r1()

    # ═══════════════════ A1 (alvos 02, 03) ═══════════════════
    def a1(self):
        self.an("A1")
        # A1.p1 · logo, EP e título
        self.b()
        lg = self.logo(3.6)
        lg.move_to(P3(0.0, 2.55 + lg.height / 2))
        ep = pend_txt(ta("FÍSICA II · EP. 20", 18, TURQ).move_to(P3(0.0, 2.05)))
        t1 = pend_txt(ta("SUPERPOSIÇÃO, INTERFERÊNCIA", 40, WH).move_to(P3(0.0, 1.30)))
        t2 = pend_txt(ta("E DIFERENÇA DE FASE", 40, WH).move_to(P3(0.0, 0.58)))
        t_sub = self.tc()
        cn_ = (lambda c_: (lambda: c_))(self)
        sub = VMobject()

        def onda_sub(m):
            t = cn_().tc() - t_sub
            xs = np.linspace(-3.2, 3.2, 160)
            m.set_points_as_corners([P3(x, 0.08 + 0.035 * math.sin(2 * math.pi * x / 1.6 - OMT * t)) for x in xs]).set_stroke(TURQ, 2.4)
            return m
        onda_sub(sub)
        sub.add_updater(onda_sub)
        self.play(FadeOut(self.wm), FadeIn(lg), caneta(ep, ritmo=0.3), run_time=1.2)
        self._reg_pena(ep)
        self.remove(self.wm)
        self.play(caneta(t1, ritmo=0.25), caneta(t2, ritmo=0.25, atraso=0.3), run_time=1.8)
        self._reg_pena(t1)
        self._reg_pena(t2)
        self.play(Create(sub), run_time=0.5)
        self.degrau("A1.p1", "logo · FÍSICA II · EP. 20 · SUPERPOSIÇÃO, INTERFERÊNCIA E DIFERENÇA DE FASE")
        # A1.p1 + lista · NESTE VÍDEO
        self.b()
        nv = pend_txt(ta("NESTE VÍDEO", 17, GEO).move_to(P3(0, -0.55)).align_to(P3(-3.6, 0), LEFT))
        self.pena(nv, ritmo=0.35)
        itens = ["1 · DE ONDE VEM A DIFERENÇA DE FASE", "2 · QUANTO A ÁGUA SOBE E COM QUE INTENSIDADE", "3 · PARA ONDE VAI A ENERGIA"]
        lis = [pend_txt(ta(s, 22, WH).move_to(P3(0, -1.2 - 0.62 * i)).align_to(P3(-3.6, 0), LEFT)) for i, s in enumerate(itens)]
        for i, m in enumerate(lis):
            self.b()
            self.pena(m, ritmo=0.4)
            self.degrau(f"lista.{i + 1}", itens[i])
        self.ate_t(self.tb() - 1.2)
        self.marca("02_A1_titulo")
        # A1.1 + p2 · retomada: y = y₁ + y₂ (duas curvas somadas ponto a ponto)
        self.b()
        self.play(*[FadeOut(m) for m in (lg, ep, t1, t2, sub, nv, *lis)], run_time=0.4)
        self.remove(lg, ep, t1, t2, sub, nv, *lis)
        self.wm.set_opacity(0.45)
        self.add(self.h1)
        self.play(FadeIn(self.wm), caneta(pend_txt(self.h1), ritmo=0.18), run_time=0.6)
        col = Col(self, LIN)
        OX, OY, LL = -7.0, 1.7, 6.0
        ex = eixos(OX, OY, LL, 1.3, hneg=1.3, rx="t")
        L1 = col.lin([("y", X), ("=", WH), ("y_1", X1), ("+", WH), ("y_2", X2)])
        self.titulo_e(TIT["A1"], L1, ritmo=0.6, extra=(Create(ex[0]), Create(ex[1]), Create(ex[2])))
        self.rotulos(ex[3], ex[4], ritmo=0.25)
        cur = CursorT(self, 1.5, LL)
        w = 2 * math.pi / 3
        cs = [Curva(lambda s: 0.62 * math.cos(w * s), cur, OX, OY, 1, 1, LL, X1, w=2.6, rola=True),
              Curva(lambda s: 0.62 * math.cos(w * s - 1.2), cur, OX, OY, 1, 1, LL, X2, w=2.6, rola=True),
              Curva(lambda s: 0.62 * (math.cos(w * s) + math.cos(w * s - 1.2)), cur, OX, OY, 1, 1, LL, X, w=4.4, rola=True)]
        self.add(*cs)
        self.degrau("A1.1", "y = y₁ + y₂: duas curvas somadas ponto a ponto (cursor)")
        # A1.2 + p3 · somar oscilações = somar ponteiros
        L2 = col.lin([("@SOMAR OSCILAÇÕES = SOMAR PONTEIROS", WH)])
        self.b()
        pt = Ponteiros(self, np.array([-4.2, -1.55]), R=1.35)
        self.play(Create(pt.circ), run_time=0.5)
        self.add(pt)
        self.play(GrowFromPoint(pt.v1, P3(*pt.c)), GrowFromPoint(pt.v2, P3(*pt.c)), GrowFromPoint(pt.vr, P3(*pt.c)), run_time=0.6)
        self.escs(L2, rmax=1.2)
        self.degrau("A1.2", "somar oscilações = somar ponteiros (dois ponteiros ponta com cauda girando em ω)")
        # A1.3 + p4 · I ∝ A²
        L3 = col.lin([II, (r"\propto", WH), AA, ("^2", WH)])
        self.linha_b(L3, rmax=1.2)
        self.degrau("A1.3", "I ∝ A²")
        # p4 · de onde vem o ângulo entre os dois ponteiros
        self.b()
        self.play(pt.al_arc.animate.set_value(1.0), run_time=0.6)
        lq = rmix([("@O ÂNGULO ENTRE OS PONTEIROS É A DIFERENÇA DE FASE: DE ONDE ELE VEM?", ANG)], COLX, LIN[3] - BASE_DY, tsize=14.0, ha="left")
        self.rotulos(lq, ritmo=0.3)
        self.degrau("A1.p4", "arco âmbar entre os ponteiros: de onde vem esse ângulo?")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("03_A1_retomada")
        self.fecha_ancora(keep=())

    # ═══════════════════ R1 (alvo 04) ═══════════════════
    def r1(self):
        self.an("R1")
        cd = cartao(-7.0, 2.7, k=1.0)
        rect = (-0.3, -3.1, 7.4, 2.25)
        S1, S2 = np.array([2.1, -2.75]), np.array([5.1, -2.75])
        ag = Agua(self, [(S1, 0.0, 1.0), (S2, 0.0, 1.0)], rect=rect, w=2.0, op=0.75)
        p1, p2 = pino(S1), pino(S2)
        # R1.p1 · cartão ENSINO MÉDIO e desenho de duas fontes
        self.b()
        ag.al.set_value(0.0)
        self.add(ag)
        self.titulo(TIT["R1"], rt=0.8, extra=(DrawBorderThenFill(cd["box"]), ag.al.animate.set_value(1.0), GrowFromCenter(p1[1]), GrowFromCenter(p2[1]),
                                               Create(p1[0]), Create(p2[0])))
        self.rotulos(cd["tit"], ritmo=0.3)
        self.ponte_log("cartão ENSINO MÉDIO (1ª menção)")
        self.degrau("R1.p1", "cartão ENSINO MÉDIO; duas fontes com frentes andando")
        # R1.1 · construtiva
        self.b()
        self.escs(pend_txt(cd["l1a"]), pend_txt(cd["l1b"]), rmax=1.0)
        self.degrau("R1.1", "construtiva: crista com crista · Δr = nλ")
        # R1.2 · destrutiva
        self.b()
        self.escs(pend_txt(cd["l2a"]), pend_txt(cd["l2b"]), rmax=1.0, reserva=1.6)
        self.degrau("R1.2", "destrutiva: crista com vale · Δr = (n + ½)λ")
        self.ate_t(self.tb() - 1.0)
        self.marca("04_R1_ensino_medio")
        # R1.p2 · E ENTRE OS DOIS EXTREMOS?
        self.b()
        pq = txt("E ENTRE OS DOIS EXTREMOS?", 26.0, ANG, up=False)
        pq.move_to(P3(3.55, 2.85))
        pq._coluna = False
        self.rotulos(pq, ritmo=0.35)
        self.degrau("R1.p2", "a pergunta: e entre os dois extremos?")
        # R1.p3 · o cartão encolhe para o mini-cartão do canto inferior direito
        self.b()
        grupo = VGroup(cd["g"])
        k = 0.72                     # texto do mini-cartão ≥ 14 px
        alvo = grupo.copy().scale(k).move_to(P3(7.45 - 5.6 * k / 2, -3.4 + 3.1 * k / 2))
        for m in alvo.get_family():
            if hasattr(m, "_txt") or hasattr(m, "_tex"):
                ja_escrita(m)
                m._mini_cartao = True
        self.play(Transform(grupo, alvo), ag.al.animate.set_value(0.25), p1.animate.set_opacity(0.3), p2.animate.set_opacity(0.3), run_time=1.1)
        self.degrau("R1.p3", "cartão vira o mini-cartão no canto inferior direito")
        self.fecha_ancora(keep=())
