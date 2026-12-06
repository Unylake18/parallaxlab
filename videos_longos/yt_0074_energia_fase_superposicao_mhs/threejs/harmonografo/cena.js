// yt_0074 · B3-6 (2) · harmonógrafo, v2: máquina limpa. Mundo em unidades do Manim; tampo no plano z = 0.
// Papel = prancheta 6 × 4 u que só anda em x, sobre dois trilhos (y = ±3, bordas da mesa); caneta = ponta vertical que só anda em y, numa guia em x = 0.
// Traço no papel = (−x_p, y_c) com x_p = −ax·d cos 2τ, y_c = ay·d cos(3τ + δ), d = e^(−τ/D). No quadro final cos 2τ = 0: o papel está centrado e o traço
// coincide com a figura 2:3 do 2D (x = ax·d cos 2τ, y = ay·d cos(3τ + δ)). Câmera ortográfica 16 × 9 u: diagonal (35°) → de cima em 3 s; parada.
(function () {
  const T = THREE, TL = window.TL, PI = Math.PI;
  const W = innerWidth, H = innerHeight;
  const ren = new T.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
  ren.setPixelRatio(1); ren.setSize(W, H); ren.setClearColor(0x000000, 0);
  document.body.appendChild(ren.domElement);
  const cena = new T.Scene();
  const cam = new T.OrthographicCamera(-8, 8, 4.5, -4.5, 0.1, 200);
  const basic = (c, o = 1) => new T.MeshBasicMaterial({ color: c, transparent: o < 1, opacity: o, side: T.DoubleSide });
  const lmat = (c, o = 1) => new T.LineBasicMaterial({ color: c, transparent: o < 1, opacity: o });
  const V = (x, y, z) => new T.Vector3(x, y, z);
  const [mx0, my0, mx1, my1] = TL.mesa, [px0, py0, px1, py1] = TL.papel;
  // mesa fina: tampo escuro com borda aço, pés finos (só aparecem na diagonal)
  // v3 (M1): mesa só em contorno fino (≈ 1,6 px), sem preenchimento nem pés
  const borda = new T.LineSegments(new T.EdgesGeometry(new T.PlaneGeometry(mx1 - mx0, my1 - my0)), lmat(0x7A8696, 0.8)); borda.position.set(0, 0, -0.019); cena.add(borda);
  // trilhos do papel (←→) nas bordas y = ±3 e o carro do papel
  for (const y of [my0, my1]) { const r = new T.Mesh(new T.BoxGeometry(10, 0.06, 0.06), basic(0x7A8696)); r.position.set(0, y, 0.03); cena.add(r); }
  const carro = new T.Group(); cena.add(carro);
  // v3 (M2): sem hastes nem cabeçotes no carro do papel: a única vertical do quadro é a guia da caneta
  // papel claro com borda (cor do fundo misturada com creme, sem bege chapado)
  const papel = new T.Mesh(new T.PlaneGeometry(px1 - px0, py1 - py0), basic(0xE8E4D8, 0.16));   // v3 (M1): papel claro translúcido, como o alvo papel.position.set(0, 0, 0.04); carro.add(papel);
  const pb = new T.LineSegments(new T.EdgesGeometry(new T.PlaneGeometry(px1 - px0, py1 - py0)), lmat(0xCFC8B4, 0.9)); pb.position.set(0, 0, 0.045); carro.add(pb);
  // traço laranja (fita de 0,021 u ≈ 2,5 px a 1080p) em coordenadas do papel, revelado por drawRange
  const N = 5000, wl = 0.0105, pos = [], idx = [];
  const Pp = tau => { const d = Math.exp(-tau / TL.decai); return [TL.ax * d * Math.cos(2 * tau), TL.ay * d * Math.cos(3 * tau + TL.delta)]; };
  for (let i = 0; i <= N; i++) {
    const t = TL.tau_end * i / N, [x, y] = Pp(t), [xa, ya] = Pp(t + 1e-4);
    let nx = -(ya - y), ny = xa - x; const l = Math.hypot(nx, ny) || 1; nx /= l; ny /= l;
    pos.push(x + nx * wl, y + ny * wl, 0.05, x - nx * wl, y - ny * wl, 0.05);
    if (i < N) { const a = 2 * i; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
  }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setIndex(idx);
  const traco = new T.Mesh(g, basic(0xD2823A)); carro.add(traco);
  // guia da caneta (↕) em x = 0, acima do papel, e a caneta: ponta vertical (cilindro aço com ponta laranja) que só anda em y
  const guia = new T.Mesh(new T.BoxGeometry(0.06, 6.8, 0.06), basic(0x7A8696)); guia.position.set(0, 0, 0.9); cena.add(guia);
  const can = new T.Group(); cena.add(can);
  const corpo = new T.Mesh(new T.CylinderGeometry(0.1, 0.1, 0.8, 24), basic(0x9AA4B2)); corpo.rotation.x = PI / 2; corpo.position.set(0, 0, 0.55); can.add(corpo);
  const ponta = new T.Mesh(new T.ConeGeometry(0.1, 0.14, 24), basic(0xD2823A)); ponta.rotation.x = -PI / 2; ponta.position.set(0, 0, 0.09); can.add(ponta);
  const tampa = new T.Mesh(new T.CircleGeometry(0.1, 24), basic(0x7A8696)); tampa.position.set(0, 0, 0.951); can.add(tampa);
  const sm = u => u <= 0 ? 0 : u >= 1 ? 1 : u * u * (3 - 2 * u);
  function proj(p) { const q = p.clone().project(cam); return [+((q.x + 1) / 2 * W).toFixed(3), +((1 - q.y) / 2 * H).toFixed(3)]; }
  window.setFrame = function (k) {
    const s = Math.min(k / TL.fps, TL.s_fim);
    const tau = TL.tau_end * Math.min(1, Math.max(0, (s - TL.s_ini) / (TL.s_fim - TL.s_ini)));
    const d = Math.exp(-tau / TL.decai);
    const xp = -TL.ax * d * Math.cos(2 * tau);                 // o papel só anda em x
    const yc = TL.ay * d * Math.cos(3 * tau + TL.delta);       // a caneta só anda em y
    carro.position.set(xp, 0, 0);
    can.position.set(0, yc, 0);
    traco.geometry.setDrawRange(0, Math.round(tau / TL.tau_end * N) * 6);
    const el = (TL.el0 + (90 - TL.el0) * sm((s - TL.s_cam0) / (TL.s_cam1 - TL.s_cam0))) * PI / 180;
    cam.position.set(0, -50 * Math.cos(el), 50 * Math.sin(el)); cam.up.set(0, Math.sin(el), Math.cos(el)); cam.lookAt(0, 0, 0); cam.updateMatrixWorld();
    ren.render(cena, cam);
    const c = (x, y, z = 0.04) => proj(V(x + xp, y, z));
    return { papel: [c(px0, py0), c(px1, py0), c(px1, py1), c(px0, py1)], papel_esq: c(px0, 0), caneta: proj(V(0, yc, 0.05)), caneta_topo: proj(V(0, yc, 0.95)),
             guia_topo: proj(V(0, 3.4, 0.9)), tau: +tau.toFixed(6), papel_x: +xp.toFixed(6), elev_graus: +(el * 180 / PI).toFixed(4), s: +s.toFixed(4) };
  };
  window.cenaPronta = true;
})();
