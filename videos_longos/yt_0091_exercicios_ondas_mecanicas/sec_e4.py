"""yt_0091 · PE4 = E11-1 os modos de uma corda presa · E11-2 uma ponta fixa e uma livre · E11-3 a amplitude do ventre ·
E12-1 a corda de piano · E12-2 afinando um piano · E13-1 dispersão na cadeia · E13-2 dispersão no mar (alvos 25–31).
Deslocamentos de item para outro gatilho (handoff §0.1) marcados com '# desloc:'."""
from c91 import *  # noqa: F401,F403

KC_ = "#35D9FF"
VIOL_ESC = "#2E2350"


# ── helpers do lote ─────────────────────────────────────────────────────────────
def corda_modo(rel, x0, x1, y0, n, A, w, livre=False, L=1.0, envelope=True):
    """Modo estacionário y = A sen(kx) cos(ωt) (fixa–fixa ou fixa–livre, fis91.y_modo), laranja, com a envoltória
    fina (±A) a 22 % e os nós GEO parados. Retorna VGroup(curva, envoltória, nós) e a função da ponta direita."""
    xs = np.linspace(0, L, 260)
    mp = (lambda a, b: (x0 + (x1 - x0) * np.asarray(a) / L, y0 + np.asarray(b)))
    cv = CurvaViva(lambda s, t: y_modo(s, t, n, L=L, A=A, w=w, livre=livre), xs, mp, rel, X, w=3.4)
    env = VGroup()
    if envelope:
        for sg in (1, -1):
            X_, Y_ = mp(xs, sg * y_modo(xs, 0.0, n, L=L, A=A, livre=livre))
            env.add(VMobject().set_points_as_corners([P3(a, b) for a, b in zip(X_, Y_)]).set_stroke(X, 1.2, 0.22))
    k = (2 * n + 1) * math.pi / (2 * L) if livre else n * math.pi / L
    nos_x = [j * math.pi / k for j in range(0, 40) if j * math.pi / k <= L + 1e-9]
    nos = VGroup(*[Dot(P3(x0 + (x1 - x0) * xn / L, y0), radius=0.065, color=GEO).set_z_index(5) for xn in nos_x])
    ponta = (lambda: P3(x1, y0 + float(y_modo(np.array([L]), rel(), n, L=L, A=A, w=w, livre=livre)[0])))
    return VGroup(cv, env, nos), ponta


def anel_em(ponta, r=0.104):
    a = VGroup(Circle(radius=r).set_stroke(GEO, 2.8).set_fill(opacity=0),
               Arc(radius=r - 0.024, start_angle=1.8, angle=1.2).set_stroke("#E6EDF8", 1.0, 0.7))
    a.add_updater(lambda m: m.move_to(ponta()))
    a.move_to(ponta())
    return a


def cavalete(x, y, h=0.22):
    """Cavalete de piano: triângulo de aço com a corda apoiada no vértice."""
    return Polygon(P3(x, y), P3(x - h * 0.6, y - h), P3(x + h * 0.6, y - h)).set_fill(ACO_ESC, 1).set_stroke(GEO, 1.4)


