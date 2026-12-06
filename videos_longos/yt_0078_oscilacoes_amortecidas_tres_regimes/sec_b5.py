"""yt_0078 · PB5 v3 (laços de física + caneta no ritmo da fala) · B5-1 A espiral de fase (Three.js ORTOGRÁFICO, timeline.json) · B5-2 o mapa das raízes (alvos 19–22)."""
import json
from PIL import Image as _PILImage

from k78 import *  # noqa: F401,F403
from k78_3d import ESP_SA  # noqa: F401
from perc import Percurso, pena_em  # noqa: E402


def _px1080_para_u(p):
    return P3((p[0] - 960.0) / 120.0, (540.0 - p[1]) / 120.0)


class CamadaEspiralP3D(ImageMobject):
    """Carrega os PNGs pré-renderizados do Lote P3D (renders/<RODADA>/espiral/{W}x{H}/<trecho>_NNN.png)
    e atualiza o quadro exato junto com o timeline.json (alinhamento ≤ 0,02 px)."""

    def __init__(self, cena):
        res = "1920x1080" if config.pixel_height >= 1080 else "960x540"
        self.dir = AQUI / "renders" / RODADA / "espiral" / res
        self.tl = json.loads((AQUI / "threejs" / "timeline.json").read_text(encoding="utf-8"))["trechos"]
        Wp, Hp = config.pixel_width, config.pixel_height
        self._vazio = np.zeros((Hp, Wp, 4), dtype=np.uint8)
        super().__init__(self._vazio.copy())
        self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
        self.set_width(16).move_to(ORIGIN).set_z_index(-15)
        self.trecho = "desenho"
        self.idx = ValueTracker(0.0)
        self.al = ValueTracker(0.0)
        self._ult = None
        self.add_updater(lambda m: m.atualiza())

    def reg(self):
        lst = self.tl[self.trecho]
        k = max(0, min(len(lst) - 1, int(round(self.idx.get_value()))))
        return k, lst[k]

    def atualiza(self):
        a = self.al.get_value()
        if a <= 0.005:
            if self._ult != ("vazio", 0):
                self._ult = ("vazio", 0)
                self.pixel_array = self._vazio.copy()
            return self
        k, info = self.reg()
        chave = (self.trecho, k, round(a, 2))
        if chave == self._ult:
            return self
        self._ult = chave
        arr = np.asarray(_PILImage.open(self.dir / f"{self.trecho}_{k:03d}.png").convert("RGBA")).copy()
        if a < 0.995:
            arr[:, :, 3] = (arr[:, :, 3].astype(np.float32) * a).astype(np.uint8)
        self.pixel_array = arr
        return self


LIQ_ORDEM = (("ÁGUA", r"=0{,}40\,\mathrm{s^{-1}}"), ("ÓLEO", r"=6{,}32\,\mathrm{s^{-1}}"), ("MEL", r"=25\,\mathrm{s^{-1}}"))


def _lin_gama(nome, val_tex, y):
    """Uma linha γ por líquido no canto (nome na cor do líquido)."""
    n_ = pend_txt(tx(nome, 4.95, y + 0.05, size=16, cor=LIQ_COR[nome], ha="left"))
    m_ = pend_txt(poe_em(Fm([(r"\gamma", HEAT), (val_tex, WH)], size=22, caneta=False), 5.85, y - 0.02, "left"))
    return n_, m_


def _pt_frente(ig, t):
    """Ponto do plano de fase (vista de frente, origem (0, 0)): v/ω₀ à direita, x acima, 1 m = ESP_SA u."""
    return P3(ig.v(t) / W0 * ESP_SA, ig.x(t) * ESP_SA)


def _etiqueta(nome, ig, t, dx, dy, ha):
    """Rótulo colado à curva: linha fina saindo do ponto da curva + texto na cor do líquido."""
    cor = LIQ_COR[nome]
    a = _pt_frente(ig, t)
    d = np.array([dx, dy, 0.0])
    u = d / np.linalg.norm(d)
    b = a + d
    lin_ = seg((a + u * 0.07)[:2], b[:2], cor, 1.7, 0.9)
    lab = pend_txt(tx(nome, float(b[0]) + (0.10 if ha == "left" else -0.10), float(b[1]), size=17, cor=cor, ha=ha))
    return lin_, lab


