"""yt_0076 · física congelada (proposta §2): acelerações exatas, integrador RK4 (h = 1/480 s), curvas e poço de Lennard-Jones.
Usado pela cena (k76/sec_*) e pelo QA (que reintegra com um método independente)."""
import math

import numpy as np
from scipy.integrate import quad
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

G = 9.8
# ── tigela torta (m) ─────────────────────────────────────────────────────────────────────────────────────────
RX, RY, CB = 0.50, 0.50 / 2.25, 0.8
TX = 2 * math.pi * math.sqrt(RX / G)            # 1,419 s
TY = 2 * math.pi * math.sqrt(RY / G)            # 0,946 s (razão 3 : 2)


def hb(x):
    return x ** 2 / (2 * RX) + CB * x ** 3


def hp(x):
    return x / RX + 3 * CB * x ** 2


def hpp(x):
    return 1 / RX + 6 * CB * x


# ── curvas do B1 (unidades de tela) ──────────────────────────────────────────────────────────────────────────
SYB, Y0B = 1.25, -0.5          # handoff final M1: gráficos do B1/B2 1,25× mais altos, eixo em y = −3
U1 = PchipInterpolator([-7.0, -5.5, -4.0, -2.5, -1.6, -0.8, -0.5], [SYB * v + Y0B for v in (2.2, 0.3, 1.6, -1.2, 0.9, 0.9, 0.9)])
DU1 = U1.derivative()
_XT = np.linspace(-7, -0.5, 6501)
_DT = DU1(_XT)


def dU1(x):
    return float(np.interp(x, _XT, _DT))


def U2(x):
    return SYB * (-1.5 + .43 * (x + 4) ** 2 + .05 * (x + 4) ** 3) + Y0B


def dU2(x):
    return SYB * (.86 * (x + 4) + .15 * (x + 4) ** 2)


def LJ(r):
    return r ** -12 - 2 * r ** -6


# ── acelerações: ac(x, v) por tipo ───────────────────────────────────────────────────────────────────────────
A_MOLAS, A_PRE = 3.0, 3.3                        # B5-2: distância até a parede (u) = comprimento natural; e com as paredes afastadas
AC = {
    "arame": lambda x, v: -(hp(x) * hpp(x) * v * v + G * hp(x)) / (1 + hp(x) ** 2),       # conta no arame da tigela torta (exata)
    "U1": lambda x, v: -1.2 * dU1(x),                                                     # bolinha no gráfico (energia conservada)
    "U2": lambda x, v: -2.0 * dU2(x),
    "pend2": lambda x, v: -(2 * math.pi / 2.0) ** 2 * math.sin(x),                        # haste: T0 = 2,0 s na tela
    "pend1m": lambda x, v: -G * math.sin(x),                                              # haste de 1,0 m
    "quart": lambda y, v: -14.0 * (2 * y * (1 - A_MOLAS / math.hypot(A_MOLAS, y))),       # massa entre molas frouxas (força exata)
    "quartpre": lambda y, v: -14.0 * (2 * y * (1 - A_MOLAS / math.hypot(A_PRE, y))),     # idem com pré-tensão
    "calha": lambda a, v: -(G / 0.5) * math.sin(a),                                       # conta na calha redonda = pêndulo de 0,50 m
    "rola": lambda a, v: -(5 / 7) * (G / 0.5) * math.sin(a),                              # bolinha que rola
    "lj": lambda r, v: -((2 * math.pi / 2.4) ** 2 / 72) * 12 * (r ** -7 - r ** -13),       # dois átomos: T0 = 2,4 s na tela
}


class Int1:
    """x'' = AC[tipo](x, x'), RK4 com h = 1/480 s; x(τ) por Hermite cúbico."""

    def __init__(self, tipo, x0, v0=0.0, tmax=60.0, h=1 / 480):
        f = AC[tipo]
        self.tipo, self.x0, self.v0, self.h = tipo, x0, v0, h
        n = int(tmax / h) + 2
        X, V = np.empty(n), np.empty(n)
        x, v = float(x0), float(v0)
        X[0], V[0] = x, v
        for i in range(1, n):
            a1 = f(x, v)
            v2 = v + .5 * h * a1
            a2 = f(x + .5 * h * v, v2)
            v3 = v + .5 * h * a2
            a3 = f(x + .5 * h * v2, v3)
            v4 = v + h * a3
            a4 = f(x + h * v3, v4)
            x += h * (v + 2 * v2 + 2 * v3 + v4) / 6
            v += h * (a1 + 2 * a2 + 2 * a3 + a4) / 6
            X[i], V[i] = x, v
        self.X, self.V, self.n = X, V, n

    def __call__(self, tau):
        if tau <= 0:
            return float(self.X[0])
        s = tau / self.h
        i = min(int(s), self.n - 2)
        u = min(1.0, s - i)
        p0, p1, m0, m1 = self.X[i], self.X[i + 1], self.V[i] * self.h, self.V[i + 1] * self.h
        return float((2 * u ** 3 - 3 * u ** 2 + 1) * p0 + (u ** 3 - 2 * u ** 2 + u) * m0 + (-2 * u ** 3 + 3 * u ** 2) * p1 + (u ** 3 - u ** 2) * m1)

    def vel(self, tau):
        i = min(max(0, int(tau / self.h)), self.n - 2)
        return float(self.V[i])

    def periodo(self):
        z = np.nonzero((self.V[:-1] > 0) & (self.V[1:] <= 0))[0]
        t = [(i + self.V[i] / (self.V[i] - self.V[i + 1])) * self.h for i in z]
        return float(np.mean(np.diff(t)))


def niveis_lj(Es=(-.99, -.90, -.70)):
    """[(E, r_min, r_max, ⟨r⟩)] por quadratura, em unidades de R0 e U0."""
    out = []
    for E in Es:
        a = brentq(lambda r: LJ(r) - E, .8, 1)
        b = brentq(lambda r: LJ(r) - E, 1, 3)
        # r = meio + amp sen φ remove a singularidade dos pontos de volta
        m, d = (a + b) / 2, (b - a) / 2

        def w(p):
            r = m + d * math.sin(p)
            return d * math.cos(p) / math.sqrt(max(1e-300, 2 * (E - LJ(r))))
        e = math.pi / 2 - 1e-7
        T = quad(w, -e, e, limit=400)[0]
        rm = quad(lambda p: (m + d * math.sin(p)) * w(p), -e, e, limit=400)[0] / T
        out.append((E, a, b, rm))
    return out
