"""yt_0078 · v3 · Percurso: valor que anda por segmentos no RELÓGIO do lote (tc()), em updaters.
Robusto contra o run_time do Manim: o valor depende só de tc(), então roda junto com qualquer caneta/wait.
  p = Percurso(cena, v0, lin=False)       # lin=True → interpolação linear (quadros do Three.js); False → suave
  p.vai(v, dur)                           # encadeia: começa quando o anterior termina (ou agora, se já terminou)
  p.espera(dur)                           # segura o valor
  p()                                     # valor no instante tc()
  p.reset(v)                              # volta a v e apaga os segmentos
"""
import math


def _suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


class Percurso:
    def __init__(self, cena, v0=0.0, lin=False):
        self.c, self.v0, self.lin = cena, float(v0), lin
        self.segs = []          # (t0, t1, va, vb)

    def reset(self, v=0.0):
        self.v0, self.segs = float(v), []
        return self

    def t_fim(self):
        return self.segs[-1][1] if self.segs else -math.inf

    def v_fim(self):
        return self.segs[-1][3] if self.segs else self.v0

    def vai(self, v, dur, t0=None, lin=None):
        t0 = max(self.c.tc() if t0 is None else t0, self.t_fim())
        self.segs.append((t0, t0 + dur, self.v_fim(), float(v), self.lin if lin is None else lin))
        return self

    def espera(self, dur):
        t0 = max(self.c.tc(), self.t_fim())
        self.segs.append((t0, t0 + dur, self.v_fim(), self.v_fim(), True))
        return self

    def em(self, t):
        v = self.v0
        for t0, t1, va, vb, lin in self.segs:
            if t < t0:
                return v
            if t <= t1:
                u = (t - t0) / max(1e-9, t1 - t0)
                return va + (vb - va) * (u if lin else _suave(u))
            v = vb
        return v

    def __call__(self):
        return self.em(self.c.tc())


def pena_em(cena, ms, t, extra=()):
    """Caneta que ocupa exatamente t segundos (todas as peças juntas)."""
    from k78 import caneta
    ms = list(ms)
    tot = max(caneta(m).tot for m in ms)
    for m in ms:
        m._em_caneta = False
    cena.pena(*ms, ritmo=max(0.05, t / tot), extra=extra)
