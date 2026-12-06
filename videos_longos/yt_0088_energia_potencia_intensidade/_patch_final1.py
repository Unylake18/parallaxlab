from pathlib import Path
U = Path(__file__).resolve().parent


def ed(nome, pares):
    p = U / nome
    s = p.read_text(encoding='utf-8')
    for a, b in pares:
        assert a in s, (nome, a[:80])
        s = s.replace(a, b, 1)
    p.write_text(s, encoding='utf-8')


def troca(nome, ini, fim, novo):
    p = U / nome
    s = p.read_text(encoding='utf-8')
    a = s.index(ini)
    b = s.index(fim, a)
    p.write_text(s[:a] + novo + s[b:], encoding='utf-8')


# ───────────── 6/7 · B1-1: desenho 1,3× centrado em (−4; 0), triângulo fora da curva ─────────────
troca('sec_b1.py', '    def b11(self):', '    # ═══════════════════ B1-2', r'''    def b11(self):
        self.an("B1-1")
        col = Coluna(self, COL_YS)
        SC = 1.3
        par = lambda u: SC * (0.09 * ((-4.0 + (np.asarray(u, float) + 4.0) / SC) + 6.5) ** 2 - 0.9)   # u = x na tela
        ue = np.linspace(-7.0, -1.5, 300)
        x0p = -4.0
        y0p = float(par(x0p))
        sl = 0.18 * (-4.0 + 6.5)                    # inclinação (a mesma, a escala é igual nos dois eixos)
        ang = math.atan(sl)
        esq = pc(ue[ue <= x0p], par(ue[ue <= x0p]), STEEL, w=3.2, op=0.45)
        dir_ = pc(ue[ue >= x0p], par(ue[ue >= x0p]), STEEL, w=3.2)
        corte = tracejado((x0p, -2.5), (x0p, 2.25), GEO, 1.4, 0.8, dash=0.12)
        rp = linha([("@PONTO ", GEO), ("x", WH)], size=24, tsize=15.6)
        poe_em(rp, x0p, 2.45, "center")
        rp._coluna = False
        bol = Circle(radius=0.09).set_fill(CONTA, 1).set_stroke(MAS, 1.3).move_to(P3(x0p, y0p)).set_z_index(6)
        lg = leg("TRECHO AMPLIADO, SEM ESCALA", -7.0, -3.1)
        # contas ao longo da curva (a vizinha do ponto fica a ≥ 0,25 u dele) e uma conta termina a curva em x = −1,5
        xb = list(np.arange(-6.85, -1.6, 0.55)) + [-1.5]
        contas = VGroup(*[Circle(radius=0.085).set_fill(CONTA, 1).set_stroke(MAS, 1.3).move_to(P3(float(u), float(par(u)))).set_z_index(5)
                          for u in xb if abs(u - x0p) > 0.45])
        self.titulo(TIT["B1-1"], rt=1.2, extra=(Create(esq), Create(dir_)))
        self.rotulos(lg, ritmo=0.35)
        self.play(Create(corte), GrowFromCenter(bol), run_time=1.0)
        self.play(*E(rp, ritmo=0.45), run_time=1.2)
        self._reg_pena(rp)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in contas], lag_ratio=0.35), run_time=max(2.0, self.tb() - self.t - 1.0))
        # B1-1.p1 · a força que o lado esquerdo faz no direito
        self.b()
        Lf = 2.0
        fx, fy = -Lf * math.cos(ang), -Lf * math.sin(ang)
        sFT = SetaF((x0p, y0p), (x0p + fx, y0p + fy), FC, w=2.8, ponta=0.22, larg=0.18).set_z_index(7)
        rFT = rot_m([FT_], x0p + fx - 0.12, y0p + fy - 0.12, size=24, ha="right")
        sFx = SetaF((x0p, y0p), (x0p + fx, y0p), FC, w=2.0, ponta=0.16, larg=0.13).set_z_index(6)
        rFx = rot_m([Fx_], x0p + fx / 2, y0p + 0.22, size=22, ha="center")
        sFy = SetaF((x0p, y0p), (x0p, y0p + fy), FC, w=2.2, ponta=0.17, larg=0.14).set_z_index(7)
        rFy = rot_m([Fy_], x0p + 0.30, y0p + fy / 2 - 0.1, size=22, ha="left")
        guia = tracejado((x0p + fx, y0p), (x0p + fx, y0p + fy), FC, 1.2, 0.7, dash=0.09)
        self.esp([Create(sFT)], E(rFT, ritmo=0.5), [Create(sFx), Create(guia)], E(rFx, ritmo=0.5), [Create(sFy)], E(rFy, ritmo=0.5), reserva=0.8)
        self.degrau("B1-1.p1", "F_T para trás e para baixo; componentes F_x e F_y")
        # B1-1.1
        self.b()
        L1 = Fm([Fy_, "=-", FT_, r"\,\mathrm{sen}\,", th_])
        col.escreve(L1, rmax=6.0)
        self.degrau("B1-1.1", "F_y = −F_T sen θ")
        # B1-1.p2 + B1-1.2 · o triângulo da inclinação (fora da curva) e o tg θ que voa
        self.b()
        W_ = 1.3
        tx_, ty_ = x0p, y0p - 0.30
        h1 = seg((tx_, ty_), (tx_ + W_, ty_), GEO, 1.9)
        h2 = seg((tx_ + W_, ty_), (tx_ + W_, ty_ + sl * W_), X, 2.4)
        h3 = tracejado((tx_, ty_), (tx_ + W_, ty_ + sl * W_), WH, 1.2, 0.8, dash=0.09)
        arco = Arc(radius=0.55, start_angle=0, angle=ang, arc_center=P3(tx_, ty_)).set_stroke(ANG, 2.0)
        rth = rot_m([th_], tx_ + 0.80, ty_ + 0.12, size=22, ha="left")
        rtg = rot_m([(r"\mathrm{tg}\,", WH), th_, ("=", WH)] + dyx(), tx_ + W_ + 0.25, ty_ + sl * W_ / 2 - 0.12, size=22, ha="left")
        self.play(Create(h1), Create(h2), Create(h3), Create(arco), run_time=1.4)
        self.rotulos(rth, rtg, ritmo=0.5)
        L2 = Fm([(r"\mathrm{sen}\,", WH), th_, (r"\approx\mathrm{tg}\,", WH), th_, ("=", WH)] + dyx())
        col._lugar(L2)
        self.voaA(L2, [rtg], nota="tg θ voa do triângulo")
        self.degrau("B1-1.2", "sen θ ≈ tg θ = ∂y/∂x (tg θ voa)")
        # B1-1.3
        self.b()
        L3 = Fm([Fy_, "=-", FT_, r"\,"] + dyx())
        col.escreve(L3, rmax=4.5)
        self.degrau("B1-1.3", "F_y = −F_T ∂y/∂x")
        # B1-1.4
        self.b()
        L4 = Fm(dyx() + [(r"=0{,}20:\ \mathrm{sen}\,", WH), th_, (r"=0{,}196\ \ (2\,\%)", WH)])
        col.escreve(L4, rmax=3.6, reserva=1.4)
        self.degrau("B1-1.4", "∂y/∂x = 0,20: sen θ = 0,196 (2 %)")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("05_B1-1_forca_transversal")
        self.fecha_ancora(keep=(), antes=0.45)

''')

