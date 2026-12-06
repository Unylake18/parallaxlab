"""yt_0085 · utilitários do EP. 13 sobre o kit (k85/u85): cartão DADOS, rolagem da coluna (regra do handoff §4),
bancada de três molas, carrinhos, pêndulos, massas penduradas, contas e moléculas vivos (camada Three.js + rótulos Manim),
plano de configuração com rastro que esmaece, painel x(t), selos de escala."""
from u85 import *  # noqa: F401,F403
from k85 import _ntot  # noqa: F401
import k85
from k85_3d import (o_bancada3, o_carro_parede, o_contas, o_martelo, o_mol, o_par, o_pend, o_pend_bola,  # noqa: F401
                    o_pendur, o_piano, contas_x)
from fis85 import *  # noqa: F401,F403

LIMA = "#B4F05A"
GRADE = "#1A4A58"
k85.COR_M.update({"L": LIMA, "Q": TURQ, "B": AMB})
COR_M = k85.COR_M
SEN = r"\,\mathrm{sen}\,"
TG = r"\,\mathrm{tg}\,"


# ── cartão DADOS (x −7,2…−0,6, topo em y = −2,6) ─────────────────────────────
def cartao_dados(linhas, x0=-7.0, x1=-0.5, y1=-2.5, size=22):
    """v2 §1.3: x de −7,0 a −0,5, topo em y = −2,5, altura 1,0 u (uma ou duas linhas)."""
    n = len(linhas)
    h = 1.0
    y0 = y1 - h
    box = RoundedRectangle(corner_radius=0.08, width=x1 - x0, height=h).set_stroke(GEO, 1.4).set_fill(PANEL, 0.85)
    box.move_to(P3((x0 + x1) / 2, (y0 + y1) / 2))
    rot_ = txt("DADOS", 12.4, DIM, up=False)
    rot_.move_to(P3(0, y1 - 0.13)).align_to(P3(x0 + 0.15, 0), LEFT)
    ls = []
    for i, s_ in enumerate(linhas):
        sz = size
        m = Lm(s_, size=sz, tsize=15.6)
        while m.width > (x1 - x0) - 0.34 and sz > 19:         # v2: cartão mais estreito → a linha encolhe até caber (mín. 19)
            sz -= 0.5
            m = Lm(s_, size=sz, tsize=15.6 * sz / size)
        m._coluna = False
        poe_em(m, x0 + 0.2, (y1 - 0.64 if n == 1 else y1 - 0.52 - 0.33 * i), "left")
        if m.get_right()[0] > x1 - 0.12:
            print(f"[dados] AVISO linha passa da borda ({m.get_right()[0]:.2f} > {x1 - 0.12:.2f}): {s_[:50]!r}")
        ls.append(m)
    bloco = VGroup(*ls)
    for m in ls:
        m._bloco = id(ls)                                   # mesmo parágrafo: a entrelinha não conta como colisão
    bloco._txt = "DADOS: " + " / ".join(getattr(m, "_tex", "") for m in ls)[:40]   # as linhas do cartão são um bloco só (parágrafo)
    g = VGroup(box, rot_, bloco)
    g.box, g.rot, g.ls = box, rot_, ls
    return g


def entra_dados(d, ritmo=0.45):
    return [DrawBorderThenFill(d.box), *E(d.rot, *d.ls, ritmo=ritmo)]


# ── coluna: regra de rolagem do handoff (na 9ª sublinha ficam as 3 últimas nas linhas 1–3) ──
def _poe_espaco_85(self, need=1):
    if len(self.itens) + need <= 8:
        return
    c = self.c
    k = len(self.itens) - 3
    sai_ = [g for g, _, _ in self.itens[:k]]
    fica = self.itens[k:]
    for g in sai_:
        for x in g.get_family():
            x.clear_updaters()
    anims = [FadeOut(g) for g in sai_] + [g.animate.shift(UP * (0.75 * k)) for g, _, _ in fica]
    c.play(*anims, run_time=0.55)
    c.remove(*sai_)
    self.itens = [(g, i, ct) for i, (g, _, ct) in enumerate(fica)]
    self.rolou = True
    print(f"[rolagem] {c.lote} {c._aid} {c.t:.2f} sobem as 3 últimas (saem {k})")


Coluna._poe_espaco = _poe_espaco_85


