"""yt_0085 · PE4 = E10-1 o CO₂: três massas, duas ligações · E10-2 a razão das frequências ·
E10-3 por que o CO₂ segura o infravermelho (alvos 21–23)."""
from x85 import *  # noqa: F401,F403

WV = 2 * math.pi * 0.6          # câmera lenta: modo simétrico a ~0,6 Hz visual; o assimétrico na razão real 1,915


def letra(s_, f, size=20.0):
    """letra branca (Space Grotesk) presa ao centro do átomo f() → (x, y)."""
    t = txt(s_, size, WH, up=False)
    t._coluna = False
    sobre(t)
    t.add_updater(lambda m: m.move_to(P3(*f())))
    t.move_to(P3(*f()))
    return t


def onda_ir(tau, x0, x1, y, amp_f, lam=0.9, v=1.5, cor=LIMA):
    """traço lima do infravermelho: frente que entra pela esquerda (x0 + v·τ), amplitude amp_f(x)."""
    m = VMobject().set_stroke(cor, 3.0, 1)
    m._curva = True

    def up(mm):
        t = tau()
        xf = min(x1, x0 + v * t)
        if xf <= x0 + 0.02:
            mm.set_points_as_corners([P3(x0, y), P3(x0 + 1e-4, y)]).set_stroke(opacity=0)
            return
        xs = np.linspace(x0, xf, max(2, int((xf - x0) * 40)))
        mm.set_points_as_corners([P3(x, y + amp_f(x) * math.sin(2 * math.pi * (x - x0 - v * t) / lam)) for x in xs]).set_stroke(cor, 3.0, 1)
    m.add_updater(up)
    up(m)
    return m


