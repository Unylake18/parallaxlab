"""yt_0078 · v4 · auxiliares do lote PB2/PB3: números do eixo t abaixo da região das curvas, com halo e na frente."""
from v3util import *  # noqa: F401,F403


def ticks_v4(ox, oy, vals, sx, extra=0.24, **kw):
    """ticks_eixo com os números descidos `extra` u (centro a ≈ 0,52 u do eixo) para as tracejadas da envoltória e as
    curvas não passarem sobre eles; halo escuro (já no kit) e z-index alto para o halo cobrir o que cruzar."""
    g = ticks_eixo(ox, oy, vals, sx, **kw)
    for m in g:
        if hasattr(m, "_txt"):
            m.shift(DOWN * extra).set_z_index(12)
    return g
