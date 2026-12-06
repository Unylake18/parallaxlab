"""yt_0080 · Física exata do EP. 08 (fator de qualidade, largura e energia): valores congelados, integrador RK4
(h = 1/480 s ≤ 1/240 s) com Hermite cúbico, fórmulas fechadas A(ω), δ(ω), x_p(t), ⟨P⟩(ω), ω±, Q, τ_E.
EDO: m ẍ + b ẋ + k x = k·D cos ωt (suporte em D cos ωt)  ⇔  ẍ + (b/m) ẋ + ω₀² x = (F₀/m) cos ωt, F₀ = kD."""
import math

import numpy as np

# ── valores congelados (handoff §4) ────────────────────────────────────────────
M = 0.50                       # kg
K = 20.0                       # N/m
W0 = math.sqrt(K / M)          # √40 = 6,3246 rad/s
T0 = 2 * math.pi / W0          # 0,9935 s
B_AGUA = 0.40                  # kg/s (Q = 7,91)
B_AR = 0.10                    # kg/s (Q = 31,6)
B = B_AGUA
D_H1 = 0.005                   # m (curso do suporte no H1)
D = 0.02                       # m (do B1-1 em diante)
F0 = K * D                     # 0,40 N
U_CM = 12.0                    # 1 u da bancada = 12 cm
U_M = 0.12
W95 = 0.95 * W0


def amp(w, b=B, D_=D, m=M, k=K):
    """A(ω) = F₀/√((k − mω²)² + (bω)²) em metros (F₀ = kD)."""
    return k * D_ / math.sqrt((k - m * w * w) ** 2 + (b * w) ** 2)


def atraso(w, b=B, m=M, k=K):
    return math.atan2(b * w, k - m * w * w)


def xp(t, w, b=B, D_=D):
    return amp(w, b, D_) * math.cos(w * t - atraso(w, b))


def vp(t, w, b=B, D_=D):
    return -w * amp(w, b, D_) * math.sin(w * t - atraso(w, b))


def pm(w, b=B, D_=D):
    """⟨P⟩ = ½ b ω² A² (W)."""
    return 0.5 * b * w * w * amp(w, b, D_) ** 2


def pmax(b=B, D_=D):
    return (K * D_) ** 2 / (2 * b)


def wpm(b=B):
    r = math.sqrt(b * b + 4 * M * K)
    return (-b + r) / (2 * M), (b + r) / (2 * M)


def qf(b=B):
    return math.sqrt(K * M) / b


def tau_e(b=B):
    return M / b


def b_fam(c):
    return c * math.sqrt(K * M)


def omega_pico(b=B):
    v = K / M - b * b / (2 * M * M)
    return math.sqrt(v) if v > 0 else None


