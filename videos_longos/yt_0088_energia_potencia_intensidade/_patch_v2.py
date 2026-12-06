from pathlib import Path
U = Path(__file__).resolve().parent


def ed(nome, pares):
    p = U / nome
    s = p.read_text(encoding='utf-8')
    for a, b in pares:
        assert a in s, (nome, a[:70])
        s = s.replace(a, b, 1)
    p.write_text(s, encoding='utf-8')


# ── p88: legenda 18 px ──
ed('p88.py', [('t = txt(s, 12.0, GEO, op=op, bold=False, up=False)', 't = txt(s, 15.6, GEO, op=op, bold=False, up=False)')])

# ── a88: título antigo sai antes do novo; CurvaX com traço longo ──
ed('a88.py', [
    ('def __init__(self, cd, fun, oy, esc, cor, w=3.0, trk=None, dash=False, n=300, op=1.0):\n        super().__init__()\n',
     'def __init__(self, cd, fun, oy, esc, cor, w=3.0, trk=None, dash=False, n=300, op=1.0, dl=0.16, dg=0.11):\n        super().__init__()\n        self.dl, self.dg = dl, dg\n'),
    ('            b = min(s[-1], a + 0.16)', '            b = min(s[-1], a + self.dl)'),
    ('            a += 0.27\n', '            a += self.dl + self.dg\n'),
])
open(U / 'a88.py', 'a', encoding='utf-8').write('''

# ═══════════════ v2: o título antigo sai ANTES de o novo ser escrito ═══════════════
_titulo_orig = Base.titulo
_titulo_e_orig = C88P.titulo_e


def _sai_h2(self):
    if self.h2 is not None:
        v = self.h2
        self.play(FadeOut(v), run_time=0.3)
        self.remove(v)
        self.h2 = None


def _titulo_v2(self, s, rt=0.45, up=True, extra=()):
    _sai_h2(self)
    return _titulo_orig(self, s, rt, up, extra)


def _titulo_e_v2(self, s, *ms, **k):
    _sai_h2(self)
    return _titulo_e_orig(self, s, *ms, **k)


Base.titulo = _titulo_v2
C88P.titulo_e = _titulo_e_v2
''')

# ── H1: pergunta já na posição final ──
ed('sec_h.py', [
    ('''        q = poe_em(linha([("@QUEM LEVA A ENERGIA NUMA ONDA?", WH)]), 0.0, -2.6, "center")
        self.escs(q, rmax=1.0, reserva=4.0)
        q2 = topo_txt("QUEM LEVA A ENERGIA NUMA ONDA?", 24, y=3.05)
        self.play(Transform(q, q2), run_time=1.0)''',
     '''        q = pend_txt(topo_txt("QUEM LEVA A ENERGIA NUMA ONDA?", 24, y=3.05))
        self.escs(q, rmax=2.0, reserva=3.0)'''),
])

