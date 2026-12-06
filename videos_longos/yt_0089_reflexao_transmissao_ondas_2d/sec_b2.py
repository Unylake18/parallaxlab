"""yt_0089 · PB2 = B2-1 a B2-6 (alvos 07–12): a emenda, a impedância, a frequência fica, os coeficientes, os números
e os extremos, a energia confere."""
from c89col import *  # noqa: F401,F403

YC = 1.5                 # eixo do palco padrão
XE = -4.0                # emenda
SX, SYP = 1.5, 15.0      # 1 u = 0,667 m; 15 u/m (AMPLIADO 10×)
YS2 = [2.0, 1.25, 0.5, -0.25, -1.0, -1.75, -2.5]      # coluna sob o slot de cima (B2-4 a B2-6)


def palco_emenda(cena, yf, rel, nome, dir_="pesada"):
    return CordaE(cena, yf, rel, XE, SX, YC, SYP, -2.0, 2.0, esq="media", dir_=dir_, passo=1 / 6, nome=nome)


def rot_emenda(cd, dx=0.0, y=0.28):
    """Rótulo EMENDA numa altura fixa abaixo de qualquer conta (v2: não é mais coberto pelas contas)."""
    t = txt("EMENDA", 12.0, GEO, up=False)
    t._mini_cartao = True
    t._coluna = False
    t.move_to(P3(XE + dx, y))
    return t


class ZoomNo(VGroup):
    """Zoom do nó (B2-1): a corda passa inclinada pelo nó (fina à esquerda, grossa à direita), as duas F_T ao longo
    dos fios e as componentes verticais tracejadas; inclinação real da corda no nó (ampliada 2,5× no desenho)."""

    def __init__(self, cd, cx, cy, r, G=2.5):
        super().__init__()
        self._cd = (lambda c_: (lambda: c_))(cd)
        self.c, self.r, self.G = P3(cx, cy), r, G
        self.disco = zoom_disco(cx, cy, r)
        self.fe = Line(self.c, self.c + LEFT, stroke_width=CORDAS["media"]["w"], color=STEEL)
        self.fd = Line(self.c, self.c + RIGHT, stroke_width=CORDAS["pesada"]["w"] + 0.6, color=STEEL)
        self.no = VGroup(Circle(radius=0.075).set_fill("#C9D6E8", 1).set_stroke(GEO, 1.4), Circle(radius=0.026).set_fill(GEO, 1).set_stroke(width=0)).move_to(self.c)
        self.se = SetaF(self.c, self.c + LEFT, FC, w=2.8, ponta=0.16, larg=0.13)
        self.sd = SetaF(self.c, self.c + RIGHT, FC, w=2.8, ponta=0.16, larg=0.13)
        self.ve = DashedLine(self.c, self.c + DOWN * 0.01, dash_length=0.06, stroke_width=1.6, color=FC)
        self.vd = DashedLine(self.c, self.c + DOWN * 0.01, dash_length=0.06, stroke_width=1.6, color=FC)
        self.ae = Arc(radius=0.34, arc_center=self.c, start_angle=PI, angle=0.01).set_stroke(ANG, 2.0)
        self.ad = Arc(radius=0.34, arc_center=self.c, start_angle=0, angle=0.01).set_stroke(ANG, 2.0)
        self.le = Fm([FT], size=22, caneta=False)
        self.ld = Fm([FT], size=22, caneta=False)
        for m in (self.le, self.ld):
            m._coluna = False
        self.add(self.disco, self.fe, self.fd, self.ae, self.ad, self.ve, self.vd, self.se, self.sd, self.no, self.le, self.ld)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        cd, d = self._cd(), 0.004
        t = cd.rel()
        y = cd.ys(np.array([-d, -1e-6, 1e-6, d]), t)
        sl, sr = (y[1] - y[0]) / d, (y[3] - y[2]) / d
        ae, ad = math.atan(self.G * sl), math.atan(self.G * sr)
        c, R = self.c, self.r * 0.93
        ue = np.array([-math.cos(ae), -math.sin(ae), 0.0])
        ud = np.array([math.cos(ad), math.sin(ad), 0.0])
        self.fe.put_start_and_end_on(c + ue * 0.02, c + ue * R)
        self.fd.put_start_and_end_on(c + ud * 0.02, c + ud * R)
        Ls = 0.66
        pe, pd_ = c + ue * Ls, c + ud * Ls
        self.se.poe(c + ue * 0.09, pe)
        self.sd.poe(c + ud * 0.09, pd_)
        for ln, p in ((self.ve, pe), (self.vd, pd_)):
            q = P3(p[0], c[1])
            if abs(p[1] - c[1]) < 0.02:
                ln.set_stroke(opacity=0)
                ln.put_start_and_end_on(p, p + UP * 1e-3)
            else:
                nv = DashedLine(p, q, dash_length=0.06, stroke_width=1.6, color=FC)
                ln.become(nv)
                ln.set_stroke(opacity=0.95)
        self.ae.become(Arc(radius=0.34, arc_center=c, start_angle=PI, angle=ae if abs(ae) > 1e-3 else 1e-3).set_stroke(ANG, 2.0, 1 if abs(ae) > 0.03 else 0))
        self.ad.become(Arc(radius=0.34, arc_center=c, start_angle=0, angle=ad if abs(ad) > 1e-3 else 1e-3).set_stroke(ANG, 2.0, 1 if abs(ad) > 0.03 else 0))
        self.le.move_to(c + ue * 0.42 + UP * 0.30)
        self.ld.move_to(c + ud * 0.42 + UP * 0.30)
        return self


