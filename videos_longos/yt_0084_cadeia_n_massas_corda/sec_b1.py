"""yt_0084 · PB1 = B1-1 as equações em forma de matriz · B1-2 o que é um modo · B1-3 o determinante escolhe as
frequências · B1-4 o determinante entrega os padrões (alvos 06–10). Bancada do T1 viva (soma exata dos modos, 12 cm/u)
e plano de configuração com a seta verde a = −M⁻¹K x."""
from p84 import *  # noqa: F401,F403
from p84 import _nglifos  # noqa: F401

D11 = np.array([1.0, 1.0]) / math.sqrt(2)
D1M = np.array([1.0, -1.0]) / math.sqrt(2)
WR = 2 * math.pi * 0.25          # P gira a 0,25 volta/s


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


def mov_t1(A1=3.0, A2=3.0):
    """x = (x₁, x₂)/4 u (1 u = 4 cm) da solução exata x₁ = A₁ cos 4t + A₂ cos 8t, x₂ = A₁ cos 4t − A₂ cos 8t."""
    return lambda t: ((A1 * math.cos(W1T * t) + A2 * math.cos(W2T * t)) / 4.0,
                      (A1 * math.cos(W1T * t) - A2 * math.cos(W2T * t)) / 4.0)


def gira(th0):
    return lambda t: (1.2 * math.cos(th0 + WR * t), 1.2 * math.sin(th0 + WR * t))


def vai(tha, thb, rt):
    return lambda t: (1.2 * math.cos(tha + (thb - tha) * suave(t / rt)), 1.2 * math.sin(tha + (thb - tha) * suave(t / rt)))


def modo_diag(d, w, A=1.2):
    return lambda t: (A * d[0] * math.cos(w * t), A * d[1] * math.cos(w * t))


