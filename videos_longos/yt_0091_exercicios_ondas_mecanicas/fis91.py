"""yt_0091 · física exata de cada âncora (uma fonte só para o desenho e para os gráficos). g = 9,8 m/s².
Conferida contra referencia/verificacao/saida.txt (proposta §(c), 144/144)."""
import math

import numpy as np

G = 9.8

# ── H1 / E5 · corda pendurada: s = altura a partir da ponta de baixo ─────────────
def s_pend(t, s0=0.0, g=G):
    """Posição do pulso: v = √(g(s+s0)) ⇒ s(t) = g t²/4 + √(g s0) t."""
    return g * t * t / 4 + math.sqrt(g * s0) * t


def t_pend(s, s0=0.0, g=G):
    """Tempo até a altura s: t = (2/√g)(√(s+s0) − √s0)."""
    return 2 / math.sqrt(g) * (math.sqrt(s + s0) - math.sqrt(s0))


H1_MARCAS = [t_pend(s) for s in range(1, 7)]          # 0,64 · 0,90 · 1,11 · 1,28 · 1,43 · 1,56 s
E5_MU, E5_M, E5_L = 0.5, 0.5, 6.0
E5_S0 = E5_M / E5_MU                                   # 1,00 m
E5_T_MASSA = t_pend(E5_L, E5_S0)                       # 1,05 s
E5_T_LIVRE = t_pend(E5_L, 0.0)                         # 1,565 s


def ft_e5(s):
    return E5_M * G + E5_MU * G * s


def v_e5(s):
    return math.sqrt(ft_e5(s) / E5_MU)


# ── E1 · y = 6,50 mm cos 2π(x/0,280 − t/0,0360) ────────────────────────────────
E1_A, E1_LAM, E1_T = 6.50e-3, 0.280, 0.0360
E1_F = 1 / E1_T
E1_K = 2 * math.pi / E1_LAM
E1_W = 2 * math.pi / E1_T
E1_V = E1_LAM / E1_T                                   # 7,78 m/s

# ── E2 · tsunami ───────────────────────────────────────────────────────────────
E2_LAM, E2_T, E2_A = 800e3, 3600.0, 1.0
E2_V = E2_LAM / E2_T                                   # 222,2 m/s
E2_W = 2 * math.pi / E2_T
E2_YDOT = E2_W * E2_A                                  # 1,745 mm/s

# ── E3 · corda de 20 m: y = 0,030 cos(10πt − πx − π/3) ─────────────────────────
E3_L, E3_V, E3_A, E3_F = 20.0, 10.0, 0.030, 5.0
E3_W, E3_K, E3_PHI = 10 * math.pi, math.pi, -math.pi / 3
E3_LAM = E3_V / E3_F


def y_e3(x, t, phi=E3_PHI):
    """Onda semi-infinita que sai da mão em t = 0 (só existe onde a frente já chegou: x ≤ v t)."""
    x = np.asarray(x, float)
    y = E3_A * np.cos(E3_W * t - E3_K * x + phi)
    return np.where(x <= E3_V * t, y, 0.0)


# ── E4 · fio de aço ────────────────────────────────────────────────────────────
E4_L, E4_M, E4_T = 3.80, 54.0, 0.0492
E4_FT = E4_M * G                                       # 529,2 N
E4_V = E4_L / E4_T                                     # 77,24 m/s
E4_MU = E4_FT / E4_V ** 2                              # 0,0887 kg/m
E4_MFIO = E4_MU * E4_L                                 # 0,337 kg

# ── E6 · três fios em série (v₁ = 1, v₂ = ½, v₃ = 2; L = 1) ───────────────────
E6_V = (1.0, 0.5, 2.0)


def coef(v1, v2):
    return (v2 - v1) / (v1 + v2), 2 * v2 / (v1 + v2)


def bump(u, w):
    """Pulso no tempo: sen² em 0 < u < w (zero fora)."""
    u = np.asarray(u, float)
    return np.where((u > 0) & (u < w), np.sin(np.pi * np.clip(u / w, 0, 1)) ** 2, 0.0)