class PE4(Base):
    ANTES = "EXERCÍCIO 9 · O PÊNDULO EMPURRADO QUE FICA PARADO"

    def corpo(self):
        self.e101()
        self.e102()
        self.e103()
        self.encerra(rt=0.4)

    # ═══════════════════════════════════════════════════════════════════════
    # E10-1 · O CO₂: TRÊS MASSAS, DUAS LIGAÇÕES (alvo 21)
    # ═══════════════════════════════════════════════════════════════════════
    def e101(self):
        self.an("E10-1")
        self.col_zera()
        rel = Rel(self)
        pux = ValueTracker(0.0)
        d = 0.35
        a, b, c0 = d / 2, -3 * d / 22, -4 * d / 11

        def xs():
            if rel.t0 is None:
                return -d * pux.get_value(), 0.0, 0.0
            t = rel.tau()
            s_, z = math.cos(WV * t), math.cos(CO2_R * WV * t)
            return c0 - a * s_ + b * z, c0 - 8 / 3 * b * z, c0 + a * s_ + b * z
        EQ = (-6.0, -4.0, -2.0)
        RR = (0.42, 0.34, 0.42)

        def at():
            x = xs()
            return [[EQ[i] + x[i], 1.0, RR[i]] for i in range(3)]
        ap = Ap(self, lambda: [o_mol(at(), [[0, 1], [1, 2]], esp=8, rm=0.12, fio=0.02, idx="M")])
        self.grade("E10-1 átomos (x, y)", -6.0, -4.0, -2.0, 1.0)
        lts = VGroup(*[letra(s_, (lambda i=i: (at()[i][0], 1.0)), size=22.0 if s_ == "O" else 19.0) for i, s_ in enumerate("OCO")])
        ks = VGroup(rot_cor("k", KM, -5.0, 1.55, size=24, ha="mid"), rot_cor("k", KM, -3.0, 1.55, size=24, ha="mid"))
        eix = VGroup()
        for xx, lb, c_ in ((-6.0, "x_1", X1), (-4.0, "x_2", X), (-2.0, "x_3", X2)):
            eix.add(tracejado((xx, 0.05), (xx, 0.45), GEO, 1.2, 0.8, dash=0.06), seta((xx, 0.25), (xx + 0.6, 0.25), c_, w=2.6, ponta=0.15, larg=0.12),
                    rot_cor(lb, c_, xx + 0.9, 0.25, size=22, ha="mid"))
        chs = VGroup(chave_h(-6.0, -4.0, -0.5, X, rot_=[("u", X)], size=24, para_baixo=True), chave_h(-4.0, -2.0, -0.5, X, rot_=[("w", X)], size=24, para_baixo=True))
        sels = VGroup(selo_esc("CÂMERA LENTA", -1.0, 2.75, ha="right"), selo_esc("AMPLITUDE AMPLIADA", -1.0, 2.5, ha="right"))
        self.mol1 = VGroup(lts, ks, eix, chs, sels)
        self.ap10 = ap
        dados = cartao_dados([r"‹G|OXIGÊNIO› «M|M»=16\ \mathrm{u}\ \cdot\ ‹G|CARBONO› «M|m»=12\ \mathrm{u}",
                              r"‹G|LIGAÇÕES = MOLAS IGUAIS› «K|k»\ \cdot\ ‹G|SÓ AO LONGO DA LINHA›"])
        self.add(lts)
        for t_ in lts:
            t_.set_opacity(0)
        self.titulo("EXERCÍCIO 10 · O CO₂: TRÊS MASSAS, DUAS LIGAÇÕES", rt=0.7,
                    extra=(ap.ver(), *E(ks, eix, sels, ritmo=0.4), *entra_dados(dados)))
        self.play(lts.animate.set_opacity(1), *E(chs, ritmo=0.4), run_time=0.8)
        self.ocupa(pux.animate(rate_func=smooth).set_value(1.0), maxrt=12.0)
        # E10-1.p1 · cutuca um oxigênio e solta: mistura dos dois modos (o centro de massa fica)
        self.b()
        rel.liga()
        self.b()
        self.w(r"«M|M»«X1|\ddot{x}_1»=«K|k»(«X|x_2»-«X1|x_1»)\ ;\ «M|M»«X2|\ddot{x}_3»=«K|k»(«X|x_2»-«X2|x_3»)",
               r"~«M|m»«X|\ddot{x}_2»=«K|k»(«X1|x_1»-«X|x_2»)+«K|k»(«X2|x_3»-«X|x_2»)")
        self.b()
        self.w(r"‹G|SOMA:› «M|M»«X1|\ddot{x}_1»+«M|m»«X|\ddot{x}_2»+«M|M»«X2|\ddot{x}_3»=0", r"~\Rightarrow\ ‹G|O CENTRO DE MASSA NÃO ACELERA›")
        self.b()
        self.w(r"‹G|AS LIGAÇÕES:› «X|u»=«X|x_2»-«X1|x_1»\ ;\ «X|w»=«X2|x_3»-«X|x_2»")
        self.b()
        self.w(r"«X|\ddot{u}»=«X|\ddot{x}_2»-«X1|\ddot{x}_1»=-(«K|k»/«M|M»+«K|k»/«M|m»)«X|u»+(«K|k»/«M|m»)«X|w»",
               r"~«X|\ddot{w}»=«X2|\ddot{x}_3»-«X|\ddot{x}_2»=-(«K|k»/«M|M»+«K|k»/«M|m»)«X|w»+(«K|k»/«M|m»)«X|u»")
        self.b()
        self.w(r"#«X|\ddot{u}»+«X|\ddot{w}»=-(«K|k»/«M|M»)(«X|u»+«X|w»)\ \Rightarrow\ «V|\omega_1^2»=«K|k»/«M|M»")
        self.b()
        self.w(r"«X|\ddot{u}»-«X|\ddot{w}»=-(«K|k»/«M|M»+2«K|k»/«M|m»)(«X|u»-«X|w»)", r"&~\Rightarrow\ «V|\omega_2^2»=«K|k»/«M|M»+2«K|k»/«M|m»")
        self.log_din.append(("E10", "ω2/ω1", CO2_R, "C do assimétrico / O", -8 / 3))
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("21_E10-1_co2_equacoes")
        ap._fica = True
        self.fecha_ancora(keep=(self.mol1,), antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E10-2 · A RAZÃO DAS FREQUÊNCIAS (alvo 22)
    # ═══════════════════════════════════════════════════════════════════════
    def e102(self):
        self.an("E10-2")
        self.col_zera()
        rel = Rel(self)
        t_fim = self.alvo / FPS
        XS = (-6.0, -4.5, -3.0)
        RR = (0.3, 0.24, 0.3)
        YS = (1.5, 0.0, -1.5)
        t_ini = [None]

        def desl(i):
            if rel.t0 is None:
                return (0.0, 0.0, 0.0)
            t = rel.tau()
            if i == 0:
                s_ = 0.18 * math.cos(WV * t)
                return (-s_, 0.0, s_)
            if i == 1:
                z = 0.12 * math.cos(CO2_R * WV * t)
                return (z, -8 / 3 * z, z)
            u = min(1.0, max(0.0, (self.tc() - t_ini[0]) / max(1.0, t_fim - 1.0 - t_ini[0])))
            s_ = 0.5 * math.sin(math.pi * u)
            return (s_, s_, s_)

        def at(i):
            dd = desl(i)
            return [[XS[k] + dd[k], YS[i], RR[k]] for k in range(3)]
        aps = [Ap(self, lambda i=i: [o_mol(at(i), [[0, 1], [1, 2]], esp=8, rm=0.1, fio=0.018, idx=f"M{i}")]) for i in range(3)]
        self.grade("E10-2 moléculas (x, y)", *XS, *YS, -2.0, -0.5, -3.5)
        lts = VGroup(*[letra(s_, (lambda i=i, k=k: (at(i)[k][0], YS[i])), size=17.0 if s_ == "O" else 15.0) for i in range(3) for k, s_ in enumerate("OCO")])
        rots = VGroup(selo_esc("SIMÉTRICO", -4.5, YS[0] - 0.55, size=13.6), selo_esc("ASSIMÉTRICO", -4.5, YS[1] - 0.55, size=13.6),
                      VGroup(selo_esc("TRANSLAÇÃO", -4.95, YS[2] - 0.55, size=13.6), rotm(r"«V|\omega»=0", -3.75, YS[2] - 0.55, size=20, ha="center")))
        g_tr = rots[2]          # v3: as três legendas de linha centradas no mesmo eixo (x = −4,5)
        g_tr[1].next_to(g_tr[0], RIGHT, buff=0.16)
        g_tr.move_to(P3(-4.5, YS[2] - 0.55))
        formas = VGroup()
        for i, dd in enumerate(((-0.35, 0, 0.35), (0.3, -0.8, 0.3), (0.5, 0.5, 0.5))):
            for xx, v in zip(XS, dd):
                if abs(v) > 0.01:
                    formas.add(seta((xx, YS[i] + 0.45), (xx + v, YS[i] + 0.45), X, w=2.6, ponta=0.14, larg=0.12))
        r83 = rotm(r"«X|8/3»", -4.12, 0.45, size=20, ha="center")
        box = RoundedRectangle(corner_radius=0.08, width=2.4, height=3.5).set_stroke(GEO, 1.2).set_fill(PANEL, 0.9).move_to(P3(-0.8, -1.75))
        tit = selo_esc("MEDIDO (THz)", -0.8, -0.22, size=12.6)
        hb = ValueTracker(0.0)
        b1 = Barra(-1.4, -2.5, lambda: 0.9 * hb.get_value(), w=0.3, cor=VEL, op=1.0)
        b2 = Barra(-0.3, -2.5, lambda: 1.575 * hb.get_value(), w=0.3, cor=VEL, op=1.0)
        v40 = rotm(r"«V|40{,}2»", -1.4, -1.42, size=19, ha="center")
        v70 = rotm(r"«V|70{,}4»", -0.3, -0.745, size=19, ha="center")
        lbm = VGroup(selo_esc("SIMÉTRICO", -1.4, -2.78, size=12.6), selo_esc("LUZ", -1.4, -3.06, size=12.6, cor=DIM), selo_esc("ESPALHADA", -1.4, -3.34, size=12.6, cor=DIM),
                     selo_esc("ASSIMÉTRICO", -0.3, -2.78, size=12.6), selo_esc("LUZ", -0.3, -3.06, size=12.6, cor=DIM), selo_esc("ABSORVIDA", -0.3, -3.34, size=12.6, cor=DIM))
        self.titulo("EXERCÍCIO 10 · A RAZÃO DAS FREQUÊNCIAS", rt=0.3)
        # E10-2.1 + E10-2.p1: a molécula sai e as três cópias nascem, cada uma no seu modo
        self.b()
        self.ap10._fica = False
        self.sai(self.mol1, rt=0.4, aps=(self.ap10,))
        rel.liga()
        t_ini[0] = self.tc()
        self.add(lts)
        for t_ in lts:
            t_.set_opacity(0)
        self.play(*[a.ver() for a in aps], lts.animate.set_opacity(1), *E(rots, formas, r83, ritmo=0.4), run_time=1.0)
        self.w(r"‹G|MODO 1› (‹G|SÓ› «X|u»+«X|w» ‹G|MEXE;› «X|u»-«X|w»=0):\ «X|u»=«X|w»",
               r"~\Rightarrow\ ‹G|O CARBONO PARADO,›", r"~‹G|OS OXIGÊNIOS EM OPOSIÇÃO: SIMÉTRICO›")
        # E10-2.2: o 8/3 voa da seta do carbono
        self.b()
        s3 = r"2«M|M»«X1|x_1»+«M|m»«X|x_2»=0\Rightarrow«X|x_2»=-("
        i3 = nf(s3)
        self.w(r"‹G|MODO 2› (‹G|SÓ› «X|u»-«X|w» ‹G|MEXE;› «X|u»+«X|w»=0):\ «X|u»=-«X|w»",
               r"~\Rightarrow\ ‹G|OS OXIGÊNIOS JUNTOS, O CARBONO CONTRA:›",
               r"~" + s3 + r"8/3)«X1|x_1»",
               voos={2: [(r83, list(range(i3, i3 + 3)))]})
        self.b()
        self.w(r"«V|\omega_2»/«V|\omega_1»=\sqrt{1+2«M|M»/«M|m»}=\sqrt{1+2\cdot16/12}", r"&~=\sqrt{11/3}=1{,}91")
        # E10-2.4 + E10-2.p2: o cartão MEDIDO nasce; 70,4 e 40,2 voam das barras
        self.b()
        b1.set_z_index(4)
        b2.set_z_index(4)                    # por cima do fundo do cartão (antes o fundo 0,9 escondia as barras)
        self.add(b1, b2)
        self.play(DrawBorderThenFill(box), *E(tit, lbm, ritmo=0.4), hb.animate.set_value(1.0), *E(v40, v70, ritmo=0.5), run_time=1.2)
        def voo4(out, m):
            nt = len(glifos(m[0]))
            k = nf(r"70{,}4\,THz/")
            return [(v70, list(range(nt, nt + 4))), (v40, list(range(nt + k, nt + k + 4)))]
        self.w(r"⚠ ‹G|MEDIDO:› 70{,}4\,THz/40{,}2\,THz\approx1{,}75", r"~\Rightarrow\ ‹G|O MODELO ERRA› \approx9\,\%",
               voos={0: voo4})
        self.b()
        self.w(r"‹G|TRÊS MASSAS NA LINHA, TRÊS MODOS: O TERCEIRO É›", r"~«X1|x_1»=«X|x_2»=«X2|x_3»,\ «V|\omega»=0")
        self.b()
        self.w(r"✓ «V|\omega_1»=2\pi«V|f_1»\ \Rightarrow\ «K|k»=«M|M»«V|\omega_1^2»", r"~=«M|M»(2\pi«V|f_1»)^2\approx1{,}7\,kN/m",
               r"~‹G|UMA LIGAÇÃO QUÍMICA É UMA MOLA DURA›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("22_E10-2_razao")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════════════════════════════════════════════════════════
    # E10-3 · POR QUE O CO₂ SEGURA O INFRAVERMELHO (alvo 23)
    # ═══════════════════════════════════════════════════════════════════════
    def e103(self):
        self.an("E10-3")
        self.col_zera()
        rs = [Rel(self) for _ in range(4)]          # N₂, simétrico, assimétrico, dobra
        ro = Rel(self)                              # onda
        cres = [ValueTracker(1.0), ValueTracker(1.0)]   # ganho (ressonância) do assimétrico e da dobra

        def tau(i):
            return rs[i].tau() if rs[i].t0 is not None else 0.0

        def ampl(i, a):
            return a if rs[i].t0 is not None else 0.0

        def n2():
            s_ = ampl(0, 0.12) * math.cos(WV * 1.3 * tau(0))
            return [[-6.5 - s_, 2.0, 0.28], [-5.5 + s_, 2.0, 0.28]]

        def sim():
            s_ = ampl(1, 0.14) * math.cos(WV * tau(1))
            return [[-4.0 - s_, 2.0, 0.28], [-3.0, 2.0, 0.22], [-2.0 + s_, 2.0, 0.28]]

        def asim():
            z = ampl(2, 0.035) * cres[0].get_value() * math.cos(CO2_R * WV * tau(2))
            return [[-6.5 + z, 0.0, 0.28], [-5.5 - 8 / 3 * z, 0.0, 0.22], [-4.5 + z, 0.0, 0.28]]

        def dobra():
            c = ampl(3, 0.14) * cres[1].get_value() * math.cos(0.55 * WV * tau(3))
            return [[-3.0, 0.0 - 12 / 32 * c, 0.28], [-2.0, 0.5 + c, 0.22], [-1.0, 0.0 - 12 / 32 * c, 0.28]]
        apn = Ap(self, lambda: [o_mol(n2(), [[0, 1]], esp=8, rm=0.09, fio=0.016, idx="N2")])
        aps_ = Ap(self, lambda: [o_mol(sim(), [[0, 1], [1, 2]], esp=8, rm=0.09, fio=0.016, idx="S")])
        apa = Ap(self, lambda: [o_mol(asim(), [[0, 1], [1, 2]], esp=8, rm=0.09, fio=0.016, idx="A")])
        self.grade("E10-3 átomos (equilíbrio)", -6.5, -5.5, -4.0, -3.0, -2.0, 2.0, -6.5, -5.5, -4.5, 0.0, -3.0, -1.0, 0.5)
        apd = Ap(self, lambda: [o_mol(dobra(), [], idx="D")])
        lig = VGroup()
        for k in (0, 2):
            def f(k=k):
                p, q = dobra()[k], dobra()[1]
                ux, uy = q[0] - p[0], q[1] - p[1]
                L_ = math.hypot(ux, uy)
                ux, uy = ux / L_, uy / L_
                return (p[0] + ux * p[2], p[1] + uy * p[2]), (q[0] - ux * q[2], q[1] - uy * q[2])
            ln = Line(P3(0, 0), P3(1, 0), stroke_width=4.5, color=STEEL)
            ln.add_updater(lambda m, f=f: m.put_start_and_end_on(P3(*f()[0]), P3(*f()[1])))
            lig.add(ln)
        lts = VGroup(*[letra(s_, (lambda g=g, k=k: (g()[k][0], g()[k][1])), size=16.0 if s_ != "C" else 14.0)
                       for g, word in ((n2, "NN"), (sim, "OCO"), (asim, "OCO"), (dobra, "OCO")) for k, s_ in enumerate(word)])
        sinais = VGroup()
        for g in (sim, asim, dobra):
            for k, s_ in enumerate("−+−"):
                sinais.add(letra(s_, (lambda g=g, k=k: (g()[k][0], g()[k][1] + g()[k][2] + 0.18)), size=15.6))
        p_sim = Dot(P3(-3.0, 1.5), radius=0.06, color=TURQ).set_z_index(7)

        def neg_a():
            a_ = asim()
            return (a_[0][0] + a_[2][0]) / 2
        p_as = Dot(radius=0.06, color=TURQ).set_z_index(7)
        p_as.add_updater(lambda m: m.move_to(P3(neg_a(), -0.5)))
        dip = SetaViva(lambda: ((neg_a(), -0.5), (asim()[1][0], -0.5)), TURQ, w=2.4, ponta=0.13, larg=0.11, minimo=0.02)
        dip._fluxo = True
        sd = VGroup(seta((-1.62, 0.4), (-1.62, 0.7), X, w=2.4, ponta=0.12, larg=0.10), seta((-3.0, -0.5), (-3.0, -0.72), X, w=2.2, ponta=0.1, larg=0.09),
                    seta((-1.0, -0.5), (-1.0, -0.72), X, w=2.2, ponta=0.1, larg=0.09))
        ln2 = selo_esc("N₂: SEM DIPOLO", -6.0, 1.25, size=13.6)
        lsm = selo_esc("SIMÉTRICO: NÃO", -3.0, 1.25, size=13.6)
        las = selo_lm(r"‹T|ASSIMÉTRICO: DIPOLO ·› «T|4{,}26\,\mu\mathrm{m}»", -5.5, -0.9)
        ldb = selo_lm(r"‹G|DOBRA ·› «G|15\,\mu\mathrm{m}»", -2.0, -0.9)

        # v3: duas ondas separadas, uma sob cada molécula (4,26 µm sob o assimétrico, 15 µm sob a dobra), mesma amplitude, sem emenda
        T_B = (-3.4 + 7.2) / 1.5          # a frente da 2ª onda parte quando a da 1ª já passou (mesma frente contínua)
        onda = VGroup(onda_ir(lambda: ro.tau() if ro.t0 is not None else 0.0, -7.2, -4.0, -1.5, lambda x: 0.15, lam=1.0, v=1.5),
                      onda_ir(lambda: max(0.0, ro.tau() - T_B) if ro.t0 is not None else 0.0, -3.4, -0.6, -1.5, lambda x: 0.15, lam=3.52, v=1.5))
        sels = VGroup(selo_esc("CÂMERA LENTA", -1.0, 3.2, ha="right"), selo_esc("AMPLITUDE AMPLIADA", -1.0, 2.93, ha="right"))
        self.titulo("EXERCÍCIO 10 · POR QUE O CO₂ SEGURA O INFRAVERMELHO", rt=0.7,
                    extra=(apn.ver(), aps_.ver(), apa.ver(), apd.ver(), *E(sels, ritmo=0.4)))
        self.add(lts, sinais, lig)
        for m in (*lts, *sinais):
            m.set_opacity(0)
        rs[0].liga()          # o N₂ já vibra no seu único modo; os outros entram um a um nos gatilhos
        self.play(*[m.animate.set_opacity(1) for m in (*lts, *sinais)], *[Create(l) for l in lig], run_time=0.8)
        # E10-3.1 + E10-3.p1: o N₂ vibra (o centro não sai do lugar)
        self.b()
        self.w(r"‹G|N₂: DOIS ÁTOMOS IGUAIS, UM MODO:›", r"~‹G|NENHUMA CARGA SE SEPARA›", extra=(*E(ln2, ritmo=0.5),))
        self.b()
        rs[1].liga()
        self.w(r"‹G|CO₂ SIMÉTRICO: O CENTRO DOS OXIGÊNIOS›", r"~‹G|FICA SOBRE O CARBONO: NENHUM DIPOLO OSCILA›",
               extra=(GrowFromCenter(p_sim), *E(lsm, ritmo=0.5)))
        self.b()
        rs[2].liga()
        self.add(p_as, dip)
        self.w(r"‹G|CO₂ ASSIMÉTRICO: O CARBONO (+) CONTRA OS OXIGÊNIOS (−)›", r"~\Rightarrow\ ‹G|DIPOLO OSCILANDO A› «V|70{,}4\,THz»",
               extra=(*E(las, ritmo=0.5),))
        self.b()
        self.w(r"«L|\lambda»=c/«V|f»=3{,}00\cdot10^8/(7{,}04\cdot10^{13})", r"&~=4{,}26\cdot10^{-6}\,m=4{,}26\,\mu\mathrm{m}:\ ‹G|INFRAVERMELHO›")
        self.b()
        rs[3].liga()
        self.w(r"‹G|E A DOBRA (TRANSVERSAL):› «V|20{,}0\,THz»\ \Rightarrow\ «L|15\,\mu\mathrm{m}»", r"~‹G|A FAIXA DO CALOR QUE O CHÃO DEVOLVE›",
               extra=(*E(sd, ldb, ritmo=0.5),))
        # E10-3.6 + E10-3.p2: o infravermelho atravessa; só o assimétrico e a dobra respondem (ressonância)
        self.b()
        ro.liga()
        self.add(onda)
        t0 = self.tc()
        for k, xm in ((0, -5.4), (1, -2.3)):
            tc_ = (xm + 7.6) / 1.5
            cres[k].add_updater(lambda m, tc_=tc_: m.set_value(1.0 + 0.8 * suave((self.tc() - t0 - tc_) / 2.0)))
            self.add(cres[k])
        self.w(r"✓ ‹G|LUZ E MOLÉCULA NO MESMO RITMO: RESSONÂNCIA, DE NOVO›")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("23_E10-3_infravermelho")
