"""yt_0082 · peças coloridas, helpers de cena e estados de emenda entre lotes (PB1→PB2, PB2→PB3)."""
from k82 import *  # noqa: F401,F403
from k82 import _nglifos, _base_y  # noqa: F401

# ── peças coloridas (padrão Física II §2 + handoff v1.1 §0.4) ──
m_, k_, K_ = ("m", MAS), ("k", KM), (r"\kappa", KM)
x1_, x2_ = ("x_1", X1), ("x_2", X2)
a1_, a2_ = (r"\ddot{x}_1", ACC), (r"\ddot{x}_2", ACC)
q1_, q2_ = ("q_1", X), ("q_2", X)
qa1_, qa2_ = (r"\ddot{q}_1", ACC), (r"\ddot{q}_2", ACC)
A1_, A2_ = ("A_1", X), ("A_2", X)
w_, w1_, w2_ = (r"\omega", VEL), (r"\omega_1", VEL), (r"\omega_2", VEL)
T1_, T2_, T_ = ("T_1", VEL), ("T_2", VEL), ("T", VEL)
p1_, p2_ = (r"\varphi_1", ANG), (r"\varphi_2", ANG)
F_ = lambda s: (s, FC)
CM, KG, NM, RADS, HZ, SS = r"\ \mathrm{cm}", r"\ \mathrm{kg}", r"\ \mathrm{N/m}", r"\ \mathrm{rad/s}", r"\ \mathrm{Hz}", r"\ \mathrm{s}"
TITULOS = {
    "A1": "UM BLOCO VIRA DOIS",
    "B1-1": "A MONTAGEM: DUAS COORDENADAS", "B1-2": "AS FORÇAS NO BLOCO DA ESQUERDA",
    "B1-3": "AS FORÇAS NO BLOCO DA DIREITA", "B1-4": "ACOPLADAS: UM BLOCO SOZINHO NÃO FUNCIONA",
    "B2-1": "A SOMA: A MOLA DO MEIO SOME", "B2-2": "A DIFERENÇA: A MOLA DO MEIO CONTA EM DOBRO",
    "B2-3": "AS COORDENADAS NORMAIS", "B2-4": "OS DOIS RITMOS",
    "B3-1": "O PRIMEIRO MODO NORMAL: EM FASE", "B3-2": "O SEGUNDO MODO NORMAL: EM OPOSIÇÃO",
    "B3-3": "O QUE É UM MODO NORMAL", "B3-4": "POR QUE O SEGUNDO É MAIS RÁPIDO",
    "B4-1": "O MOVIMENTO GERAL: SOMA DOS MODOS", "B4-2": "DESMONTANDO A BAGUNÇA DO COMEÇO",
    "B4-3": "MODO 1 + MODO 2 = A BANCADA DE VERDADE", "B4-4": "A BAGUNÇA NO PLANO: SOMA DE DUAS SETAS",
    "B4-5": "APLICAÇÃO: A MOLÉCULA DE DOIS ÁTOMOS", "S1": "SÍNTESE",
}
SUB = 0.32          # recuo das sublinhas que começam com "="


def RQ(*pares):
    """Raiz colorida como peça de Fm."""
    return RZ(list(pares))


