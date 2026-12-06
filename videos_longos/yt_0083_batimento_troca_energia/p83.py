"""yt_0083 · peças coloridas, helpers de cena, painéis em t e bancada viva com barras de energia."""
from k83 import *  # noqa: F401,F403
from k83 import _nglifos, _base_y  # noqa: F401

# ── peças coloridas (padrão Física II §2 + handoff v2 §6.11: dentro da fórmula só ω/f/v em violeta) ──
m_, k_, K_ = ("m", MAS), ("k", KM), (r"\kappa", KM)
x1_, x2_ = ("x_1", X1), ("x_2", X2)
q1_, q2_ = ("q_1", X), ("q_2", X)
A_, A1_, A2_ = ("A", X), ("A_1", X), ("A_2", X)
w1_, w2_, wb_, dw_ = (r"\omega_1", VEL), (r"\omega_2", VEL), (r"\bar{\omega}", VEL), (r"\Delta\omega", VEL)
v2_ = ("v_2", VEL)
F2_ = ("F_2", FC)
CM, KG, NM, RADS, HZ, SS, MJ = r"\ \mathrm{cm}", r"\ \mathrm{kg}", r"\ \mathrm{N/m}", r"\ \mathrm{rad/s}", r"\ \mathrm{Hz}", r"\ \mathrm{s}", r"\ \mathrm{mJ}"
SEN = r"\mathrm{sen}"
TITULOS = {
    "A1": "BATIMENTO COMO TROCA DE ENERGIA", "R1": "COMO VOCÊ VIU NO ENSINO MÉDIO",
    "B1-1": "UMA PUXADA SÓ É METADE DE CADA MODO", "B1-2": "CADA MODO NO SEU RITMO",
    "B1-3": "OS DOIS MODOS SE DESENCONTRAM", "B1-4": "DA SOMA AO PRODUTO",
    "B1-5": "LENTO POR FORA, RÁPIDO POR DENTRO", "B1-6": "QUANTO TEMPO DEMORA",
    "B2-1": "A ENERGIA DE CADA BLOCO", "B2-2": "E A MOLA DO MEIO?", "B2-3": "O RITMO DA TROCA",
    "B3-1": "A MOLA DO MEIO É UM MOTOR", "B3-2": "NOVENTA GRAUS ATRÁS", "B3-3": "A FASE VIRA E A ENERGIA VOLTA",
    "B3-4": "MOLA MAIS FRACA, TROCA MAIS LENTA", "B3-5": "SÓ PASSA TUDO NO MESMO RITMO",
    "B4-1": "PÊNDULOS ACOPLADOS", "B4-2": "O BATIMENTO DO SOM E O DA TROCA", "B4-3": "O PÊNDULO DE WILBERFORCE",
    "B4-4": "ONDE A TROCA É ÚTIL", "S1": "SÍNTESE",
}
SUB = 0.32          # recuo das sublinhas que começam com "="
VIO = re.compile(r"(\\bar\{\\omega\}(?:\^2)?|\\Delta\\omega|\\omega_[12](?:\^2)?|\\omega(?:\^2)?|f_\{troca\}|f_\{bat\}|f_[12])")


def W(s, base=WH):
    """Divide um trecho de LaTeX em peças: ω, ω̄, Δω, ω₁, ω₂ (com ²) e f em violeta; o resto (cos, sen, t, números) em base."""
    out = []
    for i, p in enumerate(VIO.split(s)):
        if not p.strip():
            if p:
                out.append((p, base))
            continue
        out.append((p, VEL if i % 2 == 1 else base))
    return out


def RQ(*pares):
    """Raiz colorida como peça de Fm."""
    return RZ(list(pares))


class C83(Base):
    """Cena do yt_0083 com os helpers de lote."""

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

    def voa_esc(self, F, voos, ritmo=None, nota=""):
        r = ritmo if ritmo is not None else min(1.6, self.ritmo_ate(F, extra_t=0.9))
        return self.escreve(F, voos=voos, ritmo=r, nota=nota)

    def palco(self, nome, t_eixos, t_curva, pag, taumax):
        """QA v2 (portão 15): registra quando os eixos de um gráfico em t nascem × quando a 1ª curva começa, e a página × o tempo máximo do cursor."""
        print(f"[palco] {self._aid} {nome} eixos {t_eixos:.2f} curva {t_curva:.2f} pag {pag:.1f} taumax {taumax:.1f}")

    def bancada(self, piso=1.0, x1=0.0, x2=0.0, nome="bancada", **kw):
        mov = Mov(self, x1, x2)
        bc = Banc(self, piso, mov.d1, mov.d2, nome=nome, **kw)
        return mov, bc

    def barras(self, bc, mov, **kw):
        return BarrasE(bc, mov.e1, mov.e2, **kw)

    def rots_ja(self, bc):
        for r_ in bc.rots:
            ja_escrita(r_)
            self.add(r_)
        return bc.rots

    def fim_ancora(self, alvo, keep=(), antes=0.45, rt=0.4, marca_antes=1.0):
        self.ate_t(self.alvo / FPS - marca_antes)
        self.marca(alvo)
        self.fecha_ancora(keep=keep, antes=antes, rt=rt)