# ── selos honestos (GEO 14 px) ─────────────────────────────────────────────────
def selo_esc(s_, x, y, ha="center", cor=GEO, size=12.6):
    t = txt(s_, size, cor, up=False)
    t.move_to(P3(x, y))
    if ha == "left":
        t.align_to(P3(x, 0), LEFT)
    elif ha == "right":
        t.align_to(P3(x, 0), RIGHT)
    t._coluna = False
    t._selo = True
    return t


def rot_cor(tex, cor, x, y, size=24, ha="center"):
    r = Fm([(tex, cor)], size=size, caneta=False)
    r._coluna = False
    return poe_em(r, x, y, ha) if ha != "mid" else r.move_to(P3(x, y))


def segue(m, f):
    """m acompanha o ponto f() → (x, y) (centro)."""
    m.add_updater(lambda mm: mm.move_to(P3(*f())))
    return m


# ── bancada de três molas viva ─────────────────────────────────────────────────
class Banc3:
    """Bancada parede–k–m–κ–m–k–parede na camada Three.js + rótulos (k, κ, k, m, m) e tracejados de equilíbrio no Manim.
    dfun() → (d₁, d₂) deslocamentos desenhados (u)."""

    def __init__(self, cena, piso, dfun, x0=-7.0, x1=-1.0, s=1.0, fraca=False, rot_m=True, rot_k=True, eq_tr=True,
                 esc=1.0, ox=0.0, oy=0.0, size_k=24, idx="B"):
        self.c, self.piso, self.x0, self.x1, self.s = cena, piso, x0, x1, s
        L_ = x1 - x0
        self.e1, self.e2 = x0 + L_ / 3, x0 + 2 * L_ / 3
        self.d = dfun
        self.esc, self.ox, self.oy = esc, ox, oy
        self.ap = Ap(cena, lambda: [o_bancada3(piso, x0, x1, self.e1, self.e2, *self.d(), s=s, fraca=fraca, esc=esc, ox=ox, oy=oy, idx=idx)])
        self.mob = VGroup()
        yc = piso + s / 2
        if eq_tr:
            for e in (self.e1, self.e2):
                self.mob.add(self._tr(tracejado((e, piso - 0.2), (e, piso + s + 0.22), WH, 1.3, 0.6, dash=0.07)))
        self.rm = []
        if rot_m:
            for i in range(2):
                r = Fm([("m", MAS)], size=max(16, 26 * esc * math.sqrt(s / 0.75)), caneta=False)
                r._coluna = False
                sobre(r)
                r.add_updater(lambda mm, i=i: mm.move_to(self.P(self.bx(i), yc)))
                self.rm.append(r)
                self.mob.add(r)
        if rot_k:
            ks = [("k", lambda: ((x0 + self.bx(0) - s / 2) / 2)), (r"\kappa", lambda: ((self.bx(0) + self.bx(1)) / 2)),
                  ("k", lambda: ((self.bx(1) + s / 2 + x1) / 2))]
            for tex, fx in ks:
                r = Fm([(tex, KM)], size=size_k * max(0.7, esc), caneta=False)
                r._coluna = False
                r.add_updater(lambda mm, fx=fx: mm.move_to(self.P(fx(), yc + s / 2 + 0.42)))      # v3: acima da face superior oblíqua do bloco
                self.mob.add(r)
        for x in self.mob:
            for u in x.updaters:
                u(x)

    def P(self, x, y):
        if abs(self.esc - 1) < 1e-6:
            return P3(x, y)
        return P3(self.ox + (x - self.ox) * self.esc, self.oy + (y - self.oy) * self.esc)

    def _tr(self, m):
        if abs(self.esc - 1) > 1e-6:
            m.scale(self.esc, about_point=P3(self.ox, self.oy))
        return m

    def bx(self, i):
        return (self.e1, self.e2)[i] + self.d()[i]

    def centro(self, i):
        p = self.P(self.bx(i), self.piso + self.s / 2)
        return float(p[0]), float(p[1])