class PB1(C84):
    ANTES = None

    def corpo(self):
        self.gd = guardados()
        ja_escrita(self.gd)
        self.add(self.gd)
        self.persiste(self.gd)
        self.b11()
        self.b12()
        self.b13()
        self.b14()

    # ═══════════════════ B1-1 · AS EQUAÇÕES EM FORMA DE MATRIZ (alvo 06) ═══════════════════
    def b11(self):
        self.an("B1-1")
        mov, bc = bancadaT1(self, piso=1.0, nome="B1-1 bancada viva")
        bc.al.set_value(0.0)
        bc.atualiza()
        self.add(bc)
        mov.solta(ExatoT1(3.0, 3.0, "B1-1 x1 = 6 cm, x2 = 0 (soma exata dos modos)"))
        # painel x₁(t), x₂(t) traçado por cursor (1 u = 12 cm; o cursor anda com a bancada, 1 u = 2 s, rola)
        pn = PainelT(-7.0, -2.2, 0.8, cmu=12.0, st=0.5, L_=6.0, roty=None, marcas=())
        tauB = mov.tau
        cx1 = pn.curva(mov.f1, tauB, X1, w=3.0, n=520)
        cx2 = pn.curva(mov.f2, tauB, X2, w=3.0, n=520)
        cuB = pn.cursor(tauB, h=0.8)
        rx1 = rot([x1_], -7.42, -1.55, size=26)
        rx2 = rot([x2_], -7.42, -2.85, size=26)
        for r_ in (rx1, rx2, *pn.eixos[-1:]):
            r_._coluna = False
        self.add(cx1, cx2, cuB)
        self.titulo(TITULOS["B1-1"], rt=0.6, extra=(bc.al.animate(run_time=0.8).set_value(1.0), *E(pn, ritmo=0.3)))
        self.pena(*bc.rots, rx1, rx2, ritmo=0.35)
        self.palco("B1-1 bancada + x(t)", self.t, self.t, 999.0, 999.0)

        # Gatilho 0 (B1-1.1): setas finas das duas forças no bloco 1; os rótulos voam para a coluna
        self.b()
        EF = 1.4      # u por N
        s_k = SetaViva(lambda: ((bc.xb1(), 0.62), (bc.xb1() - EF * KPAR * mov.d1() / 100.0, 0.62)), FC, w=2.8, ponta=0.17, larg=0.14)
        s_c = SetaViva(lambda: ((bc.xb1(), 0.05), (bc.xb1() - EF * KAP * (mov.d1() - mov.d2()) / 100.0, 0.05)), FC, w=2.8, ponta=0.17, larg=0.14)
        rk = Fm([("-k\\,", FC), ("x_1", X1)], size=26, caneta=False)
        rc = Fm([("-", FC), (r"\kappa", KM), ("(", FC), ("x_1", X1), ("-", FC), ("x_2", X2), (")", FC)], size=26, caneta=False)
        rk.add_updater(lambda m: m.move_to(P3(bc.xb1(), 0.36)))
        rc.add_updater(lambda m: m.move_to(P3(bc.xb1(), -0.22)))
        rk.update(); rc.update()
        for r_ in (rk, rc):
            r_._coluna = False
        self.add(s_k, s_c)
        self.pena(rk, rc, ritmo=0.4)
        l1 = Lc([m_, (r"\ddot x_1", ACC), "=-", k_, x1_, "-", K_, "(", x1_, "-", x2_, ")"], 2.5)
        self.voaA(l1, [rk, rc], nota="k, κ e os x das molas")
        self.degrau("B1-1.1", "m ẍ₁ = −k x₁ − κ(x₁ − x₂)")
        # Gatilho 1 (B1-1.2)
        self.b()
        l2 = Lc([m_, (r"\ddot x_2", ACC), "=-", k_, x2_, "-", K_, "(", x2_, "-", x1_, ")"], 1.8)
        self.esc(l2)
        self.degrau("B1-1.2", "m ẍ₂ = −k x₂ − κ(x₂ − x₁)")
        # Gatilho 2 (B1-1.3): glyph map (abre o parêntese e junta), duas sublinhas
        self.b()
        l3 = Lc([m_, (r"\ddot x_1", ACC), "=-(", k_, "+", K_, r")\,", x1_, "+", K_, x2_], 1.1)
        l4 = Lc([m_, (r"\ddot x_2", ACC), "=", K_, x1_, "-(", k_, "+", K_, r")\,", x2_], 0.5)
        self.gmA("B1-1.3a abre e junta", l1, l3, rt=1.2, copia=True)
        self.gmA("B1-1.3b abre e junta", l2, l4, rt=1.2, copia=True)
        self.degrau("B1-1.3", "m ẍ₁ = −(k + κ)x₁ + κx₂ · m ẍ₂ = κx₁ − (k + κ)x₂")
        # Gatilho 3 (B1-1.4): M ẍ = −K x e as duas matrizes (entradas da K voam das duas linhas)
        self.b()
        l5 = Lc([MM, (r"\ddot{\mathbf{x}}", ACC), "=-", KK, xx], -0.25)
        mM = fila([Fm([MM, "="], caneta=False), Mtx([["m", "0"], ["0", "m"]], cores=[[MAS, WH], [WH, MAS]], hb=0.7)], -1.62, tex="M = [[m, 0], [0, m]]")
        mK = fila([Fm([KK, "="], caneta=False), Mtx([[r"k+\kappa", r"-\kappa"], [r"-\kappa", r"k+\kappa"]], cores=[[KM, KM], [KM, KM]], hb=1.25)],
                  -1.62, x=3.35, tex="K = [[k+κ, −κ], [−κ, k+κ]]")
        r = self.ritmo_ate(l5, mM, mK, extra_t=2.0)
        self.pena(l5, ritmo=r)
        self.pena(mM, ritmo=r)
        vx = fila([Fm([xx, "="], caneta=False), Mtx([["x_1"], ["x_2"]], cores=[[X1], [X2]], hb=0.5)], -0.3, x=4.3, tex="x = [x1; x2]")
        self.pena(vx, ritmo=r)
        n0 = len(glifos(mK[0]))
        self.voaA(mK, [l3, l4], ritmo=r, nota="entradas da K das duas linhas", faixa=(n0, len(glifos(mK))))
        self.degrau("B1-1.4", "M ẍ = −K x; M = [[m, 0], [0, m]], K = [[k + κ, −κ], [−κ, k + κ]]")
        # Gatilho 4 (B1-1.5): K numérica, N/m fora do colchete
        self.b()
        kN = fila([Fm([KK, "="], caneta=False), Mtx([["20", "-12"], ["-12", "20"]], hb=0.85), Fm([r"\mathrm{N/m}"], caneta=False)],
                  -2.94, tex="K = [[20, −12], [−12, 20]] N/m")
        self.esc(kN)
        self.degrau("B1-1.5", "K = [[20, −12], [−12, 20]] N/m")
        # Gatilho 5 (B1-1.p1): solta só a primeira massa
        self.b()
        self.play(*mov.leva(6.0, 0.0, rt=0.8), run_time=0.8)
        self.wait(0.4)
        mov.solta(ExatoT1(3.0, 3.0, "B1-1.p1 recomeça: x1 = 6 cm, x2 = 0"))
        self.degrau("B1-1.p1", "a bancada recomeça com x₁ = 6 cm, x₂ = 0 (mistura dos dois modos)")
        self.fim_ancora("06_B1-1_matriz", keep=(self.gd,))

    # ═══════════════════ B1-2 · O QUE É UM MODO (alvos 07–08) ═══════════════════
    def b12(self):
        self.an("B1-2")
        ctl = PCtl(self)
        ctl.poe(mov_t1(3.0, 3.0))
        self.ctl = ctl
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} B1-2 P = configuração da bancada (x1 = 6, x2 = 0, exata)")
        bc = Banc(self, 1.6, lambda: 4.0 * ctl()[0], lambda: 4.0 * ctl()[1], ox=-1.4, s=0.8, rot=True, num=False,
                  nome="B1-2 bancada (escala 0,8)", meio="fraca", kw=1.7)
        pl = PlanoCfg(self, ctl)
        self.pl, self.bcr = pl, bc
        for x in (bc,):
            x.al.set_value(0.0)
            x.atualiza()
        self.add(bc)
        self.titulo(TITULOS["B1-2"], rt=0.6, extra=(bc.al.animate(run_time=0.8).set_value(1.0), *E(pl.eixos, pl.guia, pl.dg, ritmo=0.3)))
        self.add(pl)
        self.pena(pl.rx1, pl.rx2, *bc.rots, ritmo=0.3)
        self.palco("B1-2 plano de configuração", self.t, self.t, 0, 0)

        # Gatilho 0 (B1-2.1)
        self.b()
        self.esc(Lc([(r"\mathbf{x}(t)", X), "=", vv, r"\cos", (r"\omega t", VEL)], 2.5))
        self.degrau("B1-2.1", "x(t) = v cos ωt")
        # Gatilho 1 (B1-2.2)
        self.b()
        l2 = Lc([(r"\ddot{\mathbf{x}}", ACC), "=-", w2_, vv, r"\cos", (r"\omega t", VEL)], 1.75)
        self.esc(l2)
        self.degrau("B1-2.2", "ẍ = −ω² v cos ωt")
        # Gatilho 2 (B1-2.3): na equação; o cos ωt riscado dos dois lados (glyph map)
        self.b()
        pa = ["-", w2_, MM, vv, r"\cos", (r"\omega t", VEL), "=-", KK, vv, r"\cos", (r"\omega t", VEL)]
        la = Lc(pa, 1.0)
        self.pena(la, ritmo=0.42)
        rs = VGroup(risco(la, ii(pa, 4) + ii(pa, 5)), risco(la, ii(pa, 9) + ii(pa, 10)))
        self.play(*[Create(r_) for r_ in rs], run_time=0.4)
        lb = Lc(["-", w2_, MM, vv, "=-", KK, vv], 1.0)
        self.play(FadeOut(rs), run_time=0.2)
        self.remove(rs)
        self.gmA("B1-2.3 corta cos ωt", la, lb, rt=0.8)
        self.degrau("B1-2.3", "−ω² M v cos ωt = −K v cos ωt → −ω² M v = −K v")
        # Gatilho 3 (B1-2.4): K v = ω² M v, moldura e AUTOVETOR
        self.b()
        l4 = Lc([KK, vv, "=", w2_, MM, vv], 0.25)
        self.esc(l4, reserva=3.0)
        mol = moldura(COLX - 0.15, 0.25 - 0.38, l4.get_right()[0] + 0.25, 0.25 + 0.42, TURQ)
        av = tx("AUTOVETOR", (COLX - 0.15 + l4.get_right()[0] + 0.25) / 2, -0.55, size=19, cor=TURQ)
        av._coluna = False
        self.play(Create(mol), run_time=0.6)
        self.pena(av, ritmo=0.4)
        self.l24, self.mol24 = l4, mol
        self.degrau("B1-2.4", "K v = ω² M v (autovetor; ω² autovalor)")

        # Gatilho 4 (B1-2.p1): gira o ponto (0,25 volta/s); a bancada mostra cada foto
        self.b()
        th0 = math.radians(20.0) - WR * 2.6
        ctl.poe(gira(th0), rt=0.6)
        self.ate_t(self.t + 2.6)
        self.marca("07_B1-2_aceleracao_torta")
        # Gatilho 5 (B1-2.p2): para em (1, 1), depois em (1, −1); as diagonais acendem
        self.b()
        thn = th0 + WR * ctl.tau()
        alvo = math.radians(45.0)
        while alvo < thn:
            alvo += 2 * math.pi
        rt = max(0.6, (alvo - thn) / WR * 0.6)
        ctl.poe(vai(thn, alvo, rt))
        self.wait(rt)
        l11 = rot([(r"(1,\,1)", X)], OXP + 1.45, OYP + 1.42, size=26, ha="left")
        l1m = rot([(r"(1,\,-1)", X)], OXP + 1.45, OYP - 1.5, size=26, ha="left")
        for r_ in (l11, l1m):
            r_._coluna = False
        self.play(pl.d11.animate.set_value(1.0), run_time=0.4)
        self.pena(l11, ritmo=0.35)
        ctl.poe(modo_diag(D11, W1T))
        self.wait(2 * math.pi / W1T * 2)
        ctl.poe(vai(math.radians(45.0), math.radians(-45.0), 1.0))
        self.wait(1.0)
        self.play(pl.d1m.animate.set_value(1.0), run_time=0.4)
        self.pena(l1m, ritmo=0.35)
        ctl.poe(modo_diag(D1M, W2T))
        self.degrau("B1-2.p2", "P para em (1, 1) e em (1, −1); diagonais acesas; P anda no modo da diagonal")
        Tm = 2 * math.pi / W2T
        k = math.floor((self.alvo / FPS - 1.0 - self.t) / Tm)
        self.ate_t(self.t + k * Tm)
        self.marca("08_B1-2_diagonal")
        self.play(pl.d11.animate.set_value(0.0), FadeOut(l11), FadeOut(l1m), FadeOut(av), FadeOut(mol), run_time=0.4)
        self.remove(l11, l1m, av, mol)
        self._fecha(antes=0.45)
        sai_ = [m for m in self.snap() if m not in (pl, l4, self.gd, self.bcr, *self.bcr.rots)]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.persiste(pl, l4, self.bcr, *self.bcr.rots)
        self.wait(1 / FPS)

    # ═══════════════════ B1-3 · O DETERMINANTE ESCOLHE AS FREQUÊNCIAS (alvo 09) ═══════════════════
    def b13(self):
        self.an("B1-3")
        top = self.l24
        top2 = Fm([KK, vv, "=", w2_, MM, vv], size=22, caneta=False)
        top2.move_to(P3(3.4, 3.05))
        ja_escrita(top2)
        self.titulo(TITULOS["B1-3"], rt=0.6, extra=(Transform(top, top2),))
        self.remove(top)
        self.add(top2)
        top2._coluna = False

        # Gatilho 0 (B1-3.1): (K − ω²M) v = 0 (os termos voam da condição)
        self.b()
        l1 = Lc(["(", KK, "-", w2_, MM, ")", vv, "=0"], 2.5)
        self.voaA(l1, [top2], nota="K, ω², M, v da condição")
        self.degrau("B1-3.1", "(K − ω²M) v = 0")
        # Gatilho 1 (B1-3.2)
        self.b()
        self.esc(Lc([r"\det(", KK, "-", w2_, MM, ")=0"], 1.75))
        self.degrau("B1-3.2", "det(K − ω²M) = 0")
        # Gatilho 2 (B1-3.3): o determinante com os números
        self.b()
        e20 = r"20-0{,}5\,\omega^2"
        dt = Mtx([[e20, "-12"], ["-12", e20]], br="|", hb=2.0)
        for e in (dt.get_entries()[0], dt.get_entries()[3]):
            for g in e[0][-2:]:
                g.set_fill(VEL, 1)
        f3 = fila([dt, Fm(["=0"], caneta=False)], 0.72, tex="|20 − 0,5ω²  −12; −12  20 − 0,5ω²| = 0")
        self.esc(f3)
        self.degrau("B1-3.3", "|20 − 0,5ω²  −12; −12  20 − 0,5ω²| = 0")
        # Gatilho 3 (B1-3.4)
        self.b()
        self.esc(Lc([r"(20-0{,}5", w2_, ")^2-144=0"], -0.45))
        self.degrau("B1-3.4", "(20 − 0,5ω²)² − 144 = 0")
        # Gatilho 4 (B1-3.5): duas sublinhas (isola 0,5ω² antes de dividir)
        self.b()
        self.escs(Lc([r"20-0{,}5", w2_, r"=\pm 12"], -1.13),
                  Lc([r"0{,}5", w2_, r"=8\quad", ("@ou", GEO), r"\quad 0{,}5", w2_, "=32"], -1.81))
        self.degrau("B1-3.5", "20 − 0,5ω² = ±12 → 0,5ω² = 8 ou 32")
        # Gatilho 5 (B1-3.6): as duas frequências; os rótulos guardados ganham ✓
        self.b()
        self.escs(Lc([w2_, r"=16\ \Rightarrow\ ", w_, "=4{,}0" + RADS], -2.49),
                  Lc([w2_, r"=64\ \Rightarrow\ ", w_, "=8{,}0" + RADS], -3.17), reserva=1.6)
        gd = self.gd
        ps = gd._pares
        chks = VGroup()
        for k in (1, 4):
            xr = max(gd[0][i].get_right()[0] for i in ii(ps, k, size=24))
            chks.add(check_vec(xr + 0.24, -3.27, s=0.2, cor=TURQ, w=3.2))
        self.play(*[Create(c_) for c_ in chks], run_time=0.6)
        self.ponte_log("✓ turquesa em ω₁ = 4,0 e ω₂ = 8,0 (rótulos guardados do A1)")
        self.degrau("B1-3.6", "ω² = 16 → ω = 4,0 rad/s · ω² = 64 → ω = 8,0 rad/s")
        self.fim_ancora("09_B1-3_determinante", keep=(self.pl, self.bcr, *self.bcr.rots))

    # ═══════════════════ B1-4 · O DETERMINANTE ENTREGA OS PADRÕES (alvo 10) ═══════════════════
    def b14(self):
        self.an("B1-4")
        ctl, pl = self.ctl, self.pl
        self.titulo(TITULOS["B1-4"], rt=0.6)
        l11 = rot([(r"(1,\,1)", X)], OXP + 1.45, OYP + 1.42, size=26, ha="left")
        l1m = rot([(r"(1,\,-1)", X)], OXP + 1.45, OYP - 1.5, size=26, ha="left")
        for r_ in (l11, l1m):
            r_._coluna = False

        # Gatilho 0 (B1-4.1)
        self.b()
        f1 = fila([Fm([w2_, "=16:"], caneta=False), Mtx([["12", "-12"], ["-12", "12"]], hb=0.85), Fm([vv, "=0"], caneta=False)],
                  2.22, tex="ω² = 16: [[12, −12], [−12, 12]] v = 0")
        self.esc(f1)
        self.degrau("B1-4.1", "ω² = 16: [[12, −12], [−12, 12]] v = 0")
        # Gatilho 1 (B1-4.2): v = (1, 1); a diagonal (1, 1) acende de novo
        self.b()
        self.esc(Lc([r"12\,", ("v_1", X), r"-12\,", ("v_2", X), r"=0\ \rightarrow\ ", (r"\mathbf{v}=(1,\,1)", X)], 1.1), reserva=1.6)
        ctl.poe(modo_diag(D11, W1T), rt=0.6)
        self.play(pl.d11.animate.set_value(1.0), run_time=0.4)
        self.pena(l11, ritmo=0.35)
        self.degrau("B1-4.2", "12 v₁ − 12 v₂ = 0 → v = (1, 1)")
        # Gatilho 2 (B1-4.3)
        self.b()
        f3 = fila([Fm([w2_, "=64:"], caneta=False), Mtx([["-12", "-12"], ["-12", "-12"]], hb=0.95), Fm([vv, "=0"], caneta=False)],
                  -0.12, tex="ω² = 64: [[−12, −12], [−12, −12]] v = 0")
        self.esc(f3)
        self.degrau("B1-4.3", "ω² = 64: [[−12, −12], [−12, −12]] v = 0")
        # Gatilho 3 (B1-4.4)
        self.b()
        self.esc(Lc([r"-12\,", ("v_1", X), r"-12\,", ("v_2", X), r"=0\ \rightarrow\ ", (r"\mathbf{v}=(1,\,-1)", X)], -1.25), reserva=1.4)
        ctl.poe(modo_diag(D1M, W2T), rt=0.6)
        self.pena(l1m, ritmo=0.35)
        self.degrau("B1-4.4", "−12 v₁ − 12 v₂ = 0 → v = (1, −1)")
        # Gatilho 4 (B1-4.p1): a bancada mostra os dois (1, 1) e depois (1, −1)
        self.b()
        ctl.poe(modo_diag(D11, W1T), rt=0.6)
        self.wait(2 * math.pi / W1T * 4)
        ctl.poe(modo_diag(D1M, W2T), rt=0.6)
        self.degrau("B1-4.p1", "bancada pequena: modo (1, 1) e depois (1, −1)")
        # Gatilho 5 (B1-4.5)
        self.b()
        fr = linha(["@N MASSAS", r"\ \rightarrow\ ", "@N", r"\times", "@N", r"\ \rightarrow\ ", "@N MODOS"], tsize=19.0 * 0.84 * 1.1)
        poe_em(fr, 3.4, -2.68, "center")
        fr._coluna = False
        self.esc(fr)
        self.degrau("B1-4.5", "N MASSAS → N × N → N MODOS")
        self.fim_ancora("10_B1-4_padroes")
