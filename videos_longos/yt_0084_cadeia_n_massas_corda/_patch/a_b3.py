p = 'sec_b3.py'
s = open(p, encoding='utf-8').read()


def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)


rep('PHI, JPHI = 0.42, 1.55', 'PHI, JPHI = 0.42, 1.0')

# ---------------- B3-1: selo junto com o texto; palco centralizado que desliza ----------------
rep('''        leg = legenda_amp()
        sl = selo(3.4, 3.05, "N CONTAS", TURQ, size=17.3)
        self.titulo(TITULOS["B3-1"], rt=0.6, extra=(cd.al.animate(run_time=0.8).set_value(1.0),))
        self.play(Create(sl[0]), run_time=0.4)
        self.pena(sl[1], leg, ritmo=0.4)''', '''        leg = legenda_amp()
        cd.dx.set_value(4.0)            # palco centralizado até a 1ª linha da coluna nascer
        cd.atualiza()
        leg.shift(RIGHT * 4.0)
        sl = selo(3.4, 3.05, "N CONTAS", TURQ, size=17.3)
        self.titulo(TITULOS["B3-1"], rt=0.6, extra=(cd.al.animate(run_time=0.8).set_value(1.0),))
        self.pena(sl[1], leg, ritmo=0.4, extra=(Create(sl[0]),))          # o selo nasce junto com o texto''')
rep('''        # Gatilho 1 (B3-1.1): as alturas sob as contas e a 1ª linha
        self.b()
''', '''        # Gatilho 1 (B3-1.1): a corda desliza para a esquerda (0,8 s) e a 1ª linha nasce no espaço aberto
        self.b()
        self.play(cd.dx.animate(rate_func=smooth).set_value(0.0), leg.animate(rate_func=smooth).shift(LEFT * 4.0), run_time=0.8)
''')

# ---------------- B3-2 inteiro ----------------
a = s.index('    def b32(self):')
b = s.index('        # Gatilho 2 (B3-2.2)')
novo = r'''    def b32(self):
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
        poe_em(rotS, xd + 0.5, AXY + hS / 2 - 0.05, "left")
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
            rotS.shift(UP * ((AXY + k * hS / 2 - 0.05) - _base_y(rotS)))
        mot.add_updater(balanca)
        self.add(mot)
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} B3-2 seno amostrado respira com 0,8 + 0,2 cos(w1 t), w1 = {w1:.4f} rad/s")
        self.degrau("B3-2.p1", "as barras das vizinhas somadas = a do meio × 2 cos φ")
'''
s = s[:a] + novo + s[b:]

# ---------------- B3-4: painel nasce junto com a 1ª curva; arco N = 3 fica (30 %) para o B4-1 ----------------
a = s.index('        pw = painel_wn()\n        self.titulo(TITULOS["B3-4"]')
b = s.index('        self.degrau("B3-4.1"')
s = s[:a] + r'''        pw = painel_wn()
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
''' + s[b:]
rep('a3.al.animate.set_value(0.45),', 'a3.al.animate.set_value(0.3),')
rep('self.fecha_ancora(keep=(pw,))', 'self.fecha_ancora(keep=(pw, a3))')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