# ── pêndulos acoplados vivos ───────────────────────────────────────────────────
class Pend:
    """Dois pêndulos (teto em ty, pivôs piv, hastes Ls, bolas r) com mola entre as bolas (k|fina|None).
    dfun() → deslocamentos horizontais (u) das bolas. Rótulo κ sobre a mola e tracejados verticais nos pivôs."""

    def __init__(self, cena, dfun, ty=3.0, piv=(-5.0, -3.0), Ls=(1.8, 1.8), r=0.25, mola="k", rot_k=True, tr=True,
                 lbl_l=None, t0=-6.5, t1=-2.5, idx="PD", esc=1.0, ox=0.0, oy=0.0):
        self.c, self.ty, self.piv, self.r = cena, ty, list(piv), r
        self.Ls = list(Ls)
        self.d = dfun
        self.esc, self.ox, self.oy = esc, ox, oy
        self.mola = mola
        self.ap = Ap(cena, lambda: [o_pend(ty, self.piv, self.Ls, list(self.d()), r=r, mola=self.mola, t0=t0, t1=t1, idx=idx,
                                           esc=esc, ox=ox, oy=oy)])
        self.mob = VGroup(teto_hach(t0 if t0 is not None else self.piv[0] - 1.2, t1 if t1 is not None else self.piv[1] + 1.2, ty + 0.1))
        if tr:
            self.trs = VGroup(*[tracejado((p, ty), (p, ty - L_ + 0.02), WH, 1.1, 0.35, dash=0.08) for p, L_ in zip(self.piv, self.Ls)])
            self.mob.add(self.trs)
        if rot_k and mola:
            r_ = Fm([(r"\kappa", KM)], size=24, caneta=False)
            r_._coluna = False
            r_.add_updater(lambda mm: mm.move_to(P3((self.piv[0] + self.piv[1]) / 2, (self.bola(0)[1] + self.bola(1)[1]) / 2 + 0.36)))
            self.mob.add(r_)
            self.rk = r_
        if lbl_l:
            # v3: `l` vira cota (linha vertical fina à esquerda do pivô, tracinhos nas pontas, rótulo ao lado)
            xc, y0_, y1_ = lbl_l[0] + 0.1, ty, ty - self.Ls[0]
            self.mob.add(seg((xc, y1_), (xc, y0_), GEO, 1.4), seg((xc - 0.09, y0_), (xc + 0.09, y0_), GEO, 1.4),
                         seg((xc - 0.09, y1_), (xc + 0.09, y1_), GEO, 1.4),
                         rot_cor("l", GEO, lbl_l[0] - 0.2, (y0_ + y1_) / 2, size=24, ha="mid"))
        for x in self.mob:
            for u in x.updaters:
                u(x)

    def bola(self, i):
        x, y = o_pend_bola(self.ty, self.piv[i], self.Ls[i], self.d()[i])
        return x, y


