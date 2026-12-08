"""yt_0092 · PB3 = B3-1 para onde vai a energia (alvo 12) · B3-2 fontes defasadas (alvo 13)."""
from a92 import *  # noqa: F401,F403

# gráfico I/I₀ × δ: 1 u = π/2 no eixo δ (0 a 4π = 8 u), 1 u = 1 I₀
GX, GY = -7.55, -2.9
SX, SY = 2 / math.pi, 0.95


def Pg(d, I):
    return P3(GX + d * SX, GY + I * SY)


def regiao(d0, d1, acima=True, cor=CI, op=0.35, n=80):
    """Área entre a curva 4cos²(δ/2) e a linha I = 2, de d0 a d1."""
    ds = np.linspace(d0, d1, n)
    I = 4 * np.cos(ds / 2) ** 2
    pts = [Pg(d, i) for d, i in zip(ds, I)] + [Pg(d1, 2.0), Pg(d0, 2.0)]
    return Polygon(*pts).set_stroke(width=0).set_fill(cor, op)


class Fluxo(VGroup):
    """Setas ciano finas que andam para fora ao longo das faixas claras (0°, ±30°) a partir do meio das fontes."""

    def __init__(self, cena, c, R0, R1, angs=(0.0, 30.0, -30.0), n=2, per=2.0):
        super().__init__()
        self._cn = (lambda c_: (lambda: c_))(cena)
        self.c, self.R0, self.R1, self.angs, self.n, self.per = np.asarray(c, float), R0, R1, angs, n, per
        self.t0 = cena.tc()
        self.al = ValueTracker(0.0)
        self.ss = [SetaF((0, 0), (0.1, 0), WH, w=2.6, ponta=0.14, larg=0.12) for _ in range(len(angs) * n)]
        for s in self.ss:
            s._fluxo = True
        self.add(*self.ss)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        t = self._cn().tc() - self.t0
        a = self.al.get_value()
        k = 0
        for ang in self.angs:
            u = np.array([math.sin(math.radians(ang)), math.cos(math.radians(ang))])
            for j in range(self.n):
                f = ((t / self.per) + j / self.n) % 1.0
                r = self.R0 + (self.R1 - self.R0 - 0.3) * f
                s = self.ss[k]
                s.poe(self.c + r * u, self.c + (r + 0.3) * u)
                op = a * min(1.0, 4 * f, 4 * (1 - f))
                s.haste.set_stroke(opacity=op)
                s.cab.set_fill(opacity=op).set_stroke(opacity=op)
                k += 1
        return self


