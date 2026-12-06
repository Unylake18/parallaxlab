// node render3d.js <pasta_specs> <pasta_png>  (precisa de: npm install three@0.160.0 playwright; serve esta pasta por http)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), http = require('http');
const RAIZ = __dirname, [SPEC, OUT] = process.argv.slice(2);
const srv = http.createServer((q, s) => { const f = path.join(RAIZ, decodeURIComponent(q.url.split('?')[0]));
  fs.readFile(f, (e, d) => { if (e) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': f.endsWith('.js') ? 'text/javascript' : 'text/html' }); s.end(d); }); }).listen(0);
(async () => {
  const port = srv.address().port; fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => { console.error(e); process.exit(1); }); p.on('console', m => console.log('[3d]', m.text()));
  await p.goto(`http://127.0.0.1:${port}/cena.html`); await p.waitForFunction(() => window.pronto === true, null, { timeout: 60000 });
  const so = process.argv.slice(4); for (const f of fs.readdirSync(SPEC).filter(f => f.endsWith('.json') && (!so.length || so.includes(f.replace('.json', '')))).sort()) {
    await p.evaluate(s => window.montar(s), JSON.parse(fs.readFileSync(path.join(SPEC, f), 'utf8')));
    await p.screenshot({ path: path.join(OUT, f.replace('.json', '.png')), omitBackground: true }); console.log('3d', f);
  }
  await b.close(); srv.close();
})();
