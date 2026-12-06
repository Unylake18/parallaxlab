"""yt_0082 · PB4 = B4-1 solução geral · B4-2 condições iniciais · B4-3 três bancadas · B4-4 parábola · B4-5 molécula (alvos 19–23)."""
from p82 import *  # noqa: F401,F403

COS = r"\cos"


class Formula:
    """Movimento pela fórmula fechada (B4-4: o ponto do plano anda 'pela fórmula')."""

    def __init__(self, f1, f2, nome):
        self.x1, self.x2, self.nome = f1, f2, nome
        self.y0, self.kap, self.trava, self.h = "fórmula", KAP, None, 0.0


def cosw(A, w, sinal="+"):
    return [A, COS, "(", w, "t", "+", sinal, ")"]


class PB4(C82):
    ANTES = TITULOS["B3-4"]

    def corpo(self):
        self.b41()
        self.b42()
        self.b43()
        self.b44()
        self.b45()

    # ═══════════════════ B4-1 · SOLUÇÃO GERAL (alvo 19) ═══════════════════
    def b41(self):
        self.an("B4-1")
        mov, bc = self.bancada(1.0, 0.0, 0.0, nome="B4-1 bancada 6/2")
        self.mov, self.bc = mov, bc
        bc.al.set_value(0.0)
        bc.atualiza()
        self.add(bc)
        pn, cs, cu, lg = self.painel_x(mov)
        self.add(cs, cu)
        self.titulo(TITULOS["B4-1"], rt=0.7, extra=(bc.al.animate.set_value(1.0), *E(pn, ritmo=0.35), *E(lg, ritmo=0.4)))
        self.pena(*bc.rots, ritmo=0.4)
        self.play(*mov.leva(6.0, 2.0, rt=0.8), bc.med.animate.set_value(1.0), run_time=0.8)
        mov.solta(Integ(6.0, 2.0, tmax=60.0, nome="B4-1 caso 6/2"))
        self.pn, self.cs, self.cu, self.lg = pn, cs, cu, lg
        Y = [2.5, 1.75, 1.05, -0.35, -1.05, -2.6]

        # Gatilho 0 (B4-1.1)
        self.b()
        self.esc(L("EQUAÇÕES LINEARES: SOMA DE SOLUÇÕES É SOLUÇÃO", Y[0]))

        # Gatilho 1 (B4-1.2): x₁ = q₁ + q₂ / = A₁cos(ω₁t + φ₁) + A₂cos(ω₂t + φ₂)
        PA = ["=", A1_, COS, "(", w1_, "t", "+", p1_, ")", "+", A2_, COS, "(", w2_, "t", "+", p2_, ")"]
        PB = ["=", A1_, COS, "(", w1_, "t", "+", p1_, ")", "-", A2_, COS, "(", w2_, "t", "+", p2_, ")"]
        self.b()
        a = L([x1_, "=", q1_, "+", q2_], Y[1])
        b = L(PA, Y[2], x=COLX + SUB)
        self.escs(a, b)
        self.degrau("B4-1.2", "x₁ = q₁ + q₂ = A₁cos(ω₁t + φ₁) + A₂cos(ω₂t + φ₂)")

        # Gatilho 2 (B4-1.3)
        self.b()
        c = L([x2_, "=", q1_, "-", q2_], Y[3])
        d = L(PB, Y[4], x=COLX + SUB)
        self.escs(c, d)
        self.degrau("B4-1.3", "x₂ = q₁ − q₂ = A₁cos(ω₁t + φ₁) − A₂cos(ω₂t + φ₂)")

        # Gatilho 3 (B4-1.p1): chaves MODO 1 / MODO 2 presas aos termos de cada sublinha
        self.b()
        chs = VGroup()
        for ln, P in ((b, PA), (d, PB)):
            for ks, nome in ((range(1, 9), "MODO 1"), (range(10, 18), "MODO 2")):
                g = VGroup(*[ln[0][i] for i in I(P, *ks)])
                br = Brace(g, DOWN, buff=0.08, sharpness=2.6).set_color(X)
                t_ = tx(nome, g.get_center()[0], br.get_bottom()[1] - 0.17, size=14, cor=X, minimo=17.0)
                chs.add(VGroup(br, t_))
        self.play(*[GrowFromCenter(c_[0]) for c_ in chs], run_time=0.6)
        self.pena(*[c_[1] for c_ in chs], ritmo=0.45)

        # Gatilho 4 (B4-1.4)
        self.b()
        self.esc(L(["@4 CONSTANTES", r"\leftrightarrow", "@4 CONDIÇÕES INICIAIS"], Y[5]))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("19_B4-1_solucao_geral")
        self._fecha(antes=0.45)
        fica = {id(x) for k in (bc, *bc.rots) for x in k.get_family()}
        sai_ = [m for m in self.snap() if id(m) not in fica]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], bc.med.animate.set_value(0.0), run_time=0.4)
        self.remove(*sai_)
        self.persiste(bc, *bc.rots)
        self.wait(1 / FPS)

    # ═══════════════════ B4-2 · CONDIÇÕES INICIAIS (alvo 20) ═══════════════════
    def b42(self):
        self.an("B4-2")
        mov, bc = self.mov, self.bc
        Y = [2.5, 1.75, 1.0, 0.25, -0.45, -1.2, -1.95]

        # Gatilho 0 (B4-2.p1): volta para aquele instante (6 e 2 cm) e para
        self.b()
        self.titulo(TITULOS["B4-2"], rt=0.7, extra=(*mov.leva(6.0, 2.0, rt=1.0), bc.oy.animate.set_value(1.0)))   # piso da bancada desce para y = 0 só nesta cena
        s1, r1 = seta_x(EQ1, 0.5, 1.75, [("x_{10}", X1), "=", "6" + CM], X1, size=26, w=4.0)
        s2, r2 = seta_x(EQ2, 2 / U_CM, 1.75, [("x_{20}", X2), "=", "2" + CM], X2, size=26, w=4.0)
        self.play(Create(s1), Create(s2), run_time=0.6)
        self.pena(r1, r2, ritmo=0.45)

        # Gatilho 1 (B4-2.1): os números voam das setas
        self.b()
        P1 = [("x_{10}", X1), "=", "6" + CM, r",\ ", ("x_{20}", X2), "=", "2" + CM, "@, SOLTOS DO REPOUSO"]
        l1 = L(P1, Y[0])
        m0 = l1[0]
        PM = P1[:7]
        self.escreve(m0, voos=[(r1, I(PM, 0, 1, 2)), (r2, I(PM, 4, 5, 6))], ritmo=0.8, nota="6 cm e 2 cm das setas")
        self.pena(l1[1], ritmo=0.5)
        self.add(ja_escrita(l1))

        # Gatilho 2 (B4-2.2)
        self.b()
        self.esc(L([q1_, "(0)", "=", "(6+2)/2", "=", "4" + CM], Y[1]))
        self.degrau("B4-2.2", "q₁(0) = (6 + 2)/2 = 4 cm")

        # Gatilho 3 (B4-2.3)
        self.b()
        self.esc(L([q2_, "(0)", "=", "(6-2)/2", "=", "2" + CM], Y[2]))
        self.degrau("B4-2.3", "q₂(0) = (6 − 2)/2 = 2 cm")

        # Gatilho 4 (B4-2.4): duas sublinhas
        self.b()
        a = L(["@DO REPOUSO, COM", q1_, "(0),", r"\ ", q2_, "(0)", ">", "0"], Y[3])
        b = L([r"\Rightarrow", r"\ ", p1_, "=", p2_, "=", "0"], Y[4], x=COLX + SUB)
        self.escs(a, b)
        self.degrau("B4-2.4", "do repouso, q(0) > 0 ⇒ φ₁ = φ₂ = 0")

        # Gatilho 5 (B4-2.5)
        self.b()
        self.esc(L([x1_, "=", "4", COS, "4t", "+", "2", COS, "8t"], Y[5]))
        self.degrau("B4-2.5", "x₁ = 4 cos 4t + 2 cos 8t")

        # Gatilho 6 (B4-2.6)
        self.b()
        self.esc(L([x2_, "=", "4", COS, "4t", "-", "2", COS, "8t"], Y[6]))
        self.degrau("B4-2.6", "x₂ = 4 cos 4t − 2 cos 8t")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("20_B4-2_condicoes_iniciais")
        self.fecha_ancora()

    # ═══════════════════ B4-3 · TRÊS BANCADAS (alvo 21) ═══════════════════
    def b43(self):
        self.an("B4-3")
        linhas = []
        bcs = []
        for piso, x1, x2, nome in ((1.0, 4.0, 4.0, "B4-3 cima modo 1"), (-1.0, 2.0, -2.0, "B4-3 meio modo 2"), (-3.0, 6.0, 2.0, "B4-3 baixo soma")):
            mov, bc = self.bancada(piso, x1, x2, nome=nome, rot=False, eq=False)
            bc.al.set_value(0.0)
            bc.atualiza()
            bcs.append((mov, bc, piso))
        eqs = VGroup(*[tracejado((xe, -3.25), (xe, 2.4), WH, 1.2, 0.45, dash=0.1) for xe in (EQ1, EQ2)])
        setas = VGroup()
        for mov, bc, piso in bcs:
            for xe, cor, f in ((EQ1, X1, mov.d1), (EQ2, X2, mov.d2)):
                # v2: indicador de SENTIDO (comprimento fixo 0,6 u); o número ao lado dá a grandeza
                setas.add(SetaViva(lambda xe=xe, f=f, piso=piso: ((xe, piso + 0.98), (xe + 0.6 * math.tanh(f() / 1.2), piso + 0.98)), cor, w=3.0, ponta=0.14, larg=0.13, minimo=0.05))
        self.add(*[b for _, b, _ in bcs])

        # Gatilho 0 (B4-3.p1): as três bancadas começam juntas
        self.b()
        self.titulo(TITULOS["B4-3"], rt=0.7, extra=(*[b.al.animate.set_value(1.0) for _, b, _ in bcs], *[Create(e) for e in eqs]))
        for (mov, bc, piso), (x1, x2) in zip(bcs, ((4.0, 4.0), (2.0, -2.0), (6.0, 2.0))):
            mov.solta(Integ(x1, x2, tmax=60.0, nome=bc.nome))
        self.add(setas)
        tits = [tx("MODO 1 · 4 cm · EM FASE", -7.0, 1.0 + 1.65, size=15, cor=WH, ha="left"),
                tx("MODO 2 · 2 cm · EM OPOSIÇÃO", -7.0, -1.0 + 1.65, size=15, cor=WH, ha="left"),
                tx("SOMA · A BANCADA DE VERDADE", -7.0, -3.0 + 1.65, size=15, cor=TURQ, ha="left")]
        Y = [2.5, 1.75, 1.0, 0.25]
        cols = [L(["@MODO 1: 4 cm EM FASE,", T1_, r"\approx", r"1{,}57" + SS], Y[0]),
                L(["@MODO 2: 2 cm EM OPOSIÇÃO,", T2_, r"\approx", r"0{,}785" + SS], Y[1]),
                L("SOMA: CADA BLOCO = CIMA + MEIO", Y[2])]
        NUMS = [(r"4" + CM, r"4" + CM), (r"2" + CM, r"-2" + CM), (r"6" + CM, r"2" + CM)]
        leg = tx("SETAS: SÓ O SENTIDO", -7.0, -3.5, size=14, cor=GEO, ha="left", bold=False, minimo=17.0)
        leg._coluna = False
        # "+" e "=" brancos (32 px) no começo do rótulo da linha; o rótulo anda para a direita da largura do sinal (fora da parede)
        sinais = [tx("+", -7.0, -1.0 + 1.65, size=46, cor=WH, ha="left", bold=False), tx("=", -7.0, -3.0 + 1.65, size=46, cor=WH, ha="left", bold=False)]
        for i_, sg_ in enumerate(sinais):
            tits[i_ + 1].shift(RIGHT * (sg_.width + 0.16))
        for i in range(3):
            # Gatilhos 1–3 (B4-3.1 a 3.3): título da bancada + números junto das setas + linha da coluna (+ e = com a linha de baixo)
            self.b()
            piso = bcs[i][2]
            rn = []
            for xe, s_ in zip((EQ1, EQ2), NUMS[i]):
                r_ = Fm([s_], size=22, caneta=True)
                r_._coluna = False
                poe_em(r_, xe, piso + 1.28 - 0.09, "center")
                rn.append(r_)
            self.pena(tits[i], *rn, *([sinais[i - 1]] if i > 0 else []), *([leg] if i == 0 else []), ritmo=0.4)
            self.esc(cols[i])

        # Gatilho 4 (B4-3.4)
        self.b()
        self.esc(L([x1_, "@VAI DE −3 A 6 cm;", x2_, "@, DE −6 A 3 cm"], Y[3]))
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("21_B4-3_tres_bancadas")
        self.fecha_ancora()

    # ═══════════════════ B4-4 · PARÁBOLA (alvo 22) ═══════════════════
    def b44(self):
        self.an("B4-4")
        CX, CY, UC = -4.0, -1.0, 3.0
        mov = Mov(self)
        pl, dg = plano(CX, CY, 2.3, UC, [3, 6], "1 u = 3 cm")
        Y = [2.5, 1.75, 1.0, 0.3, -0.45, -1.15, -1.85]

        # Gatilho 0 (B4-4.p1): o ponto anda pela fórmula e deixa o rastro (arco de parábola); duas setas vivas
        self.b()
        self.titulo(TITULOS["B4-4"], rt=0.7, extra=(*E(pl, ritmo=0.3), *[Create(d) for d in dg]))
        f1 = lambda t: 4 * np.cos(4 * np.asarray(t)) + 2 * np.cos(8 * np.asarray(t))
        f2 = lambda t: 4 * np.cos(4 * np.asarray(t)) - 2 * np.cos(8 * np.asarray(t))
        mov.solta(Formula(f1, f2, "B4-4 fórmula q₁ = 4cos4t, q₂ = 2cos8t"))
        tr = trilha(mov, CX, CY, UC, cor=X, w=3.2, op=0.9)
        dot, rc = ponto_plano(mov, CX, CY, UC, rastro=0.0)
        q1f = lambda: (mov.d1() + mov.d2()) / 2
        sa = SetaViva(lambda: ((CX, CY), (CX + q1f() / UC, CY + q1f() / UC)), X, w=3.4, ponta=0.17, larg=0.15)
        sb = SetaTracejada(lambda: ((CX + q1f() / UC, CY + q1f() / UC), (CX + mov.d1() / UC, CY + mov.d2() / UC)), X)
        self.add(tr, sa, sb, dot)

        # Gatilho 1 (B4-4.1)
        self.b()
        r1 = linha([q1_, r"(1,\ 1)"], size=24, caneta=True)
        r2 = linha([q2_, r"(1,\ -1)"], size=24, caneta=True)
        for r_ in (r1, r2):
            r_._coluna = False
        # v3: cada rótulo fica ≥ 0,17 u (20 px) de qualquer seta, do ponto branco, da curva e do outro rótulo, do lado de fora do
        # ângulo das setas (procura numérica por quadro, com histerese); some (opacidade) quando as duas setas ficam < 1 u
        pronto = {"ok": False}
        estado = {"r1": None, "r2": None, "op": 1.0}
        ANGS = [math.radians(a) for a in range(0, 360, 20)]
        RADS = [0.34, 0.44, 0.56, 0.70, 0.88, 1.10]
        MARG = 0.22

        def cena_pts():
            tau = max(mov.tau(), 0.0)
            ts = np.linspace(0.0, tau, 90) if tau > 0 else np.zeros(1)
            cur = np.stack([CX + mov.f1(ts) / UC, CY + mov.f2(ts) / UC], 1)
            q1 = q1f()
            A = np.array([CX + q1 / UC, CY + q1 / UC])
            D = np.array([CX + mov.d1() / UC, CY + mov.d2() / UC])
            O = np.array([CX, CY])
            k = np.linspace(0, 1, 13)[:, None]
            ee = np.linspace(-2.3, 2.3, 24)[:, None]
            eixos = np.vstack([O + ee * np.array([1.0, 0.0]), O + ee * np.array([0.0, 1.0]), O + ee * np.array([1.0, 1.0]) / 1.414, O + ee * np.array([1.0, -1.0]) / 1.414])
            return np.vstack([cur, O + (A - O) * k, A + (D - A) * k, eixos]), A, D

        def folga(c, w_, h_, pts):
            dx = np.maximum(np.abs(pts[:, 0][None, :] - c[:, 0][:, None]) - w_ / 2, 0)
            dy = np.maximum(np.abs(pts[:, 1][None, :] - c[:, 1][:, None]) - h_ / 2, 0)
            return np.hypot(dx, dy).min(1)

        def escolhe(chave, P, u0, w_, h_, pts):
            a0 = math.atan2(u0[1], u0[0])
            cand, custo = [], []
            for ia, a in enumerate(ANGS):
                da = abs((a - a0 + math.pi) % (2 * math.pi) - math.pi)
                for ir, r in enumerate(RADS):
                    cand.append((P[0] + r * math.cos(a), P[1] + r * math.sin(a)))
                    custo.append(r + 0.5 * da)
            cand = np.array(cand)
            custo = np.array(custo)
            fo = folga(cand, w_, h_, pts)
            ant = estado[chave]
            if ant is not None:
                c_ant = np.array(P) + ant
                if folga(c_ant[None, :], w_, h_, pts)[0] >= MARG - 0.02 and c_ant[1] - h_ / 2 >= -3.45 and c_ant[1] + h_ / 2 <= 3.4 and c_ant[0] - w_ / 2 >= -6.85:
                    return c_ant
                custo = custo + 1.2 * np.hypot(*(cand - c_ant).T)
            dentro = (cand[:, 1] - h_ / 2 >= -3.45) & (cand[:, 1] + h_ / 2 <= 3.4) & (cand[:, 0] - w_ / 2 >= -6.85)
            fo = np.where(dentro, fo, -1.0)
            custo = np.where(dentro, custo, 1e6)
            ok = fo >= MARG
            if ok.any():
                k = np.where(ok, custo, 1e9).argmin()
            else:
                k = fo.argmax()
            estado[chave] = cand[k] - np.array(P)
            return cand[k]

        def segue_rotulos(m_, dt=0):
            pts, A, D = cena_pts()
            w1, h1 = r1.width, r1.height
            w2, h2 = r2.width, r2.height
            q1v = q1f()
            s1 = 1.0 if q1v >= 0 else -1.0
            u1 = np.array([s1, s1]) / math.sqrt(2)
            c1 = escolhe("r1", A, u1, w1, h1, pts)
            # o outro rótulo entra como obstáculo (contorno do retângulo)
            xs_ = np.linspace(c1[0] - w1 / 2, c1[0] + w1 / 2, 9)
            ys_ = np.linspace(c1[1] - h1 / 2, c1[1] + h1 / 2, 3)
            borda = np.array([(x, y) for x in xs_ for y in ys_])
            v = D - A
            nv = np.hypot(*v)
            u2 = v / nv if nv > 1e-6 else np.array([1.0, -1.0]) / math.sqrt(2)
            c2 = escolhe("r2", D, u2, w2, h2, np.vstack([pts, borda]))
            if pronto["ok"] and getattr(self, "_em_play", False):
                f1_ = folga(np.array([c1]), w1, h1, pts)[0]
                f2_ = folga(np.array([c2]), w2, h2, np.vstack([pts, borda]))[0]
                if estado["op"] > 0.6:
                    estado["min"] = min(estado.get("min", 9.0), f1_, f2_)
                    estado["baixo"] = estado.get("baixo", 0) + (1 if min(f1_, f2_) < 0.1 else 0)
                    estado["quadros"] = estado.get("quadros", 0) + 1
                    if min(f1_, f2_) < 0.1 and estado["baixo"] <= 6:
                        print(f"[b44-baixo] t={self.t:.2f} f1={f1_:.3f} f2={f2_:.3f} q1={q1v:.2f} r1={tuple(np.round(c1,2))} r2={tuple(np.round(c2,2))} A={tuple(np.round(A,2))} D={tuple(np.round(D,2))}", flush=True)
            for r_, c in ((r1, c1), (r2, c2)):
                r_.shift(RIGHT * (c[0] - r_.get_center()[0]) + UP * (c[1] - r_.get_center()[1]))
            if pronto["ok"]:
                L1 = abs(q1v) * math.sqrt(2) / UC
                L2 = abs(q1f() - mov.d1()) * math.sqrt(2) / UC if False else abs((mov.d1() - mov.d2()) / 2) * math.sqrt(2) / UC
                # histerese: some quando as duas setas ficam < 1,3 u; volta quando alguma passa de 1,5 u
                vis_ = estado.get("vis", 1)
                if vis_ and max(L1, L2) < 1.3:
                    vis_ = 0
                elif (not vis_) and max(L1, L2) >= 1.5:
                    vis_ = 1
                estado["vis"] = vis_
                alvo_op = float(vis_)
                estado["op"] += (alvo_op - estado["op"]) * min(1.0, dt * 14.0 if dt else 1.0)
                for r_ in (r1, r2):
                    r_.set_opacity(estado["op"])

        _dummy = VGroup()
        _dummy.add_updater(segue_rotulos)
        self.add(_dummy)
        segue_rotulos(_dummy)
        self.pena(r1, r2, ritmo=0.45)
        pronto["ok"] = True
        self.esc(L(["(", x1_, ",", x2_, ")", "=", q1_, r"\,(1,\ 1)", "+", q2_, r"\,(1,\ -1)"], Y[0]))

        # Gatilho 2 (B4-4.2)
        self.b()
        self.esc(L([q1_, "=", "4", COS, "4t", r";\quad", q2_, "=", "2", COS, "8t"], Y[1]))
        self.degrau("B4-4.2", "q₁ = 4 cos 4t; q₂ = 2 cos 8t")

        # Gatilho 3 (B4-4.3): duas sublinhas
        self.b()
        a = L([COS, "8t", "=", "2", r"\cos^2", "4t", "-", "1"], Y[2])
        b = L([r"\Rightarrow", r"\ ", q2_, "=", "2", "(", "2", r"\cos^2", "4t", "-", "1", ")"], Y[3])
        self.escs(a, b)
        self.degrau("B4-4.3", "cos 8t = 2cos² 4t − 1 ⇒ q₂ = 2(2cos² 4t − 1)")

        # Gatilho 4 (B4-4.4): três sublinhas
        self.b()
        c = L([COS, "4t", "=", q1_, "/", "4"], Y[4])
        d = L([r"\Rightarrow", r"\ ", q2_, "=", "2", "(", "2", "(", q1_, "/", "4", ")", "^2", "-", "1", ")"], Y[5])
        e = L(["=", ("q_1^2", X), "/", "4", "-", "2", "@: PARÁBOLA"], Y[6], x=COLX + SUB)
        self.escs(c, d, e)
        self.degrau("B4-4.4", "cos 4t = q₁/4 ⇒ q₂ = 2(2(q₁/4)² − 1) = q₁²/4 − 2")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("22_B4-4_parabola")
        print(f"[b44-folga] menor folga rótulo x (seta, ponto, curva, outro rótulo) = {estado.get('min', 9.0):.3f} u = {estado.get('min', 9.0) * 120:.1f} px a 1080p (limite 12 px)", flush=True)
        print(f"[b44-folga-n] quadros visíveis {estado.get('quadros', 0)}; abaixo de 0,1 u: {estado.get('baixo', 0)}", flush=True)
        _dummy.clear_updaters()
        self.remove(_dummy)
        self.fecha_ancora()

    # ═══════════════════ B4-5 · MOLÉCULA (alvo 23) ═══════════════════
    def b45(self):
        self.an("B4-5")
        Y = [2.25, 1.5, 0.75, 0.0, -0.75, -1.5, -2.25]
        YM = -1.0                       # linha dos átomos (centro da molécula em y = −1: metade de baixo)
        vib = ValueTracker(0.0)        # amplitude da vibração em oposição (u)
        modo = ValueTracker(0.0)       # 0 = translação, 1 = vibração (setas de 1,0 u)
        ag = ValueTracker(0.0)         # crescimento das setas
        t0v = {"t": None}
        t_ini = self.tc()
        # v2: sem parada inicial: a molécula já anda no 1º quadro (1 u em ≈ 6 s, ida e volta suave) e pára, no centro, no gatilho da vibração
        tp = max(6.0, self.tb(4) - self.t)
        ncic = max(1, round(tp / 10.0))
        Tcic = tp / ncic

        AMP = 1.2                      # ida e volta de 1,2 u (144 px a 1080p)

        def des():
            u = self.tc() - t_ini
            return 0.0 if u >= tp else AMP * 0.5 * (1.0 - math.cos(2 * math.pi * u / Tcic))

        def dirT():
            # sentido da translação (as setas seguem a velocidade: ida → direita, volta → esquerda)
            u = self.tc() - t_ini
            return 1.0 if u >= tp else math.tanh(2.5 * math.sin(2 * math.pi * u / Tcic))

        def cph():
            return 0.0 if t0v["t"] is None else math.cos(2 * math.pi * 1.0 * (self.tc() - t0v["t"]))

        def dv():
            return vib.get_value() * cph()

        xa = lambda: -5.0 + des() + dv()
        xb = lambda: -2.0 + des() - dv()
        RAT = 0.55
        mol = Mola(n=8, amp=0.15, w=2.6, cor=KM)
        mol.add_updater(lambda m: m.desenha(xa() + RAT, xb() - RAT, YM, cor=KM))
        mol.update()
        at = VGroup()
        for f in (xa, xb):
            c = Circle(radius=RAT).set_fill(BLOCO, 1).set_stroke(MAS, 2.6)
            t_ = tx("Ar", 0, 0, size=22, cor=WH, minimo=20.5)
            t_.move_to(c.get_center())
            g = VGroup(c, t_)
            # updaters em cada peça (o grupo não é filho direto da cena: as animações de entrada adicionam c e o texto)
            for pc_ in (c, t_):
                pc_.add_updater(lambda m, f=f: m.move_to(P3(f(), YM)))
            c.update()
            t_.update()
            at.add(g)
        sl = selo_em(-3.5)
        kl = linha([K_, "@: LIGAÇÃO"], size=26, tsize=15.6)
        poe_em(kl, -3.5, YM + 1.15 - 0.09, "center")
        kl._coluna = False
        fe = tx("FORA DE ESCALA", -3.5, YM - 1.65, size=14, cor=GEO, minimo=17.0)
        self.add(mol)
        self.titulo(TITULOS["B4-5"], rt=0.7, extra=(Create(mol), *[DrawBorderThenFill(a[0]) for a in at]))
        self.pena(*[a[1] for a in at], ritmo=0.4)
        self.play(*E(sl, ritmo=0.3), run_time=0.8)
        self.ponte_log("selo O QUE O ENSINO MÉDIO NÃO MOSTRA (B4-5)")
        self.pena(kl, ritmo=0.45)
        kl.add_updater(lambda m: m.shift(RIGHT * (-3.5 + des() - m.get_center()[0])))

        # Gatilho 0 (B4-5.1)
        self.b()
        self.esc(L(["@SEM PAREDES:", k_, "=", "0"], Y[0]))

        # Gatilho 1 (B4-5.p1): modo em fase = translação; setas de 1,0 u (↠ ↠, mesmo comprimento) nos dois átomos
        self.b()
        yA = YM - 0.95
        sa_ = SetaViva(lambda: ((xa(), yA), (xa() + ag.get_value() * ((1 - modo.get_value()) * dirT() + modo.get_value() * cph()), yA)), X1, w=3.2, ponta=0.17, larg=0.15, minimo=0.04)
        sb_ = SetaViva(lambda: ((xb(), yA), (xb() + ag.get_value() * ((1 - modo.get_value()) * dirT() - modo.get_value() * cph()), yA)), X2, w=3.2, ponta=0.17, larg=0.15, minimo=0.04)
        self.add(sa_, sb_)
        self.play(ag.animate.set_value(1.0), *E(fe, ritmo=0.4), run_time=1.0)

        # Gatilho 2 (B4-5.2)
        self.b()
        self.esc(L([w1_, "=", "0", "@: A MOLÉCULA ANDA INTEIRA"], Y[1]))

        # Gatilho 3 (B4-5.3)
        self.b()
        self.esc(L([w2_, "=", RQ("2", K_, "/", m_)], Y[2]))
        self.degrau("B4-5.3", "k = 0 em ω₂ = √((k + 2κ)/m) ⇒ ω₂ = √(2κ/m)")

        # Gatilho 4 (B4-5.p2): a translação pára (centro parado) e começa a vibração em oposição (setas ← → de 1,0 u alternando)
        self.b()
        cen = VGroup(tracejado((-3.5, YM - 0.55), (-3.5, YM + 0.55), WH, 1.4, 0.85, dash=0.08), Circle(radius=0.06).set_fill(WH, 1).set_stroke(WH, 0).move_to(P3(-3.5, YM)))
        t0v["t"] = self.tc()
        self.play(vib.animate.set_value(0.35), modo.animate.set_value(1.0), Create(cen[0]), GrowFromCenter(cen[1]), run_time=1.0)

        # Gatilho 5 (B4-5.4)
        self.b()
        self.esc(L([r"\mathrm{Ar}_2", r":\ ", K_, r"\approx", r"0{,}83" + NM, r",\ ", m_, r"\approx", r"6{,}6\times 10^{-26}" + KG], Y[3]))

        # Gatilho 6 (B4-5.5)
        self.b()
        self.esc(L([("f", VEL), "=", w2_, "/", r"2\pi", r"\approx", r"8{,}0\times 10^{11}" + HZ], Y[4]))
        self.degrau("B4-5.5", "f = ω₂/2π ≈ 8,0 × 10¹¹ Hz")

        # Gatilho 7 (B4-5.6): duas sublinhas
        self.b()
        a = L(["@UM ÁTOMO PRESO:", ("f_p", VEL), "=", RQ(K_, "/", m_), "/", r"2\pi", r"\approx", r"5{,}6\times 10^{11}" + HZ], Y[5])
        b = L([("f", VEL), "=", RQ("2"), r"\cdot", ("f_p", VEL)], Y[6])
        self.escs(a, b)
        self.degrau("B4-5.6", "f_p = √(κ/m)/2π ≈ 5,6 × 10¹¹ Hz; f = √2 · f_p")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("23_B4-5_molecula")
        self.fecha_ancora()
