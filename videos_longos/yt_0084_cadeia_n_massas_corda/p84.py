"""yt_0084 · peças coloridas, helpers de cena e o aparato do vídeo: cadeia de contas (EDO, RK4 h = 1/240 s), corda viva
com altura ampliada 3×, plano de configuração com a seta da aceleração, painel ω × n com grade própria e cursor n,
matrizes (Fx com colchetes), glyph map automático por forma de glifo."""
from k84 import *  # noqa: F401,F403
from k84 import _nglifos, _base_y, _assin, _Caneta  # noqa: F401

# ── peças coloridas (padrão Física II §2) ──
LIMA = "#B4F05A"
CONTA = "#2A3442"
CONTA_BRILHO = "#FFB3D4"
GRADE = "#1A4A58"
m_, k_, K_ = ("m", MAS), ("k", KM), (r"\kappa", KM)
x1_, x2_ = ("x_1", X1), ("x_2", X2)
w_, w0_ = (r"\omega", VEL), (r"\omega_0", VEL)
w2_, w02_ = (r"\omega^2", VEL), (r"\omega_0^2", VEL)
FT_, mu_, a_, L_ = ("F_T", FC), (r"\mu", MAS), ("a", GEO), ("L", GEO)
th_, ph_ = (r"\theta", ANG), (r"\varphi", ANG)
MM, KK, vv, xx = (r"\mathbf{M}", MAS), (r"\mathbf{K}", KM), (r"\mathbf{v}", X), (r"\mathbf{x}", X)
SEN, TG = r"\,\mathrm{sen}\,", r"\,\mathrm{tg}\,"
RADS, HZ, NM_, MS_ = r"\ \mathrm{rad/s}", r"\ \mathrm{Hz}", r"\ \mathrm{N/m}", r"\ \mathrm{m/s}"
TITULOS = {
    "A1": "RETOMADA",
    "B1-1": "AS EQUAÇÕES EM FORMA DE MATRIZ", "B1-2": "O QUE É UM MODO",
    "B1-3": "O DETERMINANTE ESCOLHE AS FREQUÊNCIAS", "B1-4": "O DETERMINANTE ENTREGA OS PADRÕES",
    "B2-1": "CONTAS NUM FIO ESTICADO", "B2-2": "TRÊS CONTAS: A MATRIZ DA CORDA", "B2-3": "O DETERMINANTE TRÊS POR TRÊS",
    "B2-4": "OS TRÊS MODOS DE TRÊS CONTAS", "B2-5": "PADRÕES PERPENDICULARES: PUXAR O MEIO",
    "B3-1": "OS MODOS SÃO SENOS AMOSTRADOS", "B3-2": "O SENO PASSA NO TESTE", "B3-3": "AS PONTAS ESCOLHEM OS ÂNGULOS",
    "B3-4": "A FÓRMULA DE TODOS OS MODOS E O TETO",
    "B4-1": "ENCHER A CORDA DE CONTAS", "B4-2": "A CONTA DO LIMITE", "B4-3": "A FÓRMULA DO ENSINO MÉDIO, DEDUZIDA",
    "B4-4": "O QUE A CORDA GANHA, O QUE A CADEIA GUARDA", "S1": "SÍNTESE",
}
SUB = 0.75          # descida das sublinhas (mesmo gatilho)


class C84(Base):
    """Cena do yt_0084 com os helpers de lote."""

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


def mat(linhas, env="bmatrix"):
    return r"\begin{%s}" % env + r"\\".join(" & ".join(r) for r in linhas) + r"\end{%s}" % env


def MX(tex, y, x=COLX, regras=REG_MK, idx=None, seqs=None, size=M_COL, topo=False):
    """Linha da coluna com matriz: alinhada à esquerda em x; y = linha de base (ou topo do bloco se topo=True)."""
    m = Fx(tex, regras=[(s, c, None) for s, c in regras], idx=idx, size=size, seqs=seqs)
    if topo:
        m.shift(RIGHT * (x - m.get_left()[0]) + UP * (y - m.get_top()[1]))
    else:
        poe(m, y, x)
    return m


# ═══════════════ cadeia de contas: EDO + RK4 ═══════════════
H_CAD = 1.0 / 240.0


def vmodo(N, n):
    j = np.arange(1, N + 1)
    return np.sin(j * n * np.pi / (N + 1))


def wn(n, N, w0):
    return 2.0 * w0 * np.sin(np.asarray(n, float) * np.pi / (2.0 * (N + 1)))