# ── plano de configuração com rastro que esmaece ───────────────────────────────
class PlanoC(VGroup):
    """Painel quadrado (origem ox, oy; meia-largura half) com x₁ horizontal e x₂ vertical (laranja claro/escuro),
    retas dos modos (angs, cores), ponto (x₁, x₂) = pfun() em u e rastro (velho esmaecido, recente forte)."""

    def __init__(self, cena, ox, oy, half, pfun, angs=(45, -45), cores=(TURQ, TURQ), dash=(False, False), op_retas=0.9,
                 rastro=True, t_novo=2.0, ponto=True, rot_eixos=True, traj=None, t_velho=45.0):
        super().__init__()
        self._tc = (lambda c_: (lambda: c_.tc()))(cena)      # função (atômica no deepcopy do FadeOut), nunca a cena
        self.ox, self.oy, self.h = ox, oy, half
        self.pf = pfun
        self.fundo = Square(side_length=2 * half).set_stroke(GRADE, 1.2, 0.9).set_fill(PANEL, 0.55).move_to(P3(ox, oy))
        ex = VGroup(seg((ox - half, oy), (ox + half, oy), DIM, 1.8), SetaF((ox + half - 0.05, oy), (ox + half + 0.2, oy), DIM, w=1.8, ponta=0.15, larg=0.12),
                    seg((ox, oy - half), (ox, oy + half), DIM, 1.8), SetaF((ox, oy + half - 0.05), (ox, oy + half + 0.2), DIM, w=1.8, ponta=0.15, larg=0.12))
        for s_ in ex:
            s_._eixo = True
        self.eixos = ex
        self.rots = VGroup()
        if rot_eixos:
            self.rots.add(rot_cor("x_1", X1, ox + half + 0.42, oy, size=22, ha="mid"), rot_cor("x_2", X2, ox + 0.3, oy + half + 0.34, size=22, ha="mid"))
        self.retas = VGroup()
        for a, c_, ds in zip(angs, cores, dash):
            self.retas.add(self.reta(a, c_, ds, op_retas))
        self.velho = VMobject().set_stroke(X, 2.0, 0.35)
        self.novo = VMobject().set_stroke(X, 2.6, 0.95)
        for m in (self.velho, self.novo):
            m._curva = True
        self.pt = Dot(radius=0.07, color=WH).set_z_index(6)
        self.hist = []
        self.t_novo = t_novo
        # rastro traçado pela fórmula (liso): guarda só funções (atômicas no deepcopy do FadeOut), nunca o Rel/cena
        self.traj = None if traj is None else (traj[0], (lambda r_: (lambda: None if r_.t0 is None else r_.tau()))(traj[1]))
        self.t_velho = t_velho
        self.grava = ValueTracker(0.0)
        self.add(self.fundo, self.retas, self.eixos, self.rots)
        if rastro:
            self.add(self.velho, self.novo)
        if ponto:
            self.add(self.pt)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def reta(self, a, cor, dash=False, op=0.9, w=1.8):
        r_ = self.h * 1.0
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        A, B = (self.ox - r_ * ca, self.oy - r_ * sa), (self.ox + r_ * ca, self.oy + r_ * sa)
        return tracejado(A, B, cor, w, op, dash=0.08) if dash else seg(A, B, cor, w, op)

    def limpa_rastro(self):
        self.hist = []

    def atualiza(self):
        x, y = self.pf()
        P = P3(self.ox + x, self.oy + y)
        self.pt.move_to(P)
        if self.traj is not None:
            f, ftau = self.traj
            tau = ftau()
            if tau is None or self.grava.get_value() < 0.5:
                for m in (self.velho, self.novo):
                    m.set_points_as_corners([P, P + RIGHT * 1e-4]).set_stroke(opacity=0)
                return
            t0 = max(0.0, tau - self.t_velho)
            tn = max(t0, tau - self.t_novo)
            for m, a, b, w, op in ((self.velho, t0, tn, 2.0, 0.35), (self.novo, tn, tau, 2.6, 0.95)):
                if b - a > 1e-3:
                    ts = np.linspace(a, b, max(2, int((b - a) * 120)))
                    m.set_points_as_corners([P3(self.ox + f(u)[0], self.oy + f(u)[1]) for u in ts]).set_stroke(X, w, op)
                else:
                    m.set_points_as_corners([P, P + RIGHT * 1e-4]).set_stroke(opacity=0)
            return
        t = self._tc()
        if self.grava.get_value() > 0.5:
            if not self.hist or self.hist[-1][0] < t - 1e-6:
                self.hist.append((t, self.ox + x, self.oy + y))
        if len(self.hist) >= 2:
            k = next((i for i, h in enumerate(self.hist) if h[0] >= t - self.t_novo), len(self.hist) - 1)
            v = self.hist[:k + 1]
            n = self.hist[k:]
            if len(v) >= 2:
                self.velho.set_points_as_corners([P3(a, b) for _, a, b in v]).set_stroke(X, 2.0, 0.35)
            else:
                self.velho.set_points_as_corners([P, P + RIGHT * 1e-4]).set_stroke(opacity=0)
            if len(n) >= 2:
                self.novo.set_points_as_corners([P3(a, b) for _, a, b in n]).set_stroke(X, 2.6, 0.95)
            else:
                self.novo.set_points_as_corners([P, P + RIGHT * 1e-4]).set_stroke(opacity=0)
        else:
            for m in (self.velho, self.novo):
                m.set_points_as_corners([P, P + RIGHT * 1e-4]).set_stroke(opacity=0)


def painel_t(ox, oy, L_, h, hneg=None, ry="«X|x»", rx="t"):
    return eixos81(ox, oy, L_, h, hneg=(h if hneg is None else hneg), rx=rx, ry=ry)


def rotulo_fim(tex, cor, x, y, size=22):
    r = Fm([(tex, cor)], size=size, caneta=False)
    r._coluna = False
    return poe_em(r, x, y, "left")


