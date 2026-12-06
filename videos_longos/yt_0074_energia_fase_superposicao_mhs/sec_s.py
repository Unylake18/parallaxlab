"""yt_0074 · PS = S1 síntese · S2 CTA e gancho dos pêndulos (alvos 24, 25). v2: síntese maior e centrada em y ≈ 0; gancho = bloco na mola × massa
pendurada num fio (decisão do Kaio, 2026-11-29), sem L, g nem fórmula; a tela do gancho entra ≤ 0,5 s depois do CTA."""
from k74 import *  # noqa: F401,F403
from k74 import _base_y  # noqa: F401


def centra(m, x, yb):
    m.shift(RIGHT * (x - m.get_center()[0]) + UP * (yb - _base_y(m)))
    return m


class PS(Base):
    ANTES = "O HARMONÓGRAFO"

    def corpo(self):
        # ── S1 · síntese (só a retícula), maior e centrada ───────────────────────────────────────────────
        self.an("S1")
        self.canto_sai(rt=0.3)
        sz, ts = M_COL * 36 / 30, T_COL * 36 / 30
        ys = (1.5, 0.5, -0.5, -1.5)
        self.gb("A energia é meio da constante da mola vezes a amplitude")
        s1 = centra(linha([("@ENERGIA:", WH), (r"\ E", WH), (r"=\tfrac{1}{2}", WH), ("k", KM), ("A^2", X), ("@, CONSTANTE", WH)], size=sz, tsize=ts), 0, ys[0])
        self.pena(s1)
        self.gb("A fase é o ângulo de um ponteiro")
        s2 = centra(linha([("@FASE:", WH), (r"\ \omega", VEL), ("t+", WH), (r"\phi", ANG), ("@= ÂNGULO DO PONTEIRO", WH)], size=sz, tsize=ts), 0, ys[1])
        self.pena(s2)
        self.gb("O MHS é a sombra desse ponteiro girando")
        s3 = txt("MHS = SOMBRA DO MCU", ts, WH)
        centra(s3, 0, ys[2])
        self.pena(s3, ritmo=0.6)
        self.gb("E somar MHS é somar ponteiros")
        s4 = txt("SUPERPOSIÇÃO = SOMA DE PONTEIROS", ts, WH)
        centra(s4, 0, ys[3])
        self.pena(s4, ritmo=0.6)
        for a_, b_, n_ in ((s1, s2, "1 × 2"), (s2, s3, "2 × 3"), (s3, s4, "3 × 4")):
            self.folga(a_, b_, f"S1 linhas {n_}", modo="caixa")
        self.wait(1.0)
        self.marca("24_S1_sintese")
        # ── S2 · CTA (sozinho, self.clear()) e prévia ────────────────────────────────────────────────────
        self._fecha(antes=0.4)
        self.an("S2")
        sai = self.snap() + [m for m in (self.h1, self.h2, self.wm) if m in self.mobjects]
        self.play(*[FadeOut(m) for m in sai], run_time=0.4)
        self.clear()
        self.add(self.clk)
        self.h2 = None
        CL = P3(0, 0.9)
        logo = self.logo(5.6).move_to(CL)
        aneis = VGroup(*[DashedVMobject(Circle(radius=r).move_to(CL), num_dashes=48).set_stroke(GEO, 2.6, opacity=o) for r, o in ((2.1, 0.85), (2.45, 0.6))])
        ins = VGroup(txt("INSCREVA-SE PARA ACOMPANHAR", 40, WH), txt("OS PRÓXIMOS VÍDEOS", 40, WH)).arrange(DOWN, buff=0.12).move_to(P3(0, -2.6))
        self.play(FadeIn(logo, scale=0.96), FadeIn(aneis), FadeIn(ins, shift=0.1 * UP), run_time=0.5)
        print(f"[cta] {self.lote} {self.t:.2f} (sozinho, depois de self.clear())")
        # gancho: bloco na mola (esquerda) × massa pendurada num fio (direita), F para baixo e GRAVIDADE; sem L, g nem fórmula
        b = Bancada(piso=-1, parede=-7, eq=-5, s=1.0, d=0.5, xfim=-2, eq_lbl=False)
        self.cruz("S2 bancada (equilíbrio, piso)", -5, -1)
        pvx, pvy, Ls = 3, 1, 3
        self.cruz("S2 ponto de suspensão do fio", pvx, pvy)
        ang = math.radians(25)
        mx, my = pvx - Ls * math.sin(ang), pvy - Ls * math.cos(ang)
        pend = VGroup(seg((pvx - 0.8, pvy), (pvx + 0.8, pvy), STEEL, 4.0), seg((pvx, pvy), (mx, my), STEEL, 2.6),
                      DashedLine(P3(pvx, pvy), P3(pvx, pvy - Ls), dash_length=0.1).set_stroke(WH, 1.4, 0.6),
                      Circle(radius=0.38).move_to(P3(mx, my)).set_stroke(MAS, 2.8).set_fill(BLOCO, 1),
                      MathTex("m", font_size=34).set_color(MAS).move_to(P3(mx, my)))
        fF = SetaF((mx, my - 0.38), (mx, my - 1.38), FC, w=4.0, ponta=0.26, larg=0.2)
        lF = MathTex("F", font_size=34).set_color(FC).move_to(P3(mx + 0.38, my - 0.8))
        lg_ = txt("GRAVIDADE", 13, FC).move_to(P3(mx + 1.3, my - 1.15))      # final: ao lado da seta (com a massa oscilando, embaixo passaria de y = −3,6)
        q = txt("COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?", 25.5, WH).move_to(P3(0, 3.1))
        sp = selo(-4, -3.2, "PRÓXIMO VÍDEO: PÊNDULOS", TURQ, size=15.5, w=5.2)
        self.gb("Repara: no harmonógrafo não tem mola nenhuma")
        self.wm.set_opacity(0.45)
        self.play(FadeOut(logo), FadeOut(aneis), FadeOut(ins), FadeIn(b), FadeIn(pend), FadeIn(self.wm), run_time=0.5)
        self.remove(logo, aneis, ins)
        print("[q-vazio] S2 tela vazia entre o CTA e o gancho: 0,00 s (o gancho entra no mesmo quadro em que o CTA começa a sair; troca em 0,5 s)")
        self.play(GrowFromPoint(fF, P3(mx, my - 0.38)), FadeIn(lF), FadeIn(lg_), run_time=0.6)
        # §3b (final): a massa no fio oscila (pequena amplitude em torno da vertical, ±25°); F e os rótulos acompanham a massa
        t0s = self.tc()
        ang_t = lambda: math.radians(25) * math.cos(2 * PI * (self.tc() - t0s) / 2.4)
        mpos = lambda: (pvx - Ls * math.sin(ang_t()), pvy - Ls * math.cos(ang_t()))
        pend[1].add_updater(lambda m: m.put_start_and_end_on(P3(pvx, pvy), P3(*mpos())))
        pend[3].add_updater(lambda m: m.move_to(P3(*mpos())))
        pend[4].add_updater(lambda m: m.move_to(P3(*mpos())))
        fF.add_updater(lambda m: m.poe((mpos()[0], mpos()[1] - 0.38), (mpos()[0], mpos()[1] - 1.38)))
        lF.add_updater(lambda m: m.move_to(P3(mpos()[0] + 0.38, mpos()[1] - 0.8)))
        lg_.add_updater(lambda m: m.move_to(P3(mpos()[0] + 1.3, mpos()[1] - 1.15)))
        rel = self.relogio(2 * PI / 2.0)
        self.osc_rel(b, 0.5, rel, 0.0, nome="S2 bloco")
        self.pena(q, ritmo=0.5)
        self.gat("No próximo vídeo, os pêndulos")
        self.play(FadeIn(sp), run_time=0.5)
        self.folga(q, pend, "S2 pergunta × fio", modo="caixa")
        self.folga(lg_, sp, "S2 GRAVIDADE × selo", modo="caixa")
        self.folga(lF, fF, "S2 rótulo F × seta", modo="traco")
        self.wait(1.0)
        self.marca("25_S2_gancho_pendulos")
        self._fecha()
