r"""yt_0077 · extensão do kit para os integradores: marcação «C|tex»/‹TEXTO› do gerador dos alvos, coluna por âncora, cartão DADOS,
círculo de referência, primitivas na geometria do qa21e1.py, ciclos periódicos em quadros inteiros e objetos da camada Three.js."""
import itertools
import re

from k77 import *  # noqa: F401,F403
from k77 import _assin, _base_y, _nglifos, _sig  # noqa: F401
import k77

TXT = json.loads((AQUI / "textos.json").read_text(encoding="utf-8"))
COR = {"X": X, "X1": X1, "X2": X2, "V": VEL, "A": ACC, "F": FC, "K": KM, "M": MAS, "P": ANG, "KC": KC, "U": UPOT, "G": GEO, "W": WH, "T": TURQ, "D": DIM}
UNI = re.compile(r"\\,((?:rad|kg|cm|Hz|ms|N|m|s|J|g|u|C)(?:/(?:rad|kg|cm|Hz|N|m|s|J|g|u|C))?(?:\^\{?-?\d\}?)?)(?![A-Za-z])")
TOK = re.compile(r"«(\w+)\|(.*?)»|‹(?:(\w+)\|)?(.*?)›")
PANEL = "#0B2A36"
KS = 30.0 / 27            # font_size do MathTex por ponto do alvo
LW = 1.3                  # stroke_width por ponto de linha do alvo
PI2 = 2 * math.pi


def ESP(t):
    t = re.sub(r"(\\[A-Za-z]+) (?=[A-Za-z0-9])", r"\1{}", t).replace(":", "{:}\\;")
    t = re.sub(r"(\\mathrm\{(?:sen|tg)\}(?:\^2)?)(?=[0-9A-Za-z]|$)", r"\1\\,", t)
    t = UNI.sub(lambda m: "\\,\\mathrm{" + m.group(1) + "}", re.sub(r"(?<!\\) ", r"\\ ", t).replace("°", "^{\\circ}"))
    return t.replace("\\frac", "\\tfrac").replace("\\int_", "\\textstyle\\int_")


def marc(s):
    """marcação do alvo → pares [(tex, cor)] do kit ('@' = palavra); raiz que atravessa cores vira (\\sqrt{…}, [cores])."""
    while True:
        j = s.find("\\sqrt{")
        if j < 0:
            break
        dep, k = 0, j + 5
        for k in range(j + 5, len(s)):
            dep += (s[k] == "{") - (s[k] == "}")
            if dep == 0:
                break
        inner = s[j + 6:k]
        if "«" not in inner and "‹" not in inner:
            s = s[:j] + "\\SQRT{" + inner.replace("\\sqrt{", "\\SQRT{") + "}" + s[k + 1:]
            continue
        s = s[:j] + "⟦" + inner + "⟧" + s[k + 1:]
    s = s.replace("\\SQRT{", "\\sqrt{")
    parts, i = [], 0
    for m in TOK.finditer(s):
        if m.start() > i:
            parts.append((ESP(s[i:m.start()]), WH))
        parts.append((ESP(m.group(2)), COR[m.group(1)]) if m.group(1) else ("@" + m.group(4), COR[m.group(3)] if m.group(3) else WH))
        i = m.end()
    if i < len(s):
        parts.append((ESP(s[i:]), WH))
    out, pilha = [], None
    for tex, c in parts:
        for pc_ in ([tex] if tex.startswith("@") else re.split(r"([⟦⟧])", tex)):
            if pc_ == "⟦":
                pilha = []
            elif pc_ == "⟧":
                cores = [WH, WH]
                for p, cc in pilha:
                    cores += [cc] * _nglifos(p, 30)
                out.append(("\\sqrt{" + " ".join(p for p, _ in pilha) + "}", cores))
                pilha = None
            elif pc_ and pc_.strip() and pc_ != "@":
                d_ = out if pilha is None else pilha
                if pc_[0] == "^" and d_ and "_" in str(d_[-1][0]):      # x₀²: o 2 vem depois do índice (cor e ordem dos glifos)
                    pc_ = "{}" + pc_
                (out if pilha is None else pilha).append((pc_, c))
    for i, (t, c) in enumerate(out):                  # raiz: confere a contagem (radical grande pode ter outro nº de glifos)
        if isinstance(c, list):
            n = _nglifos(t, 30)
            if n != len(c):
                print(f"[marc] raiz com {n} glifos, esperados {len(c)}: {t!r}")
                out[i] = (t, (c + [WH] * n)[:n])
    return out


