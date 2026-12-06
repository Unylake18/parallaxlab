p = 'sec_b4.py'
s = open(p, encoding='utf-8').read()


def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)


# B4-1: π violeta e anel no ponto n = 1 do arco N = 47
rep(r'''        self.esc(Lc([r"\rightarrow\ \pi=3{,}1416"], -1.75))''',
    r'''        self.esc(Lc([r"\rightarrow\ ", (r"\pi", VEL), "=3{,}1416"], -1.75))''')
rep('''        self.pena(v, n_, ritmo=0.3)
''', r'''        self.pena(v, n_, ritmo=0.3)
        if N == 47:
            an_ = Circle(radius=0.16).set_stroke(TURQ, 2.2).set_fill(opacity=0).move_to(P3(OXW + SN, OYW + wn(1, 47, 48.0) * SW))
            rw_ = rot([(r"\omega_1", VEL)], OXW + SN - 0.38, OYW + wn(1, 47, 48.0) * SW + 0.28, size=22)
            rw_._coluna = False
            self.play(GrowFromCenter(an_), run_time=0.4)
            self.pena(rw_, ritmo=0.3)
''')
# B4-3: moldura junto com a primeira linha; contrabaixo maior com chamada
rep('''        self.titulo(TITULOS["B4-3"], rt=0.45, extra=(DrawBorderThenFill(cg[0]),))''',
    '''        self.titulo(TITULOS["B4-3"], rt=0.45)''')
a = s.index(r'''        self.esc(Lc([("f_n", VEL), "=", (r"\dfrac{\omega_n}{2\pi}", VEL)''')
b = s.index('        self.degrau("B4-3.1"')
s = s[:a] + r'''        l1 = Lc([("f_n", VEL), "=", (r"\dfrac{\omega_n}{2\pi}", VEL), "=", r"\dfrac{n}{2L}", RZ([FT_, "/", mu_])], 2.5)
        cts = [x for x in cg[1:]]
        r_ = self.ritmo_ate(l1, extra_t=0.1, reserva=2.6)
        self.pena(l1, *cts, ritmo=min(r_, 4.0), extra=(DrawBorderThenFill(cg[0]),))
        self.add(cg)
''' + s[b:]
rep(r'''        cx, cy, sc = -3.9, -1.75, 0.72
        vb, cordav = violao_traco(cx, cy, s=sc, cor=WH, w=2.4)
        lL = tx("L = 5,00 m", cx - 0.95, cy + 1.6 * sc, size=17, cor=GEO, ha="right", minimo=17.0)
        lm = Fm([mu_, r"=40{,}0\ \mathrm{g/m}"], size=26, caneta=False)
        lF = Fm([FT_, r"=1.600\ \mathrm{N}"], size=26, caneta=False)
        poe_em(lm, cx + 0.85, cy + 0.9, "left")
        poe_em(lF, cx + 0.85, cy + 0.35, "left")
        for t_ in (lL, lm, lF):
            t_._coluna = False
        self.play(*[Create(e) for e in vb], Create(cordav), run_time=1.2)''',
    r'''        cx, cy, sc = -5.2, -2.0, 0.8
        vb, cordav = violao_traco(cx, cy, s=sc, cor=WH, w=2.4)
        lL = tx("L = 5,00 m", cx - 0.35, cy + 3.3 * sc, size=17, cor=GEO, ha="right", minimo=17.0)
        lm = Fm([mu_, r"=40{,}0\ \mathrm{g/m}"], size=26, caneta=False)
        lF = Fm([FT_, r"=1.600\ \mathrm{N}"], size=26, caneta=False)
        poe_em(lm, cx + 1.25, cy + 0.85, "left")
        poe_em(lF, cx + 1.25, cy + 0.3, "left")
        cham = tracejado((cx + 0.09, cy + 2.4 * sc), (cx + 1.2, cy + 0.95), DIM, 1.2, 0.9, dash=0.1)
        for t_ in (lL, lm, lF):
            t_._coluna = False
        self.play(*[Create(e) for e in vb], Create(cordav), Create(cham), run_time=1.2)''')
# B4-4: TETO sem seta, fichas mais altas
rep('''        sTeto = seta((-1.25, -0.75), (-1.25, -0.25), GEO, w=2.4, ponta=0.16, larg=0.14)
        lTeto = tx("TETO: 96 rad/s", -1.25, 0.1, size=17, cor=GEO, minimo=17.0)''',
    '''        lTeto = tx("↑ TETO: 96 rad/s, FORA DO GRÁFICO", -1.0, 0.12, size=12, cor=GEO, minimo=14.5, bold=False)''')
rep('''        self.play(Create(sTeto), run_time=0.4)
        self.pena(lTeto, ritmo=0.35)''', '''        self.pena(lTeto, ritmo=0.35)''')
rep('''        box = RoundedRectangle(corner_radius=0.1, width=3.1, height=2.1).set_fill(CARD, 0.96).set_stroke(GEO, 1.4).move_to(P3(-5.65, 1.5))
        t1 = tx("CORDA DE AÇO, 65 cm", -5.65, 2.2, size=17, cor=WH, minimo=17.0)
        dots = VGroup(*[Dot(P3(-6.9 + i * 0.1, 1.45), radius=0.035, color=WH).set_opacity(0.85) for i in range(26)])
        t2 = tx("≈ 2,6 BILHÕES DE ÁTOMOS", -5.65, 0.8, size=17, cor=GEO, minimo=17.0)''',
    '''        box = RoundedRectangle(corner_radius=0.1, width=3.1, height=1.85).set_fill(CARD, 0.96).set_stroke(GEO, 1.4).move_to(P3(-5.65, 1.725))
        t1 = tx("CORDA DE AÇO, 65 cm", -5.65, 2.4, size=17, cor=WH, minimo=17.0)
        dots = VGroup(*[Dot(P3(-6.9 + i * 0.1, 1.75), radius=0.035, color=WH).set_opacity(0.85) for i in range(26)])
        t2 = tx("≈ 2,6 BILHÕES DE ÁTOMOS", -5.65, 1.1, size=17, cor=GEO, minimo=17.0)''')
rep('''        box = RoundedRectangle(corner_radius=0.1, width=3.1, height=2.1).set_fill(CARD, 0.96).set_stroke(GEO, 1.4).move_to(P3(-2.25, 1.5))
        t1 = tx("CRISTAL", -2.25, 2.2, size=17, cor=WH, minimo=17.0)''',
    '''        box = RoundedRectangle(corner_radius=0.1, width=3.1, height=1.85).set_fill(CARD, 0.96).set_stroke(GEO, 1.4).move_to(P3(-2.25, 1.725))
        t1 = tx("CRISTAL", -2.25, 2.4, size=17, cor=WH, minimo=17.0)''')
s = s.replace("xx, yy = -3.3 + i * 0.5, 1.15 + jj * 0.27", "xx, yy = -3.3 + i * 0.5, 1.45 + jj * 0.27")
s = s.replace("Dot(P3(-3.3 + i * 0.5, 1.15 + jj * 0.27), radius=0.06, color=WH)", "Dot(P3(-3.3 + i * 0.5, 1.45 + jj * 0.27), radius=0.06, color=WH)")
s = s.replace("t2.move_to(P3(-2.25, 0.66))", "t2.move_to(P3(-2.25, 0.98))")
open(p, 'w', encoding='utf-8').write(s)
print('ok')
