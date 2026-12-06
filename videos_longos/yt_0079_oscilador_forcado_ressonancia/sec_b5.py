"""yt_0079 · PB5 = B5-1 máquina de lavar · B5-2 a taça de cristal (Three.js em perspectiva) · B5-3 carro, alto-falante, rádio, ponte (alvos 19–21)."""
from k79 import *  # noqa: F401,F403

ZETA = 0.12
R_MAX = 5.9 / 1.6


def a_desb(r):
    """Resposta à massa desbalanceada (esquemática): r²/√((1 − r²)² + (2ζr)²)."""
    return r * r / math.sqrt((1 - r * r) ** 2 + (2 * ZETA * r) ** 2)


class PB5(Base):
    ANTES = "FORA DO RITMO: BATIMENTO"

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # B5-1 · MÁQUINA DE LAVAR: PASSAR PELA RESSONÂNCIA (alvo 19)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B5-1")
        OX, OY, SXr, SYa = 0.9, -3.0, 1.6, 0.55       # v3: gráfico 6,3 × 2,6 u em (0,9; −3,0); r = 1 em x = 1,6 u
        pa = painel_eixos(OX, OY, 6.1, 2.6, hneg=0.0, rot_x=r"\omega", roty=(("A", X),))
        pa[4].set_color(VEL)
        rr = np.linspace(0.0, R_MAX, 700)
        curva = pc(OX + rr * SXr, OY + np.array([a_desb(r) for r in rr]) * SYa, X, w=3.4)
        pat = DashedLine(P3(OX + 1.2 * SXr, OY + SYa), P3(OX + 6.0, OY + SYa), dash_length=0.06, dashed_ratio=0.4, stroke_width=1.6, color=GEO).set_stroke(opacity=0.8)
        nota = tx("CURVA ESQUEMÁTICA", OX + 4.3, OY + 2.3, size=16, cor=GEO)
        ass0 = tracejado((OX + SXr, OY), (OX + SXr, OY + 2.45), VEL, 1.6, 0.8)
        rw0 = rot([(r"\omega_0", VEL)], OX + SXr, OY - 0.3, size=22)
        r_ = ValueTracker(0.0)
        ang = {"a": 0.0, "t": None}

        def ang_t():
            t = self.tc()
            if ang["t"] is None:
                ang["t"] = t
            dt = t - ang["t"]
            ang["t"] = t
            ang["a"] += dt * min(14.0, 1.0 + 11.0 * r_.get_value() / R_MAX * 1.6)
            return ang["a"]

        st_m = {"a": 0.0}

        def maq():
            a = st_m["a"]
            amp_ = 0.14 * math.exp(-((r_.get_value() - 1.0) / 0.32) ** 2) + 0.010     # v2: a caixa só treme perto do ω₀
            return [o_maquina(-4.55, -0.25, dx=amp_ * math.cos(a), dy=0.5 * amp_ * math.sin(a), rz=0.08 * amp_ * math.sin(a), ang=a, sc=1.5, w=3.0, h=3.07)]

        upd = Mobject()
        upd.add_updater(lambda m: st_m.__setitem__("a", ang_t()))
        ap_m = Ap(self, maq)
        cur = Dot(P3(OX, OY), radius=0.08, color=VEL)
        cur.add_updater(lambda m: m.move_to(P3(OX + r_.get_value() * SXr, OY + a_desb(r_.get_value()) * SYa)))
        lin_c = Line(P3(OX, OY), P3(OX, OY), stroke_width=1.4, color=VEL).set_stroke(opacity=0.6)
        lin_c.add_updater(lambda m: m.put_start_and_end_on(P3(OX + r_.get_value() * SXr, OY), P3(OX + r_.get_value() * SXr, OY + a_desb(r_.get_value()) * SYa)))
        def mk_rpm(s_):
            return pilula(tx(s_, 0.0, 0.0, size=22, cor=VEL), px_=0.12, py_=0.07)   # final: pílula escura opaca (≥ 12 px do traço)

        rpm = mk_rpm("0 rpm")
        ult = ["0"]

        def up_rpm(m):
            v = int(round(1200 * r_.get_value() / R_MAX / 10.0)) * 10
            s_ = f"{v:,}".replace(",", ".") + " rpm"
            if s_ != ult[0]:
                ult[0] = s_
                m.become(mk_rpm(s_))
            rv = r_.get_value()
            px_pt = OX + rv * SXr
            hw_ = m.width / 2 + 0.08
            # final: o rótulo fica do lado em que a curva é mais baixa (esquerda na subida, direita na descida), acima do traço
            cx = px_pt + (-hw_ if rv < 1.0 else hw_)
            cx = min(6.45 - hw_, max(OX + hw_ + 0.15, cx))
            r0_, r1_ = max(0.0, (cx - hw_ - OX) / SXr), (cx + hw_ - OX) / SXr
            top = max(a_desb(r) for r in np.linspace(r0_, min(r1_, R_MAX), 14))
            m.move_to(P3(cx, OY + top * SYa + 0.5))
            m._cx = cx
        rpm.add_updater(up_rpm)
        lead = Line(P3(0, 0), P3(0, 1), stroke_width=1.4, color=VEL).set_stroke(opacity=0.6)
        lead.add_updater(lambda m: m.put_start_and_end_on(P3(OX + r_.get_value() * SXr, OY + a_desb(r_.get_value()) * SYa + 0.1),
                                                          P3(min(rpm.get_right()[0] - 0.1, max(rpm.get_left()[0] + 0.1, OX + r_.get_value() * SXr)), rpm.get_bottom()[1])))   # linha de chamada ponto → rótulo
        self.add(pa)
        self.emenda("A MÁQUINA DE LAVAR", keep=(pa,), entra=(ap_m.ver(), *E(pa, ritmo=0.35)), rt=0.7)
        self.add(upd)
        self.add(curva, lin_c, cur)
        self.play(Create(curva), Create(pat), Create(ass0), *E(rw0, nota, ritmo=0.4), GrowFromCenter(cur), run_time=1.2)
        self.add(lead, rpm)
        tA_, tP_, tF_ = self.t, self.tb(2), self.alvo / FPS - 3.0

        def r_de_t(m):
            t = self.tc()
            if t < tP_:
                v = 0.78 * (t - tA_) / max(1.0, tP_ - tA_)
            elif t < tP_ + 3.0:
                v = 0.78 + (1.45 - 0.78) * (t - tP_) / 3.0
            else:
                u = min(1.0, (t - tP_ - 3.0) / max(1.0, tF_ - tP_ - 3.0))
                v = 1.45 + (R_MAX - 1.45) * (u * u * (3 - 2 * u))
            m.set_value(max(0.0, v))
        r_.add_updater(r_de_t)
        self.add(r_)

        # Gatilho 0 (B5-1.1): SUSPENSÃO: ALGUNS Hz   (o cursor sobe devagar por baixo)
        self.b()
        m1 = col(2.95, [("@SUSPENSÃO: ALGUNS Hz", WH)], x=0.9)
        self.esc(m1)

        # Gatilho 1 (B5-1.2): CENTRIFUGAÇÃO: 1.200 rpm = 20 Hz
        self.b()
        m2 = col(2.2, [("@CENTRIFUGAÇÃO:", WH), ("@1.200 rpm = 20 Hz", VEL)], x=0.9)
        self.esc(m2)

        # Gatilho 2 (B5-1.p1): "passa pelo pico" — o cursor cruza o pico e a máquina chacoalha
        self.b()

        # Gatilho 3 (B5-1.3): ω ≫ ω₀: INÉRCIA MANDA, CALMA
        self.b()
        m3 = col(1.45, [(r"\omega", VEL), (r"\gg", WH), (r"\omega_0", VEL), ("@: INÉRCIA MANDA, CALMA", WH)], x=0.9)
        self.esc(m3)
        self.ate_t(self.alvo / FPS - 0.6)
        self.marca("19_B5-1_maquina_lavar")
        self._fecha(antes=0.5)

        # ═══════════════════════════════════════════════════════════════════════
        # B5-2 · A TAÇA DE CRISTAL (Three.js em perspectiva) (alvo 20)
        # ═══════════════════════════════════════════════════════════════════════
        rpm.clear_updaters()
        r_.clear_updaters()
        upd.clear_updaters()
        self.remove(upd)
        self.an("B5-2")
        cam = {"el": 90.0}
        eps = {"e": 0.025, "trinca": 0.0, "para": False}
        t0b = self.tc()

        def kk():
            if eps["para"]:
                return 0.0
            return eps["e"] * math.cos(2 * math.pi * (self.tc() - t0b))

        ap_t = Ap(self, lambda: [o_taca(cam["el"], kk(), trinca=eps["trinca"])])

        def log_t(m):
            q = round(self.tc() * FPS)
            if not self.esp_log or self.esp_log[-1][0] != q:
                self.esp_log.append((q, round(cam["el"], 4), round(kk(), 5), round(eps["e"], 5), round(eps["trinca"], 3)))
        ulog = Mobject()
        ulog.add_updater(log_t)
        leg = tx("DEFORMAÇÃO EXAGERADA · CÂMERA LENTA", TACA_SX / 120.0, -3.37, size=18, cor=GEO)   # v3: 18 pt abaixo da taça, entra junto com ela
        QX, QY = 2.0, -3.0
        pq = painel_eixos(QX, QY, 4.0, 2.1, hneg=0.0, rot_x=r"\omega", roty=(("A", X),))
        pq[4].set_color(VEL)
        bt = 0.05
        wq = np.linspace(0.0, 2.0, 600)
        fq = lambda w: 1.0 / math.sqrt((1 - w * w) ** 2 + (bt * w) ** 2) / (1.0 / bt) * 1.9   # noqa: E731  (pico estreito, 1,9 u)
        cq = pc(QX + wq * 2.0, QY + np.array([fq(w) for w in wq]), X, w=3.0)
        self.emenda("A TAÇA DE CRISTAL", entra=(ap_t.ver(), self.semret_op.animate.set_value(1.0), caneta(pend_txt(leg), ritmo=0.4)), rt=0.8)
        self._reg_pena(leg)
        self.add(ulog)

        # Gatilho 0 (B5-2.1): MODO DA BORDA: ALGUMAS CENTENAS DE Hz
        self.b()
        n1 = col(2.5, [("@MODO DA BORDA:", WH)], x=2.0)
        n1b = col(2.05, [("@ALGUMAS CENTENAS DE Hz", WH)], x=2.0)
        self.esc(n1, n1b)

        # Gatilho 1 (B5-2.p1): "vira elipse" — a borda deforma; câmera de cima 3 s, depois gira até 35° em 3 s
        self.b()
        eps["e"] = 0.05
        t_c = self.tc() + 2.5

        def up_cam(m):
            u = min(1.0, max(0.0, (self.tc() - t_c) / 3.0))
            cam["el"] = 90.0 - 55.0 * (u * u * (3 - 2 * u))
        ucam = Mobject()
        ucam.add_updater(up_cam)
        self.add(ucam)
        # v2: vista de cima FIXA ao lado (Manim): anel em repouso tracejado + anel deformado de 2 lóbulos (ε visual = 1,4 × ε da taça) + ponto violeta no lóbulo
        phis = np.linspace(0, 2 * math.pi, 121)
        RC = (0.0, 1.0)

        def r_anel(phi):
            ev = 0.0 if eps["para"] else 1.4 * eps["e"] * math.cos(2 * math.pi * (self.tc() - t0b))
            return 1.0 * (1 + ev * math.cos(2 * phi))
        rest = DashedVMobject(Circle(radius=1.0).move_to(P3(*RC)), num_dashes=44).set_stroke(GEO, 1.8, 0.85)
        anel = VMobject().set_stroke(MOLD, 3.2)
        anel.add_updater(lambda m: m.set_points_as_corners([P3(RC[0] + r_anel(p) * math.cos(p), RC[1] + r_anel(p) * math.sin(p)) for p in phis]))
        lobo = Dot(radius=0.08, color=VEL)
        lobo.add_updater(lambda m: m.move_to(P3(RC[0] + r_anel(0.0), RC[1])))
        vc = tx("VISTA DE CIMA", 0.0, -0.35, size=16, cor=GEO)
        self.add(anel, lobo)
        self.play(Create(rest), *E(vc, ritmo=0.4), GrowFromCenter(lobo), run_time=0.8)

        # Gatilho 2 (B5-2.2): POUCO ATRITO: PICO ALTO + painel A(ω) estreito
        self.b()
        n2 = col(1.35, [("@POUCO ATRITO: PICO ALTO", X)], x=2.0)
        self.add(pq)
        self.play(*E(pq, ritmo=0.35), Create(cq), run_time=1.0)
        self.esc(n2)

        # Gatilho 3 (B5-2.p2): "Se alguém canta exatamente nessa nota" — arcos de som; ε cresce; ponto sobe pelo pico
        self.b()
        t_s = self.tc()
        env = lambda: 0.05 + 0.05 * (1 - math.exp(-(self.tc() - t_s) / 3.0))   # noqa: E731

        def up_e(m):
            if not eps["para"]:
                eps["e"] = env()
        ue = Mobject()
        ue.add_updater(up_e)
        self.add(ue)
        arcos = VGroup()
        for i in range(3):
            a_ = Arc(radius=0.6, start_angle=-0.5, angle=1.0).set_stroke(FC, 3.4)
            arcos.add(a_)

        def up_arcos(g):
            for i, a_ in enumerate(g):
                u = ((self.tc() - t_s) * 0.7 + i / 3) % 1.0
                a_.become(Arc(radius=0.5 + 0.7 * u, start_angle=-0.6, angle=1.2, arc_center=P3(-7.3, 0.5)).set_stroke(FC, 3.4, opacity=0.95 * (1 - u) * min(1.0, (self.tc() - t_s) * 2)))   # v3: arcos afastados do vidro, raios 0,5 a 1,2
        arcos.add_updater(up_arcos)
        cam0 = cam_taca(35.0)

        def pphi(k_):
            return proj_taca(taca_pt(0.0, TACA_Y_BORDA, k_), cam0)[0]

        sd = VGroup(SetaF((0, 0), (0.1, 0), X, w=2.6, ponta=0.13, larg=0.11), SetaF((0.1, 0), (0, 0), X, w=2.6, ponta=0.13, larg=0.11))

        def up_sd(g):
            e_ = eps["e"] if not eps["para"] else 0.0
            a = pphi(-e_)
            b = pphi(e_)
            yy = a[1] + 0.32
            if abs(b[0] - a[0]) < 0.05:
                g.set_opacity(0)
                return
            g[0].poe((a[0] + (b[0] - a[0]) / 2, yy), (b[0], yy))
            g[1].poe((a[0] + (b[0] - a[0]) / 2, yy), (a[0], yy))
            g.set_opacity(1)
        sd.add_updater(up_sd)

        def w_pt():
            u = min(1.0, max(0.0, (eps["e"] - 0.05) / 0.05)) if not eps["para"] else 1.0
            return 0.80 + 0.2 * u

        pv = Dot(radius=0.08, color=VEL)
        pv.add_updater(lambda m: m.move_to(P3(QX + 2.0 * w_pt(), QY + fq(w_pt()))))
        lg_ = Dot(radius=0.075, color=VEL)      # v2: sem linha-guia longa; um ponto no anel e um ponto na curva, os dois violeta
        lg_.add_updater(lambda m: m.move_to(P3(*pphi(kk()), 0)))
        vq = varredor(self, lambda: QX + 0.06 + 3.88 * (((self.tc() - t_s) / 5.0) % 1.0), QY, QY + 2.1, cor=VEL)   # v3: linha correndo no painel A(ω): palco sempre em movimento
        self.add(arcos, sd, lg_, pv, vq)
        self.play(GrowFromCenter(pv), GrowFromCenter(lg_), run_time=0.6)

        # Gatilho 4 (B5-2.3): MUITO GRANDE: HOOKE DEIXA DE VALER — a borda trinca e a deformação para
        self.b()
        n3 = col(0.65, [("@MUITO GRANDE:", HEAT)], x=2.0)
        n3b = col(0.2, [("@HOOKE DEIXA DE VALER", HEAT)], x=2.0)
        self.esc(n3, n3b, reserva=1.2)
        self.ate_t(self.t + 1.5)
        eps["para"] = True
        tr = ValueTracker(0.0)
        tr.add_updater(lambda m: eps.__setitem__("trinca", m.get_value()))
        self.add(tr)
        self.play(tr.animate.set_value(1.0), run_time=2.5)
        tr.clear_updaters()
        self.marca("20_B5-2_taca")
        self._fecha(antes=0.5)

        # ═══════════════════════════════════════════════════════════════════════
        # B5-3 · CARRO, ALTO-FALANTE, RÁDIO, PONTE (alvo 21)
        # ═══════════════════════════════════════════════════════════════════════
        for m in (ue, sd, lg_, pv):
            m.clear_updaters()
        self.remove(ue)
        self.an("B5-3")
        XS = (-6.0, -2.0, 2.0, 6.0)
        ic = {"vib": [0.0, 0.0, 0.0, 0.0], "dial": 0.15, "marcha": False, "radio_on": False}
        t3 = self.tc()

        def icones():
            t = self.tc() - t3
            v = ic["vib"]
            return [
                o_icone("carro", XS[0], 1.3, fase=40.0 * t, vib=v[0], sc=1.3, alpha=al[0].get_value()),
                o_icone("falante", XS[1], 1.3, fase=55.0 * t, vib=v[1], sc=1.15, alpha=al[1].get_value()),
                o_icone("radio", XS[2], 1.3, dial=(ic["dial"] + 0.25 * math.sin(1.1 * t) if ic["radio_on"] else ic["dial"]), sc=1.2, alpha=al[2].get_value()),
                o_icone("ponte", XS[3], 1.3, fase=(5.0 * t if ic["marcha"] else 0.0), vib=v[3], sc=1.05, alpha=al[3].get_value()),
            ]
        al = [ValueTracker(0.0) for _ in range(4)]
        ap_i = Ap(self, icones)
        self.add(*al)
        self.emenda("A RESSONÂNCIA EM TODO CANTO", entra=(ap_i.ver(), al[0].animate.set_value(1.0), self.semret_op.animate.set_value(0.0)), rt=0.8)
        vt = [ValueTracker(0.0) for _ in range(4)]
        for i, v_ in enumerate(vt):
            v_.add_updater(lambda m, i=i: ic["vib"].__setitem__(i, m.get_value()))
        dt_ = ValueTracker(0.15)
        dt_.add_updater(lambda m: ic.__setitem__("dial", m.get_value()))
        self.add(*vt, dt_)

        def leg2(i, a, b, cor=WH):
            g = VGroup(txt(a, 20.6, cor, up=False), txt(b, 20.6, WH, up=False))
            poe_em(g[0], XS[i], -0.25, "center")          # v3: rótulos na mesma linha de base
            poe_em(g[1], XS[i], -0.85, "center")
            return g

        # Gatilho 0 (B5-3.1): CARRO: VIBRA NUMA ROTAÇÃO
        self.b()
        L1 = leg2(0, "CARRO", "VIBRA NUMA ROTAÇÃO", MAS)
        self.play(vt[0].animate.set_value(1.0), run_time=0.8)
        self.esc(*L1)
        self.play(vt[0].animate.set_value(0.6), run_time=2.5)

        # Gatilho 1 (B5-3.2): ALTO-FALANTE: ZUMBE NUMA NOTA
        self.b()
        L2 = leg2(1, "ALTO-FALANTE", "ZUMBE NUMA NOTA", KM)
        self.play(al[1].animate.set_value(1.0), vt[1].animate.set_value(1.0), run_time=0.7)
        self.esc(*L2)

        # Gatilho 2 (B5-3.3): RÁDIO: ESCOLHE A ESTAÇÃO — o dial procura e para numa estação
        self.b()
        L3 = leg2(2, "RÁDIO", "ESCOLHE A ESTAÇÃO", VEL)
        self.play(al[2].animate.set_value(1.0), vt[1].animate.set_value(0.8), dt_.animate.set_value(0.8), run_time=1.6, rate_func=smooth)
        self.esc(*L3)
        self.play(dt_.animate.set_value(0.55), run_time=1.2, rate_func=smooth)
        ic["radio_on"] = True

        # Gatilho 3 (B5-3.4): PONTE: QUEBRA O PASSO + ✓ no mini-cartão (linha 3)
        self.b()
        ic["marcha"] = True
        self.play(al[3].animate.set_value(1.0), vt[3].animate.set_value(1.0), run_time=0.7)
        L4 = leg2(3, "PONTE", "QUEBRA O PASSO", TURQ)
        self.esc(*L4, reserva=1.4)
        mc, ck = mini_cartao_em(2, x0=-1.95, y0=-1.35, w=3.9, oks=(0, 1))   # v3: centrado na tela
        self.play(*E(mc, ritmo=0.3), run_time=0.5)
        self.play(Create(ck), run_time=0.5)
        self.ponte_log("B5-3 mini-cartão ✓ linha 3")
        self.marca("21_B5-3_aplicacoes")
        self.encerra(rt=0.4)
