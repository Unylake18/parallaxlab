"""yt_0081 · soluções exatas dos 12 exercícios (proposta v1.1 §(c), conferidas em referencia/verificacao).
Uma fonte só: as mesmas funções movem os corpos (camada Three.js) e traçam os gráficos (Manim)."""
import math

import numpy as np

G = 9.8

# ── H1 / E12 · diapasões ───────────────────────────────────────────────────────
def h1_esq(t):
    return math.exp(-t / 3.5)


def h1_dir(t, clipe=False):
    return (0.215 if clipe else 1.0) * (1 - math.exp(-t / 0.8))


def a_rel(u, Q):
    """A/A(f0) do forçado: (1/Q)/√((1 − u²)² + (u/Q)²)."""
    return (1 / Q) / math.sqrt((1 - u * u) ** 2 + (u / Q) ** 2)


def a_adim(u, Q):
    """A/(F0/k) = 1/√((1 − u²)² + (u/Q)²)."""
    return 1 / math.sqrt((1 - u * u) ** 2 + (u / Q) ** 2)


# ── E1 · oito ciclos ───────────────────────────────────────────────────────────
E1_M, E1_K = 1.35, 250.0
E1_W0 = math.sqrt(E1_K / E1_M)                  # 13,608 rad/s
E1_G = math.log(6.0 / 3.5) / (8 * 2 * math.pi / E1_W0)     # 0,146 s⁻¹ (pelo enunciado: 3,5 cm em 8T)
E1_WD = math.sqrt(E1_W0 ** 2 - E1_G ** 2)
E1_T = 2 * math.pi / E1_W0


def e1_x(t):
    """cm"""
    return 6.0 * math.exp(-E1_G * t) * math.cos(E1_WD * t)


# ── E2 · o rato ────────────────────────────────────────────────────────────────
E2_W0 = math.sqrt(2.5 / 0.3)
E2_G = 1.5
E2_WD = math.sqrt(E2_W0 ** 2 - E2_G ** 2)       # 2,466 rad/s


def e2_x(t):
    """cm"""
    return 4.0 * math.exp(-E2_G * t) * (math.cos(E2_WD * t) + E2_G / E2_WD * math.sin(E2_WD * t))


# ── E4 · Q = 10 ────────────────────────────────────────────────────────────────
E4_G, E4_W0 = 1.0, 20.0
E4_WD = math.sqrt(E4_W0 ** 2 - E4_G ** 2)       # 19,975
E4_C2 = 5.0 / E4_WD                             # 0,2503 m


def e4_x(t):
    """m (solução exata: C₂ e^(−t) sen ω_d t)"""
    return E4_C2 * math.exp(-E4_G * t) * math.sin(E4_WD * t)


def e4_v(t):
    return E4_C2 * math.exp(-E4_G * t) * (E4_WD * math.cos(E4_WD * t) - E4_G * math.sin(E4_WD * t))


def e4_E(t):
    """E/E0 (m qualquer: E0 = ½ m v0², U = ½ k x² com k/m = ω0²)"""
    return (e4_v(t) ** 2 + E4_W0 ** 2 * e4_x(t) ** 2) / 25.0


def e4_K(t):
    return e4_v(t) ** 2 / 25.0


# ── E5 · o tranco crítico ──────────────────────────────────────────────────────
def e5_x1(t):
    return 10.0 * t * math.exp(-t)


def e5_x2(t):
    return (2.0 + 12.0 * t) * math.exp(-t)


# ── E6 · a gotinha ─────────────────────────────────────────────────────────────
E6_TAU = 4.19e-12 / 3.39e-9         # 1,236e-3 s
E6_VT = G * E6_TAU                  # 1,211e-2 m/s


def e6_vx(tt):
    """v_x/v0 em função de t/τ"""
    return math.exp(-tt)


def e6_v(tms):
    """cm/s, t em ms"""
    return E6_VT * 100 + (6.0 - E6_VT * 100) * math.exp(-tms / (E6_TAU * 1000))


def e6_z(tms):
    """mm, t em ms (z0 = 0)"""
    tau = E6_TAU * 1000
    return (E6_VT * tms + (0.060 - E6_VT) * tau * (1 - math.exp(-tms / tau)))     # m/s · ms = mm


# ── E7 · o cubo ────────────────────────────────────────────────────────────────
E7_M = 8.0
E7_G = 2.0 / (2 * E7_M)             # 0,125
E7_W0 = math.sqrt(40 / E7_M)
E7_WD = math.sqrt(E7_W0 ** 2 - E7_G ** 2)       # 2,2326
E7_ZEQ = 0.5 + (E7_M * G - 1250 * 0.001 * G) / 40     # 2,154 m


def e7_u(t):
    """m (u = z − z_eq; u(0) = 1 cm, u̇(0) = 0)"""
    return 0.01 * math.exp(-E7_G * t) * (math.cos(E7_WD * t) + E7_G / E7_WD * math.sin(E7_WD * t))


# ── E8 · atrito seco (meios períodos exatos, centro alternando ±d) ─────────────
E8_D, E8_W0 = 0.0245, 10.0
E8_TH = math.pi / E8_W0             # meio período 0,3142 s
E8_TSTOP = 5 * E8_TH                # 1,5708 s


