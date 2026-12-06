"""yt_0087 · helpers de cena genéricos copiados do p84 (C87: escs, ritmo_ate, fim_ancora, glyph map e voo automáticos)."""
from k87 import *  # noqa: F401,F403
from k87 import _nglifos, _base_y, _assin, _Caneta  # noqa: F401
class C87(Base):
    """Cena do yt_0087 com os helpers de lote."""

    def escs(self, *ms, reserva=0.15, rmin=0.35, rmax=2.4):
        """Escreve várias linhas do MESMO gatilho em sequência, dividindo a folga até o próximo gatilho."""
        tot = sum(caneta(m).tot for m in ms)
        for m in ms:
            m._em_caneta = False
        if self._ib >= len(ANC[self._aid]["gatilhos"]):
            reserva = max(reserva, 1.8)
        folga = self.tb() - self.t - reserva - 0.05 * len(ms)
        r = min(rmax, max(rmin, folga / max(tot, 1e-3)))
        for m in ms:
            self.pena(m, ritmo=r)

    def ritmo_ate(self, *ms, reserva=0.15, rmin=0.35, rmax=2.4, extra_t=0.0):
        tot = sum(caneta(m).tot for m in ms)
        for m in ms:
            m._em_caneta = False
        if self._ib >= len(ANC[self._aid]["gatilhos"]):
            reserva = max(reserva, 1.8)
        folga = self.tb() - self.t - reserva - extra_t
        return min(rmax, max(rmin, folga / max(tot, 1e-3)))

    def palco(self, nome, t_eixos, t_curva, pag, taumax):
        print(f"[palco] {self._aid} {nome} eixos {t_eixos:.2f} curva {t_curva:.2f} pag {pag:.1f} taumax {taumax:.1f}")

    def fim_ancora(self, alvo, keep=(), antes=0.45, rt=0.4, marca_antes=1.0):
        self.ate_t(self.alvo / FPS - marca_antes)
        self.marca(alvo)
        self.fecha_ancora(keep=keep, antes=antes, rt=rt)

    def gmA(self, nome, A, B, rt=1.15, copia=False, extra=()):
        """Glyph map automático (pares por forma de glifo, na ordem da esquerda para a direita)."""
        return self.gm(nome, A, B, pares_auto(A, B), rt=rt, copia=copia, extra=extra)

    def voaA(self, F, srcs, ritmo=None, rt_voo=0.85, nota="", faixa=None):
        """Escreve F na caneta; os glifos que existem nos mobjects de srcs voam de lá (TransformFromCopy)."""
        voos = []
        usados = set()
        for src in srcs:
            for sg, j in pares_voo(src, F, usados, faixa):
                voos.append((sg, [j]))
                usados.add(j)
        r = ritmo if ritmo is not None else min(1.6, self.ritmo_ate(F, extra_t=0.9))
        return self.escreve(F, voos=voos, ritmo=r, rt_voo=rt_voo, nota=nota)

    def marca_texto(self, *ms):
        for m in ms:
            m._coluna = False
        return ms


# ═══════════════ glyph map e voo automáticos (forma de glifo) ═══════════════
def _gl(m):
    return list(m[0]) if isinstance(m, MathTex) else [g for g in m.family_members_with_points() if isinstance(g, VMobject)]


def _rank(gs):
    xs = [g.get_center()[0] for g in gs]
    if not xs:
        return []
    a, b = min(xs), max(xs)
    return [(x - a) / max(b - a, 1e-6) for x in xs]


def _igual(sa, sb, tol=0.045):
    na, a = sa
    nb, b = sb
    return na == nb and a is not None and b is not None and a.shape == b.shape and float(np.abs(a - b).max()) < tol