class Cadeia:
    """m ÿ_j = (F_T/a)(y_{j+1} − 2y_j + y_{j−1}) ⇔ ÿ_j = ω₀²(y_{j+1} − 2y_j + y_{j−1}), y₀ = y_{N+1} = 0.
    RK4 com h = 1/240 s (os quadros de 15 fps caem na grade: 16 passos por quadro). y em cm."""

    def __init__(self, N, w0, y0, v0=None, tmax=90.0, nome=""):
        self.N, self.w0, self.nome = N, float(w0), nome
        y0 = np.asarray(y0, float)
        v0 = np.zeros(N) if v0 is None else np.asarray(v0, float)
        n = int(round(tmax / H_CAD))
        h = H_CAD
        w2 = self.w0 ** 2

        def f(s):
            y, v = s[:N], s[N:]
            ye = np.empty(N + 2)
            ye[0] = ye[-1] = 0.0
            ye[1:-1] = y
            return np.concatenate([v, w2 * (ye[2:] - 2 * y + ye[:-2])])
        S = np.empty((n + 1, 2 * N))
        s = np.concatenate([y0, v0])
        S[0] = s
        for i in range(n):
            k1 = f(s)
            k2 = f(s + h / 2 * k1)
            k3 = f(s + h / 2 * k2)
            k4 = f(s + h * k3)
            s = s + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            S[i + 1] = s
        self.Y = S[:, :N]
        self.V = S[:, N:]
        self.tmax, self.h = n * h, h
        self.y0, self.v0 = y0, v0

    def y(self, t):
        t = min(max(0.0, float(t)), self.tmax)
        u = t / self.h
        i = int(np.floor(u + 1e-9))
        f = u - i
        if i >= len(self.Y) - 1:
            return self.Y[-1].copy()
        if f < 1e-6:
            return self.Y[i].copy()
        return (1 - f) * self.Y[i] + f * self.Y[i + 1]


def cad_modo(N, n, w0, amp=4.0, tmax=90.0, nome=""):
    """Modo n puro: condição inicial = vetor do modo × amp (cm), velocidade zero; anda pela EDO (RK4)."""
    return Cadeia(N, w0, amp * vmodo(N, n), tmax=tmax, nome=nome or f"N={N} modo {n}")


def cad_mistura(N, w0, comps, tmax=90.0, nome="mistura"):
    """comps = [(n, peso, fase)] com y = Σ peso·4 cm·v_n cos(ω_n t + fase): a condição inicial sai da fórmula exata."""
    y0, v0 = np.zeros(N), np.zeros(N)
    for n, a, fa in comps:
        v = 4.0 * a * vmodo(N, n)
        w = wn(n, N, w0)
        y0 += v * math.cos(fa)
        v0 += -v * w * math.sin(fa)
    return Cadeia(N, w0, y0, v0, tmax=tmax, nome=nome)


class Fonte:
    """Quem manda nas alturas da corda (cm): fonte f() trocada com mistura suave de rt segundos (troca de palco)."""

    def __init__(self, cena, N):
        self.c, self.N = cena, N
        self.f = lambda: np.zeros(N)
        self.g = None
        self.tb, self.rt = 0.0, 0.0
        self.cad, self.t0 = None, None

    def roda(self, cad, rt=0.0, de=0.0):
        """Liga a cadeia cad com relógio próprio a partir de agora (τ = tc − t0 + de)."""
        t0 = self.c.tc() - de
        nova = (lambda cc, tt: (lambda: cc.y(self.c.tc() - tt)))(cad, t0)
        self.cad, self.t0 = cad, t0
        print(f"[solta] {self.c.lote} {self.c._aid} {self.c.t:.2f} {cad.nome} N={cad.N} w0={cad.w0:g} h={cad.h:.5f}")
        return self.poe(nova, rt)

    def tau(self):
        return (self.c.tc() - self.t0) if self.t0 is not None else 0.0

    def pose(self, ys, rt=0.0):
        ys = np.asarray(ys, float)
        self.cad = None
        return self.poe(lambda: ys.copy(), rt)

    def poe(self, f, rt=0.0):
        self.g = self.f if rt > 0 else None
        self.f, self.tb, self.rt = f, self.c.tc(), rt
        return self

    def __call__(self):
        y = self.f()
        if self.g is not None:
            dt = self.c.tc() - self.tb
            if dt < self.rt:
                s = suave(dt / self.rt)
                return (1 - s) * self.g() + s * y
            self.g = None
        return y


ESC3 = 0.18            # altura ampliada 3×: 1 cm real = 0,18 u (a horizontal tem 1 u = 16,7 cm)