# ───────────── 8 · B1-2: setas de 0,5 u no pico ─────────────
ed('sec_b1.py', [
    ('FY = lambda: 3.6 * (2 * K1 * A1 * sk())', 'FY = lambda: (0.5 / (2 * K1 * A1)) * (2 * K1 * A1 * sk())'),
    ('VYv = lambda: 7.0 * (W1 * A1 * sk())', 'VYv = lambda: (0.5 / (W1 * A1)) * (W1 * A1 * sk())'),
    ('RotVivo.segue(rF, lambda: (px_ - 0.62, py() + FY() / 2), vis=vis)', 'RotVivo.segue(rF, lambda: (px_ - 0.17 - 0.15 - 0.22, py() + FY() / 2), vis=vis)'),
    ('RotVivo.segue(rV, lambda: (px_ + 0.98, py() + VYv() / 2), vis=vis)', 'RotVivo.segue(rV, lambda: (px_ + 0.17 + 0.15 + 0.55, py() + VYv() / 2), vis=vis)'),
])

# ───────────── 3/4 · B1-3: rótulo com o 1º patamar, pulso desde o início ─────────────
# ───────────── 10 · B2-2: nota nasce junto com a linha, encostada ─────────────
ed('sec_b2.py', [
    ('''        col.escreve(L3, rmax=4.5)
        poe_em(nota, 4.75, _base_y(L3), "left")
        self.pena(nota, ritmo=0.8)
        col.anexa(L3, nota)''', '''        r3 = self.ritmo_ate(L3, nota, rmax=4.5)
        col._lugar(L3)
        poe_em(nota, L3.get_right()[0] + 0.3, _base_y(L3), "left")
        self.play(caneta(L3, ritmo=r3), caneta(nota, ritmo=r3), run_time=max(caneta(L3.copy(), ritmo=r3).tot, caneta(nota.copy(), ritmo=r3).tot))
        self._reg_pena(L3)
        self._reg_pena(nota)
        col.anexa(L3, nota)'''),
])

