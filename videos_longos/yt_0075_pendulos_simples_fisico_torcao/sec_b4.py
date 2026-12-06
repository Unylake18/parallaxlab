"""yt_0075 · PB4 = B4-1 o pêndulo físico · B4-2 a régua de 1 m · B4-3 comprimento equivalente e centro de oscilação ·
B4-4 a perna é um pêndulo (alvos 15–18)."""
from k75 import *  # noqa: F401,F403
from k75 import _base_y  # noqa: F401
from sec_b3 import fim_pb3
from k75_3d import REX_CHAO, REX_DX, REX_HX, REX_TAU, o_rex2, rex_marcha

# placa irregular do alvo 15 (pontos relativos ao furo O) e o seu centroide real
PLACA = np.array([[-.55, .3], [.55, .3], [.95, -1.4], [.45, -2.75], [-.75, -2.45], [-.95, -.9]])
_xp, _yp = np.r_[PLACA[:, 0], PLACA[0, 0]], np.r_[PLACA[:, 1], PLACA[0, 1]]
_cr = _xp[:-1] * _yp[1:] - _xp[1:] * _yp[:-1]
_A = _cr.sum() / 2
GXP, GYP = ((_xp[:-1] + _xp[1:]) * _cr).sum() / (6 * _A), ((_yp[:-1] + _yp[1:]) * _cr).sum() / (6 * _A)
DPL = float(math.hypot(GXP, GYP))                    # distância O → CM da placa (u)
ROT0 = math.degrees(math.atan2(GXP, -GYP))           # rotação que leva o CM para a vertical
W_PLACA = 2 * math.pi / 1.9                          # período de tela da placa (só o ritmo; a conta é geral)
T_REGUA = 2 * math.pi * math.sqrt(2 * 1.0 / (3 * 9.8))      # 1,6386 s
W_REGUA = 2 * math.pi / T_REGUA
T_REX = 2 * math.pi * math.sqrt(2 * 3.1 / (3 * 9.8))        # 2,885 s
REX = [(-7.45, 1.45), (-6.3, 1.85), (-5.1, 2.25), (-4.2, 2.42), (-3.25, 2.35), (-2.6, 2.6), (-2.2, 3.0), (-1.4, 3.15), (-.6, 3.0),
       (-.38, 2.72), (-.55, 2.42), (-1.3, 2.3), (-2.05, 2.05), (-2.75, 1.45), (-3.55, .9), (-4.6, .72), (-5.55, 1.0), (-6.45, 1.32)]
HX, HY, LPERNA = -4.4, 1.0, 3.6


class Corpo(Pend):
    """pêndulo físico genérico: θ (graus) por tracker ou motor (equação completa); objs_fn(θ, alpha) → objetos 3D."""

    def __init__(self, cena, objs_fn, nome, th=0.0, alpha=1.0):
        self.c, self.nome, self.fn = cena, nome, objs_fn
        self.th, self.al = ValueTracker(th), ValueTracker(alpha)
        self.motor, self.integ = None, None
        self.vert = self.aro = None
        self.g = VGroup()
        self.f3d = self.objs

    def objs(self):
        a = self.al.get_value()
        return [] if a <= 0.001 else self.fn(self.deg(), a)


def placa_objs(th, a=1.0):
    return [o_alfa({"t": "placa", "x": PX, "y": PY, "th": r4(th - ROT0, 2), "pts": PLACA.tolist()}, a),
            o_suporte(PX, PY + 0.8, 0.9, alpha=a),                         # 0,25 u mais alto: o corpo não sobe por cima (v3 §6)
            o_alfa({"t": "barra", "a": [PX, PY + 0.85, 0.22], "b": [PX, PY, 0.22], "r": 0.045, "mat": "acoesc"}, a)]