# ── B1-2: setas maiores ──
ed('sec_b1.py', [
    ('FY = lambda: 3.0 * (2 * K1 * A1 * sk())', 'FY = lambda: 3.6 * (2 * K1 * A1 * sk())'),
    ('VYv = lambda: 6.0 * (W1 * A1 * sk())', 'VYv = lambda: 7.0 * (W1 * A1 * sk())'),
    # B1-3: um pulso por vez, o cursor de t anda em 1× junto com ele
    ('PER_P = 4.6 ', 'PER_P = 5.0 '),
    ('''def c_pulso(t):
    return -0.3 + ((t + 0.6) % PER_P)


def y_pulso(xs, t):
    return tri(np.asarray(xs, float) - c_pulso(t))


def P_pulso_2(t):
    """P (W) que atravessa x = 2,0 m com o pulso da bancada (rampas de inclinação ±0,20)."""
    return float(FT1 * V1 * tri_p(np.array([2.0 - c_pulso(t)]))[0] ** 2)''',
     '''def P_tp(tp):
    """P (W) que atravessa x = 2,0 m, em função do tempo desde a entrada do pulso (centro em −0,3 + tp)."""
    return float(FT1 * V1 * tri_p(np.array([2.0 - (-0.3 + tp)]))[0] ** 2)


def P_pulso_2(t):
    return P_tp(t % PER_P)'''),
    ('''        cd = corda_padrao(self, y_pulso, rel, mao=False, nome="B1-3")''',
     '''        go = {"t0": None}
        tpf = lambda: ((rel() - go["t0"]) % PER_P) if go["t0"] is not None else -1.0
        cpf = lambda: -0.3 + tpf() if go["t0"] is not None else -9.0
        cd = corda_padrao(self, lambda xs, t: tri(np.asarray(xs, float) - cpf()), rel, mao=False, nome="B1-3")'''),
    ('''        tau0 = {"t": 0.0}
        curP = pan.curva(P_pulso_2, lambda: rel() - tau0["t"], 1.0, 12.5, 6.0, cor=CI, w=3.0, n=720)''',
     '''        curP = pan.curva(P_tp, lambda: max(0.0, tpf()), 1.0, 12.5, PER_P, cor=CI, w=3.0, n=500)'''),
    ('lab.add_updater(lambda m: m.set_opacity(1.0 if (rel() - tau0["t"]) > 1.4 else 0.0))', 'lab.add_updater(lambda m: m.set_opacity(1.0 if tpf() > 1.4 else 0.0))'),
    ('pt.add_updater(lambda m: m.move_to(curP.ponta()).set_opacity(0.0 if rel() - tau0["t"] <= 1e-3 or rel() - tau0["t"] >= 6.0 else 1.0))\n        sv = SetaViva(lambda: ((float(cd.X(c_pulso(rel()))) + 0.6, 1.5 + 15 * HQ + 0.25), (float(cd.X(c_pulso(rel()))) + 1.6, 1.5 + 15 * HQ + 0.25))\n                      if 0.2 <= c_pulso(rel()) <= 3.2 else None, VEL, w=2.2, ponta=0.17, larg=0.14)',
     'pt.add_updater(lambda m: m.move_to(curP.ponta()).set_opacity(0.0 if tpf() <= 1e-3 or tpf() >= PER_P - 1e-3 else 1.0))\n        sv = SetaViva(lambda: ((float(cd.X(cpf())) + 0.6, 1.5 + 15 * HQ + 0.25), (float(cd.X(cpf())) + 1.6, 1.5 + 15 * HQ + 0.25))\n                      if 0.2 <= cpf() <= 3.2 else None, VEL, w=2.2, ponta=0.17, larg=0.14)'),
    ('RotVivo.segue(rvv, lambda: ((float(cd.X(c_pulso(rel()))) + 1.95, 1.5 + 15 * HQ + 0.15)))\n        rvv.add_updater(lambda m: m.set_opacity(1.0 if 0.2 <= c_pulso(rel()) <= 3.2 else 0.0))',
     'RotVivo.segue(rvv, lambda: ((float(cd.X(cpf())) + 1.95, 1.5 + 15 * HQ + 0.15)))\n        rvv.add_updater(lambda m: m.set_opacity(1.0 if 0.2 <= cpf() <= 3.2 else 0.0))'),
    ('        tau0["t"] = 0.0\n        L1 = Fm([y_, "=", ("f", X), "(x-", v_, "t)"])', '        L1 = Fm([y_, "=", ("f", X), "(x-", v_, "t)"])'),
    ('''        self.play(*entra_painel(pan, ritmo=0.4), run_time=0.9)
        self.add(curP, pt, lab)''', '''        self.play(*entra_painel(pan, ritmo=0.4), run_time=0.9)
        self.add(curP, pt, lab)
        go["t0"] = rel()          # o pulso entra e o cursor de t parte juntos (1×)'''),
    ('''        dt_ = (1.85 - rel()) % PER_P
        alvo_t = self.t + dt_''', '''        dt_ = (1.85 - tpf()) % PER_P
        alvo_t = self.t + dt_'''),
])

# ── B2-1: pedaço onde u_K é máximo no instante do alvo (x = 1,0 m) ──
ed('sec_b2.py', [
    ('        xa, xb = 1.5, 1.5 + 1 / 6\n        ped = pedaco(cd, xa, xb)', '        xa, xb = 1.0, 1.0 + 1 / 6\n        ped = pedaco(cd, xa, xb)'),
    # B2-4: setas encostam nas tracejadas; barrinha sob o pedaço
    ('((Xa - 0.2 - PA_(), 0.25), (Xa - 0.2, 0.25))', '((Xa - PA_(), 0.25), (Xa, 0.25))'),
    ('((Xb + 0.2, 0.25), (Xb + 0.2 + PB_(), 0.25))', '((Xb, 0.25), (Xb + PB_(), 0.25))'),
    ('bm = Medidor(-2.125, -2.25, 1.5, e_ped, rot=(), w=0.25, cor=WH)', 'bm = Medidor(-5.0, -2.25, 1.5, e_ped, rot=(), w=0.25, cor=WH)'),
    ('.move_to(P3(-2.125, -2.5))', '.move_to(P3(-5.0, -2.5))'),
])