# ── barras de energia brancas ─────────────────────────────────────────────────
class Barra(VGroup):
    """Barra branca de altura viva hfun() (u), base em (x, y0), largura w."""

    def __init__(self, x, y0, hfun, w=0.35, cor=WH, op=0.85):
        super().__init__()
        self.x_, self.y0, self.hf, self.w_ = x, y0, hfun, w
        self.r = Rectangle(width=w, height=0.01).set_stroke(width=0).set_fill(cor, op)
        self.add(self.r)
        self.cor, self.op = cor, op
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        h = max(0.003, self.hf())
        self.r.stretch_to_fit_height(h).move_to(P3(self.x_, self.y0 + h / 2))
        self.r.set_fill(self.cor, self.op if h > 0.004 else 0)


def nasce_barra(b, dur_tr):
    """animação: a barra cresce de 0 até a altura (ValueTracker de fração)."""
    return b


def ancora_cursor(c, tmax, taxa=1.0):
    """Rel ligado agora (τ em s físicos), limitado a tmax."""
    return Rel(c, taxa=taxa, tmax=tmax).liga()


MOLD_OV = {"w": None, "buff": 0.14}      # v3: largura mínima e margem interna das caixas de equação (E9-1: duas caixas iguais, 24 px)


def mold_de(l, cor=MOLD):
    b = MOLD_OV["buff"]
    x0, x1 = l.get_left()[0] - b, l.get_right()[0] + b
    if MOLD_OV["w"] is not None and x1 - x0 < MOLD_OV["w"]:
        x1 = x0 + MOLD_OV["w"]
    return moldura(x0, l.get_bottom()[1] - 0.15, x1, l.get_top()[1] + 0.13, cor=cor)


# ── coluna com dois marcadores a mais: '&' = moldura única que abraça esta sublinha e as anteriores do mesmo grupo
#    (equação partida em duas); '%' = linha alta (matriz 4×4) que ocupa duas alturas de linha ─────────────────────
def _nova_85(self, mk, x=COLX):
    alta = mk.startswith("%")
    self._poe_espaco(2 if alta else 1)
    mk = mk.lstrip("%")
    junta = mk.startswith("&")
    mk = mk.lstrip("&")
    mold = mk.startswith("#")
    mk = mk.lstrip("#")
    cont = mk.startswith(("\\qquad", "\\ \\ ", "~"))
    ic = None
    x0 = x
    s_ = self._slot()
    y = LIN[s_]
    if mk.startswith("~"):
        mk = mk[1:]
        x0 += 0.42
        cont = True
    if mk.startswith("✓ ") or mk.startswith("⚠ "):
        ic = check_vec(x0 + 0.13, y - 0.02, s=0.24, cor=TURQ, w=3.4) if mk[0] == "✓" else aviso_vec(x0 + 0.13, y - 0.02)
        mk = mk[2:]
        x0 += 0.42
    m = Lm(mk)
    if alta and s_ + 1 < len(LIN):
        sobe = 0.095 if mk.startswith(r"\det") else 0.06          # o determinante sobe 0,035 u: folga ≥ 12 px nas duas pontas (portão 15)
        m.move_to(P3(0, (LIN[s_] + LIN[s_ + 1]) / 2 - BASE_DY + sobe)).align_to(P3(x0, 0), LEFT)
    else:
        m = poe(m, y, x0)
    m._mold, m._junta, m._alta, m._cont = mold, junta, alta, cont
    return m, ic


def _registra_85(self, *ms):
    g = VGroup(*[m for m in ms if m is not None])
    cont = any(getattr(m, "_cont", False) for m in ms if m is not None)
    self.itens.append((g, self._slot(), cont))
    self.n += 1
    if any(getattr(m, "_alta", False) for m in ms if m is not None):
        self.itens.append((VGroup(), self._slot(), True))      # a linha alta ocupa a vaga seguinte
    return g


Coluna.nova = _nova_85
Coluna.registra = _registra_85


