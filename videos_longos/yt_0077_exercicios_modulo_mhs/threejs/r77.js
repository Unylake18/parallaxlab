// yt_0077 · render da camada 3D por quadro. Uso: node r77.js plano.json
//   plano: {w, h, quadros: [{spec, out}], pontos: "arq.json" (opcional)}
// Cada spec ({objs:[...]}) vira um PNG transparente em `out` (endereçado pelo conteúdo: se já existe, não renderiza de novo).
// Os pontos que a cena publica (torção: centro, ponta do traço, meio do fio) vão para `pontos` ({out: pts}).
const { chromium } = require('playwright-core');
const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
const http = require('http');
const srv = http.createServer((q, s) => { const f = path.join(__dirname, decodeURIComponent(q.url.split('?')[0]));
  fs.readFile(f, (e, d) => { if (e) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': f.endsWith('.js') ? 'text/javascript' : 'text/html' }); s.end(d); }); }).listen(0, '127.0.0.1');
(async () => {
  const plano = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const GPU = process.platform === 'win32' ? ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist']
    : ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'];
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || 'C:/Program Files/Google/Chrome/Application/chrome.exe', args: GPU });
  const page = await browser.newPage({ viewport: { width: plano.w, height: plano.h }, deviceScaleFactor: 1 });
  page.on('pageerror', e => { console.error(e); process.exit(1); });
  page.on('console', m => console.log('[pg]', m.text()));
  await page.goto(`http://127.0.0.1:${srv.address().port}/cena.html`);
  await page.waitForFunction(() => window.cenaPronta === true, null, { timeout: 60000 });
  const t0 = Date.now(), pontos = {}; let n = 0;
  for (const q of plano.quadros) {
    if (fs.existsSync(q.out) && !plano.sempre && !plano.pontos) continue;
    fs.mkdirSync(path.dirname(q.out), { recursive: true });
    const p = await page.evaluate(s => window.montar(s), q.spec);
    if (Object.keys(p).length) pontos[path.basename(q.out)] = p;
    if (!fs.existsSync(q.out) || plano.sempre) { await page.screenshot({ path: q.out, omitBackground: true }); n++; }
    if (n && n % 500 === 0) console.log(`[r77] ${n} renders, ${((Date.now() - t0) / n).toFixed(1)} ms/quadro`);
  }
  if (plano.pontos) fs.writeFileSync(plano.pontos, JSON.stringify(pontos));
  const dt = (Date.now() - t0) / 1000;
  console.log(`[r77] ${plano.quadros.length} pedidos ${plano.w}x${plano.h}: ${n} renders em ${dt.toFixed(1)} s (${n ? (1000 * dt / n).toFixed(1) : 0} ms/quadro)`);
  await browser.close(); srv.close();
})();