def regua_objs(px_, py_, th, a=1.0, topo=0.1, furos=(0.1, 2.1), sup=True, supz=0.0):
    t = math.radians(th)
    u = (math.sin(t), -math.cos(t))
    out = [o_alfa({"t": "regua", "x": r4(px_ - topo * u[0]), "y": r4(py_ - topo * u[1]), "th": r4(th, 2), "L": 3.2, "w": 0.24,
                   "furos": list(furos)}, a)]
    return ([o_suporte(px_, py_, z=supz, alpha=a)] if sup else []) + out


def rex_objs(pa, pb, a=1.0, corpo=True):
    if not corpo:
        return [o_alfa({"t": "barra", "a": [HX, HY, 0.3], "b": [r4(HX + LPERNA * math.sin(math.radians(pb))), r4(HY - LPERNA * math.cos(math.radians(pb))), 0.3],
                        "r": 0.22, "mat": "dino"}, a)]
    return [o_alfa({"t": "rex", "contorno": REX, "olho": [-1.2, 2.88], "hx": HX, "hy": HY, "Lp": LPERNA, "pernas": [r4(pa, 2), r4(pb, 2)]}, a),
            o_alfa({"t": "barra", "a": [-2.8, 1.55, .25], "b": [-2.45, 1.15, .25], "r": .06, "mat": "dino"}, a),
            o_alfa({"t": "barra", "a": [-2.45, 1.15, .25], "b": [-2.25, 1.22, .25], "r": .045, "mat": "dino"}, a)]


def cm_placa(th):
    t = math.radians(th)
    return PX + DPL * math.sin(t), PY - DPL * math.cos(t)


def borda_esq_placa(th, y0, y1, n=9):
    """menor x da placa (girada de th − ROT0 em torno de O) na faixa y0..y1 (varredura horizontal do polígono)."""
    a = math.radians(th - ROT0)
    P = [(PX + x * math.cos(a) - y * math.sin(a), PY + x * math.sin(a) + y * math.cos(a)) for x, y in PLACA]
    xs = []
    for k in range(n):
        y = y0 + (y1 - y0) * k / (n - 1)
        for (xa, ya), (xb, yb) in zip(P, P[1:] + P[:1]):
            if (ya - y) * (yb - y) <= 0 and ya != yb:
                xs.append(xa + (xb - xa) * (y - ya) / (yb - ya))
    return min(xs) if xs else PX


def overlay_placa(f):
    """linha O–CM (d), ⊕, peso no CM, braço d sen θ, arco θ: tudo acompanha f() (graus)."""
    def dl():
        x, y = cm_placa(f())
        return seg((PX, PY), (x, y), GEO, 2.2)

    def cm():
        return ponto_cm(*cm_placa(f()), r=0.12)

    def pe():
        x, y = cm_placa(f())
        return seta((x, y), (x, y - 2.0), FC)

    def braco():
        x, y = cm_placa(f())
        return DashedLine(P3(PX, y - 0.02), P3(x, y - 0.02), dash_length=0.06, dashed_ratio=0.5).set_stroke(WH, 1.8)
    ms = [always_redraw(fn) for fn in (dl, cm, pe, braco)]
    ld = Fm([("d", GEO)], size=24, caneta=False)
    ld.add_updater(lambda m: m.move_to(P3((PX + cm_placa(f())[0]) / 2 + 0.2, (PY + cm_placa(f())[1]) / 2)))
    lmg = Fm([("m", MAS), ("g", ACC)], size=26.4, caneta=False)
    lmg.add_updater(lambda m: poe_em(m, cm_placa(f())[0] + 0.2, cm_placa(f())[1] - 2.1 - 0.1))
    lbr = Fm([(r"d\," + SEN, WH), (TH, ANG)], size=21.6, caneta=False)
    def _lbr(m):                         # final §3.1-4: à esquerda do tracejado E fora do corpo azul (≥ 0,15 u da borda medida na faixa do rótulo)
        yc = cm_placa(f())[1] - 0.22
        xr = min(PX - 0.12, borda_esq_placa(f(), yc - m.height / 2 - 0.05, yc + m.height / 2 + 0.05) - 0.15)
        poe_em(m, xr, yc, ha="right")
    lbr.add_updater(_lbr)
    for m in (ld, lmg, lbr):
        m.update(0)
    return ms, ld, lmg, lbr