def _col_w85(self, *mks, extra=(), reserva=0.25, rmin=0.06, rmax=6.0, voos=None, depois=()):
    if getattr(self, "col", None) is None:
        self.col = Coluna(self)
    voos = voos or {}
    out = []
    t_ini = self.t
    tots = [PASSO * max(1, _ntot(mk.lstrip("%&"))) + DG for mk in mks]
    fim_alvo = self.tb() - reserva
    if self._ib >= len(ANC[self._aid]["gatilhos"]):
        fim_alvo = self.alvo / FPS - 1.2
    for i, mk in enumerate(mks):
        m, ic = self.col.nova(mk)
        folga = fim_alvo - self.t - 0.45 * sum(1 for mm in mks[i:] if mm.lstrip("%").startswith(("#", "&")))
        ritmo = min(rmax, max(rmin, folga / max(0.1, sum(tots[i:]))))
        ex = list(extra) if i == 0 else []
        if ic is not None:
            ex.append(Create(ic))
        if i in voos:
            vv = voos[i](out, m) if callable(voos[i]) else voos[i]
            self.escreve(m, voos=vv, extra=tuple(ex), ritmo=ritmo)
        else:
            an = caneta(m, ritmo=ritmo)
            self.play(an, *ex, run_time=max(an.tot, 0.5 if ex else 0))
            self._reg_pena(m)
        mo = None
        if m._mold or m._junta:
            if m._junta:
                k = len(out) - 1
                while k > 0 and getattr(out[k], "_cont", False):
                    k -= 1
                alvo = VGroup(*out[max(0, k):], m)
            else:
                alvo = m
            mo = mold_de(alvo)
            self.play(Create(mo), *(depois if i == len(mks) - 1 else ()), run_time=max(0.2, min(0.45, fim_alvo + 0.5 * reserva - self.t)))
        elif depois and i == len(mks) - 1:
            self.play(*depois, run_time=max(0.25, min(0.6, fim_alvo + 0.5 * reserva - self.t)))
        self.col.registra(ic, m, mo)
        out.append(m)
    print(f"[ritmo] {self.lote} {self._aid} dur {self.t - t_ini:.2f} fala {max(0.1, fim_alvo + reserva - t_ini):.2f} linhas {len(mks)}")
    return out[0] if len(out) == 1 else out


Base.w = _col_w85


def selo_lm(mk, x, y, size=20, tsize=13.6, ha="center"):
    """rótulo misto (‹TEXTO› em Space Grotesk + «C|tex» em MathTex): para ω, μ e outros que a fonte não tem."""
    m = Lm(mk, size=size, tsize=tsize)
    m._coluna = False
    if ha == "center":
        m.move_to(P3(x, y))
    else:
        poe_em(m, x, y - 0.06, ha)
    return m


def selo_caixa_lm(mk, x, y, borda=TURQ, size=22, tsize=15.0, h=0.48):
    t = selo_lm(mk, x, y, size=size, tsize=tsize)
    r = RoundedRectangle(corner_radius=0.10, width=t.width + 0.44, height=h).set_stroke(borda, 2.4).set_fill(SELO_F, 1).move_to(P3(x, y))
    return VGroup(r, t)



# ═══════════════════════ v2 · grade, hachura, caixas (portões 14–16) ═══════════════════════
def teto_hach(x0, x1, y, passo=0.25, cor=STEEL):
    """hachura do teto (Manim): traços curtos inclinados acima da barra do teto."""
    g = VGroup(*[seg((x, y), (x + 0.15, y + 0.15), cor, 1.6) for x in np.arange(x0 + 0.05, x1 - 0.1, passo)])
    g._hach = True
    return g


def _grade(self, nome, *vals):
    """portão 14: registra coordenadas (u) de objeto estrutural ou equilíbrio; o QA confere múltiplos de 0,5."""
    print(f"[grade] {self.lote} {self._aid} {nome} " + " ".join(f"{v:.4f}" for v in vals))


Base.grade = _grade


def sobre(m):
    """marca rótulo que fica de propósito sobre o aparato (m no bloco, letra no átomo): fora do portão 15."""
    for x in m.get_family():
        x._sobre = True
    return m


def toca(s_):
    s_._toca = True
    return s_


def _unid_txt(m, out, dentro=False):
    tem = hasattr(m, "_txt") or hasattr(m, "_tex") or isinstance(m, MathTex)
    if tem and not dentro:
        out.append(m)
        return
    for x in m.submobjects:
        _unid_txt(x, out, dentro or tem)


def _caixa(m):
    pts = [g.points for g in m.family_members_with_points() if len(g.points) and
           max(g.get_fill_opacity(), g.get_stroke_opacity() if g.get_stroke_width() > 0 else 0) > 0.05]
    if not pts:
        return None
    p = np.vstack(pts)[:, :2]
    return p.min(0), p.max(0)