# ───────────── 13 · mini-cartão: entrelinha de 0,25 u ─────────────
ed('a88.py', [
    ('''    poe_em(l1, cx, cy - 0.02 * h + 0.06 * h, "center")
    poe_em(l2, cx, cy - 0.30 * h, "center")''', '''    if h < 1.5:
        poe_em(l1, cx, cy + 0.02, "center")
        poe_em(l2, cx, cy - 0.23, "center")
    else:
        poe_em(l1, cx, cy - 0.02 * h + 0.06 * h, "center")
        poe_em(l2, cx, cy - 0.30 * h, "center")'''),
    ('c = check_vec(x0 + w - 0.30, cy - 0.30 * h, s=0.22, cor=TURQ, w=3.2)', 'c = check_vec(x0 + w - 0.30, cy - (0.23 if h < 1.5 else 0.30 * h), s=0.22, cor=TURQ, w=3.2)'),
])

# ───────────── 11 · B3-1: sem painel P × t; 1/2/3 · B3-2 e B3-3 ─────────────
ed('sec_b3.py', [
    ('''        pan = painel_pt(-7.0, -2.25, 6.0, 1.5)
        self.add(cd)
        self.titulo(TIT["B3-1"], rt=1.2, extra=(*nasce_corda(cd), *entra_painel(pan, ritmo=0.4), caneta(pend_txt(lg), ritmo=0.3)))''',
     '''        self.add(cd)
        self.titulo(TIT["B3-1"], rt=1.2, extra=(*nasce_corda(cd), caneta(pend_txt(lg), ritmo=0.3)))'''),
    # B3-2: cos² contínuo, ½ só entre as curvas
    ('c2 = CurvaX(et, lambda xs, t: np.cos(W1 * np.asarray(xs, float)) ** 2, OY, HH, "#DCE6F8", w=2.6, trk=c2t, dash=True, n=361, dl=0.32, dg=0.10)',
     'c2 = CurvaX(et, lambda xs, t: np.cos(W1 * np.asarray(xs, float)) ** 2, OY, HH, GEO, w=1.5, trk=c2t, dash=False, n=361, op=0.6)'),
    ('        meia = tracejado((-7.0, OY + HH / 2), (-1.0, OY + HH / 2), WH, 1.6, 0.9, dash=0.2)',
     '        meia = VGroup(*[tracejado((-7.0 + 0.25 + 0.5 * n + 0.15, OY + HH / 2), (-7.0 + 0.25 + 0.5 * (n + 1) - 0.15, OY + HH / 2), WH, 1.6, 0.9, dash=0.07) for n in range(11)])'),
])
