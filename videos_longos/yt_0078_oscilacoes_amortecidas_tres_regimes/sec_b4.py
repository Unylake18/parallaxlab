"""yt_0078 · PB4 = B4-1 supercrítico · B4-2 crítico · B4-3 a corrida · B4-4 o carro (alvos 15–18) — preview v3.
v3: caneta no ritmo da fala (esc_fala: t_pena = 0,65·dur), laços de física com a curva já desenhada (só o cursor revarre),
B4-3 reinicia a corrida, B4-4 com vários passes (gasto → duro → no ponto) e corte da suspensão; bancada na largura dos alvos,
halo nos números do eixo, tracejada do equilíbrio fora do bloco.
v2 mantido: emendas sem sobreposição, curvas por cursor, corrida em 12 s, carro andando, contas inteiras."""
from k78 import *  # noqa: F401,F403

C_AGUA, C_OLEO, C_MEL, C_OT = LIQ_COR["ÁGUA"], LIQ_COR["ÓLEO"], LIQ_COR["MEL"], LIQ_COR["TURQ"]

# ── carro v3 (B4-4): escala 0,8 (1,2× o da v2: a largura útil entre a coluna e a margem limita), estrada e lombadas ──
S_CAR = 1.00                  # v4: carro 1,5x o da v2 (entra pela esquerda, para encostado na estrada que acaba 0,5 u antes da coluna)
HWC = 1.4 * S_CAR             # distância centro → roda, em cena
LH_C, LW_C = 0.14, 0.32       # altura e meia-largura da lombada (cena)
YE_C = -2.0                   # y da estrada (alvo 18)
Y0_LOC = YE_C + 0.33          # base da carroceria em repouso (coordenada local do Three.js): arco concêntrico com a roda
R_RODA = 0.395 * S_CAR
CX_A, CX_B = -7.6, -2.2       # v4: carro entra pela esquerda (fora do quadro) e para em CX_B (corpo até x = +0,08)


def lomba_w(x, lombs):
    x = np.asarray(x, dtype=float)
    h = np.zeros_like(x)
    for xb in lombs:
        dx = x - xb
        h = np.maximum(h, np.where(np.abs(dx) < LW_C, LH_C * np.cos(np.pi * dx / (2 * LW_C)) ** 2, 0.0))
    return h


class PasseCarro:
    """Carroceria pela EDO com excitação de base: z'' + 2γ(z' − u') + ω₀²(z − u) = 0, u = altura média sob as rodas;
    o arfar usa a mesma EDO com a diferença das alturas das rodas. O carro anda de cx_a a cx_b e depois fica parado."""

    def __init__(self, gam, lombs, cx_a, cx_b, t_move, T, nome=""):
        dt = 1 / 960
        n = int(T / dt) + 1
        t = np.arange(n) * dt
        u_ = np.clip(t / t_move, 0, 1)
        cx = cx_a + (cx_b - cx_a) * (u_ * u_ * (3 - 2 * u_))
        rF, rR = lomba_w(cx + HWC, lombs), lomba_w(cx - HWC, lombs)
        u, d = (rF + rR) / 2, (rF - rR) / (2 * HWC)
        du, dd = np.gradient(u, dt), np.gradient(d, dt)
        w0 = W0_CARRO
        z = np.zeros(n)
        phi = np.zeros(n)
        zz = ww = pp = qq = 0.0
        for i in range(1, n):
            ww += dt * (-2 * gam * (ww - du[i]) - w0 ** 2 * (zz - u[i]))
            zz += dt * ww
            qq += dt * (-2 * gam * (qq - dd[i]) - (1.25 * w0) ** 2 * (pp - d[i]))
            pp += dt * qq
            z[i], phi[i] = zz, pp
        self.t, self.cx, self.z, self.phi, self.rF, self.rR = t, cx, z, phi, rF, rR
        self.T, self.lombs, self.nome, self.gam = T, tuple(lombs), nome, gam
        self.cx_a, self.cx_b = cx_a, cx_b

    def em(self, tt):
        tt = min(self.T, max(0.0, tt))
        g = lambda a: float(np.interp(tt, self.t, a))
        return dict(cx=g(self.cx), z=g(self.z), phi=g(self.phi), rF=g(self.rF), rR=g(self.rR))


def lupa_cursor(ig, cor, tau, w, cx, cy, R, ts=(0.25, 1.55), tref=0.9, kx=2.0, ky=200.0, n=600):
    """Curva dentro da lupa traçada pelo cursor t (recorte circular geométrico)."""
    ts_all = np.linspace(ts[0], ts[1], n)
    xs, _ = ig.amostra(ts_all)
    px_, py_ = cx + (ts_all - tref) * kx, cy + xs * ky
    dentro = np.hypot(px_ - cx, py_ - cy) <= R - 0.03
    m = VMobject().set_stroke(cor, w, 1)
    m.joint_type = LineJointType.ROUND

    def up(mm):
        k = int(np.searchsorted(ts_all, tau()))
        sel = np.nonzero(dentro[:k])[0]
        if len(sel) < 2:
            mm.set_points_as_corners([P3(cx, cy), P3(cx + 1e-4, cy)]).set_stroke(cor, w, 0)
        else:
            mm.set_points_as_corners([P3(px_[i], py_[i]) for i in sel]).set_stroke(cor, w, 1)

    m.add_updater(up)
    up(m)
    return m


# ── laços (v3) ─────────────────────────────────────────────────────────────────
class Laco(TauLaco):
    """TauLaco com retorno suave do bloco: nos últimos 0,3 s da pausa de cada ciclo (menos o último) o bloco desliza ao início."""
    RET = 0.30

    def ret(self):
        t = self.c.tc()
        if self.t_stop is not None and t >= self.t_stop - self.RET - 1e-9:
            return 0.0
        k = (t - self.t0) % self.ciclo
        ini = self.ciclo - self.RET
        if k <= ini or t < self.t0:
            return 0.0
        return suave((k - ini) / self.RET)


