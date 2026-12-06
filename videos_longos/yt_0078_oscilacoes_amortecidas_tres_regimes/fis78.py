"""yt_0078 · Física exata do oscilador amortecido: parâmetros congelados e integrador RK4 (h = 1/480 s ≤ 1/240 s) + Hermite cúbico."""
import math
import numpy as np

# ── parâmetros congelados da bancada (proposta §2.12 e §6) ─────────────────────
M_BLOCO = 0.50                                    # kg
K_MOLA = 20.0                                     # N/m
W0 = math.sqrt(K_MOLA / M_BLOCO)                  # √40 ≈ 6,32455532 rad/s
T0 = 2 * math.pi / W0                             # ≈ 0,9934588 s
BC = 2 * math.sqrt(K_MOLA * M_BLOCO)              # 2√10 ≈ 6,32455532 kg/s
X0_H1 = 0.10                                      # 10 cm = 0,10 m
E0 = 0.5 * K_MOLA * X0_H1 ** 2                    # 0,10 J

GAM = {
    "ÁGUA": 0.40,                                 # b = 0,40 kg/s ⇒ γ = b/(2m) = 0,40 s⁻¹
    "ÓLEO": W0,                                   # b = b_c = 6,3246 kg/s ⇒ γ = ω₀
    "MEL": 25.0,                                  # b = 25 kg/s ⇒ γ = 25 s⁻¹
    "OTIMO": 0.8265 * W0,                         # 83 % do crítico (sobrepasso 0,99 % < 1 mm → entra de vez em 0,663 s)
}
B_LIQ = {k: 2.0 * M_BLOCO * g for k, g in GAM.items()}

# ── parâmetros do carro (Sears Ex. 13.6) ───────────────────────────────────────
M_CARRO = 1100.0                                  # kg
K_CARRO = 3.5e4                                   # N/m
W0_CARRO = math.sqrt(K_CARRO / M_CARRO)           # ≈ 5,64076 rad/s
T0_CARRO = 2 * math.pi / W0_CARRO                 # ≈ 1,11389 s
BC_CARRO = 2 * math.sqrt(K_CARRO * M_CARRO)       # ≈ 12.409,67 kg/s
GAM_CARRO = {
    "GASTO": 0.10 * W0_CARRO,                     # subcrítico: quica
    "NO PONTO": 0.90 * W0_CARRO,                  # crítico ou ligeiramente abaixo
    "DURO": 2.40 * W0_CARRO,                      # supercrítico: lento demais
}

# ── parâmetros da espiral 3D (B5-1) ────────────────────────────────────────────
GAM_ESP = {
    "sub": 0.15 * W0,
    "crit": W0,
    "sup": 2.0 * W0,
    "mhs": 0.0,
}


class IntegAmort:
    """Integra x'' + 2γ x' + ω₀² x = 0 por RK4 (passo h = 1/480 s ≤ 1/240 s), com interpolação Hermite cúbica para x(t) e v(t)."""

    def __init__(self, gamma, w0=W0, x0=X0_H1, v0=0.0, tmax=20.0, h=1 / 480, nome=""):
        self.gamma = float(gamma)
        self.w0 = float(w0)
        self.x0 = float(x0)
        self.v0 = float(v0)
        self.tmax = float(tmax)
        self.h = float(h)
        self.nome = nome
        n = int(round(tmax / h)) + 2
        X = np.empty(n, dtype=float)
        V = np.empty(n, dtype=float)
        x, v = self.x0, self.v0
        X[0], V[0] = x, v
        c1, c2 = -2.0 * self.gamma, -(self.w0 ** 2)
        hh = self.h
        h2 = 0.5 * hh
        h6 = hh / 6.0
        for i in range(1, n):
            k1x, k1v = v, c1 * v + c2 * x
            xm, vm = x + h2 * k1x, v + h2 * k1v
            k2x, k2v = vm, c1 * vm + c2 * xm
            xm, vm = x + h2 * k2x, v + h2 * k2v
            k3x, k3v = vm, c1 * vm + c2 * xm
            xe, ve = x + hh * k3x, v + hh * k3v
            k4x, k4v = ve, c1 * ve + c2 * xe
            x += h6 * (k1x + 2.0 * k2x + 2.0 * k3x + k4x)
            v += h6 * (k1v + 2.0 * k2v + 2.0 * k3v + k4v)
            X[i], V[i] = x, v
        self.X, self.V, self.n = X, V, n
        self.T = np.arange(n, dtype=float) * hh

    def x(self, tau):
        if tau <= 0.0:
            return self.x0
        s = tau / self.h
        i = min(int(s), self.n - 2)
        u = s - i
        hh = self.h
        p0, p1 = self.X[i], self.X[i + 1]
        m0, m1 = self.V[i] * hh, self.V[i + 1] * hh
        u2 = u * u
        u3 = u2 * u
        return float((2 * u3 - 3 * u2 + 1) * p0 + (u3 - 2 * u2 + u) * m0 + (-2 * u3 + 3 * u2) * p1 + (u3 - u2) * m1)

    def v(self, tau):
        if tau <= 0.0:
            return self.v0
        s = tau / self.h
        i = min(int(s), self.n - 2)
        u = s - i
        hh = self.h
        p0, p1 = self.V[i], self.V[i + 1]
        a0 = -2.0 * self.gamma * p0 - (self.w0 ** 2) * self.X[i]
        a1 = -2.0 * self.gamma * p1 - (self.w0 ** 2) * self.X[i + 1]
        m0, m1 = a0 * hh, a1 * hh
        u2 = u * u
        u3 = u2 * u
        return float((2 * u3 - 3 * u2 + 1) * p0 + (u3 - 2 * u2 + u) * m0 + (-2 * u3 + 3 * u2) * p1 + (u3 - u2) * m1)

    def a(self, tau):
        return -2.0 * self.gamma * self.v(tau) - (self.w0 ** 2) * self.x(tau)

    def energia(self, tau, m=M_BLOCO, k=K_MOLA):
        xx, vv = self.x(tau), self.v(tau)
        return 0.5 * m * vv * vv, 0.5 * k * xx * xx

    def __call__(self, tau):
        return self.x(tau)

    def amostra(self, ts):
        ts = np.asarray(ts, dtype=float)
        xs = np.array([self.x(t) for t in ts])
        vs = np.array([self.v(t) for t in ts])
        return xs, vs

    def picos_pos(self, nmax=6):
        """Instantes e valores dos máximos locais positivos (v passa de + para −)."""
        v = self.V
        out = []
        for i in range(1, self.n - 1):
            if v[i - 1] > 0.0 and v[i] <= 0.0 and self.X[i] > 0.0:
                u = v[i - 1] / (v[i - 1] - v[i])
                tp = (i - 1 + u) * self.h
                out.append((tp, self.x(tp)))
                if len(out) >= nmax:
                    break
        return out

    def zeros_v(self, tmax=None):
        """Instantes em que v = 0 (pontos de volta), incluindo t = 0 se v0 = 0."""
        v = self.V
        out = [0.0] if abs(self.v0) < 1e-12 else []
        lim = self.n - 1 if tmax is None else min(self.n - 1, int(tmax / self.h) + 1)
        for i in range(1, lim):
            if v[i - 1] * v[i] <= 0.0 and v[i - 1] != v[i]:
                u = abs(v[i - 1]) / (abs(v[i - 1]) + abs(v[i]))
                tz = (i - 1 + u) * self.h
                if not out or tz - out[-1] > 0.05:
                    out.append(tz)
        return out

    def tempo_faixa(self, lim=0.001):
        """Último instante fora de |x| <= lim (tempo até entrar DE VEZ na faixa ±lim)."""
        fora = np.nonzero(np.abs(self.X) > lim)[0]
        if not len(fora):
            return 0.0
        i = int(fora[-1])
        if i >= self.n - 1:
            return float(self.T[-1])
        return float((i + 0.5) * self.h)

    def primeiro_zero_x(self):
        """Primeiro instante em que x cruza 0 (None se nunca cruza)."""
        x = self.X
        for i in range(1, self.n):
            if x[i - 1] * x[i] <= 0.0 and x[i - 1] != x[i]:
                u = abs(x[i - 1]) / (abs(x[i - 1]) + abs(x[i]))
                return float((i - 1 + u) * self.h)
        return None


