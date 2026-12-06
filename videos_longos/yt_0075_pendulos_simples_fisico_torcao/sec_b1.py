"""yt_0075 · PB1 = B1-1 o pêndulo ideal · B1-2 as forças · B1-3 Newton na tangente · B1-4 a tração (alvos 05–08)."""
from k75 import *  # noqa: F401,F403
from k75 import _base_y  # noqa: F401

TH_B1 = 25.0          # ângulo de leitura no B1-1/B1-2 (exagerado para ler)
TH_B13 = 18.0         # amplitude do B1-3 (alvo 07)


def u_fio(th):
    t = math.radians(th)
    return np.array([-math.sin(t), math.cos(t)])          # da bolinha para o pivô


def t_tan(th):
    t = math.radians(th)
    return np.array([-math.cos(t), -math.sin(t)])         # tangente, sentido de θ decrescente


def setas_b14(bx, by, ft=1.75):
    """estado final do B1-4 (alvo 08): peso, F_T, a_c e v na bolinha no ponto mais baixo."""
    g = VGroup()
    pe = seta((bx, by), (bx, by - 1.2), FC)
    lpe = Fm([("m", MAS), ("g", ACC)], size=26.4, caneta=False)
    lpe.shift(RIGHT * (bx + 0.15 - lpe.get_left()[0]) + UP * (by - 1.3 - _base_y(lpe)))
    ftr = seta((bx, by), (bx, by + ft), FC)
    lft = Fm([("F_T", FC)], size=26.4, caneta=False)
    lft.shift(RIGHT * (bx + 0.2 - lft.get_left()[0]) + UP * (by + 1.6 - _base_y(lft)))
    ac = seta((bx - 0.45, by), (bx - 0.45, by + 0.7), ACC, w=2.6, ponta=0.16, larg=0.13)
    lac = Fm([("a_c", ACC)], size=21.6, caneta=False)
    lac.shift(RIGHT * (bx - 0.65 - lac.get_right()[0]) + UP * (by + 0.55 - _base_y(lac)))
    v = seta((bx + 0.3, by), (bx + 1.2, by), VEL, w=3.0, ponta=0.18, larg=0.15)      # alvo v2: na altura da bolinha
    lv = Fm([("v", VEL)], size=26.4, caneta=False)
    lv.shift(RIGHT * (bx + 1.3 - lv.get_left()[0]) + UP * (by - 0.12 - _base_y(lv)))
    g.add(pe, lpe, ftr, lft, ac, lac, v, lv)
    return g


def linhas_b14():
    l1 = L([("F_T", FC), ("-", WH), ("m", MAS), ("g", ACC), (r"\cos", WH), (TH, ANG), ("=", WH), ("m", MAS), ("L", GEO), ("(", WH),
            (r"d\theta/dt", VEL), (")^2", WH)], LIN[1])
    l2 = L([("@EMBAIXO:", WH), ("F_T", FC), (">", WH), ("m", MAS), ("g", ACC)], LIN[2])
    return l1, l2


def fim_pb1(c):
    """estado do último quadro do PB1 (= primeiro do PB2): pêndulo parado embaixo, setas do B1-4 e as duas linhas."""
    p = Pend(c, PX, PY, LP, th=0.0, nome="B1")
    c.ap(p.f3d)
    bx, by = p.bola()
    s = setas_b14(bx, by)
    l1, l2 = linhas_b14()
    for m in (l1, l2):
        ja_escrita(m)
    return p, s, l1, l2