class IntegForc:
    """Integra ẍ + (b/m)ẋ + ω₀²x = (F₀/m) cos(ωt) por RK4 (h = 1/480 s), Hermite cúbico em x e v."""

    def __init__(self, w, b=B, x0=0.0, v0=0.0, tmax=30.0, h=1 / 480, f0=F0, m=M, k=K, nome=""):
        self.w, self.b, self.m, self.k, self.f0 = float(w), float(b), float(m), float(k), float(f0)
        self.gamma = self.b / (2 * self.m)
        self.w0 = math.sqrt(self.k / self.m)
        self.x0, self.v0, self.tmax, self.h, self.nome = float(x0), float(v0), float(tmax), float(h), nome
        n = int(round(tmax / h)) + 2
        X = np.empty(n)
        V = np.empty(n)
        x, v = self.x0, self.v0
        X[0], V[0] = x, v
        c1, c2, fm, ww = -2.0 * self.gamma, -(self.w0 ** 2), self.f0 / self.m, self.w
        hh, h2, h6 = h, 0.5 * h, h / 6.0
        for i in range(1, n):
            t = (i - 1) * hh
            f_a, f_m, f_b = fm * math.cos(ww * t), fm * math.cos(ww * (t + h2)), fm * math.cos(ww * (t + hh))
            k1x, k1v = v, c1 * v + c2 * x + f_a
            xm, vm = x + h2 * k1x, v + h2 * k1v
            k2x, k2v = vm, c1 * vm + c2 * xm + f_m
            xm, vm = x + h2 * k2x, v + h2 * k2v
            k3x, k3v = vm, c1 * vm + c2 * xm + f_m
            xe, ve = x + hh * k3x, v + hh * k3v
            k4x, k4v = ve, c1 * ve + c2 * xe + f_b
            x += h6 * (k1x + 2 * k2x + 2 * k3x + k4x)
            v += h6 * (k1v + 2 * k2v + 2 * k3v + k4v)
            X[i], V[i] = x, v
        self.X, self.V, self.n = X, V, n
        self.T = np.arange(n) * hh
        self.A = c1 * V + c2 * X + fm * np.cos(ww * self.T)

    def _herm(self, P, Mx, tau):
        if tau <= 0.0:
            return float(P[0])
        s = tau / self.h
        i = min(int(s), self.n - 2)
        u = s - i
        hh = self.h
        p0, p1, m0, m1 = P[i], P[i + 1], Mx[i] * hh, Mx[i + 1] * hh
        u2 = u * u
        u3 = u2 * u
        return float((2 * u3 - 3 * u2 + 1) * p0 + (u3 - 2 * u2 + u) * m0 + (-2 * u3 + 3 * u2) * p1 + (u3 - u2) * m1)

    def x(self, tau):
        return self._herm(self.X, self.V, tau)

    def v(self, tau):
        return self._herm(self.V, self.A, tau)

    def __call__(self, tau):
        return self.x(tau)

    def energia(self, tau):
        """E = ½ m v² + ½ k x² (J)."""
        return 0.5 * self.m * self.v(tau) ** 2 + 0.5 * self.k * self.x(tau) ** 2

    def forca(self, tau):
        """Força que chega ao bloco pelo motor: F = F₀ cos ωτ (N)."""
        return self.f0 * math.cos(self.w * tau)

    def picos(self, t0=0.0, t1=None):
        out = []
        V = self.V
        i0 = int(t0 / self.h) + 1
        i1 = self.n - 1 if t1 is None else min(self.n - 1, int(t1 / self.h))
        for i in range(i0, i1):
            if V[i - 1] > 0.0 >= V[i] and self.X[i] > 0.0:
                u = V[i - 1] / (V[i - 1] - V[i])
                tp = (i - 1 + u) * self.h
                out.append((tp, self.x(tp)))
        return out

    def amp_final(self, t0):
        return float(np.max(np.abs(self.X[int(t0 / self.h):])))


_C = {}


def integ(w, b=B, x0=0.0, v0=0.0, tmax=30.0, D_=D, nome=""):
    key = (round(w, 6), round(b, 6), round(x0, 6), round(v0, 6), round(tmax, 2), round(D_, 6))
    if key not in _C:
        _C[key] = IntegForc(w, b, x0, v0, tmax, f0=K * D_, nome=nome)
    return _C[key]


def integ_estac(w, b=B, tmax=30.0, D_=D, nome=""):
    """Partindo já no regime estacionário (x(0), ẋ(0) do x_p): sem transiente."""
    return integ(w, b, xp(0.0, w, b, D_), vp(0.0, w, b, D_), tmax, D_, nome)


def integ_livre(x0, b=B, tmax=30.0, v0=0.0, nome=""):
    """Oscilação livre amortecida (motor parado): mesma EDO com F₀ = 0."""
    key = ("livre", round(x0, 6), round(b, 6), round(v0, 6), round(tmax, 2))
    if key not in _C:
        _C[key] = IntegForc(0.0, b, x0, v0, tmax, f0=0.0, nome=nome)
    return _C[key]


if __name__ == "__main__":
    print(f"W0={W0:.4f} T0={T0:.4f} F0={F0}")
    for nm, b in (("água", B_AGUA), ("ar", B_AR)):
        print(f"{nm}: Q={qf(b):.3f} Δω={b / M:.3f} ω±={[round(x, 4) for x in wpm(b)]} τ_E={tau_e(b):.3f} "
              f"A(ω0)={amp(W0, b) * 100:.3f} cm P_máx={pmax(b):.4f} W")
        for D_ in (D_H1,):
            print(f"   D=0,5 cm: no ritmo {amp(W0, b, D_) * 100:.3f} cm; 0,95ω0 {amp(W95, b, D_) * 100:.3f} cm "
                  f"({amp(W95, b, D_) / amp(W0, b, D_) * 100:.1f} %)")
        lv = integ_livre(0.10, b, tmax=40)
        pk = lv.picos()
        print(f"   livre de 10 cm: 8º pico {pk[7][1] * 100:.3f} cm em t={pk[7][0]:.3f}")
    ig = integ_estac(W0, B_AGUA, tmax=20)
    E = [ig.energia(t) for t in np.linspace(5, 10, 400)]
    print(f"E no ritmo: {min(E):.5f}…{max(E):.5f} J")
