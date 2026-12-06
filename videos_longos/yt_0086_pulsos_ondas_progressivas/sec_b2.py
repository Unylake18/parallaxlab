"""yt_0086 · PB2 = B2-1 transversal e longitudinal (slinky Three.js, câmera 3/4 parada) · B2-2 terremoto (alvos 11–12)."""
import json

from p86 import *  # noqa: F401,F403

SLK = AQUI / "renders" / "v1" / "slinky"          # a camada 3D é gerada uma vez (slk86.py) e serve às rodadas
FPS3D = int(os.environ.get("FPS3D", "15"))
SUF3D = "" if FPS3D == 15 else f"_{FPS3D}"


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


def pu(p):
    """px (base 1920×1080) → u."""
    return P3((p[0] - 960) / 120, (540 - p[1]) / 120)


class Camada3D(Group):
    """Quadro Three.js (PNG com alfa) escolhido pelo relógio; um único ImageMobject com pixel_array trocado."""

    def __init__(self, nome, tfun, nq):
        super().__init__()
        res = "1920x1080" if config.pixel_height >= 1080 else "960x540"
        self.dir_ = SLK / f"{nome}_{res}{SUF3D}"
        if not (self.dir_ / "f0000.png").exists():
            self.dir_ = SLK / f"{nome}_960x540{SUF3D}"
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


def estrela(x, y, r=0.2, cor=GEO):
    pts = []
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.42
        pts.append(P3(x + rr * math.cos(a), y + rr * math.sin(a)))
    return Polygon(*pts).set_fill(cor, 1).set_stroke(cor, 1)