def lin_m(s, size, caneta=True):
    """linha da marcação com o tamanho do alvo (pontos)."""
    return linha(marc(s), size=size * KS, tsize=size * 0.78 * 0.84, caneta=caneta)


def M(x, y, s, size=20, ha="left"):
    """rótulo (linha de base em y); s = marcação; ha = left/center/right."""
    return poe_em(lin_m(s, size, caneta=False), x, y, ha)


TMIN = 15.0


def T(x, y, s, cor=WH, size=20, ha="left", bold=True, minimo=TMIN):
    t = txt(s, max(minimo, size) * 0.84, cor, up=False, bold=True)
    t.move_to(P3(x, y))
    if ha == "left":
        t.align_to(P3(x, 0), LEFT)
    elif ha == "right":
        t.align_to(P3(x, 0), RIGHT)
    return t


def S(x0, y0, dx, dy, cor, lw=2.4, hl=0.3):
    return SetaF((x0, y0), (x0 + dx, y0 + dy), cor, w=lw * LW, ponta=0.08 + 0.2 * hl, larg=0.06 + 0.16 * hl)


def Ln(xs, ys, cor, lw=1.4, op=1.0):
    return pc(xs, ys, cor, lw * LW, op)


def Tr(x0, y0, x1, y1, cor=WH, lw=1.2, op=0.75):
    return tracejado((x0, y0), (x1, y1), cor, lw * LW, op, dash=0.07)


def Ci(x, y, R, cor=GEO, lw=1.2, op=0.8, dash=False):
    c = Circle(radius=R).set_stroke(cor, lw * LW, op).set_fill(opacity=0).move_to(P3(x, y))
    return DashedVMobject(c, num_dashes=max(10, int(R * 40))).set_stroke(cor, lw * LW, op) if dash else c


def Ar(x, y, R, a0, a1, cor=ANG, lw=2.0, op=1.0):
    d = a1 - a0
    return Arc(radius=R, start_angle=math.radians(a0), angle=math.radians(d if abs(d) > 0.05 else 0.05), arc_center=P3(x, y)).set_stroke(cor, lw * LW, op)


def Rt(x, y, w, h, cor, op=1.0):
    return Rectangle(width=w, height=max(h, 1e-4), stroke_width=0).set_fill(cor, op).move_to(P3(x, y))


def Bd(x, y, w, h, cor=MAS, lw=1.6, dash=False, op=1.0):
    r = RoundedRectangle(corner_radius=0.04, width=w, height=h).set_stroke(cor, lw * LW, op).set_fill(opacity=0).move_to(P3(x, y))
    return DashedVMobject(r, num_dashes=max(12, int((w + h) * 12))).set_stroke(cor, lw * LW, op) if dash else r


def Pt(x, y, cor=WH, r=0.06):
    return Dot(P3(x, y), radius=r, color=cor)


def Mais(x, y, r=0.1, cor=WH):
    return VGroup(Circle(radius=r).set_stroke(cor, 1.3 * LW).set_fill(opacity=0).move_to(P3(x, y)), seg((x - r, y), (x + r, y), cor, 1.5), seg((x, y - r), (x, y + r), cor, 1.5))


def Ch(x0, x1, y, cor, s=None, cima=True, size=22):
    d = 0.14 if cima else -0.14
    g = VGroup(Ln([x0, x0, x1, x1], [y - d, y, y, y - d], cor, 1.8), seg(((x0 + x1) / 2, y), ((x0 + x1) / 2, y + d * 0.8), cor, 2.3))
    if s:
        g.add(M((x0 + x1) / 2, y + (0.3 if cima else -0.55), s, size, "center"))
    return g


def Cv(x, y0, y1, cor, s=None, size=22, lado=-1, off=0.45):
    d = 0.14 * lado
    g = VGroup(Ln([x - d, x, x, x - d], [y0, y0, y1, y1], cor, 1.8), seg((x, (y0 + y1) / 2), (x + d * 0.8, (y0 + y1) / 2), cor, 2.3))
    if s:
        r = M(0, (y0 + y1) / 2 - 0.12, s, size, "center")
        r.move_to(P3(x + (0.24 + r.width / 2 if r.width > 0.5 else off) * lado, (y0 + y1) / 2))
        g.add(r)
    return g


