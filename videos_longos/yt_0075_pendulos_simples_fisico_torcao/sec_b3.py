"""yt_0075 · PB3 = B3-1 amplitude grande · B3-2 a conta exata do período · B3-3 a série, a tabela e o relógio (alvos 12–14)."""
from scipy.special import ellipk

from k75 import *  # noqa: F401,F403
from k75 import _base_y  # noqa: F401
from sec_b2 import fim_pb2

AX, AY, AK = -4.0, -1.0, 2.0          # gráfico do B3-1 (alvo 12)
CX0, CY0 = -7.0, -3.0                 # T/T₀ × θ₀ do B3-3 (alvo 14): θ₀ de 0° a 90° em 6 u; T/T₀ de 1,00 a 1,20 (1 u = 0,05)
L32 = 2.4                             # fio do B3-2
RB = [R_TH, R_G, R_L, R_M]            # regras de cor das contas do B3-2
PI_ = r"\pi"


def Xc(d):
    return CX0 + 6.0 * d / 90


def Yc(r):
    return CY0 + (r - 1) / 0.05


def razao_exata(d):
    return 2 * ellipk(math.sin(math.radians(d) / 2) ** 2) / math.pi


def razao_edo(d):
    """T/T₀ pela equação completa integrada (RK4, h = 1/480 s; w0 = 1 ⇒ T₀ = 2π)."""
    return Integ(float(d), 1.0, tmax=40.0).periodo() / (2 * math.pi)


def grafico_b33():
    ax = eixo2(CX0, CY0, 0, 6.2, 0, 4.3, rx=[(TH + "_0", ANG)], ry=[("T/T_0", VEL)], rxd=0.55)
    th0 = np.linspace(0, PI / 2, 300)
    ex = 2 * ellipk(np.sin(th0 / 2) ** 2) / PI
    cur = VMobject().set_points_as_corners([P3(Xc(math.degrees(t)), Yc(r)) for t, r in zip(th0, ex)]).set_stroke(VEL, 4.0)
    ser = DashedVMobject(VMobject().set_points_as_corners([P3(Xc(math.degrees(t)), Yc(1 + t * t / 16)) for t in th0]), num_dashes=60)
    ser.set_stroke(VEL, 1.6, 0.6)
    ticks = VGroup(*[ta(f"{r:.2f}".replace(".", ","), 17, DIM, bold=False, minimo=17).move_to(P3(0, Yc(r) - 0.08)).align_to(P3(CX0 - 0.15, 0), RIGHT)
                     for r in (1.05, 1.10, 1.15, 1.20)],
                   *[ta(f"{d}°", 17, DIM, bold=False, minimo=17).move_to(P3(Xc(d), CY0 - 0.33)) for d in (30, 45, 60, 90)])
    lx, ly = CX0 + 0.4, CY0 + 3.75
    t1 = ta("INTEGRAL EXATA", 19, GEO, bold=False)
    t1.move_to(P3(0, ly - 0.08)).align_to(P3(lx + 0.8, 0), LEFT)
    t2 = ta("EQUAÇÃO COMPLETA NO COMPUTADOR", 19, GEO, bold=False)
    t2.move_to(P3(0, ly - 0.58)).align_to(P3(lx + 0.8, 0), LEFT)
    t3 = poe_em(Fm([(r"1+\theta_0^2/16", GEO)], size=22.8, caneta=False), lx + 0.8, ly - 1.12)
    nota = VGroup(seg((lx, ly), (lx + 0.6, ly), VEL, 4.0), t1, Dot(P3(lx + 0.3, ly - 0.5), radius=0.07, color=WH), t2,
                  DashedLine(P3(lx, ly - 1.0), P3(lx + 0.6, ly - 1.0), dash_length=0.08).set_stroke(VEL, 1.8, 0.8), t3)
    nota._tex = "legenda B3-3"
    return ax, cur, ser, ticks, nota


def pontos_b33():
    pts = VGroup()
    med = []
    for d in range(15, 91, 15):
        r_e, r_x = razao_edo(d), razao_exata(d)
        pts.add(Dot(P3(Xc(d), Yc(r_e)), radius=0.07, color=WH).set_z_index(3))
        med.append((d, r_e, r_x, abs(Yc(r_e) - Yc(r_x)) * 120))
    return pts, med


