// yt_0074 · B2-4 · hélice do tempo, v2. Mundo em unidades do Manim (câmera ortográfica 16 × 9 u, centro na origem).
// Eixo do tempo = +x a partir de (ox, oy); o ponto Q = (ox + v·τ, oy + A cos ωτ, −A sen ωτ) percorre 4 voltas de passo P (v = P/T).
// Parede de fundo em z = zw com o cosseno projetado (mesmo x e y de Q); piso quadriculado em y = piso_y; chave T (1 volta) na parede.
// Câmera: de frente (olhando ao longo de +x) → oblíqua (elevação 25°, azimute 35°), parada 3 s → de lado (olhando ao longo de −z), parada.
// De lado, tela = mundo (x, y): o rastro e a parede caem exatamente sobre x(t) = A cos(2π s/P) do Manim (origem (ox, oy)).
(function () {
  const T = THREE, TL = window.TL, PI = Math.PI;
  const [A, P, ox, oy, zw, NV] = [TL.A, TL.P, TL.ox, TL.oy, TL.zw, TL.voltas];
  const w = 2 * PI / TL.T, v = P / TL.T, TMAX = NV * P;
  const W = innerWidth, H = innerHeight;
  const ren = new T.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
  ren.setPixelRatio(1); ren.setSize(W, H); ren.setClearColor(0x000000, 0);
  document.body.appendChild(ren.domElement);
  const cena = new T.Scene();
  const cam = new T.OrthographicCamera(-8, 8, 4.5, -4.5, 0.1, 200);
  const ORANGE = 0xD2823A, DIM = 0x8FA3C4, GEO = 0xB8C4DA, WH = 0xF5F7FF, ANG = 0xFFC24D;
  const basic = (c, o = 1) => new T.MeshBasicMaterial({ color: c, transparent: o < 1, opacity: o, depthWrite: o >= 1, side: T.DoubleSide });
  const lmat = (c, o = 1) => new T.LineBasicMaterial({ color: c, transparent: o < 1, opacity: o });
  const linha = (pts, c, o = 1) => new T.Line(new T.BufferGeometry().setFromPoints(pts), lmat(c, o));
  const V = (x, y, z) => new T.Vector3(x, y, z);
  // piso quadriculado (y = piso_y), linhas a cada 1 u nos inteiros do mundo
  const gp = [];
  for (let x = Math.ceil(ox); x <= Math.floor(ox + TMAX); x++) gp.push(V(x, TL.piso_y, Math.ceil(zw)), V(x, TL.piso_y, 0));
  for (let z = Math.ceil(zw); z <= 0; z++) gp.push(V(ox, TL.piso_y, z), V(Math.floor(ox + TMAX), TL.piso_y, z));
  const piso = new T.LineSegments(new T.BufferGeometry().setFromPoints(gp), lmat(DIM, 0.18)); cena.add(piso);
  const fundo = [];                     // elementos que só aparecem quando a câmera sai da vista de frente
  // plano do ponteiro em t = 0 (GEO, alpha 0,07) e o círculo de raio A tracejado
  const plano = new T.Mesh(new T.PlaneGeometry(2.8, 2.8), basic(GEO, 0.07)); plano.rotation.y = PI / 2; plano.position.set(ox, oy, 0); cena.add(plano);
  const pc = []; for (let i = 0; i <= 160; i++) { const a = 2 * PI * i / 160; pc.push(V(ox, oy + A * Math.cos(a), -A * Math.sin(a))); }
  const circ = new T.Line(new T.BufferGeometry().setFromPoints(pc), new T.LineDashedMaterial({ color: GEO, dashSize: 0.1, gapSize: 0.08, transparent: true, opacity: 0.7 }));
  circ.computeLineDistances(); cena.add(circ);
  cena.add(linha([V(ox, oy, 0), V(ox, oy + A, 0)], ORANGE, 0.85));
  // parede de fundo (z = zw) com o eixo e o cosseno projetado
  const pw = new T.Mesh(new T.PlaneGeometry(TMAX, 2 * A + 0.6), basic(GEO, 0.06)); pw.position.set(ox + TMAX / 2, oy, zw); cena.add(pw);
  const pwb = new T.LineSegments(new T.EdgesGeometry(new T.PlaneGeometry(TMAX, 2 * A + 0.6)), lmat(GEO, 0.3)).translateX(ox + TMAX / 2).translateY(oy).translateZ(zw);
  const pwe = linha([V(ox, oy, zw), V(ox + TMAX, oy, zw)], DIM, 0.6); cena.add(pwb, pwe);
  const NW = 900, wpts = []; for (let i = 0; i <= NW; i++) { const s = TMAX * i / NW; wpts.push(V(ox + s, oy + A * Math.cos(2 * PI * s / P), zw)); }
  const wcos = new T.Line(new T.BufferGeometry().setFromPoints(wpts), lmat(ORANGE, 0.9)); cena.add(wcos);
  // chave T (uma volta) na parede, tracejada, abaixo do cosseno
  const yb = oy - A - 0.45, ch = [V(ox, yb + 0.14, zw), V(ox, yb, zw), V(ox + P, yb, zw), V(ox + P, yb + 0.14, zw), V(ox + P / 2, yb, zw), V(ox + P / 2, yb - 0.11, zw)];
  const chave = new T.LineSegments(new T.BufferGeometry().setFromPoints([ch[0], ch[1], ch[1], ch[2], ch[2], ch[3], ch[4], ch[5]]),
    new T.LineDashedMaterial({ color: ANG, dashSize: 0.08, gapSize: 0.05 }));
  chave.computeLineDistances(); cena.add(chave);
  // eixos: t ao longo de +x (com ponta) e x vertical em t = 0
  cena.add(linha([V(ox, oy, 0), V(ox + TMAX + 0.4, oy, 0)], DIM));
  const ponta = new T.Mesh(new T.ConeGeometry(0.07, 0.2, 16), basic(DIM)); ponta.rotation.z = -PI / 2; ponta.position.set(ox + TMAX + 0.5, oy, 0); cena.add(ponta);
  cena.add(linha([V(ox, oy - 1.7, 0), V(ox, oy + 1.7, 0)], DIM));
  // rastro em hélice (tubo de raio 0,0125 u = 3 px a 1080p), revelado até Q
  const NS = 1600;
  class Hel extends T.Curve { getPoint(u) { const s = u * TMAX; return V(ox + s, oy + A * Math.cos(2 * PI * s / P), -A * Math.sin(2 * PI * s / P)); } }
  const tubo = new T.Mesh(new T.TubeGeometry(new Hel(), NS, 0.0125, 8, false), basic(ORANGE)); cena.add(tubo);
  // ponteiro (do eixo, no plano de Q, até Q), Q (branco), projeção na parede (branco) e a ligação tracejada Q → parede
  const haste = new T.Mesh(new T.CylinderGeometry(0.022, 0.022, 1, 10), basic(ORANGE));
  const cone = new T.Mesh(new T.ConeGeometry(0.075, 0.2, 16), basic(ORANGE));
  const Q = new T.Mesh(new T.SphereGeometry(0.085, 20, 14), basic(WH));
  const Qw = new T.Mesh(new T.SphereGeometry(0.075, 20, 14), basic(WH));
  cena.add(haste, cone, Q, Qw);
  const lig = new T.Line(new T.BufferGeometry().setFromPoints([V(0, 0, 0), V(1, 0, 0)]), new T.LineDashedMaterial({ color: WH, dashSize: 0.08, gapSize: 0.06, transparent: true, opacity: 0.7 }));
  cena.add(lig);
  for (const m of [pw, pwb, pwe, wcos, chave, Qw, lig, piso]) { m.material.transparent = true; m.material.op0 = m.material.opacity; fundo.push(m); }
  const sm = u => u <= 0 ? 0 : u >= 1 ? 1 : u * u * (3 - 2 * u);
  function proj(p) { const q = p.clone().project(cam); return [+((q.x + 1) / 2 * W).toFixed(3), +((1 - q.y) / 2 * H).toFixed(3)]; }
  function camera(s) {
    // (az, el) em graus: az = 90 de frente, 0 de lado
    let az = 90, el = 0;
    if (s >= TL.s_rot) { const u = sm((s - TL.s_rot) / (TL.s_obl - TL.s_rot)); az = 90 + (TL.az_obl - 90) * u; el = TL.el_obl * u; }
    if (s >= TL.s_obl_fim) { const u = sm((s - TL.s_obl_fim) / (TL.s_stop - TL.s_obl_fim)); az = TL.az_obl * (1 - u); el = TL.el_obl * (1 - u); }
    if (s >= TL.s_stop) { az = 0; el = 0; }
    return [az, el];
  }
  window.setFrame = function (k) {
    const s = k / TL.fps;
    const tau = Math.min(Math.max(0, s - TL.s_mov), NV * TL.T);
    const sq = v * tau, th = w * tau;
    tubo.geometry.setDrawRange(0, Math.round(sq / TMAX * NS) * 8 * 6);
    const n = Math.max(2, Math.round(sq / TMAX * NW) + 1);
    wcos.geometry.setDrawRange(0, n);
    const q = V(ox + sq, oy + A * Math.cos(th), -A * Math.sin(th)), c = V(ox + sq, oy, 0), qw = V(ox + sq, oy + A * Math.cos(th), zw);
    Q.position.copy(q); Qw.position.copy(qw);
    lig.geometry.setFromPoints([q, qw]); lig.computeLineDistances();
    const d = q.clone().sub(c), Lp = d.length() - 0.2, u = d.clone().normalize();
    haste.scale.set(1, Lp, 1); haste.position.copy(c.clone().add(u.clone().multiplyScalar(Lp / 2)));
    haste.quaternion.setFromUnitVectors(V(0, 1, 0), u);
    cone.position.copy(c.clone().add(u.clone().multiplyScalar(Lp + 0.1))); cone.quaternion.copy(haste.quaternion);
    const vis = sm((s - TL.s_rot) / (TL.s_obl - TL.s_rot));
    for (const m of fundo) { m.material.opacity = m.material.op0 * vis; m.visible = vis > 0.005 && (m !== chave || sq >= P); }
    const [az, el] = camera(s), a = az * PI / 180, e = el * PI / 180;
    cam.position.set(-50 * Math.sin(a) * Math.cos(e), 50 * Math.sin(e), 50 * Math.cos(a) * Math.cos(e));
    cam.up.set(0, 1, 0); cam.lookAt(0, 0, 0); cam.updateMatrixWorld();
    ren.render(cena, cam);
    return { Q: proj(q), Qw: proj(qw), centro: proj(c), meio: proj(c.clone().add(d.clone().multiplyScalar(0.5))), origem: proj(V(ox, oy, 0)),
             xtopo: proj(V(ox, oy + 1.7, 0)), raio0: proj(V(ox, oy + A / 2, 0)), t1: proj(V(ox + TMAX + 0.6, oy, 0)), chaveT: proj(V(ox + P / 2, yb - 0.11, zw)),
             azimute_graus: +az.toFixed(4), elev_graus: +el.toFixed(4), theta: +th.toFixed(6), sq: +sq.toFixed(5), s: +s.toFixed(4) };
  };
  window.cenaPronta = true;
})();
