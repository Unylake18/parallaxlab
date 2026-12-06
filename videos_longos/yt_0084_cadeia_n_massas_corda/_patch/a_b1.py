p = 'sec_b1.py'
s = open(p, encoding='utf-8').read()


def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)


# ---- B1-1: painel x₁(t) e x₂(t) por cursor abaixo da bancada ----
rep('''        self.titulo(TITULOS["B1-1"], rt=0.6, extra=(bc.al.animate(run_time=0.8).set_value(1.0),))
        self.pena(*bc.rots, ritmo=0.35)
        self.palco("B1-1 bancada", self.t, self.t, 0, 0)''', '''        # painel x₁(t), x₂(t) traçado por cursor (1 u = 12 cm; o cursor anda com a bancada, 1 u = 2 s, rola)
        pn = PainelT(-7.0, -2.2, 0.8, cmu=12.0, st=0.5, L_=6.0, roty=None, marcas=())
        tauB = mov.tau
        cx1 = pn.curva(mov.f1, tauB, X1, w=3.0, n=520)
        cx2 = pn.curva(mov.f2, tauB, X2, w=3.0, n=520)
        cuB = pn.cursor(tauB, h=0.8)
        rx1 = rot([x1_], -7.42, -1.55, size=26)
        rx2 = rot([x2_], -7.42, -2.85, size=26)
        for r_ in (rx1, rx2, *pn.eixos[-1:]):
            r_._coluna = False
        self.add(cx1, cx2, cuB)
        self.titulo(TITULOS["B1-1"], rt=0.6, extra=(bc.al.animate(run_time=0.8).set_value(1.0), *E(pn, ritmo=0.3)))
        self.pena(*bc.rots, rx1, rx2, ritmo=0.35)
        self.palco("B1-1 bancada + x(t)", self.t, self.t, 999.0, 999.0)''')
rep('''        self.pena(mM, ritmo=r)
        n0 = len(glifos(mK[0]))''', '''        self.pena(mM, ritmo=r)
        vx = fila([Fm([xx, "="], caneta=False), Mtx([["x_1"], ["x_2"]], cores=[[X1], [X2]], hb=0.5)], -0.3, x=4.3, tex="x = [x1; x2]")
        self.pena(vx, ritmo=r)
        n0 = len(glifos(mK[0]))''')
rep('self.fim_ancora("06_B1-1_matriz", keep=(self.gd,))', 'self.fim_ancora("06_B1-1_matriz", keep=(self.gd,))')

# ---- B1-2: bancada em escala 0,8 (rótulos legíveis), persiste até o fim do B1-4 ----
rep('''        bc = Banc(self, 1.6, lambda: 4.0 * ctl()[0], lambda: 4.0 * ctl()[1], ox=-1.6, s=0.55, rot=False, num=False,
                  nome="B1-2 bancada reduzida", meio="fraca", kw=1.7)
        pl = PlanoCfg(self, ctl)''', '''        bc = Banc(self, 1.6, lambda: 4.0 * ctl()[0], lambda: 4.0 * ctl()[1], ox=-1.4, s=0.8, rot=True, num=False,
                  nome="B1-2 bancada (escala 0,8)", meio="fraca", kw=1.7)
        pl = PlanoCfg(self, ctl)''')
rep('''        self.add(pl)
        self.pena(pl.rx1, pl.rx2, ritmo=0.3)
        self.palco("B1-2 plano de configuração", self.t, self.t, 0, 0)''', '''        self.add(pl)
        self.pena(pl.rx1, pl.rx2, *bc.rots, ritmo=0.3)
        self.palco("B1-2 plano de configuração", self.t, self.t, 0, 0)''')
rep('''        sai_ = [m for m in self.snap() if m not in (pl, l4, self.gd)]''', '''        sai_ = [m for m in self.snap() if m not in (pl, l4, self.gd, self.bcr, *self.bcr.rots)]''')
rep('''        self.persiste(pl, l4)
        self.wait(1 / FPS)''', '''        self.persiste(pl, l4, self.bcr, *self.bcr.rots)
        self.wait(1 / FPS)''')
# ---- B1-3: a bancada fica (não some) ----
rep('self.fim_ancora("09_B1-3_determinante", keep=(self.pl,))', 'self.fim_ancora("09_B1-3_determinante", keep=(self.pl, self.bcr, *self.bcr.rots))')
# ---- B1-4: reaproveita a mesma bancada ----
rep('''        bc = Banc(self, 1.6, lambda: 4.0 * ctl()[0], lambda: 4.0 * ctl()[1], ox=-1.6, s=0.55, rot=False, num=False,
                  nome="B1-4 bancada reduzida", meio="fraca", kw=1.7)
        bc.al.set_value(0.0)
        bc.atualiza()
        self.add(bc)
        self.titulo(TITULOS["B1-4"], rt=0.6, extra=(bc.al.animate(run_time=0.8).set_value(1.0),))''', '''        self.titulo(TITULOS["B1-4"], rt=0.6)''')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
