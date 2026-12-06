"""yt_0075 · camada Three.js por quadro, tempo simulado e integrador RK4 da equação completa do pêndulo.

Fluxo de uma passada: a cena junta, a cada quadro, os objetos dos aparatos ativos num spec ({objs:[...]} em unidades do Manim);
o PNG é endereçado pelo hash do spec (threejs/q/<W>x<H>/<hash>.png). Na passada seca os specs sem PNG vão para
threejs/ped/<LOTE>_<W>x<H>.json; o r75.js (Chrome + three r128) renderiza; a passada real carrega os PNGs.
"""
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
PED = {}                                # hash → spec dos quadros sem PNG (passada seca); o r75.js renderiza
Q3D = AQUI / "threejs" / "q"
VERSAO_3D = hashlib.sha1((AQUI / "threejs" / "c75.html").read_bytes()).hexdigest()[:12]   # impressão digital da cena Three.js
W0_1M = 2 * math.pi / 2.007             # ω₀ do pêndulo de 1,000 m (g = 9,80 m/s²): T₀ = 2,007 s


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
    """PNG transparente do Three.js (câmera ortográfica = quadro do Manim) atrás do vetor do Manim."""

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
        k = hashlib.sha1((VERSAO_3D + js).encode()).hexdigest()[:16] if objs else "vazio"   # cena mudou ⇒ chave nova (sem PNG velho)
        for o in objs:
            if o.get("t") == "torcao" and o.get("nome") and hasattr(c, "torc_log") and (not c.torc_log or c.torc_log[-1][0] != q):
                c.torc_log.append((q, o))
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
    """τ(t) do relógio do lote por segmentos: τ = min(τ_lim, τ_a + taxa·(t − t_a)) no último segmento com t_a ≤ t.
    Começa em τ = 0 no instante t0 com taxa 1. `muda(taxa, ate_tau)` abre um segmento novo no instante atual (τ contínuo)."""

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


class Integ:
    """θ'' = −w0² sen θ (equação completa), RK4 com passo h = 1/480 s, solto em repouso de θ0 (graus) em τ = 0.
    θ(τ) por Hermite cúbico com θ e θ' dos nós."""

    def __init__(self, th0_deg, w0, tmax=120.0, h=1 / 480):
        self.th0, self.w0, self.h = th0_deg, w0, h
        n = int(tmax / h) + 2
        th = np.empty(n)
        om = np.empty(n)
        a, b = math.radians(th0_deg), 0.0
        th[0], om[0] = a, b
        k2 = w0 * w0
        s = math.sin
        for i in range(1, n):
            k1a, k1b = b, -k2 * s(a)
            k2a, k2b = b + 0.5 * h * k1b, -k2 * s(a + 0.5 * h * k1a)
            k3a, k3b = b + 0.5 * h * k2b, -k2 * s(a + 0.5 * h * k2a)
            k4a, k4b = b + h * k3b, -k2 * s(a + h * k3a)
            a += h * (k1a + 2 * k2a + 2 * k3a + k4a) / 6
            b += h * (k1b + 2 * k2b + 2 * k3b + k4b) / 6
            th[i], om[i] = a, b
        self.th, self.om, self.n = th, om, n

    def rad(self, tau):
        if tau <= 0:
            return float(self.th[0])
        x = tau / self.h
        i = min(int(x), self.n - 2)
        u = x - i
        h = self.h
        p0, p1, m0, m1 = self.th[i], self.th[i + 1], self.om[i] * h, self.om[i + 1] * h
        return float((2 * u ** 3 - 3 * u ** 2 + 1) * p0 + (u ** 3 - 2 * u ** 2 + u) * m0 + (-2 * u ** 3 + 3 * u ** 2) * p1 + (u ** 3 - u ** 2) * m1)

    def deg(self, tau):
        return math.degrees(self.rad(tau))

    def wdot(self, tau):
        if tau <= 0:
            return 0.0
        x = tau / self.h
        i = min(int(x), self.n - 2)
        u = x - i
        return float(self.om[i] * (1 - u) + self.om[i + 1] * u)

    def periodo(self):
        """período médio entre máximos (θ' passa de + para −), interpolado."""
        z = np.nonzero((self.om[:-1] > 0) & (self.om[1:] <= 0))[0]
        if len(z) < 2:
            return None
        tz = [(i + self.om[i] / (self.om[i] - self.om[i + 1])) * self.h for i in z]
        return float(np.mean(np.diff(tz)))


def o_suporte(x, y, w=0.9, z=0.0, alpha=1.0):
    d = {"t": "suporte", "x": r4(x), "y": r4(y), "w": r4(w)}
    if z:
        d["z"] = r4(z)
    if alpha < 0.999:
        d["alpha"] = r4(alpha, 3)
    return d


def o_pendulo(x, y, L_, th, r=0.22, mat="bola", alpha=1.0, fio=None):
    d = {"t": "pendulo", "x": r4(x), "y": r4(y), "L": r4(L_), "th": r4(th, 2), "r": r4(r), "mat": mat,
         "fio": fio if fio is not None else (0.02 if r > 0.12 else 0.012)}
    if alpha < 0.999:
        d["alpha"] = r4(alpha, 3)
    return d


def o_alfa(d, a):
    if a < 0.999:
        d["alpha"] = r4(a, 3)
    return d


def bola_xy(px_, py_, L_, th_deg):
    t = math.radians(th_deg)
    return px_ + L_ * math.sin(t), py_ - L_ * math.cos(t)


TILT = 17.5          # inclinação do grupo da torção (alvo 19): disco R = 1,5 vira elipse 3,0 × 0,9 na tela


