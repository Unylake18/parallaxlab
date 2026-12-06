"""yt_0080 · Camada Three.js por quadro, tempo simulado, specs dos aparatos e projeção da taça (B5-2)."""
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
                xfim=None, pist_off=0.45, alpha=1.0, trilho0=None, amort_op=1.0, liq_op=None):
    cil = cil or (eq + 1.1, eq + 2.7)
    o = {
        "t": "bancada_a",
        "piso": r4(piso), "eq": r4(eq), "d": r4(d), "s": r4(s),
        "liq": liq, "parede": r4(parede),
        "cil0": r4(cil[0]), "cil1": r4(cil[1]),
        "com_amort": bool(com_amort),
        "pist_off": r4(pist_off),
    }
    if amort_op < 0.999:
        o["amort_op"] = r4(amort_op, 3)
    if liq_op is not None:
        o["liq_op"] = r4(liq_op, 3)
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


# ═══════════════════════════════ yt_0080 ═══════════════════════════════════════
# Bancada padrão (proposta §5 / handoff §4): 1 u = 12 cm; suporte com face direita em −7,4 (curso ±0,17 u);
# motor de jugo escocês sob o suporte em (−7,49, piso − 0,85); bloco 0,8 u com equilíbrio em −5;
# haste até o pistão em −1,5; cilindro de −3 a 0, preso ao chão.
EQ_B = -5.0
SUP_X = -7.15     # v2: bancada 0,25 u para a direita (o disco do motor entra na borda); equilíbrio do bloco continua em −5
RP = 2.0 / 12.0     # curso D = 2 cm = 0,1667 u
CIL_B = (-3.0, 0.0)


LIQ_OP = {"ÁGUA": 0.35, "AR": 0.22}


def o_bancada_f(piso, d=0.0, ds=0.0, amort_op=1.0, com_amort=True, alpha=1.0, motor=True, liq="ÁGUA"):
    """Bancada forçada (yt_0080): d = deslocamento do bloco (u), ds = deslocamento do suporte (u);
    líquido na cor do meio: ÁGUA #6EC6FF a 35 %, AR #C9D6E3 a 22 %."""
    return o_bancada_a(piso, eq=EQ_B, d=d, s=0.8, liq=liq, parede=SUP_X + ds, cil=CIL_B,
                       com_amort=com_amort, pist_off=1.5, alpha=alpha, trilho0=(-7.3 if motor else None),
                       amort_op=amort_op, liq_op=LIQ_OP.get(liq, 0.35))


def o_motor_jugo(piso, ang, alpha=1.0, cx=SUP_X - 0.09, rp=RP):
    o = {"t": "motor_jugo", "piso": r4(piso), "ang": r4(ang, 4), "cx": r4(cx), "rp": r4(rp)}
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o


def o_maquina(cx=-4.5, cy=-0.5, dx=0.0, dy=0.0, rz=0.0, ang=0.0, alpha=1.0):
    o = {"t": "maquina", "cx": r4(cx), "cy": r4(cy), "dx": r4(dx), "dy": r4(dy), "rz": r4(rz, 4), "ang": r4(ang % (2 * math.pi), 3)}
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o


def o_balanco(px=5.0, py=1.6, L=2.0, th=0.0, mao=0.0, alpha=1.0):
    o = {"t": "balanco", "px": r4(px), "py": r4(py), "L": r4(L), "th": r4(th, 4), "mao": r4(mao, 3)}
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o


def o_icone(k, cx, cy, fase=0.0, vib=0.0, alpha=1.0, **extra):
    o = {"t": "icone", "k": k, "cx": r4(cx), "cy": r4(cy), "fase": r4(fase % (2 * math.pi), 3), "vib": r4(vib, 3)}
    o.update({kk: (r4(v, 3) if isinstance(v, float) else v) for kk, v in extra.items()})
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o


# ── taça (perspectiva): câmera orbitando o eixo Y da taça ──────────────────────
TACA_Y_BORDA = 4.45
TACA_R = 1.27
TACA_ALVO = (0.0, 2.3, 0.0)
TACA_DIST = 19.0
TACA_FOV = 25.0
TACA_SX, TACA_SY = -3.0 * 120, -0.35 * 120    # deslocamento da imagem (px a 1080p; +x direita, +y para baixo)


def cam_taca(elev_deg):
    """elev = 90° → de cima (eixo da taça na direção do olhar); 35° → inclinada. Sem roll."""
    el = math.radians(elev_deg)
    ax, ay, az = TACA_ALVO
    alvo = (ax, ay + (TACA_Y_BORDA - ay) * max(0.0, (elev_deg - 35.0) / 55.0), az)   # de cima mira a borda
    pos = (alvo[0], alvo[1] + TACA_DIST * math.sin(el), alvo[2] + TACA_DIST * math.cos(el))
    up = (0.0, 0.0, -1.0) if elev_deg > 89.9 else (0.0, 1.0, 0.0)
    return {"pos": [r4(v, 5) for v in pos], "alvo": [r4(v, 5) for v in alvo], "up": list(up), "fov": TACA_FOV,
            "sx_px": TACA_SX, "sy_px": TACA_SY}


def o_taca(elev_deg, k=0.0, trinca=0.0, alpha=1.0):
    o = {"t": "taca", "cam": cam_taca(elev_deg), "k": r4(k, 4)}
    if trinca > 0.001:
        o["trinca"] = r4(trinca, 3)
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o


