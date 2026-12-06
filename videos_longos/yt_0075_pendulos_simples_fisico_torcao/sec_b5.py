"""yt_0075 · PB5 = B5-1 o pêndulo de torção (Three.js) · B5-2 números e aplicações · B5-3 a água no tubo em U (alvos 19–21)."""
from k75 import *  # noqa: F401,F403
from k75 import _base_y  # noqa: F401
from k75_3d import TILT, o_torcao, torcao_pts
from sec_b4 import fim_pb4

TX1, TY1, TR1 = -3.6, -0.6, 1.5                                  # disco do B5-1 (alvo 19)
TLF1 = (2.55 - TY1) / math.cos(math.radians(TILT))          # v3: suporte abaixo da faixa do selo (y = 3,05)
TX2, TY2, TR2 = -5.0, 1.4, 1.0                                   # disco do B5-2 (alvo 20)
TLF2 = (2.9 - TY2) / math.cos(math.radians(TILT))
TH0T = 40.0                                                      # amplitude da torção (MHS exato, sem seno)
UXL, UXR, UY0, UW = -5.6, -2.4, 0.0, 0.7                          # tubo em U (alvo 21): colunas, nível de equilíbrio, largura
Z0 = 0.55


class Torcao:
    """θ_disco(t) = θ₀ cos(2π(t − t0)/T): MHS exato. t0 meio quadro antes do início → os zeros caem em quadros inteiros."""

    def __init__(self, c, x, y, R, Lf, T=2.0, alpha=0.0):
        self.c, self.x, self.y, self.R, self.Lf, self.T = c, x, y, R, Lf, T
        self.al = ValueTracker(alpha)
        self.t0 = None
        self.engr = False
        self.th_fixo = TH0T
        self.f3d = self.objs

    def deg(self):
        if self.t0 is None:
            return self.th_fixo
        return TH0T * math.cos(2 * math.pi * (self.c.clk.get_value() - self.t0) / self.T)

    def objs(self):
        a = self.al.get_value()
        if a <= 0.001:
            return []
        return [o_torcao(self.x, self.y, self.R, self.Lf, self.deg(), nome="disco", engrenagem=self.engr, alpha=a)]

    def gira(self):
        self.t0 = self.c.tc() - 1 / 30             # 1/30 s (= meio quadro a 15 fps, um quadro a 30 fps): zeros em t0 + 0,5 + n caem em quadros inteiros nas duas taxas
        return self

    def para_no_zero(self, t_min):
        """primeiro instante ≥ t_min em que θ = 0 exatamente E que cai num quadro inteiro."""
        n = math.ceil(((t_min - self.t0) - self.T / 4) / (self.T / 2) - 1e-9)
        for k in range(n, n + 12):
            t = self.t0 + self.T / 4 + k * self.T / 2
            if abs(t * FPS - round(t * FPS)) < 1e-6:
                return t
        raise RuntimeError("sem zero em quadro inteiro")

    def pts(self):
        return torcao_pts(self.x, self.y, self.R, self.Lf, self.deg())


def seta_tau(tc, R):
    """seta curva τ (azul) sobre o disco, contrária ao giro: troca de sentido com o sinal de θ."""
    def mk():
        th = tc.deg()
        cx, cy = tc.pts()["centro"]
        # meia elipse da frente, um pouco fora da borda do disco (semieixos R + 0,22 e 0,3R + 0,2): nunca cruza o fio, que fica acima do centro
        ax_, ay_ = R + 0.22, 0.3 * R + 0.2
        angs = np.linspace(math.radians(205), math.radians(335), 40)
        if th < 0:
            angs = angs[::-1]
        op = 1.0 if abs(th) > 1.0 else 0.0
        arc = VMobject().set_points_smoothly([P3(cx + ax_ * math.cos(a_), cy - 0.08 + ay_ * math.sin(a_)) for a_ in angs]).set_stroke(FC, 3.2, op)
        tip = arc.get_end()
        d = arc.point_from_proportion(0.999) - arc.point_from_proportion(0.94)
        d = d / (np.linalg.norm(d) + 1e-9)
        n = np.array([-d[1], d[0], 0])
        cab = Polygon(tip + d * 0.02, tip - d * 0.2 + n * 0.09, tip - d * 0.2 - n * 0.09).set_stroke(FC, 0.5, op).set_fill(FC, op)
        return VGroup(arc, cab)
    return always_redraw(mk)


