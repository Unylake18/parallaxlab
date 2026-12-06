"""yt_0086 · PA = A1 bem-vindos, título, mapa do módulo e retomada (fila de contas) · R1 como você viu no ensino médio
(alvos 03–06)."""
from p86 import *  # noqa: F401,F403

PARADAS = [("EP. 14", "PULSOS"), ("EP. 15", "EQUAÇÃO DE ONDA"), ("EP. 16", "ENERGIA"),
           ("EP. 17", "REFLEXÃO E 2D"), ("EP. 18", "DISPERSÃO"), ("EP. 19", "EXERCÍCIOS")]
DEIXAS = [None, "vem a equação que toda onda", "a energia que ela carrega", "bate numa ponta",
          "ondas que se espalham em duas dimensões", "uma rodada de exercícios"]
ICONES = [lambda s: 0.25 * 0.04 / (0.04 + s ** 2), lambda s: 0.2 * np.sin(2 * np.pi * s),
          lambda s: 0.2 * np.sin(2 * np.pi * s) * (1 - np.abs(s)),
          lambda s: 0.25 * np.exp(-((s + 0.2) / 0.12) ** 2) - 0.12 * np.exp(-((s - 0.3) / 0.12) ** 2),
          lambda s: 0.2 * np.sin(9 * s) * np.exp(-(s / 0.3) ** 2), lambda s: 0 * s]