def Marcas(y, xs, rots, size=16, cor=DIM):
    g = VGroup()
    for x, r in zip(xs, rots):
        g.add(seg((x, y - 0.08), (x, y + 0.08), cor, 1.8))
        if r:
            g.add(M(x, y - 0.42, r, size, "center"))
    return g


def Eixo2(ox, oy, x0, x1, y0, y1, rx=None, ry=None, cor=DIM):
    g = VGroup(seg((ox + x0, oy), (ox + x1, oy), cor, 2.0), S(ox + x1 - 0.05, oy, 0.22, 0, cor, 1.6, 0.25),
               seg((ox, oy + y0), (ox, oy + y1), cor, 2.0), S(ox, oy + y1 - 0.05, 0, 0.22, cor, 1.6, 0.25))
    if rx:
        g.add(M(ox + x1 + 0.35, oy - 0.12, rx, 20, "center"))
    if ry:
        g.add(M(ox + 0.15, oy + y1 + 0.15, ry, 19))
    return g


def caixa(x0, y0, x1, y1, borda=GEO, lw=1.2, fill=CARD, op=1.0, r=0.1):
    return RoundedRectangle(corner_radius=r, width=x1 - x0, height=y1 - y0).set_stroke(borda, lw * LW).set_fill(fill, op).move_to(P3((x0 + x1) / 2, (y0 + y1) / 2))


class Cartao(VGroup):
    """cartão DADOS: x −7,2…−0,6, y −3,55…−2,55; linhas na marcação (linhas = self.ls)."""

    def __init__(self, nome):
        super().__init__()
        ls = TXT[nome]["dados"]
        y1, y0 = -2.45, -3.55
        self.add(caixa(-7.2, y0, -0.6, y1, GEO, 1.0, PANEL, 0.85, 0.08), T(-7.02, y1 - 0.16, "DADOS", DIM, 10, minimo=13))
        self.ls = []
        n = len(ls)
        corpos = [lin_m(s, 20 if n == 1 else 18.5, caneta=False) for s in ls]
        k = min(1.0, 6.2 / max(c.width for c in corpos))
        for i, c in enumerate(corpos):
            c.scale(k)
            poe_em(c, -6.95, y1 - 0.62 if n == 1 else y1 - 0.55 - 0.39 * i)
            self.ls.append(c)
            self.add(c)
        print(f"[cartao] {nome} escala {k:.2f} fs {(20 if n == 1 else 18.5) * KS * k:.1f}")


class Coluna(list):
    """linhas da coluna de uma âncora; prefixo '#': moldura; '✓ '/'⚠ ': sinal no começo. Tamanho único por âncora (cabe até x = 7,55)."""

    def __init__(self, nome):
        d = TXT[nome]
        self.nome, self.mold = nome, {}
        tmp = []
        for i, s in enumerate(d["col"]):
            mold = s.startswith("#")
            s = s.lstrip("#")
            sinal = s[0] if s[:2] in ("✓ ", "⚠ ") else None
            c = lin_m(s[2:] if sinal else s, d["size"], caneta=False)
            tmp.append((c, sinal, mold, LIN[i]))
        k = min([1.0] + [(7.5 - COLX - (0.42 if sn else 0.0) - (0.06 if mo else 0)) / c.width for c, sn, mo, _ in tmp])
        for i, (c, sinal, mold, y) in enumerate(tmp):
            if k < 1:
                c.scale(k)
            poe(c, y, COLX + (0.42 if sinal else 0.0))
            g = VGroup(c)
            if sinal:
                g.add_to_back(check(COLX + 0.12, y, 19, TURQ if sinal == "✓" else ANG) if sinal == "✓"
                              else Text("⚠", font="Segoe UI Symbol", font_size=19).set_color(ANG).move_to(P3(COLX + 0.12, y)))
            g.corpo = c
            g._tex = c._tex if hasattr(c, "_tex") else ""
            g._fs, g._h0, g._off = d["size"] * KS * k, g.height, 0.0
            g._caneta, g._esc, g._em_caneta = True, False, False
            if mold:
                self.mold[i] = moldura(COLX - 0.14, y - 0.33, c.get_right()[0] + 0.14, y + 0.36)
                if c.get_top()[1] > y + 0.31 or c.get_bottom()[1] < y - 0.28:
                    self.mold[i] = moldura(COLX - 0.14, min(y - 0.33, c.get_bottom()[1] - 0.08), c.get_right()[0] + 0.14, max(y + 0.36, c.get_top()[1] + 0.08))
            self.append(g)
        print(f"[coluna] {nome} fs {d['size'] * KS * k:.2f} (alvo {d['size'] * KS:.2f}); direita máx {max(g.get_right()[0] for g in self):.3f}")


