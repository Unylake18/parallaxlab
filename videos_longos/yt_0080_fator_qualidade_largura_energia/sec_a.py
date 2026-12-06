"""yt_0080 · PA = A1 bem-vindos, título e retomada · R1 como você viu no ensino médio (alvos 04–05)."""
from u80 import *  # noqa: F401,F403


class PA(Base):
    CANTO = False

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # A1 · BEM-VINDOS E TÍTULO + RETOMADA (alvo 04)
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
        ep = pend_txt(ta("FÍSICA II · EP. 08", 20, TURQ).move_to(P3(0.0, 1.55)))
        t1 = pend_txt(ta("FATOR DE QUALIDADE,", 40, WH).move_to(P3(0.0, 0.70)))
        t2 = pend_txt(ta("LARGURA E ENERGIA", 40, WH).move_to(P3(0.0, -0.05)))
        nv = pend_txt(ta("NESTE VÍDEO: UM NÚMERO PARA O TEMPO E PARA A LARGURA", 18, GEO).move_to(P3(0.0, -1.00)))
        self.play(FadeOut(bv), FadeOut(lg), run_time=0.35)
        self.remove(bv, lg)
        self.wm.set_opacity(0.45)
        self.play(FadeIn(self.wm), caneta(ep, ritmo=0.35), caneta(t1, ritmo=0.32), caneta(t2, ritmo=0.32), run_time=1.4)
        self._reg_pena(ep); self._reg_pena(t1); self._reg_pena(t2)
        self.pena(nv, ritmo=0.35)
        self.wait(2.0)

        # o título sai (~3 s) e o cabeçalho vai para o canto
        self.play(FadeOut(ep), FadeOut(t1), FadeOut(t2), FadeOut(nv), run_time=0.4)
        self.remove(ep, t1, t2, nv)
        self.add(self.h1)
        PX, PY = -3.0, -2.0
        WU = W0 / 3.0
        pn = painel_eixos(PX, PY, 6.3, 3.6, hneg=0.0, rot_x=W, roty=(("A", X),))
        pn[-1].set_color(VEL)
        cur = ValueTracker(0.0)
        self.play(*E(self.h1, ritmo=0.18), *E(pn, ritmo=0.3), run_time=0.6)
        cvs = []
        for c_, op, wd in ((1.0, 0.45, 2.4), (0.4, 0.7, 2.8), (0.2, 1.0, 3.4)):
            bb = b_fam(c_)
            cvs.append(curva_w(lambda v, bb=bb: amp(v, bb) / D, cur.get_value, lambda v: PX + v / WU, PY, 0.62, X, 0.0, 2 * W0, w=wd, op=op, n=900))

        # Gatilho 1 (A.2): painel da família nascendo da esquerda para a direita, sem números
        self.b()
        self.add(*cvs)
        self.play(cur.animate.set_value(2 * W0), run_time=3.2, rate_func=linear)
        # rótulos por fio fino: MENOS ATRITO (curva alta) · MAIS ATRITO (curva baixa) · ω₀ no eixo
        wpk = omega_pico(b_fam(0.2))
        pk_alta = (PX + wpk / WU, PY + amp(wpk, b_fam(0.2)) / D * 0.62)
        l_menos = tx("MENOS ATRITO", pk_alta[0] + 1.05, pk_alta[1] + 0.12, size=15, cor=WH, ha="left")
        fio1 = Line(P3(pk_alta[0] + 0.06, pk_alta[1] + 0.02), P3(l_menos.get_left()[0] - 0.05, l_menos.get_center()[1] - 0.02), stroke_width=1.0, color=WH)
        # ATRITO MÉDIO: rótulo em duas linhas dentro da folga entre a curva do meio e a baixa (ω = 1,1 ω₀), fio curto para cima
        wg = 0.97 * W0
        xg = PX + wg / WU
        y_meio = PY + amp(wg, b_fam(0.4)) / D * 0.62
        y_baixa = PY + amp(wg, b_fam(1.0)) / D * 0.62
        ym = (y_meio + y_baixa) / 2 + 0.02
        l_med = VGroup(tx("ATRITO", xg, ym + 0.1, size=12, cor=WH, minimo=14.0), tx("MÉDIO", xg, ym - 0.1, size=12, cor=WH, minimo=14.0))
        fio2 = Line(P3(xg, ym + 0.2), P3(xg, y_meio - 0.01), stroke_width=1.0, color=WH)
        tick_w0 = VGroup(seg((PX + 3.0, PY - 0.07), (PX + 3.0, PY + 0.07), DIM, 1.6), rot([(W_0, VEL)], PX + 3.0, PY - 0.32, size=22))
        self.play(*E(l_menos, l_med, tick_w0, ritmo=0.4), Create(fio1), Create(fio2), run_time=0.9)

        # Gatilho 2 (A.3)
        self.b()
        a3 = tx("MENOS ATRITO: MAIS ALTO E MAIS FINO", 0.0, -3.0, size=20, cor=WH)
        self.pena(a3, ritmo=0.4)
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("04_A1_titulo_retomada")
        self._fecha(antes=0.5)

        # ═══════════════════════════════════════════════════════════════════════
        # R1 · COMO VOCÊ VIU NO ENSINO MÉDIO (alvo 05)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("R1")
        sai_ = self.snap()
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        card = RoundedRectangle(corner_radius=0.14, width=8.8, height=4.1).set_stroke(GEO, 2.0).set_fill(CARD, 0.96).move_to(P3(0.0, 0.55))
        tag_em = selo(-3.55, 2.6, "ENSINO MÉDIO", GEO, size=13.5, h=0.38)
        self.titulo("COMO VOCÊ VIU NO ENSINO MÉDIO", rt=0.45, extra=(DrawBorderThenFill(card), *E(tag_em, ritmo=0.35)))
        XI, XT = -3.55, -2.75

        # Gatilho 0 (R.1): pico laranja
        self.b()
        tt = np.linspace(-1, 1, 80)
        ic1 = pc(XI - 0.4 + 0.8 * (tt + 1) / 2, 1.42 - 0.22 + 0.44 / (1 + 40 * tt ** 2), X, w=2.6)
        r1 = tx("RESSONÂNCIA: A AMPLITUDE FICA MÁXIMA", XT, 1.55, size=18, cor=X, ha="left")
        self.play(Create(ic1), run_time=0.5)
        self.pena(r1, ritmo=0.4)

        # Gatilho 1 (R.2): chama HEAT
        self.b()
        a = np.linspace(0, 2 * PI, 60)
        # chama: gota de contorno com língua lateral e chama interna
        fl = [(0.00, 0.42), (0.07, 0.28), (0.17, 0.12), (0.20, -0.04), (0.16, -0.20), (0.06, -0.30), (-0.06, -0.30), (-0.17, -0.20), (-0.21, -0.04),
              (-0.15, 0.10), (-0.08, 0.06), (-0.06, 0.20), (-0.02, 0.32)]
        chama = VGroup(VMobject().set_points_smoothly([P3(XI + 1.0 * a_, 0.55 + 1.0 * b_) for a_, b_ in fl + [fl[0]]]).set_stroke(HEAT, 2.4).set_fill(HEAT, 0.85),
                       VMobject().set_points_smoothly([P3(XI + 0.5 * a_, 0.47 + 0.5 * b_) for a_, b_ in fl + [fl[0]]]).set_stroke("#FFB36B", 1.4).set_fill("#FFB36B", 0.9))
        r2 = tx("O ATRITO TRANSFORMA ENERGIA EM CALOR", XT, 0.65, size=18, cor=HEAT, ha="left")
        self.play(DrawBorderThenFill(chama), run_time=0.5)
        self.pena(r2, ritmo=0.4)

        # Gatilho 2 (R.3): dial branco
        self.b()
        dial = VGroup(Circle(radius=0.24).set_stroke(WH, 2.2).move_to(P3(XI, -0.25)), seg((XI, -0.25), (XI + 0.15, -0.08), WH, 2.4))
        for k in range(5):
            an = math.radians(200 - 55 * k)
            dial.add(seg((XI + 0.29 * math.cos(an), -0.25 + 0.29 * math.sin(an)), (XI + 0.35 * math.cos(an), -0.25 + 0.35 * math.sin(an)), WH, 1.4))
        r3 = tx("SINTONIZAR O RÁDIO É ESCOLHER UMA FREQUÊNCIA", XT, -0.25, size=18, cor=WH, ha="left")
        self.play(Create(dial), run_time=0.5)
        self.pena(r3, ritmo=0.4)

        # Gatilho 3 (R.4): selo ENSINO SUPERIOR + pergunta
        self.b()
        ses = selo(0.0, -2.3, "ENSINO SUPERIOR", TURQ, size=16.5)
        pq = tx("QUÃO ALTO? QUÃO LARGO? QUANTA ENERGIA?", 0.0, -2.95, size=20, cor=WH)
        self.play(*E(ses, ritmo=0.35), run_time=0.8)
        self.pena(pq, ritmo=0.4)
        self.ponte_log("R1 cartão ENSINO MÉDIO + selo ENSINO SUPERIOR")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("05_R1_ensino_medio")
        # o cartão sai antes do B1-1 (o cabeçalho continua)
        self._fecha(antes=0.45)
        sai_ = self.snap()
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.wait(1 / FPS)
