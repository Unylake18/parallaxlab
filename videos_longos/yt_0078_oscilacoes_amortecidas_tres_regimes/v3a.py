"""yt_0078 · v3 · utilidades de ritmo caneta × fala e laços para PH/PA/PB1 (usa RITMO e esc_fala de k78.py)."""
from k78 import *  # noqa: F401,F403


def rit_gat(c, m, frac=1.0, tpena=None):
    """Ritmo da caneta para `m` ocupar frac·t_pena do gatilho corrente; registra para o QA 18."""
    r = c.ritmo_gat()
    tp = (tpena if tpena is not None else r["t_pena"]) * frac
    tot = caneta(m).tot
    m._em_caneta = False
    c.log_ritmo.append((c.lote, c._aid, c.gat_i(), round(r["dur"], 2), round(tp, 2), round(tp, 2), round(c.t, 2)))
    print(f"[pena-ritmo] {c.lote} {c._aid} g{c.gat_i()} dur={r['dur']:.2f} t_pena={tp:.2f} ritmo={tp / tot:.2f}")
    return tp / tot


def log_gat(c, tp):
    """Registra um gatilho cuja escrita não passa por esc_fala (voo, glyph map, ícones): tp = tempo de escrita."""
    r = c.ritmo_gat()
    c.log_ritmo.append((c.lote, c._aid, c.gat_i(), round(r["dur"], 2), round(tp, 2), round(tp, 2), round(c.t, 2)))
    print(f"[pena-ritmo] {c.lote} {c._aid} g{c.gat_i()} dur={r['dur']:.2f} t_pena={tp:.2f} ritmo=—")


def tp_gat(c, frac=1.0):
    return c.ritmo_gat()["t_pena"] * frac


def rit_n(c, n, tp, atraso=0.0, log=True):
    """Ritmo para escrever n glifos em tp segundos (escreve() com voo: só o resto é escrito à caneta)."""
    r = (tp - atraso) / (PASSO * max(1, n - 1) + DG)
    if log:
        rr = c.ritmo_gat()
        c.log_ritmo.append((c.lote, c._aid, c.gat_i(), round(rr["dur"], 2), round(tp, 2), round(tp, 2), round(c.t, 2)))
        print(f"[pena-ritmo] {c.lote} {c._aid} g{c.gat_i()} dur={rr['dur']:.2f} t_pena={tp:.2f} ritmo={r:.2f}")
    return max(0.2, r)


class LacoV3:
    """Tempo físico em laço (v3): cada ciclo roda `per` s de física a taxa `esc` (câmera lenta) e depois rebobina
    em `volta` s (≤ 0,5 s, suave) ao ponto de partida. fase() → ('run', tau) ou ('volta', u∈[0,1])."""

    def __init__(self, c, per, esc=1.0, volta=0.5, t0=None):
        self.c, self.per, self.esc, self.volta = c, per, esc, volta
        self.t0 = c.tc() if t0 is None else t0
        self.run = per / esc
        self.ciclo = self.run + volta
        self.t_stop = None

    def congela(self):
        self.t_stop = self.c.tc()

    def falta_run(self):
        k = self.c.tc() - self.t0
        if k < 0:
            return self.run
        _, kk = divmod(k, self.ciclo)
        return max(0.0, self.run - kk) if kk <= self.run else 0.0

    def falta_volta(self):
        k = self.c.tc() - self.t0
        _, kk = divmod(k, self.ciclo)
        return max(0.0, self.ciclo - kk) if kk > self.run else 0.0

    def fase(self, t=None):
        t = self.c.tc() if t is None else t
        if self.t_stop is not None:
            t = min(t, self.t_stop)
        k = t - self.t0
        if k < 0:
            return ("run", 0.0)
        n, kk = divmod(k, self.ciclo)
        if kk <= self.run:
            return ("run", min(self.per, self.esc * kk))
        return ("volta", min(1.0, (kk - self.run) / self.volta))

    def tau(self):
        """Tempo físico: 'run' avança a taxa esc; na volta o cursor rebobina suave de per até 0."""
        f, v = self.fase()
        if f == "run":
            return v
        u = v * v * (3 - 2 * v)
        return self.per * (1.0 - u)

    def x(self, ig, esc_u=1.0):
        return ig.x(self.tau()) * esc_u

    def v(self, ig):
        f, v = self.fase()
        return ig.v(v) if f == "run" else 0.0


def fecha_laco(c, lac, t_fim):
    """Para o laço perto de t_fim (s do relógio): a 1,5 s do fim, se o ciclo termina antes de t_fim termina o ciclo
    (e a volta); senão continua até t_fim e congela suave. Nunca deixa a volta pela metade."""
    c.ate_t(t_fim - 1.5)
    fr = lac.falta_run()
    if 0.0 < fr <= 1.5 and c.tc() + fr <= t_fim + 0.05:
        c.wait(fr)
        lac.congela()
        return
    fv = lac.falta_volta()
    if fv > 0.0:
        c.wait(min(fv, max(0.1, t_fim - c.tc())))
    else:
        c.ate_t(t_fim)
    lac.congela()


def eq_atras(c, eq, piso, s, xc_fn, topo=0.45, base=0.30, al0=0.0):
    """Tracejado do equilíbrio 'atrás' do bloco: o trecho que o bloco cobre fica invisível (o bloco opaco cobre a linha)."""
    inf = tracejado((eq, piso - base), (eq, piso - 0.02), WH, 1.4, 0.7)
    mid = tracejado((eq, piso), (eq, piso + s), WH, 1.4, 0.7)
    sup = tracejado((eq, piso + s + 0.02), (eq, piso + s + topo), WH, 1.4, 0.7)
    g = VGroup(inf, mid, sup)
    g.al = ValueTracker(al0)

    def up(m):
        a = g.al.get_value()
        cobre = abs(xc_fn() - eq) < s / 2 + 0.04
        inf.set_stroke(opacity=0.7 * a)
        mid.set_stroke(opacity=0.0 if cobre else 0.7 * a)
        sup.set_stroke(opacity=0.7 * a)

    g.add_updater(up)
    up(g)
    return g
