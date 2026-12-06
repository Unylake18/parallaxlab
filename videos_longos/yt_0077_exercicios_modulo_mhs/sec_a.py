r"""yt_0077 · PA = A1 bem-vindos · H2 a receita (alvos 02, 03)."""
from k77x import *  # noqa: F401,F403
from k77 import _base_y

REC = [("‹QUEM FAZ O PAPEL DO ›«K|k»‹ E DO ›«M|m»‹?›", r"«V|\omega^2»=‹(RESTAURAÇÃO POR UNIDADE DE DESVIO) ÷ (INÉRCIA)›"),
       ("‹BANCADA OU LARGADA?›", r"‹O SISTEMA DÁ O ›«V|\omega»;\ ‹ A LARGADA DÁ O ›«X|A»‹ E O ›«P|\varphi»"),
       ("‹ENERGIA RESPONDE “QUANTO”›", "‹O CÍRCULO RESPONDE “QUANDO”›"),
       ("‹CONFERE›", "‹UNIDADE · CASO-LIMITE · OUTRO CAMINHO›")]


def receita():
    card = caixa(-6.6, -2.6, 6.6, 2.4, GEO, 1.4, PANEL, 0.92, 0.15)
    lins = []
    for i, (a, b) in enumerate(REC):
        y = 1.75 - 1.15 * i
        bola = VGroup(Circle(radius=0.3).set_stroke(TURQ, 2.4).set_fill(CARD, 1).move_to(P3(-5.9, y)), T(-5.9, y, str(i + 1), TURQ, 18, "center"))
        la = poe_em(lin_m(a, 21 / 0.78, caneta=False), -5.35, y + 0.1)
        lb = poe_em(lin_m(b, 19 / 0.9, caneta=False), -5.35, y - 0.37)
        lins.append((bola, la, lb))
    return card, lins


class PA(Exe):
    CANTO = False

    def corpo(self):
        # ── A1 ───────────────────────────────────────────────────────────────────────────────────────────
        self.an("A1")
        self.remove(self.wm)
        lg = self.logo(4.4)
        lg.move_to(P3(0, 2.4 + lg.height / 2))
        bv = T(0, 1.4, "BEM-VINDOS AO PARALLAX LAB", WH, 22, "center")
        self.play(FadeIn(lg), run_time=0.3)
        self.play(cr(bv, 0.35), run_time=1.7)
        self.b()
        ep = T(0, 1.6, "FÍSICA II · EP. 05", TURQ, 18, "center")
        tt = T(0, 0.85, "EXERCÍCIOS DO MÓDULO: MOVIMENTO HARMÔNICO SIMPLES", WH, 36, "center")
        nv = T(0, 0.0, "NESTE VÍDEO:", DIM, 18, "center")
        self.play(FadeOut(bv), run_time=0.3)
        self.remove(bv)
        self.pena(pend_txt(ep), pend_txt(tt), ritmo=0.35)
        self.pena(pend_txt(nv), ritmo=0.5)
        et = [["EQUAÇÃO", "BARCO", "ATRITO", "ESFERA QUE SOLTA", "COLISÃO", "MOLAS"],
              ["DENSÍMETRO", "ENERGIA E FASE", "DUAS PARTÍCULAS", "PÊNDULOS", "PEQUENAS OSCILAÇÕES", "SUPERPOSIÇÃO"]]
        cxs, txs = [], []
        for j, fila in enumerate(et):
            for i, e in enumerate(fila):
                x, y = -6.25 + 2.5 * i, -0.9 - 1.0 * j
                cxs.append(caixa(x - 1.18, y - 0.3, x + 1.18, y + 0.3, GEO, 1.2))
                t = T(x, y, e, WH, 12.5, "center")
                if t.width > 2.2:
                    t.scale(2.2 / t.width)
                t.shift(UP * (y - 0.5 * txt('H', t._sz, bold=True).height * t.width / t._w0 - _base_y(t)))      # versal centrada na caixa
                txs.append(t)
        fr = ["uma equação pronta", "pegando um barco", "atrito uma esfera", "uma esfera que sai", "colisão molas", "molas um densímetro", "um densímetro energia", "energia e fase",
              "duas partículas", "pêndulos e pequenas", "pequenas oscilações e", "termina somando"]
        # as etiquetas acendem uma a uma no gatilho 2
        self.b()
        for k, (c, t) in enumerate(zip(cxs, txs)):
            if k:
                self.gat(fr[k])
            self.play(FadeIn(c), cr(t, 0.3), run_time=max(0.5, min(1.0, caneta(t.copy(), ritmo=0.3).tot)))
        self.b()
        st = S(-7.3, -2.9, 14.4, 0, GEO, 1.6, 0.3)
        self.play(NasceS(st, run_time=2.5))
        self.marca("02_A1_bem_vindos")
        # ── H2 ───────────────────────────────────────────────────────────────────────────────────────────
        self._fecha(antes=0.6)
        card, lins = receita()
        sai = self.snap()
        self.wm.set_opacity(0.45)
        self.h2 = self._canto(txt("A RECEITA", 20.5, color=WH, bold=True), 3.75)
        self.play(*[FadeOut(m) for m in sai], FadeIn(self.wm), FadeIn(self.h1), FadeIn(self.h2), FadeIn(card), run_time=0.6)
        self.remove(*sai)
        self.an("H2")
        for bola, la, lb in lins:
            self.b()
            self.play(FadeIn(bola), run_time=0.4)
            self.pena(pend_txt(la), ritmo=0.6)
            self.pena(pend_txt(lb), ritmo=0.6)
        self.marca("03_H2_receita")
        self.encerra()
