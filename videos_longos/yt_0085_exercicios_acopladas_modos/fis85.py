"""yt_0085 · soluções exatas dos 10 exercícios (proposta v1.1 §(c), conferidas em referencia/verificacao, 118/118).
Uma fonte só: as mesmas funções movem os corpos (camada Three.js) e traçam os gráficos (Manim)."""
import math

import numpy as np

G = 9.8
PHI = (1 + math.sqrt(5)) / 2


# ── RK4 genérico (passo ≤ 1/240 s), tabela interpolada ─────────────────────────
class TabRK4:
    """Integra y' = f(t, y) de 0 a tmax com passo dt (RK4) e devolve y(t) por interpolação linear da tabela."""

    def __init__(self, f, y0, tmax, dt=1 / 480):
        n = int(math.ceil(tmax / dt)) + 1
        ys = np.zeros((n, len(y0)))
        y = np.array(y0, float)
        t = 0.0
        ys[0] = y
        for i in range(1, n):
            k1 = f(t, y)
            k2 = f(t + dt / 2, y + dt / 2 * k1)
            k3 = f(t + dt / 2, y + dt / 2 * k2)
            k4 = f(t + dt, y + dt * k3)
            y = y + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            t += dt
            ys[i] = y
        self.ys, self.dt, self.tmax = ys, dt, (n - 1) * dt

    def __call__(self, t):
        t = min(max(0.0, t), self.tmax)
        u = t / self.dt
        i = min(int(u), len(self.ys) - 2)
        a = u - i
        return self.ys[i] * (1 - a) + self.ys[i + 1] * a


# ── E1 · dois carrinhos e uma mola ─────────────────────────────────────────────
E1_M, E1_K = 0.50, 8.0
E1_W = math.sqrt(E1_K / E1_M)               # 4,0 rad/s (parede)
E1_WP = math.sqrt(2 * E1_K / E1_M)          # 5,657 rad/s (par)


def e1_parede(t, A=0.4):
    return A * math.cos(E1_W * t)


def e1_par(t, a=0.3):
    """deslocamentos (u) do par: x₁ = −a cos ω t, x₂ = +a cos ω t (meio da mola parado)."""
    c = a * math.cos(E1_WP * t)
    return -c, c


# ── E2 · ler a solução (cm) ────────────────────────────────────────────────────
def e2_x(t):
    return 2 * math.cos(4 * t) + math.cos(8 * t), 2 * math.cos(4 * t) - math.cos(8 * t)


# ── E3-1 · o empurrão (números de desenho: ω₁ = 4, ω₂ = 8, v = 10 cm/s) ─────────
E31_W1, E31_W2, E31_V = 4.0, 8.0, 10.0


def e31_x(t):
    a = math.sin(E31_W1 * t) / E31_W1
    b = math.sin(E31_W2 * t) / E31_W2
    return E31_V / 2 * (a - b), E31_V / 2 * (a + b)


# ── E3-2 · o empurrão nos pêndulos (cm) ────────────────────────────────────────
E32_W1 = math.sqrt(G / 0.50)                       # 4,427
E32_W2 = math.sqrt(G / 0.50 + 2 * 25 / 0.25)       # 14,819
E32_A1 = 10 / (2 * E32_W1)                         # 1,129 cm
E32_A2 = 10 / (2 * E32_W2)                         # 0,337 cm


def e32_x(t):
    a = E32_A1 * math.sin(E32_W1 * t)
    b = E32_A2 * math.sin(E32_W2 * t)
    return a - b, a + b


# ── E4 · a troca (cm) ──────────────────────────────────────────────────────────
E4_W1 = math.sqrt(19.6)
E4_W2 = math.sqrt(19.6 + 2 * 0.20 / 0.25)          # √21,2 = 4,6043
E4_DW = E4_W2 - E4_W1                               # 0,1772
E4_T0 = math.pi / E4_DW                             # 17,73 s


def e4_x(t):
    a, b = math.cos(E4_W1 * t), math.cos(E4_W2 * t)
    return 2.5 * (a + b), 2.5 * (a - b)


def e4_env(t):
    return 5 * abs(math.cos(E4_DW * t / 2)), 5 * abs(math.sin(E4_DW * t / 2))


def e4_E(t):
    """frações de energia de cada pêndulo (aproximação de acoplamento fraco)."""
    return math.cos(E4_DW * t / 2) ** 2, math.sin(E4_DW * t / 2) ** 2


# ── E5 · desafinados (RK4; x₁(0) = 1, parados; x em unidades de A) ─────────────
E5_O1, E5_O2, E5_C = 20.4, 18.8, 0.8
E5_WL = math.sqrt(19.6 - math.sqrt(1.28))          # 4,2975
E5_WR = math.sqrt(19.6 + math.sqrt(1.28))          # 4,5532
E5_TH = math.radians(22.5)


