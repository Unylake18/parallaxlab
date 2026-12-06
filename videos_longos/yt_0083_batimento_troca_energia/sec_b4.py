"""yt_0083 · PB4 = B4-1 pêndulos acoplados · B4-2 som × acoplados · B4-3 Wilberforce (camada Three.js, câmera ortográfica) ·
B4-4 onde a troca é útil (alvos 19–22, v3)."""
import json

from p83 import *  # noqa: F401,F403

g_, l_ = ("g", ACC), (r"\ell", GEO)
WIL = AQUI / "renders" / RODADA / "wilberforce"
FPS3D = int(os.environ.get("FPS3D", "15"))           # quadros por segundo das sequências Three.js (15 no preview 540p15; 30 no 1080p30)
SUF3D = "" if FPS3D == 15 else f"_{FPS3D}"


class Wil3D(Group):
    """Quadro Three.js (PNG com alfa) escolhido pelo relógio: seq = 'principal' ou 'modos'.
    Um único ImageMobject cujo pixel_array troca a cada quadro (trocar/remover ImageMobject no updater deixava o quadro 0
    parado no render em vídeo → massa duplicada, W1 do handoff final)."""

    def __init__(self, seq, tfun, nq):
        super().__init__()
        res = "1920x1080" if config.pixel_height >= 1080 else "960x540"
        self.dir_ = WIL / f"{seq}_{res}{SUF3D}"
        if not (self.dir_ / "f0000.png").exists():
            self.dir_ = WIL / f"{seq}_960x540{SUF3D}"
        self.tfun, self.nq, self.al = (lambda f: (lambda: f()))(tfun), nq, ValueTracker(1.0)
        self.img = ImageMobject(self._arr(0))
        self.img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
        self.img.set_width(16).move_to(ORIGIN)
        self.add(self.img)
        self.f = 0
        self.add_updater(lambda m: m.atualiza())

    def _arr(self, f):
        from PIL import Image as _PI
        return np.array(_PI.open(str(self.dir_ / f"f{f:04d}.png")).convert("RGBA"))

    def quadro(self):
        return int(min(self.nq - 1, max(0, round(self.tfun() * FPS3D))))

    def atualiza(self):
        f = self.quadro()
        if f != self.f:
            a_ = self._arr(f)
            self.img.pixel_array = a_
            self.img.orig_alpha_pixel_array = a_[:, :, 3].copy()
            self.f = f
        self.img.set_opacity(self.al.get_value())
        return self


