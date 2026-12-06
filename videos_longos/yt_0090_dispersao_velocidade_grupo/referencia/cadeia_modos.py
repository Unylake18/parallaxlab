"""cadeia_modos.py · EP. 18 · movimento EXATO da cadeia de contas (e da água e da corda lisa) pela soma de modos.
Copiar para videos_longos/yt_0090_dispersao_velocidade_grupo/ e importar no kit (k90.py). Só numpy.

Física (congelada, proposta §(c)): F_T = 2,0 N, a = 0,10 m, m = 0,20 kg ⇒ ω₀ = 10 rad/s, v = ω₀a = 1,0 m/s.
  cadeia:  ω(k) = 2ω₀ sen(|k|a/2)      lisa: ω = v k      água profunda: ω = √(g k), g = 9,8 m/s²
Pacote: ψ(x,0) = A e^{−(x−x₀)²/2σ²} e^{ik₀x}; y = Re ψ; envoltória = |ψ|.
Cada componente de Fourier anda com e^{−iω(k)t}, ω ≥ 0: é a solução exata da cadeia linear (m ÿ_j = (F_T/a)(y_{j+1} − 2y_j + y_{j−1})).
v2: ω(k) sem sign(k). Para k₀ longe de π/a (todos os trens que andam) nada muda; no ziguezague (k₀ = π/a, B3-3) ψ₀ é real nas contas,
o espectro se divide em ±π/a e o sign(k) criava um salto de +20 para −20 rad/s que partia o trem em dois. Sem ele: onda parada, contas
soltas do repouso, centro fixo em x₀ e envoltória só alargando (autoteste abaixo).
Fila: trens idênticos lançados pela mão em intervalos fixos (superposição exata), para a cena nunca ficar sem trem.
Domínio periódico longo (padrão 60 m) ⇒ nada volta para a tela durante a cena. x em metros (posição ao longo da corda).
"""
import numpy as np

FT, A_ESP, M_CONTA, G = 2.0, 0.10, 0.20, 9.8
W0 = np.sqrt(FT / (M_CONTA * A_ESP)); V = W0 * A_ESP

def w_cadeia(k): return 2 * W0 * np.abs(np.sin(k * A_ESP / 2))   # v2: sem sign(k) (contínua e de derivada nula em k = ±π/a)
def w_lisa(k): return V * k
def w_agua(k): return np.sqrt(G * np.abs(k))
REL = {"cadeia": w_cadeia, "lisa": w_lisa, "agua": w_agua}

class Pacote:
    """Pré-calcula o espectro; .em(t) devolve (xs, y, env, ydot). dx = espaçamento das amostras
    (cadeia: dx = a = 0,10 m, uma amostra por conta; água e corda lisa: dx = 0,02 m para curva lisa)."""
    def __init__(self, lam, sig, x0, rel="cadeia", dx=A_ESP, L=60.0, amp=0.05, x_min=-20.0):
        n = int(round(L / dx)); self.xs = x_min + np.arange(n) * dx
        k0 = 2 * np.pi / lam
        psi0 = amp * np.exp(-(self.xs - x0) ** 2 / (2 * sig ** 2)) * np.exp(1j * k0 * self.xs)
        self.kk = 2 * np.pi * np.fft.fftfreq(n, d=dx); self.om = REL[rel](self.kk)
        self.C = np.fft.fft(psi0)
    def em(self, t):
        f = self.C * np.exp(-1j * self.om * t)
        ps = np.fft.ifft(f); psd = np.fft.ifft(-1j * self.om * f)
        return self.xs, np.real(ps), np.abs(ps), np.real(psd)

class Fila:
    """v2: trens idênticos mandados pela mão um atrás do outro (superposição exata de Pacotes; a cadeia é linear).
    O trem n parte de x₀ − n·D, isto é, passa pela conta 0 n·D/v_g segundos depois do primeiro. D ≥ largura do palco + 6σ
    para que nunca haja dois trens se misturando na tela. centros(t) devolve os centros dos trens que estão no palco [x_ini, x_fim]."""
    def __init__(self, lam, sig, x0, D, n=8, rel="cadeia", dx=A_ESP, L=120.0, amp=0.05, x_min=-80.0):
        self.ps = [Pacote(lam, sig, x0 - i * D, rel, dx, L, amp, x_min) for i in range(n)]
        self.x0, self.D = x0, D; self.xs = self.ps[0].xs
    def em(self, t):
        ys = [p.em(t) for p in self.ps]
        xs = ys[0][0]; y = sum(r[1] for r in ys); yd = sum(r[3] for r in ys)
        return xs, y, [r[2] for r in ys], yd       # envs: uma envoltória por trem (para o ponto ciano de cada um)
    def centros(self, t, x_ini=0.0, x_fim=6.0):
        out = []
        for p in self.ps:
            xs, _, env, _ = p.em(t); c = centro_grupo(xs, env)
            if x_ini - 0.5 <= c <= x_fim + 0.5 and env.max() > 0.2 * p.em(0)[2].max(): out.append(c)
        return out

def centro_grupo(xs, env):
    """máximo da envoltória, com interpolação parabólica (é aqui que fica o ponto ciano)."""
    q = int(np.argmax(env))
    if 0 < q < len(env) - 1:
        d = .5 * (env[q - 1] - env[q + 1]) / (env[q - 1] - 2 * env[q] + env[q + 1]); return xs[q] + d * (xs[1] - xs[0])
    return xs[q]

def cristas(xs, y):
    """posições (m) de todos os máximos locais positivos, interpolados."""
    out = []
    for q in range(1, len(y) - 1):
        if y[q] > y[q - 1] and y[q] >= y[q + 1] and y[q] > 0:
            d = .5 * (y[q - 1] - y[q + 1]) / (y[q - 1] - 2 * y[q] + y[q + 1]); out.append((xs[q] + d * (xs[1] - xs[0]), y[q]))
    return out

