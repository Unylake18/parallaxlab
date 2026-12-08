"""yt_0091 · PE3 = E8-1 a potência numa corda de piano · E8-2 a potência exigida e o limite · E9-1 a formiga sem peso ·
E9-2 um fio de violão · E10-1 a cuba · E10-2 duas fontes · E10-3 o mínimo não é zero e 1/r² (alvos 18–24).
Deslocamentos de item para outro gatilho (handoff §0.1) marcados com '# desloc:'."""
from c91 import *  # noqa: F401,F403

MIN = r"m\acute{\imath}n"


def clip_reta(p, d, x0, x1, y0, y1):
    """Segmento da reta p + s·d dentro da caixa [x0, x1] × [y0, y1] (ou None)."""
    lo, hi = -1e9, 1e9
    for k, (a, b) in enumerate(((x0, x1), (y0, y1))):
        if abs(d[k]) < 1e-9:
            if not (a <= p[k] <= b):
                return None
            continue
        s1, s2 = (a - p[k]) / d[k], (b - p[k]) / d[k]
        lo, hi = max(lo, min(s1, s2)), min(hi, max(s1, s2))
    if hi - lo < 1e-3:
        return None
    return (p[0] + lo * d[0], p[1] + lo * d[1]), (p[0] + hi * d[0], p[1] + hi * d[1])


def segue_em(m, f, borda=ORIGIN):
    m.add_updater(lambda mm: mm.move_to(P3(*f()), aligned_edge=borda))
    return m


