from pathlib import Path
U = Path(__file__).resolve().parent


def ed(nome, pares):
    p = U / nome
    s = p.read_text(encoding='utf-8')
    for a, b in pares:
        assert a in s, (nome, a[:80])
        s = s.replace(a, b, 1)
    p.write_text(s, encoding='utf-8')


# ───────────── 6 · A1 e R1 em palco largo ─────────────
ed('sec_a.py', [
    ('''        cd = corda_padrao(self, y_reg, rel, nome="A1")
        lgc = leg(LEG10, -7.0, -3.1)''', '''        cd = Corda(self, y_reg, rel, m0=0.0, m1=4.0, xa=-6.0, sx=3.0, yc=-1.6, sy=15.0, passo=1 / 6, r=0.10, mao=True, nome="A1")
        lgc = leg(LEG5.split(" · BARRAS")[0], -7.0, -3.2)'''),
    ('''        sa = VGroup(SetaF((xs1, 1.5 + 0.2), (xs1, 1.5 + 0.9), ANG, w=1.8, ponta=0.13, larg=0.11),
                    SetaF((xs1, 1.5 - 0.2), (xs1, 1.5 - 0.9), ANG, w=1.8, ponta=0.13, larg=0.11))''',
     '''sa = VGroup(SetaF((xs1, cd.yc + 0.2), (xs1, cd.yc + 0.9), ANG, w=1.8, ponta=0.13, larg=0.11),
                    SetaF((xs1, cd.yc - 0.2), (xs1, cd.yc - 0.9), ANG, w=1.8, ponta=0.13, larg=0.11))'''),
    ('''        cd = corda_padrao(self, y_reg, rel, nome="R1")
        self.add(cd)
        lg = leg(LEG10, -7.0, -3.1)''', '''        cd = Corda(self, y_reg, rel, m0=0.0, m1=4.0, xa=-6.0, sx=3.0, yc=-1.3, sy=15.0, passo=1 / 6, r=0.10, mao=True, nome="R1")
        self.add(cd)
        lg = leg(LEG5.split(" · BARRAS")[0], -7.0, -2.55)'''),
    ('q = ta("QUANTA? POR ONDE? EM QUE RITMO?", 19, GEO).move_to(P3(3.5, -1.0))', 'q = ta("QUANTA? POR ONDE? EM QUE RITMO?", 19, GEO).move_to(P3(3.5, -2.95))'),
])

# ───────────── 5/14 · B4-1: 18 contas, rótulos em uma linha, medidor só com o varal ─────────────
ed('sec_b4.py', [
    ('contas = VGroup(*[Circle(radius=0.05).set_fill(CONTA, 1).set_stroke(MAS, 1.1).set_z_index(4) for _ in range(55)])',
     'contas = VGroup(*[Circle(radius=0.09).set_fill(CONTA, 1).set_stroke(MAS, 1.2).set_z_index(4) for _ in range(18)])'),
    ('            xs = np.linspace(0, 9.0, 55)\n', '            xs = 0.5 * np.arange(1, 19)\n'),
    ('vis = 1.0 if i / 54.0 <= k else 0.0', 'vis = 1.0 if xs[i] / 9.0 <= k else 0.0'),
    ('c.set_fill(CONTA, vis).set_stroke(MAS, 1.1, vis)', 'c.set_fill(CONTA, vis).set_stroke(MAS, 1.2, vis)'),
    ('        self.add(fio, contas, mao, med, cf, amp)', '        med.al.set_value(0.0)\n        self.add(fio, contas, med, cf, amp)'),
    ('''self.titulo(TIT["B4-1"], rt=1.2, extra=(*[Create(p) for p in postes], cf.animate(rate_func=linear).set_value(1.0), caneta(pend_txt(lg), ritmo=0.3)))''',
     '''self.titulo(TIT["B4-1"], rt=1.2, extra=(*[Create(p) for p in postes], FadeIn(mao), med.al.animate.set_value(1.0), cf.animate(rate_func=linear).set_value(1.0), caneta(pend_txt(lg), ritmo=0.3)))'''),
    # rótulos numa linha só (y = −1,0)
    ('''rmu = rot_m([mu_, (r"=0{,}250\\,\\mathrm{kg/m}\\ \\cdot\\ ", WH), FT_, (r"=36{,}0\\,\\mathrm{N}", WH)], -6.5, -0.65, size=24, ha="left")''',
     '''rmu = rot_m([mu_, (r"=0{,}250\\,\\mathrm{kg/m}\\quad", WH), FT_, (r"=36{,}0\\,\\mathrm{N}\\quad", WH), ("f", VEL), (r"=2{,}00\\,\\mathrm{Hz}\\quad", WH), A_, (r"=7{,}5\\,\\mathrm{cm}", WH)], -6.9, -1.0, size=21, ha="left")'''),
    ('''        rf = rot_m([("f", VEL), (r"=2{,}00\\,\\mathrm{Hz}\\ \\cdot\\ ", WH), A_, (r"=7{,}5\\,\\mathrm{cm}", WH)], -6.5, -1.45, size=24, ha="left")\n''', ''),
    ('self.rotulos(rmu, rf, rpm, ritmo=0.45)', 'self.rotulos(rmu, rpm, ritmo=0.45)'),
])

