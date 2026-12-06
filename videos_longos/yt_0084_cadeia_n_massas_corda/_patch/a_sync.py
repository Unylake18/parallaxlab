def patch(p, pares):
    s = open(p, encoding='utf-8').read()
    for a, b in pares:
        assert a in s, (p, a[:60])
        s = s.replace(a, b, 1)
    open(p, 'w', encoding='utf-8').write(s)


patch('k84.py', [('''    def titulo(self, s, rt=0.45, up=True, extra=()):
        novo = self._canto(txt(s, 20.5, color=WH, bold=True, up=up), 3.75)''', '''    def titulo(self, s, rt=0.45, up=True, extra=()):
        # com a voz real, o 1º gatilho às vezes cai logo depois do começo da âncora: o título encurta para não atrasá-lo
        if self._aid is not None and self._ib == 0 and ANC[self._aid]["gatilhos"]:
            rt = min(rt, max(0.2, self.tb(0) - self.t - 0.05))
        novo = self._canto(txt(s, 20.5, color=WH, bold=True, up=up), 3.75)''')])
patch('sec_h.py', [('self.ate_t(self.tb() - 3.1)\n        troca(7, 3)', 'self.ate_t(self.tb() - 6.4)\n        troca(7, 3)'),
                   ('self.ate_t(self.tb() - 3.4)\n        troca(47, 5)', 'self.ate_t(self.tb() - 4.6)\n        troca(47, 5)')])
patch('sec_b2.py', [('''        self.fonte.pose([0.0, 0.0, 0.0], rt=0.3)
        self.wait(0.3)
        fant =''', '''        fant ='''),
                    ('''        self.fonte.poe(lambda: np.array([0.0, 4.0 * suave((self.tc() - tt0) / 1.5), 0.0]), 0.0)''', '''        self.fonte.poe(lambda: np.array([0.0, 4.0 * suave((self.tc() - tt0) / 1.5), 0.0]), 0.3)'''),
                    ('''        self.wait(1.1 + 0.5)          # termina de subir (1,5 s) e fica 0,5 s parada no alto''', '''        self.wait(max(0.1, 2.0 - (self.tc() - tt0)))          # termina de subir (1,5 s) e fica 0,5 s parada no alto'''),
                    ('''        self.play(FadeOut(puxa), FadeOut(tpx), fant.animate.set_stroke(X, 1.6, 0.35), run_time=0.3)
        self.remove(puxa, tpx)
        self.pena(t0l, ritmo=0.3)''', '''        self.pena(t0l, ritmo=0.25, extra=(FadeOut(puxa), FadeOut(tpx), fant.animate.set_stroke(X, 1.6, 0.35)))
        self.remove(puxa, tpx)''')])
patch('sec_b4.py', [('self.play(sn.s.animate(rate_func=linear).set_value(1.0), run_time=1.0)\n        # Gatilho 0 (B4-2.1)', 'self.play(sn.s.animate(rate_func=linear).set_value(1.0), run_time=0.6)\n        # Gatilho 0 (B4-2.1)'),
                    ('a47.tracar(rt=1.6),\n                  rt_.nc.animate(rate_func=linear).set_value(rt_.nfim), run_time=1.6)', 'a47.tracar(rt=1.1),\n                  rt_.nc.animate(rate_func=linear).set_value(rt_.nfim), run_time=1.1)')])
print('ok')