def linhas_b44():
    l1 = L([("@PERNA", WH), (r"\approx", WH), ("@RÉGUA PELA PONTA:", WH), ("T", VEL), (r"=2\pi\sqrt{2L/3g}", WH)], LIN[0])
    l2 = L([("@T. REX:", WH), ("L", GEO), (r"=3{,}1\,\mathrm{m}\Rightarrow", WH), ("T", VEL), (r"=2\pi\sqrt{6{,}2/29{,}4}=2{,}9\,\mathrm{s}", WH)], LIN[1])
    l3 = L([("v", VEL), ("=", WH), (r"\Delta x", X), ("/", WH), ("T", VEL), (r"=4{,}0\,\mathrm{m}/2{,}9\,\mathrm{s}=1{,}4\,\mathrm{m/s}\approx 5\,\mathrm{km/h}", WH)], LIN[2])
    l4 = L([("@RITMO", WH), (r"\propto 1/\sqrt{L}", WH)], LIN[3])
    return l1, l2, l3, l4


def chave_dx():
    """passada pé a pé no duplo apoio: 2L sen α = 5,16 u na tela (= 4,0 m), logo abaixo do chão."""
    ch = chave_h(REX_HX - REX_DX / 2, REX_HX + REX_DX / 2, REX_CHAO - 0.08, X, cima=False)
    r = poe_em(Fm([(r"\Delta x", X), (r"=4{,}0\,\mathrm{m}", WH)], size=24, caneta=False), REX_HX, -3.5, ha="center")   # tinta acima de −3,6 u
    ch.add(r)
    return ch


def chao_rex(fs):
    """chão do T. rex: linha fixa em y = −3 e marquinhas a cada 1 u que andam para a esquerda junto com o pé de apoio (esteira)."""
    linha_ = seg((REX_HX - 3.4, REX_CHAO), (REX_HX + 4.6, REX_CHAO), STEEL, 2.6)

    def mk():
        c = rex_marcha(fs())["chao"]
        return VGroup(*[seg((x, REX_CHAO), (x, REX_CHAO - 0.13), STEEL, 2.2) for x in (REX_HX - 3.4 + ((k - c) % 8.0) for k in range(8))])
    return linha_, always_redraw(mk)


def quadril(fs):
    return always_redraw(lambda: Dot(P3(REX_HX, rex_marcha(fs())["hy"]), radius=0.07, color=WH).set_z_index(4))


def fim_pb4(c):
    """último quadro do PB4: T. rex parado no duplo apoio (passo ímpar: perna de perto à frente), chave Δx e as 4 linhas."""
    st = json.loads((AQUI / "estados" / "PB4.json").read_text(encoding="utf-8"))
    fs = lambda: st["s"]
    al = ValueTracker(1.0)
    f = lambda: [o_rex2(rex_marcha(fs()), al.get_value())]
    c.ap(f)
    ln, tk = chao_rex(fs)
    quad = quadril(fs)
    ls = linhas_b44()
    ch = chave_dx()
    for m in ls:
        ja_escrita(m)
    return f, al, (ln, tk, quad, ch, *ls)