def inserto(tc, ix=-5.0, iy=-2.4, r=0.8):          # final §3.1-2: 0,4 u abaixo, longe do arco τ
    """vista de cima (Manim): disco em círculo, traço branco no ângulo θ e arco θ âmbar, sincronizado com o 3D."""
    base = VGroup(Circle(radius=r).set_stroke(STEEL, 3.0).move_to(P3(ix, iy)),
                  DashedLine(P3(ix, iy), P3(ix + r, iy), dash_length=0.07).set_stroke(WH, 2.0, 0.75))

    def mk():
        a = math.radians(tc.deg())
        g = VGroup(seg((ix, iy), (ix + r * math.cos(a), iy + r * math.sin(a)), WH, 4.0))      # ponteiro legível (v3 §7)
        if abs(a) > 1e-3:
            g.add(Arc(radius=0.5, start_angle=0, angle=a, arc_center=P3(ix, iy)).set_stroke(ANG, 3.4))
        return g
    vivo = always_redraw(mk)
    lth = Fm([(TH, ANG)], size=26.4, caneta=False).move_to(P3(ix + 0.98, iy + 0.25))
    lab = ta("VISTA DE CIMA", 19, DIM, bold=False).move_to(P3(ix, iy - 1.05))
    return VGroup(base, vivo, lth, lab)


def tubo_objs(z, a=1.0):
    return [o_alfa({"t": "tuboU", "x0": UXL, "x1": UXR, "yb": -1.15, "top": 1.7, "yl": r4(UY0 + z), "yr": r4(UY0 - z), "raio": UW / 2}, a)]


def tubo_overlay(fz):
    """hachura azul da sobra (2z), setas z laranja, chave 2z azul e os níveis de equilíbrio; tudo acompanha fz()."""
    eq = VGroup(*[DashedLine(P3(x - 0.6, UY0), P3(x + 0.6, UY0), dash_length=0.08).set_stroke(WH, 1.6, 0.7) for x in (UXL, UXR)])

    def hach():
        z = fz()
        x = UXL if z >= 0 else UXR
        y0, y1 = UY0 - abs(z), UY0 + abs(z)
        g = VGroup()
        if abs(z) < 0.02:
            return g
        x0, x1 = x - UW / 2, x + UW / 2
        k = -0.7
        while k < (y1 - y0) + 0.7:
            pa = np.array([x0, y0 + k])
            pb = pa + np.array([UW, UW])
            # recorte no retângulo
            ts = [0.0, 1.0]
            if pa[1] < y0:
                ts[0] = max(ts[0], (y0 - pa[1]) / UW)
            if pb[1] > y1:
                ts[1] = min(ts[1], (y1 - pa[1]) / UW)
            if ts[1] > ts[0]:
                q0, q1 = pa + ts[0] * (pb - pa), pa + ts[1] * (pb - pa)
                g.add(seg(tuple(q0), tuple(q1), FC, 1.8, 0.85))
            k += 0.14
        return g

    def setas():
        z = fz()
        g = VGroup()
        if abs(z) > 0.03:
            g.add(seta((UXL + 0.6, UY0), (UXL + 0.6, UY0 + z), X, w=4.4, ponta=0.22, larg=0.18),     # setas z de ~18 px (v3 §8)
                  seta((UXR - 0.6, UY0), (UXR - 0.6, UY0 - z), X, w=4.4, ponta=0.22, larg=0.18))
        return g

    def chave():
        z = fz()
        if abs(z) < 0.05:
            return VGroup()
        return chave_v(UXL - 0.55, UY0 - abs(z), UY0 + abs(z), FC, lado=-1)
    hz = always_redraw(hach)
    sz = always_redraw(setas)
    cz = always_redraw(chave)
    lz1 = Fm([("z", X)], size=28.8, caneta=False)
    lz1.add_updater(lambda m: m.move_to(P3(UXL + 0.85 + m.width / 2, UY0 + fz() / 2)).set_opacity(1 if abs(fz()) > 0.08 else 0))   # ao lado da seta
    lz2 = Fm([("z", X)], size=28.8, caneta=False)
    lz2.add_updater(lambda m: m.move_to(P3(UXR - 0.85 - m.width / 2, UY0 - fz() / 2)).set_opacity(1 if abs(fz()) > 0.08 else 0))
    l2z = Fm([("2z", FC)], size=26.4, caneta=False)
    l2z.add_updater(lambda m: m.move_to(P3(UXL - 1.0, UY0)))
    for m in (lz1, lz2, l2z):
        m.update(0)
    nota = ta("l: COMPRIMENTO TOTAL DA COLUNA · S: SEÇÃO", 11, GEO, bold=False).move_to(P3(-4.0, -3.4))
    return eq, hz, sz, cz, lz1, lz2, l2z, nota