class Corda(VGroup):
    """Corda de contas viva: suportes de aço (faces em x0 e x1), fio leve, N contas, linha de equilíbrio tracejada.
    fonte() → alturas em cm; esc = u por cm (ESC3 = 0,18 na corda grande). Trackers: al (opacidade), dy (sobe/desce),
    nc (contas visíveis, para a corda nascer conta a conta)."""

    def __init__(self, cena, N, fonte, x0=-7.0, x1=-1.0, yf=1.5, esc=ESC3, r=None, hsup=0.9, legenda=True,
                 eq=True, sup=True, wfio=2.0, nome="", brilho=True):
        super().__init__()
        self._c = (lambda c_: (lambda: c_))(cena)
        self.N, self.x0, self.x1, self.yf, self.esc, self.nome = N, x0, x1, yf, esc, nome
        self._fonte = (lambda f_: (lambda: f_))(fonte)
        self.xs = np.linspace(x0, x1, N + 2)[1:-1]
        r = r if r is not None else (0.13 if N <= 10 else max(0.045, 0.13 * 12 / N))
        self.r = r
        self.al = ValueTracker(1.0)
        self.alc = ValueTracker(1.0)        # só fio, contas e linha de equilíbrio (troca de N sem piscar os suportes)
        self.dy = ValueTracker(0.0)
        self.dx = ValueTracker(0.0)         # deslocamento horizontal (palco que desliza)
        self._dxa = 0.0
        self.nc = ValueTracker(float(N))
        self.sup = VGroup()
        if sup:
            for xf, sg in ((x0, -1), (x1, 1)):
                w = 0.16 if hsup >= 0.6 else 0.12
                xc = xf - w / 2 if sg < 0 else xf + w / 2
                corpo = Rectangle(width=w, height=2 * hsup).set_fill(PAREDE, 1).set_stroke(STEEL, 1.4).move_to(P3(xc, yf))
                face = Line(P3(xf, yf - hsup), P3(xf, yf + hsup), stroke_width=2.0, color="#8C97A8")
                self.sup.add(VGroup(corpo, face))
        self.eq = tracejado((x0, yf), (x1, yf), WH, 1.2, 0.35, dash=0.12) if eq else VGroup()
        self.fio = VMobject().set_stroke(STEEL, wfio)
        self.fio.joint_type = LineJointType.ROUND
        self.contas = VGroup()
        self.brilhos = VGroup()
        sw = 1.8 if N < 20 else 1.0
        for _ in range(N):
            self.contas.add(Circle(radius=r).set_fill(CONTA, 1).set_stroke(MAS, sw))
            if brilho and N < 20:
                self.brilhos.add(Arc(radius=r * 0.62, start_angle=1.75, angle=1.05).set_stroke(CONTA_BRILHO, 1.3, 0.75))
        self.leg = VGroup()
        if legenda:
            t = txt("ALTURA AMPLIADA 3×", 12.0, GEO, op=0.85, up=False)
            t.move_to(P3((x0 + x1) / 2, yf + 1.05))
            t._mini_cartao = True
            t._coluna = False
            self.leg.add(t)
        self.add(self.sup, self.eq, self.fio, self.contas, self.brilhos, self.leg)
        for x in self.sup.get_family():
            x._persiste_sup = True
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def fonte(self):
        return self._fonte()()

    def alturas(self):
        return np.asarray(self.fonte(), float) * self.esc

    def atualiza(self):
        a0, dy = self.al.get_value(), self.dy.get_value()
        dx = self.dx.get_value()
        if abs(dx - self._dxa) > 1e-9:
            dd = dx - self._dxa
            self.sup.shift(RIGHT * dd)
            self.eq.shift(RIGHT * dd)
            self.leg.shift(RIGHT * dd)
            self._dxa = dx
        a = a0 * self.alc.get_value()
        ys = self.alturas() + self.yf + dy
        nc = self.nc.get_value()
        xs_f = [self.x0 + dx] + list(self.xs + dx) + [self.x1 + dx]
        ys_f = [self.yf + dy] + list(ys) + [self.yf + dy]
        self.fio.set_points_as_corners([P3(x, y) for x, y in zip(xs_f, ys_f)]).set_stroke(STEEL, opacity=a)
        for i, c in enumerate(self.contas):
            vis = a * float(min(1.0, max(0.0, nc - i)))
            c.move_to(P3(self.xs[i] + dx, ys[i]))
            c.set_fill(CONTA, vis).set_stroke(MAS, opacity=vis)
            if i < len(self.brilhos):
                self.brilhos[i].move_arc_center_to(P3(self.xs[i] + dx, ys[i]))
                self.brilhos[i].set_stroke(opacity=0.75 * vis)
        for g in self.sup.get_family():
            if isinstance(g, VMobject) and len(g.points):
                g.set_stroke(opacity=a0)
                if isinstance(g, Rectangle):
                    g.set_fill(opacity=a0)
        if len(self.eq.submobjects) or len(getattr(self.eq, "points", [])):
            self.eq.set_stroke(opacity=0.35 * a)
        for t in self.leg:
            t.set_opacity(0.85 * a0)
        c_ = self._c()
        if self.nome and c_ is not None and getattr(c_, "_em_play", False):
            q = c_.nq
            if not c_.log_din or c_.log_din[-1][1] != q or c_.log_din[-1][2] != self.nome:
                c_.log_din.append((c_.lote, q, self.nome, [r4(v, 5) for v in np.asarray(self.fonte(), float)]))
        return self

    def pos(self, j):
        """Centro da conta j (1 … N) em cena."""
        return self.contas[j - 1].get_center()


