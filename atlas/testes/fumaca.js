// Teste de fumaça do atlas no navegador (computador 1280 px e celular 390 px).
// Uso: node atlas/testes/fumaca.js [docs/mapa_interativo/mapa_parallax_lab.html]
// Precisa do pacote "playwright" com o Chromium (npm i playwright && npx playwright install chromium).
// Simula o banco da página (window.claude) como dono: liga o modo "Marcar vídeos", marca um vídeo
// como em produção e outro como entregue e confere que os contadores mudam e que nada quebra.
const path = require('path');
const { chromium } = require('playwright');

const arquivo = path.resolve(process.argv[2] || 'docs/mapa_interativo/mapa_parallax_lab.html');

const mock = `(() => {
  const store = new Map(); const subs = [];
  const snap = () => ({docs: [...store.entries()].map(([id, b]) => ({id, exists: true, data: () => b,
    metadata: {fromCache: false, hasPendingWrites: false}})), size: store.size, empty: !store.size,
    docChanges: () => [], metadata: {fromCache: false, hasPendingWrites: false}});
  const fire = () => setTimeout(() => subs.forEach(f => f(snap())), 30);
  const col = {doc: id => ({id, onSnapshot: f => { subs.push(() => f({exists: store.has(id), data: () => store.get(id)})); setTimeout(() => f({exists: store.has(id), data: () => store.get(id)}), 30); return () => {}; }, set: async b => { store.set(id, b); fire(); },
    ['delete']: async () => { store['delete'](id); fire(); }}),
    onSnapshot: f => { subs.push(f); fire(); return () => {}; }};
  window.__store = store;
  window.claude = {use: async n => n === 'db' ? {collection: () => col}
    : n === 'user' ? {isOwner: async () => true, canEdit: async () => true}
    : n === 'sample' ? Object.assign(async () => ({text: ''}), {json: async p => { window.__prompt = p;
        return {itens: [{item: 'Oscilador harmônico simples', status: 'coberto', onde: ['5.1'], nota: 'No 2.1-T1.'},
          {item: 'Assunto ausente', status: 'falta', onde: [], nota: 'Não está no atlas.'}]}; }})
    : null};
})();`;

const falhas = [];
const confere = (cond, msg) => { if (!cond) falhas.push(msg); };
const numeros = t => (t.match(/\d[\d.]*/g) || []).join(' ');

