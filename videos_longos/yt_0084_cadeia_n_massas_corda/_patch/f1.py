p = 'sec_b2.py'
s = open(p, encoding='utf-8').read()


def rep(a, b):
    global s
    assert a in s, a[:60]
    s = s.replace(a, b, 1)


rep('poe_em(val1, COLX, 2.5, "left")', 'poe_em(val1, COLX, 3.05, "left")')
rep('ldy = rot([("y_j-y_{j-1}", X)], zx[1] + 0.14, (zy[0] + zy[1]) / 2, size=26, ha="left")',
    'ldy = rot([("y_j-y_{j-1}", X)], zx[1] + 0.14, zy[0] + 0.2, size=26, ha="left")')
rep('''        self.marca("11_B2-1_forca_tensao")
''', '''        self.marca("11_B2-1_forca_tensao")
        self.wait(1 / FPS)
''')
open(p, 'w', encoding='utf-8').write(s)