def _proj_u(cam, p3):
    (xu, yu), _ = proj_esp(p3, cam)
    return P3(xu, yu)


def _agua3(ig, t):
    return esp_pt3(t, ig.x(t), ig.v(t) / W0)


def _fant3(t):
    return esp_pt3(t, X0_H1 * math.cos(W0 * t), -X0_H1 * math.sin(W0 * t))


def _pt_ao_vivo(cena, t_ini, dur=0.4):
    """Opacidade 0→1 em dur s a partir de t_ini, só por updater do relógio (sem FadeIn)."""
    return lambda m: m.set_opacity(float(suave((cena.tc() - t_ini) / dur)))


class PB5(Base):
    ANTES = "O CARRO: CRÍTICO DE PROPÓSITO"

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # B5-1 · A ESPIRAL DE FASE (câmera ortográfica; retícula LIGADA) — v3: laços de física (alvos 19, 20, 21)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B5-1")
        esp = CamadaEspiralP3D(self)
        P_idx = Percurso(self, 0.0, lin=True)                 # quadro do trecho Three.js, andando no relógio do lote
        esp.idx.add_updater(lambda m: m.set_value(P_idx()))
        self.add(esp.idx, esp.al, esp)
        ig_a, ig_o, ig_m = integ_liq("ÁGUA", tmax=7.0), integ_liq("ÓLEO", tmax=7.0), integ_liq("MEL", tmax=7.0)

        rt_t = Fm([("t", WH)], size=23, caneta=False)
        rt_x = Fm([("x", X)], size=23, caneta=False)
        rt_v = Fm([(r"v/\omega_0", VEL)], size=22, caneta=False)

        def up_eixos(_):
            a = esp.al.get_value()
            _, info = esp.reg()
            pt_t = _px1080_para_u(info["eixo_t"])
            pt_x = _px1080_para_u(info["eixo_x"])
            pt_v = _px1080_para_u(info["eixo_v"])
            ver_t = esp.trecho in ("desenho", "funil") or (esp.trecho == "giro" and esp.idx.get_value() < 40.0)   # de frente o eixo t aponta para a câmera
            rt_t.move_to(pt_t + RIGHT * 0.16).set_opacity(a if ver_t else 0.0)
            rt_x.move_to(pt_x + UP * 0.18).set_opacity(a)
            op_v = a if (esp.trecho != "desenho") else 0.0
            # v3: de frente o rótulo v/ω₀ fica FORA do anel da espiral (à direita da ponta do eixo)
            if esp.trecho == "funil":
                rt_v.move_to(pt_v + RIGHT * 1.05 + DOWN * 0.66).set_opacity(op_v)   # v4: na ponta do eixo, FORA da hélice (abaixo das alças)
            else:
                rt_v.move_to(pt_v + RIGHT * 0.62 + DOWN * (0.0 if esp.trecho in ("giro", "tres") else 0.12)).set_opacity(op_v)

        grp_rot = VGroup(rt_t, rt_x, rt_v)
        grp_rot.add_updater(up_eixos)
        up_eixos(grp_rot)
        self.add(grp_rot)

        pares_g = [_lin_gama(n_, v_, y_) for (n_, v_), y_ in zip(LIQ_ORDEM, (2.95, 2.50, 2.05))]
        # a retícula FICA ligada: as vistas de lado e de frente caem nela (origem em cruzamento inteiro)
        self.troca(
            "A ESPIRAL DE FASE",
            keep=(esp, esp.idx, esp.al, grp_rot),
            extra=(esp.al.animate.set_value(1.0),),
            rt=0.75,
        )
        print(f"[reticula] {self.lote} {self._aid} {self.t:.2f} retícula ligada (semret_op=0.0)")
        # intro (a fala fala dos três eixos e da curva): a água é desenhada de t = 0 a 6 s ao longo da fala (≈ 8,5 s)
        # e a linha γ da água é escrita devagar
        t_tubo = self.tc() + 0.2
        t_lado = [t_tubo + 8.5]                               # instante em que o tubo termina de se desenhar
        P_idx.reset(0.0)
        P_idx.vai(127.0, 8.5, t0=t_tubo)
        cam_d = esp.tl["desenho"][127]["cam"]
        dot_tip = Dot(radius=0.09, color=WH).set_z_index(12).set_opacity(0.0)
        dot_tip.add_updater(lambda m: m.move_to(_proj_u(cam_d, _agua3(ig_a, min(6.0, max(0.0, 6.0 * P_idx() / 127.0))))))
        dot_tip.add_updater(_pt_ao_vivo(self, t_tubo + 0.3))
        self.add(dot_tip)                                        # v4: cursor t na ponta do tubo que se desenha
        pena_em(self, [pares_g[0][0], pares_g[0][1]], 3.6)
        self._reg_pena(pares_g[0][0])

        # Gatilho 1 (B5-1.1): DE LADO: x(t) — um ponto percorre a curva já desenhada em tempo real (cursor t, 5,5 s)
        self.b()
        t_g = self.tc()
        dot_tip.clear_updaters()
        self.remove(dot_tip)
        cam_lado = esp.tl["desenho"][127]["cam"]
        run_l = [t_g]
        dot_l = Dot(radius=0.09, color=WH).set_z_index(12).set_opacity(0.0)
        dot_l.add_updater(lambda m: m.move_to(_proj_u(cam_lado, _agua3(ig_a, min(6.0, max(0.0, (self.tc() - run_l[0]) * 6.0 / 5.5))))))
        dot_l.add_updater(_pt_ao_vivo(self, t_g))
        self.add(dot_l)
        leg1 = pend_txt(poe_em(linha([("@DE LADO:", WH), ("x(t)", X)], size=24, tsize=17.2), 0.0, -3.35, "center"))
        self.esc_fala(leg1)
        self.ate_t(min(t_g + 5.55, self.tb() - 0.05))   # v4 (voz real): nunca passa do gatilho seguinte
        self.marca("19_B5-1_de_lado")

        # Gatilho 2 (B5-1.2): DE FRENTE: o plano (x, v) — câmera gira 90° em EXATOS 4,0 s e PARA seco
        self.b()
        t_g = self.tc()
        esp.trecho = "giro"
        P_idx.reset(0.0)
        P_idx.vai(60.0, 4.0, t0=t_g)
        dot_l.clear_updaters()
        # depois do giro (de frente) o ponto percorre a espiral da água, em tempo real (6 s)
        run_f = [t_g + 4.6]
        cur_a = Dot(radius=0.10, color=WH).set_z_index(12).set_opacity(0.0)
        cur_a.add_updater(lambda m: m.move_to(_pt_frente(ig_a, min(6.0, max(0.0, self.tc() - run_f[0])))))
        cur_a.add_updater(_pt_ao_vivo(self, t_g + 4.6))
        self.add(cur_a)
        leg2 = pend_txt(poe_em(linha([("@DE FRENTE: O PLANO", WH), ("(", WH), ("x", X), (",", WH), ("v", VEL), (")", WH)], size=24, tsize=17.2), 0.0, -3.35, "center"))
        self.play(FadeOut(leg1), FadeOut(dot_l), run_time=0.3)
        self.remove(leg1, dot_l)
        self.esc_fala(leg2)

        # Gatilho 3 (B5-1.3): SUBCRÍTICO: ESPIRAL — o ponto repassa a espiral da água em tempo real (laço do cursor t, 6 s)
        self.b()
        run_f[0] = self.tc()
        W3 = max(6.0, self.tb() - self.tc() - 0.3)
        lc3 = TauLaco(self, per=6.0, esc=6.0 / max(2.0, W3 - 0.4), pausa=0.4, t0=self.tc())   # v4: 1 ciclo lento que ocupa o gatilho
        lc3.t_stop = self.tc() + W3
        cur_a.clear_updaters()
        cur_a.add_updater(lambda m: m.move_to(_pt_frente(ig_a, lc3())))
        leg3 = pend_txt(tx("SUBCRÍTICO: ESPIRAL", 0.0, -3.35, size=20, cor=WH))
        lin_a, lab_a = _etiqueta("ÁGUA", ig_a, 0.746, 0.95, -0.15, "left")
        self.play(FadeOut(leg2), Create(lin_a), caneta(lab_a, atraso=0.1, ritmo=0.5), run_time=0.6)
        self.remove(leg2)
        self._reg_pena(lab_a)
        self.esc_fala(leg3)

        # Gatilho 4 (B5-1.4): CRÍTICO E SUPERCRÍTICO: DIRETO PARA O CENTRO — entram óleo e mel; três pontos correm juntos (cursor t)
        self.b()
        t_g = self.tc()
        cur_a.clear_updaters()
        esp.trecho = "tres"
        P_idx.reset(0.0)
        P_idx.vai(30.0, 2.0, t0=t_g)
        t_dots = t_g + 2.0                                   # quando as três curvas já estão inteiras
        leg4 = pend_txt(tx("CRÍTICO E SUPERCRÍTICO: DIRETO PARA O CENTRO", 0.0, -3.35, size=20, cor=WH))
        self.play(FadeOut(leg3), FadeOut(cur_a), run_time=0.3)
        self.remove(leg3, cur_a)
        dots = []
        for nm_, ig_ in (("ÁGUA", ig_a), ("ÓLEO", ig_o), ("MEL", ig_m)):
            d_ = Dot(radius=0.095, color=LIQ_COR[nm_]).set_z_index(12).set_opacity(0.0)
            d_.add_updater(lambda m, ig_=ig_: m.move_to(_pt_frente(ig_, min(6.0, max(0.0, self.tc() - t_dots)))))
            d_.add_updater(_pt_ao_vivo(self, t_dots))
            dots.append(d_)
        self.add(*dots)
        self.esc_fala(leg4)
        lin_o, lab_o = _etiqueta("ÓLEO", ig_o, 0.20, -1.55, 0.55, "right")
        lin_m, lab_m = _etiqueta("MEL", ig_m, 0.60, 1.35, 0.55, "left")
        pena_em(self, [pares_g[1][0], pares_g[1][1], pares_g[2][0], pares_g[2][1], lab_o, lab_m], 1.8,
                extra=(Create(lin_o), Create(lin_m)))
        self._reg_pena(lab_o)
        self._reg_pena(lab_m)
        self.marca("20_B5-1_de_frente")

        # Gatilho 5 (B5-1.5): O FUNIL — recuo 3/4 + hélice fantasma (0 a 3 s, 12 %); hélice e espiral correm em laço (cursor t)
        self.b()
        for d_ in dots:
            d_.clear_updaters()
        self.play(FadeOut(leg4), *[FadeOut(m) for m in (lin_a, lab_a, lin_o, lab_o, lin_m, lab_m, *dots)], run_time=0.4)
        self.remove(leg4, lin_a, lab_a, lin_o, lab_o, lin_m, lab_m, *dots)
        esp.trecho = "funil"
        t_f = self.tc()
        P_idx.reset(0.0)
        P_idx.vai(45.0, 3.0, t0=t_f)
        t_ini = t_f + 3.0                                      # o recuo para; depois o laço roda
        t_end = self.alvo / FPS - 0.65
        W_ = max(1.0, t_end - t_ini)
        n_ = max(1, round(W_ / 6.5))
        lc = TauLaco(self, per=6.0, esc=6.0 / max(1.0, W_ / n_ - 0.5), pausa=0.5, t0=t_ini)
        lc.t_stop = t_end
        cam_f = esp.tl["funil"][45]["cam"]
        dot_w = Dot(radius=0.095, color=LIQ_COR["ÁGUA"]).set_z_index(12).set_opacity(0.0)
        dot_w.add_updater(lambda m: m.move_to(_proj_u(cam_f, _agua3(ig_a, lc()))))
        dot_w.add_updater(_pt_ao_vivo(self, t_ini))
        self.add(dot_w)                                          # v4: sem o ponto cinza do fantasma (sem função)
        leg5 = pend_txt(tx("O FUNIL: A HÉLICE QUE ENCOLHE", 0.0, -3.35, size=20, cor=WH))
        self.esc_fala(leg5)
        print(f"[laco] {self.lote} {self._aid} funil: {n_} ciclos de {lc.ciclo:.2f} s (esc {lc.esc:.3f}) de {t_ini:.2f} a {t_end:.2f}")
        self._fecha(antes=0.65)
        self.marca("21_B5-1_funil")

        # ═══════════════════════════════════════════════════════════════════════
        # Emenda: o funil sai INTEIRO (0,4 s) e só depois nasce o plano complexo
        # ═══════════════════════════════════════════════════════════════════════
        grp_rot.clear_updaters()
        esp.idx.clear_updaters()
        sai = self.snap()
        for m in sai:
            for x_ in m.get_family():
                x_.clear_updaters()
        self.play(*[FadeOut(m) for m in sai], esp.al.animate.set_value(0.0), run_time=0.4)
        self.remove(*sai)

        # ═══════════════════════════════════════════════════════════════════════
        # B5-2 · O MAPA DAS RAÍZES (alvo 22) · origem (−3, 0), R = 2 — v3: cursor γ varre 0 → 4 ω₀ e volta
        # ═══════════════════════════════════════════════════════════════════════
        self.an("B5-2")
        ox2, oy2, R2 = -3.0, 0.0, 2.0
        esc_r = R2 / W0                                     # 1 rad/s → R2/ω₀ u (colisão em (−5, 0))
        eh2 = VGroup(
            seg((-7.2, oy2), (-1.0, oy2), DIM, 2.0),
            SetaF((-1.25, oy2), (-0.85, oy2), DIM, w=2.0, ponta=0.16, larg=0.13),
            SetaF((-6.95, oy2), (-7.3, oy2), DIM, w=2.0, ponta=0.16, larg=0.13),
        )
        ev2 = VGroup(
            seg((ox2, -2.3), (ox2, 2.3), DIM, 2.0),
            SetaF((ox2, 2.1), (ox2, 2.5), DIM, w=2.0, ponta=0.16, larg=0.13),
        )
        for g_ in (*eh2[1:], *ev2[1:]):
            g_._eixo = True
        lbl_re = pend_txt(poe_em(linha([("@PARTE REAL", HEAT), ("=-", WH), (r"\gamma", HEAT), ("@: APAGA", HEAT)], size=22, tsize=14.5), -7.2, oy2 - 1.90, "left"))
        lbl_im = pend_txt(poe_em(linha([("@PARTE IMAGINÁRIA", VEL), (r"=\pm", WH), (r"\omega_d", VEL), ("@: OSCILA", VEL)], size=22, tsize=14.5), ox2 + 0.22, 2.30, "left"))
        th_c = np.linspace(PI / 2, 3 * PI / 2, 160)
        circ2 = pct(ox2 + R2 * np.cos(th_c), oy2 + R2 * np.sin(th_c), VEL, w=2.2, op=0.88, passo=0.14)
        lbl_mw0 = Fm([(r"-\omega_0", VEL)], size=23, caneta=False).move_to(P3(ox2 - R2 + 0.05, oy2 - 0.36))   # v4: abaixo do eixo, fora da rota do rótulo ω_d

        # Barra do cursor γ de 0 a 4 ω₀ (x = −7,0 … −1,2) com as marcas ÁGUA 0,06 · ÓLEO 1 · MEL 3,95
        BX0, BW, BY, GMAX = -7.0, 5.8, -3.05, 4.0
        bar_bg = Rectangle(width=BW, height=0.14, stroke_width=0).set_fill(HEAT, 0.32).move_to(P3(BX0 + BW / 2, BY))
        lbl_gam_b = Fm([(r"\gamma", HEAT)], size=24, caneta=False).move_to(P3(-7.26, BY))
        g_norm = ValueTracker(0.0)                           # γ / ω₀ ∈ [0; 4]
        P_g = Percurso(self, 0.0, lin=True)                            # o cursor anda no relógio do lote
        g_norm.add_updater(lambda m: m.set_value(P_g()))
        marcas_b = VGroup()
        for nm_, gv_, rot_ in (("ÁGUA", GAM["ÁGUA"] / W0, "ÁGUA 0,06"), ("ÓLEO", 1.0, "ÓLEO 1"), ("MEL", 3.95, "MEL 3,95")):
            xm = BX0 + BW * gv_ / GMAX
            marcas_b.add(seg((xm, BY - 0.13), (xm, BY + 0.13), LIQ_COR[nm_], 2.6))
            marcas_b.add(tx(rot_, xm - (0.1 if nm_ == "MEL" else 0.0), BY - 0.40, size=14, cor=LIQ_COR[nm_], ha="center"))

        bar_fg = Rectangle(width=0.04, height=0.14, stroke_width=0).set_fill(HEAT, 1.0)
        r_p1 = ponto(ox2, oy2 + R2, r=0.105, cor=WH).set_z_index(10)
        r_p2 = ponto(ox2, oy2 - R2, r=0.105, cor=WH).set_z_index(10)
        tr_1 = VMobject().set_stroke(WH, 3.6, 0.55)
        tr_2 = VMobject().set_stroke(WH, 3.6, 0.55)
        tri_h = DashedLine(P3(ox2 - 0.5, 2), P3(ox2, 2), dash_length=0.09, stroke_width=1.8, color=HEAT).set_stroke(opacity=0)
        tri_v = DashedLine(P3(ox2, 0.5), P3(ox2, 2), dash_length=0.09, stroke_width=1.8, color=VEL).set_stroke(opacity=0)
        tri_g = Fm([(r"\gamma", HEAT)], size=22, caneta=False).set_opacity(0)
        tri_w = Fm([(r"\omega_d", VEL)], size=22, caneta=False).set_opacity(0)

        def _pts_raiz(gn):
            z1, z2 = raizes_caract(gn * W0, W0)
            p1 = (max(-7.2, ox2 + z1.real * esc_r), oy2 + z1.imag * esc_r)
            p2 = (max(-7.2, ox2 + z2.real * esc_r), oy2 + z2.imag * esc_r)
            return p1, p2

        def up_raizes(_):
            gn = g_norm.get_value()
            w_bar = max(0.04, min(BW, BW * gn / GMAX))
            bar_fg.stretch_to_fit_width(w_bar).move_to(P3(BX0 + w_bar / 2, BY))
            p1, p2 = _pts_raiz(gn)
            r_p1.move_to(P3(*p1))
            r_p2.move_to(P3(*p2))
            gs = np.linspace(0.0, max(1e-4, gn), 120)
            ext = np.array([1.0 + sg * e for e in (1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 2e-2, 4e-2) for sg in (-1.0, 1.0)])
            gs = np.unique(np.r_[gs, ext[(ext > 0.0) & (ext <= max(1e-4, gn))]])   # mais pontos perto do choque γ = ω₀ (raiz quadrada)
            pts1, pts2 = [], []
            for gv in gs:
                q1, q2 = _pts_raiz(gv)
                pts1.append(P3(*q1))
                pts2.append(P3(*q2))
            tr_1.set_points_as_corners(pts1)
            tr_2.set_points_as_corners(pts2)
            # triângulo γ–ω_d–ω₀ da raiz de cima (o mesmo do B3-2): só enquanto há parte imaginária
            op = float(suave((gn - 0.08) / 0.12) * suave((1.0 - gn) / 0.10))
            gam_u, wd_u = -(p1[0] - ox2), p1[1] - oy2
            if op > 0.01 and gam_u > 0.05 and wd_u > 0.05:
                tri_h.become(DashedLine(P3(p1[0], p1[1]), P3(ox2, p1[1]), dash_length=0.09, stroke_width=1.8, color=HEAT))
                tri_v.become(DashedLine(P3(p1[0], p1[1]), P3(p1[0], oy2), dash_length=0.09, stroke_width=1.8, color=VEL))
                tri_h.set_stroke(opacity=0.9 * op)
                tri_v.set_stroke(opacity=0.9 * op)
                tri_g.move_to(P3((p1[0] + ox2) / 2, p1[1] + 0.26)).set_opacity(op)
                tri_w.move_to(P3(p1[0] + 0.36, (p1[1] + oy2) / 2)).set_opacity(op)
            else:
                tri_h.set_stroke(opacity=0)
                tri_v.set_stroke(opacity=0)
                tri_g.set_opacity(0)
                tri_w.set_opacity(0)

        grp_r = VGroup(bar_fg, tr_1, tr_2, r_p1, r_p2, tri_h, tri_v, tri_g, tri_w)
        grp_r.add_updater(up_raizes)
        up_raizes(grp_r)

        # Marcas fixas ÁGUA, ÓLEO, MEL (cor do líquido)
        aa_ag = PI - math.acos(GAM["ÁGUA"] / W0)
        p_ag = ponto(ox2 + R2 * math.cos(aa_ag), oy2 + R2 * math.sin(aa_ag), r=0.075, cor=LIQ_COR["ÁGUA"]).set_z_index(11)
        t_ag = tx("ÁGUA", ox2 + R2 * math.cos(aa_ag) - 0.40, oy2 + R2 * math.sin(aa_ag) + 0.42, size=14, cor=LIQ_COR["ÁGUA"], ha="right")   # v4: à esquerda do ponto, longe do γ
        p_ol = ponto(ox2 - R2, oy2, r=0.075, cor=LIQ_COR["ÓLEO"]).set_z_index(11)
        t_ol = tx("ÓLEO", ox2 - R2 - 0.34, oy2 + 0.26, size=14, cor=LIQ_COR["ÓLEO"], ha="right")
        r_mel1 = -(25.0 - math.sqrt(625.0 - 40.0)) * esc_r
        p_me = ponto(ox2 + r_mel1, oy2, r=0.075, cor=LIQ_COR["MEL"]).set_z_index(11)
        t_me = tx("MEL", ox2 + r_mel1 - 0.08, oy2 - 0.34, size=14, cor=LIQ_COR["MEL"], ha="right")
        lbl_mel_r = pend_txt(poe_em(linha([("@← MEL (RÁPIDA): ", LIQ_COR["MEL"]), (r"-49\,\mathrm{s^{-1}}", LIQ_COR["MEL"])], size=20, tsize=14.5), -7.3, oy2 + 0.72, "left"))

        lbl_mel_b = tx("← MEL", -7.12, oy2 + 0.30, size=14, cor=LIQ_COR["MEL"], ha="left")
        lbl_mel_b.set_opacity(0.0)

        def up_mel_b(m):
            gn = g_norm.get_value()
            z1, z2 = raizes_caract(gn * W0, W0)
            xr = ox2 + min(z1.real, z2.real) * esc_r
            m.set_opacity(float(suave((-7.2 - xr) / 0.25)) if xr < -7.2 else 0.0)

        lbl_mel_b.add_updater(up_mel_b)

        novos = (lbl_mel_b, g_norm, eh2, ev2, lbl_re, lbl_im, circ2, lbl_mw0, bar_bg, lbl_gam_b, marcas_b, grp_r)
        self.add(*novos)
        self.troca(
            "O MAPA DAS RAÍZES",
            keep=novos,
            extra=(
                *E(eh2, ev2, lbl_re, lbl_im, circ2, lbl_mw0, lbl_gam_b, marcas_b, ritmo=0.32),
                GrowFromCenter(bar_bg),
                GrowFromCenter(r_p1), GrowFromCenter(r_p2),
            ),
            rt=0.75,
        )

        # v4: o cursor γ varre 0 → 4 ω₀ → 0 logo depois do título e até o gatilho 2 (sem tela parada antes do gatilho 1)
        t_g = self.tc()
        W_ = max(8.0, self.tb(1) - t_g - 0.3)
        n_c = max(1, round(W_ / 8.0))
        for _ in range(n_c):
            P_g.vai(4.0, W_ / (2 * n_c), t0=t_g if _ == 0 else None)
            P_g.vai(0.0, W_ / (2 * n_c))
        # Gatilho 1 (B5-2.1): r = −γ ± i ω_d
        self.b()
        t_g = self.tc()
        l2_1 = col(1, [("r=-", WH), (r"\gamma", HEAT), (r"\pm i", WH), (r"\omega_d", VEL)])
        self.esc_fala(l2_1)
        self.play(GrowFromCenter(p_ag), caneta(pend_txt(t_ag), ritmo=0.45), run_time=0.7)
        self._reg_pena(t_ag)

        # Gatilho 2 (B5-2.2): |r|² = γ² + ω_d² = ω₀² — as raízes descem pelo círculo
        self.b()
        t_g = self.tc()
        P_g.vai(0.77, max(4.0, self.tb() - t_g - 0.3))
        l2_2 = col(2, [("|r|^2=", WH), (r"\gamma^2", HEAT), ("+", WH), (r"\omega_d^2", VEL), ("=", WH), (r"\omega_0^2", VEL)])
        self.esc_fala(l2_2)

        # Gatilho 3 (B5-2.3): γ = ω₀: as raízes colidem em (−5, 0) e depois se separam pelo eixo real
        self.b()
        t_g = self.tc()
        W_ = max(6.0, self.tb() - t_g - 0.3)
        P_g.vai(1.0, 0.42 * W_)
        P_g.espera(0.10 * W_)
        P_g.vai(1.85, 0.48 * W_)
        l2_3 = col(3, [(r"\gamma", HEAT), ("=", WH), (r"\omega_0", VEL), ("@: AS RAÍZES COLIDEM", WH)])
        self.play(GrowFromCenter(p_ol), caneta(pend_txt(t_ol), ritmo=0.45), run_time=0.7)
        self._reg_pena(t_ol)
        self.esc_fala(l2_3)

        # Gatilho 4 (B5-2.4): r₁ · r₂ = ω₀² — uma dispara para a esquerda, a outra volta para perto do zero
        self.b()
        t_g = self.tc()
        W_ = max(6.0, self.tb() - t_g - 0.3)
        P_g.vai(1.0, 0.30 * W_)                     # uma volta à colisão e dispara de novo: o produto continua travado
        P_g.vai(3.95, 0.70 * W_)
        l2_4 = col(4, [("r_1", WH), (r"\cdot", WH), ("r_2=", WH), (r"\omega_0^2", VEL)])
        self.esc_fala(l2_4)

        # Gatilho 5 (B5-2.5): UMA VAI PARA 0: MAIS FREIO, MAIS LENTO — γ chega a 3,95 ω₀ (mel); o cursor varre 3,95 → 0 → 3,95
        self.b()
        t_g = self.tc()
        W5 = max(12.0, self.tb() - t_g - 0.6)
        P_g.vai(0.0, 0.28 * W5)                             # laço: 3,95 → 0 (as raízes voltam pelo eixo real e sobem o círculo)
        P_g.vai(1.2, 0.19 * W5)                             # e descem de novo pelo círculo até perto da colisão
        P_g.vai(0.0, 0.19 * W5)
        P_g.vai(3.95, 0.34 * W5)                            # fecha em 3,95 ω₀ (o mel)
        sl5 = selo_em(0.0)
        self.play(*E(sl5, ritmo=0.35), GrowFromCenter(p_me), caneta(pend_txt(t_me), ritmo=0.45),
                  caneta(lbl_mel_r, ritmo=0.4), run_time=1.2)
        self._reg_pena(t_me)
        self.ponte_log("B5-2.5 selo O QUE O ENSINO MÉDIO NÃO MOSTRA (y=+3,05)")
        l2_5 = col(5, "UMA VAI PARA 0: MAIS FREIO, MAIS LENTO")
        self.esc_fala(l2_5)

        self.ate_t(t_g + W5 + 0.1)
        self.marca("22_B5-2_mapa_raizes")
        self.encerra()
