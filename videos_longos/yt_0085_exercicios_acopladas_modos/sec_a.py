"""yt_0085 · PA = A1 bem-vindos e o roteiro · H2 a receita (alvos 02–03)."""
from x85 import *  # noqa: F401,F403

ETQ = [["DOIS CARRINHOS", "LER A SOLUÇÃO", "O EMPURRÃO", "A TROCA", "OS DESAFINADOS"],
       ["A RAZÃO ÁUREA", "AS 4 CONTAS", "O PIANO", "O PÊNDULO PARADO", "O CO₂"]]
REC = ["ESCREVA AS EQUAÇÕES: UMA POR MASSA", "ACHE OS MODOS: SOMA E DIFERENÇA, OU O DETERMINANTE",
       "MONTE A SOLUÇÃO: SOMA DOS MODOS + CONDIÇÕES INICIAIS", "CONFERE: SUBSTITUI, CASO-LIMITE, PLAUSIBILIDADE"]
FAIXAS = ["MHS", "AMORTECIDAS E FORÇADAS", "ACOPLADAS"]


def etiqueta(s_, x, y, w=2.64, h=0.54, cor=GEO, size=15.6, tcor=WH, ok=False):
    r = RoundedRectangle(corner_radius=0.1, width=w, height=h).set_stroke(cor, 1.6).set_fill(CARD, 0.95).move_to(P3(x, y))
    t = ta(s_, size, tcor, minimo=0).move_to(P3(x + (0.16 if ok else 0), y))
    g = VGroup(r, t)
    if ok:
        g.add(check_vec(t.get_left()[0] - 0.22, y, s=0.2, cor=TURQ, w=2.8))
    g.r, g.t = r, t
    return g


def faixas(oks=(True, True, False), cor3=WH):
    out = []
    for i, (e, ok) in enumerate(zip(FAIXAS, oks)):
        out.append(etiqueta(e, -5.0 + 3.6 * i, -2.5, w=3.2, h=0.5, cor=TURQ if ok else cor3, size=16.4, tcor=TURQ if ok else cor3, ok=ok))
    return out


def receita(ys, y_dic=None, s1=False):
    """dicionário do ponto + quatro passos numerados (círculo turquesa em x = −5,8; texto a partir de x = −5,3)."""
    lin = []
    for i, (s_, y) in enumerate(zip(REC, ys)):
        c = Circle(radius=0.24).set_stroke(TURQ, 2.2).set_fill(SELO_F, 1).move_to(P3(-5.8, y))
        n = txt(str(i + 1), 17.0, TURQ, up=False).move_to(P3(-5.8, y))
        l_ = ta(s_, 21, WH)
        l_.move_to(P3(0, y)).align_to(P3(-5.3, 0), LEFT)
        lin.append((c, n, l_))
    # v3: os quatro passos centrados no cartão (x = 0); no S1 (tags à direita) fica como estava
    if s1:
        return lin
    esq = min(c.get_left()[0] for c, _, _ in lin)
    dir_ = max(l_.get_right()[0] for _, _, l_ in lin)
    dx = -(esq + dir_) / 2
    for c, n, l_ in lin:
        for m in (c, n, l_):
            m.shift(RIGHT * dx)
    return lin