def e8_x(t):
    """m. Meio período n (n = 0..4): centro c = +d·(−1)ⁿ; x = c + (x_n − c) cos ω0 (t − nT/2); para em 0 em t = 5T/2."""
    if t <= 0:
        return 0.245
    if t >= E8_TSTOP:
        return 0.0
    n = int(t // E8_TH)
    x = 0.245
    for k in range(n):
        c = E8_D * (-1) ** k
        x = 2 * c - x
    c = E8_D * (-1) ** n
    return c + (x - c) * math.cos(E8_W0 * (t - n * E8_TH))


def e8_v(t):
    if t <= 0 or t >= E8_TSTOP:
        return 0.0
    n = int(t // E8_TH)
    x = 0.245
    for k in range(n):
        c = E8_D * (-1) ** k
        x = 2 * c - x
    c = E8_D * (-1) ** n
    return -(x - c) * E8_W0 * math.sin(E8_W0 * (t - n * E8_TH))


def e8_centro(t):
    n = min(4, int(max(0.0, t) // E8_TH))
    return E8_D * (-1) ** n


E8_GV = 0.710
E8_WDV = math.sqrt(100 - E8_GV ** 2)


def e8_visc(t):
    return 0.245 * math.exp(-E8_GV * t) * (math.cos(E8_WDV * t) + E8_GV / E8_WDV * math.sin(E8_WDV * t))


# ── E9 · a mão ─────────────────────────────────────────────────────────────────
E9_W, E9_W0 = 2 * math.pi, math.sqrt(160.0)
E9_A = 0.05 * 160 / (160 - E9_W ** 2)           # 0,0664 m


def e9_zA(t):
    return 0.05 * math.sin(E9_W * t)


def e9_z(t):
    return E9_A * (math.sin(E9_W * t) - E9_W / E9_W0 * math.sin(E9_W0 * t))


def e9_F(t):
    return 0.5 * G + 80 * (e9_z(t) - e9_zA(t))


# ── E10 · o empurrão que se apaga (ω0 = 2π, β = ω0; x em F0/k) ─────────────────
E10_W = 2 * math.pi


def e10_x(t, b=E10_W):
    return (math.exp(-b * t) - math.cos(E10_W * t) + b / E10_W * math.sin(E10_W * t)) / (1 + (b / E10_W) ** 2)


def e10_F(t, b=E10_W):
    return math.exp(-b * t)


# ── E11 · quem paga a conta (m = 0,20; k = 80; b = 0,40; F0 = 0,50; desenho com ω = 18) ─
E11_M, E11_K, E11_B, E11_F = 0.20, 80.0, 0.40, 0.50
E11_W0 = math.sqrt(E11_K / E11_M)       # 20
E11_WD = 18.0
E11_A = E11_F / math.sqrt((E11_K - E11_M * E11_WD ** 2) ** 2 + (E11_B * E11_WD) ** 2)
E11_DEL = math.atan2(E11_B * E11_WD, E11_K - E11_M * E11_WD ** 2)
E11_C, E11_S = E11_A * math.cos(E11_DEL), E11_A * math.sin(E11_DEL)


def e11_Q(w):
    return E11_M * (w * w + E11_W0 ** 2) / (2 * E11_B * w)


def e11_Pm(w):
    A = E11_F / math.sqrt((E11_K - E11_M * w * w) ** 2 + (E11_B * w) ** 2)
    return 0.5 * E11_B * w * w * A * A


# ── E12 · o diapasão ───────────────────────────────────────────────────────────
E12_TE = 1000 / (2 * math.pi * 440)     # 0,3617 s


def e12_E(t):
    return math.exp(-t / E12_TE)


def e12_db(t):
    return -10 * math.log10(math.e) * t / E12_TE


# ── S2 · pêndulos acoplados (batimento) ────────────────────────────────────────
S2_TH0, S2_WM, S2_D = math.radians(18), 2 * math.pi * 0.6, 2 * math.pi * 0.05


def s2_th(t):
    return (S2_TH0 * math.cos(S2_D * t / 2) * math.cos(S2_WM * t), S2_TH0 * math.sin(S2_D * t / 2) * math.sin(S2_WM * t))


if __name__ == "__main__":
    print(f"E1 γ={E1_G:.4f} ω0={E1_W0:.3f} 9º pico x(8T)={e1_x(8 * 2 * math.pi / E1_WD):.3f}")
    print(f"E2 f={E2_WD / 2 / math.pi:.4f} Hz")
    print(f"E4 x'(0)={e4_v(0):.4f} C2={E4_C2:.4f}")
    ts = np.linspace(0, 6, 60001)
    print(f"E5 máx1 {max(e5_x1(t) for t in ts):.4f} em {ts[np.argmax([e5_x1(t) for t in ts])]:.3f}; máx2 {max(e5_x2(t) for t in ts):.4f} em {ts[np.argmax([e5_x2(t) for t in ts])]:.4f}")
    print(f"E6 τ={E6_TAU * 1000:.4f} ms vT={E6_VT * 100:.4f} cm/s")
    print(f"E7 z_eq={E7_ZEQ:.4f} ωd={E7_WD:.4f} metade em {math.log(2) / E7_G:.3f} s")
    ex = [e8_x(k * E8_TH) for k in range(6)]
    print("E8 extremos", [round(v * 100, 2) for v in ex], "parada", round(E8_TSTOP, 4))
    print(f"E9 a={E9_A * 100:.3f} cm, F: 80(a−A)={80 * (E9_A - 0.05):.3f} N, 80·a·ω/ω0={80 * E9_A * E9_W / E9_W0:.3f} N")
    print(f"E11 ⟨P⟩(ω0)={e11_Pm(20):.4f} W ⟨P⟩(40)={e11_Pm(40) * 1000:.3f} mW Q(40)={e11_Q(40):.3f} δ={math.degrees(E11_DEL):.2f}°")
    print(f"E12 τE={E12_TE:.4f} s A(439)={a_rel(439 / 440, 1000):.4f} dB(2 s)={e12_db(2):.2f}")