class PE3(Base):
    ANTES = "FIXA DE UM LADO, LIVRE DO OUTRO: QUANDO A CORDA VOLTA AO INÍCIO?"          # emenda: o cabeçalho do último quadro do lote anterior

    def corpo(self):
        self.e81()
        self.e82()
        self.e91()
        self.e92()
        self.e101()
        self.e102()
        self.e103()
        self.encerra(rt=0.4)

    # ═══════════════════════════════════════════════════════════════════════
    # E8-1 · A POTÊNCIA NUMA CORDA DE PIANO (alvo 18) — câmera lenta 1/240, amplitude ×42
    # ═══════════════════════════════════════════════════════════════════════
    def e81(self):
        self.an("E8-1")
        self.col_zera()
        rel = Rel(self).liga(taxa=1 / 240)
        amp = ValueTracker(1.0)
        xa, yc, sx = -6.4, 2.0, 4.5                     # 0,800 m em 3,6 u
        sy = 0.30 / E8_A                                 # 1,6 mm → 0,30 u (×42 em relação a sx)
        kk = E8_W / E8_V
        cd = Corda(lambda x, t: amp.get_value() * E8_A * np.cos(E8_W * t - kk * x), rel, mapa_h(xa, sx, yc, sy), 0.0, 0.800, 0.05,
                   r=0.07, wfio=1.8)
        mao = Mao(cd, 0.0)
        self.grade("E8-1 corda (mão, nível)", xa, yc)
        chL = VGroup(seta_dupla_h(xa, xa + 3.6, 2.62, GEO, w=1.6), rotm(r"«G|L»=0{,}800\,m", xa + 1.8, 2.82, size=19, ha="center"))
        sel = selo_esc91("AMPLITUDE AMPLIADA ×42 · CÂMERA LENTA", xa, 1.35)
        # painel P × t em (−7; −1): dois períodos da onda (1/60 s) em 4,8 u (desvio da tabela §4.1: origem em cruzamento inteiro, avaliação v1 item 1)
        ox, oy = -7.0, -1.0
        self.grade("E8-1 painel P×t", ox, oy)
        stt = 4.8 / (2 / E8_F)
        sP = 0.9 / (2 * E8_P)
        tmx = 2 / E8_F
        ax = eixos81(ox, oy, 5.0, 1.0, hneg=0.0, rx="t", ry="«C|P»")
        rc = Rel(self)
        rc.tmax = tmx
        cP = curva_cursor(lambda t: 2 * E8_P * math.cos(E8_W * t) ** 2, rc, ox, oy, stt, sP, KC, tmx, w=3.0)
        cP.set_z_index(3)                                # as tracejadas (P̄, P̄/4) ficam atrás das curvas
        self.cur("P(t)", cP, 0)
        pP = Viva(lambda: Dot(cP.ponta(), radius=0.06, color=KC), op=0.0)

        def med(fr, pm, cor=KC):
            def f():
                t_ = min(rc(), tmx)
                x1 = ox + max(0.02, t_ * stt)
                return DashedLine(P3(ox, oy + pm * sP), P3(x1, oy + pm * sP), dash_length=0.09).set_stroke(cor, 2.2, 0.8 if fr() else 0.0)
            return Viva(f, op=1.0)
        on = [False]
        lmed = med(lambda: on[0], E8_P)
        lmed.set_z_index(1)
        rP = rotm(r"«C|\bar{P}»=0{,}223\,W", ox + 5.15, oy + 0.66, size=19)
        dados = cartao([r"«M|m»=3{,}00\,g\cdot«G|L»=0{,}800\,m\cdot«F|F_T»=25{,}0\,N",
                        r"«V|f»=120\,Hz\cdot«X|A»=1{,}6\,mm"])
        self.add(cd)
        self.titulo("A POTÊNCIA NUMA CORDA DE PIANO", rt=0.7,
                    extra=(nasce(cd, 1.2), *E(chL, sel, ax, ritmo=0.35), *entra_dados(dados)))
        self.play(FadeIn(mao), run_time=0.4)
        # a potência instantânea começa a ser traçada já no palco (o cursor anda com a mesma câmera lenta da corda)
        self.add(cP, pP, lmed)
        rc.liga(taxa=1 / 240)
        self.play(pP.entra(), run_time=0.4)
        # g1 · .1 + .2 + .3 (desloc: .3 do g2 para o g1, onde a fala diz o ômega)
        self.b()
        self.w(r"«M|\mu»=0{,}00300/0{,}800=3{,}75\cdot10^{-3}\,kg/m",
               r"\sqrt{«M|\mu»«F|F_T»}=\sqrt{3{,}75\cdot10^{-3}\cdot25{,}0}=0{,}306\,kg/s",
               r"«V|\omega»=2\pi«V|f»=2\pi\cdot120=754\,rad/s",
               r"~«V|\omega»^2«X|A»^2=(754\cdot1{,}6\cdot10^{-3})^2=1{,}455\,\mathrm{m^2/s^2}")
        # g2 · .4 + p1 (desloc: p1 do g4 para o g2): a média P̄ nasce com o tempo, sempre embaixo de P ≥ 0
        self.b()
        on[0] = True
        rc.liga(taxa=1 / 240)
        self.w(r"«C|\bar{P}»=\tfrac{1}{2}\sqrt{«M|\mu»«F|F_T»}\,«V|\omega»^2«X|A»^2",
               r"#~=\tfrac{1}{2}\cdot0{,}306\cdot1{,}455=0{,}223\,W", extra=(*E(rP, ritmo=0.5),))
        # g3 · .5 + p2 (desloc: p2 do g4 para o g3): A → A/2, a curva nova e P̄/4
        self.b()
        rc2 = Rel(self)
        rc2.tmax = tmx
        cP2 = curva_cursor(lambda t: 0.5 * E8_P * math.cos(E8_W * t) ** 2, rc2, ox, oy, stt, sP, "#9BEFFF", tmx, w=3.0)
        cP2.set_z_index(3)
        self.cur("P(t) com A/2", cP2, 2)

        def f2():
            t_ = min(rc2(), tmx)
            return DashedLine(P3(ox, oy + E8_P / 4 * sP), P3(ox + max(0.02, t_ * stt), oy + E8_P / 4 * sP), dash_length=0.09).set_stroke("#9BEFFF", 1.2, 0.8)
        lmed2 = Viva(f2, op=1.0)
        lmed2.set_z_index(1)
        rP2 = rotm(r"«C|\bar{P}»/4", ox + 5.15, oy + 0.28, size=19)
        self.add(cP2, lmed2)
        rc2.liga(taxa=1 / 240)
        self.w(r"#«X|A»\rightarrow«X|A»/2:\ «C|\bar{P}»\rightarrow«C|\bar{P}»/4=55{,}7\,mW",
               extra=(amp.animate.set_value(0.5), fade_curva(cP, 1.0, 0.4), *E(rP2, ritmo=0.5)))
        self.b()
        self.w(r"✓ «C|\bar{P}»=\tfrac{1}{2}«M|\mu»«V|v»«V|\omega»^2«X|A»^2\ \ («V|v»=\sqrt{«F|F_T»/«M|\mu»}=81{,}6\,m/s)",
               r"~=0{,}223\,W\ ;\ «L|k»«X|A»=0{,}015\ll1")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("18_E8-1")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E8-2 · A POTÊNCIA EXIGIDA E O LIMITE DA APROXIMAÇÃO (alvo 19) — A e λ na mesma escala (sem ampliar)
    # ═══════════════════════════════════════════════════════════════════════
    def e82(self):
        self.an("E8-2")
        self.col_zera()
        rel = Rel(self).liga(taxa=1 / 375)              # 150 Hz → 0,4 Hz na tela
        x0, x1, yc, Lu = -6.8, -2.6, 1.2, 2.2           # λ = 20 cm = 2,2 u
        kk = 2 * np.pi / Lu
        Atrue = E82_A / E82_LAM * Lu                     # 0,778 u (mesma escala de λ)
        Au = ValueTracker(0.25)
        Wt = E82_W

        def yw(xs, t):
            return Au.get_value() * np.sin(kk * (xs - x0) - Wt * t)
        cv = CurvaViva(yw, np.linspace(x0, x1, 320), lambda a, b: (a, yc + b), rel, X, w=3.4)
        rep = tracejado((x0, yc), (x1 + 0.4, yc), GEO, 1.0, 0.45, dash=0.10)
        self.grade("E8-2 onda (x0, nível)", x0, yc)
        chl = VGroup(chave_h(x0, x0 + Lu, 2.3, LIMA), rotm(r"«L|\lambda»=20\,cm", x0 + Lu / 2, 2.62, size=20, ha="center"))
        qA = rotm(r"«X|A»=\,?", -2.35, yc + 0.08, size=21)
        sel = selo_esc91("AMPLITUDE E COMPRIMENTO DE ONDA NA MESMA ESCALA · CÂMERA LENTA", -7.2, -0.75)
        dados = cartao([r"«M|m»=6{,}00\,g\cdot«G|L»=8{,}00\,m\cdot«V|v»=30{,}0\,m/s\cdot«L|\lambda»=0{,}200\,m\cdot«C|\bar{P}»=50{,}0\,W",
                        r"‹ACHE A AMPLITUDE; SE› «V|v» \rightarrow 2«V|v» ‹(MESMO› «L|\lambda»‹), QUANTO VALE› «C|\bar{P}»‹?›"])
        self.titulo("A POTÊNCIA EXIGIDA E O LIMITE DA APROXIMAÇÃO", rt=0.7,
                    extra=(*E(rep, chl, qA, ritmo=0.35), *entra_dados(dados)))
        self.add(cv)
        self.play(Create(cv), *E(sel, ritmo=0.4), run_time=1.0)
        self.b()
        self.w(r"«M|\mu»=6{,}00\cdot10^{-3}/8{,}00=7{,}50\cdot10^{-4}\,kg/m",
               r"~«V|\omega»=2\pi«V|v»/«L|\lambda»=2\pi\cdot30{,}0/0{,}200=942\,rad/s")
        # g2 · .2 + .3 (desloc: .3 do g3 para o g2): a amplitude achada é desenhada na escala real de λ
        self.b()
        brA = VGroup(seta_dupla_v(-2.4, yc, yc + Atrue, X, w=1.8), rotm(r"«X|A»=7{,}07\,cm", -2.25, yc + Atrue / 2, size=20))
        self.w(r"«X|A»^2=2«C|\bar{P}»/(«M|\mu»«V|v»«V|\omega»^2)=2\cdot50{,}0/(7{,}50\cdot10^{-4}\cdot30{,}0\cdot942^2)",
               r"~=5{,}0\cdot10^{-3}\,\mathrm{m^2}")
        self.w(r"#«X|A»=7{,}07\,cm", extra=(Au.animate.set_value(Atrue), FadeOut(qA), *E(brA, ritmo=0.5)))
        self.remove(qA)
        self.b()
        self.w(r"«V|v»\rightarrow2«V|v»,\ «L|\lambda»\ ‹FIXO› \Rightarrow\ «V|\omega»\rightarrow2«V|\omega»:",
               r"&~«C|\bar{P}»\propto«V|v»«V|\omega»^2\propto«V|v»^3\Rightarrow«C|\bar{P}»\rightarrow8«C|\bar{P}»=400\,W")
        # g4 · .5 + p1 + p2 (desloc: .5 do g3 e p1/p2 do g5 para o g4, onde a fala manda conferir a inclinação)
        self.b()

        def xz():
            ph = (Wt * rel()) % (2 * np.pi)
            x_ = x0 + ph / kk
            return x_ + Lu if x_ < x0 + 0.6 else x_

        def tg_():
            x_ = xz()
            s_ = kk * Au.get_value()
            d = 0.62 / math.sqrt(1 + s_ * s_)
            return VMobject().set_points_as_corners([P3(x_ - d, yc - s_ * d), P3(x_ + d, yc + s_ * d)]).set_stroke(ANG, 3.2)

        def ar_():
            x_ = xz()
            ang = math.atan(kk * Au.get_value())
            return Arc(radius=0.42, start_angle=0, angle=ang).move_arc_center_to(P3(x_, yc)).set_stroke(ANG, 2.0)
        tg = Viva(tg_)
        ar = Viva(ar_)
        lt = rotm(r"‹B|INCLINAÇÃO MÁXIMA:› \ «L|k»«X|A»=2{,}2\ \Rightarrow\ «P|66^\circ»", -6.8, -0.15, size=20)
        self.add(tg, ar)
        self.w(r"⚠ «L|k»«X|A»=2\pi\cdot7{,}07/20{,}0=2{,}2", r"~\Rightarrow\ ‹INCLINAÇÃO MÁXIMA› \approx«P|66^\circ»",
               extra=(tg.entra(), ar.entra(), *E(lt, ritmo=0.5)))
        self.b()
        self.w(r"‹FÓRMULA ASSUMIU› «L|k»«X|A»\ll1\ \Rightarrow\ ‹O NÚMERO NÃO É CONFIÁVEL›",
               r"~‹(E 50 W NUM FIO DE 6 g...)›")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("19_E8-2")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E9-1 · A FORMIGA SEM PESO: A CONTA (alvo 20) — amplitude ilustrativa, câmera lenta
    # ═══════════════════════════════════════════════════════════════════════
    def e91(self):
        self.an("E9-1")
        self.col_zera()
        rel = Rel(self).liga(taxa=1.0)
        xa, yc, Lu, xf = -7.0, 1.4, 3.0, 3.0            # λ = 3,0 u; a formiga em x = −4,0 (crista em t = 0)
        kk, ws = 2 * np.pi / Lu, 2 * np.pi / 4.0         # 1 oscilação a cada 4 s na tela
        Au = ValueTracker(0.45)
        solta = ValueTracker(0.0)
        self.e9 = (rel, Au, solta)

        def yf(x, t):
            return Au.get_value() * np.cos(kk * (np.asarray(x, float) - xf) - ws * t)
        cd = Corda(yf, rel, mapa_h(xa, 1.0, yc, 1.0), 0.0, 5.6, 0.25, r=0.07, wfio=2.0)
        self.grade("E9-1 corda (início, nível, formiga)", xa, yc, xa + xf)

        def ph():
            return -ws * rel()

        def ypt():
            return yc + Au.get_value() * math.cos(ph())

        def lift():
            return 0.09 * solta.get_value() * max(0.0, math.cos(ph())) ** 14
        fo = formiga(0, 0, s=1.9, cor=WH)
        segue_em(fo, lambda: (xa + xf, ypt() + 0.03 + lift()), DOWN)
        G_U = 0.85

        def a_rel():                                      # a/g (para baixo > 0); a_máx = g quando A = 0,7 u
            return Au.get_value() * math.cos(ph()) / 0.7
        yb = lambda: ypt() + 0.03 + lift() + 0.12       # noqa: E731
        smg = SetaViva(lambda: ((xa + xf - 0.37, yb()), (xa + xf - 0.37, yb() - G_U)), FC, w=3.2, ponta=0.17, larg=0.14)
        sac = SetaViva(lambda: ((xa + xf + 0.30, yb()), (xa + xf + 0.30, yb() - G_U * a_rel())), ACC, w=3.2, ponta=0.17, larg=0.14)
        lmg = segue(rotm(r"«M|m»«G|g»", 0, 0, size=21), lambda: (xa + xf - 0.77, yb() - 0.62))
        lac = segue(rotm(r"«A|a»", 0, 0, size=21), lambda: (xa + xf + 0.58, yb() - 0.45))
        for m_ in (lmg, lac):
            m_._sobre = True
        yp = yc + 0.7                                         # o pico de ω²A = g (A = 0,7 u)
        eq = VGroup(tracejado((xa + xf + 0.45, yp), (xa + xf + 1.15, yp), GEO, 1.4, 0.8, dash=0.09),
                    rotm(r"«V|\omega»^2«X|A»=«G|g»", xa + xf + 1.25, yp + 0.02, size=24))
        sel = selo_esc91("AMPLITUDE AMPLIADA · CÂMERA LENTA", -7.0, 2.75)
        dados = cartao([r"‹UMA FORMIGA SOBRE UMA CORDA COM TENSÃO› «F|F_T» ‹E DENSIDADE LINEAR› «M|\mu»",
                        r"‹ONDA SENOIDAL DE COMPRIMENTO› «L|\lambda»", r"‹ACHE A MENOR AMPLITUDE EM QUE ELA FICA SEM PESO›"])
        self.add(cd)
        self.titulo("A FORMIGA SEM PESO: A CONTA", rt=0.7, extra=(nasce(cd, 1.2), *E(sel, ritmo=0.35), *entra_dados(dados)))
        self.play(FadeIn(fo), run_time=0.4)
        self.palco9 = (cd, fo)
        # g1 · .1 + p1 (desloc: p1 do g5 para o g1, onde a fala fala da crista): as duas setas
        self.b()
        self.add(smg, sac)
        self.w(r"‹SEM PESO = A CORDA DESCE COM› «A|a»=«G|g»", r"~‹(QUEDA LIVRE) NA CRISTA›",
               extra=(GrowFromCenter(smg), GrowFromCenter(sac), *E(lmg, lac, ritmo=0.5)))
        self.b()
        self.w(r"«A|\ddot{y}»=-«V|\omega»^2«X|y»\ \Rightarrow\ «A|a_{máx}»=«V|\omega»^2«X|A»")
        # g3 · .3 + p2 (desloc: p2 do g6 para o g3): a amplitude chega a ω²A = g; as setas ficam iguais e a formiga descola
        self.b()
        self.w(r"«V|\omega»^2«X|A»=«G|g»\ \Rightarrow\ «X|A»=«G|g»/«V|\omega»^2",
               extra=(Au.animate.set_value(0.7), solta.animate.set_value(1.0), *E(eq, ritmo=0.5)))
        self.b()
        self.w(r"«V|\omega»=2\pi«V|v»/«L|\lambda»=(2\pi/«L|\lambda»)\sqrt{«F|F_T»/«M|\mu»}",
               r"~\Rightarrow\ «V|\omega»^2=4\pi^2«F|F_T»/(«M|\mu»«L|\lambda»^2)")
        self.b()
        self.w(rf"#«X|A_{{{MIN}}}»=«G|g»«M|\mu»«L|\lambda»^2/(4\pi^2«F|F_T»)")
        self.b()
        self.w(r"✓ ‹UNIDADE:› \ (\mathrm{m/s^2})(\mathrm{kg/m})(\mathrm{m^2})/\mathrm{N}=\mathrm{m}")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("20_E9-1")
        self.palco9 = (cd, fo, smg, sac, lmg, lac, eq, sel)
        self.fecha_ancora(keep=self.palco9, antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E9-2 · QUANTO VALE? UM FIO DE VIOLÃO (alvo 21)
    # ═══════════════════════════════════════════════════════════════════════
    def e92(self):
        self.an("E9-2")
        self.col_zera()
        dados = cartao([r"«F|F_T»=100\,N\cdot«M|\mu»=10{,}0\,g/m\cdot«L|\lambda»=1{,}00\,m",
                        rf"‹A FORMIGA DO EXERCÍCIO ANTERIOR: ACHE› «X|A_{{{MIN}}}»"])
        self.titulo("QUANTO VALE? UM FIO DE VIOLÃO", rt=0.7, extra=(*entra_dados(dados),))
        # medidor: 70 µm ↦ 2,8 u (0,04 u/µm)
        ox = -7.0
        self.grade("E9-2 medidor", ox, -0.1, ox, -0.8)
        bA = Rectangle(width=2.8 * E9_A * 1e6 / 70, height=0.38).set_stroke(X, 1.4).set_fill(X, 0.85)
        bA.move_to(P3(ox, 0.09), aligned_edge=LEFT)
        bH = Rectangle(width=2.8, height=0.38).set_stroke(GEO, 1.4).set_fill(GEO, 0.55)
        bH.move_to(P3(ox, -0.61), aligned_edge=LEFT)
        lA = rotm(r"«X|24{,}8\,\mu\mathrm{m}»", ox + bA.width + 0.18, 0.02, size=20)
        lH = rotm(r"‹G|1 FIO DE CABELO (~70› \,«G|\mu\mathrm{m}»‹G|)›", ox + 2.98, -0.68, size=20)
        regua = VGroup(*[seg((ox + 0.4 * i, -0.86), (ox + 0.4 * i, -0.80 if i % 5 else -0.76), DIM, 1.2) for i in range(8)])
        self.b()
        self.w(r"«V|v»=\sqrt{100/0{,}0100}=100\,m/s\ ;\ «V|f»=«V|v»/«L|\lambda»=100\,Hz",
               r"~«V|\omega»=2\pi«V|f»=628\,rad/s")
        self.b()
        self.w(rf"«X|A_{{{MIN}}}»=«G|g»/«V|\omega»^2=9{{,}}8/628^2=2{{,}}48\cdot10^{{-5}}\,m",
               rf"#«X|A_{{{MIN}}}»=24{{,}}8\,\mu\mathrm{{m}}\ \ (‹MENOS QUE UM FIO DE CABELO›)")
        # g3 · p1 (desloc: p1 do g4 para o g3, onde a fala compara com o fio de cabelo)
        self.b()
        self.play(GrowFromEdge(bA, LEFT), GrowFromEdge(bH, LEFT), Create(regua), *E(lA, lH, ritmo=0.5), run_time=1.4)
        # g4 · .4 (desloc do g3)
        self.b()
        self.w(rf"«L|k»«X|A»=(2\pi/1{{,}}00)(2{{,}}48\cdot10^{{-5}})=1{{,}}6\cdot10^{{-4}}\ll1\ «T|\checkmark»")
        # g5 · .5 + p2: a corda lenta da mesa, meio hertz, com quase um metro de amplitude
        self.b()
        rm = Rel(self).liga(taxa=1.0)
        xm0, ym = -7.0, -1.75
        mesa = Corda(lambda x, t: 0.99 * np.cos(np.pi * (t - x / 10.0)) * (x <= 10.0 * t), rm, mapa_h(xm0, 0.18, ym, 0.18), 0.0, 20.0, 1.0,
                     r=0.055, wfio=1.6)
        lm_ = rotm(r"‹G|MESA:› «V|f»=0{,}50\,Hz\ \Rightarrow\ «X|A»=0{,}99\,m", -3.15, -1.75, size=19)
        sm = selo_esc91("ESQUEMA (1 u = 5,6 m)", -3.15, -2.15)
        self.add(mesa)
        self.w(rf"✓ «V|f»\rightarrow2«V|f»:\ «X|A_{{{MIN}}}»\rightarrow«X|A_{{{MIN}}}»/4",
               r"~«V|f»=0{,}50\,Hz\ (‹A MESA›):\ «X|A»=0{,}99\,m", extra=(nasce(mesa, 1.0), *E(lm_, sm, ritmo=0.5)))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("21_E9-2")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E10-1 · A CUBA: REFRAÇÃO E O ÂNGULO CRÍTICO (alvo 22) — 1 u = 3,0 cm, câmera lenta 0,1×
    # ═══════════════════════════════════════════════════════════════════════
    def e101(self):
        self.an("E10-1")
        self.col_zera()
        rel = Rel(self).liga(taxa=0.1)
        CX0, CX1, Y0, Y1, XF = -7.2, -0.6, -1.6, 3.2, -3.8
        P0 = np.array([XF, 0.8])
        th1, th2 = E10_TH1, E10_TH2
        d1 = np.array([math.cos(th1), -math.sin(th1)])
        d2 = np.array([math.cos(th2), -math.sin(th2)])
        L1, L2 = 2.0, 1.0
        self.grade("E10-1 cuba (x0, x1, y0, y1, fronteira)", CX0, CX1, Y0, Y1, XF)
        fundo = Rectangle(width=XF - CX0, height=Y1 - Y0).set_stroke(width=0).set_fill(AGUA1, 0.9).move_to(P3((CX0 + XF) / 2, (Y0 + Y1) / 2))
        raso = Rectangle(width=CX1 - XF, height=Y1 - Y0).set_stroke(width=0).set_fill(AGUA2, 0.9).move_to(P3((XF + CX1) / 2, (Y0 + Y1) / 2))
        vidro = Rectangle(width=CX1 - XF - 0.16, height=Y1 - Y0 - 0.16).set_stroke(VIDRO, 1.4, 0.9).set_fill(opacity=0).move_to(raso)
        borda = Rectangle(width=CX1 - CX0, height=Y1 - Y0).set_stroke(GEO, 2.0).set_fill(opacity=0).move_to(P3((CX0 + CX1) / 2, (Y0 + Y1) / 2))
        fr = seg((XF, Y0), (XF, Y1), GEO, 1.6, 0.9)
        rot1 = rot_txt("ÁGUA FUNDA", (CX0 + XF) / 2, Y1 - 0.25, size=13.0)
        rot2 = rot_txt("SOBRE O VIDRO", (XF + CX1) / 2, Y1 - 0.25, size=13.0)
        sel = selo_esc91("1 u = 3,0 cm · CÂMERA LENTA 0,1×", CX0, Y0 - 0.32)

        def frentes():
            tau = rel()
            g = VGroup()
            for d, L, box in ((d1, L1, (CX0 + 0.02, XF, Y0 + 0.02, Y1 - 0.02)), (d2, L2, (XF, CX1 - 0.02, Y0 + 0.02, Y1 - 0.02))):
                nrm = np.array([-d[1], d[0]])
                for n in range(-9, 10):
                    s = L * (n + (5.0 * tau) % 1.0)
                    sg = clip_reta(P0 + s * d, nrm, *box)
                    if sg:
                        g.add(Line(P3(*sg[0]), P3(*sg[1]), stroke_width=2.5, color=X).set_stroke(opacity=0.85))
            return g
        fz = Viva(frentes)
        nor = tracejado((XF - 1.8, P0[1]), (XF + 1.3, P0[1]), ANG, 1.8, 0.95, dash=0.10)
        r1 = Line(P3(*(P0 - 2.6 * d1)), P3(*P0), stroke_width=3.0, color=LIMA)
        r2 = Line(P3(*P0), P3(*(P0 + 2.5 * d2)), stroke_width=3.0, color=LIMA)
        a1 = Arc(radius=0.75, start_angle=PI - th1, angle=th1).move_arc_center_to(P3(*P0)).set_stroke(ANG, 2.2)
        a2 = Arc(radius=0.95, start_angle=-th2, angle=th2).move_arc_center_to(P3(*P0)).set_stroke(ANG, 2.2)
        l1 = rotm(r"«P|45^\circ»", XF - 1.42, P0[1] + 0.12, size=19)
        l2 = rotm(r"«P|20{,}7^\circ»", XF + 1.42, P0[1] - 0.22, size=19)
        dados = cartao([r"«V|f»=5{,}0\,Hz\cdot‹ÁGUA FUNDA› «V|v_1»=0{,}30\,m/s",
                        r"‹SOBRE O VIDRO› «V|v_2»=0{,}15\,m/s\cdot‹INCIDÊNCIA› «P|\theta_1»=«P|45^\circ»"])
        self.titulo("A CUBA: REFRAÇÃO E O ÂNGULO CRÍTICO", rt=0.7,
                    extra=(FadeIn(fundo), FadeIn(raso), Create(borda), Create(fr), Create(vidro), *E(rot1, rot2, sel, ritmo=0.35),
                           *entra_dados(dados)))
        self.add(fz)
        self.play(fz.entra(), run_time=0.8)
        # g1 · .1 + p1 (desloc: p1 do g4 para o g1): a frente chega a 45° (o raio e a normal)
        self.b()
        self.w(r"«L|\lambda_1»=«V|v_1»/«V|f»=0{,}30/5{,}0=6{,}0\,cm\ ;\ «L|\lambda_2»=«V|v_2»/«V|f»=3{,}0\,cm",
               r"~(«V|f»\ ‹É DA FONTE›)", extra=(Create(nor), Create(r1), Create(r2)))
        self.play(Create(a1), Create(a2), *E(l1, l2, ritmo=0.5), run_time=0.6)
        # g2 · .2 + .3 + p2 (desloc: .2 do g1 e p2 do g5 para o g2): o triângulo de hipotenusa comum
        self.b()
        B1, B2 = np.array([XF, -0.9]), np.array([XF, -0.9 + L1 / math.sin(th1)])
        C1 = B1 - L1 * d1
        C2 = B2 + L2 * d2
        tri = VGroup(Line(P3(*B1), P3(*B2), stroke_width=3.4, color=WH),
                     Line(P3(*B1), P3(*C1), stroke_width=3.0, color=LIMA), Line(P3(*C1), P3(*B2), stroke_width=2.4, color=X1),
                     Line(P3(*B2), P3(*C2), stroke_width=3.0, color=LIMA), Line(P3(*C2), P3(*B1), stroke_width=2.4, color=X1))
        lI = rotm(r"I", XF + 0.12, B1[1] - 0.28, size=20)
        lR = rotm(r"R", XF - 0.32, B2[1] + 0.05, size=20)
        ll1 = rotm(r"«L|\lambda_1»", (B1[0] + C1[0]) / 2 - 0.45, (B1[1] + C1[1]) / 2 - 0.12, size=20)
        ll2 = rotm(r"«L|\lambda_2»", (B2[0] + C2[0]) / 2 + 0.05, (B2[1] + C2[1]) / 2 + 0.18, size=20)
        self.w(r"«L|\lambda_1»=\overline{IR}\,\mathrm{sen}\,«P|\theta_1»\ ;\ «L|\lambda_2»=\overline{IR}\,\mathrm{sen}\,«P|\theta_2»\ \ (‹HIPOTENUSA COMUM›)",
               r"\mathrm{sen}\,«P|\theta_1»/\mathrm{sen}\,«P|\theta_2»=«L|\lambda_1»/«L|\lambda_2»=«V|v_1»/«V|v_2»",
               extra=(Create(tri), *E(lI, lR, ll1, ll2, ritmo=0.5)))
        # g3 · .4
        self.b()
        self.w(r"\mathrm{sen}\,«P|\theta_2»=\mathrm{sen}\,«P|45^\circ»\cdot(0{,}15/0{,}30)=0{,}707\cdot0{,}50=0{,}354",
               r"&~\Rightarrow\ «P|\theta_2»=«P|20{,}7^\circ»")
        # g4 · .5 + p3 (desloc: p3 do g5 para o g4): do raso para o fundo, 30° rasante e 40° refletido
        self.b()
        Q = np.array([XF, 2.4])
        e30, e40 = math.radians(30), math.radians(40)
        S30 = Q + 1.8 * np.array([math.cos(e30), -math.sin(e30)])
        S40 = Q + 1.8 * np.array([math.cos(e40), -math.sin(e40)])
        R40 = Q + 1.0 * np.array([math.cos(e40), math.sin(e40)])
        crit = VGroup(DashedLine(P3(*S30), P3(*Q), dash_length=0.09).set_stroke(GEO, 2.2), DashedLine(P3(*Q), P3(XF, Y1 - 0.05), dash_length=0.09).set_stroke(GEO, 2.2))
        tot_ = VGroup(SetaF(S40, Q, LIMA, w=3.0, ponta=0.0001, larg=0.0001), SetaF(Q, R40, LIMA, w=3.0, ponta=0.18, larg=0.15))
        lc = rotm(r"«P|\theta_c=30^\circ»", S30[0] + 0.15, S30[1] + 0.02, size=19)
        l40 = rotm(r"«P|40^\circ»", S40[0] + 0.15, S40[1] - 0.2, size=19)
        self.w(r"‹RASO› \rightarrow ‹FUNDO:› \ \mathrm{sen}\,«P|\theta_c»=«V|v_2»/«V|v_1»=0{,}50\ \Rightarrow\ «P|\theta_c»=«P|30^\circ»",
               extra=(FadeOut(tri), FadeOut(lI), FadeOut(lR), FadeOut(ll1), FadeOut(ll2), Create(crit), *E(lc, ritmo=0.5)))
        self.remove(tri, lI, lR, ll1, ll2)
        self.b()
        self.w(r"⚠ ‹ACIMA DE 30°, NADA PASSA (REFLEXÃO TOTAL)›", extra=(Create(tot_), *E(l40, ritmo=0.5)))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("22_E10-1")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E10-2 · DUAS FONTES (alvo 23) — A, O e B esquemáticos; eixo x (plano por O) ampliado 7×
    # ═══════════════════════════════════════════════════════════════════════
    def e102(self):
        self.an("E10-2")
        self.col_zera()
        rel = Rel(self).liga(taxa=1.0)
        y, XA, XO, XB = 1.5, -6.8, -4.6, -0.2             # palco: topo em y = 2,5, base em −1,85 (≥ 0,4 u acima do topo do DADOS de 3 linhas, −2,26) (avaliação v1 itens 2 e 8)
        SX = 7.0 * (XO - XA) / E10_D                    # u por metro no eixo x (7× a escala de A–O–B)
        self.grade("E10-2 A, O, B (x) e linha", XA, XO, XB, y)
        lin_ = seg((XA, y), (XB, y), GEO, 1.8, 0.8)

        def fonte(x, nome):
            return VGroup(Circle(radius=0.24).set_fill(FC, 1).set_stroke(WH, 1.8).move_to(P3(x, y)),
                          rotm(nome, x - 0.12, y - 0.72, size=30))
        fA, fB = fonte(XA, "A"), fonte(XB, "B")
        pO = VGroup(Dot(P3(XO, y), radius=0.13, color=WH), rotm("O", XO + 0.18, y - 0.5, size=28))
        chd = VGroup(chave_h(XA, XO, y + 0.45, GEO, para_baixo=False), rotm(r"«G|d»", (XA + XO) / 2 - 0.08, y + 0.78, size=26))
        ch2 = VGroup(chave_h(XO, XB, y + 0.45, GEO, para_baixo=False), rotm(r"2«G|d»", (XO + XB) / 2 - 0.15, y + 0.78, size=26))
        eixo = VGroup(DashedLine(P3(XO, 2.4), P3(XO, -1.6), dash_length=0.12).set_stroke(ANG, 2.6, 0.95),
                      SetaF((XO, -1.55), (XO, -1.82), DIM, w=2.6, ponta=0.18, larg=0.15))
        eixo[1]._eixo = True
        lx = rotm("x", XO - 0.42, -1.72, size=26)
        sel = selo_esc91("ESQUEMA · ESCALA DE x AMPLIADA 7×", XO + 0.25, -2.0)
        # desloc: os anéis de A e B nascem no 1º segundo (avaliação v1 item 3; antes entravam no g1)
        def aneis():
            g = VGroup()
            for xc, cor in ((XA, X1), (XB, X2)):
                for n in range(4):
                    r = (0.3 * n + 0.3 * rel()) % 1.2
                    if r <= 0.05:
                        continue
                    ang = np.linspace(0, 2 * np.pi, 97)
                    pts = [(xc + r * math.cos(a_), y + r * math.sin(a_)) for a_ in ang]
                    run = []
                    for q in pts + [(9.0, 0.0)]:                  # o anel é cortado em x ∈ [−7,05; 0,35] (o palco não passa da coluna nem da borda)
                        if -7.05 <= q[0] <= 0.35:
                            run.append(P3(*q))
                            continue
                        if len(run) > 1:
                            g.add(VMobject().set_points_as_corners(run).set_stroke(cor, 2.4, 0.9 * (1 - r / 1.2)))
                        run = []
            return g
        an = Viva(aneis)
        self.add(an)
        dados = cartao([r"‹A E B EM FASE›\cdot«V|f»=20\,kHz\cdot«V|v»=340\,m/s",
                        r"\overline{AB}=10{,}2\,m\ \Rightarrow\ «G|d»=3{,}40\,m",
                        r"‹ACHE› x ‹DOS 2 PRIMEIROS MÍNIMOS E DOS 2 PRIMEIROS MÁXIMOS›"])
        self.dados102 = dados
        self.titulo("DUAS FONTES: ONDE A ONDA SE CANCELA E ONDE SE REFORÇA", rt=0.7,
                    extra=(Create(lin_), *E(fA, fB, pO, chd, ch2, sel, ritmo=0.35), *entra_dados(dados), an.entra()))
        self.play(Create(eixo), *E(lx, ritmo=0.4), run_time=0.6)

        self.b()
        self.w(r"«L|\lambda»=«V|v»/«V|f»=340/20\,000=1{,}70\,cm=«G|d»/200")
        # g2 · .2 + p2 (desloc: p2 do g6 para o g2): O é um máximo
        self.b()
        mx = VGroup(Circle(radius=0.3).set_stroke(TURQ, 2.8).move_to(P3(XO, y)), rotm(r"‹T|MÁXIMO›", XO + 0.36, y + 0.24, size=21))
        self.w(r"«G|\Delta r»=«G|r_B»-«G|r_A»=\sqrt{4«G|d»^2+x^2}-\sqrt{«G|d»^2+x^2}",
               r"~‹EM O:› «G|\Delta r»=2«G|d»-«G|d»=«G|d»=200«L|\lambda»\ \Rightarrow\ ‹MÁXIMO›", extra=(Create(mx[0]), *E(mx[1], ritmo=0.5)))
        self.b()
        self.w(r"‹MÁXIMO:› «G|\Delta r»=n«L|\lambda»\ ;\ ‹MÍNIMO:› «G|\Delta r»=(n+\tfrac{1}{2})«L|\lambda»")
        self.b()
        self.w(r"x\ll«G|d»:\ \sqrt{1+\varepsilon}\approx1+\varepsilon/2",
               r"~\Rightarrow\ «G|\Delta r»\approx(2«G|d»+x^2/4«G|d»)-(«G|d»+x^2/2«G|d»)=«G|d»-x^2/4«G|d»")
        self.b()
        self.w(r"«G|\Delta r»=«G|d»-m«L|\lambda»/2\ \Rightarrow\ x=\sqrt{2m«L|\lambda»«G|d»}",
               r"~=\sqrt{2m\cdot0{,}0170\cdot3{,}40}=0{,}340\sqrt{m}\ \ (\mathrm{m})")
        # g6 · .6 + p3: as marcas aproximadas no eixo
        self.b()
        nomes = ("MÍN", "MÁX", "MÍN", "MÁX")
        tk = VGroup()
        for i, xm in enumerate(E10_APROX):
            yy = y - SX * xm
            tk.add(seg((XO - 0.16, yy), (XO + 0.16, yy), WH, 2.4))
            tk.add(rotm(rf"{xm:.2f}".replace(".", "{,}") + rf"\ ‹G|{nomes[i]}›", XO + 0.3, yy - 0.08, size=21))
        self.w(r"m=1:\ ‹MÍNIMO› 0{,}34\,m\ ;\ m=2:\ ‹MÁXIMO› 0{,}48\,m",
               r"&~m=3:\ ‹MÍNIMO› 0{,}59\,m\ ;\ m=4:\ ‹MÁXIMO› 0{,}68\,m", extra=(*E(tk, ritmo=0.5),))
        # g7 · .7 + p4: os exatos aparecem colados nos aproximados
        self.b()
        ex = VGroup(*[Dot(P3(XO, y - SX * xm), radius=0.085, color=(X1 if i % 2 == 0 else TURQ)) for i, xm in enumerate(E10_EXATOS)])
        self.w(r"✓ ‹EXATO (SEM APROXIMAR):›", r"~0{,}341\ ;\ 0{,}483\ ;\ 0{,}593\ ;\ 0{,}686\,m",
               extra=tuple(GrowFromCenter(d_) for d_ in ex))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("23_E10-2")
        self.fecha_ancora(keep=(dados,), antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E10-3 · O MÍNIMO NÃO É ZERO, E O SOM CAINDO COM 1/r² (alvo 24)
    # ═══════════════════════════════════════════════════════════════════════
    def e103(self):
        self.an("E10-3")
        self.col_zera()
        x0, U_A = -6.6, 1.2                              # a/d ↦ 1,2 u
        ys = (2.85, 2.2, 1.6, 1.05)
        rA = rot_txt("FONTE A", -4.45, ys[0], size=12.0, ha="left")
        rB = rot_txt("FONTE B (2× MAIS LONGE)", -4.45, ys[1], size=12.0, ha="left")
        # ondas das duas fontes vivas desde o 1º segundo (avaliação v1 item 3): amplitudes a/d e a/2d
        rw = Rel(self).liga(taxa=1.0)
        xw0, xw1 = -2.3, -0.3                       # ondas 20 % menores (2,0 u), fim em x = −0,3

        def onda(yy, amp, cor):
            def f():
                xs = np.linspace(xw0, xw1, 70)
                kw = 2 * np.pi / 1.0
                return VMobject().set_points_as_corners([P3(x, yy + amp * math.sin(kw * (x - xw0) - 2.5 * rw())) for x in xs]).set_stroke(cor, 2.8)
            return Viva(f)
        wA, wB = onda(ys[0], 0.176, X1), onda(ys[1], 0.088, X2)
        self.add(wA, wB)
        self.titulo("O MÍNIMO NÃO É ZERO, E O SOM CAINDO COM 1/R²", rt=0.7, extra=(*E(rA, rB, ritmo=0.4), wA.entra(), wB.entra()))
        # g1 · .1 + p1 (desloc: p1 do g6 para o g1): as duas amplitudes
        self.b()
        sA = SetaF((x0, ys[0]), (x0 + U_A, ys[0]), X1, w=3.4, ponta=0.18, larg=0.15)
        sB = SetaF((x0, ys[1]), (x0 + U_A / 2, ys[1]), X2, w=3.4, ponta=0.18, larg=0.15)
        lA = rotm(r"«X1|a»/«G|d»", x0 + U_A + 0.15, ys[0] - 0.08, size=20)
        lB = rotm(r"«X2|a»/2«G|d»", x0 + U_A / 2 + 0.15, ys[1] - 0.08, size=20)
        self.w(r"«X|A»\propto1/«G|r»\ (‹ONDA ESFÉRICA›):\ «X|A_A»=a/«G|d»\ ;\ «X|A_B»=a/2«G|d»",
               extra=(GrowArrow_(sA), GrowArrow_(sB), *E(lA, lB, ritmo=0.5)))
        # g2 · .2: no máximo somam, no mínimo subtraem (o resto é a/2d)
        self.b()
        m1 = VGroup(SetaF((x0, ys[2]), (x0 + U_A, ys[2]), X1, w=3.2, ponta=0.16, larg=0.13),
                    SetaF((x0 + U_A, ys[2]), (x0 + 1.5 * U_A, ys[2]), X2, w=3.2, ponta=0.16, larg=0.13))
        m2 = VGroup(SetaF((x0, ys[3]), (x0 + U_A, ys[3]), X1, w=3.2, ponta=0.16, larg=0.13),
                    SetaF((x0 + U_A, ys[3] - 0.12), (x0 + U_A / 2, ys[3] - 0.12), X2, w=3.2, ponta=0.16, larg=0.13))
        lm1 = rotm(r"‹G|MÁX:› «X|3a»/2«G|d»", x0 + 1.5 * U_A + 0.18, ys[2] - 0.08, size=19)
        lm2 = rotm(r"‹G|MÍN:› «X|a»/2«G|d»", x0 + U_A + 0.18, ys[3] - 0.12, size=19)
        self.w(rf"«X|A_{{máx}}»=a(1/«G|d»+1/2«G|d»)=3a/2«G|d»",
               rf"~«X|A_{{{MIN}}}»=a(1/«G|d»-1/2«G|d»)=a/2«G|d»", extra=(*[GrowArrow_(s_) for s_ in (*m1, *m2)], *E(lm1, lm2, ritmo=0.5)))
        # g3 · .3 + p2 (desloc: p2 do g6 para o g3): as intensidades como áreas (I ∝ A²), 9 : 1
        self.b()
        # a razão 9 : 1 vira rótulo preso às duas linhas de setas (sem os dois quadrados; avaliação v1 item 7)
        brk = VGroup(seg((-2.85, ys[2] + 0.04), (-2.85, ys[3] - 0.04), GEO, 1.8), seg((-2.95, ys[2] + 0.04), (-2.85, ys[2] + 0.04), GEO, 1.8),
                     seg((-2.95, ys[3] - 0.04), (-2.85, ys[3] - 0.04), GEO, 1.8))
        lq = rotm(r"«C|I_{máx}»:«C|I_{" + MIN + r"}»=9:1", -2.7, (ys[2] + ys[3]) / 2 - 0.02, size=19)
        self.w(rf"#«C|I»\propto«X|A»^2\ \Rightarrow\ «C|I_{{máx}}»/«C|I_{{{MIN}}}»=(3/1)^2=9",
               extra=(Create(brk), *E(lq, ritmo=0.5)))
        self.b()
        self.w(r"⚠ ‹O MÍNIMO NÃO É ZERO: AS AMPLITUDES SÃO DIFERENTES›")
        # g5 · p3 (desloc: p3 do g7 para o g5, onde a fala apresenta a fonte): a fonte pontual, o gráfico I × r e o cartão novo
        self.b()
        d0 = self.dados102
        dn = cartao([r"‹FONTE PONTUAL›\cdot«C|I»(7{,}5\,m)=0{,}11\,\mathrm{W/m^2}\cdot‹LIMITE DA DOR› =1{,}0\,\mathrm{W/m^2}",
                     r"‹ACHE A DISTÂNCIA E A POTÊNCIA›"])
        xf, yf, kf = -2.4, -0.4, 0.16                    # 0,16 u por metro
        self.grade("E10-3 fonte pontual", xf, yf)
        esf = VGroup(Circle(radius=7.5 * kf).move_to(P3(xf, yf)).set_stroke(GEO, 2.0).set_fill(KC, 0.06),
                     Circle(radius=E10_R * kf).move_to(P3(xf, yf)).set_stroke(GEO, 2.0).set_fill(KC, 0.14),
                     Dot(P3(xf, yf), radius=0.07, color=WH))
        raios = VGroup(*[SetaF((xf + 0.42 * math.cos(a), yf + 0.42 * math.sin(a)), (xf + 7.5 * kf * math.cos(a), yf + 7.5 * kf * math.sin(a)), KC, w=2.0, ponta=0.13, larg=0.10)
                         for a in np.linspace(0, 2 * np.pi, 9)[:-1] + np.pi / 8])
        for r_ in raios:
            r_._fluxo = True
        lR = rotm(r"«G|R»=7{,}5\,m", xf, yf - 7.5 * kf - 0.32, size=19, ha="center")
        l2r = rotm(r"1/«G|r»^2", xf + 1.3, yf + 1.15, size=18, ha="center")        # o rótulo 1/r² no canto superior direito, fora do círculo, dos raios e dos outros rótulos
        ox, oy, sxr, syI = -7.0, -1.0, 0.3, 1.0       # desvio da tabela §4.1: origem em cruzamento inteiro (avaliação v1 item 1)
        self.grade("E10-3 gráfico I×r", ox, oy)
        axI = eixos81(ox, oy, 2.7, 1.15, hneg=0.0, rx="«G|r»", ry="«C|I»")
        rr = Rel(self)
        rr.tmax = 9.0
        cI = curva_cursor(lambda r: 0.11 * (7.5 / r) ** 2, lambda: 2.3 + rr(), ox, oy, sxr, syI, KC, 9.0, w=3.0, tmin=2.3)
        self.cur("I(r) = 1/r²", cI, 4)
        dor = VGroup(DashedLine(P3(ox, oy + syI), P3(ox + 2.7, oy + syI), dash_length=0.08).set_stroke(GEO, 1.6, 0.8),
                     rot_txt("LIMITE DA DOR", ox + 2.0, oy + syI + 0.17, size=12.0))
        self.play(FadeOut(d0), run_time=0.4)
        self.remove(d0)
        self.add(cI)
        rr.liga(taxa=2.2)
        self.play(*entra_dados(dn), Create(esf[0]), Create(esf[2]), *E(axI, lR, l2r, ritmo=0.4), run_time=1.0)
        self.play(*[GrowArrow_(r_) for r_ in raios], Create(dor[0]), *E(dor[1], ritmo=0.5), run_time=0.8)
        # g6 · .5: I r² constante ⇒ r = 2,49 m (a esfera menor e os dois pontos no gráfico)
        self.b()
        lr = rotm(r"«G|r»=2{,}49\,m", xf + 7.5 * kf + 0.12, yf - 0.02, size=19)
        ldr = seg((xf + E10_R * kf, yf), (xf + 7.5 * kf + 0.1, yf), GEO, 1.4, 0.85)
        p1 = Dot(P3(ox + 7.5 * sxr, oy + 0.11 * syI), radius=0.065, color=WH)
        p2 = Dot(P3(ox + E10_R * sxr, oy + 1.0 * syI), radius=0.065, color=WH)
        self.w(r"«C|I»«G|r»^2=‹CONSTANTE›:\ 1{,}0\cdot«G|r»^2=0{,}11\cdot7{,}5^2",
               r"~\Rightarrow\ «G|r»=7{,}5\sqrt{0{,}11}=2{,}49\,m\ \ (‹APROXIMA› 5{,}0\,m)",
               extra=(Create(esf[1]), Create(ldr), GrowFromCenter(p1), GrowFromCenter(p2), *E(lr, ritmo=0.5)))
        self.b()
        self.w(r"#«C|P»=4\pi«G|r»^2«C|I»=4\pi(7{,}5)^2(0{,}11)=78\,W",
               r"✓ «C|P»=4\pi(2{,}49)^2(1{,}0)=78\,W")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("24_E10-3")
