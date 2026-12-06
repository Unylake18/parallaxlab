// yt_0074 · render por quadro das cenas Three.js (helice, harmonografo). Fundo transparente; câmera ortográfica em unidades do Manim
// (16 × 9 u), então os pontos de tela saem direto em px. Uso: node r74.js <cena> <w> <h> [quadros: "a-b" ou "a,b,c"]
// Saídas: <cena>/q540|q1080/fNNNNN.png e <cena>/pontos_<h>.json ({quadro: {nome: [x_px, y_px]}}).
const { chromium } = require('playwright-core');
const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
(async () => {
  const [cena, W, H, sel] = [process.argv[2], +process.argv[3], +process.argv[4], process.argv[5]];
  const dir = path.join(__dirname, cena), out = path.join(dir, H >= 1080 ? 'q1080' : 'q540');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || 'C:/Program Files/Google/Chrome/Application/chrome.exe',
    args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  page.on('pageerror', e => { console.error(e); process.exit(1); });
  page.on('console', m => console.log('[pg]', m.text()));
  await page.goto(pathToFileURL(path.join(dir, 'cena.html')).href);
  await page.waitForFunction(() => window.cenaPronta === true, null, { timeout: 60000 });
  const N = await page.evaluate(() => window.TL.n_quadros);
  let lista = [...Array(N).keys()];
  if (sel) lista = sel.includes('-') ? (([a, b]) => lista.filter(k => k >= a && k <= b))(sel.split('-').map(Number)) : sel.split(',').map(Number);
  const arqP = path.join(dir, `pontos_${H}.json`);
  const pontos = fs.existsSync(arqP) ? JSON.parse(fs.readFileSync(arqP, 'utf8')) : {};
  const t0 = Date.now();
  for (const k of lista) {
    pontos[k] = await page.evaluate(f => window.setFrame(f), k);
    await page.screenshot({ path: path.join(out, `f${String(k).padStart(5, '0')}.png`), omitBackground: true });
  }
  fs.writeFileSync(arqP, JSON.stringify(pontos));
  const s = (Date.now() - t0) / 1000;
  console.log(JSON.stringify({ cena, res: `${W}x${H}`, quadros: lista.length, segundos: +s.toFixed(1), s_por_quadro: +(s / Math.max(1, lista.length)).toFixed(4) }));
  await browser.close();
})();