def marcas_b33(ds=(10, 23, 70)):
    g = VGroup()
    for d in ds:
        r = razao_exata(d)
        g.add(DashedLine(P3(Xc(d), CY0), P3(Xc(d), Yc(r)), dash_length=0.04, dashed_ratio=0.5).set_stroke(ANG, 1.6, 0.8),
              ta(f"{d}°", 17, ANG, minimo=17).move_to(P3(Xc(d), CY0 - 0.33)))
    return g


def linhas_b33():
    c1 = L([("T", VEL), (r"=2\pi", WH), RZ([("L", GEO), ("/", WH), ("g", ACC)]), (r"\,[1+", WH), (TH + "_0^2", ANG), ("/16+11", WH),
            (TH + "_0^4", ANG), (r"/3072+\ldots]", WH)], LIN[0])
    c2 = L([("@10°:", ANG), ("T/T_0", VEL), (r"=1{,}0019", WH)], LIN[1])
    c3 = L([("@23°: +1 %", ANG)], LIN[2])
    c4 = L([("@70°:", ANG), ("T/T_0", VEL), (r"=1{,}10", WH)], LIN[3])
    c4b = L([(r"\Rightarrow", WH), ("@OPOSIÇÃO EM 5 OSCILAÇÕES DO DE 70°", WH)], -0.35)
    return c1, c2, c3, c4, c4b


class Duo:
    """os dois pêndulos do H1 pequenos no topo (10° e 70°, T₀ = 2,0 s), equação completa."""

    def __init__(self, c, t0=None, tau0=(0.0, 0.0)):
        self.a = Pend(c, -2.0, 3.0, 0.9, th=10.0, r=0.09, sup=True, vert=False, aro=True, nome="B3-3 10°")
        self.b = Pend(c, -0.5, 3.0, 0.9, th=-70.0, r=0.09, sup=True, vert=False, aro=True, nome="B3-3 70°")
        self.c = c

    def solta(self, t0a=None, t0b=None):
        self.a.solta(10.0, math.pi, tmax=120, t0=t0a)
        self.b.solta(-70.0, math.pi, tmax=120, t0=t0b)


def fim_pb3(c):
    st = json.loads((AQUI / "estados" / "PB3.json").read_text(encoding="utf-8"))
    ax, cur, ser, ticks, nota = grafico_b33()
    ja_escrita(nota)
    pts, _ = pontos_b33()
    mk = marcas_b33()
    ls = linhas_b33()
    for m in ls:
        ja_escrita(m)
    du = Duo(c)
    du.solta(t0a=-st["tau_a"], t0b=-st["tau_b"])
    c.ap(du.a.f3d)
    c.ap(du.b.f3d)
    return (ax, cur, ser, ticks, nota, pts, mk, *ls), du


