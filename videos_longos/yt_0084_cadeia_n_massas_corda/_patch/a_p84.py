p = 'p84.py'
s = open(p, encoding='utf-8').read()


def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)


# Corda com deslocamento horizontal animável dx (palco centralizado que desliza para a esquerda)
rep('''        self.dy = ValueTracker(0.0)
        self.nc = ValueTracker(float(N))
        self.sup = VGroup()''', '''        self.dy = ValueTracker(0.0)
        self.dx = ValueTracker(0.0)         # deslocamento horizontal (palco que desliza)
        self._dxa = 0.0
        self.nc = ValueTracker(float(N))
        self.sup = VGroup()''')
rep('''        a0, dy = self.al.get_value(), self.dy.get_value()
        a = a0 * self.alc.get_value()
        ys = self.alturas() + self.yf + dy
        nc = self.nc.get_value()
        xs_f = [self.x0] + list(self.xs) + [self.x1]''', '''        a0, dy = self.al.get_value(), self.dy.get_value()
        dx = self.dx.get_value()
        if abs(dx - self._dxa) > 1e-9:
            dd = dx - self._dxa
            self.sup.shift(RIGHT * dd)
            self.eq.shift(RIGHT * dd)
            self.leg.shift(RIGHT * dd)
            self._dxa = dx
        a = a0 * self.alc.get_value()
        ys = self.alturas() + self.yf + dy
        nc = self.nc.get_value()
        xs_f = [self.x0 + dx] + list(self.xs + dx) + [self.x1 + dx]''')
rep('''            c.move_to(P3(self.xs[i], ys[i]))
            c.set_fill(CONTA, vis).set_stroke(MAS, opacity=vis)
            if i < len(self.brilhos):
                self.brilhos[i].move_arc_center_to(P3(self.xs[i], ys[i]))''', '''            c.move_to(P3(self.xs[i] + dx, ys[i]))
            c.set_fill(CONTA, vis).set_stroke(MAS, opacity=vis)
            if i < len(self.brilhos):
                self.brilhos[i].move_arc_center_to(P3(self.xs[i] + dx, ys[i]))''')
# SenoCorda acompanha dx
rep('''        xs = cd.x0 + (cd.x1 - cd.x0) * u
        ys = cd.yf + cd.dy.get_value() + amp * np.sin(self.n * np.pi * u)''', '''        xs = cd.x0 + cd.dx.get_value() + (cd.x1 - cd.x0) * u
        ys = cd.yf + cd.dy.get_value() + amp * np.sin(self.n * np.pi * u)''')
rep('''            self.set_points_as_corners([P3(cd.x0, cd.yf), P3(cd.x0 + 1e-4, cd.yf)]).set_stroke(opacity=0)''', '''            self.set_points_as_corners([P3(cd.x0 + cd.dx.get_value(), cd.yf), P3(cd.x0 + cd.dx.get_value() + 1e-4, cd.yf)]).set_stroke(opacity=0)''')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
