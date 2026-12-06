"""yt_0078 · Camada Three.js por quadro, tempo simulado e geometria/projeção da espiral 3D (B5-1)."""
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


# ── construtores de specs ortográficos ─────────────────────────────────────────
def o_bancada_a(piso, eq=-4.6, d=0.0, s=0.8, liq="ÓLEO", parede=-7.4, cil=None,
                com_amort=True, amort_slide=0.0, trava=0.0, mola_k=False,
                xfim=None, pist_off=0.45, alpha=1.0, trilho0=None):
    cil = cil or (eq + 1.1, eq + 2.7)
    o = {
        "t": "bancada_a",
        "piso": r4(piso), "eq": r4(eq), "d": r4(d), "s": r4(s),
        "liq": liq, "parede": r4(parede),
        "cil0": r4(cil[0]), "cil1": r4(cil[1]),
        "com_amort": bool(com_amort),
        "pist_off": r4(pist_off),
    }
    if abs(amort_slide) > 1e-4:
        o["amort_slide"] = r4(amort_slide)
    if trava > 0.01:
        o["trava"] = r4(trava, 3)
    if mola_k:
        o["mola_k"] = True
    if xfim is not None:
        o["xfim"] = r4(xfim)
    if trilho0 is not None:
        o["trilho0"] = r4(trilho0)
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o


def o_pistao_zoom(dp=0.0, liq="ÓLEO", x0=-6.6, x1=-2.5, y0=-0.3, y1=1.9, alpha=1.0):
    o = {
        "t": "pistao_zoom",
        "dp": r4(dp), "liq": liq,
        "x0": r4(x0), "x1": r4(x1), "y0": r4(y0), "y1": r4(y1),
    }
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o


def o_balanca(cx=-4.4, y=0.9, span=1.2, alpha=1.0):
    o = {"t": "balanca_taxas", "cx": r4(cx), "y": r4(y), "span": r4(span)}
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o


def o_carro(x0=-6.2, y0=-0.4, dy=0.0, pitch=0.0, yrL=0.0, yrR=0.0, giro=0.0,
            lombadas=(-3.5,), y_estr=-2.0, alpha=1.0, s=1.0, lh=0.24, lw=0.55):
    o = {
        "t": "carro_susp",
        "x0": r4(x0), "y0": r4(y0), "dy": r4(dy), "pitch": r4(pitch, 3),
        "yrL": r4(yrL), "yrR": r4(yrR), "giro": r4(giro, 3),
        "lombadas": [r4(x) for x in lombadas], "y_estr": r4(y_estr),
    }
    if abs(s - 1.0) > 1e-6 or abs(lh - 0.24) > 1e-6 or abs(lw - 0.55) > 1e-6:   # v2 (B4-4): carro em escala s, lombada lh × lw
        o["s"], o["lh"], o["lw"] = r4(s, 4), r4(lh, 4), r4(lw, 4)
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o


def o_motor(ang=0.0, x_alvo=1.5, mx=3.6, my=-0.6, R=0.55, r_crank=0.36, x_cil=0.9, alpha=1.0, esq=False):
    o = {
        "t": "motor_biela",
        "mx": r4(mx), "my": r4(my), "R": r4(R), "r_crank": r4(r_crank),
        "ang": r4(ang, 3), "x_alvo": r4(x_alvo), "x_cil": r4(x_cil),
    }
    if esq:
        o["esq"] = True      # v2 (A1): motor à esquerda, disco violeta, biela até o suporte móvel da mola
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o


# ── Espiral de fase 3D (B5-1) v2: câmera ORTOGRÁFICA, 1 u = 120 px, origem em cruzamento da retícula ──
ESP_FOV = 0.0          # (v1 usava perspectiva fov = 22°; v2 é ortográfica)
ESP_ST = 1.5           # 1 s = 1,5 u  (6 s → 9 u)
ESP_SA = 20.0          # 0,10 m → 2,0 u de amplitude (x0 = 2 u)
ESP_TMID = 0.0         # origem do eixo t em X = 0 (a tela desloca por ox)
ESP_T8 = 6.0           # tempo total mostrado (0 a 6 s)
ESP_OY = 0.0
ESP_OX_LADO = -5.0     # de lado a origem cai em (−5, 0); de frente em (0, 0)
ESP_D_LADO = 40.0      # distância só afasta o plano de recorte (ortográfica: sem efeito na escala)
ESP_D_FRENTE = 40.0


def cam_espiral(azim_deg=0.0, elev_deg=0.0, dist=None, alvo=(0.0, 0.0, 0.0), ox=0.0, oy=0.0):
    """Câmera ORTOGRÁFICA orbitando o eixo vertical Y (x), SEM ROLL (up = (0, 1, 0)).
    azim = 0° → de lado, olhando −Z (X = +t para a direita, Y = +x para cima).
    azim = −90° → de frente, ao longo de +t (Z = +v/ω₀ para a direita, Y = +x para cima).
    ox, oy = deslocamento da imagem em unidades de tela (onde cai a origem do alvo)."""
    dist = ESP_D_LADO if dist is None else dist
    az = math.radians(azim_deg)
    el = math.radians(elev_deg)
    cx = alvo[0] + dist * math.cos(el) * math.sin(az)
    cy = alvo[1] + dist * math.sin(el)
    cz = alvo[2] + dist * math.cos(el) * math.cos(az)
    return {
        "pos": [r4(cx, 5), r4(cy, 5), r4(cz, 5)],
        "alvo": [r4(alvo[0], 5), r4(alvo[1], 5), r4(alvo[2], 5)],
        "ortho": True, "ox": r4(ox, 5), "oy": r4(oy, 5),
    }


def esp_pt3(t, x, vw, oy=ESP_OY):
    return np.array([(t - ESP_TMID) * ESP_ST, x * ESP_SA + oy, vw * ESP_SA], dtype=float)


def proj_esp(p3d, cam, W=1920, H=1080):
    """Projeção ortográfica exata (mesma conta de THREE.OrthographicCamera com left/right deslocados).
    Retorna (x_u, y_u) em unidades do Manim e (x_px, y_px) em pixels."""
    e = np.array(cam["pos"], dtype=float)
    a = np.array(cam["alvo"], dtype=float)
    z = (e - a)
    z /= np.linalg.norm(z)
    xv = np.cross([0.0, 1.0, 0.0], z)
    xv /= np.linalg.norm(xv)
    yv = np.cross(z, xv)
    d = np.asarray(p3d, dtype=float) - e
    xu = float(np.dot(d, xv)) + cam.get("ox", 0.0)
    yu = float(np.dot(d, yv)) + cam.get("oy", 0.0)
    # a câmera está em e; o alvo projeta em (0,0) + (ox, oy): corrige o termo de posição ao longo de xv/yv
    d0 = a - e
    xu -= float(np.dot(d0, xv))
    yu -= float(np.dot(d0, yv))
    xpx = (xu / 8.0 + 1.0) * 0.5 * W
    ypx = (1.0 - yu / 4.5) * 0.5 * H
    return (xu, yu), (xpx, ypx)
