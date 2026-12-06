"""yt_0079 · Física exata do oscilador forçado: valores congelados, integrador RK4 (h = 1/480 s ≤ 1/240 s)
com interpolação Hermite cúbica, e as fórmulas fechadas A(ω), δ(ω), x_p(t).
EDO: m ẍ + b ẋ + k x = F₀ cos ωt  ⇔  ẍ + 2γ ẋ + ω₀² x = (F₀/m) cos ωt."""
import math

import numpy as np

# ── valores congelados (proposta §1 e §2) ──────────────────────────────────────
M = 0.50                       # kg
K = 20.0                       # N/m
W0 = math.sqrt(K / M)          # √40 = 6,3246 rad/s
T0 = 2 * math.pi / W0          # 0,9935 s
D = 0.02                       # m (curso da mão)
F0 = K * D                     # 0,40 N
B = 0.40                       # kg/s
GAMMA = B / (2 * M)            # 0,40 s⁻¹
WD = math.sqrt(W0 ** 2 - GAMMA ** 2)
U_CM = 12.0                    # 1 u da bancada = 12 cm
U_M = 0.12                     # 1 u = 0,12 m

W_DEVAGAR, W_RAPIDO, W_B41, W_BAT = 2.0, 15.0, 4.0, 5.0


def amp(w, b=B, m=M, k=K, f0=F0):
    """A(ω) = F₀/√((k − mω²)² + (bω)²) em metros."""
    return f0 / math.sqrt((k - m * w * w) ** 2 + (b * w) ** 2)


def atraso(w, b=B, m=M, k=K):
    """δ(ω) ∈ [0, π]: atraso do bloco em relação ao motor."""
    return math.atan2(b * w, k - m * w * w)


def xp(t, w, b=B):
    """Solução estacionária x_p(t) = A cos(ωt − δ)."""
    return amp(w, b) * math.cos(w * t - atraso(w, b))


def vp(t, w, b=B):
    return -w * amp(w, b) * math.sin(w * t - atraso(w, b))


def b_fam(c):
    """Família do Sears: b = c·√(km)."""
    return c * math.sqrt(K * M)


class IntegForc:
    """Integra ẍ + 2γẋ + ω₀²x = (F₀/m) cos(ωt) por RK4 (h = 1/480 s), Hermite cúbico em x e v."""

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

    def picos(self, t0=0.0, t1=None):
        """Máximos locais positivos (v passa de + para −)."""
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


def integ(w, b=B, x0=0.0, v0=0.0, tmax=30.0, nome=""):
    key = (round(w, 6), round(b, 6), round(x0, 6), round(v0, 6), round(tmax, 2))
    if key not in _C:
        _C[key] = IntegForc(w, b, x0, v0, tmax, nome=nome)
    return _C[key]


def integ_estac(w, b=B, tmax=30.0, nome=""):
    """Partindo já no regime estacionário (x(0), ẋ(0) do x_p): sem transiente."""
    return integ(w, b, xp(0.0, w, b), vp(0.0, w, b), tmax, nome)


def omega_pico(b=B, m=M, k=K):
    v = k / m - b * b / (2 * m * m)
    return math.sqrt(v) if v > 0 else None


if __name__ == "__main__":
    print(f"W0={W0:.4f} T0={T0:.4f} F0={F0} γ={GAMMA} ωd={WD:.4f}")
    for w in (2, W0, 15, 4, 5):
        print(f"ω={w:.3f}: A={amp(w)*100:.3f} cm δ={math.degrees(atraso(w)):.2f}°")
    for nm, w in (("dev", 2.0), ("rap", 15.0), ("w0", W0), ("w4", 4.0), ("w5", 5.0)):
        ig = integ_estac(w, tmax=20)
        print(nm, "estac. máx", round(ig.amp_final(10) * 100, 3), "cm (fórmula", round(amp(w) * 100, 3), ")")
    ig = integ(W0, tmax=30)
    pk = ig.picos()
    print("ressonância do repouso, picos (cm):", [round(p[1] * 100, 2) for p in pk[:8]])
    t15 = next(tp for tp, xx in pk if xx > 0.15)
    print(f"passa de 15 cm em {t15:.2f} s; inclinação inicial ≈ {F0 / (2 * M * W0) * 100:.3f} cm/s")
    err = max(abs(xx - (F0 / (B * W0)) * (1 - math.exp(-GAMMA * tp))) for tp, xx in pk)
    print(f"envelope: erro máx {err*100:.3f} cm")
    ig0 = integ(5.0, b=0.0, tmax=20)
    pk0 = ig0.picos()
    print("sem atrito ω=5: máx", round(max(p[1] for p in pk0) * 100, 2), "cm; período bat", round(2 * math.pi / (W0 - 5), 3))
    a = integ(4.0, x0=0, v0=0, tmax=25); bb = integ(4.0, x0=0.10, v0=0, tmax=25); c = integ(4.0, x0=-0.05, v0=0.5, tmax=25)
    print("B4-2 aos 20 s: dif máx (mm)", round(max(abs(a.x(20) - bb.x(20)), abs(a.x(20) - c.x(20))) * 1000, 4))
    print("ω_pico", omega_pico(), "A_max", amp(omega_pico()) * 100)
    for cc in (0.2, 0.4, 0.7, 1.0, 2.0):
        bb_ = b_fam(cc)
        wp = omega_pico(bb_)
        print(f"família {cc}: pico {amp(wp, bb_) / D if wp else amp(0, bb_) / D:.3f}·D em {wp / W0 if wp else 0:.3f} ω₀")
