"""yt_0090 · PB5 = B5-1 as ondas do lago (água profunda, ω = √(g k), trens em fila) · B5-2 a pedra no lago (alvos 17–18).
Lago em corte: 8,0 m de x = −7,0 a −0,6 u, nível y = 1,0, deslocamento ×6 (6 u por metro); pedra vista de cima em (4,3; −1,35)."""
from p90 import *  # noqa: F401,F403
from p90 import _base_y  # noqa: F401

VF_A = math.sqrt(G * 1.0 / (2 * math.pi))       # 1,249 m/s
VG_A = VF_A / 2                                  # 0,624 m/s


class Agua(VMobject):
    """Água azul-petróleo translúcida SÓ abaixo da superfície: o polígono usa exatamente os pontos do fio da superfície
    (gancho da Cadeia, mesmo quadro) e fecha em y = yfundo; nada de preenchimento acima da linha."""

    def __init__(self, cad, yfundo=-2.0):
        super().__init__()
        self.cad, self.yf = cad, yfundo
        self.al = ValueTracker(1.0)
        self.set_stroke(width=0).set_fill(AGUA, 0.6)
        self.set_z_index(-2)
        cad.hooks.append(self.atualiza)
        self.atualiza()

    def atualiza(self):
        P = np.asarray(self.cad.fio.get_anchors())
        if len(P) < 3 or self.cad.fio.get_stroke_opacity() < 0.01:
            self.set_points_as_corners([P3(0, 0), P3(1e-4, 0), P3(0, 1e-4), P3(0, 0)]).set_fill(AGUA, 0)
            return self
        pts = [P3(p[0], p[1]) for p in P] + [P3(P[-1][0], self.yf), P3(P[0][0], self.yf)]
        self.set_points_as_corners(pts + [pts[0]])
        self.set_fill(AGUA, 0.6 * self.al.get_value())
        return self


class Pedra(VGroup):
    """Pedra no lago vista de cima: anel do grupo (ciano tracejado) e anéis de crista (laranja) que nascem por dentro e
    somem ao alcançar o anel do grupo. Loop contínuo de 6 s (esquema em câmera lenta 0,26×: a razão 2 : 1 é exata)."""

    def __init__(self, cena, c=(4.3, -1.35), r0=0.6, rmax=1.55, per=6.0, dl=0.20):
        super().__init__()
        self._c = (lambda c_: (lambda: c_))(cena)
        self.cx, self.cy, self.r0, self.rmax, self.per, self.dl = c[0], c[1], r0, rmax, per, dl
        self.t0 = None
        self.esc = (rmax - r0) / VG_A / per                 # segundos físicos por segundo de tela
        self.anelg = DashedVMobject(Circle(radius=1.0), num_dashes=48, dashed_ratio=0.55).set_stroke(CIA, 1.8)
        self.aneis = VGroup(*[Circle(radius=1.0).set_stroke(X, 1.6, 0) for _ in range(9)])
        self.centro = Dot(P3(*c), radius=0.06, color=GEO)
        self.add(self.aneis, self.anelg, self.centro)
        self._rg = 1.0
        self.add_updater(lambda m: m.atualiza())

    def atualiza(self):
        tc = self._c().tc()
        if self.t0 is None:
            self.t0 = tc
        u = (tc - self.t0) % self.per
        tf = u * self.esc
        R = self.r0 + VG_A * tf
        fade = min(1.0, u / 0.3, (self.per - u) / 0.3)
        self.anelg.scale(R / self._rg)
        self._rg = R
        self.anelg.move_to(P3(self.cx, self.cy)).set_stroke(CIA, 1.8, fade)
        base = (VF_A * tf) % self.dl
        for k, an in enumerate(self.aneis):
            r = R - 0.9 + base + k * self.dl - self.dl
            if r <= 0.05 or r >= R:
                an.set_stroke(X, 1.6, 0)
                an.set_width(0.1).move_to(P3(self.cx, self.cy))
                continue
            s = (r - (R - 0.95)) / 0.95
            op = float(min(1.0, max(0.0, s / 0.6)) * min(1.0, max(0.0, (R - r) / 0.12)))
            an.set_width(2 * r).move_to(P3(self.cx, self.cy)).set_stroke(X, 1.6, op * fade)
        return self


