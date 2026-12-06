"""yt_0080 v3 · cordilheira em perfis opacos: câmera, opacidades por fase e pontos presos (mesma projeção do cena.html/cordilheira2).
Fase ph ∈ [0, 2]: 0 = de frente, 1 = de lado, 2 = de cima (interpolação suave, parando seco em cada vista).
v3: de lado o eixo b vai de 0,1 a 1,0 em 6 u (escala de profundidade sz), de cima o V é cortado em b = 1,55."""
import math

from k80_3d import r4

C2_M, C2_K, C2_F0, C2_PT = 0.50, 20.0, 0.40, 0.80
C2_W0 = math.sqrt(C2_K / C2_M)
EL_FR = math.radians(32.0)
SZ_LADO = 6.0 / (5.0 - (2.0 - 1.0) / 1.9 * 5.0)       # b = 0,1…1,0 ocupa 6 u
BMAX_CIMA = 1.55

VIST2 = {
    0: dict(az=0.0, el=EL_FR, cx=-3.0, cy=-2.9, s=1.0, sz=1.0, z0=0.0, zend=5.3, bmax=2.0),
    1: dict(az=-math.pi / 2, el=0.0, cx=5.0 * SZ_LADO - 6.0, cy=-2.9, s=1.0, sz=SZ_LADO, z0=5.0, zend=2.45, bmax=1.0),
    2: dict(az=0.0, el=-math.pi / 2, cx=-3.0, cy=2.1, s=1.0, sz=1.0, z0=5.0, zend=(2.0 - BMAX_CIMA) / 1.9 * 5.0, bmax=BMAX_CIMA),
}
B_FIXOS = (2.0, 1.2, 0.8, 0.4, 0.2, 0.1)


def suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def c2_pm(w, b):
    a = C2_F0 / math.sqrt((C2_K - C2_M * w * w) ** 2 + (b * w) ** 2)
    return 0.5 * b * w * w * a * a


def c2_X(r):
    return (r - 1) * 10


def c2_Y(p):
    return p / C2_PT * 3


def c2_Z(b):
    return (2.0 - b) / 1.9 * 5


def c2_wpm(b):
    r = math.sqrt(b * b + 4 * C2_M * C2_K)
    return (-b + r) / (2 * C2_M), (b + r) / (2 * C2_M)


def cam2(ph):
    i = min(1, int(ph))
    u = suave(ph - i)
    a, b = VIST2[i], VIST2[i + 1]
    return {k: a[k] + (b[k] - a[k]) * u for k in a}


def op2(ph):
    cl = lambda x: min(1.0, max(0.0, x))     # noqa: E731
    f = cl(1 - 2 * abs(ph - 1))              # 1 de lado, 0 fora de [0,5; 1,5]
    return {
        "prof": cl(1 - ph),
        "wl": cl(ph) * cl(2 - ph),
        "cont": cl(ph - 1),
        "half": cl(ph - 1),
        "ax_w": 1.0 - cl(ph) + cl(ph - 1),
        "ax_p": 1.0 - cl(ph - 1),
        "tk_f": 0.0,
        "ax_b": cl(ph),
        "tk_l": f,
        "mkf": cl(1 - 2 * ph),
        "mkl": cl(2 - 2 * abs(ph - 1)),
        "mkc": cl(2 * ph - 3),
        "crest_w": 1.4 + 1.6 * cl(1 - abs(ph - 1) * 2),
    }


def o_cord2(ph, bm, alpha=1.0):
    c = cam2(ph)
    o = {"t": "cordilheira2", "az": r4(c["az"], 5), "el": r4(c["el"], 5), "cx": r4(c["cx"], 4), "cy": r4(c["cy"], 4),
         "s": r4(c["s"], 4), "sz": r4(c["sz"], 5), "z0": r4(c["z0"], 4), "zend": r4(c["zend"], 4), "bmax": r4(c["bmax"], 4),
         "bm": r4(bm, 3), "op": {k: r4(v, 3) for k, v in op2(ph).items()}}
    if alpha < 0.999:
        o["alpha"] = r4(alpha, 3)
    return o


def proj2(X, Y, Z, ph):
    c = cam2(ph)
    Zs = Z * c["sz"]
    x1 = X * math.cos(c["az"]) + Zs * math.sin(c["az"])
    z1 = -X * math.sin(c["az"]) + Zs * math.cos(c["az"])
    return (c["cx"] + c["s"] * x1, c["cy"] + c["s"] * (Y * math.cos(c["el"]) + z1 * math.sin(c["el"])))


def pontos2(ph, bm):
    c = cam2(ph)
    z0 = c["z0"]
    out = {"orig": proj2(-3, 0, z0, ph), "eixo_w": proj2(3.4, 0, z0, ph), "eixo_p": proj2(-3, 3.4, z0, ph),
           "eixo_b": proj2(-3, 0, c["zend"], ph)}
    for b in (2.0, 1.2, 0.8, 0.4, 0.2, 0.1):
        out[f"tkf_{b}"] = proj2(-3, 0, c2_Z(b), ph)
    for b in (0.1, 0.2, 0.4, 0.6, 0.8, 1.0):
        out[f"tkl_{b}"] = proj2(-3, 0, c2_Z(b), ph)
    for b in (1.5, 0.6):
        a, cc = c2_wpm(b)
        out[f"wm_{b}"] = proj2(c2_X(a / C2_W0), 0, c2_Z(b), ph)
        out[f"wp_{b}"] = proj2(c2_X(cc / C2_W0), 0, c2_Z(b), ph)
        out[f"cr_{b}"] = proj2(0, 0, c2_Z(b), ph)
    out["mk_end"] = proj2(3, c2_Y(c2_pm(1.3 * C2_W0, bm)), c2_Z(bm), ph)
    out["mk_crest"] = proj2(0, c2_Y(C2_F0 ** 2 / (2 * bm)), c2_Z(bm), ph)
    for b in B_FIXOS:
        out[f"tkr_{b}"] = proj2(3, 0, c2_Z(b), ph)
    out["mk_start"] = proj2(-3, c2_Y(c2_pm(0.7 * C2_W0, bm)), c2_Z(bm), ph)
    out["mk_wm"] = proj2(c2_X(c2_wpm(bm)[0] / C2_W0), 0, c2_Z(bm), ph)
    out["mk_wp"] = proj2(c2_X(c2_wpm(bm)[1] / C2_W0), 0, c2_Z(bm), ph)
    for nm, b in (("agua", 0.4), ("ar", 0.1)):
        out[f"pico_{nm}"] = proj2(0, c2_Y(C2_F0 ** 2 / (2 * b)), c2_Z(b), ph)
    out["crest_01"] = out["pico_ar"]
    out["crest_04"] = out["pico_agua"]
    return out


def b_marc(t, ph=0.0, per=12.0):
    """b do marcador: desliza entre 0,1 e o b máximo da vista e volta (cosseno: suave nos extremos).
    De frente, o valor nunca cai a ±0,08 de um perfil fixo (salta para a borda da faixa, no sentido do movimento), para o
    perfil violeta-claro do marcador não se sobrepor a um perfil fixo."""
    hi = cam2(ph)["bmax"]
    b = 0.1 + (hi - 0.1) * 0.5 * (1 + math.cos(2 * math.pi * t / per))
    if ph < 0.5:
        sobe = -math.sin(2 * math.pi * t / per) >= 0
        for bf in B_FIXOS:
            if abs(b - bf) < 0.08:
                b = bf + 0.08 if sobe else bf - 0.08
        b = max(b, 0.02)
    return b
