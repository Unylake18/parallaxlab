"""yt_0087 · PB3 = B3-1 um pedaço de corda · B3-2 a força vertical · B3-3 nasce a equação de onda ·
B3-4 resposta do gancho · B3-5 conta por conta (alvos 14–18)."""
from p87 import *  # noqa: F401,F403
from p87 import _casa, _base_y  # noqa: F401

OX, OY = -7.0, -2.5          # v3 final: painel da curvatura em (−7; −2,5)
DESCE = 0.8                   # v3 final: pedaço de corda (B3-1…B3-3) desce 0,8 u (0,5 do handoff não chega a −2,2 u no N1)


def segue(m, fn):
    """updater que só age fora da caneta (evita deriva do rótulo durante a escrita glifo a glifo)"""
    m.add_updater(lambda mm: None if (getattr(mm, '_em_caneta', False) or not getattr(mm, '_esc', True)) else fn(mm))
    return m

LINS = [2.0, 1.0, 0.0, -1.0, -2.0]     # v3: coluna do B3-4 ao B4-2 (equação no slot de cima), passo 1,0 u


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


def eq_onda(size=M_COL):
    return Fm(EQ, size=size)


def slot_eq():
    """Equação de onda emoldurada parada no slot de cima (x de 0,5 a 5,4; y de 2,6 a 3,45)."""
    e = eq_onda()
    e.move_to(P3(2.95, 3.025))
    m = moldura(0.5, 2.6, 5.4, 3.45, cor=MOLD)
    ja_escrita(e)
    return VGroup(e, m)


# ═══════════════ o pedaço de corda (zoom sem escala) ═══════════════
def f_c(u):
    return 0.1 + 0.09 * (np.asarray(u, float) + 6.5) ** 2 - DESCE


def fp_c(u):
    return 0.18 * (np.asarray(u, float) + 6.5)


