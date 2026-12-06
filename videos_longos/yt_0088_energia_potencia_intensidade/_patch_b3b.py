s = open('sec_b3.py', encoding='utf-8').read()
s = s.replace('''        self.play(Create(meia), run_time=0.8)
        self.rotulos(rme, ritmo=0.5)
''', '''        self.play(Create(meia), run_time=0.8)
''')
s = s.replace('rv = rot_m([("0{,}0493\\,\\mathrm{J}", WH)], -0.50, (ya + yb) / 2 - 0.05, size=22, ha="right")',
              'rv = rot_m([("0{,}0493\\,\\mathrm{J}", WH)], -0.30, yb + 0.28, size=22, ha="right")')
s = s.replace('-3.4, 2.82, size=20, ha="left")', '-4.0, 2.82, size=18, ha="left")')
s = s.replace('poe_em(rb, xb, BB - 0.38, "center") if nome != "ORIG" else rb.move_to(P3(xb, BB - 0.30))',
              'poe_em(rb, xb, BB - 0.34, "center") if nome != "ORIG" else rb.move_to(P3(xb, BB - 0.26))')
s = s.replace('''        poe_em(L2b, L2a.get_right()[0] + 0.25, _base_y(L2a), "left")
''', '''        poe_em(L2b, L2a.get_right()[0] + 0.25, _base_y(L2a), "left")
        col.anexa(L2a, L2b)
''')
open('sec_b3.py', 'w', encoding='utf-8').write(s)
a = open('a88.py', encoding='utf-8').read()
a = a.replace('''    def limpa(self, rt=0.4):
        if self.items:
            self.c.sai(*self.items, rt=rt)
        self.items = []''', '''    def limpa(self, rt=0.4):
        todos = list(self.items) + [a for it in self.items for a in self.anexos.get(id(it), [])]
        if todos:
            self.c.sai(*todos, rt=rt)
        self.items, self.anexos = [], {}''')
open('a88.py', 'w', encoding='utf-8').write(a)
print('ok')
