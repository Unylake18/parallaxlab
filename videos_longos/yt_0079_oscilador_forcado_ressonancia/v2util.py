"""yt_0079 · v2 · utilitários dos lotes PB2/PB3: emenda sem sobreposição e relógio relativo (cursor t)."""
from k79 import *  # noqa: F401,F403


class Rel:
    """τ físico = base + (tc − t0)·taxa, limitado a [0, tmax]. Liga/para/reinicia no relógio do lote.
    Serve ao cursor t das curvas e à bancada (mesmo τ nos dois: curva e bloco andam juntos)."""

    def __init__(self, cena, taxa=1.0, tmax=math.inf):
        self.c, self.taxa, self.tmax = cena, taxa, tmax
        self.t0, self.base = None, 0.0

    def liga(self, taxa=None, de=0.0):
        if taxa is not None:
            self.taxa = taxa
        self.t0, self.base = self.c.tc(), de
        return self

    def para(self):
        self.base, self.t0 = self.tau(), None

    def tau(self):
        t = self.base + ((self.c.tc() - self.t0) * self.taxa if self.t0 is not None else 0.0)
        return min(self.tmax, max(0.0, t))

    __call__ = tau


def sai_cena(self, antes=0.45, rt=0.4):
    """Emenda v2: o que sai, sai INTEIRO (FadeOut) no fim da âncora velha; só depois a nova começa a entrar."""
    self._fecha(antes=antes)
    sai = self.snap()
    for m in sai:
        for x in m.get_family():
            x.clear_updaters()
    velhos = [a for a in self.aps if a.al.get_value() > 0]
    anims = [FadeOut(m) for m in sai] + [a.some() for a in velhos]
    if anims:
        self.play(*anims, run_time=rt)
    self.remove(*sai)
    for a in velhos:
        a.tira()


def entra_cena(self, tit, extra=(), rt=0.65):
    """Título novo na caneta + entradas do novo palco (nada do palco velho resta na tela)."""
    self.titulo(tit, rt=rt, extra=extra)
