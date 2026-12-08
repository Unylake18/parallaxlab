"""yt_0091 · utilitários do EP. 13 sobre o kit (k85/u85): cartão DADOS, rolagem da coluna (regra do handoff §4),
bancada de três molas, carrinhos, pêndulos, massas penduradas, contas e moléculas vivos (camada Three.js + rótulos Manim),
plano de configuração com rastro que esmaece, painel x(t), selos de escala."""
from u91 import *  # noqa: F401,F403
from k91 import _ntot  # noqa: F401
import k91

LIMA = "#B4F05A"
GRADE = "#1A4A58"
k91.COR_M.update({"L": LIMA, "Q": TURQ, "B": AMB})
COR_M = k91.COR_M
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
