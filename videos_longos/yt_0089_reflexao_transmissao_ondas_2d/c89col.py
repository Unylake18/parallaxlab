"""yt_0089 · coluna com rolagem, peças de notação e helpers de escrita do vídeo."""
from c89 import *  # noqa: F401,F403
from c89 import _casa, _base_y  # noqa: F401

# ── peças de notação (cores do §3 da proposta) ──
Ai, Ar, At = ("A_i", X), ("A_r", XR), ("A_t", XT)
Z_, Z1, Z2 = ("Z", ZC), ("Z_1", ZC), ("Z_2", ZC)
k1_, k2_, kk_ = ("k_1", LIM), ("k_2", LIM), ("k", LIM)
om_ = (r"\omega", VEL)
FT = ("F_T", FC)
Fmao = (r"F_{\mathrm{m\tilde{a}o}}", FC)
vy_ = ("v_y", VEL)
vv_ = ("v", VEL)
mu_ = (r"\mu", MAS)
yy_ = ("y", X)
la1, la2, la_ = (r"\lambda_1", LIM), (r"\lambda_2", LIM), (r"\lambda", LIM)
th1, th2, th1p, th_ = (r"\theta_1", ANG), (r"\theta_2", ANG), (r"\theta'_1", ANG), (r"\theta", ANG)
II = ("I", CI)
PP = ("P", CI)
Pbar = (r"\bar{P}", CI)
DR = (r"\Delta r", GEO)
rr_ = ("r", GEO)
D = r"\partial"


def dydx(i="", sfx=""):
    return [(D, WH), ("y" + (f"_{i}" if i else ""), X), ("/" + D + " x" + sfx, WH)]


def dydt(sfx=""):
    return [(D, VEL), ("y", X), ("/" + D + " t" + sfx, VEL)]


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


class Col:
    """Coluna em x = 0,6 com posições ys; cheia, rola (as de cima saem inteiras, as outras sobem)."""

    def __init__(self, cena, ys, x=COLX):
        self.c, self.ys, self.x, self.items = cena, list(ys), x, []

    def prox(self):
        return self.ys[len(self.items)] if len(self.items) < len(self.ys) else None

    def rola(self, ficar, rt=0.5):
        if len(self.items) <= ficar:
            return
        sai_ = self.items[:len(self.items) - ficar]
        resto = self.items[len(self.items) - ficar:]
        for m in sai_:
            for x_ in m.get_family():
                x_.clear_updaters()
        dy = self.ys[0] - self.ys[len(sai_)]
        na_cena = [m for m in resto if m in self.c.mobjects]
        for m in resto:
            if m not in na_cena:
                m.shift(UP * dy)
        vis = [m for m in sai_ if m in self.c.mobjects]
        if vis or na_cena:
            self.c.play(*[FadeOut(m) for m in vis], *[m.animate.shift(UP * dy) for m in na_cena], run_time=rt)
        self.c.remove(*sai_)
        self.items = resto

    def poe(self, m):
        if len(self.items) >= len(self.ys):
            self.rola(len(self.ys) - 1)
        poe(m, self.ys[len(self.items)], self.x)
        self.items.append(m)
        return m

    def lin(self, pares):
        return self.poe(linha(pares))

    def escreve(self, *ms, rmax=2.4, reserva=0.15):
        r = self.c.ritmo_ate(*ms, reserva=reserva, rmax=rmax)
        for m in ms:
            if m not in self.items:
                self.poe(m)
            self.c.pena(m, ritmo=r)
        return ms[-1]

    def todos(self):
        return list(self.items)


def gm_copia(self, nome, A, B, rt=1.2):
    """Glyph map automático (pares por forma) de uma linha para a seguinte, mantendo a de cima."""
    return self.gmA(nome, A, B, rt=rt, copia=True)


Base.gm_copia = gm_copia


def riscos(self, m, grupos, rt=0.5):
    """Riscos vermelhos sobre grupos de glifos (índices) de m; devolve os riscos (ficam na tela)."""
    rs = [risco(m, g) for g in grupos]
    self.play(*[Create(r) for r in rs], run_time=rt)
    return rs


Base.riscos = riscos


def idx_partes(pares, *ks):
    """Índices de glifos das partes ks de uma lista de pares (para Fm)."""
    out = []
    for k in ks:
        out += ii(pares, k)
    return out
