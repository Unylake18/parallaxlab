"""yt_0073 · PA (v2) = A1 bem-vindos, título e o jeito do curso · R1 como você viu no ensino médio (alvos v2 04, 05)."""
from k73 import *  # noqa: F401,F403
from k73 import _base_y  # noqa: F401

SQ_MK = (r"\sqrt{m/k}", [WH, WH, MAS, WH, KM])
ESC_MINI, C_MINI = 0.375, (5.5, -1.97)


def caixa(x0, y0, x1, y1, ec, fc=SELO_F, w=2.5, r=0.1, fop=1.0):
    # final M1: a caixa nasce junto do texto; fica atrás dele (z = −1) para não cobri-lo
    return RoundedRectangle(corner_radius=r, width=x1 - x0, height=y1 - y0).set_stroke(ec, w).set_fill(fc, fop).move_to(P3((x0 + x1) / 2, (y0 + y1) / 2)).set_z_index(-1)


def cartao_r1_pecas(caneta_=True):
    card = caixa(-5, -3, 3, 2.5, GEO, fc=CARD, w=2.8, r=0.15, fop=0.96)
    tit = txt("COMO VOCÊ VIU NO ENSINO MÉDIO", TS(22), WH).move_to(P3(-1, 1.9))

    def fc(pares, yb):
        f = Fm(pares, size=FS(44), caneta=caneta_)
        f.shift(RIGHT * (-1 - f.get_center()[0]) + UP * (yb - _base_y(f)))
        return f
    r1 = fc([("F", FC), ("=", WH), ("k", KM), (r"\,x", X)], 0.6)
    r2 = fc([("x", X), ("=", WH), ("A", X), (r"\,\cos(", WH), (r"\omega", VEL), ("t", WH), ("+", WH), (r"\phi", ANG), (")", WH)], -0.65)
    r3 = fc([("T", VEL), (r"=2\pi", WH), SQ_MK], -1.95)
    return card, tit, r1, r2, r3


def cartao_r1_mini():
    g = VGroup(*cartao_r1_pecas(caneta_=False))
    return g.scale(ESC_MINI).move_to(P3(*C_MINI))


