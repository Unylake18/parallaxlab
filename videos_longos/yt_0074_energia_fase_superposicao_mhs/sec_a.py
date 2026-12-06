"""yt_0074 · PA = A1 bem-vindos e título · R1 como você viu no ensino médio (alvos 02, 03)."""
from k74 import *  # noqa: F401,F403
from k74 import _base_y  # noqa: F401


def centra(m, x, yb):
    m.shift(RIGHT * (x - m.get_center()[0]) + UP * (yb - _base_y(m)))
    return m


class PA(Base):
    CANTO = False

    def corpo(self):
        # ── A1 · bem-vindos ──────────────────────────────────────────────────────────────────────────────
        self.an("A1")
        self.play(FadeOut(self.wm), run_time=0.3)
        self.remove(self.wm)
        lg = self.logo(4.0)
        lg.move_to(P3(0, 2.2 + lg.height / 2))
        bv = txt("BEM-VINDOS AO PARALLAX LAB", 17.3, WH).move_to(P3(0, 1.35))
        self.play(FadeIn(lg), run_time=0.6)
        self.pena(bv, ritmo=0.5)
        self.gat("mais um episódio da nossa Física Dois")
        ep = txt("FÍSICA II · EP. 02", 17.3, TURQ).move_to(P3(0, 1.35))
        self.play(FadeOut(bv), run_time=0.3)
        self.remove(bv)
        self.pena(ep, ritmo=0.5)
        self.gb("energia, fase e superposição de MHS")
        tt = txt("ENERGIA, FASE E SUPERPOSIÇÃO DE MHS", 34.6, WH).move_to(P3(0, 0.55))
        self.pena(tt, ritmo=0.45)
        nv = txt("NESTE VÍDEO: O CÍRCULO POR TRÁS DO MHS", 17.3, DIM).move_to(P3(0, -0.15))
        self.pena(nv, ritmo=0.5)
        self.gb("quando uma força puxa de volta na proporção do afastamento")
        rt = centra(Fm([("a", ACC), ("=-", WH), (r"\omega^2", VEL), ("x", X), (r"\quad\Rightarrow\quad", WH), ("x", X), ("=", WH), ("A", X), (r"\cos(", WH), (r"\omega", VEL),
                        ("t+", WH), (r"\phi", ANG), (")", WH)], size=40.8), 0, -1.6)
        self.pena(rt)
        self.wait(1.0)
        self.marca("02_A1_bem_vindos")
        # ── R1 · como você viu no ensino médio ───────────────────────────────────────────────────────────
        self._fecha(antes=0.6)
        self.play(*[FadeOut(m) for m in (lg, ep, tt, nv, rt)], run_time=0.4)
        self.remove(lg, ep, tt, nv, rt)
        self.an("R1")
        self.wm.set_opacity(0.45)
        self.add(self.h1, self.wm)
        self.play(FadeIn(self.h1), FadeIn(self.wm), run_time=0.3)
        self.titulo("O QUE VOCÊ JÁ SABE", rt=0.3)
        card = RoundedRectangle(corner_radius=0.15, width=8.4, height=5.8).set_stroke(GEO, 2.8).set_fill(CARD, 0.96).move_to(P3(-5.6 + 4.2, -2.75 + 2.9))
        sem = selo(-4.05, 2.68, "ENSINO MÉDIO", GEO, size=13, w=2.6)
        ctt = txt("COMO VOCÊ VIU NO ENSINO MÉDIO", 19, WH).move_to(P3(-1.4, 1.95))
        self.play(DrawBorderThenFill(card), FadeIn(sem), run_time=0.7)
        self.pena(ctt, ritmo=0.5)
        self.gb("A energia cinética, massa vezes velocidade ao quadrado sobre dois")
        r1 = centra(Fm([("E_c", CYA), ("=", WH), ("m", MAS), (r"\,v^2", VEL), ("/2", WH)], size=48), -1.4, 0.95)
        self.pena(r1)
        self.gb("a energia elástica, a constante da mola vezes a deformação")
        r2 = centra(Fm([("E_{el}", MAG), ("=", WH), ("k", KM), (r"\,x^2", X), ("/2", WH)], size=48), -1.4, -0.05)
        self.pena(r2)
        self.gb("a energia mecânica fica constante")
        r3 = centra(linha([("E_m", WH), ("=", WH), ("k", KM), (r"\,A^2", X), ("/2=", WH), ("@CONSTANTE", WH)], size=48, tsize=26), -1.4, -1.05)
        self.pena(r3)
        self.gb("o MHS é a projeção de um movimento circular uniforme")
        r4 = txt("MHS = PROJEÇÃO DO MCU", 24.2, WH).move_to(P3(-1.4, -1.95))
        self.pena(r4, ritmo=0.6)
        self.gb("hoje a gente vai deduzir as três últimas")
        ses = selo(5.2, 0.25, "ENSINO SUPERIOR", TURQ, size=13.8, w=3.3)
        dq = txt("DE ONDE ISSO VEM?", 22.5, WH).move_to(P3(5.2, -0.55))
        self.play(FadeIn(ses), run_time=0.4)
        self.pena(dq, ritmo=0.5)
        self.wait(1.0)
        self.marca("03_R1_ensino_medio")
        # o cartão encolhe para o canto e some antes do B1-1
        self.ate_t(self.alvo / FPS - 2.2)
        cg = VGroup(card, sem, ctt, r1, r2, r3, r4)
        self.play(FadeOut(ses), FadeOut(dq), cg.animate.scale(0.45).move_to(P3(6.0, 2.6)), run_time=1.0)
        self.wait(0.4)
        self._fecha(antes=0.4)
        self.limpa(rt=0.4)