def acha(mob, tex, occ=0, aviso=True):
    """índices (em glifos(mob)) da ocorrência `occ` da sequência de glifos de `tex`, por forma."""
    ref = [_assin(g) for g in MathTex(ESP(tex), font_size=30)[0]]
    ref = [r for r in ref if r[0]]
    gs = [_assin(g) for g in glifos(mob)]

    def ig(a, b):
        return a[0] == b[0] and a[1].shape == b[1].shape and float(np.abs(a[1] - b[1]).max()) < 0.06
    hits = [i for i in range(len(gs) - len(ref) + 1) if all(ig(gs[i + j], ref[j]) for j in range(len(ref)))]
    if len(hits) > occ:
        return list(range(hits[occ], hits[occ] + len(ref)))
    if aviso:
        print(f"[acha] não achei {tex!r} (occ {occ}) em {getattr(mob, '_tex', '?')[:60]!r}")
    return []


def trecho(mob, tex, occ=0):
    g = glifos(mob)
    return VGroup(*[g[i] for i in acha(mob, tex, occ)])


def mapa(A, B):
    """mapa explícito de glifos A → B (maior subsequência comum de formas), em blocos contíguos: [([i…], [j…])]."""
    ga, gb = glifos(A), glifos(B)
    a, b = [_sig(g) for g in ga], [_sig(g) for g in gb]
    n, m = len(a), len(b)
    D = np.zeros((n + 1, m + 1), int)
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            D[i, j] = D[i + 1, j + 1] + 1 if a[i] == b[j] else max(D[i + 1, j], D[i, j + 1])
    i = j = 0
    out = []
    while i < n and j < m:
        if a[i] == b[j]:
            if out and out[-1][0][-1] == i - 1 and out[-1][1][-1] == j - 1:
                out[-1][0].append(i)
                out[-1][1].append(j)
            else:
                out.append(([i], [j]))
            i, j = i + 1, j + 1
        elif D[i + 1, j] >= D[i, j + 1]:
            i += 1
        else:
            j += 1
    return out


class Cic:
    """fase de período T (s) contada em quadros inteiros: o estado se repete exatamente a cada período (cache da camada 3D)."""

    def __init__(self, cena, T_, f0=0.0, on=True):
        self.c, self.T, self.f0, self.on = cena, T_, f0, on
        self.t0 = self._t()

    def _t(self):
        return round(self.c.tc() * FPS) / FPS

    def fase(self):
        return self.f0 + (PI2 * (self._t() - self.t0) / self.T if self.on else 0.0)

    def pausa(self, f=None):
        self.f0, self.on = (self.fase() if f is None else f), False

    def segue(self, f=None):
        self.f0 = self.fase() if f is None else f
        self.t0, self.on = self._t(), True


class Din(VGroup):
    """desenho refeito a cada quadro por f() com opacidade própria (al): nasce e some sem salto."""

    def __init__(self, f, al=0.0, z=None):
        super().__init__()
        self.f, self.al = f, ValueTracker(al)
        if z is not None:
            self.set_z_index(z)
        self._z = z
        self.refaz()
        self.add_updater(lambda m: m.refaz())

    def refaz(self):
        a = self.al.get_value()
        for o in self.submobjects:               # o Manim desenha a lista de móveis do início do play: o desenho velho tem de ficar sem pontos
            for x in o.get_family():
                x.points = np.zeros((0, 3))
        self.submobjects = []
        if a <= 0.001:
            return self
        g = self.f()
        if a < 0.999:
            for x in g.family_members_with_points():
                x.set_fill(opacity=x.get_fill_opacity() * a, family=False)
                x.set_stroke(opacity=x.get_stroke_opacity() * a, family=False)
        if self._z is not None:
            for x in g.get_family():
                x.set_z_index(self._z, family=False)
        self.submobjects = [g]
        return self

    def ver(self):
        return self.al.animate.set_value(1.0)

    def some(self):
        return self.al.animate.set_value(0.0)