def suporte_par(x0, x1, yf, hsup=0.9):
    """Só os suportes (para a corda que troca de N mantendo os suportes fixos)."""
    g = VGroup()
    for xf, sg in ((x0, -1), (x1, 1)):
        w = 0.16 if hsup >= 0.6 else 0.12
        xc = xf - w / 2 if sg < 0 else xf + w / 2
        g.add(VGroup(Rectangle(width=w, height=2 * hsup).set_fill(PAREDE, 1).set_stroke(STEEL, 1.4).move_to(P3(xc, yf)),
                     Line(P3(xf, yf - hsup), P3(xf, yf + hsup), stroke_width=2.0, color="#8C97A8")))
    return g


class SenoCorda(VMobject):
    """Seno contínuo sen(nπx/L) por cima da corda, com a amplitude da própria corda (passa pelo centro das contas) e
    traçado da ponta esquerda à direita pelo tracker s (0 → 1)."""

    def __init__(self, corda, n, cor=X, w=2.6, op=0.9, ref=None):
        super().__init__()
        self.cd, self.n = corda, n
        self.s = ValueTracker(0.0)
        self.set_stroke(cor, w, op)
        self.cor, self.w, self.op = cor, w, op
        N = corda.N
        sj = vmodo(N, n)
        self.jref = int(np.argmax(np.abs(sj))) if ref is None else ref
        self.sref = sj[self.jref]
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        cd = self.cd
        s1 = self.s.get_value()
        amp = cd.alturas()[self.jref] / self.sref
        if s1 <= 1e-4:
            self.set_points_as_corners([P3(cd.x0 + cd.dx.get_value(), cd.yf), P3(cd.x0 + cd.dx.get_value() + 1e-4, cd.yf)]).set_stroke(opacity=0)
            return self
        u = np.linspace(0, s1, max(8, int(260 * s1)))
        xs = cd.x0 + cd.dx.get_value() + (cd.x1 - cd.x0) * u
        ys = cd.yf + cd.dy.get_value() + amp * np.sin(self.n * np.pi * u)
        self.set_points_as_corners([P3(a, b) for a, b in zip(xs, ys)]).set_stroke(self.cor, self.w, self.op * cd.al.get_value())
        return self


# ═══════════════ plano de configuração (B1-2 a B1-4) ═══════════════
AM = np.array([[40.0, -24.0], [-24.0, 40.0]])      # M⁻¹K em s⁻²
OXP, OYP, RP = -3.5, -1.5, 1.9
ESC_A = 0.65 / 40.0


class PlanoCfg(VGroup):
    """Plano (x₁, x₂), 1 u = 4 cm; ponto P laranja (pfun() → (x₁, x₂) em u) e a seta verde a = −M⁻¹K x
    (escala 0,65/40 u por s⁻²·u). Trackers d11 e d1m acendem as diagonais (laranja cheio, 2,6 px)."""

    def __init__(self, cena, pfun):
        super().__init__()
        self._pf = (lambda f_: (lambda: f_))(pfun)
        ox, oy, R = OXP, OYP, RP
        self.eixos = VGroup(seg((ox - R, oy), (ox + R, oy), DIM, 2.0), SetaF((ox + R - 0.05, oy), (ox + R + 0.2, oy), DIM, w=2.0, ponta=0.16, larg=0.13),
                            seg((ox, oy - R), (ox, oy + R), DIM, 2.0), SetaF((ox, oy + R - 0.05), (ox, oy + R + 0.2), DIM, w=2.0, ponta=0.16, larg=0.13))
        for x in self.eixos.get_family():
            x._eixo = True
        self.rx1 = rot([x1_], ox + R + 0.42, oy, size=26, ha="left")
        self.rx2 = rot([x2_], ox + 0.16, oy + R + 0.26, size=26, ha="left")
        for r_ in (self.rx1, self.rx2):
            r_._coluna = False
        self.guia = DashedVMobject(Circle(radius=1.2).move_to(P3(ox, oy)), num_dashes=44, dashed_ratio=0.45).set_stroke(WH, 1.2, 0.4)
        e = R / math.sqrt(2)
        self.dg = VGroup()
        self.dl = VGroup()
        self.d11, self.d1m = ValueTracker(0.0), ValueTracker(0.0)
        for sg in (1, -1):
            a_, b_ = (ox - e, oy - sg * e), (ox + e, oy + sg * e)
            self.dg.add(tracejado(a_, b_, WH, 1.2, 0.3, dash=0.12))
            self.dl.add(seg(a_, b_, X, 2.6, 0.0))
        self.P = Dot(radius=0.1, color=X).set_z_index(6)
        self.lig = VMobject().set_stroke(WH, 1.2, 0.7)
        self.seta = SetaViva(lambda: self._seta(), ACC, w=3.2, ponta=0.2, larg=0.16, minimo=0.04)
        self.seta.set_z_index(7)
        self.ra = Fm([(r"\mathbf{a}", ACC)], size=24, caneta=False)
        self.ra._coluna = False
        self.add(self.dg, self.dl, self.guia, self.eixos, self.rx1, self.rx2, self.lig, self.P, self.seta, self.ra)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def p(self):
        x, y = self._pf()()
        return float(x), float(y)

    def _seta(self):
        x, y = self.p()
        a = -AM @ np.array([x, y]) * ESC_A
        return ((OXP + x, OYP + y), (OXP + x + a[0], OYP + y + a[1]))

    def atualiza(self):
        x, y = self.p()
        P = P3(OXP + x, OYP + y)
        self.P.move_to(P)
        r = math.hypot(x, y)
        if r > 0.06:
            n = max(2, int(r / 0.09))
            pts = []
            self.lig.clear_points()
            for k in range(n):
                if k % 2 == 0:
                    a, b = k / n, min(1.0, (k + 1) / n)
                    self.lig.start_new_path(P3(OXP + x * a, OYP + y * a))
                    self.lig.add_line_to(P3(OXP + x * b, OYP + y * b))
            self.lig.set_stroke(WH, 1.2, 0.7)
        else:
            self.lig.set_points_as_corners([P, P + RIGHT * 1e-4]).set_stroke(opacity=0)
        a = -AM @ np.array([x, y]) * ESC_A
        na = math.hypot(*a)
        if na > 0.05:
            u = a / na
            self.ra.move_to(P3(OXP + x + a[0] + 0.5 * u[0] + 0.1, OYP + y + a[1] + 0.5 * u[1] + 0.08)).set_opacity(1)
        else:
            self.ra.set_opacity(0)
        for ln, tr in zip(self.dl, (self.d11, self.d1m)):
            ln.set_stroke(X, 2.6, tr.get_value())
        return self