def laco_fit(cena, per, esc, t_fim, pausa_min=0.5, t0=None, tau0=0.0):
    """Laço que COMPLETA n ciclos inteiros até t_fim (ciclo em número inteiro de quadros: as poses se repetem e o cache 3D reaproveita)."""
    t0 = cena.tc() if t0 is None else t0
    T = max(per / esc + pausa_min, t_fim - t0)
    c0 = per / esc + pausa_min
    n = max(1, int(T // c0))
    nf = int(T * FPS / n)
    ciclo = nf / FPS
    lac = Laco(cena, per, esc, ciclo - per / esc, t0=t0, tau0=tau0)
    lac.t_stop = t0 + n * ciclo
    return lac


class Mono:
    """Máximo corrente de f(): a curva já desenhada nunca se apaga quando o cursor volta ao início."""

    def __init__(self, f):
        self.f, self.v = f, 0.0

    def __call__(self):
        self.v = max(self.v, self.f())
        return self.v


def x_laco(ig, lac):
    """Posição do bloco no laço (com retorno suave)."""
    if lac is None:
        return ig.x(0.0)
    r = lac.ret()
    xv = ig.x(lac())
    return xv * (1 - r) + ig.x(0.0) * r if r > 0 else xv


def cursor_t(lac, ox, oy, sx, sy, itens, y0, y1, ret_op=True):
    """Cursor t vertical fino + pontos nas curvas (itens = [(fun, cor)]): revarre o gráfico já desenhado."""
    g = VGroup()
    ln = VMobject().set_stroke(GEO, 1.4, 0.55)
    g.add(ln)
    dots = [Dot(P3(ox, oy), radius=0.075, color=c) for _, c in itens]
    g.add(*dots)

    def up(m):
        t = lac()
        r = lac.ret() if ret_op else 0.0
        a = max(0.0, 1.0 - r)
        x = ox + t * sx
        ya = y0 if y0 is not None else oy
        yb_ = y1 if y1 is not None else oy + itens[0][0](t) * sy
        ln.set_points_as_corners([P3(x, ya), P3(x, yb_ if abs(yb_ - ya) > 1e-3 else ya + 1e-3)]).set_stroke(GEO, 1.4, 0.55 * a)
        for d, (f, c) in zip(dots, itens):
            d.move_to(P3(x, oy + f(t) * sy))
            d.set_fill(c, a).set_stroke(width=0)

    g.add_updater(up)
    up(g)
    g.set_z_index(3)
    return g


def halo(*ms, z=14):
    """Texto sobre o gráfico: halo escuro e z acima do cursor t (a linha do cursor nunca corta a letra)."""
    for m in ms:
        m.set_stroke(SELO_F, 4, background=True)
        m.set_z_index(z)
    return ms[0] if len(ms) == 1 else ms


class PB4(Base):
    ANTES = "DECREMENTO LOGARÍTMICO"

    def fim_cena(self, antes=0.65):
        """Emenda v2: o que sai sai inteiro (FadeOut 0,4 s) ANTES de o próximo bloco começar."""
        self._fecha(antes=antes)
        sai = self.snap()
        for m in sai:
            for x in m.get_family():
                x.clear_updaters()
        velhos = [a for a in self.aps if a.al.get_value() > 0]
        self.play(*[FadeOut(m) for m in sai], *[a.some() for a in velhos], run_time=0.4)
        self.remove(*sai)
        for a in velhos:
            a.tira()

    def t_fim(self, antes=0.65):
        return self.alvo / FPS - antes - 0.05

    def log_r(self, tp):
        """Registra um tempo de escrita (t_pena) que não passou por esc_fala (selo, placar, rótulos)."""
        r = self.ritmo_gat()
        self.log_ritmo.append((self.lote, self._aid, self.gat_i(), round(r["dur"], 2), round(tp, 2), round(tp, 2), round(self.t, 2)))
        print(f"[pena-ritmo] {self.lote} {self._aid} g{self.gat_i()} dur={r['dur']:.2f} t_pena={tp:.2f} ritmo=0.00")

    @staticmethod
    def tracej_eq(eq, piso, s):
        """Equilíbrio: dois riscos curtos, abaixo e acima do bloco (a tracejada nunca atravessa o bloco)."""
        return VGroup(tracejado((eq, piso - 0.24), (eq, piso - 0.02), WH, 1.3, 0.75),
                      tracejado((eq, piso + s + 0.02), (eq, piso + s + 0.24), WH, 1.3, 0.75))

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # B4-1 · SUPERCRÍTICO: A LENTA MANDA (alvo 15)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B4-1")
        ig_mel = integ_liq("MEL", tmax=8.0)
        g_m = GAM["MEL"]
        bm = math.sqrt(g_m * g_m - W0 ** 2)
        C1m = (g_m + bm) * 0.10 / (2 * bm)
        C2m = -(g_m - bm) * 0.10 / (2 * bm)

        ox1, oy1, sy1 = -7.0, -3.0, 33.0       # origem na retícula; v4: 10 cm = 3,3 u (gráfico 1,1x mais alto)
        ts1 = np.linspace(0.0, 6.0, 500)
        eix1 = painel_eixos(ox1, oy1, 6.2, 3.5, hneg=0.3, rot_x="t", roty=(("x", X),))
        tks1 = ticks_eixo(ox1, oy1, [1, 2, 3, 4, 5, 6], 1.0)
        lac1 = [None]

        mono1 = Mono(lambda: 0.0 if lac1[0] is None else lac1[0]())
        cur_mel = curva_cursor(lambda t: ig_mel.x(t), mono1, ox1, oy1, 1.0, sy1, X, 6.0, w=3.8)
        piso1, eq_b, s_b = 1.0, -5.0, 0.56
        ap_mel = Ap(self, lambda: [
            o_bancada_a(piso1, eq=eq_b, d=x_laco(ig_mel, lac1[0]) * 12.0, s=s_b, liq="MEL", parede=-7.4, cil=(-3.6, -2.3))
        ])
        leq_m = self.tracej_eq(eq_b, piso1, s_b)

        self.add(eix1, tks1, cur_mel, leq_m)
        self.titulo("SUPERCRÍTICO: A LENTA MANDA", rt=0.7, extra=(ap_mel.ver(), *E(eix1, tks1, leq_m, ritmo=0.35)))

        # linhas da coluna (9 posições, passo 0,66)
        Y = [2.5 - 0.66 * i for i in range(9)]

        # Gatilho 1 (B4-1.1): bancada solta; a curva nasce com o tempo e o laço segue até a emenda
        self.b()
        lac1[0] = laco_fit(self, 6.0, 1.0, self.t_fim())
        cur1 = cursor_t(lac1[0], ox1, oy1, 1.0, sy1, [(lambda t: ig_mel.x(t), X)], oy1 - 0.1, oy1 + 3.2)
        self.add(cur1)
        l1_1 = L([(r"\gamma", HEAT), (">", WH), (r"\omega_0", VEL), ("@: ", WH),
                  (r"\beta", HEAT), ("=", WH), RZ([(r"\gamma^2", HEAT), ("-", WH), (r"\omega_0^2", VEL)], size=M_COL),
                  ("<", WH), (r"\gamma", HEAT)], Y[0])
        self.esc_fala(l1_1)

        # Gatilho 2 (B4-1.2)
        self.b()
        l1_2 = L([("r_1=-(", WH), (r"\gamma", HEAT), ("-", WH), (r"\beta", HEAT), (r")\quad r_2=-(", WH),
                  (r"\gamma", HEAT), ("+", WH), (r"\beta", HEAT), (")", WH)], Y[1])
        self.esc_fala(l1_2)

        # Gatilho 3 (B4-1.3): soma de exponenciais + as duas parcelas tracejadas
        self.b()
        l1_3 = L([("x=", X), ("C_1", WH), (r"e^{-(\gamma-\beta)t}", [WH, WH, WH, HEAT, WH, HEAT, WH, WH]),
                  ("+C_2", WH), (r"e^{-(\gamma+\beta)t}", [WH, WH, WH, HEAT, WH, HEAT, WH, WH])], Y[2])
        cur_lenta = pct(ox1 + ts1, oy1 + C1m * np.exp((-g_m + bm) * ts1) * sy1, HEAT, w=2.2, op=0.88, passo=0.14)
        tq = np.linspace(0.0, 0.14, 60)
        cur_rap = pct(ox1 + tq, oy1 + C2m * np.exp((-g_m - bm) * tq) * sy1, HEAT, w=2.2, op=0.95, passo=0.05)
        rot_lenta = pend_txt(linha([("@LENTA: ", HEAT), (r"C_1e^{-0{,}81t}", HEAT)], size=22, tsize=15.0, caneta=False))
        poe_em(rot_lenta, ox1 + 2.6, oy1 + 0.95, "left")
        self.esc_fala(l1_3, extra=(*E(cur_lenta, ritmo=0.4), caneta(rot_lenta, ritmo=0.45)))

        # Gatilho 4 (B4-1.4): γ = b/2m = 25 ⇒ γ² = 625; depois β = √(625 − 40)
        self.b()
        l1_4a = L([(r"\gamma", HEAT), ("=", WH), (r"b/2m=25/1{,}0=25\,\mathrm{s^{-1}}\Rightarrow ", WH),
                   (r"\gamma^2", HEAT), ("=625", WH)], Y[3])
        tp = self.ritmo_gat()["t_pena"]
        self.esc_fala(l1_4a, tpena=tp / 2)
        self.degrau("B4-1.4a", "gamma = b/2m = 25/1,0 = 25 s^-1 => gamma^2 = 625")
        l1_4 = L([("@MEL: ", WH), (r"\beta", HEAT), (r"=\sqrt{625-40}=24{,}19\,\mathrm{s^{-1}}", WH)], Y[4])
        self.esc_fala(l1_4, tpena=tp / 2)
        self.degrau("B4-1.4", "mel beta = sqrt(625-40) = 24,19 s^-1")

        # Gatilho 5 (B4-1.5): r₁, r₂ com todos os degraus + janela do modo rápido
        self.b()
        tp = self.ritmo_gat()["t_pena"]
        l1_5a = L([("r_1=-(25-24{,}19)=-0{,}81\\,\\mathrm{s^{-1}}", WH)], Y[5])
        l1_5b = L([("r_2=-(25+24{,}19)=-49{,}2\\,\\mathrm{s^{-1}}", WH)], Y[6])
        # janela PRIMEIROS 0,1 s (tempo ×30) no lugar do alvo 15: x −4,0…−1,0 · y −1,2…0,2
        wx0, wy0, wsx, wsy, wb = -3.9, -0.5, 28.0, 140.0, 0.0969
        jan_f = moldura(-4.0, -1.2, -1.0, 0.2, cor=MOLD, w=1.8).set_fill(SELO_F, 0.97).set_z_index(12)
        jan_t = pend_txt(linha([("@PRIMEIROS ", MOLD), (r"0{,}1\,\mathrm{s}", MOLD)], size=20, tsize=14.5, caneta=False))
        poe_em(jan_t, -2.5, 0.42, "center")
        rot_rap = pend_txt(linha([("@RÁPIDA: ", HEAT), (r"C_2e^{-49t}", HEAT)], size=22, tsize=15.0, caneta=False))
        poe_em(rot_rap, -4.45, -1.58, "left")
        nota_rap = pend_txt(VGroup(tx("SÓ", -0.33, -1.10, size=14.5, cor=GEO, ha="center"),
                                   tx("ARREDONDA", -0.33, -1.35, size=14.5, cor=GEO, ha="center"),
                                   tx("A LARGADA", -0.33, -1.60, size=14.5, cor=GEO, ha="center")))   # v4: área livre à direita do gráfico (o cursor termina em x = −1,0)
        ts_j = [self.tc() + 0.6]
        mono_j = Mono(lambda: min(0.1, max(0.0, (self.tc() - ts_j[0]) / 30.0)))
        c_soma = curva_cursor(lambda t: ig_mel.x(t) - wb, mono_j, wx0, wy0, wsx, wsy, X, 0.1, w=3.2, n=120)
        c_lent = curva_cursor(lambda t: C1m * math.exp((-g_m + bm) * t) - wb, mono_j, wx0, wy0, wsx, wsy, HEAT, 0.1, w=2.2, op=0.9, n=120)
        c_soma.set_z_index(13)
        c_lent.set_z_index(13)
        halo(jan_t, rot_rap, nota_rap, rot_lenta)
        self.add(c_soma, c_lent)
        self.esc_fala(l1_5a, tpena=tp / 2, extra=(Create(jan_f), caneta(jan_t, ritmo=0.5)))
        self.esc_fala(l1_5b, tpena=tp / 2, extra=(caneta(rot_rap, ritmo=0.45), caneta(nota_rap, ritmo=0.45)))
        self._reg_pena(jan_t)
        self.degrau("B4-1.5", "r1 = -0,81, r2 = -49,2 s^-1")

        # Gatilho 6 (B4-1.6): γ ≫ ω₀ e as contas de 40/50
        self.b()
        tp = self.ritmo_gat()["t_pena"]
        l1_6 = L([(r"\gamma", HEAT), (r"\gg", WH), (r"\omega_0", VEL), ("@: ", WH),
                  (r"\gamma", HEAT), ("-", WH), (r"\beta", HEAT), (r"\approx", WH),
                  (r"\omega_0^2", VEL), ("/2", WH), (r"\gamma", HEAT)], Y[7])
        self.esc_fala(l1_6, tpena=tp / 2)
        l1_6b = L([(r"40/50=0{,}80\,\mathrm{s^{-1}}\approx 0{,}81\,\mathrm{s^{-1}}", WH)], Y[8])
        self.esc_fala(l1_6b, tpena=tp / 2)
        self.degrau("B4-1.6", "omega0^2/2gamma = 40/50 = 0,80 s^-1 ~ 0,81")
        self.marca("15_B4-1_supercritico")
        self.fim_cena()

        # ═══════════════════════════════════════════════════════════════════════
        # B4-2 · CRÍTICO: A RAIZ DUPLA (alvo 16)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B4-2")
        ig_ol = integ_liq("ÓLEO", tmax=5.0)
        ox2, oy2, sx2, sy2 = -7.0, -3.0, 2.2, 33.0       # v4: gráfico 1,1x maior
        ts2 = np.linspace(0.0, 3.0, 450)
        eix2 = painel_eixos(ox2, oy2, 6.9, 3.5, hneg=0.3, rot_x="t", roty=(("x", X),))
        tks2 = ticks_eixo(ox2, oy2, [0.5, 1, 1.5, 2, 2.5, 3], sx2)
        lac2 = [None]
        mono2 = Mono(lambda: 0.0 if lac2[0] is None else lac2[0]())
        cur_ol = curva_cursor(lambda t: ig_ol.x(t), mono2, ox2, oy2, sx2, sy2, X, 3.0, w=3.8)
        ap_ol = Ap(self, lambda: [
            o_bancada_a(piso1, eq=eq_b, d=x_laco(ig_ol, lac2[0]) * 12.0, s=s_b, liq="ÓLEO", parede=-7.4, cil=(-3.6, -2.3))
        ])
        leq_o = self.tracej_eq(eq_b, piso1, s_b)
        self.add(eix2, tks2, cur_ol, leq_o)
        self.titulo("CRÍTICO: A RAIZ DUPLA", rt=0.7, extra=(ap_ol.ver(), *E(eix2, tks2, leq_o, ritmo=0.35)))

        # Gatilho 1 (B4-2.1): o óleo solta de novo a 0,5× (laço de ≈ 6,5 s) até a emenda
        self.b()
        lac2[0] = laco_fit(self, 3.0, 0.5, self.t_fim())
        cur2 = cursor_t(lac2[0], ox2, oy2, sx2, sy2, [(lambda t: ig_ol.x(t), X)], oy2 - 0.1, oy2 + 3.2)
        self.add(cur2)
        l2_1 = L([(r"\gamma", HEAT), ("=", WH), (r"\omega_0", VEL), (r"\Rightarrow", WH),
                  (r"\beta", HEAT), (r"=0\Rightarrow r=-", WH), (r"\gamma", HEAT), (r"\ \mathrm{(DUPLA)}", WH)], 2.48)
        self.esc_fala(l2_1)

        # Gatilho 2 (B4-2.2): limite β → 0 + sublinha da linearidade
        self.b()
        l2_2 = L([(r"\beta", HEAT), (r"\to 0:\ \ (", WH), (r"e^{\beta t}", [WH, HEAT, WH]), ("-", WH),
                  (r"e^{-\beta t}", [WH, WH, HEAT, WH]), (")/2", WH), (r"\beta", HEAT), (r"\to t", WH)], 1.74)
        sub_lin = tx("EQUAÇÃO LINEAR: COMBINAÇÃO DE SOLUÇÕES É SOLUÇÃO", COLX, 1.31, size=14.5, cor=GEO, ha="left")
        if sub_lin.get_right()[0] > XMAX:
            sub_lin = VGroup(
                tx("EQUAÇÃO LINEAR: COMBINAÇÃO", COLX, 1.33, size=14.5, cor=GEO, ha="left"),
                tx("DE SOLUÇÕES É SOLUÇÃO", COLX, 1.06, size=14.5, cor=GEO, ha="left"),
            )
        self.esc_fala(l2_2, extra=(*E(sub_lin, ritmo=0.35),))
        self.degrau("B4-2.2", "limite beta->0 + sublinha linearidade")
        yb = [0.63, -0.11, -0.87, -1.60, -2.35]

        # Gatilho 3 (B4-2.3)
        self.b()
        l2_3 = L([("x=(C_1+C_2\\,t)", WH), (r"e^{-\gamma t}", [WH, WH, HEAT, WH])], yb[0])
        self.esc_fala(l2_3)
        self.degrau("B4-2.3", "(C1 + C2 t)e^{-gt}")

        # Gatilho 4 (B4-2.4)
        self.b()
        l2_4 = L([("x(t)=(", WH), ("x_0", X), ("+(", WH), ("v_0", VEL), ("+", WH), (r"\gamma", HEAT),
                  ("x_0", X), (")t)", WH), (r"e^{-\gamma t}", [WH, WH, HEAT, WH])], yb[1])
        self.esc_fala(l2_4)
        self.degrau("B4-2.4", "critico com x0, v0")

        # Gatilho 5 (B4-2.5): condições do óleo, substituição, forma final + os dois fatores no gráfico
        self.b()
        tp = self.ritmo_gat()["t_pena"]
        l2_5a = L([("@ÓLEO: ", WH), ("x_0", X), (r"=0{,}10\,\mathrm{m},\ ", WH), ("v_0", VEL), ("=0,\\ ", WH),
                   (r"\gamma", HEAT), (r"=6{,}32\,\mathrm{s^{-1}}", WH)], yb[2])
        l2_5b = L([("x=", X), ("(0{,}10+0{,}632\\,t)", WH), (r"e^{-6{,}32t}", WH)], yb[3])
        l2_5c = L([("x=", X), ("0{,}10(1+6{,}32t)", WH), (r"e^{-6{,}32t}", WH)], yb[4])
        self.esc_fala(l2_5a, tpena=tp / 3)
        self.degrau("B4-2.5a", "x0 = 0,10 m, v0 = 0, gamma = 6,32")
        self.esc_fala(l2_5b, tpena=tp / 3)
        self.degrau("B4-2.5b", "x = (0,10 + 0,632 t) e^{-6,32 t}")
        reta_v = 0.10 * (1.0 + W0 * ts2)
        mask_r = reta_v * sy2 <= 3.45
        f_reta = pct(ox2 + ts2[mask_r] * sx2, oy2 + reta_v[mask_r] * sy2, WH, w=2.0, op=0.85, passo=0.14)
        f_exp = pct(ox2 + ts2 * sx2, oy2 + np.exp(-W0 * ts2) * 0.10 * sy2, HEAT, w=2.2, op=0.90, passo=0.14)
        rot_reta = pend_txt(Fm([(r"0{,}10(1+6{,}32t)", WH)], size=21, caneta=False))
        poe_em(rot_reta, -5.95, 0.17, "left")
        rot_exp = pend_txt(Fm([(r"e^{-6{,}32t}", HEAT)], size=21, caneta=False))
        poe_em(rot_exp, -5.7, -2.37, "left")
        halo(rot_reta, rot_exp)
        self.esc_fala(l2_5c, tpena=tp / 3, extra=(*E(f_reta, f_exp, ritmo=0.4), caneta(rot_reta, ritmo=0.45), caneta(rot_exp, ritmo=0.45)))
        self.degrau("B4-2.5", "numeros do oleo")
        self.marca("16_B4-2_critico")
        self.fim_cena()

        # ═══════════════════════════════════════════════════════════════════════
        # B4-3 · A CORRIDA: QUEM PARA PRIMEIRO (alvo 17 — lupa ×10 + placar + selo)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B4-3")
        ox3, oy3, sx3, sy3 = -7.0, -1.0, 0.55, 20.0      # origem na retícula; 10 cm = 2 u
        ig_a = integ_liq("ÁGUA", tmax=12.5)
        ig_o = integ_liq("ÓLEO", tmax=12.5)
        ig_m = integ_liq("MEL", tmax=12.5)
        ig_ot = integ_liq("OTIMO", tmax=12.5)

        eix3 = painel_eixos(ox3, oy3, 12 * sx3 + 0.2, 2.05, hneg=2.2, rot_x="t", roty=(("x", X),))
        tks3 = ticks_eixo(ox3, oy3, [2, 4, 6, 8, 10, 12], sx3)
        faixa = Rectangle(width=12 * sx3, height=0.04, stroke_width=0).set_fill(GEO, 0.50).move_to(P3(ox3 + 6 * sx3, oy3))

        lac3 = [None]
        lac_ot = [None]
        mono3 = Mono(lambda: 0.0 if lac3[0] is None else lac3[0]())
        mono_ot = Mono(lambda: 0.0 if lac_ot[0] is None else lac_ot[0]())

        ca3 = curva_cursor(lambda t: ig_a.x(t), mono3, ox3, oy3, sx3, sy3, C_AGUA, 12.0, w=3.2, n=1200)
        co3 = curva_cursor(lambda t: ig_o.x(t), mono3, ox3, oy3, sx3, sy3, C_OLEO, 12.0, w=3.6, n=1200)
        cm3 = curva_cursor(lambda t: ig_m.x(t), mono3, ox3, oy3, sx3, sy3, C_MEL, 12.0, w=3.4, n=1200)
        cot3 = curva_cursor(lambda t: ig_ot.x(t), mono_ot, ox3, oy3, sx3, sy3, C_OT, 12.0, w=2.4, n=1200)

        # três bancadas pequenas no topo à esquerda (as do H1 em miniatura), soltas juntas (alvo 17)
        pisos3 = ((2.36, "ÁGUA", ig_a), (1.91, "ÓLEO", ig_o), (1.46, "MEL", ig_m))
        s3 = 0.33
        ap_corr = Ap(self, lambda: [
            o_bancada_a(p, eq=-5.6, d=x_laco(ig, lac3[0]) * 4.0, s=s3, liq=liq, parede=-7.19, cil=(-5.0, -3.6), pist_off=0.70)
            for p, liq, ig in pisos3
        ])
        rot_b = VGroup(*[tx(liq, -2.9, p + s3 / 2, size=14.5, cor=LIQ_COR[liq], ha="left") for p, liq, _ in pisos3])

        # Lupa circular ×10 (alvo 17: centro (−2,0; 0,55), raio 0,94)
        cxL, cyL, RL = -2.0, 0.55, 0.80
        kxL, kyL = 2.0, 200.0
        # rótulos nas curvas (cor da curva): MEL e ÁGUA sobre o marcador no eixo t; ÓLEO dentro da lupa
        rot_c = {
            "ÓLEO": tx("ÓLEO", cxL, cyL - 0.60, size=14.5, cor=C_OLEO, ha="center").set_z_index(16),
            "MEL": tx("MEL", ox3 + 5.7 * sx3, oy3 + 0.62, size=14.5, cor=C_MEL),
            "ÁGUA": tx("ÁGUA", ox3 + 11.5 * sx3, oy3 + 0.62, size=14.5, cor=C_AGUA),
        }

        lupa_bg = Circle(radius=RL).set_fill(SELO_F, 0.98).set_stroke(GEO, 2.2).move_to(P3(cxL, cyL)).set_z_index(12)
        dx_f = math.sqrt(RL ** 2 - 0.20 ** 2) - 0.02
        lupa_faixa = Rectangle(width=2 * dx_f, height=0.40, stroke_width=0).set_fill(GEO, 0.26).move_to(P3(cxL, cyL)).set_z_index(13)
        lupa_eix = seg((cxL - RL + 0.03, cyL), (cxL + RL - 0.03, cyL), DIM, 1.3).set_z_index(13)
        cur_oL = lupa_cursor(ig_o, C_OLEO, mono3, 3.2, cxL, cyL, RL).set_z_index(14)
        cur_otL = lupa_cursor(ig_ot, C_OT, mono_ot, 2.8, cxL, cyL, RL).set_z_index(15)
        # retângulo de origem no trecho ampliado (mesma janela da lupa) + ligações
        rx0, rx1 = ox3 + (0.9 - RL / kxL) * sx3, ox3 + (0.9 + RL / kxL) * sx3
        ry = RL / kyL * sy3
        ret_o = Rectangle(width=rx1 - rx0, height=2 * ry, stroke_width=1.8).set_stroke(GEO, 1.8).set_fill(opacity=0)
        ret_o.move_to(P3((rx0 + rx1) / 2, oy3))
        ang1, ang2 = math.radians(124), math.radians(180)
        lin_l1 = seg((rx0, oy3 + ry), (cxL + RL * math.cos(ang1), cyL + RL * math.sin(ang1)), GEO, 1.3, 0.85)
        lin_l2 = seg((rx1, oy3 + ry), (cxL + RL * math.cos(ang2), cyL + RL * math.sin(ang2)), GEO, 1.3, 0.85)
        lbl_lupa = VGroup(tx("LUPA ×10", cxL, cyL - RL - 0.17, size=14.5, cor=GEO, ha="center"),
                          tx("FAIXA ±1 mm", cxL, cyL - RL - 0.40, size=14.5, cor=GEO, ha="center"))   # v4: legenda abaixo do círculo, longe do eixo t

        halo(rot_c["MEL"], rot_c["ÁGUA"], lbl_lupa[0], lbl_lupa[1])
        self.add(eix3, tks3, faixa, ca3, co3, cm3, cot3, cur_oL, cur_otL)
        self.titulo("A CORRIDA: QUEM PARA PRIMEIRO", rt=0.8,
                    extra=(ap_corr.ver(), *E(eix3, tks3, rot_b, ritmo=0.35), GrowFromCenter(faixa)))

        # Gatilho 1 (B4-3.1): solta as três bancadas juntas; a corrida REINICIA em laço (12 s + pausa) até a turquesa
        self.b()
        tg4 = self.tb(4)
        lac3[0] = laco_fit(self, 12.0, 1.0, tg4 - 0.3, pausa_min=1.0)
        cur3 = cursor_t(lac3[0], ox3, oy3, sx3, sy3, [(lambda t: ig_a.x(t), C_AGUA), (lambda t: ig_o.x(t), C_OLEO),
                                                       (lambda t: ig_m.x(t), C_MEL)], oy3 - 2.2, oy3 + 2.05)
        self.add(cur3)
        # triângulos do placar: reaparecem em cada passagem do cursor (opacidade pelo instante t da corrida)
        tpl = {"ÓLEO": 1.05, "MEL": 5.7, "ÁGUA": 11.5}
        cor_pl = {"ÓLEO": C_OLEO, "MEL": C_MEL, "ÁGUA": C_AGUA}
        tris = {}
        for nome, tt_ in tpl.items():
            mx = ox3 + tt_ * sx3
            tri = VMobject().set_points_as_corners([P3(mx - 0.11, oy3 + 0.30), P3(mx + 0.11, oy3 + 0.30), P3(mx, oy3 + 0.09), P3(mx - 0.11, oy3 + 0.30)])   # v4: 0,3 u acima do eixo
            tri.set_fill(cor_pl[nome], 0).set_stroke(width=0)

            def up_tri(m, tt_=tt_, c=cor_pl[nome]):
                a = suave((lac3[0]() - tt_) / 0.25) if lac3[0] is not None else 0.0
                a *= 1.0 - (lac3[0].ret() if lac3[0] is not None else 0.0)
                m.set_fill(c, a).set_stroke(width=0)

            tri.add_updater(up_tri)
            tris[nome] = tri
        self.add(*tris.values())
        l3_1 = L('“PAROU” = DE VEZ A MENOS DE 1 mm', -0.40)
        self.esc_fala(l3_1, extra=(Create(ret_o), Create(lin_l1), Create(lin_l2), DrawBorderThenFill(lupa_bg),
                                   GrowFromCenter(lupa_faixa), Create(lupa_eix),
                                   caneta(pend_txt(lbl_lupa), ritmo=0.4)))

        # Gatilho 2 (B4-3.2)
        self.b()
        l3_2 = L([("(1+", WH), (r"\omega_0", VEL), ("t)", WH), (r"e^{-\omega_0 t}", [WH, WH, VEL, VEL, WH]),
                  (r"=0{,}01\Rightarrow t=1{,}05\,\mathrm{s}", WH)], -1.17)
        self.esc_fala(l3_2)
        self.degrau("B4-3.2", "(1 + w0 t)e^{-w0 t} = 0,01 => t = 1,05 s")

        # Gatilho 3 (B4-3.3): selo + placar (escrito UMA vez; os triângulos reaparecem a cada volta)
        self.b()
        tp = self.ritmo_gat()["t_pena"]
        sl3 = selo_em(0.0)
        self.play(*E(sl3, ritmo=0.35), run_time=1.5)
        self.ponte_log("B4-3.3 selo O QUE O ENSINO MÉDIO NÃO MOSTRA (y=+3,05)")
        pos_pl = {"ÓLEO": 2.21, "MEL": 1.70, "ÁGUA": 1.20}
        txt_pl = {"ÓLEO": "ÓLEO 1,05 s", "MEL": "MEL 5,7 s", "ÁGUA": "ÁGUA 11,5 s"}
        dt_pl = (tp - 1.5) / 3
        for nome in ("ÓLEO", "MEL", "ÁGUA"):
            p = pend_txt(tx(txt_pl[nome], COLX, pos_pl[nome], size=16, cor=cor_pl[nome], ha="left"))
            self.play(caneta(p, ritmo=0.4), caneta(pend_txt(rot_c[nome]), ritmo=0.4), run_time=dt_pl)
            self._reg_pena(p)
        self.log_r(tp)

        # Gatilho 4 (B4-3.4)
        self.b()
        l3_4a = L("SOLTO PARADO: O CRÍTICO É", -1.90)
        l3_4b = L("O MAIS RÁPIDO SEM PASSAR", -2.45)
        tp = self.ritmo_gat()["t_pena"]
        self.esc_fala(l3_4a, tpena=tp / 2)
        self.esc_fala(l3_4b, tpena=tp / 2)

        # Gatilho 5 (B4-3.5): a turquesa (83 %) entra sozinha, com a lupa; as três ficam paradas e completas
        self.b()
        tp = self.ritmo_gat()["t_pena"]
        t_ot0 = self.tc()
        lac_ot[0] = laco_fit(self, 12.0, 1.0, self.t_fim(), pausa_min=0.5, t0=t_ot0)
        cur_ot_d = cursor_t(lac_ot[0], ox3, oy3, sx3, sy3, [(lambda t: ig_ot.x(t), C_OT)], oy3 - 2.2, oy3 + 2.05)
        self.add(cur_ot_d)
        mxo = ox3 + 0.66 * sx3
        tri_ot = VMobject().set_points_as_corners([P3(mxo - 0.11, oy3 + 0.30), P3(mxo + 0.11, oy3 + 0.30), P3(mxo, oy3 + 0.09), P3(mxo - 0.11, oy3 + 0.30)])
        tri_ot.add_updater(lambda m: m.set_fill(C_OT, suave((lac_ot[0]() - 0.66) / 0.25)).set_stroke(width=0))
        self.add(tri_ot)
        pl_ot = pend_txt(tx("83 % DO CRÍTICO: 0,66 s", COLX, 0.70, size=16, cor=C_OT, ha="left"))
        self.play(caneta(pl_ot, ritmo=0.45, atraso=0.66), run_time=tp)
        self._reg_pena(pl_ot)
        self.log_r(tp)
        self.marca("17_B4-3_corrida")
        self.fim_cena()

        # ═══════════════════════════════════════════════════════════════════════
        # B4-4 · O CARRO: CRÍTICO DE PROPÓSITO (alvo 18 — vários passes: gasto → duro demais → no ponto)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B4-4")
        Q1 = PasseCarro(GAM_CARRO["GASTO"], (-4.4,), CX_A, CX_B, 3.4, 5.4, "GASTO")
        Q2 = PasseCarro(GAM_CARRO["DURO"], (-4.65, -4.10), CX_A, CX_B, 3.8, 6.6, "DURO")
        Q3 = PasseCarro(GAM_CARRO["NO PONTO"], (-4.4,), CX_A, CX_B, 3.4, 5.4, "NO PONTO")
        PQ = {"GASTO": Q1, "DURO": Q2, "NO PONTO": Q3}
        st = {"cx": Q1.cx[0], "z": 0.0, "phi": 0.0, "giro": 0.0, "lombs": Q1.lombs, "rel": 0.0, "rF": 0.0}

        def spec_carro():
            return [o_carro(
                x0=st["cx"] - 2.3, y0=Y0_LOC, dy=st["z"] / S_CAR, pitch=math.degrees(st["phi"]) * 1.2,
                yrL=float(lomba_w(st["cx"] - HWC, st["lombs"])) / S_CAR, yrR=float(lomba_w(st["cx"] + HWC, st["lombs"])) / S_CAR,
                giro=st["giro"], lombadas=st["lombs"], y_estr=YE_C, s=S_CAR, lh=LH_C, lw=LW_C)]

        ap_car = Ap(self, spec_carro)

        # ── agenda dos passes (instantes absolutos do relógio do lote) ──
        T4 = lambda i: self.tb(i)
        ag = []          # (t0, nome)
        t_end4 = self.t_fim(0.65) - 0.2

        def add_pass(t0, nome):
            ag.append((t0, nome))
            return t0 + PQ[nome].T + 0.55

        t_n = add_pass(T4(1) + 0.4, "GASTO")            # frequência natural: balança a ~0,9 Hz
        add_pass(max(t_n, T4(2) + 0.4), "NO PONTO")      # b_c: o crítico
        add_pass(T4(3) + 0.5, "GASTO")                   # g3: escreve o rótulo GASTO, o passe, a linha; DURO depois da linha
        add_pass(T4(3) + 9.0, "DURO")
        t_n = T4(4) + 0.5
        for nome in ("NO PONTO", "GASTO", "DURO", "NO PONTO"):
            if t_n + PQ[nome].T <= t_end4:
                t_n = add_pass(t_n, nome)
        ag.sort()
        giro0, acc = [], 0.0
        for _, nome in ag:
            giro0.append(acc)
            acc += -(PQ[nome].cx_b - PQ[nome].cx_a) / R_RODA

        car_u = ValueTracker(0.0)
        self.add(car_u)

        def entrada(tc):
            """Índice do passe corrente (último que já começou) ou −1."""
            k = -1
            for i, (t0, _) in enumerate(ag):
                if t0 <= tc + 1e-9:
                    k = i
            return k

        def ctl(m):
            tc = self.tc()
            k = entrada(tc)
            nxt = ag[k + 1][0] if k + 1 < len(ag) else None
            if k < 0:
                # v4: antes do 1º passe o carro está PARADO na posição final (CX_B); ao chegar o 1º passe ele some em 0,25 s
                # e reentra pela esquerda (fora do quadro)
                pose, al = (CX_B, 0.0, 0.0, 0.0, Q1.lombs, 0.0), None
                t0a = ag[0][0]
                if tc > t0a - 0.5:
                    if tc < t0a - 0.25:
                        al = 1.0 - (tc - (t0a - 0.5)) / 0.25
                    else:
                        en = PQ[ag[0][1]].em(0.0)
                        pose = (en["cx"], 0.0, 0.0, en["rF"], PQ[ag[0][1]].lombs, giro0[0])
                        al = (tc - (t0a - 0.25)) / 0.25
                st.update(cx=pose[0], z=pose[1], phi=pose[2], lombs=pose[4], giro=pose[5], rel=0.0, rF=pose[3])
                if al is not None:
                    ap_car.al.set_value(max(0.0, min(1.0, al)))
                return
            t0, nome = ag[k]
            P = PQ[nome]
            e = P.em(tc - t0)
            pose = (e["cx"], e["z"], e["phi"], e["rF"], P.lombs, giro0[k] - (e["cx"] - P.cx_a) / R_RODA)
            al = 1.0
            if nxt is not None and tc > nxt - 0.5:
                if tc < nxt - 0.25:
                    al = 1.0 - (tc - (nxt - 0.5)) / 0.25
                else:
                    Pn = PQ[ag[k + 1][1]]
                    en = Pn.em(0.0)
                    pose = (en["cx"], 0.0, 0.0, en["rF"], Pn.lombs, giro0[k + 1])
                    al = (tc - (nxt - 0.25)) / 0.25
            cxx, zz, ph, rf, lb, gi = pose
            st.update(cx=cxx, z=zz, phi=ph, lombs=lb, giro=gi, rel=zz - rf, rF=rf)
            ap_car.al.set_value(max(0.0, min(1.0, al)))

        car_u.add_updater(ctl)

        # ── corte da suspensão (alvo 18): círculo com mola k (azul) e amortecedor b (vermelho), ligado à roda ──
        cs_x, cs_y, cs_r = -0.8, 1.30, 0.95      # v4: corte à direita do carro; as ligações saem pela frente da roda dianteira
        circ = Circle(radius=cs_r).set_fill(SELO_F, 0.0).set_stroke(GEO, 2.0).move_to(P3(cs_x, cs_y))
        lab_susp = tx("SUSPENSÃO", cs_x, cs_y + cs_r + 0.27, size=14.5, cor=GEO)
        y_base = cs_y - 0.32

        def Lc():
            return float(np.clip(0.90 + 4.0 * st["rel"], 0.62, 1.12))

        spring = VMobject().set_stroke(KM, 2.8, 1)
        spring.joint_type = LineJointType.ROUND
        body_bar = VMobject().set_stroke(GEO, 2.4, 1)
        wheel_bar = seg((cs_x - 0.42, y_base), (cs_x + 0.42, y_base), GEO, 2.4)
        cyl = VMobject().set_stroke(HEAT, 2.0, 1).set_fill(HEAT, 0.85)
        rod = VMobject().set_stroke(GEO, 2.2, 1)
        xs_, xd_ = cs_x - 0.30, cs_x + 0.30

        def up_susp(m):
            L_ = Lc()
            yt = y_base + L_
            n = 7
            pts = [P3(xs_, y_base), P3(xs_, y_base + 0.12 * L_)]
            for i in range(n):
                f = 0.12 * L_ + (i + 0.5) * (0.76 * L_) / n
                pts.append(P3(xs_ + (0.16 if i % 2 == 0 else -0.16), y_base + f))
            pts += [P3(xs_, yt - 0.12 * L_), P3(xs_, yt)]
            spring.set_points_as_corners(pts)
            body_bar.set_points_as_corners([P3(cs_x - 0.42, yt), P3(cs_x + 0.42, yt)])
            ch = 0.55
            cyl.set_points_as_corners([P3(xd_ - 0.10, y_base), P3(xd_ + 0.10, y_base), P3(xd_ + 0.10, y_base + ch), P3(xd_ - 0.10, y_base + ch), P3(xd_ - 0.10, y_base)])
            rod.set_points_as_corners([P3(xd_, yt), P3(xd_, y_base + ch * 0.55)])
            a_ = susp_a.get_value()
            spring.set_stroke(KM, 2.8, a_)
            body_bar.set_stroke(GEO, 2.4, a_)
            wheel_bar.set_stroke(GEO, 2.4, a_)
            cyl.set_stroke(HEAT, 2.0, a_).set_fill(HEAT, 0.85 * a_)
            rod.set_stroke(GEO, 2.2, a_)

        susp_a = ValueTracker(0.0)
        self.add(susp_a)
        susp = VGroup(spring, body_bar, wheel_bar, cyl, rod)
        susp.add_updater(up_susp)
        up_susp(susp)
        lab_k = Fm([("k", KM)], size=24, caneta=False)
        lab_k.move_to(P3(xs_, cs_y - 0.64))
        lab_b = Fm([("b", HEAT)], size=24, caneta=False)
        lab_b.move_to(P3(xd_, cs_y - 0.64))

        def pos_roda():
            return st["cx"] + HWC, YE_C + 0.38 * S_CAR + st["rF"]

        lig = VGroup(VMobject().set_stroke(GEO, 1.2, 0.9), VMobject().set_stroke(GEO, 1.2, 0.9))

        def up_lig(m):
            wx, wy = pos_roda()
            for ln, dx_, dy_ in ((lig[0], -0.06, 0.37), (lig[1], 0.30, 0.27)):
                b = P3(wx + dx_, wy + dy_ * S_CAR)
                ang = math.atan2(b[1] - cs_y, b[0] - cs_x) + (-0.30 if dx_ < 0 else 0.30)
                a = P3(cs_x + cs_r * math.cos(ang), cs_y + cs_r * math.sin(ang))
                ln.set_points_as_corners([a, b]).set_stroke(GEO, 1.2, 0.9 * susp_a.get_value())

        lig.add_updater(up_lig)
        up_lig(lig)
        self.add(circ, susp, lig)

        # ── mini-gráficos: GASTO · DURO DEMAIS · NO PONTO (ordem da fala); o do regime do passe corrente fica ativo ──
        minis = {}
        birth = {}
        MW = 1.9
        for nome, xx, lb in (("GASTO", 0.6, "GASTO"), ("DURO", 3.0, "DURO DEMAIS"), ("NO PONTO", 5.4, "NO PONTO")):
            P = PQ[nome]
            ex_ = painel_eixos(xx, -2.55, MW, 0.65, hneg=0.65, rot_x=None, roty=None)
            tl_ = tx(lb, xx + MW / 2, -3.44, size=14.5, cor=WH)

            def tt_of(nome=nome):
                tc = self.tc()
                b0 = birth.get(nome)
                if b0 is None or tc < b0:
                    return 0.0
                k = entrada(tc)
                if k >= 0 and ag[k][1] == nome:
                    return min(PQ[nome].T, max(0.0, tc - ag[k][0]))
                return PQ[nome].T if any(a[1] == nome and b0 - 1e-6 <= a[0] <= tc for a in ag) else 0.0

            def op_of(nome=nome):
                tc = self.tc()
                k = entrada(tc)
                b0 = birth.get(nome)
                if b0 is None:
                    return 0.0
                rampa = suave((tc - b0) / 0.5)
                return rampa * (1.0 if (k >= 0 and ag[k][1] == nome) else 0.42)

            mono_p = Mono(tt_of)
            cr_ = VMobject().set_stroke(X, 3.0, 0)
            cr_.joint_type = LineJointType.ROUND
            tt_all = np.linspace(0.0, P.T, 300)
            ig_reg = IntegAmort(P.gam, w0=W0_CARRO, x0=1.0, v0=0.0, tmax=P.T + 0.5, nome=nome)
            zz_all = ig_reg.amostra(tt_all)[0]
            dot_ = Dot(P3(xx, -2.55), radius=0.065, color=X)

            def up_cr(m, P=P, xx=xx, mono_p=mono_p, tt_of=tt_of, op_of=op_of, tt_all=tt_all, zz_all=zz_all, dot_=dot_, ex_=ex_):
                op = op_of()
                h = mono_p()
                k = int(np.searchsorted(tt_all, h))
                if k < 2 or op <= 0:
                    m.set_points_as_corners([P3(xx, -2.55), P3(xx + 1e-4, -2.55)]).set_stroke(X, 3.0, 0)
                else:
                    m.set_points_as_corners([P3(xx + MW * tt_all[i] / P.T, -2.55 + 0.62 * zz_all[i]) for i in range(k)]).set_stroke(X, 3.0, op)
                tt = tt_of()
                dot_.move_to(P3(xx + MW * tt / P.T, -2.55 + 0.62 * float(np.interp(tt, tt_all, zz_all))))
                dot_.set_fill(X, op if k >= 2 else 0.0).set_stroke(width=0)
                for g in ex_.family_members_with_points():
                    g.set_stroke(opacity=op)
                for g in ex_:
                    if isinstance(g, SetaF):
                        g.cab.set_fill(opacity=op)

            cr_.add_updater(up_cr)
            minis[nome] = (ex_, cr_, tl_, dot_)
            self.add(ex_, cr_, dot_)
            for g in ex_.family_members_with_points():
                g.set_stroke(opacity=0)
            for g in ex_:
                if isinstance(g, SetaF):
                    g.cab.set_fill(opacity=0)

        self.titulo("O CARRO: CRÍTICO DE PROPÓSITO", rt=0.7, extra=(ap_car.ver(),))

        # Gatilho 1 (B4-4.1)
        self.b()
        tp = self.ritmo_gat()["t_pena"]
        l4_1a = L([("@CARRO + PESSOA: ", WH), ("m", MAS), (r"=1100\,\mathrm{kg},\;", WH),
                   ("k", KM), (r"=3{,}5\cdot 10^4\,\mathrm{N/m}", WH)], 1.475)
        if l4_1a.get_right()[0] > XMAX:
            l4_1a = L([("@CARRO + PESSOA: ", WH), ("m", MAS), (r"=1100\,\mathrm{kg}", WH)], 1.80)
            l4_1b = L([("k", KM), (r"=3{,}5\cdot 10^4\,\mathrm{N/m}", WH)], 1.32, x=COLX + 1.4)
            self.esc_fala(l4_1a, tpena=tp / 2, extra=(*E(circ, lab_susp, ritmo=0.4), susp_a.animate.set_value(1.0)))
            self.esc_fala(l4_1b, tpena=tp / 2, extra=(*E(lab_k, lab_b, ritmo=0.4),))
            dy_c = -0.20
        else:
            self.esc_fala(l4_1a, extra=(*E(circ, lab_susp, lab_k, lab_b, ritmo=0.4), susp_a.animate.set_value(1.0)))
            dy_c = 0.0

        # Gatilho 2 (B4-4.2)
        self.b()
        l4_2 = L([(r"\omega_0", VEL), (r"=\sqrt{3{,}5\cdot 10^4/1100}=5{,}64\,\mathrm{rad/s}", WH)], 0.73 + dy_c)
        self.esc_fala(l4_2)
        self.degrau("B4-4.2", "carro w0 = sqrt(3,5e4/1100) = 5,64 rad/s")

        # Gatilho 3 (B4-4.3)
        self.b()
        l4_3 = L([("b_c", HEAT), (r"=2\sqrt{3{,}5\cdot 10^4\cdot 1100}=1{,}24\cdot 10^4\,\mathrm{kg/s}", WH)], 0.0 + dy_c)
        self.esc_fala(l4_3)
        self.degrau("B4-4.3", "carro b_c = 1,24e4 kg/s")
        dy_c2 = dy_c

        # Gatilho 4 (B4-4.4): passe GASTO e depois DURO DEMAIS; o painel de cada regime nasce com o seu passe
        self.b()
        l4_4 = L("GASTO: QUICA · DURO: NÃO VOLTA A TEMPO", -0.75)
        t_p1 = next(t0 for t0, n in ag if n == "GASTO" and t0 >= T4(3))
        t_p2 = next(t0 for t0, n in ag if n == "DURO")
        birth["GASTO"] = t_p1
        ex0, _, tl0, _ = minis["GASTO"]
        ex2, _, tl2, _ = minis["DURO"]
        self.play(caneta(pend_txt(tl0), ritmo=0.5), run_time=0.7)
        self.esc_fala(l4_4)
        birth["DURO"] = t_p2
        self.play(caneta(pend_txt(tl2), ritmo=0.5), run_time=0.7)

        # Gatilho 5 (B4-4.5): passe NO PONTO (+ repetições da série) + mini-cartão ✓ linha 3
        self.b()
        l4_5 = L("PROJETO: CRÍTICO OU UM POUCO ABAIXO", -1.40)
        t_p3 = next(t0 for t0, n in ag if n == "NO PONTO" and t0 >= T4(4))
        birth["NO PONTO"] = t_p3
        ex1, _, tl1, _ = minis["NO PONTO"]
        self.play(caneta(pend_txt(tl1), ritmo=0.5), run_time=0.7)
        self.esc_fala(l4_5)
        mc4_g, mc4_ok = mini_cartao_em(2)
        self.play(DrawBorderThenFill(mc4_g[0]), *[caneta(pend_txt(t_), ritmo=0.14) for t_ in mc4_g[1:]], run_time=0.8)
        self.play(Create(mc4_ok), run_time=0.4)
        self.ponte_log("B4-4.5 mini-cartão ENSINO MÉDIO linha 3 ✓")
        self.marca("18_B4-4_carro")
        self._fecha(antes=0.3)
        car_u.clear_updaters()
        self.encerra()
