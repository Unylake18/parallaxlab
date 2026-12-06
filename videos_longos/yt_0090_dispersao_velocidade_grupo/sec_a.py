"""yt_0090 · PA = A1 bem-vindos, título e o que a gente já sabe (alvos 02–03) · R1 o que vem pronto (alvo 04).
Retomada na corda LISA (ω = v k): duas senoides (λ = 2,0 m em y = 2,2 e λ = 0,50 m em y = 0,6) a 1,0 m/s, com as duas
cristas marcadas sempre no mesmo x e a linha vertical tracejada branca andando junto. R1: a senoide λ = 0,80 m que o B1-1
transforma em cadeia (relógio gravado em qa_ped/PA_rel_fim.json)."""
from p90 import *  # noqa: F401,F403
from p90 import _base_y  # noqa: F401
from sec_b1 import FaseR1

XC0 = 0.4          # as cristas marcadas andam de 0,4 a 2,4 m e recomeçam na crista comum seguinte (a cada 2,0 m)


class PA(C90P):
    CANTO = False

    def corpo(self):
        self.a1()
        self.r1()

    # ═══════════════════ A1 (alvos 02–03) ═══════════════════
    def a1(self):
        self.an("A1")
        lg = self.logo(4.2)
        lg.move_to(P3(0.0, 1.55 + lg.height / 2))
        bv = pend_txt(ta("BEM-VINDOS AO PARALLAX LAB", 20, WH).move_to(P3(0.0, 1.20)))
        cb = caneta(bv, ritmo=0.3)
        self.play(FadeOut(self.wm), FadeIn(lg), cb, run_time=max(1.4, cb.tot))
        self._reg_pena(bv)
        self.remove(self.wm)
        # A.1 · EP, título e NESTE VÍDEO
        self.b()
        self.play(FadeOut(bv), run_time=0.3)
        self.remove(bv)
        ep = pend_txt(ta("FÍSICA II · EP. 18", 20, TURQ).move_to(P3(0.0, 0.95)))
        t1 = pend_txt(ta("DISPERSÃO E VELOCIDADE DE GRUPO", 40, WH).move_to(P3(0.0, 0.20)))
        nv = pend_txt(ta("NESTE VÍDEO: QUANDO A CRISTA E A ONDA ANDAM COM VELOCIDADES DIFERENTES", 17, DIM).move_to(P3(0.0, -0.65)))
        self.play(caneta(ep, ritmo=0.35), caneta(t1, ritmo=0.3), run_time=1.4)
        self._reg_pena(ep)
        self._reg_pena(t1)
        self.pena(nv, ritmo=0.35)
        self.degrau("A.1", "título · neste vídeo: quando a crista e a onda andam com velocidades diferentes")
        T_a2 = self.tq(1)
        self.ate_t(min(self.t + 2.0, T_a2 - 6.8))
        self.marca("02_A1_titulo")
        self.ate_t(min(self.t + 1.2, T_a2 - 5.6))
        self.play(*[FadeOut(m) for m in (lg, ep, t1, nv)], run_time=0.45)
        self.remove(lg, ep, t1, nv)
        self.wm.set_opacity(0.45)
        self.add(self.h1)
        self.play(FadeIn(self.wm), caneta(pend_txt(self.h1), ritmo=0.18), run_time=0.8)
        # retomada na corda lisa
        rel = Relogio(self, t=0.0).liga()
        st = {"tref": 0.0}

        def xcr(t):
            return XC0 + ((t - st["tref"]) * V) % 2.0

        def f_seno(lam, xs, t):
            k = 2 * math.pi / lam
            return AMP * np.cos(k * (xs - XC0 - V * (t - st["tref"])))
        xd = np.round(np.arange(0.0, 3.0 + 1e-9, 0.02), 6)
        xm = np.round(np.arange(0.0, 3.0 + 1e-9, 1 / 6), 6)
        cads, ambs = [], []
        for lam, y0 in ((2.0, 2.2), (0.5, 0.6)):
            mo = mot_func((lambda L_: (lambda xs, t: f_seno(L_, xs, t)))(lam), xd)
            c = Cadeia(self, ESTREITO, mo, rel, xb=xm, lisa=True, mf=0, y0=y0, nome=f"A1 lisa {lam}")
            cads.append(c)
        rl = [rot_m([la_, (r"=2{,}0\,\mathrm{m}" if lam == 2.0 else r"=0{,}50\,\mathrm{m}", WH)], -7.2, y0 + 0.62, size=19)
              for lam, y0 in ((2.0, 2.2), (0.5, 0.6))]

        def op_ciclo(t):
            u = ((t - st["tref"]) * V) % 2.0
            return float(min(1.0, u / 0.15, (2.0 - u) / 0.15))
        for c, y0 in zip(cads, (2.2, 0.6)):
            d = dot_m(ANG, 0.085)
            d.add_updater((lambda c_, y0_: (lambda m: m.move_to(P3(float(c_.X(xcr(rel()))), y0_ + c_.sy * AMP + 0.20)).set_opacity(op_ciclo(rel()))))(c, y0))
            d.update()
            ambs.append(d)
        vl = DashedLine(P3(0, 0.2), P3(0, 2.95), dash_length=0.10, dashed_ratio=0.5).set_stroke(WH, 1.3, 0.7)
        vl.add_updater(lambda m: m.move_to(P3(float(ESTREITO.X(xcr(rel()))), 1.575)).set_stroke(WH, 1.3, 0.7 * op_ciclo(rel())))
        vl.update()
        emp = tg("AS CRISTAS ANDAM EMPARELHADAS", -3.8, -0.55, size=13.0)
        lgc = leg("VISTA DE CIMA · MESA LISA · CORDA LISA", -7.6, -3.42)
        self.add(*cads)
        self.titulo(TITULOS["A1"], rt=1.2, extra=tuple(c.nasce(1.4) for c in cads))
        self.rotulos(*rl, lgc, ritmo=0.35)
        self.play(*[GrowFromCenter(d) for d in ambs], Create(vl), run_time=0.6)
        self.add(*ambs, vl)
        self.rotulos(emp, ritmo=0.35)
        # A.2 · v = √(F_T/μ) = 1,0 m/s
        self.b()
        L1 = Lc([v_, "=", RZ([FT_, "/", mu_]), r"=1{,}0\,\mathrm{m/s}"], 1.75)
        self.escs(L1, rmax=1.6)
        self.degrau("A.2", "v = √(F_T/μ) = 1,0 m/s")
        # A.3 · v_φ = ω/k · VELOCIDADE DE FASE
        self.b()
        L2 = Lc([vf_, "=", om_, "/", k_, ("@  VELOCIDADE DE FASE", GEO)], 1.0)
        self.escs(L2, rmax=1.6)
        self.degrau("A.3", "v_φ = ω/k: velocidade de fase")
        # A.4 · na corda lisa, toda senoide anda a 1,0 m/s
        self.b()
        L3 = Lc([("@LISA: TODA SENOIDE ANDA A 1,0 m/s", WH)], 0.25)
        self.escs(L3, rmax=1.6)
        self.degrau("A.4", "lisa: toda senoide anda a 1,0 m/s (cristas emparelhadas)")
        self.marca_fim("03_A1_retomada", antes=1.0)
        self.fecha_ancora(keep=())

    # ═══════════════════ R1 · O QUE VEM PRONTO (alvo 04) ═══════════════════
    def r1(self):
        self.an("R1")
        rel = Relogio(self, t=0.0).liga()
        self.rel = rel
        mot = FaseR1()
        cad = Cadeia(self, ESTREITO, mot, rel, lisa=True, mf=0, nome="R1 lisa")
        card = cartao_em(mini=False)
        box, tit, l1, l2 = card
        pend_txt(l1)
        pend_txt(l2)
        self.add(cad)
        # R.1 · v = λ f (o cartão nasce com a corda lisa)
        self.b()
        self.titulo(TITULOS["R1"], rt=0.9, extra=(cad.nasce(1.0), DrawBorderThenFill(box, run_time=0.9)))
        for m in (l1, l2):
            m._em_caneta = False
        self.rotulos(tit, ritmo=0.35)
        self.escs(l1, rmax=1.2)
        self.degrau("R.1", "ensino médio: v = λ f")
        # R.2 · v só depende do meio
        self.b()
        self.escs(l2, rmax=1.2)
        self.degrau("R.2", "ensino médio: v só depende do meio")
        # R.3 · e se v depender de λ? (o cartão vai para o canto)
        self.b()
        es = linha([("@E SE ", GEO), v_, ("@ DEPENDER DE ", GEO), la_, ("@?", GEO)], size=22, tsize=13.0)
        centro(es, 3.5, -1.62)
        self.escs(es, rmax=1.0, reserva=5.0)
        self.degrau("R.3", "e se v depender de λ?")
        self.ate_t(self.t + 0.8)
        self.marca("04_R1_ensino_medio")
        mini = cartao_em(mini=True)
        for m in mini.get_family():
            if hasattr(m, "_tex") or hasattr(m, "_txt"):
                m._esc = True
        self.remove(box, tit, l1, l2)
        self.add(card)
        self.play(Transform(card, mini), FadeOut(es), run_time=1.0)
        self.remove(es, card)
        self.add(mini)
        self.persiste(cad, mini)
        self.ate_t(self.alvo / FPS)
        print(f"[rel-fim] PA corda em t = {rel():.4f} s")
        self.fecha_lote(rel())