# ═══════════════ painel em t: curva por cursor (rola se passar de L) ═══════════════
def painel(ox, oy, h, cmu=8.0, st=0.5, L_=7.0, rot=None, marcas=()):
    """Painel x(t) do vídeo: 1 u = 2 s (st = 0,5 u/s), 6 cm = 0,75 u (cmu = 8 cm/u). rot = [(tex, cor)] à esquerda."""
    pn = PainelT(ox, oy, h, cmu=cmu, st=st, L_=L_, roty=None, marcas=marcas)
    if rot:
        r_ = Fm(rot, size=26, caneta=False)
        r_.move_to(P3(ox - 0.45, oy))
        pn.rx = r_
        pn.add(r_)
    return pn


def envoltorias(pn, fenv, tau, cor, sinal=False, w=1.8):
    """±fenv(t) tracejadas finas na cor do bloco, nascendo com o cursor (fenv em cm)."""
    a = pn.curva(lambda t: fenv(t) if sinal else np.abs(fenv(t)), tau, cor, w=w, op=0.75, dash=0.16)
    b = pn.curva(lambda t: -(fenv(t) if sinal else np.abs(fenv(t))), tau, cor, w=w, op=0.75, dash=0.16)
    return VGroup(a, b)


def ponta(pn, fun, tau, cor, r=0.065):
    d = Dot(radius=r, color=cor)
    d.add_updater(lambda m: m.move_to(P3(pn.ox + min(tau(), pn.Tw) * pn.st, pn.oy + float(fun(min(tau(), pn.Tw))) / pn.cmu)).set_opacity(1.0 if tau() > 1e-3 else 0.0))
    d.update()
    return d


def cursor_v(x_de_t, tau, y0, y1, cor=WH, op=0.7):
    """Cursor vertical fino pontilhado que atravessa os painéis."""
    ln = DashedLine(P3(0, y0), P3(0, y1), dash_length=0.06, dashed_ratio=0.45, stroke_width=1.4, color=cor)
    ln.add_updater(lambda m: m.move_to(P3(x_de_t(tau()), (y0 + y1) / 2)).set_stroke(opacity=op if tau() > 1e-3 else 0.0))
    ln.update()
    return ln


def tracinho(bc, qual, cor, tau):
    """Tracinho na base do bloco que marca o mesmo instante do cursor."""
    ln = Line(ORIGIN, UP * 0.14, stroke_width=3.0, color=cor)
    xb = bc.xb1 if qual == 1 else bc.xb2
    ln.add_updater(lambda m: m.put_start_and_end_on(P3(xb(), bc.piso - 0.14), P3(xb(), bc.piso - 0.01)).set_stroke(opacity=1.0 if tau() > 1e-3 else 0.0))
    ln.update()
    return ln


_GL = {}


def _gl(c, size, cor):
    """Glifo MathTex em cache (dígitos de largura tabular)."""
    k = (c, round(size, 2), str(cor))
    if k not in _GL:
        tex = {",": "{,}", " ": r"\ ", "-": "-"}.get(c, c)
        m = MathTex(tex, font_size=size) if c != " " else VGroup()
        if c != " ":
            m.set_fill(cor, 1).set_stroke(width=0)
        _GL[k] = m
    return _GL[k]


def num_txt(x, y, fn, size=26, cor=WH, ha="center", pref=None, suf=None):
    """Número vivo de glifos MathTex em cache: [pref (mobject fixo)] + dígitos + [suf]. fn() -> str do número."""
    g = VGroup()
    g._txt = "num"
    dw = _gl("0", size, cor).width
    alt = _gl("0", size, cor).height

    def monta(s):
        out = VGroup()
        xx = 0.0
        if pref is not None:
            p = pref.copy()
            p.move_to(P3(p.width / 2, 0)).align_to(P3(0, -alt / 2), DOWN)
            out.add(p)
            xx = p.width + 0.1 * size / 26
        for c in s:
            if c == " ":
                xx += 0.5 * dw
                continue
            m = _gl(c, size, cor).copy()
            w = dw if c.isdigit() else m.width
            m.move_to(P3(xx + w / 2, 0))
            if c == ",":
                m.align_to(P3(0, -alt / 2 - 0.06 * size / 26), DOWN)
            elif c.isdigit():
                m.align_to(P3(0, -alt / 2), DOWN)
            out.add(m)
            xx += w + 0.012 * size / 26
        if suf is not None:
            sx = suf.copy()
            sx.move_to(P3(xx + 0.08 * size / 26 + sx.width / 2, 0)).align_to(P3(0, -alt / 2), DOWN)
            out.add(sx)
        return out

    def up(m):
        n = monta(fn())
        dx = {"center": x - n.get_center()[0], "left": x - n.get_left()[0], "right": x - n.get_right()[0]}[ha]
        n.shift(RIGHT * dx + UP * y)
        m.become(n)
    up(g)
    g.add_updater(up)
    return g