class Agua:
    """z(t) = z0 cos(ω (t − t0)), ω² = 2g/l: MHS exato (l = 0,50 m ⇒ T = 1,00 s)."""

    def __init__(self, c, t0=None):
        self.c = c
        self.w = math.sqrt(2 * 9.8 / 0.5)
        self.t0 = t0

    def z(self):
        if self.t0 is None:
            return 0.0
        return Z0 * math.cos(self.w * (self.c.clk.get_value() - self.t0))


def linhas_b53():
    u1 = L([("@PESO QUE SOBRA:", WH), (r"\rho", MAS), ("S", GEO), ("(2z)", X), ("g", ACC)], LIN[0])
    u2 = L([(r"\rho", MAS), ("S", GEO), ("l", GEO), (r"\tfrac{d^2z}{dt^2}", ACC), ("=-2", WH), (r"\rho", MAS), ("S", GEO), ("g", ACC), ("z", X)], LIN[1])
    u3 = L([(r"\omega^2", VEL), ("=2", WH), ("g", ACC), ("/", WH), ("l", GEO)], LIN[2])
    u4 = L([("l", GEO), (r"=0{,}50\,\mathrm{m}:\ ", WH), ("T", VEL), (r"=2\pi\sqrt{0{,}25\,\mathrm{m}/9{,}8\,\mathrm{m/s^2}}=1{,}00\,\mathrm{s}", WH)], LIN[3])
    return u1, u2, u3, u4


def fim_pb5(c):
    st = json.loads((AQUI / "estados" / "PB5.json").read_text(encoding="utf-8"))
    ag = Agua(c, t0=-st["t_agua"])
    al = ValueTracker(1.0)
    f = lambda: tubo_objs(ag.z(), al.get_value())
    c.ap(f)
    ov = tubo_overlay(ag.z)
    ls = linhas_b53()
    for m in ls:
        ja_escrita(m)
    return ag, f, al, ov, ls


