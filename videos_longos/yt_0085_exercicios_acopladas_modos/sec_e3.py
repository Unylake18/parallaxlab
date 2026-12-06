"""yt_0085 · PE3 = E7-1 o desafio das 4 contas · E7-2 3,09 rad/s e o espelho · E8-1 a corda do piano ·
E8-2 quantas contas · E9-1 pêndulos forçados · E9-2 o pêndulo empurrado que fica parado (alvos 15–20)."""
from x85 import *  # noqa: F401,F403
from x85 import _caixa  # noqa: F401

XC = contas_x(-6.0, -1.0, 4)     # v2: a = 1,0 u, contas em −5, −4, −3, −2
W_DES = 7.0                       # E9-1: ω de desenho (rad/s)
SA9 = 0.3                         # E9: 0,3 u por rad/s no eixo ω


def _ramos(fun, ox, oy, sy, cap_cm, ws):
    """ramos contínuos (abaixo do corte) de |A|(ω): lista de listas de pontos e as pontas que batem no corte."""
    ramos, cur, cortes, acima = [], [], [], False
    for w_ in ws:
        a = abs(fun(w_))
        if a <= cap_cm:
            p_ = P3(ox + w_ * SA9, oy + a * sy)
            if not cur and acima:
                cortes.append(p_)            # o ramo nasce no corte (vindo de cima)
            cur.append(p_)
            acima = False
        else:
            if cur:
                cortes.append(cur[-1])       # o ramo termina no corte
                ramos.append(cur)
                cur = []
            acima = True
    if cur:
        ramos.append(cur)
    return ramos, cortes


def _vm_ramos(ramos, cor, w, tracejado_=False, dash=0.09, gap=0.06):
    m = VMobject().set_stroke(cor, w, 1)
    m._curva = True
    for r in ramos:
        if not tracejado_:
            m.start_new_path(r[0])
            for q in r[1:]:
                m.add_line_to(q)
            continue
        acc, on, ini = 0.0, True, True
        for a, b in zip(r, r[1:]):
            d = float(np.linalg.norm(b - a))
            if on:
                if ini:
                    m.start_new_path(a)
                    ini = False
                m.add_line_to(b)
            acc += d
            if acc >= (dash if on else gap):
                acc, on = 0.0, not on
                ini = True
    return m


def painel_A(oy, h, cap_cm=6.0):
    """Painel |A|(ω) v2: origem (−7, oy) na grade; |x₁| cheio e |x₂| tracejado fino; corte no topo explícito (seta ↑ na cor
    da curva); rótulo de cada curva na própria ponta (à esquerda, em ω → 0); verticais violeta em ω₁ e ω₂."""
    sy = h * 0.95 / cap_cm
    ox = -7.0
    ex = eixos81(ox, oy, 6.1, h, hneg=0.0, rx=r"«V|\omega»", ry=None)
    ex.add(rotm(r"|«X|A»|", -7.42, oy + h + 0.32, size=24, ha="center"))
    curvas, setas = VGroup(), VGroup()
    ws = np.linspace(0.05, 20.0, 2400)
    pontas = []
    for i, cor, trc, w in ((0, X1, False, 3.0), (1, X2, True, 2.2)):
        ramos, cortes = _ramos(lambda v: e9_amp(v)[i], ox, oy, sy, cap_cm, ws)
        curvas.add(_vm_ramos(ramos, cor, w, tracejado_=trc))
        for c in cortes:
            if c[1] > oy + 0.85 * cap_cm * sy:
                setas.add(SetaF((c[0], c[1] + 0.03), (c[0], c[1] + 0.2), cor, w=2.2, ponta=0.1, larg=0.09))
        pontas.append(ramos[0][0])
    verts = VGroup()
    for w_, s_ in ((E32_W1, "4{,}43"), (E32_W2, "14{,}8")):
        verts.add(tracejado((ox + w_ * SA9, oy), (ox + w_ * SA9, oy + h), VEL, 1.4, 0.85, dash=0.08),
                  rotm(r"«V|" + s_ + "»", ox + w_ * SA9, oy - 0.27, size=19, ha="center"))
    ym = (pontas[0][1] + pontas[1][1]) / 2
    y1_, y2_ = min(pontas[0][1], ym - 0.21), max(pontas[1][1], ym + 0.21)
    rots = VGroup(rotm(r"|«X1|x_1»|", ox - 0.14, y1_, size=20, ha="right"), rotm(r"|«X2|x_2»|", ox - 0.14, y2_, size=20, ha="right"))
    return VGroup(ex, curvas, VGroup(verts, setas), rots), sy