class PB1(Base):
    ANTES = "COMO VOCÊ VIU NO ENSINO MÉDIO"

    def corpo(self):
        # ── B1-1 · o pêndulo ideal ───────────────────────────────────────────────────────────────────────
        self.an("B1-1")
        p = Pend(self, PX, PY, LP, th=0.0, alpha=0.0, nome="B1")
        self.ap(p.f3d)
        self.add(p.aro)
        self.titulo("O PÊNDULO IDEAL", extra=(p.al.animate.set_value(1.0),), rt=0.6)     # palco novo já no 1º quadro (v2 §1)
        self.play(Create(p.vert), run_time=0.6)
        self.gat("um fio preso no teto")
        self.gat("a posição dela fica inteira")
        arc = arco_th(PX, PY, p.deg, r=0.9)
        lth = rotulo_th(PX, PY, p.deg, r=0.9, size=26.4)
        self.add(arc)
        self.play(p.th.animate.set_value(TH_B1), run_time=1.4, rate_func=smooth)
        self.play(caneta(lth), run_time=0.6)
        self.gb("o ângulo téta que o fio faz com a vertical")
        l1 = L([(TH, ANG), ("@: ÂNGULO COM A VERTICAL (EM RADIANOS)", WH)], LIN[0])
        self.pena(l1)
        self.gat("para a esquerda negativo")
        self.play(p.th.animate.set_value(-TH_B1), run_time=1.1, rate_func=smooth)
        self.wait(0.3)
        self.play(p.th.animate.set_value(TH_B1), run_time=1.1, rate_func=smooth)
        bxx, byy = bola_xy(PX, PY, 1.5, TH_B1)
        n = np.array([math.cos(math.radians(TH_B1)), math.sin(math.radians(TH_B1))])      # normal ao fio, para a direita
        c0, c1 = np.array([PX, PY]) + 0.2 * n, np.array(p.bola()) + 0.2 * n - 0.26 * u_fio(TH_B1) * -1
        c1 = np.array(bola_xy(PX, PY, LP - 0.28, TH_B1)) + 0.2 * n
        chL = VMobject().set_points_as_corners([P3(*(c0 - 0.1 * n)), P3(*c0), P3(*c1), P3(*(c1 - 0.1 * n))]).set_stroke(GEO, 2.0)
        lL = Fm([("L", GEO)], size=26.4, caneta=False)
        lL.shift(RIGHT * (bxx + 0.35 - lL.get_left()[0]) + UP * (byy + 0.05 - _base_y(lL)))
        lL._caneta, lL._esc = True, False
        self.gat("e por que radiano")
        self.play(caneta(lL), run_time=0.4)
        self.gat("o caminho percorrido sai de graça")
        traj = DashedVMobject(Arc(radius=LP, start_angle=math.radians(-165), angle=math.radians(150), arc_center=P3(PX, PY)),
                              num_dashes=70).set_stroke(GEO, 1.6, 0.5)
        arcs = Arc(radius=LP + 0.25, start_angle=-PI / 2, angle=math.radians(TH_B1), arc_center=P3(PX, PY)).set_stroke(X, 3.4)
        ls = Fm([("s", X)], size=26.4, caneta=False).move_to(P3(PX + 0.55, PY - LP - 0.55))
        ls._caneta, ls._esc = True, False
        self.play(Create(traj), run_time=0.7)
        self.play(Create(arcs), run_time=0.6)
        self.play(caneta(ls), run_time=0.4)
        self.gb("o arco é o comprimento do fio vezes o ângulo téta")
        l2 = L([("s", X), ("=", WH), ("L", GEO), (TH, ANG)], LIN[1])
        self.escreve(l2, voos=[(ls, [0]), (lL, [2]), (lth, [3])], nota="s do arco, L da chave, θ do arco")
        self.degrau("B1-1.2", "s = Lθ (θ voa do arco, L da chave)")
        self.gb("o fio não tem massa e não estica")
        l3 = L([("@FIO SEM MASSA; BOLINHA PONTUAL; SEM ATRITO", WH)], LIN[2])
        et = VGroup(ta("FIO SEM MASSA, NÃO ESTICA · BOLINHA PONTUAL", 19, DIM, bold=False),
                    ta("SEM AR, SEM ATRITO NO PIVÔ", 19, DIM, bold=False)).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        et.move_to(P3(0, -1.95)).align_to(P3(-7.0, 0), LEFT)
        et._tex = "nota B1-1"
        et._caneta, et._esc = True, False
        self.pena(l3, et)
        self.wait(1.0)
        self.marca("05_B1-1_pendulo_ideal")
        # ── B1-2 · as forças ─────────────────────────────────────────────────────────────────────────────
        self.an("B1-2")
        arc2 = arco_th(PX, PY, p.deg, r=0.8)
        lth2 = rotulo_th(PX, PY, p.deg, r=0.8, size=26.4)
        sai = [l1, l2, l3, et, traj, arcs, ls, lL]
        self.play(*[FadeOut(m) for m in sai], ReplacementTransform(arc, arc2), ReplacementTransform(lth, lth2), run_time=0.6)
        self.remove(*sai)
        arc, lth = arc2, lth2
        self.titulo("AS FORÇAS")
        bx, by = p.bola()
        u, tg = u_fio(TH_B1), t_tan(TH_B1)
        th = math.radians(TH_B1)
        pe = seta((bx, by), (bx, by - 1.6), FC)
        lpe = Fm([("m", MAS), ("g", ACC)], size=26.4, caneta=False)
        lpe.shift(RIGHT * (bx + 0.12 - lpe.get_left()[0]) + UP * (by - 1.75 - _base_y(lpe)))
        lpe._caneta, lpe._esc = True, False
        ftr = seta((bx, by), (bx + 1.25 * u[0], by + 1.25 * u[1]), FC)
        lft = Fm([("F_T", FC)], size=28.8, caneta=False)          # alvo v2: no meio da seta, à esquerda
        lft.shift(RIGHT * (bx + 0.625 * u[0] - 0.3 - lft.get_right()[0]) + UP * (by + 0.625 * u[1] - 0.02 - _base_y(lft)))
        lft._caneta, lft._esc = True, False
        self.gat("o peso para baixo")
        self.play(Create(pe), run_time=0.7)
        self.play(caneta(lpe), run_time=0.4)
        self.gat("e a tração no fio")
        self.play(Create(ftr), run_time=0.7)
        self.play(caneta(lft), run_time=0.4)
        q = np.array([bx, by]) + 0.28 * u
        perp = VMobject().set_points_as_corners([P3(*(q + 0.2 * tg)), P3(*(q + 0.2 * tg + 0.2 * u)), P3(*(q + 0.2 * u))]).set_stroke(WH, 1.8)
        self.gb("a tração está sempre em cima do fio")
        self.play(Create(perp), run_time=0.5)
        m1 = L([("F_T", FC), ("@ PERPENDICULAR À TRAJETÓRIA", WH)], LIN[0])
        self.escreve(m1, voos=[(lft, [0, 1])], nota="F_T do rótulo")
        rad = 1.6 * math.cos(th)
        comp = 1.6 * math.sin(th)
        Re = np.array([bx, by]) - rad * u                          # ponta da componente ao longo do fio
        Te = np.array([bx, by]) + comp * t_tan(TH_B1)              # ponta da componente tangencial
        tip = np.array([bx, by - 1.6])
        crad = seta((bx, by), tuple(Re), FC, w=3.0)
        ret = VGroup(*[tracejado(tuple(P_), tuple(tip), FC, 1.8, 0.75, dash=0.08) for P_ in (Te, Re)])   # fecha o retângulo
        lrad = Fm([("m", MAS), ("g", ACC), (r"\,\cos", WH), (TH, ANG)], size=24, caneta=False)
        lrad.shift(RIGHT * (Re[0] + 0.15 - lrad.get_left()[0]) + UP * (Re[1] - 0.12 - _base_y(lrad)))
        lrad._caneta, lrad._esc = True, False
        self.gat("decompõe o peso em duas partes")
        self.play(Create(crad), run_time=0.8)
        self.play(caneta(lrad), run_time=0.6)
        self.gb("uma ao longo do fio o peso vezes o cosseno de téta")
        m2 = L([("@PESO:", WH), ("m", MAS), ("g", ACC), (r"\,\cos", WH), (TH, ANG), ("@ (AO LONGO DO FIO)", WH)], LIN[1])
        self.escreve(m2, voos=[(lrad, list(range(6, 6 + 6)))], nota="mg cos θ da componente")
        ctan = seta((bx, by), tuple(Te), FC, w=3.0)
        ltan = Fm([("m", MAS), ("g", ACC), (r"\," + SEN, WH), (TH, ANG)], size=24, caneta=False)
        ltan.shift(RIGHT * (Te[0] - 0.1 - ltan.get_right()[0]) + UP * (Te[1] - 0.3 - _base_y(ltan)))
        ltan._caneta, ltan._esc = True, False
        tha = Arc(radius=0.5, start_angle=-PI / 2, angle=th, arc_center=P3(bx, by)).set_stroke(ANG, 2.4)
        self.gat("e a outra ao longo do caminho")
        self.play(Create(ctan), Create(tha), Create(ret), run_time=0.8)
        self.play(caneta(ltan), run_time=0.6)
        self.gb("a força tangencial é menos o peso vezes o seno de téta")
        m3 = L([("F_{tan}", FC), ("=-", WH), ("m", MAS), ("g", ACC), (r"\," + SEN, WH), (TH, ANG)], LIN[2])
        self.escreve(m3, voos=[(ltan, [6, 7, 8, 9, 10, 11])], nota="mg sen θ da componente tangencial")
        self.degrau("B1-2.3", "F_tan = −mg sen θ (voa da componente)")
        self.wait(1.0)
        self.marca("06_B1-2_forcas")
        # ── B1-3 · Newton na tangente ────────────────────────────────────────────────────────────────────
        self.an("B1-3")
        sai = [m1, m2, m3, pe, lpe, ftr, lft, perp, crad, lrad, ctan, ltan, tha, ret]
        self.play(*[FadeOut(m) for m in sai], run_time=0.5)
        self.remove(*sai)
        lth3 = rotulo_th(PX, PY, p.deg, r=0.8, size=26.4, pequeno=True)   # |θ| < 18°: do outro lado da vertical (v3 §2)
        self.titulo("NEWTON NA TANGENTE", extra=(FadeOut(lth), FadeIn(lth3)))
        lth.clear_updaters()
        self.remove(lth)
        lth = lth3
        self.play(p.th.animate.set_value(TH_B13), run_time=0.8, rate_func=smooth)
        p.solta(TH_B13, W0_1M, tmax=200)
        self.gb("massa vezes a aceleração tangencial é a força tangencial")
        n1 = L([("m", MAS), ("a_{tan}", ACC), ("=", WH), ("F_{tan}", FC)], LIN[0])
        self.pena(n1)
        self.gb("a aceleração ao longo do arco é a derivada segunda do arco")
        n2 = L([("a_{tan}", ACC), ("=d^2", WH), ("s", X), ("/dt^2=", WH), ("L", GEO), ("d^2", WH), (TH, ANG), ("/dt^2", WH)], LIN[1])
        self.pena(n2)
        self.degrau("B1-3.2", "a_tan = d²s/dt² = L d²θ/dt²")
        A = L([("m", MAS), ("L", GEO), ("d^2", WH), (TH, ANG), ("/dt^2", WH), ("=-", WH), ("m", MAS), ("g", ACC), (SEN, WH), (TH, ANG)], LIN[2])
        self.gb("coloca as duas coisas na equação")
        self.pena(A)
        self.degrau("B1-3.3", "m L d²θ/dt² = −m g sen θ")
        B = L([("d^2", WH), (TH, ANG), ("/dt^2", WH), ("=-(", WH), ("g", ACC), ("/", WH), ("L", GEO), (")", WH), (SEN, WH), (TH, ANG)], LIN[3])
        self.gb("agora corta a massa dos dois lados")
        mp = [([0, 11], []), ([2], [0]), ([3], [1]), ([4], [2]), ([5], [3]), ([6], [4]), ([7], [5]), ([8], [6]), ([9], [7]), ([10], [8]),
              ([12], [10]), ([1], [12]), ([13], [14]), ([14], [15]), ([15], [16]), ([16], [17])]
        self.gm("B1-3.3→3.4 os dois m somem; L atravessa", A, B, mp, rt=1.6, copia=True)
        self.degrau("B1-3.4", "d²θ/dt² = −(g/L) sen θ (glyph map: m e m somem juntos, L vai para o denominador)")
        mo = moldura(B.get_left()[0] - 0.15, B.get_bottom()[1] - 0.18, B.get_right()[0] + 0.15, B.get_top()[1] + 0.18)
        self.play(Create(mo), run_time=0.6)
        self.gb("a massa cancelou")
        n5t = L([("@A MASSA CANCELA", TURQ)], LIN[4], x=COLX + 0.36)
        ck5 = check(COLX + 0.13, n5t.get_center()[1], size=24)
        ck5._caneta, ck5._esc = True, False
        n5 = VGroup(ck5, n5t)
        cg, cfs, (xok, yok) = cartao_em(4.2, -1.3, [[("@NÃO DEPENDE DA MASSA", WH)]], escala=0.9)
        self.pena(ck5, n5t)
        self.play(FadeIn(cg), run_time=0.5)
        ok = check(xok, yok[0])
        ok._caneta, ok._esc = True, False
        self.pena(ok)
        print(f"[ponte] ✓ B1-3.5 {self.t:.2f}")
        self.ate_max(p, self.t_fim_anc() - 0.6, sinal=+1)
        self.marca("07_B1-3_newton")
        # ── B1-4 · a tração ──────────────────────────────────────────────────────────────────────────────
        self.an("B1-4")
        sai = [n1, n2, A, B, ck5, n5t, mo, cg, ok]
        self.play(*[FadeOut(m) for m in sai], FadeOut(arc), FadeOut(lth), run_time=0.5)
        self.remove(*sai, arc, lth)
        self.titulo("A TRAÇÃO NO FIO")
        self.gat("ali a bolinha está descrevendo um arco")
        tau_c = p.proximo(0.0, sentido=+1)
        t_s = self.tc() + max(0.0, tau_c - p.tau() - 0.35)          # tempo normal até 0,35 s antes do cruzamento
        t_c = t_s + (tau_c - p.tau.em(t_s)) / 0.4
        p.tau.muda(0.4, ate_tau=tau_c, t=t_s)
        self.ate_t(t_c + 1 / FPS)
        p.para()
        p.th.set_value(0.0)
        print(f"[pendulo] B1-4 para em θ = 0 no quadro {self.nq} (τ = {tau_c:.4f} s, câmera lenta 0,4× nos últimos 0,35 s)")
        bx, by = p.bola()
        s = setas_b14(bx, by, ft=1.2)
        pe, lpe, ftr, lft, ac, lac, v, lv = s
        for m in (lpe, lft, lac, lv):
            m._caneta, m._esc = True, False
        self.play(Create(pe), Create(ftr), Create(v), Create(ac), run_time=0.6)
        self.play(caneta(lpe), caneta(lft), caneta(lv), caneta(lac), run_time=0.5)
        self.gb("a tração menos a parte do peso ao longo do fio")
        l1, l2 = linhas_b14()
        self.pena(l1)
        self.gb("no ponto mais baixo a tração é maior que o peso")
        ftr2 = seta((bx, by), (bx, by + 1.75), FC)
        lft2 = Fm([("F_T", FC)], size=26.4, caneta=False)
        lft2.shift(RIGHT * (bx + 0.2 - lft2.get_left()[0]) + UP * (by + 1.6 - _base_y(lft2)))
        self.play(Transform(ftr, ftr2), Transform(lft, lft2), run_time=0.9)
        self.pena(l2)
        self.marca("08_B1-4_tracao")

    def t_fim_anc(self):
        return self.alvo / FPS