def preso(m, f):
    """rótulo preso: o deslocamento inicial em relação a f() se mantém."""
    off = m.get_center() - np.array([*f(), 0.0])

    def up(x):                                    # durante a caneta o contorno é parcial: não recentra
        if not getattr(x, "_em_caneta", False):
            x.move_to(P3(*f()) + off)
    m.add_updater(up)
    return m


def circulo(cx, cy, R, fang, cor=X, arco=True, ref=0, arc_r=0.45, lw=3.0, proj=None, al=0.0, pcor=WH):
    """círculo de referência dinâmico: fang() em graus a partir de `ref` (anti-horário); proj() → (x, y) onde a projeção termina."""
    def f():
        a = math.radians(ref + fang())
        p = (cx + R * math.cos(a), cy + R * math.sin(a))
        g = VGroup(Ci(cx, cy, R))
        if proj is not None:
            q = proj(p)
            if math.hypot(q[0] - p[0], q[1] - p[1]) > 0.05:
                g.add(Tr(*p, *q, pcor))
        if arco:
            g.add(Ar(cx, cy, arc_r, ref, ref + fang(), ANG, 2.0))
        g.add(S(cx, cy, p[0] - cx, p[1] - cy, cor, lw, 0.35), Pt(cx, cy, GEO, 0.03))
        return g
    return Din(f, al)


# ── objetos da camada Three.js ───────────────────────────────────────────────────────────────────────
def bl(x, y, w, h, d=1.0, **k):
    return {"t": "bloco", "x": r4(x), "y": r4(y), "w": r4(w), "h": r4(h), "d": d, **k}


def hel(a, b, r=0.17, n=9, **k):
    return {"t": "helice", "a": [r4(a[0]), r4(a[1])], "b": [r4(b[0]), r4(b[1])], "r": r4(r), "n": n, **k}


def esf(x, y, r, mat="bola", **k):
    if "faixa" in k:
        k["faixa"] = r4(k["faixa"], 2)
    return {"t": "esfera", "x": r4(x), "y": r4(y), "r": r, "mat": mat, **k}


def banc3(piso, parede, xb, s=0.7, xfim=-0.5):
    alt = s * 1.9
    return [bl(parede - 0.09, piso + alt / 2, 0.18, alt), bl((parede - 0.18 + xfim) / 2, piso - 0.05, xfim - parede + 0.18, 0.1),
            hel([parede, piso + s / 2], [xb - s / 2, piso + s / 2], 0.15 * s / 0.7 + 0.02, 9), bl(xb, piso + s / 2, s, s, round(s * 0.9, 3), mat="placa")]


def rk_periodo(acel, th0, T_, w0=None, n=6000):
    """θ'' = acel(θ): um período completo por RK4; devolve (θ(fase em rad) em função da fração do período, período real).
    A tabela é reescalada para o período de tela T_."""
    h = 1 / 2000
    th, om = [th0], [0.0]
    a, b = th0, 0.0
    k = 0
    while True:
        k1a, k1b = b, acel(a)
        k2a, k2b = b + h / 2 * k1b, acel(a + h / 2 * k1a)
        k3a, k3b = b + h / 2 * k2b, acel(a + h / 2 * k2a)
        k4a, k4b = b + h * k3b, acel(a + h * k3a)
        a, b = a + h * (k1a + 2 * k2a + 2 * k3a + k4a) / 6, b + h * (k1b + 2 * k2b + 2 * k3b + k4b) / 6
        th.append(a)
        om.append(b)
        k += 1
        if k > 4 and om[-2] > 0 >= om[-1] or k > 400000:
            break
    P = h * (k - 1 + om[-2] / (om[-2] - om[-1]))
    tt = np.arange(len(th)) * h / P
    th = np.array(th)
    return (lambda fase: float(np.interp((fase / PI2) % 1.0, tt, th))), P


