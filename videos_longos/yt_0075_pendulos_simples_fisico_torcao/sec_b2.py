"""yt_0075 · PB2 = B2-1 não é MHS: o seno e a reta · B2-2 pequenos ângulos · B2-3 números (alvos 09–11)."""
from k75 import *  # noqa: F401,F403
from k75 import _base_y  # noqa: F401
from sec_b1 import fim_pb1

GX, GY, GK = -4.0, 0.0, 2.0            # gráfico do B2-1: origem e escala (1 u = 0,5 rad nos dois eixos)
TX, TY = -7.0, -2.0                   # θ(t) do B2-2 (1 u = T/4)
L22 = 2.4                             # fio na tela no B2-2 (cabe o gráfico embaixo)


def grafico_b21():
    """faixa ±15°, eixos, reta y = θ (branca) e sen θ (âmbar), rótulos: geometria do alvo 09."""
    fx = Rectangle(width=2 * 0.2618 * GK, height=5.6, stroke_width=0).set_fill(TURQ, 0.08).move_to(P3(GX, GY - 3.0 + 2.8))
    ax = eixo2(GX, GY, -3.2, 3.2, -2.9, 2.6, rx=[(TH, ANG)], ry=[("F", FC)])
    reta = VMobject().set_points_as_corners([P3(GX + GK * t, GY + GK * t) for t in (-1.35, 1.3)]).set_stroke(WH, 3.0)
    sen = VMobject().set_points_as_corners([P3(GX + GK * t, GY + GK * math.sin(t)) for t in np.linspace(-PI / 2, PI / 2, 300)]).set_stroke(ANG, 4.0)
    lr = poe_em(Fm([(TH, WH)], size=24, caneta=False), GX + 2.7, GY + 2.15 - 0.1)
    ls = poe_em(Fm([(SEN, ANG), (TH, ANG)], size=24, caneta=False), GX + 2.75, GY + 1.55 - 0.1)
    l15 = ta("±15°", 17, TURQ, bold=False, minimo=17).move_to(P3(GX, GY - 3.3))
    return fx, ax, reta, sen, lr, ls, l15


def cursor_b21(a_deg):
    a = math.radians(a_deg)
    x = GX + GK * a
    s = seg((x, GY + GK * math.sin(a)), (x, GY + GK * a), X, 3.0)
    e = 100 * (a - math.sin(a)) / math.sin(a) if a > 1e-4 else 0.0
    t = f"{e:.0f} %" if e >= 9.5 else f"{e:.1f} %".replace(".", ",")
    lb = ta(t, 19, X).move_to(P3(0, GY + GK * (a + math.sin(a)) / 2)).align_to(P3(x + 0.22, 0), LEFT)
    return VGroup(s, lb)


def objs_b23():
    """rótulo L e as quatro linhas do B2-3 + selo da Lua (estado final do PB2)."""
    lL = poe_em(Fm([("L", GEO), (r"=1{,}000\,\mathrm{m}", WH)], size=24), PX + 0.35, PY - 1.6 - 0.1)
    e1 = L([("T", VEL), (r"=2\pi", WH), RZ([(r"1{,}000\,\mathrm{m}", GEO), ("/", WH), (r"9{,}80\,\mathrm{m/s^2}", ACC)])], LIN[0])
    e2 = L([("T", VEL), (r"=2\pi\cdot 0{,}3194\,\mathrm{s}=2{,}007\,\mathrm{s}", WH)], LIN[1])
    e3 = L([("4", WH), ("L", GEO), (r"\Rightarrow 2", WH), ("T", VEL)], LIN[2])
    e4 = L([("@LUA:", WH), ("T", VEL), (r"=4{,}94\,\mathrm{s}", WH)], LIN[3])
    sl = selo(-3.0, -2.0, "LUA: g = 1,62 m/s²", ACC)
    return lL, e1, e2, e3, e4, sl


def relogio_obj(th, a=1.0):
    return o_alfa({"t": "relogio", "x": -6.5, "y": 0.5, "s": 1 / 1.1, "th": r4(th, 2)}, a)     # caixa de x = −7 a −6 (retícula)