class PB4(Base):
    ANTES = "A SÉRIE, A TABELA E O RELÓGIO"

    def corpo(self):
        objs, du = fim_pb3(self)
        self.add(*objs, du.a.aro, du.b.aro)
        # ── B4-1 · o pêndulo físico ─────────────────────────────────────────────────────────────────────
        self.an("B4-1")
        pl = Corpo(self, placa_objs, "B4-1 placa", th=20.0, alpha=0.0)
        self.ap(pl.f3d)
        lO = ta("O", 19, WH).move_to(P3(PX - 0.38, PY + 0.05))
        vt = tracejado((PX, PY), (PX, PY - 3.4), WH, 1.6, 0.6)
        self.titulo("O PÊNDULO FÍSICO", rt=0.9, extra=(*[FadeOut(m) for m in objs], du.a.al.animate.set_value(0.0), du.b.al.animate.set_value(0.0),
                                                       pl.al.animate.set_value(1.0), FadeIn(lO), Create(vt)))
        self.remove(*objs, du.a.aro, du.b.aro)
        self.tira(du.a.f3d, du.b.f3d)
        ms, ld, lmg, lbr = overlay_placa(pl.deg)
        dl, cm, pe, braco = ms
        arc = arco_th(PX, PY, pl.deg, r=0.55)
        self.gat("o peso age no centro de massa")
        self.add(cm)
        self.play(FadeIn(cm), run_time=0.4)
        self.add(dl)
        self.play(Create(dl), run_time=0.5)
        ld._caneta, ld._esc = True, False
        self.play(caneta(ld), run_time=0.3)
        self.add(pe)
        lmg._caneta, lmg._esc = True, False
        self.play(caneta(lmg), run_time=0.4)
        self.add(arc)
        self.add(braco)
        lbr._caneta, lbr._esc = True, False
        lthp = rotulo_th(PX, PY, pl.deg, r=0.55, size=21.6, caneta=True)
        self.add(lthp)
        self.play(caneta(lbr), caneta(lthp), run_time=0.6)
        self.gb("faz um torque menos o peso vezes essa distância vezes o seno de téta")
        f1 = L([(r"\tau", FC), ("=-", WH), ("m", MAS), ("g", ACC), ("d", GEO), (r"\," + SEN, WH), (TH, ANG)], LIN[0])
        self.pena(f1)
        self.gb("momento de inércia vezes aceleração angular igual ao torque")
        f2 = L([("I", MAS), ("d^2", WH), (TH, ANG), ("/dt^2=-", WH), ("m", MAS), ("g", ACC), ("d", GEO), (r"\," + SEN, WH), (TH, ANG)], LIN[1])
        self.pena(f2)
        pl.solta(20.0, W_PLACA, tmax=120)
        self.gb("ângulo pequeno de novo o seno vira téta")
        f3 = L([(TH, ANG), (r"\ll 1:\ d^2", WH), (TH, ANG), ("/dt^2=-(", WH), ("m", MAS), ("g", ACC), ("d", GEO), ("/", WH), ("I", MAS), (")", WH), (TH, ANG)], LIN[2])
        self.pena(f3)
        self.gb("ômega ao quadrado é o peso vezes a distância dividido pelo momento de inércia")
        f4 = L([(r"\omega^2", VEL), ("=", WH), ("m", MAS), ("g", ACC), ("d", GEO), ("/", WH), ("I", MAS)], LIN[3])
        self.pena(f4)
        self.gb("e o período é dois pi raiz do momento de inércia sobre o peso vezes a distância")
        f5 = L([("T", VEL), (r"=2\pi", WH), RZ([("I", MAS), ("/(", WH), ("m", MAS), ("g", ACC), ("d", GEO), (")", WH)])], LIN[4])
        self.pena(f5)
        self.gb("uma bolinha num fio tem momento de inércia massa vezes comprimento ao quadrado")
        fan = Pend(self, -1.0, PY, 2.2, th=12.0, r=0.16, alpha=0.0, vert=False, nome="B4-1 simples")
        self.ap(fan.f3d)
        self.add(fan.aro)
        self.play(fan.al.animate.set_value(0.45), run_time=0.6)
        fan.solta(12.0, W_PLACA, tmax=60)
        f6 = L([("@SIMPLES:", WH), ("I", MAS), ("=", WH), ("m", MAS), ("L^2", GEO), (r",\ ", WH), ("d", GEO), ("=", WH), ("L", GEO), (r"\Rightarrow", WH),
                ("T", VEL), (r"=2\pi", WH), RZ([("L", GEO), ("/", WH), ("g", ACC)])], LIN[5])
        self.pena(f6)
        self.ate_max(pl, self.alvo / FPS - 0.3)
        self.marca("15_B4-1_pendulo_fisico")
        # ── B4-2 · a régua de 1 m ────────────────────────────────────────────────────────────────────────
        self.an("B4-2")
        for m in (dl, cm, pe, braco):
            m.clear_updaters()
        lthp.clear_updaters()
        sai = [f1, f2, f3, f4, f5, f6, dl, cm, pe, braco, ld, lmg, lbr, arc, lthp, lO, vt, fan.aro]
        RX, RY = -5.0, 3.0
        rg = Corpo(self, lambda th, a: regua_objs(RX, RY, th, a), "B4-2 régua", th=8.0, alpha=0.0)
        self.ap(rg.f3d)
        self.titulo("A RÉGUA DE 1 m", rt=0.8, extra=(*[FadeOut(m) for m in sai], pl.al.animate.set_value(0.0), fan.al.animate.set_value(0.0),
                                                     rg.al.animate.set_value(1.0)))
        self.remove(*sai)
        self.tira(pl.f3d, fan.f3d)
        ucm = lambda: (RX + 1.5 * math.sin(math.radians(rg.deg())), RY - 1.5 * math.cos(math.radians(rg.deg())))
        cmr = always_redraw(lambda: ponto_cm(*ucm(), r=0.1))
        self.add(cmr)
        self.play(FadeIn(cmr), run_time=0.4)
        self.gb("soma a massa vezes o quadrado da metade da régua")
        r1 = L([("I", MAS), ("=", WH), ("m", MAS), ("L^2", GEO), ("/12+", WH), ("m", MAS), ("(L/2)^2", GEO), ("=", WH), ("m", MAS), ("L^2", GEO), ("/3", WH)], LIN[0])
        self.pena(r1)
        self.degrau("B4-2.1", "Steiner com as duas parcelas: I = mL²/12 + m(L/2)² = mL²/3")
        chv = chave_v(-6.0, RY, RY - 1.5, GEO, pares=[("L/2", GEO)], size=24, lado=-1)     # x inteiro (v3 §9)
        chv[-1]._caneta, chv[-1]._esc = True, False
        self.gat("o outro ingrediente é fácil")
        self.play(Create(VGroup(*chv[:-1])), run_time=0.6)
        self.play(caneta(chv[-1]), run_time=0.4)
        self.gb("a distância do pivô ao centro de massa é metade da régua")
        r2 = L([("d", GEO), ("=", WH), ("L/2", GEO)], LIN[1])
        self.escreve(r2, voos=[(chv[-1], [2, 3, 4])], nota="L/2 da chave")
        self.gb("coloca tudo na fórmula")
        r3 = LX(r"T=2\pi\sqrt{\frac{m\,L^2/3}{m\,g\,L/2}}=2\pi\sqrt{2L/3g}", LIN[2], [R_M, R_G, R_L, R_T])
        self.pena(r3)
        self.degrau("B4-2.3", "T = 2π√((mL²/3)/(mgL/2)) = 2π√(2L/3g) (a fração completa antes)")
        self.gb("para um metro um vírgula sessenta e quatro segundos")
        r4_ = L([("L", GEO), (r"=1{,}00\,\mathrm{m}:\ ", WH), ("T", VEL), (r"=1{,}64\,\mathrm{s}", WH)], LIN[3])
        self.pena(r4_)
        fan = Pend(self, -2.0, 3.0, 3.0, th=8.0, r=0.18, alpha=0.0, nome="B4-2 simples 1 m")
        self.ap(fan.f3d)
        self.add(fan.aro)
        lfan = ta("SIMPLES DE 1 m (FANTASMA)", 19, DIM, bold=False).move_to(P3(0, -0.45)).align_to(P3(-3.0, 0), LEFT)
        self.gat("compara com aquele fio de um metro")
        self.play(fan.al.animate.set_value(0.45), Create(fan.vert), FadeIn(lfan), run_time=0.7)
        rg.solta(8.0, W_REGUA, tmax=120)
        fan.solta(8.0, W0_1M, tmax=120)
        self.gb("e um pêndulo simples do mesmo tamanho leva dois vírgula zero um")
        r5 = L([("@SIMPLES DE 1 m: 2,01 s (RAZÃO", WH), (r"\sqrt{2/3}\approx 0{,}82", WH), ("@)", WH)], LIN[4])
        self.pena(r5)
        self.ate_max(rg, self.alvo / FPS - 0.3)
        self.marca("16_B4-2_regua")
        # ── B4-3 · comprimento equivalente e centro de oscilação ─────────────────────────────────────────
        self.an("B4-3")
        sai = [r1, r2, r3, r4_, r5, chv, lfan, fan.vert, fan.aro]
        rg.para()
        cmr.clear_updaters()
        sel = selo(-1.75, 3.05, "O QUE O ENSINO MÉDIO NÃO MOSTRA", TURQ)      # topo, entre os dois suportes (v3 §5)
        QX, QY = -5.0, 3.0
        ra = Corpo(self, lambda th, a: regua_objs(QX, QY, th, a), "B4-3 régua em O", th=12.0, alpha=0.0)
        self.ap(ra.f3d)
        uu = lambda k: (QX + k * math.sin(math.radians(ra.deg())), QY - k * math.cos(math.radians(ra.deg())))
        cma = always_redraw(lambda: ponto_cm(*uu(1.5), r=0.1))
        lOa = ta("O", 19, WH).move_to(P3(QX - 0.42, QY + 0.02))
        self.titulo("COMPRIMENTO EQUIVALENTE E CENTRO DE OSCILAÇÃO", rt=0.8,
                    extra=(*[FadeOut(m) for m in sai], FadeOut(cmr), fan.al.animate.set_value(0.0), rg.al.animate.set_value(0.0),
                           ra.al.animate.set_value(1.0), FadeIn(lOa), FadeIn(sel)))
        self.remove(*sai, cmr)
        self.tira(fan.f3d, rg.f3d)
        print(f"[ponte] selo B4-3 {self.t:.2f}")
        self.add(cma)
        self.gb("o comprimento equivalente momento de inércia sobre massa vezes distância")
        q1 = L([("l_{eq}", GEO), ("=", WH), ("I", MAS), ("/(", WH), ("m", MAS), ("d", GEO), (")", WH)], LIN[0])
        self.pena(q1)
        self.gb("para a régua um terço sobre um meio")
        q2 = L([("l_{eq}", GEO), (r"=(mL^2/3)/(mL/2)=2L/3=0{,}667\,\mathrm{m}", WH)], LIN[1])
        self.pena(q2)
        fg = Pend(self, QX, QY, 2.0, th=12.0, r=0.2, alpha=0.0, sup=False, vert=False, nome="B4-3 fantasma 2/3 m")
        self.ap(fg.f3d)
        self.add(fg.aro)
        lfg = VGroup(ta("BOLINHA FANTASMA EM C:", 19, DIM, bold=False), ta("MESMO RITMO", 19, DIM, bold=False)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        lfg.move_to(P3(0, -1.2)).align_to(P3(-7.0, 0), LEFT)
        self.gat("olha a bolinha fantasma")
        self.play(fg.al.animate.set_value(0.5), FadeIn(lfg), run_time=0.6)
        ig = Integ(12.0, W_REGUA, tmax=150)
        tau = TempoSim(self)
        ra.solta(12.0, W_REGUA, integ=ig, tau=tau)
        fg.solta(12.0, W_REGUA, integ=ig, tau=tau)
        print(f"[pendulo] B4-3 ω² régua em O = mgd/I = 9,8·0,5/(1/3) = {9.8 * 0.5 * 3:.4f}; fantasma g/l_eq = 9,8/(2/3) = {9.8 * 1.5:.4f}; "
              f"régua em C = 9,8·(1/6)/(1/9) = {9.8 / 6 * 9:.4f} (s⁻²)")
        cC = always_redraw(lambda: Circle(radius=0.1).set_stroke(TURQ, 2.6).move_to(P3(*uu(2.0))))
        lC = ta("C", 16, TURQ)
        lC.add_updater(lambda m: m.move_to(P3(uu(2.0)[0] + 0.3, uu(2.0)[1])))
        self.gb("é o centro de oscilação")
        self.add(cC)
        self.play(Create(cC), run_time=0.4)
        lC._caneta, lC._esc = True, False
        self.play(caneta(lC), run_time=0.3)
        q3 = L([("@C: CENTRO DE OSCILAÇÃO", TURQ)], LIN[2])
        self.pena(q3)
        CXr, CYr = -2.0, 1.0           # pivô em C mais baixo: o selo do topo não encosta na régua
        rb = Corpo(self, lambda th, a: regua_objs(CXr, CYr, th, a, topo=1.1, furos=(1.1, 3.1), supz=-0.4), "B4-3 régua em C", th=6.0, alpha=0.0)
        self.ap(rb.f3d)
        piv = Circle(radius=0.1).set_stroke(TURQ, 2.6).move_to(P3(CXr, CYr))
        cmb = always_redraw(lambda: ponto_cm(CXr + 0.5 * math.sin(math.radians(rb.deg())), CYr - 0.5 * math.cos(math.radians(rb.deg())), r=0.1))
        lpc = ta("PENDURADA EM C", 19, DIM, bold=False).move_to(P3(0, -1.55)).align_to(P3(-3.0, 0), LEFT)
        self.gb("pendura ela justamente pelo centro de oscilação")
        self.play(rb.al.animate.set_value(1.0), FadeIn(lpc), run_time=0.8)
        self.add(cmb)
        self.play(Create(piv), run_time=0.4)
        igb = Integ(6.0, W_REGUA, tmax=150)
        rb.solta(6.0, W_REGUA, integ=igb)
        q4 = L([("@PENDURADA EM C:", WH), ("d_C", GEO), (r"=2/3-1/2=1/6\,\mathrm{m}", WH)], LIN[3])
        self.pena(q4)
        self.gb("o momento de inércia nesse novo ponto sai do teorema dos eixos paralelos")
        q5 = L([("I_C", MAS), ("=", WH), ("m", MAS), ("(1/12+1/36)=", WH), ("m", MAS), ("(3/36+1/36)=", WH), ("m", MAS), ("/9", WH)], -0.5)
        q5b = L([(r"\Rightarrow\ ", WH), ("l_{eq}", GEO), (r"=(1/9)/(1/6)=2/3\,\mathrm{m}", WH)], -1.1)
        self.pena(q5)
        self.pena(q5b)
        self.degrau("B4-3.5", "I_C = m(1/12 + 1/36) = m(3/36 + 1/36) = m/9 ⇒ l_eq = (1/9)/(1/6) = 2/3 m (duas sublinhas, mesmo gatilho)")
        c1 = ta("1,64 s", 20, VEL).move_to(P3(QX, -2.2))
        c2 = ta("1,64 s", 20, VEL).move_to(P3(CXr, -2.2))
        for m in (c1, c2):
            m._caneta, m._esc = True, False
        self.gb("o período é o mesmo pendurando pelo pivô ou pelo centro de oscilação")
        self.pena(c1, c2)
        q6 = L([("@MESMO PERÍODO: O", WH), (r"\leftrightarrow", WH), ("@C", WH)], -1.85)
        self.pena(q6)
        self.ate_max(ra, self.alvo / FPS - 0.3)
        self.marca("17_B4-3_centro_oscilacao")
        # ── B4-4 · a perna é um pêndulo ──────────────────────────────────────────────────────────────────
        self.an("B4-4")
        for m in (cma, cC, cmb, lC):
            m.clear_updaters()
        sai = [q1, q2, q3, q4, q5, q5b, q6, c1, c2, cma, cC, lC, cmb, piv, lOa, lfg, lpc, sel, fg.aro]
        rel = self.relogio(1.0 / REX_TAU)                  # passos decorridos: s = fase; um passo = meio período da perna
        fs = rel.fase
        al_c = ValueTracker(0.0)
        self.ap(lambda: [o_rex2(rex_marcha(fs()), al_c.get_value())] if al_c.get_value() > 0.001 else [])
        ln, tk = chao_rex(fs)
        quad = quadril(fs)
        ch = chave_dx()                                  # chave Δx pé a pé visível o tempo todo (v3 §4)
        ja_escrita(ch[-1])
        self.titulo("A PERNA É UM PÊNDULO", rt=0.9, extra=(*[FadeOut(m) for m in sai], ra.al.animate.set_value(0.0), rb.al.animate.set_value(0.0),
                                                          fg.al.animate.set_value(0.0), al_c.animate.set_value(1.0), Create(ln), FadeIn(tk), FadeIn(quad),
                                                          FadeIn(ch)))
        self.remove(*sai)
        self.tira(ra.f3d, rb.f3d, fg.f3d)
        print(f"[rex] marcha: passo = {REX_TAU:.4f} s (meio período de 2π√(2L/3g), L = 3,1 m); passada pé a pé {REX_DX:.3f} u = 4,0 m")
        # a "régua": eixo quadril → pé da perna de perto, tracejado branco, enquanto a fala diz o modelo
        def eixo_perna():
            m = rex_marcha(fs())
            pp = m["pernas"][1]["p"]
            return DashedLine(P3(REX_HX, m["hy"]), P3(*pp), dash_length=0.1, dashed_ratio=0.55).set_stroke(WH, 2.4, 0.9).set_z_index(4)
        regua_ = always_redraw(eixo_perna)
        self.gat("ela balança do quadril como um pêndulo")
        self.play(Create(regua_), run_time=0.6)
        self.gb("modelo mais simples a perna é uma régua pendurada pela ponta")
        l1, l2, l3, l4 = linhas_b44()
        self.pena(l1)
        self.gat("dá para estimar até o passeio de um dinossauro")
        regua_.clear_updaters()
        self.play(FadeOut(regua_), run_time=0.5)
        self.remove(regua_)
        self.gb("um tiranossauro com perna de uns três metros")
        self.pena(l2)
        self.degrau("B4-4.2", "T. rex: L = 3,1 m ⇒ T = 2π√(6,2/29,4) = 2,9 s")
        def para_no_duplo(impar=True):
            """corre até o próximo duplo apoio (com `impar`, só o de perna de perto à frente) e pausa ali."""
            alvo = math.floor(fs()) + 1
            if impar and alvo % 2 == 0:
                alvo += 1
            self.ate_fase(rel, alvo, tmax=4 * REX_TAU)
            rel.f0 = float(alvo)                         # no duplo apoio θ' = 0: o ajuste é < 0,5° (invisível)
            print(f"[rex] pausa no duplo apoio s = {alvo} (quadro {self.nq})")
        para_no_duplo(impar=False)                       # para já no próximo duplo apoio (≤ 1 passo)
        self.gat("cada ciclo completo de caminhada avança uns quatro metros")
        self.gb("quatro metros a cada ciclo de três segundos")
        self.escreve(l3, voos=[(ch[-1], [2, 3])], nota="Δx da chave")
        self.degrau("B4-4.3", "v = Δx/T = 4,0 m / 2,9 s = 1,4 m/s ≈ 5 km/h")
        self.wait(0.8)
        rel.segue()
        self.gb("o ritmo cai com a raiz do comprimento da perna")
        self.pena(l4)
        # volta a parar no último duplo apoio (perna de perto à frente) antes do fim da âncora, com a chave de volta (alvo 18)
        t_lim = self.alvo / FPS - 0.9
        s_lim = rel.fase() + (t_lim - self.tc()) / REX_TAU
        alvo = math.floor(s_lim)
        if alvo % 2 == 0:
            alvo -= 1
        if alvo > rel.fase():
            self.ate_fase(rel, alvo, tmax=60)
            rel.f0 = float(alvo)
        else:
            para_no_duplo()
        self.marca("18_B4-4_perna_trex")
        self.estado_fim = lambda t: {"s": rel.fase()}