class Exe(Base):
    """cena de exercício: coluna limpa por âncora, linhas na caneta, voos e mapas de glifos."""
    C = None

    def coluna(self, nome):
        self.C = Coluna(nome)
        self._escritas = VGroup()
        return self.C

    def limpa_col(self, *junto, extra=(), rt=0.5):
        sai = [m for m in getattr(self, "_col_na_tela", []) if m in self.mobjects]
        sai += [m for m in junto if m is not None]
        for m in sai:
            for x in m.get_family():
                x.clear_updaters()
        self._col_na_tela = []
        if sai or extra:
            self.play(*[FadeOut(m) for m in sai], *extra, run_time=rt)
        self.remove(*sai)

    def lin(self, i, *extra, voa=(), gm=None, rmax=0.9, rmin=0.3, reserva=0.35, mold=True):
        """escreve a linha i: `voa` = [(origem, tex[, occ])] (voo até os glifos de tex); gm = j (mapa de glifos da linha j); o resto na caneta."""
        L_ = self.C[i]
        gl = glifos(L_)
        anims, voados = [], set()
        rt_v = 1.1
        for v in voa:
            src, tex = v[0], v[1]
            ix = [k for k in acha(L_, tex, v[2] if len(v) > 2 else 0) if k not in voados]
            if not ix or not src.family_members_with_points():
                continue
            s = src.copy()
            for x in s.get_family():
                x.clear_updaters()
            anims.append(TransformFromCopy(s, VGroup(*[gl[k] for k in ix]), path_arc=-0.4, run_time=rt_v))
            voados |= set(ix)
            print(f"[voo] {self.lote} {self._aid} {self.t:8.2f} {tex!r} → linha {i + 1}")
        if gm is not None:
            A = self.C[gm]
            ga = glifos(A)
            ops = {_sig(g) for g in MathTex(r"= + - / ( ) \cdot , 1 2 \Rightarrow")[0]}
            mp = [(a, list(b)) for a, b in mapa(A, L_) if not set(b) & voados and not (len(a) == 1 and _sig(ga[a[0]]) in ops)]
            for a, b in mp:
                anims.append(TransformFromCopy(VGroup(*[ga[k] for k in a]).copy(), VGroup(*[gl[k] for k in b]), path_arc=0.0, run_time=rt_v))
                voados |= set(b)
            print(f"[gm] {self.lote} {self._aid} {(self.nq - self._q0) / FPS:6.2f}s {self.t:8.2f} mapa={self.C.nome}.{gm + 1}->{i + 1} pares={len(mp)} "
                  f"novos={len(gl) - len(voados)} :: {A._tex[:60]!r} -> {L_._tex[:60]!r}")
        resto = VGroup(*[g for k, g in enumerate(gl) if k not in voados])
        dm = 0.5 if (mold and i in self.C.mold) else 0.0
        folga = self.tb() - self.t - reserva - dm
        if len(resto):
            resto._tex = L_._tex
            base = caneta(resto).tot
            at = 0.6 if anims else 0.0
            c = caneta(resto, atraso=at, ritmo=min(rmax, max(rmin, (folga - at) / base)))
            anims.append(c)
        tot = max([rt_v if voados else 0.0] + [a.tot for a in anims if isinstance(a, k77._Caneta)])
        L_._em_caneta = True
        print(f"[degrau] {self.lote} {self._aid} {(self.nq - self._q0) / FPS:7.2f} {self.t:8.2f} {self.C.nome}.{i + 1} :: {L_._tex[:70]}")
        ex = list(extra)
        self.play(*anims, *ex, run_time=max(tot, max([a.run_time for a in [prepare_animation(e) for e in ex]] + [0]) if ex else 0))
        for a in anims:
            self.remove(a.mobject)
            for x in getattr(a, "to_add", []):
                self.remove(x)
        self.remove(resto)
        L_._em_caneta, L_._esc = False, True
        self.add(L_)
        self._col_na_tela = [*getattr(self, "_col_na_tela", []), L_]
        self._reg_pena(L_)
        if dm:
            m = self.C.mold[i]
            self.play(Create(m), run_time=dm)
            self._col_na_tela.append(m)

    def bt(self, i, *extra, **k):
        """gatilho em negrito + linha i."""
        self.b()
        self.lin(i, *extra, **k)

    def ancora(self, aid, nome, tit=None, novos=(), aps=(), keep=(), keep3d=(), rt=0.8, extra=()):
        """abre a âncora: sai a coluna (e o palco fora de keep), entra o palco novo (mobjects `novos`, Aps/Dins `aps`)."""
        self.an(aid)
        self.coluna(nome)
        self._col_na_tela = []
        ent = [FadeIn(m) for m in novos]
        dins = [a for a in aps if isinstance(a, Din)]
        self.add(*dins)
        keep = (*keep, *dins)
        ent += [a.ver() for a in aps]
        tit = tit or (self.h2._txt if self.h2 is not None else None)
        if self.h2 is not None and getattr(self.h2, "_txt", None) == tit:
            sai = [m for m in self.snap() if m not in keep]
            for m in sai:
                for x in m.get_family():
                    x.clear_updaters()
            velhos = [a for a in self.aps if a not in keep3d and a not in aps and a.al.get_value() > 0]
            self.play(*[FadeOut(m) for m in sai], *[a.some() for a in velhos], *ent, *extra, run_time=rt)
            self.remove(*sai)
            for a in velhos:
                a.tira()
        else:
            self.troca(tit, keep=keep, extra=(*ent, *extra), rt=rt, keep3d=(*keep3d, *[a for a in aps if isinstance(a, Ap)]))

    def mostra(self, *itens):
        """animações de entrada: mobject → FadeIn; Din/Ap → ver()."""
        out = []
        for m in itens:
            if isinstance(m, Din):
                self.add(m)
                out.append(m.ver())
            elif isinstance(m, Ap):
                out.append(m.ver())
            else:
                out.append(FadeIn(m))
        return out

    def seta_nasce(self, *ss):
        return [NasceS(s) for s in ss]

    def ate_fase(self, cic, alvo, tmax=20.0):
        """corre até a fase (mod 2π) passar por `alvo` e para exatamente nela."""
        if not cic.on:
            return
        f = cic.fase()
        d = (alvo - f) % PI2
        q = round(d / PI2 * cic.T * FPS)
        if q >= 1:
            self.wait(q / FPS)
        cic.pausa(f + d)

    def registra(self, nome, f):
        """QA de movimento: guarda (quadro, valores) a cada quadro em que a camada é desenhada."""
        def g():
            q = round(self.tc() * FPS)
            if not self.log_din or self.log_din[-1][1] != q or self.log_din[-1][2] != nome:
                self.log_din.append((self.lote, q, nome, *[r4(v, 5) for v in f()]))
            return []
        self.ap(g)
        return g


