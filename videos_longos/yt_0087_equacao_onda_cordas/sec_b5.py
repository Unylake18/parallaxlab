"""yt_0087 · PB5 = B5-1 a corda solta se divide em dois (D'Alembert) (alvo 23).
v3: uma corda de contas só, em y = 1,9 (as fotos t = 0,15 s e 0,60 s existem só no still), mão GEO no bico (1,9 + 0,95),
`b = 0,30 m` UMA vez (chave em y = 1,6, rótulo em y = 1,35). A mão puxa a corda pelo meio (nasce do repouso) e segura; solta no
B5-1.p1: as duas metades se afastam em 1× (0,30 s medido, metades tracejadas enquanto se sobrepõem); depois a mesma separação
repete em câmera lenta 0,25× (legenda CÂMERA LENTA). Nunca há salto: o estado é contínuo (dal(x, τ) + u·tri(x))."""
from p87 import *  # noqa: F401,F403
from p87 import _casa, _base_y  # noqa: F401

YC = 0.0
LB51 = [2.0, 1.0, 0.0, -1.0, -2.0]      # coluna com passo 1,0 (§2 do handoff v3): cobre até −2,2 u
PS_1X, D_1X = 0.9, 2.3          # 1×: início do puxão (τ = 0,9), duração do ciclo
PS_SLOW, D_SLOW = 3.6, 5.0      # 0,25×: início do puxão, duração do ciclo
T_PULL0 = 5.0                   # o 1º puxão (nasce do repouso, lento: a mão puxa a corda pelo meio)


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


