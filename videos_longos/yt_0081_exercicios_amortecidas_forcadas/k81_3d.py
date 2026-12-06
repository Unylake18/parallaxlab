"""yt_0081 · Camada Three.js por quadro, tempo simulado, specs dos aparatos e specs dos aparatos do EP. 09."""
import hashlib
import json
import math
import os
from pathlib import Path

import numpy as np
from PIL import Image as _PILImage
from manim import ORIGIN, RESAMPLING_ALGORITHMS, ImageMobject, config

AQUI = Path(__file__).resolve().parent
FPS = int(os.environ.get("FPS_RENDER", "15"))
STILL = float(os.environ["STILL"]) if os.environ.get("STILL") else None
PED = {}
Q3D = AQUI / "threejs" / "q"
VERSAO_3D = hashlib.sha1((AQUI / "threejs" / "cena.html").read_bytes()).hexdigest()[:12]


def r4(v, n=4):
    return round(float(v), n)


def _res():
    return f"{config.pixel_width}x{config.pixel_height}"


def despeja_pedidos(lote):
    d = AQUI / "threejs" / "ped"
    d.mkdir(parents=True, exist_ok=True)
    f = d / f"{os.environ.get('PED_TAG', lote)}_{_res()}.json"
    ant = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    ant = {k: v for k, v in ant.items() if not (Q3D / _res() / f"{k}.png").exists()}
    ant.update({k: v for k, v in PED.items() if not (Q3D / _res() / f"{k}.png").exists()})
    f.write_text(json.dumps(ant), encoding="utf-8")
    return len(ant)


class Camada3D(ImageMobject):
    """PNG transparente do Three.js (ortográfica ou perspectiva) atrás dos vetores do Manim."""

    def __init__(self, cena):
        Wp, Hp = config.pixel_width, config.pixel_height
        self._vazio = np.zeros((Hp, Wp, 4), dtype=np.uint8)
        super().__init__(self._vazio.copy())
        self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
        self.set_width(16).move_to(ORIGIN).set_z_index(-20)
        self.cena, self._k = cena, None
        self.add_updater(lambda m: m.atualiza())

    def atualiza(self, forca=False):
        c = self.cena
        q = round(c.clk.get_value() * FPS)
        if STILL is not None and not forca and q / FPS < STILL - 0.25:
            return self
        objs = []
        for f in c.ap3d:
            objs += f()
        js = json.dumps({"objs": objs}, sort_keys=True, separators=(",", ":"))
        k = hashlib.sha1((VERSAO_3D + js).encode()).hexdigest()[:16] if objs else "vazio"
        for o in objs:
            if o.get("t") == "espiral3d" and hasattr(c, "esp_log") and (not c.esp_log or c.esp_log[-1][0] != q):
                c.esp_log.append((q, {kk: vv for kk, vv in o.items() if kk not in ("tubos", "fantasma_pts")}))
        if c.quadros3d and c.quadros3d[-1][0] == q:
            c.quadros3d[-1] = (q, k)
        else:
            c.quadros3d.append((q, k))
        if k == self._k:
            return self
        self._k = k
        if not objs:
            self.pixel_array = self._vazio.copy()
            return self
        f = Q3D / _res() / f"{k}.png"
        if f.exists():
            self.pixel_array = np.asarray(_PILImage.open(f).convert("RGBA")).copy()
        else:
            PED[k] = json.loads(js)
            self.pixel_array = self._vazio.copy()
        return self