def relogio_txt(cena, x, y, tau, cor=VEL, size=30):
    """`t = 0,0 s` correndo."""
    pref = MathTex("t =", font_size=size).set_fill(cor, 1).set_stroke(width=0)
    suf = MathTex(r"\mathrm{s}", font_size=size).set_fill(cor, 1).set_stroke(width=0)
    return num_txt(x, y, lambda: f"{tau():.1f}".replace(".", ","), size=size, cor=cor, pref=pref, suf=suf)


def contador(x, y, pref, val, fmt="{:.2f}", size=17, cor=WH):
    p = txt(pref.strip(), size * 0.84, cor, up=False)
    return num_txt(x, y, lambda: fmt.format(val()).replace(".", ","), size=26, cor=cor, pref=p)


def diapasao(x, y, h=0.75, cor=GEO, w=3.0):
    """Diapasão de pé: haste embaixo, garfo aberto para cima (base em y)."""
    g = VGroup(
        VMobject().set_points_as_corners([P3(x - 0.12, y + h), P3(x - 0.12, y + 0.3), P3(x - 0.07, y + 0.25),
                                          P3(x + 0.07, y + 0.25), P3(x + 0.12, y + 0.3), P3(x + 0.12, y + h)]).set_stroke(cor, w),
        Line(P3(x, y), P3(x, y + 0.25), stroke_width=w + 0.8, color=cor),
        RoundedRectangle(corner_radius=0.03, width=0.22, height=0.06).set_fill(cor, 1).set_stroke(width=0).move_to(P3(x, y)),
    )
    g[0].joint_type = LineJointType.ROUND
    return g


def seta_viva_x(xb, y, dx_de, cor, w=3.0, ponta=0.16, larg=0.14):
    """Seta horizontal viva saindo de xb() em y, comprimento dx_de() (u)."""
    return SetaViva(lambda: ((xb(), y), (xb() + dx_de(), y)), cor, w=w, ponta=ponta, larg=larg, minimo=0.04)


