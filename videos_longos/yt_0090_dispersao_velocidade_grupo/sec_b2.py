"""yt_0090 · PB2 = B2-1 duas ondas quase iguais · B2-2 duas velocidades (cascata de fotos 2D oblíqua) · B2-3 secante e
tangente (alvos 09–11). Duas ondas 0,38 m e 0,42 m, 2,5 cm cada, evolução exata pela relação da cadeia."""
from p90 import *  # noqa: F401,F403
from p90 import _base_y, _nglifos  # noqa: F401

L1_, L2_ = 0.38, 0.42
K1, K2 = 2 * math.pi / L1_, 2 * math.pi / L2_
W1, W2 = float(wc(K1)), float(wc(K2))
KB, WB = (K1 + K2) / 2, (W1 + W2) / 2
VFB, VGB = WB / KB, (W1 - W2) / (K1 - K2)
A2 = AMP / 2
fr = lambda s: CP(s, regras=((r"\Delta", LIMA), ("k", LIMA)))         # noqa: E731
fw = lambda s: CP(s, regras=((r"\Delta", VEL), (r"\omega", VEL)))     # noqa: E731


def duas(t, x, xc):
    return cm.duas_ondas(t, np.asarray(x, float), L1_, L2_, xc, A2)


class MotDuas(Motor):
    """Soma das duas ondas na cadeia (em fase em xc no instante 0); envs = um 'lobo' da envoltória por trem
    (lobo n centrado em xc + v_g t + 4,0 n), para o ciano seguir o máximo de cada lobo."""

    def __init__(self, xc, n_lobos=12, xs=None):
        super().__init__(None)
        self.xc, self.n = xc, n_lobos
        self.xs = np.round(np.arange(-4.0, 7.0 + 1e-9, AE), 6) if xs is None else xs
        self.f = self._f
        self.per = 2 * math.pi / abs(K1 - K2)

    def _f(self, t):
        y1, y2, s, env = duas(t, self.xs, self.xc)
        envs = []
        for n in range(self.n):
            c = self.xc + VGB * t - self.per * n
            envs.append(np.where(np.abs(self.xs - c) < self.per / 2, env, 0.0))
        return self.xs, s, envs, np.zeros_like(s)


