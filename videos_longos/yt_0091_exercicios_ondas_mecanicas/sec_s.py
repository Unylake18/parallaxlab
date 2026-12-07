"""yt_0091 · PS = S1 a receita de volta e a Física Dois · S2 CTA e prévia do próximo vídeo (alvos 32–33)."""
from c91 import *  # noqa: F401,F403
from sec_a import MODS, etiqueta

LINHAS = [("LER A ONDA", r"«X|y»=«X|A»\cos(«L|k»x-«V|\omega»t+«P|\phi»)", "ler a onda"),
          ("O TSUNAMI", r"«V|v»=«L|\lambda»«V|f»", "o tsunami"),
          ("A CORDA DE 20 m", r"«V|v»=\sqrt{«F|F_T»/«M|\mu»}", "a corda de vinte metros"),
          ("O FIO DE AÇO", r"\partial^2«X|y»/\partial t^2=«V|v»^2\,\partial^2«X|y»/\partial x^2", "o fio de aço"),
          ("A CORDA PENDURADA", r"«V|v»=\sqrt{«G|g»«G|s»}", "a corda que acelera"),
          ("TRÊS FIOS EM SÉRIE", r"\rho\ ,\ \tau", "os fios emendados"),
          ("AS PAREDES", r"\rho=\pm1", "a parede"),
          ("A POTÊNCIA", r"«C|\bar{P}»=\tfrac{1}{2}«M|\mu»«V|v»«V|\omega»^2«X|A»^2", "a potência"),
          ("A FORMIGA", r"«V|\omega»^2«X|A»=«G|g»", "a formiga"),
          ("A CUBA", r"«G|\Delta r»\ ,\ «P|\theta»", "a cuba"),
          ("OS MODOS", r"«V|f_n»=n«V|v»/2«G|L»", "os modos da corda"),
          ("O PIANO", r"«V|f»=n«V|v»/2«G|L»", "o piano"),
          ("A DISPERSÃO", r"«V|v_g»=d«V|\omega»/d«L|k»", "e a dispersão")]


def y_s2a(x, t, v=1.6, L=5.7, w=0.45, h=0.5):
    """Dois pulsos de sinais opostos em sentidos contrários (superposição linear), laço de período L/v·2."""
    x = np.asarray(x, float)
    P = 2 * (L + 2.0) / v
    tc = t % P
    a = -1.0 + v * tc                         # pulso +h indo para +x
    b = L + 1.0 - v * tc                      # pulso −h indo para −x
    jan = np.clip(x / 0.6, 0, 1) * np.clip((L - x) / 0.6, 0, 1)
    return (h * np.exp(-((x - a) / w) ** 2) - h * np.exp(-((x - b) / w) ** 2)) * jan


