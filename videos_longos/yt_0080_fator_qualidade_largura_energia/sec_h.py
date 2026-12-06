"""yt_0080 · PH = H1 gancho: água × ar, soltas, no ritmo e 5 % fora do ritmo (alvos 01–03)."""
from u80 import *  # noqa: F401,F403


class Seq:
    """x(τ) composto: parado em 0, puxado até x0 em tp s (suave) e solto (oscilação livre pela EDO)."""

    def __init__(self, livre, tp=0.6):
        self.lv, self.tp = livre, tp
        self.w, self.b, self.x0, self.v0 = 0.0, livre.b, livre.x0, 0.0
        self.solto = None

    def x(self, t):
        if self.solto is None:
            return 0.0 if t <= 0 else self.lv.x0 * suave(t / self.tp) if t < self.tp else self.lv.x0
        return self.lv.x(max(0.0, t - self.solto))

    def v(self, t):
        return 0.0 if self.solto is None else self.lv.v(max(0.0, t - self.solto))


class PH(Base):
    CANTO = False

    def corpo(self):
        self.an("H1")
        lva = integ_livre(0.10, B_AGUA, tmax=60.0, nome="H1 água livre 10 cm")
        lvr = integ_livre(0.10, B_AR, tmax=60.0, nome="H1 ar livre 10 cm")
        sa, sr = Seq(lva), Seq(lvr)
        ba, apa, ra = bancada_viva(self, 1.0, sa, nome="H1 água", D_=D_H1, liq="ÁGUA")
        br, apr, rr_ = bancada_viva(self, -2.0, sr, nome="H1 ar", D_=D_H1, liq="AR")
        perg = tx("POR QUE MENOS ATRITO DEIXA O PICO MAIS FINO?", 0.0, 3.05, size=24, cor=WH)
        # t = 0…9 s: a pergunta na caneta (≥ 4 s), os rótulos ÁGUA e AR entram um a um e a régua de 10 cm se desenha ao lado de cada bloco
        pre = VGroup()
        for piso in (1.0, -2.0):
            yr = piso + 1.05
            xf = EQ_B + 10 / U_CM
            pre.add(VGroup(seg((EQ_B, yr - 0.1), (EQ_B, yr + 0.1), X, 2.0), seg((EQ_B, yr), (xf, yr), X, 2.4), seg((xf, yr - 0.1), (xf, yr + 0.1), X, 2.0),
                           tx("10 cm", xf + 0.55, yr + 0.02, size=15, cor=X, bold=False, minimo=17.0)))
        cp = caneta(pend_txt(perg), ritmo=1.15)
        apa.al.set_value(1.0)
        apr.al.set_value(1.0)
        self.play(cp, run_time=cp.tot)
        self._reg_pena(perg)
        self.play(*E(ra, ritmo=0.5), run_time=0.9)
        self.play(*E(rr_, ritmo=0.5), run_time=0.9)
        self.play(*[Create(p_) for p_ in pre[0][:3]], run_time=0.7)
        self.play(*E(pre[0][3], ritmo=0.5), *[Create(p_) for p_ in pre[1][:3]], run_time=0.7)
        self.play(*E(pre[1][3], ritmo=0.5), run_time=0.6)

        # régua laranja do pico atual sobre cada bloco (y = piso + 1,05), do equilíbrio (−5) para a direita
        modo = {"v": "parado", "t0": 0.0}
        reguas = []
        for bc, piso, lv in ((ba, 1.0, lva), (br, -2.0, lvr)):
            yr = piso + 1.05
            st = {"pk": 0.0, "ult": None}

            def pico(bc=bc, lv=lv, st=st):
                tt = bc.tau()
                if modo["v"] == "parado":
                    return abs(bc.xm())
                if modo["v"] == "livre":
                    ts = tt - bc.ig.solto if bc.ig.solto is not None else 0.0
                    pk = [p for p in lv.picos(0.0, ts) if p[0] <= ts][:8]
                    return pk[-1][1] if pk else lv.x0
                st["pk"] = max(st["pk"], abs(bc.xm()))
                return st["pk"]
            g = VGroup(seg((EQ_B, yr - 0.1), (EQ_B, yr + 0.1), X, 2.0), seg((EQ_B, yr), (EQ_B + 0.01, yr), X, 2.4), seg((EQ_B, yr - 0.1), (EQ_B, yr + 0.1), X, 2.0))

            def up_g(g_, pico=pico, yr=yr):
                L_ = max(0.01, pico() / U_M)
                g_[1].put_start_and_end_on(P3(EQ_B, yr), P3(EQ_B + L_, yr))
                g_[2].put_start_and_end_on(P3(EQ_B + L_, yr - 0.1), P3(EQ_B + L_, yr + 0.1))
            g.add_updater(up_g)
            lab = tx("0,0 cm", EQ_B + 0.5, yr + 0.02, size=15, cor=X, bold=False, minimo=17.0)

            def up_l(m, pico=pico, yr=yr, st=st):
                v = pico()
                s_ = f"{v * 100:.2f}".replace(".", ",") + " cm" if v < 0.1 else f"{v * 100:.1f}".replace(".", ",") + " cm"
                if v >= 0.155 and v < 0.16:
                    s_ = f"{v * 100:.2f}".replace(".", ",") + " cm"
                if s_ != st["ult"]:
                    st["ult"] = s_
                    m.become(tx(s_, 0, yr + 0.02, size=15, cor=X, bold=False, minimo=17.0))
                    m._esc = True
                m.move_to(P3(EQ_B + max(0.01, v / U_M) + 0.15 + m.width / 2, yr + 0.02))
            lab.add_updater(up_l)
            reguas.append((g, lab, st))
        reg_all = VGroup(*[x for g, l, _ in reguas for x in (g, l)])

        # mostrador em caixa (x 3..6, y 1..2,2)
        caixa = RoundedRectangle(corner_radius=0.10, width=3.0, height=1.2).set_stroke(GEO, 2.0).set_fill(CARD, 0.85).move_to(P3(4.5, 1.6))
        mos = {"a": None, "b": None}

        def mostra(s1, s2, extra=()):
            a = tx(s1, 4.5, 1.88, size=17, cor=WH)
            b2 = s2 if isinstance(s2, Mobject) else tx(s2, 4.5, 1.32, size=16, cor=VEL)
            anims = [caneta(pend_txt(a), ritmo=0.4)]
            if isinstance(b2, Mobject) and not hasattr(b2, "_cnt"):
                anims.append(caneta(pend_txt(b2), ritmo=0.4))
            old = [m for m in (mos["a"], mos["b"]) if m is not None]
            if old:
                self.play(*[FadeOut(m) for m in old], run_time=0.35)
                self.remove(*old)
            self.play(*anims, *extra, run_time=0.8)
            mos["a"], mos["b"] = a, b2

        linha_h = {"v": None}

        def frase(s_):
            t = tx(s_, 3.5, -0.8, size=19, cor=WH)
            if linha_h["v"] is not None:
                self.play(FadeOut(linha_h["v"]), run_time=0.35)
                self.remove(linha_h["v"])
            self.pena(t, ritmo=0.4)
            linha_h["v"] = t

        # Gatilho 0 (H.p1): puxa os dois blocos 10 cm e solta; o contador começa
        self.b()
        self.play(DrawBorderThenFill(caixa), FadeOut(pre), run_time=0.5)
        self.remove(pre)
        for bc in (ba, br):
            bc.tau.segs = [(self.tc(), 0.0, 1.0, math.inf)]
        self.add(reg_all)
        self.play(*E(reg_all, ritmo=0.5), run_time=0.6)
        for bc in (ba, br):
            bc.ig.solto = bc.tau()
        modo["v"] = "livre"
        wd = math.sqrt(W0 ** 2 - (B_AGUA / (2 * M)) ** 2)
        Td = 2 * math.pi / wd
        t_solto = self.tc()
        cnt = tx("0 IDAS E VOLTAS", 4.5, 1.32, size=16, cor=VEL)
        cnt._cnt = True
        ult = {"n": 0}

        def up_c(m):
            n = min(8, int((self.tc() - t_solto) / Td + 1e-6))
            if n != ult["n"]:
                ult["n"] = n
                m.become(tx(f"{n} IDAS E VOLTAS", 4.5, 1.32, size=16, cor=VEL))
                m._esc = True
        mostra("SOLTAS DE 10 cm", cnt, extra=(caneta(pend_txt(cnt), ritmo=0.4),))
        cnt.add_updater(up_c)

        # Gatilho 1 (H.1)
        self.b()
        frase("SOLTAS: A ÁGUA PARA EM 8 IDAS E VOLTAS")
        self.ate_t(t_solto + 8 * Td + 1.2)
        self.marca("01_H1_soltas")
        pa, pr = lva.picos()[7][1], lvr.picos()[7][1]
        print(f"[din] H1 livres de 10 cm: 8º pico água {pa * 100:.3f} cm, ar {pr * 100:.3f} cm")

        # Gatilho 2 (H.p2): liga o motor — as duas já no estacionário
        self.b()
        cnt.clear_updaters()
        iga = integ_estac(W0, B_AGUA, tmax=120.0, D_=D_H1, nome="H1 água ω₀")
        igr = integ_estac(W0, B_AR, tmax=120.0, D_=D_H1, nome="H1 ar ω₀")
        ba.troca(iga)
        br.troca(igr)
        modo["v"] = "max"
        for _, _, st in reguas:
            st["pk"] = 0.0
        # um só "NO RITMO" (cartão); CURSO 0,5 cm ao lado do motor; a frase do ar colada à cota do ar
        old_ = [m for m in (mos["a"], mos["b"]) if m is not None]
        self.play(*[FadeOut(m) for m in old_], run_time=0.35)
        self.remove(*old_)
        a2 = tx("NO RITMO", 4.5, 1.6, size=17, cor=WH)
        mos["a"], mos["b"] = a2, None
        curso = tx("CURSO 0,5 cm", -6.6, 0.15, size=14, cor=GEO, ha="left", minimo=17.0)
        self.play(caneta(pend_txt(a2), ritmo=0.4), *E(curso, ritmo=0.4), run_time=0.8)

        # Gatilho 3 (H.2)
        self.b()
        if linha_h["v"] is not None:
            self.play(FadeOut(linha_h["v"]), run_time=0.35)
            self.remove(linha_h["v"])
            linha_h["v"] = None
        fr_ar = tx("O AR BALANÇA 4 VEZES MAIS", 0, 0, size=17, cor=AR_C, ha="left")
        lab_ar = reguas[1][1]
        fr_ar.add_updater(lambda m: m.move_to(P3(lab_ar.get_left()[0] + m.width / 2 - 0.35, lab_ar.get_center()[1] + 0.36)))
        fr_ar.move_to(P3(lab_ar.get_left()[0] + fr_ar.width / 2 - 0.35, lab_ar.get_center()[1] + 0.36))
        self.pena(fr_ar, ritmo=0.4)
        linha_h["v"] = fr_ar
        self.ate_t(self.t_gat("Só que agora o motor erra o ritmo") - 0.8)
        self.marca("02_H1_no_ritmo")
        print(f"[din] H1 no ritmo D=0,5 cm: água {amp(W0, B_AGUA, D_H1) * 100:.3f} cm, ar {amp(W0, B_AR, D_H1) * 100:.3f} cm")

        # 5 % fora do ritmo ("Mas agora o motor erra o ritmo")
        self.gat("Só que agora o motor erra o ritmo")
        ig9a = integ_estac(W95, B_AGUA, tmax=120.0, D_=D_H1, nome="H1 água 0,95ω₀")
        ig9r = integ_estac(W95, B_AR, tmax=120.0, D_=D_H1, nome="H1 ar 0,95ω₀")
        ba.troca(ig9a)
        br.troca(ig9r)
        for _, _, st in reguas:
            st["pk"] = 0.0
        w95 = linha([(r"\omega", VEL), "=", ("0{,}95", VEL), (r"\omega_0", VEL)], size=24)
        w95.move_to(P3(4.5, 1.32))
        mostra("5 % FORA DO RITMO", w95)

        # Gatilho 4 (H.3): 82 % e 31 % ao lado das réguas
        self.b()
        frase("5 % FORA: O AR PERDE DOIS TERÇOS")
        pcs = []
        for (g, lab, st), piso, s_ in zip(reguas, (1.0, -2.0), ("82 %", "31 %")):
            t = tx(s_, 0, piso + 1.07, size=15, cor=WH)
            t.add_updater(lambda m, lab=lab, piso=piso: m.move_to(P3(lab.get_right()[0] + 0.12 + m.width / 2, piso + 1.07)))
            pcs.append(t)
        self.play(*E(*pcs, ritmo=0.45), run_time=0.7)
        print(f"[din] H1 0,95ω₀ D=0,5 cm: água {amp(W95, B_AGUA, D_H1) * 100:.3f} cm ({amp(W95, B_AGUA) / amp(W0, B_AGUA) * 100:.1f} %), "
              f"ar {amp(W95, B_AR, D_H1) * 100:.3f} cm ({amp(W95, B_AR) / amp(W0, B_AR) * 100:.1f} %)")

        # Gatilho 5 (H.4): a pergunta do topo se transforma
        self.b()
        perg2 = tx("POR QUE QUEM DEMORA A PARAR É EXIGENTE COM O RITMO?", 0.0, 3.05, size=24, cor=WH)
        self.play(TransformMatchingShapes(perg, perg2), run_time=1.6)
        self.remove(perg)
        self.add(perg2)
        self.ponte_log("H.4 pergunta transformada (TransformMatchingShapes)")
        self.ate_t(self.alvo / FPS - 1.0)
        self.marca("03_H1_fora_pergunta")
        self.encerra(rt=0.4)
