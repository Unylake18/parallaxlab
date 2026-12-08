"""yt_0092 · PB1 = B1-1 uma boia, duas ondas (alvo 05) · B1-2 a diferença de fase tem endereço (alvo 06)."""
from a92 import *  # noqa: F401,F403

# cuba-esquema do B1-1 (sem escala)
R_ESQ = (-7.2, 0.9, -0.8, 3.3)
E1, E2 = np.array([-6.0, 1.15]), np.array([-2.0, 1.15])
BX = np.array([-4.45, 2.95])                   # Δr = r₂ − r₁ ≈ 2/3 u ⇒ δ ≈ 2π/3 (o mesmo atraso do gráfico)
GOX, GOY, GL = -7.0, -1.5, 6.0                 # gráfico da boia: origem, comprimento (T = 3 u, 1 u = 4,0 mm)
WG = 2 * math.pi / 3                           # rad por u do eixo t
DG = 2 * math.pi / 3                           # atraso do gráfico
COL_B = [-0.5, -1.25, -2.0, -2.75]             # coluna sob a tabela (B1-2 → B2-2)


def tabela_pronta(cols):
    """Tabela já escrita (para emendar lotes sem piscar): caixa + cabeçalhos + células das colunas dadas."""
    g = VGroup(tab_caixa())
    cel = {}
    for c in cols:
        h = ja_escrita(tab_cab(c))
        g.add(h)
        cel[c] = [ja_escrita(tab_cel(c, i)) for i in range(5)]
        g.add(*cel[c])
    return g, cel


class Fasores2(VGroup):
    """Dois ponteiros (y₁, y₂) girando juntos em ω com δ fixo entre eles; arco âmbar e δ.
    modo 'relogio': ponteiro 1 parado em 90°, ponteiro 2 = 90° − kΔr(t) com Δr varrendo 0 → 3,0 cm."""

    def __init__(self, cena, c, R=1.0, delta=DG):
        super().__init__()
        self._cn = (lambda c_: (lambda: c_))(cena)
        self.c, self.R, self.delta = np.asarray(c, float), R, delta
        self.t0 = cena.tc()
        self.modo, self.dr = "gira", ValueTracker(0.0)
        self.circ = DashedVMobject(Circle(radius=R).move_to(P3(*c)), num_dashes=44, dashed_ratio=0.45).set_stroke(GEO, 1.0, 0.5)
        self.v1 = seta(c, c + [0, R], X1, w=3.4, ponta=0.2, larg=0.16)
        self.v2 = seta(c, c + [R, 0], X2, w=3.4, ponta=0.2, larg=0.16)
        self.arc = VMobject()
        self.ld = Fm([dl_], size=24, caneta=False)
        self.ld._coluna = False
        self.add(self.circ, self.arc, self.v1, self.v2, self.ld)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def angulos(self):
        if self.modo == "gira":
            a1 = math.pi / 2 + OMT * (self._cn().tc() - self.t0)
            return a1, a1 - self.delta
        return math.pi / 2, math.pi / 2 - KU * self.dr.get_value() / 3.0

    def atualiza(self):
        a1, a2 = self.angulos()
        c = self.c
        self.v1.poe(c, polar(c, a1, self.R))
        self.v2.poe(c, polar(c, a2, self.R))
        d = a1 - a2
        if d > 0.03:
            self.arc.become(Arc(radius=0.42, start_angle=a2, angle=d, arc_center=P3(*c)).set_stroke(ANG, 2.6))
        else:
            self.arc.become(Arc(radius=0.42, start_angle=a2, angle=0.001, arc_center=P3(*c)).set_stroke(ANG, 0))
        am = (a1 + a2) / 2
        self.ld.move_to(P3(*polar(c, am, 0.66)))
        self.ld.set_opacity(1.0 if d > 0.25 else 0.0)
        return self


