s = open('sec_b4.py', encoding='utf-8').read()
s = s.replace('''        self.add(antes)
        self.play(amp.animate(rate_func=smooth).set_value(0.1), caneta(pend_txt(L5), ritmo=1.0), run_time=2.2)
        col._lugar(L5) if False else None
        self._reg_pena(L5)''', '''        self.add(antes)
        col._lugar(L5)
        self.play(amp.animate(rate_func=smooth).set_value(0.1), caneta(pend_txt(L5), ritmo=1.0), run_time=2.2)
        self._reg_pena(L5)''')
s = s.replace('''        mao.add_updater(lambda m: m.shift(P3(-7.0 - 0.0, float(fio.y(np.array([0.0]))[0])) - P3(m[2].get_end()[0], m[2].get_end()[1], 0)))''',
              '''        mao.add_updater(lambda m: m.shift(UP * (float(fio.y(np.array([0.0]))[0]) - m[0].get_center()[1])))''')
s = s.replace('rot=("",), w=0.2)', 'rot=(), w=0.2)')
open('sec_b4.py', 'w', encoding='utf-8').write(s)
