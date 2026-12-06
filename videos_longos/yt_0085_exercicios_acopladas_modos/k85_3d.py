"""yt_0085 · Camada Three.js por quadro, tempo simulado, specs dos aparatos do EP. 13."""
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


# ── construtores de specs ortográficos (yt_0085; unidades do Manim) ───────────
def _al(o, alpha):
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o


def _esc(o, esc, ox, oy):
    if abs(esc - 1) > 1e-6:
        o["esc"], o["ox"], o["oy"] = r4(esc), r4(ox), r4(oy)
    return o


def o_bancada3(piso, x0, x1, eq1, eq2, d1=0.0, d2=0.0, s=0.8, fraca=False, hpar=None, esc=1.0, ox=0.0, oy=0.0, alpha=1.0, idx="B"):
    """Bancada parede–k–m–κ–m–k–parede (faces das paredes em x0 e x1)."""
    b1, b2 = eq1 + d1, eq2 + d2
    y = piso + s / 2
    R = 0.13                                   # v2: kit único de mola (8 voltas, raio 0,13 u)
    o = {"t": "linha", "id": idx, "piso": r4(piso), "tr": [r4(x0 - 0.18), r4(x1 + 0.18)],
         "paredes": [[r4(x0), -1, r4(hpar or 1.6 * s)], [r4(x1), 1, r4(hpar or 1.6 * s)]],
         "blocos": [[r4(b1), r4(s), False], [r4(b2), r4(s), False]],
         "molas": [[r4(x0), r4(b1 - s / 2), "aco", 8, r4(R), 0.022, r4(y)],
                   [r4(b1 + s / 2), r4(b2 - s / 2), "k", 8, r4(R), 0.012 if fraca else 0.022, r4(y)],
                   [r4(b2 + s / 2), r4(x1), "aco", 8, r4(R), 0.022, r4(y)]]}
    return _al(_esc(o, esc, ox, oy), alpha)


def o_carro_parede(piso, parede, xb, xfim, s=0.8, alpha=1.0, idx="C"):
    y = piso + s / 2 + 0.1
    o = {"t": "linha", "id": idx, "piso": r4(piso), "tr": [r4(parede - 0.18), r4(xfim)], "trilho_ar": True,
         "paredes": [[r4(parede), -1, r4(1.5 * s)]], "blocos": [[r4(xb), r4(s), True]],
         "molas": [[r4(parede), r4(xb - s / 2), "aco", 8, 0.13, 0.022, r4(y)]]}
    return _al(o, alpha)


def o_par(piso, xa, xb, x0, x1, s=0.8, alpha=1.0, idx="P"):
    y = piso + s / 2 + 0.1
    o = {"t": "linha", "id": idx, "piso": r4(piso), "tr": [r4(x0), r4(x1)], "trilho_ar": True,
         "blocos": [[r4(xa), r4(s), True], [r4(xb), r4(s), True]],
         "molas": [[r4(xa + s / 2), r4(xb - s / 2), "aco", 8, 0.13, 0.022, r4(y)]]}
    return _al(o, alpha)


def o_pend(ty, piv, Ls, dxs, r=0.25, mola="k", t0=None, t1=None, esc=1.0, ox=0.0, oy=0.0, alpha=1.0, idx="PD"):
    o = {"t": "pendulos", "id": idx, "ty": r4(ty), "piv": [r4(v) for v in piv], "L": [r4(v) for v in Ls],
         "dx": [r4(v, 4) for v in dxs], "r": r4(r), "mola": mola}
    if t0 is not None:
        o["t0"], o["t1"] = r4(t0), r4(t1)
    return _al(_esc(o, esc, ox, oy), alpha)


def o_pend_bola(ty, px_, L_, dx):
    """centro da bola (mesma conta do cena.html)."""
    dx = max(-0.95 * L_, min(0.95 * L_, dx))
    return px_ + dx, ty - math.sqrt(L_ * L_ - dx * dx)


def o_pendur(ty, x, y1, y2, s=0.5, t0=None, t1=None, esp=8, rm=0.13, esc=1.0, ox=0.0, oy=0.0, alpha=1.0, idx="PZ"):
    o = {"t": "penduradas", "id": idx, "ty": r4(ty), "x": r4(x), "y1": r4(y1, 4), "y2": r4(y2, 4), "s": r4(s), "esp": int(esp), "rm": r4(rm)}
    if t0 is not None:
        o["t0"], o["t1"] = r4(t0), r4(t1)
    return _al(_esc(o, esc, ox, oy), alpha)


def o_contas(x0, x1, y, ys, r=0.13, realce=-1, paredes=True, hp=0.8, fio=0.018, alpha=1.0, idx="K"):
    o = {"t": "contas", "id": idx, "x0": r4(x0), "x1": r4(x1), "y": r4(y), "ys": [r4(v, 4) for v in ys], "r": r4(r),
         "realce": int(realce), "paredes": bool(paredes), "hp": r4(hp), "fio": r4(fio, 4)}
    return _al(o, alpha)


def contas_x(x0, x1, N):
    return [x0 + (j + 1) * (x1 - x0) / (N + 1) for j in range(N)]


def o_piano(x0, x1, y, ys, h=0.55, alpha=1.0, idx="PN"):
    return _al({"t": "piano", "id": idx, "x0": r4(x0), "x1": r4(x1), "y": r4(y), "ys": [r4(v, 4) for v in ys], "h": r4(h)}, alpha)


def o_mol(at, lig, esp=8, rm=0.1, fio=0.018, alpha=1.0, idx="M"):
    return _al({"t": "molecula", "id": idx, "at": [[r4(a, 4), r4(b, 4), r4(c)] for a, b, c in at], "lig": [list(l) for l in lig],
                "esp": int(esp), "rm": r4(rm), "fio": r4(fio, 4)}, alpha)


def o_martelo(px_, py_, ang, s=1.0, feltro=False, alpha=1.0, idx="H"):
    o = {"t": "martelo", "id": idx, "px": r4(px_), "py": r4(py_), "ang": r4(ang, 4), "s": r4(s)}
    if feltro:
        o["feltro"] = True
    return _al(o, alpha)