class PB1(C92P):
    ANTES = TIT["R1"]

    def corpo(self):
        self.b11()
        self.b12()

    # ═══════════════════ B1-1 (alvo 05) ═══════════════════
    def b11(self):
        self.an("B1-1")
        col = Col(self, LIN)
        fontes = [(E1, 0.0, 1.0), (E2, 0.0, 1.0)]
        cx = borda_cuba(R_ESQ)
        agua = Agua(self, fontes, rect=R_ESQ, w=2.2, op=0.75)
        p1, p2 = pino(E1, "F_1"), pino(E2, "F_2")
        boia = Boia(BX, yfun=lambda: y_ponto(BX, self.tc(), fontes) / 2)
        lx = rotulo_mu([("X", ANG)], BX[0] + 0.34, BX[1] + 0.02, size=24)
        u1, u2 = (BX - E1) / np.linalg.norm(BX - E1), (BX - E2) / np.linalg.norm(BX - E2)
        s1 = seg(E1 + 0.14 * u1, BX - 0.15 * u1, GEO, 1.8)
        s2 = seg(E2 + 0.14 * u2, BX - 0.15 * u2, GEO, 1.8)
        lr1 = rotulo_mu([r1_], (E1[0] + BX[0]) / 2 - 0.30, (E1[1] + BX[1]) / 2 + 0.10, size=24)
        lr2 = rotulo_mu([r2_], (E2[0] + BX[0]) / 2 + 0.30, (E2[1] + BX[1]) / 2 + 0.10, size=24)
        print(f"[b11] X: r1 {np.linalg.norm(BX - E1):.3f} u, r2 {np.linalg.norm(BX - E2):.3f} u, Δr {np.linalg.norm(BX - E2) - np.linalg.norm(BX - E1):.3f} u")
        # B1-1.1 + p1 · uma boia, duas ondas
        L1 = col.lin([("@UMA BOIA, DUAS ONDAS", WH)])
        self.b()
        self.add(cx, agua)
        agua.al.set_value(0.0)
        self.titulo_e(TIT["B1-1"], L1, ritmo=0.45, extra=(DrawBorderThenFill(cx), agua.al.animate.set_value(1.0),
                                                       GrowFromCenter(p1[1]), GrowFromCenter(p2[1]), Create(p1[0]), Create(p2[0]),
                                                       GrowFromCenter(boia), Create(s1), Create(s2)))
        self.rotulos(p1[2], p2[2], lx, lr1, lr2, ritmo=0.22)
        self.degrau("B1-1.1", "cuba-esquema: F₁, F₂, boia X, r₁, r₂; água viva a 1 u/s")
        ex = eixos(GOX, GOY, GL, 1.45, hneg=1.45, rx="t")
        tg = legenda("O QUE A BOIA FAZ COM CADA FONTE SOZINHA · UM PERÍODO = 0,20 s", GOX, GOY + 1.85)
        guias = VGroup(*[tracejado((GOX, GOY + k), (GOX + GL, GOY + k), GEO, w=0.9, op=0.35, dash=0.06) for k in (-1, 1)])
        # B1-1.2 + p2 · y₁(t) e a curva laranja-claro (nasce com o tempo)
        P2 = [("y_1(t)=A\\cos(", X1), om_, ("t-", X1), kk_, r1_, (")", X1)]
        L2 = col.lin(P2)
        self.b()
        self.play(Create(ex[0]), Create(ex[1]), Create(ex[2]), Create(guias), run_time=0.5)
        self.rotulos(ex[3], ex[4], tg, ritmo=0.25)
        cur1 = CursorT(self, 1.5, GL)
        c1 = Curva(lambda s: math.cos(WG * s), cur1, GOX, GOY, 1.0, 1.0, GL, X1, w=3.0)
        self.add(c1)
        self.escs(L2, rmax=1.6)
        self.degrau("B1-1.2", "y₁(t) = A cos(ωt − k r₁); curva traçada por cursor (1,5 u/s)")
        # B1-1.3 + p3 · y₂(t) com atraso
        P3_ = [("y_2(t)=A\\cos(", X2), om_, ("t-", X2), kk_, r2_, (")", X2)]
        L3 = col.lin(P3_)
        self.b()
        cur2 = CursorT(self, 1.5, GL)
        c2 = Curva(lambda s: math.cos(WG * s - DG), cur2, GOX, GOY, 1.0, 1.0, GL, X2, w=3.0)
        self.add(c2)
        self.escs(L3, rmax=1.6)
        self.degrau("B1-1.3", "y₂(t) = A cos(ωt − k r₂); mesma A e ω, atrasada")
        # B1-1.4 + p4 · mesma A, mesma ω, caminhos diferentes; seta âmbar do atraso
        L4 = col.lin([("@MESMA ", WH), AA, ("@ · MESMA ", WH), om_, ("@ · CAMINHOS DIFERENTES", WH)])
        self.b()
        ta_, tb_ = 0.75, 0.75 + DG / WG
        xm = GOX + (ta_ + tb_) / 2
        at = VGroup(SetaF((xm, GOY), (GOX + ta_, GOY), ANG, w=2.4, ponta=0.14, larg=0.12),
                    SetaF((xm, GOY), (GOX + tb_, GOY), ANG, w=2.4, ponta=0.14, larg=0.12))
        lat = tx("ATRASO", xm, GOY - 0.30, size=14, cor=ANG)
        lat._coluna = False
        flat = com_fundo(lat)
        self.play(Create(at[0]), Create(at[1]), FadeIn(flat), run_time=0.5)
        self.rotulos(lat, ritmo=0.4)
        self.escs(L4, rmax=1.4)
        self.degrau("B1-1.4", "mesma A · mesma ω · caminhos diferentes; atraso entre os zeros (t = 0,75 → 1,75 u)")
        # p4 · quanto mais longe, maior o atraso (r₂ acende em âmbar e volta)
        self.b()
        self.play(s2.animate.set_stroke(ANG, 3.0), lr2.animate.set_color(ANG), at.animate.set_color(ANG), run_time=0.7)
        self.wait(1.2)
        self.play(s2.animate.set_stroke(GEO, 1.8), lr2.animate.set_color(GEO), run_time=0.7)
        self.degrau("B1-1.p4", "r₂ maior ⇒ atraso maior")
        # p5 · chave k r no termo de fase de cada linha
        self.b()
        i2, i3 = ii(P2, 3) + ii(P2, 4), ii(P3_, 3) + ii(P3_, 4)
        sub = VGroup()
        for L_, ix in ((L2, i2), (L3, i3)):
            g = VGroup(*[L_[0][i] for i in ix])
            sub.add(Line(g.get_corner(DL) + P3(-0.02, -0.07), g.get_corner(DOWN + RIGHT) + P3(0.02, -0.07), stroke_width=2.4, color=LIM))
        L5 = col.lin([kk_, ("r", GEO), ("@ = FASE GASTA NA VIAGEM", LIM)])
        self.play(Create(sub[0]), Create(sub[1]), run_time=0.6)
        self.escs(L5, rmax=1.4)
        self.degrau("B1-1.p5", "chave k r nas duas linhas: k r = fase gasta na viagem")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("05_B1-1_uma_boia_duas_ondas")
        self.fecha_ancora(keep=())

    # ═══════════════════ B1-2 (alvo 06) ═══════════════════
    def b12(self):
        self.an("B1-2")
        col = Col(self, COL_B)
        CF = np.array([-4.6, 1.8])
        CA = np.array([-4.6, -1.15])
        RA = 0.75
        # B1-2.1 + p1 · Δr = r₂ − r₁; dois ponteiros girando juntos com δ entre eles
        L1 = col.lin([DR, ("=", WH), r2_, ("-", WH), r1_])
        self.b()
        fz = Fasores2(self, CF, R=1.0)
        lf = legenda("AS DUAS FASES DE CHEGADA GIRAM JUNTAS; A DIFERENÇA FICA", -7.0, 0.42)
        self.titulo_e(TIT["B1-2"], L1, ritmo=0.7, extra=(Create(fz.circ),))
        self.add(fz)
        self.play(GrowFromCenter(fz.v1), GrowFromCenter(fz.v2), run_time=0.5)
        self.rotulos(lf, ritmo=0.3)
        self.degrau("B1-2.1", "Δr = r₂ − r₁; ponteiros y₁, y₂ girando em ω com δ fixo (arco âmbar)")
        # B1-2.2 · δ = k r₂ − k r₁ = kΔr = 2πΔr/λ
        L2 = col.lin([dl_, ("=", WH), kk_, r2_, ("-", WH), kk_, r1_, ("=", WH), kk_, DR, ("=2", WH), pi_, DR, ("/", WH), la_])
        self.linha_b(L2, rmax=1.4)
        self.degrau("B1-2.2", "δ = k r₂ − k r₁ = kΔr = 2πΔr/λ")
        # B1-2.3 + p2 · um λ vira uma volta (anel lima)
        L3 = col.lin([("1", WH), la_, ("=", WH), ("@1 VOLTA · ", WH), (r"\tfrac{1}{2}", WH), la_, ("=", WH), (r"\tfrac{1}{2}", WH), ("@ VOLTA", WH)])
        self.b()
        fio = Line(P3(CA[0] - math.pi * RA, CA[1]), P3(CA[0] + math.pi * RA, CA[1]), stroke_width=3.0, color=LIM)
        lfio = rotulo_mu([la_, (r"=6{,}0\ \mathrm{cm}", LIM)], CA[0], CA[1] + 0.32, size=24)
        self.play(Create(fio), run_time=0.6)
        self.rotulos(lfio, ritmo=0.35)
        anel = Circle(radius=RA, arc_center=P3(*CA)).rotate(-math.pi / 2, about_point=P3(*CA)).set_stroke(LIM, 3.0)
        self.play(Transform(fio, anel), FadeOut(lfio), run_time=1.2)
        l_anel = rmix([("@1 ", LIM), la_, ("@ = 1 VOLTA", LIM)], CA[0], CA[1] + RA + 0.24)
        meia = arco(CA, RA + 0.14, math.pi, 2 * math.pi, ANG, 4.0)
        l_meia = rmix([(r"\tfrac{1}{2}", ANG), la_, ("@ = ½ VOLTA = π", ANG)], CA[0], CA[1] - RA - 0.52)
        sexto = arco(CA, RA - 0.18, 0, math.pi / 3, X, 3.6)
        l_sexto = tx("1,0 cm = π/3", CA[0] + RA + 0.85, CA[1] + 0.42, size=14, cor=X)
        raio = seg(CA, CA + [RA, 0], GEO, 1.4)
        for t_ in (l_anel, l_meia, l_sexto):
            t_._coluna = False
        self.rotulos(l_anel, ritmo=0.35)
        self.play(Create(raio), Create(meia), run_time=0.7)
        self.rotulos(l_meia, ritmo=0.35)
        self.play(Create(sexto), run_time=0.5)
        self.rotulos(l_sexto, ritmo=0.35)
        self.escs(L3, rmax=1.4)
        self.degrau("B1-2.3", "1 λ = 1 volta · ½ λ = ½ volta (= π) · 1,0 cm = π/3; segmento λ enrola no anel")
        # B1-2.4 + p3 · tabela: coluna Δr (valores voam da legenda da cuba)
        self.b()
        PL = [("@CUBA: ", GEO), ("f", VEL), (r"=5{,}0\ \mathrm{Hz}\ \cdot\ ", WH), ("v", VEL), (r"=0{,}30\ \mathrm{m/s}\ \cdot\ ", WH), la_, (r"=6{,}0\ \mathrm{cm}", WH)]
        lc1 = linha(PL, size=24, tsize=14.5)
        poe_em(lc1, -7.0, -2.85, "left")
        PD = [DR, ("=", WH), ("0", GEO), (r"\,\cdot\,", WH), ("1{,}0", GEO), (r"\,\cdot\,", WH), ("1{,}5", GEO), (r"\,\cdot\,", WH),
              ("2{,}0", GEO), (r"\,\cdot\,", WH), ("3{,}0", GEO), (r"\ \mathrm{cm}", WH)]
        lc2 = Fm(PD, size=24)
        poe_em(lc2, -7.0, -3.35, "left")
        for m in (lc1, lc2):
            m._coluna = False
        self.rotulos(lc1, lc2, ritmo=0.45)
        tb = tab_caixa()
        self.play(DrawBorderThenFill(tb[0]), Create(tb[1]), run_time=0.7)
        hd = tab_cab("dr")
        self.rotulos(hd, ritmo=0.4)
        cdr = [tab_cel("dr", i) for i in range(5)]
        for i, k in enumerate((2, 4, 6, 8, 10)):
            self.voa(VGroup(*[lc2[0][j] for j in ii(PD, k)]), cdr[i], rt=0.55, arco=-0.3, nota=f"Δr {TAB_VAL['dr'][i]} da legenda da cuba")
        self.degrau("B1-2.4", "tabela no slot de cima; coluna Δr (cm) = 0; 1,0; 1,5; 2,0; 3,0 voando da legenda da cuba")
        # B1-2.5 · Δr = 0 → δ = 0 · 2π·1,0/6,0 = π/3
        L5 = col.lin([DR, (r"=0\Rightarrow", WH), dl_, (r"=0\qquad 2", WH), pi_, (r"\cdot 1{,}0/6{,}0=", WH), (r"\pi/3", ANG)])
        self.b()
        hdd = tab_cab("d")
        cd = [tab_cel("d", i) for i in range(5)]
        r_ = self.ritmo_ate(L5, extra_t=2.2, rmax=1.3)
        self.pena(L5, ritmo=r_)
        self.rotulos(hdd, ritmo=0.4)
        self.rotulos(cd[0], ritmo=0.5)
        self.rotulos(cd[1], ritmo=0.5)
        self.degrau("B1-2.5", "Δr = 0 ⇒ δ = 0 · 2π·1,0/6,0 = π/3; células δ escritas na caneta")
        # B1-2.6 · π/2 · 2π/3 · π
        L6a = col.lin([("2", WH), pi_, (r"\cdot 1{,}5/6{,}0=", WH), (r"\pi/2", ANG), (r"\qquad 2", WH), pi_, (r"\cdot 2{,}0/6{,}0=", WH), (r"2\pi/3", ANG)])
        L6b = col.lin([("2", WH), pi_, (r"\cdot 3{,}0/6{,}0=", WH), (r"\pi", ANG)])
        self.b()
        r_ = self.ritmo_ate(L6a, L6b, extra_t=3.0, rmax=1.3)
        self.pena(L6a, ritmo=r_)
        self.rotulos(cd[2], cd[3], ritmo=0.5)
        self.pena(L6b, ritmo=r_)
        self.rotulos(cd[4], ritmo=0.5)
        self.degrau("B1-2.6", "2π·1,5/6,0 = π/2 · 2π·2,0/6,0 = 2π/3 · 2π·3,0/6,0 = π")
        # B1-2.7 + p4 · Δt = Δr/v = 0,10 s ; ωΔt = π
        L7a = col.lin([(r"\Delta t", GEO), ("=", WH), DR, ("/", WH), ("v", VEL), (r"=0{,}030/0{,}30=0{,}10\ \mathrm{s}", WH)])
        L7b = col.lin([om_, (r"\Delta t", GEO), (r"=10", WH), pi_, (r"\cdot 0{,}10=", WH), (r"\pi", ANG)])
        self.b()
        self.sai(lc1, lc2, rt=0.35)
        l7 = rmix([("@Δr = 3,0 cm = ", GEO), (r"\tfrac{1}{2}", GEO), la_, ("@: A ONDA CHEGA 0,10 s DEPOIS = MEIA VOLTA", GEO)], -7.0, -3.15, tsize=13.0, ha="left", leg_=True)
        self.rotulos(l7, ritmo=0.3)
        self.escs(L7a, L7b, rmax=1.4)
        self.degrau("B1-2.7", "Δt = Δr/v = 0,030/0,30 = 0,10 s · ωΔt = 10π·0,10 = π")
        # p5 · relógio: ponteiro 1 parado, ponteiro 2 gira com a posição da boia (Δr varre 0 → 3,0 cm)
        self.b()
        a1, a2 = fz.angulos()
        fz.modo = "relogio"
        fz.dr.set_value(2.0)
        self.sai(lf, rt=0.3)
        lfz = legenda("UM PONTEIRO FICA; O OUTRO GIRA COM A POSIÇÃO DA BOIA", -7.0, 3.05)
        self.rotulos(lfz, ritmo=0.3)
        self.play(fz.dr.animate.set_value(0.0), run_time=0.8)
        rd = Leitor([DR, ("=", WH)], lambda: fz.dr.get_value() % 6.0, r"\ \mathrm{cm}", -5.55, 0.40, cor=GEO)
        self.add(rd)                      # leitura viva (aparece com a régua do relógio)
        self.degrau("B1-2.p5", "relógio: ponteiro 2 = 90° − kΔr; Δr varre 0 → 3,0 cm e volta")
        fim = self.alvo / FPS - 2.6
        while self.t < fim - 3.0:
            self.play(fz.dr.animate(rate_func=smooth).set_value(3.0), run_time=3.0)
            self.wait(0.6)
            if self.t >= fim - 3.0:
                break
            self.play(fz.dr.animate(rate_func=smooth).set_value(0.0), run_time=3.0)
            self.wait(0.6)
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("06_B1-2_delta_tem_endereco")
        self.fecha_ancora(keep=(tb, hd, *cdr, hdd, *cd))