class PE3(Base):
    ANTES = "EXERCÍCIO 6 · A RAZÃO ÁUREA"

    def corpo(self):
        self.e71()
        self.e72()
        self.e81()
        self.e82()
        self.e91()
        self.e92()
        self.encerra(rt=0.4)

    # ═══════════════════════════════════════════════════════════════════════
    # E7-1 · O DESAFIO DAS 4 CONTAS (alvo 15)
    # ═══════════════════════════════════════════════════════════════════════
    def e71(self):
        self.an("E7-1")
        self.col_zera()
        rel = Rel(self)
        self.rel7 = rel
        amp = (0.27, 0.15, 0.09, 0.05)

        def ys():
            return e7_mix(rel.tau(), amp=amp) if rel.t0 is not None else np.zeros(4)
        ap = Ap(self, lambda: [o_contas(-6.0, -1.0, 2.0, list(ys()), r=0.13, hp=0.5, idx="K")])
        self.grade("E7-1 paredes/fio/contas", -6.0, -1.0, 2.0, 1.5, 2.5, -5.0, -4.0, -3.0, -2.0)
        ap._fica = True
        self.ap7 = ap
        sel = selo_caixa_lm(r"‹E COM 4 CONTAS? QUAL É O› «V|\omega» ‹DO MODO MAIS GRAVE?›", -3.5, 3.0)
        fts = VGroup(toca(seta((-6.0, 2.0), (-6.6, 2.0), FC, w=3.2, ponta=0.17, larg=0.14)), toca(seta((-1.0, 2.0), (-0.4, 2.0), FC, w=3.2, ponta=0.17, larg=0.14)),
                     rotm(r"«F|F_T»", -6.45, 1.65, size=22, ha="center"), rotm(r"«F|F_T»", -0.55, 1.65, size=22, ha="center"))
        cha = chave_h(-6.0, XC[0], 0.75, GEO, rot_=[("a", GEO)], size=22, para_baixo=True)
        amp_l = selo_esc("ALTURA AMPLIADA 3×", -3.5, 1.25)
        tr = tracejado((-6.0, 2.0), (-1.0, 2.0), WH, 1.0, 0.3, dash=0.08)
        self.mob7 = VGroup(fts, cha, amp_l, tr)
        dados = cartao_dados([r"«G|L»=1{,}0\,m\ \cdot\ «F|F_T»=2{,}0\,N\ \cdot\ «M|\mu»=2{,}0\,kg/m\ \cdot\ N=4\ ‹G|CONTAS›",
                              r"‹G|(CADA UMA LEVA O SEU PEDAÇO DE FIO)›"])
        self.titulo("EXERCÍCIO 7 · O DESAFIO DAS 4 CONTAS", rt=0.3, extra=(ap.ver(),))
        # E7-1.p1 · quatro contas: o fio balança numa mistura dos quatro modos (1×)
        self.b()
        rel.liga()
        self.play(DrawBorderThenFill(sel[0]), *E(sel[1], tr, amp_l, ritmo=0.4), run_time=1.0)
        self.play(*E(cha, ritmo=0.4), *entra_dados(dados), run_time=1.0)
        self.log_din.append(("E7", "ω_n", E7_W))
        self.b()
        self.w(r"«G|a»=«G|L»/(N+1)=1{,}0/5=0{,}20\,m\ ;", r"~«M|m»=«M|\mu»«G|a»=2{,}0\cdot0{,}20=0{,}40\,kg")
        self.b()
        self.w(r"«V|\omega_0^2»=«F|F_T»/(«M|m»«G|a»)=2{,}0/(0{,}40\cdot0{,}20)=25", r"~\Rightarrow\ «V|\omega_0»=5{,}0\,rad/s",
               extra=(*E(fts, ritmo=0.5),))
        self.b()
        self.w(r"‹G|CONTA› j:\ «X|\ddot{y}_j»=«V|\omega_0^2»(«X|y_{j-1}»-2«X|y_j»+«X|y_{j+1}»)\ ;\ «X|y_0»=«X|y_5»=0")
        self.b()
        self.w(r"«X|y_j»=«X|A_j»\cos«V|\omega»t\ \Rightarrow\ c«X|A_j»-«X|A_{j-1}»-«X|A_{j+1}»=0\ ,", r"~c=2-«V|\omega^2»/«V|\omega_0^2»")
        self.b()
        det = self.w(r"%\det\renewcommand{\arraystretch}{1.27}\setlength{\arraycolsep}{7.8pt}\left|\hspace{5pt}\begin{matrix}c&-1&0&0\\-1&c&-1&0\\0&-1&c&-1\\0&0&-1&c\end{matrix}\hspace{9pt}\right|=0")
        # E7-1.6 + E7-1.p2: linha 1 e coluna 1 (removidas) a 35 % de opacidade; moldura só no menor 3 × 3 (linhas 2–4, colunas 2–4)
        self.b()
        gl = [g for g in det[0]]
        ent = [g for g in gl[3:-2] if g.height < 0.3 and g.width > 0.06]      # dígitos (sem as peças finas das barras)
        ent.sort(key=lambda g: -g.get_center()[1])
        lin = []
        for g in ent:
            if lin and lin[-1][-1].get_center()[1] - g.get_center()[1] < 0.2:
                lin[-1].append(g)
            else:
                lin.append([g])
        cont_col = ((1, 2, 1, 1), (2, 1, 2, 1), (1, 2, 1, 2), (1, 1, 2, 1))
        cel = [[None] * 4 for _ in range(4)]
        for i, row in enumerate(lin[:4]):
            row.sort(key=lambda g: g.get_center()[0])
            k = 0
            for j in range(4):
                cel[i][j] = row[k:k + cont_col[i][j]]
                k += cont_col[i][j]
        rem = [g for i in range(4) for j in range(4) if i == 0 or j == 0 for g in cel[i][j]]
        blk = [g for i in range(1, 4) for j in range(1, 4) for g in cel[i][j]]
        for g in rem:
            g.set_opacity(0.35)
        vb = VGroup(*blk)
        topo = (min(g.get_bottom()[1] for g in cel[0][1] + cel[0][2] + cel[0][3]) + max(g.get_top()[1] for g in cel[1][1] + cel[1][2] + cel[1][3])) / 2
        esq = (max(g.get_right()[0] for g in cel[1][0] + cel[2][0] + cel[3][0]) + vb.get_left()[0]) / 2
        r1 = VGroup()
        r2 = RoundedRectangle(corner_radius=0.05, width=vb.get_right()[0] + 0.11 - esq, height=topo - (vb.get_bottom()[1] - 0.11)).set_stroke(AMB, 2.0).set_fill(opacity=0)
        r2.move_to(P3((esq + vb.get_right()[0] + 0.11) / 2, (topo + vb.get_bottom()[1] - 0.11) / 2))
        for g, _, _ in self.col.itens:
            if det in g.submobjects:
                g.add(r2)
        # QA (handoff final §4a): folga em px (1080p) entre a moldura e os dígitos/barras do determinante
        fe, fd, ft, fb = esq, vb.get_right()[0] + 0.11, topo, vb.get_bottom()[1] - 0.11
        todos_dig = [g for i in range(4) for j in range(4) for g in cel[i][j]]
        dentro = {id(g) for g in blk}
        folgas = []
        for g in todos_dig:
            if id(g) in dentro:
                folgas += [g.get_left()[0] - fe, fd - g.get_right()[0], ft - g.get_top()[1], g.get_bottom()[1] - fb]
            else:
                dx_ = max(fe - g.get_right()[0], g.get_left()[0] - fd, 0.0)
                dy_ = max(fb - g.get_top()[1], g.get_bottom()[1] - ft, 0.0)
                folgas.append(math.hypot(dx_, dy_))
        fora_gap = min(folgas)
        barras = [g for g in gl[3:-2] if not (g.height < 0.3 and g.width > 0.06)]
        bx_e = max([g.get_right()[0] for g in barras if g.get_center()[0] < fe] or [fe - 1])
        bx_d = min([g.get_left()[0] for g in barras if g.get_center()[0] > fd] or [fd + 1])
        print(f"[det] folga mínima moldura×dígito {120 * fora_gap:.1f} px; moldura→barra esq {120 * (fe - bx_e):.1f} px, dir {120 * (bx_d - fd):.1f} px; "
              f"barras→dígitos extremos {120 * (min(g.get_left()[0] for g in todos_dig) - bx_e):.1f}/{120 * (bx_d - max(g.get_right()[0] for g in todos_dig)):.1f} px; "
              f"passo de coluna {120 * (cel[0][2][0].get_center()[0] - cel[0][3][0].get_center()[0]) * -1:.1f} px")
        self.play(Create(r2), run_time=0.6)
        self.w(r"‹G|PELA 1ª LINHA:› D_4=cD_3-D_2\ ;\ D_1=c\ ;\ D_2=c^2-1", r"~D_3=cD_2-D_1=c^3-2c")
        ids_ = [k_ for k_, (g_, _, _) in enumerate(self.col.itens) if det in g_.submobjects]
        if ids_ and ids_[0] + 2 < len(self.col.itens):
            cd_, cn_ = _caixa(det), _caixa(self.col.itens[ids_[0] + 2][0])
            ca_ = _caixa(self.col.itens[ids_[0] - 1][0]) if ids_[0] > 0 else None
            print(f"[det-gap] abaixo {120 * (cd_[0][1] - cn_[1][1]):.1f} px; acima {(120 * (ca_[0][1] - cd_[1][1])) if ca_ is not None else -1:.1f} px (caixas de controle, 1080p)")
        self.b()
        self.w(r"#D_4=c(c^3-2c)-(c^2-1)=c^4-3c^2+1=0")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("15_E7-1_det4")
        self.fecha_ancora(keep=(self.mob7,), antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E7-2 · 3,09 RAD/S E O ESPELHO (alvo 16)
    # ═══════════════════════════════════════════════════════════════════════
    def e72(self):
        self.an("E7-2")
        self.col_zera()
        rel = Rel(self)
        YS = (2.5, 1.0, -0.5, -2.0)          # na grade de 0,5 u; paredes mais curtas (hp 0,28): a do n = 4 fica a ≥ 24 px do cartão DADOS
        ver = [ValueTracker(0.0) for _ in range(4)]
        rlc = ValueTracker(0.0)
        aps = [Ap(self, lambda n=n: [o_contas(-7.0, -2.0, YS[n - 1], cadeia_modo(n, 4, rel.tau(), E7_W[n - 1], amp=0.17), r=0.1, hp=0.25,
                                              fio=0.014, realce=(1 if (n in (1, 3) and rlc.get_value() > 0.5) else -1), idx=f"K{n}")])
               for n in range(1, 5)]
        self.grade("E7-2 paredes/fios/contas", -7.0, -2.0, *YS, -6.0, -5.0, -4.0, -3.0)
        rot_n = VGroup(*[selo_esc(f"n = {n}", -1.45, YS[n - 1], cor=GEO, size=13.6) for n in range(1, 5)])
        rot_w = VGroup(*[rotm(r"«V|" + f"{E7_W[n - 1]:.2f}".replace(".", "{,}") + "»", -0.75, YS[n - 1], size=22, ha="center") for n in range(1, 5)])
        trs = VGroup(*[tracejado((-4.5, YS[n - 1] - 0.45), (-4.5, YS[n - 1] + 0.45), GEO, 1.2, 0.8, dash=0.06) for n in (1, 3)])
        mins = []
        mlb = VGroup()
        for y0, w_, a1, a2, rl_, cl_ in ((YS[0], E7_W[0], 0.06, 0.06 * PHI, "E6 LENTO", TURQ), (YS[2], E7_W[2], 0.08, -0.08 / PHI, "E6 RÁPIDO", AMB)):
            mins.append(Ap(self, lambda y0=y0, w_=w_, a1=a1, a2=a2: [o_pendur(y0 + 0.5, 0.0, y0 - 0.125 - a1 * math.cos(w_ * rel.tau()),
                                                                             y0 - 0.875 - a2 * math.cos(w_ * rel.tau()), s=0.25, t0=-0.3,
                                                                             t1=0.3, esp=8, rm=0.08, idx=f"MZ{y0}")]))
            mlb.add(selo_esc(rl_, 0.0, y0 - 1.27, cor=cl_, size=13.6), teto_hach(-0.3, 0.3, y0 + 0.6, passo=0.2))
        lig = VGroup(*[seg((-0.42, y_), (-0.16, y_), TURQ, 1.2, 0.9) for y_ in (YS[0], YS[2])])      # v3: fio fino rótulo do modo ↔ massas penduradas
        dados = cartao_dados([r"«V|\omega» ‹G|EM› rad/s\ \cdot\ \Phi=1{,}618", r"‹G|O MEIO RETO (TURQUESA)› = ‹G|PONTA SOLTA›"])
        self.titulo("EXERCÍCIO 7 · 3,09 RAD/S E O ESPELHO", rt=0.3)
        self.b()
        self.w(r"c^2=(3\pm\sqrt{5})/2=\Phi^2\ ‹G|OU› 1/\Phi^2\ \Rightarrow\ c=\pm\Phi,\ \pm1/\Phi")
        self.b()
        self.w(r"«V|\omega^2»=«V|\omega_0^2»(2-c):\ ‹G|O MAIS GRAVE TEM O MAIOR› c=\Phi", r"~\Rightarrow\ 2-\Phi=0{,}382=1/\Phi^2")
        self.b()
        self.w(r"#«V|\omega_1»=«V|\omega_0»/\Phi=5{,}0/1{,}618=3{,}09\,rad/s")
        # E7-2.4 + E7-2.p1: o fio grande sai; os quatro modos nascem um a um, cada um na sua frequência (1×)
        self.b()
        self.ap7._fica = False
        self.sai(self.mob7, rt=0.4, aps=(self.ap7,))
        rel.liga()
        self.play(LaggedStart(*[AnimationGroup(a.ver(), *E(rot_n[i], rot_w[i], ritmo=0.4)) for i, a in enumerate(aps)], lag_ratio=0.5),
                  *entra_dados(dados), run_time=2.4)
        self.w(r"‹G|OS QUATRO› (10\,\mathrm{sen}\,n\pi/10):\ «V|3{,}09\ ;\ 5{,}88\ ;\ 8{,}09\ ;\ 9{,}51»\,rad/s")
        self.b()
        self.w(r"‹G|MODO 1:› «X|A_2»=c«X|A_1»=\Phi«X|A_1»\ \Rightarrow\ (1;\Phi;\Phi;1)")
        # E7-2.6 + E7-2.p2: o meio reto acende nos modos 1 e 3; as massas penduradas aparecem ao lado
        self.b()
        rlc.set_value(1.0)
        self.play(*E(trs, mlb, lig, ritmo=0.5), *[a.ver() for a in mins], run_time=0.9)
        self.w(r"✓ ‹G|MODOS 1 E 3: O MEIO DO FIO FICA RETO› = ‹G|PONTA SOLTA›",
               r"~\Rightarrow\ «V|\omega_3»/«V|\omega_1»=8{,}09/3{,}09=2{,}618=\Phi^2\ ‹G|(O EXERCÍCIO 6)›",
               r"~‹G|A MESMA RAZÃO DO EXERCÍCIO 6:› 4\Phi/(4/\Phi)=\Phi^2")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("16_E7-2_espelho")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E8-1 · A CORDA DO PIANO (alvo 17)
    # ═══════════════════════════════════════════════════════════════════════
    def e81(self):
        self.an("E8-1")
        self.col_zera()
        rel = Rel(self)
        WV = 2 * math.pi * 0.8          # câmera lenta (selo)
        xs = np.linspace(0, 1, 42)[1:-1]

        def forma():
            if rel.t0 is None:
                return [0.0] * 40
            c = 0.35 * math.sin(WV * rel.tau())
            return [c * math.sin(math.pi * u) for u in xs]
        ap = Ap(self, lambda: [o_piano(-7.0, -1.0, 1.0, forma(), h=0.45, idx="PN")])
        ap._fica = True
        self.ap8 = ap
        ang = ValueTracker(math.pi - 0.55)
        hop = ValueTracker(1.0)
        apm = Ap(self, lambda: [o_martelo(-5.2, -0.15, ang.get_value(), s=1.0, feltro=True, alpha=hop.get_value(), idx="H")])
        ft = VGroup(toca(seta((-1.0, 1.0), (-0.4, 1.0), FC, w=3.2, ponta=0.17, larg=0.14)), rotm(r"«F|F_T»", -0.55, 1.35, size=22, ha="center"),
                    toca(seta((-7.0, 1.0), (-7.6, 1.0), FC, w=3.2, ponta=0.17, larg=0.14)), rotm(r"«F|F_T»", -7.45, 1.35, size=22, ha="center"))
        self.grade("E8-1 apoios/corda/régua", -7.0, -1.0, 1.0, -1.0)
        ch = chave_h(-7.0, -1.0, 1.65, GEO, rot_=[(r"0{,}400\,\mathrm{m}", GEO)], size=20, para_baixo=False)
        sels = VGroup(selo_esc("CÂMERA LENTA", -4.0, 2.78), selo_esc("AMPLITUDE AMPLIADA", -4.0, 2.52))
        oy = -1.0
        regua = VGroup(seg((-7.0, oy), (-1.0, oy), DIM, 1.8), selo_esc("0", -7.0, oy - 0.28, cor=DIM, size=13.6),
                       selo_esc("5 kHz", -4.0, oy - 0.28, cor=DIM, size=13.6),
                       tracejado((-1.0, oy - 0.1), (-1.0, oy + 0.6), AMB, 1.6, 0.9, dash=0.07), selo_esc("10 kHz", -1.0, oy + 0.82, cor=AMB, size=13.6))
        tracos = VGroup(*[seg((-7.0 + 6 * n * E8_F1 / 10000, oy), (-7.0 + 6 * n * E8_F1 / 10000, oy + 0.35), VEL, 2.2) for n in range(1, 25)])
        f1l = rotm(r"«V|f_1=408\,\mathrm{Hz}»", -6.85, oy + 0.55, size=20, ha="left")      # MathTex: o ₁ da Space Grotesk some a 13,6 pt
        n24l = selo_esc("n = 24", -1.2, oy + 0.55, ha="right", cor=VEL, size=13.6)
        self.mob8 = VGroup(ch, sels, ft)
        dados = cartao_dados([r"«F|F_T»=800\,N\ \cdot\ «G|L»=0{,}400\,m\ \cdot\ «M|m»=3{,}00\,g\ \cdot\ ‹G|OUVIDO ATÉ› 10\,kHz"])
        self.titulo("EXERCÍCIO 8 · A CORDA DO PIANO", rt=0.7,
                    extra=(ap.ver(), apm.ver(), *E(ch, regua, sels, ritmo=0.4), *entra_dados(dados)))
        self.ocupa(ang.animate(rate_func=smooth).set_value(math.pi - 0.75), maxrt=8.0)
        # E8-1.p1 · o martelo bate: o fio vibra no fundamental (câmera lenta)
        self.b()
        self.play(ang.animate(rate_func=rate_functions.ease_in_quad).set_value(math.pi), run_time=0.3)
        rel.liga()
        self.play(ang.animate(rate_func=smooth).set_value(math.pi - 0.7), run_time=0.6)
        self.play(hop.animate.set_value(0.0), *E(ft, ritmo=0.5), run_time=0.6)
        apm.tira()
        self.log_din.append(("E8", "f1", E8_F1, "traços", 24))
        self.b()
        self.w(r"«M|\mu»=«M|m»/«G|L»=3{,}00\,g/0{,}400\,m=7{,}50\,g/m=0{,}00750\,kg/m")
        self.b()
        self.w(r"«V|v»=\sqrt{«F|F_T»/«M|\mu»}=\sqrt{800/0{,}00750}=\sqrt{106\,667}=327\,m/s")
        self.b()
        self.w(r"#«V|f_1»=«V|v»/2«G|L»=327/(2\cdot0{,}400)=408\,Hz")
        # E8-1.4 + E8-1.p2: os 24 traços acendem um a um
        self.b()
        self.play(LaggedStart(*[Create(t) for t in tracos], lag_ratio=0.35), *E(f1l, ritmo=0.5), run_time=2.4)
        self.w(r"«V|f_n»=n«V|f_1»\le10\,000\,Hz\ \Rightarrow\ n\le10\,000/408=24{,}5", r"~\Rightarrow\ n=24", extra=(*E(n24l, ritmo=0.5),))
        self.b()
        self.w(r"#‹G|23 HARMÔNICOS ACIMA DO FUNDAMENTAL›")
        self.b()
        self.w(r"✓ ‹G|ESSAS FÓRMULAS SÃO O LIMITE DA CADEIA:›",
               r"~«V|\omega_n»=2«V|\omega_0»\,\mathrm{sen}[n\pi/(2(N+1))]\ \to\ n\pi«V|v»/«G|L»")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("17_E8-1_piano")
        self.fecha_ancora(keep=(self.mob8,), antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E8-2 · QUANTAS CONTAS FAZEM ESSE FIO? (alvo 18)
    # ═══════════════════════════════════════════════════════════════════════
    def e82(self):
        self.an("E8-2")
        self.col_zera()
        rel = Rel(self)
        W6 = 2 * math.pi * 0.7
        ap = Ap(self, lambda: [o_contas(-7.0, -1.0, 2.0, cadeia_modo(1, 6, rel.tau(), W6, amp=0.3), r=0.13, hp=0.5, idx="K6")])
        rot6 = selo_esc("N = 6: A NOTA CERTA", -4.0, 2.9, size=15.0)
        ox, oy, sx, sy = -7.0, -2.0, 6.0 / 180, 1.0      # v2: origem (−7, −2), 2 u para 2 %, N de 0 a 180 em 6 u (grade a cada 1 u)
        self.grade("E8-2 paredes/fio/painel", -7.0, -1.0, 2.0, -7.0, -2.0)
        grade = VGroup(*[seg((ox, oy + i * sy), (ox + 6, oy + i * sy), GEO, 0.9, 0.22) for i in (1, 2)],
                       *[seg((ox + v * sx, oy), (ox + v * sx, oy + 2.0), GEO, 0.9, 0.22) for v in range(30, 181, 30)])
        ex = eixos81(ox, oy, 6.1, 2.0, hneg=0.0, rx="N", ry="‹ERRO›")
        tks = VGroup(*[selo_esc(f"{v} %", ox - 0.12, oy + v * sy, ha="right", cor=DIM, size=13.6) for v in (1, 2)],
                     *[selo_esc(str(v), ox + v * sx, oy - 0.25, cor=DIM, size=13.6) for v in (60, 120, 180)])
        um = tracejado((ox, oy + sy), (ox + 6, oy + sy), AMB, 1.6, 0.9, dash=0.08)
        curvas = VGroup()
        for n_, cor in ((1, GEO), (24, GEO)):
            Ns = np.linspace(1, 180, 1600)
            es = np.array([e8_erro(n_, N_) for N_ in Ns])
            ok = es <= 2.0
            if n_ == 1:
                curvas.add(VMobject().set_points_as_corners([P3(ox + a * sx, oy + b * sy) for a, b in zip(Ns[ok], es[ok])]).set_stroke(cor, 3.0))
                curvas[-1]._curva = True
            else:      # v3: n = 24 tracejada (n = 1 cheia), os dois em cinza-azulado neutro
                curvas.add(pct(ox + Ns[ok] * sx, oy + es[ok] * sy, cor, w=3.0, op=1.0, passo=0.12))
        self.cur("E8-2 erro n=1", curvas[0], 4)
        self.cur("E8-2 erro n=24", curvas[1], 4)
        pts = VGroup(Dot(P3(ox + 6 * sx, oy + e8_erro(1, 6) * sy), radius=0.07, color=TURQ),
                     Dot(P3(ox + 153 * sx, oy + e8_erro(24, 153) * sy), radius=0.07, color=TURQ),
                     selo_esc("N = 6", -6.45, oy + e8_erro(1, 6) * sy, cor=TURQ, size=13.6, ha="left"),
                     seg((ox + 6 * sx + 0.08, oy + e8_erro(1, 6) * sy), (-6.5, oy + e8_erro(1, 6) * sy), TURQ, 1.2),
                     selo_esc("N = 153", ox + 153 * sx, oy + e8_erro(24, 153) * sy + 0.3, cor=TURQ, size=13.6),
                     seg((ox + 153 * sx, oy + e8_erro(24, 153) * sy + 0.09), (ox + 153 * sx, oy + e8_erro(24, 153) * sy + 0.2), TURQ, 1.2))
        rn = VGroup(selo_esc("n = 1", -6.4, -0.72, cor=GEO, size=13.6, ha="left"), seg((-6.8, -0.72), (-6.45, -0.72), GEO, 1.2),
                    selo_esc("n = 24", -3.65, -0.1, cor=GEO, size=13.6, ha="right"), seg((-3.4, -0.02), (-3.6, -0.09), GEO, 1.2))
        self.log_din.append(("E8", "erro N=6", e8_erro(1, 6), "erro N=153", e8_erro(24, 153)))
        self.titulo("EXERCÍCIO 8 · QUANTAS CONTAS FAZEM ESSE FIO?", rt=0.3, extra=(*E(grade, ex, tks, um, ritmo=0.35),))
        self.b()
        self.w(r"‹G|CADEIA:› «V|\omega_n»=2«V|\omega_0»\,\mathrm{sen}\,u\ ;\ ‹G|CORDA:› «V|\omega_n»=2«V|\omega_0»u", r"~u=n\pi/2(N+1)")
        self.b()
        self.w(r"‹G|ERRO› =1-\mathrm{sen}\,u/u\ ;\ \mathrm{sen}\,u\approx u-u^3/6", r"~\Rightarrow\ ‹G|ERRO› \approx u^2/6=n^2\pi^2/24(N+1)^2")
        # E8-2.3 + E8-2.p1: a corda sai e as contas aparecem sobre o fio (N = 6, modo 1)
        self.b()
        self.ap8._fica = False
        self.sai(self.mob8, rt=0.4, aps=(self.ap8,))
        rel.liga()
        self.play(ap.ver(), *E(rot6, ritmo=0.4), run_time=0.8)
        self.w(r"n=1,\ ‹G|ERRO› <1\,\%:\ (N+1)^2>\pi^2/0{,}24", r"~\Rightarrow\ N+1>\pi/\sqrt{0{,}24}=6{,}41\ \Rightarrow\ N=6")
        self.b()
        self.w(r"‹G|CONFERE:› N=6\Rightarrow0{,}84\,\%\ ;\ N=5\Rightarrow1{,}14\,\%")
        # E8-2.5 + E8-2.p2: as curvas do painel nascem da esquerda para a direita
        self.b()
        self.play(Create(curvas[0]), *E(curvas[1]), run_time=2.2, rate_func=linear)
        self.play(*E(pts, rn, ritmo=0.5), run_time=0.8)
        self.w(r"n=24,\ ‹G|ERRO› <1\,\%:", r"#~N+1>24\cdot6{,}41=154\ \Rightarrow\ N=153")
        self.b()
        self.w(r"✓ ‹G|FIO REAL:› 0{,}400\,m\div0{,}25\,\mathrm{nm}\approx1{,}6\cdot10^9\ ‹G|ÁTOMOS:›", r"~‹G|NENHUM ERRO AUDÍVEL›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("18_E8-2_quantas_contas")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E9-1 · PÊNDULOS FORÇADOS (alvo 19)
    # ═══════════════════════════════════════════════════════════════════════
    def e91(self):
        self.an("E9-1")
        self.col_zera()
        rel = Rel(self)
        rel2 = Rel(self)
        mix = ValueTracker(0.0)          # 0 = ω de desenho (7); 1 = antirressonância (10,94) no E9-2
        self.r9, self.r9b, self.mix9 = rel, rel2, mix
        on = [False]

        def xs():
            if rel.t0 is None:
                return 0.0, 0.0
            k_ = mix.get_value()
            a = e9_x(rel.tau() + math.pi / (2 * W_DES), W_DES)
            b = e9_x(rel2.tau() + math.pi / (2 * E9_WA), E9_WA) if rel2.t0 is not None else (0.0, 0.0)
            u = 0.1 * (1 - k_) + 0.2 * k_
            return u * ((1 - k_) * a[0] + k_ * b[0]), u * ((1 - k_) * a[1] + k_ * b[1])

        def cf():
            if rel.t0 is None:
                return 0.0
            k_ = mix.get_value()
            a = math.cos(W_DES * (rel.tau() + math.pi / (2 * W_DES)))
            b = math.cos(E9_WA * (rel2.tau() + math.pi / (2 * E9_WA))) if rel2.t0 is not None else 0.0
            return (1 - k_) * a + k_ * b
        self.xs9, self.cf9 = xs, cf
        pd = Pend(self, xs)
        self.grade("E9 teto/pivôs/bolas/painel", 3.0, -6.5, -2.5, -5.0, -3.0, 1.2, -7.0, -2.0)
        pd.ap._fica = True
        self.pd9 = pd

        off = ValueTracker(0.0)          # v3: no E9-2 a seta da mão sobe 0,2 u e a da mola desce 0,2 u (as duas na altura da bola 2)
        self.off9 = off

        def seta_f():
            # v3: na altura do centro da bola 2, do lado de fora (direita), fora do fio e da mola; o sentido é a ponta
            bx, by = pd.bola(1)
            c = cf()
            x0, y_ = bx + 0.35, by + off.get_value()
            L_ = 0.65 * abs(c)
            return ((x0, y_), (x0 + L_, y_)) if c >= 0 else ((x0 + L_, y_), (x0, y_))
        sf = toca(SetaViva(seta_f, FC, w=3.4, ponta=0.18, larg=0.15))
        lf = rotm(r"«F|F_0»\cos«V|\omega»t", 0, 0, size=22, ha="center")

        def cola_f(m):
            bx, by = pd.bola(1)          # colado ao fim da seta (lado de fora), na altura dela
            m.move_to(P3(bx + 0.35 + 0.65 * abs(cf()) + 0.12 + m.width / 2, by + off.get_value()))
        lf.add_updater(cola_f)
        self.sf9, self.lf9 = sf, lf
        sel = VGroup(selo_esc("DESLOCAMENTO", -1.0, 2.75, ha="right"), selo_esc("EXAGERADO ×2,8", -1.0, 2.5, ha="right"))
        self.sel9 = sel
        pan, sy = painel_A(-2.0, 2.0)
        self.pan9 = pan
        wd = selo_lm(r"«G|\omega=7\,rad/s»", -4.4, -0.85, size=20, ha="left")    # v3: à direita dos pontos de 7 rad/s (x ≥ +0,3 u), longe dos tracejados
        dts = VGroup(*[Dot(P3(-7.0 + W_DES * SA9, -2.0 + abs(e9_amp(W_DES)[i]) * sy), radius=0.065, color=WH) for i in (0, 1)])
        self.wd9, self.dts9 = wd, dts
        self.cur("E9-1 |x1|", pan[1][0], 6)
        self.cur("E9-1 |x2|", pan[1][1], 6)
        dados = cartao_dados([r"«M|m»=250\,g\ \cdot\ «G|l»=0{,}50\,m\ \cdot\ «K|\kappa»=25\,N/m\ \cdot\ ‹G|SEM ATRITO›",
                              r"«F|F»=«F|F_0»\cos«V|\omega»t\ ‹G|NO 2›\ \cdot\ «F|F_0»=0{,}50\,N"])
        self.titulo("EXERCÍCIO 9 · PÊNDULOS FORÇADOS", rt=0.7,
                    extra=(pd.ap.ver(), *E(pd.mob, sel, ritmo=0.4), *entra_dados(dados)))
        # v3: os eixos do painel |A|(ω) são desenhados devagar enquanto a voz abre o exercício (a tela não fica parada)
        self.ocupa(*E(pan[0], ritmo=0.12), maxrt=8.0, minrt=1.0, folga=0.3)
        # E9-1.p1 · a força começa a empurrar o pêndulo 2: o estacionário em ω = 7 rad/s (sem transiente)
        self.b()
        rel.liga()
        self.add(sf)
        self.play(*E(lf, ritmo=0.5), run_time=0.6)
        self.b()
        self.w(r"«M|m»«X1|\ddot{x}_1»=-«K|k_g»«X1|x_1»-«K|\kappa»(«X1|x_1»-«X2|x_2»)\ ;",
               r"~«M|m»«X2|\ddot{x}_2»=-«K|k_g»«X2|x_2»-«K|\kappa»(«X2|x_2»-«X1|x_1»)+«F|F_0»\cos«V|\omega»t")
        self.b()
        self.w(r"«X1|\ddot{q}_1»+«V|\omega_1^2»«X1|q_1»=«F|F_0»\cos«V|\omega»t/2«M|m»\ ;\ «X2|\ddot{q}_2»+«V|\omega_2^2»«X2|q_2»=-«F|F_0»\cos«V|\omega»t/2«M|m»",
               r"~«V|\omega_1^2»=«A|g»/«G|l»=19{,}6\ ;\ «V|\omega_2^2»=«A|g»/«G|l»+2«K|\kappa»/«M|m»=219{,}6")
        self.b()
        self.w(r"‹G|ESTACIONÁRIO:› «X1|q_1»=«F|F_0»\cos«V|\omega»t/[2«M|m»(«V|\omega_1^2»-«V|\omega^2»)]\ ;",
               r"~«X2|q_2»=-«F|F_0»\cos«V|\omega»t/[2«M|m»(«V|\omega_2^2»-«V|\omega^2»)]")
        # v3: frações empilhadas (\dfrac), mesma conta; as duas caixas com a mesma largura e 24 px de margem interna
        L1 = r"«X1|x_1»=«X1|q_1»+«X2|q_2»=\dfrac{«F|F_0»(«V|\omega_2^2»-«V|\omega_1^2»)}{2«M|m»(«V|\omega_1^2»-«V|\omega^2»)(«V|\omega_2^2»-«V|\omega^2»)}\cos«V|\omega»t"
        L2 = r"«X2|x_2»=«X1|q_1»-«X2|q_2»=\dfrac{«F|F_0»(«V|\omega_1^2»+«V|\omega_2^2»-2«V|\omega^2»)}{2«M|m»(«V|\omega_1^2»-«V|\omega^2»)(«V|\omega_2^2»-«V|\omega^2»)}\cos«V|\omega»t"
        MOLD_OV["w"] = max(Lm(L1).width, Lm(L2).width) + 0.4
        MOLD_OV["buff"] = 0.2
        self.b()
        self.w(r"%#" + L1)
        self.b()
        self.w(r"%#" + L2)
        MOLD_OV["w"], MOLD_OV["buff"] = None, 0.14
        # E9-1.6 + E9-1.p2: as curvas |x₁|(ω) e |x₂|(ω) nascem da esquerda para a direita
        self.b()
        self.play(Create(pan[1][0]), Create(pan[1][1]), run_time=2.2, rate_func=linear)
        self.play(*E(pan[2], pan[3], wd, ritmo=0.45), GrowFromCenter(dts[0]), GrowFromCenter(dts[1]), run_time=0.8)
        self.w(r"✓ ‹G|DOIS PICOS:› «V|\omega»=4{,}43\ ‹G|E› 14{,}8\,rad/s\ ‹G|(OS MODOS)›",
               r"~«V|\omega»\to0:\ «X1|x_1»,\ «X2|x_2»>0\ ‹G|(A MOLA ARRASTA O 1)›")
        self.log_din.append(("E9", "picos", E32_W1, E32_W2, "zero de x2", E9_WA, "x1 lá (cm)", e9_amp(E9_WA)[0]))
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("19_E9-1_forcados")
        self.fecha_ancora(keep=(pd.mob, sf, lf, sel, pan), antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E9-2 · O PÊNDULO EMPURRADO QUE FICA PARADO (alvo 20)
    # ═══════════════════════════════════════════════════════════════════════
    def e92(self):
        self.an("E9-2")
        self.col_zera()
        pd, mix = self.pd9, self.mix9
        pan2, sy2 = painel_A(-2.0, 1.6)
        ponto = Dot(P3(-7.0 + E9_WA * SA9, -2.0), radius=0.08, color=TURQ).set_z_index(7)
        r109 = selo_esc("10,9", -7.0 + E9_WA * SA9, -2.55, cor=TURQ, size=13.6)
        rod = selo_esc("ABSORVEDOR DINÂMICO DE VIBRAÇÃO", -4.0, -2.95, size=13.6)
        sel2 = VGroup(selo_esc("DESLOCAMENTO", -1.0, 2.75, ha="right"), selo_esc("EXAGERADO ×5,6", -1.0, 2.5, ha="right"))

        def seta_k():
            bx, by = pd.bola(1)
            c = -self.cf9()
            x0, y_ = bx + 0.35, by - self.off9.get_value()
            L_ = 0.65 * abs(c)
            return ((x0, y_), (x0 + L_, y_)) if c >= 0 else ((x0 + L_, y_), (x0, y_))
        sk = toca(SetaViva(seta_k, FC, w=3.4, ponta=0.18, larg=0.15))
        lk = rotm(r"«K|\kappa»(«X1|x_1»-«X2|x_2»)", 0, 0, size=22, ha="center")
        lF = rotm(r"«F|F»", 0, 0, size=24, ha="center")

        def cola(f, dy):
            def up(m):
                bx, by = pd.bola(1)
                m.move_to(P3(bx + 0.35 + 0.65 * abs(self.cf9()) + 0.12 + m.width / 2, by + (1 if dy > 0 else -1) * self.off9.get_value()))   # colado ao fim da sua seta
            return up
        lk.add_updater(cola(seta_k, -0.27))
        lF.add_updater(cola(self.sf9.f, 0.27))
        ja_escrita(lF)
        par = selo_esc("PARADO", -3.0, 0.75, cor=TURQ, size=14.5)          # v3: embaixo da bola 2 (as duas setas ocupam a altura dela, à direita)
        self.titulo("EXERCÍCIO 9 · O PÊNDULO EMPURRADO QUE FICA PARADO", rt=0.4)
        # o painel desliza para baixo e encolhe (Transform), e o zero de |x₂| ganha o ponto turquesa
        self.b()
        self.w(r"«X2|x_2»=0\ \Leftrightarrow\ «V|\omega_1^2»+«V|\omega_2^2»-2«V|\omega^2»=0", r"~\Rightarrow\ «V|\omega^2»=(19{,}6+219{,}6)/2=119{,}6",
               extra=(Transform(self.pan9, pan2), FadeOut(self.dts9), FadeOut(self.wd9)),
               depois=(GrowFromCenter(ponto), *E(r109, ritmo=0.5)))
        self.remove(self.dts9, self.wd9)
        # E9-2.2 + E9-2.p1: o palco entra no ritmo de 10,9 rad/s; o pêndulo 2 para
        self.b()
        self.r9b.liga()
        self.play(mix.animate.set_value(1.0), self.off9.animate.set_value(0.2), FadeOut(self.lf9), caneta(pend_txt(lF), ritmo=0.5), ReplacementTransform(self.sel9, sel2), run_time=1.5, rate_func=smooth)
        self.w(r"#«V|\omega»=\sqrt{119{,}6}=10{,}9\,rad/s:", r"&~‹G|O PÊNDULO EMPURRADO FICA PARADO›", depois=(*E(par, ritmo=0.5),))
        self.b()
        self.w(r"«X1|x_1»=(0{,}50/0{,}50)\cdot200/[(19{,}6-119{,}6)(219{,}6-119{,}6)]", r"~=200/(-10\,000)=-0{,}020\,m",
               r"~«X1|x_1»=-0{,}020\cos«V|\omega»t\ (\mathrm{m}):", r"~‹G|O PÊNDULO 1 OSCILA EM OPOSIÇÃO À FORÇA›")
        # E9-2.4 + E9-2.p2: nasce a seta da mola, igual e oposta à da mão
        self.b()
        self.add(sk)
        self.play(*E(lk, ritmo=0.5), run_time=0.6)
        self.w(r"‹G|NO 2:› «K|\kappa»(«X1|x_1»-«X2|x_2»)=25\cdot(-0{,}020)\cos«V|\omega»t", r"~=-0{,}50\cos«V|\omega»t=-«F|F»")
        self.b()
        self.w(r"✓ «V|\omega^2»=119{,}6=«A|g»/«G|l»+«K|\kappa»/«M|m»:", r"~‹G|O RITMO DO PÊNDULO 1 SOZINHO, COM O 2 TRAVADO›")
        self.b()
        self.w(r"‹G|UM OSCILADOR SINTONIZADO SEGURA O OUTRO:›", r"~‹G|MÁQUINAS, PONTES, PRÉDIOS›", extra=(*E(rod, ritmo=0.5),))
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("20_E9-2_absorvedor")
        self.pd9.ap._fica = False