# ═══════════════ painel ω × n (B3-4 a B4-4) ═══════════════
OXW, OYW, SN, SW = -7.0, -3.0, 0.5, 1.0 / 8.0       # 0,5 u por modo; 1 u = 8 rad/s


def painel_wn():
    """Eixos, marcas e grade própria (#1A4A58) só dentro do painel (n até 12, ω até 24 rad/s)."""
    g = VGroup()
    grade = VGroup()
    for i in range(1, 13):
        grade.add(seg((OXW + SN * i, OYW), (OXW + SN * i, OYW + 24 * SW), GRADE, 1.3, 0.9))
    for i in range(1, 7):
        grade.add(seg((OXW, OYW + 4 * i * SW), (OXW + SN * 12, OYW + 4 * i * SW), GRADE, 1.3, 0.9))
    eixos = VGroup(seg((OXW, OYW), (OXW + SN * 12 + 0.1, OYW), DIM, 2.0),
                   SetaF((OXW + SN * 12 + 0.05, OYW), (OXW + SN * 12 + 0.3, OYW), DIM, w=2.0, ponta=0.16, larg=0.13),
                   seg((OXW, OYW), (OXW, OYW + 24 * SW + 0.1), DIM, 2.0),
                   SetaF((OXW, OYW + 24 * SW + 0.05), (OXW, OYW + 24 * SW + 0.3), DIM, w=2.0, ponta=0.16, larg=0.13))
    for x in eixos.get_family():
        x._eixo = True
    rn = rot([("n", WH)], OXW + SN * 12 + 0.5, OYW, size=26)
    rw = rot([w_], OXW + 0.2, OYW + 24 * SW + 0.32, size=26, ha="left")
    mk = VGroup()
    for i in (2, 4, 6, 8, 10, 12):
        mk.add(seg((OXW + SN * i, OYW - 0.06), (OXW + SN * i, OYW + 0.06), DIM, 1.5))
        mk.add(ta(str(i), 14, DIM, bold=False, minimo=17.0).move_to(P3(OXW + SN * i, OYW - 0.27)))
    for v in (8, 16, 24):
        mk.add(seg((OXW - 0.06, OYW + v * SW), (OXW + 0.06, OYW + v * SW), DIM, 1.5))
        mk.add(ta(str(v), 14, DIM, bold=False, minimo=17.0).move_to(P3(0, OYW + v * SW)).align_to(P3(OXW - 0.12, 0), RIGHT))
    for r_ in (rn, rw):
        r_._coluna = False
    g.add(grade, eixos, rn, rw, mk)
    g.grade = grade
    return g