class PA(C86P):
    CANTO = False

    def corpo(self):
        self.a1()
        self.r1()

    # ═══════════════════ A1 (alvos 03–05) ═══════════════════
    def a1(self):
        self.an("A1")
        lg = self.logo(4.2).move_to(P3(0.0, 1.6))
        bv = pend_txt(ta("BEM-VINDOS AO PARALLAX LAB", 20, WH).move_to(P3(0.0, 0.4)))
        cb = caneta(bv, ritmo=0.3)
        self.play(FadeOut(self.wm), FadeIn(lg), cb, run_time=min(1.4, cb.tot))
        self._reg_pena(bv)
        self.remove(self.wm)
        # Gatilho 0 (A.1): título + NESTE VÍDEO
        self.b()
        lg2 = self.logo(5.2)
        lg2.move_to(P3(0.0, 1.6 + lg2.height / 2))
        ep = pend_txt(ta("FÍSICA II · EP. 14", 20, TURQ).move_to(P3(0.0, 0.55)))
        t1 = pend_txt(ta("PULSOS E ONDAS PROGRESSIVAS", 40, WH).move_to(P3(0.0, -0.25)))
        nv = pend_txt(ta("NESTE VÍDEO: A FORMA QUE ANDA", 22, GEO).move_to(P3(0.0, -1.2)))
        self.play(FadeOut(bv), Transform(lg, lg2), run_time=0.5)
        self.remove(bv)
        self.play(caneta(ep, ritmo=0.35), caneta(t1, ritmo=0.3), run_time=1.3)
        self._reg_pena(ep)
        self._reg_pena(t1)
        self.pena(nv, ritmo=0.35)
        T_a2 = self.tq(1)
        self.ate_t(min(self.t + 1.6, T_a2 - 1.4))
        self.marca("03_A1_titulo")
        self.play(FadeOut(lg), FadeOut(ep), FadeOut(t1), FadeOut(nv), run_time=0.45)
        self.remove(lg, ep, t1, nv)
        self.wm.set_opacity(0.45)
        self.add(self.h1)
        self.play(FadeIn(self.wm), caneta(pend_txt(self.h1), ritmo=0.18), run_time=0.8)
        self.degrau("A.1", "título · neste vídeo: a forma que anda")
        # Gatilho 1 (A.2): o mapa do módulo, parada a parada
        self.b()
        xs = np.linspace(-6.0, 6.0, 6)
        trilho = seg((-6.3, 0.6), (6.3, 0.6), GEO, 1.8, 0.7)
        self.titulo("ONDAS MECÂNICAS", rt=0.5, extra=(Create(trilho),))
        for i, ((epn, nm), dx) in enumerate(zip(PARADAS, DEIXAS)):
            if dx:
                tg = self.t_gat(dx)
                if tg is not None:
                    self.ate_t(tg)
            c = TURQ if i == 0 else GEO
            bol = Circle(radius=0.2 if i == 0 else 0.13).set_fill("#081A22", 1).set_stroke(c, 2.6 if i == 0 else 1.8).move_to(P3(xs[i], 0.6))
            ic = onda_icone(xs[i], 2.05, ICONES[i], cor=c, w=2.2)
            te = ta(epn, 15, c).move_to(P3(xs[i], 1.25))
            tn = ta(nm, 15, WH if i == 0 else GEO).move_to(P3(xs[i], -0.05))
            extra = []
            if i == 5:
                q_ = ta("?", 22, GEO).move_to(P3(xs[i], 2.05))
                extra.append(q_)
            for m in (te, tn, *extra):
                m._coluna = False
            self.play(GrowFromCenter(bol), Create(ic), run_time=0.45)
            self.pena(te, tn, *extra, ritmo=0.3)
            if i == 0:
                aq = ta("VOCÊ ESTÁ AQUI", 13, TURQ, minimo=14.6).move_to(P3(xs[0], -0.6))
                aq._coluna = False
                self.pena(aq, ritmo=0.35)
        self.degrau("A.2", "mapa do módulo: EP. 14 a EP. 19 (EP. 14 aceso)")
        self.ate_t(self.tb() - 0.9)
        self.marca("04_A1_mapa_modulo")
        # Gatilho 2 (A.3): a fila de contas
        sai_ = [m for m in self.snap() if m is not self.h2]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.b()
        xs8 = np.arange(-4.0, 4.01, 1.0)
        T_f0 = self.tc() + 0.9

        def y0(t):
            ph = (t - T_f0) % 4.0 if t >= T_f0 else -1.0
            if ph < 0:
                return 0.0
            if ph < 0.6:
                return 1.1 * float(ss(ph / 0.6))
            if ph < 2.0:
                return 1.1
            if ph < 2.6:
                return 1.1 * (1 - float(ss((ph - 2.0) / 0.6)))
            return 0.0

        def ys():
            t = self.tc()
            return [y0(t - 0.25 * j) for j in range(len(xs8))]
        fila = VGroup()
        fio = VMobject().set_stroke(STEEL, 2.2)
        cs = VGroup(*[Circle(radius=0.16).set_fill(CONTA, 1).set_stroke(TURQ if j == 0 else WH, 2.4 if j == 0 else 1.8) for j in range(len(xs8))])

        def up_f(m):
            yy = ys()
            pts = [P3(x, y) for x, y in zip(xs8, yy)]
            fio.set_points_smoothly(pts)
            for c_, p in zip(cs, pts):
                c_.move_to(p)
        fila.add(fio, cs)
        fila.add_updater(up_f)
        up_f(fila)
        setas = VGroup()
        for j in range(4):
            def f(j=j):
                yy = ys()
                if j == 0:
                    ph = (self.tc() - T_f0) % 4.0 if self.tc() >= T_f0 else -1
                    if not (0 <= ph < 2.0):
                        return None
                    return ((xs8[0], yy[0] + 0.25), (xs8[0], yy[0] + 0.8))
                d = yy[j - 1] - yy[j]
                if d < 0.06:
                    return None
                return ((xs8[j], yy[j] + 0.22), (xs8[j], yy[j] + 0.22 + 0.55 * d))
            setas.add(SetaViva(f, FC, w=2.8 if j == 0 else 2.2, ponta=0.16 if j == 0 else 0.12, larg=0.13 if j == 0 else 0.1))
        rF = Fm([("F", FC)], size=24, caneta=False)
        rF._coluna = False
        rF.add_updater(lambda m: m.move_to(P3(xs8[0] + 0.32, ys()[0] + 0.62)).set_opacity(1.0 if setas[0].get_stroke_opacity() > 0.1 else 0.0))
        self.titulo(TITULOS["A1"], rt=0.6, extra=(Create(fio), *[GrowFromCenter(c_) for c_ in cs]))
        self.add(fila, setas, rF)
        frase = topo_txt("CADA CONTA PUXA A VIZINHA")
        frase.move_to(P3(0, -2.0))
        self.esc(frase, rmax=1.6)
        self.degrau("A.3", "cada conta puxa a vizinha (atraso de 0,25 s por conta)")
        T_end = self.alvo / FPS - 0.6
        k = math.floor((T_end - 0.9 - T_f0) / 4.0)
        self.ate_t(round((T_f0 + 4.0 * k + 0.6) * FPS) / FPS)
        self.marca("05_A1_retomada")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════ R1 · COMO VOCÊ VIU NO ENSINO MÉDIO (alvo 06) ═══════════════════
    def r1(self):
        self.an("R1")
        card = RoundedRectangle(corner_radius=0.15, width=10.0, height=5.0).set_fill(CARD, 0.96).set_stroke(GEO, 1.8).move_to(P3(0, 0.5))
        tit = txt("ENSINO MÉDIO", 17.1, WH, up=False)
        poe_em(tit, -4.6, 2.38, "left")
        sep = Line(P3(-4.6, 2.0), P3(4.6, 2.0), stroke_width=1.0, color=GEO).set_stroke(opacity=0.5)
        sep.set_z_index(7)
        tit._coluna = False
        for m in (card, tit):
            m.set_z_index(4 if m is card else 8)
        # desenhos vivos (acima do cartão)
        t0 = self.tc()
        ola = VGroup(*[Dot(radius=0.07, color=GEO) for _ in range(5)])
        ola.add_updater(lambda m: [d.move_to(P3(-3.9 + 0.22 * k, 1.2 + 0.2 * math.exp(-((k - ((self.tc() - t0) * 2.2) % 7 + 1) / 0.8) ** 2)))
                                   for k, d in enumerate(m)])
        mola = VMobject().set_stroke(GEO, 1.8)

        def up_mola(m):
            ph = (self.tc() - t0) * 1.4
            u = np.linspace(0, 1, 160)
            xx = -4.1 + u + 0.06 * np.sin(2 * np.pi * (u * 1.3 - ph)) * 1.0
            m.set_points_as_corners([P3(a, 0.2 + 0.12 * math.sin(2 * math.pi * 9 * b)) for a, b in zip(xx, u)])
        mola.add_updater(up_mola)
        crd = VMobject().set_stroke(GEO, 1.8)
        crd.add_updater(lambda m: m.set_points_as_corners([P3(-4.1 + a, -0.88 + 0.1 * math.exp(-((a - ((self.tc() - t0) * 0.6) % 1.4 + 0.2) / 0.12) ** 2))
                                                           for a in np.linspace(0, 1.0, 60)]))
        for m in (ola, mola, crd):
            m.set_z_index(6)
        ola.update()
        mola.update()
        crd.update()
        l1 = txt("ONDA LEVA ENERGIA, NÃO MATÉRIA", 22.0, WH, up=False)
        poe_em(l1, -2.6, 1.13, "left")
        l2 = txt("TRANSVERSAL × LONGITUDINAL", 22.0, WH, up=False)
        poe_em(l2, -2.6, 0.08, "left")
        l3 = Fm([v_, "=", RZ([FT_, "/", mu_])], size=34)
        poe_em(l3, -2.6, -1.0, "left")
        for m in (l1, l2, l3):
            m.set_z_index(7)
            m._coluna = False
        # Gatilho 0 (R.1) com o título; o cartão nasce junto
        self.b()
        self.titulo_e(TITULOS["R1"], tit, l1, ritmo=0.6, extra=(DrawBorderThenFill(card), Create(sep), *[GrowFromCenter(d) for d in ola]))
        self.add(ola)
        self.ponte_log("cartão ENSINO MÉDIO (1ª menção)")
        self.degrau("R.1", "onda leva energia, não matéria")
        # Gatilho 1 (R.2)
        self.b()
        self.play(Create(mola), run_time=0.5)
        self.add(mola)
        self.esc(l2, rmax=1.4)
        self.degrau("R.2", "transversal × longitudinal")
        # Gatilho 2 (R.3)
        self.b()
        self.play(Create(crd), run_time=0.5)
        self.add(crd)
        self.esc(l3, rmax=1.4)
        self.degrau("R.3", "v = √(F_T/μ)")
        # Gatilho 3 (R.4): selo ENSINO SUPERIOR
        self.b()
        st = linha([("@ENSINO SUPERIOR · A ONDA COMO FUNÇÃO DE", WH), x_, ("@E", WH), "t", ("@· DE ONDE SAI A RAIZ", WH)], size=24, tsize=14.0)
        st.move_to(P3(0, -2.7))
        st._coluna = False
        bx = RoundedRectangle(corner_radius=0.1, width=st.width + 0.44, height=0.5).set_stroke(TURQ, 2.4).set_fill(SELO_F, 1).move_to(P3(0, -2.7))
        self.play(Create(bx), run_time=0.4)
        self.pena(st, ritmo=0.45)
        self.ponte_log("selo ENSINO SUPERIOR")
        self.degrau("R.4", "selo ENSINO SUPERIOR · a onda como função de x e t · de onde sai a raiz")
        self.ate_t(self.alvo / FPS - 3.4)
        self.marca("06_R1_ensino_medio")
        # o cartão encolhe para o slot do canto inferior direito e some antes do B1-1
        mini, _ = mini_em(4.3, -2.0)
        grande = VGroup(card, tit, sep, l1, l2, l3, ola, mola, crd)
        for m in (ola, mola, crd):
            m.clear_updaters()
        ja = [m for m in mini.get_family() if hasattr(m, "_txt") or hasattr(m, "_tex")]
        for m in ja:
            ja_escrita(m)
        self.play(FadeOut(VGroup(bx, st)), ReplacementTransform(grande, mini), run_time=1.0)
        self.ate_t(self.alvo / FPS - 1.2)
        self.fecha_ancora(antes=0.45)
