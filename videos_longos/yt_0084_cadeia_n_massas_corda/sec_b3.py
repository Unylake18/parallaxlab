"""yt_0084 · PB3 = B3-1 os modos são senos amostrados · B3-2 o seno passa no teste · B3-3 as pontas escolhem os ângulos ·
B3-4 a fórmula de todos os modos e o teto (alvos 16–19). Painel ω × n com grade própria e cursor n."""
from p84 import *  # noqa: F401,F403
from p84 import _nglifos, _base_y  # noqa: F401

YF = 1.5
PHI, JPHI = 0.42, 1.0          # B3-2: passo de fase φ e jφ do seno grande


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


def legenda_amp(x0=-7.0, x1=-1.0, yf=YF):
    t = txt("ALTURA AMPLIADA 3×", 12.0, GEO, op=0.85, up=False).move_to(P3((x0 + x1) / 2, yf + 1.05))
    t._mini_cartao = True
    t._coluna = False
    return t


def fim_painel():
    """Estado de fim do PB3 = início do PB4: só o painel ω × n (eixos, marcas, grade)."""
    return painel_wn()


class PB3(C84):
    ANTES = TITULOS["B2-5"]

    def corpo(self):
        self.b31()
        self.b32()
        self.b33()
        self.b34()

    def corda_modo(self, N, n, nome, w0=4.0, amp=4.0, **kw):
        f = Fonte(self, N)
        f.roda(cad_modo(N, n, w0, amp=amp, tmax=140.0, nome=nome))
        cd = Corda(self, N, f, legenda=False, nome=nome, **kw)
        cd.fonte_obj = None
        return f, cd

    # ═══════════════════ B3-1 · OS MODOS SÃO SENOS AMOSTRADOS (alvo 16) ═══════════════════
    def b31(self):
        self.an("B3-1")
        f, cd = self.corda_modo(3, 1, "B3-1 corda N=3 modo 1")
        cd.al.set_value(0.0)
        cd.atualiza()
        self.add(cd)
        leg = legenda_amp()
        cd.dx.set_value(4.0)            # palco centralizado até a 1ª linha da coluna nascer
        cd.atualiza()
        leg.shift(RIGHT * 4.0)
        sl = selo(3.4, 3.05, "N CONTAS", TURQ, size=17.3)
        self.titulo(TITULOS["B3-1"], rt=0.6, extra=(cd.al.animate(run_time=0.8).set_value(1.0),))
        self.pena(sl[1], leg, ritmo=0.4, extra=(Create(sl[0]),))          # o selo nasce junto com o texto
        self.palco("B3-1 corda N=3 modo 1", self.t, self.t, 0, 0)

        # Gatilho 0 (B3-1.p1): o cursor desenha sen(πx/L) da ponta esquerda à direita
        self.b()
        sn = SenoCorda(cd, 1, X, w=2.8)
        self.add(sn)
        self.play(sn.s.animate(rate_func=linear).set_value(1.0), run_time=2.2)
        self.degrau("B3-1.p1", "seno contínuo sen(πx/L) traçado sobre o modo 1 (passa pelas contas)")
        # Gatilho 1 (B3-1.1): a corda desliza para a esquerda (0,8 s) e a 1ª linha nasce no espaço aberto
        self.b()
        self.play(cd.dx.animate(rate_func=smooth).set_value(0.0), leg.animate(rate_func=smooth).shift(LEFT * 4.0), run_time=0.8)
        angs, vals = ("45", "90", "135"), ("0{,}71", "1", "0{,}71")
        la = [rot([(SEN + r"%s^{\circ}" % a, ANG)], x, 0.35, size=26) for a, x in zip(angs, cd.xs)]
        lv = [rot([(v, X)], x, -0.05, size=26) for v, x in zip(vals, cd.xs)]
        for t_ in (*la, *lv):
            t_._coluna = False
        self.pena(*la, *lv, ritmo=0.35)
        self.esc(Lc([(r"(1,\sqrt{2},1)", X), r"\propto", (r"(\mathrm{sen}\,45^{\circ},\,\mathrm{sen}\,90^{\circ},\,\mathrm{sen}\,135^{\circ})", X)], 2.25))
        self.degrau("B3-1.1", "(1, √2, 1) ∝ (sen 45°, sen 90°, sen 135°)")

        def pequena(n, yb):
            fp = Fonte(self, 3)
            fp.roda(cad_modo(3, n, 4.0, tmax=90.0, nome=f"B3-1 pequena modo {n}"))
            cp = Corda(self, 3, fp, x0=-6.6, x1=-3.0, yf=yb, esc=0.4 / 4.0, r=0.09, hsup=0.35, legenda=False, wfio=1.6,
                       nome=f"B3-1 pequena n={n}")
            cp.al.set_value(0.0)
            cp.atualiza()
            self.add(cp)
            sp = SenoCorda(cp, n, X, w=2.2)
            self.add(sp)
            self.play(cp.al.animate.set_value(1.0), run_time=0.5)
            self.play(sp.s.animate(rate_func=linear).set_value(1.0), run_time=1.4)
        # Gatilho 2 (B3-1.2)
        self.b()
        pequena(2, -1.4)
        self.esc(Lc([(r"(1,0,-1)", X), r"\propto", (r"(\mathrm{sen}\,90^{\circ},\,\mathrm{sen}\,180^{\circ},\,\mathrm{sen}\,270^{\circ})", X)], 1.5))
        self.degrau("B3-1.2", "(1, 0, −1) ∝ (sen 90°, sen 180°, sen 270°)")
        # Gatilho 3 (B3-1.3)
        self.b()
        pequena(3, -2.6)
        self.esc(Lc([(r"(1,-\sqrt{2},1)", X), r"\propto", (r"(\mathrm{sen}\,135^{\circ},\,\mathrm{sen}\,270^{\circ},\,\mathrm{sen}\,405^{\circ})", X)], 0.75))
        self.degrau("B3-1.3", "(1, −√2, 1) ∝ (sen 135°, sen 270°, sen 405°)")
        # Gatilho 4 (B3-1.4)
        self.b()
        self.esc(Lc(["@PALPITE:", ("A_j", X), "=", r"\mathrm{sen}(j\,", ph_, ")"], 0.0))
        self.degrau("B3-1.4", "palpite: A_j = sen(jφ)")
        # Gatilho 5 (B3-1.5)
        self.b()
        self.esc(Lc([r"c\,", ("A_j", X), "-", ("A_{j-1}", X), "-", ("A_{j+1}", X), "=0"], -0.75))
        self.degrau("B3-1.5", "c A_j − A_{j−1} − A_{j+1} = 0")
        self.fim_ancora("16_B3-1_senos_amostrados")

    # ═══════════════════ B3-2 · O SENO PASSA NO TESTE (alvo 17) ═══════════════════
    def b32(self):
        self.an("B3-2")
        DX = 4.0                                   # palco começa centralizado e desliza para a esquerda na 1ª linha
        AXY, AMPS = -0.5, 1.6                      # eixo em y = −0,5; amplitude 1,6 u
        sx = 6.0 / 2.6
        u = np.linspace(0, 2.6, 300)
        eixo = seg((-7.0, AXY), (-1.0, AXY), DIM, 1.8)
        sen = pc(-7.0 + u * sx, AXY + AMPS * np.sin(u), X, w=3.0)
        bars, dots, labs, plac, vert = [], [], [], [], []
        for dd, lb in ((-PHI, r"(j-1)\varphi"), (0.0, r"j\varphi"), (PHI, r"(j+1)\varphi")):
            ag = JPHI + dd
            xp, yp = -7.0 + ag * sx, AXY + AMPS * math.sin(ag)
            bars.append(seg((xp, AXY), (xp, yp), X1 if dd else X, 2.6))
            dots.append(Dot(P3(xp, yp), radius=0.1, color=X).set_z_index(5))
            plac.append(Rectangle(width=1.1, height=0.4).set_fill("#071A22", 0.9).set_stroke(width=0).move_to(P3(xp, -2.5)).set_z_index(8))
            vert.append(tracejado((xp, AXY - 0.05), (xp, -2.3), GEO, 1.1, 0.5, dash=0.1))
            lab = rot([(lb, ANG)], xp, -2.5, size=24)
            lab.set_z_index(9)
            lab._coluna = False
            labs.append(lab)
        movers = [eixo, sen, *bars, *dots, *plac, *vert, *labs]
        for m_ in movers:
            m_.shift(RIGHT * DX)
        self.titulo(TITULOS["B3-2"], rt=0.6, extra=(Create(eixo),))
        self.play(Create(sen), run_time=1.6, rate_func=linear)
        self.play(*[Create(b_) for b_ in bars], *[GrowFromCenter(d_) for d_ in dots], *[FadeIn(p_) for p_ in plac],
                  *[Create(v_) for v_ in vert], run_time=0.7)
        self.pena(*labs, ritmo=0.5)
        self.palco("B3-2 seno grande", self.t, self.t, 0, 0)

        # Gatilho 0 (B3-2.1): o palco desliza para a esquerda (0,8 s) e a identidade nasce no espaço aberto
        self.b()
        self.play(*[m_.animate(rate_func=smooth).shift(LEFT * DX) for m_ in movers], run_time=0.8)
        self.esc(Lc([r"\mathrm{sen}((j+1)", ph_, r")+\mathrm{sen}((j-1)", ph_, r")=2\,\mathrm{sen}(j", ph_, r")\cos", ph_], 2.5))
        self.degrau("B3-2.1", "sen((j+1)φ) + sen((j−1)φ) = 2 sen(jφ) cos φ")
        # Gatilho 1 (B3-2.p1): soma as duas vizinhas: a barra da soma (0,8 u à direita da do meio) = 2 cos φ × a do meio
        self.b()
        fr = Fm([r"\mathrm{sen}(j\varphi+\varphi)+\mathrm{sen}(j\varphi-\varphi)=2\cos\varphi\times\mathrm{sen}(j\varphi)"], size=26, caneta=False)
        fr.move_to(P3(-4.0, 2.3))
        fr._coluna = False
        xm = -7.0 + JPHI * sx
        hA, hB = AMPS * math.sin(JPHI - PHI), AMPS * math.sin(JPHI + PHI)
        hS = 2 * math.cos(PHI) * AMPS * math.sin(JPHI)
        xs_ = xm + 0.4
        bA = seg((xs_, AXY), (xs_, AXY + hA), X1, 4.0)
        bB = seg((xs_, AXY + hA), (xs_, AXY + hA + hB), X1, 4.0)
        junta = seg((xs_ - 0.09, AXY + hA), (xs_ + 0.09, AXY + hA), WH, 2.0)
        xd = xm + 0.8
        alvo_m = DashedLine(P3(xd, AXY), P3(xd, AXY + hS), dash_length=0.1, stroke_width=3.0, color=X1)
        chv = chave_v(xd + 0.22, AXY, AXY + hS, X1, w=2.0)
        rotS = linha([("2\\cos\\varphi\\times", GEO), ("@BARRA DO MEIO", GEO)], size=22, tsize=12.5 * 1.0)
        poe_em(rotS, xd + 0.5, AXY + 0.45, "left")
        rotS._coluna = False
        leg_s = txt("SOMA DAS VIZINHAS", 12.0, X1, up=False)
        leg_s._mini_cartao = True
        leg_s._coluna = False
        leg_s.move_to(P3(xs_ - 0.15 - leg_s.width / 2, AXY + hS - 0.15))
        self.play(TransformFromCopy(bars[0], bA), TransformFromCopy(bars[2], bB), run_time=1.2)
        self.play(Create(junta), run_time=0.3)
        self.play(Create(alvo_m), Create(chv), run_time=0.6)
        self.pena(leg_s, rotS, fr, ritmo=0.5)
        # o seno amostrado "respira" (0,8 + 0,2 cos ω₁t): nenhuma curva desce até a faixa dos rótulos
        t1 = self.tc()
        w1 = float(wn(1, 3, 4.0))
        vivos = [sen, *bars, bA, bB, junta, alvo_m, chv[0], chv[1]]
        base = [m.copy() for m in vivos]
        d0 = [d_.get_center().copy() for d_ in dots]
        mot = VMobject()

        def balanca(_m):
            k = 0.8 + 0.2 * math.cos(w1 * (self.tc() - t1))
            for m, b0 in zip(vivos, base):
                m.become(b0.copy().stretch(k, 1, about_point=P3(0, AXY)))
            for d_, c0 in zip(dots, d0):
                d_.move_to(P3(c0[0], AXY + k * (c0[1] - AXY)))
            leg_s.move_to(P3(xs_ - 0.15 - leg_s.width / 2, AXY + k * hS - 0.15))
        mot.add_updater(balanca)
        self.add(mot)
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} B3-2 seno amostrado respira com 0,8 + 0,2 cos(w1 t), w1 = {w1:.4f} rad/s")
        self.degrau("B3-2.p1", "as barras das vizinhas somadas = a do meio × 2 cos φ")
        # Gatilho 2 (B3-2.2)
        self.b()
        l2 = Lc([r"c\,\mathrm{sen}(j", ph_, r")-2\,\mathrm{sen}(j", ph_, r")\cos", ph_, "=0"], 1.75)
        self.esc(l2)
        self.degrau("B3-2.2", "c sen(jφ) − 2 sen(jφ) cos φ = 0")
        # Gatilho 3 (B3-2.3): sen(jφ) sai em evidência (glyph map) → c = 2 cos φ
        self.b()
        l3 = Lc([r"c=2\cos", ph_], 1.0)
        self.gmA("B3-2.3 sen(jφ) em evidência", l2, l3, rt=1.2, copia=True)
        mol = moldura(COLX - 0.15, 1.0 - 0.45, l3.get_right()[0] + 0.25, 1.0 + 0.38, TURQ)
        self.play(Create(mol), run_time=0.5)
        self.degrau("B3-2.3", "c = 2 cos φ")
        # Gatilho 4 (B3-2.4) + nota do arco metade
        self.b()
        self.esc(Lc([(r"\omega^2/\omega_0^2", VEL), r"=2-2\cos", ph_, r"=4\,\mathrm{sen}^2(", ph_, "/2)"], 0.25), reserva=1.8)
        nota = Fm([(r"1-\cos\varphi=2\,\mathrm{sen}^2(\varphi/2)", GEO)], size=24, caneta=False)
        poe_em(nota, COLX, -1.35, "left")
        nota._coluna = False
        self.pena(nota, ritmo=0.4)
        self.degrau("B3-2.4", "ω²/ω₀² = 2 − 2 cos φ = 4 sen²(φ/2) (1 − cos φ = 2 sen²(φ/2))")
        # Gatilho 5 (B3-2.5)
        self.b()
        self.esc(Lc([w_, "=2", w0_, r"\,\mathrm{sen}(", ph_, "/2)"], -0.5))
        self.degrau("B3-2.5", "ω = 2ω₀ sen(φ/2)")
        self.fim_ancora("17_B3-2_teste_seno")

    # ═══════════════════ B3-3 · AS PONTAS ESCOLHEM OS ÂNGULOS (alvo 18) ═══════════════════
    def b33(self):
        self.an("B3-3")
        f, cd = self.corda_modo(3, 3, "B3-3 corda N=3 modo 3")
        cd.al.set_value(0.0)
        cd.atualiza()
        self.add(cd)
        self.cd, self.f = cd, f
        self.leg = legenda_amp()
        self.titulo(TITULOS["B3-3"], rt=0.6, extra=(cd.al.animate(run_time=0.8).set_value(1.0),))
        self.pena(self.leg, ritmo=0.4)
        self.palco("B3-3 corda N=3 modo 3", self.t, self.t, 0, 0)

        # Gatilho 0 (B3-3.1): y₀ = sen 0 = 0 ✓
        self.b()
        l1 = Lc([("y_0=\\mathrm{sen}(0)=0", X)], 2.5)
        self.esc(l1, reserva=1.0)
        ck = check_vec(l1.get_right()[0] + 0.3, 2.5 - 0.05, s=0.22, cor=TURQ, w=3.4)
        self.play(Create(ck), run_time=0.4)
        self.degrau("B3-3.1", "y₀ = sen(0) = 0 ✓")
        # Gatilho 1 (B3-3.2)
        self.b()
        self.esc(Lc([("y_{N+1}=\\mathrm{sen}((N+1)\\,", X), ph_, (")=0", X)], 1.75))
        self.degrau("B3-3.2", "y_{N+1} = sen((N + 1)φ) = 0")
        # Gatilho 2 (B3-3.3)
        self.b()
        self.esc(Lc([(r"\varphi_n", ANG), r"=n\,\pi/(N+1)"], 1.0))
        self.degrau("B3-3.3", "φ_n = nπ/(N + 1)")

        def tenta(n, oy, rotulo):
            x0, x1 = -6.6, -2.6
            ax = VGroup(seg((x0, oy), (x1, oy), DIM, 1.6), seg((x0, oy - 0.5), (x0, oy + 0.5), STEEL, 3.4),
                        seg((x1, oy - 0.5), (x1, oy + 0.5), STEEL, 3.4))
            w = wn(min(n, 4), 3, 4.0) if n == 4 else wn(3, 3, 4.0)
            t0 = self.f.t0 if n == 5 else self.tc()       # n = 5 no mesmo relógio da corda: sempre o modo 3 invertido
            amp = lambda: 0.5 * math.cos(w * (self.tc() - t0))
            sv = VMobject().set_stroke(X, 2.2, 0.85)
            s_ = ValueTracker(0.0)

            def up_s(m):
                s1 = s_.get_value()
                if s1 < 1e-3:
                    m.set_points_as_corners([P3(x0, oy), P3(x0 + 1e-4, oy)]).set_stroke(opacity=0)
                    return
                uu = np.linspace(0, s1, max(8, int(300 * s1)))
                m.set_points_as_corners([P3(x0 + (x1 - x0) * a, oy + amp() * math.sin(n * math.pi * a)) for a in uu]).set_stroke(X, 2.2, 0.85)
            sv.add_updater(up_s)
            up_s(sv)
            cs = VGroup(*[Circle(radius=0.09).set_fill(CONTA, 1).set_stroke(MAS, 1.6) for _ in range(3)])

            def up_c(m):
                for j, c_ in enumerate(m, start=1):
                    c_.move_to(P3(x0 + (x1 - x0) * j / 4, oy + amp() * math.sin(n * math.pi * j / 4)))
            cs.add_updater(up_c)
            up_c(cs)
            lb = tx(rotulo, x1 + 0.18, oy, size=17, cor=WH, ha="left")
            lb._coluna = False
            self.play(*E(ax, ritmo=0.3), run_time=0.5)
            self.add(sv)
            self.play(s_.animate(rate_func=linear).set_value(1.0), run_time=1.5)
            self.play(*[GrowFromCenter(c_) for c_ in cs], run_time=0.4)
            cs.add_updater(up_c)
            self.add(cs)
            self.pena(lb, ritmo=0.4)
        # Gatilho 3 (B3-3.p1): n = 4, tudo zero
        self.b()
        tenta(4, -1.2, "n = 4: TUDO ZERO")
        self.degrau("B3-3.p1", "n = 4: o seno zera em todas as contas")
        # Gatilho 4 (B3-3.p2): n = 5, repete o modo 3 invertido
        self.b()
        tenta(5, -2.65, "n = 5: REPETE O 3 INVERTIDO")
        self.degrau("B3-3.p2", "n = 5: as contas caem no modo 3 invertido")
        # Gatilho 5 (B3-3.4): n = 1 … N e a chave
        self.b()
        l4 = Lc([r"n=1,\,2,\,\ldots,\,N"], 0.25)
        self.esc(l4, reserva=2.6)
        ch = chave_h(COLX + 0.1, max(l4.get_right()[0], 3.6), 0.25 - 0.42, TURQ, txt_="N CONTAS, N MODOS", tsize=19)
        ch[1]._coluna = False
        self.play(Create(ch[0]), run_time=0.5)
        self.pena(ch[1], ritmo=0.4)
        self.degrau("B3-3.4", "n = 1, 2, …, N: N contas, N modos")
        self.fim_ancora("18_B3-3_pontas", keep=(cd, self.leg))

    # ═══════════════════ B3-4 · A FÓRMULA DE TODOS OS MODOS E O TETO (alvo 19) ═══════════════════
    def b34(self):
        self.an("B3-4")
        cd, leg = self.cd, self.leg
        pw = painel_wn()
        self.titulo(TITULOS["B3-4"], rt=0.6)
        # Gatilho 0 (B3-4.1): os eixos nascem JUNTO com o arco N = 3 (a 1ª curva), nunca vazios
        self.b()
        a3 = ArcoWN(3, 4.0, VEL, w=3.0)
        self.add(a3)
        self.play(*E(pw.grade, pw[1], *[m for m in pw[4] if not hasattr(m, "_txt")], ritmo=0.3), a3.tracar(rt=2.0), run_time=2.0)
        self.pena(pw[2], pw[3], *[m for m in pw[4] if hasattr(m, "_txt")], ritmo=0.3)
        self.add(pw)
        self.palco("B3-4 painel ω×n", self.t, self.t, 0, 0)
        l1 = Lc([(r"\omega_n", VEL), "=2", w0_, r"\,\mathrm{sen}\!\left(\frac{n\pi}{2(N+1)}\right)"], 2.38)
        self.esc(l1, reserva=2.6)
        mol = moldura(COLX - 0.15, l1.get_bottom()[1] - 0.14, l1.get_right()[0] + 0.25, l1.get_top()[1] + 0.14, TURQ)
        self.play(Create(mol), run_time=0.5)
        r3 = tx("N = 3", -6.55, -1.75, size=17, cor=VEL, ha="left")
        r3._coluna = False
        self.pena(r3, ritmo=0.4)
        self.degrau("B3-4.1", "ω_n = 2ω₀ sen(nπ/2(N + 1)); arco N = 3 com 3,06 · 5,66 · 7,39")
        # Gatilho 1 (B3-4.2): os três valores escritos (três sublinhas)
        self.b()
        self.escs(Lc(["N=3:\\ ", r"2\cdot 4\cdot\mathrm{sen}(\pi/8)=3{,}06"], 1.3),
                  Lc([r"8\cdot\mathrm{sen}(\pi/4)=5{,}66"], 0.7, x=COLX + 1.05),
                  Lc([r"8\cdot\mathrm{sen}(3\pi/8)=7{,}39" + RADS], 0.1, x=COLX + 1.05))
        self.degrau("B3-4.2", "N = 3: 2·4·sen(π/8) = 3,06 · 8·sen(π/4) = 5,66 · 8·sen(3π/8) = 7,39")
        # Gatilho 2 (B3-4.3): o teto
        self.b()
        l3 = Lc([(r"\omega_n", VEL), "<2", w0_], -0.62)
        self.esc(l3, reserva=3.0)
        ch = chave_h(COLX + 0.05, l3.get_right()[0] + 0.05, -0.62 - 0.4, WH, txt_="TETO", tsize=17)
        ch[1]._coluna = False
        teto = DashedLine(P3(OXW, OYW + 8 * SW), P3(OXW + 6.0, OYW + 8 * SW), dash_length=0.12, stroke_width=1.8, color=WH).set_stroke(opacity=0.9)
        rt8 = Fm(["2", w0_, "=8"], size=24, caneta=False)
        poe_em(rt8, -0.85, OYW + 8 * SW - 0.08, "left")
        rt8._coluna = False
        self.play(Create(ch[0]), Create(teto), run_time=0.7)
        self.pena(ch[1], rt8, ritmo=0.4)
        self.degrau("B3-4.3", "ω_n < 2ω₀ (teto 2ω₀ = 8 rad/s)")
        # Gatilho 3 (B3-4.p1): dez contas (mesmo ω₀ = 4): arco N = 10 e a corda em ziguezague (modo 10)
        self.b()
        f10 = Fonte(self, 10)
        f10.roda(cad_modo(10, 10, 4.0, amp=0.5 / ESC3, tmax=60.0, nome="B3-4 N=10 modo 10 (ziguezague)"))
        c10 = Corda(self, 10, f10, legenda=False, sup=False, nome="B3-4 corda N=10")
        c10.alc.set_value(0.0)
        c10.atualiza()
        self.add(c10)
        self.play(cd.alc.animate.set_value(0.0), c10.alc.animate.set_value(1.0), a3.al.animate.set_value(0.3),
                  r3.animate.set_opacity(0.6), run_time=0.8)
        a10 = ArcoWN(10, 4.0, VEL, w=3.0)
        self.add(a10)
        self.play(a10.tracar(rt=2.6), run_time=2.6)
        r10 = tx("N = 10", -3.0, -1.68, size=17, cor=VEL)
        r10._coluna = False
        self.pena(r10, ritmo=0.4)
        self.degrau("B3-4.p1", "N = 10, ω₀ = 4: arco com 10 pontos até perto do teto; corda de 10 contas no modo 10")
        # Gatilho 4 (B3-4.4)
        self.b()
        fr = linha(["@n = N: VIZINHAS EM OPOSIÇÃO"])
        poe(fr, -1.95)
        self.esc(fr)
        self.degrau("B3-4.4", "n = N: vizinhas em oposição")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("19_B3-4_formula_teto")
        # emenda para o PB4: fica só o painel (eixos, marcas, grade), parado no mesmo lugar
        self.fecha_ancora(keep=(pw, a3))