class ArcoWN(VGroup):
    """Arco ω_n = 2ω₀ sen(nπ/2(N+1)) traçado pelo cursor n (tracker nc) da esquerda para a direita; pontos n = 1 … N
    acendem quando o cursor passa (só os que cabem: ω ≤ 24 rad/s). al = opacidade (arcos antigos)."""

    def __init__(self, N, w0, cor=VEL, w=3.0, r=0.07, pts=True, nmax=12.0):
        super().__init__()
        self.N, self.w0 = N, w0
        self.nc = ValueTracker(0.0)
        self.al = ValueTracker(1.0)
        self.alp = ValueTracker(1.0)      # opacidade só dos pontos (arcos antigos ficam sem pontos)
        self.nfim = min(N + 1.0, nmax)
        self.curva = VMobject().set_stroke(cor, w, 1.0)
        self.curva.joint_type = LineJointType.ROUND
        self.cor, self.w = cor, w
        self.pts = VGroup()
        self.ns = [n for n in range(1, N + 1) if n <= nmax and wn(n, N, w0) <= 24.0 + 1e-9] if pts else []
        for n in self.ns:
            self.pts.add(Dot(P3(OXW + SN * n, OYW + wn(n, N, w0) * SW), radius=r, color=cor))
        self.add(self.curva, self.pts)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        n1, a = min(self.nc.get_value(), self.nfim), self.al.get_value()
        if n1 <= 1e-3:
            self.curva.set_points_as_corners([P3(OXW, OYW), P3(OXW + 1e-4, OYW)]).set_stroke(opacity=0)
        else:
            nn = np.linspace(0, n1, max(8, int(60 * n1)))
            ww = wn(nn, self.N, self.w0)
            ok = ww <= 24.0 + 1e-9
            nn, ww = nn[ok], ww[ok]
            if len(nn) < 2:
                nn, ww = np.array([0, 1e-4]), np.array([0, 0])
            self.curva.set_points_as_corners([P3(OXW + SN * x, OYW + y * SW) for x, y in zip(nn, ww)]).set_stroke(self.cor, self.w, a)
        for n, d in zip(self.ns, self.pts):
            d.set_opacity(a * self.alp.get_value() if n1 >= n - 1e-6 else 0.0)
        return self

    def tracar(self, rt=None):
        rt = rt if rt is not None else max(1.2, 0.35 * self.nfim)
        return self.nc.animate(rate_func=linear, run_time=rt).set_value(self.nfim)


class RetaWN(VMobject):
    """Reta ω = nπv/L (π rad/s por modo, v = 1,0 m/s, L = 1,0 m), tracejada violeta, traçada pelo cursor n."""

    def __init__(self):
        super().__init__()
        self.nc = ValueTracker(0.0)
        self.nfim = 24.0 / math.pi
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        n1 = min(self.nc.get_value(), self.nfim)
        if n1 <= 1e-3:
            self.set_points_as_corners([P3(OXW, OYW), P3(OXW + 1e-4, OYW)]).set_stroke(VEL, 0, 0)
            return self
        self.clear_points()
        L_ = math.hypot(SN * n1, math.pi * n1 * SW)
        d = 0.14
        k = 0.0
        while k < L_ - 1e-6:
            a, b = k / L_, min(L_, k + d * 0.55) / L_
            self.start_new_path(P3(OXW + SN * n1 * a, OYW + math.pi * n1 * a * SW))
            self.add_line_to(P3(OXW + SN * n1 * b, OYW + math.pi * n1 * b * SW))
            k += d
        self.set_stroke(VEL, 2.4, 0.95)
        return self


# ═══════════════ bancada longitudinal do T1 (solução exata: soma dos modos) ═══════════════
W1T, W2T = 4.0, 8.0


class ExatoT1:
    """x₁ = A₁ cos 4t + A₂ cos 8t, x₂ = A₁ cos 4t − A₂ cos 8t (cm); B1-1.p1: A₁ = A₂ = 3 cm (x₁ = 6, x₂ = 0 do repouso)."""

    def __init__(self, A1=3.0, A2=3.0, nome="T1 exato"):
        self.A1, self.A2, self.nome = A1, A2, nome
        self.y0, self.kap, self.h = (A1 + A2, A1 - A2, 0.0, 0.0), KAP, 0.0

    def x1(self, t):
        t = np.asarray(t, float)
        return self.A1 * np.cos(W1T * t) + self.A2 * np.cos(W2T * t)

    def x2(self, t):
        t = np.asarray(t, float)
        return self.A1 * np.cos(W1T * t) - self.A2 * np.cos(W2T * t)

    def e1(self, t):
        return 0.0

    e2 = e1


class ModoT1(ExatoT1):
    """Modo puro do T1 que começa no equilíbrio: x = A·d·sen(ω t) (d = (1, 1) ou (1, −1))."""

    def __init__(self, A, sgn, nome="modo T1"):
        super().__init__(0, 0, nome)
        self.A, self.sgn = A, sgn
        self.w = W1T if sgn > 0 else W2T
        self.y0 = (0.0, 0.0, A * self.w, sgn * A * self.w)

    def x1(self, t):
        return self.A * np.sin(self.w * np.asarray(t, float))

    def x2(self, t):
        return self.sgn * self.A * np.sin(self.w * np.asarray(t, float))