def y_e6(x, t, vs=E6_V, L=1.0, w=0.35):
    """Primeira passagem (sem o vai e vem): incidente e refletido no fio 1, transmitido e refletido no fio 2,
    transmitido no fio 3. x em comprimentos L; amplitude incidente = 1."""
    x = np.asarray(x, float)
    v1, v2, v3 = vs
    r12, t12 = coef(v1, v2)
    r23, t23 = coef(v2, v3)
    T1 = L / v1
    T2 = T1 + L / v2
    y = np.zeros_like(x)
    s1, s2, s3 = x <= L, (x > L) & (x <= 2 * L), x > 2 * L
    y = np.where(s1, bump(t - x / v1, w) + r12 * bump(t - T1 - (L - x) / v1, w), y)
    y = np.where(s2, t12 * bump(t - T1 - (x - L) / v2, w) + t12 * r23 * bump(t - T2 - (2 * L - x) / v2, w), y)
    y = np.where(s3, t12 * t23 * bump(t - T2 - (x - 2 * L) / v3, w), y)
    return y


# ── E7-1 · mão em rampa, corda de 20 m, poste em 20 m ─────────────────────────
E7_V, E7_L = 10.0, 20.0


def y_mao(t):
    t = np.asarray(t, float)
    return np.where(t < 0, 0.0, np.where(t <= 0.5, 0.20 * t, np.where(t <= 1.5, 0.10 - 0.10 * (t - 0.5), 0.0)))


def y_e7(x, t, poste=True):
    """Semi-infinita: y_mão(t − x/v). Com o poste (método das imagens): − y_mão(t − (40 − x)/v)."""
    x = np.asarray(x, float)
    y = y_mao(t - x / E7_V)
    if poste:
        y = y - y_mao(t - (2 * E7_L - x) / E7_V)
    return y


def y_e7_imagem(x, t):
    """A corda de mentira além do poste (x > 20 m): o pulso invertido que vem de 40 m."""
    return -y_mao(t - (2 * E7_L - np.asarray(x, float)) / E7_V)


# ── E7-2 / E11-2 · fixa em 0, livre em l: P antiperiódica de período 2l ────────
E72_L, E72_V = 20.0, 10.0


def tri(u, x0=4.0, w=4.0, h=1.0):
    u = np.asarray(u, float)
    return h * np.clip(1 - np.abs(u - x0) / (w / 2), 0, None)


def y_e72(x, t, l=E72_L, v=E72_V, h=None):
    """y = P(x − vt) − P(−x − vt), P = h em (0, l), 0 em (−l, 0), P(ξ) = −P(ξ − 2l)."""
    h = h or tri

    def P(xi):
        xi = np.asarray(xi, float)
        n = np.floor((xi + l) / (2 * l))
        base = xi - 2 * l * n                      # em [−l, l)
        val = np.where(base > 0, h(base), 0.0)
        return val * np.where(n % 2 == 0, 1.0, -1.0)
    x = np.asarray(x, float)
    return P(x - v * t) - P(-x - v * t)


# ── E8 · potência ──────────────────────────────────────────────────────────────
E8_MU, E8_FT, E8_F, E8_A = 3.00e-3 / 0.800, 25.0, 120.0, 1.6e-3
E8_W = 2 * math.pi * E8_F
E8_V = math.sqrt(E8_FT / E8_MU)
E8_P = 0.5 * math.sqrt(E8_MU * E8_FT) * E8_W ** 2 * E8_A ** 2      # 0,223 W
E82_MU, E82_V, E82_LAM, E82_P = 6.00e-3 / 8.00, 30.0, 0.200, 50.0
E82_W = 2 * math.pi * E82_V / E82_LAM
E82_A = math.sqrt(2 * E82_P / (E82_MU * E82_V * E82_W ** 2))       # 7,07 cm
E82_KA = 2 * math.pi / E82_LAM * E82_A                             # 2,22

# ── E9 · formiga ───────────────────────────────────────────────────────────────
E9_FT, E9_MU, E9_LAM = 100.0, 0.0100, 1.00
E9_V = math.sqrt(E9_FT / E9_MU)
E9_W = 2 * math.pi * E9_V / E9_LAM
E9_A = G / E9_W ** 2                                               # 24,8 µm

# ── E10 · cuba e duas fontes ───────────────────────────────────────────────────
E10_TH1 = math.radians(45)
E10_TH2 = math.asin(math.sin(E10_TH1) * 0.15 / 0.30)              # 20,7°
E10_THC = math.asin(0.15 / 0.30)                                   # 30°
E10_D, E10_LAM = 3.40, 340 / 20000


def e10_dr(x, d=E10_D):
    return math.sqrt(4 * d * d + x * x) - math.sqrt(d * d + x * x)


def e10_raiz(m, d=E10_D, lam=E10_LAM):
    """x exato com Δr = d − mλ/2 (bisseção)."""
    alvo = d - m * lam / 2
    a, b = 0.0, 3.0
    for _ in range(80):
        c = (a + b) / 2
        if e10_dr(c, d) > alvo:
            a = c
        else:
            b = c
    return (a + b) / 2


