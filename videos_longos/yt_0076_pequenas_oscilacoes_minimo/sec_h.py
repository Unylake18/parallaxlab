"""yt_0076 · PH = H1 por que o fundo de todo vale vira mola? (alvos v2 01 e 02): gelo na tigela torta (Three.js) + painel x(t)."""
from k76 import *  # noqa: F401,F403
from k76 import _base_y  # noqa: F401

PXO, PYO, KT = -6.1, -2.6, 1.6           # painel x(t): origem e u por segundo (alvo v2)


def eixos_h():
    xe, yt = PXO + 4.0 * KT + 0.2, PYO + 0.95
    g = VGroup(seg((PXO, PYO), (xe, PYO), DIM, 2.4), SetaF((xe - 0.05, PYO), (xe + 0.17, PYO), DIM, w=2.4, ponta=0.17, larg=0.14),
               seg((PXO, PYO - 0.95), (PXO, yt), DIM, 2.4), SetaF((PXO, yt - 0.05), (PXO, yt + 0.17), DIM, w=2.4, ponta=0.17, larg=0.14),
               rot([("t", WH)], PXO + 4.0 * KT + 0.44, PYO - 0.1, 28.8), rot([("x", X)], PXO - 0.35, PYO + 0.98, 28.8))
    return g


class PH(Base):
    CANTO = False

    def corpo(self):
        self.semret_op.set_value(1.0)
        self.an("H1")
        mov = {"m": None, "lim": None}

        def xg():
            m = mov["m"]
            if m is None:
                return 0.0
            return m() if mov["lim"] is None or m.tau() < mov["lim"] else 0.0
        px_ = ValueTracker(0.0)
        gx = lambda: xg() if mov["m"] is not None else px_.get_value()
        Ap(self, lambda: [o_tigela((gx(), 0.0), 0.0)], alpha=1.0)
        q = pend_txt(ta("POR QUE O FUNDO DE TODO VALE VIRA MOLA?", 30, WH).move_to(P3(0, 3.6)))
        self.pena(q, ritmo=0.5)
        h = lambda s: pend_txt(ta(s, 26, WH).move_to(P3(0, -1.2)))

        def traco(m, esc_, t_ini):
            """traço x(t) que se desenha com o gelo (até 4 s)."""
            ts = np.linspace(0, 4.0, 801)
            xs = np.array([m.ig(float(t)) for t in ts])
            tr = VMobject().set_stroke(X, 4.8)
            tr.joint_type = LineJointType.ROUND

            def up(v):
                u = min(4.0, max(0.02, self.tc() - t_ini + 1e-6))
                k = max(2, int(round(u / 0.005)))
                v.set_points_as_corners([P3(PXO + a * KT, PYO + b * esc_) for a, b in zip(ts[:k], xs[:k])])
            up(tr)
            tr.add_updater(up)
            return tr

        def chave_T(T_, y):
            x1 = PXO + T_ * KT
            return VMobject().set_points_as_corners([P3(PXO, y - 0.14), P3(PXO, y), P3(x1, y), P3(x1, y - 0.14)]).set_stroke(VEL, 2.4), rot([("T", VEL)], (PXO + x1) / 2, y + 0.12, 28.8)

        def rot_T(s, y):
            t = ta(s, 34, VEL)
            t.move_to(P3(0, y)).align_to(P3(1.0, 0), LEFT)
            return pend_txt(t)
        # ── (1) empurrão de leve ─────────────────────────────────────────────────────────────────────────
        self.ate_t(self.tb() - 0.7)
        self.play(px_.animate.set_value(0.02), run_time=0.6)
        self.b()
        m1 = Mov(self, "arame", 0.02, nome="H1 leve", tmax=40)
        mov["m"] = m1
        self.pena(h("EMPURRÃO DE LEVE: COSSENO"), ritmo=0.45)
        self.b()
        t_tr = m1.t0 + m1.ig.periodo() * math.ceil((self.tc() + 0.6 - m1.t0) / m1.ig.periodo())
        ax = eixos_h()
        self.play(*E(ax), run_time=0.6)
        tr = traco(m1, 30.0, t_tr)
        self.ate_t(t_tr)
        self.add(tr)
        ch, rT = chave_T(TX, PYO + 0.72)
        self.ate_t(t_tr + m1.ig.periodo())
        self.play(Create(ch), caneta(pend_txt(rT)), run_time=0.5)
        self.pena(rot_T("T = 1,42 s", -2.45), ritmo=0.6)
        self.ate_t(t_tr + 4.1)
        print(f"[h1] leve: T integrado = {m1.ig.periodo():.4f} s")
        self.marca("01_H1_leve")
        # ── (2) de longe (corte seco) ────────────────────────────────────────────────────────────────────
        self.gat("agora solta ele lá de longe")
        tr.clear_updaters()
        self.corta(q, *ax.get_family())
        mov["m"] = None
        px_.set_value(0.30)
        m2 = Mov(self, "arame", 0.30, nome="H1 longe", tmax=40, ligado=False)
        ln = VGroup(*[pct([PXO, PXO + 6.4], [PYO + y] * 2, X, 1.5, 0.6, passo=0.05) for y in (0.6, -0.8134)])
        ra = rot([(r"+30\,\mathrm{cm}", X)], PXO - 0.2, PYO + 0.5, 26.4, "right")
        rb = rot([(r"-41\,\mathrm{cm}", X)], PXO - 0.2, PYO - 0.9, 26.4, "right")
        self.play(*[Create(s) for s in ln], caneta(pend_txt(ra), ritmo=0.4), run_time=0.4)
        mov["m"] = m2
        m2.solta()
        tr2 = traco(m2, 2.0, m2.t0)
        self.add(tr2)
        self.rotulos(rb, ritmo=0.4)
        ch2, rT2 = chave_T(m2.ig.periodo(), PYO + 1.0)
        self.b()
        h2 = h("DE LONGE: TORTO E MAIS LENTO")
        self.pena(h2, ritmo=0.45)
        self.play(Create(ch2), caneta(pend_txt(rT2)), run_time=0.5)
        self.pena(rot_T("T = 1,69 s", -2.2), ritmo=0.5)
        self.rotulos(tx("MAIS TEMPO DO LADO SUAVE", 1.0, -2.9, 22, DIM, ha="left"), ritmo=0.4)
        tt = np.linspace(0, 4.0, 400)
        gh = pct(PXO + tt * KT, PYO + 0.6 * np.cos(2 * np.pi * tt / TX), GEO, 2.4, 0.85, passo=0.09)
        tr_g = seg((1.0, -3.4), (1.34, -3.4), GEO, 2.4)
        tr_g = pct([1.0, 1.42], [-3.4, -3.4], GEO, 2.4, 0.9, passo=0.08)
        self.gat("quase vinte por cento mais lento")
        lg = ta("O COSSENO DE 1,42 s", 18, GEO)
        lg.move_to(P3(0, -3.4)).align_to(P3(1.55, 0), LEFT)
        self.play(*E(gh, tr_g), caneta(pend_txt(lg), ritmo=0.6), run_time=1.4)
        print(f"[h1] de longe: T = {m2.ig.periodo():.4f} s; volta em {100 * m2.ig.X.min():.2f} cm")
        fase = 2.4                                # alvo 02: gelo em x(2,4 s da simulação)
        n = max(0, math.floor((self.t_gat("e o mais estranho") + 2.0 - m2.t0 - fase) / m2.ig.periodo()))
        self.ate_t(m2.t0 + fase + n * m2.ig.periodo())
        self.marca("02_H1_longe")
        self.b()
        h3 = h("E O FORMATO DA TIGELA?")
        self.play(FadeOut(h2), run_time=0.3)
        self.remove(h2)
        self.pena(h3, ritmo=0.45)
        # o gelo para no fundo (x = 0) no quadro da transição: cruzamento exato mais próximo do fim
        z = np.nonzero(np.sign(m2.ig.X[:-1]) * np.sign(m2.ig.X[1:]) <= 0)[0]
        lim = max(i * m2.ig.h for i in z if m2.t0 + i * m2.ig.h < self.alvo / FPS - 0.5)
        mov["lim"] = lim
        self.ate_t(m2.t0 + lim + 2 / FPS)
        print(f"[tigela] H1: gelo parado em x = {gx():.6f} m em t = {self.t:.3f}")
        self.encerra(rt=0.4)