class PB3(C92P):
    ANTES = TIT["B2-3b"]

    def corpo(self):
        self.b31()
        self.b32()

    # ═══════════════════ B3-1 (alvo 12) ═══════════════════
    def b31(self):
        self.an("B3-1")
        col = Col(self, [2.5, 1.75, 0.82, -0.18, -1.18, -2.12, -2.9])      # integrais pedem mais espaço que 0,75 u
        L8 = 4 * math.pi * SX
        ex = VGroup(seg((GX, GY), (GX + L8, GY), DIM, 2.0), SetaF((GX + L8 - 0.25, GY), (GX + L8 + 0.02, GY), DIM, w=2.0, ponta=0.15, larg=0.12),
                    seg((GX, GY), (GX, GY + 4.45 * SY), DIM, 2.0))
        ex[1]._eixo = True
        lI = rotulo_mu([(r"I/I_0", CI)], GX + 0.42, GY + 4.6 * SY, size=24)
        ld = rotulo_mu([dl_], GX + L8 + 0.05, GY - 0.50, size=26)
        tks = VGroup()
        for kk in range(5):
            x = GX + kk * math.pi * SX
            tks.add(seg((x, GY - 0.06), (x, GY + 0.06), DIM, 1.5))
            tks.add(rotulo_mu([({0: "0", 1: r"\pi"}.get(kk, f"{kk}\\pi"), GEO)], x, GY - 0.30, size=20))
        cur = CursorT(self, 4 * math.pi / 3.0, 4 * math.pi)
        curva = Curva(lambda d: 4 * math.cos(d / 2) ** 2, cur, GX, GY, SX, SY, 4 * math.pi, CI, w=3.6)
        l2 = tracejado((GX, GY + 2 * SY), (GX + L8, GY + 2 * SY), WH, w=1.8, op=0.9, dash=0.12)
        l2r = rotulo_mu([(r"I=2=I_1+I_2", WH)], GX + math.pi * SX, GY + 2 * SY + 0.34, size=22)
        l4r = rotulo_mu([("4", CI)], GX + 2 * math.pi * SX, GY + 4 * SY + 0.25, size=22)
        # B3-1.1 + p1 · uma fonte I₀, duas 2I₀? máximo 4I₀ ; gráfico e linha em 2
        L1a = col.lin([("@UMA FONTE: ", WH), I0, ("@ · DUAS FONTES: ", WH), ("2", WH), I0, ("@?", WH)])
        L1b = col.lin([("@MÁXIMO: ", WH), ("4", WH), I0])
        self.b()
        self.titulo_e(TIT["B3-1"], L1a, ritmo=0.6, extra=(*[Create(m) for m in ex], *[Create(m) for m in tks[::2]]))
        self.rotulos(lI, ld, *tks[1::2], ritmo=0.22)
        cur.liga()
        self.add(curva)
        t_m = self.tc() + 3.2
        cn_ = (lambda c_: (lambda: c_))(self)
        marc = VGroup(Dot(radius=0.07, color=ANG), VMobject())

        def anda(m):
            u = max(0.0, cn_().tc() - t_m)
            d = (u / 8.0 % 1.0) * 4 * math.pi                 # varre δ de 0 a 4π em 8 s: "andar pela cuba atravessando franjas"
            I = 4 * math.cos(d / 2) ** 2
            m[0].move_to(Pg(d, I)).set_opacity(1.0 if u > 0 else 0.0)
            m[1].become(tracejado((GX + d * SX, GY), (GX + d * SX, GY + I * SY), ANG, w=1.2, op=0.7 if u > 0 else 0.0, dash=0.06))
            return m
        anda(marc)
        marc.add_updater(anda)
        self.add(marc)
        self.escs(L1b, rmax=1.2)
        self.degrau("B3-1.1", "uma fonte I₀ · duas 2I₀? · máximo 4I₀; curva 4cos²(δ/2) por cursor (0 → 4π em 3 s)")
        # p1 (2) · linha em 2 = I₁ + I₂
        self.b()
        self.play(Create(l2), run_time=0.8)
        self.rotulos(l2r, l4r, ritmo=0.35)
        self.degrau("B3-1.p1", "linha tracejada I = 2 = I₁ + I₂")
        # B3-1.2 + p2 · média
        L2 = col.lin([(r"\langle I\rangle", CI), (r"=\frac{1}{2\pi}\int_0^{2\pi}4", WH), I0, (r"\cos^2\frac{\delta}{2}\,d\delta", WH)])
        self.linha_b(L2, rmax=1.2)
        self.degrau("B3-1.2", "⟨I⟩ = (1/2π)∫₀^{2π} 4I₀cos²(δ/2) dδ")
        # B3-1.3 · 2I₀(1 + cos δ)
        L3 = col.lin([(r"=\frac{1}{2\pi}\int_0^{2\pi}2", WH), I0, (r"(1+\cos\delta)\,d\delta", WH)])
        self.linha_b(L3, rmax=1.2)
        self.degrau("B3-1.3", "= (1/2π)∫₀^{2π} 2I₀(1 + cos δ) dδ")
        # B3-1.4 · primitiva e F(b) − F(a)
        L4a = col.lin([(r"=\frac{1}{2\pi}\Big[2", WH), I0, (r"\delta+2", WH), I0, (r"\,\mathrm{sen}\,\delta\Big]_0^{2\pi}", WH)])
        L4b = col.lin([(r"=\frac{1}{2\pi}\big[(4\pi", WH), I0, (r"+0)-(0+0)\big]=\frac{1}{2\pi}(4\pi", WH), I0, (")=2", WH), I0])
        self.b()
        self.escs(L4a, L4b, rmax=1.0, rmin=0.3)
        self.degrau("B3-1.4", "= (1/2π)[2I₀δ + 2I₀ sen δ]₀^{2π} = (1/2π)[(4πI₀ + 0) − (0 + 0)] = (1/2π)(4πI₀) = 2I₀")
        # B3-1.5 · ⟨I⟩ = I₁ + I₂ (moldura ciano)
        L5 = col.lin([(r"\langle I\rangle", CI), ("=", WH), ("I_1", CI), ("+", WH), ("I_2", CI)])
        self.b()
        self.escs(L5, rmax=1.0, reserva=0.9)
        m5 = moldura(L5.get_left()[0] - 0.14, L5.get_bottom()[1] - 0.12, L5.get_right()[0] + 0.14, L5.get_top()[1] + 0.12, cor=CI)
        self.play(Create(m5), run_time=0.5)
        self.remove(m5)
        L5.add(m5)
        self.degrau("B3-1.5", "⟨I⟩ = I₁ + I₂ (moldura ciano)")
        # p3 · áreas acima e abaixo de 2: pintadas e deslocadas (rotação de 180° exata: cap → vale)
        self.b()
        acima = [regiao(0, math.pi / 2), regiao(3 * math.pi / 2, 2 * math.pi), regiao(2 * math.pi, 5 * math.pi / 2), regiao(7 * math.pi / 2, 4 * math.pi)]
        abaixo = [regiao(math.pi / 2, 3 * math.pi / 2, cor=MAG, op=0.42), regiao(5 * math.pi / 2, 7 * math.pi / 2, cor=MAG, op=0.42)]
        for m in acima + abaixo:
            m.set_z_index(-1)
        self.play(*[FadeIn(m) for m in acima + abaixo], run_time=0.8)
        piv = [math.pi / 2, 3 * math.pi / 2, 5 * math.pi / 2, 7 * math.pi / 2]
        copias = [a.copy().set_fill(CI, 0.30) for a in acima]
        self.add(*copias)
        self.play(*[Rotate(c, math.pi, about_point=Pg(p, 2.0)) for c, p in zip(copias, piv)], run_time=2.2, rate_func=smooth)
        self.degrau("B3-1.p3", "as áreas acima de 2 giram 180° em torno de (π/2 + nπ, 2) e cobrem exatamente as de baixo")
        # B3-1.6 + p4 · a interferência decide para onde a energia vai ; setas de fluxo na cuba pequena
        L6a = col.lin([("@A INTERFERÊNCIA NÃO CRIA NEM DESTRÓI ENERGIA:", WH)])
        L6b = col.lin([("@DECIDE PARA ONDE ELA VAI", WH)])
        self.b()
        mp = Mapa(0.0)
        mp.R.set_value(9.5)
        bx = borda_cuba()
        grp = Group(mp, bx)
        k = 0.32
        grp.scale(k, about_point=P3(-4.0, -0.05)).move_to(P3(-2.35, 2.25))
        c0 = np.array([-2.35, 2.25]) + k * (np.array([-4.0, -2.8]) - np.array([-4.0, -0.05]))
        fl = Fluxo(self, c0, 0.2, 1.1)
        lf = legenda("FLUXO DE ENERGIA: SÓ NAS FAIXAS CLARAS", -7.2, 3.05)
        self.play(FadeIn(mp), Create(bx), run_time=0.6)
        self.add(fl)
        self.play(fl.al.animate.set_value(1.0), run_time=0.6)
        self.rotulos(lf, ritmo=0.3)
        self.escs(L6a, L6b, rmax=1.2)
        self.degrau("B3-1.6", "a interferência não cria nem destrói energia: decide para onde ela vai; setas de fluxo só nas faixas claras")
        # p5 · média ao longo de várias franjas
        self.b()
        fx = legenda("MÉDIA AO LONGO DE VÁRIAS FRANJAS", GX + 0.1, GY - 0.60)
        self.rotulos(fx, ritmo=0.3)
        self.degrau("B3-1.p5", "faixa: média ao longo de várias franjas")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("12_B3-1_energia_media")
        self.fecha_ancora(keep=())

    # ═══════════════════ B3-2 (alvo 13) ═══════════════════
    def b32(self):
        self.an("B3-2")
        col = Col(self, LIN)
        fontes = [(F1, 0.0, 1.0), (F2, math.pi, 1.0)]
        cx = borda_cuba()
        m0 = Mapa(0.0)
        m0.R.set_value(9.5)
        m1 = Mapa(math.pi)
        m1.img.set_z_index(-0.5)
        agua = Agua(self, fontes, w=1.5, op=0.3)
        p1, p2 = pino(F1, "F_1"), pino(F2, "F_2")
        lat = rmix([("F_2", ANG), ("@ ATRASADA ½ T", ANG)], F2[0] - 0.1, F2[1] - 0.42, tsize=14.0)
        # B3-2.1 + p1 · δ = kΔr + Δφ ; F₂ atrasada meio período
        L1 = col.lin([dl_, ("=", WH), kk_, DR, ("+", WH), (r"\Delta\varphi_{\mathrm{fontes}}", ANG)])
        self.b()
        m0.al.set_value(0.0)
        self.add(m0, agua)
        agua.al.set_value(0.0)
        self.titulo_e(TIT["B3-2"], L1, ritmo=0.8, extra=(DrawBorderThenFill(cx), m0.al.animate.set_value(1.0), agua.al.animate.set_value(1.0),
                                                       GrowFromCenter(p1[1]), GrowFromCenter(p2[1]), Create(p1[0]), Create(p2[0])))
        self.rotulos(p1[2], lat, ritmo=0.3)
        self.degrau("B3-2.1", "δ = kΔr + Δφ_fontes; F₂ atrasada ½ T (cristas de F₂ com fase π)")
        # B3-2.1 (2) · a parte do caminho + a diferença entre as fontes (sublinha os dois termos)
        self.b()
        g1 = VGroup(*[L1[0][i] for i in ii([dl_, ("=", WH), kk_, DR], 2) + ii([dl_, ("=", WH), kk_, DR], 3)])
        g2 = VGroup(*[L1[0][i] for i in ii([dl_, ("=", WH), kk_, DR, ("+", WH), (r"\Delta\varphi_{\mathrm{fontes}}", ANG)], 5)])
        s1 = Line(g1.get_corner(DL) + P3(0, -0.08), g1.get_corner(DOWN + RIGHT) + P3(0, -0.08), stroke_width=2.2, color=GEO)
        s2 = Line(g2.get_corner(DL) + P3(0, -0.08), g2.get_corner(DOWN + RIGHT) + P3(0, -0.08), stroke_width=2.2, color=ANG)
        lc = rmix([("@CAMINHO", GEO)], (s1.get_left()[0] + s1.get_right()[0]) / 2, s1.get_y() - 0.26, tsize=12.0, leg_=True)
        lfo = rmix([("@FONTES", ANG)], (s2.get_left()[0] + s2.get_right()[0]) / 2, s2.get_y() - 0.26, tsize=12.0, leg_=True)
        self.play(Create(s1), Create(s2), run_time=0.6)
        self.rotulos(lc, lfo, ritmo=0.35)
        self.degrau("B3-2.1b", "termo do caminho (kΔr) + termo das fontes (Δφ)")
        # B3-2.2 + p2 · Q: δ = π ⇒ I = 0 ; o mapa se refaz por cursor
        L2 = col.lin([(r"\Delta\varphi_{\mathrm{fontes}}=\pi:\ ", ANG), ("Q", ANG), (r"\to", WH), dl_, (r"=0+\pi=\pi\Rightarrow ", WH), II, ("=0", WH)])
        self.b()
        m1.R.set_value(0.0)
        self.add(m1)
        self.play(m1.nasce(rt=3.2), run_time=3.2)
        self.remove(m0)
        boias = {q: Boia(BOIAS[q], yfun=(lambda q_: (lambda: y_ponto(BOIAS[q_], self.tc(), fontes) / 2))(q)) for q in "QRP"}
        self.escs(L2, rmax=1.2)
        self.degrau("B3-2.2", "Δφ = π: Q → δ = 0 + π = π ⇒ I = 0; mapa refeito por cursor (a faixa do meio fica escura)")
        # B3-2.3 + p3 · P → 2π ⇒ 4I₀ ; R → 5π/3 ⇒ 3I₀ ; boias com os novos valores
        L3a = col.lin([("P", ANG), (r"\to", WH), dl_, (r"=\pi+\pi=2\pi\Rightarrow ", WH), II, ("=4", WH), I0])
        L3b = col.lin([("R", ANG), (r"\to", WH), dl_, (r"=\tfrac{2\pi}{3}+\pi=\tfrac{5\pi}{3}\Rightarrow 4\cos^2\tfrac{5\pi}{6}=3", WH), I0])
        self.b()
        rb = {q: rot_boia(q, v) for q, v in (("Q", "0"), ("R", "3"), ("P", "4"))}
        self.play(*[GrowFromCenter(b) for b in boias.values()], run_time=0.6)
        self.rotulos(*rb.values(), ritmo=0.3)
        for q in "QRP":
            print(f"[mapa] B3-2 {q} I/I₀ = {m1.valor(BOIAS[q]):.4f}")
        self.escs(L3a, L3b, rmax=1.2)
        tr = rmix([("@O MAPA TROCA DE LUGAR: ONDE ERA CLARO, AGORA É ESCURO", WH)], COLX, LIN[4] - BASE_DY, tsize=15.0, ha="left")
        self.rotulos(tr, ritmo=0.3)
        self.degrau("B3-2.3", "P → δ = 2π ⇒ 4I₀ · R → 5π/3 ⇒ 4cos²(5π/6) = 3I₀; boias Q 0, R 3, P 4")
        # p4 · seta curta para o fone
        self.b()
        fo = fone_icone(1.2, -2.15, s=0.8)
        sf = SetaF((2.0, -2.15), (2.6, -2.15), GEO, w=2.0, ponta=0.14, larg=0.12)
        tf = rmix([("@O ANTIRRUÍDO DO FONE É ISSO: FONTE INVERTIDA", GEO)], 2.8, -2.2, tsize=14.0, ha="left")
        self.play(*[Create(m) for m in fo], run_time=0.6)
        self.play(Create(sf), run_time=0.4)
        self.rotulos(tf, ritmo=0.3)
        self.degrau("B3-2.p4", "ícone do fone e seta: o antirruído é isso, fonte invertida")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("13_B3-2_fontes_defasadas")
        self.fecha_ancora(keep=())