class PB5(Base):
    ANTES = "A PERNA É UM PÊNDULO"

    def corpo(self):
        frex, alr, objs = fim_pb4(self)
        self.add(*objs)
        # ── B5-1 · o pêndulo de torção ───────────────────────────────────────────────────────────────────
        self.an("B5-1")
        tc = Torcao(self, TX1, TY1, TR1, TLF1)
        self.ap(tc.f3d)
        self.titulo("O PÊNDULO DE TORÇÃO", rt=1.0, extra=(*[FadeOut(m) for m in objs], alr.animate.set_value(0.0),
                                                         tc.al.animate.set_value(1.0), self.semret_op.animate.set_value(1.0)))
        self.remove(*objs)
        self.tira(frex)
        print(f"[3d] retícula em fade (sobe o fundo sem retícula) {self.t:.2f}")
        ins = inserto(tc)
        self.gat("solta e ele gira")
        self.play(FadeIn(ins), run_time=0.6)
        tc.gira()
        print(f"[torcao] gira em t = {self.tc():.3f} s do lote (t0 = {tc.t0:.4f}): θ = 40° cos(2π(t − t0)/2,0)")
        st = seta_tau(tc, TR1)
        lta = Fm([(r"\tau", FC)], size=28.8, caneta=False)
        lta.add_updater(lambda m: m.move_to(P3(tc.pts()["centro"][0] + (-1.0 if tc.deg() >= 0 else 1.0) * (TR1 + 0.65),
                                               tc.pts()["centro"][1] - 0.25)).set_opacity(1 if abs(tc.deg()) > 1 else 0))
        sel = selo(3.0, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ)       # final §3.1-1: sobre a coluna direita, longe do suporte
        self.gat("quem puxa de volta é o próprio fio torcido")
        self.add(st, lta)
        self.play(FadeIn(sel), run_time=0.5)
        print(f"[ponte] selo B5-1 {self.t:.2f}")
        fm = tc.pts()["fio_meio"]
        lk = poe_em(Fm([(r"\kappa", KM)], size=26.4), fm[0] + 0.3, 1.6 - 0.1)
        self.pena(lk)
        self.gb("para torção pequena o torque é proporcional ao ângulo")
        t1 = L([(r"\tau", FC), ("=-", WH), (r"\kappa", KM), (TH, ANG)], LIN[0])
        self.escreve(t1, voos=[(lk, [2])], nota="κ do fio")
        self.gb("essa constante de torção depende do fio")
        t2 = L([(r"\kappa", KM), ("@: DEPENDE DO COMPRIMENTO, DA ESPESSURA", WH)], 1.75)
        t2b = L([("@E DO MATERIAL DO FIO", WH)], 1.35)
        self.pena(t2)
        self.pena(t2b)
        self.gb("momento de inércia vezes aceleração angular igual ao torque")
        t3 = L([("I", MAS), ("d^2", WH), (TH, ANG), ("/dt^2=-", WH), (r"\kappa", KM), (TH, ANG)], 0.6)
        self.pena(t3)
        self.gb("ômega é raiz da constante de torção sobre o momento de inércia")
        t4 = L([(r"\omega", VEL), ("=", WH), RZ([(r"\kappa", KM), ("/", WH), ("I", MAS)]), (r";\quad", WH), ("T", VEL), (r"=2\pi", WH),
                RZ([("I", MAS), ("/", WH), (r"\kappa", KM)])], -0.15)
        self.pena(t4)
        self.gb("não tem seno nenhum nessa conta")
        t5 = L([("@SEM", WH), (SEN, WH), (TH, ANG), ("@: MHS DENTRO DO REGIME ELÁSTICO", WH)], -0.9)
        self.pena(t5)
        self.gb("confere a unidade")
        t6 = L([(r"[\sqrt{I/\kappa}]=\sqrt{\mathrm{kg\,m^2}/(\mathrm{N\,m})}=\mathrm{s}", WH)], -1.65)
        self.pena(t6)
        self.corre_ate(lambda: abs(tc.deg() - 35.0) < 3.0 and math.sin(2 * math.pi * (self.tc() - tc.t0) / 2.0) > 0, tmax=3)
        self.marca("19_B5-1_torcao")
        # ── B5-2 · números e aplicações ──────────────────────────────────────────────────────────────────
        self.an("B5-2")
        sai = [t1, t2, t2b, t3, t4, t5, t6, sel, lk, ins]
        self.play(*[FadeOut(m) for m in sai], run_time=0.6)
        self.remove(*sai)
        self.titulo("NÚMEROS E APLICAÇÕES DA TORÇÃO")
        # disco segue em MHS; para no zero exato, muda de lugar/tamanho e volta a girar (sem salto de fase)
        tz = tc.para_no_zero(self.tc() + 0.2)
        self.ate_t(tz)
        st.clear_updaters()
        lta.clear_updaters()
        self.remove(st, lta)
        tc.t0, tc.th_fixo = None, 0.0
        print(f"[torcao] parado em θ = 0 no quadro {self.nq} para trocar de lugar")
        pr = ValueTracker(0.0)
        p0 = (TX1, TY1, TR1, TLF1)
        p1 = (TX2, TY2, TR2, TLF2)

        def muda(m):
            u = smooth(pr.get_value())
            tc.x, tc.y, tc.R, tc.Lf = [a + (b - a) * u for a, b in zip(p0, p1)]
        hlp = Mobject().add_updater(muda)
        self.add(hlp)
        self.play(pr.animate.set_value(1.0), run_time=0.8, rate_func=linear)
        hlp.clear_updaters()
        self.remove(hlp)
        tc.x, tc.y, tc.R, tc.Lf = p1
        tc.t0 = self.tc() - tc.T / 4                 # retoma no zero: θ = 40 cos(2π(t − t0)/T) com t − t0 = T/4
        st2 = seta_tau(tc, TR2)
        self.add(st2)
        lM = poe_em(Fm([("M", MAS), (r"=2{,}0\,\mathrm{kg},\ ", WH), ("R", GEO), (r"=0{,}10\,\mathrm{m}", WH)], size=21.6), TX2, TY2 - 0.75 - 0.1, ha="center")
        pass                                             # lM entra junto com a 1ª linha (gatilho ±0,2 s)
        cron = ta("2,0 s", 16, VEL).move_to(P3(0, TY2 + 0.3)).align_to(P3(TX2 + 1.6, 0), LEFT)
        cron._caneta, cron._esc = True, False
        self.gb("o momento de inércia é meia massa vezes raio ao quadrado")
        n1 = L([("I", MAS), (r"=\tfrac{1}{2}", WH), ("M", MAS), ("R^2", GEO), (r"=\tfrac{1}{2}\cdot 2{,}0\cdot 0{,}10^2=0{,}010\,\mathrm{kg\,m^2}", WH)], LIN[0])
        self.pena(n1, lM)
        self.gat("ele leva dois segundos por ciclo")
        self.pena(cron)
        self.gb("isola a constante de torção na fórmula do período")
        n2 = L([(r"\kappa", KM), (r"=4\pi^2", WH), ("I", MAS), ("/", WH), ("T^2", VEL), (r"=4\pi^2\cdot 0{,}010/2{,}0^2", WH)], LIN[1])
        n2b = L([(r"=0{,}099\,\mathrm{N\,m/rad}", WH)], 1.2)
        self.pena(n2)
        self.pena(n2b)
        self.degrau("B5-2.2", "κ = 4π² I/T² = 4π²·0,010/2,0² = 0,099 N·m/rad (cada número substituído)")
        self.gat("troca o disco por uma peça de formato complicado")
        tz = tc.para_no_zero(self.tc() + 0.05)
        self.ate_t(tz)
        tc.engr, tc.T = True, 3.0
        tc.t0 = self.tc() - tc.T / 4
        cron3 = ta("3,0 s", 16, VEL).move_to(cron.get_center())
        self.remove(cron)
        self.add(cron3)
        print(f"[torcao] corte seco para a engrenagem (T = 3,0 s) no quadro {self.nq}, em θ = 0")
        self.gb("como o período vai com a raiz do momento de inércia")
        n3 = L([("@PEÇA NOVA,", WH), ("T", VEL), (r"=3{,}0\,\mathrm{s}:", WH)], 0.5)
        n3b = L([("I", MAS), (r"=0{,}010\cdot(3{,}0/2{,}0)^2=0{,}0225\,\mathrm{kg\,m^2}", WH)], -0.05)
        self.pena(n3)
        self.pena(n3b)
        self.degrau("B5-2.3", "peça nova T = 3,0 s: I = 0,010·(3,0/2,0)² = 0,0225 kg·m²")
        rw = ValueTracker(0.0)
        ab = ValueTracker(0.0)
        t_r = self.tc()
        frod = lambda: [o_alfa({"t": "roda", "x": -5.4, "y": -1.9, "R": 0.75, "th": r4(60 * math.sin(2 * math.pi * (self.clk.get_value() - t_r) / 1.0), 2)},
                               rw.get_value())]
        fbal = lambda: [o_alfa({"t": "balanca", "x": -2.4, "y": -1.9, "th": r4(8 * math.sin(2 * math.pi * (self.clk.get_value() - t_r) / 6.0), 2)},
                               ab.get_value())]
        self.ap(frod)
        self.ap(fbal)
        lr = ta("RODA DE BALANÇO", 10, DIM, bold=False).move_to(P3(-5.4, -2.95))
        lb = ta("BALANÇA DE TORÇÃO", 10, DIM, bold=False).move_to(P3(-2.4, -2.95))
        self.gb("e o relógio mecânico de pulso é um pêndulo de torção")
        self.play(rw.animate.set_value(1.0), FadeIn(lr), run_time=0.7)
        n4 = L([("@RELÓGIO: RODA DE BALANÇO + MOLA ESPIRAL", WH)], -0.75)
        self.pena(n4)
        self.gb("e como um fio fino torce com quase nada")
        self.play(ab.animate.set_value(1.0), FadeIn(lb), run_time=0.7)
        n5 = L([("@BALANÇA DE TORÇÃO: FORÇAS MINÚSCULAS", WH)], -1.5)
        self.pena(n5)
        self.wait(1.0)
        self.marca("20_B5-2_numeros_torcao")
        # ── B5-3 · a água no tubo em U ───────────────────────────────────────────────────────────────────
        self.an("B5-3")
        tz = tc.para_no_zero(self.tc() + 0.05)
        self.ate_t(tz)
        st2.clear_updaters()
        self.remove(st2)
        print(f"[torcao] o 3D sai em θ = {tc.deg():.6f}° no quadro {self.nq} (transição para o 2D)")
        self.tira(tc.f3d)
        sai = [n1, n2, n2b, n3, n3b, n4, n5, lM, cron3, lr, lb]
        ag = Agua(self)
        al = ValueTracker(0.0)
        ftu = lambda: tubo_objs(ag.z(), al.get_value())
        self.ap(ftu)
        eq, hz, sz, cz, lz1, lz2, l2z, nota = tubo_overlay(ag.z)
        self.titulo("SEM PÊNDULO NENHUM: A ÁGUA NO TUBO EM U", rt=0.8,
                    extra=(*[FadeOut(m) for m in sai], rw.animate.set_value(0.0), ab.animate.set_value(0.0), self.semret_op.animate.set_value(0.0),
                           al.animate.set_value(1.0)))
        self.remove(*sai)
        self.tira(frod, fbal)
        self.gat("água num tubo em u")
        self.play(Create(eq), FadeIn(nota), run_time=0.6)
        self.gat("empurra a água de um lado e solta")
        ag.t0 = self.tc()
        print(f"[agua] solta em t = {ag.t0:.3f} s do lote: z = 0,55 cos(ω(t − t0)), ω = √(2g/l) = {ag.w:.4f} rad/s, T = {2 * math.pi / ag.w:.4f} s")
        self.add(hz, sz, cz, lz1, lz2, l2z)
        self.gb("o desnível o dobro desse deslocamento")
        u1, u2, u3, u4 = linhas_b53()
        self.pena(u1)
        self.gb("massa da coluna toda vezes a aceleração é igual a menos o peso da sobra")
        self.pena(u2)
        self.gb("a densidade e a seção cancelam")
        mp = [([0, 1, 13, 14], []), ([3, 4, 5, 6, 7, 8, 9, 11, 16], []), ([10], [2]), ([12], [3]), ([15], [4]), ([2], [6])]
        self.gm("B5-3.2→3.3 ρ e S somem", u2, u3, mp, rt=1.5, copia=True)
        self.degrau("B5-3.3", "ω² = 2g/l (glyph map: ρ e S somem)")
        self.gb("meio metro de água no tubo balança com um segundo de período")
        self.pena(u4)
        t_lim = self.alvo / FPS - 0.3
        k = math.floor((t_lim - ag.t0) / (2 * math.pi / ag.w))
        self.ate_t(ag.t0 + k * 2 * math.pi / ag.w)
        self.marca("21_B5-3_tubo_U")
        self.estado_fim = lambda t: {"t_agua": t - ag.t0}