class PA(Base):
    CANTO = False

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # A1 · BEM-VINDOS E O ROTEIRO (alvo 02)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("A1")
        lg = self.logo(4.0)
        lg.move_to(P3(0.0, 2.2 + lg.height / 2))
        bv = pend_txt(ta("BEM-VINDOS AO PARALLAX LAB", 24, WH).move_to(P3(0.0, 1.25)))
        cb = caneta(bv, ritmo=0.3)
        self.play(FadeIn(lg, scale=0.97), cb, run_time=max(1.2, cb.tot))
        self._reg_pena(bv)
        # A.1: episódio, título e NESTE VÍDEO
        self.b()
        ep = pend_txt(ta("FÍSICA II · EP. 13", 20, TURQ).move_to(P3(0.0, 1.55)))
        t1 = pend_txt(ta("EXERCÍCIOS DO MÓDULO: OSCILAÇÕES ACOPLADAS E MODOS NORMAIS", 30, WH).move_to(P3(0.0, 0.9)))
        nv = pend_txt(ta("NESTE VÍDEO:", 16, GEO).move_to(P3(0, 0.1)).align_to(P3(-7.0, 0), LEFT))
        self.play(FadeOut(bv), run_time=0.35)
        self.remove(bv)
        self.play(caneta(ep, ritmo=0.35), caneta(t1, ritmo=0.22), run_time=1.8)
        self._reg_pena(ep)
        self._reg_pena(t1)
        self.pena(nv, ritmo=0.6)
        filas = [[etiqueta(e, -5.68 + 2.84 * c, -0.55 - 0.75 * r) for c, e in enumerate(f)] for r, f in enumerate(ETQ)]

        FALA = [["dois carrinhos", "lê uma solução", "dá um empurrão", "a energia passar", "travar no meio"],
                ["duas massas penduradas", "quatro contas", "corda de piano", "fica parado", "gás carbônico"]]

        def acende(fila, frases):
            """v2: cada etiqueta acende no instante em que a voz a cita, com uma varredura suave da borda."""
            for k, (e, fr) in enumerate(zip(fila, frases)):
                tg = self.t_gat(fr)
                if tg is not None and tg - self.t > 1 / FPS:
                    self.wait(tg - self.t)
                nxt = self.t_gat(frases[k + 1]) if k + 1 < len(frases) else self.tb()
                rt = max(0.8, min(2.6, (nxt or self.t + 1.6) - self.t - 0.1))
                self.play(DrawBorderThenFill(e.r, rate_func=smooth), caneta(pend_txt(e.t), ritmo=0.45), run_time=rt)
                self._reg_pena(e.t)
        # A.2 e A.3: cada etiqueta na citação
        self.b()
        acende(filas[0], FALA[0])
        self.b()
        acende(filas[1], FALA[1])
        # A.4: as três faixas do ciclo de oscilações e a seta, que cresce devagar até ONDAS MECÂNICAS (apagada)
        self.b()
        fx = faixas()
        sa = seta((3.9, -2.5), (4.8, -2.5), GEO, w=2.4, ponta=0.18, larg=0.14)
        om = ta("ONDAS MECÂNICAS", 16.4, GEO).move_to(P3(6.2, -2.5)).set_opacity(0.6)
        self.play(LaggedStart(*[AnimationGroup(DrawBorderThenFill(f.r), caneta(pend_txt(f.t), ritmo=0.3),
                                               *([Create(f[2])] if len(f) > 2 else [])) for f in fx], lag_ratio=0.5), run_time=3.6)
        for f in fx:
            self._reg_pena(f.t)
        resta = max(2.0, self.alvo / FPS - 1.4 - self.t)
        self.play(GrowArrow_(sa), run_time=resta * 0.55, rate_func=smooth)
        self.play(caneta(pend_txt(om), ritmo=1.0), run_time=resta * 0.45)
        self._reg_pena(om)
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("02_A1_titulo")
        self._fecha(antes=0.45)
        sai_ = self.snap()
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.wait(1 / FPS)

        # ═══════════════════════════════════════════════════════════════════════
        # H2 · A RECEITA (alvo 03)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("H2")
        card = RoundedRectangle(corner_radius=0.15, width=13.2, height=5.4).set_stroke(GEO, 1.4).set_fill(PANEL, 0.95).move_to(P3(0, -0.1))
        self.add(self.h1)
        self.play(*E(self.h1, ritmo=0.18), DrawBorderThenFill(card), run_time=0.6)
        self.titulo("A RECEITA", rt=0.45)
        tt = np.linspace(0, 2.6, 200)
        c1 = pc(-6.0 + tt, 1.3 + 0.55 * np.sin(2.2 * tt), X, w=3.2)
        c2 = pc(0.2 + tt, 1.3 + 0.55 * np.sin(2.2 * tt), X, w=3.2)
        t0 = math.pi / 2.2            # v2: maior descida de x(t) (cruzamento descendente por zero)
        y0_ = 1.3 + 0.55 * math.sin(2.2 * t0)
        sl = 0.55 * 2.2 * math.cos(2.2 * t0)
        dx_ = 0.45 / math.hypot(1, sl)
        tg = seg((-6.0 + t0 - dx_, y0_ - dx_ * sl), (-6.0 + t0 + dx_, y0_ + dx_ * sl), VEL, 2.6)
        pt1 = Dot(P3(-6.0 + t0, y0_), radius=0.06, color=VEL)
        # triângulo fino de catetos Δt e Δx sobre a tangente
        A_ = (-6.0 + t0 - 0.28, y0_ - 0.28 * sl)
        B_ = (-6.0 + t0 + 0.28, y0_ + 0.28 * sl)
        tri = VGroup(seg(A_, (B_[0], A_[1]), WH, 1.3, 0.8), seg((B_[0], A_[1]), B_, X, 1.6, 0.95),
                     rotm(r"\Delta t", (A_[0] + B_[0]) / 2 + 0.05, A_[1] + 0.2, size=18, ha="center"),
                     rotm(r"«X|\Delta x»", B_[0] + 0.28, (A_[1] + B_[1]) / 2, size=18, ha="center"))
        tv = 3 * math.pi / 4.4        # fundo do vale de x(t)
        arco = Arc(radius=0.376, start_angle=math.radians(145), angle=math.radians(250), arc_center=P3(0.2 + tv, 1.3 - 0.55 + 0.376)).set_stroke(ACC, 3.4)
        d1 = Lm(r"«V|\dot{x}»=d«X|x»/dt", size=32)
        d2 = Lm(r"«A|\ddot{x}»=d^2«X|x»/dt^2", size=32)
        for d_, x in ((d1, -3.2), (d2, 3.0)):
            d_._coluna = False
            poe_em(d_, x, 1.98, "left")
        r1 = ta("UM PONTO: VELOCIDADE", 14.5, VEL, minimo=0).move_to(P3(0, 1.55)).align_to(P3(-3.2, 0), LEFT)
        r2 = ta("DOIS PONTOS: ACELERAÇÃO", 14.5, ACC, minimo=0).move_to(P3(0, 1.55)).align_to(P3(3.0, 0), LEFT)
        # o x vem primeiro; o ponto em cima do x nasce junto com a tangente (e os dois pontos com a curvatura)

        def partes(d_, npt):
            gl = sorted(list(d_[0]), key=lambda g: g.height)
            pts = VGroup(*gl[:npt])
            resto = VGroup(*[g for g in d_[0] if g not in pts.submobjects])
            resto._tex, pts._tex = d_._tex + " (x)", d_._tex + " (pontos)"
            return resto, pts
        a1, p1 = partes(d1, 1)
        a2, p2 = partes(d2, 2)
        for g_ in (a1, p1, a2, p2):          # partes provisórias da mesma fórmula: fora da auditoria de caixas
            g_._sobre = True
        # H2.0: o dicionário do ponto (desenhado com calma, ocupando a fala até o passo ①)
        self.b()
        u = max(1.0, (self.tb() - self.t - 1.0) / 7.0)
        self.play(Create(c1), Create(c2), run_time=1.6 * u, rate_func=linear)
        self.play(caneta(pend_txt(a1), ritmo=0.6), caneta(pend_txt(a2), ritmo=0.6), run_time=1.2 * u)
        self.play(Create(tg), GrowFromCenter(pt1), caneta(pend_txt(p1), ritmo=0.8), run_time=1.0 * u)
        self.play(*E(tri, ritmo=0.6), *E(r1, ritmo=0.5), run_time=1.2 * u)
        self.play(Create(arco), caneta(pend_txt(p2), ritmo=0.8), run_time=1.0 * u)
        self.play(*E(r2, ritmo=0.5), run_time=0.8 * u)
        for m in (d1, d2, r1, r2):
            self._reg_pena(m)
        self.remove(a1, p1, a2, p2)          # as partes voltam a ser uma fórmula só
        ja_escrita(d1)
        ja_escrita(d2)
        self.add(d1, d2)
        # H2.1–H2.4: os quatro passos
        lin = receita([0.3, -0.45, -1.2, -1.95])
        for i in range(4):
            self.b()
            c, n, l_ = lin[i]
            self.play(GrowFromCenter(c), caneta(pend_txt(n), ritmo=0.4), run_time=0.45)
            self._reg_pena(n)
            tot = caneta(l_.copy()).tot
            folga = self.tb() - self.t - 0.3
            self.pena(pend_txt(l_), ritmo=min(6.0, max(0.35, folga / tot)))
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("03_H2_receita")
        self.encerra(rt=0.4)
