from p90 import *
from sec_b2 import MotDuas, VFB
class F:
    lote="X"; _aid="B2-2"; t=0; log_din=[]; _din_q={}; _em_play=False
    def __init__(s): s.T=0.0
    def tc(s): return s.T
c = F()
rel = Relogio(c, t=0.0).liga()
mot = MotDuas(0.9)
cs = Cadeia(c, ESTREITO, mot, rel, y0=1.5)
pts = Pontos(c, cs, VFB, ntrens=mot.n, auto=(0.15, 0.0), nome="B2-2")
for T in (0.0, 1.0, 3.0, 6.0):
    c.T = T; cs.atualiza(); pts.atualiza()
    print(T, [(round(d.get_center()[0],2), round(d.get_fill_opacity(),2)) for d in pts.cianos[:3]], [(round(a["x"],2), a["vivo"]) for a in pts.ambs])