class C82(Base):
    """Cena do yt_0082 com os helpers de lote."""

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
        """Linha com peças que voam do desenho (TransformFromCopy) e o resto na caneta."""
        r = ritmo if ritmo is not None else min(1.6, self.ritmo_ate(F, extra_t=0.9))
        return self.escreve(F, voos=voos, ritmo=r, nota=nota)

    # ── bancada viva padrão ──
    def bancada(self, piso=1.0, x1=0.0, x2=0.0, nome="bancada", **kw):
        mov = Mov(self, x1, x2)
        bc = Banc(self, piso, mov.d1, mov.d2, nome=nome, **kw)
        return mov, bc

    def rots_ja(self, bc):
        for r_ in bc.rots:
            ja_escrita(r_)
            self.add(r_)
        return bc.rots

    def painel_x(self, mov, dash2=False, ox=-7.0, oy=-2.0, st=2.0, legenda=True, ini2=None):
        pn = PainelT(ox, oy, 1.6, cmu=4.0, st=st)
        c1 = pn.curva(mov.f1, mov.tau, X1, w=3.4, chave=mov.chave)
        c2 = pn.curva(mov.f2, mov.tau, X2, w=(2.8 if dash2 else 3.6), dash=(0.16 if dash2 else None), chave=mov.chave, ini=ini2)
        cu = pn.cursor(mov.tau)
        lg = legenda_x(ox, oy) if legenda else VGroup()
        return pn, VGroup(c1, c2), cu, lg

    def paineis_q(self, mov):
        """Painéis q₁ (−7, −1) e q₂ (−7, −3): 1 u = 4 cm, 1 u = 0,5 s; rótulos à esquerda dos eixos."""
        p1 = PainelT(-7.0, -1.0, 1.2, roty=None, marcas=((4, "4 cm"),))
        p2 = PainelT(-7.0, -3.0, 0.6, roty=None, marcas=((2, "2 cm"),))
        f1 = lambda t: (mov.f1(t) + mov.f2(t)) / 2
        f2 = lambda t: (mov.f1(t) - mov.f2(t)) / 2
        c1 = p1.curva(f1, mov.tau, X, w=3.6, chave=mov.chave)
        c2 = p2.curva(f2, mov.tau, X, w=3.6, chave=mov.chave)
        r1 = rot([q1_], -7.45, 0.32, size=28)
        r2 = rot([q2_], -7.45, -2.30, size=28)
        cu1, cu2 = p1.cursor(mov.tau), p2.cursor(mov.tau)
        return (p1, p2), VGroup(c1, c2), VGroup(cu1, cu2), VGroup(r1, r2)


class ShiftMov:
    """Mesmo movimento, relógio deslocado: painéis que nascem no meio do movimento começam com o cursor à esquerda."""

    def __init__(self, mov, tb):
        self.mov, self.tb = mov, tb
        self.sf = math.inf          # v2: instante (no relógio do painel) em que a janela congela

    def tau(self):
        return min(self.sf, max(0.0, self.mov.tau() - self.tb))

    def f1(self, t):
        return self.mov.f1(np.asarray(t) + self.tb)

    def f2(self, t):
        return self.mov.f2(np.asarray(t) + self.tb)

    def chave(self):
        return (self.mov.chave(), self.tb)


def seta_forca(bc, qual, dx, y, pares, g):
    """Seta de força embaixo do piso saindo do centro do bloco (1 u = 0,3 N); g = tracker de crescimento 0→1.
    Rótulo além da ponta (à esquerda se dx < 0)."""
    xb = (lambda: bc.xb1()) if qual == 1 else (lambda: bc.xb2())
    s = SetaViva(lambda: ((xb(), y), (xb() + dx * g.get_value(), y)), FC, w=3.4, ponta=0.19, larg=0.16)
    r_ = Fm(pares, size=26, caneta=True)
    r_._coluna = False
    if dx < 0:
        poe_em(r_, xb() + dx - 0.14, y - 0.09, "right")
    else:
        poe_em(r_, xb() + dx + 0.14, y - 0.09, "left")
    return s, r_


def seta_x(x0, dx, y, pares, cor, size=26, w=3.2):
    s = SetaF((x0, y), (x0 + dx, y), cor, w=w, ponta=0.17, larg=0.15)
    r_ = Fm(pares, size=size, caneta=True)
    r_._coluna = False
    poe_em(r_, x0 + dx + (0.12 if dx >= 0 else -0.12), y - 0.09, "left" if dx >= 0 else "right")
    return s, r_