E10_EXATOS = [e10_raiz(m) for m in (1, 2, 3, 4)]                  # 0,3407 0,4829 0,5928 0,6860
E10_APROX = [math.sqrt(2 * m * E10_LAM * E10_D) for m in (1, 2, 3, 4)]
E10_R = 7.5 * math.sqrt(0.11)                                       # 2,49 m
E10_P = 4 * math.pi * 7.5 ** 2 * 0.11                               # 78 W

# ── E11 · estacionárias ────────────────────────────────────────────────────────
E11_F1 = 780 - 624
E11_V = 2 * 0.800 * E11_F1                                          # 249,6 m/s
E11_FT = 7.50e-3 * E11_V ** 2                                       # 467 N
E113_MU = 3.00e-3 / 2.20
E113_V = math.sqrt(330 / E113_MU)
E113_W = 2 * math.pi * E113_V / (2 * 2.20)
E113_A = 9.00 / E113_W                                              # 12,8 mm


def y_modo(x, t, n, L=1.0, A=1.0, w=1.0, livre=False):
    """Fixa–fixa: A sen(nπx/L) cos(ω t); fixa–livre (n = 0, 1, 2…): A sen((2n+1)πx/2L) cos(ω t)."""
    x = np.asarray(x, float)
    k = (2 * n + 1) * math.pi / (2 * L) if livre else n * math.pi / L
    return A * np.sin(k * x) * math.cos(w * t)


# ── E12 · piano ────────────────────────────────────────────────────────────────
E12_MU = 3.00e-3 / 0.400
E12_V = math.sqrt(800 / E12_MU)
E12_F1 = E12_V / 0.800                                              # 408 Hz
E12_N = int(10000 // E12_F1)                                        # 24

# ── E13 · dispersão ────────────────────────────────────────────────────────────
E13_A, E13_W0 = 0.05, 20.0


def w_cadeia(k, a=E13_A, w0=E13_W0):
    return 2 * w0 * np.sin(np.asarray(k, float) * a / 2)


E13_K = 2 * math.pi / (3 * E13_A)                                   # 41,9 rad/m
E13_VG = E13_W0 * E13_A * math.cos(E13_K * E13_A / 2)               # 0,50 m/s
E13_VF = float(w_cadeia(E13_K)) / E13_K                             # 0,827 m/s
E132_K = 2 * math.pi / 100
E132_VF = math.sqrt(G / E132_K)                                     # 12,5 m/s
E132_VG = E132_VF / 2
E132_T = 3.0e6 / E132_VG                                            # 4,8·10⁵ s


if __name__ == "__main__":
    ok = []
    ok.append(all(abs(a - b) < 0.006 for a, b in zip(H1_MARCAS, [0.64, 0.90, 1.11, 1.28, 1.43, 1.56])))
    ok.append(abs(E5_T_MASSA - 1.05) < 0.005 and abs(E5_T_LIVRE - 1.565) < 0.002)
    ok.append(abs(E4_V - 77.24) < 0.01 and abs(E4_MFIO - 0.337) < 0.001)
    ok.append(abs(E8_P - 0.223) < 0.001 and abs(E82_A - 0.0707) < 0.0002)
    ok.append(abs(E9_A - 24.8e-6) < 0.1e-6)
    ok.append(all(abs(a - b) < 1e-4 for a, b in zip(E10_EXATOS, [0.3407, 0.4829, 0.5928, 0.6860])))
    ok.append(abs(math.degrees(E10_TH2) - 20.7) < 0.05 and abs(E10_R - 2.49) < 0.005)
    ok.append(abs(E11_FT - 467) < 0.5 and abs(E113_A - 0.0128) < 0.0001 and E12_N == 24)
    ok.append(abs(E13_VG - 0.5) < 1e-9 and abs(E13_VF - 0.827) < 0.001 and abs(E132_T / 86400 - 5.6) < 0.05)
    yy = y_e7(np.array([11, 14, 17, 19, 20.0]), 2.6)
    ok.append(np.allclose(yy, [0, 0.03, 0, -0.02, 0], atol=1e-9))
    xx = np.linspace(0, 20, 401)
    ok.append(np.allclose(y_e72(xx, 8.0), y_e72(xx, 0.0), atol=1e-9) and np.allclose(y_e72(xx, 4.0), -y_e72(xx, 0.0), atol=1e-9))
    ok.append(abs(y_e6(np.array([3.0]), 1 + 2 + 0.5 + 0.175)[0] - 16 / 15) < 1e-3)
    print("fis91:", sum(ok), "/", len(ok), "OK" if all(ok) else ok)