class PB5(C87P):
    ANTES = TITULOS["B4-4"]

    def corpo(self):
        self.b51()

    def b51(self):
        self.an("B5-1")
        st = {"tr": None, "p0": None}        # tr: instante (tc) da 1ª soltura; p0: início do 1º puxão

        def est():
            """Estado contínuo: τ físico, u do puxão, alfa da mão, câmera lenta, tempo no ciclo."""
            if st["tr"] is None:
                u0 = 0.0 if st["p0"] is None else math.sqrt(float(ss((self.tc() - st["p0"]) / T_PULL0)))      # sobe já no 1º quadro (nunca corda reta)
                return dict(tau=None, u=u0, a=u0, slow=False, s=0.0, k=-1)
            s, k = self.tc() - st["tr"], 0
            while True:
                D = D_1X if k % 2 == 0 else D_SLOW
                if s < D:
                    break
                s -= D
                k += 1
            slow = k % 2 == 1
            ps = PS_SLOW if slow else PS_1X
            tau = 0.25 * s if (slow and s < ps) else (PS_1X + (s - ps) if slow else s)
            u = float(ss((s - ps) / 0.8))
            a = (1.0 - float(ss(s / 0.3))) if s < ps else float(ss((s - ps) / 0.8))      # a mão sai em 0,3 s ao soltar
            return dict(tau=tau, u=u, a=a, slow=slow, s=s, k=k)

        def ycorda(xs, t):
            e = est()
            xs = np.asarray(xs, float)
            if e["tau"] is None:
                return e["u"] * tri(xs)
            return dal(xs, e["tau"]) + e["u"] * tri(xs)

        rel = Relogio(self, t=0.0)
        cd = Corda(self, ycorda, rel, m0=-1.2, m1=1.2, xa=-7.2, sx=3.0, yc=YC, passo=0.1, r=0.08, mao=False, nome="B5-1")
        ytop = YC + SY * float(tri(0.0))
        mao = RoundedRectangle(corner_radius=0.1, width=0.5, height=0.35).set_fill(PEG, 1).set_stroke(GEO, 1.6)
        cabo = Line(P3(-3.6, 0), P3(-3.6, 0.1), stroke_width=1.6, color=GEO)
        mg = VGroup(mao, cabo)

        def up_m(m):
            a = est()["a"]
            yb = YC + SY * float(cd.ys(np.array([0.0]))[0])
            mao.move_to(P3(-3.6, yb + 0.30 + 0.17)).set_fill(PEG, a).set_stroke(opacity=a)
            cabo.put_start_and_end_on(P3(-3.6, yb + 0.06), P3(-3.6, yb + 0.30)).set_stroke(opacity=a)
        mg.add_updater(up_m)
        up_m(mg)

        def meia(sg, cor):
            xs = np.linspace(-1.2, 1.2, 500)
            base = VMobject()
            m = VMobject()

            def up(mm):
                e = est()
                tau = e["tau"]
                vis = 0.0
                if tau is not None and e["s"] < (PS_SLOW if e["slow"] else PS_1X) and tau < 0.42:
                    vis = min(1.0, 1.0 - max(0.0, (tau - 0.30) / 0.12))
                    if tau < 0.04:
                        vis *= tau / 0.04
                tt = 0.0 if tau is None else min(tau, 0.42)
                ys = 0.5 * tri(xs - sg * V1 * tt)
                base.set_points_as_corners([P3(-3.6 + 3.0 * x, YC + SY * y) for x, y in zip(xs, ys)])
                mm.become(DashedVMobject(base, num_dashes=46, dashed_ratio=0.55).set_stroke(cor, 1.8, vis))
            m.add_updater(up)
            up(m)
            return m
        m1, m2 = meia(+1, X1C), meia(-1, X2C)

        def fs(sg):
            def f():
                e = est()
                tau = e["tau"]
                if tau is None or not (0.15 < tau < 0.95) or e["s"] > (PS_SLOW if e["slow"] else PS_1X):
                    return None
                xc = -3.6 + sg * 3.0 * V1 * tau
                return ((xc + sg * 0.35, YC + 1.0), (xc + sg * 1.05, YC + 1.0))
            return SetaViva(f, VEL, w=2.2, ponta=0.16, larg=0.13)
        sa, sb = fs(+1), fs(-1)
        ch = chave_h(-3.6, -3.6 + 3.0 * BQ, -0.3, GEO)
        rb = rot_m([("b", GEO), (r"=0{,}30\,\mathrm{m}", GEO)], -3.6 + 3.0 * BQ + 0.75, -0.55, size=20, ha="center")
        lg = leg("VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 5×", -7.2, -2.7)
        cl = txt("CÂMERA LENTA", 12.0, GEO, up=False)
        poe_em(cl, -0.1, 1.9, "right")
        cl._mini_cartao = True
        cl._coluna = False
        cl.add_updater(lambda m: m.set_opacity(0.85 if est()["slow"] else 0.0))
        # a chave `b` e o rótulo saem junto com a mão (e voltam com ela quando a corda é puxada de novo): sempre uma só ocorrência
        ch.add_updater(lambda m: [x.set_stroke(opacity=est()["a"]) for x in m.family_members_with_points()])
        rb.add_updater(lambda m: None if (m._em_caneta or not m._esc) else m.set_opacity(est()["a"]))
        self.add(cd, mg)
        # B5-1.1 · puxa a corda pelo meio (nasce do repouso) e segura (1ª frase: o título vem junto)
        self.b()
        L1a = Lc([("@SOLTA DO REPOUSO: ", WH), y_, "(x,0)=", y0_, "(x)"], LB51[0])
        L1b = Lc([(PT + r" y/" + PT + r" t\,(x,0)=0", VEL)], LB51[1])
        st["p0"] = self.tc()
        self.titulo_e(TITULOS["B5-1"], L1a, extra=(*nasce_corda(cd), FadeIn(mg)), ritmo=0.6)
        self.play(Create(ch), run_time=0.4)
        self.rotulos(rb, lg, ritmo=0.35)
        self.add(cl)
        self.escs(L1b, rmax=2.6)
        self.degrau("B5-1.1", "solta do repouso: y(x,0) = y₀(x) · ∂y/∂t(x,0) = 0")
        # B5-1.p1 · solta: o triângulo se divide (1×) e, em seguida, repete em câmera lenta
        self.b()
        st["tr"] = self.tc()
        print(f"[solta] {self.lote} B5-1 {self.t:.2f} 1ª soltura")
        self.add(m1, m2, sa, sb)
        self.wait(2.0)
        # B5-1.2
        self.b()
        L2 = Lc([y_, r"=\tfrac{1}{2}[", y0_, "(x-", v_, "t)+", y0_, "(x+", v_, "t)]"], LB51[2])
        self.escs(L2, rmax=1.6)
        self.degrau("B5-1.2", "y = ½[y₀(x − vt) + y₀(x + vt)]")
        # B5-1.3
        self.b()
        L3 = Lc([(PT + r" y/" + PT + r" t\,", VEL), r"(x,0)=\tfrac{1}{2}[-", v_, ("y_0'", X), "+", v_, ("y_0'", X), "]=0"], LB51[3])
        self.escs(L3, rmax=1.6)
        self.degrau("B5-1.3", "∂y/∂t(x,0) = ½[−v y₀′ + v y₀′] = 0")
        # B5-1.4 · t = b/v (o b voa da chave da meia-base)
        self.b()
        L4 = Lc([("@SEPARAM EM ", WH), "t=", ("b", GEO), "/", v_, r"=0{,}30\,\mathrm{m}/1{,}0\,\mathrm{m/s}=0{,}30\,\mathrm{s}"], LB51[4])
        if est()["a"] > 0.9:
            self.voaA(L4, [rb], nota="b da chave")
        else:
            self.escs(L4, rmax=1.6)
        self.degrau("B5-1.4", "separam em t = b/v = 0,30 m / 1,0 m/s = 0,30 s")
        # marca: 0,6 s depois de uma soltura em 1× (ciclos de 1× começam a cada D_1X + D_SLOW)
        alvo_t, per = None, D_1X + D_SLOW
        for k in range(200):
            ts = st["tr"] + k * per + 0.6 - (self.tc() - self.t)
            if self.alvo / FPS - 7.5 <= ts <= self.alvo / FPS - 0.9 and ts > self.t:
                alvo_t = ts
        if alvo_t is not None:
            self.ate_t(alvo_t)
        e = est()
        print(f"[marca-t] B5-1 τ = {e['tau']:.3f} s depois de soltar (ciclo {e['k']}, câmera lenta {e['slow']})")
        self.marca("23_B5-1_dalembert")
        self.fecha_ancora(keep=())