class PB2(C90P):
    ANTES = TITULOS["B1-4"]

    def corpo(self):
        self.b21()
        self.b22()
        self.b23()

    # ═══════════════════ B2-1 · DUAS ONDAS QUASE IGUAIS (alvo 09) ═══════════════════
    def b21(self):
        self.an("B2-1")
        rel = Relogio(self, t=0.0)            # congelado em t = 0
        self.rel = rel
        xb = np.round(np.arange(0.0, 3.0 + 1e-9, AE), 6)
        m1 = mot_func(lambda xs, t: duas(0.0, xs, 0.5)[0], xb)
        m2 = mot_func(lambda xs, t: duas(0.0, xs, 0.5)[1], xb)
        ms = mot_func(lambda xs, t: duas(0.0, xs, 0.5)[2], xb)
        c1 = Cadeia(self, ESTREITO, m1, rel, y0=2.0, cor_fio=X1, nome="B2-1 y1")
        c2 = Cadeia(self, ESTREITO, m2, rel, y0=0.5, cor_fio=X2, nome="B2-1 y2")
        cs = Cadeia(self, ESTREITO, ms, rel, y0=-1.5, cor_fio=X, w_cad=2.0, nome="B2-1 soma")
        env = Envoltoria(cs, fun=lambda xg, t: duas(0.0, xg, 0.5)[3])
        r1 = rot_m([("y_1", X1)], -7.6, 1.92, size=21)
        r2 = rot_m([("y_2", X2)], -7.6, 0.42, size=21)
        rs = rot_m([("y", X)], -7.6, -1.58, size=21)
        vls, vrs = VGroup(), VGroup()
        for xm, lb in ((0.5, "EM FASE"), (2.5, "EM OPOSIÇÃO")):
            X_ = float(ESTREITO.X(xm))
            vls.add(DashedLine(P3(X_, -1.95), P3(X_, 2.55), dash_length=0.07, dashed_ratio=0.45).set_stroke(GEO, 1.1, 0.7))
            vrs.add(tg(lb, X_, -2.6, size=12.0))
        Yc = [2.5, 1.7, 0.9, 0.0, -0.9, -1.8]
        g1 = Guia(c1, lambda xs, t: duas(0.0, xs, 0.5)[0])
        g2 = Guia(c2, lambda xs, t: duas(0.0, xs, 0.5)[1])
        # B2-1.1 · y₁ e y₂ (os três andares nascem com a 1ª linha)
        self.b()
        La = Lc([("y_1", X1), "=", A_, r"\cos(", ("k_1", LIMA), "x-", (r"\omega_1", VEL), "t)"], Yc[0])
        Lb = Lc([("y_2", X2), "=", A_, r"\cos(", ("k_2", LIMA), "x-", (r"\omega_2", VEL), "t)"], Yc[1])
        self.add(g1, g2, c1, c2, cs)
        self.titulo_e(TITULOS["B2-1"], La, antes=(c1.nasce(0.5), c2.nasce(0.5), cs.nasce(0.5)))
        self.escs(Lb, rmax=1.2, reserva=8.0)
        self.rotulos(r1, r2, rs, ritmo=0.4)
        self.play(Create(env), run_time=0.8)
        self.play(*[Create(v) for v in vls], run_time=0.8)
        self.rotulos(*vrs, ritmo=0.4)
        self.degrau("B2-1.1", "y₁ = A cos(k₁x − ω₁t), y₂ = A cos(k₂x − ω₂t); em fase em 0,5 m, em oposição em 2,5 m")
        # B2-1.2 · soma de cossenos vira produto
        self.b()
        L2 = Lc([(r"\cos P+\cos Q=2\cos\frac{P-Q}{2}\cos\frac{P+Q}{2}", WH)], Yc[2])
        self.escs(L2, rmax=1.6)
        self.degrau("B2-1.2", "cos P + cos Q = 2 cos((P − Q)/2) cos((P + Q)/2)")
        # B2-1.3 · metade da diferença e metade da soma (sublinhas)
        self.b()
        L3 = Lc([(r"\frac{P-Q}{2}=", WH), fr(r"\frac{\Delta k}{2}"), "x-", fw(r"\frac{\Delta\omega}{2}"), "t"], Yc[3])
        L4 = Lc([(r"\frac{P+Q}{2}=", WH), (r"\bar k", LIMA), "x-", (r"\bar\omega", VEL), "t"], Yc[4])
        self.escs(L3, L4, rmax=1.6)
        self.degrau("B2-1.3", "(P − Q)/2 = (Δk/2)x − (Δω/2)t; (P + Q)/2 = k̄x − ω̄t")
        # B2-1.4 · o produto (os ângulos voam para dentro dos cossenos) + chaves
        self.b()
        pares = [y_, "=2", A_, r"\cos(", fr(r"\frac{\Delta k}{2}"), "x-", fw(r"\frac{\Delta\omega}{2}"), r"t)\cdot\cos(",
                 (r"\bar k", LIMA), "x-", (r"\bar\omega", VEL), "t)"]
        L5 = Lc(pares, Yc[5])
        self.voaA(L5, [L3, L4], nota="os ângulos voam para dentro dos cossenos")
        g = L5[0]
        nn = [_nglifos(p if isinstance(p, str) else p[0], M_COL) for p in pares]
        cum = np.cumsum([0] + nn)
        e0, e1 = cum[1] + 1, cum[8] - _nglifos(r"\cdot\cos(", M_COL)
        p0 = cum[7] + _nglifos(r"t)\cdot", M_COL)
        ge = VGroup(*g[e0:e1])
        gp = VGroup(*g[p0:])
        ych = Yc[5] - 0.42
        che = chave_h(ge.get_left()[0], ge.get_right()[0], ych, X1, para_baixo=True, h=0.12)
        chp = chave_h(gp.get_left()[0], gp.get_right()[0], ych, X, para_baixo=True, h=0.12)
        te = tg("ENVOLTÓRIA", (ge.get_left()[0] + ge.get_right()[0]) / 2, ych - 0.36, size=12.5, cor=X1)
        tp = tg("PORTADORA", (gp.get_left()[0] + gp.get_right()[0]) / 2, ych - 0.36, size=12.5, cor=X)
        self.play(Create(che), Create(chp), run_time=0.6)
        self.rotulos(te, tp, ritmo=0.45)
        self.degrau("B2-1.4", "y = 2A cos((Δk/2)x − (Δω/2)t) · cos(k̄x − ω̄t): envoltória × portadora")
        self.marca_fim("09_B2-1_duas_ondas", antes=1.0)
        self.cs, self.rs = cs, rs
        self.fecha_ancora(keep=(cs, rs))

    # ═══════════════════ B2-2 · DUAS VELOCIDADES (alvo 10) ═══════════════════
    def b22(self):
        self.an("B2-2")
        cs, rs = self.cs, self.rs
        mot = MotDuas(0.9)
        tr = mot_troca(cs.mot)
        cs.mot = tr
        Yc = [2.5, 1.75, 1.0, 0.25, -0.5, -1.25, -2.0]
        ox, oy, ey = -7.0, -2.8, 0.28
        W_ = 5.0 * 3.0 / 3.2            # janela de 3,0 m (a mesma da cadeia)
        dX, dY = 0.24, 0.80
        xbc = np.round(np.arange(0.0, 3.0 + 1e-9, AE), 6)
        P_CIC = 4.2                      # a experiência recomeça a cada 4,2 s; a foto n sai no instante simulado 0,4·n
        t_ini = self.nq / FPS + 0.8      # T0: depois da subida da cadeia (0,8 s)
        rel = RelCiclos(self, t_ini, P_CIC, 6)
        cs._rel = (lambda f_: (lambda: f_))(rel)
        fotos, crp, grp, tl, conts = [], [], [], [], []
        for n, t in enumerate(np.arange(0, 2.01, 0.4)):
            X0, Y0 = ox + n * dX, oy + n * dY
            yb = duas(t, xbc, 0.9)[2]
            xx, yy = X0 + xbc / 3.0 * W_, Y0 + yb / AMP * ey
            dst = np.c_[xx, yy, np.zeros(len(xx))]
            src = np.c_[cs.X(xbc), cs.y0 + 3.9 + cs.sy * yb, np.zeros(len(xbc))]
            base = Line(P3(X0, Y0), P3(X0 + W_, Y0), stroke_width=1.0, color=PAPEL)
            lb = ta(("t = %s s" % f"{t:.1f}").replace(".", ","), 14, DIM, bold=False, minimo=17.0)
            poe_em(lb, X0 + W_ + 0.12, Y0 - 0.09, "left")
            lb._coluna = False
            T_n = t_ini + n * P_CIC + 0.4 * n
            fotos.append(Foto(self, n, src, dst, base, lb, T_n, dur=0.4, rel=rel, t_sim=float(t)))
            conts.append(dst[:, :2])
            xs_f = np.linspace(0, 3.0, 1500)
            ys_f = duas(t, xs_f, 0.9)[2]
            xg = 0.9 + VGB * t
            xpred = 0.9 + VFB * t
            xc_, hc_ = cristas_v(xs_f, ys_f, xpred - 0.12, xpred + 0.12)
            j = int(np.argmin(np.abs(xc_ - xpred)))
            grp.append(P3(X0 + xg / 3.0 * W_, Y0 + ey + 0.10))
            crp.append(P3(X0 + xc_[j] / 3.0 * W_, Y0 + hc_[j] / AMP * ey + 0.10))
        self.t_fotos = t_ini + 5 * P_CIC + 0.4 * 5 + 0.4
        bolas = np.vstack(conts)

        def cortada(pts, r=0.07, passo=0.012):
            """Polilinha cortada em ~8 px (0,07 u) em volta de cada conta das fotos."""
            pts = np.asarray([[p[0], p[1]] for p in pts])
            seg = []
            for p, q in zip(pts[:-1], pts[1:]):
                nn = max(2, int(np.hypot(*(q - p)) / passo))
                seg.append(np.linspace(p, q, nn))
            d = np.vstack(seg)
            m = VMobject()
            vivo, aberto = np.min(np.hypot(d[:, None, 0] - bolas[None, :, 0], d[:, None, 1] - bolas[None, :, 1]), axis=1) > r, False
            ini = True
            for p, v in zip(d, vivo):
                if v:
                    if not aberto:
                        if ini:
                            m.start_new_path(P3(p[0], p[1]))
                        else:
                            m.start_new_path(P3(p[0], p[1]))
                        aberto, ini = True, False
                    else:
                        m.add_points_as_corners([P3(p[0], p[1])])
                else:
                    aberto = False
            return m
        # B2-2.1 · a soma sobe e anda; pontos âmbar (crista) e ciano (máximo da envoltória); as fotos começam a voar
        self.b()
        tr.usa(mot, self, rt=0.8)
        self.add(*fotos)
        self.play(cs.dy.animate.set_value(3.9), rs.animate.shift(UP * 3.9), run_time=0.8)
        pts = Pontos(self, cs, VFB, ntrens=mot.n, auto=(0.15, 0.0), nome="B2-2")
        La = Lc([("@CRISTA: ", ANG), (r"\bar k", LIMA), "x-", (r"\bar\omega", VEL), ("t=", WH), ("@CONSTANTE", WH)], Yc[0])
        Lb = Lc([r"\Rightarrow\ ", vf_, "=", (r"\bar\omega", VEL), "/", (r"\bar k", LIMA)], Yc[1], x=COLX + 0.5)
        self.titulo_e(TITULOS["B2-2"], La, reserva=1.8)
        pts.ambs.clear()
        pts.ja_auto.clear()
        pts.gA.remove(*pts.gA.submobjects)
        pts.al.set_value(0.0)
        pts.atualiza()
        self.add(pts)
        self.play(pts.al.animate.set_value(1.0), run_time=0.4)
        self.escs(Lb, rmax=1.6)
        self.degrau("B2-2.1", "crista: k̄x − ω̄t = constante ⇒ v_φ = ω̄/k̄ (as fotos voam da cadeia, uma a uma)")
        # B2-2.2 · grupo: fase da envoltória constante ⇒ v_g = Δω/Δk (os ½ se cancelam)
        self.b()
        Lc_ = Lc([("@GRUPO: ", CIA), fr(r"\frac{\Delta k}{2}"), "x-", fw(r"\frac{\Delta\omega}{2}"), ("t=", WH), ("@CONSTANTE", WH)], Yc[2])
        Ld0 = Lc([r"\Rightarrow\ ", vg_, "=", CP(r"\frac{\Delta\omega/2}{\Delta k/2}", regras=((r"\Delta", WH),),
                  seqs=(((r"\Delta", r"\omega"), VEL), ((r"\Delta", "k"), LIMA)))], Yc[3], x=COLX + 0.5)
        Ld = Lc([r"\Rightarrow\ ", vg_, "=", (r"\Delta\omega", VEL), "/", (r"\Delta k", LIMA)], Yc[3], x=COLX + 0.5)
        r = self.ritmo_ate(Lc_, Ld0, extra_t=2.2)
        self.pena(Lc_, ritmo=r)
        self.pena(Ld0, ritmo=r)
        self.gmA("B2-2.2 ½ cancela", Ld0, Ld, rt=1.2)
        self.degrau("B2-2.2", "grupo: (Δk/2)x − (Δω/2)t = constante ⇒ v_g = (Δω/2)/(Δk/2) = Δω/Δk")
        # B2-2.3 · Δk → 0: v_g = dω/dk; as retas âmbar e ciano abrem em V sobre a cascata completa
        self.b()
        self.ate_t(self.t_fotos)
        self.play(pts.al.animate.set_value(0.0), run_time=0.3)
        for x in pts.get_family():
            x.clear_updaters()
        self.remove(pts)
        L3 = Lc([r"\Delta k\rightarrow0:\ ", vg_, "=", (r"d\omega", VEL), "/", ("dk", LIMA)], Yc[4])
        dg = VGroup(*[dot_m(CIA, 0.07).move_to(p) for p in grp])
        dc = VGroup(*[dot_m(ANG, 0.07).move_to(p) for p in crp])
        lg_ = cortada(grp).set_stroke(CIA, 2.4)
        lc_ = cortada(crp).set_stroke(ANG, 2.4)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dg], lag_ratio=0.15), LaggedStart(*[GrowFromCenter(d) for d in dc], lag_ratio=0.15), run_time=0.9)
        self.play(Create(lg_), Create(lc_), run_time=1.6, rate_func=linear)
        lgd = leg("FOTOS A CADA 0,4 s · LINHA ÂMBAR = UMA CRISTA · LINHA CIANO = O GRUPO", -7.0, -3.40)
        self.rotulos(lgd, ritmo=0.3)
        self.escs(L3, rmax=1.4, reserva=1.4)
        self.moldura_de(L3)
        self.degrau("B2-2.3", "Δk → 0: v_g = dω/dk; cascata: as retas âmbar e ciano saem do mesmo ponto e abrem em V")
        # leitura viva da cascata: um cursor de tempo percorre as duas retas (loop de 6 s)
        tau0 = self.tc()
        cur_a, cur_c = dot_m(ANG, 0.095), dot_m(CIA, 0.095)
        for d_, P__ in ((cur_a, crp), (cur_c, grp)):
            d_.add_updater((lambda PP: (lambda m: m.move_to(self._interp_poli(PP, ((self.tc() - tau0) % 6.0) / 5.0))
                                        .set_opacity(1.0 if ((self.tc() - tau0) % 6.0) < 5.0 else 0.0)))(P__))
            d_.update()
        self.add(cur_a, cur_c)
        # B2-2.4 · números: Δω/Δk = 1,11/1,57 ≈ 0,71 m/s
        self.b()
        L4 = Lc([la_, r"_1=0{,}38,\ ", la_, r"_2=0{,}42\,\mathrm{m}:"], Yc[5])
        L5 = Lc([(r"\Delta\omega", VEL), "/", (r"\Delta k", LIMA), r"=1{,}11/1{,}57\approx0{,}71\,\mathrm{m/s}"], Yc[6])
        self.escs(L4, L5, rmax=1.6)
        self.degrau("B2-2.4", "λ₁ = 0,38 m, λ₂ = 0,42 m: Δω/Δk = 1,11/1,57 ≈ 0,71 m/s")
        self.marca_fim("10_B2-2_cascata_duas_velocidades", antes=1.0)
        self.fecha_ancora(keep=())

    def _interp_poli(self, P_, u):
        u = min(1.0, max(0.0, u)) * (len(P_) - 1)
        i = min(len(P_) - 2, int(u))
        return P_[i] + (P_[i + 1] - P_[i]) * (u - i)

    # ═══════════════════ B2-3 · SECANTE E TANGENTE (alvo 11) ═══════════════════
    def b23(self):
        self.an("B2-3")
        pn = PainelWK(esc=1.0, L=6.0, h20=5.0)          # ω = 20 em y = 300 px (5,0 u acima do eixo), k em 6 u
        kt = ValueTracker(0.0)
        arco = pn.arco(lambda: kt.get_value())
        cur = cursor_k(pn, lambda: kt.get_value())
        k0 = KPI / 2
        w0 = float(wc(k0))
        vf0, vg0 = w0 / k0, V * math.cos(k0 * AE / 2)
        reta = pn.reta_lisa(kmax=21.0)
        teto = pn.teto()
        Yc = [2.2, 1.4, 0.6, -0.2]
        # B2-3.1 · painel, arco pelo cursor; secante e tangente no mesmo ponto, com os triangulinhos
        self.b()
        L1 = Lc([vf_, ("@ = INCLINAÇÃO DA RETA DA ORIGEM", ANG)], Yc[0])
        self.titulo_e(TITULOS["B2-3"], L1, extra=tuple(pn.entra(ritmo=0.25)))
        self.add(arco, cur)
        self.play(kt.animate(rate_func=smooth).set_value(KPI), run_time=3.0)
        cur.clear_updaters()
        self.remove(cur)
        self.play(Create(reta), Create(teto), run_time=1.0)
        rcl = tg("CORDA LISA", float(pn.kx(21.0)) + 0.12, float(pn.wy(21.0)) - 0.05, size=12.5, cor=WH, ha="left")
        self.rotulos(rcl, ritmo=0.4)
        pt = Dot(pn.P(k0, w0), radius=0.08, color=WH).set_z_index(8)
        self.play(GrowFromCenter(pt), run_time=0.3)
        sec = Line(pn.P(0, 0), pn.P(k0 + 3.0, vf0 * (k0 + 3.0)), stroke_width=2.6, color=ANG).set_z_index(6)
        tri_s = pn.triang(k0 - 5.0, w0 - 5.0 * vf0, 5.0, vf0, ANG, w=1.4)
        tri_s = VMobject().set_points_as_corners([pn.P(k0 - 5.0, w0 - 5.0 * vf0), pn.P(k0, w0 - 5.0 * vf0), pn.P(k0, w0)]).set_stroke(ANG, 1.4)
        lsec = linha([vf_, ("@ = INCLINAÇÃO", ANG)], size=22, tsize=13.5, caneta=True)
        poe_em(lsec, float(pn.kx(9.5)), float(pn.wy(5.2)), "left")
        self.play(Create(sec), run_time=1.0)
        self.play(Create(tri_s), run_time=0.5)
        self.rotulos(lsec, ritmo=0.45)
        tan = Line(pn.P(k0 - 9.0, w0 - 9.0 * vg0), pn.P(k0 + 9.0, w0 + 9.0 * vg0), stroke_width=2.6, color=CIA).set_z_index(6)
        tri_t = VMobject().set_points_as_corners([pn.P(k0, w0), pn.P(k0 + 5.0, w0), pn.P(k0 + 5.0, w0 + 5.0 * vg0)]).set_stroke(CIA, 1.4)
        ltan = linha([vg_, ("@ = TANGENTE", CIA)], size=22, tsize=13.5, caneta=True)
        poe_em(ltan, float(pn.kx(21.5)), float(pn.wy(12.0)) - 0.10, "left")
        self.play(GrowFromPoint(tan, pn.P(k0, w0)), run_time=1.0)
        self.play(Create(tri_t), run_time=0.5)
        self.rotulos(ltan, ritmo=0.45)
        L2 = Lc([vg_, ("@ = INCLINAÇÃO DA TANGENTE", CIA)], Yc[1])
        self.escs(L2, rmax=1.6)
        self.degrau("B2-3.1", "v_φ = inclinação da reta da origem (secante); v_g = inclinação da tangente")
        # B2-3.2 · corda lisa: reta pela origem; secante e tangente na mesma reta (os rótulos piscam uma vez)
        self.b()
        self.play(reta.animate.set_stroke(WH, 2.4, 1.0), run_time=0.6)
        pis = lambda m: m.animate(rate_func=there_and_back).set_opacity(0.6)   # noqa: E731
        self.play(pis(lsec), pis(ltan), run_time=0.8)
        L3 = Lc([("@CORDA LISA: ", WH), om_, "=", v_, k_, r"\ \Rightarrow\ ", vf_, "=", vg_, "=", v_], Yc[3])
        self.escs(L3, rmax=1.6)
        self.degrau("B2-3.2", "corda lisa: ω = v k ⇒ v_φ = v_g = v")
        self.marca_fim("11_B2-3_secante_tangente", antes=1.0)
        arco.clear_updaters()
        # o painel (com arco, reta, teto, ponto e tangente) continua no B3-1 (PB3)
        self.fecha_ancora(keep=(pn, arco, reta, teto, pt, tan))