(async () => {
  const navegador = await chromium.launch();
  for (const [w, h, nome] of [[1280, 850, 'computador'], [390, 844, 'celular']]) {
    const p = await navegador.newPage({ viewport: { width: w, height: h } });
    const erros = [];
    p.on('pageerror', e => erros.push(e.message));
    await p.addInitScript(mock);
    await p.goto('file://' + arquivo);
    // o visualizador do Claude envolve a página com este reset; a página tem de funcionar com ele
    await p.addStyleTag({content: '[hidden]:not([hidden=until-found i]){display:none!important}'});
    await p.waitForTimeout(1000);

    const st0 = await p.$eval('#stats', e => e.innerText);
    confere(/\d/.test(st0), `${nome}: contadores vazios`);
    await p.mouse.move(400, 300); await p.mouse.click(700, 200); // fundo interativo

    await p.click('#editfab');
    // esteira de produção: avançar a etapa grava a fase no banco e o cartão muda de coluna
    confere(await p.$('.est .ecol'), `${nome}: esteira de produção não apareceu`);
    const av = await p.$('.est .ecm button[aria-label="Avançar etapa"]:not([disabled])');
    const antes = await p.$eval('.est .ecol:first-child h4 i', e => +e.textContent);
    if (av) { await av.click(); await p.waitForTimeout(600);
      confere(await p.$eval('.est .ecol:first-child h4 i', e => +e.textContent) === antes - 1, `${nome}: o cartão não mudou de coluna na esteira`);
      confere(await p.evaluate(() => [...window.__store.values()].some(d => d.f && d.s === 'producao')), `${nome}: etapa da esteira não foi gravada`); }
    else falhas.push(`${nome}: esteira sem botão de avançar`);
    // "Ir para…": Ctrl K no computador, botão Buscar da barra inferior no celular
    if (nome === 'celular') await p.click('#bsearch'); else await p.keyboard.press('Control+k');
    await p.fill('#palq', 'teorema de stokes no espaco');
    await p.keyboard.press('Enter');
    await p.waitForTimeout(1200);
    const pilula = await p.$('.m.open .pv > li .stb');
    confere(pilula, `${nome}: módulo aberto sem pílula de situação`);
    if (pilula) {
      await pilula.click();
      await p.click('#stpop [data-st="producao"]');
      await p.fill('#spid', 'yt_teste');
      await p.click('#spsave');
      await p.waitForTimeout(600);
      const st1 = await p.$eval('#stats', e => e.innerText);
      confere(numeros(st1) !== numeros(st0), `${nome}: contadores não mudaram após marcar em produção`);
      const ex = await p.$('.m.open .pv > li.ex .stb');
      if (ex) {
        await ex.click();
        await p.click('#stpop [data-st="entregue"]');
        await p.click('#spsave');
        await p.waitForTimeout(600);
      }
      // marca como no ar com link do YouTube: aparece o selo "no ar"
      const pil2 = await p.$('.m.open .pv > li .stb');
      await pil2.click();
      await p.click('#stpop [data-st="entregue"]');
      await p.fill('#spurl', 'https://youtu.be/teste123');
      await p.click('#spsave');
      await p.waitForTimeout(600);
      confere(await p.$('.m.open .okv.on a[href="https://youtu.be/teste123"]'), `${nome}: selo "no ar" com link não apareceu`);
      // texto para o YouTube a partir do popover
      const pil3 = await p.$('.m.open .pv > li .stb');
      await pil3.click();
      await p.click('#spdesc');
      await p.waitForTimeout(200);
      const texto = await p.$eval('#dstx', e => e.value);
      confere(/Neste vídeo/.test(texto), `${nome}: texto para o YouTube vazio`);
      await p.click('#dsx');
      const docs = await p.evaluate(() => window.__store.size);
      confere(docs >= 1, `${nome}: nada gravado no banco simulado`);
    }
    // prompt completo do vídeo: botão em cada item do plano, com a etapa escolhida
    const pb = await p.$('.m.open .pv .pbtn');
    confere(pb, `${nome}: item do plano sem botão de prompt`);
    if (pb) {
      await pb.click();
      const tx = await p.$eval('#pmtx', e => e.value);
      confere(/Parallax Lab/.test(tx) && /ESTE VÍDEO/.test(tx) && /FLUXO DE TRABALHO/.test(tx) && /ETAPA 1/.test(tx), `${nome}: prompt do vídeo incompleto`);
      await p.selectOption('#pmet', 'quadros');
      confere(/ETAPA 2/.test(await p.$eval('#pmtx', e => e.value)), `${nome}: etapa do prompt não mudou`);
      confere(await p.evaluate(() => { const r = document.querySelector('#pmcopy').getBoundingClientRect(); return r.bottom <= innerHeight && r.top >= 0; }), `${nome}: botão de copiar fora da tela`);
      await p.click('#pmx');
    }
    // modo foco: um módulo por vez e trilha de episódios no plano
    await p.evaluate(() => document.querySelector('[data-tab="d5"]').click()); await p.waitForTimeout(700);
    confere(await p.$$eval('#main .m.open', e => e.length) === 1, `${nome}: modo foco deveria abrir um módulo só`);
    confere(await p.$('#main .m.open .track .stop'), `${nome}: trilha de episódios não apareceu`);
    await p.evaluate(() => document.querySelector('#main .mrail .rm:nth-child(2)').click()); await p.waitForTimeout(500);
    confere(await p.$$eval('#main .m.open', e => e.length) === 1, `${nome}: trocar de módulo deveria manter só um aberto`);
    // meta semanal: o botão + grava e o painel mostra a meta
    await p.evaluate(() => document.querySelector('[data-tab="geral"]').click()); await p.waitForTimeout(500);
    const mais = await p.$('[data-meta="1"]');
    if (mais) { await mais.click(); await p.waitForTimeout(600);
      confere(await p.$('.rgoal'), `${nome}: linha da meta semanal não apareceu`); } else falhas.push(`${nome}: sem controle de meta semanal`);
    // constelação: aba Mapa com o canvas, seleção de um módulo mostra pré-requisitos
    await p.evaluate(() => { document.querySelector('[data-tab="mapa"]').click(); });
    await p.waitForTimeout(900);
    confere(await p.$('#cstc'), `${nome}: constelação não apareceu`);
    await p.evaluate(() => { const r = document.querySelector('#cst').__cst; r.choose(r.ids.indexOf('5.1')); });
    await p.waitForTimeout(300);
    confere(await p.$('#cstsel [data-go="5.1"]'), `${nome}: painel do módulo selecionado não abriu`);
    confere(await p.$$eval('#cstsel [data-pick]', e => e.length) > 0, `${nome}: constelação sem ligações de pré-requisito`);
    await p.click('.trail [data-tab="geral"]');
    await p.waitForTimeout(400);
    confere((await p.$$('.nextc')).length > 0, `${nome}: seção "Próximo da fila" vazia`);
    confere(await p.$('.ritmo .rb'), `${nome}: card de ritmo não apareceu`);
    if (nome === 'computador') confere(await p.evaluate(() => { const r = document.querySelector('#panel').getBoundingClientRect(); return r.height > 200; }), `${nome}: lateral sem a lista de disciplinas`);
    // emblema do cabeçalho não pode herdar estilo de outro componente (bug da v57)
    confere(await p.evaluate(() => document.querySelector('.eyebrow svg').getBoundingClientRect().width <= 40), `${nome}: emblema do cabeçalho deformado`);
    // ementa → cobertura (Claude simulado)
    await p.click('[data-ementa]');
    await p.fill('#emtx', 'Programa: oscilador harmônico simples, ondas, assunto ausente e mais linhas de texto.');
    await p.check('#emdiscs input[value="d5"]');
    await p.click('#emgo');
    await p.waitForTimeout(400);
    confere((await p.$$('#emres .emlist li')).length === 2, `${nome}: resultado da ementa não apareceu`);
    confere(await p.evaluate(() => /cod=5\.1/.test(window.__prompt || '')), `${nome}: currículo não foi enviado na consulta`);
    await p.click('#emx');
    confere(erros.length === 0, `${nome}: erros na página: ${erros.join(' | ')}`);
    console.log(`${nome}: ok (${numeros(st0)})`);
    await p.close();
  }
  await navegador.close();
  if (falhas.length) { console.error('FALHOU:\n- ' + falhas.join('\n- ')); process.exit(1); }
  console.log('teste de fumaça: passou');
})();