def bancadaT1(cena, piso=1.0, ox=0.0, s=1.0, nome="", rot=True, num=True, d1=None, d2=None):
    mov = Mov(cena, 0.0, 0.0)
    bc = Banc(cena, piso, d1 or mov.d1, d2 or mov.d2, ox=ox, s=s, rot=rot, num=num, nome=nome, meio="fraca", kw=1.7)
    return mov, bc


# ═══════════════ desenhos pequenos ═══════════════
def onda_icone(x0, x1, y, n, amp=0.12, cor=X, w=2.2):
    u = np.linspace(0, 1, 120)
    return pc(x0 + (x1 - x0) * u, y + amp * np.sin(n * np.pi * u), cor, w=w)


def violao_traco(cx, cy, s=1.0, cor=WH, w=2.2):
    """Contrabaixo/violão só de traço: corpo com cintura (uma curva fechada), f-holes, cavalete, estandarte, escala com
    pestana, voluta e quatro cordas (a de cima em GEO). Mesma caixa que o desenho antigo: de cy − 1,28 s a cy + 3,17 s."""
    from scipy.interpolate import CubicSpline
    ky = [-1.28, -1.12, -0.72, -0.28, 0.06, 0.42, 0.80, 1.02, 1.10]
    kw_ = [0.0, 0.60, 0.86, 0.72, 0.52, 0.58, 0.64, 0.42, 0.0]
    sp = CubicSpline(ky, kw_, bc_type="natural")
    yy = np.linspace(-1.28, 1.10, 90)
    hw = np.clip(sp(yy), 0, None)
    pts = [P3(cx + h * s, cy + y * s) for y, h in zip(yy, hw)] + [P3(cx - h * s, cy + y * s) for y, h in zip(yy[::-1], hw[::-1])]
    corpo = VMobject().set_points_as_corners(pts + [pts[0]]).set_stroke(cor, w).set_fill(opacity=0)
    corpo.joint_type = LineJointType.ROUND
    fh = VGroup()
    for sg in (-1, 1):
        t = np.linspace(0, 1, 30)
        fx = cx + sg * (0.26 + 0.05 * np.sin(2 * np.pi * t)) * s
        fy = cy + (-0.18 + 0.52 * t - 0.26) * s
        fh.add(VMobject().set_points_as_corners([P3(a_, b_) for a_, b_ in zip(fx, fy)]).set_stroke(cor, w * 0.7))
    cavalete = VGroup(seg((cx - 0.22 * s, cy - 0.30 * s), (cx + 0.22 * s, cy - 0.30 * s), cor, w * 0.9),
                      seg((cx - 0.22 * s, cy - 0.30 * s), (cx - 0.26 * s, cy - 0.40 * s), cor, w * 0.8),
                      seg((cx + 0.22 * s, cy - 0.30 * s), (cx + 0.26 * s, cy - 0.40 * s), cor, w * 0.8))
    estand = VMobject().set_points_as_corners([P3(cx - 0.12 * s, cy - 1.0 * s), P3(cx + 0.12 * s, cy - 1.0 * s),
                                                P3(cx + 0.07 * s, cy - 0.62 * s), P3(cx - 0.07 * s, cy - 0.62 * s), P3(cx - 0.12 * s, cy - 1.0 * s)]).set_stroke(cor, w * 0.8)
    escala = VMobject().set_points_as_corners([P3(cx - 0.11 * s, cy + 0.98 * s), P3(cx - 0.07 * s, cy + 2.95 * s), P3(cx + 0.07 * s, cy + 2.95 * s),
                                               P3(cx + 0.11 * s, cy + 0.98 * s)]).set_stroke(cor, w)
    pestana = seg((cx - 0.08 * s, cy + 2.95 * s), (cx + 0.08 * s, cy + 2.95 * s), cor, w * 1.2)
    voluta = Arc(radius=0.14 * s, start_angle=-PI / 2, angle=1.6 * PI, arc_center=P3(cx, cy + 3.03 * s)).set_stroke(cor, w * 0.9)
    cravs = VGroup(*[seg((cx + sg * 0.07 * s, cy + (2.8 + 0.1 * k) * s), (cx + sg * 0.16 * s, cy + (2.8 + 0.1 * k) * s), cor, w * 0.8)
                     for sg in (-1, 1) for k in (0, 1)])
    g = VGroup(corpo, *fh, cavalete, estand, escala, pestana, voluta, cravs)
    for e in g:
        e.set_fill(opacity=0)
    corda = VGroup(*[seg((cx + dx * s, cy - 0.62 * s), (cx + dx * 0.6 * s, cy + 2.95 * s), GEO if dx == 0.045 else mix(GEO, "#1A2230", 0.35), 1.2)
                     for dx in (-0.045, -0.015, 0.015, 0.045)])
    corda._trac = False
    return g, corda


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
class PCtl:
    """P(t) em u (1 u = 4 cm): função do tempo relativo trocada com mistura suave (rt). Bancada e plano leem daqui."""

    def __init__(self, cena):
        self.c = cena
        self.F = lambda T: (0.0, 0.0)
        self.G, self.tb, self.rt = None, 0.0, 0.0
        self.t0 = 0.0

    def poe(self, frel, rt=0.0):
        t0 = self.c.tc()
        self.G = self.F if rt > 0 else None
        self.F = (lambda f_, tt: (lambda T: f_(T - tt)))(frel, t0)
        self.tb, self.rt, self.t0 = t0, rt, t0
        return self

    def __call__(self):
        T = self.c.tc()
        x, y = self.F(T)
        if self.G is not None:
            dt = T - self.tb
            if dt < self.rt:
                s = suave(dt / self.rt)
                gx, gy = self.G(T)
                return ((1 - s) * gx + s * x, (1 - s) * gy + s * y)
            self.G = None
        return (x, y)

    def tau(self):
        return self.c.tc() - self.t0


