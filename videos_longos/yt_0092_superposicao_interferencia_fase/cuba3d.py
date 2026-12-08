"""yt_0092 · camada Three.js da cuba (H1 e S1): câmera calculada aqui e enviada no spec; a MESMA projeção prende
réguas e rótulos do Manim (alinhamento por construção, conferido contra o proj() do Three.js no QA).
Mundo em u: X = x, Z = −y, altura Y = 3 × deslocamento real (A = 4,0 mm = 0,133 u)."""
from a92 import *  # noqa: F401,F403

FOV = 24.0
HA = 0.4 / 3.0 * 1.5                     # amplitude de uma fonte na tela 3D (u): ALTURA AMPLIADA 1,5×
DTOP = 4.5 / math.tan(math.radians(FOV / 2))
T_H1 = np.array([-4.0, -0.6, -0.7])      # alvo da câmera no gancho (abaixo do plano: a cuba sobe na tela)
D_H1 = 15.0


def camera(el, tgt=T_H1, D=D_H1):
    el_ = math.radians(el)
    tgt = np.asarray(tgt, float)
    pos = tgt + D * np.array([0.0, math.sin(el_), math.cos(el_)])
    up = np.array([0.0, math.cos(el_), -math.sin(el_)])
    return dict(pos=[round(float(v), 5) for v in pos], tgt=[round(float(v), 5) for v in tgt],
                up=[round(float(v), 6) for v in up], fov=FOV)


def camera_s1(p, el0):
    """S1: de onde o H1 terminou (el0) até a vista de cima exata (p = 1): alvo → origem, distância → DTOP."""
    q = p * p * (3 - 2 * p)
    el = el0 + (90.0 - el0) * q
    tgt = T_H1 * (1 - q)
    D = D_H1 + (DTOP - D_H1) * q
    return camera(el, tgt, D)


def proj(cam, X, Y, Z):
    """Ponto do mundo → tela do Manim (u), câmera em perspectiva (fov vertical), igual ao Three.js."""
    C, T, U = (np.asarray(cam[k], float) for k in ("pos", "tgt", "up"))
    f = T - C
    f /= np.linalg.norm(f)
    r = np.cross(f, U)
    r /= np.linalg.norm(r)
    u = np.cross(r, f)
    d = np.array([X, Y, Z], float) - C
    zc = d @ f
    th = math.tan(math.radians(cam["fov"] / 2))
    return np.array([(d @ r) / (zc * th * 16 / 9) * 8.0, (d @ u) / (zc * th) * 4.5])


def h_agua(p, t, dphi=0.0):
    r1, r2 = np.hypot(*(np.asarray(p) - F1)), np.hypot(*(np.asarray(p) - F2))
    return HA * (math.cos(OMT * t - KU * r1) + math.cos(OMT * t - KU * r2 - dphi))


class Cuba3D(Camada3D):
    """Camada3D com fallback próprio (spec do yt_0092: t, cam, mix)."""

    def _arr(self, k, spec):
        from PIL import Image as _PI
        pasta = CUBA / ("out_1080" if self.hd else "out_540")
        f = pasta / f"{k}.png"
        if not f.exists() and self.hd:
            c_ = self._c()
            falta = AQUI / "qa_ped" / f"{c_.lote}_falta1080.json"
            falta.parent.mkdir(exist_ok=True)
            lst = json.loads(falta.read_text(encoding="utf-8")) if falta.exists() else []
            if spec not in lst:
                lst.append(spec)
                falta.write_text(json.dumps(lst), encoding="utf-8")
            f = CUBA / "out_540" / f"{k}.png"
        if not f.exists():
            print(f"[3d-faltou] {spec}")
            return np.zeros((9, 16, 4), np.uint8)
        return np.array(_PI.open(str(f)).convert("RGBA"))