def fim_pb2(c):
    """estado do último quadro do PB2 (= primeiro do PB3): pêndulo de 1 m e relógio seguindo a mesma equação, linhas do B2-3."""
    st = json.loads((AQUI / "estados" / "PB2.json").read_text(encoding="utf-8"))
    p = Pend(c, PX, PY, LP, th=8.0, nome="B2-3")
    p.solta(8.0, W0_1M, tmax=200, t0=-st["p_tau"])
    c.ap(p.f3d)
    ig = Integ(6.0, W0_1M, tmax=120)
    tr = TempoSim(c, t0=-st["rel_tau"])
    al = ValueTracker(1.0)
    frel = lambda: [relogio_obj(ig.deg(tr()), al.get_value())]
    c.ap(frel)
    ms = objs_b23()
    for m in ms:
        ja_escrita(m)
    return p, frel, al, ms


class PB2(Base):
    ANTES = "A TRAÇÃO NO FIO"

    def corpo(self):
        p, s, l1, l2 = fim_pb1(self)
        self.add(p.vert, p.aro, s, l1, l2)
        # ── B2-1 · o seno e a reta ───────────────────────────────────────────────────────────────────────
        self.an("B2-1")
        fx, ax, reta, sen, lr, ls, l15 = grafico_b21()
        for m in (lr, ls):
            m._caneta, m._esc = True, False
        self.titulo("NÃO É MHS: O SENO E A RETA", rt=0.8,
                    extra=(*[FadeOut(m) for m in (s, l1, l2, p.vert)], p.al.animate.set_value(0.0), Create(ax)))
        self.remove(s, l1, l2, p.vert, p.aro)
        self.tira(p.f3d)
        self.gat("compara com a mola")
        self.play(Create(reta), run_time=0.8)
        self.play(caneta(lr), run_time=0.3)
        self.gat("aqui a aceleração angular é proporcional ao seno")
        self.play(Create(sen), run_time=1.2)
        self.play(caneta(ls), run_time=0.6)
        self.gb("e o seno não é uma reta")
        c1 = L([(SEN, WH), (TH, ANG), (r"\neq", WH), (TH, ANG), (r"\ \Rightarrow", WH), ("@NÃO É MHS", WH)], LIN[0])
        self.pena(c1)
        self.gat("olha o gráfico perto do zero")
        self.play(FadeIn(fx), run_time=0.8)
        l15._caneta, l15._esc = True, False
        self.play(caneta(l15), run_time=0.5)
        self.gb("o seno escrito como uma série")
        c2 = L([(SEN, WH), (TH, ANG), ("=", WH), (TH, ANG), ("-", WH), (TH + "^3", ANG), ("/6+", WH), (TH + "^5", ANG), (r"/120-\ldots", WH)], LIN[1])
        self.pena(c2)
        cur = cursor_b21(0.5)
        av = ValueTracker(0.5)
        def _cur(m):
            novo = cursor_b21(av.get_value())
            m.become(novo)
            m[1]._w0, m[1]._txt = novo[1]._w0, novo[1]._txt      # a medida de texto (QA v3) usa a referência do texto atual
        cur.add_updater(_cur)
        self.gat("quanto se erra trocando o seno pelo ângulo")
        self.add(cur)
        self.play(av.animate.set_value(15.0), run_time=2.4, rate_func=linear)
        self.gb("em cinco graus um décimo de por cento")
        c3 = L([("@5°: 0,13 %   10°: 0,51 %   15°: 1,15 %", WH)], LIN[2])
        self.pena(c3)
        self.gat("só que o erro cresce rápido")
        self.play(av.animate.set_value(45.0), run_time=2.5, rate_func=linear)      # final: cabe antes do gatilho da voz real (±0,2 s)
        self.gb("em trinta graus o erro já passa de quatro por cento")
        c4 = L([("@30°: 4,7 %   45°: 11 %", WH)], LIN[3])
        self.pena(c4)
        cur.clear_updaters()
        self.wait(1.0)
        self.marca("09_B2-1_seno_reta")
        # ── B2-2 · pequenos ângulos ──────────────────────────────────────────────────────────────────────
        self.an("B2-2")
        sai = [fx, ax, reta, sen, lr, ls, l15, c1, c2, c3, c4, cur]
        q = Pend(self, PX, PY, L22, th=10.0, alpha=0.0, nome="B2-2")
        self.ap(q.f3d)
        self.add(q.aro)
        arc = arco_th(PX, PY, q.deg, r=0.7)
        lth = rotulo_th(PX, PY, q.deg, r=0.7, size=26.4, pequeno=True)
        self.titulo("PEQUENOS ÂNGULOS: NASCE O MHS", rt=0.8,
                    extra=(*[FadeOut(m) for m in sai], q.al.animate.set_value(1.0), Create(q.vert)))
        self.remove(*sai)
        self.add(arc, lth)
        q.solta(10.0, W0_1M, tmax=120)
        self.gb("téta bem menor que um radiano")
        d1 = L([(TH, ANG), (r"\ll 1\ \Rightarrow\ ", WH), (SEN, WH), (TH, ANG), (r"\approx", WH), (TH, ANG)], LIN[0])
        self.pena(d1)
        A = L([("d^2", WH), (TH, ANG), ("/dt^2", WH), ("=-(", WH), ("g", ACC), ("/", WH), ("L", GEO), (")", WH), (SEN, WH), (TH, ANG)], LIN[1])
        self.gat("troca o seno na equação do pêndulo")
        self.pena(A, ritmo=0.8)                                                # final: a caneta termina antes do gatilho da voz real
        B = L([("d^2", WH), (TH, ANG), ("/dt^2", WH), ("=-(", WH), ("g", ACC), ("/", WH), ("L", GEO), (")", WH), (TH, ANG)], LIN[1])
        self.gb("a equação fica a derivada segunda de téta")
        self.gm("B2-2.1→2.2 sen θ → θ", A, B, [([i], [i]) for i in range(14)] + [([14, 15, 16], []), ([17], [14])], rt=1.4)
        self.degrau("B2-2.2", "d²θ/dt² = −(g/L) θ (glyph map: sen θ → θ)")
        self.gb("ômega ao quadrado é a gravidade sobre o comprimento do fio")
        d3 = L([(r"\omega^2", VEL), ("=", WH), ("g", ACC), ("/", WH), ("L", GEO), (r"\ \Rightarrow\ ", WH), (TH, ANG), ("=", WH), (TH + "_0", ANG),
                (r"\cos(", WH), (r"\omega", VEL), ("t+", WH), (r"\phi", ANG), (")", WH)], LIN[2])
        self.pena(d3)
        ex = eixos(TX, TY, 6.0, h=0.85, rot="t", roty=((TH, ANG),))
        cv = curva(TX, TY, 6.0, lambda t: 0.7 * math.cos(PI * t / 2), ANG)
        self.gat("um cosseno igualzinho ao bloco")
        self.play(Create(ex), run_time=0.8)
        self.play(Create(cv), run_time=1.6, rate_func=linear)
        Tq = q.integ.periodo()
        mk = Dot(radius=0.09, color=ANG).set_z_index(5)
        mk.add_updater(lambda m: m.move_to(P3(TX + 4.0 * ((q.tau() / Tq) % 1.0), TY + 0.7 * q.deg() / 10.0)))
        mk.update(0)
        self.play(FadeIn(mk), run_time=0.3)
        print(f"[marcador] B2-2 ponto âmbar na cossenoide: x = {TX} + 4·frac(τ/T), T = {Tq:.4f} s; y = {TY} + 0,7·θ/10°")
        self.gb("e o período é dois pi sobre ômega")
        d4 = L([("T", VEL), (r"=2\pi/", WH), (r"\omega", VEL), (r"=2\pi", WH), RZ([("L", GEO), ("/", WH), ("g", ACC)])], LIN[3])
        ch = chave_h(TX, TX + 4.0, TY + 0.95, VEL, pares=[("T", VEL)], size=26.4)
        for m in ch[-1:]:
            m._caneta, m._esc = True, False
        self.play(Create(VGroup(*ch[:-1])), run_time=0.6)
        self.play(caneta(ch[-1]), run_time=0.3)
        self.pena(d4)
        self.degrau("B2-2.4", "T = 2π/ω = 2π√(L/g)")
        cg, cfs, (xok, yok) = cartao_em(4.3, 3.3, [[("T", VEL), (r"=2\pi", WH), RZ([("L", GEO), ("/", WH), ("g", ACC)])]], escala=0.8)
        self.play(FadeIn(cg), run_time=0.5)
        ok = check(xok, yok[0])
        ok._caneta, ok._esc = True, False
        self.pena(ok)
        print(f"[ponte] ✓ B2-2.4 {self.t:.2f}")
        self.gb("metro sobre metro por segundo ao quadrado")
        d5 = L([(r"[\sqrt{L/g}]=\sqrt{\mathrm{m}/(\mathrm{m}/\mathrm{s}^2)}=\mathrm{s}", WH)], LIN[4])
        self.pena(d5)
        self.gb("a constante da mola do pêndulo é o peso sobre o comprimento do fio")
        d6 = L([(r"\text{``}", WH), ("k", KM), (r"\text{''}=", WH), ("m", MAS), ("g", ACC), ("/", WH), ("L", GEO)], LIN[5])
        self.pena(d6)
        self.gb("esse ômega é constante é o ritmo do vaivém")
        d7 = L([(r"\omega", VEL), ("@ CONSTANTE", WH), (r"\neq", WH), (r"d\theta/dt", VEL), ("@(MUDA O TEMPO TODO)", WH)], LIN[6])
        self.pena(d7)
        self.ate_max(q, self.alvo / FPS - 0.4)
        self.marca("10_B2-2_pequenos_angulos")
        # ── B2-3 · números ───────────────────────────────────────────────────────────────────────────────
        self.an("B2-3")
        mk.clear_updaters()
        sai = [d1, B, d3, d4, d5, d6, d7, ex, cv, ch, cg, ok, arc, lth, mk]
        self.play(*[FadeOut(m) for m in sai], run_time=0.6)
        self.remove(*sai)
        self.titulo("NÚMEROS")
        # o pêndulo do B2-2 dá lugar ao de 1,000 m (L = 3 u na tela, 8°)
        self.tira(q.f3d)
        self.remove(q.vert, q.aro)
        p = Pend(self, PX, PY, LP, th=8.0, alpha=1.0, nome="B2-3")
        self.ap(p.f3d)
        self.add(p.vert, p.aro)
        p.solta(8.0, W0_1M, tmax=80)
        lL, e1, e2, e3, e4, sl = objs_b23()
        self.pena(lL)
        self.gb("substitui na fórmula")
        self.pena(e1)
        self.degrau("B2-3.1", "T = 2π√(1,000 m / 9,80 m/s²)")
        self.gb("a raiz dá zero vírgula trinta e dois segundos")
        self.pena(e2)
        self.degrau("B2-3.2", "T = 2π · 0,3194 s = 2,007 s (0,3194 antes de 2,007)")
        rel_ig = Integ(6.0, W0_1M, tmax=60)
        rel_tau = TempoSim(self)
        ral = ValueTracker(0.0)
        frel = lambda: [relogio_obj(rel_ig.deg(rel_tau()), ral.get_value())]
        self.gat("por isso os relógios de pêndulo antigos")
        self.ap(frel)
        self.play(ral.animate.set_value(1.0), run_time=0.8)
        # 4L ⇒ 2T no gráfico θ(t): a curva estica 2× no tempo
        ex2 = eixos(TX, TY - 0.35, 6.0, h=0.6, rot="t", roty=((TH, ANG),))
        cA = curva(TX, TY - 0.35, 6.0, lambda t: 0.45 * math.cos(PI * t / 2), ANG)
        cB = curva(TX, TY - 0.35, 6.0, lambda t: 0.45 * math.cos(PI * t / 4), ANG)
        self.gb("quer dobrar o período")
        self.play(Create(ex2), Create(cA), run_time=1.0)
        self.pena(e3)
        self.play(Transform(cA, cB), run_time=1.6)
        self.wait(1.0)
        self.play(FadeOut(ex2), FadeOut(cA), run_time=0.5)
        self.remove(ex2, cA)
        self.gb("leva o mesmo pêndulo para a lua")
        self.play(FadeIn(sl), run_time=0.5)
        self.pena(e4)
        self.ate_max(p, self.alvo / FPS - 0.4)
        self.marca("11_B2-3_numeros")
        self.estado_fim = lambda t: {"p_tau": p.tau.em(t), "rel_tau": rel_tau.em(t)}
