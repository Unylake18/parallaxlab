"""yt_0086 · PH = H1 o que anda? (alvos 01–02). Corda larga (mão em x = −6,5, fio em y = 0,6, 4,5 m visíveis), régua de
0 a 4 m, cronômetro; a mão repete o pulso de referência a cada 6 s; na 2ª passada, a conta em 2,0 m com anel turquesa."""
from p86 import *  # noqa: F401,F403

XH, YH, LH = -7.0, 1.0, 4.5


class PH(C86P):
    CANTO = False

    def corpo(self):
        self.an("H1")
        rel = Relogio(self).liga(de=0.0)
        fo = Fonte(self, v=1.0, rel=rel)
        cd = CordaV(self, fo, xm=XH, yf=YH, Lm=LH, rot=(-7.0, -0.6 - 0.06), fade=0.15, nome="H1 corda larga")
        reg = regua_m(XH, 0.0, 4.0)
        cr = Crono(6.0, 3.0, fo.tdisp, cor_fn=cor_crono(fo))
        cr.alfa(0.0)
        self.add(cd, cr)
        self.play(*nasce_corda(self, cd), run_time=2.4)
        self.play(*E(reg, ritmo=0.35), UpdateFromAlphaFunc(cr, lambda m, a: m.alfa(a)), run_time=1.0)
        self.pena(cd.rot, ritmo=0.5)
        self.palco("H1 corda larga + régua + cronômetro", self.t, self.t, 0, 0)

        def pk_ok():
            p = fo.pico()
            return p if (fo.tdisp() > -0.3 and 0.35 < p < LH - 0.25) else None
        sv = SetaViva(lambda: None if pk_ok() is None else ((float(cd.X(pk_ok())) - 0.1, YH + 1.15),
                                                           (float(cd.X(pk_ok())) + 0.8, YH + 1.15)), VEL, w=2.6, ponta=0.16, larg=0.13)
        rv = seta_v_rot()
        rv.add_updater(lambda m: m.move_to(P3(float(cd.X(pk_ok())) + 1.05, YH + 1.13)).set_opacity(1.0)
                       if pk_ok() is not None else m.set_opacity(0.0))
        lin = [None]

        def frase(s):
            m = topo_txt(s)
            m.move_to(P3(0, -2.4))
            if lin[0] is not None:
                self.play(FadeOut(lin[0]), run_time=0.3)
                self.remove(lin[0])
            lin[0] = m
            self.esc(m, rmax=1.6)

        # Gatilho 0 (H.p1): o tranco — o pulso nasce da mão (a mão começa a mexer 2 s antes, ainda imperceptível)
        T_p1 = self.tq(0)
        self.agenda(fo, T_p1 + 1.8, 0.0, cedo=False)
        self.b()
        # a 2ª passada fica com t = 2,0 s logo depois de H.1 (alvo 01); depois a mão repete a cada 6 s
        self.agenda(fo, self.tq(1) + 2.4, 2.0, cedo=False)
        self.add(sv, rv)
        self.degrau("H.p1", "o pulso nasce da mão e corre a 1,0 m/s (3 u/s)")
        # Gatilho 1 (H.1)
        self.b()
        m1 = topo_txt("O PULSO ANDA 4 m EM 4 s")
        m1.move_to(P3(0, -2.4))
        lin[0] = m1
        self.pena(m1, ritmo=0.8)
        self.degrau("H.1", "o pulso anda 4 m em 4 s")
        ins = self.instantes_t(fo, 2.0, self.t + 1 / FPS, self.tb() - 0.3)
        if ins:
            self.ate_t(ins[-1])
            print(f"[marca-t] 01 pico em {fo.pico():.3f} m, t = {fo.tdisp():.3f} s")
            self.marca("01_H1_pulso")
        else:
            print("[marca] AVISO 01: sem passada em t = 2,0 s antes do H.p2")
        # Gatilho 2 (H.p2): 2ª passada olhando uma conta (x = 2,0 m): anel, rastro e chave 15 cm
        self.b()
        an_ = cd.anel(2.0)
        x2 = float(cd.X(2.0))
        i2 = int(np.argmin(np.abs(cd.xc - 2.0)))
        ymax = [YH]

        def up_r(m):
            y = cd.contas[i2].get_center()[1]
            ymax[0] = max(ymax[0], y)
            h = ymax[0] - YH
            if h < 0.02:
                m.set_opacity(0.0)
                return
            m.become(tracejado((x2, YH), (x2, ymax[0]), GEO, 1.6, 0.9, dash=0.07))
        rast = VMobject()
        rast.add_updater(up_r)
        self.add(rast)
        self.play(an_.animate.set_stroke(opacity=1.0), run_time=0.4)
        self.agenda(fo, round((self.alvo / FPS - 1.2) * FPS) / FPS, 1.5)
        ins = self.instantes_t(fo, 1.5, self.t, self.alvo / FPS - 1.0)
        # cota dupla laranja na vertical da conta (do repouso até a base da conta), com o rótulo 15 cm centrado acima dela
        def alt_conta():
            return float(cd.contas[i2].get_center()[1]) - 0.09

        def f_cota(sg):
            def f():
                top = alt_conta()
                if top - YH < 0.2 or cota_al.get_value() < 0.5:
                    return None
                mid = (YH + top) / 2
                return ((x2, mid), (x2, top if sg > 0 else YH))
            return f
        cota_al = ValueTracker(0.0)
        ch = VGroup(SetaViva(f_cota(1), X, w=1.8, ponta=0.13, larg=0.10), SetaViva(f_cota(-1), X, w=1.8, ponta=0.13, larg=0.10))
        r15 = Fm([(r"15\ \mathrm{cm}", X)], size=22, caneta=False)
        r15.move_to(P3(x2, 1.85))
        r15._coluna = False
        self.degrau("H.p2", "conta em x = 2,0 m com anel turquesa e rastro vertical")
        # Gatilho 3 (H.2)
        T_h2 = self.tq(3)
        if ins and ins[0] < T_h2 - 0.6:
            self.ate_t(ins[0])
            cota_al.set_value(1.0)
            self.play(*E(ch, ritmo=0.35), run_time=0.4)
            self.pena(r15, ritmo=0.35)
        self.b()
        frase("A CONTA SÓ SOBE E DESCE: 15 cm")
        if ch not in self.mobjects:
            ins = self.instantes_t(fo, 1.5, self.t, self.alvo / FPS - 1.0)
            if ins and ins[0] < self.tb() - 0.9:          # final: nunca passa do próximo gatilho (voz real)
                self.ate_t(ins[0])
            cota_al.set_value(1.0)
            self.play(*E(ch, ritmo=0.35), run_time=0.4)
            self.pena(r15, ritmo=0.35)
        self.degrau("H.2", "a conta só sobe e desce: 15 cm")
        # Gatilho 4 (H.3): a pergunta no topo
        self.b()
        tq = topo_txt("O QUE ANDA, SE NENHUMA CONTA SAI DO LUGAR?")
        self.esc(tq, rmax=1.6)
        self.degrau("H.3", "o que anda, se nenhuma conta sai do lugar?")
        self.marca_t(fo, 1.5, "02_H1_conta")
        self.fecha_ancora(antes=0.45)