# ───────────── 12 · B5-1: corda de x −7…−1; seta P_méd entra no tubo ─────────────
ed('sec_b5.py', [
    ('cd = Corda(self, y_reg, rel, m0=0.0, m1=8 / 3, xa=-7.0, sx=1.5, yc=1.5, sy=15.0, passo=1 / 6, r=0.085, mao=False, nome="B5-1")',
     'cd = Corda(self, y_reg, rel, m0=0.0, m1=4.0, xa=-7.0, sx=1.5, yc=1.5, sy=15.0, passo=1 / 6, r=0.085, mao=False, nome="B5-1")'),
    ('sP = SetaF((px_ - 0.5, 2.55), (px_ + 0.5, 2.55), CI, w=2.4, ponta=0.18, larg=0.15)', 'sP = SetaF((px_, 0.55), (px_, -0.95), CI, w=2.6, ponta=0.2, larg=0.17)'),
    ('rP = rot_m([PMED_], px_ + 0.62, 2.45, size=24, ha="left")', 'rP = rot_m([PMED_], px_ + 0.25, -0.15, size=24, ha="left")'),
])

# ───────────── 9 · S1: desenhos 1,5×, etiquetas Space Grotesk ─────────────
p = U / 'sec_s.py'
s = p.read_text(encoding='utf-8')
a = s.index('    def s1(self):')
b = s.index('    # ═══════════════════ S2')
novo = r'''    def s1(self):
        self.an("S1")
        ph = Rel2(self)
        XS = -2.75
        KS = 1.5                                   # k visual (λ ≈ 4,2 u)
        xs_ = np.linspace(-7.25, -3.0, 220)
        # 1 · ponto no cruzamento descendente: F_y e ∂y/∂t para cima (P > 0)
        xb = -7.25 + (math.pi / 2) / KS
        d1 = VMobject().set_stroke(STEEL, 2.4)
        d1.add_updater(lambda m: m.set_points_as_corners([P3(float(x), 1.5 + 0.5 * math.cos(KS * (x + 7.25) - ph())) for x in xs_]))
        d1.update()
        by = lambda: 1.5 + 0.5 * math.cos(KS * (xb + 7.25) - ph())
        sn = lambda: math.sin(KS * (xb + 7.25) - ph())
        bol = Circle(radius=0.11).set_fill(CONTA, 1).set_stroke(MAS, 1.3).set_z_index(5)
        bol.add_updater(lambda m: m.move_to(P3(xb, by())))
        sF = SetaViva(lambda: ((xb - 0.2, by()), (xb - 0.2, by() + 0.75 * sn())), FC, w=2.0, ponta=0.13, larg=0.11)
        sV = SetaViva(lambda: ((xb + 0.2, by()), (xb + 0.2, by() + 0.75 * sn())), VEL, w=2.0, ponta=0.13, larg=0.11)
        # 2 · u_K e u_U coincidindo, andando
        et = type("E", (), {})()
        et.m0, et.m1, et.X, et.rel = -7.25, -3.0, (lambda xs: np.asarray(xs, float)), ph
        eix2 = seg((-7.25, -0.5), (-3.0, -0.5), DIM, 1.4)
        fu = lambda xs, t: 1.2 * np.sin(KS * (np.asarray(xs, float) + 7.25) - t) ** 2
        cK = CurvaX(et, fu, -0.5, 1.0, CI, w=2.6, trk=ValueTracker(4.25))
        cU = CurvaX(et, fu, -0.5, 1.0, MAG, w=1.8, dash=True, trk=ValueTracker(4.25))
        # 3 · corda com mão, chave λ e medidor
        x3 = np.linspace(-6.5, -3.0, 200)
        d3 = VMobject().set_stroke(STEEL, 2.4)
        d3.add_updater(lambda m: m.set_points_as_corners([P3(float(x), -1.75 + 0.45 * math.cos(KS * (x + 6.5) - ph())) for x in x3]))
        d3.update()
        mao3 = RoundedRectangle(corner_radius=0.09, width=0.36, height=0.36).set_fill(PEG, 1).set_stroke(GEO, 1.3)
        mao3.add_updater(lambda m: m.move_to(P3(-6.75, -1.75 + 0.45 * math.cos(-ph()))))
        chl = chave_h(-6.5, -6.5 + 2 * math.pi / KS, -1.1, LIMA, para_baixo=False, w=1.8)

        def fr3():
            t = self.tc()
            e = PMAXV / 2 * t - PMAXV / (4 * math.pi) * math.sin(2 * math.pi * t)
            return (e % (PMAXV * 8)) / (PMAXV * 8)
        med3 = Medidor(-7.25, -2.5, 1.0, fr3, rot=(), w=0.14)

        def etiqueta(s_, y):
            t = ta(s_, 15.5, GEO, bold=True, minimo=21.0)
            poe_em(t, XS, y + 0.62, "left")
            t._coluna = False
            return t
        # S.1
        self.b()
        e1 = etiqueta("FORÇA × VELOCIDADE", 1.5)
        L1 = linha([P_, "=-", FT_, ("(", WH)] + dyx(")") + [("(", WH)] + dyt(")")], size=M_COL)
        poe(L1, 1.5, XS)
        self.titulo_e(TIT["S1"], L1, ritmo=0.8, extra=(caneta(pend_txt(e1), ritmo=0.5),))
        self.add(d1, bol, sF, sV)
        self.degrau("S.1", "P = −F_T(∂y/∂x)(∂y/∂t): força × velocidade")
        # S.2
        self.b()
        e2 = etiqueta("CINÉTICA = POTENCIAL", 0.0)
        L2 = Fm([UK_, "=", UU_, (r"\ \cdot\ ", WH), U_, "=", mu_, (r"\,", WH)] + dyt2() + [(r"\ \cdot\ ", WH), P_, "=", v_, (r"\cdot u", WH)], size=M_COL)
        poe(L2, 0.0, XS)
        self.add(eix2, cK, cU)
        self.rotulos(e2, ritmo=0.5)
        self.escs(L2, rmax=2.0)
        self.degrau("S.2", "u_K = u_U · u = μ (∂y/∂t)² · P = v·u")
        # S.3
        self.b()
        e3 = etiqueta("P MÉDIA E ENERGIA POR BATIDA", -1.5)
        L3 = Fm([PMED_, (r"=\frac{1}{2}\,", WH), mu_, v_, om_, ("^2", WH), A_, (r"^2\ \cdot\ ", WH), ("I", CI), "=", PMED_, "/", ("S", GEO)], size=M_COL)
        poe(L3, -1.5, XS)
        self.add(d3, mao3, chl, med3)
        self.rotulos(e3, ritmo=0.5)
        self.escs(L3, rmax=3.0, reserva=1.4)
        self.degrau("S.3", "P_méd = ½ μ v ω² A² · I = P_méd / S")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("20_S1_sintese")
        self.fecha_ancora(keep=(), antes=0.45)

'''
p.write_text(s[:a] + novo + s[b:], encoding='utf-8')

# ───────────── 1 · B3-3: eixo e curva terminam em x = −1,75; degrau entre −1,25 e −0,3 ─────────────
ed('sec_b3.py', [
    ('pan = painel_u_x(x1=-1.15)', 'pan = painel_u_x(x1=-1.75)'),
    ('        self.play(tT.animate(rate_func=linear).set_value(4.0), run_time=1.6)', '        self.play(tT.animate(rate_func=linear).set_value(3.5), run_time=1.6)'),
    ('-0.65, yb + 0.32, size=22, ha="right")', '-0.62, (ya + yb) / 2 + 0.28, size=19, ha="right")'),
])
print('ok')
