"""yt_0091 · PE2 = E5-1 a corda pesada · E5-2 o tempo do pulso · E6-1 três fios em série · E6-2 o que passa em cada emenda ·
E7-1 o pulso e o poste · E7-2 fixa de um lado, livre do outro (alvos 12–17).
Deslocamentos de item para outro gatilho (permitidos pelo handoff §0.1) marcados com '# desloc:'."""
from c91 import *  # noqa: F401,F403

# ── E5 · corda pendurada: s de baixo para cima, 0,8 u por metro (a mesma escala do painel s × t) ──────────
# desloc de leiaute (avaliação v2, item 1): origem do painel s × t em (−4; −1), cruzamento inteiro; a escala da corda
# cai de 0,8 para 0,7 u/m para o topo continuar em y = 3,2 com s = 0 em y = −1 (alinhado ao eixo t do painel)
E5_X, E5_YB, E5_SS = -5.2, -1.0, 0.7
E5_TAXA = 0.25                                     # câmera lenta 0,25×
PX5, PY5 = -4.0, -1.0                               # painel s × t (avaliação v2 item 1 substitui §4.1)
SX5 = 3.0 / 1.6                                     # 1,6 s em 3,0 u
LX, LTOP, LBOT = 0.0, 2.6, -0.6                     # corda sem massa (esquema menor, 6 m em 3,2 u)


def pulso_pend(s0, L=6.0, amp=None, per=None, A=0.16):
    """Deslocamento lateral (m de desenho) de um pulso curto que sobe pela corda pendurada com v = √(g(s + s₀)):
    posição s_pend(t, s₀) exata; largura ∝ velocidade local (pulso curto); some ao chegar ao teto. Repete a cada 'per' s."""
    def f(s, t):
        a = 1.0 if amp is None else amp.get_value()
        if a <= 0:
            return np.zeros_like(np.asarray(s, float))
        tt = t % per if per else t
        sp = s_pend(tt, s0)
        w = 0.10 + 0.13 * math.sqrt(sp + max(s0, 0.15))
        fade = float(np.clip((L + 0.15 - sp) / 0.35, 0, 1))
        return a * fade * A * np.exp(-((np.asarray(s, float) - sp) / w) ** 2)
    return f


def mao_circ(cd, xm=0.0, r=0.15):
    """Mão (handoff §3): círculo GEO preso à ponta da corda."""
    c = VGroup(Circle(radius=r).set_fill(PEG, 1).set_stroke(GEO, 2.0),
               Arc(radius=r * 0.62, start_angle=1.8, angle=1.2).set_stroke("#DCE5F2", 1.1, 0.6))
    c.add_updater(lambda m: m.move_to(cd.pt(xm)))
    c.move_to(cd.pt(xm))
    return c


def din(*a):
    print("[din] " + " ".join(str(x) for x in a))


