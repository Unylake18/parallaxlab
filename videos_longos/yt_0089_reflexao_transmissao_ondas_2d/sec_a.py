"""yt_0089 · PA = A1 bem-vindos, título e retomada (alvos 02–03) · R1 o que o ensino médio já diz (alvo 04)."""
from c89col import *  # noqa: F401,F403

YC, XE, SX, SYP = 1.5, -4.0, 1.5, 15.0


class PA(C89P):
    CANTO = False

    def corpo(self):
        self.a1()
        self.r1()

    # ═══════════════════ A1 (alvos 02–03) ═══════════════════
    def a1(self):
        self.an("A1")
        lg = self.logo(5.2)
        lg.move_to(P3(0.0, 1.3 + lg.height / 2))
        bv = pend_txt(ta("BEM-VINDOS AO PARALLAX LAB", 20, WH).move_to(P3(0.0, 0.55)))
        cb = caneta(bv, ritmo=0.3)
        self.play(FadeOut(self.wm), FadeIn(lg), cb, run_time=max(1.4, cb.tot))
        self._reg_pena(bv)
        self.remove(self.wm)
        # A.1 · EP, título e NESTE VÍDEO
        self.b()
        ep = pend_txt(ta("FÍSICA II · EP. 17", 18, TURQ).move_to(P3(0.0, -0.35)))
        t1 = pend_txt(ta("REFLEXÃO, TRANSMISSÃO E ONDAS EM 2D", 36, WH).move_to(P3(0.0, -1.05)))
        nv = pend_txt(ta("NESTE VÍDEO: O QUE A ONDA FAZ QUANDO O MEIO MUDA", 16, GEO).move_to(P3(0.0, -1.8)))
        self.play(caneta(ep, ritmo=0.35), caneta(t1, ritmo=0.3), run_time=1.6)
        self._reg_pena(ep)
        self._reg_pena(t1)
        self.pena(nv, ritmo=0.3)
        self.degrau("A.1", "título · neste vídeo: o que a onda faz quando o meio muda")
        self.ate_t(self.t + 1.4)
        self.marca("02_A1_titulo")
        self.ate_t(self.t + 1.0)
        self.play(*[FadeOut(m) for m in (lg, bv, ep, t1, nv)], run_time=0.45)
        self.remove(lg, bv, ep, t1, nv)
        self.wm.set_opacity(0.45)
        self.add(self.h1)
        self.play(FadeIn(self.wm), caneta(pend_txt(self.h1), ritmo=0.18), run_time=0.8)
        # retomada: corda da bancada inteira (sem emenda); dois pulsos se cruzam periodicamente (A.p1)
        T_m = self.alvo / FPS - 1.0                  # alvo 03: os dois pulsos sobrepostos
        T_p1 = self.tq(2)
        P = 6.0
        n = int((T_m - (self.t + 1.5)) // P)
        cruz = [T_m - i * P for i in range(0, n + 1)] + [T_m + P]
        Ag = 0.6 * A0
        cr = np.asarray(cruz)

        def yf(xs, t):
            xs = np.asarray(xs, float)
            return sum(gp(xs - V0 * (t - c)) - Ag / A0 * gp(xs + V0 * (t - c)) for c in cr)

        yf.spec = dict(k="cruz", cruz=[float(c) for c in cr], Ag=Ag, A=A0, L=LP)

        def f_(xs, t):
            return sum(gp(np.asarray(xs, float) - V0 * (t - c)) for c in cr)

        def g_(xs, t):
            return sum(-Ag / A0 * gp(np.asarray(xs, float) + V0 * (t - c)) for c in cr)
        rel = Relogio(self, t=0.0).liga(de=self.t)
        cd = CordaE(self, yf, rel, XE, SX, YC, SYP, -2.0, 2.0, "media", "media", passo=1 / 6, nome="A1", no_=False)
        cf = CurvaF(cd, f_, -2.0, 2.0, XR, w=1.8, op=0.95, dash=(0.09, 0.07))
        cg = CurvaF(cd, g_, -2.0, 2.0, XT, w=1.8, op=0.95, dash=(0.09, 0.07))

        def sobrepoe(m):
            t = rel()
            d = min(abs(2 * V0 * (t - c)) for c in cr)
            m.al.set_value(float(np.exp(-(d / (1.4 * LP)) ** 2)) if d < 2.6 * LP else 0.0)
        cf.add_updater(sobrepoe)
        cg.add_updater(sobrepoe)
        sr = SetaF((-6.2, 2.75), (-5.2, 2.75), VEL, w=2.2, ponta=0.15, larg=0.12)
        sl = SetaF((-1.8, 0.25), (-2.8, 0.25), VEL, w=2.2, ponta=0.15, larg=0.12)
        lgc = legenda(LEG10, -7.0, -0.2)
        col = Col(self, LIN)
        self.add(cd)
        self.titulo(TIT["A1"], rt=1.4, extra=(nasce(cd),))
        self.rotulos(lgc, ritmo=0.35)
        # A.2 · v = √(F_T/μ)
        L1 = col.lin([vv_, ("=", WH), RZ([FT, ("/", WH), mu_])])
        self.linha_b(L1, rmax=1.6)
        self.degrau("A.2", "v = √(F_T/μ)")
        # A.3 + A.p1 · y = f(x − vt) + g(x + vt); dois pulsos se cruzam
        L2 = col.lin([yy_, ("(x,t)=", WH), ("f", X), ("(x-", WH), vv_, ("t)+", WH), ("g", X), ("(x+", WH), vv_, ("t)", WH)])
        self.b()
        self.add(cf, cg)
        self.play(Create(sr), Create(sl), run_time=0.5)
        self.escs(L2, rmax=1.6)
        self.degrau("A.3", "y(x,t) = f(x − vt) + g(x + vt); os dois pulsos se cruzam (formas tracejadas só na sobreposição)")
        # A.4 · F_T = 2,0 N · μ₁ = 2,0 kg/m · v₁ = 1,0 m/s
        L3 = col.lin([FT, (r"=2{,}0\ \mathrm{N}\ \cdot\ ", WH), (r"\mu_1", MAS), (r"=2{,}0\ \mathrm{kg/m}\ \cdot\ ", WH), ("v_1", VEL), (r"=1{,}0\ \mathrm{m/s}", WH)])
        self.linha_b(L3, rmax=1.6)
        self.degrau("A.4", "F_T = 2,0 N · μ₁ = 2,0 kg/m · v₁ = 1,0 m/s")
        self.ate_t(T_m)
        self.marca("03_A1_retomada")
        self.fecha_ancora(keep=())

    # ═══════════════════ R1 · O QUE O ENSINO MÉDIO JÁ DIZ (alvo 04) ═══════════════════
    def r1(self):
        self.an("R1")
        Ar_ = 0.032
        cheg = [self.t + 2.4 + k * 5.4 for k in range(0, 8)]
        rel = Relogio(self, t=0.0).liga(de=self.t)
        cd = CordaE(self, y_ponta_pulsos(cheg, solta=False, A=Ar_), rel, -2.5, SX, YC, SYP, -3.0, 0.0, "media", None, passo=1 / 6, nome="R1", no_=False)
        par = parede_v(-2.5, YC, h=2.2, lado=1)
        lg = legenda(LEG10, -7.0, 0.05)
        card = cartao_em(0.6, 2.0, 1.0, oks=())
        box, tit, l1, l2, l3, chk = card
        # R.1 · cartão (1ª menção) e a 1ª regra
        self.b()
        self.add(cd)
        self.titulo(TIT["R1"], rt=0.9, extra=(nasce(cd), DrawBorderThenFill(par[0]), Create(par[1]), DrawBorderThenFill(box)))
        self.play(caneta(pend_txt(tit), ritmo=0.3), run_time=0.7)
        self.rotulos(lg, ritmo=0.3)
        self.escs(pend_txt(l1), rmax=0.9)
        self.ponte_log("cartão ENSINO MÉDIO (1ª menção)")
        self.degrau("R.1", "ponta presa: volta invertido")
        # R.2 · ponta solta
        self.b()
        self.escs(pend_txt(l2), rmax=0.9)
        self.degrau("R.2", "ponta solta: volta de pé")
        # R.3 · mudou de meio: f fica, λ muda
        self.b()
        self.escs(pend_txt(l3), rmax=0.9, reserva=2.4)
        self.degrau("R.3", "mudou de meio: f fica, λ muda")
        self.ate_t(self.tb() - 1.0)
        self.marca("04_R1_ensino_medio")
        # R.4 · o cartão encolhe para o mini-cartão (slot direito) e a pergunta pequena embaixo
        self.b()
        self.remove(box, tit, l1, l2, l3)
        self.add(card)
        alvo = cartao_em(*SLOTS["dir"], MINI_K)
        for m in alvo.get_family():
            if hasattr(m, "_txt") or hasattr(m, "_tex"):
                ja_escrita(m)
        self.play(Transform(card, alvo), run_time=1.0)
        pq = tx("POR QUÊ? E QUANTO VOLTA?", 6.02, -3.47, size=15, cor=GEO)
        pq._coluna = False
        self.rotulos(pq, ritmo=0.5)
        self.degrau("R.4", "cartão vai para o mini-cartão (slot direito); por quê? e quanto volta?")
        self.fecha_ancora(keep=())