class PB4(C83):
    ANTES = TITULOS["B3-5"]

    def corpo(self):
        self.b41()
        self.b42()
        self.b43()
        self.b44()

    # ═══════════════════ B4-1 · PÊNDULOS ACOPLADOS (alvo 19, 1,5×: suporte em y = 3, ℓ = 4 u) ═══════════════════
    def b41(self):
        self.an("B4-1")
        L_ = 4.5
        rel = Rel(self)
        ig = Exato(A=0.12, nome="B4-1 pêndulos (rad), ω₁ = 4 rad/s")
        XP = (-5.0, -2.0)

        def angs():
            return float(ig.x1(rel())), float(ig.x2(rel()))

        def pos(i):
            a = angs()[i]
            return XP[i] + L_ * math.sin(a), 3.5 - L_ * math.cos(a)

        teto = VGroup(Line(P3(-6.5, 3.5), P3(-0.5, 3.5), stroke_width=7, color=STEEL))
        for xp in XP:
            teto.add(Dot(P3(xp, 3.5), radius=0.07, color=GEO))
        verts = VGroup(*[tracejado((xp, 3.5), (xp, -1.9), WH, 1.2, 0.5, dash=0.1) for xp in XP])
        fios = VGroup(Line(ORIGIN, RIGHT, stroke_width=2.6, color=GEO), Line(ORIGIN, RIGHT, stroke_width=2.6, color=GEO))
        bolas = VGroup(*[Circle(radius=0.36).set_fill(BLOCO, 1).set_stroke(MAS, 3.4) for _ in range(2)])
        mola = Mola(n=14, amp=0.1, w=1.9, cor=KM, e=0.03)

        def up(m):
            for i, xp in enumerate(XP):
                px_, py_ = pos(i)
                fios[i].put_start_and_end_on(P3(xp, 3.5), P3(px_, py_))
                bolas[i].move_to(P3(px_, py_))
            a1, a2 = angs()
            q1 = (XP[0] + 3.4 * math.sin(a1), 3.5 - 3.4 * math.cos(a1))
            q2 = (XP[1] + 3.4 * math.sin(a2), 3.5 - 3.4 * math.cos(a2))
            mola.desenha(q1[0], q2[0], (q1[1] + q2[1]) / 2)
        cj = VGroup(fios, mola, bolas)
        cj.add_updater(up)
        up(cj)
        rk = Fm([K_], size=30, caneta=False).move_to(P3(-3.5, 0.7))
        rl = Fm([l_], size=32, caneta=False).move_to(P3(-5.55, 1.9))
        sg = SetaF((-6.9, 3.0), (-6.9, 2.0), ACC, w=3.2, ponta=0.18, larg=0.16)
        rg = Fm([g_], size=32, caneta=False).move_to(P3(-6.62, 2.0))
        sx = SetaViva(lambda: ((-5.0, -2.2), (pos(0)[0], -2.2)), X1, w=3.2, ponta=0.16, larg=0.15, minimo=0.22)
        rx = Fm([x1_], size=28, caneta=False)
        rx.add_updater(lambda m: m.move_to(P3(max(pos(0)[0], -5.0) + 0.36, -2.32)).set_opacity(1.0 if abs(pos(0)[0] + 5.0) > 0.25 else 0.0))
        for r_ in (rk, rl, rg, rx):
            r_._coluna = False
        # os pêndulos já oscilam pela solução exata da bancada (ω₁ = 4 rad/s; o 1º puxado 0,12 rad) desde o título
        rel.liga()
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} pêndulos 1,5×: θ₁ = 0,12 rad, solução exata (ω₁ = 4 rad/s), oscilam desde o título")
        self.titulo(TITULOS["B4-1"], rt=0.6, extra=(Create(teto), *[Create(v) for v in verts]))
        self.add(cj)
        self.play(FadeIn(cj), Create(sg), run_time=0.6)
        self.pena(rk, rl, rg, ritmo=0.4)

        # Gatilho 0 (B4-1.1)
        self.b()
        self.esc(col(0, [m_, (r"\ddot{x}_1", X1), "=", "-(", m_, g_, "/", l_, ")", x1_, "-", K_, "(", x1_, "-", x2_, ")"]), rmax=4.0)
        self.degrau("B4-1.1", "m ẍ₁ = −(mg/ℓ) x₁ − κ(x₁ − x₂)")
        # Gatilho 1 (B4-1.2): k → m g/ℓ
        self.b()
        P1 = [k_, r"\rightarrow", m_, g_, "/", l_]
        self.esc(col(1, P1), rmax=4.0)
        self.degrau("B4-1.2", "k → mg/ℓ")
        # Gatilho 2 (B4-1.3)
        self.b()
        self.esc(col(2, [w1_, "=", RQ(g_, "/", l_), r",\quad", w2_, "=", RQ(g_, "/", l_, "+", "2", K_, "/", m_)]), rmax=4.0)
        self.degrau("B4-1.3", "ω₁ = √(g/ℓ), ω₂ = √(g/ℓ + 2κ/m)")
        # Gatilho 3 (B4-1.p1): "puxa o primeiro pêndulo e olha": o deslocamento x₁ do 1º
        self.b()
        self.add(sx, rx)
        self.play(Create(sx), run_time=0.4)
        self.degrau("B4-1.p1", "x₁ do pêndulo 1 (deslocamento horizontal) acompanha a oscilação")
        # Gatilho 4 (B4-1.4)
        self.b()
        self.esc(col(3, ["@MESMA TROCA, MESMO", dw_, "=", K_, "/(", m_, wb_, ")"]), rmax=4.0)
        self.degrau("B4-1.4", "mesma troca, mesmo Δω = κ/(mω̄)")
        self.fim_ancora("19_B4-1_pendulos")

    # ═══════════════════ B4-2 · O BATIMENTO DO SOM E O DA TROCA (alvo 20) ═══════════════════
    def b42(self):
        self.an("B4-2")
        div = Line(P3(0, -2.5), P3(0, 2.9), stroke_width=2.0, color=GEO).set_stroke(opacity=0.5)
        tS = tx("SOM", -4.0, 2.9, size=20, cor=WH)
        tA = tx("ACOPLADOS", 3.5, 2.9, size=20, cor=WH)
        dps = VGroup(diapasao(-5.2, 1.4, h=0.9), diapasao(-2.8, 1.4, h=0.9))
        h1 = tx("439 Hz", -5.2, 1.0, size=17, cor=WH, minimo=17.0)
        h2 = tx("441 Hz", -2.8, 1.0, size=17, cor=WH, minimo=17.0)
        relS = Rel(self, taxa=1.0 / 12.0, tmax=1.0)          # a curva do som (ilustrativa: 2 batimentos de 2 Hz) nasce com o cursor em 12 s
        som = VMobject().set_stroke(X, 2.6)
        envs = VGroup(VMobject(), VMobject())
        ponta_som = Dot(radius=0.07, color=X)

        def up_som(m):
            t = relS()
            if t < 1e-3:
                m.set_points_as_corners([P3(-7.3, -0.4)] * 2).set_stroke(opacity=0)
                return
            tt = np.linspace(0, t, max(8, int(t * 1200)))
            m.set_points_as_corners([P3(-7.3 + a * 6.6, -0.4 + 0.9 * np.cos(2 * np.pi * 2 * a / 2) * np.cos(2 * np.pi * 14 * a)) for a in tt]).set_stroke(X, 2.6, 1)

        def up_env(g):
            t = relS()
            for k_i, sg in enumerate((1, -1)):
                if t < 1e-3:
                    g[k_i].set_points_as_corners([P3(-7.3, -0.4)] * 2).set_stroke(opacity=0)
                    continue
                tt = np.linspace(0, t, max(8, int(t * 300)))
                xs = -7.3 + tt * 6.6
                ys = -0.4 + sg * 0.9 * np.abs(np.cos(2 * np.pi * tt))
                tracos(g[k_i], xs, ys, dash=0.15, s0=np.r_[0, np.cumsum(np.hypot(np.diff(xs), np.diff(ys)))])
                g[k_i].set_stroke(X, 1.6, 0.8)

        def up_ponta(m):
            t = relS()
            m.move_to(P3(-7.3 + t * 6.6, -0.4 + 0.9 * math.cos(2 * math.pi * t) * math.cos(2 * math.pi * 14 * t)))
            m.set_opacity(1.0 if t > 1e-3 and t < 0.999 else 0.0)
        som.add_updater(up_som)
        envs.add_updater(up_env)
        ponta_som.add_updater(up_ponta)
        up_som(som); up_env(envs); up_ponta(ponta_som)
        mov, bc = self.bancada(0.9, 6.0, 0.0, nome="B4-2 bancada 0,6×", ox=6.4, s=0.6, rot=False, num=False)
        bc.al.set_value(0.0)
        bc.atualiza()
        self.add(bc)
        rel = Rel(self, tmax=26.4)
        p1 = PainelPag(0.7, 0.0, 0.6, st=0.25, cmu=6.0 / 0.55, L_=6.6, pag=99, rot_x=None)
        p2 = PainelPag(0.7, -1.4, 0.6, st=0.25, cmu=6.0 / 0.55, L_=6.6, pag=99, rot_x=None)
        c1 = p1.curva(mov.f1, rel, X1, w=2.2, n=1800)
        c2 = p2.curva(mov.f2, rel, X2, w=2.2, n=1800)
        r1 = Fm([x1_], size=24, caneta=False).move_to(P3(0.35, 0.0))
        r2 = Fm([x2_], size=24, caneta=False).move_to(P3(0.35, -1.4))
        for r_ in (tS, tA, h1, h2, r1, r2):
            r_._coluna = False
        # a curva do som e as duas curvas dos blocos nascem com o cursor desde o título
        self.add(envs, som, ponta_som, c1, c2)
        relS.liga()
        rel.liga()
        mov.solta(Exato(nome="B4-2 bancada 0,6× exato"))
        self.palco("B4-2 x1/x2", self.t, self.t, 99.0, 26.4)
        self.titulo(TITULOS["B4-2"], rt=0.6, extra=(Create(div), bc.al.animate.set_value(1.0), *E(p1, p2, ritmo=0.3)))
        self.pena(tS, tA, ritmo=0.4)
        self.play(*E(dps, ritmo=0.4), run_time=0.6)
        self.pena(h1, h2, r1, r2, ritmo=0.4)

        # Gatilho 0 (B4-2.1): UMA CURVA: A SOMA + f₂ − f₁ = 2 Hz
        self.b()
        e1 = tx("UMA CURVA: A SOMA", -4.0, -1.65, size=17, cor=WH, minimo=17.0)
        e1._coluna = False
        self.esc(e1, reserva=8.0)
        e1b = rot([("f_2", VEL), "-", ("f_1", VEL), r"=2" + HZ], -4.0, -2.4 - 0.1, size=30)
        e1b._coluna = False
        pend_txt(e1b)
        self.esc(e1b)
        self.degrau("B4-2.1", "som: uma curva, a soma; f₂ − f₁ = 2 Hz")
        # Gatilho 1 (B4-2.2)
        self.b()
        e2 = tx("DUAS CURVAS EM QUADRATURA", 4.0, -2.3, size=17, cor=WH, minimo=17.0)
        e2._coluna = False
        self.esc(e2)
        self.degrau("B4-2.2", "acoplados: duas curvas em quadratura")
        # Gatilho 2 (B4-2.3): NOS DOIS: f₂ − f₁ + mini-cartão com ✓ nas linhas 1 e 2
        self.b()
        lins = [txt("DOIS SONS PRÓXIMOS", 13.6, WH, up=False), txt("VOLUME SOBE E DESCE", 13.6, WH, up=False)]
        card, chk = mini_em(lins, oks=(), novos=(0, 1))
        entra_card(self, card)
        self.play(*[Create(c_) for c_ in chk], run_time=0.6)
        self.ponte_log("mini-cartão ENSINO MÉDIO: ✓ nas linhas 1 e 2 (dois sons próximos; volume sobe e desce)")
        e3 = linha(["@NOS DOIS:", ("f_2", VEL), "-", ("f_1", VEL)], size=30, tsize=17.6)
        poe_em(e3, 0.0, -3.15, "center")
        e3._coluna = False
        self.pena(e3, ritmo=0.6)
        self.ate_t(self.t + 1.6)
        self.marca("20_B4-2_som_x_acoplados")
        self.play(FadeOut(card), FadeOut(chk), run_time=0.45)
        self.remove(card, chk)
        self.degrau("B4-2.3", "nos dois: f₂ − f₁")
        self.ate_t(self.alvo / FPS - 0.6)
        self.fecha_ancora()

    # ═══════════════════ B4-3 · O PÊNDULO DE WILBERFORCE (alvos 21a, 21b, 21c; camada Three.js ortográfica) ═══════════════════
    def b43(self):
        self.an("B4-3")
        tl = json.loads((AQUI / "threejs" / f"timeline{SUF3D}.json").read_text(encoding="utf-8"))
        Q = tl["quadros"]
        nq = len(Q)
        tlm = json.loads((AQUI / "threejs" / f"timeline_modos{SUF3D}.json").read_text(encoding="utf-8"))
        Qm = tlm["quadros"]
        nqm = len(Qm)
        rel = Rel(self)
        relm = Rel(self)
        w3 = Wil3D("principal", rel, nq)
        w3.set_z_index(-5)
        w3.al.set_value(0.0)
        w3.atualiza()
        self.add(w3)
        # piso em y = −3 com marcas de 1 u; referência fixa de 0° (tracejado âmbar de x = −1 a −0,4)
        piso = VGroup(seg((-5.5, -3.0), (-0.5, -3.0), DIM, 2.0), *[seg((xx, -3.0), (xx, -3.12), DIM, 1.6) for xx in range(-5, 0)])
        ref0 = tracejado((-1.0, 0.28), (-0.4, 0.28), ANG, 1.8, 0.9, dash=0.09)
        r0 = tx("0°", -0.18, 0.28, size=17, cor=ANG, minimo=17.0, ha="left")
        cap0 = tx("EQUILÍBRIO: NA MARCA 0° E NA ALTURA 0", -3.0, -3.45, size=19, cor=WH)
        for t_ in (r0, cap0):
            t_._coluna = False
        # barras SOBE E DESCE (laranja) e GIRA (âmbar) junto do objeto, presas ao timeline (mesmo quadro do 3D)
        bars = []
        for x, nome, cor, chave in ((-6.9, "SOBE E DESCE", X, "E_sobe_desce"), (-5.8, "GIRA", ANG, "E_gira")):
            bd = Rectangle(width=0.4, height=3.0).set_stroke(cor, 2.4).set_fill(BLOCO, 0.55).move_to(P3(x, -0.5))
            mi = Rectangle(width=0.32, height=0.01).set_stroke(width=0).set_fill(WH, 0.92)

            def up_mi(m, x=x, chave=chave):
                f = Q[w3.quadro()][chave]
                hh = max(0.004, 2.92 * f)
                m.stretch_to_fit_height(hh)
                m.move_to(P3(x, -1.96 + hh / 2))
                m.set_fill(WH, 0.92 if f > 0.002 else 0.0)
            mi.add_updater(up_mi)
            up_mi(mi)
            rt_ = tx(nome, x, -2.4, size=16, cor=cor, minimo=16.5)
            rt_._coluna = False
            bars.append(VGroup(bd, mi, rt_))
        self.titulo(TITULOS["B4-3"], rt=0.6, extra=(self.semret_op.animate.set_value(1.0), w3.al.animate.set_value(1.0), Create(piso), *E(ref0, ritmo=0.4)))
        self.play(*E(*[b[0] for b in bars], ritmo=0.4), run_time=0.5)
        self.add(*[b[1] for b in bars])
        self.pena(*[b[2] for b in bars], r0, cap0, ritmo=0.4)
        self.ate_t(self.tb() - 0.3)
        self.marca("21a_B4-3_wilberforce_repouso")

        # Gatilho 0 (B4-3.p1): puxa para baixo (6 cm) e solta, sem girar nada
        self.b()
        rel.liga()
        t_p1 = self.t
        # W4: E_sobe-desce(t) e E_gira(t) no canto direito-baixo (5 × 2,5 u; x 2,5…7,5; y −3…−0,5), cursor em 1×, eixo de 13,3 s fixo; nascem com a 1ª curva
        tarr = np.array([q["t"] for q in Q])
        e_sd = np.array([q["E_sobe_desce"] for q in Q])
        e_gi = np.array([q["E_gira"] for q in Q])
        OXE, OYE, HE, WE = 2.5, -3.0, 2.5, 4.6
        st_e = WE / TV
        ax_e = painel_eixos(OXE, OYE, WE, HE, hneg=0.0, rot_x="t", roty=None)
        for x_ in ax_e.get_family():
            x_._eixo = True

        def curva_e(arr, cor, w=3.0):
            m = VMobject().set_stroke(cor, w, 1.0)
            m.joint_type = LineJointType.ROUND

            def up(mm):
                tt = min(rel(), TV - 0.05)
                if tt < 0.04:
                    mm.set_points_as_corners([P3(OXE, OYE), P3(OXE + 1e-4, OYE)]).set_stroke(cor, w, 0.0)
                    return
                ts = np.linspace(0.0, tt, max(8, int(tt * 45)))
                ys = np.interp(ts, tarr, arr)
                mm.set_points_as_corners([P3(OXE + a * st_e, OYE + HE * b) for a, b in zip(ts, ys)]).set_stroke(cor, w, 1.0)
            m.add_updater(up)
            up(m)
            return m
        ce1, ce2 = curva_e(e_sd, X), curva_e(e_gi, ANG)
        cur_e = DashedLine(P3(OXE, OYE), P3(OXE, OYE + HE), dash_length=0.06, dashed_ratio=0.45, stroke_width=1.4, color=WH)
        cur_e.add_updater(lambda m: m.move_to(P3(OXE + min(rel(), TV - 0.05) * st_e, OYE + HE / 2)).set_stroke(opacity=0.7 if rel() > 0.04 else 0.0))
        cur_e.update()
        lg_e1 = tx("SOBE E DESCE", OXE + 1.15, OYE + HE + 0.28, size=17, cor=X, minimo=17.0)
        lg_e2 = tx("GIRA", OXE + 3.35, OYE + HE + 0.28, size=17, cor=ANG, minimo=17.0)
        for t_ in (lg_e1, lg_e2):
            t_._coluna = False
        self.add(ce1, ce2, cur_e)
        self.palco("B4-3 energias", self.t, self.t, TV, TV - 0.05)
        self.play(*E(ax_e, ritmo=0.3), run_time=0.6)
        self.pena(lg_e1, lg_e2, ritmo=0.4)
        print(f"[solta] {self.lote} {self._aid} {self.t:.2f} Wilberforce: puxão 0,8 s + RK4 (timeline.json, {nq} quadros)")
        cap1 = tx("O ARCO ÂMBAR MOSTRA QUANTO ELA JÁ GIROU", -3.0, -3.45, size=19, cor=ANG)
        cap1._coluna = False
        self.play(FadeOut(cap0), run_time=0.35)
        self.remove(cap0)
        self.pena(cap1, ritmo=0.5)
        self.degrau("B4-3.p1", "massa puxada 6 cm para baixo e solta (sem giro)")
        # Gatilho 1 (B4-3.1)
        self.b()
        l0 = col(0, "SOBE E DESCE ↔ GIRA")
        self.esc(l0, rmax=3.0)
        # still do alvo 21b: giro de ≈ 126° (entre 115° e 145°), antes do gatilho seguinte
        cand = [i for i in range(1, nq) if 2.0 <= abs(Q[i]["th_rad"]) <= 2.55]
        tms = [t_p1 + Q[i]["t"] for i in cand if self.t + 0.2 < t_p1 + Q[i]["t"] < self.tb() - 0.4]
        if tms:
            self.ate_t(tms[0])
            self.marca("21b_B4-3_wilberforce_gira")
        # Gatilho 2 (B4-3.2): afinada, a energia vai e volta
        self.b()
        l1 = col(1, "AFINADO: O MESMO RITMO NOS DOIS MOVIMENTOS")
        l2 = col(2, "A ENERGIA VAI E VOLTA ENTRE OS DOIS")
        self.escs(l1, l2, rmax=3.0)
        # Gatilho 3 (B4-3.p2): os dois modos lado a lado, duas hélices reais (4 u de largura cada)
        self.b()
        wm = Wil3D("modos", relm, nqm)
        wm.al.set_value(0.0)
        wm.set_z_index(-5)
        self.add(wm)
        relm.liga()
        sai_ = [m for m in self.snap() if m is not wm]
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(w3.al.animate.set_value(0.0), *[FadeOut(m) for m in sai_ if m is not w3], run_time=0.3)
        self.play(wm.al.animate.set_value(1.0), run_time=0.3)
        self.remove(w3, *sai_)

        def f_seta(i):
            def f():
                q = Qm[wm.quadro()]["modos"][i]
                pm = q.get("px_massa")
                if not pm:
                    return None
                x = (pm[0] - 960) / 120 - 1.45
                y = (540 - pm[1]) / 120
                return ((x, y), (x, y - 1.1 * q["z_u"] / 0.333))
            return f
        sFa = SetaViva(f_seta(0), FC, w=3.4, ponta=0.18, larg=0.16, minimo=0.06)
        sFb = SetaViva(f_seta(1), FC, w=3.4, ponta=0.18, larg=0.16, minimo=0.06)
        m1a = tx("MODO 1: SOBE GIRANDO PARA UM LADO", -5.0, -2.6, size=20, cor=WH)
        m2a = tx("MODO 2: SOBE GIRANDO PARA O OUTRO", 1.0, -2.6, size=20, cor=WH)
        for t_ in (m1a, m2a):
            t_._coluna = False
        self.add(sFa, sFb)
        self.pena(m1a, m2a, ritmo=0.25)
        self.degrau("B4-3.p2", "modos: duas hélices (subir girando para um lado, ou para o outro)")
        # Gatilho 4 (B4-3.3)
        self.b()
        rod = tx("OS DOIS MODOS TÊM FREQUÊNCIAS QUASE IGUAIS: DAÍ A TROCA", -2.0, -3.3, size=19, cor=DIM)
        rod._coluna = False
        self.esc(rod, rmax=4.0)
        self.ate_t(self.alvo / FPS - 0.9)
        self.marca("21c_B4-3_wilberforce_modos")
        self._fecha(antes=0.45)
        sai_ = self.snap()
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], self.semret_op.animate.set_value(0.0), run_time=0.4)
        self.remove(*sai_)
        self.wait(1 / FPS)

    # ═══════════════════ B4-4 · ONDE A TROCA É ÚTIL (alvo 22) ═══════════════════
    def b44(self):
        self.an("B4-4")
        # dois osciladores acoplados (prédio, massa) + amortecimento só na massa: números de desenho, fora da tela
        w0, kc, gam = 2.4, 1.6, 0.45
        h = 1 / 240
        T_ = 40.0
        n = int(T_ / h)
        Y = np.zeros((n + 1, 4))
        Y[0] = (0.0, 0.0, 1.0, 0.0)

        def f(y):
            return np.array([y[2], y[3], -w0 ** 2 * y[0] - kc * (y[0] - y[1]), -w0 ** 2 * y[1] + kc * (y[0] - y[1]) - gam * y[3]])
        y = Y[0].copy()
        for i in range(n):
            k1 = f(y); k2 = f(y + h / 2 * k1); k3 = f(y + h / 2 * k2); k4 = f(y + h * k3)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            Y[i + 1] = y
        Ts = np.linspace(0, T_, n + 1)
        e0 = 0.5
        eb = (0.5 * Y[:, 2] ** 2 + 0.5 * w0 ** 2 * Y[:, 0] ** 2) / e0
        em = (0.5 * Y[:, 3] ** 2 + 0.5 * w0 ** 2 * Y[:, 1] ** 2) / e0
        ec = 0.5 * kc * (Y[:, 0] - Y[:, 1]) ** 2 / e0
        ecal = np.clip(1.0 - eb - em - ec, 0, 1)
        rel = Rel(self, tmax=T_ - 0.1)
        est = {"on": False}
        ji = lambda: int(round(rel() / h)) if est["on"] else 0
        print(f"[dinamica] B4-4 prédio→massa: energia do prédio em 5 s = {eb[int(5 / h)] * 100:.0f} %, calor em 10 s = {ecal[int(10 / h)] * 100:.0f} %, "
              f"em 20 s = {ecal[int(20 / h)] * 100:.0f} %")
        BASE = P3(-4.0, -3.3)
        ang = lambda: 0.035 * Y[ji(), 0] / max(1e-9, np.abs(Y[:, 0]).max())
        pred = Polygon(P3(-5.0, -3.3), P3(-3.0, -3.3), P3(-3.25, 2.6), P3(-4.75, 2.6)).set_fill("#1B3340", 1).set_stroke(GEO, 2.2)
        janelas = VGroup()
        for yy in np.arange(-2.9, 2.2, 0.45):
            for xx in (-4.35, -3.65):
                janelas.add(Rectangle(width=0.22, height=0.16).set_fill("#2A4A5C", 1).set_stroke(width=0).move_to(P3(xx, yy)))
        fio = Line(P3(-4.0, 2.5), P3(-4.0, 1.55), stroke_width=2.2, color=GEO)
        massa = Circle(radius=0.25).set_fill(BLOCO, 1).set_stroke(MAS, 3.0)
        amort = VGroup(*[VGroup(Line(ORIGIN, RIGHT, stroke_width=2.6, color=HEAT),
                                Rectangle(width=0.14, height=0.22).set_fill(HEAT, 1).set_stroke(width=0)) for _ in range(2)])
        topo = VGroup(pred.copy(), janelas.copy())
        p0, j0 = pred.copy(), janelas.copy()

        def up(m):
            a = ang()
            topo.become(VGroup(p0.copy(), j0.copy()).rotate(-a, about_point=BASE))
            piv = np.array([-4.0 + math.sin(a) * 5.8, -3.3 + math.cos(a) * 5.8 - 0.1, 0])
            xm = Y[ji(), 1] / max(1e-9, np.abs(Y[:, 0]).max()) * 0.32
            cm = np.array([piv[0] + xm, piv[1] - 1.2, 0])
            fio.put_start_and_end_on(piv, cm + UP * 0.25)
            massa.move_to(cm)
            for k_i, sgn in enumerate((-1, 1)):
                pw = np.array([piv[0] + sgn * 0.62, cm[1], 0])
                amort[k_i][0].put_start_and_end_on(cm + RIGHT * sgn * 0.25, pw)
                amort[k_i][1].move_to(pw + RIGHT * sgn * 0.02)
        cj = VGroup(topo, fio, amort, massa)
        cj.add_updater(up)
        up(cj)
        # barras 0,4 × 2,4 u (PRÉDIO · MASSA · CALOR), rótulos ≥ 17 px
        barras = []
        YB0, HB_ = -2.8, 2.4
        for x, nome, cor, arr in ((-2.2, "PRÉDIO", GEO, eb), (-1.1, "MASSA", MAS, em), (0.0, "CALOR", HEAT, ecal)):
            bd = Rectangle(width=0.4, height=HB_).set_stroke(cor, 2.6).set_fill(BLOCO, 0.55).move_to(P3(x, YB0 + HB_ / 2))
            mi = Rectangle(width=0.32, height=0.01).set_stroke(width=0).set_fill(HEAT if nome == "CALOR" else WH, 0.92)

            def up_mi(m, x=x, arr=arr, nome=nome):
                fr = float(min(1.0, max(0.0, arr[ji()]))) if (est["on"] or nome != "PRÉDIO") else 0.0
                hh = max(0.004, (HB_ - 0.07) * fr)
                m.stretch_to_fit_height(hh)
                m.move_to(P3(x, YB0 + 0.035 + hh / 2))
                m.set_fill(opacity=0.92 if fr > 0.002 else 0.0)
            mi.add_updater(up_mi)
            up_mi(mi)
            rt_ = tx(nome, x, YB0 - 0.32, size=17, cor=cor, minimo=17.5)
            rt_._coluna = False
            barras.append(VGroup(bd, mi, rt_))
        mr = tx("MESMO RITMO DO PRÉDIO", -4.0, 2.95, size=14, cor=ANG)
        mr._coluna = False
        self.titulo(TITULOS["B4-4"], rt=0.6, extra=(FadeIn(cj),))
        self.play(*E(*[b[0] for b in barras], ritmo=0.4), run_time=0.5)
        self.add(*[b[1] for b in barras])
        self.pena(*[b[2] for b in barras], ritmo=0.4)

        # Gatilho 0 (B4-4.1)
        self.b()
        self.pena(mr, ritmo=0.4)
        self.esc(col(0, "MASSA AFINADA NO RITMO DO PRÉDIO"), rmax=3.0)
        # Gatilho 1 (B4-4.p1): o vento sacode o prédio
        self.b()
        sv = SetaF((-6.6, 0.3), (-5.6, 0.3), DIM, w=3.0, ponta=0.18, larg=0.15)
        rv = tx("VENTO", -6.1, 0.65, size=14, cor=DIM)
        rv._coluna = False
        self.play(Create(sv), run_time=0.4)
        est["on"] = True
        rel.liga()
        self.pena(rv, ritmo=0.4)
        self.degrau("B4-4.p1", "vento: o prédio começa a balançar (energia → massa → calor)")
        # Gatilho 2 (B4-4.2)
        self.b()
        self.esc(col(1, "O PRÉDIO PASSA A ENERGIA PARA A MASSA"), rmax=3.0)
        # Gatilho 3 (B4-4.3)
        self.b()
        self.esc(col(2, "A MASSA QUEIMA A ENERGIA NOS AMORTECEDORES"), rmax=3.0)
        self.fim_ancora("22_B4-4_massa_sintonizada")