class Pedaco:
    """Trecho curvo da corda com o pedaço rosa entre xa e xb (trackers), oscilando devagar para cima e para baixo
    (o pedaço faz parte de uma onda: sobe e desce). Peças criadas sob pedido, todas presas aos trackers."""

    def __init__(self, cena, xa=-4.9, xb=-2.5):
        self.c = cena
        self.xa, self.xb = ValueTracker(xa), ValueTracker(xb)
        self.t0 = cena.tc()

    def dy(self):
        return 0.10 * math.sin(2 * math.pi * (self.c.tc() - self.t0) / 4.0)

    def f(self, u):
        return float(f_c(u)) + self.dy()

    def P(self, u):
        return P3(u, self.f(u))

    def curva(self):
        m = VMobject().set_stroke(STEEL, 2.5)
        m.joint_type = LineJointType.ROUND
        us = np.linspace(-7.0, -1.4, 300)
        m.add_updater(lambda mm: mm.set_points_as_corners([P3(u, y) for u, y in zip(us, f_c(us) + self.dy())]))
        m.update()
        return m

    def peca(self):
        m = VMobject().set_stroke(MAS, 7.0)
        m.joint_type = LineJointType.ROUND
        m.cap_style = CapStyleType.ROUND

        def up(mm):
            us = np.linspace(self.xa.get_value(), self.xb.get_value(), 60)
            mm.set_points_as_corners([P3(u, y) for u, y in zip(us, f_c(us) + self.dy())])
        m.add_updater(up)
        up(m)
        return m

    def chave(self):
        g = VGroup()

        def up(mm):
            a, b = self.xa.get_value(), self.xb.get_value()
            n = chave_h(a, b, -0.55 - DESCE, GEO)
            mm.become(n)
        g.add_updater(up)
        up(g)
        return g

    def guias(self):
        g = VGroup(DashedLine(P3(0, 0), P3(0, 1)), DashedLine(P3(0, 0), P3(0, 1)))

        def up(mm):
            for d, u in zip(mm, (self.xa.get_value(), self.xb.get_value())):
                d.become(DashedLine(P3(u, -0.45 - DESCE), self.P(u), dash_length=0.08, dashed_ratio=0.5, stroke_width=1.2, color=GEO).set_stroke(opacity=0.6))
        g.add_updater(up)
        up(g)
        return g

    def rot_dx(self):
        r = Fm([dx_], size=24, caneta=False)
        r._coluna = False
        segue(r, lambda m: m.move_to(P3((self.xa.get_value() + self.xb.get_value()) / 2, -0.98 - DESCE)))
        r.update()
        return r

    def rot_x(self):
        a = Fm([(r"x", GEO)], size=24, caneta=False)
        b = Fm([(r"x+\Delta x", GEO)], size=24, caneta=False)
        for m in (a, b):
            m._coluna = False
        segue(a, lambda m: m.move_to(P3(self.xa.get_value() - 0.1, -1.35 - DESCE)))
        segue(b, lambda m: m.move_to(P3(self.xb.get_value() + 0.35, -1.35 - DESCE)))
        a.update()
        b.update()
        return VGroup(a, b)

    def rot_dm(self):
        r = Fm([dm_, ("=", MAS), mu_, dx_], size=24, caneta=False)
        r._coluna = False
        xm0 = (self.xa.get_value() + self.xb.get_value()) / 2
        segue(r, lambda m: m.move_to(P3(xm0 - 0.2, self.f(xm0) + 0.62)))
        r.update()
        return r

    def forca(self, lado, L_=1.6):
        """F_T tangente na ponta (lado −1: ponta x, puxa para trás e para baixo; +1: ponta x + Δx)."""
        def f():
            u = self.xa.get_value() if lado < 0 else self.xb.get_value()
            s = float(fp_c(u))
            n = math.hypot(1, s)
            p = self.P(u)
            return ((p[0], p[1]), (p[0] + lado * L_ / n, p[1] + lado * L_ * s / n))
        s_ = SetaViva(f, FC, w=2.6, ponta=0.2, larg=0.16)
        r = Fm([FT_], size=24, caneta=False)
        r._coluna = False

        def up(m):
            (_, _), (bx, by) = f()
            m.move_to(P3(bx + lado * 0.32, by + (0.05 if lado > 0 else -0.12)))
        segue(r, up)
        up(r)
        return s_, r

    def vertical(self, lado, L_=1.6):
        def f():
            u = self.xa.get_value() if lado < 0 else self.xb.get_value()
            s = float(fp_c(u))
            n = math.hypot(1, s)
            p = self.P(u)
            return ((p[0], p[1]), (p[0], p[1] + lado * L_ * s / n))
        return SetaViva(f, FC, w=2.6, ponta=0.2, larg=0.16)

    def triangulo(self, lado, nome):
        """Triângulo da inclinação: cateto horizontal GEO de 1 u, cateto vertical laranja, arco âmbar θ."""
        u0 = self.xa.get_value() if lado < 0 else self.xb.get_value()
        s = float(fp_c(u0))
        h = VMobject().set_stroke(GEO, 1.6)
        vv = VMobject().set_stroke(X, 2.6)
        arc = VMobject().set_stroke(ANG, 2.0)
        th = Fm([(r"\theta_" + nome, ANG)], size=22, caneta=False)
        th._coluna = False

        def up(m):
            p = self.P(u0)
            x2, y2 = p[0] + lado * 1.0, p[1] + lado * 1.0 * s
            h.set_points_as_corners([p, P3(x2, p[1])])
            vv.set_points_as_corners([P3(x2, p[1]), P3(x2, y2)])
            a0 = 0.0 if lado > 0 else math.pi
            a1 = a0 + math.atan(s)
            arc.become(Arc(radius=0.42, start_angle=a0, angle=a1 - a0, arc_center=p).set_stroke(ANG, 2.0))
            if not (getattr(th, '_em_caneta', False) or not getattr(th, '_esc', True)):
                th.move_to(P3(p[0] + lado * 0.68, p[1] + (0.14 if lado > 0 else 0.30)))     # θ₁ acima do cateto horizontal (a F_T sai para baixo)
        g = VGroup(h, vv, arc, th)
        g.add_updater(up)
        up(g)
        g.h, g.vv, g.arc, g.th = h, vv, arc, th
        return g