class PB3(Base):
    ANTES = "NÚMEROS"

    def corpo(self):
        p, frel, ral, ms = fim_pb2(self)
        self.add(p.vert, p.aro, *ms)
        # ── B3-1 · amplitude grande ──────────────────────────────────────────────────────────────────────
        self.an("B3-1")
        ax = eixo2(AX, AY, -1.0, 3.2, -1.0, 3.0, rx=[(TH, ANG)], ry=[("F_{tan}", FC)])
        sel = selo(-4.0, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ)
        self.titulo("AMPLITUDE GRANDE", rt=0.8, extra=(*[FadeOut(m) for m in (*ms, p.vert)], p.al.animate.set_value(0.0), ral.animate.set_value(0.0),
                                                        Create(ax), FadeIn(sel)))
        self.remove(*ms, p.vert, p.aro)
        self.tira(p.f3d, frel)
        print(f"[ponte] selo B3-1 {self.t:.2f}")
        reta = VMobject().set_points_as_corners([P3(AX + AK * t, AY + AK * t) for t in (-0.4, 1.4)]).set_stroke(WH, 3.0)
        sen = VMobject().set_points_as_corners([P3(AX + AK * t, AY + AK * math.sin(t)) for t in np.linspace(-0.4, PI / 2, 200)]).set_stroke(ANG, 4.0)
        self.gat("olha o gráfico de novo")
        self.play(Create(reta), Create(sen), run_time=1.2)
        self.gb("para qualquer ângulo positivo o seno fica abaixo da reta")
        b1 = L([(TH, ANG), ("@ > 0:", WH), (SEN, WH), (TH, ANG), ("<", WH), (TH, ANG)], LIN[0])
        self.pena(b1)
        a = math.radians(70)
        xa = AX + AK * a
        sm = seta((xa, AY), (xa, AY + AK * a), WH, w=2.6, ponta=0.17, larg=0.14)          # força do MHS (reta)
        sr = seta((xa, AY), (xa, AY + AK * math.sin(a)), ANG, w=4.6, ponta=0.2, larg=0.17)   # força real: o branco que sobra é o que falta
        lm = ta("MHS", 19, WH).move_to(P3(0, AY + AK * a + 0.12)).align_to(P3(xa - 0.3, 0), RIGHT)
        lr = ta("REAL", 19, ANG).move_to(P3(0, AY + AK * math.sin(a) - 0.05)).align_to(P3(xa + 0.3, 0), LEFT)
        l70 = ta("70°", 19, ANG).move_to(P3(xa, AY - 0.38))
        for m in (lm, lr, l70):
            m._caneta, m._esc = True, False
        self.gat("traduzindo para força")
        self.pena(l70)
        self.play(Create(sm), run_time=0.5)
        self.play(Create(sr), run_time=0.5)
        self.pena(lm, lr, ritmo=0.7)
        self.gb("a força que puxa a bolinha de volta é menor")
        b2 = L([("@FORÇA REAL < FORÇA DO MHS", WH)], LIN[1])
        self.pena(b2)
        self.gb("então a volta demora mais")
        b3 = L([(r"\Rightarrow", WH), ("@VOLTA MAIS DEVAGAR:", WH), ("T", VEL), ("@CRESCE COM", WH), (TH + "_0", ANG)], LIN[2])
        self.pena(b3)
        cg, cfs, (xok, yok) = cartao_em(4.0, -0.5, [[("@NÃO DEPENDE DA AMPLITUDE", WH)], [("@SÓ PARA ÂNGULO PEQUENO", TURQ)]], escala=0.9)
        self.gat("então a frase do ensino médio precisa de um complemento")
        self.play(FadeIn(VGroup(cg[0], cg[1], cfs[0])), run_time=0.6)
        self.gb("não depende da amplitude desde que o ângulo seja pequeno")
        cfs[1]._caneta, cfs[1]._esc = True, False
        self.pena(cfs[1])
        self.add(cg)
        print(f"[ponte] SÓ PARA ÂNGULO PEQUENO (sem ✓) B3-1.4 {self.t:.2f}")
        self.wait(1.0)
        self.marca("12_B3-1_amplitude_grande")
        # ── B3-2 · a conta exata do período ──────────────────────────────────────────────────────────────
        self.an("B3-2")
        sai = [ax, reta, sen, b1, b2, b3, sm, sr, lm, lr, l70, cg]
        q = Pend(self, PX, PY, L32, th=30.0, r=0.18, alpha=0.0, nome="B3-2")
        self.ap(q.f3d)
        self.add(q.aro)
        gx, gy = bola_xy(PX, PY, L32, -30.0)
        fan = VGroup(DashedLine(P3(PX, PY), P3(gx, gy), dash_length=0.09, dashed_ratio=0.5).set_stroke(GEO, 1.8, 0.6),
                     DashedVMobject(Circle(radius=0.18).move_to(P3(gx, gy)), num_dashes=14).set_stroke(MAS, 1.8, 0.75))
        arcT = Arc(radius=2.7, start_angle=math.radians(-120), angle=math.radians(60), arc_center=P3(PX, PY)).set_stroke(VEL, 2.4)
        lT2 = poe_em(Fm([("T/2", VEL)], size=24), PX, PY - 3.05 - 0.1, ha="center")
        self.titulo("A CONTA EXATA DO PERÍODO", rt=0.8, extra=(*[FadeOut(m) for m in sai], q.al.animate.set_value(1.0), Create(q.vert), Create(fan)))
        self.remove(*sai)
        self.play(sel.animate.move_to(P3(-7.68 + sel.width / 2, 3.05)), run_time=0.5)   # selo no topo, borda esquerda na margem do cabeçalho, longe do suporte
        self.play(Create(arcT), run_time=0.6)
        self.pena(lT2)
        q.solta(30.0, W0_1M, tmax=150)
        self.gb("a energia da bolinha é a cinética")
        k1 = LX(r"\textstyle E=\frac{1}{2}\,m\,L^2\,(d\theta/dt)^2+m\,g\,L\,(1-\cos\theta)", LIN[0], RB, seqs=[S_DTH])
        k1b = LX(r"=m\,g\,L\,(1-\cos\theta_0)", LIN[1], RB)
        self.pena(k1)
        self.pena(k1b)
        self.degrau("B3-2.1", "E = ½ m L² (dθ/dt)² + m g L (1 − cos θ) = m g L (1 − cos θ₀) (duas sublinhas, mesmo gatilho)")
        self.gb("isola a velocidade angular")
        k2 = LX(r"d\theta/dt=\sqrt{(2g/L)(\cos\theta-\cos\theta_0)}", LIN[2], RB, seqs=[S_DTH])
        self.pena(k2)
        self.degrau("B3-2.2", "dθ/dt = √((2g/L)(cos θ − cos θ₀))")
        self.gb("o tempo de ir de uma ponta à outra meio período")
        k3 = LX(r"\textstyle T/2=\int dt=\sqrt{L/2g}\int_{-\theta_0}^{\theta_0}\frac{d\theta}{\sqrt{\cos\theta-\cos\theta_0}}", LIN[3], RB, seqs=[S_T2])
        self.pena(k3)
        self.degrau("B3-2.3", "T/2 = ∫dt = √(L/2g) ∫ dθ/√(cos θ − cos θ₀)")
        self.gb("usando a série do cosseno")
        k4 = LXT("PEQUENO:", r"\textstyle \cos\theta-\cos\theta_0\approx\frac{1}{2}(\theta_0^2-\theta^2)", LIN[4], RB, pre=[(TH, WH)])
        self.pena(k4)
        self.degrau("B3-2.4", "θ pequeno: cos θ − cos θ₀ ≈ ½(θ₀² − θ²) (linha própria)")
        A = LX(r"\textstyle T/2=\sqrt{L/2g}\cdot\sqrt{2}\int_{-\theta_0}^{\theta_0}\frac{d\theta}{\sqrt{\theta_0^2-\theta^2}}", LIN[5], RB, seqs=[S_T2])
        B = LX(r"\textstyle T/2=\sqrt{L/g}\int_{-\theta_0}^{\theta_0}\frac{d\theta}{\sqrt{\theta_0^2-\theta^2}}", LIN[5], RB, seqs=[S_T2])
        C = LX(r"\textstyle T/2=\sqrt{L/g}\,\left[\mathrm{arcsen}(\theta/\theta_0)\right]_{-\theta_0}^{\theta_0}", LIN[5], RB, seqs=[S_T2])
        self.wait(0.3)                                      # a linha do √2 começa logo depois da anterior (gatilho ±0,2 s)
        self.pena(A)
        self.degrau("B3-2.5a", "T/2 = √(L/2g)·√2 ∫ dθ/√(θ₀² − θ²)")
        self.gb("a raiz de dois cancela com a de baixo")
        self.gm("B3-2.5 √2 cancela: √(L/2g)·√2 → √(L/g)", A, B, auto_pares(A, B), rt=1.6, novos_caneta=True)
        self.degrau("B3-2.5b", "glyph map √(L/2g)·√2 → √(L/g)")
        self.gat("dá o arco-seno")
        self.gm("B3-2.5 integral → arco-seno", B, C, auto_pares(B, C), rt=1.4)
        self.degrau("B3-2.5c", "T/2 = √(L/g)[arcsen(θ/θ₀)] de −θ₀ a θ₀")
        self.gb("substitui os limites")
        k6 = LX(r"=\sqrt{L/g}\,(\pi/2-(-\pi/2))=\pi\sqrt{L/g}", LIN[6], [R_G, R_L])
        k6b = LX(r"\Rightarrow T=2\pi\sqrt{L/g}", LIN[7], [R_G, R_L, R_T])
        self.pena(k6)
        self.pena(k6b)
        self.degrau("B3-2.6", "= √(L/g)(π/2 − (−π/2)) = π√(L/g) ⇒ T = 2π√(L/g) (π/2 − (−π/2) antes de π)")
        self.gb("aí essa integral não tem primitiva")
        # a coluna chegou às 8 linhas: as duas de cima (energia) sobem e somem; tudo sobe 2 linhas (passo 0,75 u mantido, v3 §3)
        sobe = [k2, k3, k4, C, k6, k6b]
        self.play(FadeOut(k1, shift=UP * 0.4), FadeOut(k1b, shift=UP * 0.4), *[m.animate.shift(UP * 1.5) for m in sobe], run_time=0.7)
        self.remove(k1, k1b)
        mo = moldura(k3.get_left()[0] - 0.12, k3.get_bottom()[1] - 0.12, k3.get_right()[0] + 0.12, k3.get_top()[1] + 0.12, cor=TURQ)
        self.play(Create(mo), run_time=0.6)
        k7 = L([(TH, TURQ), ("@GRANDE: INTEGRAL ELÍPTICA", TURQ)], LIN[6])
        k7b = L([("@(SEM PRIMITIVA ELEMENTAR)", TURQ)], LIN[7])
        self.pena(k7, k7b)
        self.degrau("B3-2.7", "selo: integral elíptica sobre a B3-2.3")
        self.ate_max(q, self.alvo / FPS - 0.4)
        self.marca("13_B3-2_conta_exata")
        # ── B3-3 · a série, a tabela e o relógio ─────────────────────────────────────────────────────────
        self.an("B3-3")
        sai = [k2, k3, k4, C, k6, k6b, k7, k7b, mo, arcT, lT2, q.vert, sel]
        ax, cur, ser, ticks, nota = grafico_b33()
        self.titulo("A SÉRIE, A TABELA E O RELÓGIO", rt=0.8, extra=(*[FadeOut(m) for m in sai], FadeOut(fan), q.al.animate.set_value(0.0), Create(ax)))
        self.remove(*sai, q.aro, fan)
        self.tira(q.f3d)
        pts, med = pontos_b33()
        with open(QA_DIR / f"curva_b33_{RODADA}.txt", "w", encoding="utf-8") as fo:
            fo.write("B3-3 · T/T₀ × θ₀: curva = 2K(sen²(θ₀/2))/π (scipy.special.ellipk, m = sen²(θ₀/2)); pontos = EDO completa (RK4, h = 1/480 s)\n")
            fo.write("escala: θ₀ 0–90° em 6 u; T/T₀ 1,00–1,20 com 1 u = 0,05 (a 1080p, 1 px = 0,000417 em T/T₀)\n")
            for d, r_e, r_x, e in med:
                fo.write(f"  {d:2d}°: EDO {r_e:.6f}  exata {r_x:.6f}  desvio na tela {e:.4f} px (1080p) {'OK' if e <= 1 else 'FALHA'}\n")
            s70 = 1 + math.radians(70) ** 2 / 16
            fo.write(f"  tracejada (série 1 + θ₀²/16, identificada na nota do gráfico): em 70° {s70:.4f} vs exata {razao_exata(70):.4f} "
                     f"→ {abs(Yc(s70) - Yc(razao_exata(70))) * 120:.1f} px abaixo (por isso é só a tracejada)\n")
        self.gb("o período do ensino médio vezes um mais a amplitude ao quadrado sobre dezesseis")
        c1, c2, c3, c4, c4b = linhas_b33()
        self.play(Create(cur), run_time=1.4)
        self.play(FadeIn(ticks), run_time=0.4)
        self.pena(c1)
        self.gat("esses pontinhos brancos são a equação completa")
        self.play(LaggedStart(*[FadeIn(d_) for d_ in pts], lag_ratio=0.15), run_time=1.4)
        self.play(Create(ser), run_time=0.8)
        nota._caneta, nota._esc = True, False
        self.play(caneta(nota, ritmo=0.45), run_time=caneta(nota.copy(), ritmo=0.45).tot)
        mk = marcas_b33()
        self.gb("em dez graus a correção é de dois décimos de por cento")
        self.play(Create(mk[0]), FadeIn(mk[1]), run_time=0.6)
        self.pena(c2)
        self.gb("em uns vinte e três graus ela chega a um por cento")
        self.play(Create(mk[2]), FadeIn(mk[3]), run_time=0.6)
        self.pena(c3)
        self.gb("e em setenta graus o período fica dez por cento maior")
        self.play(Create(mk[4]), FadeIn(mk[5]), run_time=0.6)
        self.pena(c4, c4b)
        du = Duo(self)
        du.a.al.set_value(0.0)
        du.b.al.set_value(0.0)
        self.ap(du.a.f3d)
        self.ap(du.b.f3d)
        self.add(du.a.aro, du.b.aro)
        self.gat("a cada oscilação do pêndulo mais aberto")
        self.play(du.a.al.animate.set_value(1.0), du.b.al.animate.set_value(1.0), run_time=0.6)
        du.solta()
        self.wait(1.0)
        self.marca("14_B3-3_serie_tabela")
        self.estado_fim = lambda t: {"tau_a": du.a.tau.em(t), "tau_b": du.b.tau.em(t)}