def taca_pt(phi, y, k):
    import bisect
    P = [(0.0, 0.0), (0.92, 0.0), (0.94, 0.03), (0.9, 0.07), (0.5, 0.11), (0.14, 0.22), (0.07, 0.45),
         (0.06, 1.2), (0.065, 1.85), (0.12, 2.02), (0.45, 2.2), (0.9, 2.55), (1.2, 3.0), (1.33, 3.5), (1.34, 3.95), (1.3, 4.3), (1.27, 4.45)]
    ys = [p[1] for p in P]
    i = max(1, min(len(P) - 1, bisect.bisect_left(ys, y)))
    u = (y - P[i - 1][1]) / max(1e-6, P[i][1] - P[i - 1][1])
    r = P[i - 1][0] + u * (P[i][0] - P[i - 1][0])
    s = 0.0 if y <= 1.95 else ((y - 1.95) / (4.45 - 1.95)) ** 2
    r *= 1 + k * s * math.cos(2 * phi)
    return np.array([r * math.cos(phi), y, r * math.sin(phi)])


def proj_taca(p3, cam, W=1920, H=1080):
    """Mesma conta da THREE.PerspectiveCamera com setViewOffset. Retorna ((x_u, y_u), (x_px, y_px))."""
    e = np.array(cam["pos"], float)
    a = np.array(cam["alvo"], float)
    up = np.array(cam["up"], float)
    z = e - a
    z /= np.linalg.norm(z)
    xv = np.cross(up, z)
    xv /= np.linalg.norm(xv)
    yv = np.cross(z, xv)
    d = np.asarray(p3, float) - e
    xc, yc, zc = float(d @ xv), float(d @ yv), float(d @ z)
    th = math.tan(math.radians(cam["fov"]) / 2)
    nx = (xc / -zc) / (th * W / H)
    ny = (yc / -zc) / th
    xpx = (nx + 1) / 2 * W + cam["sx_px"] * W / 1920
    ypx = (1 - ny) / 2 * H + cam["sy_px"] * H / 1080
    return ((xpx * 1920 / W - 960) / 120, (540 - ypx * 1080 / H) / 120), (xpx, ypx)


# ═══════════════════════════════ yt_0080 · cordilheira ⟨P⟩(ω, b) ═══════════════════════════════
C_M, C_K, C_F0, C_PTOP = 0.50, 20.0, 0.40, 0.25
C_W0 = math.sqrt(C_K / C_M)
# três paradas da câmera (alvos 21–23): (az, el, cx, cy, s, topo)
VISTA = {
    "frente": (0.0, math.radians(20.0), -3.6, -2.9, 1.0, 0.0),
    "lado": (math.pi / 2, math.radians(17.0), -6.3, -2.4, 1.15, 0.0),
    "cima": (0.0, math.pi / 2 - 1e-6, -3.6, -2.6, 1.0, 1.0),
}


def c_pm(w, b):
    a = C_F0 / math.sqrt((C_K - C_M * w * w) ** 2 + (b * w) ** 2)
    return 0.5 * b * w * w * a * a


def c_mundo(wr, b):
    return ((wr - 1) * 7.5, min(c_pm(wr * C_W0, b), C_PTOP) / C_PTOP * 3, (b - 0.10) / 1.9 * 4)


def c_wpm(b):
    r = math.sqrt(b * b + 4 * C_M * C_K)
    return (-b + r) / (2 * C_M), (b + r) / (2 * C_M)


def proj_cord(X, Y, Z, cam):
    """Mesma conta do cena.html/cordilheira: retorna (x_u, y_u) de tela Manim."""
    az, el, cx, cy, s = cam[:5]
    x1 = X * math.cos(az) + Z * math.sin(az)
    z1 = -X * math.sin(az) + Z * math.cos(az)
    return (cx + s * x1, cy + s * (Y * math.cos(el) + z1 * math.sin(el)))


def cam_mix(a, b, u):
    """Interpola duas vistas (u ∈ [0, 1] já com o easing)."""
    va, vb = VISTA[a], VISTA[b]
    return tuple(p + (q - p) * u for p, q in zip(va, vb))


def pontos_cord(cam):
    """Pontos presos do timeline.json (u de tela): pontas dos eixos e ω± em b = 1,5 e 0,6 (na altura 0)."""
    out = {"eixo_w": proj_cord(3.4, 0, 0, cam), "eixo_b": proj_cord(-3, 0, 4.4, cam), "eixo_p": proj_cord(-3, 3.4, 0, cam),
           "orig": proj_cord(-3, 0, 0, cam)}
    for b in (1.5, 0.6):
        wm, wp = c_wpm(b)
        z = (b - 0.10) / 1.9 * 4
        out[f"wm_{b}"] = proj_cord((wm / C_W0 - 1) * 7.5, 0, z, cam)
        out[f"wp_{b}"] = proj_cord((wp / C_W0 - 1) * 7.5, 0, z, cam)
        out[f"cr_{b}"] = proj_cord(0.0, 0, z, cam)
    return out


def o_cord(cam, alpha=1.0):
    az, el, cx, cy, s, topo = cam
    o = {"t": "cordilheira", "az": r4(az, 5), "el": r4(el, 5), "cx": r4(cx, 4), "cy": r4(cy, 4), "s": r4(s, 4), "topo": r4(topo, 4)}
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o