# ═══════════════ estados de emenda (o mesmo palco no último quadro de um lote e no 1º do seguinte) ═══════════════
def palco_b1_b2(cena):
    """Fim do PB1 = início do PB2: bancada parada em x₁ = 6, x₂ = 2 cm (rótulos), eixos do painel x(t) e legenda."""
    mov, bc = cena.bancada(1.0, 6.0, 2.0, nome="B2 bancada 6/2")
    pn, cs, cu, lg = cena.painel_x(mov)
    return mov, bc, pn, cs, cu, lg


def palco_b2_b3(cena):
    """Fim do PB2 = início do PB3: bancada parada no equilíbrio, com rótulos e o ponto da média."""
    mov, bc = cena.bancada(1.0, 0.0, 0.0, nome="B3 bancada")
    bc.med.set_value(1.0)
    bc.atualiza()
    return mov, bc


def ponto_plano(mov, cx, cy, ucm, r=0.08, rastro=0.16):
    """Ponto branco (x₁, x₂) no plano de configuração + rastro curto (últimos `rastro` s, branco 50 %)."""
    dot = Circle(radius=r).set_fill(WH, 1).set_stroke(WH, 0)
    dot.add_updater(lambda m: m.move_to(P3(cx + mov.d1() / ucm, cy + mov.d2() / ucm)))
    rc = VMobject().set_stroke(WH, 3.0, 0.5)

    def up(m):
        tt = mov.tau()
        if mov.ig is None or tt < 0.02:
            m.set_points_as_corners([P3(cx + mov.d1() / ucm, cy + mov.d2() / ucm)] * 2).set_stroke(opacity=0)
            return
        ts = np.linspace(max(0.0, tt - rastro), tt, 12)
        m.set_points_as_corners([P3(cx + a / ucm, cy + b / ucm) for a, b in zip(mov.f1(ts), mov.f2(ts))]).set_stroke(WH, 3.0, 0.5)
    rc.add_updater(up)
    dot.update(); up(rc)
    return dot, rc


def trilha(mov, cx, cy, ucm, cor=X, w=3.0, op=0.85):
    """Rastro permanente do ponto desde a soltura (vira a figura: diagonal no modo, arco de parábola na soma)."""
    tr = VMobject().set_stroke(cor, w, op)
    tr.joint_type = LineJointType.ROUND
    est = {"ig": None}

    def up(m):
        if mov.ig is None:
            return
        if est["ig"] is not mov.ig:
            est["ig"] = mov.ig
        tt = mov.tau()
        if tt < 0.02:
            m.set_points_as_corners([P3(cx, cy)] * 2).set_stroke(opacity=0)
            return
        ts = np.linspace(0.0, tt, max(3, min(900, int(tt * 60))))
        m.set_points_as_corners([P3(cx + a / ucm, cy + b / ucm) for a, b in zip(mov.f1(ts), mov.f2(ts))]).set_stroke(cor, w, op)
    tr.add_updater(up)
    up(tr)
    return tr


class SetaTracejada(VGroup):
    """Seta viva com haste tracejada (q₂ ao longo da outra diagonal no B4-4)."""

    def __init__(self, f, cor, w=3.0, ponta=0.17, larg=0.15, dash=0.12):
        super().__init__()
        self.haste, self.cab = VMobject(), VMobject()
        self.add(self.haste, self.cab)

        def up(m):
            r = f()
            a, b = np.array(r[0], float), np.array(r[1], float)
            d = b - a
            L_ = float(np.hypot(*d))
            if L_ < 0.05:
                m.haste.set_points_as_corners([P3(*a), P3(*a) + RIGHT * 1e-4]).set_stroke(cor, w, 0)
                m.cab.set_points_as_corners([P3(*a)] * 3).set_fill(cor, 0).set_stroke(width=0)
                return
            u = d / L_
            n_ = np.array([-u[1], u[0]])
            pt = min(ponta, 0.5 * L_)
            base = b - u * pt
            ss = np.linspace(0, L_ - pt, max(4, int((L_ - pt) / 0.01)))
            xs, ys = a[0] + u[0] * ss, a[1] + u[1] * ss
            tracos(m.haste, xs, ys, dash=dash, s0=ss)
            m.haste.set_stroke(cor, w, 1)
            lg = larg * pt / ponta
            m.cab.set_points_as_corners([P3(*b), P3(*(base + n_ * lg / 2)), P3(*(base - n_ * lg / 2)), P3(*b)]).set_fill(cor, 1).set_stroke(cor, 0.5, 1)
        self.add_updater(up)
        up(self)