# ── B3-2, B3-3, B3-4 ──
ed('sec_b3.py', [
    ('c2 = CurvaX(et, lambda xs, t: np.cos(W1 * np.asarray(xs, float)) ** 2, OY, HH, GEO, w=2.2, trk=c2t, dash=True, n=361)',
     'c2 = CurvaX(et, lambda xs, t: np.cos(W1 * np.asarray(xs, float)) ** 2, OY, HH, "#DCE6F8", w=2.6, trk=c2t, dash=True, n=361, dl=0.32, dg=0.10)'),
    ('rch = rot_m([("T", VEL), (r"=2{,}0\\,\\mathrm{s}", WH)], -7.0 + 1.5, OY + HH + 0.62, size=22, ha="center")',
     'rch = rot_m([("T", VEL), (r"=2{,}0\\,\\mathrm{s}", WH)], -7.0 + 2.9, OY + HH + 0.30, size=22, ha="left")'),
    ('        lg = leg(LEG10, -7.0, -3.1)\n        an_ = cd.anel(0.0, CI)', '        lg = leg(LEG10, -7.0, -3.3)\n        an_ = cd.anel(0.0, CI)'),
    # B3-3: medidor fora da coluna
    ('pan = painel_u_x(x1=-0.97)', 'pan = painel_u_x(x1=-1.15)'),
    ('med = Medidor(0.0, -1.5, 2.0, frac_m, cima=True)', 'med = Medidor(-0.35, -1.5, 2.0, frac_m, cima=True)'),
    ('ta(s, 11, GEO, bold=False, minimo=18.5).move_to(P3(0.0, 0.92 - 0.30 * i))', 'ta(s, 11, GEO, bold=False, minimo=17.0).move_to(P3(-0.35, 0.92 - 0.30 * i))'),
    ('trs = VGroup(seg((-0.16, ya), (0.16, ya), WH, 1.6), seg((-0.16, yb), (0.16, yb), WH, 1.6)).set_z_index(8)\n        chv = chave_v(-0.22, ya, yb, WH, lado=-1)',
     'trs = VGroup(seg((-0.51, ya), (-0.19, ya), WH, 1.6), seg((-0.51, yb), (-0.19, yb), WH, 1.6)).set_z_index(8)\n        chv = chave_v(-0.57, ya, yb, WH, lado=-1)'),
    ('-0.30, yb + 0.28, size=22, ha="right")', '-0.65, (ya + yb) / 2 - 0.05, size=22, ha="right")'),
    # B3-4: texto de cima e rótulo do painel em Space Grotesk
    ('''rtB = Fm([PMED_, (r"\\ (", WH), (r"\\mathrm{EM\\ UNIDADES\\ DO\\ ORIGINAL}", GEO), (")", WH)], size=22, caneta=False)
        poe_em(rtB, -6.75, BB + 2.0, "left")''', '''rtB = linha([PMED_, ("@ (EM UNIDADES DO ORIGINAL)", GEO)], size=24, tsize=15.6)
        poe_em(rtB, -6.75, BB + 2.0, "left")'''),
    ('''        ru = rot_m([UMED_, (r"\\ \\mathrm{IGUAL}", WH)], -4.0, 2.84, size=26, ha="left")
        ru2 = rot_m([(r"\\mathrm{AN\\!DA\\ 2\\times\\ MAIS\\ R\\acute{A}PIDO}", WH)], -4.0, 2.42, size=24, ha="left")''',
     '''        ru = linha([UMED_, ("@ IGUAL", WH)], size=24, tsize=17.6)
        poe_em(ru, -3.6, 2.84, "left")
        ru2 = linha([("@ANDA 2× MAIS RÁPIDO", WH)], size=24, tsize=17.6)
        poe_em(ru2, -3.6, 2.42, "left")
        ru._coluna = False
        ru2._coluna = False'''),
    # quatro cordas: equilíbrio tracejado e barras mais curtas
    ('            rn = rot_m([(r"\\mathrm{(" + n + ")}", WH)], -7.25, yy - 0.1, size=22, ha="left")',
     '            rn = rot_m([(r"\\mathrm{(" + n + ")}", WH)], -7.25, yy - 0.1, size=22, ha="left")\n            eq = tracejado((-6.5, yy), (-2.75, yy), WH, 1.0, 0.35, dash=0.12)\n            self.add(eq)'),
    ('b = Rectangle(width=0.075 * r, height=0.28).set_fill(CI, 1).set_stroke(width=0).move_to(P3(-1.25 + 0.075 * r / 2, yy))',
     'b = Rectangle(width=0.055 * r, height=0.28).set_fill(CI, 1).set_stroke(width=0).move_to(P3(-1.5 + 0.055 * r / 2, yy))'),
    ('t_.move_to(P3(-1.25 + 0.075 * r + 0.1 + t_.width / 2, yy))', 't_.move_to(P3(-1.5 + 0.055 * r + 0.1 + t_.width / 2, yy))'),
])

