"""yt_0091 · PE1 = E1-1 ler a função de onda · E1-2 a equação de onda · E2-1 o tsunami · E2-2 a água só sobe e desce ·
E3-1 a corda de 20 m · E3-2 a fase e a potência · E4-1 o fio de aço · E4-2 a sensibilidade (alvos 04–11).
Deslocamentos de item para o gatilho vizinho (permitidos pelo handoff §0.1) marcados com '# desloc:'."""
from c91 import *  # noqa: F401,F403


class PE1(Base):
    ANTES = None

    def corpo(self):
        self.e11()
        self.e12()
        self.e21()
        self.e22()
        self.e31()
        self.e32()
        self.e41()
        self.e42()
        self.encerra(rt=0.4)

    # ═══════════════════════════════════════════════════════════════════════
    # E1-1 · LER A FUNÇÃO DE ONDA (alvo 04)
    # ═══════════════════════════════════════════════════════════════════════
    def e11(self):
        self.an("E1-1")
        self.col_zera()
        rel = Rel(self).liga(taxa=1 / 60)          # câmera lenta: 1 período (0,036 s) em 2,16 s
        LU = 2.0                                    # λ = 2,0 u no gráfico (ilustrativo)
        sxx = LU / E1_LAM
        stt = LU / E1_T
        AM = 0.7                                    # amplitude na tela (u)
        AY = AM / E1_A
        ox, oy1, oy2 = -7.0, 1.0, -1.0              # v2: origens em cruzamento inteiro (avaliação item 1); palco de y = 2,44 a −2,09
        self._p2 = True                             # a onda do y(x) já anda desde o 1º segundo (sem reinício no g5)
        self.grade("E1-1 painéis y(x) e y(t)", ox, oy1, ox, oy2)
        ax1 = eixos81(ox, oy1, 4.0, 0.75, hneg=0.75, rx="x", ry=None)
        ax2 = eixos81(ox, oy2, 4.0, 0.75, hneg=0.75, rx="t", ry=None)
        ly1 = rotm(r"«X|y»", ox - 0.5, oy1 + 0.85, size=24)      # «y» à esquerda do eixo (não cruza a seta da crista)
        ly2 = rotm(r"«X|y»", ox - 0.5, oy2 + 0.85, size=24)
        c1x = CurvaViva(lambda xs, t: E1_A * np.cos(2 * np.pi * (xs / E1_LAM - (t if self._p2 else 0) / E1_T)),
                        np.linspace(0, 4.0 / sxx, 260), lambda xs, ys: (ox + sxx * xs, oy1 + AY * ys), rel, X, w=3.2)
        rel2 = Rel(self).liga(taxa=1 / 60)          # relógio próprio do y(t): o p2 não o reinicia
        cur2 = curva_cursor(lambda t: E1_A * np.cos(-2 * np.pi * t / E1_T) * AY, rel2, ox, oy2, stt, 1.0, X, 4.0 / stt, w=3.2)
        pc2 = ponto_cursor(lambda t: E1_A * np.cos(-2 * np.pi * min(t, 4.0 / stt) / E1_T) * AY, lambda: min(rel2(), 4.0 / stt),
                           ox, oy2, stt, 1.0, cor=WH, linha=False)
        self.cur("y(t) em x = 0", cur2, 1)
        cap1 = rotm(r"«X|y»(x)\ ‹G|EM› t", -2.1, 1.75, size=20)
        cap2 = rotm(r"«X|y»(t)\ ‹G|EM› x=0", -2.1, -0.25, size=20)
        sel = selo_esc91("CÂMERA LENTA", -2.1, -1.4)
        dados = cartao([r"«X|y»(x,t)=6{,}50\,mm\cdot\cos2\pi\,(x/28{,}0\,cm-t/0{,}0360\,s)"])
        cx = Create(c1x, rate_func=linear)
        self.add(cur2, pc2)
        self.titulo("LER A FUNÇÃO DE ONDA", rt=0.7, extra=(*E(ax1, ax2, ly1, ly2, cap1, cap2, sel, ritmo=0.35), *entra_dados(dados)))
        self.play(cx, run_time=1.4)
        # g1 · forma padrão
        self.b()
        self.w(r"‹FORMA PADRÃO:› «X|y»=«X|A»\cos2\pi\,(x/«L|\lambda»-t/«V|T»)")
        # g2 · E1-1.2 + E1-1.p1: A, λ e T voam para os gráficos  (desloc: .2 do g1 para o g2; p1 do g5 para o g2)
        self.b()
        chl = chave_h(ox, ox + LU, 2.3, LIMA, rot_=None)
        chT = chave_h(ox, ox + LU, -1.95, VEL, rot_=None)
        lA = rotm(r"«X|A»", ox - 0.58, oy1 + AM / 2 - 0.1, size=22)
        lL = rotm(r"«L|\lambda»", ox + LU + 0.2, 2.2, size=22)             # à direita da chave (topo do palco em 2,5)
        lT = rotm(r"«V|T»", ox + LU + 0.2, -2.05, size=22)
        brA = seta_dupla_v(ox - 0.16, oy1, oy1 + AM, X, w=1.8)
        self.w(r"«X|A»=6{,}50\,mm\ ;\ «L|\lambda»=28{,}0\,cm=0{,}280\,m\ ;\ «V|T»=0{,}0360\,s",
               extra=(Create(chl), Create(chT), Create(brA)))
        src = dados.ls[0]
        for lab in (lA, lL, lT):
            ja_escrita(lab)
        self.play(*[TransformFromCopy(src.copy().set_opacity(0.0).scale(0.4).move_to(src.get_center()), l_, path_arc=-0.5)
                    for l_ in (lA, lL, lT)], run_time=0.5)      # 0,5 s: com a voz real o g3 chegava +0,27 s atrasado
        # g3 · f
        self.b()
        self.w(r"«V|f»=1/«V|T»=1/0{,}0360=27{,}8\,Hz")
        # g4 · k e ω  (desloc: .4 do g3 para o g4)
        self.b()
        self.w(r"«L|k»=2\pi/«L|\lambda»=2\pi/0{,}280=22{,}4\,rad/m",
               r"~«V|\omega»=2\pi/«V|T»=2\pi/0{,}0360=174{,}5\,rad/s")
        self.b()
        # g5 · v e o sentido (desloc: .5 e .6 juntos no último gatilho, .5 do g3)
        self.w(r"#«V|v»=«L|\lambda»«V|f»=0{,}280\cdot27{,}8=7{,}78\,m/s\ \ (=«V|\omega»/«L|k»)")
        # E1-1.p2: a crista anda para +x (a mesma câmera lenta)
        self.w(r"✓ x\ ‹E› t\ ‹COM SINAIS OPOSTOS› \Rightarrow ‹A ONDA ANDA PARA› +x")
        crista = Dot(radius=0.075, color=LIMA).set_z_index(7)
        crista.add_updater(lambda m: m.move_to(P3(ox + sxx * ((rel() / E1_T * E1_LAM) % E1_LAM) + 0.0, oy1 + AM)))
        sv = SetaViva(lambda: ((crista.get_center()[0] + 0.15, oy1 + AM + 0.3), (crista.get_center()[0] + 0.75, oy1 + AM + 0.3)), VEL, w=2.6, ponta=0.15, larg=0.12)
        self.play(GrowFromCenter(crista), run_time=0.4)
        self.add(sv)
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("04_E1-1")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E1-2 · A FUNÇÃO OBEDECE À EQUAÇÃO DE ONDA? (alvo 05)
    # ═══════════════════════════════════════════════════════════════════════
    def e12(self):
        self.an("E1-2")
        self.col_zera()
        rel = Rel(self).liga(taxa=0.18)
        ox, oy = -7.0, 0.0                                 # v2: origem em cruzamento inteiro; palco de y = 2,5 a −1,9
        self.grade("E1-2 painel y(x)", ox, oy)
        kx, Ay = 2 * np.pi / 3.0, 1.1
        ax = eixos81(ox, oy, 5.5, 2.1, hneg=1.9, rx="x", ry="«X|y»")
        cv = CurvaViva(lambda xs, t: Ay * np.cos(kx * (xs - t)), np.linspace(0, 5.5, 300), lambda xs, ys: (ox + xs, oy + ys), rel, X, w=3.4)
        x_t = 1.6                                         # ponto da tangente (posição fixa no painel; a curva anda por baixo)

        def yv():
            return Ay * np.cos(kx * (x_t - rel()))

        def sl():
            return -Ay * kx * np.sin(kx * (x_t - rel()))

        def tang():
            d = 0.75 / math.sqrt(1 + sl() ** 2)
            return VMobject().set_points_as_corners([P3(ox + x_t - d, oy + yv() - sl() * d), P3(ox + x_t + d, oy + yv() + sl() * d)])
        tg = Viva(lambda: tang().set_stroke(WH, 2.4))
        ptg = Viva(lambda: Dot(P3(ox + x_t, oy + yv()), radius=0.07, color=WH))
        # arco de curvatura na crista que passa (círculo osculador, raio 1/|y''| no topo)
        r_osc = 1 / (Ay * kx * kx)

        def arco():
            xc = (rel() % 3.0)
            xc = xc if xc > 0.1 else xc + 3.0
            if xc > 5.2:
                xc -= 3.0
            return Arc(radius=r_osc, start_angle=PI / 2 - 0.55, angle=1.1).move_arc_center_to(P3(ox + xc, oy + Ay - r_osc)).set_stroke(X1, 2.0, 0.9)
        arc = Viva(arco)
        ltg = rotm(r"\partial «X|y»/\partial x", ox + x_t, -1.7, size=21, ha="center")      # na ponta da tangente (chamada de 0,4 u)
        lcv = rotm(r"‹X|CURVATURA› \ \partial^2«X|y»/\partial x^2", -2.8, 2.0, size=21, ha="center")   # sobre o arco de curvatura

        def _ap():
            xc = rel() % 3.0
            xc = xc if xc > 0.1 else xc + 3.0
            if xc > 5.2:
                xc -= 3.0
            return xc

        def ponta_tg():
            d = 0.75 / math.sqrt(1 + sl() ** 2)
            return ox + x_t + d, oy + yv() + sl() * d, 1 / math.sqrt(1 + sl() ** 2), sl() / math.sqrt(1 + sl() ** 2)

        def pos_ltg():                                  # chamada horizontal de 0,4 u; do lado oposto ao da curva que sobe/desce
            tx, ty, _, _ = ponta_tg()
            sd = -1.0 if sl() > 0 else 1.0
            return tx + sd * (0.4 + 0.06 + ltg.width / 2), ty

        def pos_lcv():
            return min(ox + 4.2, max(ox + 1.3, ox + _ap())), oy + Ay + 0.5

        def lg1_():
            tx, ty, _, _ = ponta_tg()
            sd = -1.0 if sl() > 0 else 1.0
            return Line(P3(tx + sd * 0.06, ty), P3(tx + sd * 0.4, ty), stroke_width=1.2, color=DIM)
        lg1 = Viva(lg1_)
        ltg.move_to(P3(*pos_ltg(), 0))
        lcv.move_to(P3(*pos_lcv(), 0))

        lg2 = Viva(lambda: Line(P3(pos_lcv()[0], pos_lcv()[1] - lcv.height / 2 - 0.04), P3(ox + _ap(), oy + Ay + 0.05), stroke_width=1.2, color=DIM))
        dados = cartao([r"‹QUAIS DESTAS SÃO ONDAS?›\ \ (a)\ \cos(«L|k»x+«V|\omega»t)\ \ (b)\ \mathrm{sen}(«L|k»x+«V|\omega»t)",
                        r"(c)\ \cos«L|k»x+\cos«V|\omega»t"])
        self.titulo("A FUNÇÃO OBEDECE À EQUAÇÃO DE ONDA?", rt=0.7, extra=(*E(ax, ritmo=0.35), *entra_dados(dados)))
        self.play(Create(cv), run_time=1.2)
        # g1 · E1-2.1 + E1-2.p1 (desloc: p1 do g6 para o g1, onde a fala diz "curvatura")
        self.b()
        self.add(tg, ptg, lg1)
        self.w(r"‹EQUAÇÃO DE ONDA:› \partial^2«X|y»/\partial t^2=«V|v»^2\,\partial^2«X|y»/\partial x^2",
               extra=(tg.entra(), ptg.entra(), lg1.entra(), *E(ltg, lcv, ritmo=0.5)))
        ltg.add_updater(lambda m: m.move_to(P3(*pos_ltg(), 0)))
        lcv.add_updater(lambda m: m.move_to(P3(*pos_lcv(), 0)))
        self.add(arc, lg2)
        self.play(arc.entra(), lg2.entra(), run_time=0.4)
        self.b()
        self.w(r"(a)\ \ \partial^2«X|y»/\partial t^2=-«V|\omega»^2«X|y»\ ;\ \partial^2«X|y»/\partial x^2=-«L|k»^2«X|y»",
               r"~\Rightarrow\ -«V|\omega»^2«X|y»=«V|v»^2(-«L|k»^2)«X|y»\ \Rightarrow\ «V|v»=«V|\omega»/«L|k»\ «T|\checkmark»")
        self.b()
        self.w(r"(b)\ \ ‹MESMAS CONTAS COM SENO:› «V|v»=«V|\omega»/«L|k»\ «T|\checkmark»")
        self.b()
        self.w(r"(c)\ \ \partial^2«X|y»/\partial t^2=-«V|\omega»^2\cos«V|\omega»t",
               r"~«V|v»^2\,\partial^2«X|y»/\partial x^2=-«V|\omega»^2\cos«L|k»x")
        self.b()
        l5 = self.w(r"\cos«V|\omega»t\neq\cos«L|k»x\ \Rightarrow\ ‹NÃO É ONDA› «B|\times»")
        mo = mold_de(l5, cor=AMB)
        self.play(Create(mo), run_time=0.4)
        self.col.itens[-1][0].add(mo)
        self.b()
        self.w(r"✓ ‹NÚMEROS:› («V|\omega»/«L|k»)^2=(174{,}5/22{,}4)^2", r"~=60{,}5\,\mathrm{m^2/s^2}=(7{,}78)^2")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("05_E1-2")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E2-1 · O TSUNAMI (alvo 06)  — tempo acelerado: 1 período (1 h) em 6 s
    # ═══════════════════════════════════════════════════════════════════════
    def _mar(self):
        rel = Rel(self).liga(taxa=1.0)
        ox, x1, yc, A_u, L_u, Ttela = -7.0, -0.8, 1.8, 0.55, 6.2, 6.0
        self.rel_mar = rel

        def sup(xs, t):
            return A_u * np.cos(2 * np.pi * ((xs - ox) / L_u - t / Ttela))
        xs = np.linspace(ox, x1, 300)

        def agua():
            ys = yc + sup(xs, rel())
            pts = [P3(a, b) for a, b in zip(xs, ys)] + [P3(x1, yc - 1.15), P3(ox, yc - 1.15)]
            p = Polygon(*pts).set_stroke(width=0).set_fill(AGUA1, 0.85)
            return p
        corpo = Viva(agua)
        fundo = Rectangle(width=x1 - ox, height=0.04).set_stroke(width=0).set_fill(AGUA2, 0.0)
        linha = CurvaViva(sup, xs, lambda a, b: (a, yc + b), rel, AGUA_C, w=3.4)
        rep = tracejado((ox, yc), (x1, yc), WH, 1.0, 0.25, dash=0.12)
        chl = chave_h(ox + 0.0, ox + L_u, 2.95, LIMA, rot_=None)
        lch = rotm(r"«L|\lambda»=800\,km", ox + L_u / 2, 3.22, size=22, ha="center")
        xb = -4.0
        yb = -0.2

        def yboia():
            return yb + 0.32 * math.cos(2 * np.pi * ((xb - ox) / L_u - rel() / Ttela))
        bo = boia(xb, yb, s=1.0)
        bo.add_updater(lambda m: m.move_to(P3(xb, yboia() + 0.09)))
        guia = Viva(lambda: DashedLine(P3(xb, yboia() + 0.62), P3(xb, yc + sup(np.array([xb]), rel())[0] - 0.05),
                                                dash_length=0.07).set_stroke(DIM, 1.2, 0.7))
        lb = rot_txt("BOIA (ESCALA EXAGERADA)", xb - 0.35, -1.42, size=12.5)
        sel = selo_esc91("TEMPO ACELERADO · ESQUEMA SEM ESCALA", -7.2, -1.95)
        mar = VGroup(corpo, linha, rep, chl, lch, guia, bo, lb, sel)
        self._ymar = (sup, yc, ox, L_u, Ttela, xb, yboia)
        return mar, (corpo, linha, rep), (chl, lch), (bo, guia, lb, sel)

    def e21(self):
        self.an("E2-1")
        self.col_zera()
        mar, agua, chave, bo = self._mar()
        self.mar = mar
        self.grade("E2-1 mar (x0, nível) / boia", -7.0, 1.8, -4.0, -0.2)
        dados = cartao([r"«L|\lambda»=800\,km\ \cdot\ «V|T»=1{,}00\,\mathrm{h}"])
        self.titulo("O TSUNAMI", rt=0.7, extra=(agua[0].entra(), Create(agua[1]), Create(agua[2]), *E(*chave, ritmo=0.4), *entra_dados(dados)))
        self.add(*bo)
        self.play(*E(bo[0], bo[2], bo[3], ritmo=0.4), bo[1].entra(), run_time=0.8)
        self.b()
        self.w(r"«V|f»=1/«V|T»=1/(3\,600\,s)",
               r"«V|v»=«L|\lambda»/«V|T»=800\,km/1{,}00\,\mathrm{h}=800\,\mathrm{km/h}")
        self.b()
        self.w(r"#«V|v»=800\,000\,m/3\,600\,s=222\,m/s")
        self.b()
        # E2-1.p1 · uma crista é seguida (marca lima) enquanto a boia só sobe e desce
        sup, yc, ox, L_u, Ttela, xb, yboia = self._ymar
        rel = self.rel_mar

        def xcr():
            return ox + (rel() / Ttela * L_u) % L_u
        mk = Viva(lambda: Dot(P3(xcr(), yc + sup(np.array([xcr()]), rel())[0]), radius=0.08, color=LIMA))
        self.add(mk)
        self.w(r"✓ (‹DADO EXTERNO›)\ «V|v»=\sqrt{«G|g»«G|D»}",
               r"~\Rightarrow\ «G|D»=«V|v»^2/«G|g»=222^2/9{,}8\approx5{,}0\,km\approx‹OCEANO›", extra=(mk.entra(),))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("06_E2-1")
        self.remove(mk)
        self.fecha_ancora(keep=(mar,), antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E2-2 · A ONDA ANDA, A ÁGUA SÓ SOBE E DESCE (alvo 07)
    # ═══════════════════════════════════════════════════════════════════════
    def e22(self):
        self.an("E2-2")
        self.col_zera()
        sup, yc, ox, L_u, Ttela, xb, yboia = self._ymar
        rel = self.rel_mar
        dados = cartao([r"«X|A»=1{,}0\,m\ (‹MAR ABERTO›)\ \cdot\ ‹MESMA ONDA›"])
        # painel ∂y/∂x × x em (−3; −1)  (v2: origem em cruzamento inteiro, largura 2 u)
        px_, py_ = -3.0, -1.0
        self.grade("E2-2 painel inclinação", px_, py_)
        axd = eixos81(px_, py_, 2.0, 0.9, hneg=0.9, rx="x", ry=r"\partial «X|y»/\partial x")
        cd = CurvaViva(lambda xs, t: -0.7 * np.sin(2 * np.pi * (xs / 2.0 - t / Ttela)), np.linspace(0, 2.0, 160),
                       lambda a, b: (px_ + a, py_ + b), rel, X, w=2.8)
        self.titulo("A ONDA ANDA, A ÁGUA SÓ SOBE E DESCE", rt=0.7, extra=(*entra_dados(dados), *E(axd, ritmo=0.35)))
        self.play(Create(cd), run_time=1.0)
        # g1 · E2-2.1 + E2-2.p1 (desloc: p1 do g4 para o g1): a seta violeta da velocidade da boia
        self.b()

        def vb():
            return -0.32 * 2 * np.pi / Ttela * math.sin(2 * np.pi * ((xb - ox) / L_u - rel() / Ttela))
        sv = SetaViva(lambda: ((xb + 0.55, yboia() + 0.09), (xb + 0.55, yboia() + 0.09 + 2.2 * vb())), VEL, w=3.0, ponta=0.16, larg=0.13)
        lv = rotm(r"«V|\dot{y}»", xb + 0.78, -0.2, size=22)
        self.add(sv)
        self.w(r"«X|y»=«X|A»\cos(«L|k»x-«V|\omega»t)",
               r"~\Rightarrow\ «V|\dot{y}»=\partial«X|y»/\partial t=«V|\omega»«X|A»\,\mathrm{sen}(«L|k»x-«V|\omega»t)", extra=(*E(lv, ritmo=0.5),))
        self.b()
        self.w(r"#«V|\dot{y}_{máx}»=«V|\omega»«X|A»=(2\pi/3\,600)\cdot1{,}0=1{,}75\,mm/s")
        # g3 · .3 (desloc do g2)
        self.b()
        self.w(r"«V|\dot{y}_{máx}»/«V|v»=«V|\omega»«X|A»/(«V|\omega»/«L|k»)=«L|k»«X|A»",
               r"~=2\pi(1{,}0)/800\,000=7{,}85\cdot10^{-6}")
        # g4 · .4 + p2 (a tangente de maior inclinação, no zero que desce)
        self.b()

        def xz():
            return ox + ((rel() / Ttela + 0.25) * L_u) % L_u
        kk = 2 * np.pi / L_u * 0.55

        def tg_():
            x0_ = xz()
            if x0_ < ox + 0.5 or x0_ > -1.3:
                return VMobject().set_points_as_corners([P3(x0_, yc), P3(x0_ + 1e-3, yc)]).set_stroke(opacity=0)
            d = 0.55 / math.sqrt(1 + kk * kk)
            return VMobject().set_points_as_corners([P3(x0_ - d, yc + kk * d), P3(x0_ + d, yc - kk * d)]).set_stroke(ANG, 3.0)
        tg = Viva(tg_)
        self.add(tg)
        self.w(r"«L|k»«X|A»=‹INCLINAÇÃO MÁXIMA DA ONDA›", extra=(tg.entra(),))
        self.b()
        self.w(r"✓ «V|\dot{y}_{máx}»=«V|v»\ \Leftrightarrow\ «X|A»=«L|\lambda»/2\pi\ \ («P|45^\circ»)")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("07_E2-2")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E3-1 · A CORDA DE VINTE METROS (alvo 08) — 1 u = 3 m, amplitude ×35, câmera lenta 0,2×
    # ═══════════════════════════════════════════════════════════════════════
    def e31(self):
        self.an("E3-1")
        self.col_zera()
        rel = Rel(self).liga(taxa=0.2)                       # v2: a mão já oscila e a onda já sai na entrada (câmera lenta 0,2×)
        self.rel3 = rel
        xa, yc = -7.0, 1.4
        L_vis = 6.4 * 3.0                                   # até o poste em x = −0,6
        cd = Corda(lambda x, t: y_e3(x, t), rel, mapa_h(xa, 1 / 3, yc, 35 / 3), 0.0, L_vis, 1 / 3, r=0.05, wfio=2.0)
        mao = Mao(cd, 0.0)
        pst = suporte(-0.6, yc, h=1.5, lado=1)
        self.grade("E3-1 corda (mão, nível, poste)", xa, yc, -0.6)
        s1 = selo_esc91("1 u = 3 m · AMPLITUDE AMPLIADA ×35 · CÂMERA LENTA 0,2×", -7.2, 3.18)
        dados = cartao([r"«G|L»=20\,m\cdot«M|m»=2{,}0\,kg\cdot«F|F_T»=10\,N\cdot«X|A»=3{,}0\,cm",
                        r"«V|f»=5{,}0\,Hz\cdot«X|y»(0,0)=+1{,}5\,cm"])
        self.add(cd)
        self.titulo("A CORDA DE VINTE METROS: VELOCIDADE, COMPRIMENTO DE ONDA E FREQUÊNCIA", rt=0.7,
                    extra=(nasce(cd, 1.4), FadeIn(mao), *E(pst, s1, ritmo=0.35), *entra_dados(dados)))
        self.palco3 = (cd, mao, pst, s1)
        self.b()
        self.w(r"«M|\mu»=«M|m»/«G|L»=2{,}0/20=0{,}10\,kg/m")
        self.b()
        self.w(r"«V|v»=\sqrt{«F|F_T»/«M|\mu»}=\sqrt{10/0{,}10}=\sqrt{100}=10\,m/s")
        # g3 · .3 (desloc do g2)
        self.b()
        self.w(r"«L|\lambda»=«V|v»/«V|f»=10/5{,}0=2{,}0\,m")
        # g4 · .4 (desloc do g3); a mão balança e a onda sai desde a entrada (rel ligado no início)
        self.b()
        self.w(r"«V|\omega»=2\pi«V|f»=10\pi\,rad/s\ ;\ «L|k»=2\pi/«L|\lambda»=\pi\,rad/m")
        # g5 · .5 (desloc do g4) + p2: rótulos sobre a corda e a chave de λ
        self.b()
        x_l = xa + 1.5 / 3                                   # 1 λ entre 1,5 m e 3,5 m (onde a onda já chegou)
        chl = chave_h(x_l, x_l + 2.0 / 3, 2.15, LIMA, rot_=None)
        rl = rotm(r"«L|\lambda»=2{,}0\,m", x_l + 1.0 / 3, 2.42, size=20, ha="center")
        rv = rotm(r"«V|v»=10\,m/s", -3.6, 2.15, size=20)
        sv = SetaF((-2.4, 2.25), (-1.8, 2.25), VEL, w=2.6, ponta=0.15, larg=0.12)
        rm = rotm(r"«M|\mu»=0{,}10\,kg/m", -4.6, 0.6, size=20)
        self.p3_rot = VGroup(chl, rl, rv, sv, rm)
        self.w(r"«X|y»=«X|A»\cos(«V|\omega»t-«L|k»x+«P|\phi»)", extra=(Create(chl), GrowArrow_(sv), *E(rl, rv, rm, ritmo=0.5)))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("08_E3-1")
        self.fecha_ancora(keep=(cd, mao, pst, s1, self.p3_rot), antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E3-2 · A FASE E A POTÊNCIA (alvo 09)
    # ═══════════════════════════════════════════════════════════════════════
    def e32(self):
        self.an("E3-2")
        self.col_zera()
        rel = self.rel3
        ox, oy = -6.0, -1.0                                  # v2: origem em cruzamento inteiro
        self.grade("E3-2 painel y(t)", ox, oy)
        sx = 3.6 / 0.4                                       # 0,4 s em 3,6 u (dois períodos)
        sy = 0.8 / E3_A
        ax = eixos81(ox, oy, 3.6, 1.0, hneg=1.0, rx="t", ry="«X|y»")
        rc = Rel(self)
        cur = curva_cursor(lambda t: E3_A * math.cos(E3_W * t + E3_PHI), rc, ox, oy, sx, sy, X, 0.4, w=3.2)
        self.cur("y(t) em x = 0", cur, 1)
        p0 = Dot(P3(ox, oy + sy * 0.015), radius=0.075, color=WH)
        l0 = rotm(r"(0\ ;\ 1{,}5\,cm)", ox - 0.14, oy + sy * 0.015, size=19, ha="right")
        dados = cartao([r"(‹MESMOS DADOS›)"])
        self.titulo("A FASE E A POTÊNCIA", rt=0.7, extra=(*E(ax, ritmo=0.35), *entra_dados(dados)))
        self.add(cur)
        # g1 · .1 + p2 (desloc: p2 do g6 para o g1): a outra possibilidade φ = +π/3, tracejada, aparece e some
        self.b()                                              # v2: o ponto (0; 1,5 cm) entra junto com a linha (gatilho #36 sem atraso)
        tr = tracej_curva(lambda t: E3_A * math.cos(E3_W * t - E3_PHI), 0, 0.4, ox, oy, sx, sy, X1, w=2.2, op=0.8)
        ltr = rotm(r"«P|\phi»=+\pi/3", ox + 2.55, oy - 1.0, size=19)
        self.w(r"«X|y»(0,0)=«X|A»\cos«P|\phi»=1{,}5\,cm\ \Rightarrow\ \cos«P|\phi»=1/2\ \Rightarrow\ «P|\phi»=\pm\pi/3",
               extra=(GrowFromCenter(p0), *E(l0, tr, ltr, ritmo=0.5)))
        # g2 · .2 + .3 → .2 + p1 (desloc: p1 do g5 para o g2): a ponta subindo; o cursor desenha a curva certa
        self.b()
        tg = Line(P3(ox - 0.35, oy + sy * 0.015 - 0.35 * 1.6), P3(ox + 0.45, oy + sy * 0.015 + 0.45 * 1.6), stroke_width=2.4, color=WH)
        rc.liga(taxa=0.2)
        self.w(r"«V|\dot{y}»(0,0)=-«X|A»«V|\omega»\,\mathrm{sen}\,«P|\phi»>0\ (‹SUBINDO›)",
               r"~\Rightarrow\ \mathrm{sen}\,«P|\phi»<0\ \Rightarrow\ «P|\phi»=-\pi/3", extra=(Create(tg), FadeOut(tr), FadeOut(ltr)))
        self.remove(tr, ltr)
        # g3 · .3 (desloc do g2)
        self.b()
        self.w(r"#«X|y»=0{,}030\cos(10\pi t-\pi x-\pi/3)\ \ (\mathrm{m})",
               r"~‹VÁLIDA PARA› x/«V|v»\le t\le2{,}0\,s")
        # g4 · .4 (desloc do g3)
        self.b()
        self.w(r"«C|\bar{P}»=\tfrac{1}{2}«M|\mu»«V|v»«V|\omega»^2«X|A»^2=\tfrac{1}{2}(0{,}10)(10)(10\pi)^2(0{,}030)^2")
        self.b()
        self.w(r"#«C|\bar{P}»=0{,}444\,W")
        self.b()
        self.w(r"✓ \mathrm{kg/m\cdot m/s\cdot s^{-2}\cdot m^2=kg\cdot m^2/s^3=W}")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("09_E3-2")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E4-1 · O FIO DE AÇO (alvo 10) — pulso em câmera lenta (0,0492 s em ≈ 4 s)
    # ═══════════════════════════════════════════════════════════════════════
    def _pulso_fio(self, rel, xc, ytop, ybot, TP):
        """fio vertical; o pulso sobe da ponta de baixo com v = 77,24 m/s (s em m, de baixo para cima)."""
        Lm_ = E4_L
        ss = (ytop - ybot) / Lm_

        def yf(s, t):
            u = (t % TP) * E4_V                               # frente em s = v t (laço)
            return 0.5 * np.exp(-((np.asarray(s, float) - u + 0.25) / 0.2) ** 2) * (u > 0)   # amplitude ilustrativa 0,5 u (selo AMPLITUDE AMPLIADA)
        cd = Corda(yf, rel, mapa_v(xc, ybot, ss, 1.0), 0.0, Lm_, 1.0, r=0.0, wfio=2.6, contas=False, rep=False)
        return cd

    def e41(self):
        self.an("E4-1")
        self.col_zera()
        xc, ytop, ybot = -5.0, 3.2, -1.0
        self.grade("E4-1 fio (x, teto, bloco)", xc, ytop, ybot)
        rel = Rel(self).liga(taxa=1 / 80)                     # v2: o pulso sobe desde a entrada e repete em laço
        TP = 69 / 15 / 80                                     # período do laço: 69 quadros (≥ (L+0,6)/v); fase repetida → Crono reaproveita os mesmos números
        self.rel4 = rel
        th = teto(xc - 0.9, xc + 0.9, ytop)
        cd = self._pulso_fio(rel, xc, ytop, ybot, TP)
        bl = bloco(xc, ybot, w=0.78, h=0.62, rot=r"54{,}0\,kg")
        chL = VGroup(seta_dupla_v(xc + 0.85, ybot, ytop, GEO, w=1.6), rotm(r"«G|L»=3{,}80\,m", xc + 1.02, 1.0, size=20))
        cr = Crono(-2.3, 2.3, lambda: min(rel() % TP, E4_T), casas=4, unid="s")
        sel = VGroup(selo_esc91("CÂMERA LENTA (≈ 1/80)", -2.3, 1.72, ha="center"),
                     selo_esc91("AMPLITUDE AMPLIADA", -2.3, 1.38, ha="center"))
        dados = cartao([r"«G|L»=3{,}80\,m\cdot«M|M»=54{,}0\,kg\ (‹BLOCO›)\cdot t=0{,}0492\,s",
                        r"(‹PULSO, DE BAIXO PARA CIMA›)\cdot‹ACHE: A MASSA DO FIO›"])
        self.add(cd)
        self.titulo("O FIO DE AÇO: A MASSA PELO TEMPO DO PULSO", rt=0.7,
                    extra=(*E(th, ritmo=0.3), nasce(cd, 1.0), DrawBorderThenFill(bl[0]), *E(chL, ritmo=0.4), *entra_dados(dados)))
        self.add(bl, cr)
        self.play(UpdateFromAlphaFunc(cr, lambda m, a: m.set_opacity(a)), *E(sel, ritmo=0.4), run_time=0.5)   # sem FadeIn (o número é MathTex)
        self.palco4 = (th, cd, bl, chL, cr, sel)
        self.b()
        self.w(r"«F|F_T»=«M|M»«G|g»=54{,}0\cdot9{,}8=529\,N")
        # g2 · .2 + p1 (desloc: p1 do g5 para o g2): o pulso sobe, o cronômetro marca 0,0492 s; repete a cada ~7 s
        self.b()
        self.w(r"«V|v»=«G|L»/t=3{,}80/0{,}0492=77{,}2\,m/s")
        self.log_din.append(("E4", "v", E4_V, "t", E4_L / E4_V))
        self.b()
        self.w(r"«V|v»=\sqrt{«F|F_T»/«M|\mu»}\ \Rightarrow\ «M|\mu»=«F|F_T»/«V|v»^2",
               r"~=529/(77{,}2)^2=0{,}0887\,kg/m")
        self.b()
        self.w(r"#«M|m_{fio}»=«M|\mu»«G|L»=0{,}0887\cdot3{,}80=0{,}337\,kg")
        self.b()
        self.w(r"✓ ‹MESMA CONTA DIRETA:› «M|m»=«F|F_T»t^2/«G|L»^2\cdot«G|L»",
               r"~=«F|F_T»t^2/«G|L»=0{,}337\,kg")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("10_E4-1")
        self.fecha_ancora(keep=(th, cd, bl, chL, cr, sel), antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E4-2 · QUANTO CONFIAR? A SENSIBILIDADE (alvo 11)
    # ═══════════════════════════════════════════════════════════════════════
    def e42(self):
        self.an("E4-2")
        self.col_zera()
        th, cd, bl, chL, cr, sel = self.palco4
        rel = self.rel4
        d0 = cartao([r"«G|L»=3{,}80\,m\cdot«M|M»=54{,}0\,kg\ (‹BLOCO›)\cdot t=0{,}0492\,s",
                     r"(‹PULSO, DE BAIXO PARA CIMA›)\cdot‹ACHE: A MASSA DO FIO›",
                     r"\Delta«M|M»=\pm0{,}3\,kg\ (0{,}5\,\%)\ \cdot\ \Delta t=\pm0{,}0005\,s\ (1{,}0\,\%)"])
        # régua de incerteza (−3,2…−0,6; −0,4)
        x0r, x1r, yr = -3.2, -0.6, -0.4
        self.grade("E4-2 régua", x0r, x1r, yr)
        regua = VGroup(seg((x0r, yr), (x1r, yr), GEO, 2.0), seg((x0r, yr - 0.12), (x0r, yr + 0.12), GEO, 2.0),
                       seg((x1r, yr - 0.12), (x1r, yr + 0.12), GEO, 2.0))
        xm = (x0r + x1r) / 2
        ticks = VGroup(*[seg((xm + k * 0.4, yr - 0.07), (xm + k * 0.4, yr + 0.07), GEO, 1.3) for k in (-3, -2, -1, 1, 2, 3)])
        lr = rot_txt("RÉGUA DE INCERTEZA (%)", xm, yr - 0.38, size=12.5)
        self.titulo("QUANTO CONFIAR? A SENSIBILIDADE", rt=0.7,
                    extra=(*entra_dados(d0), Create(regua), Create(ticks), *E(lr, ritmo=0.4)))
        self.b()
        self.w(r"«V|v»=(«F|F_T»/«M|\mu»)^{1/2}\ \Rightarrow\ d«V|v»=\tfrac{1}{2}(«F|F_T»/«M|\mu»)^{-1/2}\cdot d«F|F_T»/«M|\mu»",
               r"#d«V|v»/«V|v»=\tfrac{1}{2}\,d«F|F_T»/«F|F_T»")
        # g2 · .3 (o .4 vai para o g3)
        self.b()
        self.w(r"«M|m»=«F|F_T»t^2/«G|L»\ \Rightarrow\ \Delta«M|m»/«M|m»=\Delta«F|F_T»/«F|F_T»+2\,\Delta t/t")
        # g3 · .4 + p1: a barra de ±2,5 % em torno de 0,337 kg (0,4 u por %)
        self.b()
        bar = Rectangle(width=2 * 2.5 * 0.4, height=0.16).set_stroke(X, 1.6).set_fill(X, 0.45).move_to(P3(xm, yr))
        cen = Dot(P3(xm, yr), radius=0.07, color=WH)
        lb = rotm(r"0{,}337\pm0{,}009\,kg", xm, yr + 0.36, size=19, ha="center")
        self.w(r"\Delta«M|m»/«M|m»=0{,}5\,\%+2\cdot1{,}0\,\%=2{,}5\,\%",
               r"~\Rightarrow\ «M|m»=0{,}337\pm0{,}009\,kg", extra=(GrowFromCenter(bar), GrowFromCenter(cen), *E(lb, ritmo=0.5)))
        # g4 · .5 + p2: o peso do fio (seta azul pequena) contra o peso do bloco (seta grande), 0,05 u/N... ilustrativo
        self.b()
        xc = -5.0
        sB = SetaF((xc, -1.63), (xc, -2.13), FC, w=3.6, ponta=0.2, larg=0.17)       # 0,50 u
        sF = SetaF((xc - 0.3, 1.3), (xc - 0.3, 0.8), FC, w=2.6, ponta=0.16, larg=0.13)       # 0,50 u (ilustrativa; 3,3 N contra 529 N: 0,6 %)
        lB = rotm(r"529\,N", xc + 0.26, -1.88, size=25)
        lF = rotm(r"3{,}3\,N", xc - 0.52, 1.05, size=25, ha="right")
        self.w(r"✓ ‹PESO DO FIO:› 0{,}337\cdot9{,}8=3{,}3\,N\ (0{,}6\,\%\ ‹DE› «F|F_T»)<2{,}5\,\%",
               r"~\Rightarrow\ ‹PODE IGNORAR›", extra=(GrowArrow_(sB), GrowArrow_(sF), *E(lB, lF, ritmo=0.5)))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("11_E4-2")