# ═══════════════ painel paginado: a curva nasce com o cursor e recomeça a cada `pag` s (envoltória idêntica) ═══════════════
class PainelPag(VGroup):
    """Painel em t com origem (ox, oy), st u por s, cmu cm por u (ou fator vertical sy por unidade de fun), altura ±h.
    O tempo local é τ mod pag: a curva recomeça do zero no fim de cada página (pag = 2π/Δω: a envoltória se repete)."""

    def __init__(self, ox, oy, h, st=0.5, cmu=8.0, L_=7.0, pag=None, rot=None, rot_x="t", hneg=None):
        super().__init__()
        self.ox, self.oy, self.h, self.st, self.cmu, self.L = ox, oy, h, st, cmu, L_
        self.pag = pag if pag is not None else L_ / st
        self.eixos = painel_eixos(ox, oy, L_, h, hneg=hneg, rot_x=rot_x, roty=None)
        for x in self.eixos.get_family():
            x._eixo = True
        self.add(self.eixos)
        if rot:
            r_ = Fm(rot, size=26, caneta=False)
            r_.move_to(P3(ox - 0.45, oy))
            self.rx = r_
            self.add(r_)

    def loc(self, tt):
        if tt <= 0:
            return 0, 0.0
        k = int(math.floor(tt / self.pag + 1e-9))
        return k, tt - k * self.pag

    def xt(self, tt):
        return self.ox + self.loc(tt)[1] * self.st

    def curva(self, fun, tau, cor, w=3.2, op=1.0, dash=None, n=520, sy=None):
        sy = (1.0 / self.cmu) if sy is None else sy
        m = VMobject().set_stroke(cor, w, op)
        m.joint_type = LineJointType.ROUND

        def up(mm):
            k, tl = self.loc(tau())
            if tl <= 1e-3:
                mm.set_points_as_corners([P3(self.ox, self.oy), P3(self.ox + 1e-4, self.oy)]).set_stroke(cor, w, 0)
                return
            q = max(8, int(tl * max(80.0, n / self.pag)))
            ts = np.linspace(0.0, tl, q)
            ys = self.oy + np.asarray(fun(ts + k * self.pag), float) * sy
            xs = self.ox + ts * self.st
            s0 = np.r_[0, np.cumsum(np.hypot(np.diff(xs), np.diff(ys)))] if dash else None
            tracos(mm, xs, ys, dash=dash, s0=s0)
            mm.set_stroke(cor, w, op)
        m.add_updater(up)
        up(m)
        m._curva = True
        return m

    def area(self, fun_lo, fun_hi, tau, cor, op=0.35, n=420, sy=1.0):
        """Faixa preenchida entre fun_lo e fun_hi (em unidades de tela via sy), nascendo com o cursor."""
        m = VMobject().set_stroke(width=0).set_fill(cor, op)

        def up(mm):
            k, tl = self.loc(tau())
            if tl <= 1e-3:
                mm.set_points_as_corners([P3(self.ox, self.oy)] * 3).set_fill(cor, 0)
                return
            q = max(6, int(tl * max(60.0, n / self.pag)))
            ts = np.linspace(0.0, tl, q)
            lo = self.oy + np.asarray(fun_lo(ts + k * self.pag), float) * sy
            hi = self.oy + np.asarray(fun_hi(ts + k * self.pag), float) * sy
            xs = self.ox + ts * self.st
            pts = [P3(a, b) for a, b in zip(xs, hi)] + [P3(a, b) for a, b in zip(xs[::-1], lo[::-1])]
            mm.set_points_as_corners(pts + [pts[0]]).set_fill(cor, op).set_stroke(width=0)
        m.add_updater(up)
        up(m)
        return m

    def ponta(self, fun, tau, cor, r=0.065, sy=None):
        sy = (1.0 / self.cmu) if sy is None else sy
        d = Dot(radius=r, color=cor)

        def up(m):
            k, tl = self.loc(tau())
            m.move_to(P3(self.ox + tl * self.st, self.oy + float(fun(tl + k * self.pag)) * sy))
            m.set_opacity(1.0 if tau() > 1e-3 else 0.0)
        d.add_updater(up)
        up(d)
        return d

    def faixa(self, t_ev, cor=ANG, op=0.22, larg=0.12, hneg=None):
        hn = self.h if hneg is None else hneg
        xc, yc = self.ox + t_ev * self.st, self.oy + (self.h - hn) / 2
        fill = Rectangle(width=larg, height=self.h + hn).set_stroke(width=0).set_fill(cor, 0.10).move_to(P3(xc, yc))
        l1 = Line(P3(xc - larg / 2, yc - (self.h + hn) / 2), P3(xc - larg / 2, yc + (self.h + hn) / 2), stroke_width=1.6, color=cor)
        l2 = Line(P3(xc + larg / 2, yc - (self.h + hn) / 2), P3(xc + larg / 2, yc + (self.h + hn) / 2), stroke_width=1.6, color=cor)
        return VGroup(fill, l1, l2)


def env_pag(pn, fenv, tau, cor, sinal=False, w=1.7, dash=0.15):
    """±fenv(t) (cm) tracejadas finas na cor do bloco; sinal=True: A(t) e −A(t) com sinal (cruzam o eixo em X)."""
    f = (lambda t: fenv(t)) if sinal else (lambda t: np.abs(fenv(t)))
    return VGroup(pn.curva(f, tau, cor, w=w, op=0.8, dash=dash), pn.curva(lambda t: -f(t), tau, cor, w=w, op=0.8, dash=dash))


class Modo:
    """Modo normal puro de amplitude a (cm): x₁ = a cos ωt, x₂ = sgn·a cos ωt (miniaturas)."""

    def __init__(self, a, w, sgn, nome="modo"):
        self.a, self.w, self.sgn, self.nome = a, w, sgn, nome
        self.y0, self.kap, self.h = (a, sgn * a, 0, 0), KAP, 0.0

    def x1(self, t):
        return self.a * np.cos(self.w * np.asarray(t, float))

    def x2(self, t):
        return self.sgn * self.a * np.cos(self.w * np.asarray(t, float))

    def e1(self, t):
        return 0.0

    e2 = e1


class ModoE(Modo):
    """Modo em fase com a mola do meio FORTE (H1): os dois blocos andam juntos; as duas barras ficam cheias."""

    def e1(self, t=0.0):
        return 1.0

    e2 = e1


def entra_card(cena, card, rt=0.6):
    """Mini-cartão entra sem FadeIn de texto pronto: caixa desenhada e textos na caneta."""
    box, resto = card[0], [x for x in card[1:] if glifos(x)]
    cena.play(DrawBorderThenFill(box), run_time=0.35)
    txts = []
    for x in resto:
        for y in (x if isinstance(x, VGroup) and not hasattr(x, "_tex") and not hasattr(x, "_txt") else [x]):
            if glifos(y):
                pend_txt(y)
                txts.append(y)
    cena.pena(*txts, ritmo=0.35)
    cena.add(card)