def o_torcao(x, y, R, Lf, th, tilt=TILT, s=1.0, nome=None, engrenagem=False, alpha=1.0):
    d = {"t": "torcao", "x": r4(x), "y": r4(y), "R": r4(R), "Lf": r4(Lf), "th": r4(th, 2), "tilt": r4(tilt, 3)}
    if s != 1.0:
        d["s"] = r4(s)
    if nome:
        d["nome"] = nome
    if engrenagem:
        d["engrenagem"] = True
    return o_alfa(d, alpha)


def torcao_pts(x, y, R, Lf, th, tilt=TILT, s=1.0):
    """mesma conta do c75.html (grupo: rotação x = tilt, escala s, posição (x, y); disco: rotação y = θ), em unidades do Manim.
    Devolve centro do disco (topo), ponta do traço branco (0,91 R) e meio do fio."""
    a, t = math.radians(tilt), math.radians(th)

    def w(p):
        px_, py_, pz = p
        yy = py_ * math.cos(a) - pz * math.sin(a)
        return (x + s * px_, y + s * yy)
    return {"centro": w((0, 0.081, 0)), "ponta": w((R * 0.91 * math.cos(t), 0.081, -R * 0.91 * math.sin(t))), "fio_meio": w((0, Lf / 2, 0))}


def u2px(p, W=1920, H=1080):
    k = W / 16
    return (W / 2 + p[0] * k, H / 2 - p[1] * k)


# ── marcha do T. rex (B4-4, handoff v2 §4) ───────────────────────────────────────────────────────────────────────────
# Quadril fixo em x = HX (esteira); chão em y = CHAO. Cada passo dura TAU = T/2 do pêndulo da perna (T = 2π√(2L/3g), L = 3,1 m).
# Perna de apoio: eixo quadril→pé com ângulo θa = α cos(πu) (u = fase do passo, de +α a −α), pé plantado no chão;
# perna em balanço: θb = −θa (oposição), pé erguido de c(u) = CLEAR·sen(πu). Em u = 0 e 1 (duplo apoio) as duas pernas
# ficam retas em ±α com o quadril em HY = CHAO + L cos α: é o quadro 18 (quadril (−4; 0,05), pés a ±2,58 u, Δx = 5,16 u).
# O quadril sobe BOB no meio do apoio; o resto do encurtamento é o joelho (coxa e canela de LJ, joelho para a frente).
REX_HX, REX_L, REX_ALFA, REX_CHAO = -3.5, 4.0, 40.2, -3.0     # v3: quadril em x = −3,5 (o rabo sai da borda)
REX_HY = REX_CHAO + REX_L * math.cos(math.radians(REX_ALFA))
REX_TAU = math.pi * math.sqrt(2 * 3.1 / (3 * 9.8))             # meio período da perna: 1,4425 s
REX_CLEAR, REX_LJ = 0.4, 2.005
REX_DX = 2 * (REX_HY - REX_CHAO) * math.tan(math.radians(REX_ALFA))   # passada pé a pé: 5,16 u


def _joelho(hx, hy, px, py, lj=REX_LJ):
    dx, dy = px - hx, py - hy
    D = math.hypot(dx, dy)
    h = math.sqrt(max(0.0, lj * lj - (D / 2) ** 2))
    nx, ny = -dy / D, dx / D                                   # perpendicular ao eixo
    if nx < 0:
        nx, ny = -nx, -ny                                       # joelho para a frente (+x)
    return (hx + dx / 2 + h * nx, hy + dy / 2 + h * ny)


def rex_marcha(s):
    """s = passos decorridos (float). Marcha de compasso: a perna de apoio é a barra rígida (comprimento L, pé plantado),
    o quadril sobe e desce sobre ela (pêndulo invertido); a perna em balanço vai em oposição (θb = −θa) e dobra o joelho
    só o bastante para o pé passar CLEAR acima do chão no meio do balanço. Em u = 0 e 1: duplo apoio, as duas retas em ±α."""
    n = math.floor(s)
    u = s - n
    a = math.radians(REX_ALFA)
    ta = a * math.cos(math.pi * u)
    hy = REX_CHAO + REX_L * math.cos(ta)
    pa = (REX_HX + REX_L * math.sin(ta), REX_CHAO)
    tb = -ta
    c = REX_CLEAR * math.sin(math.pi * u) ** 2
    Db = (hy - REX_CHAO - c) / math.cos(tb)
    pb = (REX_HX + Db * math.sin(tb), hy - Db * math.cos(tb))
    apoio = {"j": _joelho(REX_HX, hy, *pa), "p": pa, "ergue": 0.0, "th": math.degrees(ta)}
    balanco = {"j": _joelho(REX_HX, hy, *pb), "p": pb, "ergue": math.sin(math.pi * u), "th": math.degrees(tb)}
    pernas = [apoio, balanco] if n % 2 == 0 else [balanco, apoio]   # a perna 0 (longe) apoia nos passos pares
    frente = REX_HX + REX_L * math.sin(a)
    chao = n * REX_DX + (frente - pa[0])                           # quanto o chão já andou para a esquerda (cresce sem saltos)
    return {"hx": REX_HX, "hy": hy, "pernas": pernas, "chao": chao, "u": u}


def o_rex2(m, alpha=1.0, tilt=0.0):
    d = {"t": "rex2", "hx": r4(m["hx"]), "hy": r4(m["hy"]), "tilt": r4(tilt, 2), "sb": 0.9,
         "pernas": [{"j": [r4(p["j"][0]), r4(p["j"][1])], "p": [r4(p["p"][0]), r4(p["p"][1])], "ergue": r4(p["ergue"], 3)} for p in m["pernas"]]}
    return o_alfa(d, alpha)