class PB2(C86P):
    ANTES = TITULOS["B1-4"]

    def corpo(self):
        self.b21()
        self.b22()

    # ═══════════════════ B2-1 · TRANSVERSAL E LONGITUDINAL (alvo 11 v3 · planta oblíqua) ═══════════════════
    def b21(self):
        self.an("B2-1")
        tl = json.loads((AQUI / "threejs" / "slinky" / f"timeline{SUF3D}.json").read_text(encoding="utf-8"))
        QT, QB = tl["camadas"]["top"], tl["camadas"]["bot"]
        P_, TF = tl["P"], tl["T_first"]
        T_top0 = self.tc()
        T_p1 = self.tq(1)
        T_bot0 = T_top0 + P_ * round((T_p1 - 0.3 - T_top0) / P_)      # mesma fase do pulso de cima (alvo: os dois em 1,0 m)
        ct = Camada3D("top", lambda: self.tc() - T_top0, len(QT))
        cb = Camada3D("bot", lambda: self.tc() - T_bot0, len(QB))
        for c_ in (ct, cb):
            c_.set_z_index(-5)
            c_.al.set_value(0.0)
            c_.atualiza()
        self.ct, self.cb = ct, cb
        print(f"[3d] {self.lote} B2-1 slinky: camada de cima desde {T_top0:.2f} s, de baixo desde {T_bot0:.2f} s ({len(QT)}/{len(QB)} quadros, pulso a cada {P_} s)")

        def q(cam, Q):
            return Q[cam.quadro()]

        # mesas (desenhadas aqui, atrás do PNG do Three.js), na grade: x −7…0; y 1…3 e −3…−1
        def mesa(yc, rot_):
            r_ = Rectangle(width=7.0, height=2.0).set_fill("#0C2631", 0.55).set_stroke(GEO, 1.0).move_to(P3(-3.5, yc))
            r_.set_z_index(-9)
            rep = tracejado((-7.0, yc), (0.0, yc), WH, 1.0, 0.22, dash=0.12)
            rep.set_z_index(-8)
            tg = txt(rot_, 12.0, GEO, op=0.85, up=False)
            poe_em(tg, -6.85, yc - 0.86, "left")
            tg._coluna = False
            tg._mini_cartao = True
            return r_, rep, tg
        mt = mesa(2.0, "TRANSVERSAL")
        mb = mesa(-2.0, "LONGITUDINAL")

        # mão (mesma caixinha da corda, presa à 1ª espira): vertical em cima, horizontal embaixo
        # (final: a mão fica inteira dentro da mesa, x ≥ −7,0; trilho sobre a borda; a barra anda atrás da 1ª espira)
        tri_t = Line(P3(-7.0, 1.3), P3(-7.0, 2.7), stroke_width=1.6, color=GEO).set_stroke(opacity=0.6)
        peg_t = RoundedRectangle(corner_radius=0.05, width=0.16, height=0.44).set_fill(PEG, 1).set_stroke(GEO, 1.8)
        peg_t.set_z_index(-6)
        peg_t.add_updater(lambda m: m.move_to(P3(-6.92, 2.0 + q(ct, QT)["h0"])).set_fill(PEG, ct.al.get_value()).set_stroke(GEO, opacity=ct.al.get_value()))
        tri_t.add_updater(lambda m: m.set_stroke(opacity=0.6 * ct.al.get_value()))
        tri_b = Line(P3(-7.0, -2.0), P3(-6.3, -2.0), stroke_width=1.6, color=GEO).set_stroke(opacity=0.6)
        peg_b = RoundedRectangle(corner_radius=0.05, width=0.16, height=0.44).set_fill(PEG, 1).set_stroke(GEO, 1.8)
        peg_b.set_z_index(-6)
        peg_b.add_updater(lambda m: m.move_to(P3(-6.92 + q(cb, QB)["h0"], -2.0)).set_fill(PEG, cb.al.get_value()).set_stroke(GEO, opacity=cb.al.get_value()))
        tri_b.add_updater(lambda m: m.set_stroke(opacity=0.6 * cb.al.get_value()))

        def alfa_pk(Q, cam, a, b):
            pk = q(cam, Q).get("pk_m")
            if pk is None:
                return 0.0
            return float(ss((pk - a) / 0.15) * (1 - ss((pk - b) / 0.15)))

        # ── mesa de cima: seta laranja y (vertical, da linha de repouso ao centro da espira pintada), rótulo y acima da mesa
        def c_t():
            e = q(ct, QT)
            return (pu(e["c0"]), pu(e["c"])) if "c" in e else None

        def s_y():
            r_ = c_t()
            if r_ is None or ct.al.get_value() < 0.5:
                return None
            c0, c = r_
            if abs(c[1] - c0[1]) < 0.08:
                return None
            return ((c0[0], c0[1]), (c0[0], c[1]))
        sl_t = SetaViva(s_y, X, w=2.8, ponta=0.16, larg=0.14)
        e0 = QT[0]
        r_y = Fm([y_], size=24, caneta=False)
        r_y.move_to(P3(float(pu(e0["c0"])[0]), 3.12))
        r_y._coluna = False

        # seta v sobre o trecho reto à frente do pulso (y ≈ 2,65), sem tocar a mola
        def s_v_t():
            e = q(ct, QT)
            if e.get("q") is None or alfa_pk(QT, ct, 0.3, 1.2) * ct.al.get_value() < 0.1:
                return None
            xp = pu(e["q"][0])[0]
            return ((xp + 1.0, 2.65), (xp + 1.9, 2.65))
        sv_t = SetaViva(s_v_t, VEL, w=2.6, ponta=0.16, larg=0.13)
        rv_t = seta_v_rot()
        rv_t.add_updater(lambda m: m.move_to(P3(s_v_t()[1][0] + 0.25, 2.55)).set_opacity(1.0) if s_v_t() else m.set_opacity(0.0))

        # ── mesa de baixo: risquinho de repouso, seta laranja u (horizontal, y = −2,6), chaves nas regiões, seta v
        def c_b():
            e = q(cb, QB)
            return (pu(e["c0"]), pu(e["c"])) if "c" in e else None
        riq = Line(P3(0, -2.75), P3(0, -2.45), stroke_width=1.6, color=WH)
        riq.add_updater(lambda m: m.put_start_and_end_on(P3(c_b()[0][0], -2.75), P3(c_b()[0][0], -2.45)).set_stroke(WH, 1.6, 0.8 * cb.al.get_value()) if c_b() else None)

        def s_u():
            r_ = c_b()
            if r_ is None or cb.al.get_value() < 0.5:
                return None
            c0, c = r_
            if abs(c[0] - c0[0]) < 0.08:
                return None
            return ((c0[0], -2.6), (c[0], -2.6))
        sl_b = SetaViva(s_u, X, w=2.8, ponta=0.16, larg=0.14)
        r_u = Fm([u_], size=24, caneta=False)
        r_u._coluna = False

        def up_ru(m):
            r_ = s_u()
            if r_ is None:
                m.set_opacity(0.0)
                return
            m.move_to(P3(max(r_[0][0], r_[1][0]) + 0.32, -2.6)).set_opacity(1.0)
        r_u.add_updater(up_ru)
        up_ru(r_u)

        def regs():
            e = q(cb, QB)
            a = alfa_pk(QB, cb, 0.45, 1.6) * cb.al.get_value()
            if e.get("q") is None or len(e["q"]) < 4 or a < 0.02:
                return None, 0.0
            return [pu(p)[0] for p in e["q"]], a
        ch_ra = chave_h(-3, -2, -1.45, GEO, w=1.8, h=0.12, para_baixo=False)
        ch_co = chave_h(-3, -2, -1.45, GEO, w=1.8, h=0.12, para_baixo=False)
        r_ra = txt("RAREFAÇÃO", 12.0, GEO, up=False)
        r_co = txt("COMPRESSÃO", 12.0, GEO, up=False)
        for m in (r_ra, r_co):
            m._coluna = False
            m._mini_cartao = True

        def up_ch(m, k, lab):
            xs, a = regs()
            if xs is None:
                m.set_stroke(opacity=0.0)
                lab.set_opacity(0.0)
                return
            x0, x1 = (xs[0], xs[1]) if k == 0 else (xs[2], xs[3])
            if x1 - x0 < 0.3:
                m.set_stroke(opacity=0.0)
                lab.set_opacity(0.0)
                return
            m.become(chave_h(x0, x1, -1.45, GEO, w=1.8, h=0.12, para_baixo=False))
            m.set_stroke(GEO, 1.8, a)
            lab.move_to(P3((x0 + x1) / 2, -1.12)).set_opacity(a)
        ch_ra.add_updater(lambda m: up_ch(m, 0, r_ra))
        ch_co.add_updater(lambda m: up_ch(m, 1, r_co))

        def s_v_b():
            xs, a = regs()
            if xs is None or a < 0.1 or xs[3] + 0.3 + 0.9 > -0.5:
                return None
            return ((xs[3] + 0.3, -1.4), (xs[3] + 1.2, -1.4))
        sv_b = SetaViva(s_v_b, VEL, w=2.6, ponta=0.16, larg=0.13)
        rv_b = seta_v_rot()
        rv_b.add_updater(lambda m: m.move_to(P3(s_v_b()[1][0] + 0.25, -1.45)).set_opacity(1.0) if s_v_b() else m.set_opacity(0.0))

        # Gatilho 0 (B2-1.1): mesa de cima, pulsos transversais, mão, 1ª linha — junto com o título
        self.b()
        l1 = Lc([("@TRANSVERSAL: DESLOCAMENTO", WH), r"\perp", ("@PROPAGAÇÃO", WH)], 2.5)
        self.add(ct, tri_t, peg_t, sl_t, sv_t, rv_t)
        self.titulo_e(TITULOS["B2-1"], l1, ritmo=1.0, extra=(FadeIn(mt[0]), Create(mt[1]), ct.al.animate(run_time=0.8).set_value(1.0)))
        self.play(*E(mt[2], ritmo=0.35), run_time=0.4)
        self.add(r_y)
        self.degrau("B2-1.1", "transversal: deslocamento ⟂ propagação (mesa de cima, pulsos a cada 2,4 s)")
        self.palco("B2-1 mesa de cima (Three.js planta oblíqua)", self.t, self.t, 0, 0)
        # Gatilho 1 (B2-1.p1): mesa de baixo, pulsos longitudinais, 2ª linha
        self.b()
        l2 = Lc([("@LONGITUDINAL: DESLOCAMENTO", WH), r"\parallel", ("@PROPAGAÇÃO", WH)], -1.5)
        self.add(cb, tri_b, peg_b)
        self.play(FadeIn(mb[0]), Create(mb[1]), cb.al.animate.set_value(1.0), run_time=0.8)
        self.play(*E(mb[2], ritmo=0.35), run_time=0.4)
        self.esc(l2, rmax=1.6)
        self.add(riq, sl_b, r_u, ch_ra, ch_co, r_ra, r_co, sv_b, rv_b)
        self.degrau("B2-1.p1", "mesa de baixo: pulso longitudinal u(x, t); linha 2")
        # Gatilho 2 (B2-1.2): seta u, chaves e mini-cartão com ✓ na linha 2
        self.b()
        card, nov = mini_em(-5.0, 0.725, novos=(1,), esc=0.7)
        self.play(*E(card, ritmo=0.35), run_time=0.9)
        self.play(Create(nov), run_time=0.5)
        self.ponte_log("mini-cartão ENSINO MÉDIO no vão entre as mesas (−5,0; 0,725), 3,0 × 1,45 u, com ✓ na linha 2 (TRANSV. × LONGIT.)")
        self.degrau("B2-1.2", "a espira pintada vai e volta: seta u, chaves RAREFAÇÃO/COMPRESSÃO, ✓ do cartão")
        # Gatilho 3 (B2-1.3)
        self.b()
        l3 = Lc([u_, "(", x_, r",\,", "t", ")=", f_, "(", x_, "-", v_, r"\,t", ")"], -2.25)
        self.esc(l3)
        self.degrau("B2-1.3", "u(x, t) = f(x − v t)")
        # marca: os dois pulsos em x = 1,0 m, na espira pintada
        k0 = math.ceil((self.t + 0.1 - T_top0 - TF - 1.0) / P_)
        tm = T_top0 + TF + 1.0 + P_ * k0
        if tm > self.alvo / FPS - 0.6:
            tm -= P_
        self.ate_t(round(tm * FPS) / FPS)
        print(f"[marca-t] 11 pico de cima em {q(ct, QT).get('pk_m')} m; de baixo em {q(cb, QB).get('pk_m')} m (alvo: 1,0 m)")
        self.marca("11_B2-1_slinky")
        self.fecha_ancora(antes=0.45)

    # ═══════════════════ B2-2 · TERREMOTO (alvo 12 v3) ═══════════════════
    def b22(self):
        self.an("B2-2")
        EX, SX_, YY = -7.0, -1.0, 1.75
        est = estrela(EX, YY)
        sta = Polygon(P3(SX_ - 0.18, YY - 0.15), P3(SX_ + 0.18, YY - 0.15), P3(SX_, YY + 0.2)).set_fill(GEO, 1).set_stroke(GEO, 1)
        lin_e = tracejado((EX + 0.25, YY), (SX_ - 0.25, YY), GEO, 1.0, 0.35, dash=0.12)
        chd = chave_h(EX, SX_, YY - 1.0, GEO, rot_=[d_, r"=84\ \mathrm{km}"], size=24, w=1.8)
        r_d = chd[1]
        r_d._coluna = False
        tvt = txt("VALORES TÍPICOS DA CROSTA", 12.0, GEO, op=0.9, bold=False, up=False)
        poe_em(tvt, -7.0, 3.0, "left")
        tvt._coluna = False
        tvt._mini_cartao = True
        pm = PainelG(-7.0, -2.0, 6.0, 1.0, passo=0.5, rot_x=None, roty=None, hneg=1.0, sx=0.2,
                     marcas=((0, "0"), (10, "10"), (20, "20"), (30, "30")), unid="t (s)", ym=-3.25,
                     titulo="SISMÓGRAFO", tit_xy=(-6.3, -0.55))
        self.titulo(TITULOS["B2-2"], rt=0.6, extra=(DrawBorderThenFill(est), DrawBorderThenFill(sta), Create(lin_e)))
        self.play(*E(chd[0], ritmo=0.4), run_time=0.4)
        self.pena(r_d, tvt, ritmo=0.35)
        self.palco("B2-2 tremor, estação, d = 84 km", self.t, self.t, 0, 0)
        Ts0 = [None]

        def ts():
            return -1.0 if Ts0[0] is None else self.tc() - Ts0[0]

        def sig(t):
            t = float(t)
            a = 0.15 * math.sin(9 * t) * math.exp(-(t - 14) / 6) if t > 14 else 0.0
            b = 0.6 * math.sin(5 * t) * math.exp(-(t - 24) / 3) if t > 24 else 0.0
            return a + b
        # Gatilho 0 (B2-2.1): duas sublinhas
        self.b()
        a1 = Lc([("@ONDA P (LONGIT.):", WH), vP_, r"\approx 6{,}0\ \mathrm{km/s}"], 2.5)
        b1 = Lc([("@ONDA S (TRANSV.):", WH), vS_, r"\approx 3{,}5\ \mathrm{km/s}"], 1.75)
        self.escs(a1, b1)
        self.degrau("B2-2.1", "onda P (longit.): v_P ≈ 6,0 km/s · onda S (transv.): v_S ≈ 3,5 km/s")
        # Gatilho 1 (B2-2.p1): as duas frentes saem (P acima da linha, S abaixo); o sismógrafo nasce com o cursor (1×)
        self.b()
        self.play(*entra_painel(pm), run_time=0.9)
        Ts0[0] = self.tc()
        cs = pm.curva(sig, ts, 1.0, 30.0, w=2.4, n=1500)
        cur = pm.cursor(ts, 30.0)
        frP = VGroup(*[Line(P3(0, YY + 0.35), P3(0, YY + 0.95), stroke_width=2.4, color=VEL) for _ in range(7)])
        frS = VMobject().set_stroke(VEL, 2.4)
        rP = Fm([("P", VEL)], size=26, caneta=False)
        rS = Fm([("S", VEL)], size=26, caneta=False)
        for m in (rP, rS):
            m._coluna = False

        def xf(vel):
            t = max(0.0, ts())
            return min(SX_ - 0.25, EX + 0.25 + (SX_ - 0.25 - EX - 0.25) * t * vel / 84.0), t

        def up_P(m):
            x, t = xf(6.0)
            for k, ln in enumerate(m):
                xk = x - 0.13 * k * (1 + 0.25 * (k % 2))
                ln.move_to(P3(xk, YY + 0.65)).set_stroke(opacity=1.0 if (t > 0.05 and xk > EX + 0.2) else 0.0)
            rP.move_to(P3(x - 1.35, YY + 0.5)).set_opacity(1.0 if (t > 0.05 and x - 1.35 > EX + 0.4) else 0.0)

        def up_S(m):
            x, t = xf(3.5)
            x0 = max(EX + 0.2, x - 0.95)
            s = np.linspace(x0, max(x0 + 1e-3, x), 80)
            m.set_points_as_corners([P3(a_, YY - 0.45 + 0.18 * math.sin(22 * a_)) for a_ in s]).set_stroke(VEL, 2.4, 1.0 if (t > 0.05 and x - x0 > 0.15) else 0.0)
            rS.move_to(P3(x - 1.35, YY - 0.58)).set_opacity(1.0 if (t > 0.05 and x - 1.35 > EX + 0.4) else 0.0)
        frP.add_updater(up_P)
        frS.add_updater(up_S)
        up_P(frP)
        up_S(frS)
        # marcas das chegadas 14 e 24 s no sismógrafo (violeta, tracejado vertical): aparecem quando o cursor passa
        marc = []
        for k, lb in ((14, "14"), (24, "24")):
            xk = -7.0 + k / 5
            ln = DashedLine(P3(xk, -2.95), P3(xk, -1.05), dash_length=0.08, dashed_ratio=0.5, stroke_width=1.4, color=VEL)
            nm = Fm([(lb, VEL)], size=20, caneta=False).move_to(P3(xk, -3.4))
            nm._coluna = False
            ln.add_updater(lambda m, k=k: m.set_stroke(VEL, 1.4, 0.9 if ts() >= k else 0.0))
            nm.add_updater(lambda m, k=k: m.set_opacity(1.0 if ts() >= k else 0.0))
            marc.append((ln, nm))
        chdt = chave_h(-7.0 + 14 / 5, -7.0 + 24 / 5, -0.85, GEO, rot_=[r"\Delta t=10\ \mathrm{s}"], size=24, para_baixo=False, w=1.8)
        self.add(cs, cur, frP, frS, rP, rS, *[m for pair in marc for m in pair])
        print(f"[sismo] {self.lote} B2-2 sismógrafo desde {Ts0[0]:.2f} s do lote: P em 14 s, S em 24 s")
        self.degrau("B2-2.p1", "frentes P (acima da linha) e S (abaixo) param na estação; sismógrafo 1× (P em 14 s, S em 24 s)")
        dt_pend = [True]

        def chave_dt():
            if dt_pend[0] and ts() >= 24.6 and self.tb() - self.t > 0.9:      # final: só se couber antes do próximo gatilho
                dt_pend[0] = False
                self.play(*E(chdt, ritmo=0.35), run_time=0.6)
        # Gatilho 2 (B2-2.2): d voa da chave
        self.b()
        l2 = Lc([r"\Delta t=", d_, "/", vS_, "-", d_, "/", vP_], 1.0)
        self.voaA(l2, [r_d], nota="d da chave")
        chave_dt()
        self.degrau("B2-2.2", "Δt = d/v_S − d/v_P")
        # Gatilho 3 (B2-2.3): glyph map (d em evidência)
        self.b()
        chave_dt()
        l3 = Lc([d_, r"=\Delta t\,/\,(1/", vS_, "-1/", vP_, ")"], 0.25)
        self.gmA("B2-2.3 d em evidência", l2, l3, rt=1.2, copia=True)
        chave_dt()
        self.degrau("B2-2.3", "d = Δt/(1/v_S − 1/v_P)")
        # Gatilho 4 (B2-2.4)
        self.b()
        chave_dt()
        l4 = Lc([d_, r"=10\,/\,(0{,}286-0{,}167)=10\,/\,0{,}119\approx 84\ \mathrm{km}"], -0.5)
        self.esc(l4)
        chave_dt()
        self.degrau("B2-2.4", "d = 10/(0,286 − 0,167) = 10/0,119 ≈ 84 km")
        # Gatilho 5 (B2-2.5): os números 24 e 14 voam das marcas do sismógrafo para a conta; a caneta segue a fala
        self.b()
        chave_dt()
        P5 = [r"84/3{,}5-84/6{,}0=", ("24", VEL), "-", ("14", VEL), r"=10\ \mathrm{s}"]
        l5 = Lc(P5, -1.25)
        fa, fb = ii(P5, 1)[0], ii(P5, 3)[-1] + 1
        n24, n14 = marc[1][1], marc[0][1]
        r5 = min(9.0, self.ritmo_ate(l5, reserva=3.0, rmax=9.0, extra_t=1.0))
        self.voaA(l5, [n24, n14], ritmo=r5, rt_voo=1.1, nota="24 e 14 das marcas do sismógrafo", faixa=(fa, fb))
        ck = check_vec(l5.get_right()[0] + 0.3, -1.27, s=0.22)
        self.play(Create(ck), run_time=0.35)
        self.degrau("B2-2.5", "84/3,5 − 84/6,0 = 24 − 14 = 10 s ✓ (24 e 14 voam das marcas)")
        if ts() < 30.0:
            self.ate_t(min(self.alvo / FPS - 0.8, Ts0[0] + 30.2))
        chave_dt()
        self.ate_t(self.alvo / FPS - 0.8)
        self.marca("12_B2-2_terremoto")
        self.fecha_ancora(antes=0.45)