# ═══════════════ v2 · diagrama de corpo livre ampliado (DCL) e ligação com a bancada ═══════════════
ESC_N = 0.15          # 1 u de seta = 0,15 N nos DCL


def bloco_g(w=1.2, h=0.9):
    """Bloco do T1 massa–mola (corpo escuro, tampa clara fina, borda rosa) em tamanho livre."""
    corpo = RoundedRectangle(corner_radius=0.07, width=w, height=h).set_fill(BLOCO, 1).set_stroke(MAS, 2.6)
    topo = RoundedRectangle(corner_radius=0.03, width=w - 0.18, height=0.06).set_fill(BLOCO_TOPO, 1).set_stroke(width=0)
    topo.move_to(corpo.get_top() + DOWN * 0.11)
    return VGroup(corpo, topo)


class Dcl(VGroup):
    """Bloco grande do diagrama de corpo livre: o centro é lido por get_center() (as setas seguem o bloco)."""

    def __init__(self, cx, cy, w=1.2, h=0.9):
        self.w, self.h = w, h
        self.blk = bloco_g(w, h).move_to(P3(cx, cy))
        self.mrot = Fm([("m", MAS)], size=34, caneta=True)
        self.mrot._coluna = False
        super().__init__(self.blk, self.mrot)
        self.mrot.move_to(P3(cx, cy - 0.02))

    def cx(self):
        return float(self.blk.get_center()[0])

    def cy(self):
        return float(self.blk.get_center()[1])


def seta_dcl(d, cx_off, cy_off, dirx, comp, g, cor=FC, w=3.6):
    """Seta de força do DCL: cauda em (centro + offset), sentido dirx (±1), comprimento = comp·g (u)."""
    s_ = SetaViva(lambda: ((d.cx() + cx_off, d.cy() + cy_off), (d.cx() + cx_off + dirx * comp * g.get_value(), d.cy() + cy_off)),
                  cor, w=w, ponta=0.19, larg=0.16)
    s_.set_z_index(6)
    return s_


class Lupa(VGroup):
    """Duas linhas tracejadas finas ligando o bloco da bancada ao DCL (o aluno liga os dois); tracker al = opacidade."""

    def __init__(self, bc, qual, d):
        super().__init__()
        self.al = ValueTracker(0.0)
        self.l1, self.l2 = VMobject(), VMobject()
        self.add(self.l1, self.l2)
        xb = (lambda: bc.xb1()) if qual == 1 else (lambda: bc.xb2())
        piso = bc.piso

        def up(m):
            a = m.al.get_value()
            for sg, l_ in ((-1, m.l1), (1, m.l2)):
                p0 = np.array([xb() + sg * 0.4, piso])
                p1 = np.array([d.cx() + sg * d.w / 2, d.cy() + d.h / 2])
                ln = float(np.hypot(*(p1 - p0)))
                ss = np.linspace(0.0, ln, 80)
                u = (p1 - p0) / max(ln, 1e-6)
                tracos(l_, p0[0] + u[0] * ss, p0[1] + u[1] * ss, dash=0.14, s0=ss)
                l_.set_stroke(GEO, 1.3, 0.7 * a).set_fill(opacity=0)
        self.add_updater(up)
        up(self)


def forca_dcl_rotulo(pares, x, y, ha="center", size=26):
    r_ = Fm(pares, size=size, caneta=True)
    r_._coluna = False
    poe_em(r_, x, y, ha)
    return r_