# ── B4-1: postes curtos, contas, rótulos sob o eixo ──
ed('sec_b4.py', [
    ('postes = VGroup(*[seg((xp, -2.5), (xp, 1.75), STEEL, 5.0) for xp in (-7.0, -1.0)])', 'postes = VGroup(*[seg((xp, 0.0), (xp, 2.0), STEEL, 5.0) for xp in (-7.0, -1.0)])'),
    ('rmu = rot_m([mu_, (r"=0{,}250\\,\\mathrm{kg/m}\\ \\cdot\\ ", WH), FT_, (r"=36{,}0\\,\\mathrm{N}", WH)], -6.5, -0.25, size=22, ha="left")',
     'rmu = rot_m([mu_, (r"=0{,}250\\,\\mathrm{kg/m}\\ \\cdot\\ ", WH), FT_, (r"=36{,}0\\,\\mathrm{N}", WH)], -6.5, -0.65, size=24, ha="left")'),
    ('(r"=7{,}5\\,\\mathrm{cm}", WH)], -6.5, -1.0, size=22, ha="left")', '(r"=7{,}5\\,\\mathrm{cm}", WH)], -6.5, -1.45, size=24, ha="left")'),
    ('        self.add(fio, mao, med, cf, amp)', '''        contas = VGroup(*[Circle(radius=0.05).set_fill(CONTA, 1).set_stroke(MAS, 1.1).set_z_index(4) for _ in range(55)])

        def up_c(m):
            xs = np.linspace(0, 9.0, 55)
            ys = fio.y(xs)
            k = cf.get_value()
            for i, c in enumerate(m):
                vis = 1.0 if i / 54.0 <= k else 0.0
                c.move_to(P3(-7.0 + SXV * float(xs[i]), float(ys[i])))
                c.set_fill(CONTA, vis).set_stroke(MAS, 1.1, vis)
        contas.add_updater(up_c)
        up_c(contas)
        self.add(fio, contas, mao, med, cf, amp)'''),
])

# ── S1: desenhos maiores e medidor longe da borda ──
ed('sec_s.py', [
    ('1.5 + 0.35 * math.cos(2.5 * (x + 5.0) - ph())) for x in xs_]))\n        d1.update()', '1.5 + 0.5 * math.cos(2.5 * (x + 5.0) - ph())) for x in xs_]))\n        d1.update()'),
    ('by = lambda: 1.5 + 0.35 * math.cos', 'by = lambda: 1.5 + 0.5 * math.cos'),
    ('fu = lambda xs, t: 0.9 * np.sin', 'fu = lambda xs, t: 1.2 * np.sin'),
    ('-1.75 + 0.3 * math.cos(2.5 * (x + 6.25) - ph())) for x in xs_]))', '-1.75 + 0.45 * math.cos(2.5 * (x + 6.25) - ph())) for x in xs_]))'),
    ('m.move_to(P3(-6.6, -1.75 + 0.3 * math.cos(-ph())))', 'm.move_to(P3(-6.6, -1.75 + 0.45 * math.cos(-ph())))'),
    ('med3 = Medidor(-7.34, -2.5, 1.0, fr3, rot=(), w=0.14)', 'med3 = Medidor(-7.0, -2.5, 1.0, fr3, rot=(), w=0.14)'),
])
print('ok')
