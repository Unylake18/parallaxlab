import re
# ---------- p84: classe VetorY e ajuste do rótulo `a` do plano ----------
p = 'p84.py'
s = open(p, encoding='utf-8').read()
if 'class VetorY' not in s:
    s += '''

class VetorY(VGroup):
    """Vetor y em barras (correção 4 do handoff final): três barras verticais (largura 0,5 u), alturas y_j AO VIVO
    (as mesmas da corda ampliada), base em y = base; al = opacidade."""

    def __init__(self, corda, xs=(-5.2, -4.2, -3.2), base=-2.2, w=0.5):
        super().__init__()
        self._cd = (lambda c_: (lambda: c_))(corda)
        self.xs, self.base, self.w = list(xs), base, w
        self.al = ValueTracker(1.0)
        self.bars = [Rectangle(width=w, height=0.02).set_fill(X, 0.9).set_stroke(width=0) for _ in self.xs]
        self.linha = seg((xs[0] - 0.4, base), (xs[-1] + 0.4, base), DIM, 1.4)
        self.add(self.linha, *self.bars)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        h = self._cd().alturas()
        a = self.al.get_value()
        for b, x, hh in zip(self.bars, self.xs, h):
            hh = float(hh)
            ht = max(abs(hh), 0.012)
            b.stretch_to_fit_height(ht)
            b.move_to(P3(x, self.base + (hh / 2 if abs(hh) > 0.012 else 0.006)))
            b.set_fill(X, 0.9 * a)
        self.linha.set_stroke(DIM, 1.4, a)
        return self
'''
s = s.replace("self.ra.move_to(P3(OXP + x + a[0] + 0.24 * u[0] + 0.1, OYP + y + a[1] + 0.24 * u[1] + 0.08)).set_opacity(1)",
              "self.ra.move_to(P3(OXP + x + a[0] + 0.5 * u[0] + 0.1, OYP + y + a[1] + 0.5 * u[1] + 0.08)).set_opacity(1)")
open(p, 'w', encoding='utf-8').write(s)

# ---------- sec_b2 ----------
p = 'sec_b2.py'
s = open(p, encoding='utf-8').read()


def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)


# B2-1: rótulo y_j − y_{j−1} à esquerda do cateto vertical
rep('ldy = rot([("y_j-y_{j-1}", X)], zx[1] + 0.14, zy[0] + 0.2, size=26, ha="left")',
    'ldy = rot([("y_j-y_{j-1}", X)], zx[1] - 0.14, zy[0] + 0.22, size=26, ha="right")')

# B2-2: barras do vetor y nascem no 1º quadro e continuam no B2-3
rep('''        self.an("B2-2")
        cd = self.cd
        self.titulo(TITULOS["B2-2"], rt=0.6)''', '''        self.an("B2-2")
        cd = self.cd
        vy = VetorY(cd)
        vy.al.set_value(0.0)
        vy.atualiza()
        self.add(vy)
        lvy = txt("VETOR y", 12.0, GEO, up=False)
        lvy._mini_cartao = True
        lvy._coluna = False
        lvy.move_to(P3(-6.9 + lvy.width / 2, -1.45))
        l123 = [ta(s_, 15, WH, bold=False, minimo=17.0).move_to(P3(x, -3.1)) for s_, x in zip("123", vy.xs)]
        for t_ in l123:
            t_._coluna = False
        self.vy, self.vyl = vy, [lvy, *l123]
        self.titulo(TITULOS["B2-2"], rt=0.6, extra=(vy.al.animate(run_time=0.5).set_value(1.0),))
        self.pena(lvy, *l123, ritmo=0.35)''')
rep('self.fim_ancora("12_B2-2_matriz3", keep=(cd, self.leg))', 'self.fim_ancora("12_B2-2_matriz3", keep=(cd, self.leg, self.vy, *self.vyl))')

# B2-5: gesto do puxão
a = s.index('        xm = float(self.cd.xs[1])')
b = s.index('        cad = Cadeia(3, 4.0, [0.0, 4.0, 0.0]')
s = s[:a] + '''        xm = float(self.cd.xs[1])
        self.fonte.pose([0.0, 0.0, 0.0], rt=0.3)
        self.wait(0.3)
        fant = DashedVMobject(Circle(radius=0.13).move_to(P3(xm, YF + 0.72)), num_dashes=14).set_stroke(X, 1.6, 0.9)
        puxa = SetaF((xm + 0.45, YF), (xm + 0.45, YF + 0.05), X, w=3.2, ponta=0.2, larg=0.17)
        tpx = txt("PUXA 4 cm", 12.0, X, up=False)
        tpx.move_to(P3(0, YF - 0.3)).align_to(P3(xm + 0.33, 0), RIGHT)      # à esquerda da seta, abaixo da linha do fio, longe da conta 3
        tpx._mini_cartao = True
        tpx._coluna = False
        tt0 = self.tc()
        self.fonte.poe(lambda: np.array([0.0, 4.0 * suave((self.tc() - tt0) / 1.5), 0.0]), 0.0)
        puxa.add_updater(lambda m: m.poe((xm + 0.45, YF), (xm + 0.45, YF + 0.05 + 0.67 * suave((self.tc() - tt0) / 1.5))))
        self.add(puxa)
        self.play(Create(fant), run_time=0.4)
        self.pena(tpx, ritmo=0.35)
        self.wait(1.1 + 0.5)          # termina de subir (1,5 s) e fica 0,5 s parada no alto
        puxa.clear_updaters()
        puxa.poe((xm + 0.45, YF), (xm + 0.45, YF + 0.72))
        # a soltura: seta e rótulo saem; o fantasma fica como legenda `t = 0` a 35 %
        t0l = txt("t = 0", 12.0, X, up=False)
        t0l._mini_cartao = True
        t0l._coluna = False
        t0l.move_to(P3(0, YF + 0.72)).align_to(P3(xm + 0.26, 0), LEFT)
        t0l.set_opacity(0.35)
        self.play(FadeOut(puxa), FadeOut(tpx), fant.animate.set_stroke(X, 1.6, 0.35), run_time=0.3)
        self.remove(puxa, tpx)
        self.pena(t0l, ritmo=0.3)
        t0l.set_opacity(0.35)
''' + s[b:]
open(p, 'w', encoding='utf-8').write(s)
print('ok')