class PB3(C87P):
    ANTES = TITULOS["B2-5"]

    def corpo(self):
        self.b31()
        self.b32()
        self.b33()
        self.b34()
        self.b35()

    # ═══════════════════ B3-1 · UM PEDAÇO DE CORDA (alvo 14) ═══════════════════
    def b31(self):
        self.an("B3-1")
        pd = Pedaco(self)
        self.pd = pd
        cv = pd.curva()
        lg = leg("PESO FORA (MESA LISA) · INCLINAÇÕES PEQUENAS · TRECHO AMPLIADO", -7.0, -3.3)
        self.titulo(TITULOS["B3-1"], rt=1.2, extra=(Create(cv),))
        # B3-1.1 · Δm = μ Δx (o pedaço rosa e a chave)
        self.b()
        pc_ = pd.peca()
        ch, gu, rdx, rx, rdm = pd.chave(), pd.guias(), pd.rot_dx(), pd.rot_x(), pd.rot_dm()
        self.play(Create(pc_), run_time=0.7)
        self.play(Create(ch), Create(gu), run_time=0.5)
        self.add(ch, gu)
        self.rotulos(rdx, rx, rdm, lg, ritmo=0.35)
        L1 = Lc([dm_, ("=", MAS), mu_, dx_], LIN[0])
        self.voaA(L1, [rdm], nota="Δm do desenho")
        self.degrau("B3-1.1", "Δm = μ Δx")
        # B3-1.p0 · as duas F_T tangentes nascem
        self.b()
        fa, ra = pd.forca(-1)
        fb, rb = pd.forca(+1)
        self.play(Create(fa), Create(fb), run_time=0.7)
        self.rotulos(ra, rb, ritmo=0.4)
        self.f_tg = (fa, ra, fb, rb)
        # B3-1.2 · |F_T| ≈ constante
        self.b()
        L2 = Lc([("|", WH), FT_, (r"|\approx", WH), ("@ CONSTANTE (INCLINAÇÕES PEQUENAS)", WH)], LIN[1])
        self.escs(L2, rmax=1.6)
        self.degrau("B3-1.2", "|F_T| ≈ constante (pequenas inclinações)")
        # B3-1.p1 + B3-1.3 · os triângulos da inclinação e F_y
        self.b()
        t1, t2 = pd.triangulo(-1, "1"), pd.triangulo(+1, "2")
        self.tris = (t1, t2)
        self.play(Create(t1.h), Create(t2.h), run_time=0.45)
        self.play(Create(t1.vv), Create(t2.vv), run_time=0.45)
        self.play(Create(t1.arc), Create(t2.arc), run_time=0.4)
        self.rotulos(t1.th, t2.th, ritmo=0.4)
        self.add(t1, t2)
        L3 = Lc([Fy_, "=", FT_, r"\,\mathrm{sen}\,", th_, r"\approx", FT_, r"\,\mathrm{tg}\,", th_, "=", FT_, r"\,"] + dx1(), LIN[2])
        self.voaA(L3, [t2.th], nota="θ do triângulo")
        self.degrau("B3-1.3", "F_y = F_T sen θ ≈ F_T tg θ = F_T ∂y/∂x")
        # B3-1.4 · F_x ≈ F_T (cancelam)
        self.b()
        L4 = Lc([Fx_, "=", FT_, r"\cos", th_, r"\approx", FT_, ("@  (CANCELAM)", GEO)], LIN[3])
        self.escs(L4, rmax=1.6)
        self.degrau("B3-1.4", "F_x = F_T cos θ ≈ F_T (os dois lados se cancelam)")
        # B3-1.5 · o erro na rampa do gancho
        self.b()
        L5 = Lc([r"\mathrm{tg}\,", th_, r"=0{,}20:\ \mathrm{sen}\,", th_, r"=0{,}196\ (2\%)\ \ \cos", th_, "=0{,}981"], LIN[4])
        self.escs(L5, rmax=1.6)
        self.degrau("B3-1.5", "tg θ = 0,20: sen θ = 0,196 (2 %) · cos θ = 0,981")
        self.marca_fim("14_B3-1_pedaco_forcas")
        self.base_pd = (cv, pc_, ch, gu, rdx, rx, rdm, lg)
        self.fecha_ancora(keep=self.base_pd)

    # ═══════════════════ B3-2 · A FORÇA VERTICAL (alvo 15) ═══════════════════
    def b32(self):
        self.an("B3-2")
        pd = self.pd
        va, vb = pd.vertical(-1), pd.vertical(+1)
        ra = Fm([("-", FC), FT_], size=22, caneta=False)
        rb = Fm([("+", FC), FT_], size=22, caneta=False)
        for r_ in (ra, rb):
            r_._coluna = False
        segue(ra, lambda m: m.move_to(P3(pd.xa.get_value() - 0.6, pd.f(pd.xa.get_value()) - 0.5)))
        segue(rb, lambda m: m.move_to(P3(pd.xb.get_value() - 0.55, pd.f(pd.xb.get_value()) + 0.62)))
        ra.update()
        rb.update()
        # B3-2.1 · esquerda (1ª frase da âncora: título e setas verticais juntos)
        self.b()
        self.titulo(TITULOS["B3-2"], rt=0.7, extra=(Create(va), Create(vb)))
        self.rotulos(ra, ritmo=0.4)
        L1 = Lc([("@ESQUERDA: ", WH), "-", FT_, r"\,"] + dx1(r"\,|_x"), LIN[0])
        self.voaA(L1, [ra], nota="−F_T da ponta x")
        self.degrau("B3-2.1", "esquerda: −F_T ∂y/∂x|ₓ")
        # B3-2.2 · direita
        self.b()
        self.rotulos(rb, ritmo=0.4)
        L2 = Lc([("@DIREITA: ", WH), "+", FT_, r"\,"] + dx1(r"\,|_{x+\Delta x}"), LIN[1])
        self.voaA(L2, [rb], nota="+F_T da ponta x + Δx")
        self.degrau("B3-2.2", "direita: +F_T ∂y/∂x|ₓ₊Δₓ")
        # B3-2.3 · soma: as duas parcelas se juntam no colchete
        self.b()
        L3 = Lc([Fy_, "=", FT_, r"\,[\,"] + dx1(r"\,|_{x+\Delta x}") + ["-"] + dx1(r"\,|_x") + [r"\,]"], LIN[2])
        self.voaA(L3, [L2[1], L1[1]], nota="as duas parcelas")
        self.degrau("B3-2.3", "F_y = F_T [∂y/∂x|ₓ₊Δₓ − ∂y/∂x|ₓ]")
        self.marca_fim("15_B3-2_diferenca_inclinacoes")
        self.fecha_ancora(keep=self.base_pd, antes=0.8)       # as linhas antigas saem inteiras ≥ 0,3 s antes da caneta do B3-3

    # ═══════════════════ B3-3 · NASCE A EQUAÇÃO DE ONDA (alvo 16) ═══════════════════
    def b33(self):
        self.an("B3-3")
        pd = self.pd
        fa, ra = pd.forca(-1)
        fb, rb = pd.forca(+1)
        BR = [r"\,[\,"] + dx1(r"\,|_{x+\Delta x}") + ["-"] + dx1(r"\,|_x") + [r"\,]"]
        # B3-3.1 · Newton com Δx (1ª frase da âncora: título e forças juntos)
        self.b()
        self.titulo(TITULOS["B3-3"], rt=0.7, extra=(Create(fa), Create(fb)))
        self.rotulos(ra, rb, ritmo=0.4)
        # v3: as duas tangentes ganham o mesmo rótulo da conta, e o termo correspondente voa da tangente enquanto a caneta escreve
        xa_, xb_ = pd.xa.get_value(), pd.xb.get_value()
        rtl = rot_m(dx1(r"\,|_x"), xa_ - 0.45, pd.f(xa_) + 0.62, size=22, ha="center")
        rtr = rot_m(dx1(r"\,|_{x+\Delta x}"), xb_ - 0.95, pd.f(xb_) + 0.62, size=22, ha="center")
        self.rotulos(rtl, rtr, ritmo=0.4)
        pares1 = [mu_, dx_, r"\,", D2YDT2, "=", FT_] + BR
        L1 = Lc(pares1, LIN[0])
        idxR = ii(pares1, 7) + ii(pares1, 8) + ii(pares1, 9)
        idxL = ii(pares1, 11) + ii(pares1, 12) + ii(pares1, 13)
        self.escreve(L1, voos=[(rtr, idxR), (rtl, idxL)], ritmo=min(1.4, self.ritmo_ate(L1, extra_t=1.0)), nota="∂y/∂x das duas tangentes")
        self.degrau("B3-3.1", "μ Δx ∂²y/∂t² = F_T [∂y/∂x|ₓ₊Δₓ − ∂y/∂x|ₓ] (termos voam das tangentes)")
        # B3-3.2 · ÷ Δx (glyph map: o Δx da esquerda some, o da direita vai para baixo do colchete) · duas sublinhas
        self.b()
        L2 = VGroup(Lc([(r"\div\,\Delta x:\ \ ", GEO), mu_, r"\,", D2YDT2], LIN[1]),
                    Lc(["=", FT_] + BR + [("/", WH), dx_], LIN[2], x=COLX + 0.5))
        L2[1]._coluna = True
        self.pena(L2[0], ritmo=0.8)
        self.gmA("B3-3.2 ÷Δx", L1, L2[1], copia=True, rt=1.3)
        self.degrau("B3-3.2", "÷ Δx: μ ∂²y/∂t² = F_T [ … ]/Δx")
        # B3-3.p1 · o pedaço encolhe
        self.b()
        sx_ = Fm([(r"\Delta x\to 0", GEO)], size=22, caneta=False)
        sx_.move_to(P3(-2.45, -0.98 - DESCE))
        sx_._coluna = False
        se = SetaF((-3.2, -0.98 - DESCE), (-3.7, -0.98 - DESCE), GEO, w=1.8, ponta=0.14, larg=0.12)
        self.play(FadeOut(rtl), FadeOut(rtr), run_time=0.3)
        self.remove(rtl, rtr)
        self.play(pd.xb.animate(rate_func=smooth).set_value(-4.3), run_time=3.2)
        self.play(Create(se), run_time=0.3)
        self.rotulos(sx_, ritmo=0.4)
        # B3-3.3 · o limite é a derivada da inclinação
        self.b()
        L3 = Lc([(r"\Delta x\to 0:\ ", GEO), (r"[\ \cdots\ ]/", WH), dx_, (r"\ \to\ ", WH)] + dx2(), LIN[3])
        self.escs(L3, rmax=1.6)
        self.degrau("B3-3.3", "Δx → 0: [ … ]/Δx → ∂²y/∂x²")
        # B3-3.4
        self.b()
        L4 = Lc([mu_, r"\,", D2YDT2, "=", FT_, r"\,"] + dx2(), LIN[4])
        self.escs(L4, rmax=1.6)
        self.degrau("B3-3.4", "μ ∂²y/∂t² = F_T ∂²y/∂x²")
        # B3-3.5 · μ atravessa a igualdade (glyph map) + moldura turquesa
        self.b()
        L5 = Lc(EQ, LIN[5] - 0.05)
        self.gmA("B3-3.5 μ atravessa", L4, L5, copia=True, rt=1.4)
        mo = moldura(L5.get_left()[0] - 0.22, L5.get_bottom()[1] - 0.2, L5.get_right()[0] + 0.22, L5.get_top()[1] + 0.2, cor=MOLD)
        self.play(Create(mo), run_time=0.6)
        self.degrau("B3-3.5", "∂²y/∂t² = (F_T/μ) ∂²y/∂x² (moldura)")
        # B3-3.6 · a unidade aberta
        self.b()
        L6 = Lc([("[", WH), FT_, "/", mu_, r"]=\mathrm{N/(kg/m)}=\mathrm{(kg\cdot m/s^2)/(kg/m)}=\mathrm{m^2/s^2}"], LIN[6] - 0.1)
        self.escs(L6, rmax=1.4, reserva=3.2)
        self.degrau("B3-3.6", "[F_T/μ] = N/(kg/m) = (kg·m/s²)/(kg/m) = m²/s²")
        self.marca_fim("16_B3-3_equacao_de_onda", antes=2.4)
        # a equação emoldurada sobe para o slot de cima (fica do B3-4 ao B4-3)
        sl = slot_eq()
        sai_ = [L1, L2, L3, L4, L6]
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.play(Transform(L5, sl[0]), Transform(mo, sl[1]), run_time=0.9)
        self.remove(L5, mo)
        self.add(sl)
        self.slot = sl
        self.fecha_ancora(keep=(sl,), antes=0.5)

    # ═══════════════════ B3-4 · QUEM ACELERA É QUEM ESTÁ NA CURVA (alvo 17) ═══════════════════
    def b34(self):
        self.an("B3-4")
        rel = Relogio(self, t=0.0)
        cd = Corda(self, lambda xs, t: tri(xs), rel, m0=-1.2, m1=1.2, xa=-3.6 - 3.6, sx=3.0, yc=0.7, passo=0.1, r=0.08,
                   mao=False, acel=(lambda xs, t: FT1 / MU1 * tri_pp(xs), 0.08), nome="B3-4")
        cd.aa.set_value(0.0)
        q = topo_txt("QUEM ACELERA NUMA ONDA?", 20, x=-3.6)
        lg = leg("VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 5×", -6.5, -3.45)     # fora do eixo vertical do painel e do rótulo −8,0
        self.add(cd)
        # B3-4.1 · rampa: curvatura zero → a = 0 (1ª frase: título, corda, setas e painel juntos)
        self.b()
        pn = Painel(OX, OY, 7.0, 0.9, hneg=0.8, rot_x="x", roty=tuple(dx2()), marcas_y=[(-0.8, "−8,0"), (0.4, "+4,0")])
        self.titulo(TITULOS["B3-4"], rt=1.4, extra=(*nasce_corda(cd), *entra_painel(pn)))
        self.play(cd.aa.animate.set_value(1.0), run_time=0.5)
        self.rotulos(q, lg, ritmo=0.3)
        t0c = self.tc()
        xm_min, xm_max = (OX - (-3.6)) / 3.0, (OX + 7.0 - (-3.6)) / 3.0

        def tau():
            return xm_min + (xm_max - xm_min) * min(1.0, (self.tc() - t0c) / 7.0)
        cc = curva_cursor(lambda xm: float(tri_pp(xm)), tau, -3.6, OY, 3.0, 0.1, WH, xm_max, w=2.4, n=1400, tmin=xm_min)
        pcur = Dot(radius=0.05, color=WH)
        pcur.add_updater(lambda m: m.move_to(cc.ponta()).set_opacity(1.0 if tau() < xm_max - 1e-3 else 0.0))
        self.add(cc, pcur)
        L1 = Lc([("@RAMPA: ", WH)] + dx2(r"=0\ \Rightarrow\ ") + [ac_, "=0"], LINS[0])
        self.escs(L1, rmax=1.6)
        self.ate_t(t0c + 7.2)
        gd = VGroup(*[tracejado((-3.6 + 3.0 * xq, OY + 0.1 * float(tri_pp(xq))), (-3.6 + 3.0 * xq, 0.7 + SY * float(tri(xq)) - (0.12 if xq == 0 else -0.1)), GEO, 1.1, 0.6, dash=0.07)
                      for xq in (-BQ, 0.0, BQ)])
        self.play(*[Create(g_) for g_ in gd], run_time=0.8)
        # o cursor continua varrendo a curvatura (x de um lado ao outro) enquanto a conta é escrita: tela nunca parada
        sw = Dot(radius=0.055, color=VEL)

        def up_sw(m):
            tt = self.tc() - t0c - 7.0
            if tt < 0:
                m.set_opacity(0.0)
                return
            xm = xm_min + (xm_max - xm_min) * (0.5 - 0.5 * math.cos(2 * math.pi * tt / 12.0))
            m.move_to(P3(-3.6 + 3.0 * xm, OY + 0.1 * float(tri_pp(xm)))).set_opacity(1.0)
        sw.add_updater(up_sw)
        up_sw(sw)
        self.add(sw)
        self.degrau("B3-4.1", "rampa: ∂²y/∂x² = 0 ⇒ a_y = 0")
        # B3-4.2 · bico: a diferença das inclinações sobre a janela (os números do painel voam)
        self.b()
        chb = chave_h(-3.6 - 0.15, -3.6 + 0.15, 0.7 + SY * float(tri(0.0)) + 0.24, GEO, para_baixo=False, h=0.09)
        rcb = rot_m([(r"0{,}050\,\mathrm{m}", GEO)], -3.6, 0.7 + SY * float(tri(0.0)) + 0.58, size=21, ha="center")
        self.play(Create(chb), run_time=0.4)
        self.rotulos(rcb, ritmo=0.35)
        P2a = [("@BICO: ", WH)] + dx2(r"\approx(-0{,}20-0{,}20)/0{,}050")
        L2a = Lc(P2a, LINS[1])
        self.voaA(L2a, [rcb], nota="0,050 da chave", ritmo=min(1.4, self.ritmo_ate(L2a, extra_t=4.0)))
        P2b = [r"\ \ =-0{,}40/0{,}050=", "-8{,}0", r"\,\mathrm{m^{-1}}"]
        L2b = Lc(P2b, LINS[2])
        mk8 = pn.marcas[1] if len(pn.marcas) > 1 else None
        self.escreve(L2b, voos=[(mk8, ii(P2b, 1))], ritmo=0.8, nota="−8,0 da marca do painel")
        self.degrau("B3-4.2", "bico: ∂²y/∂x² ≈ (−0,20 − 0,20)/0,050 = −0,40/0,050 = −8,0 m⁻¹")
        # B3-4.3 · a_y = (F_T/μ)(−8,0)
        self.b()
        L3 = Lc([ac_, r"=(2{,}0/2{,}0)(-8{,}0)=-8{,}0\,\mathrm{m/s^2}"], LINS[3])
        self.escs(L3, rmax=1.6)
        self.degrau("B3-4.3", "a_y = (2,0/2,0)(−8,0) = −8,0 m/s²")
        # B3-4.4 · base
        self.b()
        P4 = [("@BASE: ", WH), ac_, r"\approx", "+4{,}0", r"\,\mathrm{m/s^2}"]
        L4 = Lc(P4, LINS[4])
        self.escs(L4, rmax=1.6)
        self.degrau("B3-4.4", "base: a_y ≈ +4,0 m/s²")
        self.marca_fim("17_B3-4_resposta_gancho")
        self.fecha_ancora(keep=(self.slot,))

    # ═══════════════════ B3-5 · CONTA POR CONTA (alvo 18) ═══════════════════
    def b35(self):
        self.an("B3-5")
        t0 = self.tc()
        X3 = [-6.0, -4.0, -2.0]
        Y3 = [-0.9, 0.3, -0.2]
        FA = [0.0, 2.1, 4.0]

        def yj(j):
            return Y3[j] + 0.07 * math.sin(2 * math.pi * (self.tc() - t0) / 3.0 + FA[j])

        def pts():
            return [P3(-7.2, -1.3)] + [P3(x, yj(j)) for j, x in enumerate(X3)] + [P3(-0.8, -0.5)]
        fio = VMobject().set_stroke(STEEL, 2.0)
        fio.add_updater(lambda m: m.set_points_as_corners(pts()))
        fio.update()
        cs = VGroup(*[Circle(radius=0.2).set_fill(CONTA, 1).set_stroke(MAS, 1.8) for _ in X3])
        cs.add_updater(lambda m: [c.move_to(pts()[j + 1]) for j, c in enumerate(m)])
        cs.update()
        rots = VGroup(*[Fm([(r"y_{" + n + "}", X)], size=24, caneta=False) for n in ("j-1", "j", "j+1")])
        for j, r_ in enumerate(rots):
            r_._coluna = False
            segue(r_, lambda m, j=j: m.move_to(P3(X3[j], yj(j) - 0.62)))
            r_.update()

        def fseta(lado):
            def f():
                p = pts()
                a, b = p[2], p[2 + lado]
                d = b - a
                d = 1.5 * d / np.linalg.norm(d)
                return ((a[0], a[1]), (a[0] + d[0], a[1] + d[1]))
            return f
        fs = VGroup(SetaViva(fseta(-1), FC, w=2.4, ponta=0.18, larg=0.15), SetaViva(fseta(+1), FC, w=2.4, ponta=0.18, larg=0.15))
        cha = VGroup(chave_h(-6.0, -4.0, -2.5, GEO), chave_h(-4.0, -2.0, -2.5, GEO))
        ras = VGroup(*[rot_m([("a", GEO)], x, -2.5 - 0.48, size=24, ha="center") for x in (-5.0, -3.0)])
        self.titulo(TITULOS["B3-5"], rt=1.0, extra=(Create(fio), *[GrowFromCenter(c) for c in cs]))
        self.add(fio, cs)
        self.rotulos(*rots, ritmo=0.35)
        self.play(Create(cha), run_time=0.5)
        self.rotulos(*ras, ritmo=0.35)
        # B3-5.1 · as duas forças na conta j (duas sublinhas)
        self.b()
        self.play(Create(fs[0]), Create(fs[1]), run_time=0.6)
        self.add(fs)
        L1a = Lc([("m", MAS), r"\,", (r"\ddot y_j", ACC), "=(", FT_, "/", ("a", GEO), ")(", (r"y_{j+1}-y_j", X), ")"], LINS[0])
        L1b = Lc([r"\ \ \ \ -(", FT_, "/", ("a", GEO), ")(", (r"y_j-y_{j-1}", X), ")"], LINS[1])
        self.escs(L1a, L1b, rmax=1.5)
        self.degrau("B3-5.1", "m ÿ_j = (F_T/a)(y_{j+1} − y_j) − (F_T/a)(y_j − y_{j−1})")
        # B3-5.2 · m = μa (duas sublinhas)
        self.b()
        L2 = Lc([("m", MAS), ("=", MAS), mu_, ("a", GEO), r":\ ", (r"\ddot y_j", ACC), "=(", FT_, "/", mu_, r")\,(", (r"y_{j+1}-2y_j+y_{j-1}", X), ")/", ("a^2", GEO)], LINS[2])
        self.escs(L2, rmax=1.5)
        self.degrau("B3-5.2", "m = μa: ÿ_j = (F_T/μ)(y_{j+1} − 2y_j + y_{j−1})/a²")
        # B3-5.3 · a → 0: a diferença da diferença vira a curvatura
        self.b()
        L3 = Lc([("a", GEO), r"\to 0:\ (", (r"y_{j+1}-2y_j+y_{j-1}", X), ")/", ("a^2", GEO), r"\to "] + dx2(), LINS[3])
        self.escs(L3, rmax=1.6, reserva=2.6)
        self.degrau("B3-5.3", "a → 0: (y_{j+1} − 2y_j + y_{j−1})/a² → ∂²y/∂x²")
        # a moldura da equação de onda pisca uma vez (só opacidade 100 → 60 → 100 %)
        mo = self.slot[1]
        self.play(mo.animate(rate_func=there_and_back).set_stroke(opacity=0.6), run_time=0.9)
        mo.set_stroke(opacity=1.0)
        self.marca_fim("18_B3-5_contas")
        self.fecha_ancora(keep=(self.slot,))