class SeguidorCrista:
    """ponto âmbar: segue UMA crista quadro a quadro (a mais perto da previsão x + v_φ·dt).
    Quando a amplitude da crista cai abaixo de `apaga` × máximo do pacote, o ponto apaga (a crista 'sumiu' na frente)."""
    def __init__(self, x_ini, vphi, apaga=0.18):
        self.x = x_ini; self.vphi = vphi; self.apaga = apaga; self.vivo = True
    def passo(self, xs, y, env, dt):
        if not self.vivo: return None
        cs = cristas(xs, y)
        if not cs: self.vivo = False; return None
        alvo = self.x + self.vphi * dt
        x, h = min(cs, key=lambda c: abs(c[0] - alvo)); self.x = x
        if h < self.apaga * env.max(): self.vivo = False; return None
        return x, h

def energia_por_conta(y, yd):
    """K + U por conta (U = metade da energia de cada fio para cada conta). Barras instantâneas."""
    K = .5 * M_CONTA * yd ** 2; dU = .5 * FT / A_ESP * (np.roll(y, -1) - y) ** 2
    return K, .5 * (dU + np.roll(dU, 1))

def energia_media(env, k0):
    """contorno liso = energia média num período por conta ≈ ½ m ω² |ψ|² (é o 'morro' que anda com v_g)."""
    return .5 * M_CONTA * w_cadeia(k0) ** 2 * env ** 2

def evanescente(t, f=4.0, n=61, amp=0.05, rampa=1.5):
    """acima do teto (B3-3): y_j = A (−1)^j r^j cos(ωt) · s(t), r = e^{−κa}, cosh κa = ω²/2ω₀² − 1 (4,0 Hz ⇒ r = 0,25).
    s(t) = rampa suave de 0 a 1 em `rampa` segundos (sem transiente: perfil estacionário)."""
    w = 2 * np.pi * f; r = np.exp(-np.arccosh(w ** 2 / (2 * W0 ** 2) - 1)); j = np.arange(n)
    s = np.clip(t / rampa, 0, 1); s = s * s * (3 - 2 * s)
    return j * A_ESP, amp * s * (-1.0) ** j * r ** j * np.cos(w * t)

def duas_ondas(t, x, lam1=0.38, lam2=0.42, xc=0.0, amp=0.025, rel="cadeia"):
    """B2-1/B2-2: y₁ + y₂ (amplitude de cada uma = 2,5 cm ⇒ soma até 5,0 cm), em fase em x = xc no instante 0."""
    k1, k2 = 2 * np.pi / lam1, 2 * np.pi / lam2; w = REL[rel]
    y1 = amp * np.cos(k1 * (x - xc) - w(k1) * t); y2 = amp * np.cos(k2 * (x - xc) - w(k2) * t)
    env = 2 * amp * np.abs(np.cos((k1 - k2) / 2 * (x - xc) - (w(k1) - w(k2)) / 2 * t))
    return y1, y2, y1 + y2, env

if __name__ == "__main__":   # autoteste: velocidades medidas
    P = Pacote(.40, .50, 0.0); ts = np.linspace(0, 6, 61); cg = []
    for t in ts:
        xs, y, env, _ = P.em(t); cg.append(centro_grupo(xs, env))
    print("v_g medido (centro da envoltória): %.3f m/s (teoria 0,707)" % np.polyfit(ts, cg, 1)[0])
    xs, y, env, _ = P.em(2.0); S = SeguidorCrista(min(cristas(xs, y), key=lambda c: abs(c[0] - centro_grupo(xs, env)))[0], 0.90)
    tr = []
    for t in np.arange(2.0, 3.01, 1 / 15):
        xs, y, env, _ = P.em(t); r = S.passo(xs, y, env, 1 / 15)
        if r: tr.append((t, r[0]))
    tr = np.array(tr); print("v_φ medido (uma crista): %.3f m/s (teoria 0,900)" % np.polyfit(tr[:, 0], tr[:, 1], 1)[0])
    Pw = Pacote(1.0, 1.2, 0.0, rel="agua", dx=.02, L=80); cg = []
    for t in ts:
        xs, y, env, _ = Pw.em(t); cg.append(centro_grupo(xs, env))
    print("água λ = 1,0 m: v_g medido %.3f m/s (teoria 0,62)" % np.polyfit(ts, cg, 1)[0])
    _, ye = evanescente(10.0); print("evanescente: |y₁/y₀| = %.3f (teoria 0,25)" % abs(ye[1] / ye[0]))
    Pz = Pacote(.20, .60, 3.0, L=60); dz = []; lz = []
    for t in ts:
        xs, y, env, _ = Pz.em(t); dz.append(centro_grupo(xs, env)); w = y ** 2 + 0 * xs
        lz.append(np.sqrt(np.sum((xs - 3.0) ** 2 * env ** 2) / np.sum(env ** 2)))
    print("ziguezague: deriva máx. do centro %.4f m em 6 s (meta < 0,03); largura rms %.2f → %.2f m" % (np.max(np.abs(np.array(dz) - 3.0)), lz[0], lz[-1]))
    xs, y0, _, yd0 = Pz.em(0.0); print("ziguezague: velocidade inicial máx. %.2e m/s (solto do repouso)" % np.abs(yd0).max())
    F = Fila(.40, .50, -1.5, D=6.5); c = [len(F.centros(t)) for t in np.arange(0, 60, .5)]
    print("fila (H1/B3-2): trens no palco em 60 s: mín %d, máx %d; período de lançamento %.1f s" % (min(c[3:]), max(c), 6.5 / 0.707))
