p = 'sec_b4.py'
s = open(p, encoding='utf-8').read()


def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)


# B4-1: o painel já nasce com o arco N = 3 (o mesmo do fim do B3-4, a 30 %)
rep('''        self.pw = fim_painel()
        self.add(self.pw)
        self.persiste(self.pw)''', '''        self.pw = fim_painel()
        self.add(self.pw)
        self.persiste(self.pw)
        a3 = ArcoWN(3, 4.0, VEL, w=3.0)          # o arco N = 3 do B3-4, já inteiro, a 30 % de opacidade
        a3.nc.set_value(a3.nfim)
        a3.al.set_value(0.3)
        self.add(a3)
        self.persiste(a3)
        self.a3 = a3''')
rep('''        a3 = ArcoWN(3, 4.0, VEL, w=3.0)
        self.add(a3)
        self.arcos[3] = a3
        self.play(a3.tracar(rt=1.6), run_time=1.6)
        self.pena(rw, rw2, ritmo=0.35)''', '''        self.arcos[3] = self.a3
        self.pena(rw, rw2, ritmo=0.35)''')
# B4-4: eixos e curva no mesmo gesto
rep('''        self.titulo(TITULOS["B4-4"], rt=0.6, extra=(Transform(cg, cm), *E(pw.grade, pw[1], *[m for m in pw[4] if not hasattr(m, "_txt")], ritmo=0.3)))
        self.remove(cg)
        self.add(cm)
        self.pena(pw[2], pw[3], *[m for m in pw[4] if hasattr(m, "_txt")], ritmo=0.3)
        self.add(pw)
        self.play(a47.tracar(rt=1.4), rt_.nc.animate(rate_func=linear).set_value(rt_.nfim), run_time=1.4)''', '''        self.titulo(TITULOS["B4-4"], rt=0.6, extra=(Transform(cg, cm),))
        self.remove(cg)
        self.add(cm)
        self.play(*E(pw.grade, pw[1], *[m for m in pw[4] if not hasattr(m, "_txt")], ritmo=0.3), a47.tracar(rt=1.6),
                  rt_.nc.animate(rate_func=linear).set_value(rt_.nfim), run_time=1.6)
        self.pena(pw[2], pw[3], *[m for m in pw[4] if hasattr(m, "_txt")], ritmo=0.3)
        self.add(pw)''')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
