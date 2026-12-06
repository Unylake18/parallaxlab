"""10 fundos candidatos para a Física II (Oscilações e Ondas). Todos PARADOS (imagem da câmera), 1920x1080.
uso: python gerar_fundos.py <pasta_saida>  -> fundos/NN_nome.png, teste/NN_nome.png (com conteúdo por cima) e comparacao_fundos_v5.jpg"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(sys.argv[1]); (OUT / "fundos").mkdir(parents=True, exist_ok=True); (OUT / "teste").mkdir(exist_ok=True)
W, H = 1920, 1080
yy, xx = np.mgrid[0:H, 0:W].astype(float)
U = xx / W; V = yy / H
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
rng = np.random.default_rng(7)


def grad(*paradas):
    """degradê vertical por paradas [(pos, hex)]"""
    img = np.zeros((H, W, 3))
    ps = [(p, rgb(c)) for p, c in paradas]
    for (p0, c0), (p1, c1) in zip(ps, ps[1:]):
        m = (V >= p0) & (V <= p1); t = ((V - p0) / (p1 - p0))[..., None]
        img = np.where(m[..., None], c0 + (c1 - c0) * t, img)
    return img


def vinheta(img, f=.10):
    r = np.hypot(U - .5, V - .5) / np.hypot(.5, .5)
    return img * (1 - f * r ** 2)[..., None]


def soma(img, mask, cor, a):
    return img * (1 - a * mask[..., None]) + rgb(cor) * (a * mask[..., None])


def estrelas(img, dens=14400, amin=.12, amax=.26):
    m = np.zeros((H, W))
    for _ in range(int(W * H / dens)):
        x, y = int(rng.uniform(0, W - 2)), int(rng.uniform(0, H * .93)); s = 1 if rng.uniform() < .7 else 2
        m[y:y + s, x:x + s] = rng.uniform(amin, amax)
    return img * (1 - m[..., None]) + 255 * m[..., None]


def linha(dist, w):          # traço suave de largura w px a partir de uma distância
    return np.clip(1 - np.abs(dist) / w, 0, 1)


BASE = lambda: grad((0, "#0B1A3A"), (.5, "#08122B"), (1, "#0A1030"))
F = {}


def reticula(img, cor="#1B3A6B", a=.55, passo=120, w=1.0, pont=False):
    dx = ((xx - W / 2 + passo / 2) % passo) - passo / 2; dy = ((yy - H / 2 + passo / 2) % passo) - passo / 2
    g = np.maximum(linha(dx, w), linha(dy, w))
    if pont:
        g = g * ((((xx + yy) // 6) % 2) == 0)
    return soma(img, g, cor, a)


def ticks(img, cor="#2A5A96", a=.7):
    # eixos centrais com marquinhas a cada 24 px, como no osciloscópio de bancada
    m = np.maximum(linha(yy - H / 2, 1.2) * 0, 0)
    tx = (linha(((xx - W / 2 + 12) % 24) - 12, 1.0) * (np.abs(yy - H / 2) < 9))
    ty = (linha(((yy - H / 2 + 12) % 24) - 12, 1.0) * (np.abs(xx - W / 2) < 9))
    return soma(img, np.maximum(tx, ty), cor, a)


def aurora(img, yc0=.86, amp=.04, larg=.05, c1="#35D9FF", a1=.10, c2="#EA63FF", a2=.09, ciclos=1.3):
    yc = yc0 + amp * np.sin(2 * np.pi * U * ciclos + .8)
    img = soma(img, np.exp(-((V - yc) / larg) ** 2), c1, a1)
    if c2:
        yc2 = yc0 + .04 + amp * .9 * np.sin(2 * np.pi * U * ciclos + 2.4)
        img = soma(img, np.exp(-((V - yc2) / (larg * .8)) ** 2), c2, a2)
    return img


OSC = lambda: grad((0, "#0A1A33"), (1, "#071226"))
brilho_c = lambda img, cor="#123A66", a=.35: soma(img, np.exp(-((U - .5) ** 2 / .18 + (V - .5) ** 2 / .12)), cor, a)

TQ, TQ2, AZ, VI, MG = "#2EE6D0", "#1FB8B0", "#3A8DFF", "#9C8CFF", "#EA63FF"
P = lambda c0, c1: grad((0, c0), (1, c1))


def osc(img, ret="#1A4A58", ar=.45, bri="#0E3E4C", ab=.32, tk=False):
    img = reticula(img, cor=ret, a=ar)
    if tk:
        img = ticks(img, cor="#2A6A78", a=.7)
    return brilho_c(img, cor=bri, a=ab)


def rente(img, c1=TQ, a1=.14, c2=None, a2=.09, yc0=.975, larg=.035, amp=.018):
    return aurora(img, yc0=yc0, amp=amp, larg=larg, c1=c1, a1=a1, c2=c2, a2=a2)


B24 = lambda: osc(P("#08202C", "#05121A"), ar=.4, ab=.28)
fim = lambda img: vinheta(img, .22)


def horiz(img, cor, a=.11, alt=.075):          # brilho do horizonte da Física 1 (gaussiana a partir da borda de baixo)
    return soma(img, np.exp(-((1 - V) / alt) ** 2), cor, a)


def horiz_lr(img, c1, c2, a=.12, alt=.075):     # horizonte com degradê de cor da esquerda para a direita
    g = np.exp(-((1 - V) / alt) ** 2)[..., None]
    cor = rgb(c1) * (1 - U[..., None]) + rgb(c2) * U[..., None]
    return img * (1 - a * g) + cor * (a * g)


def finas(img, cor=TQ, n=3, y0=.975, dy=.016, amp=.010, ciclos=1.2, a=.5, w=1.2, fase=.9):
    m = np.zeros((H, W))
    for i in range(n):
        y = H * (y0 - i * dy) + H * amp * np.sin(2 * np.pi * U * ciclos + fase * i)
        m = np.maximum(m, linha(yy - y, w) * (1 - .25 * i))
    return soma(img, m, cor, a)


def retas(img, cor=TQ, ys=(.985, .965, .95), a=.45, w=1.0):
    m = np.zeros((H, W))
    for i, y in enumerate(ys):
        m = np.maximum(m, linha(yy - H * y, w) * (1 - .3 * i) * (.35 + .65 * np.sin(np.pi * U)))
    return soma(img, m, cor, a)


CI = "#35D9FF"; BR = "#E8FFFB"


def traco(y_fn, dy_fn, nucleo=.9, halo=6.0, a_h=.35):
    """perfil antialiasado pela distância NORMAL à curva: núcleo fino + halo gaussiano"""
    d = np.abs(yy - y_fn(U)) / np.sqrt(1 + dy_fn(U) ** 2)
    core = np.exp(-(d / nucleo) ** 2)
    glow = np.exp(-(d / halo) ** 2) * a_h
    return core, glow


def bonito(img, curvas, cor0=TQ, cor1=None, a=.85, fade=True, branco=False):
    env = np.sin(np.pi * np.clip(U, 0, 1)) ** .7 if fade else np.ones_like(U)
    cor = rgb(cor0) * np.ones((H, W, 3)) if cor1 is None else rgb(cor0) * (1 - U[..., None]) + rgb(cor1) * U[..., None]
    for (yf, dyf, peso, nu, ha) in curvas:
        core, glow = traco(yf, dyf, nucleo=nu, halo=ha)
        m = np.clip((core * 1.0 + glow) * peso * env, 0, 1)[..., None] * a
        img = img * (1 - m) + cor * m
        if branco:
            mb = (np.exp(-((np.abs(yy - yf(U)) / np.sqrt(1 + dyf(U) ** 2)) / (nu * .45)) ** 2) * peso * env * .5)[..., None]
            img = img * (1 - mb) + rgb(BR) * mb
    return img


def sen(y0, amp, cic, fase=0., dec=0.):
    A = lambda u: H * amp * np.exp(-dec * u)
    yf = lambda u: H * y0 + A(u) * np.sin(2 * np.pi * cic * u + fase)
    dyf = lambda u: (A(u) * 2 * np.pi * cic * np.cos(2 * np.pi * cic * u + fase) - dec * A(u) * np.sin(2 * np.pi * cic * u + fase)) / W
    return yf, dyf


BASE36 = lambda: horiz(B24(), TQ, .09)
L3 = [(*sen(.975, .010, 1.2, 0), 1.0, .9, 5), (*sen(.959, .010, 1.2, .9), .7, .8, 5), (*sen(.943, .010, 1.2, 1.8), .45, .7, 4)]
F["41_36_refinado"] = fim(bonito(BASE36(), L3))
F["42_turquesa_para_ciano"] = fim(bonito(BASE36(), L3, TQ, CI))
F["43_fio_de_luz"] = fim(bonito(BASE36(), L3, branco=True))
L5 = [(*sen(.978 - .011 * i, .008, 1.0, .55 * i), 1 - .16 * i, .6, 3.5) for i in range(5)]
F["44_cinco_fibras"] = fim(bonito(BASE36(), L5, TQ, CI, a=.75))
LD = [(*sen(.962, .022, 3.0, 0, dec=2.2), 1.0, .9, 6), (*sen(.962, .014, 3.0, .5, dec=2.2), .5, .7, 5)]
F["45_amortecida"] = fim(bonito(BASE36(), LD, fade=False))
LB = [(*sen(.962, .012, 5.0, 0), .9, .8, 5), (*sen(.962, .012, 5.6, 1.0), .9, .8, 5)]
F["46_batimento_refinado"] = fim(bonito(BASE36(), LB, TQ, CI))

# ── salvar + teste de leitura (conteúdo padrão por cima) ─────────
fonte = ImageFont.truetype("/home/user/parallaxlab/assets/fonts/space_grotesk/SpaceGrotesk-Bold.ttf", 34)
GR = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 56); GRs = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 36)
fonte_p = ImageFont.truetype("/home/user/parallaxlab/assets/fonts/space_grotesk/SpaceGrotesk-Medium.ttf", 26)
mini = []
for nome, img in F.items():
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); im.save(OUT / "fundos" / f"{nome}.png")
    t = im.copy(); d = ImageDraw.Draw(t)
    d.text((46, 30), "OSCILAÇÕES E ONDAS · EQUAÇÃO DE ONDA EM CORDAS", font=fonte_p, fill=(143, 163, 196))
    d.text((46, 70), "COMPRIMENTO DE ONDA, FREQUÊNCIA E FASE", font=fonte, fill=(245, 247, 255))
    xs = np.arange(80, 1100); ys = 430 + 110 * np.sin(2 * np.pi * (xs - 80) / 360)
    d.line(list(zip(xs, ys)), fill=(210, 130, 58), width=6)
    for x in range(100, 1100, 48):
        y = 430 + 110 * np.sin(2 * np.pi * (x - 80) / 360); d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(245, 247, 255))
    d.line([(170, 270), (530, 270)], fill=(180, 240, 90), width=4); d.text((335, 215), "λ", font=GRs, fill=(180, 240, 90))
    xs2 = np.arange(80, 1100)
    d.line(list(zip(xs2, 820 + 70 * np.cos(2 * np.pi * xs2 / 300))), fill=(156, 140, 255), width=4)
    d.line(list(zip(xs2, 820 - 70 * np.cos(2 * np.pi * xs2 / 300))), fill=(63, 224, 139), width=4)
    cores = [("y", (210, 130, 58)), (" = A cos(", (245, 247, 255)), ("k", (180, 240, 90)), ("x − ", (245, 247, 255)), ("ω", (156, 140, 255)), ("t)", (245, 247, 255))]
    fe = ImageFont.truetype("/home/user/parallaxlab/assets/fonts/space_grotesk/SpaceGrotesk-Medium.ttf", 58); x = 1240
    for s_, c in cores:
        f_ = GR if s_ in ("ω",) else fe; d.text((x, 380 + (6 if f_ is GR else 0)), s_, font=f_, fill=c); x += d.textlength(s_, font=f_)
    for i, (s_, c) in enumerate([("K", (53, 217, 255)), ("U", (234, 99, 255)), ("F", (90, 162, 255)), ("m", (255, 126, 182)), ("φ", (255, 194, 77))]):
        d.text((1300 + i * 110, 560 + (6 if s_ == "φ" else 0)), s_, font=(GR if s_ == "φ" else fe), fill=c)
    t.save(OUT / "teste" / f"{nome}.png")
    mini.append((nome, t.resize((640, 360), Image.LANCZOS)))

folha = Image.new("RGB", (2 * 640 + 30, 3 * (360 + 44) + 10), (6, 10, 22)); d = ImageDraw.Draw(folha)
for i, (nome, m_) in enumerate(mini):
    x, y = 10 + (i % 2) * 650, 10 + (i // 2) * 404
    folha.paste(m_, (x, y + 34)); d.text((x, y + 2), nome.replace("_", " ").upper(), font=fonte_p, fill=(245, 247, 255))
folha.save(OUT / "comparacao_fundos_v5.jpg", quality=92)
print("ok", len(F))

# faixa de baixo em resolução cheia (detalhe dos traços)
tiras = [Image.open(OUT / "fundos" / f"{n}.png").crop((0, 820, W, H)) for n in F]
alt = 260 + 40; tira = Image.new("RGB", (W, alt * len(tiras)), (6, 10, 22)); dd = ImageDraw.Draw(tira)
for i, (n, t_) in enumerate(zip(F, tiras)):
    tira.paste(t_, (0, i * alt + 40)); dd.text((12, i * alt + 6), n.replace("_", " ").upper(), font=fonte_p, fill=(245, 247, 255))
tira.save(OUT / "detalhe_faixa_de_baixo_1080p.jpg", quality=92)