def _caixas(self):
    """portão 15 (1 vez por segundo no render real): texto × texto, texto × seta e texto/seta × aparato (alfa da camada 3D),
    folga ≥ 12 px (0,1 u)."""
    txts, setas = [], []
    for m in self.mobjects:
        if m in (self.wm, self.h1, self.h2, self.c3d, self.semret) or isinstance(m, ValueTracker):
            continue
        _unid_txt(m, txts)
        for x in m.get_family():
            if isinstance(x, SetaF) and x.haste.get_stroke_opacity() > 0.05 and not getattr(x, "_eixo", False):
                setas.append(x)
    T_ = []
    for t in txts:
        if getattr(t, "_sobre", False) or getattr(t, "_esc", True) is False and getattr(t, "_em_caneta", False):
            continue
        c = _caixa(t)
        if c is None or c[1][1] > 3.4:
            continue
        T_.append((getattr(t, "_txt", getattr(t, "_tex", "?"))[:24], c, getattr(t, "_bloco", None)))
    S_ = [(s_, _caixa(s_)) for s_ in setas]
    S_ = [(s_, c) for s_, c in S_ if c is not None]
    viol = []
    f = 0.1

    def cruza(a, b, folga=f):
        return not (a[1][0] + folga <= b[0][0] or b[1][0] + folga <= a[0][0] or a[1][1] + folga <= b[0][1] or b[1][1] + folga <= a[0][1])
    for i in range(len(T_)):
        for j in range(i + 1, len(T_)):
            if (T_[i][2] is None or T_[i][2] != T_[j][2]) and cruza(T_[i][1], T_[j][1]):
                viol.append(("texto×texto", T_[i][0], T_[j][0]))
        for s_, c in S_:
            if not getattr(s_, "_rotulo_de", None) is T_[i] and cruza(T_[i][1], c, 0.1):
                viol.append(("texto×seta", T_[i][0], ""))
    arr = self.c3d.pixel_array
    if arr is not None and arr.shape[0] > 10:
        H, Wd = arr.shape[:2]
        k = Wd / 16.0

        def alfa(c, folga):
            x0, y0 = int((c[0][0] - folga + 8) * k), int((4.5 - c[1][1] - folga) * k)
            x1, y1 = int((c[1][0] + folga + 8) * k), int((4.5 - c[0][1] + folga) * k)
            sub = arr[max(0, y0):max(0, y1), max(0, x0):max(0, x1), 3]
            return int((sub > 60).sum())
        lim = 4 if Wd < 1200 else 16
        for nome, c, _ in T_:
            if alfa(c, f) > lim:
                viol.append(("texto×aparato", nome, ""))
        for s_, c in S_:
            if not getattr(s_, "_toca", False) and alfa(c, 0.05) > lim:
                viol.append(("seta×aparato", "seta", ""))
    for v in viol:
        k_ = (self._aid,) + v
        if k_ not in self.caixa_viol:
            self.caixa_viol[k_] = self.t
            print(f"[caixa] {self.lote} {self._aid} {self.t:.2f} {v[0]} {v[1]!r} {v[2]!r}")


_play0 = Base.play


def _play85(self, *a, **k):
    _play0(self, *a, **k)
    if os.environ.get("SO_AUDITORIA") == "1" or STILL is not None:
        return
    if not hasattr(self, "caixa_viol"):
        self.caixa_viol, self._ult_cx = {}, -1
    if self.nq // FPS != self._ult_cx and self._aid is not None:
        self._ult_cx = self.nq // FPS
        try:
            _caixas(self)
        except Exception as e:
            print(f"[caixa] erro {e}")


Base.play = _play85
_fim0 = Base.fim


def _fim85(self):
    _fim0(self)
    print(f"[caixa-total] {self.lote} {len(getattr(self, 'caixa_viol', {}))}")


Base.fim = _fim85
_an0 = Base.an


def _an85(self, aid):
    vivos = [a for a in self.aps if a.al.get_value() > 0.001 and not getattr(a, "_fica", False)]
    if vivos and self._aid is not None:
        print(f"[fantasma] {self.lote} {aid} {len(vivos)} aparatos da âncora anterior ainda visíveis")
    _an0(self, aid)


Base.an = _an85
