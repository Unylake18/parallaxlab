"""yt_0078 · v3 · laços de física, cursor sobre curva pronta, esc_fala em várias sublinhas (lotes PB2/PB3)."""
from v2util import *  # noqa: F401,F403

BANC = dict(piso=-3.0, eq=-4.6, s=0.80, cil=(-3.5, -1.6), po=0.95, esc=6.0)   # bancada padrão (= B1; parede a parede)


def banc_args(**k):
    """Argumentos de o_bancada_a da bancada padrão (mesma largura em B1/B3/B4)."""
    return dict(eq=BANC["eq"], s=BANC["s"], parede=-7.4, cil=BANC["cil"], pist_off=BANC["po"], **k)


class Laco:
    """Tempo físico em LAÇO (o fenômeno repete; a curva NUNCA é redesenhada, só bloco/ponto/cursor andam).
    per = duração física de um ciclo; escs = taxa de cada ciclo (a última vale para os seguintes); pausa = parada no
    fim (nos últimos `ret` s dela o bloco volta ao ponto de partida)."""

    def __init__(self, cena, per, escs=(1.0,), pausa=0.5, t0=None, ret=0.4):
        self.c, self.per, self.escs, self.pausa, self.ret = cena, per, tuple(escs), pausa, ret
        self.t0 = cena.tc() if t0 is None else t0
        self.t_stop = None

    def _len(self, i):
        return self.per / self.escs[min(i, len(self.escs) - 1)] + self.pausa

    def _t(self):
        t = self.c.tc()
        return t if self.t_stop is None else min(t, self.t_stop - 1e-6)

    def fase(self, t=None):
        """(i, local, esc, em_pausa)"""
        t = self._t() if t is None else t
        k, i = t - self.t0, 0
        if k < 0:
            return 0, 0.0, self.escs[0], False
        while k >= self._len(i):
            k -= self._len(i)
            i += 1
        e = self.escs[min(i, len(self.escs) - 1)]
        return i, k, e, k >= self.per / e

    def tau(self):
        i, k, e, p = self.fase()
        return self.per if p else min(self.per, e * k)

    def tau1(self):
        """τ só do 1º ciclo (traça a curva uma vez; depois fica no fim): a curva nunca é redesenhada."""
        t = self._t() - self.t0
        return max(0.0, min(self.per, self.escs[0] * t))

    def ret_u(self):
        i, k, e, p = self.fase()
        if not p:
            return 0.0
        return suave((k - self.per / e - (self.pausa - self.ret)) / self.ret)

    def desl(self, fx):
        """fx(τ) com o retorno suave ao ponto de partida na pausa (posição do bloco)."""
        u = self.ret_u()
        a = fx(self.tau())
        return a * (1 - u) + fx(0.0) * u if u > 0 else a

    def para(self):
        """Termina o ciclo se faltar ≤ 1,5 s, senão congela já. Devolve o instante de parada."""
        if self.t_stop is not None:
            return self.t_stop
        t = self.c.tc()
        i, k, e, p = self.fase(t)
        falta = self._len(i) - k
        self.t_stop = t + falta if falta <= 1.5 else t
        return self.t_stop


class Alterna(Laco):
    """Duas partidas em alternância (A, B, A, B…), ciclos iguais; i par = A, ímpar = B."""

    def qual(self):
        return self.fase()[0] % 2


def para_lacos(cena, *objs, antes=0.45):
    """Antes da emenda: laços/varreduras terminam o ciclo corrente (se faltar ≤ 1,5 s) ou congelam; espera o fim."""
    lim = cena.alvo / FPS - antes
    if (lim - 1.5) - cena.tc() >= 1 / FPS:           # o laço roda até 1,5 s antes da emenda; só então pede a parada
        cena.ate_t(lim - 1.5)
    t = max(o.para() for o in objs)
    if min(t, lim) - cena.tc() >= 1 / FPS:
        cena.ate_t(min(t, lim))


class Cursor(VGroup):
    """Ponto + tracejado vertical sobre uma curva PRONTA, seguindo fun(tau()). al = opacidade (ValueTracker)."""

    def __init__(self, fun, tau, ox, oy, sx, sy, cor=WH, r=0.12, ligado=None, w=1.8):
        super().__init__()
        self.al = ValueTracker(0.0)
        self.dot = Dot(P3(ox, oy), radius=r, color=cor)
        self.v = DashedLine(P3(ox, oy), P3(ox, oy + 0.01), dash_length=0.08, dashed_ratio=0.5, stroke_width=w, color=cor)
        self.add(self.v, self.dot)

        def up(m):
            a = self.al.get_value() * (1.0 if (ligado is None or ligado()) else 0.0)
            tt = max(0.0, tau())
            p = P3(ox + tt * sx, oy + fun(tt) * sy)
            self.dot.move_to(p).set_opacity(a)
            if abs(p[1] - oy) > 0.05:
                n = DashedLine(P3(p[0], oy), p, dash_length=0.08, dashed_ratio=0.5, stroke_width=w, color=cor)
                self.v.become(n).set_stroke(opacity=0.6 * a)
            else:
                self.v.set_stroke(opacity=0)

        self.add_updater(up)
        up(self)

    def ver(self):
        return self.al.animate.set_value(1.0)

    def some(self):
        return self.al.animate.set_value(0.0)


