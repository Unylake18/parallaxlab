"""yt_0074 · versão do fundo oficial da Física II sem a retícula (só para a troca de opacidade durante o 3D, §4.4 do handoff).
Por cima do fundo, esta imagem com opacidade 0,75 deixa a retícula a ~25 %; com opacidade 0 o fundo fica intacto.
Saídas: fundo_sem_reticula_1920x1080.png e fundo_sem_reticula_960x540.png na unidade (o asset global não muda)."""
from pathlib import Path

import numpy as np
from PIL import Image

AQUI = Path(__file__).resolve().parent
ROOT = AQUI.parents[1]


def limpa(a, passo, cx, cy, w):
    a = a.astype(float).copy()
    H, W, _ = a.shape
    cols = [c for c in range(cx % passo, W, passo)]
    rows = [r for r in range(cy % passo, H, passo)]
    for c in cols:
        l, r = max(0, c - w - 1), min(W - 1, c + w + 1)
        for k in range(c - w, c + w + 1):
            if 0 <= k < W and k not in (l, r):
                u = (k - l) / (r - l)
                a[:, k] = a[:, l] * (1 - u) + a[:, r] * u
    for c in rows:
        l, r = max(0, c - w - 1), min(H - 1, c + w + 1)
        for k in range(c - w, c + w + 1):
            if 0 <= k < H and k not in (l, r):
                u = (k - l) / (r - l)
                a[k] = a[l] * (1 - u) + a[r] * u
    return np.clip(a, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    for W, H, passo, w in ((1920, 1080, 120, 1), (960, 540, 60, 1)):
        a = np.asarray(Image.open(ROOT / f"assets/fisica2/fundo_fisica2_{W}x{H}.png").convert("RGB"))
        b = limpa(a, passo, W // 2, H // 2, w)
        Image.fromarray(b).save(AQUI / f"fundo_sem_reticula_{W}x{H}.png")
        d = np.abs(a.astype(int) - b.astype(int)).sum(2)
        print(W, H, "px alterados", int((d > 0).sum()), "dif máx", int(d.max()))