def cr(m, ritmo=0.6, atraso=0.0):
    """rótulo na caneta."""
    return caneta(pend_txt(m), atraso=atraso, ritmo=ritmo)


def seta_lbl(x, y, dx, cor, lbl, lw=2.6, hl=0.35, vert=False, gap=0.17):
    """seta (horizontal, ou vertical com vert=True) com rótulo pronto (copiado) além da ponta; some quando é curta demais."""
    if abs(dx) < 0.03:
        return VGroup()
    s = S(x, y, 0 if vert else dx, dx if vert else 0, cor, lw, hl)
    lb = lbl.copy()
    sg = 1 if dx > 0 else -1
    if vert:
        lb.move_to(P3(x + gap + lb.width / 2, y + dx - sg * 0.1))
    else:
        lb.move_to(P3(x + dx + sg * (gap + lb.width / 2), y))
    k = min(1.0, abs(dx) / 0.3)
    lb.set_opacity(k)
    return VGroup(s, lb)


class NasceS(Animation):
    """seta cresce da cauda para a ponta."""

    def __init__(self, s, run_time=0.6, **k):
        self.cau, self.pta = s.haste.get_start().copy(), s.cab.points[0].copy()
        super().__init__(s, introducer=True, run_time=run_time, **k)

    def interpolate_mobject(self, alpha):
        a = self.rate_func(alpha)
        self.mobject.poe(self.cau[:2], (self.cau + (self.pta - self.cau) * max(a, 0.02))[:2])


from manim.animation.animation import prepare_animation  # noqa: E402,F401