class BarraP(VGroup):
    """Barrinha de potência instantânea P = Z v_y² sob a mão (cheia quando a mão passa pelo meio)."""

    def __init__(self, x0, x1, y0, y1, tau):
        super().__init__()
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self._tau = (lambda f: (lambda: f))(tau)
        self.borda = Rectangle(width=x1 - x0, height=y1 - y0).move_to(P3((x0 + x1) / 2, (y0 + y1) / 2)).set_stroke(CI, 1.4, 0.8).set_fill(opacity=0)
        self.cheio = Rectangle(width=x1 - x0, height=0.01).set_stroke(width=0).set_fill(CI, 0.9)
        self.add(self.borda, self.cheio)
        self.add_updater(lambda m: m.atualiza())
        self.atualiza()

    def atualiza(self):
        t = self._tau()()
        f = float(np.cos(OM * t) ** 2) if t > 0 else 0.0
        h = max(0.004, f * (self.y1 - self.y0))
        self.cheio.stretch_to_fit_height(h).move_to(P3((self.x0 + self.x1) / 2, self.y0 + h / 2))
        self.cheio.set_fill(CI, 0.9 if f > 0.003 else 0.0)
        return self


class PB2(C89P):
    ANTES = TIT["B1-2"]

    def corpo(self):
        self.b21()
        self.b22()
        self.b23()
        self.b24()
        self.b25()
        self.b26()

    # ═══════════════════ B2-1 · A EMENDA: DUAS CONDIÇÕES (alvo 07) ═══════════════════
    def b21(self):
        self.an("B2-1")
        rel = Relogio(self, t=0.0).liga(de=0.0)
        yf = y_emenda_seno("pesada")
        rel.base = 60.0                       # regime: a frente já passou há muito
        cd = palco_emenda(self, yf, rel, "B2-1")
        m1 = rotulo_mu([(r"\mu_1", MAS), (r"=2{,}0\ \mathrm{kg/m}", MAS)], -5.5, 2.85)
        m2 = rotulo_mu([(r"\mu_2", MAS), (r"=8{,}0\ \mathrm{kg/m}", MAS)], -2.5, 2.85)
        lg = legenda(LEG10, -7.6, -2.85)
        re_ = rot_emenda(cd, dx=0.0)
        col = Col(self, LIN)
        L1 = col.lin([("@x = 0: A EMENDA", WH)])
        L1b = col.lin([(r"\mu_1", MAS), (r"=2{,}0\ \mathrm{kg/m}\ \ |\ \ ", WH), (r"\mu_2", MAS), (r"=8{,}0\ \mathrm{kg/m}", WH)])
        # B2-1.1 · a emenda bancada | pesada
        self.b()
        self.add(cd)
        self.titulo_e(TIT["B2-1"], L1, ritmo=0.5, extra=(nasce(cd),))
        self.rotulos(m1, m2, lg, ritmo=0.35)
        self.add(re_)
        self.escs(L1b, rmax=1.6)
        self.degrau("B2-1.1", "x = 0: a emenda · μ₁ | μ₂")
        # B2-1.2 · 1) não rasga
        L2 = col.lin([("@1) NÃO RASGA: ", WH), ("y_1", X), ("(0,t)=", WH), ("y_2", X), ("(0,t)", WH)])
        self.linha_b(L2, rmax=1.8)
        self.degrau("B2-1.2", "y₁(0,t) = y₂(0,t)")
        # B2-1.p1 · zoom do nó
        self.b()
        zn = ZoomNo(cd, XE, -1.4, 1.1)
        guia = VGroup(DashedLine(P3(XE, -0.3), P3(XE, 0.12), dash_length=0.06, stroke_width=1.2, color=GEO).set_stroke(opacity=0.5),
                      DashedLine(P3(XE, 0.46), P3(XE, 0.5), dash_length=0.06, stroke_width=1.2, color=GEO).set_stroke(opacity=0.5))

        def up_guia(m):
            m[1].become(DashedLine(P3(XE, 0.46), cd.pt(0.0) + DOWN * 0.12, dash_length=0.06, stroke_width=1.2, color=GEO).set_stroke(opacity=0.5))
        guia.add_updater(up_guia)
        self.add(guia)
        self.play(GrowFromCenter(zn.disco), run_time=0.6)
        self.add(zn)
        self.play(*E(zn.le, zn.ld, ritmo=0.5), run_time=0.8)
        self.degrau("B2-1.p1", "zoom do nó com as duas F_T")
        # B2-1.3 · 2) nó sem massa (forças)
        L3 = col.lin([("@2) NÓ SEM MASSA:", WH)])
        p4 = [("-", WH), FT, (D, WH), ("y_1", X), ("/" + D + " x+", WH), FT, (D, WH), ("y_2", X), ("/" + D + " x=0", WH)]
        L4 = col.lin(p4)
        self.linha_b(L3, L4, rmax=1.8)
        self.degrau("B2-1.3", "−F_T ∂y₁/∂x + F_T ∂y₂/∂x = 0")
        # B2-1.4 · F_T sai (riscado) → derivadas iguais (glyph map)
        self.b()
        rs = self.riscos(L4, [ii(p4, 1), ii(p4, 5)])
        L5 = col.poe(linha([(D, WH), ("y_1", X), ("/" + D + r" x\,(0,t)=", WH), (D, WH), ("y_2", X), ("/" + D + r" x\,(0,t)", WH)]))
        self.gm_copia("B2-1.4", L4, L5)
        self.degrau("B2-1.4", "∂y₁/∂x(0,t) = ∂y₂/∂x(0,t) (F_T riscado)")
        # B2-1.5 · corda inteira e sem bico
        L6 = col.lin([("@CORDA INTEIRA E SEM BICO NA EMENDA", WH)])
        self.linha_b(L6, rmax=1.4)
        self.degrau("B2-1.5", "corda inteira e sem bico")
        self.fim_ancora("07_B2-1_emenda_duas_condicoes")

    # ═══════════════════ B2-2 · IMPEDÂNCIA (alvo 08) ═══════════════════
    def b22(self):
        self.an("B2-2")
        rel = Relogio(self, t=0.0)
        cd = CordaE(self, y_mao(), rel, -6.4, SX, YC, SYP, 0.0, 3.6, esq=None, dir_="media", passo=1 / 6, nome="B2-2", no_=False)
        mao = Mao(cd, 0.0)
        xh = -6.4 - 0.31
        sF = SetaViva(lambda: ((-7.28, cd.pt(0.0)[1]), (-7.28, cd.pt(0.0)[1] + 2.5 * Z0 * float(vy_mao(rel())))), FC, w=3.0, ponta=0.15, larg=0.13)
        sV = SetaViva(lambda: ((-6.98, cd.pt(0.0)[1]), (-6.98, cd.pt(0.0)[1] + 5.0 * float(vy_mao(rel())))), VEL, w=3.0, ponta=0.15, larg=0.13)
        rF = rotulo_mu([Fmao], -7.32, -0.20, size=22)
        rV = rotulo_mu([vy_], -6.80, -0.20, size=22)
        lg = legenda(LEG10, -4.6, 0.22)
        pn = PainelRola(-7.0, -2.0, 6.0, 1.0, rel, [
            (lambda ts: vy_mao(ts), 5.86, VEL, 4.2, None),
            (lambda ts: Z0 * vy_mao(ts), 2.93, FC, 2.2, (0.10, 0.08)),
        ], roty=())
        col = Col(self, LIN)
        # B2-2.p1 · a mão começa a sacudir e o painel nasce
        self.b()
        self.add(cd, mao, pn)
        rel.liga(de=0.0)
        self.titulo(TIT["B2-2"], rt=1.0, extra=(nasce(cd), FadeIn(mao), *[Create(x) for x in pn.eixos]))
        self.add(sF, sV)
        self.rotulos(rF, rV, *pn.rots, lg, ritmo=0.35)
        self.degrau("B2-2.p1", "mão sacode; painel traça v_y e F_mão desde t = 0")
        # B2-2.1 · F_mão = −F_T ∂y/∂x(0,t)
        L1 = col.lin([Fmao, ("=-", WH), FT] + dydx(sfx=r"\,(0,t)"))
        self.linha_b(L1, rmax=1.8)
        self.degrau("B2-2.1", "F_mão = −F_T ∂y/∂x(0,t)")
        # B2-2.2 · derivadas de f(x − vt)
        L2 = col.lin([yy_, ("=", WH), ("f", X), ("(x-", WH), vv_, (r"t):\ ", WH)] + dydt() +
                     [("=-", WH), vv_, (r"\,", WH), ("f'", X), (r"\ \cdot\ ", WH)] + dydx() + [("=", WH), ("f'", X)])
        self.linha_b(L2, rmax=1.8)
        self.degrau("B2-2.2", "∂y/∂t = −v f′ · ∂y/∂x = f′")
        # B2-2.3 · ∂y/∂x = −(1/v) ∂y/∂t
        L3 = col.lin(dydx() + [("=-(1/", WH), vv_, (r")\,", WH)] + dydt())
        self.linha_b(L3, rmax=1.8)
        self.degrau("B2-2.3", "∂y/∂x = −(1/v) ∂y/∂t")
        # B2-2.4 · F_mão = (F_T/v) v_y = Z v_y (o F_T/v vira Z num voo)
        self.b()
        p4 = [Fmao, ("=(", WH), FT, ("/", WH), vv_, (r")\,", WH), vy_, ("=", WH), Z_, vy_]
        L4 = col.poe(Fm(p4))
        src = VGroup(*[L4[0][i] for i in ii(p4, 2) + ii(p4, 3) + ii(p4, 4)])
        primeiro = VGroup(*[L4[0][i] for i in ii(p4, 0) + ii(p4, 1) + ii(p4, 2) + ii(p4, 3) + ii(p4, 4) + ii(p4, 5) + ii(p4, 6)])
        primeiro._tex = "F_mão = (F_T/v) v_y"
        resto = VGroup(*[L4[0][i] for i in ii(p4, 7) + ii(p4, 9)])
        resto._tex = "= · v_y"
        zg = VGroup(*[L4[0][i] for i in ii(p4, 8)])
        L4._em_caneta = True
        r = self.ritmo_ate(primeiro, resto, extra_t=1.0, rmax=1.8)
        self.play(caneta(primeiro, ritmo=r), run_time=caneta(primeiro.copy(), ritmo=r).tot)
        s_ = src.copy()
        tf = TransformFromCopy(s_, zg, path_arc=-0.5)
        self.play(tf, caneta(resto, ritmo=r * 0.8), run_time=max(0.9, caneta(resto.copy(), ritmo=r * 0.8).tot))
        self.remove(tf.mobject, s_, resto, primeiro)
        L4._em_caneta, L4._esc = False, True
        self.add(L4)
        self._reg_pena(L4)
        print(f"[voo] {self.lote} {self._aid} {self.t:8.2f} F_T/v -> Z")
        am = linha([("@IGUAL A UM AMORTECEDOR: ", GEO), (r"F\propto v", GEO)], size=22, tsize=12.6)
        poe_em(am, -2.05, -0.80, "center")
        am._coluna = False
        for x_ in am.get_family():
            x_._mini_cartao = True
        self.rotulos(am, ritmo=0.4)
        self.degrau("B2-2.4", "F_mão = (F_T/v) v_y = Z v_y; legenda do amortecedor")
        # B2-2.5 · Z = F_T/v = F_T/√(F_T/μ) = √(F_T μ) · [Z] = N/(m/s) = kg/s
        L5 = col.lin([Z_, ("=", WH), FT, ("/", WH), vv_, ("=", WH), FT, ("/", WH), RZ([FT, ("/", WH), mu_]), ("=", WH), RZ([FT, mu_])])
        L5b = col.lin([("[", WH), Z_, (r"]=\mathrm{N}/(\mathrm{m/s})=\mathrm{kg/s}", WH)])
        self.linha_b(L5, L5b, rmax=1.8)
        self.degrau("B2-2.5", "Z = F_T/v = F_T/√(F_T/μ) = √(F_T μ) · [Z] = kg/s")
        # B2-2.6 · Z₁ e Z₂ com as raízes
        L6 = col.lin([Z1, ("=", WH), RZ([(r"2{,}0\cdot 2{,}0", WH)]), (r"=2{,}0\ \mathrm{kg/s}", WH)])
        L6b = col.lin([Z2, ("=", WH), RZ([(r"2{,}0\cdot 8{,}0", WH)]), (r"=4{,}0\ \mathrm{kg/s}", WH)])
        self.linha_b(L6, L6b, rmax=1.8)
        self.degrau("B2-2.6", "Z₁ = √(2,0·2,0) = 2,0 kg/s · Z₂ = √(2,0·8,0) = 4,0 kg/s")
        self.fim_ancora("08_B2-2_impedancia")

    # ═══════════════════ B2-3 · A FREQUÊNCIA FICA (alvo 09) ═══════════════════
    def b23(self):
        self.an("B2-3")
        rel = Relogio(self, t=-2.0)
        cd = palco_emenda(self, y_emenda_seno("pesada"), rel, "B2-3")
        m1 = rotulo_mu([(r"\mu_1", MAS), (r"=2{,}0\ \mathrm{kg/m}", MAS)], -5.5, 3.25)
        m2 = rotulo_mu([(r"\mu_2", MAS), (r"=8{,}0\ \mathrm{kg/m}", MAS)], -2.3, 3.25)
        lg = legenda(LEG10, -7.0, -1.28)
        vm = tx("← VEM DA MÃO, 0,50 Hz", -7.0, -0.88, size=15, cor=GEO, ha="left")
        vm._coluna = False
        re_ = rot_emenda(cd, dx=0.0)
        anel = cd.anel(0.0, ANG, w=2.6, r=0.17)
        col = Col(self, LIN)
        # B2-3.p1 · a senoide entra pela borda e atravessa a emenda
        self.b()
        self.add(cd)
        rel.liga(de=-2.0)
        self.titulo(TIT["B2-3"], rt=1.0, extra=(nasce(cd),))
        self.add(re_)
        self.rotulos(vm, lg, ritmo=0.3)
        self.degrau("B2-3.p1", "senoide entra pela borda; frente chega ao nó em t = 0")
        # B2-3.1 · o nó sobe e desce com um só ω
        L1 = col.lin([("@O NÓ SOBE E DESCE COM UM SÓ ", WH), om_])
        self.b()
        self.play(Create(anel), run_time=0.5)
        self.escs(L1, rmax=0.9)
        self.degrau("B2-3.1", "anel âmbar no nó")
        while rel() < 4.3:
            self.wait(1 / FPS)
        ch1 = VGroup(chave_sup(-7.0, -4.0, 2.75, LIM, w=2.0), rotulo_mu([la1, (r"=2{,}0\ \mathrm{m}", LIM)], -5.5, 3.02, size=22))
        ch2 = VGroup(chave_sup(-4.0, -2.5, 2.75, LIM, w=2.0), rotulo_mu([la2, (r"=1{,}0\ \mathrm{m}", LIM)], -3.25, 3.02, size=22))
        self.play(Create(ch1[0]), Create(ch2[0]), run_time=0.6)
        self.rotulos(ch1[1], ch2[1], ritmo=0.4)
        # chaves λ quando as duas partes estiverem cheias (t ≥ 4 s: a frente transmitida chega à borda)
        # B2-3.2 · ω₁ = ω₂ = ω = π rad/s
        L2 = col.lin([(r"\omega_1", VEL), ("=", WH), (r"\omega_2", VEL), ("=", WH), om_, (r"=\pi\ \mathrm{rad/s}", WH)])
        self.linha_b(L2, rmax=1.6)
        self.degrau("B2-3.2", "ω₁ = ω₂ = ω = π rad/s")
        # B2-3.3 · v₂ com a raiz
        L3 = col.lin([("v_2", VEL), ("=", WH), RZ([(r"2{,}0/8{,}0", WH)]), ("=", WH), RZ([(r"0{,}25", WH)]), (r"=0{,}50\ \mathrm{m/s}", WH)])
        self.linha_b(L3, rmax=1.8)
        self.degrau("B2-3.3", "v₂ = √(2,0/8,0) = √0,25 = 0,50 m/s")
        # B2-3.4 · λ₂ com a divisão; λ₁ (os λ voam das chaves)
        self.b()
        p4 = [la2, ("=", WH), ("v_2", VEL), ("/", WH), ("f", VEL), (r"=0{,}50/0{,}50=1{,}0\ \mathrm{m}", WH)]
        L4 = col.poe(Fm(p4))
        self.escreve(L4, voos=[(ch2[1][0][0:2], ii(p4, 0))], ritmo=self.ritmo_ate(L4, extra_t=3.0, rmax=1.6), nota="λ₂ da chave")
        p4b = [la1, (r"=2{,}0\ \mathrm{m}", WH)]
        L4b = col.poe(Fm(p4b))
        self.escreve(L4b, voos=[(ch1[1][0][0:2], ii(p4b, 0))], ritmo=self.ritmo_ate(L4b, rmax=1.6), nota="λ₁ da chave")
        self.degrau("B2-3.4", "λ₂ = v₂/f = 0,50/0,50 = 1,0 m · λ₁ = 2,0 m")
        # B2-3.5 · k = ω/v
        L5 = col.lin([kk_, ("=", WH), om_, ("/", WH), vv_, (r":\ ", WH), k1_, (r"=\pi/1{,}0=\pi\ \mathrm{rad/m}", WH)])
        L5b = col.lin([k2_, (r"=\pi/0{,}50=2\pi\ \mathrm{rad/m}", WH)])
        self.linha_b(L5, L5b, rmax=1.6, reserva=3.2)
        self.degrau("B2-3.5", "k = ω/v: k₁ = π rad/m · k₂ = 2π rad/m")
        # mini-cartão no slot esquerdo; o ✓ da linha 3 entra no fim do B2-3
        mc = mini_em("esq", oks=(0, 1))
        self.play(*entra_cartao(mc, ritmo=0.12), run_time=1.0)
        self.add(mc)
        self.play(mc.chk[2].animate.set_stroke(opacity=1.0), run_time=0.5)
        self.ponte_log("✓ linha 3 (mudou de meio: f fica, λ muda)")
        self.fim_ancora("09_B2-3_frequencia_fica", keep=(cd, re_, lg), marca_antes=0.9)
        self._b23 = (cd, rel, re_, lg)

    # ═══════════════════ B2-4 · QUANTO VOLTA, QUANTO PASSA (alvo 10) ═══════════════════
    def b24(self):
        self.an("B2-4")
        cd, rel, re_, lg = self._b23
        yi, yr, yt = partes_seno("pesada")
        YF = (-0.55, -1.95, -2.85)
        ci = CurvaF(cd, yi, -2.0, 0.0, X, w=2.6, yc=YF[0], sy=9.0)
        cr = CurvaF(cd, yr, -2.0, 0.0, XR, w=2.6, yc=YF[1], sy=9.0)
        ct = CurvaF(cd, yt, 0.0, 2.0, XT, w=2.6, yc=YF[2], sy=9.0)
        base = VGroup(*[DashedLine(P3(xa, yy), P3(xb, yy), dash_length=0.1, stroke_width=1.0, color=WH).set_stroke(opacity=0.25)
                        for (xa, xb), yy in zip(((-7.0, -4.0), (-7.0, -4.0), (-4.0, -1.0)), YF)])
        emf = VGroup(*[DashedLine(P3(XE, yy - 0.45), P3(XE, yy + 0.45), dash_length=0.06, stroke_width=1.0, color=GEO).set_stroke(opacity=0.45) for yy in YF])
        ri = rotulo_mu([("y_i", X)], -7.35, YF[0], size=26)
        rr = rotulo_mu([("y_r", XR)], -7.35, YF[1], size=26)
        rt_ = rotulo_mu([("y_t", XT)], -4.4, YF[2], size=26)
        col = Col(self, LIN)
        # B2-4.1 + p1 · as duas ondas da esquerda (parcelas tracejadas)
        p1 = [("y_i", X), ("=", WH), Ai, (r"\cos(", WH), k1_, ("x-", WH), om_, ("t)", WH)]
        p1b = [("y_r", XR), ("=", WH), Ar, (r"\cos(", WH), k1_, ("x+", WH), om_, ("t)", WH)]
        L1, L1b = col.lin(p1), col.lin(p1b)
        self.b()
        self.titulo(TIT["B2-4"], rt=0.8, extra=(Create(ci), Create(cr), Create(base[0]), Create(base[1]), Create(emf)))
        self.add(ci, cr)
        self.rotulos(ri, rr, ritmo=0.4)
        self.escs(L1, L1b, rmax=1.4)
        self.degrau("B2-4.1", "y_i = A_i cos(k₁x − ωt) · y_r = A_r cos(k₁x + ωt); parcelas tracejadas")
        # B2-4.2 · a que passa
        L2 = col.lin([("y_t", XT), ("=", WH), At, (r"\cos(", WH), k2_, ("x-", WH), om_, ("t)", WH)])
        self.b()
        self.play(Create(ct), Create(base[2]), run_time=0.6)
        self.add(ct)
        self.rotulos(rt_, ritmo=0.4)
        self.escs(L2, rmax=1.4)
        self.degrau("B2-4.2", "y_t = A_t cos(k₂x − ωt)")
        # B2-4.3 · x = 0 com os cossenos → sem eles
        p3 = [(r"x=0:\ ", WH), Ai, (r"\cos\omega t", WH), ("+", WH), Ar, (r"\cos\omega t", WH), ("=", WH), At, (r"\cos\omega t", WH)]
        L3 = col.poe(Fm(p3))
        self.linha_b(L3, rmax=1.6, reserva=2.2)
        rs3 = self.riscos(L3, [ii(p3, 2), ii(p3, 5), ii(p3, 8)])
        p3b = [Ai, ("+", WH), Ar, ("=", WH), At]
        L3b = col.poe(Fm(p3b))
        self.gm_copia("B2-4.3", L3, L3b)
        self.degrau("B2-4.3", "A_i cos ωt + A_r cos ωt = A_t cos ωt → A_i + A_r = A_t")
        # B2-4.4 · derivada em x
        L4h = col.poe(Fm([(D + "/" + D + r" x\ \ \mathrm{em}\ \ x=0:", WH)]))
        p4 = [k1_, Ai, (r"\,\mathrm{sen}\,\omega t", WH), ("-", WH), k1_, Ar,
              (r"\,\mathrm{sen}\,\omega t", WH), ("=", WH), k2_, At, (r"\,\mathrm{sen}\,\omega t", WH)]
        L4 = col.poe(Fm(p4))
        self.linha_b(L4h, L4, rmax=1.6, reserva=2.4)
        rs4 = self.riscos(L4, [ii(p4, 2), ii(p4, 6), ii(p4, 10)])
        p4b = [k1_, ("(", WH), Ai, ("-", WH), Ar, (")=", WH), k2_, At]
        L4b = col.poe(Fm(p4b))
        self.gm_copia("B2-4.4", L4, L4b)
        self.degrau("B2-4.4", "k₁A_i sen ωt − k₁A_r sen ωt = k₂A_t sen ωt → k₁(A_i − A_r) = k₂A_t")
        # B2-4.5 · × F_T/ω (a coluna sobe e ficam as 3 últimas)
        self.b()
        self.play(*[FadeOut(r_) for r_ in rs3 + rs4], run_time=0.3)
        self.remove(*rs3, *rs4)
        col.rola(4)
        p5 = [(r"\times\ ", WH), FT, ("/", WH), om_, (r":\ \ (", WH), FT, (r"\,", WH), kk_, ("/", WH), om_, ("=", WH), FT, ("/", WH), vv_, ("=", WH), Z_, (")", WH)]
        L5 = col.poe(Fm(p5))
        self.escs(L5, rmax=1.4, reserva=2.6)
        p5b = [Z1, ("(", WH), Ai, ("-", WH), Ar, (")=", WH), Z2, At]
        L5b = col.poe(Fm(p5b))
        self.gm_copia("B2-4.5", L4b, L5b)
        self.degrau("B2-4.5", "× F_T/ω: F_T k/ω = F_T/v = Z → Z₁(A_i − A_r) = Z₂A_t")
        # B2-4.6 · troca A_t por A_i + A_r (voo da linha B2-4.3) e agrupa
        self.b()
        p6 = [Z1, Ai, ("-", WH), Z1, Ar, ("=", WH), Z2, Ai, ("+", WH), Z2, Ar]
        L6 = col.poe(Fm(p6))
        voos = [(VGroup(*[L3b[0][i] for i in ii(p3b, 0)]), ii(p6, 7)), (VGroup(*[L3b[0][i] for i in ii(p3b, 1)]), ii(p6, 8)),
                (VGroup(*[L3b[0][i] for i in ii(p3b, 2)]), ii(p6, 10))]
        self.escreve(L6, voos=voos, ritmo=self.ritmo_ate(L6, extra_t=2.4, rmax=1.4), nota="A_i + A_r da linha B2-4.3")
        p6b = [Ai, ("(", WH), Z1, ("-", WH), Z2, (")=", WH), Ar, ("(", WH), Z1, ("+", WH), Z2, (")", WH)]
        L6b = col.poe(Fm(p6b))
        L6b.shift(DOWN * 0.15)
        self.gm_copia("B2-4.6", L6, L6b)
        self.degrau("B2-4.6", "Z₁A_i − Z₁A_r = Z₂A_i + Z₂A_r → A_i(Z₁ − Z₂) = A_r(Z₁ + Z₂)")
        # B2-4.7 · ρ (A_r isolado por glyph map)
        self.b()
        p7 = [(r"\rho", WH), ("=", WH), Ar, ("/", WH), Ai, ("=(", WH), Z1, ("-", WH), Z2, (")/(", WH), Z1, ("+", WH), Z2, (")", WH)]
        L7 = col.poe(Fm(p7))
        L7.shift(DOWN * 0.15)
        self.gm_copia("B2-4.7", L6b, L7, rt=1.4)
        self.degrau("B2-4.7", "ρ = A_r/A_i = (Z₁ − Z₂)/(Z₁ + Z₂)")
        # B2-4.8 · τ = 1 + ρ
        self.b()
        col.rola(4)
        p8 = [(r"\tau", WH), ("=", WH), At, ("/", WH), Ai, (r"=1+\rho=2", WH), Z1, ("/(", WH), Z1, ("+", WH), Z2, (")", WH)]
        L8 = col.poe(Fm(p8))
        L8.shift(DOWN * 0.15)
        self.escs(L8, rmax=1.4, reserva=4.5)
        x0 = min(L7.get_left()[0], L8.get_left()[0]) - 0.22
        x1 = max(L7.get_right()[0], L8.get_right()[0]) + 0.25
        mo = moldura(x0, L8.get_bottom()[1] - 0.25, x1, L7.get_top()[1] + 0.12, cor=MOLD)
        self.play(Create(mo), run_time=0.7)
        self.degrau("B2-4.8", "τ = A_t/A_i = 1 + ρ = 2Z₁/(Z₁ + Z₂); moldura nas duas")
        self.ate_t(self.alvo / FPS - 2.6)
        self.marca("10_B2-4_coeficientes")
        # ρ e τ sobem juntos para o slot de cima, numa linha só
        ps = [(r"\rho=(", WH), Z1, ("-", WH), Z2, (")/(", WH), Z1, ("+", WH), Z2, (r")\quad\tau=2", WH), Z1, ("/(", WH), Z1, ("+", WH), Z2, (")", WH)]
        S = Fm(ps)
        poe(S, 2.95, 0.75)
        mo2 = moldura(0.45, 2.65, max(6.9, S.get_right()[0] + 0.22), 3.5, cor=MOLD)
        print(f"[slot] fórmula de {S.get_left()[0]:.2f} a {S.get_right()[0]:.2f} u")
        src_r = VGroup(L7[0][0], *[L7[0][i] for i in range(ii(p7, 5)[0], len(L7[0]))])
        src_t = VGroup(L8[0][0], *[L8[0][i] for i in range(ii(p8, 5)[-1], len(L8[0]))])
        ja_escrita(S)
        self.play(TransformFromCopy(VGroup(src_r, src_t), S), ReplacementTransform(mo, mo2), run_time=1.1)
        print(f"[voo] {self.lote} {self._aid} {self.t:8.2f} ρ e τ das molduras para o slot")
        self.slot = (S, mo2)
        self.fecha_ancora(keep=(S, mo2))

    # ═══════════════════ B2-5 · OS NÚMEROS E OS EXTREMOS (alvo 11) ═══════════════════
    def b25(self):
        self.an("B2-5")
        S, mo2 = self.slot
        sx5, sy5 = 1 / 0.435, 11.5
        t_p2 = self.tq(2)
        T_arr = t_p2 + 2.9
        ch_top = chegadas(T_arr, 4.0, n_antes=int((T_arr - self.t - 1.5) // 4.0)) + [T_arr + 6.0 * k for k in range(1, 12)]
        ch_bot = [T_arr + 6.0 * k for k in range(0, 12)]
        rel = RelMax(self, t=0.0, tmax=T_arr + 0.55).liga(de=self.t)
        rel_b = RelMax(self, t=0.0, tmax=T_arr + 0.55).liga(de=self.t)
        cA = CordaE(self, y_emenda_pulsos("pesada", ch_top), rel, XE, sx5, 2.0, sy5, -1.2, 1.6, "media", "pesada", passo=0.1, nome="B2-5a", escala_r=1.15)
        cB = CordaE(self, y_emenda_pulsos("leve", ch_bot), rel_b, XE, sx5, -0.6, sy5, -1.2, 1.6, "media", "leve", passo=0.1, nome="B2-5b", escala_r=1.15)
        tP = tx("PESADA", -7.55, 3.0, size=14, cor=GEO, ha="left")
        tL = tx("LEVE", -7.55, 0.45, size=14, cor=GEO, ha="left")
        for t_ in (tP, tL):
            t_._coluna = False
        lg = legenda(LEG5, -7.3, -1.38)
        col = Col(self, YS2)
        # B2-5.1 + p1 · pesada: ρ = −1/3 (pulso na emenda de cima)
        L1 = col.lin([("@PESADA: ", WH), (r"\rho=(2{,}0-4{,}0)/(2{,}0+4{,}0)", WH)])
        L1b = col.lin([(r"\rho=-2{,}0/6{,}0=-1/3", WH)])
        self.b()
        self.add(cA, cB)
        self.titulo(TIT["B2-5"], rt=0.9, extra=(nasce(cA), nasce(cB)))
        self.rotulos(tP, tL, lg, ritmo=0.3)
        self.escs(L1, L1b, rmax=1.4)
        self.degrau("B2-5.1", "ρ = (2,0 − 4,0)/(2,0 + 4,0) = −2,0/6,0 = −1/3")
        # B2-5.2 · τ = 2/3
        L2 = col.lin([(r"\tau=(2\cdot 2{,}0)/6{,}0=2/3", WH)])
        self.linha_b(L2, rmax=1.6)
        self.degrau("B2-5.2", "τ = (2·2,0)/6,0 = 2/3")
        # B2-5.3 + p2 · leve: Z₂ = 1,0 kg/s (pulso na emenda de baixo); as duas congelam em t = 0,55 s
        L3 = col.lin([("@LEVE: ", WH), Z2, ("=", WH), RZ([(r"2{,}0\cdot 0{,}50", WH)]), ("=", WH), RZ([(r"1{,}0", WH)]), (r"=1{,}0\ \mathrm{kg/s}", WH)])
        self.b()
        self.escs(L3, rmax=0.85, reserva=0.3)
        while self.t < T_arr + 0.55:
            self.wait(1 / FPS)
        print(f"[congela] {self.lote} {self._aid} {self.t:.2f} t={rel():.3f} (choque + 0,55 s)")
        tt = 0.55
        xr = XE + sx5 * (-V0 * tt)
        xt_p = XE + sx5 * (0.5 * tt)
        xt_l = XE + sx5 * (2.0 * tt)
        n1 = rotulo_mu([(r"-1{,}7\ \mathrm{cm}", XR)], xr, 2.0 - sy5 * A0 / 3 - 0.42, size=22)
        n2 = rotulo_mu([(r"3{,}3\ \mathrm{cm}", XT)], xt_p, 2.0 + sy5 * A0 * 2 / 3 + 0.36, size=22)
        n3 = rotulo_mu([(r"1{,}7\ \mathrm{cm}", XR)], xr, -0.6 + sy5 * A0 / 3 + 0.36, size=22)
        n4 = rotulo_mu([(r"6{,}7\ \mathrm{cm}", XT)], xt_l, -0.6 + sy5 * A0 * 4 / 3 + 0.36, size=22)
        caixas = VGroup(*[RoundedRectangle(corner_radius=0.1, width=m.width + 0.24, height=m.height + 0.16).set_fill(PILULA, 0.85).set_stroke(GEO, 0.8, 0.5).move_to(m) for m in (n1, n2, n3, n4)])
        self.play(FadeIn(caixas), run_time=0.4)
        self.rotulos(n1, n2, n3, n4, ritmo=0.4)
        self.degrau("B2-5.3", "Z₂ = √(2,0·0,50) = √1,0 = 1,0 kg/s; faixas congeladas em t = 0,55 s")
        # B2-5.4 · ρ = +1/3 · τ = 4/3
        L4 = col.lin([(r"\rho=(2{,}0-1{,}0)/3{,}0=+1/3\ \cdot\ \tau=4{,}0/3{,}0=4/3", WH)])
        self.b()
        self.escs(L4, rmax=1.6)
        self.degrau("B2-5.4", "ρ = +1/3 · τ = 4/3")
        # B2-5.5 · A_t e A_r em cm
        L5 = col.lin([At, (r"=(4/3)(5{,}0\ \mathrm{cm})\approx 6{,}7\ \mathrm{cm}", WH)])
        L5b = col.lin([Ar, (r"=(1/3)(5{,}0\ \mathrm{cm})\approx 1{,}7\ \mathrm{cm}", WH)])
        self.linha_b(L5, L5b, rmax=1.6, rmin=0.25)
        self.degrau("B2-5.5", "A_t ≈ 6,7 cm · A_r ≈ 1,7 cm")
        # B2-5.6 · Z₂ → ∞ (parede); mini-cartão volta e o ✓ 1 reacende
        mc = mini_em("esq", oks=(0, 1, 2))
        for c_ in mc.chk:
            c_.set_stroke(opacity=0.6)
        self.b()
        sai(self, caixas, n1, n2, n3, n4, rt=0.3)
        for r_ in (rel, rel_b):
            fz = r_()
            r_.tmax = math.inf
            r_.base, r_.t0 = fz, self.tc()
        print(f"[solta] {self.lote} B2-5 {self.t:.2f} as faixas voltam a andar (as medidas saem com elas)")
        L6 = col.lin([Z2, (r"\to\infty:\ \rho\to -1,\ \tau\to 0\ \ ", WH), ("@PAREDE", GEO)])
        self.play(*entra_cartao(mc, ritmo=0.12), run_time=0.9)
        self.add(mc)
        self.escs(L6, rmax=1.4, reserva=0.9)
        self.play(mc.chk[0].animate.set_stroke(opacity=1.0), run_time=0.5)
        self.degrau("B2-5.6", "Z₂ → ∞: ρ → −1, τ → 0 (parede) · ✓ 1 reacende")
        # B2-5.7 · Z₂ → 0 (anel); ✓ 2 reacende
        L7 = col.lin([Z2, (r"\to 0:\ \rho\to +1,\ \tau\to 2\ \ ", WH), ("@ANEL", GEO)])
        self.linha_b(L7, rmax=1.4, reserva=2.6)
        self.play(mc.chk[1].animate.set_stroke(opacity=1.0), run_time=0.5)
        self.degrau("B2-5.7", "Z₂ → 0: ρ → +1, τ → 2 (anel) · ✓ 2 reacende")
        self.fim_ancora("11_B2-5_numeros_extremos", keep=(S, mo2))

    # ═══════════════════ B2-6 · A ENERGIA CONFERE (alvo 12) ═══════════════════
    def b26(self):
        self.an("B2-6")
        S, mo2 = self.slot
        sx5, sy5 = 1 / 0.435, 11.5
        relm = Relogio(self, t=0.0)
        cm = CordaE(self, y_mao(), relm, -6.4, SX, 2.0, 12.0, 0.0, 3.6, esq=None, dir_="media", passo=1 / 6, nome="B2-6a", no_=False)
        mao = Mao(cm, 0.0)
        bp = BarraP(-7.62, -7.38, 0.4, 1.3, relm)
        rP = rotulo_mu([PP], -7.12, 0.62, size=22)
        t_p1 = self.tq(4)
        T_s = t_p1 + 1.2                     # chegada do pulso que a barra acompanha
        ch = chegadas(T_s, 4.5, n_antes=11, n_depois=12)
        relb = Relogio(self, t=0.0)
        cb = CordaE(self, y_emenda_pulsos("leve", ch), relb, XE, sx5, -0.9, sy5, -1.2, 1.6, "media", "leve", passo=0.1, nome="B2-6b", escala_r=1.15)
        lg = legenda(LEG5 + " (CORDA DE BAIXO)", -7.0, -3.2)
        col = Col(self, YS2)
        # B2-6.1 · P = F_mão v_y = Z v_y²
        L1 = col.lin([PP, ("=", WH), Fmao, (r"\,", WH), vy_, ("=", WH), Z_, ("v_y^2", VEL)])
        self.b()
        self.add(cm, mao, cb)
        relm.liga(de=0.0)
        relb.liga(de=self.t)
        self.titulo_e(TIT["B2-6"], L1, ritmo=0.6, extra=(nasce(cm), nasce(cb), FadeIn(mao), FadeIn(bp)))
        self.rotulos(rP, lg, ritmo=0.35)
        self.degrau("B2-6.1", "P = F_mão v_y = Z v_y²")
        # B2-6.2 · v_y = ωA sen(kx − ωt) · média do sen² = ½
        L2 = col.lin([vy_, ("=", WH), om_, ("A", X), (r"\,\mathrm{sen}(", WH), kk_, ("x-", WH), om_, ("t)", WH)])
        L2b = col.lin([Pbar, ("=", WH), Z_, (r"\omega^2", VEL), ("A^2", X), (r"\,\langle\mathrm{sen}^2\rangle=\tfrac{1}{2}", WH), Z_, (r"\omega^2", VEL), ("A^2", X)])
        self.linha_b(L2, L2b, rmax=1.6)
        self.degrau("B2-6.2", "v_y = ωA sen(kx − ωt) · P̄ = Zω²A²⟨sen²⟩ = ½Zω²A²")
        # B2-6.3 · o número
        L3 = col.lin([Pbar, (r"=\tfrac{1}{2}(2{,}0)(\pi)^2(0{,}050)^2\approx 0{,}025\ \mathrm{W}", WH)])
        self.linha_b(L3, rmax=1.6)
        self.degrau("B2-6.3", "P̄ = ½(2,0)(π)²(0,050)² ≈ 0,025 W")
        # B2-6.4 · razões
        L4 = col.lin([("P_r/P_i", CI), (r"=\rho^2\ \cdot\ ", WH), ("P_t/P_i", CI), ("=(", WH), Z2, ("/", WH), Z1, (r")\,\tau^2", WH)])
        self.linha_b(L4, rmax=1.6)
        self.degrau("B2-6.4", "P_r/P_i = ρ² · P_t/P_i = (Z₂/Z₁)τ²")
        # B2-6.5 + p1 · caso leve em três linhas; a barra de 9 partes se divide
        self.b()
        b9 = barra9(XE, -2.2)
        self.play(*[GrowFromCenter(r_) for r_ in b9], run_time=0.6)
        while relb() < T_s:
            self.wait(1 / FPS)
        um, oito = b9[0], VGroup(*b9[1:])
        x_um0, x_oito0 = um.get_center()[0], oito.get_center()[0]
        alvo_um, alvo_oito = -6.05, -2.05
        tt_um = (x_um0 - alvo_um) / (sx5 * V0)
        tt_oito = (alvo_oito - x_oito0) / (sx5 * 2.0)
        tr = ValueTracker(0.0)
        um.add_updater(lambda m: m.move_to(P3(x_um0 - min(tr.get_value(), tt_um) * sx5 * V0, -2.2)))
        oito.add_updater(lambda m: m.move_to(P3(x_oito0 + min(tr.get_value(), tt_oito) * sx5 * 2.0, -2.2)))
        self.play(tr.animate(rate_func=linear).set_value(max(tt_um, tt_oito)), run_time=max(tt_um, tt_oito))
        um.clear_updaters()
        oito.clear_updaters()
        f19 = rotulo_mu([(r"1/9", CI)], alvo_um, -2.72, size=24)
        f89 = rotulo_mu([(r"8/9", CI)], alvo_oito, -2.72, size=24)
        sl = SetaF((alvo_um - 0.25, -2.2), (alvo_um - 0.85, -2.2), CI, w=2.2, ponta=0.14, larg=0.12)
        sr = SetaF((oito.get_right()[0] + 0.1, -2.2), (oito.get_right()[0] + 0.6, -2.2), CI, w=2.2, ponta=0.14, larg=0.12)
        self.play(Create(sl), Create(sr), run_time=0.4)
        self.rotulos(f19, f89, ritmo=0.3)
        L5 = col.lin([("@LEVE: ", WH), ("P_r/P_i", CI), (r"=(1/3)^2=1/9", WH)])
        L5b = col.lin([("P_t/P_i", CI), (r"=(1{,}0/2{,}0)(4/3)^2=(1/2)(16/9)=8/9", WH)])
        L5c = col.lin([("P_r/P_i", CI), ("+", WH), ("P_t/P_i", CI), (r"=1/9+8/9=1", WH)])
        self.escs(L5, L5b, L5c, rmax=1.4, rmin=0.22)
        self.degrau("B2-6.5", "1/9 + 8/9 = 1; barra de 9 partes: 1 volta, 8 passam")
        # B2-6.6 · identidade geral
        self.b()
        L6 = col.lin([("@SEMPRE: ", WH), (r"\rho^2+(", WH), Z2, ("/", WH), Z1, (r")\,\tau^2", WH)])
        L6b = col.lin([("=[(", WH), Z1, ("-", WH), Z2, (")^2+4", WH), Z1, Z2, ("]/(", WH), Z1, ("+", WH), Z2, (")^2=1", WH)])
        self.escs(L6, L6b, rmax=1.4)
        self.degrau("B2-6.6", "ρ² + (Z₂/Z₁)τ² = [(Z₁ − Z₂)² + 4Z₁Z₂]/(Z₁ + Z₂)² = 1")
        self.fim_ancora("12_B2-6_energia_confere", keep=())
