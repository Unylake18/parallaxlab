s = open('sec_s.py', encoding='utf-8').read()
a = s.index('        fr3 = lambda')
b = s.index('        med3 = Medidor')
s = s[:a] + '''        def fr3():
            t = self.tc()
            e = PMAXV / 2 * t - PMAXV / (4 * math.pi) * math.sin(2 * math.pi * t)
            return (e % (PMAXV * 8)) / (PMAXV * 8)
''' + s[b:]
s = s.replace('''        self.play(FadeOut(self.h2), run_time=0.01) if self.h2 is not None else None
        self.h2 = None
''', '''        if self.h2 is not None:
            velho = self.h2
            self.play(FadeOut(velho), run_time=0.3)
            self.remove(velho)
            self.h2 = None
''')
open('sec_s.py', 'w', encoding='utf-8').write(s)