def raizes_caract(gamma, w0=W0):
    """Raízes da equação característica r² + 2γr + ω₀² = 0 via np.roots, ordenadas de modo contínuo."""
    r = np.roots([1.0, 2.0 * float(gamma), float(w0) ** 2])
    if abs(r[0].imag) > 1e-9 or abs(r[1].imag) > 1e-9:
        r = sorted(r, key=lambda z: -z.imag)     # [r_+ (imag > 0), r_- (imag < 0)]
    else:
        r = sorted(r, key=lambda z: -z.real)     # [r_1 (mais perto de 0), r_2 (mais negativa)]
    return complex(r[0]), complex(r[1])


# ── cache dos integradores principais ──────────────────────────────────────────
_CACHE = {}


def integ_liq(nome, x0=X0_H1, v0=0.0, tmax=20.0):
    key = (nome, round(x0, 6), round(v0, 6), round(tmax, 2))
    if key not in _CACHE:
        _CACHE[key] = IntegAmort(GAM[nome], W0, x0=x0, v0=v0, tmax=tmax, nome=nome)
    return _CACHE[key]


def integ_esp(nome, tmax=8.5):
    key = ("esp", nome, round(tmax, 2))
    if key not in _CACHE:
        _CACHE[key] = IntegAmort(GAM_ESP[nome], W0, x0=X0_H1, v0=0.0, tmax=tmax, nome=f"esp_{nome}")
    return _CACHE[key]


if __name__ == "__main__":
    ag = integ_liq("ÁGUA", tmax=15.0)
    ol = integ_liq("ÓLEO", tmax=15.0)
    me = integ_liq("MEL", tmax=15.0)
    ot = integ_liq("OTIMO", tmax=15.0)
    pks = ag.picos_pos(3)
    raz = pks[1][1] / pks[0][1]
    wd = math.sqrt(W0 ** 2 - GAM["ÁGUA"] ** 2)
    print(f"W0 = {W0:.4f} rad/s, wd(água) = {wd:.4f} rad/s")
    print(f"Faixa ±1 mm: óleo={ol.tempo_faixa():.4f}s, mel={me.tempo_faixa():.4f}s, água={ag.tempo_faixa():.4f}s, 83%={ot.tempo_faixa():.4f}s")
    print(f"Primeiro zero x: água={ag.primeiro_zero_x():.4f}s, óleo={ol.primeiro_zero_x()}, mel={me.primeiro_zero_x()}")
    print(f"Razão picos água: {raz:.4f} (picos: {pks[:2]})")
    print(f"Em t=2,1 s: água={ag.x(2.1)*100:.2f}cm (env={10*math.exp(-0.4*2.1):.2f}cm), óleo={ol.x(2.1)*100:.4f}cm, mel={me.x(2.1)*100:.2f}cm")