class PE2(Base):
    ANTES = "QUANTO CONFIAR? A SENSIBILIDADE"          # emenda: o cabeçalho do último quadro do PE1

    def corpo(self):
        self.e51()
        self.e52()
        self.e61()
        self.e62()
        self.e71()
        self.e72()
        self.encerra(rt=0.4)

    # ═══════════════════════════════════════════════════════════════════════
    # E5-1 · A CORDA PESADA: A TENSÃO MUDA DE PONTO A PONTO (alvo 12)
    # ═══════════════════════════════════════════════════════════════════════
    def e51(self):
        self.an("E5-1")
        self.col_zera()
        rel = Rel(self)
        self.rel5 = rel
        amp = ValueTracker(1.0)                              # o pulso já sobe desde o 1º segundo (avaliação v2 item 3)
        self.amp5 = amp
        cd = Corda(pulso_pend(E5_S0, amp=amp, per=1.6), rel, mapa_v(E5_X, E5_YB, E5_SS, 1.0), 0.0, 6.0, 0.75,
                   r=0.075, wfio=2.2, rep=False)
        th = teto(-5.8, -4.95, 3.2)
        bl = bloco(E5_X, E5_YB - 0.15, w=0.86, h=0.6, rot=r"0{,}500\,kg")          # 0,15 u abaixo do eixo s = 0 (item 4)
        bl.add(seg((E5_X, E5_YB), (E5_X, E5_YB - 0.12), STEEL, 2.0))
        rel.liga(taxa=E5_TAXA)
        self.grade("E5-1 corda (x, teto, massa, régua)", E5_X, 3.2, E5_YB, -6.5)
        # régua s (GEO) à esquerda, de baixo para cima
        reg = VGroup(SetaF((-6.5, E5_YB), (-6.5, 3.32), GEO, w=1.6, ponta=0.14, larg=0.11))
        reg[0]._eixo = True
        for k in range(7):
            y = E5_YB + E5_SS * k
            reg.add(seg((-6.57, y), (-6.43, y), GEO, 1.4))
            reg.add(rot_txt(str(k), -6.72, y, size=12.5, ha="right"))
        reg.add(rotm(r"«G|s»\ (\mathrm{m})", -6.5, E5_YB - 0.42, size=19, ha="center"))
        sel = selo_esc91("CÂMERA LENTA 0,25×", -7.2, -2.3)
        dados = cartao([r"«G|L»=6{,}00\,m\ \cdot\ ‹PESO DA CORDA› 29{,}4\,N", r"‹MASSA NA PONTA› 0{,}500\,kg"])
        self.add(cd)
        self.titulo("A CORDA PESADA: A TENSÃO MUDA DE PONTO A PONTO", rt=0.7,
                    extra=(*E(th, ritmo=0.3), nasce(cd, 1.2), DrawBorderThenFill(bl[0]), *E(bl[3], ritmo=0.4), *entra_dados(dados)))
        self.add(bl)
        self.play(*E(reg, sel, ritmo=0.35), run_time=0.9)
        self.palco5 = (cd, th, bl, reg, sel, dados)
        # g1 · .1
        self.b()
        self.w(r"«M|\mu»=«M|m_{corda}»/«G|L»=(29{,}4/9{,}8)/6{,}00=0{,}500\,kg/m")
        # g2 · .2 + p1: as setas de tensão crescem (0,05 u/N), ponta da seta na altura medida
        # desloc: .2 do g1 para o g2; p1 do g5 para o g2 (a fala diz "a tensão cresce com a altura")
        self.b()
        setas = VGroup()
        rots = VGroup()
        for s_, F_ in ((0.0, 4.9), (3.0, 19.6), (6.0, 34.3)):
            y = E5_YB + E5_SS * s_
            sa = SetaF((-4.65, y - 0.05 * F_), (-4.65, y), FC, w=3.2, ponta=0.16, larg=0.13)
            setas.add(sa)
            rots.add(rotm(f"‹F|{str(F_).replace('.', ',')} N›", -5.4, y + (-0.25 if s_ > 5 else 0.1), size=18, ha="right"))
        self.setas5 = (setas, rots)
        self.w(r"«F|F_T»(«G|s»)=«M|m»«G|g»+«M|\mu»«G|g»«G|s»",
               extra=(LaggedStart(*[GrowArrow_(s_) for s_ in setas], lag_ratio=0.35), *E(rots, ritmo=0.5)))
        # g3 · .3   desloc: .3 do g2 para o g3
        self.b()
        self.w(r"«G|s»=0:\ \ «F|F_T»=0{,}500\cdot9{,}8=4{,}9\,N", r"~«V|v»=\sqrt{4{,}9/0{,}500}=3{,}13\,m/s")
        # g4 · .4 + .5   desloc: .4/.5 do g3 para o g4
        self.b()
        self.w(r"«G|s»=3{,}0:\ \ «F|F_T»=4{,}9+0{,}500\cdot9{,}8\cdot3{,}0=19{,}6\,N", r"~«V|v»=6{,}26\,m/s",
               r"«G|s»=6{,}0:\ \ «F|F_T»=4{,}9+0{,}500\cdot9{,}8\cdot6{,}0=34{,}3\,N", r"~«V|v»=8{,}28\,m/s")
        # g5 · .6 + p2: setas de v (0,15 u por m/s) e um pulso curto que sobe pela corda, repetido (desloc: .6 do g4)
        self.b()
        sv, rv = VGroup(), VGroup()
        for s_ in (0.0, 3.0, 6.0):
            y = E5_YB + E5_SS * s_
            v_ = v_e5(s_)
            sv.add(SetaF((-4.35, y - 0.15 * v_), (-4.35, y), VEL, w=2.6, ponta=0.14, larg=0.11))
            rv.add(rotm(f"‹V|{v_:.2f} m/s›".replace(".", ","), -4.15, y - 0.30, size=19))
        self.v5 = (sv, rv)
        self.w(r"⚠ «F|F_T»(3{,}0)=(4{,}9+34{,}3)/2=19{,}6\ «T|\checkmark»",
               r"~«V|v»(3{,}0)=6{,}26\neq(3{,}13+8{,}28)/2=5{,}71",
               extra=(LaggedStart(*[GrowArrow_(s_) for s_ in sv], lag_ratio=0.3), *E(rv, ritmo=0.5)))
        din("E5 v(0), v(3), v(6)", round(v_e5(0), 3), round(v_e5(3), 3), round(v_e5(6), 3))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("12_E5-1")
        # as setas de v saem inteiras; o resto do palco fica (E5-2 continua nele)
        self.sai(sv, rv, rt=0.4)
        self.fecha_ancora(keep=(cd, th, bl, reg, sel, dados, setas, rots), antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E5-2 · QUANTO TEMPO O PULSO LEVA? E QUEM ACELERA? (alvo 13)
    # ═══════════════════════════════════════════════════════════════════════
    def e52(self):
        self.an("E5-2")
        self.col_zera()
        cd = self.palco5[0]
        rel = self.rel5
        self.grade("E5-2 painel s × t / corda sem massa", PX5, PY5, LX, LTOP)
        ax = eixos81(PX5, PY5, 3.0, 4.0, hneg=0.0, rx=r"t\ (\mathrm{s})", ry=r"«G|s»\ (\mathrm{m})")
        self.titulo("QUANTO TEMPO O PULSO LEVA? E QUEM ACELERA?", rt=0.12, extra=(*E(ax, ritmo=0.25),))
        # g1 · .1 (o painel nasce junto)
        self.b()
        self.w(r"«V|v»=d«G|s»/dt=\sqrt{«G|g»(«G|s»+«G|s_0»)}",
               r"~«G|s_0»=«M|m»/«M|\mu»=0{,}500/0{,}500=1{,}00\,m")
        # g2 · .2 (integral inteira e a primitiva)   desloc: .2 do g1 para o g2
        self.b()
        self.w(r"dt=d«G|s»/\sqrt{«G|g»(«G|s»+«G|s_0»)}\ \Rightarrow\ t=\int_0^{«G|L»}d«G|s»/\sqrt{«G|g»(«G|s»+«G|s_0»)}",
               r"~t=\left[(2/\sqrt{«G|g»})\sqrt{«G|s»+«G|s_0»}\,\right]_0^{«G|L»}")
        # g3 · .3 + p1: o pulso sobe (s₀ = 1 m) e o ponto (t, s) traça a curva exata   desloc: p1 do g5 para o g3
        self.b()
        rc = Rel(self).liga(taxa=E5_TAXA)
        rel.liga(taxa=E5_TAXA)
        c1 = curva_cursor(lambda t: s_pend(t, E5_S0), rc, PX5, PY5, SX5, E5_SS, X, E5_T_MASSA, w=3.4)
        p1 = Dot(radius=0.07, color=WH).set_z_index(6)
        p1.add_updater(lambda m: m.move_to(c1.ponta()))
        self.cur("s(t) com a massa", c1, 2)
        self.add(c1, p1)
        self.w(r"t=(2/\sqrt{9{,}8})(\sqrt{6{,}00+1{,}00}-\sqrt{1{,}00})", r"#~=0{,}639\cdot(2{,}646-1)=1{,}05\,s")
        x1 = PX5 + SX5 * E5_T_MASSA
        mk1 = VGroup(tracejado((x1, PY5), (x1, 3.2), DIM, 1.2, 0.6, dash=0.07),
                     rotm(r"1{,}05\,\mathrm{s}", x1, PY5 - 0.36, size=18, ha="center"))
        self.play(Create(mk1[0]), *E(mk1[1], ritmo=0.5), run_time=0.6)
        din("E5 t com massa", round(E5_T_MASSA, 4), "fim da curva", round(s_pend(E5_T_MASSA, E5_S0), 4))
        # g4 · .4 + p2: a corda sem massa aparece ao lado e a parábola s = g t²/4 se traça com o pulso dela
        # desloc: .4 do g3 para o g4; p2 do g5 para o g4
        self.b()
        ss2 = (LTOP - LBOT) / 6.0
        rl = Rel(self)
        cl = Corda(pulso_pend(0.0, per=2.2, A=0.13), rl, mapa_v(LX, LBOT, ss2, 1.0), 0.0, 6.0, 0.75, r=0.05, wfio=1.4, rep=False)
        thl = teto(-0.3, 0.3, LTOP)
        ls0 = rotm(r"«G|s_0»=0", LX, LTOP + 0.38, size=18, ha="center")
        self.add(cl)
        self.play(*E(thl, ls0, ritmo=0.35), nasce(cl, 0.8), run_time=0.9)
        rc2 = Rel(self).liga(taxa=E5_TAXA)
        rl.liga(taxa=E5_TAXA)
        c2 = curva_cursor(lambda t: s_pend(t, 0.0), rc2, PX5, PY5, SX5, E5_SS, X1, E5_T_LIVRE, w=3.0)
        p2 = Dot(radius=0.065, color=X1).set_z_index(6)
        p2.add_updater(lambda m: m.move_to(c2.ponta()))
        self.cur("s(t) sem a massa", c2, 3)
        self.add(c2, p2)
        self.w(r"‹SEM A MASSA› («G|s_0»=0):\ «V|v»=\sqrt{«G|g»«G|s»}\ \Rightarrow\ «G|s»(t)=«G|g»t^2/4")
        x2 = PX5 + SX5 * E5_T_LIVRE
        mk2 = VGroup(tracejado((x2, PY5), (x2, 3.2), DIM, 1.2, 0.6, dash=0.07),
                     rotm(r"1{,}56\,\mathrm{s}", x2, PY5 - 0.36, size=18, ha="center"))
        self.ate_t(max(self.t, rc2.t0 + E5_T_LIVRE / E5_TAXA + 0.1))
        self.play(Create(mk2[0]), *E(mk2[1], ritmo=0.5), run_time=0.6)
        din("E5 t sem massa", round(E5_T_LIVRE, 4))
        # g5 · .5 + p3: seta verde de a = g/2 (constante) acompanhando o pulso da corda sem massa
        # desloc: .5 do g4 para o g5
        self.b()

        def f_a():
            tt = rl() % 2.2
            sp = s_pend(tt, 0.0)
            if sp > 5.6:
                return None
            y = LBOT + ss2 * sp
            return (LX - 0.26, y - 0.05), (LX - 0.26, y + 0.55)
        sa = SetaViva(f_a, ACC, w=2.8, ponta=0.15, larg=0.12)
        la = rotm(r"«A|a»=«G|g»/2", 0.33, LBOT - 0.8, size=20, ha="right")
        self.add(sa)
        self.w(r"«A|a»=d^2«G|s»/dt^2=«G|g»/2\ (‹CONSTANTE›)",
               r"&~«G|L»=«G|g»t^2/4\ \Rightarrow\ t=2\sqrt{«G|L»/«G|g»}=1{,}56\,s", extra=(*E(la, ritmo=0.5),))
        tt_ = np.linspace(0.05, 1.5, 300)
        acc = np.gradient(np.gradient([s_pend(t) for t in tt_], tt_), tt_)[5:-5]
        din("E5 a média (sem massa)", round(float(np.mean(acc)), 4), "g/2", G / 2)
        # g6 · .6   desloc: .6 do g4 para o g6
        self.b()
        self.w(r"✓ «G|s_0»\to0:\ 1{,}05\,s\to1{,}56\,s", r"~(‹O PULSO FICA MAIS LENTO SEM A MASSA›)")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("13_E5-2")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E6 · TRÊS FIOS EM SÉRIE (alvos 14, 15) — x em comprimentos L (2,2 u cada), 1 L/v₁ = 1,2 s na tela
    # ═══════════════════════════════════════════════════════════════════════
    XS6 = (-7.0, -4.8, -2.6, -0.4)
    Y6 = 1.6
    AU6 = 0.5

    def _fios(self, rel, vs=E6_V, ws=(2.0, 5.0, 1.2), rs=(0.07, 0.11, 0.05), per=5.0):
        tr = [(i, i + 1, ws[i], rs[i]) for i in range(3)]
        return Corda(lambda x, t: y_e6(x, t % per, vs=vs), rel, mapa_h(self.XS6[0], 2.2, self.Y6, self.AU6), 0.0, 3.0,
                     0.2, trechos=tr, rep=False)

    def _rots6(self, nomes):
        return [rotm(n, (self.XS6[i] + self.XS6[i + 1]) / 2, self.Y6 - 0.62, size=22, ha="center") for i, n in enumerate(nomes)]

    def e61(self):
        self.an("E6-1")
        self.col_zera()
        rel = Rel(self)
        X6, Y6 = self.XS6, self.Y6
        self.grade("E6-1 fios (pontas, emendas, nível)", *X6, Y6)
        cd = self._fios(rel)
        rel.liga(taxa=1 / 1.2)                       # o pulso já anda desde o 1º segundo (avaliação v2 item 3)
        nos = VGroup(no_emenda(X6[1], Y6), no_emenda(X6[2], Y6)).set_z_index(8)
        rm = self._rots6([r"«M|\mu_1»", r"4«M|\mu_1»", r"«M|\mu_1»/4"])
        em = VGroup(rot_txt("EMENDA 1", X6[1], Y6 - 1.02, size=12.5), rot_txt("EMENDA 2", X6[2], Y6 - 1.02, size=12.5))
        chs = VGroup(*[chave_h(X6[i] + 0.06, X6[i + 1] - 0.06, 2.75, GEO, rot_=[("L", GEO)], para_baixo=False, size=22) for i in range(3)])
        dados = cartao([r"3\ ‹FIOS DE COMPRIMENTO› «G|L»\ \cdot\ «M|\mu_1»,\ 4«M|\mu_1»,\ «M|\mu_1»/4", r"‹MESMA TENSÃO› «F|F_T»"])
        self.add(cd)
        self.titulo("TRÊS FIOS EM SÉRIE: O TEMPO DE VIAGEM", rt=0.7,
                    extra=(nasce(cd, 1.2), *E(chs, ritmo=0.3), *entra_dados(dados)))
        self.add(nos)
        self.play(*[GrowFromCenter(n[0]) for n in nos], *[GrowFromCenter(n[1]) for n in nos], *E(*rm, em, ritmo=0.4), run_time=0.8)
        # g1 · .1 + velocidades desenhadas (setas violeta ∝ v)
        self.b()
        sv = VGroup()
        rv = []
        for i, (v_, nm) in enumerate(zip(E6_V, (r"«V|v_1»", r"«V|v_2»=«V|v_1»/2", r"«V|v_3»=2«V|v_1»"))):
            xc = (X6[i] + X6[i + 1]) / 2
            sv.add(SetaF((xc - 0.25 * v_, 0.25), (xc + 0.25 * v_, 0.25), VEL, w=2.8, ponta=0.15, larg=0.12))
            rv.append(rotm(nm, xc, -0.15, size=21, ha="center"))
        self.w(r"«V|v_1»=\sqrt{«F|F_T»/«M|\mu_1»}\ ;\ «V|v_2»=\sqrt{«F|F_T»/4«M|\mu_1»}=«V|v_1»/2",
               r"~«V|v_3»=\sqrt{4«F|F_T»/«M|\mu_1»}=2«V|v_1»", extra=(LaggedStart(*[GrowArrow_(s_) for s_ in sv], lag_ratio=0.3), *E(*rv, ritmo=0.5)))
        # g2 · .2 + p1: o pulso cruza as três emendas (mais lento e mais curto no fio grosso), repetido
        # desloc: .2 do g1 para o g2; p1 do g4 para o g2 (a fala dos tempos)
        self.b()
        self.w(r"t_1=«G|L»/«V|v_1»\ ;\ t_2=«G|L»/«V|v_2»=2«G|L»/«V|v_1»", r"~t_3=«G|L»/«V|v_3»=\tfrac{1}{2}«G|L»/«V|v_1»")
        din("E6 tempos (L/v1)", 1 / E6_V[0], 1 / E6_V[1], 1 / E6_V[2])
        # g3 · .3 + .4   desloc: .3/.4 do g2 para o g3
        self.b()
        self.w(r"t=t_1+t_2+t_3=(1+2+\tfrac{1}{2})«G|L»\sqrt{«M|\mu_1»/«F|F_T»}", r"#t=3{,}5«G|L»\sqrt{«M|\mu_1»/«F|F_T»}")
        # g4 · .5 + p2: os fios 2 e 3 trocam de lugar; o pulso refaz a viagem na ordem 1, 3, 2   desloc: .5 do g3
        self.b()
        rb = Rel(self, tmax=2.68)          # a viagem na ordem nova termina com o pulso no meio do 3º fio
        cb = self._fios(rb, vs=(1.0, 2.0, 0.5), ws=(2.0, 1.2, 5.0), rs=(0.07, 0.05, 0.11))
        cb.al.set_value(0.0)
        self.add(cb)
        x2c, x3c = (X6[1] + X6[2]) / 2, (X6[2] + X6[3]) / 2
        troca = [rm[1].animate(path_arc=-1.2).shift(RIGHT * (x3c - x2c)), rm[2].animate(path_arc=-1.2).shift(LEFT * (x3c - x2c)),
                 rv[1].animate(path_arc=1.0).shift(RIGHT * (x3c - x2c)), rv[2].animate(path_arc=1.0).shift(LEFT * (x3c - x2c)),
                 sv[1].animate.shift(RIGHT * (x3c - x2c)), sv[2].animate.shift(LEFT * (x3c - x2c))]
        self.play(cd.al.animate.set_value(0.0), cb.al.animate.set_value(1.0), *troca, run_time=1.4)
        self.remove(cd)
        rb.liga(taxa=1 / 1.2)
        self.w(r"✓ ‹TROCA A ORDEM:› 1+\tfrac{1}{2}+2=3{,}5\ \Rightarrow", r"~‹O TEMPO NÃO DEPENDE DA ORDEM›")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("14_E6-1")
        self.fecha_ancora(antes=0.45)

    def e62(self):
        self.an("E6-2")
        self.col_zera()
        rel = Rel(self)
        X6, Y6 = self.XS6, self.Y6
        cd = self._fios(rel)
        rel.liga(taxa=1 / 1.2)                       # vivo desde o 1º segundo (item 3)
        nos = VGroup(no_emenda(X6[1], Y6), no_emenda(X6[2], Y6)).set_z_index(8)
        rm = self._rots6([r"«M|\mu_1»", r"4«M|\mu_1»", r"«M|\mu_1»/4"])
        em = VGroup(rot_txt("EMENDA 1", X6[1], Y6 - 1.02, size=12.5), rot_txt("EMENDA 2", X6[2], Y6 - 1.02, size=12.5))
        sel = selo_esc91("ALTURAS À ESCALA · PRIMEIRA PASSAGEM", -7.2, 3.2)
        dados = cartao([r"‹AMPLITUDE:› \rho=(«V|v_2»-«V|v_1»)/(«V|v_1»+«V|v_2»)\ ;\ \tau=2«V|v_2»/(«V|v_1»+«V|v_2»)",
                        r"‹ENERGIA QUE PASSA:› 4«V|v_1»«V|v_2»/(«V|v_1»+«V|v_2»)^2"])
        self.add(cd)
        self.titulo("O QUE PASSA EM CADA EMENDA", rt=0.7, extra=(nasce(cd, 1.2), *E(sel, ritmo=0.3), *entra_dados(dados)))
        self.add(nos)
        self.play(*[GrowFromCenter(n[0]) for n in nos], *[GrowFromCenter(n[1]) for n in nos], *E(*rm, em, ritmo=0.4), run_time=0.8)
        # g1 · o pulso sai (p1 começa): amplitude 1 = 0,5 u   desloc: p1 do g5 para o g1
        self.b()
        rA = rotm(r"1", X6[0] + 0.6, Y6 + self.AU6 + 0.3, size=20, ha="center")         # 0,3 u acima da altura 1, com tracejado (item 11)
        tA = tracejado((X6[0] + 0.15, Y6 + self.AU6), (X6[0] + 1.05, Y6 + self.AU6), DIM, 1.2, 0.7, dash=0.07)
        self.play(Create(tA), *E(rA, ritmo=0.5), run_time=0.5)
        # g2 · .1 + rótulos na emenda 1 (refletido invertido, transmitido menor)
        self.b()
        r1 = VGroup(rotm(r"\rho=-1/3", X6[1] - 0.7, Y6 + 0.9, size=21, ha="center"),
                    rotm(r"\tau=2/3", X6[1] + 1.1, Y6 + 0.9, size=21, ha="center"))
        self.w(r"‹EMENDA› 1\to2:\ \rho=(\tfrac{1}{2}-1)/(1+\tfrac{1}{2})=-1/3", r"~\tau=2(\tfrac{1}{2})/(1+\tfrac{1}{2})=2/3",
               extra=(*E(r1, ritmo=0.5),))
        # g3 · .2 + p2: emenda 2 (refletido do mesmo lado, transmitido maior)   desloc: .2 do g2; p2 do g5
        self.b()
        r2 = VGroup(rotm(r"\rho=+3/5", X6[2] - 1.1, Y6 + 1.25, size=21, ha="center"),
                    rotm(r"\tau=8/5", X6[2] + 1.1, Y6 + 0.9, size=21, ha="center"))
        self.w(r"‹EMENDA› 2\to3:\ \rho=(2-\tfrac{1}{2})/(\tfrac{1}{2}+2)=+3/5", r"~\tau=2(2)/(\tfrac{1}{2}+2)=8/5",
               extra=(*E(r2, ritmo=0.5),))
        din("E6 rho12 tau12 rho23 tau23", coef(1, 0.5), coef(0.5, 2))
        # g4 · .3 + .4   desloc: .3 do g2 e .4 do g3 para o g4
        self.b()
        self.w(r"‹AMPLITUDE FINAL:› \tau_{12}\cdot\tau_{23}=(2/3)(8/5)=16/15\approx1{,}07",
               r"#‹ENERGIA:› 8/9\cdot16/25=128/225=57\,\%\ (‹1ª PASSAGEM›)")
        # g5 · .5   desloc: .5 do g4 para o g5
        self.b()
        self.w(r"✓ ‹EMENDA› 1\to2:\ 1/9+8/9=1", r"~2\to3:\ 9/25+16/25=1")
        # g6 · .6 + p3: troca a ordem (1, 3, 2): a altura final cai para 8/15   desloc: .6 do g4 para o g6
        self.b()
        rb = Rel(self, tmax=2.68)          # congela com o transmitido (8/15) no meio do 3º fio
        cb = self._fios(rb, vs=(1.0, 2.0, 0.5), ws=(2.0, 1.2, 5.0), rs=(0.07, 0.05, 0.11))
        cb.al.set_value(0.0)
        self.add(cb)
        x2c, x3c = (X6[1] + X6[2]) / 2, (X6[2] + X6[3]) / 2
        self.play(cd.al.animate.set_value(0.0), cb.al.animate.set_value(1.0), FadeOut(r1), FadeOut(r2),
                  rm[1].animate(path_arc=-1.2).shift(RIGHT * (x3c - x2c)), rm[2].animate(path_arc=-1.2).shift(LEFT * (x3c - x2c)),
                  run_time=1.4)
        self.remove(cd, r1, r2)
        rb.liga(taxa=1 / 1.2)
        rF = rotm(r"8/15", -1.5, Y6 + self.AU6 * 8 / 15 + 0.3, size=21, ha="center")      # 0,3 u acima do pulso final, com tracejado (item 11)
        tF = tracejado((-2.0, Y6 + self.AU6 * 8 / 15), (-1.0, Y6 + self.AU6 * 8 / 15), DIM, 1.2, 0.7, dash=0.07)
        self.w(r"‹ORDEM 1, 3, 2:› \tau_{13}\cdot\tau_{32}=(4/3)(2/5)=8/15", r"~(‹A AMPLITUDE MUDA›)", extra=(Create(tF), *E(rF, ritmo=0.5)))
        din("E6 ordem 1,3,2 amplitude", coef(1, 2)[1] * coef(2, 0.5)[1])
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("15_E6-2")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E7-1 · O PULSO E O POSTE: A FORMA DA CORDA (alvo 16) — 20 m em 6,8 u, deslocamento ×6 u/m, câmera lenta 0,25×
    # ═══════════════════════════════════════════════════════════════════════
    def e71(self):
        self.an("E7-1")
        self.col_zera()
        rel = Rel(self)
        # item 3: a mão e o pulso rodam em laço (período 5,5 s físicos, câmera lenta) desde o início e a fase zera exatamente no 1º gatilho
        P71 = 5.5
        rel.tmax = math.inf
        rel.liga(taxa=0.25, de=(-0.25 * (self.tb(0) - self.tc())) % P71)
        xa, yc, sx, sy = -7.2, 1.6, 6.8 / 20, 6.0
        mp = mapa_h(xa, sx, yc, sy)
        self.grade("E7-1 corda (mão, nível, poste) / painéis", xa, yc, -0.4, -7.0, -1.0, -3.0)
        cd = Corda(lambda x, t: y_e7(x, t % P71), rel, mp, 0.0, 20.0, 1.0, r=0.07, wfio=2.0)
        mao = mao_circ(cd)
        smao = seta_dupla_v(xa, 2.35, 2.95, VEL, w=2.4, pt=0.14)
        for s_ in smao:
            s_._fluxo = True
        pst = suporte(-0.4, yc, h=1.3, lado=1)
        sel = selo_esc91("1 u = 3 m · AMPLITUDE AMPLIADA ×18 · CÂMERA LENTA 0,25×", -6.85, 3.2)
        # painéis: y_mão(t) e a forma y(x)
        ax1 = eixos81(-7.0, -1.0, 2.6, 0.8, hneg=0.0, rx="t", ry=r"«X|y_{\mathrm{m\tilde{a}o}}»")
        ax2 = eixos81(-3.0, -1.0, 2.4, 0.8, hneg=0.6, rx="x", ry="«X|y»")
        cm = curva_cursor(lambda t: float(y_mao(t)), rel, -7.0, -1.0, 1.0, sy, X, 2.6, w=3.0)
        self.cur("y_mão(t)", cm, 0)
        cf = CurvaViva(lambda xs, t: y_e7(xs, t), np.linspace(0, 20, 401), lambda a, b: (-3.0 + 0.12 * a, -1.0 + sy * b), rel, X, w=3.0)
        dados = cartao([r"‹A CORDA DE 20 m› («V|v»=10\,m/s)\ \cdot\ ‹EXTREMIDADE EM 20 m AMARRADA›",
                        r"‹MÃO: SOBE 10 cm EM 0,5 s, DESCE EM 1,0 s›", r"‹FORMA EM› t=1{,}7\,s\ ‹E› t=2{,}6\,s"])
        self.add(cd)
        self.titulo("O PULSO E O POSTE: A FORMA DA CORDA", rt=0.7,
                    extra=(nasce(cd, 1.2), *E(pst, sel, ax1, ax2, ritmo=0.3), *entra_dados(dados)))
        self.add(mao)
        self.play(FadeIn(mao), *[GrowArrow_(s_) for s_ in smao], run_time=0.5)
        # g1 · .1 + p1: a mão sobe e desce, o painel da mão desenha a rampa e o pulso sai   desloc: p1 do g4 para o g1
        self.b()
        rel.tmax = 1.7
        rel.liga(taxa=0.25)                      # fase 0 do laço = início do pulso
        self.add(cm)
        self.play(Create(cf), run_time=0.4)
        self.w(r"«X|y»(x,t)=«X|y_{\mathrm{m\tilde{a}o}}»(t-x/«V|v»)", r"~(‹A CORDA COPIA A MÃO, ATRASADA›)")
        # g2 · .2 + .3 + p2: em t = 1,7 s o pulso congela; marcas em 2, 12 e 17 m   desloc: p2 do g4 para o g2
        self.b()

        def marca_x(xm, lab, dy):
            p = cd.pt(xm)
            return VGroup(Dot(p, radius=0.065, color=WH), tracejado((p[0], yc - 0.08), (p[0], yc + dy + 0.16), DIM, 1.0, 0.5, dash=0.05),
                          rot_txt(lab, p[0], yc + dy, size=12.5))
        m17 = VGroup(*[marca_x(x_, f"{x_:g} m".replace(".", ","), -0.45) for x_ in (2.0, 12.0, 17.0)])
        self.w(r"t=1{,}7\,s:\ ‹FRENTE› x=«V|v»t=17\,m", r"‹TOPO (SAIU EM 0,5 s):› x=«V|v»(t-0{,}5)=12\,m",
               extra=(*[GrowFromCenter(m[0]) for m in m17], *[Create(m[1]) for m in m17], *E(*[m[2] for m in m17], ritmo=0.5)))
        din("E7 t=1.7 frente/topo/cauda (m)", E7_V * 1.7, E7_V * 1.2, E7_V * 0.2)
        # g3 · .4   desloc: .4 do g2 para o g3
        self.b()
        self.w(r"#‹FIM DA CAUDA (SAIU EM 1,5 s):› x=«V|v»(t-1{,}5)=2{,}0\,m")
        # g4 · .5 + p3: o pulso bate no poste; a corda de mentira (pulso invertido) aparece a 40 % e anda até t = 2,6 s
        # desloc: .5 do g3 para o g4
        self.b()
        self.play(FadeOut(m17), run_time=0.3)
        self.remove(m17)
        rel.tmax = 2.6
        rel.liga(taxa=0.25, de=1.7)
        xs_g = np.linspace(0.0, 22.1, 450)
        gi = CurvaViva(lambda xs, t: y_mao(t - xs / E7_V), xs_g, mp, rel, X1, w=2.0, op=0.4)
        gm = CurvaViva(lambda xs, t: y_e7_imagem(xs, t), xs_g, mp, rel, MAS, w=2.0, op=0.4)
        stub = tracejado((-0.24, yc), (0.35, yc), STEEL, 1.6, 0.4, dash=0.08)
        lm = rot_txt("CORDA DE MENTIRA (40 %) ALÉM DO POSTE", -2.3, 2.75, size=12.5)
        self.add(gi, gm)
        self.w(r"t=2{,}6\,s:\ «X|y»=«X|y_{\mathrm{m\tilde{a}o}}»(t-x/«V|v»)-«X|y_{\mathrm{m\tilde{a}o}}»(t-(40-x)/«V|v»)",
               r"~(‹O POSTE COMO CORDA DE MENTIRA›)", extra=(Create(gi), Create(gm), Create(stub), *E(lm, ritmo=0.5)))
        # g5 · .6 + p4: a soma em t = 2,6 s, com os pontos 11, 14, 17, 19 e 20 m   desloc: .6 do g3 para o g5
        self.b()
        self.ate_t(max(self.t, rel.t0 + 0.9 / 0.25 + 0.05))
        m26 = VGroup(*[marca_x(x_, f"{x_:g} m", dy) for x_, dy in ((11.0, -0.85), (14.0, -1.15), (17.0, -0.85), (19.0, -1.15), (20.0, -0.85))])
        self.w(r"x=11\,m:\ 0\ ;\ x=14\,m:\ +3{,}0\,cm\ ;\ x=17\,m:\ 0", r"&~x=19\,m:\ -2{,}0\,cm\ ;\ x=20\,m:\ 0",
               extra=(*[GrowFromCenter(m[0]) for m in m26], *[Create(m[1]) for m in m26], *E(*[m[2] for m in m26], ritmo=0.5)))
        yy = y_e7(np.array([11, 14, 17, 19, 20.0]), 2.6)
        din("E7 t=2.6 y(11,14,17,19,20) cm", [round(100 * v, 3) for v in yy])
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("16_E7-1")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E7-2 · FIXA DE UM LADO, LIVRE DO OUTRO (alvo 17) — l = 20 m em 6,1 u, 1× (ciclo de 8,0 s)
    # ═══════════════════════════════════════════════════════════════════════
    def e72(self):
        self.an("E7-2")
        self.col_zera()
        rel = Rel(self)
        xa, xb, yc = -7.0, -0.9, 1.6
        sx, sy = (xb - xa) / 20, 0.55
        self.grade("E7-2 suporte / haste / nível / linha do tempo", xa, xb, yc, -0.2)
        cd = Corda(lambda x, t: y_e72(x, t), rel, mapa_h(xa, sx, yc, sy), 0.0, 20.0, 1.0, r=0.07, wfio=2.0)
        rel.liga(taxa=1.0)                       # o pulso já anda desde o 1º segundo (item 3)
        sup = suporte(xa, yc, h=1.4, lado=-1)
        hs = haste(xb, yc, h=2.6)
        an = Anel(cd, 20.0)
        lf = rot_txt("FIXA", xa, 3.2, size=12.5)
        ll = rot_txt("LIVRE", xb, 3.2, size=12.5)
        cr = Crono(-3.95, 2.85, lambda: rel() % 8.0, casas=1, unid="s")
        # linha do tempo 0 · 2l/v · 4l/v com miniaturas exatas da corda
        xm = (-6.5, -3.8, -1.1)
        tl = VGroup(seg((-6.8, -0.2), (-0.6, -0.2), DIM, 1.6))
        for x_, lab in zip(xm, ("0", r"2«G|l»/«V|v»", r"4«G|l»/«V|v»")):
            tl.add(seg((x_, -0.3), (x_, -0.1), DIM, 1.6), rotm(lab, x_, -0.55, size=19, ha="center"))

        def mini(i):
            x_ = xm[i]
            xs = np.linspace(0, 20, 201)
            ys = y_e72(xs, 4.0 * i)
            return VGroup(seg((x_ - 0.9, 0.5), (x_ + 0.9, 0.5), STEEL, 1.2, 0.8),
                          curva_f(lambda a: y_e72(a, 4.0 * i), xs, lambda a, b: (x_ - 0.9 + 1.8 * a / 20, 0.5 + 0.3 * b), X, w=2.4),
                          seg((x_ - 0.9, 0.38), (x_ - 0.9, 0.62), GEO, 2.0), Circle(radius=0.05).set_stroke(GEO, 1.6).move_to(P3(x_ + 0.9, 0.5)))
        cur_t = Dot(radius=0.06, color=TURQ).set_z_index(6)
        cur_t.add_updater(lambda m: m.move_to(P3(xm[0] + (xm[2] - xm[0]) * (rel() % 8.0) / 8.0, -0.2)))
        dados = cartao([r"‹ESQUERDA FIXA · DIREITA LIVRE · PULSO TRIANGULAR PARA A DIREITA›",
                        r"‹QUANDO A CORDA VOLTA À FORMA INICIAL?› («G|l»=20\,m,\ «V|v»=10\,m/s)"])
        self.add(cd)
        self.titulo("FIXA DE UM LADO, LIVRE DO OUTRO: QUANDO A CORDA VOLTA AO INÍCIO?", rt=0.7,
                    extra=(nasce(cd, 1.2), *E(sup, hs, lf, ll, tl, ritmo=0.3), *entra_dados(dados)))
        m0 = mini(0)
        self.add(an)
        self.add(cr)
        self.play(GrowFromCenter(an), DrawBorderThenFill(cr.box), GrowFromCenter(cr.u), GrowFromCenter(cr.num), Create(m0), run_time=0.6)
        self.add(cr)
        # g1 · .1 + .2 + p1/p2: o pulso anda, reflete na livre (mesmo sinal) e na fixa (invertido)
        # desloc: p1 do g4 e p2 do g5 para o g1 (a fala descreve as duas reflexões aqui)
        self.b()
        self.add(cur_t)
        self.play(GrowFromCenter(cur_t), run_time=0.3)
        self.w(r"‹PONTA LIVRE: O PULSO VOLTA COM O MESMO SINAL›", r"~‹(ESPELHADO NA ORIENTAÇÃO)›",
               r"‹PONTA FIXA: O PULSO VOLTA INVERTIDO›")
        # g2 · .3
        self.b()
        self.w(r"x_0\to«G|l»\to0\to x_0:\ ‹DISTÂNCIA› =(«G|l»-x_0)+«G|l»+x_0=2«G|l»")
        # g3 · .4 + miniatura em 2l/v   desloc: .4 do g2 para o g3
        self.b()
        m1 = mini(1)
        self.w(r"t=2«G|l»/«V|v»:\ ‹MESMO LUGAR, MESMA ORIENTAÇÃO,›", r"~‹INVERTIDO›", extra=(Create(m1),))
        # g4 · .5 + p3: miniatura em 4l/v (a corda volta ao início)   desloc: .5 do g3 para o g4
        self.b()
        m2 = mini(2)
        self.w(r"#‹OUTRA VOLTA: INVERTE DE NOVO› \Rightarrow t=4«G|l»/«V|v»", extra=(Create(m2),))
        x72 = np.linspace(0, 20, 801)
        din("E7-2 4l/v", 4 * E72_L / E72_V, "erro forma(8 s) - forma(0)", float(np.abs(y_e72(x72, 8.0) - y_e72(x72, 0.0)).max()))
        # g5 · .6   desloc: .6 do g4 para o g5
        self.b()
        self.w(r"✓ «G|l»=20\,m\ ,\ «V|v»=10\,m/s\ \Rightarrow\ 4«G|l»/«V|v»=8{,}0\,s")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("17_E7-2")
