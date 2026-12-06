p = 'sec_a.py'
s = open(p, encoding='utf-8').read()


def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)


rep('''        self.play(DrawBorderThenFill(card), *sai_h2, run_time=0.8)
        if self.h2 is not None:
            self.remove(self.h2)
            self.h2 = None
        self.play(Create(sm[0]), run_time=0.3)
        self.pena(sm[1], tt, ritmo=0.35)''', '''        # cartão e selo nascem JUNTO com o primeiro texto (nenhuma moldura vazia)
        self.pena(sm[1], tt, ritmo=0.3, extra=(DrawBorderThenFill(card), Create(sm[0]), *sai_h2))
        if self.h2 is not None:
            self.remove(self.h2)
            self.h2 = None''')
rep('''        self.play(Create(ses[0]), run_time=0.4)
        self.pena(ses[1], ritmo=0.35)
        self.esc(q, reserva=3.2)''', '''        self.pena(ses[1], ritmo=0.3, extra=(Create(ses[0]),))            # o selo nasce junto com o texto
        self.esc(q, reserva=3.2)''')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
