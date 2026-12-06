"""yt_0079 · PA = A1 bem-vindos, título e retomada (o livre morre) · R1 como você viu no ensino médio (alvos 03–04)."""
from k79 import *  # noqa: F401,F403


class PA(Base):
    CANTO = False

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # A1 · BEM-VINDOS, TÍTULO E RETOMADA (alvo 03)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("A1")
        lg = self.logo(4.2).move_to(P3(0.0, 2.2))
        bv = pend_txt(ta("BEM-VINDOS AO PARALLAX LAB", 20, WH).move_to(P3(0.0, 1.0)))
        cb = caneta(bv, ritmo=0.3)
        self.play(FadeOut(self.wm), FadeIn(lg), cb, run_time=min(1.4, cb.tot))
        self._reg_pena(bv)
        self.remove(self.wm)

        # Gatilho 0 (A.1): título + NESTE VÍDEO
        self.b()
        ep = pend_txt(ta("FÍSICA II · EP. 07", 20, TURQ).move_to(P3(0.0, 1.55)))
        t1 = pend_txt(ta("OSCILADOR FORÇADO,", 40, WH).move_to(P3(0.0, 0.70)))
        t2 = pend_txt(ta("TRANSIENTE E RESSONÂNCIA", 40, WH).move_to(P3(0.0, -0.05)))
        nv = pend_txt(ta("NESTE VÍDEO: QUEM MANDA NO RITMO É O MOTOR", 18, GEO).move_to(P3(0.0, -1.00)))
        self.play(FadeOut(bv), FadeOut(lg), run_time=0.35)
        self.remove(bv, lg)
        self.wm.set_opacity(0.45)
        self.play(FadeIn(self.wm), caneta(ep, ritmo=0.35), caneta(t1, ritmo=0.32), caneta(t2, ritmo=0.32), run_time=1.4)
        self._reg_pena(ep); self._reg_pena(t1); self._reg_pena(t2)
        self.pena(nv, ritmo=0.35)
        self.wait(1.2)
        self.marca("03_A1_titulo")

        # retomada: o título sai inteiro e entra a bancada SEM motor, solta de 1 u (12 cm), morrendo
        self.play(FadeOut(ep), FadeOut(t1), FadeOut(t2), FadeOut(nv), run_time=0.4)
        self.remove(ep, t1, t2, nv)
        self.add(self.h1)
        livre = IntegForc(0.0, b=B, x0=0.12, v0=0.0, tmax=40.0, f0=0.0, nome="A1 livre")
        bc, ap, rots = bancada_viva(self, 0.6, livre, nome="A1 livre", motor=False)
        bc.tau.muda(0.0)
        self.add(rots)
        self.play(ap.ver(), *E(rots, ritmo=0.4), *E(self.h1, ritmo=0.18), run_time=0.8)
        self.titulo("SOZINHO, ELE MORRE", rt=0.45)
        PX, PY = -3.0, -2.0
        pn = painel_eixos(PX, PY, 7.2, 1.05, hneg=1.05, rot_x="t", roty=(("x", X),))
        ts = np.linspace(0, 7.0, 80)
        envl = VGroup(*[pct(PX + ts, PY + sg * np.exp(-GAMMA * ts), HEAT, w=2.0, op=0.85) for sg in (1, -1)])
        cv = curva_cursor(lambda t: livre.x(t) / 0.12, bc.tau, PX, PY, 1.0, 1.0, X, 7.0, w=3.4, n=900)

        # Gatilho 1 (A.2): "a amplitude cai como uma exponencial" — solta e traça; SOZINHO, COM ATRITO: MORRE
        self.b()
        bc.tau.muda(1.0)
        self.add(pn, cv)
        self.play(*E(pn, ritmo=0.35), *E(envl, ritmo=0.4), run_time=0.9)
        a2 = tx("SOZINHO, COM ATRITO: MORRE", 0.5, -3.38, size=20, cor=WH)
        self.pena(a2, ritmo=0.4)
        self._fecha(antes=0.6)

        # ═══════════════════════════════════════════════════════════════════════
        # R1 · COMO VOCÊ VIU NO ENSINO MÉDIO (alvo 04)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("R1")
        sai = self.snap()
        for m in sai:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai], ap.some(), run_time=0.4)
        self.remove(*sai)
        ap.tira()
        card = RoundedRectangle(corner_radius=0.14, width=8.6, height=4.0).set_stroke(GEO, 2.0).set_fill(CARD, 0.96).move_to(P3(0.0, 0.5))
        tag_em = tx("ENSINO MÉDIO", -4.0, 2.15, size=14.5, cor=GEO, ha="left")
        self.titulo("COMO VOCÊ VIU NO ENSINO MÉDIO", rt=0.45, extra=(DrawBorderThenFill(card), *E(tag_em, ritmo=0.35)))

        # Gatilho 0 (R.1): RESSONÂNCIA: FREQUÊNCIA DA FORÇA = FREQUÊNCIA NATURAL (duas sublinhas) + duas ondinhas iguais
        self.b()
        tt = np.linspace(0, 1, 60)
        ic1 = VGroup(pc(-3.75 + 0.85 * tt, 1.62 + 0.11 * np.sin(2 * PI * 2 * tt), FC, w=2.6),
                     pc(-3.75 + 0.85 * tt, 1.28 + 0.11 * np.sin(2 * PI * 2 * tt), VEL, w=2.6))
        r1a = tx("RESSONÂNCIA: FREQUÊNCIA DA FORÇA", -2.6, 1.60, size=19, cor=WH, ha="left")
        r1b = tx("= FREQUÊNCIA NATURAL", -2.6, 1.20, size=19, cor=WH, ha="left")
        self.play(Create(ic1), run_time=0.6)
        t_w = self.tc()

        def anda_onda(g):
            ph = 6.0 * (self.tc() - t_w)
            g[0].set_points_as_corners([P3(-3.75 + 0.85 * u, 1.62 + 0.17 * math.sin(2 * PI * 2 * u - ph)) for u in tt])
            g[1].set_points_as_corners([P3(-3.75 + 0.85 * u, 1.28 + 0.17 * math.sin(2 * PI * 2 * u - ph)) for u in tt])   # final: as duas ondas oscilam juntas, na mesma fase
        ic1.add_updater(anda_onda)
        self.pena(r1a, r1b, ritmo=0.4)

        # Gatilho 1 (R.2): A AMPLITUDE FICA MÁXIMA + seta para cima
        self.b()
        # final (2.1·8): a seta de amplitude CRESCE e volta, em ciclos (a amplitude subindo até o máximo), sem efeito novo
        t_s2 = self.tc()
        ic2 = SetaViva(lambda: ((-3.3, 0.12), (-3.3, 0.12 + 0.95 * min(1.0, (self.tc() - t_s2) / 0.6) * (0.35 + 0.65 * (0.5 - 0.5 * math.cos(1.1 * (self.tc() - t_s2)))))), X, w=4.2, ponta=0.2, larg=0.16)
        r2 = tx("A AMPLITUDE FICA MÁXIMA", -2.6, 0.52, size=19, cor=X, ha="left")
        self.add(ic2)
        self.pena(r2, ritmo=0.4)

        # Gatilho 2 (R.3): TAÇA QUE QUEBRA, BALANÇO, PONTE + desenhinho da taça
        self.b()
        ic3 = VGroup(
            VMobject().set_points_as_corners([P3(-3.62, -0.02), P3(-3.55, -0.32), P3(-3.38, -0.44), P3(-3.22, -0.44), P3(-3.05, -0.32), P3(-2.98, -0.02)]).set_stroke(GEO, 2.4),
            seg((-3.3, -0.44), (-3.3, -0.72), GEO, 2.4), seg((-3.48, -0.74), (-3.12, -0.74), GEO, 2.4),
        )
        r3 = tx("TAÇA QUE QUEBRA, BALANÇO, PONTE", -2.6, -0.32, size=19, cor=WH, ha="left")
        self.play(Create(ic3), run_time=0.6)
        self.pena(r3, ritmo=0.4)

        # Gatilho 3 (R.4): selo ENSINO SUPERIOR
        self.b()
        ses = selo(0.0, -2.30, "ENSINO SUPERIOR: QUANTO CRESCE? COM QUE ATRASO? E ATÉ CRESCER?", TURQ, size=20.6)
        self.play(*E(ses, ritmo=0.35), run_time=1.0)
        self.ponte_log("R1 cartão ENSINO MÉDIO + selo ENSINO SUPERIOR")
        self.wait(1.0)
        self.marca("04_R1_ensino_medio")
        self.encerra(rt=0.4)