class PB5(C90P):
    ANTES = TITULOS["B4-2"]

    def corpo(self):
        self.b51()
        self.b52()

    # ═══════════════════ B5-1 · AS ONDAS DO LAGO (alvo 17) ═══════════════════
    def b51(self):
        self.an("B5-1")
        rel = Relogio(self, t=5.0).liga()
        mot = mot_fila(1.0, 1.2, -1.0, 9.0, n=11, rel="agua", dx=0.02, L=200.0, amp=0.06, x_min=-150.0)
        cad = Cadeia(self, LAGO, mot, rel, lisa=True, contas=False, mf=0, w_lisa=2.4, cor_fio=X, nome="B5 lago")
        cad.mistura_fio = False
        agua = Agua(cad, yfundo=-2.0)
        fio_c = Line(ORIGIN, UP).set_stroke(CIA, 1.2, 0)

        def up_fio(m):
            d = pts.visivel("ciano")
            if d is None or d.get_fill_opacity() < 0.3:
                m.set_stroke(CIA, 1.2, 0)
                return
            t, xs, y, envs, yd, yb = cad.ult
            xm = float((d.get_center()[0] - cad.pal.x0) / cad.pal.sx)
            ys = float(np.interp(xm, xs, y))
            m.put_start_and_end_on(d.get_center() + UP * 0.09, P3(float(d.get_center()[0]), float(cad.Y(ys)))).set_stroke(CIA, 1.2, 0.75)
        fio_c.add_updater(up_fio)
        pts = Pontos(self, cad, VF_A, ntrens=11, auto=(0.6, -1.0), dy_c=0.30, dy_a=0.25, nome="B5")
        tl = tg("ÁGUA PROFUNDA · CORTE DE LADO", -6.9, -1.75, size=12.5, ha="left")
        self.cad, self.agua, self.pts, self.tl, self.mot, self.rel, self.fio_c = cad, agua, pts, tl, mot, rel, fio_c
        Yc = [2.0 - 0.8 * i for i in range(6)]
        # B5-1.1 · v_φ = √(gλ/2π) (dada)
        self.b()
        L1 = Lc([vf_, "=", RZ([g_, la_, (r"/2\pi", WH)]), ("@  (DADA)", GEO)], Yc[0])
        self.add(agua, cad, fio_c, pts)
        cad.cf.set_value(0.0)
        self.titulo_e(TITULOS["B5-1"], L1, antes=(cad.cf.animate(rate_func=linear).set_value(1.0),))
        self.rotulos(tl, ritmo=0.35)
        self.degrau("B5-1.1", "v_φ = √(gλ/2π) (dada)")
        # B5-1.2 · troca λ por 2π/k (glyph map)
        self.b()
        L2 = Lc([la_, r"=2\pi/", k_, r"\ \Rightarrow\ ", vf_, "=", RZ([g_, "/", k_])], Yc[1])
        self.gmA("B5-1.1→1.2", L1[0] if isinstance(L1, VGroup) and not isinstance(L1, MathTex) else L1, L2, rt=1.2, copia=True)
        self.degrau("B5-1.2", "λ = 2π/k ⇒ v_φ = √(g/k)")
        # B5-1.3 · ω = k v_φ = k √(g/k) = √(g k) (k entra na raiz)
        self.b()
        L3 = Lc([om_, "=", k_, vf_, "=", k_, RZ([g_, "/", k_]), "=", RZ([g_, k_])], Yc[2])
        self.voaA(L3, [L2], nota="k entra na raiz")
        self.degrau("B5-1.3", "ω = k v_φ = k √(g/k) = √(g k)")
        # B5-1.4 · derivada da raiz
        self.b()
        L4 = Lc([vg_, "=", (r"d\omega", VEL), "/", ("dk", LIMA), "=", g_, r"/(2", RZ([g_, k_]), r")=\tfrac{1}{2}", RZ([g_, "/", k_])], Yc[3])
        self.escs(L4, rmax=1.6)
        self.degrau("B5-1.4", "v_g = dω/dk = g/(2√(gk)) = ½√(g/k)")
        # B5-1.5 · v_g = ½ v_φ (moldura turquesa)
        self.b()
        L5 = Lc([vg_, r"=\tfrac{1}{2}", vf_], Yc[4])
        self.escs(L5, rmax=1.2, reserva=2.0)
        self.moldura_de(L5)
        self.degrau("B5-1.5", "v_g = ½ v_φ")
        self.marca_fim("17_B5-1_agua_profunda", antes=1.0)
        self.fecha_ancora(keep=(agua, cad, pts, tl, fio_c))

    # ═══════════════════ B5-2 · A PEDRA NO LAGO (alvo 18) ═══════════════════
    def b52(self):
        self.an("B5-2")
        cad, pts, mot, rel = self.cad, self.pts, self.mot, self.rel
        rA = rotulo_preso(pts, "ambar", [(r"1{,}25\,\mathrm{m/s}", ANG)], 0.38, size=19)
        rC = rotulo_preso(pts, "ciano", [(r"0{,}62\,\mathrm{m/s}", CIA)], -0.36, size=19)
        Yc = [2.5 - 0.8 * i for i in range(4)]
        # B5-2.1 · λ = 1,0 m: v_φ = √(9,8 · 1,0/2π) = 1,25 m/s
        self.b()
        L1 = Lc([la_, r"=1{,}0\,\mathrm{m}:\ ", vf_, "=", RZ([(r"9{,}8\cdot1{,}0/2\pi", WH)]), r"=1{,}25\,\mathrm{m/s}"], Yc[0])
        self.titulo_e(TITULOS["B5-2"], L1)
        self.add(rA, rC)
        self.degrau("B5-2.1", "λ = 1,0 m: v_φ = √(9,8 · 1,0/2π) = 1,25 m/s")
        # B5-2.2 · v_g = 1,25/2 ≈ 0,62 m/s (crista nova nasce atrás)
        self.b()
        L2 = Lc([vg_, r"=1{,}25/2\approx0{,}62\,\mathrm{m/s}"], Yc[1])
        self.escs(L2, rmax=1.4)
        t_ = rel()
        ii = [(i, centro_v(*mot.em(t_)[:1], e)) for i, e in enumerate(mot.em(t_)[2]) if e.max() > 0.15 * 0.06]
        ii = [(i, x) for i, x in ii if 1.0 < x < 7.0]
        if ii:
            i_m, xc_m = min(ii, key=lambda c: abs(c[1] - 3.5))
            _, xcs, hcs = cristas_do_trem(mot, i_m, t_, larg=2.2)
            tras = [x for x in xcs if x < xc_m - 0.8]
            pts.nasce(i_m, max(tras) if tras else xc_m - 1.2, "B5-2 crista nova atrás")
        self.degrau("B5-2.2", "v_g = 1,25/2 ≈ 0,62 m/s; crista nova nasce atrás")
        # B5-2.3 · a pedra vista de cima (loop de 6 s)
        self.b()
        pd = Pedra(self, c=(4.5, -1.5), r0=0.5, rmax=1.5)
        pd.atualiza()
        tv = tg("VISTO DE CIMA", 4.5, -3.40, size=12.5)
        self.play(FadeIn(pd), run_time=0.5)
        self.rotulos(tv, ritmo=0.35)
        L3 = Lc([("@CRISTAS NASCEM DENTRO DO ANEL E SOMEM NA BORDA", WH)], Yc[2])
        self.escs(L3, rmax=1.4, reserva=2.0)
        self.degrau("B5-2.3", "cristas nascem dentro do anel e somem na borda (pedra vista de cima, loop 6 s)")
        self.marca_fim("18_B5-2_pedra_lago", antes=1.0)
        self.fecha_ancora(keep=())
