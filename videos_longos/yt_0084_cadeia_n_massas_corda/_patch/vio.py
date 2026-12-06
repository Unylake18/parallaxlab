p = 'p84.py'
s = open(p, encoding='utf-8').read()
a = s.index('def violao_traco')
b = s.index('def poe_xy')
novo = '''def violao_traco(cx, cy, s=1.0, cor=WH, w=2.2):
    """Contrabaixo/violão só de traço: corpo com cintura (uma curva fechada), f-holes, cavalete, estandarte, escala com
    pestana, voluta e quatro cordas (a de cima em GEO). Mesma caixa que o desenho antigo: de cy − 1,28 s a cy + 3,17 s."""
    from scipy.interpolate import CubicSpline
    ky = [-1.28, -1.12, -0.72, -0.28, 0.06, 0.42, 0.80, 1.02, 1.10]
    kw_ = [0.0, 0.60, 0.86, 0.72, 0.52, 0.58, 0.64, 0.42, 0.0]
    sp = CubicSpline(ky, kw_, bc_type="natural")
    yy = np.linspace(-1.28, 1.10, 90)
    hw = np.clip(sp(yy), 0, None)
    pts = [P3(cx + h * s, cy + y * s) for y, h in zip(yy, hw)] + [P3(cx - h * s, cy + y * s) for y, h in zip(yy[::-1], hw[::-1])]
    corpo = VMobject().set_points_as_corners(pts + [pts[0]]).set_stroke(cor, w).set_fill(opacity=0)
    corpo.joint_type = LineJointType.ROUND
    fh = VGroup()
    for sg in (-1, 1):
        t = np.linspace(0, 1, 30)
        fx = cx + sg * (0.26 + 0.05 * np.sin(2 * np.pi * t)) * s
        fy = cy + (-0.18 + 0.52 * t - 0.26) * s
        fh.add(VMobject().set_points_as_corners([P3(a_, b_) for a_, b_ in zip(fx, fy)]).set_stroke(cor, w * 0.7))
    cavalete = VGroup(seg((cx - 0.22 * s, cy - 0.30 * s), (cx + 0.22 * s, cy - 0.30 * s), cor, w * 0.9),
                      seg((cx - 0.22 * s, cy - 0.30 * s), (cx - 0.26 * s, cy - 0.40 * s), cor, w * 0.8),
                      seg((cx + 0.22 * s, cy - 0.30 * s), (cx + 0.26 * s, cy - 0.40 * s), cor, w * 0.8))
    estand = VMobject().set_points_as_corners([P3(cx - 0.12 * s, cy - 1.0 * s), P3(cx + 0.12 * s, cy - 1.0 * s),
                                                P3(cx + 0.07 * s, cy - 0.62 * s), P3(cx - 0.07 * s, cy - 0.62 * s), P3(cx - 0.12 * s, cy - 1.0 * s)]).set_stroke(cor, w * 0.8)
    escala = VMobject().set_points_as_corners([P3(cx - 0.11 * s, cy + 0.98 * s), P3(cx - 0.07 * s, cy + 2.95 * s), P3(cx + 0.07 * s, cy + 2.95 * s),
                                               P3(cx + 0.11 * s, cy + 0.98 * s)]).set_stroke(cor, w)
    pestana = seg((cx - 0.08 * s, cy + 2.95 * s), (cx + 0.08 * s, cy + 2.95 * s), cor, w * 1.2)
    voluta = Arc(radius=0.14 * s, start_angle=-PI / 2, angle=1.6 * PI, arc_center=P3(cx, cy + 3.03 * s)).set_stroke(cor, w * 0.9)
    cravs = VGroup(*[seg((cx + sg * 0.07 * s, cy + (2.8 + 0.1 * k) * s), (cx + sg * 0.16 * s, cy + (2.8 + 0.1 * k) * s), cor, w * 0.8)
                     for sg in (-1, 1) for k in (0, 1)])
    g = VGroup(corpo, *fh, cavalete, estand, escala, pestana, voluta, cravs)
    for e in g:
        e.set_fill(opacity=0)
    corda = VGroup(*[seg((cx + dx * s, cy - 0.62 * s), (cx + dx * 0.6 * s, cy + 2.95 * s), GEO if dx == 0.045 else mix(GEO, "#1A2230", 0.35), 1.2)
                     for dx in (-0.045, -0.015, 0.015, 0.045)])
    corda._trac = False
    return g, corda


'''
s = s[:a] + novo + s[b:]
open(p, 'w', encoding='utf-8').write(s)