class PA(Base):
    CANTO = False

    def corpo(self):
        # ── A1 · bem-vindos (alvo 04) ────────────────────────────────────────────────────────────────────
        self.an("A1")
        bk = self.bancadinha()
        # final: o cartão do trailer (alvo 03) chega inteiro do PH e sai quando o logo entra
        cc = VGroup(txt("FÍSICA II", TS(66), WH).move_to(P3(0, 1.5)),
                    txt("OSCILAÇÕES · ONDAS · FLUIDOS · TERMODINÂMICA", TS(26), WH).move_to(P3(0, 0.5)),
                    txt("DO BLOCO NA MOLA AO MOTOR TÉRMICO", TS(26), TURQ).move_to(P3(0, -0.25)),
                    txt("13 MÓDULOS · TEORIA E EXERCÍCIOS", TS(16), DIM, bold=False).move_to(P3(0, -1.0)))
        self.add(bk, cc)
        self.wait(1 / FPS)
        lg = self.logo(1.0 * 4.13)
        lg.set_height(1.0).move_to(P3(0, 2.5))
        bv = txt("BEM-VINDOS AO PARALLAX LAB", TS(30), WH).move_to(P3(0, 1.5))
        self.gp("bem vindos ao parallax lab")
        self.play(FadeIn(lg), FadeOut(self.wm), FadeOut(cc), run_time=0.5)
        self.remove(self.wm, cc)
        self.pena(bv, ritmo=0.5)
        ep = txt("FÍSICA II · EP. 01", TS(20), TURQ).move_to(P3(0, 0.75))
        tt = txt("MASSA–MOLA E A EQUAÇÃO DO MHS", TS(44), WH).move_to(P3(0, 0.0))
        self.gp("primeiro episódio da nossa física dois")
        self.pena(ep, tt, ritmo=0.45)
        self.gb("um bloco e uma mola")
        nv = txt("NESTE VÍDEO: A FORÇA QUE PUXA DE VOLTA", TS(13), DIM).move_to(P3(0, -0.52))
        self.pena(nv, ritmo=0.5)
        # final M1: cada caixa nasce no mesmo quadro que o 1º glifo do seu texto (nada de moldura vazia)
        self.gb("a gente sempre parte do que você viu no ensino médio")
        bxe = caixa(-4.5, -1.25, -1.5, -0.75, GEO)
        bxs = caixa(0, -1.25, 3.5, -0.75, TURQ)
        te = txt("ENSINO MÉDIO", TS(16), WH).move_to(P3(-3.0, -1.0))
        self.gp("se você está no ensino médio")
        print(f"[m1] A1 caixa ENSINO MÉDIO e 1º glifo nascem juntos em {self.t:.3f}")
        self.pena(te, ritmo=0.5, extra=[Create(bxe, run_time=0.7)])
        sa = SetaF((-1.25, -1.0), (-0.25, -1.0), WH, w=2.8, ponta=0.2, larg=0.16)
        ts = txt("ENSINO SUPERIOR", TS(16), WH).move_to(P3(1.75, -1.0))
        self.gp("se está na faculdade")
        print(f"[m1] A1 caixa ENSINO SUPERIOR e 1º glifo nascem juntos em {self.t:.3f}")
        self.pena(ts, ritmo=0.5, extra=[Create(sa, run_time=0.4), Create(bxs, run_time=0.7)])
        ix, fx = -1.5, 3.3          # v3 G12: o texto da direita termina antes de x = 7,0
        ic1 = VGroup(*[seg((ix - 0.25, -2.3 - 0.2 * k), (ix + 0.15, -2.3 - 0.2 * k), WH, 2.6) for k in range(3)],
                     MathTex(r"\checkmark", font_size=FS(18)).set_color(TURQ).move_to(P3(ix + 0.38, -2.5)))
        t1 = txt("A CONTA INTEIRA NA TELA", TS(17), WH)
        t1.shift(RIGHT * (ix + 0.75 - t1.get_left()[0]) + UP * (-2.5 - t1.get_center()[1]))
        self.gb("toda conta aparece inteira na tela")
        self.play(Create(ic1[:3]), FadeIn(ic1[3]), run_time=0.5)
        self.pena(t1, ritmo=0.5)
        ic2 = VGroup(caixa(fx - 0.3, -2.85, fx + 0.2, -2.15, WH, fc=SELO_F, w=2.2, r=0.04),
                     *[seg((fx - 0.2, -2.32 - 0.18 * k), (fx + 0.1, -2.32 - 0.18 * k), WH, 1.9) for k in range(3)])
        t2 = txt("EXERCÍCIOS EM TODO MÓDULO", TS(17), WH)
        t2.shift(RIGHT * (fx + 0.45 - t2.get_left()[0]) + UP * (-2.5 - t2.get_center()[1]))
        self.gb("e cada módulo fecha com um vídeo de exercícios")
        self.play(Create(ic2), run_time=0.5)
        self.pena(t2, ritmo=0.5)
        self.wait(0.8)
        self.marca("04_A1_bem_vindos")
        a1 = [lg, bv, ep, tt, nv, bxe, bxs, te, ts, sa, ic1, t1, ic2, t2, bk]
        # ── R1 · como você viu no ensino médio (alvo 05) ─────────────────────────────────────────────────
        self._fecha()
        self.an("R1")
        card, tit, r1, r2, r3 = cartao_r1_pecas()
        self.gp("esse assunto não é novidade")
        self.wm.set_opacity(0.45)
        self.add(self.h1, self.wm)
        self.play(*[FadeOut(m) for m in a1], FadeIn(self.h1), FadeIn(self.wm), run_time=0.4)
        for m in a1:
            m.clear_updaters()
        self.remove(*a1)
        self.titulo("O QUE VOCÊ JÁ SABE", rt=0.3)
        print(f"[m1] R1 cartão e 1º glifo do título nascem juntos em {self.t:.3f}")
        self.pena(tit, ritmo=0.5, extra=[DrawBorderThenFill(card, run_time=0.6)])     # final M1: cartão junto do 1º termo
        self.gb("a força da mola é a constante vezes a deformação")
        self.pena(r1)
        self.gb("a posição no mhs é a amplitude")
        self.pena(r2)
        self.gb("o período é dois pi raiz de m sobre k")
        self.pena(r3)
        gcos = r2[0][3:6]
        chq = chave_h(gcos.get_left()[0] - 0.03, gcos.get_right()[0] + 0.03, r2.get_bottom()[1] - 0.12, GEO, cima=False, w=2.0)
        q = MathTex("?", font_size=FS(18)).set_color(GEO).move_to(P3(gcos.get_center()[0], r2.get_bottom()[1] - 0.42))
        self.gp("sem mostrar por que é cosseno")
        self.play(Create(chq), FadeIn(q), run_time=0.6)
        self.gb("hoje a gente vai fazer essas fórmulas nascerem")
        ses = selo2(4, 2, 7, "ENSINO SUPERIOR", TURQ, size=16)
        dq = txt("DE ONDE ISSO VEM?", TS(24), WH).move_to(P3(5.5, 1.4))
        self.play(FadeIn(ses), run_time=0.4)
        self.pena(dq, ritmo=0.5)
        self.wait(1.0)
        self.marca("05_R1_ensino_medio")
        # o cartão fica inteiro (sem palco vazio) e só sai quando a bancada do B1-1 nasce
        self.ate_t(self.alvo / FPS - 0.8)
        self.play(FadeOut(ses), FadeOut(dq), FadeOut(chq), FadeOut(q), run_time=0.5)
        self.remove(ses, dq, chq, q)
        self._fecha()