def guardados():
    """Rótulos ω₁ = 4,0 e ω₂ = 8,0 guardados pequenos no canto inferior esquerdo (A1 → B1-3)."""
    pares = [(r"\omega_1", VEL), (r"=4{,}0", WH), r"\qquad", (r"\omega_2", VEL), (r"=8{,}0", WH)]
    g = Fm(pares, size=24, caneta=False)
    poe_em(g, -7.4, -3.35, "left")
    g._coluna = False
    g._pares = pares
    return g



# ═══════════════ cartão ENSINO MÉDIO (grande no B4-3, mini no slot do canto inferior direito) ═══════════════
def linhas_em(size):
    return [Fm([("f_n", VEL), "=", r"n\,", ("v", VEL), r"/\,2", L_], size=size, caneta=False),
            Fm([("v", VEL), "=", RZ([FT_, "/", mu_], size=size)], size=size, caneta=False),
            txt("NÓS NAS PONTAS", 12.5 if size < 26 else 15.5, X, up=False)]


def cartao_em(grande=True, oks=()):
    """Grande: canto superior esquerdo (x de −7,2 a −3,9, topo 3,2). Mini: slot (x de 5,3 a 7,0, topo −2,3)."""
    if grande:
        x0, y0, w, size, dy, h = -7.2, 3.2, 3.3, 30, 0.62, 2.45
        tsz = 13.5
    else:
        x0, y0, w, size, dy, h = 5.0, -2.0, 2.15, 22, 0.33, 1.4
        tsz = 12.0
    box = RoundedRectangle(corner_radius=0.1, width=w, height=h).set_stroke(GEO, 1.8).set_fill(CARD, 0.96)
    box.move_to(P3(x0 + w / 2, y0 - h / 2))
    tit = txt("ENSINO MÉDIO", tsz, GEO, up=False)
    tit.move_to(P3(0, y0 - (0.26 if grande else 0.17))).align_to(P3(x0 + 0.16, 0), LEFT)
    tit._mini_cartao = True
    ls = linhas_em(size)
    g = VGroup(box, tit)
    chks = VGroup()
    for i, l_ in enumerate(ls):
        yy = y0 - (0.85 if grande else 0.55) - dy * i
        poe_em(l_, x0 + 0.2, yy - (0.1 if grande else 0.06), "left")
        for x in l_.get_family():
            x._mini_cartao = True
            x._coluna = False
        g.add(l_)
        chks.add(check_vec(x0 + w - (0.3 if grande else 0.2), yy, s=0.22 if grande else 0.16, cor=TURQ, w=3.2 if grande else 2.6))
    g.set_z_index(25)
    box.set_z_index(24)
    chks.set_z_index(26)
    g.chks = chks
    g.ls = ls
    return g


class VetorY(VGroup):
    """Vetor y em barras (correção 4 do handoff final): três barras verticais (largura 0,5 u), alturas y_j AO VIVO
    (as mesmas da corda ampliada), base em y = base; al = opacidade."""

    def __init__(self, corda, xs=(-5.2, -4.2, -3.2), base=-2.2, w=0.5):
        super().__init__()
        self._cd = (lambda c_: (lambda: c_))(corda)
        self.xs, self.base, self.w = list(xs), base, w
        self.al = ValueTracker(1.0)
        self.bars = [Rectangle(width=w, height=0.02).set_fill(X, 0.9).set_stroke(width=0) for _ in self.xs]
        self.linha = seg((xs[0] - 0.4, base), (xs[-1] + 0.4, base), DIM, 1.4)
        self.add(self.linha, *self.bars)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        h = self._cd().alturas()
        a = self.al.get_value()
        for b, x, hh in zip(self.bars, self.xs, h):
            hh = float(hh)
            ht = max(abs(hh), 0.012)
            b.stretch_to_fit_height(ht)
            b.move_to(P3(x, self.base + (hh / 2 if abs(hh) > 0.012 else 0.006)))
            b.set_fill(X, 0.9 * a)
        self.linha.set_stroke(DIM, 1.4, a)
        return self