def _f5(t, y):
    x1, x2, v1, v2 = y
    return np.array([v1, v2, -E5_O1 * x1 + E5_C * x2, -E5_O2 * x2 + E5_C * x1])


E5_TAB = TabRK4(_f5, [1.0, 0.0, 0.0, 0.0], 100.0, dt=1 / 480)


def e5_x(t):
    y = E5_TAB(t)
    return float(y[0]), float(y[1])


# ── E6 · massas penduradas (K = 16 s⁻²; z para baixo, cm) ──────────────────────
E6_K = 16.0
E6_W1 = 4 / PHI                                     # 2,472
E6_W2 = 4 * PHI                                     # 6,472
E6_Z = 2.0                                          # puxão inicial da de baixo (cm)


def e6_mix(t, Z=E6_Z):
    """mistura: z(0) = (0, Z), parados. z = a(1, Φ)cos ω₁t + b(1, −1/Φ)cos ω₂t, a = −b = Z/√5."""
    a = Z / math.sqrt(5)
    c1, c2 = math.cos(E6_W1 * t), math.cos(E6_W2 * t)
    return a * (c1 - c2), a * (PHI * c1 + c2 / PHI)


# ── E7 · 4 contas (ω₀ = 5; ω_n = 10 sen(nπ/10); forma A_j = sen(jnπ/5)) ────────
E7_W = [10 * math.sin(n * math.pi / 10) for n in range(1, 5)]


def e7_forma(n, N=4):
    return [math.sin(j * n * math.pi / (N + 1)) for j in range(1, N + 1)]


def e7_mix(t, amp=(0.55, 0.30, 0.18, 0.10), fase=(0.0, 0.9, 2.1, 0.4)):
    ys = np.zeros(4)
    for n in range(1, 5):
        ys += amp[n - 1] * math.cos(E7_W[n - 1] * t + fase[n - 1]) * np.array(e7_forma(n))
    return ys


def cadeia_modo(n, N, t, w, amp=1.0, fase=0.0):
    return [amp * math.sin(j * n * math.pi / (N + 1)) * math.cos(w * t + fase) for j in range(1, N + 1)]


# ── E8 · corda do piano ────────────────────────────────────────────────────────
E8_MU = 3.00e-3 / 0.400
E8_V = math.sqrt(800 / E8_MU)                        # 326,6 m/s
E8_F1 = E8_V / (2 * 0.400)                           # 408,2 Hz


def e8_erro(n, N):
    u = n * math.pi / (2 * (N + 1))
    return 100 * (1 - math.sin(u) / u)


# ── E9 · pêndulos forçados (F₀ = 0,50 N, m = 0,25 kg; x em cm) ─────────────────
E9_W1S, E9_W2S = 19.6, 219.6
E9_F2M = 0.50 / (2 * 0.25)                           # F₀/2m = 1,0 m/s²
E9_WA = math.sqrt((E9_W1S + E9_W2S) / 2)             # 10,936 rad/s (antirressonância)


def e9_amp(w):
    """amplitudes (cm, com sinal) do estacionário em ω."""
    d = (E9_W1S - w * w) * (E9_W2S - w * w)
    return 100 * E9_F2M * (E9_W2S - E9_W1S) / d, 100 * E9_F2M * (E9_W1S + E9_W2S - 2 * w * w) / d


def e9_x(t, w):
    a1, a2 = e9_amp(w)
    c = math.cos(w * t)
    return a1 * c, a2 * c


# ── E10 · CO₂ (M = 16, m = 12; ω₂/ω₁ = √(11/3)) ────────────────────────────────
CO2_R = math.sqrt(11 / 3)                            # 1,915


def co2_sim(t, a, w):
    c = a * math.cos(w * t)
    return -c, 0.0, c


def co2_asim(t, b, w):
    c = b * math.cos(w * t)
    return c, -8 / 3 * c, c


# ── S2 · fio de 47 contas: pulso pela EDO da cadeia ────────────────────────────
S2_N = 47
S2_W0 = 4.0


def s2_tab(j0=13, sig=2.2, amp=1.0, tmax=40.0, w0=S2_W0):
    n = S2_N

    def f(t, y):
        p, v = y[:n], y[n:]
        pp = np.r_[0.0, p, 0.0]
        return np.r_[v, w0 ** 2 * (pp[:-2] - 2 * p + pp[2:])]
    j = np.arange(n)
    p0 = amp * np.exp(-0.5 * ((j - j0) / sig) ** 2)
    return TabRK4(f, np.r_[p0, np.zeros(n)], tmax, dt=1 / 240)
