// yt_0092 (copiado do r89 do yt_0089) · render da camada Three.js por quadro. Uso: node r83.js plano.json
// plano: {w, h, quadros: [{spec, out}], pontos: "arq.json" (opcional), sempre: bool}
const path = require('path');
const fs = require('fs');
const http = require('http');

let chromium;
try {
  ({ chromium } = require('playwright-core'));
} catch (_) {
  ({ chromium } = require(path.resolve(__dirname, '../../../yt_0026_funcoes_vetoriais_campos/threejs/node_modules/playwright-core')));
}

const srv = http.createServer((q, s) => {
  const urlPath = decodeURIComponent(q.url.split('?')[0]);
  if (urlPath === '/favicon.ico') { s.writeHead(204); return s.end(); }
  const f = path.join(__dirname, urlPath);
  fs.readFile(f, (e, d) => {
    if (e) { s.writeHead(404); return s.end(); }
    s.writeHead(200, { 'Content-Type': f.endsWith('.js') ? 'text/javascript' : 'text/html' });
    s.end(d);
  });
}).listen(0, '127.0.0.1');

(async () => {
  const plano = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const GPU = process.platform === 'win32'
    ? ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist']
    : ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'];
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM_PATH || 'C:/Program Files/Google/Chrome/Application/chrome.exe',
    args: GPU,
  });
  const page = await browser.newPage({ viewport: { width: plano.w, height: plano.h }, deviceScaleFactor: 1 });
  page.on('pageerror', e => { console.error(e); process.exit(1); });
  page.on('console', m => console.log('[pg]', m.text()));
  await page.goto(`http://127.0.0.1:${srv.address().port}/cena.html`);
  await page.waitForFunction(() => window.cenaPronta === true, null, { timeout: 60000 });
  const t0 = Date.now(), pontos = {};
  let n = 0;
  for (const q of plano.quadros) {
    if (fs.existsSync(q.out) && !plano.sempre && !plano.pontos) continue;
    fs.mkdirSync(path.dirname(q.out), { recursive: true });
    const needPng = !fs.existsSync(q.out) || plano.sempre;
    if (needPng) {
      const res = await page.evaluate(s => window.montarPng(s), q.spec);
      if (Object.keys(res.pts).length) pontos[path.basename(q.out)] = res.pts;
      fs.writeFileSync(q.out, Buffer.from(res.png.slice(22), 'base64'));
      n++;
    } else {
      const p = await page.evaluate(s => window.montar(s), q.spec);
      if (Object.keys(p).length) pontos[path.basename(q.out)] = p;
    }
    if (n && n % 400 === 0) console.log(`[r92] ${n} renders, ${((Date.now() - t0) / n).toFixed(1)} ms/quadro`);
  }
  if (plano.pontos) fs.writeFileSync(plano.pontos, JSON.stringify(pontos));
  const dt = (Date.now() - t0) / 1000;
  console.log(`[r92] ${plano.quadros.length} pedidos ${plano.w}x${plano.h}: ${n} renders em ${dt.toFixed(1)} s (${n ? (1000 * dt / n).toFixed(1) : 0} ms/quadro)`);
  await browser.close();
  srv.close();
})();