class Varre(Laco):
    """Cursor que varre, em sequência e em laço, várias curvas JÁ desenhadas (trilhas). Cada trilha: dict(fun, ox, oy, sx,
    sy, tmax, ok=callable|None). Slot de `dur` s por trilha + pausa; a lista de trilhas ativas congela no começo do slot."""

    def __init__(self, cena, trilhas, t0=None, dur=2.0, pausa=0.4, cor=WH):
        super().__init__(cena, per=dur, escs=(1.0,), pausa=pausa, t0=t0)
        self.trilhas, self.dur, self.slot_len = trilhas, dur, dur + pausa
        self._snap = {}
        self.cor = cor
        self.al = ValueTracker(0.0)
        self.dot = Dot(P3(0, 0), radius=0.12, color=cor)
        self.v = DashedLine(P3(0, 0), P3(0, 0.01), dash_length=0.08, dashed_ratio=0.5, stroke_width=1.5, color=cor)
        self.g = VGroup(self.v, self.dot)
        self.g.add_updater(lambda m: self._up())
        self._up()

    def _slot(self):
        t = self._t() - self.t0
        k = max(0, int(t // self.slot_len))
        if k not in self._snap:
            self._snap[k] = [i for i, tr in enumerate(self.trilhas) if tr.get("ok") is None or tr["ok"]()]
        return k, t - k * self.slot_len

    def _up(self):
        k, loc = self._slot()
        ativas = self._snap[k]
        a = self.al.get_value()
        if not ativas or self._t() < self.t0:
            self.dot.set_opacity(0)
            self.v.set_stroke(opacity=0)
            return
        tr = self.trilhas[ativas[k % len(ativas)]]
        tt = min(tr["tmax"], tr["tmax"] * max(0.0, loc) / self.dur)
        p = P3(tr["ox"] + tt * tr["sx"], tr["oy"] + tr["fun"](tt) * tr["sy"])
        self.dot.move_to(p).set_opacity(a)
        if abs(p[1] - tr["oy"]) > 0.05:
            n = DashedLine(P3(p[0], tr["oy"]), p, dash_length=0.08, dashed_ratio=0.5, stroke_width=1.5, color=self.cor)
            self.v.become(n).set_stroke(opacity=0.6 * a)
        else:
            self.v.set_stroke(opacity=0)

    def para(self):
        if self.t_stop is not None:
            return self.t_stop
        t = self.c.tc()
        k, loc = self._slot()
        falta = self.slot_len - loc
        self.t_stop = t + falta if falta <= 1.5 else t
        return self.t_stop

    def ver(self):
        return self.al.animate.set_value(1.0)


def curva_trac(fun, tau, ox, oy, sx, sy, cor, tmax, w=3.4, n=300, dash=0.16, gap=0.10, op=1.0):
    """Curva TRACEJADA traçada por cursor (como curva_cursor, em traços de comprimento dash e vão gap)."""
    m = VMobject().set_stroke(cor, w, op)
    ts_all = np.linspace(0.0, tmax, n)
    ys_all = np.array([fun(t) for t in ts_all])

    def up(mm):
        tt = min(tmax, max(0.0, tau()))
        if tt <= 1e-6:
            mm.set_points_as_corners([P3(ox, oy), P3(ox + 1e-4, oy)]).set_stroke(cor, w, 0)
            return
        k = int(np.searchsorted(ts_all, tt))
        ts = np.r_[ts_all[:k], tt]
        ys = np.r_[ys_all[:k], fun(tt)]
        xs, yy = ox + ts * sx, oy + ys * sy
        s = np.r_[0, np.cumsum(np.hypot(np.diff(xs), np.diff(yy)))]
        mm.clear_points()
        a, primeiro = 0.0, True
        while a < s[-1] - 1e-9:
            b = min(s[-1], a + dash)
            tt_ = np.linspace(a, b, max(3, int((b - a) / 0.03)))
            pts = [P3(p, q) for p, q in zip(np.interp(tt_, s, xs), np.interp(tt_, s, yy))]
            if primeiro:
                mm.set_points_as_corners(pts)
                primeiro = False
            else:
                mm.start_new_path(pts[0])
                mm.add_points_as_corners(pts[1:])
            a += dash + gap
        mm.set_stroke(cor, w, op)

    m.add_updater(up)
    up(m)
    return m


def esc_n(self, linhas, fixo=0.0, extras=None):
    """Várias sublinhas no MESMO gatilho: a soma dos tempos de escrita ≈ t_pena do gatilho (menos o tempo fixo de
    risco/glyph map que o roteiro usa). linhas = lista de (mobject, peso); extras = {índice: tupla de animações}."""
    r = self.ritmo_gat()
    tot = max(0.8, r["t_pena"] - fixo)
    soma = sum(p for _, p in linhas)
    for k, (m, p) in enumerate(linhas):
        self.esc_fala(m, tpena=max(0.3, tot * p / soma), extra=(extras or {}).get(k, ()))


def rlog(self, seg):
    """Registra no QA 'caneta × fala' o tempo fixo (glyph map, risco, FadeOut) que também ocupa o gatilho corrente."""
    r = self.ritmo_gat()
    self.log_ritmo.append((self.lote, self._aid, self.gat_i(), round(r["dur"], 2), round(seg, 2), round(seg, 2), round(self.t, 2)))
    print(f"[pena-ritmo] {self.lote} {self._aid} g{self.gat_i()} dur={r['dur']:.2f} t_pena={seg:.2f} ritmo=0.00")