def pares_auto(A, B, tol=0.045):
    """Pares ([i_A], [j_B]) por glifo de mesma forma; entre candidatos, o de posição relativa mais próxima."""
    ga, gb = _gl(A), _gl(B)
    sa, sb = [_assin(g) for g in ga], [_assin(g) for g in gb]
    ra, rb = _rank(ga), _rank(gb)
    usados, pares = set(), []
    for j in sorted(range(len(gb)), key=lambda j: rb[j]):
        best = None
        for i in range(len(ga)):
            if i in usados or not _igual(sa[i], sb[j], tol):
                continue
            d = abs(ra[i] - rb[j])
            if best is None or d < best[0]:
                best = (d, i)
        if best is not None:
            usados.add(best[1])
            pares.append(([best[1]], [j]))
    return pares


def pares_voo(src, F, usados=(), faixa=None, tol=0.045):
    """[(glifo de src, índice em F)]: cada glifo de src acha o 1º glifo livre de mesma forma em F (dentro de faixa)."""
    gs, gf = _gl(src), _gl(F)
    ss, sf = [_assin(g) for g in gs], [_assin(g) for g in gf]
    rng = range(len(gf)) if faixa is None else range(*faixa)
    livres = [j for j in rng if j not in usados]
    out = []
    for i in sorted(range(len(gs)), key=lambda i: gs[i].get_center()[0]):
        for j in livres:
            if _igual(ss[i], sf[j], tol):
                out.append((gs[i], j))
                livres.remove(j)
                break
    return out


# ═══════════════ matrizes (MathTex de string única, colchetes brancos) ═══════════════
REG_MK = ((r"\mathbf{M}", MAS), (r"\mathbf{K}", KM), ("m", MAS), ("k", KM), (r"\kappa", KM), (r"\omega", VEL),
          (r"\mathbf{v}", X), (r"\mathbf{x}", X), (r"\mathbf{y}", X), (r"\mu", MAS))

def poe_xy(m, x, y, ha="left"):
    return poe_em(m, x, y, ha)


# ═══════════════ cores por forma dentro de uma peça do Fm; matrizes de Manim ═══════════════
def CP(tex, regras=(), seqs=(), base=WH):
    r"""Peça (tex, [cores]) para o Fm: cores de cada glifo pela forma (útil para \frac e \sqrt numa peça só)."""
    m = Fx(tex, [(s, c, None) for s, c in regras], seqs=seqs, base=base)
    return (tex, [ManimColor(g.get_fill_color()).to_hex() for g in m[0]])


def Mtx(linhas, cores=None, br="[", size=M_COL, hb=0.78, vb=0.46, cor_br=WH):
    """Matriz (Manim Matrix) com entradas MathTex no tamanho da coluna; br = "[" (colchetes) ou "|" (determinante)."""
    lb, rb = (r"[", r"]") if br == "[" else (r"|", r"|")
    m = Matrix(linhas, left_bracket=lb, right_bracket=rb, h_buff=hb, v_buff=vb, bracket_h_buff=0.16, bracket_v_buff=0.1,
               element_to_mobject_config={"font_size": size}, element_alignment_corner=ORIGIN)
    for i, e in enumerate(m.get_entries()):
        r, c = divmod(i, len(linhas[0]))
        cor = cores[r][c] if cores else WH
        e.set_fill(cor, 1).set_stroke(width=0)
    for b in m.get_brackets():
        b.set_fill(cor_br, 1).set_stroke(width=0)
    return m


def fila(partes, y, x=COLX, gap=0.14, tex=""):
    """Linha da coluna com matriz: peças lado a lado, centros na mesma altura (y = centro), começa em x."""
    g = VGroup(*partes)
    g.arrange(RIGHT, buff=gap, center=True)
    for p_ in partes:
        p_.set_y(0)
    g.shift(RIGHT * (x - g.get_left()[0]) + UP * y)
    g._tex = tex
    g._fs = M_COL
    g._w0 = g.width
    g._caneta, g._esc, g._em_caneta = True, False, False
    return g


def caixa_de(ms, pad=0.07):
    g = VGroup(*ms)
    return g.get_left()[0] - pad, g.get_bottom()[1] - pad, g.get_right()[0] + pad, g.get_top()[1] + pad


# ═══════════════ ponto P do plano de configuração (B1-2 a B1-4) ═══════════════
