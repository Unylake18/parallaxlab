p='sec_a.py'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert a in s, a[:70]
    s=s.replace(a,b,1)
rep('card = RoundedRectangle(corner_radius=0.15, width=8.8, height=4.1).set_stroke(GEO, 1.8).set_fill(CARD, 0.96).move_to(P3(0.0, 0.55))','card = RoundedRectangle(corner_radius=0.15, width=8.8, height=4.4).set_stroke(GEO, 1.8).set_fill(CARD, 0.96).move_to(P3(0.0, 0.4))')
rep('vb, cv = violao_traco(-3.55, -1.12, s=0.26, cor=WH, w=1.8)','vb, cv = violao_traco(-3.55, -1.15, s=0.26, cor=WH, w=1.8)')
rep('''        self.titulo(TITULOS["A1"], rt=0.6)

        def bancada_modo''','''        def bancada_modo''')
rep('''        # Gatilho 1 (A.2): em fase, ω₁ = 4,0 rad/s
        self.b()
        mf, bF, sF = bancada_modo(1.0, 1, W1T, "A1 modo em fase (1, 1)")
        self.play(bF.al.animate.set_value(1.0), run_time=0.7)
        mf.solta(ExatoT1(6.0, 0.0, "A1 modo em fase 6 cm, ω = 4,0"))
        self.pena(*bF.rots, ritmo=0.35)''','''        # a bancada em fase entra junto com o cabeçalho e já balança (a tela não fica vazia depois do título)
        mf, bF, sF = bancada_modo(1.0, 1, W1T, "A1 modo em fase (1, 1)")
        mf.solta(ExatoT1(6.0, 0.0, "A1 modo em fase 6 cm, ω = 4,0"))
        self.titulo(TITULOS["A1"], rt=0.6, extra=(bF.al.animate(run_time=0.8).set_value(1.0),))
        self.pena(*bF.rots, ritmo=0.35)
        tF = tx("AS DUAS PARA O MESMO LADO: A MOLA DO MEIO NEM TRABALHA", 3.6, 1.75, size=19, cor=WH, minimo=17.0)
        tF._coluna = False
        self.pena(tF, ritmo=0.5)

        # Gatilho 1 (A.2): em fase, ω₁ = 4,0 rad/s
        self.b()''')
rep('''        mo.solta(ExatoT1(0.0, 6.0, "A1 modo em oposição 6 cm, ω = 8,0"))
        self.pena(*bO.rots, ritmo=0.35)''','''        mo.solta(ExatoT1(0.0, 6.0, "A1 modo em oposição 6 cm, ω = 8,0"))
        self.pena(*bO.rots, ritmo=0.35)
        tO = tx("SENTIDOS OPOSTOS: A MOLA DO MEIO É ESTICADA DOS DOIS LADOS", 3.6, -1.55, size=19, cor=WH, minimo=17.0)
        tO._coluna = False
        self.pena(tO, ritmo=0.5)''')
open(p,'w',encoding='utf-8').write(s)