class PE4(Base):
    ANTES = "O MÍNIMO NÃO É ZERO, E O SOM CAINDO COM 1/R²"          # emenda: o cabeçalho do último quadro do lote anterior

    def corpo(self):
        self.e111()
        self.e112()
        self.e113()
        self.e121()
        self.e122()
        self.e131()
        self.e132()
        self.encerra(rt=0.4)

    # ═══════════════════════════════════════════════════════════════════════
    # E11-1 · OS MODOS DE UMA CORDA PRESA (alvo 25) — câmera lenta: o fundamental em 3 s
    # ═══════════════════════════════════════════════════════════════════════
    def e111(self):
        self.an("E11-1")
        self.col_zera()
        rel = Rel(self).liga(taxa=1.0)
        w1 = 2 * math.pi / 3.0
        x0, x1 = -6.6, -2.4
        self.grade("E11-1 suportes / cordas", x0, x1, 2.6, 1.2, -0.2)
        pal, modos, lab = VGroup(), [], VGroup()
        for n, y, A in ((1, 2.6, 0.40), (4, 1.2, 0.30), (5, -0.2, 0.30)):
            g, _ = corda_modo(rel, x0, x1, y, n, A, n * w1, L=0.8)
            modos.append(g)
            pal.add(suporte(x0, y, h=1.1, lado=-1), suporte(x1, y, h=1.1, lado=1))
            lab.add(rotm(rf"«G|n={n}»", -1.85, y - 0.08, size=21))
        lL = rot_txt("L = 0,800 m", (x0 + x1) / 2, 3.3, size=13.0)
        sel = selo_esc91("CÂMERA LENTA · AMPLITUDE ILUSTRATIVA", -7.2, -1.2)
        dados = cartao([r"«G|L»=0{,}800\,m\cdot«M|\mu»=7{,}50\,g/m\cdot‹MESMA TENSÃO›",
                        r"‹DUAS FREQUÊNCIAS CONSECUTIVAS: 624 Hz E 780 Hz›",
                        r"‹(NÃO É A FUNDAMENTAL) · ACHE› «V|f_1»,\ «L|\lambda_1»\ ‹E› «F|F_T»"])
        g1 = modos[0]
        self.add(g1[0])
        self.titulo("ONDAS ESTACIONÁRIAS: OS MODOS DE UMA CORDA PRESA", rt=0.7,
                    extra=(*E(pal, lL, sel, ritmo=0.35), Create(g1[0]), *entra_dados(dados)))
        self.play(Create(g1[1]), GrowFromCenter(g1[2][0]), GrowFromCenter(g1[2][1]), *E(lab[0], ritmo=0.5), run_time=0.8)
        self.b()
        self.w(r"‹NÓ NAS DUAS PONTAS:› «G|L»=n«L|\lambda_n»/2\ \Rightarrow\ «L|\lambda_n»=2«G|L»/n",
               r"«V|f_n»=«V|v»/«L|\lambda_n»=n«V|v»/2«G|L»=n«V|f_1»")
        # g2 · .3 + p1 + p2 (desloc: p1 e p2 dos g5/g6 para o g2, onde a fala diz "duas frequências consecutivas"):
        # os modos 4 e 5 nascem e vibram lado a lado
        self.b()
        for g in modos[1:]:
            self.add(g[0])
        self.w(r"#«V|f_{n+1}»-«V|f_n»=«V|f_1»=780-624=156\,Hz",
               extra=(Create(modos[1][0]), Create(modos[2][0]), Create(modos[1][1]), Create(modos[2][1]),
                      *[GrowFromCenter(d) for g in modos[1:] for d in g[2]], *E(lab[1], lab[2], ritmo=0.5)))
        self.b()
        self.w(r"n=624/156=4\ (‹QUARTO HARMÔNICO›)", r"~«L|\lambda_1»=2«G|L»=1{,}60\,m")
        self.b()
        self.w(r"«V|v»=«L|\lambda_1»«V|f_1»=1{,}60\cdot156=250\,m/s")
        # g5 · .6 (desloc do g4)
        self.b()
        self.w(r"#«F|F_T»=«M|\mu»«V|v»^2=7{,}50\cdot10^{-3}\cdot(249{,}6)^2=467\,N")
        # g6 · .7 (desloc do g5)
        self.b()
        self.w(r"✓ \sqrt{«F|F_T»/«M|\mu»}=\sqrt{467/7{,}50\cdot10^{-3}}=250\,m/s")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("25_E11-1")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E11-2 · UMA PONTA FIXA E UMA LIVRE (alvo 26) — tempo real (ν₀ = 1/8 Hz)
    # ═══════════════════════════════════════════════════════════════════════
    def e112(self):
        self.an("E11-2")
        self.col_zera()
        rel = Rel(self)
        x0, x1 = -6.6, -1.6
        self.grade("E11-2 suporte / haste / cordas", x0, x1, 2.4, 1.0, -0.4)
        pal, modos, aneis, labs = VGroup(), [], [], VGroup()
        for n, y, s_ in ((0, 2.4, r"l=«L|\lambda»/4"), (1, 1.0, r"l=3«L|\lambda»/4"), (2, -0.4, r"l=5«L|\lambda»/4")):
            nu = (2 * n + 1) * E72_V / (4 * E72_L)
            g, ponta = corda_modo(rel, x0, x1, y, n, 0.38, 2 * math.pi * nu, livre=True, L=1.0)
            modos.append(g)
            aneis.append(anel_em(ponta))
            pal.add(suporte(x0, y, h=1.0, lado=-1), haste(x1, y, h=1.15))
            labs.add(rotm(s_, -1.25, y - 0.08, size=21))
        repouso = VGroup(*[tracejado((x0, y), (x1, y), WH, 1.0, 0.25, dash=0.12) for y in (2.4, 1.0, -0.4)])
        sel = selo_esc91("AMPLITUDE ILUSTRATIVA · TEMPO REAL", -7.2, 3.22)   # desloc v2: sobe p/ liberar a mini-corda (item 10)
        dados = cartao([r"‹UMA PONTA FIXA, A OUTRA LIVRE · COMPRIMENTO› l\ ‹· VELOCIDADE› «V|v»",
                        r"‹ACHE AS FREQUÊNCIAS DOS MODOS ·› l=20\,m,\ «V|v»=10\,m/s"])
        # v3 (item 5): as cordas já vibram desde o 1º segundo (amplitude ilustrativa); nenhum trecho parado na âncora
        rel.liga(taxa=1.0)
        an_ = []
        for g, a, lb in zip(modos, aneis, labs):
            self.add(g[0], a)
            an_ += [Create(g[0]), Create(g[1]), *[GrowFromCenter(d) for d in g[2]], FadeIn(a), *E(lb, ritmo=0.5)]
        self.titulo("UMA PONTA FIXA E UMA LIVRE", rt=0.7, extra=(*E(pal, repouso, sel, ritmo=0.35), *entra_dados(dados), *an_))
        # g1 · .1 + p1 ("um quarto, três quartos, cinco quartos")
        self.b()
        an_ = []
        # v2 (item 14): tudo no extra da linha (antes um play de 1,2 s depois da linha atrasava o gatilho seguinte em 0,67 s)
        self.w(r"‹FIXA = NÓ ; LIVRE = VENTRE› \Rightarrow\ l=(2n+1)«L|\lambda»/4", extra=(*an_, FadeOut(repouso)))
        self.remove(repouso)
        self.b()
        self.w(r"«L|\lambda_n»=4l/(2n+1)",
               r"#«V|\nu_n»=«V|v»/«L|\lambda_n»=(2n+1)«V|v»/4l\ ,\ \ n=0,1,2,\dots")
        # g3 · .4 (desloc do g2)
        self.b()
        self.w(r"l=20\,m\ ,\ «V|v»=10\,m/s:\ \ 0{,}125\,Hz\ ;\ 0{,}375\,Hz\ ;\ 0{,}625\,Hz")
        # g4 · .5 (desloc do g3) + p2: o pulso do exercício 7 passa de novo e o cronômetro marca 8,0 s
        self.b()
        rp = Rel(self)
        rp.tmax = 8.0
        xp0, xp1, yp = -6.6, -2.6, -1.45                      # v2 (item 10): 0,3 u acima
        cdp = Corda(lambda x, t: y_e72(x, t), rp, mapa_h(xp0, (xp1 - xp0) / E72_L, yp, 0.3), 0.0, E72_L, 2.0 / 3, r=0.06, wfio=1.8)
        pp = VGroup(suporte(xp0, yp, h=0.64, lado=-1), haste(xp1, yp, h=0.74))
        anp = Anel(cdp, E72_L, r=0.11)
        cr = Crono(-1.25, yp, lambda: rp(), casas=1, unid="s")
        self.add(cdp)
        cr.set_opacity(0)
        self.add(cr)
        self.play(nasce(cdp, 0.8), *E(pp, ritmo=0.4), FadeIn(anp), cr.animate.set_opacity(1), run_time=0.8)
        rp.liga(taxa=1.0)
        self.w(r"✓ 1/«V|\nu_0»=4l/«V|v»=8{,}0\,s\ \ (‹O TEMPO DO PULSO QUE VOLTA›)")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("26_E11-2")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E11-3 · A AMPLITUDE DO VENTRE (alvo 27) — fundamental em 2 s na tela, amplitude ×29
    # ═══════════════════════════════════════════════════════════════════════
    def e113(self):
        self.an("E11-3")
        self.col_zera()
        rel = Rel(self).liga(taxa=1.0)
        x0, x1, y0, A = -6.6, -2.4, 1.6, 0.70
        w = 2 * math.pi / 2.0
        xm = (x0 + x1) / 2
        self.grade("E11-3 suportes / corda / meio", x0, x1, y0, xm)
        g, _ = corda_modo(rel, x0, x1, y0, 1, A, w, L=1.0)
        pal = VGroup(suporte(x0, y0, h=1.6, lado=-1), suporte(x1, y0, h=1.6, lado=1))
        meio = tracejado((xm, y0 - A - 0.05), (xm, y0 + A + 0.05), GEO, 1.0, 0.55, dash=0.07)
        lL = rot_txt("L = 2,20 m", xm, 3.3, size=13.0)
        sel = selo_esc91("AMPLITUDE AMPLIADA ×29 · CÂMERA LENTA", -7.2, -0.25)
        dados = cartao([r"«M|m»=3{,}00\,g\cdot«G|L»=2{,}20\,m\cdot«F|F_T»=330\,N\cdot«V|\dot{y}_{máx}»\,(‹MEIO›)=9{,}00\,m/s",
                        r"‹ACHE A AMPLITUDE E A ACELERAÇÃO MÁXIMA›"])

        def ym():
            return y0 + A * math.cos(w * rel())
        self.add(g[0])
        self.titulo("A AMPLITUDE DO VENTRE", rt=0.7, extra=(*E(pal, lL, sel, meio, ritmo=0.35), Create(g[0]), *entra_dados(dados)))
        self.play(Create(g[1]), *[GrowFromCenter(d) for d in g[2]], run_time=0.6)
        self.b()
        self.w(r"«M|\mu»=3{,}00\cdot10^{-3}/2{,}20=1{,}36\cdot10^{-3}\,kg/m",
               r"~«V|v»=\sqrt{330/1{,}36\cdot10^{-3}}=492\,m/s",
               r"«V|f_1»=«V|v»/2«G|L»=492/4{,}40=112\,Hz\ ;\ «V|\omega»=2\pi«V|f_1»=702\,rad/s")
        # g2 · .3 + .4 + p1 (desloc: p1 do g4 para o g2): a seta violeta da velocidade do meio, viva (máx = 9,00 m/s)
        self.b()
        sv = SetaViva(lambda: ((xm, ym()), (xm, ym() - 1.1 * math.sin(w * rel()))), VEL, w=3.2, ponta=0.18, larg=0.15)
        lv = rotm(r"«V|\dot{y}_{máx}»=9{,}00\,m/s", -3.75, 2.75, size=20)
        self.add(sv)
        self.w(r"‹MEIO = VENTRE: MHS COM A AMPLITUDE› «X|A»,\ «V|\dot{y}_{máx}»=«V|\omega»«X|A»",
               r"#«X|A»=«V|\dot{y}_{máx}»/«V|\omega»=9{,}00/702=12{,}8\,mm", extra=(*E(lv, ritmo=0.5),))
        # g3 · .5 + p2 (desloc: p2 do g4 para o g3): a seta verde da aceleração (máxima nos extremos), ao lado do meio
        self.b()
        sa = SetaViva(lambda: ((xm + 0.32, ym()), (xm + 0.32, ym() - 1.1 * math.cos(w * rel()))), ACC, w=3.0, ponta=0.17, larg=0.14)
        la = rotm(r"«A|a_{máx}»", -3.75, 0.35, size=20)
        self.add(sa)
        self.w(r"#«A|a_{máx}»=«V|\omega»^2«X|A»=«V|\omega»«V|\dot{y}_{máx}»=702\cdot9{,}00=6{,}3\cdot10^3\,\mathrm{m/s^2}",
               extra=(*E(la, ritmo=0.5),))
        # g4 · .6 (desloc do g3)
        self.b()
        self.w(r"✓ «L|k»«X|A»=(\pi/«G|L»)«X|A»=(\pi/2{,}20)(0{,}0128)=0{,}018\ll1")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("27_E11-3")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E12-1 · A CORDA DE PIANO (alvo 28)
    # ═══════════════════════════════════════════════════════════════════════
    def e121(self):
        self.an("E12-1")
        self.col_zera()
        rel = Rel(self).liga(taxa=1.0)
        x0, x1, yc = -7.0, -4.2, 2.8
        w1 = 2 * math.pi / 2.4
        amps = [0.14, 0.05, 0.03, 0.02]

        def yp(s, t):
            return sum(a * np.sin(n * np.pi * s) * math.cos(n * w1 * t) for n, a in enumerate(amps, 1))
        cv = CurvaViva(yp, np.linspace(0, 1, 240), lambda a, b: (x0 + (x1 - x0) * a, yc + b), rel, WH, w=2.0)
        pal = VGroup(cavalete(x0, yc), cavalete(x1, yc), seg((x0 - 0.35, yc - 0.22), (x1 + 0.35, yc - 0.22), STEEL, 2.0))
        lL = rot_txt("L = 0,400 m", (x0 + x1) / 2, 3.3, size=13.0)
        # espectro em (−7; −1)
        ox, oy = -7.0, -1.0                        # v2 (item 1): cruzamento inteiro
        self.grade("E12-1 cavaletes / espectro", x0, x1, ox, oy)
        ax = VGroup(seg((ox, oy), (ox + 6.0, oy), DIM, 2.0), SetaF((ox + 5.95, oy), (ox + 6.2, oy), DIM, w=2.0, ponta=0.16, larg=0.13),
                    seg((ox, oy), (ox, oy + 2.8), DIM, 2.0))
        ax[1]._eixo = True
        print(f"[origem] {ORIG_AID[0]} {ox:g} {oy:g}")
        xb = (lambda n: ox + 0.2 + n * 0.22)
        bars = VGroup()
        for n in range(1, 28):
            h = 2.0 * 0.7 / n ** 0.35 * (1.6 if n == 1 else 1.0) * 0.82
            bars.add(Rectangle(width=0.13, height=h).set_stroke(width=0).set_fill(X if n * E12_F1 <= 10000 else GEO, 0.92 if n <= 24 else 0.55)
                     .move_to(P3(xb(n), oy + h / 2)))
        xl = xb(24.5)
        lim = DashedLine(P3(xl, oy), P3(xl, oy + 2.6), dash_length=0.1).set_stroke(GEO, 1.8, 0.9)
        llim = rot_txt("10 kHz", xl, oy + 2.85, size=13.5)
        lx = rotm(r"«V|f»\ (\mathrm{Hz})\ \ ‹G|· MÚLTIPLOS DE 408›", ox + 3.0, oy - 0.62, size=20, ha="center")
        mk = VGroup(*[rotm(rf"«G|{n}»", xb(n), oy - 0.24, size=17.5, ha="center") for n in (1, 12, 24)])
        sel = selo_esc91("ALTURAS ILUSTRATIVAS · CÂMERA LENTA", -3.2, 2.55)
        dados = cartao([r"«F|F_T»=800\,N\cdot«G|L»=0{,}400\,m\cdot«M|m»=3{,}00\,g\cdot‹OUVE ATÉ 10 000 Hz›"])
        self.add(cv)
        self.titulo("A CORDA DE PIANO", rt=0.7, extra=(*E(pal, lL, sel, ritmo=0.35), Create(cv), *entra_dados(dados)))
        self.play(Create(ax), *E(lx, ritmo=0.4), run_time=0.8)
        self.b()
        self.w(r"«M|\mu»=3{,}00\cdot10^{-3}/0{,}400=7{,}50\cdot10^{-3}\,kg/m",
               r"«V|v»=\sqrt{800/7{,}50\cdot10^{-3}}=327\,m/s",
               r"#«V|f_1»=«V|v»/2«G|L»=327/0{,}800=408\,Hz")
        # g2 · .4 + .5 + p1: as barras nascem uma a uma em n·408 Hz até passar o limite de 10 kHz
        self.b()
        rb = [GrowFromEdge(b, DOWN) for b in bars]
        self.play(Succession(*rb[:24], lag_ratio=1.0), *E(mk, ritmo=0.5), run_time=6.0)
        self.play(Create(lim), *E(llim, ritmo=0.5), Succession(*rb[24:], lag_ratio=1.0), run_time=1.2)
        self.w(r"n\le10\,000/408=24{,}5\ \Rightarrow\ n=24",
               r"#‹HARMÔNICOS ACIMA DO FUNDAMENTAL:› 24-1=23")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("28_E12-1")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E12-2 · AFINANDO UM PIANO (alvo 29) — portadora reduzida (14 Hz no gráfico), batimento real de 2 Hz
    # ═══════════════════════════════════════════════════════════════════════
    def e122(self):
        self.an("E12-2")
        self.col_zera()
        rel = Rel(self).liga(taxa=1.0)
        dia = diapasao(-6.75, 2.15, h=1.25)
        ld = rot_txt("440 Hz", -6.05, 2.45, size=14.0, ha="left")
        x0, x1, yc = -4.8, -2.2, 2.45
        cv = CurvaViva(lambda s, t: 0.13 * np.sin(9 * np.pi * s) * math.cos(2 * math.pi / 0.9 * t),
                       np.linspace(0, 1, 300), lambda a, b: (x0 + (x1 - x0) * a, yc + b), rel, WH, w=2.0)
        pal = VGroup(cavalete(x0, yc), cavalete(x1, yc))
        lc = rot_txt("CORDA DO PIANO", (x0 + x1) / 2, 3.05, size=12.5)
        ox, oy = -7.0, 0.0                         # v2 (item 1): cruzamento inteiro
        self.grade("E12-2 diapasão / corda / batimento", -6.75, x0, x1, ox, oy)
        sx, A = 6.0 / 1.5, 0.8
        fc = 14.0
        ax = eixos81(ox, oy, 6.0, 1.0, hneg=1.0, rx="t", ry="«X|y»")
        sel = selo_esc91("FREQUÊNCIA REDUZIDA (PORTADORA)", -7.2, -1.55)
        dados = cartao([r"‹DIAPASÃO 440 Hz · BATIMENTOS A CADA 0,5 s›", r"‹QUE AJUSTE PERCENTUAL NA TENSÃO?›"])
        self.add(cv)
        self.titulo("AFINANDO UM PIANO", rt=0.7, extra=(*E(dia, ld, pal, lc, ax, sel, ritmo=0.35), Create(cv), *entra_dados(dados)))
        # g1 · .1 + p1 (desloc: p1 do g4 para o g1): o batimento nasce com o cursor (Δf = 2 Hz: envoltória de 0,5 s)
        self.b()
        rc = Rel(self).liga(taxa=0.3)

        def sig(df):
            return lambda t: A * math.cos(math.pi * df * t) * math.cos(2 * math.pi * fc * t)
        cur = curva_cursor(sig(2.0), rc, ox, oy, sx, 1.0, X, 1.5, w=2.4, n=900)
        self.cur("batimento 2 Hz", cur, 0)
        env = VGroup(tracej_curva(lambda t: A * abs(math.cos(2 * math.pi * t)), 0, 1.5, ox, oy, sx, 1.0, AMB, w=1.6, op=0.85),
                     tracej_curva(lambda t: -A * abs(math.cos(2 * math.pi * t)), 0, 1.5, ox, oy, sx, 1.0, AMB, w=1.6, op=0.85))
        ch = chave_h(ox + 0.25 * sx, ox + 0.75 * sx, 1.18, AMB, rot_=None, para_baixo=False)
        lch = rotm(r"«B|0{,}5\,s»", ox + 0.5 * sx, 1.58, size=20, ha="center")
        self.add(cur)
        # v2 (item 14): envoltória e chave no extra da linha (o play de 1,2 s depois dela atrasava o gatilho seguinte em 0,80 s)
        self.w(r"‹BATIMENTO A CADA 0,5 s› \Rightarrow «V|f_{bat}»=1/0{,}5=2\,Hz=|«V|f»-440|",
               extra=(*E(env, ritmo=0.5), Create(ch), *E(lch, ritmo=0.5)))
        # g2 · .2 (desloc do g1)
        self.b()
        self.w(r"«V|f_1»=(1/2«G|L»)\sqrt{«F|F_T»/«M|\mu»}\propto\sqrt{«F|F_T»}",
               r"~\Rightarrow\ \Delta«V|f»/«V|f»=\tfrac{1}{2}\,\Delta«F|F_T»/«F|F_T»")
        # g3 · .3 + .4 (desloc do g2)
        self.b()
        self.w(r"#\Delta«F|F_T»/«F|F_T»=2\,\Delta«V|f»/«V|f»=2\cdot2/440=0{,}0091",
               r"#‹AJUSTE› \approx0{,}91\,\%")
        # g4 · .5 (desloc do g3) + p2: apertando a cravelha o batimento fica mais lento (Δf = 1 Hz: envoltória de 1 s)
        self.b()
        rc2 = Rel(self).liga(taxa=0.3)
        cur2 = curva_cursor(sig(1.0), rc2, ox, oy, sx, 1.0, X1, 1.5, w=2.4, n=900)
        env2 = VGroup(tracej_curva(lambda t: A * abs(math.cos(math.pi * t)), 0, 1.5, ox, oy, sx, 1.0, AMB, w=1.6, op=0.85),
                      tracej_curva(lambda t: -A * abs(math.cos(math.pi * t)), 0, 1.5, ox, oy, sx, 1.0, AMB, w=1.6, op=0.85))
        l2 = rotm(r"‹G|APERTANDO:› \Delta«V|f»=1\,Hz", ox + 3.4, 1.58, size=19)
        cur.clear_updaters()
        self.play(FadeOut(cur), FadeOut(env), FadeOut(ch), FadeOut(lch), run_time=0.4)
        self.remove(cur, env, ch, lch)
        self.add(cur2)
        self.w(r"✓ ‹UM AJUSTE DE 1 % MUDA A NOTA EM 2 Hz: DÁ PARA OUVIR›", extra=(*E(l2, ritmo=0.5),))
        self.play(*E(env2, ritmo=0.5), run_time=1.0)
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("29_E12-2")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E13-1 · DISPERSÃO NA CADEIA (alvo 30)
    # ═══════════════════════════════════════════════════════════════════════
    def e131(self):
        self.an("E13-1")
        self.col_zera()
        # cadeia de 11 contas, a = 5,0 cm ↦ 0,5 u, em y = 2,5 (topo do palco, v2 itens 2 e 9)
        yc = 2.5
        xs = -7.0 + 0.5 * np.arange(11)
        rg = Rel(self).liga(taxa=1 / 12)           # v2 (item 3): a portadora já anda na entrada (câmera lenta 1/12)
        rgp = Rel(self)                            # viagem do grupo: liga no g5
        sg = ValueTracker(0.0)                     # 0 = onda plana viva · 1 = pacote
        kq, wq = E13_K, float(w_cadeia(E13_K))
        sig = 2.2                                  # largura do pacote (em contas)

        def yb(t):
            j = np.arange(11)
            xc = -2.5 + E13_VG / E13_A * rgp()       # centro do grupo (índice de conta)
            s_ = sg.get_value()
            env = 0.18 * (1 - s_) + 0.22 * s_ * np.exp(-((j - xc) / sig) ** 2)
            return env * np.cos(kq * E13_A * j - wq * t)
        molas = VGroup(*[Viva((lambda i: (lambda: Line(P3(xs[i], yc + yb(rg())[i]), P3(xs[i + 1], yc + yb(rg())[i + 1]))
                                          .set_stroke(KM, 1.6, 0.8)))(i), op=1.0) for i in range(10)])
        contas = VGroup()
        for i in range(11):
            c = VGroup(Circle(radius=0.15).set_fill(BLOCO, 1).set_stroke(MAS, 2.0),
                       Arc(radius=0.09, start_angle=1.8, angle=1.1).set_stroke(CONTA_LUZ, 1.2, 0.5))
            c.add_updater((lambda i: (lambda m: m.move_to(P3(xs[i], yc + yb(rg())[i]))))(i))
            contas.add(c)
        cha = chave_h(xs[0], xs[1], yc + 0.42, GEO, rot_=None, para_baixo=False)
        lca = rotm(r"«G|a»", xs[0] + 0.25, yc + 0.72, size=20, ha="center")
        # painel ω × k em (−7; −2), 5,0 × 4,0 u (v2 item 1/2): ka de 0 a 2π em 4,8 u; 2ω₀ em 3,3 u
        ox, oy, H = -7.0, -2.0, 3.3
        self.grade("E13-1 cadeia / painel", -7.0, 2.5, ox, oy)
        sxk = 4.8 / (2 * math.pi)
        ax = eixos81(ox, oy, 5.0, 4.0, hneg=0.0, rx="«L|k»", ry=None)
        ax.add(rotm(r"«V|\omega»", ox - 0.42, oy + 3.8, size=24))
        teto_ = DashedLine(P3(ox, oy + H), P3(ox + 4.8, oy + H), dash_length=0.1).set_stroke(GEO, 1.4, 0.8)
        lteto = rotm(r"2«V|\omega_0»", ox + 4.95, oy + H - 0.05, size=20)
        rk = Rel(self)
        cur = curva_cursor(lambda ka: H * math.sin(ka / 2), rk, ox, oy, sxk, 1.0, X, 2 * math.pi, w=3.4)
        self.cur("ω(k) da cadeia", cur, 0)
        sel = selo_esc91("CÂMERA LENTA (CADEIA)", -1.6, yc, ha="left")      # v2 (item 9): à direita da cadeia, fora do gráfico
        dados = cartao([r"‹CADEIA:› «G|a»=5{,}0\,cm\cdot«V|\omega_0»=20\,rad/s\ \Rightarrow\ «V|v»=«V|\omega_0»«G|a»=1{,}0\,m/s",
                        r"‹ACHE› «L|\lambda»\ ‹PARA› «C|v_g»=«V|v»/2"])
        self.add(molas)
        self.titulo("DISPERSÃO: ONDE A ONDA ANDA NA METADE DA VELOCIDADE", rt=0.7,
                    extra=(*E(cha, lca, ax, sel, ritmo=0.35), *[GrowFromCenter(c) for c in contas], *entra_dados(dados)))
        self.add(contas)
        # g1 · .1 + p1 (desloc: p1 do g4 para o g1): a curva ω(k) nasce com o cursor e a tangente na origem (v)
        self.b()
        self.add(cur)
        rk.liga(taxa=2 * math.pi / 5.0)
        sl0 = H * 0.5 / sxk
        tg0 = seg((ox, oy), (ox + 3.2 / sl0, oy + 3.2), VEL, 2.2, 0.85)
        # chamada de 0,4 u ao longo da tangente; rótulo ≥ 18 px (v2 item 9)
        u0 = np.array([1.0, sl0]) / math.hypot(1.0, sl0)
        e0 = np.array([ox + 3.2 / sl0, oy + 3.2]) + 0.4 * u0
        ch0 = seg((ox + 3.2 / sl0, oy + 3.2), tuple(e0), VEL, 1.2, 0.8)
        ltg0 = rotm(r"«V|v»", e0[0] + 0.04, e0[1] + 0.2, size=28)
        # desloc: g1 → v2 item 14: tangente e rótulo no extra da linha (o play de 0,8 s depois dela atrasava o g2 em 0,47 s)
        self.w(r"«V|\omega»=2«V|\omega_0»\,\mathrm{sen}(«L|k»«G|a»/2)\ ;\ ‹ONDAS LONGAS› («L|k»«G|a»\ll1):",
               r"~«V|\omega»\approx«V|\omega_0»«G|a»«L|k»\ \Rightarrow\ «V|v»=«V|\omega_0»«G|a»=1{,}0\,m/s",
               extra=(Create(teto_), *E(lteto, ritmo=0.5), Create(tg0), Create(ch0), *E(ltg0, ritmo=0.5)))
        # g2 · .2 (desloc do g1)
        self.b()
        self.w(r"«C|v_g»=d«V|\omega»/d«L|k»=«V|\omega_0»«G|a»\cos(«L|k»«G|a»/2)")
        self.b()
        self.w(r"«C|v_g»=«V|v»/2\ \Rightarrow\ \cos(«L|k»«G|a»/2)=1/2\ \Rightarrow\ «L|k»«G|a»/2=\pi/3")
        # g4 · .4 (desloc do g2) + p2: o ponto ka = 2π/3, a tangente (v_g, ciano) e a secante (v_φ, âmbar)
        self.b()
        xp, yp_ = ox + sxk * 2 * math.pi / 3, oy + H * math.sin(math.pi / 3)
        sg_ = H * 0.5 * math.cos(math.pi / 3) / sxk
        ssec = (yp_ - oy) / (xp - ox)
        tgg = seg((xp - 1.25, yp_ - 1.25 * sg_), (xp + 0.6, yp_ + 0.6 * sg_), KC_, 2.6)
        sec = seg((ox, oy), (xp, yp_), AMB, 2.4, 0.95)
        pto = Dot(P3(xp, yp_), radius=0.08, color=AMB).set_z_index(6)
        # chamadas de 0,4 u: v_g (ciano) sai da ponta da tangente; v_φ (âmbar) sai da secante, para baixo
        ug = np.array([1.0, sg_]) / math.hypot(1.0, sg_)
        pg = np.array([xp + 0.6, yp_ + 0.6 * sg_])
        eg = pg + 0.4 * ug
        chg = seg(tuple(pg), tuple(eg), KC_, 1.2, 0.8)
        lvg = rotm(r"«C|v_g»", eg[0] + 0.04, eg[1] + 0.02, size=28)
        pf = np.array([ox + 0.55, oy + 0.55 * ssec])
        ef = pf + 0.4 * np.array([0.8, -0.6])
        chf = seg(tuple(pf), tuple(ef), AMB, 1.2, 0.8)
        lvf = rotm(r"«B|v_\phi»", ef[0] - 0.02, ef[1] - 0.08, size=28)
        tk = VGroup(seg((xp, oy - 0.07), (xp, oy + 0.07), DIM, 1.5), rotm(r"«L|k»«G|a»=2\pi/3", xp + 0.1, oy + 0.3, size=18),
                    DashedLine(P3(xp, oy), P3(xp, yp_), dash_length=0.06).set_stroke(DIM, 1.0, 0.5))
        self.w(r"#«L|k»=2\pi/3«G|a»\ \Rightarrow\ «L|\lambda»=2\pi/«L|k»=3«G|a»=15\,cm",
               extra=(GrowFromCenter(pto), Create(tgg), Create(sec), Create(chg), Create(chf), *E(lvg, lvf, tk, ritmo=0.5)))
        # g5 · .5 + .6 + p3: o pacote se forma e anda pela cadeia mais devagar que as cristas (câmera lenta 1/12)
        self.b()
        rgp.liga(taxa=1 / 12)
        self.play(sg.animate.set_value(1.0), run_time=0.8)
        self.w(r"«V|\omega»=2«V|\omega_0»\,\mathrm{sen}(\pi/3)=34{,}6\,rad/s\ ;\ «L|k»=41{,}9\,rad/m",
               r"~«B|v_\phi»=«V|\omega»/«L|k»=0{,}83\,m/s",
               r"✓ «C|v_g»=0{,}50<«B|v_\phi»=0{,}83<«V|v»=1{,}00\,m/s")
        self.log_din.append(("E13-1", "v_g", E13_VG, "v_phi", E13_VF))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("30_E13-1")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E13-2 · DISPERSÃO NO MAR (alvo 31) — esquema sem escala, tempo acelerado
    # ═══════════════════════════════════════════════════════════════════════
    def e132(self):
        self.an("E13-2")
        self.col_zera()
        tem = VGroup(Ellipse(width=1.6, height=0.9).set_fill(VIOL_ESC, 0.9).set_stroke(VEL, 2.0).move_to(P3(-6.2, 1.5)),
                     *[Arc(radius=0.18 + 0.12 * k, start_angle=0.4, angle=4.6).set_stroke(VIOL_CL, 1.2, 0.5).move_arc_center_to(P3(-6.2, 1.5)) for k in range(3)])
        lt = rot_txt("TEMPESTADE", -6.2, 0.82, cor=WH, size=12.0)
        praia = VGroup(Polygon(P3(-1.8, 1.0), P3(-0.6, 1.0), P3(-0.6, 2.0), P3(-1.55, 2.0)).set_fill("#3B4A33", 0.95).set_stroke("#8FB38A", 1.8),
                       *[seg((-1.45 + 0.22 * k, 1.2), (-1.3 + 0.22 * k, 1.35), "#C9B98A", 1.2, 0.6) for k in range(4)])
        lp = rot_txt("PRAIA", -1.2, 0.72, cor=WH, size=12.0)
        ch = chave_h(-5.4, -1.8, 2.35, GEO, rot_=None, para_baixo=False)
        lch = rotm(r"«G|3\,000\,km»", -3.6, 2.72, size=20, ha="center")
        self.grade("E13-2 tempestade / praia", -6.2, -1.2, 1.5)
        rf, rgp = Rel(self).liga(taxa=1.0), Rel(self)   # rf: fase no referencial do grupo (v2 item 3: anda desde a entrada); rgp: viagem do grupo
        lam_s, sig_ = 0.55, 0.75
        xg0, xg1 = -4.6, -2.6

        def xg():
            return xg0 + (xg1 - xg0) * min(1.0, rgp() / 12.0)

        def onda(xs_, t):
            xc = xg()
            # cristas a v_φ = 2 v_g: no referencial do grupo elas andam a v_g (0,2 u/s na tela)
            return 0.30 * np.exp(-((xs_ - xc) / sig_) ** 2) * np.cos(2 * np.pi * (xs_ - xc - 0.2 * rf()) / lam_s)
        cv = CurvaViva(onda, np.linspace(-5.4, -1.85, 420), lambda a, b: (a, 1.5 + b), rf, AGUA_C, w=2.8)
        chl = Viva(lambda: chave_h(xg() - lam_s / 2, xg() + lam_s / 2, 0.98, LIMA, rot_=None), op=0.0)
        lchl = rotm(r"«L|\lambda»=100\,m", -3.6, 0.55, size=18, ha="center")
        lchl.add_updater(lambda m: m.move_to(P3(xg(), 0.62)))
        cr = Crono(-3.6, -0.35, lambda: min(rgp(), 12.0) / 12.0 * E132_T / 86400, casas=1, unid="DIAS", larg=1.75)
        sel = selo_esc91("TEMPO ACELERADO · ESQUEMA SEM ESCALA", -7.2, -1.15)
        dados = cartao([r"‹ÁGUA FUNDA:› «V|\omega»^2=«G|g»«L|k»\ \cdot\ «L|\lambda»=100\,m\ \cdot\ ‹TEMPESTADE A 3 000 km›"])
        self.add(cv)
        self.titulo("DISPERSÃO NO MAR: A ONDULAÇÃO QUE VIAJA DIAS", rt=0.7,
                    extra=(*E(tem, lt, praia, lp, ch, lch, sel, ritmo=0.35), Create(cv), *entra_dados(dados)))
        self.add(chl)
        self.play(chl.entra(), *E(lchl, ritmo=0.5), run_time=0.6)
        self.b()
        self.w(r"«V|\omega»=\sqrt{«G|g»«L|k»}\ \Rightarrow\ «C|v_g»=d«V|\omega»/d«L|k»",
               r"~=\tfrac{1}{2}\sqrt{«G|g»/«L|k»}=\tfrac{1}{2}«V|\omega»/«L|k»=\tfrac{1}{2}«B|v_\phi»")
        # g2 · .2 + .3 (desloc: .2 do g1) + p1 (desloc do g3): as cristas atravessam o grupo (referencial do grupo)
        self.b()
        self.w(r"«L|k»=2\pi/100=0{,}0628\,rad/m\ ;\ «B|v_\phi»=\sqrt{«G|g»/«L|k»}",
               r"~=\sqrt{9{,}8/0{,}0628}=12{,}5\,m/s",
               r"#«C|v_g»=\tfrac{1}{2}«B|v_\phi»=6{,}24\,m/s\ ;\ «V|T»=«L|\lambda»/«B|v_\phi»=8{,}0\,s")
        # g3 · .4 + .5 (desloc do g2) + p2: o grupo atravessa o mapa e o cronômetro corre até 5,6 dias
        self.b()
        cr.set_opacity(0)
        self.add(cr)
        self.play(cr.animate.set_opacity(1), run_time=0.4)
        rgp.liga(taxa=1.0)
        self.w(r"#t=3\,000\,000\,m/6{,}24\,m/s=4{,}8\cdot10^5\,s=5{,}6\ ‹DIAS›",
               r"✓ ‹PERÍODO DE 8 s: ONDULAÇÃO TÍPICA›", r"~‹DE TEMPESTADE DISTANTE›")
        self.log_din.append(("E13-2", "dias", E132_T / 86400))
        self.ate_t(max(self.t, self.alvo / FPS - 1.0))
        self.marca("31_E13-2")