class TempoSim:
    """τ(t) por segmentos no relógio do lote (permite pausa, câmera lenta e congelamento exato)."""

    def __init__(self, cena, t0=None, taxa=1.0):
        self.c = cena
        t0 = cena.tc() if t0 is None else t0
        self.segs = [(t0, 0.0, taxa, math.inf)]

    def em(self, t):
        sel = self.segs[0]
        for sg in self.segs:
            if sg[0] <= t + 1e-9:
                sel = sg
        ta, tau_a, rate, lim = sel
        if t <= ta:
            return tau_a
        return min(lim, tau_a + rate * (t - ta))

    def __call__(self):
        return self.em(self.c.clk.get_value())

    def muda(self, taxa, ate_tau=math.inf, t=None):
        t = self.c.tc() if t is None else t
        self.segs = [sg for sg in self.segs if sg[0] < t - 1e-9]
        tau = self.em(t) if self.segs else 0.0
        self.segs.append((t, tau, taxa, ate_tau))
        return tau


# ── construtores de specs ortográficos (yt_0081) ───────────────────────────────
def _al(o, alpha):
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o


def o_banc(piso, eq, d=0.0, s=1.0, parede=-7.0, xfim=None, amort=None, liq="ÓLEO", liq_op=0.35, hach=True,
           esc=1.0, ox=0.0, oy=0.0, alpha=1.0, pist_off=0.5, hpar=None, rmola=0.28, espiras=9, fio=0.034):
    """Bancada horizontal (parede, trilho, mola de aço, bloco com aresta rosa); amort = (cil0, cil1) põe o amortecedor
    (haste, pistão, cilindro de vidro, líquido na cor e opacidade dadas; liq_op = 0 → sem cor)."""
    o = {"t": "bancada_a", "piso": r4(piso), "eq": r4(eq), "d": r4(d), "s": r4(s), "parede": r4(parede),
         "com_amort": amort is not None, "pist_off": r4(pist_off), "rmola": r4(rmola), "espiras": int(espiras), "fio": r4(fio, 4), "lead": 0.25}
    if xfim is not None:
        o["xfim"] = r4(xfim)
    if amort is not None:
        o["cil0"], o["cil1"], o["liq"], o["liq_op"] = r4(amort[0]), r4(amort[1]), liq, r4(liq_op, 3)
    if hach:
        o["hach"] = True
    if hpar is not None:
        o["hpar"] = r4(hpar)
    if abs(esc - 1) > 1e-6:
        o["esc"], o["ox"], o["oy"] = r4(esc), r4(ox), r4(oy)
    return _al(o, alpha)


def o_diap(cx, base, s=1.0, boca=1, clipe=False, a=0.0, alpha=1.0):
    o = {"t": "diapasao", "cx": r4(cx), "base": r4(base), "s": r4(s), "boca": int(boca), "a": r4(a, 4)}
    if clipe:
        o["clipe"] = True
    return _al(o, alpha)


def o_martelo(px, py, ang, s=1.0, alpha=1.0):
    return _al({"t": "martelo", "px": r4(px), "py": r4(py), "ang": r4(ang, 4), "s": r4(s)}, alpha)


def o_recip(zc, cx=-2.0, alpha=1.0):
    return _al({"t": "recipiente", "cx": r4(cx), "teto": 3.0, "x0": r4(cx - 2), "x1": r4(cx + 2), "y0": -2.0, "y1": 1.0,
                "tx0": r4(cx - 2), "tx1": r4(cx + 2), "zc": r4(zc, 4), "aresta": 1.0}, alpha)


def o_mao(hy, my, hx=-6.0, alpha=1.0):
    return _al({"t": "mao", "hx": r4(hx), "hy": r4(hy, 4), "my": r4(my, 4)}, alpha)


def o_gota(x, y, r=0.16, alpha=1.0):
    return _al({"t": "gota", "x": r4(x, 4), "y": r4(y, 4), "r": r4(r)}, alpha)


def o_predio(blocos, alpha=1.0):
    return _al({"t": "predio", "blocos": [[r4(v) for v in b] for b in blocos]}, alpha)


def o_pend(th1, th2, alpha=1.0):
    return _al({"t": "pendulos", "th1": r4(th1, 4), "th2": r4(th2, 4), "xs": [-2.0, 2.0], "py": 2.0, "L": 3.0, "r": 0.35, "lm": 1.6}, alpha)
