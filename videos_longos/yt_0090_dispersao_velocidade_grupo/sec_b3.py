"""yt_0090 · PB3 = B3-1 a velocidade de grupo na cadeia · B3-2 resposta do gancho (a crista atravessa o grupo) ·
B3-3 no teto, o grupo para; acima do teto, a cadeia não leva onda (alvos 12–14)."""
from p90 import *  # noqa: F401,F403
from p90 import _base_y, _nglifos  # noqa: F401

K04 = 2 * math.pi / 0.40


def tri45(x, y, s):
    return VMobject().set_points_as_corners([P3(x, y), P3(x + s, y), P3(x + s, y + s), P3(x, y)]).set_stroke(GEO, 1.8)


class PB3(C90P):
    ANTES = TITULOS["B2-3"]

    def corpo(self):
        self.b31()
        self.b32()
        self.b33()

    # ═══════════════════ B3-1 · A VELOCIDADE DE GRUPO NA CADEIA (alvo 12) ═══════════════════
    def b31(self):
        self.an("B3-1")
        # estado do fim do B2-3 (painel 1,25×) → painel 1,0× sem piscar
        p0 = PainelWK(esc=1.0, L=6.0, h20=5.0)
        w0 = float(wc(KPI / 2))
        vg0 = V * math.cos(KPI / 2 * AE / 2)

        def estado(pn, reta_fina=False, dk=9.0, kreta=23.0):
            arco = pn.arco_pronto()
            reta = pn.reta_lisa(kmax=kreta)
            if not reta_fina:
                reta.set_stroke(WH, 2.4, 1.0)
            teto = pn.teto()
            pt = Dot(pn.P(KPI / 2, w0), radius=0.08, color=WH).set_z_index(8)
            tan = Line(pn.P(KPI / 2 - dk, w0 - dk * vg0), pn.P(KPI / 2 + dk, w0 + dk * vg0), stroke_width=2.6, color=CIA).set_z_index(6)
            return VGroup(pn, arco, reta, teto, pt, tan)
        e0 = estado(p0, kreta=21.0)
        self.add(e0)
        pn = PainelWK()
        e1 = estado(pn, reta_fina=True, dk=8.0)
        self.pn = pn
        rel = Relogio(self, t=0.0).liga()
        cad = Cadeia(self, ESTREITO, mot_seno(0.40), rel, nome="B3-1 cadeia")
        par = Lc([vf_, "=", om_, "/", k_, r"\qquad", vg_, "=", (r"d\omega", VEL), "/", ("dk", LIMA)], 3.1, x=COLX)
        par._coluna = False
        mpar = moldura(par.get_left()[0] - 0.158, 2.85, par.get_right()[0] + 0.158, 3.6, cor=GEO)
        Yc = [2.0 - 0.8 * i for i in range(6)]
        # B3-1.1 · derivada com a regra da cadeia (par de referência no slot de cima)
        self.b()
        self.play(Transform(e0, e1), run_time=0.6)
        self.remove(e0)
        self.add(e1)
        self.add(cad)
        L1 = Lc([vg_, "=", (r"\frac{d}{dk}", WH), r"[2", om0_, (r"\,\mathrm{sen}(", WH), k_, a_, r"/2)]=2", om0_, r"\cdot\cos(", k_, a_, r"/2)\cdot",
                 CP(r"\frac{a}{2}", regras=(("a", GEO),))], Yc[0])
        self.titulo_e(TITULOS["B3-1"], par, L1, extra=(cad.nasce(1.0), Create(mpar)))
        self.degrau("B3-1.1", "v_g = d/dk[2ω₀ sen(ka/2)] = 2ω₀ · cos(ka/2) · a/2")
        # B3-1.2 · o 2 e o /2 se cancelam: v_g = ω₀ a cos(ka/2) = v cos(ka/2) (moldura turquesa)
        self.b()
        g = L1[0] if isinstance(L1, VGroup) and not isinstance(L1, MathTex) else L1
        gl = list(L1[0]) if isinstance(L1, MathTex) else glifos(L1)
        n_pre = sum(_nglifos(p, M_COL) for p in ["v_g", "=", r"\frac{d}{dk}", r"[2", r"\omega_0", r"\,\mathrm{sen}(", "k", "a", r"/2)]=2"])
        i2 = n_pre - 1
        i_fr = len(gl) - 2
        rs = VGroup(risco(L1, [i2]), risco(L1, [i_fr, i_fr + 1]))
        self.play(Create(rs[0]), Create(rs[1]), run_time=0.6)
        L2 = Lc([vg_, "=", om0_, a_, r"\cos(", k_, a_, "/2)=", v_, r"\cos(", k_, a_, "/2)"], Yc[1])
        self.voaA(L2, [L1], nota="o 2 e o /2 se cancelam")
        self.moldura_de(L2)
        self.degrau("B3-1.2", "v_g = ω₀ a cos(ka/2) = v cos(ka/2)")
        # B3-1.3 · λ = 0,40 m: ka/2 = π/4 (triângulo de 45°)
        self.b()
        tx_, ty_, s_ = -4.4, -0.25, 1.05
        tri = tri45(tx_, ty_, s_)
        arc = Arc(radius=0.36, start_angle=0, angle=PI / 4, arc_center=P3(tx_, ty_)).set_stroke(ANG, 1.6)
        r45 = rot_m([(r"45^\circ", ANG)], tx_ + 0.42, ty_ + 0.07, size=17)
        rb = rot_m([(r"\sqrt{2}/2", WH)], tx_ + s_ / 2, ty_ - 0.30, size=19, ha="center")
        rv = rot_m([(r"\sqrt{2}/2", WH)], tx_ + s_ + 0.10, ty_ + s_ / 2 - 0.08, size=19)
        rh = rot_m([("1", WH)], tx_ + 0.34, ty_ + 0.60, size=19, ha="center")
        self.play(Create(tri), run_time=0.6)
        self.play(Create(arc), run_time=0.3)
        self.rotulos(r45, rh, rb, rv, ritmo=0.4)
        L3 = Lc([la_, r"=0{,}40\,\mathrm{m}:\ ", k_, a_, r"/2=15{,}7\cdot0{,}10/2=\pi/4"], Yc[2])
        self.escs(L3, rmax=1.6)
        self.degrau("B3-1.3", "λ = 0,40 m: ka/2 = 15,7 · 0,10/2 = π/4")
        # B3-1.4 · v_g = 1,0 · cos(π/4) = √2/2 ≈ 0,71 m/s (√2/2 voa do triângulo)
        self.b()
        L4 = Lc([vg_, r"=1{,}0\cdot\cos(\pi/4)=\sqrt{2}/2\approx0{,}71\,\mathrm{m/s}"], Yc[3])
        self.voaA(L4, [rv], nota="√2/2 do triângulo")
        self.degrau("B3-1.4", "v_g = 1,0 · cos(π/4) = √2/2 ≈ 0,71 m/s")
        # B3-1.5 · comparação
        self.b()
        L5 = Lc([vf_, r"=0{,}90\,\mathrm{m/s}\ >\ ", vg_, r"=0{,}71\,\mathrm{m/s}"], Yc[4])
        self.escs(L5, rmax=1.6)
        self.degrau("B3-1.5", "v_φ = 0,90 m/s > v_g = 0,71 m/s")
        self.marca_fim("12_B3-1_vg_cadeia", antes=1.0)
        self.fecha_ancora(keep=())

    # ═══════════════════ B3-2 · A CRISTA ATRAVESSA O GRUPO (alvo 13) ═══════════════════
    def b32(self):
        self.an("B3-2")
        T_OFF = (2.0 + 1.5) / vg(0.40)            # o 1º trem já está no meio do palco quando a âncora começa
        rel = Relogio(self, t=T_OFF).liga()
        mot = mot_fila(0.40, 0.50, -1.5, 6.5, n=8)
        cad = Cadeia(self, LARGO, mot, rel, mao=True, nome="B3-2 cadeia")
        pts = Pontos(self, cad, vphi(0.40), ntrens=8, auto=(0.3, -0.2), nome="B3-2")
        rA = rotulo_preso(pts, "ambar", [(r"0{,}90\,\mathrm{m/s}", ANG)], 0.36, size=19)
        rC = rotulo_preso(pts, "ciano", [(r"0{,}71\,\mathrm{m/s}", CIA)], -0.34, size=19)
        lg = leg(LEG4, -7.6, -3.42)
        q = Lcent([("@" + PERGUNTA, WH)], 3.05 - 0.08, size=M_COL, tsize=T_COL * 1.04)
        # B3-2.1 · os números (a pergunta do começo volta ao topo)
        self.b()
        La = Lcent([("@CRISTA: ", ANG), vf_, r"=0{,}90\,\mathrm{m/s}", ("@   ·   GRUPO: ", CIA), vg_, r"=0{,}71\,\mathrm{m/s}"], -2.0)
        self.add(cad, pts)
        self.titulo_e(TITULOS["B3-2"], q, antes=(cad.nasce(0.5),), ritmo=0.35)
        self.add(rA, rC)
        self.rotulos(lg, ritmo=0.3)
        self.escs(La, rmax=1.4)
        self.degrau("B3-2.1", "crista: v_φ = 0,90 m/s · grupo: v_g = 0,71 m/s (rótulos presos aos pontos)")
        # B3-2.p1 · a régua passa a andar com o grupo
        self.b()
        YR = -1.15
        reg = VGroup()
        base = Line(LEFT, RIGHT).set_stroke(GEO, 1.6)
        tks = VGroup(*[Line(ORIGIN, UP).set_stroke(GEO, 1.0) for _ in range(19)])
        rr = tg("RÉGUA QUE ANDA COM O GRUPO", 0, YR - 0.27, size=12.0)
        reg.add(base, tks, rr)
        st = {"i": None, "x": 3.0, "op": 0.0}

        def up_reg(m):
            t, xs, y, envs, yd, yb = cad.ult
            vis = [(i, centro_v(xs, e)) for i, e in enumerate(envs) if e.max() > 0.15 * AMP]
            vis = [(i, x) for i, x in vis if -0.2 < x < 6.2]
            if st["i"] is None or all(i != st["i"] for i, _ in vis) or not any(0.95 < x < 5.05 for i, x in vis if i == st["i"]):
                cand = [(i, x) for i, x in vis if 0.95 < x < 5.05]
                st["i"] = cand[0][0] if cand else None
            xx = [x for i, x in vis if i == st["i"]]
            alvo_op = 1.0 if xx else 0.0
            st["op"] += (alvo_op - st["op"]) * 0.35
            if xx:
                st["x"] = xx[0]
            x0, x1 = float(LARGO.X(st["x"] - 0.9)), float(LARGO.X(st["x"] + 0.9))
            base.put_start_and_end_on(P3(x0, YR), P3(x1, YR)).set_stroke(GEO, 1.6, st["op"])
            for k, tk in enumerate(tks):
                xk = x0 + k * (x1 - x0) / 18
                tk.put_start_and_end_on(P3(xk, YR), P3(xk, YR + (0.14 if k % 3 == 0 else 0.07))).set_stroke(GEO, 1.0, st["op"])
            rr.move_to(P3((x0 + x1) / 2, YR - 0.27)).set_opacity(st["op"])
        self.play(Create(base), run_time=0.01)
        reg.add_updater(up_reg)
        up_reg(reg)
        self.add(reg)
        self.degrau("B3-2.p1", "a régua (−0,9 a +0,9 m em torno do centro do grupo, y = −1,15) anda com o grupo")
        # B3-2.2 · dentro do grupo: 0,90 − 0,71 = 0,19 m/s ; B3-2.3 · nasce atrás, some na frente (mesma linha)
        self.b()
        full = Lcent([("@DENTRO DO GRUPO: ", WH), r"0{,}90-0{,}71=0{,}19\,\mathrm{m/s}", ("@   ·   NASCE ATRÁS, SOME NA FRENTE", WH)], -2.75)
        xl = full.get_left()[0]
        Lb1 = poe_em(linha([("@DENTRO DO GRUPO: ", WH), r"0{,}90-0{,}71=0{,}19\,\mathrm{m/s}"]), xl, -2.75, "left")
        Lb2 = poe_em(linha([("@·   NASCE ATRÁS, SOME NA FRENTE", WH)]), Lb1.get_right()[0] + 0.30, -2.75, "left")
        for m in (Lb1, Lb2):
            m._coluna = False
        self.escs(Lb1, rmax=1.4)
        self.degrau("B3-2.2", "dentro do grupo: 0,90 − 0,71 = 0,19 m/s")
        self.b()
        t_ = rel()
        ii = [(i, centro_v(*mot.em(t_)[:1], e)) for i, e in enumerate(mot.em(t_)[2]) if e.max() > 0.15 * AMP]
        ii = [(i, x) for i, x in ii if 0.5 < x < 5.5]
        if ii:
            i_m, xc_m = min(ii, key=lambda c: abs(c[1] - 3.0))
            _, xcs, hcs = cristas_do_trem(mot, i_m, t_, larg=1.1)
            tras = [x for x in xcs if x < xc_m - 0.35]
            pts.nasce(i_m, max(tras) if tras else xc_m - 0.55, "B3-2.3 crista nova na traseira")
        self.escs(Lb2, rmax=1.2, reserva=2.0)
        self.degrau("B3-2.3", "nasce atrás, some na frente (ponto âmbar novo na traseira)")
        self.ate_t(self.t + 0.6)
        self.marca("13_B3-2_resposta_gancho")
        # a resposta: as duas → ✓ na pergunta
        tr_ = self.t_gat("Então a resposta da pergunta")
        if tr_:
            self.ate_t(tr_)
        ck = check_vec(q.get_right()[0] + 0.30, 3.05 - 0.02, s=0.20, cor=TURQ, w=3.4)
        self.play(Create(ck), run_time=0.5)
        self.degrau("B3-2 ✓", "a pergunta do topo ganha ✓ turquesa")
        self.fecha_ancora(keep=())

    # ═══════════════════ B3-3 · NO TETO, O GRUPO PARA (alvo 14) ═══════════════════
    def b33(self):
        self.an("B3-3")
        rel = Relogio(self, t=0.0)
        CIC = 12.0                         # ciclo: 11,5 s de física em 1× + 0,5 s de reinício limpo (o trem só alarga)

        def tz():
            u = rel() % CIC
            return 0.0 if u >= 11.75 else min(u, 11.5)

        def al_z():
            u = rel() % CIC
            if u < 11.5:
                return 1.0
            return 1.0 - (u - 11.5) / 0.25 if u < 11.75 else (u - 11.75) / 0.25
        pz = cm.Pacote(0.20, 0.60, 3.0, L=60.0)
        motz = Motor(lambda t: (lambda r: (r[0], r[1], [r[2]], r[3]))(pz.em(t)), AMP)
        pal1 = LARGO.copia(y=1.6)
        cad = Cadeia(self, pal1, motz, tz, nome="B3-3 ziguezague")
        cad.add_updater(lambda m: m.al.set_value(al_z()), index=0)
        cz = dot_m(CIA)
        rvg = rot_m([vg_, "=0"], 0, 0, size=20)

        def up_cz(m):
            t, xs, y, envs, yd, yb = cad.ult
            xc = centro_v(xs, envs[0])
            m.move_to(P3(float(pal1.X(xc)), float(cad.Y(-envs[0].max())) - 0.28))
            if getattr(self, "_em_play", False):
                q = int(round(self.tc() * FPS))
                if self._din_q.get("zz") != q:
                    self._din_q["zz"] = q
                    self.log_din.append(("zz", self.lote, self._aid, q, r4(t, 5), r4(xc, 5), [r4(v, 6) for v in yb[25:36]]))
        cz.add_updater(up_cz)
        rvg.add_updater(lambda m: m.move_to(cz.get_center() + RIGHT * (0.30 + m.width / 2) + DOWN * 0.02))
        lg = leg(LEG4, -7.6, -3.42)
        X0 = -2.5
        rel2 = Relogio(self, t=0.0)
        pal2 = LARGO.copia(y=-0.9)
        mote = mot_func(lambda xs, t: cm.evanescente(max(t, 0.0), f=4.0)[1], np.round(np.arange(61) * AE, 6))
        cad2 = Cadeia(self, pal2, mote, rel2, mao=True, nome="B3-3 evanescente")
        rhz = rot_m([(r"4{,}0\,\mathrm{Hz}>3{,}18\,\mathrm{Hz}", GEO)], -6.0, -2.1, size=19, ha="center")
        pn = PainelWK(ox=4.0, oy=-3.0, esc=0.6, L=3.1, marcas=True, vinte=True, rotulos=True)
        kt = ValueTracker(0.0)
        arco = pn.arco(lambda: kt.get_value())
        # B3-3.1 · λ = 2a: v_g = v cos(π/2) = 0 (ziguezague solto do repouso: onda parada). No 1º gatilho já existem a cadeia
        # de cima, a de baixo (com a mão parada), o rótulo da frequência e os eixos do painel.
        self.b()
        L1 = Lcent([la_, "=2", a_, r":\ ", vg_, "=", v_, r"\cos(\pi/2)=0"], 0.0)
        self.add(cad, cad2)
        cad.cf.set_value(0.0)
        cad2.cf.set_value(0.0)
        self.titulo_e(TITULOS["B3-3"], L1, antes=(cad.cf.animate(rate_func=linear).set_value(1.0),
                                                  cad2.cf.animate(rate_func=linear).set_value(1.0)))
        rel.liga()
        cz.update()
        rvg.update()
        self.play(GrowFromCenter(cz), *pn.entra(ritmo=0.2), run_time=0.6)
        self.add(cz)
        self.rotulos(rvg, lg, rhz, ritmo=0.4)
        self.degrau("B3-3.1", "λ = 2a: v_g = v cos(π/2) = 0; contas vizinhas em oposição, ponto ciano parado (cadeia de baixo, rótulo e painel já na cena)")
        # B3-3.2 · tangente deitada no teto (painel pequeno)
        self.b()
        self.add(arco)
        self.play(kt.animate(rate_func=smooth).set_value(KPI), run_time=1.4)
        tan = Line(pn.P(26.0, 20.0), pn.P(KPI, 20.0), stroke_width=2.6, color=CIA).set_z_index(6)
        self.play(GrowFromPoint(tan, pn.P(KPI, 20.0)), run_time=0.6)
        L2 = poe(linha([("@TANGENTE DEITADA NO TETO: O GRUPO PARA", CIA)]), -2.1, X0)
        self.escs(L2, rmax=1.4)
        self.degrau("B3-3.2", "tangente deitada no teto: o grupo para")
        # B3-3.3 · a mão passa a 4,0 Hz: a cadeia de baixo só chacoalha as primeiras contas (0,25 por conta, sinal trocado)
        self.b()
        rel2.liga()
        L3 = poe(linha([("@ACIMA DE ", WH), (r"2", WH), om0_, ("@: A CADEIA NÃO LEVA ONDA", WH)]), -2.75, X0)
        self.escs(L3, rmax=1.4, reserva=2.2)
        self.degrau("B3-3.3", "acima de 2ω₀: a cadeia não leva onda (evanescente, 0,25 por conta)")
        # marca: evanescente em regime e o ziguezague num extremo (cos 20t = ±1), fora do reinício
        alvo = self.alvo / FPS - 1.0
        t_m = alvo
        for k in range(0, 40):
            tt = alvo - k / FPS
            u = (rel() + (tt - self.t)) % CIC
            if u < 11.3 and abs(math.cos(20 * u)) > 0.97:
                t_m = tt
                break
        self.ate_t(max(self.t + 1 / FPS, t_m))
        self.marca("14_B3-3_teto_filtro")
        self.fecha_ancora(keep=())