class PS(Base):
    ANTES = "DISPERSÃO NO MAR: A ONDULAÇÃO QUE VIAJA DIAS"

    def corpo(self):
        self.s1()
        self.s2()

    # ═══════════════════════════════════════════════════════════════════════
    # S1 · A RECEITA DE VOLTA E A FÍSICA DOIS (alvo 32)
    # ═══════════════════════════════════════════════════════════════════════
    def s1(self):
        self.an("S1")
        card = RoundedRectangle(corner_radius=0.15, width=13.2, height=5.4).set_stroke(GEO, 1.4).set_fill(PANEL, 0.95).move_to(P3(0, -0.1))
        self.titulo("A RECEITA DE VOLTA E A FÍSICA DOIS", rt=0.6, extra=(DrawBorderThenFill(card),))
        itens = []
        for i, (nome, ferr, fr) in enumerate(LINHAS):
            cx = -6.2 + (i // 7) * 6.6
            yy = 2.1 - (i % 7) * 0.55
            ck = check_vec(cx, yy, s=0.2, cor=TURQ, w=2.8)
            t = rot_txt(nome, cx + 0.4, yy, cor=WH, size=14.5, ha="left")
            f = Lm(ferr, size=22)
            f._coluna = False
            poe_em(f, cx + 3.3, yy - 0.08, "left")
            itens.append((ck, t, f, fr))
        faixa = rot_txt("O MEIO MANDA NA VELOCIDADE · A FONTE MANDA NA FREQUÊNCIA", 0.0, -2.35, cor=VIOL_CL, size=17.5)
        # S1.1 · cada etiqueta ganha o ✓ e a ferramenta quando a voz a cita; a faixa fecha a frase
        self.b()
        frs = [it[3] for it in itens] + ["o meio manda na velocidade"]
        for k, (ck, t, f, fr) in enumerate(itens):
            tg = self.t_gat(fr)
            if tg is not None and tg - self.t > 1 / FPS:
                self.wait(tg - self.t)
            nx = self.t_gat(frs[k + 1])
            rt = max(0.6, min(1.6, (nx or self.t + 1.2) - self.t - 0.05))
            self.play(caneta(pend_txt(t), ritmo=0.35), caneta(pend_txt(f), ritmo=0.35), Create(ck), run_time=rt)
            self._reg_pena(t)
            self._reg_pena(f)
        tg = self.t_gat("o meio manda na velocidade")
        if tg is not None and tg - self.t > 1 / FPS:
            self.wait(tg - self.t)
        # v2 (item 3): um fio de onda viva corre na base do cartão a partir da faixa (a tela não fica parada durante o aviso)
        rw = Rel(self).liga(taxa=1.0)
        fio = CurvaViva(lambda x, t: 0.05 * np.sin(2 * np.pi * (x / 1.3 - 0.55 * t)) * np.clip(np.minimum(x + 6.0, 6.0 - x) / 1.0, 0, 1),
                        np.linspace(-6.0, 6.0, 400), lambda a, b: (a, -2.66 + b), rw, VIOL_CL, w=2.0, op=0.0)
        self.add(fio)
        self.pena(pend_txt(faixa), ritmo=0.45, extra=(fio.op.animate.set_value(0.85),))
        # S1.2 · o aviso: toda fórmula de corda supõe kA ≪ 1
        self.b()
        av = Lm(r"‹B|TODA FÓRMULA DE ONDA EM CORDA SUPÕE› «L|k»«X|A»\ll1", size=26, tsize=16.5)
        av._coluna = False
        av.move_to(P3(0.25, -1.75))
        ic = aviso_vec(av.get_left()[0] - 0.32, -1.75, s=0.3)
        self.play(Create(ic), caneta(pend_txt(av), ritmo=0.45), run_time=max(1.2, caneta(av.copy(), ritmo=0.45).tot))
        self._reg_pena(av)
        # S1.3 · parabéns: os quatro módulos da Física II, ONDAS MECÂNICAS ganha o ✓
        self.b()
        fx, x = [], 0.0
        for i, s_ in enumerate(MODS):
            e = etiqueta(s_, 0, -3.18, size=14.0, h=0.46, cor=TURQ if i < 3 else AMB, tcor=TURQ if i < 3 else AMB, ok=True, pad=0.5)
            fx.append(e)
        tot = sum(e.w for e in fx) + 0.2 * 3
        x = -tot / 2
        for e in fx:
            e.shift(RIGHT * (x + e.w / 2))
            x += e.w + 0.2
        self.play(LaggedStart(*[AnimationGroup(DrawBorderThenFill(f.r), caneta(pend_txt(f.t), ritmo=0.3)) for f in fx], lag_ratio=0.35),
                  run_time=2.4)
        for f in fx:
            self._reg_pena(f.t)
        self.play(*[Create(f[2]) for f in fx[:3]], run_time=0.6)
        self.play(Create(fx[3][2]), fx[3].r.animate.set_stroke(TURQ, 2.2), fx[3].t.animate.set_color(TURQ), run_time=1.2)
        self.ate_t(self.alvo / FPS - 0.9)
        self.marca("32_S1")
        self._fecha(antes=0.45)
        sai_ = self.snap()
        for m in sai_:
            for x_ in m.get_family():
                x_.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], FadeOut(self.h1), FadeOut(self.h2), run_time=0.4)
        self.remove(*sai_, self.h1, self.h2)
        self.wait(1 / FPS)

    # ═══════════════════════════════════════════════════════════════════════
    # S2 · CTA E PRÉVIA DO PRÓXIMO VÍDEO (alvo 33)
    # ═══════════════════════════════════════════════════════════════════════
    def s2(self):
        self.an("S2")
        rel = Rel(self)
        X0A, LA, YA = -6.5, 5.7, 0.4
        # o laço da prévia é posto em fase para que, no quadro da marca, o pulso + esteja a 1/3 da corda
        t_m = self.alvo / FPS - 1.0
        v, P = 1.6, 2 * (LA + 2.0) / 1.6
        fase = ((LA / 3 + 1.0) / v - (t_m - self.t)) % P
        cd = Corda(lambda x, t: y_s2a(x, t + fase), rel, mapa_h(X0A, 1.0, YA, 1.0), 0.0, LA, 0.3, r=0.06, wfio=2.0)
        c1 = CurvaViva(lambda x, t: 0.5 * np.exp(-((x - (-1.0 + v * ((t + fase) % P))) / 0.45) ** 2) * np.clip(x / 0.6, 0, 1) * np.clip((LA - x) / 0.6, 0, 1),
                       np.linspace(0, LA, 240), lambda a, b: (X0A + a, YA + b), rel, X1, w=1.6, op=0.7)
        c2 = CurvaViva(lambda x, t: -0.5 * np.exp(-((x - (LA + 1.0 - v * ((t + fase) % P))) / 0.45) ** 2) * np.clip(x / 0.6, 0, 1) * np.clip((LA - x) / 0.6, 0, 1),
                       np.linspace(0, LA, 240), lambda a, b: (X0A + a, YA + b), rel, X2, w=1.6, op=0.7)
        # corda presa no poste: onda que chega + refletida invertida = estacionária (nós parados)
        X0B, LB, kB, wB, AB = 1.0, 5.5, 2 * np.pi / 2.2, 2 * np.pi / 2.2 * 1.1, 0.22
        rb = Rel(self)

        def yb(x, t):
            x = np.asarray(x, float)
            inc = np.where(x <= 1.1 * t, AB * np.sin(wB * t - kB * x), 0.0)
            ref = np.where(2 * LB - x <= 1.1 * t, -AB * np.sin(wB * t - kB * (2 * LB - x)), 0.0)
            return inc + ref
        cb = Corda(yb, rb, mapa_h(X0B, 1.0, YA, 1.0), 0.0, LB, 0.25, r=0.06, wfio=2.0)
        pst = suporte(X0B + LB, YA, h=1.2, lado=1)
        nos = VGroup(*[Dot(P3(X0B + LB - n * 1.1, YA), radius=0.065, color=GEO) for n in range(0, 5)])
        tit = rot_txt("PRÓXIMO VÍDEO", 0.0, 2.7, cor=TURQ, size=16.5)
        cc = RoundedRectangle(corner_radius=0.12, width=8.6, height=1.0).set_stroke(GEO, 1.4).set_fill(PANEL, 0.95).move_to(P3(0, 1.9))
        ct = rot_txt("SUPERPOSIÇÃO E ONDAS ESTACIONÁRIAS", 0.0, 1.9, cor=WH, size=21.0)
        bx = RoundedRectangle(corner_radius=0.12, width=6.4, height=0.6).set_stroke(AMB, 2.0).set_fill(SELO_F, 0.95).move_to(P3(0, -1.3))
        bt = rot_txt("INSCREVA-SE · SINO", 0.0, -1.3, cor=AMB, size=16.5)
        ds = rot_txt("DESAFIO: E SE OS DOIS PULSOS FOREM IGUAIS E PARA O MESMO LADO?", 0.0, -2.3, cor=GEO, size=13.5)
        lg = self.logo(2.4)
        lg.move_to(P3(0, -3.05))
        rel.liga()
        self.add(cd, c1, c2)
        self.play(caneta(pend_txt(tit), ritmo=0.3), DrawBorderThenFill(cc), nasce(cd, 0.8),
                  run_time=max(0.15, min(0.9, self.tb() - self.t)))
        self._reg_pena(tit)
        # S2.1 · o próximo vídeo; a corda com o poste começa a receber a onda (nós aparecem quando a estacionária se forma)
        self.b()
        self.pena(pend_txt(ct), ritmo=0.35)
        self.add(cb)
        rb.liga()
        self.play(nasce(cb, 0.8), *E(pst, ritmo=0.4), run_time=0.8)
        self.ate_t(self.t + (2 * LB) / 1.1 + 0.3)
        self.play(*[GrowFromCenter(d) for d in nos], run_time=0.6)
        # S2.2 · like, inscrição, sino
        self.b()
        self.play(DrawBorderThenFill(bx), caneta(pend_txt(bt), ritmo=0.4), run_time=1.0)
        self._reg_pena(bt)
        # S2.3 · comentários: o desafio e o logo
        self.b()
        self.play(caneta(pend_txt(ds), ritmo=0.35), FadeIn(lg, scale=0.97), run_time=max(1.2, caneta(ds.copy(), ritmo=0.35).tot))
        self._reg_pena(ds)
        self.ate_t(t_m)
        self.marca("33_S2")
        self.ate_t(self.alvo / FPS - 0.45)
