const ENG = new Set(['ms', 'et', 'dn']);
const FISICA = new Set(['d4', 'd5', 'd6', 'd7', 'em', 'ma', 'fm1', 'fm2', 'fm3', 'gt', 'mq', 'fe', 'fc', 'ms', 'et', 'dn', 'e2', 'tm', 'rg', 'co', 'fl', 'pa', 'nu', 'es']);
var DS = {k: 'tudo', s: 'todas', v: 'disc', d: ''};
var FOCO = (() => { try { return localStorage.getItem('pl-foco') !== '0'; } catch(e) { return true; } })();
var FASES_ORD = ['pauta', 'roteiro', 'preview', 'voz', 'final'];
var FASE = {pauta: 'pauta', roteiro: 'roteiro', preview: 'preview', voz: 'voz', final: 'final'};

const DATA = __DATA__;
const PLANS = __PLANS__;
const PRIO = __PRIO__;
const CAL = __CAL__;
var CAL_PULOS = [], CAL_MES = null, calSalva = null;
const planOf = (k, disp) => (PLANS[k] || {})[disp] || null;
const isRe = x => typeof x !== 'string' && x.r;
const YTN = (p, i) => (p.yts && p.yts[i]) || 'yt_ a reservar';
const epTag = (p, i) => p.eps && p.eps[i] ? ` · EP. ${String(p.eps[i]).padStart(2, '0')} · ${YTN(p, i)}` : '';
const epChip = (p, i) => p.eps && p.eps[i] ? ` <em class="ept">EP. ${String(p.eps[i]).padStart(2, '0')} · ${YTN(p, i)}</em>` : '';
const planCnt = p => { const nt = p.t.filter(x => !isRe(x)).length, rt = p.t.length - nt + (p.er || []).length; const okT = p.t.filter(x => x.ok).length, okX = (p.x || []).filter(x => x.ok).length; return {t: nt, e: p.e, r: rt, ok: okT + okX, min: (nt - okT)*18 + (p.e - okX)*30}; };
const hrs = m => m >= 60 ? '≈ ' + Math.round(m/60) + ' h' : '≈ ' + m + ' min';
const planSum = k => { const p = PLANS[k]; if (!p) return null; let t = 0, e = 0, r = 0; let ok = 0, min = 0; Object.values(p).forEach(x => { const c = planCnt(x); t += c.t; e += c.e; r += c.r; ok += c.ok; min += c.min; }); return {t, e, r, ok, min}; };
const planAll = () => { let t = 0, e = 0, ok = 0, min = 0; Object.keys(PLANS).forEach(k => { const s = planSum(k); t += s.t; e += s.e; ok += s.ok; min += s.min; }); return {t, e, ok, min}; };
const strip = pl => { const seg = c => `<i class="sg ${c}"></i>`; return `<span class="strip" aria-hidden="true">${pl.t.map(x => seg(isRe(x) ? 're' : x.ok ? (VID1(x.ok) && VID1(x.ok).s === 'producao' ? 'pd' : 'dn') : (typeof x === 'string' ? x : x.t).startsWith('Complemento') ? 'cp' : 'th')).join('')}${Array.from({length: pl.e}, (_, i) => seg((pl.x && pl.x[i] && pl.x[i].ok) ? (VID1(pl.x[i].ok) && VID1(pl.x[i].ok).s === 'producao' ? 'pd ex' : 'dn ex') : 'ex')).join('')}</span>`; };
const VID1 = id => (DATA.vids || []).find(v => v.id === id);
let OV = {};
const SLAB = {sem:'Sem vídeo', producao:'Em produção', entregue:'Entregue'};
const slotState = (slot, ok) => OV[slot] ? OV[slot].s : ok ? ((VID1(ok) || {}).s || 'entregue') : 'sem';
const promptBtn = slot => `<button type="button" class="pbtn" data-prompt="${esc(slot)}">Copiar prompt do vídeo</button>`;
const stb = (slot, ok) => { const st = slotState(slot, ok); return `<button type="button" class="stb s-${st}" data-slot="${esc(slot)}" aria-label="Situação: ${SLAB[st]}. Mudar">${SLAB[st]}</button>`; };
const okTag = id => { const v = VID1(id), nm = x => x.split('_')[1] ? x.replace('_', ' ') : x; const pub = v && v.s === 'entregue' && v.pub;
  const url = pub && /^https:\/\//.test(pub.url || '') ? pub.url : '';
  const cd = DATA.vids.filter(x => x.dv === id).map(x => nm(x.id)).join(', ');
  return `<span class="okv${v && v.s === 'producao' ? ' pr' : pub ? ' on' : ''}">${pub ? '▶ no ar' : v && v.s === 'entregue' ? '✓ entregue' : 'em produção' + (v && v.fase ? ' · ' + esc(FASE[v.fase] || v.fase) : '')}: ${nm(id)}${pub && pub.d ? ' · ' + esc(pub.d) : ''}${url ? ` · <a href="${esc(url)}" target="_blank" rel="noopener">abrir</a>` : ''}${cd ? ' · curto: ' + esc(cd) : ''}</span>`; };
const TRILHAS = [
  ['Trilha de Física', 'Na ordem da graduação: do ciclo básico às optativas do fim do curso. Em coral, as disciplinas de engenharia que os cursos de física e matemática não trazem.', ['d4','d5','d6','d7','et','dn','ms','fm1','ma','tm','em','mq','fm2','fe','fm3','e2','gt','fl','es','pa','nu','rg','co']],
  ['Trilha de Matemática', 'Na ordem da graduação: do primeiro semestre, com vetores e limites, às equações diferenciais parciais.', ['ga','d8','d13','d9','d10','a2','pe','d11','vc','d14','cn','d15','fc']],];
{ const seq = TRILHAS.flatMap(t => t[2]); DATA.discs.sort((a,b) => seq.indexOf(a.key) - seq.indexOf(b.key)); }
const ST = {entregue:['ok','Entregue'], producao:['prod','Em produção']};
const ORDER = ['entregue','producao'];
const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const cap = s => { s = String(s).trim().replace(/[;.\s]+$/,''); return s.charAt(0).toUpperCase() + s.slice(1); };
const fmtT = s => fmt(cap(s));
const fmt = s => esc(s).replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\*/g,'');
const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;

const MODS = {}, VBY = {};
DATA.discs.forEach(d => d.mods.forEach(m => { MODS[m.id] = {d, m}; }));
DATA.vids.forEach(v => (VBY[v.m] = VBY[v.m] || []).push(v));
const NMOD = Object.keys(MODS).length;
const KINDS = [['tudo','Tudo'],['longo','Longos'],['curto','Curtos']];
const FILTERS = [['todos','Todas'],['entregue','Entregue'],['producao','Em produção'],['sem','Sem vídeo']];
const SHORT = {d4:'Física I',d5:'Física II',d6:'Física III',d7:'Física IV',em:'Eletromag.',e2:'Eletromag. II',d8:'Cálculo I',d9:'Cálculo II',d10:'Cálculo III',d11:'Cálculo IV',d13:'Álg. Linear',d14:'EDO',d15:'EDP',ga:'Geom. Analítica',pe:'Prob. e Estat.',tm:'Termodinâmica',rg:'Rel. Geral',co:'Cosmologia',fl:'Fluidos',pa:'Partículas',nu:'Nuclear',es:'Est. Sólido',a2:'Álg. Linear II',vc:'Var. Complexas',cn:'Cálc. Numérico'};
const TAG = {
  d4:'Movimento, forças, energia e colisões: a física que dá para ver acontecendo.',
  d5:'Tudo que oscila, flui ou esquenta: ondas, som, fluidos e termodinâmica.',
  d6:'Cargas, campos e circuitos: a primeira viagem pelo eletromagnetismo.',
  d7:'Luz, relatividade e o salto para o mundo quântico.',
  em:'O Griffiths (5ª ed.) capítulo por capítulo: campos, potenciais, Maxwell, radiação e relatividade.',
  d8:'Do número real à integral e ao Taylor: o curso inteiro do Guidorizzi, volume 1.',
  d9:'Integral avançada, curvas e todas as ferramentas de várias variáveis (Guidorizzi, volume 2).',
  d10:'Integrais duplas e triplas e o cálculo vetorial até Gauss e Stokes (Guidorizzi, volume 3).',
  d11:'Sequências, séries, séries de potências, Fourier e uma introdução às EDO (Guidorizzi, volume 4).',
  d13:'Vetores, matrizes e autovalores: a estrutura por trás do linear.',
  d14:'Modelagem, Laplace completo e sistemas dinâmicos: o que vem depois do básico de EDO.',
  d15:'Ondas, calor e potenciais: equações no espaço e no tempo, com Fourier.'
};
const NFAM_ = {ma:'Mecânica Analítica',mq:'Mecânica Quântica',fe:'Física Estatística',fm1:'Física Matemática I',fm2:'Física Matemática II',fm3:'Física Matemática III',gt:'Grupos e Tensores',fc:'Física Experimental e Computacional',ms:'Mecânica dos Sólidos',et:'Estática',dn:'Dinâmica',e2:'Eletromagnetismo II',ga:'Geometria Analítica',pe:'Probabilidade e Estatística',tm:'Termodinâmica',rg:'Relatividade Geral',co:'Cosmologia',fl:'Mecânica dos Fluidos',pa:'Física de Partículas',nu:'Física Nuclear',es:'Física do Estado Sólido',a2:'Álgebra Linear II',vc:'Variáveis Complexas',cn:'Cálculo Numérico'};
const FAM = {...NFAM_, d4:'Física I',d5:'Física II',d6:'Física III',d7:'Física IV',em:'Eletromagnetismo',d8:'Cálculo I',d9:'Cálculo II',d10:'Cálculo III',d11:'Cálculo IV',d13:'Álgebra Linear',d14:'EDO',d15:'EDP'};
const SH0 = {d4:'Fís. I',d5:'Fís. II',d6:'Fís. III',d7:'Fís. IV',em:'Eletromag.',d8:'Cálc. I',d9:'Cálc. II',d10:'Cálc. III',d11:'Cálc. IV',d13:'Álg. Linear',d14:'EDO',d15:'EDP'};
const SH = Object.assign({}, SH0, {ma:'Mec. Analítica',mq:'Quântica',fe:'Estatística',fm1:'Fís. Mat. I',fm2:'Fís. Mat. II',fm3:'Fís. Mat. III',gt:'Grupos e Tens.',fc:'Exp. e Comp.',ms:'Sólidos',et:'Estática',dn:'Dinâmica',e2:'Eletromag. II',ga:'Geom. Analítica',pe:'Prob. e Estat.',tm:'Termo.',rg:'Rel. Geral',co:'Cosmo.',fl:'Fluidos',pa:'Partíc.',nu:'Nuclear',es:'Est. Sól.',a2:'Álg. Lin. II',vc:'Complexas',cn:'Numérico'});
const dsp = id => MODS[id].m.disp;
const lbl = (id, from) => MODS[id].d.key === from ? dsp(id) : SH[MODS[id].d.key] + ' ' + dsp(id);
const TABS = [{k:'geral',n:'Visão geral'}, ...DATA.discs.map(d => ({k:d.key, n:SHORT[d.key] || d.name})), {k:'mapa',n:'Mapa'}, {k:'videos',n:'Vídeos'}, {k:'avancadas',n:'Avançadas'}];
const ADV = [
  ['Física Atômica e Molecular','Átomos de muitos elétrons, acoplamento LS, ligação química e espectroscopia. Ref.: Atkins e Friedman, Karplus e Porter.'],
  ['Relatividade em maior profundidade','Além do módulo de Física IV e do capítulo 12 do Eletromagnetismo.'],
  ['Óptica avançada e Laser','Óptica de Fourier, coerência, lasers. Ref.: Hecht, Saleh & Teich.'],
  ['Astrofísica','Estrelas, galáxias e radiação. Ref.: Carroll & Ostlie.']
];

let state = {tab:'geral', q:'', f:'todos', k:'tudo'};
try { const k = localStorage.getItem('pl-kind'); if (KINDS.some(x => x[0] === k)) state.k = k; } catch(e){}
try { const t = location.hash.slice(1); if (TABS.some(x => x.k === t)) state.tab = t; else { const s = localStorage.getItem('pl-tab'); if (TABS.some(x => x.k === s)) state.tab = s; } } catch(e){}

const inK = v => state.k === 'tudo' || v.k === state.k;
const VS = id => (VBY[id] || []).filter(inK);
const best = id => { const v = VS(id); return ORDER.find(s => v.some(x => x.s === s)) || null; };
const passF = id => { const v = VS(id), f = state.f;
  return f === 'todos' ? true : f === 'sem' ? !v.length : v.some(x => x.s === f); };
const cover = mods => { const c = {entregue:0,producao:0}; mods.forEach(m => { const b = best(m.id); if (b) c[b]++; }); return c; };

function ring(c, n, label){
  const r = 44, C = 2*Math.PI*r; let off = 0, segs = '';
  ORDER.forEach((k, i) => { const len = C*c[k]/n; if (!len) return;
    segs += `<circle cx="50" cy="50" r="${r}" fill="none" stroke="var(--${ST[k][0]})" stroke-width="8" stroke-linecap="butt" stroke-dasharray="${len} ${C}" stroke-dashoffset="${-off}" style="filter:drop-shadow(0 0 4px var(--${ST[k][0]}))"/>`; off += len; });
  const pct = Math.round(100*(c.entregue)/n);
  return `<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="${r}" fill="none" stroke="rgba(140,160,255,.12)" stroke-width="8"/>${segs}</svg><div class="v"><b data-count="${pct}">${pct}%</b><small>${label}</small></div>`;
}
function linkify(t, from){
  return esc(t).replace(/((?:MA|MQ|FE|FM1|FM2|FM3|GT|FC|MS|GA|PE|TM|RG|CO|FL|PA|NU|ES|A2|VC|CN|ET|DN|E2) \d+\.\d+|EM \d+\b(?!\.\d)|\b\d{1,2}\.\d{1,2}(?!\.?\d))/g, x => MODS[x] ? `<a href="#" data-go="${x}">${lbl(x, from)}</a>` : x)
    .replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\*/g,'');
}
function vcard(v, withMod){
  const [cls, lab] = ST[v.s];
  const extra = [v.serie, v.n].filter(Boolean).map(esc).join(' · ');
  const mod = withMod ? `<a href="#" class="go" data-go="${v.m}">${lbl(v.m, '')}</a>` : '';
  return `<div class="vc"><span class="kind ${v.k}">${v.k === 'longo' ? 'LONGO' : 'CURTO'}<em>${v.id.split('_')[1]}</em></span><span class="vt">${esc(v.t)}<small><span class="st ${cls}"><span class="lamp ${cls}"></span>${lab}</span>${extra ? `<span>${extra}</span>` : ''}${mod}</small></span></div>`;
}
const CHECK = '<svg viewBox="0 0 24 24"><path d="m5 12 5 5 9-10"/></svg>';
const CHEV = '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><path d="m6 9 6 6 6-6"/></svg>';
function dots(id){
  const v = VS(id); if (!v.length) return '';
  return ORDER.map(k => { const n = v.filter(x => x.s === k).length; return n ? `<span class="dot"><span class="lamp ${ST[k][0]}"></span>${n}</span>` : ''; }).join('');
}
function trackH(pl, m){
  const stops = []; let nt = 0, ne = 0;
  pl.t.forEach(t => { if (isRe(t)) { stops.push(['re', '↺', t.t, null]); return; } nt++; const o = typeof t === 'string' ? {t} : t; stops.push(['t', 'T' + nt, o.t, o.ok]); });
  (pl.x ? pl.x : Array.from({length: pl.e || 0}, () => ({t: 'Integrador do módulo'}))).forEach((q, i) => { ne++; const o = typeof q === 'string' ? {t: q} : q; stops.push(['e', 'E' + (i + 1), o.ok ? o.t : 'Exercícios', o.ok]); });
  (pl.er || []).forEach(x => stops.push(['re', '↺', 'Integrador de outra disciplina', null]));
  if (stops.length < 2) return '';
  return `<div class="track" role="group" aria-label="Episódios do módulo">${stops.map(([k, l, t, ok], i) => { const v = ok ? VID1(ok) : null, st = v ? (v.s === 'producao' ? 'pd' : 'dn') : '';
    return `<button type="button" class="stop ${k} ${st}" data-tk="${i}" title="${esc(t)}"><i class="tkm"></i><b>${l}</b><span>${esc(t)}</span></button>`; }).join('')}</div>`;
}
function modHtml(m){
  const f = m.f, v = VS(m.id), DK = MODS[m.id].d.key, pl = planOf(DK, m.disp);
  let b = '';
  b += `<button type="button" class="mlink" data-copy="${m.id}">Copiar referência do módulo</button>`;
  if (f['Âncora sugerida']) b += `<div class="anchor"><b>Pergunta-âncora</b>${fmt(f['Âncora sugerida'])}</div>`;
  if (m.topics.length) {
    const tv = VS(m.id).filter(x => x.c && x.k === 'longo');
    if (tv.length) {
      const rows = m.topics.map((t, i) => { const code = (t.match(/\((\d+\.\d+\.\d+)\)/) || [])[1];
        const hit = tv.filter(x => x.c.includes('all') || x.c.includes('#' + i) || (code && x.c.includes(code)));
        const st = hit.some(x => x.s === 'entregue') ? 'ok' : hit.length ? 'prod' : '';
        return {t, hit, st}; });
      const done = rows.filter(r => r.st === 'ok').length;
      b += `<p class="tcount">${done} de ${rows.length} tópicos cobertos por longo entregue</p><ul class="tp2">` + rows.map(r =>
        `<li><span class="ck ${r.st}">${r.st ? CHECK : ''}</span><span>${fmtT(r.t)}${r.hit.length ? `<span class="tv">${r.hit.map(x => x.id).join(' · ')}${r.st === 'prod' ? ' · em produção' : ''}</span>` : ''}</span></li>`).join('') + '</ul>';
    } else b += '<ul class="tp">' + m.topics.map(t => `<li>${fmtT(t)}</li>`).join('') + '</ul>';
  }
  if (f['Observação editorial']) b += `<p class="f"><b>Observação</b>${fmt(f['Observação editorial'])}</p>`;
  if (f['Pré-requisitos']) b += `<p class="f"><b>Pré-requisitos</b>${linkify(f['Pré-requisitos'], DK)}</p>`;
  if (f['Pontes']) b += `<p class="f"><b>Pontes</b>${linkify(f['Pontes'], DK)}</p>`;
  if (pl) { const c = planCnt(pl); let nT = 0;
    const det = (arr, head) => arr && arr.length ? `<div class="det"><b>${head}</b><ul>${arr.map(z => `<li>${fmt(cap(z))}</li>`).join('')}</ul></div>` : '';
    const src = u => MODS[u] ? SH[MODS[u].d.key] : '';
    const li = t => { nT++; const SL = `${DK}|${m.disp}|T${nT}`; if (isRe(t)) return `<li class="re${(t.d || []).length ? ' hd' : ''}" ${(t.d || []).length ? 'tabindex="0" data-det' : ''}><i>↺</i><div><small>${m.disp}-T${nT} · reaproveita ${esc(src(t.u))} ${esc(t.r)}</small><a href="#" data-go="${t.u}">${esc(t.t)}</a>${det(t.d, 'Vídeo de outra disciplina, entra na playlist desta')}</div></li>`; const o = typeof t !== 'string' ? t : {t}; const ok = o.ok, cp = o.t.startsWith('Complemento'), dd = o.d || [];
      return `<li class="${cp ? 'cp ' : ''}${ok ? (VID1(ok) && VID1(ok).s === 'producao' ? 'pd ' : 'dn ') : ''}${dd.length ? 'hd' : ''}" ${dd.length ? 'tabindex="0" data-det' : ''}><i>${ok ? (VID1(ok) && VID1(ok).s === 'producao' ? '●' : '✓') : nT}</i><div><small>${m.disp}-T${nT}${epChip(pl, nT - 1)} · ${ok ? (VID1(ok) && VID1(ok).s === 'producao' ? 'em produção' : 'longo entregue') : cp ? 'complemento' : 'teoria'}</small>${esc(o.t)}${ok ? okTag(ok) : ''}${dd.length ? `<span class="nd">${dd.length} ${dd.length > 1 ? 'pontos' : 'ponto'} · toque ou passe o mouse</span>` : ''}${det(dd, ok ? 'Já coberto neste vídeo' : 'O que será tratado')}${promptBtn(SL)}</div>${stb(SL, ok)}</li>`; };
    const exs = (pl.er || []).map(x => `<li class="re ex"><i>↺</i><div><small>reaproveita ${esc(src(x.u))} ${esc(x.r)} · exercícios</small><a href="#" data-go="${x.u}">Integrador de ${esc(src(x.u))} ${esc(MODS[x.u] ? MODS[x.u].m.disp : '')}</a></div></li>`).join('');
    b += `<div class="plan"><div class="planh"><b>Plano de vídeos</b><span>proposta · ${c.t} teoria${c.e ? ' + ' + c.e + ' exercício' + (c.e > 1 ? 's' : '') : ''}${c.r ? ' · ' + c.r + ' reaproveitado' + (c.r > 1 ? 's' : '') : ''}</span></div>${trackH(pl, m)}<ol class="pv">` + pl.t.map(li).join('') + (pl.x ? pl.x.map((q, i) => { const ok = typeof q !== 'string' ? q.ok : null, tt = ok ? q.t : q, ed = (pl.ed || [])[i] || []; const pd = ok && VID1(ok) && VID1(ok).s === 'producao'; return `<li class="ex ${ok ? (pd ? 'pd ' : 'dn ') : ''}${ed.length ? 'hd' : ''}" ${ed.length ? 'tabindex="0" data-det' : ''}><i>${ok ? (pd ? '●' : '✓') : '★'}</i><div><small>${m.disp}-E${i + 1}${epChip(pl, pl.t.length + i)} · exercícios${ok ? (pd ? ' · em produção' : ' · longo entregue') : ' · ≈ 30 min'}</small>${esc(tt)}${ok ? okTag(ok) : ''}${ed.length ? `<span class="nd">problemas de ${ed.length} ${ed.length > 1 ? 'tópicos' : 'tópico'} · toque ou passe o mouse</span>` : ''}${det(ed, 'Problemas que entram')}${promptBtn(`${DK}|${m.disp}|E${i + 1}`)}</div>${stb(`${DK}|${m.disp}|E${i + 1}`, ok)}</li>`; }).join('') : pl.e ? Array.from({length: pl.e}, (_, i) => { const ed = (pl.ed || [])[i] || []; return `<li class="ex ${ed.length ? 'hd' : ''}" ${ed.length ? 'tabindex="0" data-det' : ''}><i>★</i><div><small>${m.disp}-E${i + 1}${epChip(pl, pl.t.length + i)} · exercícios · ≈ 30 min</small>Integrador do módulo${pl.e == 1 && pl.n ? ` · ${esc(pl.n)}` : ''}${ed.length ? `<span class="nd">problemas de ${ed.length} ${ed.length > 1 ? 'tópicos' : 'tópico'} · toque ou passe o mouse</span>` : ''}${det(ed, 'Problemas que entram')}${promptBtn(`${DK}|${m.disp}|E${i + 1}`)}</div>${stb(`${DK}|${m.disp}|E${i + 1}`, null)}</li>`; }).join('') : '') + exs + (!pl.e && !exs ? `<li class="ex off"><i>★</i><div><small>exercícios</small>${esc(pl.n)}</div></li>` : '') + `</ol></div>`; }
  const kl = state.k === 'longo' ? 'longo' : state.k === 'curto' ? 'curto' : 'vídeo';
  b += `<p class="f"><b>Vídeos</b></p>` + (v.length ? `<div class="vl">${v.map(x => vcard(x, false)).join('')}</div>` : `<p class="none">Nenhum ${kl} ainda.</p>`);
  const key = m.id.replace(/\W/g,'_');
  return `<div class="m" id="m-${key}" data-uid="${m.id}"><button class="mh" aria-expanded="false" aria-controls="b-${key}" data-toggle><span class="id">${m.disp}</span><span class="nm">${esc(m.name)}${m.novo ? '<small>novo</small>' : ''}</span><span class="dots">${dots(m.id)}</span>${pl ? (() => { const c = planCnt(pl); return `<span class="plb" title="Plano: ${c.t} de teoria + ${c.e} de exercícios${c.r ? ' + ' + c.r + ' reaproveitados' : ''}">${strip(pl)}<em>${c.t}T${c.e ? '·' + c.e + 'E' : ''}</em></span>`; })() : ''}${CHEV}</button><div class="bodyw" id="b-${key}"><div><div class="body">${b}</div></div></div></div>`;
}
function matches(m, q){
  if (!q) return true;
  const hay = norm([m.id, m.disp, FAM[MODS[m.id].d.key], m.name, m.topics.join(' '), Object.values(m.f).join(' '), VS(m.id).map(v => v.t + ' ' + v.id + ' ' + v.serie).join(' ')].join(' '));
  return q.split(/\s+/).every(w => hay.includes(w));
}
function blocksHtml(d, q){
  let out = '', n = 0;
  d.blocks.forEach(b => {
    const ms = b.ids.map(id => MODS[id] && MODS[id].m).filter(m => m && matches(m, q) && passF(m.id));
    if (!ms.length) return; n += ms.length;
    out += `<div class="blk" id="blk-${d.key}-${d.blocks.indexOf(b)}">${esc(b.name)}<span>${ms.length}</span></div>` + ms.map(modHtml).join('');
  });
  return [out, n];
}
function discView(d){
  const c = cover(d.mods);
  const ord = d.ordem.includes('→') ? d.ordem.replace(/\.$/,'').split('→').map(s => s.trim()) : null;
  const path = ord ? `<div class="plab">Ordem de estudo</div><div class="path">${ord.map(id => `<button data-go="${id}" class="${best(id) ? ST[best(id)][0] : ''}">${dsp(id)}</button>`).join('<span>→</span>')}</div>`
    : (d.ordem ? `<p class="ref" style="grid-column:1/-1;margin:0"><b>Ordem de estudo:</b> ${esc(d.ordem.replace(/^a /,'A '))}</p>` : '');
  const [blocks, n] = blocksHtml(d, '');
  const rail = `<div class="mrail" role="navigation" aria-label="Módulos">${d.blocks.map(b => b.ids.map(id => MODS[id] && MODS[id].m).filter(Boolean).map(m => { const bb = best(m.id); return `<button type="button" class="rm ${bb ? ST[bb][0] : ''}" data-go="${m.id}" data-rm="${m.id}"><span class="lamp ${bb ? ST[bb][0] : 'none'}"></span><i>${esc(m.disp)}</i><span>${esc(m.name)}</span></button>`; }).join('')).join('')}</div>`;
  const chips = `<div class="bchips" role="navigation" aria-label="Blocos"><button class="bx" data-foco="1">${FOCO ? 'Ver todos os módulos em lista' : 'Ver um módulo por vez'}</button>${FOCO ? '' : `<button class="bx" data-expand="1">Expandir tudo</button><button class="bx" data-expand="0">Recolher</button>${d.blocks.map((b, i) => `<button data-blk="blk-${d.key}-${i}">${esc(b.name.replace(/^Cap\. (\d+) · /, '$1 · '))}</button>`).join('')}`}</div>${FOCO ? rail : ''}`;
  const kl = {tudo:'com vídeo', longo:'com longo', curto:'com curto'}[state.k];
  const di = DATA.discs.findIndex(x => x.key === d.key), pv = DATA.discs[di-1], nx = DATA.discs[di+1];
  const crumb = trail(FAM[d.key]);
  const pn = `<nav class="pn">${pv ? `<button data-tab="${pv.key}"><small>← Anterior</small>${esc(FAM[pv.key])}</button>` : '<span></span>'}${nx ? `<button data-tab="${nx.key}"><small>Próxima →</small>${esc(FAM[nx.key])}</button>` : '<span></span>'}</nav>`;
  return `<section class="view">${crumb}<div class="dh"><div><div><h2>${esc(d.name)}</h2><p class="ref">${esc(TAG[d.key] || d.tag || '')}</p>${d.enfoque ? `<p class="enf"><b>Enfoque:</b> ${esc(d.enfoque)}</p>` : ''}${planSum(d.key) ? `<p class="plsum"><b>${planSum(d.key).t}</b> vídeos de teoria · <b>${planSum(d.key).e}</b> de exercícios · <b>${planSum(d.key).t + planSum(d.key).e}</b> no plano${planSum(d.key).ok ? ` (<b>${planSum(d.key).ok}</b> já existem)` : ''}${planSum(d.key).r ? ` · <b>${planSum(d.key).r}</b> reaproveitados de outras disciplinas` : ''} · <b>${hrs(planSum(d.key).min)}</b> a produzir</p><div class="legend"><span><i class="sg th"></i>teoria 15–20 min</span><span><i class="sg ex"></i>exercícios ≈ 30 min</span><span><i class="sg dn"></i>já existe</span>${planSum(d.key).r ? '<span><i class="sg re"></i>reaproveitado</span>' : ''}<span class="lg2">passe o mouse num vídeo para ver o conteúdo</span></div>` : ''}${d.livros ? `<p class="liv"><b>Livros</b>${esc(d.livros)}</p>` : ''}</div><div class="ring">${ring(c, d.mods.length, 'entregue')}</div>${path}</div></div>${n ? chips + blocks : '<p class="empty">Nenhum módulo com esse filtro.</p>'}<p class="ref" style="color:var(--dim);font-size:13px;margin-top:14px">${c.entregue + c.producao} de ${d.mods.length} módulos ${kl} (entregue ou em produção).</p>${pn}</section>`;
}
function overview(){
  return `<section class="view">${planosH()}${prioH()}${discCards()}${dadosH()}${calH()}</section>`;
}
function mapa(){
  let legend = `<div class="legend"><span><span class="lamp ok"></span>Entregue</span><span><span class="lamp prod"></span>Em produção</span><span><span class="lamp none"></span>Sem vídeo</span></div>`;
  legend = legend.replace('Entregue</span>', '✓ Entregue</span>').replace('Em produção</span>', '◐ Em produção</span>');
  return `<section class="view mapa"><div class="dh"><div><div><h2>Mapa dos módulos</h2><p class="ref">Os ${NMOD} módulos das ${DATA.discs.length} disciplinas, na ordem da grade. Toque num módulo para abrir.</p></div></div></div>${(() => { const ch = constelH(), i = ch.indexOf('<div class="cst"'); return ch.slice(0, i) + planosH() + ch.slice(i).replace('class="cst"', 'class="cst" hidden'); })()}${legend}` + DATA.discs.map(d => {
    const c = cover(d.mods), pct = Math.round(100*(c.entregue)/d.mods.length);
    const tile = m => { const b = best(m.id), n = VS(m.id).length;
      const off = !passF(m.id) ? ' off' : '';
      const lab = `<b>${m.disp}</b><span>${esc(m.name)}</span>`;
      return `<button class="tile ${b ? ST[b][0] : ''}${off}" data-go="${m.id}" title="${esc(m.disp + ' ' + m.name)}" aria-label="${esc(m.disp + ' ' + m.name + (b ? ', ' + ST[b][1] : ', sem vídeo'))}">${lab}${n > 1 ? `<sup>${n}</sup>` : ''}</button>`; };
    const tiles = '<div class="cgs">' + d.blocks.map(b => `<div class="cg"><div class="chap">${esc(b.name)}</div><div class="tiles">${b.ids.map(id => tile(MODS[id].m)).join('')}</div></div>`).join('') + '</div>';
    return `<div class="ov"><div class="ovh"><button data-tab="${d.key}"><h3>${esc(d.name.split(' — ')[0])}</h3><p>${esc(d.name.split(' — ')[1] || '')}</p></button><span class="pct">${pct}%</span></div>${tiles}</div>`;
  }).join('') + '</section>';
}
function videosList(q){
  const f = state.f;
  const list = DATA.vids.filter(v => inK(v) && f !== 'sem' && (f === 'todos' || v.s === f) &&
    (!q || norm([v.t, v.id, v.m, v.serie, v.n, MODS[v.m].m.name].join(' ')).includes(q)));
  return ['producao','entregue'].map(k => { const g = list.filter(v => v.s === k); if (!g.length) return '';
    return `<div class="blk">${ST[k][1]}<span>${g.length}</span></div><div class="vl">${g.map(v => vcard(v, true)).join('')}</div>`; }).join('');
}
function pbtn(k, name, sub, d){
  const cur = !state.q.trim() && state.tab === k;
  let bar = '';
  if (d) { const c = cover(d.mods); bar = `<i><s style="width:${100*c.entregue/d.mods.length}%"></s></i>`; }
  return `<button class="pb" data-tab="${k}" aria-current="${cur}">${esc(name)}${sub ? `<small>${esc(sub)}</small>` : ''}${bar}</button>`;
}
const IC = {
  home:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-8 9 8M5 10v10h14V10"/></svg>',
  grid:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>',
  play:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9.5v5l4.5-2.5z"/></svg>',
  search:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'};
function discCards(){
  const D = k => DATA.discs.find(x => x.key === k);
  const G = TRILHAS;
  let num = 0; const card = k => { const d = D(k); num++; if (!d) return ''; const c = cover(d.mods), n = d.mods.length, pct = Math.round(100*c.entregue/n);
    return `<button class="dc" data-tab="${k}" data-tr="${ENG.has(k) ? 2 : TRILHAS.findIndex(t => t[2].includes(k))}" style="--i:${num}" title="${esc((TAG[k] || d.tag || '') + (planSum(k) ? ' · ' + (planSum(k).t + planSum(k).e) + ' vídeos no plano · ' + hrs(planSum(k).min) : ''))}"><span class="spot" aria-hidden="true"></span><span class="dn"><u>${num}</u>${esc(FAM[k])}</span><span class="dm"><b>${c.entregue}</b>/${n} módulos${c.producao ? ` · <em>${c.producao} em produção</em>` : ''}</span><i><s style="width:${pct}%"></s></i></button>`; };
  return `<section class="dcs"><div class="sechr"><h2 class="sech">Disciplinas</h2><button type="button" class="maplk" data-tab="mapa">Mapa de todos os módulos →</button></div>` + G.map(([t,sub,ks]) => { num = 0; return `<div class="dcg"><div class="dcl">${t}<span>${sub}</span></div><div class="dcgrid">${ks.map(card).join('')}</div></div>`; }).join('') + `</section>`;
}
function renderNav(searching){
  const D = k => DATA.discs.find(x => x.key === k);
  const g = (title, keys, w) => `<div class="pg"><b>${title}</b><div class="pgrid w${w}">${keys.map(k => pbtn(k, FAM[k].replace(/^(Física|Cálculo) /, '$1 '), `${D(k).mods.length} módulos`, D(k))).join('')}</div></div>`;
  const cur = state.tab === 'geral' ? 'Início' : state.tab === 'mapa' ? 'Mapa dos módulos' : state.tab === 'videos' ? 'Todos os vídeos' : state.tab === 'avancadas' ? 'Outras possíveis' : FAM[state.tab];
  $('#pick').innerHTML = `<span><small>Disciplina</small>${searching ? 'Resultados da busca' : esc(cur)}</span>${CHEV}`;
  const _p = `<div class="pgrid w3">${pbtn('geral','Início','painel do canal')}${pbtn('mapa','Mapa','todos os módulos')}${pbtn('videos','Vídeos','lista por situação')}</div>` +
    TRILHAS.map(([t,sub,ks]) => g(t, ks, ks.length === 1 ? 1 : 2)).join('') + `<div class="pgrid w1">${pbtn('avancadas','Outras possíveis','ainda sem módulos')}</div>`;
  const dsel = !searching && DATA.discs.find(x => x.key === state.tab);
  const idx = dsel ? `<div class="idx"><b class="idxh">Nesta disciplina</b>${dsel.blocks.map(b => `<div class="idxb">${esc(b.name)}</div>` + b.ids.filter(id => MODS[id]).map(id => { const bb = best(id), mm = MODS[id].m;
    return `<button type="button" class="idxm" data-go="${id}"><span class="lamp ${bb ? ST[bb][0] : 'none'}"></span><i>${mm.disp}</i><span>${esc(mm.name)}</span></button>`; }).join('')).join('')}</div><details class="alld"><summary>Todas as disciplinas</summary>${_p}</details>` : '';
  $('#panel').innerHTML = idx || _p; $('#sheetBody').innerHTML = idx || _p;
  const t = state.tab, on = k => t === k ? ' aria-current="page"' : '';
  $('#bnav').innerHTML = `<button data-tab="geral"${on('geral')}>${IC.home}<span>Início</span></button><button id="bdisc" aria-expanded="false">${IC.grid}<span>Disciplinas</span></button><button data-tab="videos"${on('videos')}>${IC.play}<span>Vídeos</span></button><button id="bsearch">${IC.search}<span>Buscar</span></button>`;
}
function trail(label){
  return `<nav class="trail" aria-label="Você está em"><button data-tab="geral">Início</button><span aria-hidden="true">›</span><b>${esc(label)}</b><span class="trm" id="trailm"></span></nav>`;
}
function render(){
  const q = norm(state.q.trim());
  const cnt = k => DATA.vids.filter(v => k === 'tudo' || v.k === k).length;
  const ki = KINDS.findIndex(x => x[0] === state.k);
  $('#kinds').innerHTML = `<span class="pill" style="transform:translateX(${ki*100}%)"></span>` + KINDS.map(([k,l]) => `<button data-k="${k}" aria-pressed="${state.k===k}">${l}<small>${cnt(k)}</small></button>`).join('');
  const semLab = {tudo:'Sem vídeo', longo:'Sem longo', curto:'Sem curto'}[state.k];
  $('#filters').innerHTML = FILTERS.map(([k,l]) => `<button class="chip" data-f="${k}" aria-pressed="${state.f===k}">${k in ST ? `<span class="lamp ${ST[k][0]}"></span>` : ''}${k === 'sem' ? semLab : l}</button>`).join('');
  renderNav(!!q);
  let html;
  if (q) {
    html = DATA.discs.map(d => { const [b, n] = blocksHtml(d, q); return n ? `<h2 class="dhs">${esc(d.name.split(' — ')[0])}</h2>${b}` : ''; }).join('');
    const vl = videosList(q); if (vl) html += `<h2 class="dhs">Vídeos</h2>${vl}`;
    html = html ? `<section class="view">${html}</section>` : '';
  } else if (state.tab === 'avancadas') html = `<section class="view"><div class="dh"><div><div><h2>Outras disciplinas possíveis</h2><p class="ref">Sem compromisso de produção e ainda sem módulos.</p></div></div></div><div class="adv">${ADV.map(a => `<div class="advc"><b>${esc(a[0])}</b><span>${esc(a[1])}</span></div>`).join('')}</div></section>`;
  else if (state.tab === 'geral') html = overview();
  else if (state.tab === 'mapa') html = mapa();
  else if (state.tab === 'videos') { const vl = videosList(''); html = vl ? `<section class="view">${vl}</section>` : ''; }
  else html = discView(DATA.discs.find(x => x.key === state.tab));
  if (html && !q && ['mapa', 'videos', 'avancadas'].includes(state.tab)) html = html.replace('<section class="view', trail({mapa:'Mapa dos módulos', videos:'Vídeos', avancadas:'Outras possíveis'}[state.tab]) + '<section class="view');
  $('#main').innerHTML = html || '<p class="empty">Nada encontrado com esse filtro.</p>';
  if (state.tab === 'mapa' && !q) { initConstel(); initPlanos(); }
  if (state.tab === 'geral' && !q) initPlanos();
  document.body.classList.toggle('compact', state.tab !== 'geral' || !!q);
  { const isD = !q && !!DATA.discs.find(x => x.key === state.tab), on = FOCO && isD; document.body.classList.toggle('foco', on);
    if (on && !document.querySelector('#main .m.open')) { const d = DATA.discs.find(x => x.key === state.tab), ms = d.blocks.flatMap(b => b.ids).filter(id => MODS[id]);
      const pick = ms.find(id => best(id) === 'producao') || ms.find(id => !best(id)) || ms[0], el = pick && document.getElementById('m-' + pick.replace(/\W/g, '_')); if (el) toggle(el, true); } }

}
function setTab(t){
  state.tab = t; state.q = ''; $('#q').value = '';
  try { history.replaceState(null, '', '#' + t); localStorage.setItem('pl-tab', t); } catch(e){}
}
const slug = id => 'mod-' + id.replace(/[^A-Za-z0-9]+/g, '-');
const SLUGS = {}; Object.keys(MODS).forEach(id => { SLUGS[slug(id)] = id; });
var SELEP = {};
function selEp(m){
  const pl = m.querySelector('.plan'); if (!pl) return;
  const lis = [...pl.querySelectorAll('.pv > li')], stops = [...pl.querySelectorAll('.track .stop')];
  let i = SELEP[m.dataset.uid]; if (!(i >= 0 && i < lis.length)) { i = lis.findIndex(l => !l.classList.contains('dn')); if (i < 0) i = 0; }
  lis.forEach((l, k) => l.classList.toggle('pick', k === i));
  stops.forEach((z, k) => { z.classList.toggle('sel', k === i); z.setAttribute('aria-pressed', k === i); });
}
function toggle(m, open){
  if (open && document.body.classList.contains('foco')) document.querySelectorAll('#main .m.open').forEach(o => { if (o !== m) { o.classList.remove('open'); o.querySelector('.mh').setAttribute('aria-expanded', 'false'); document.querySelectorAll('.idxm,.rm').forEach(b => { if (b.dataset.go === o.dataset.uid) b.classList.remove('on'); }); } });
  m.classList.toggle('open', open);
  if (open) selEp(m);
  if (open) { try { history.replaceState(null, '', '#' + slug(m.dataset.uid)); } catch(e){} }
  m.querySelector('.mh').setAttribute('aria-expanded', open);
  document.querySelectorAll('.idxm,.rm').forEach(b => { if (b.dataset.go === m.dataset.uid) b.classList.toggle('on', open); });
  const tm = $('#trailm'), mm = MODS[m.dataset.uid];
  if (tm && mm) { if (open) { tm.textContent = '› ' + mm.m.disp + ' ' + mm.m.name; tm.dataset.uid = m.dataset.uid; } else if (tm.dataset.uid === m.dataset.uid) { tm.textContent = ''; tm.dataset.uid = ''; } }
}
function go(id){
  const {d} = MODS[id];
  state.f = 'todos'; setTab(d.key); render();
  const el = document.getElementById('m-' + id.replace(/\W/g,'_'));
  if (!el) return;
  toggle(el, true);
  const y = el.getBoundingClientRect().top + scrollY - $('.bar').offsetHeight - 16;
  scrollTo({top: y, behavior: RM ? 'auto' : 'smooth'});
  el.classList.remove('flash'); void el.offsetWidth; el.classList.add('flash');
}
function sheet(open){ $('#sheet').hidden = !open; $('#scrim').hidden = !open; const b = $('#bdisc'); if (b) b.setAttribute('aria-expanded', open); document.body.style.overflow = open ? 'hidden' : ''; }
// o visualizador do Claude envolve a página com "[hidden]{display:none!important}": no computador a lateral
// não pode depender de um atributo hidden sobrescrito por CSS, então ela simplesmente nunca fica escondida.
$('#panel').hidden = false;
function closeNav(){ sheet(false); $('#pick').setAttribute('aria-expanded', 'false'); }
$('#pick').addEventListener('click', () => { if (matchMedia('(max-width:879px)').matches) { sheet($('#sheet').hidden); return; } $('#pick').setAttribute('aria-expanded', 'true'); });
$('#scrim').addEventListener('click', () => sheet(false));
addEventListener('keydown', e => { if (e.key === 'Escape') sheet(false); });
document.addEventListener('click', e => {
  const bk = e.target.closest('[data-blk]'); if (bk) { const el = document.getElementById(bk.dataset.blk); if (el) scrollTo({top: el.getBoundingClientRect().top + scrollY - 90, behavior: RM ? 'auto' : 'smooth'}); return; }
  const pb = e.target.closest('[data-prompt]'); if (pb) { abrirPrompt(pb.dataset.prompt); return; }
  const cv2 = e.target.closest('[data-cstv]'); if (cv2) { const rede = cv2.dataset.cstv === 'rede'; document.querySelectorAll('.cstsw button').forEach(b => b.setAttribute('aria-pressed', b === cv2)); const a = $('#pls'), r = $('#cst'); if (a) a.hidden = rede; if (r) r.hidden = !rede; return; }
  const fo = e.target.closest('[data-foco]'); if (fo) { FOCO = !FOCO; try { localStorage.setItem('pl-foco', FOCO ? '1' : '0'); } catch(er){} render(); return; }
  const tk = e.target.closest('[data-tk]'); if (tk && document.body.classList.contains('foco')) { const pl = tk.closest('.plan'), mm = tk.closest('.m'); if (pl && mm) { SELEP[mm.dataset.uid] = +tk.dataset.tk; selEp(mm); } return; }
  if (tk) { const pl = tk.closest('.plan'), li = pl && pl.querySelectorAll('.pv li')[+tk.dataset.tk]; if (li) { pl.querySelectorAll('.track .stop').forEach(z => z.classList.toggle('sel', z === tk)); li.scrollIntoView({block: 'center', behavior: RM ? 'auto' : 'smooth'}); li.classList.add('x'); li.classList.remove('flash'); void li.offsetWidth; li.classList.add('flash'); } return; }
  const cp = e.target.closest('[data-copy]'); if (cp) { copiaRef(cp.dataset.copy); return; }
  const ex = e.target.closest('[data-expand]'); if (ex) { document.querySelectorAll('#main .m').forEach(m => toggle(m, ex.dataset.expand === '1')); return; }
  if (e.target.closest('#cmdk')) { pal(true); return; }
  const bd = e.target.closest('#bdisc'); if (bd) { sheet($('#sheet').hidden); return; }
  if (e.target.closest('#bsearch')) { pal(true); return; }
  const t = e.target.closest('[data-tab],[data-f],[data-go],[data-k],[data-toggle]'); if (!t) return;
  if (t.dataset.go) { e.preventDefault(); closeNav(); go(t.dataset.go); return; }
  if ('toggle' in t.dataset) { const m = t.closest('.m'); toggle(m, !m.classList.contains('open')); return; }
  if (t.dataset.k) { state.k = t.dataset.k; try { localStorage.setItem('pl-kind', state.k); } catch(e){} render(); return; }
  if (t.dataset.f) { state.f = t.dataset.f; render(); return; }
  if (t.dataset.tab) { setTab(t.dataset.tab); closeNav(); render(); scrollTo({top: 0, behavior: RM ? 'auto' : 'smooth'}); }
});
$('#q').addEventListener('input', e => { state.q = e.target.value; render(); });
$('header h1').addEventListener('click', () => { if (document.body.classList.contains('compact')) { state.q = ''; $('#q').value = ''; setTab('geral'); render(); scrollTo({top: 0}); } });
addEventListener('hashchange', () => { const t = location.hash.slice(1); if (SLUGS[t]) { go(SLUGS[t]); return; } if (t !== state.tab && TABS.some(x => x.k === t)) { setTab(t); render(); } });
render();
{ const h = location.hash.slice(1); if (SLUGS[h]) go(SLUGS[h]); }
// barra some ao rolar para baixo e volta ao subir
(() => { let last = scrollY; const bar = $('.bar');
  addEventListener('scroll', () => { const y = scrollY, dy = y - last; last = y;
    const busy = document.activeElement === $('#q');
    if (y < 160 || busy || dy < -6) bar.classList.remove('hide'); else if (dy > 8) bar.classList.add('hide'); }, {passive: true});
})();
addEventListener('keydown', e => { if (e.key === '/' && document.activeElement.tagName !== 'INPUT') { e.preventDefault(); $('#q').focus(); } });

/* Paleta "Ir para" */
const PIDX = []; const nrm = x => norm(String(x || ''));
DATA.discs.forEach(d => { PIDX.push({k:'d', id:d.key, t:FAM[d.key] || d.name, s:TAG[d.key] || d.tag || '', h:nrm((FAM[d.key]||'') + ' ' + d.name)});
  d.mods.forEach(m => PIDX.push({k:'m', id:m.id, t:m.name, s:(SH[d.key] || d.name) + ' ' + m.disp, h:nrm(m.name + ' ' + m.disp + ' ' + (SH[d.key]||'') + ' ' + (FAM[d.key]||'') + ' ' + m.topics.join(' '))})); });
DATA.vids.forEach(v => MODS[v.m] && PIDX.push({k:'v', id:v.m, t:v.t, s:v.id.replace('_',' ') + ' · ' + lbl(v.m, ''), h:nrm(v.t + ' ' + v.id + ' ' + v.id.replace('_',' '))}));
let palSel = 0, palRes = [];
function palFind(q){ const w = nrm(q).split(/\s+/).filter(Boolean); if (!w.length) return PIDX.filter(x => x.k === 'd');
  const r = PIDX.filter(x => w.every(z => x.h.includes(z))); const ph = w.join(' '), sc = x => { const t = nrm(x.t); return (t === ph ? 0 : t.startsWith(ph) ? 1 : t.includes(ph) ? 2 : t.includes(w[0]) ? 3 : 5) + (x.k === 'd' ? 0 : x.k === 'm' ? .1 : .2); };
  return r.sort((a,b) => sc(a) - sc(b)).slice(0, 40); }
const PK = {d:['Disciplina','◆'], m:['Módulo','▸'], v:['Vídeo','▶']};
function palDraw(){ const r = $('#palr'); r.innerHTML = palRes.length ? palRes.map((x,i) => `<button role="option" class="po${i === palSel ? ' on' : ''}" data-pi="${i}"><i class="pk ${x.k}">${PK[x.k][1]}</i><span><b>${esc(x.t)}</b><small>${PK[x.k][0]} · ${esc(x.s)}</small></span></button>`).join('') : '<p class="pe0">Nada encontrado.</p>';
  const on = r.querySelector('.on'); if (on) on.scrollIntoView({block:'nearest'}); }
function pal(open){ $('#pal').hidden = !open; document.body.style.overflow = open ? 'hidden' : ''; if (open) { $('#palq').value = ''; palRes = palFind(''); palSel = 0; palDraw(); setTimeout(() => $('#palq').focus(), 20); } }
function palGo(x){ pal(false); if (!x) return; if (x.k === 'd') { setTab(x.id); closeNav(); render(); scrollTo({top: 0, behavior: RM ? 'auto' : 'smooth'}); } else go(x.id); }
$('#palq').addEventListener('input', e => { palRes = palFind(e.target.value); palSel = 0; palDraw(); });
$('#palq').addEventListener('keydown', e => { if (e.key === 'ArrowDown') { e.preventDefault(); palSel = Math.min(palRes.length - 1, palSel + 1); palDraw(); } else if (e.key === 'ArrowUp') { e.preventDefault(); palSel = Math.max(0, palSel - 1); palDraw(); } else if (e.key === 'Enter') { e.preventDefault(); palGo(palRes[palSel]); } });
$('#palr').addEventListener('click', e => { const b = e.target.closest('[data-pi]'); if (b) palGo(palRes[+b.dataset.pi]); });
$('#pal').addEventListener('click', e => { if (e.target.id === 'pal') pal(false); });
addEventListener('keydown', e => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); pal($('#pal').hidden); } else if (e.key === 'Escape' && !$('#pal').hidden) pal(false); });

/* Céu interativo: parallax, constelação perto do cursor, ondas no clique */
(() => {
  const cv = $('#sky'), cx = cv.getContext('2d'); let W, H, stars = [], nodes = [], waves = [], dpr = Math.min(2, devicePixelRatio || 1);
  let pool = [], down = false, eaten = 0, mx = 0, my = 0, tx = 0, ty = 0, px = -9999, py = -9999, pa = 0, lastMove = 0;
  const COL = ['63,224,255','143,123,255','255,79,216'];
  addEventListener('pointermove', e => { px = e.clientX; py = e.clientY; lastMove = performance.now(); if (e.pointerType === 'mouse') { tx = (e.clientX / innerWidth - .5); ty = (e.clientY / innerHeight - .5); } }, {passive: true});
  document.addEventListener('pointerleave', () => { px = py = -9999; });
  addEventListener('pointerup', () => { down = false; }, {passive: true}); addEventListener('pointercancel', () => { down = false; }, {passive: true});
  addEventListener('pointerdown', e => { if (e.target.closest('input,textarea,.stpop,#pal')) return; down = true; px = e.clientX; py = e.clientY; lastMove = performance.now();
    waves.push({x: e.clientX, y: e.clientY, t: performance.now(), c: COL[waves.length % 3]}); if (waves.length > 6) waves.shift();
    for (const n of nodes) { const dx = n.x - e.clientX, dy = n.y - e.clientY, d = Math.hypot(dx, dy) || 1; if (d < 260) { const f = (260 - d)/260*3.2; n.vx += dx/d*f; n.vy += dy/d*f; } }
    if (RM) draw(performance.now()); }, {passive: true});
  function size(){ W = innerWidth; H = innerHeight; cv.width = W*dpr; cv.height = H*dpr; cx.setTransform(dpr,0,0,dpr,0,0);
    stars = Array.from({length: Math.round(W*H/5200)}, () => ({x: Math.random()*W, y: Math.random()*H, r: Math.random()*1.2 + .2, p: Math.random()*6.28, s: .4 + Math.random()*1.2, h: Math.random() < .15 ? (Math.random() < .5 ? '63,224,255' : '255,79,216') : '230,235,255'}));
    nodes = Array.from({length: Math.min(90, Math.round(W*H/16000))}, (_, i) => ({x: Math.random()*W, y: Math.random()*H, vx: (Math.random()-.5)*.25, vy: (Math.random()-.5)*.25, c: COL[i % 3], r: 1.2 + Math.random()*1.3})); }
  function draw(t){ cx.clearRect(0,0,W,H);
    const near = px > -999 && t - lastMove < 2600; pa += ((near ? 1 : 0) - pa)*.06;
    if (pa > .02) { const g = cx.createRadialGradient(px, py, 0, px, py, 240); g.addColorStop(0, `rgba(63,224,255,${.10*pa})`); g.addColorStop(.5, `rgba(143,123,255,${.05*pa})`); g.addColorStop(1, 'rgba(0,0,0,0)'); cx.fillStyle = g; cx.fillRect(px-240, py-240, 480, 480); }
    for (const s of stars){ let a = .35 + .45*Math.sin(s.p + t*.0006*s.s);
      const sx = ((s.x - mx*28*s.r) % W + W) % W, sy = ((s.y - scrollY*.04*s.r - my*20*s.r) % H + H) % H;
      for (const w of waves) { const R = (t - w.t)*.55, d = Math.hypot(sx - w.x, sy - w.y); if (Math.abs(d - R) < 26) a += .9*(1 - Math.abs(d - R)/26)*Math.max(0, 1 - R/900); }
      cx.fillStyle = `rgba(${s.h},${Math.min(1, Math.max(.08,a))})`; cx.beginPath(); cx.arc(sx, sy, s.r, 0, 6.29); cx.fill(); }
    for (const n of nodes) {
      if (pa > .02) { const dx = px - n.x, dy = py - n.y, d = Math.hypot(dx, dy); if (d < 220 && d > 30) { n.vx += dx/d*.018*pa; n.vy += dy/d*.018*pa; } else if (d <= 30) { n.vx -= dx/(d||1)*.05; n.vy -= dy/(d||1)*.05; } }
      n.vx *= .975; n.vy *= .975; n.vx += (Math.random()-.5)*.012; n.vy += (Math.random()-.5)*.012;
      n.x += n.vx; n.y += n.vy; if (n.x < -20) n.x = W + 20; if (n.x > W + 20) n.x = -20; if (n.y < -20) n.y = H + 20; if (n.y > H + 20) n.y = -20; }
    cx.lineWidth = 1;
    for (let i = 0; i < nodes.length; i++) { const a = nodes[i]; const da = Math.hypot(a.x - px, a.y - py); const la = pa > .02 && da < 230 ? (1 - da/230)*pa : 0;
      if (la > 0) { cx.strokeStyle = `rgba(${a.c},${.35*la})`; cx.beginPath(); cx.moveTo(a.x, a.y); cx.lineTo(px, py); cx.stroke(); }
      for (let j = i + 1; j < nodes.length; j++) { const b = nodes[j], d = Math.hypot(a.x - b.x, a.y - b.y); if (d > 130) continue;
        const db = Math.hypot(b.x - px, b.y - py), boost = pa > .02 ? Math.max(0, 1 - Math.min(da, db)/260)*pa : 0, al = (1 - d/130)*(.07 + .38*boost);
        if (al > .01) { cx.strokeStyle = `rgba(${a.c},${al})`; cx.beginPath(); cx.moveTo(a.x, a.y); cx.lineTo(b.x, b.y); cx.stroke(); } }
      cx.fillStyle = `rgba(${a.c},${.45 + .5*la})`; cx.beginPath(); cx.arc(a.x, a.y, a.r + 1.4*la, 0, 6.29); cx.fill(); }
    const inner = document.body.classList.contains('compact');
    let bgh = null; if (inner && W > 720) { const r = W > 720 ? 30 : 21; bgh = {x: W - (W > 720 ? 170 : 62), y: W > 720 ? 48 : 46, r, t};
      cx.save(); cx.translate(bgh.x, bgh.y); const sy = .09, br = RM ? 1 : 1 + .05*Math.sin(t*.0013);
      cx.globalCompositeOperation = 'lighter'; let g = cx.createRadialGradient(0, 0, r, 0, 0, r*5); g.addColorStop(0, 'rgba(255,150,60,.16)'); g.addColorStop(1, 'rgba(255,110,30,0)'); cx.fillStyle = g; cx.beginPath(); cx.arc(0, 0, r*5, 0, 6.29); cx.fill();
      g = cx.createRadialGradient(0, -r*.1, r*.98, 0, -r*.1, r*1.9); g.addColorStop(0, 'rgba(255,236,200,.8)'); g.addColorStop(.15, 'rgba(255,170,80,.5)'); g.addColorStop(1, 'rgba(255,110,30,0)'); cx.fillStyle = g; cx.beginPath(); cx.arc(0, -r*.1, r*1.9, 0, 6.29); cx.fill();
      cx.globalCompositeOperation = 'source-over'; cx.fillStyle = '#000'; cx.beginPath(); cx.arc(0, 0, r, 0, 6.29); cx.fill();
      const fl = Math.max(0, 1 - (performance.now() - (window.__bhFlash || 0))/520);
      cx.globalCompositeOperation = 'lighter'; cx.strokeStyle = 'rgba(255,244,222,.9)'; cx.lineWidth = 1.3*(1 + fl*1.8); cx.beginPath(); cx.arc(0, 0, r*1.02, 0, 6.29); cx.stroke();
      cx.save(); cx.scale(1, sy); cx.globalAlpha = .9*br; g = cx.createRadialGradient(0, 0, r*.96, 0, 0, r*4.6); g.addColorStop(0, 'rgba(255,242,214,0)'); g.addColorStop(.04, 'rgba(255,246,225,1)'); g.addColorStop(.14, 'rgba(255,179,71,.95)'); g.addColorStop(.42, 'rgba(255,122,26,.6)'); g.addColorStop(1, 'rgba(194,65,12,0)'); cx.fillStyle = g; cx.beginPath(); cx.arc(0, 0, r*4.6, 0, 6.29); cx.fill(); cx.restore(); cx.restore(); }
    if (!RM) {
      const bh = window.__bh, hole = inner ? bgh : (bh && t - bh.t < 250 ? bh : null), cap = W > 720 ? 320 : 150;
      let nb = 1.2 + Math.random(); while (pool.length < cap && nb-- > 0) pool.push({x: Math.random()*W, y: Math.random()*H, vx: (Math.random()-.5)*.3, vy: (Math.random()-.5)*.3, a: 0, r: .7 + Math.random()*1.4, c: COL[(Math.random()*3)|0], k: 0, born: t});
      for (let i = pool.length - 1; i >= 0; i--) { const s = pool[i];
        if (!s.k && down && px > -999) { const dx = px - s.x, dy = py - s.y, d = Math.hypot(dx, dy) || 1; if (d < 240) { const f = Math.min(1, 40/d)*.22 + .05; s.vx += dx/d*f; s.vy += dy/d*f; s.vx *= .9; s.vy *= .9; } }
        if (hole) { const dx = hole.x - s.x, dy = hole.y - s.y, d = Math.hypot(dx, dy) || 1, reach = hole.r*4.2;
          if (d < reach) { const f = Math.min(2.2, (hole.r*hole.r*5)/(d*d)) * .35; s.vx += dx/d*f - dy/d*f*.35; s.vy += dy/d*f + dx/d*f*.35; }
          if (d < hole.r*.9 && !s.k) { s.k = 1; s.dead = t; eaten++; if (eaten % 5 === 0) window.__bhFlash = t; } }
        s.vx *= .985; s.vy *= .985; s.x += s.vx; s.y += s.vy;
        s.a = s.k ? Math.max(0, 1 - (t - s.dead)/380) : Math.min(1, (t - s.born)/600);
        if (s.k && t - s.dead > 380 || s.x < -40 || s.x > W + 40 || s.y < -40 || s.y > H + 40) { pool[i] = pool[pool.length - 1]; pool.pop(); continue; }
        const sp = Math.hypot(s.vx, s.vy), rr = s.k ? s.r*s.a : s.r;
        if (s.k || sp > 1.2) { const L = Math.min(14, sp*(s.k ? 5 : 3)); cx.strokeStyle = s.k ? `rgba(255,150,50,${.8*s.a})` : `rgba(${s.c},${.35*s.a})`; cx.lineWidth = Math.max(.6, rr); cx.beginPath(); cx.moveTo(s.x, s.y); cx.lineTo(s.x - s.vx/(sp||1)*L, s.y - s.vy/(sp||1)*L); cx.stroke(); }
        cx.fillStyle = s.k ? `rgba(255,170,70,${s.a})` : `rgba(${s.c},${.35 + .55*s.a})`; cx.beginPath(); cx.arc(s.x, s.y, rr + (down && !s.k && sp > .6 ? .5 : 0), 0, 6.29); cx.fill(); } }
    waves = waves.filter(w => t - w.t < 1700);
    for (const w of waves) { const k = (t - w.t)/1700, R = 20 + (t - w.t)*.55; cx.strokeStyle = `rgba(${w.c},${.55*(1 - k)})`; cx.lineWidth = 2*(1 - k) + .5; cx.beginPath(); cx.arc(w.x, w.y, R, 0, 6.29); cx.stroke();
      cx.strokeStyle = `rgba(${w.c},${.25*(1 - k)})`; cx.beginPath(); cx.arc(w.x, w.y, R*.62, 0, 6.29); cx.stroke(); }
    mx += (tx - mx)*.05; my += (ty - my)*.05;
    if (!RM && !document.hidden) requestAnimationFrame(draw); }
  size(); addEventListener('resize', size); requestAnimationFrame(draw);
  document.addEventListener('visibilitychange', () => { if (!document.hidden && !RM) requestAnimationFrame(draw); });
  if (RM) addEventListener('scroll', () => requestAnimationFrame(draw), {passive: true});
})();

/* Cartões: inclinação e luz seguindo o mouse */
if (!RM && matchMedia('(hover:hover)').matches) {
  document.addEventListener('pointermove', e => { const c = e.target.closest && e.target.closest('.dc'); document.querySelectorAll('.dc.tilt').forEach(x => { if (x !== c) { x.classList.remove('tilt'); x.style.transform = ''; } }); if (!c) return;
    const r = c.getBoundingClientRect(), x = (e.clientX - r.left)/r.width, y = (e.clientY - r.top)/r.height;
    c.classList.add('tilt'); c.style.setProperty('--mx', x*100 + '%'); c.style.setProperty('--my', y*100 + '%');
    c.style.transform = `perspective(700px) rotateX(${(.5 - y)*7}deg) rotateY(${(x - .5)*9}deg) translateY(-2px)`; }, {passive: true});
}

(function(){try{var b=document.createElement('button');b.className='totop';b.setAttribute('aria-label','Voltar ao topo');b.textContent='↑';
b.onclick=function(){window.scrollTo({top:0,behavior:'smooth'})};document.body.appendChild(b);
addEventListener('scroll',function(){b.classList.toggle('on',scrollY>700)},{passive:true});}catch(e){}})();

(function(){
  const tip = document.createElement('div'); tip.className = 'tipx'; tip.setAttribute('role','tooltip'); document.body.appendChild(tip);
  let cur = null;
  const show = li => { const dt = li.querySelector('.det'); if (!dt || li.classList.contains('x')) return; cur = li; tip.innerHTML = dt.innerHTML; tip.classList.add('on');
    const r = li.getBoundingClientRect(), w = Math.min(340, innerWidth - 24); tip.style.width = w + 'px';
    let x = r.right + 12; if (x + w > innerWidth - 12) x = Math.max(12, r.left + 40); const h = tip.offsetHeight; let y = r.top; if (y + h > innerHeight - 12) y = Math.max(12, innerHeight - h - 12);
    if (x < r.right && r.left + 40 === x) { y = r.bottom + 8; if (y + h > innerHeight - 12) y = Math.max(12, r.top - h - 8); }
    tip.style.left = x + 'px'; tip.style.top = y + 'px'; };
  const hide = () => { cur = null; tip.classList.remove('on'); };
  if (matchMedia('(hover:hover)').matches) {
    document.addEventListener('mouseover', e => { const li = e.target.closest && e.target.closest('.pv li[data-det]'); if (li) { if (li !== cur) show(li); } else if (cur) hide(); });
    document.addEventListener('scroll', hide, true);
  }
  document.addEventListener('click', e => { if (e.target.closest('a,.stb,.stpop,.pbtn')) return; const li = e.target.closest && e.target.closest('.pv li[data-det]'); if (li) { li.classList.toggle('x'); hide(); } });
  document.addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && e.target.matches && e.target.matches('.pv li[data-det]')) { e.preventDefault(); e.target.classList.toggle('x'); hide(); } });
})();

/* ===== Marcação de vídeos (salva no atlas, vale para todos) ===== */
const BASE = {vids: JSON.parse(JSON.stringify(DATA.vids)), plans: JSON.parse(JSON.stringify(PLANS))};
const nk = x => norm(String(x).replace(/[`*]/g, '').replace(/[;.\s]+$/, '').trim());
function melhorTopico(T, z){ let best = null, bi = -1;
  T.forEach((t, i) => [t].concat(t.split(';').map(x => x.trim()).filter(Boolean)).forEach(c => {
    const k = c === z ? [3, c.length] : z.startsWith(c) ? [2, c.length] : c.startsWith(z) ? [1, z.length] : null;
    if (k && (!best || k[0] > best[0] || (k[0] === best[0] && k[1] > best[1]))) { best = k; bi = i; } }));
  return bi; }
function topicIdx(mod, dl){ const T = mod.topics.map(nk); const out = [];
  dl.forEach(d => { const i = melhorTopico(T, nk(d)); if (i >= 0 && !out.includes('#' + i)) out.push('#' + i); }); return out; }
function applyOV(){
  DATA.vids = JSON.parse(JSON.stringify(BASE.vids));
  const P = JSON.parse(JSON.stringify(BASE.plans)); Object.keys(PLANS).forEach(k => delete PLANS[k]); Object.assign(PLANS, P);
  const drop = new Set();
  Object.entries(OV).forEach(([slot, o]) => {
    const [dk, disp, sl] = slot.split('|'); const pl = (PLANS[dk] || {})[disp]; if (!pl || !sl) return;
    const d = DATA.discs.find(x => x.key === dk), mod = d && d.mods.find(x => x.disp === disp); if (!mod) return;
    const isT = sl[0] === 'T', n = +sl.slice(1) - 1; let item;
    if (isT) { item = pl.t[n]; if (item == null || isRe(item)) return; if (typeof item === 'string') item = pl.t[n] = {t: item}; }
    else { if (n >= (pl.e || 0)) return; if (!pl.x) pl.x = Array.from({length: pl.e}, () => 'Integrador do módulo');
      while (pl.x.length <= n) pl.x.push('Integrador do módulo');
      item = pl.x[n]; if (typeof item === 'string') item = pl.x[n] = {t: item === 'Integrador do módulo' ? 'Exercícios integradores do módulo ' + disp : item}; }
    const prev = item.ok;
    if (o.s === 'sem') { if (prev) drop.add(prev); delete item.ok; return; }
    const yi = isT ? n : pl.t.length + n, id = (o.id && String(o.id).trim()) || prev || (pl.yts && pl.yts[yi]) || item.a || (pl.ea || [])[n] || ('novo_' + dk + '_' + disp + '-' + sl);
    item.ok = id;
    let v = DATA.vids.find(x => x.id === id);
    if (!v && prev) { v = DATA.vids.find(x => x.id === prev); if (v) v.id = id; }
    if (v) v.s = o.s;
    else { v = {id, t: item.t, m: mod.id, s: o.s, n: '', serie: FAM[dk] || '', k: 'longo', c: isT ? topicIdx(mod, item.d || []) : []}; DATA.vids.push(v); }
    if (o.s === 'producao' && o.f && FASE[o.f]) v.fase = o.f;
    if (o.url && o.s === 'entregue') v.pub = {d: (v.pub && v.pub.d) || String(o.at || '').slice(0, 10), url: o.url};
  });
  DATA.vids = DATA.vids.filter(v => !drop.has(v.id));
  Object.keys(VBY).forEach(k => delete VBY[k]); DATA.vids.forEach(v => (VBY[v.m] = VBY[v.m] || []).push(v));
  for (let i = PIDX.length - 1; i >= 0; i--) if (PIDX[i].k === 'v') PIDX.splice(i, 1);
  DATA.vids.forEach(v => MODS[v.m] && PIDX.push({k:'v', id:v.m, t:v.t, s:v.id.replace('_',' ') + ' · ' + lbl(v.m, ''), h:nrm(v.t + ' ' + v.id + ' ' + v.id.replace('_',' '))}));
}
function rerender(){ const open = [...document.querySelectorAll('#main .m.open')].map(m => m.dataset.uid), y = scrollY;
  render(); open.forEach(u => { const el = document.getElementById('m-' + u.replace(/\W/g,'_')); if (el) { el.classList.add('open'); el.querySelector('.mh').setAttribute('aria-expanded', 'true'); selEp(el); } });
  scrollTo(0, y); }
const ATLAS_URL = 'https://claude.ai/artifact/TFdJzpBzZSEbuvUeHUng2j';
function copiaRef(id){
  const mm = MODS[id]; if (!mm) return;
  const txt = `${SH[mm.d.key] || FAM[mm.d.key]} ${mm.m.disp} · ${mm.m.name} (Atlas Parallax: ${ATLAS_URL}#${slug(id)})`;
  const ok = () => toast('Referência copiada: ' + (SH[mm.d.key] || FAM[mm.d.key]) + ' ' + mm.m.disp);
  const reserva = () => { const ta = document.createElement('textarea'); ta.value = txt; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0'; document.body.appendChild(ta); ta.select();
    let feito = false; try { feito = document.execCommand('copy'); } catch(e){} ta.remove(); feito ? ok() : toast(txt); };
  try { navigator.clipboard.writeText(txt).then(ok, reserva); } catch(e){ reserva(); }
}
function toast(msg){ const t = $('#toast'); t.textContent = msg; t.classList.add('on'); clearTimeout(toast.h); toast.h = setTimeout(() => t.classList.remove('on'), 2600); }

/* Próximos da fila: primeiro vídeo sem marcação depois do último feito, em cada disciplina em andamento */
function slotsOf(d){ const out = []; d.blocks.forEach(b => b.ids.forEach(id => { const mm = MODS[id] && MODS[id].m; if (!mm) return; const pl = planOf(d.key, mm.disp); if (!pl) return;
  pl.t.forEach((t, i) => { if (isRe(t)) return; const o = typeof t === 'string' ? {t} : t; out.push({slot: `${d.key}|${mm.disp}|T${i + 1}`, lab: `${mm.disp}-T${i + 1}`, t: o.t, ok: o.ok, mid: mm.id}); });
  for (let i = 0; i < (pl.e || 0); i++) { const q = pl.x && pl.x[i], o = typeof q === 'string' ? {t: q} : (q || {t: 'Integrador do módulo'}); out.push({slot: `${d.key}|${mm.disp}|E${i + 1}`, lab: `${mm.disp}-E${i + 1}`, t: o.t, ok: o.ok, mid: mm.id}); } })); return out; }

(async () => {
  if (!window.claude || !claude.use) return;
  const db = await claude.use('db'); if (!db) return;
  const user = await claude.use('user');
  let can = false; try { can = !!((await user?.isOwner()) || (await user?.canEdit())); } catch(e){}
  const col = db.collection('status');
  let timer = setTimeout(() => toast('As marcações ainda não carregaram; mostrando o plano base.'), 10000);
  col.onSnapshot(snap => { if (!snap.metadata.fromCache) clearTimeout(timer);
    const nv = {}; CAL_PULOS = []; snap.docs.forEach(x => { const b = x.data(); if (b && Array.isArray(b.pulos)) CAL_PULOS = b.pulos.filter(d => /^\d{4}-\d\d-\d\d$/.test(d)).slice(0, 400); if (b && typeof b.slot === 'string' && SLAB[b.s]) nv[b.slot] = {s: b.s, id: typeof b.id === 'string' ? b.id.slice(0, 24) : '', at: typeof b.at === 'string' ? b.at.slice(0, 30) : '', f: typeof b.f === 'string' && FASE[b.f] ? b.f : '', url: typeof b.url === 'string' && /^https:\/\//.test(b.url) ? b.url.slice(0, 200) : ''}; });
    OV = nv; applyOV(); rerender(); },
    () => { clearTimeout(timer); toast('Não deu para carregar as marcações agora.'); });
  if (!can) return;
  calSalva = dia => { const p = CAL_PULOS.includes(dia) ? CAL_PULOS.filter(d => d !== dia) : [...CAL_PULOS, dia].sort();
    return col.doc('calendario').set({pulos: p, at: new Date().toISOString()}).then(() => toast(p.includes(dia) ? 'Dia pulado: o episódio foi para a próxima vaga' : 'Dia de volta ao calendário'), () => toast('Não salvou; tente de novo.')); };
  const fab = $('#editfab'), bar = $('#editbar'), pop = $('#stpop'); fab.hidden = false; $('.bar').insertBefore(fab, $('.bar .nav'));
  const setEdit = on => { document.body.classList.toggle('editing', on); fab.setAttribute('aria-pressed', on); bar.hidden = !on; fab.querySelector('span').textContent = on ? 'Concluir' : 'Marcar vídeos'; if (!on) pop.hidden = true;
    try { localStorage.setItem('pl-edit', on ? '1' : ''); } catch(e){} };
  fab.addEventListener('click', () => setEdit(!document.body.classList.contains('editing')));
  $('#editoff').addEventListener('click', () => setEdit(false));
  try { if (localStorage.getItem('pl-edit')) setEdit(true); } catch(e){}
  let cur = null, pick = null, popY = 0;
  const docId = slot => slot.replace(/[^A-Za-z0-9_-]/g, '_');
  const baseState = slot => { const [dk, disp, sl] = slot.split('|'), pl = (BASE.plans[dk] || {})[disp]; if (!pl) return {s: 'sem', id: ''};
    const n = +sl.slice(1) - 1, it = sl[0] === 'T' ? pl.t[n] : (pl.x || [])[n], ok = it && typeof it !== 'string' ? it.ok : null;
    return ok ? {s: (BASE.vids.find(v => v.id === ok) || {}).s || 'entregue', id: ok} : {s: 'sem', id: ''}; };
  function openPop(btn, slot){ cur = slot; pop.dataset.slot = slot; popY = scrollY; const li = btn.closest('li'), r = btn.getBoundingClientRect();
    const [dk, disp, sl] = slot.split('|'); const title = li ? (li.querySelector('div') || li).childNodes : null;
    const tt = li ? [...li.querySelector('div').childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim() : '';
    $('#sph').innerHTML = `<small>${esc(SH[dk] || FAM[dk] || dk)} · ${esc(disp)}-${esc(sl)}</small>${esc(tt || 'Vídeo do plano')}`;
    const st = OV[slot] || baseState(slot); pick = st.s;
    pop.querySelectorAll('[data-st]').forEach(b => b.setAttribute('aria-pressed', b.dataset.st === pick));
    const okId = (li && li.querySelector('.okv')) ? (OV[slot] && OV[slot].id) || baseState(slot).id : (OV[slot] && OV[slot].id) || '';
    $('#spid').value = okId && !okId.startsWith('novo_') ? okId : ''; $('#spfase').value = (OV[slot] && OV[slot].f) || ''; $('#spfl').hidden = pick !== 'producao';
    const bv = BASE.vids.find(v => v.id === (st.id || okId)); $('#spurl').value = (OV[slot] && OV[slot].url) || (bv && bv.pub && bv.pub.url) || '';
    pop.hidden = false; const w = pop.offsetWidth, h = pop.offsetHeight;
    const nav = $('#bnav'), navH = nav && getComputedStyle(nav).display !== 'none' ? nav.offsetHeight : 0, baixo = innerHeight - navH - 12;
    let x = Math.min(innerWidth - w - 12, Math.max(12, r.right - w)), y = r.bottom + 8; if (y + h > baixo) y = r.top - h - 8; if (y < 12) y = Math.max(12, Math.min(baixo - h, r.bottom + 8));
    pop.style.left = x + 'px'; pop.style.top = y + 'px'; }
  pop.addEventListener('click', e => { const b = e.target.closest('[data-st]'); if (!b) return; pick = b.dataset.st; pop.querySelectorAll('[data-st]').forEach(z => z.setAttribute('aria-pressed', z === b)); $('#spfl').hidden = pick !== 'producao'; });
  let busy = false;
  async function save(st, id, url, fase){ if (!cur || busy) return; const slot = cur, ref = col.doc(docId(slot)), base = baseState(slot);
    const clean = String(id || '').trim().replace(/\s+/g, '_').slice(0, 24);
    const f = st === 'producao' && FASE[fase] ? fase : '';
    const link = st === 'entregue' ? String(url || '').trim().slice(0, 200) : '';
    if (link && !/^https:\/\/(www\.|m\.)?(youtube\.com|youtu\.be)\//.test(link)) { toast('O link precisa ser do YouTube (https://youtu.be/…).'); return; }
    const bv = BASE.vids.find(v => v.id === (clean || base.id)), blink = (bv && bv.pub && bv.pub.url) || '';
    busy = true;
    try { if (st === base.s && (!clean || clean === base.id) && link === blink && !f) await ref.delete();
      else { const it = (() => { const [dk, disp, sl] = slot.split('|'), pl = (BASE.plans[dk] || {})[disp], n = +sl.slice(1) - 1, q = sl[0] === 'T' ? pl.t[n] : (pl.x || [])[n]; return typeof q === 'string' ? q : (q && q.t) || 'Integrador do módulo'; })();
        await ref.set({slot, s: st, id: clean, t: it, at: new Date().toISOString(), ...(link ? {url: link} : {}), ...(f ? {f} : {})}); }
      toast(f ? 'Etapa: ' + FASE[f] : link ? 'Marcado como no ar ▶' : st === 'entregue' ? 'Marcado como entregue ✓' : st === 'producao' ? 'Marcado em produção' : 'Voltou para sem vídeo');
      pop.hidden = true;
    } catch(e) { toast(e && e.code === 'invalid_argument' ? 'Sem permissão para marcar aqui.' : 'Não salvou; tente de novo.'); }
    busy = false; }
  const doSave = () => save(pick, $('#spid').value, $('#spurl').value, $('#spfase').value);
  $('#spsave').addEventListener('click', doSave);
  ['#spid', '#spurl'].forEach(q => $(q).addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); doSave(); } }));
  $('#sprev').addEventListener('click', async () => { if (!cur || busy) return; busy = true; try { await col.doc(docId(cur)).delete(); toast('Voltou ao plano original'); pop.hidden = true; } catch(e){ toast('Não salvou; tente de novo.'); } busy = false; });
  document.addEventListener('click', e => { const b = e.target.closest('.stb'); if (b) { e.preventDefault(); e.stopPropagation(); openPop(b, b.dataset.slot); return; }
    if (!pop.hidden && !e.target.closest('#stpop')) pop.hidden = true; }, true);
  addEventListener('keydown', e => { if (e.key === 'Escape') pop.hidden = true; });
  addEventListener('scroll', () => { if (!pop.hidden && Math.abs(scrollY - popY) > 80 && document.activeElement !== $('#spid') && document.activeElement !== $('#spurl')) pop.hidden = true; }, {passive: true});
})();

/* ===== Fase 3: ritmo de entregas e texto para o YouTube ===== */

function textoYT(slot){
  const [dk, disp, sl] = slot.split('|'), d = DATA.discs.find(x => x.key === dk); if (!d) return null;
  const mod = d.mods.find(x => x.disp === disp), pl = planOf(dk, disp); if (!mod || !pl) return null;
  const S = slotsOf(d), i = S.findIndex(x => x.slot === slot), me = S[i]; if (!me) return null;
  const n = +sl.slice(1) - 1, it = sl[0] === 'T' ? pl.t[n] : null, pontos = it && it.d ? it.d : ((pl.ed || [])[n] || []);
  const vidOf = x => x.ok ? VID1(x.ok) : null, noAr = v => v && v.s === 'entregue' && v.pub && /^https:\/\//.test(v.pub.url || '');
  const antes = S.slice(0, i).filter(x => x.mid === me.mid);
  const pre = []; String((mod.f || {})['Pré-requisitos'] || '').replace(/(EM \d+\b(?!\.\d)|(?:MA|MQ|FE|FM1|FM2|FM3|GT|FC|MS|GA|PE|TM|RG|CO|FL|PA|NU|ES|A2|VC|CN|ET|DN|E2) \d+\.\d+|\b\d{1,2}\.\d{1,2}\b)/g, id => { if (MODS[id] && id !== mod.id && !pre.includes(id)) pre.push(id); return id; });
  const dosPre = pre.flatMap(id => (VBY[id] || []).filter(v => v.k === 'longo'));
  const cands = [...antes.map(vidOf).filter(Boolean), ...dosPre].filter((v, j, a) => a.findIndex(z => z.id === v.id) === j);
  const citar = cands.filter(noAr), naoCitar = cands.filter(v => v.s === 'entregue' && !noAr(v));
  const ant = S.slice(0, i).reverse().map(vidOf).find(noAr), prox = S.slice(i + 1).map(vidOf).find(noAr);
  const serie = FAM[dk] || d.name;
  const L = [me.t, '', `${serie} · ${me.lab}${pontos.length ? '. Neste vídeo: ' + pontos.map(z => cap(String(z).replace(/[`*]/g, '').replace(/[;.\s]+$/, ''))).join('; ') + '.' : ''}`];
  if (citar.length) L.push('', 'Assista antes:', ...citar.map(v => `- ${v.t}: ${v.pub.url}`));
  if (ant || prox) L.push('');
  if (ant) L.push(`Anterior na trilha: ${ant.t}: ${ant.pub.url}`);
  if (prox) L.push(`Próximo na trilha: ${prox.t}: ${prox.pub.url}`);
  return {titulo: me.t, rot: `${SH[dk] || serie} · ${me.lab}`, texto: L.join('\n'), citar, naoCitar, pre};
}
(() => {
  const dlg = $('#dsdlg'); if (!dlg) return;
  const fechar = () => { dlg.hidden = true; };
  const abrir = slot => { const r = textoYT(slot); if (!r) { toast('Sem plano para este vídeo.'); return; }
    const li = v => `<li>${esc(v.t)} <small>${v.id.replace('_', ' ')}${v.pub && v.pub.d ? ' · ' + esc(v.pub.d) : ''}</small></li>`;
    $('#dsh').innerHTML = `<small>${esc(r.rot)}</small>${esc(r.titulo)}`;
    $('#dscit').innerHTML = (r.citar.length ? `<b>Pode citar (já no ar)</b><ul>${r.citar.map(li).join('')}</ul>` : '<b>Pode citar</b><p>Todo vídeo anterior deste módulo e dos pré-requisitos já estará no ar; o prompt lista os títulos.</p>')
      + (r.naoCitar.length ? `<b>Entregues, link ainda não registrado (podem ser citados)</b><ul>${r.naoCitar.map(li).join('')}</ul>` : '');
    $('#dstx').value = r.texto; dlg.hidden = false; $('#dscopy').focus(); };
  $('#spdesc').addEventListener('click', () => { const pop = $('#stpop'); pop.hidden = true; abrir(pop.dataset.slot); });
  $('#dsx').addEventListener('click', fechar);
  dlg.addEventListener('click', e => { if (e.target === dlg) fechar(); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !dlg.hidden) fechar(); });
  $('#dscopy').addEventListener('click', async () => { const t = $('#dstx'); try { await navigator.clipboard.writeText(t.value); toast('Texto copiado'); } catch(e) { t.select(); toast('Selecionado: copie com Ctrl+C'); } });
})();


/* ===== Prompt completo de cada vídeo (2026-12-02) ===== */
const LIV_FIS = 'Moysés, Curso de Física Básica (rigor e os problemas mais difíceis) + Sears/Young & Freedman, Física (didática, exemplos, aplicações e base dos exercícios); Feynman, Lições de Física, como consulta teórica';
const limpaT = t => String(t).replace(/[`*]/g, '').replace(/[;.\s]+$/, '').trim();
// "5.1" é o código interno do módulo: para quem não tem o Atlas, vira "Fís. II 2.1 (Movimento harmônico simples)"
const nomeRef = t => limpaT(t).replace(/(EM \d+\b(?!\.\d)|(?:MA|MQ|FE|FM1|FM2|FM3|GT|FC|MS|GA|PE|TM|RG|CO|FL|PA|NU|ES|A2|VC|CN|ET|DN|E2) \d+\.\d+|\b\d{1,2}\.\d{1,2}(?!\.?\d))/g, x => MODS[x] ? `${SH[MODS[x].d.key]} ${MODS[x].m.disp} (${limpaT(MODS[x].m.name)})` : x);
const PM_REGRAS = `SOBRE O CANAL E O PADRÃO DE PRODUÇÃO (valem para todo vídeo)
- Parallax Lab: canal faceless de física e matemática. Animação em Manim (2D é a base); 3D só em Three.js, onde a câmera trabalha (nunca 3D dentro do Manim, nunca Blender). Voz ElevenLabs; nos longos a legenda é um .srt separado.
- Formato longo horizontal 16:9 (1920×1080; preview 960×540 a 15 fps). Teoria: 15–20 min, uma ideia por vídeo. Exercícios integradores: cerca de 30 min. A voz fala ≈ 3 palavras por segundo (use 3 para orçar a duração). A duração é sempre completa: não ofereça cortar âncoras.
- A TELA mostra a álgebra inteira, passo a passo e sem pressa, e nunca escreve em silêncio. Conta inteira, sem pular degrau: primitiva com colchete → valores substituídos → número; substituição com a linha u/du e a linha dos limites novos; trigonometria com o triângulo no desenho; resultado vindo da geometria com chave no desenho. Nada de "dá" nem seta pulando degrau.
- Escrita da álgebra em modo caneta: termo novo é traçado glifo a glifo, da esquerda para a direita, com traço finíssimo; nada existe na tela antes da vez do termo; manipulação entre linhas com TransformByGlyphMap ou TransformMatchingTex; nunca FadeIn de linha pronta.
- Toda definição formal com figura própria. Vetores finos. Variável definida na tela com a cor da sua grandeza; cores fortes e MathTex colorido (o canal não pode parecer "muito branco"). Rótulos curtos em maiúsculas, fonte Space Grotesk. Pouca escrita fora da álgebra.
- Nada de efeito visual que eu não pedi: partículas, brilho, sombras, 3D complexo. Física: fundo azul espacial, nunca quase preto (a Física II tem padrão próprio: fundo parado e grade só nos painéis de gráfico). Cálculo I–IV: fundo violeta liso com grade de papel que nasce dos eixos, nas cenas 2D de borda a borda.
- Canto superior esquerdo em duas linhas: título do vídeo pequeno e apagado; título da cena em branco. No quadro do Manim de 16 × 9, 1 unidade = 120 px a 1080p.
- NARRAÇÃO: português do Brasil, estilo professor de cursinho, variáveis pelo nome, com conectivos. A tela mostra a conta; a voz conversa: nas contas mecânicas diz a ação e o resultado, sem ler número por número; nos conceitos explica com exemplos e aplicações, sempre com rigor. Letras são soletradas; θ é sempre "téta". Audio tags do ElevenLabs v4 entre colchetes [ ] (nunca "slowly"). Cada âncora traz gatilhos (coluna e palco) com intervalos de 5 a 40 s. A voz é um áudio contínuo; a cena segue a voz.
- Vídeos anteriores do módulo e dos pré-requisitos já estarão publicados: pode citá-los. Nunca cite como existente um vídeo posterior a este. Para o que ainda não existe, diga só "vamos ver no módulo de …". O vídeo termina com um CTA com prévia. Descrições para publicar: sem emojis, só texto.
- Todo handoff para o Claude Code (a ferramenta de código que implementa no meu repositório) precisa ser AUTOCONTIDO: ela não enxerga as minhas pastas de pautas. Matemática, física, storyboard, textos e critérios de QA que eu aprovar são especificação de implementação.

FLUXO DE TRABALHO (nesta ordem; avalio e aprovo cada etapa)
1. Proposta do vídeo: roteiro por âncoras, contas linha a linha, números verificados por script (sympy), cobertura dos livros seção a seção.
2. Quadros-alvo: a imagem do estado final de cada beat importante.
3. HANDOFF v1 do preview silencioso para o Claude Code.
4. Eu rodo o preview, avalio quadro a quadro e voltamos com correções (v2, v3…) até a tela fechar.
5. Narração v1 (texto da fala com audio tags), que passa pelo refino do Gemini/GPT.
6. Só depois do preview aprovado e da narração refinada sai o HANDOFF FINAL: voz, 1080p e entrega. Nunca antes disso voz, SRT, render final ou publicação. A primeira entrega é sempre um preview v1, mesmo que o pedido diga "final". Sempre há refinos antes de fecharmos.`;
const PM_ETAPAS = {
  tudo: {n: '1 a 4 · proposta, quadros, handoff e narração', t: `Vamos construir este vídeo em quatro entregas, na ordem: (1) proposta; (2) quadros-alvo; (3) handoff v1 do preview; (4) narração v1 para refino. Entregue SÓ a etapa 1 agora, no formato abaixo, e me pergunte se pode seguir para a 2 quando eu avaliar. Em cada etapa, aponte o que depende de decisão minha.\n\n` },
  proposta: {n: '1 · proposta', t: `` },
  quadros: {n: '2 · quadros-alvo', t: `` },
  handoff: {n: '3 · handoff v1 do preview', t: `` },
  narracao: {n: '4 · narração v1', t: `` },
};
const PM_FORMATO = {
  proposta: `ETAPA 1 · PROPOSTA DO VÍDEO. Entregue, nesta ordem:
(a) a ideia única do vídeo e o gancho (uma pergunta, um fenômeno ou um objeto físico que gera a equação), em duas ou três frases;
(b) o roteiro em âncoras numeradas (B1-1, B1-2…), cada uma com o que aparece na tela e o que a voz diz;
(c) toda a matemática escrita linha a linha, sem pular degrau, com os números conferidos por um script sympy que eu possa rodar;
(d) uma tabela de cobertura seção a seção dos livros indicados, com o que entra, o que fica fora e por quê;
(e) a divisão com os vídeos vizinhos do módulo (o que este vídeo NÃO trata);
(f) a duração estimada (palavras ÷ 3 = segundos) e as decisões que dependem de mim.`,
  quadros: `ETAPA 2 · QUADROS-ALVO. Com a proposta aprovada, entregue uma imagem por beat importante (1920×1080, ou 960×540 com a mesma composição), mostrando exatamente o estado final daquela cena: a álgebra escrita, os rótulos nas cores das grandezas, tudo dentro da grade e legível, sem sobreposição e sem terço vazio. Regenere a folha de contato sempre que um quadro mudar. Se não puder gerar imagens, descreva cada quadro com as coordenadas em unidades do Manim.`,
  handoff: `ETAPA 3 · HANDOFF v1 DO PREVIEW. Escreva o handoff para o Claude Code, AUTOCONTIDO, só para um preview silencioso (960×540, 15 fps): matemática e física fechadas, storyboard por beat com referência aos quadros-alvo, lotes de implementação, parâmetros (cores, posições em unidades do Manim, durações), cenas Three.js quando houver 3D (com o timeline.json das coordenadas de tela que o Manim precisa prender), portões de QA e o relatório de entrega esperado. Sem voz, SRT, master final ou publicação.`,
  narracao: `ETAPA 4 · NARRAÇÃO v1 PARA REFINO. Escreva o texto da fala por âncora, com audio tags [ ] do ElevenLabs v4, ≈ 3 palavras por segundo, gatilhos (coluna e palco) com intervalos de 5 a 40 s, seguindo a regra "a tela mostra a álgebra inteira, a voz conversa". Informe a contagem de palavras e a duração estimada por âncora e no total. Esta versão vai para o refino do Gemini/GPT antes de qualquer voz: marque o que é escolha sua.`,
};
function promptVideo(slot, etapa){
  const [dk, disp, sl] = slot.split('|'), d = DATA.discs.find(x => x.key === dk); if (!d) return null;
  const mod = d.mods.find(x => x.disp === disp), pl = planOf(dk, disp); if (!mod || !pl) return null;
  const S = slotsOf(d), me = S.find(x => x.slot === slot); if (!me) return null;
  const isE = sl[0] === 'E', n = +sl.slice(1) - 1, it = isE ? (pl.x && pl.x[n]) : pl.t[n];
  const o = typeof it === 'string' ? {t: it} : (it || {t: me.t}), pontos = isE ? ((pl.ed || [])[n] || []) : (o.d || []);
  const aid = isE ? (pl.ea || [])[n] : o.a, v = me.ok ? VID1(me.ok) : null, serie = FAM[dk] || d.name;
  const livros = d.livros || (/^d[4-7]$/.test(dk) ? LIV_FIS : 'a bibliografia da disciplina indicada no Atlas Parallax');
  const f = mod.f || {}, yt = textoYT(slot);
  const mine = isE ? [] : topicIdx(mod, pontos), cob = {};
  pl.t.forEach((t, i) => { if (!isRe(t)) topicIdx(mod, t.d || []).forEach(k => (cob[k] = cob[k] || []).push(`${disp}-T${i + 1}`)); });
  const tops = mod.topics.map((t, i) => `${mine.includes('#' + i) ? '→' : ' '} ${i + 1}. ${limpaT(t)}${cob['#' + i] ? ' (' + cob['#' + i].join(', ') + ')' : ''}`);
  const vids = [];
  pl.t.forEach((t, i) => { const q = typeof t === 'string' ? {t} : t, lab = `${disp}-T${i + 1}`;
    if (isRe(q)) { const sd = MODS[q.u] && MODS[q.u].d; vids.push(`- ${lab} · ${q.t} · reaproveitado de ${sd ? SH[sd.key] : ''} ${q.r} (só entra na playlist; não refazer)`); return; }
    const vv = q.ok ? VID1(q.ok) : null; vids.push(`- ${lab}${epTag(pl, i)} · ${q.t} · ${vv ? (vv.s === 'entregue' ? 'ENTREGUE ' : 'em produção ') + vv.id : 'ainda não existe'}${lab === me.lab ? '   ← ESTE VÍDEO' : ''}`); });
  for (let i = 0; i < (pl.e || 0); i++) { const q = pl.x && pl.x[i], oo = typeof q === 'string' ? {t: q} : (q || {t: 'Integrador do módulo'}), lab = `${disp}-E${i + 1}`, vv = oo.ok ? VID1(oo.ok) : null;
    vids.push(`- ${lab}${epTag(pl, pl.t.length + i)} · ${oo.t} · ${vv ? (vv.s === 'entregue' ? 'ENTREGUE ' : 'em produção ') + vv.id : 'ainda não existe'}${lab === me.lab ? '   ← ESTE VÍDEO' : ''}`); }
  const vl = x => `- ${x.t}${x.pub && x.pub.url ? ': ' + x.pub.url : ''}`;
  const L = [`Quero seguir com a produção de UM vídeo longo do canal Parallax Lab. Você vai atuar como meu parceiro de roteiro e produção. Responda em português do Brasil. Abaixo está tudo o que precisa: o vídeo, o lugar dele no curso, as regras do canal e o que entregar agora.`, '',
    'O VÍDEO',
    `- Título provisório: ${me.t}`,
    `- Código no Atlas: ${aid || me.lab} · ${serie}, módulo ${disp} (${limpaT(mod.name)}), vídeo ${me.lab}`,
    ...(pl.eps && pl.eps[(isE ? pl.t.length : 0) + n] ? [`- Numeração: ${serie.toUpperCase()} · EP. ${String(pl.eps[(isE ? pl.t.length : 0) + n]).padStart(2, '0')} · ${me.ok || YTN(pl, (isE ? pl.t.length : 0) + n)} (usar no título, na pasta e nos nomes de arquivo)`] : []),
    `- Tipo: ${isE ? 'exercícios integradores do módulo, cerca de 30 min' : o.t.startsWith('Complemento') ? 'complemento (extensão), 15–20 min' : 'teoria, 15–20 min, uma ideia única'}`,
    `- Situação hoje: ${v ? (v.s === 'entregue' ? `já entregue (${v.id})` : `em produção (${v.id})`) : 'ainda não existe; a numeração yt_NNNN · EP. NN é provisória e eu confirmo'}`,
    `- Livros de referência: ${livros}`, ...(d.enfoque ? [`- Enfoque da disciplina (decide o tom e o rigor; siga à risca): ${d.enfoque}`] : [])];
  if (d.serie) { const bl = (d.blocks || []).find(b => (b.ids || []).includes(mod.id)), fio = bl && d.serie.fios && d.serie.fios[bl.name];
    L.push(`- Padrão visual e de forma da série: ${d.serie.arq}. Siga-o à risca (fundo, paleta, tipografia, legenda de símbolos, aplicações sem repetir).`);
    if (fio) L.push(`- Fio condutor do bloco "${bl.name}": ${fio}`); }
  if (f['Âncora sugerida']) L.push(`- Pergunta-âncora do módulo: ${limpaT(f['Âncora sugerida'])}`);
  if (f['Pré-requisitos']) L.push(`- Pré-requisitos: ${nomeRef(f['Pré-requisitos'])}`);
  if (f['Pontes']) L.push(`- Pontes: ${nomeRef(f['Pontes'])}`);
  if (f['Observação editorial']) L.push(`- Observação editorial: ${nomeRef(f['Observação editorial'])}`);
  const bib = String(f['Base bibliográfica'] || '').split(/\s+·\s+/).map(x => x.trim()).filter(Boolean);
  const bT = {}, bApoio = []; bib.forEach(x => { const m = x.match(/^T(\d+):\s*(.*)$/); if (m) bT[+m[1]] = m[2]; else bApoio.push(x.replace(/^apoio:\s*/, '')); });
  const modsE = isE ? d.mods.filter(m => m === mod || ((planOf(dk, m.disp) || {}).n || '') === `exercícios junto com ${disp}`) : [mod];
  const secsDe = mm => { const pp = planOf(dk, mm.disp); if (!pp) return [];
    const r = pp.t.flatMap((t, i) => (t && t.sec ? t.sec.map(x => `${mm.disp}-T${i + 1} · ${x}`) : []));
    if (r.length) return r;
    return String((mm.f || {})['Base bibliográfica'] || '').split(/\s+·\s+/).map(x => x.trim()).filter(x => /^T\d+:/.test(x))
      .map(x => { const m = x.match(/^T(\d+):\s*(.*)$/); return `${mm.disp}-T${m[1]}: ${m[2]}`; }); };
  const meus = isE ? modsE.flatMap(secsDe) : ((o.sec && o.sec.length) ? o.sec : (bT[n + 1] ? [bT[n + 1]] : []));
  L.push('', isE ? `SEÇÕES DOS LIVROS QUE ESTE INTEGRADOR COBRE (todas as ${modsE.length > 1 ? 'dos módulos ' + modsE.map(m => m.disp).join(', ') : 'do módulo'}; fonte de verdade do conteúdo)` : 'SEÇÕES DOS LIVROS QUE ESTE VÍDEO COBRE (fonte de verdade do conteúdo)');
  if (meus.length) L.push(...meus.map(x => `- ${limpaT(x)}`)); else L.push('- (o Atlas ainda não fixa a seção deste vídeo: localize-a nos livros de referência pelo sumário e diga qual usou)');
  if (bApoio.length) L.push(...bApoio.map(x => `- Apoio: ${limpaT(x)}`));
  L.push('Os PDFs ficam em docs\\livros e os sumários e OCR em docs\\livros_ocr, no PC do Kaio (fora do Git). Se você não enxergar essas pastas, peça ao Kaio os PDFs ou os sumários antes de escrever.' + (d.fontes ? ' ' + d.fontes : ''));
  if (isE && d.exercicios) L.push(d.exercicios);
  L.push(isE ? 'Monte a lista a partir dos exercícios dessas seções, cobrindo todas elas. Feche a proposta com um CHECKLIST DE COBERTURA: cada seção → os exercícios que a cobrem. Nenhuma seção sem exercício.' : 'Antes de escrever, abra cada seção indicada e leia-a inteira: definições, teoremas (com hipóteses), exemplos resolvidos, observações e aplicações. Tudo o que essas seções ensinam entra no vídeo, na ordem didática do livro base, com a conta inteira na tela. Se algo ficar de fora por pertencer a outro vídeo do plano, diga para qual. Feche a proposta com um CHECKLIST DE COBERTURA: cada definição/teorema/exemplo das seções indicadas → em que âncora do vídeo aparece (ou o vídeo do plano que o trata). Nenhum item sem destino.');
  L.push('', isE ? 'PROBLEMAS E TÓPICOS QUE ESTE VÍDEO INTEGRA' : 'O QUE ESTE VÍDEO TRATA (pontos do plano)');
  L.push(...(pontos.length ? pontos.map(z => `- ${limpaT(z)}`) : ['- (o plano ainda não detalha; proponha a partir dos tópicos do módulo)']));
  if (isE) L.push('Monte um conjunto progressivo de problemas dos livros indicados (base: o livro didático; os mais difíceis do livro de rigor), resolvidos com a conta inteira.');
  L.push('', `TÓPICOS DO MÓDULO ${disp} (→ = este vídeo; entre parênteses, o vídeo do plano que também os trata)`, ...tops,
    '', `VÍDEOS DO MÓDULO ${disp}`, ...vids);
  if (pl.n) L.push(`Nota do plano: ${limpaT(pl.n)}`);
  if (o.nv) L.push(`NOTA DESTE VÍDEO: ${limpaT(o.nv)}`);
  L.push('', 'O QUE PODE SER CITADO');
  const antes = pl.t.slice(0, isE ? pl.t.length : n).filter(q => typeof q === 'string' || !isRe(q)).map((q, i) => `${disp}-T${i + 1} · ${typeof q === 'string' ? q : q.t}`);
  L.push('Todo vídeo anterior deste módulo e dos módulos pré-requisitos já estará publicado quando este for ao ar: pode citá-los pelo título e pedir para assistir antes.');
  if (antes.length) L.push('Anteriores neste módulo:', ...antes.map(x => `- ${x}`));
  if (yt && yt.citar.length) L.push('Com link já registrado:', ...yt.citar.map(vl));
  L.push('Vídeos posteriores a este no plano ainda não existem: não os trate como existentes; no máximo "vamos ver no módulo de …" (em série numerada, "No próximo vídeo" e o cartão PRÓXIMO VÍDEO podem ficar).');
  L.push('', PM_REGRAS, '', 'O QUE FAZER AGORA', (PM_ETAPAS[etapa] || PM_ETAPAS.tudo).t + (PM_FORMATO[etapa] || PM_FORMATO.proposta));
  return {rot: `${SH[dk] || serie} · ${me.lab}`, titulo: me.t, texto: L.join('\n')};
}
function abrirPrompt(slot){ const dlg = document.getElementById('pmdlg'); if (!dlg) return; dlg.dataset.slot = slot;
  const r = promptVideo(slot, document.getElementById('pmet').value); if (!r) { toast('Sem plano para este vídeo.'); return; }
  document.getElementById('pmh').innerHTML = `<small>${esc(r.rot)}</small>${esc(r.titulo)}`; document.getElementById('pmtx').value = r.texto;
  document.getElementById('pmn').textContent = `${r.texto.length.toLocaleString('pt-BR')} caracteres · cole numa conversa nova do Claude, do GPT ou do Gemini`;
  dlg.hidden = false; document.getElementById('pmcopy').focus(); }
(() => {
  const dlg = $('#pmdlg'); if (!dlg) return; document.body.appendChild(dlg);
  $('#pmet').innerHTML = Object.entries(PM_ETAPAS).map(([k, e]) => `<option value="${k}">${esc(e.n)}</option>`).join('');
  const fechar = () => { dlg.hidden = true; };
  $('#pmx').addEventListener('click', fechar);
  dlg.addEventListener('click', e => { if (e.target === dlg) fechar(); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !dlg.hidden) fechar(); });
  $('#pmet').addEventListener('change', () => abrirPrompt(dlg.dataset.slot));
  $('#pmcopy').addEventListener('click', async () => { const t = $('#pmtx'); try { await navigator.clipboard.writeText(t.value); toast('Prompt copiado'); } catch(e) { t.select(); toast('Selecionado: copie com Ctrl+C'); } });
})();

// o diálogo sai de .wrap (contexto de empilhamento z-index 1), senão o rodapé e a barra inferior passam por cima
{ const el = $('#dsdlg'); if (el) document.body.appendChild(el); }

// holofote: guarda a posição do cursor no cartão sob o mouse (uma escrita por quadro)
(() => {
  if (!matchMedia('(hover:hover) and (pointer:fine)').matches || matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  let raf = 0, ev = null;
  document.addEventListener('pointermove', e => {
    ev = e; if (raf) return;
    raf = requestAnimationFrame(() => { raf = 0; const c = ev.target.closest && ev.target.closest('.stat,.dc,.pn button'); if (!c) return;
      const r = c.getBoundingClientRect(); c.style.setProperty('--mx', (ev.clientX - r.left) + 'px'); c.style.setProperty('--my', (ev.clientY - r.top) + 'px'); });
  }, {passive: true});
})();

// ===== Constelação: todos os módulos como pontos, ligados por pré-requisito =====
function constelH(){
  return `<div class="cstsw" role="group" aria-label="Forma de ver"><button type="button" data-cstv="planos" aria-pressed="true">Planos por disciplina</button><button type="button" data-cstv="rede" aria-pressed="false">Rede de pré-requisitos</button></div><div class="cst" id="cst"><div class="cstchips" id="cstchips" role="group" aria-label="Ir para uma disciplina"></div><div class="cstbox"><canvas id="cstc" aria-label="Mapa dos módulos ligados por pré-requisito. Arraste para mover, use a roda ou dois dedos para o zoom, toque num ponto para ver o módulo."></canvas><div class="csttip" id="csttip" hidden></div><div class="cstzoom"><button type="button" data-z="1.4" aria-label="Aproximar">+</button><button type="button" data-z="0.7" aria-label="Afastar">−</button><button type="button" data-z="0" aria-label="Ver tudo">⤢</button></div></div><div class="cstsel" id="cstsel" aria-live="polite"><p>Toque num ponto para ver o módulo e o que ele pede antes. Arraste para mover e use dois dedos ou a roda para o zoom.</p></div></div>`;
}
var CST = null;
function constelBuild(){
  if (CST) return CST;
  const ids = Object.keys(MODS), idx = {}; ids.forEach((id, i) => idx[id] = i);
  const discs = DATA.discs, di = {}; discs.forEach((d, i) => di[d.key] = i);
  const nd = discs.length, rnd = (() => { let t = 7; return () => (t = (t * 16807) % 2147483647) / 2147483647; })();
  const ctr = discs.map((d, i) => { const a = (i / nd) * Math.PI * 2 - Math.PI / 2; return [Math.cos(a) * 560, Math.sin(a) * 380]; });
  const N = ids.map(id => { const c = ctr[di[MODS[id].d.key]]; return {id, d: di[MODS[id].d.key], x: c[0] + (rnd() - .5) * 80, y: c[1] + (rnd() - .5) * 80, vx: 0, vy: 0}; });
  const E = [], seen = new Set();
  ids.forEach(id => { const f = (MODS[id].m.f || {})['Pré-requisitos'] || '';
    String(f).replace(/(EM \d+\b(?!\.\d)|(?:MA|MQ|FE|FM1|FM2|FM3|GT|FC|MS|GA|PE|TM|RG|CO|FL|PA|NU|ES|A2|VC|CN|ET|DN|E2) \d+\.\d+|\b\d{1,2}\.\d{1,2}\b)/g, p => { if (MODS[p] && p !== id) { const k = p + '>' + id; if (!seen.has(k)) { seen.add(k); E.push([idx[p], idx[id]]); } } return p; }); });
  for (let it = 0; it < 160; it++) { const cool = 1 - it / 160;
    for (let i = 0; i < N.length; i++) { const a = N[i];
      for (let j = i + 1; j < N.length; j++) { const b = N[j]; let dx = a.x - b.x, dy = a.y - b.y, d2 = dx * dx + dy * dy; if (d2 > 4900) continue; d2 = Math.max(d2, 4); const f = 340 / d2; dx *= f; dy *= f; a.vx += dx; a.vy += dy; b.vx -= dx; b.vy -= dy; }
      const c = ctr[a.d]; a.vx += (c[0] - a.x) * .03; a.vy += (c[1] - a.y) * .03; }
    E.forEach(([p, q]) => { const a = N[p], b = N[q]; const dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1, f = (d - 34) * .004 * (a.d === b.d ? 1 : .25); a.vx += dx / d * f * 8; a.vy += dy / d * f * 8; b.vx -= dx / d * f * 8; b.vy -= dy / d * f * 8; });
    N.forEach(n => { n.x += Math.max(-8, Math.min(8, n.vx)) * cool; n.y += Math.max(-8, Math.min(8, n.vy)) * cool; n.vx *= .55; n.vy *= .55; }); }
  const adj = ids.map(() => ({in: [], out: []})); E.forEach(([p, q]) => { adj[p].out.push(q); adj[q].in.push(p); });
  CST = {ids, idx, N, E, adj, ctr, hue: discs.map((d, i) => Math.round(i * 360 / nd * 1.0 + 190) % 360)};
  return CST;
}
function initConstel(){
  const root = $('#cst'); if (!root) return;
  const C = constelBuild(), cv = $('#cstc'), tip = $('#csttip'), sel = $('#cstsel'), ctx = cv.getContext('2d');
  const reduce = matchMedia('(prefers-reduced-motion:reduce)').matches, discs = DATA.discs;
  let W = 0, H = 0, dpr = 1, T = {x: 0, y: 0, k: 1}, selId = -1, hover = -1, intro = reduce ? 1 : 0, raf = 0, drag = null;
  const status = i => best(C.ids[i]);
  const fit = (pts) => { const xs = pts.map(i => C.N[i].x), ys = pts.map(i => C.N[i].y), x0 = Math.min(...xs) - 40, x1 = Math.max(...xs) + 40, y0 = Math.min(...ys) - 90, y1 = Math.max(...ys) + 40;
    const k = Math.min(W / (x1 - x0), H / (y1 - y0)); return {k, x: W / 2 - (x0 + x1) / 2 * k, y: H / 2 - (y0 + y1) / 2 * k}; };
  const all = () => C.N.map((_, i) => i);
  const size = () => { const r = cv.getBoundingClientRect(); dpr = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); };
  const want = () => { if (!raf) raf = requestAnimationFrame(draw); };
  const toS = n => [n.x * T.k + T.x, n.y * T.k + T.y];
  function draw(t){ raf = 0; if (!cv.isConnected) return;
    if (intro < 1) { intro = Math.min(1, intro + .045); want(); }
    const e = 1 - Math.pow(1 - intro, 3);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    const hl = new Set(); if (selId >= 0) { hl.add(selId); C.adj[selId].in.forEach(i => hl.add(i)); C.adj[selId].out.forEach(i => hl.add(i)); }
    C.E.forEach(([p, q]) => { const a = C.N[p], b = C.N[q], on = selId >= 0 && (p === selId || q === selId); const [ax, ay] = toS(a), [bx, by] = toS(b);
      if ((ax < -20 && bx < -20) || (ax > W + 20 && bx > W + 20) || (ay < -20 && by < -20) || (ay > H + 20 && by > H + 20)) return;
      ctx.strokeStyle = on ? 'rgba(63,224,255,.85)' : selId >= 0 ? 'rgba(140,160,255,.05)' : 'rgba(140,160,255,.16)'; ctx.lineWidth = on ? 1.6 : .8; ctx.globalAlpha = e;
      ctx.beginPath(); ctx.moveTo(W / 2 + (ax - W / 2) * e + 0, H / 2 + (ay - H / 2) * e); ctx.lineTo(W / 2 + (bx - W / 2) * e, H / 2 + (by - H / 2) * e); ctx.stroke(); });
    ctx.globalAlpha = 1;
    C.N.forEach((n, i) => { const [x0, y0] = toS(n), x = W / 2 + (x0 - W / 2) * e, y = H / 2 + (y0 - H / 2) * e; if (x < -12 || x > W + 12 || y < -12 || y > H + 12) return;
      const s = status(i), off = !passF(C.ids[i]), dim = selId >= 0 && !hl.has(i), h = C.hue[n.d];
      const r = (s ? 5 : 3.4) * Math.min(1.9, Math.max(.8, Math.sqrt(T.k))) * (i === selId ? 1.5 : 1);
      const col = s === 'entregue' ? '67,240,166' : s === 'producao' ? '255,192,70' : null;
      ctx.globalAlpha = (off ? .15 : dim ? .22 : 1) * (.2 + .8 * e);
      if (col) { ctx.shadowColor = `rgba(${col},.9)`; ctx.shadowBlur = 10; ctx.fillStyle = `rgb(${col})`; } else { ctx.shadowBlur = 0; ctx.fillStyle = `hsl(${h},75%,66%)`; }
      ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); ctx.shadowBlur = 0;
      if (i === selId || i === hover) { ctx.strokeStyle = '#fff'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(x, y, r + 3, 0, 7); ctx.stroke(); } });
    ctx.globalAlpha = 1; ctx.textAlign = 'center';
    discs.forEach((d, di) => { const p = C.ctr[di], x = p[0] * T.k + T.x, y = p[1] * T.k + T.y - 62 * T.k - 8; if (T.k > 2.6 || x < -60 || x > W + 60) return;
      ctx.font = (W < 500 ? '600 10px' : '600 12px') + ' "Space Grotesk",sans-serif'; ctx.fillStyle = `hsl(${C.hue[di]},80%,76%)`; ctx.globalAlpha = (T.k > 1.8 ? .5 : .9) * e; ctx.fillText(SHORT[d.key] || d.name, x, y); });
    ctx.globalAlpha = 1;
    if (T.k > 1.7 || selId >= 0) { ctx.font = '500 10.5px "JetBrains Mono",monospace'; C.N.forEach((n, i) => { if (T.k <= 1.7 && !hl.has(i)) return; const [x, y] = toS(n); if (x < 0 || x > W || y < 0 || y > H) return; ctx.fillStyle = 'rgba(245,247,255,.85)'; ctx.fillText(MODS[C.ids[i]].m.disp, x, y - 9); }); } }
  function anim(to){ if (reduce) { T = to; want(); return; } const from = {...T}; let p = 0; const step = () => { p = Math.min(1, p + .06); const q = 1 - Math.pow(1 - p, 3); T = {k: from.k + (to.k - from.k) * q, x: from.x + (to.x - from.x) * q, y: from.y + (to.y - from.y) * q}; draw(); if (p < 1) requestAnimationFrame(step); }; step(); }
  function pick(px, py){ let b = -1, bd = 14 * 14; C.N.forEach((n, i) => { const [x, y] = toS(n), d = (x - px) ** 2 + (y - py) ** 2; if (d < bd) { bd = d; b = i; } }); return b; }
  function choose(i){ selId = i; const id = C.ids[i], M = MODS[id], m = M.m, s = status(i);
    const names = list => list.map(j => `<button type="button" data-pick="${j}">${esc(lbl(C.ids[j], M.d.key))} · ${esc(MODS[C.ids[j]].m.name)}</button>`).join('') || '<em>nenhum</em>';
    sel.innerHTML = `<div class="cselh"><div><small>${esc(M.d.name.split(' — ')[0])} · ${esc(m.disp)}</small><b>${esc(m.name)}</b></div><span class="cselst ${s ? ST[s][0] : ''}">${s ? ST[s][1] : 'Sem vídeo'}</span></div><div class="cselg"><div><small>Pede antes</small>${names(C.adj[i].in)}</div><div><small>Abre caminho para</small>${names(C.adj[i].out)}</div></div><button type="button" class="cselgo" data-go="${id}">Abrir módulo</button>`;
    const n = C.N[i], [x, y] = toS(n); if (x < 40 || x > W - 40 || y < 40 || y > H - 40) anim({k: T.k, x: W / 2 - n.x * T.k, y: H / 2 - n.y * T.k}); want(); }
  root.__cst = {choose, ids: C.ids};
  size(); T = fit(all()); const home = {...T};
  const chips = $('#cstchips'); chips.innerHTML = `<button type="button" data-d="all" aria-pressed="true">Tudo</button>` + discs.map((d, i) => `<button type="button" data-d="${i}" style="--h:${C.hue[i]}">${esc(SHORT[d.key] || d.name)}</button>`).join('');
  chips.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; chips.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
    const pts = b.dataset.d === 'all' ? all() : all().filter(i => C.N[i].d === +b.dataset.d); anim(fit(pts)); });
  sel.addEventListener('click', e => { const b = e.target.closest('[data-pick]'); if (b) choose(+b.dataset.pick); });
  root.querySelector('.cstzoom').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const z = +b.dataset.z; if (!z) { anim(home); return; }
    const k = Math.max(.4, Math.min(8, T.k * z)); anim({k, x: W / 2 - (W / 2 - T.x) * k / T.k, y: H / 2 - (H / 2 - T.y) * k / T.k}); });
  const pts = new Map();
  cv.addEventListener('pointerdown', e => { cv.setPointerCapture(e.pointerId); const r = cv.getBoundingClientRect(); pts.set(e.pointerId, [e.clientX - r.left, e.clientY - r.top]); drag = {moved: 0, t: {...T}, p: [...pts.values()][0], d0: pts.size === 2 ? Math.hypot(...[...pts.values()].reduce((a, v) => [a[0] - v[0], a[1] - v[1]], [0, 0])) : 0}; });
  cv.addEventListener('pointermove', e => { const r = cv.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top;
    if (pts.has(e.pointerId)) { pts.set(e.pointerId, [px, py]);
      if (pts.size === 2) { const v = [...pts.values()], d = Math.hypot(v[0][0] - v[1][0], v[0][1] - v[1][1]), cx = (v[0][0] + v[1][0]) / 2, cy = (v[0][1] + v[1][1]) / 2; if (drag.d0) { const k = Math.max(.4, Math.min(8, drag.t.k * d / drag.d0)); T = {k, x: cx - (cx - drag.t.x) * k / drag.t.k, y: cy - (cy - drag.t.y) * k / drag.t.k}; drag.moved = 9; want(); } }
      else if (drag) { const dx = px - drag.p[0], dy = py - drag.p[1]; drag.moved += Math.abs(e.movementX || 0) + Math.abs(e.movementY || 0); T = {k: drag.t.k, x: drag.t.x + dx, y: drag.t.y + dy}; want(); }
      return; }
    const h = pick(px, py); if (h !== hover) { hover = h; cv.style.cursor = h >= 0 ? 'pointer' : 'grab';
      if (h >= 0) { const n = C.N[h], m = MODS[C.ids[h]].m, [x, y] = toS(n); tip.hidden = false; tip.textContent = m.disp + ' · ' + m.name; tip.style.left = Math.min(W - 160, Math.max(4, x + 12)) + 'px'; tip.style.top = Math.max(4, y - 30) + 'px'; } else tip.hidden = true; want(); } });
  const up = e => { const r = cv.getBoundingClientRect(), had = pts.has(e.pointerId); const px = e.clientX - r.left, py = e.clientY - r.top; pts.delete(e.pointerId);
    if (had && drag && drag.moved < 6 && pts.size === 0) { const h = pick(px, py); if (h >= 0) choose(h); else if (selId >= 0) { selId = -1; sel.innerHTML = '<p>Toque num ponto para ver o módulo e o que ele pede antes.</p>'; want(); } }
    if (pts.size < 2 && drag) drag.d0 = 0; if (!pts.size) drag = null; };
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', e => { pts.delete(e.pointerId); drag = null; });
  cv.addEventListener('pointerleave', () => { hover = -1; tip.hidden = true; want(); });
  cv.addEventListener('wheel', e => { e.preventDefault(); const r = cv.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top, k = Math.max(.4, Math.min(8, T.k * (e.deltaY < 0 ? 1.15 : 1 / 1.15))); T = {k, x: px - (px - T.x) * k / T.k, y: py - (py - T.y) * k / T.k}; want(); }, {passive: false});
  new ResizeObserver(() => { if (!cv.isConnected) return; const w = W; size(); if (!w) T = fit(all()); want(); }).observe(cv);
  want();
}

// ===== Planos por disciplina: cada disciplina é um plano de vidro em volta de um orbe; arraste/mouse desloca em paralaxe =====
function planosH(){
  return `<div class="pls" id="pls"><canvas id="plsc" tabindex="0" aria-label="Disciplinas como planos em volta de um orbe. Arraste para girar, passe o mouse para ver, toque num plano para abrir a disciplina e num ponto para abrir o módulo."></canvas><div class="plstip" id="plstip"></div><div class="plsleg"><span><i class="mk ok"></i>entregue</span><span><i class="mk prod"></i>em produção</span><span><i class="mk plan"></i>sem vídeo</span></div><p class="plsh">Arraste para girar · roda do mouse para o zoom · toque num plano para abrir</p></div>`;
}
function initPlanos(){
  const sec = $('#pls'); if (!sec) return;
  const cv = $('#plsc'), ctx = cv.getContext('2d'), tip = $('#plstip'), RMo = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const C = constelBuild(), D = DATA.discs, N = D.length;
  const ring = [D.filter(d => FISICA.has(d.key)), D.filter(d => !FISICA.has(d.key))];
  const planes = D.map((d, i) => ({d, i, r: FISICA.has(d.key) ? 0 : 1, ri: ring[FISICA.has(d.key) ? 0 : 1].indexOf(d), mods: d.blocks.flatMap(b => b.ids).filter(id => MODS[id]).map(id => ({id, m: MODS[id].m}))}));
  planes.forEach(p => { const n = ring[p.r].length; p.th = (p.ri + (p.r ? .5 : 0)) / n * Math.PI * 2; }); const PW = .8 * 2 * 1.3 * Math.sin(Math.PI / Math.max(ring[0].length, ring[1].length)); planes.forEach(p => { p.w = Math.min(.5, PW); });
  const stat = id => best(id);
  let Z = 1, Zt = 1, pan = [0, 0], panT = [0, 0], T = 0, tilt = 0, vtilt = 0, fit = {s: .8, ox: 0, oy: 0}, glide = null, W = 0, H = 0, dpr = 1, rot = .35, vel = 0, tx = 0, ty = 0, px = 0, py = 0, t0 = performance.now(), alive = true, hover = null, drag = null, dirty = true, k = RMo ? 1 : 0, geo = [];
  const size = () => { const r = cv.getBoundingClientRect(); if (!r.width) return; dpr = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); dirty = true; };
  new ResizeObserver(size).observe(cv); size();
  const ease = x => 1 - Math.pow(1 - x, 3);
  function project(p, cam, raw){ const cy = Math.cos(cam.yaw), sy = Math.sin(cam.yaw), cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
    let x = p[0] * cy + p[2] * sy, z = -p[0] * sy + p[2] * cy, y = p[1]; const y2 = y * cp - z * sp; z = y * sp + z * cp; y = y2;
    const f = W > 720 ? Math.min(W * .95, H * 1.9) * .78 : Math.min(W * 1.2, H * 1.3), s = f * 1.35 / (4.6 - z);
    const X = W * .5 + x * s * fit.s + fit.ox, Y = H * .5 - y * s * fit.s + fit.oy; if (raw) return [X, Y, z, s * fit.s];
    return [W * .5 + (X - W * .5) * Z + pan[0], H * .5 + (Y - H * .5) * Z + pan[1], z, s * fit.s * Z]; }
  const hue = d => ENG.has(d.key) ? ['rgba(255,106,77,', 'rgba(255,157,108,'] : FISICA.has(d.key) ? ['rgba(63,224,255,', 'rgba(42,61,255,'] : ['rgba(143,123,255,', 'rgba(255,79,216,'];
  function frame(now){ if (!alive || !cv.isConnected) { alive = false; return; } requestAnimationFrame(frame); T = now;
    if (glide) { const u = Math.min(1, (now - glide.t) / glide.d), e2 = u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; rot = glide.a + (glide.b - glide.a) * e2; vel = 0; dirty = true; if (u >= 1) { const f = glide.f; glide = null; f && f(); } }
    if (!RMo && !drag && !hover && !glide && k >= 1) { rot += .0011 + Math.abs(vel) * 0; dirty = true; }
    if (!RMo && W) dirty = true;
    if (!RMo && k < 1) { k = Math.min(1, (now - t0) / 1100); dirty = true; }
    if (!drag && Math.abs(vel) > 1e-4) { rot += vel; vel *= .93; dirty = true; }
    if (!drag && Math.abs(vtilt) > 1e-4) { tilt = Math.max(-.93, Math.min(.82, tilt + vtilt)); vtilt *= .93; dirty = true; }
    const nx = px + (tx - px) * .08, ny = py + (ty - py) * .08; if (Math.abs(nx - px) + Math.abs(ny - py) > 1e-4) { px = nx; py = ny; dirty = true; }
    if (Math.abs(Zt - Z) > 1e-3 || Math.abs(panT[0] - pan[0]) + Math.abs(panT[1] - pan[1]) > .3) { Z += (Zt - Z) * .16; pan = [pan[0] + (panT[0] - pan[0]) * .16, pan[1] + (panT[1] - pan[1]) * .16]; dirty = true; }
    if (!dirty || !W) return; dirty = false; draw(); }
  function draw(){
    const e = ease(k), cam = {yaw: rot + px * .35, pitch: Math.max(-1.25, Math.min(.5, -.32 + tilt)) - py * .12}; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    const R = 1.3, bb = [];
    geo = planes.map(p => { const th = p.th, lift = (p.r ? -.62 : .62) * e, c = [Math.sin(th) * R * e, lift, Math.cos(th) * R * e], rt = [Math.cos(th), 0, -Math.sin(th)];
      const hot = hover && hover.G.p === p, hv = p.hv = (p.hv || 0) + ((hot ? 1 : 0) - (p.hv || 0)) * .18, sc = 1 + .7 * hv;
      const w0 = p.w, h0 = p.w * .68 * (.25 + .75 * e), w = w0 * sc, h = h0 * sc, P = (u, v) => [c[0] + rt[0] * u, c[1] + v, c[2] + rt[2] * u];
      [P(-w0 / 2, h0 / 2), P(w0 / 2, -h0 / 2)].forEach(q => bb.push(project(q, cam, true)));
      const quad = [P(-w / 2, h / 2), P(w / 2, h / 2), P(w / 2, -h / 2), P(-w / 2, -h / 2)].map(q => project(q, cam));
      const cols = Math.ceil(Math.sqrt(p.mods.length * 1.6)), rows = Math.ceil(p.mods.length / cols);
      const dots = p.mods.map((mm, j) => { const u = (-.5 + (j % cols + .5) / cols) * w * .86, v = (.5 - (Math.floor(j / cols) + .5) / rows) * h * .62 - h * .1; return {mm, q: project(P(u, v), cam)}; });
      const zc = project(c, cam)[2]; return {p, quad, dots, wd: w, hg: h, lab: project(P(-w / 2 + .03, h / 2 - .05), cam), z: zc, zs: zc + hv * 10}; }).sort((a, b) => a.zs - b.zs);
    { let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; bb.forEach(v => { x0 = Math.min(x0, v[0]); x1 = Math.max(x1, v[0]); y0 = Math.min(y0, v[1]); y1 = Math.max(y1, v[1]); });
      const m = 36, bw = Math.max(40, x1 - x0), bh = Math.max(40, y1 - y0), r = Math.min((W - 2 * m) / bw, (H - 2 * m) / bh), tg = Math.max(.35, Math.min(1, fit.s * r));
      fit.s += (tg - fit.s) * .05; fit.ox += (W / 2 - (x0 + x1) / 2) * .05; fit.oy += (H / 2 - (y0 + y1) / 2) * .05; }
    const o = project([0, 0, 0], cam), orr = .2 * o[3], rc0 = cv.getBoundingClientRect();
    window.__bh = {x: rc0.left + o[0], y: rc0.top + o[1], r: orr * 1.05, t: performance.now()};
    const tt = T / 1000, pul = RMo ? 1 : 1 + .06 * Math.sin(tt * 1.6);
    const orb = (front) => { const X = o[0], Y = o[1], hr = orr * 1.05, sy = .07 + .14 * Math.abs(Math.sin(cam.pitch)), bright = RMo ? 1 : 1 + .05 * Math.sin(tt * 1.3);
      ctx.save(); ctx.translate(X, Y); ctx.globalCompositeOperation = 'source-over';
      const disk = (half) => { for (const side of [-1, 1]) { ctx.save(); ctx.beginPath(); const y0 = half === 'back' ? -hr * 6 : 0; ctx.rect(side < 0 ? -hr * 6 : 0, y0, hr * 6, hr * 6); ctx.clip();
          ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = (side < 0 ? 1 : .68) * bright; ctx.scale(1, sy);
          const R1 = hr * 4.6, g = ctx.createRadialGradient(0, 0, hr * .96, 0, 0, R1);
          g.addColorStop(0, 'rgba(255,242,214,0)'); g.addColorStop(.04, 'rgba(255,246,225,1)'); g.addColorStop(.14, 'rgba(255,179,71,.95)'); g.addColorStop(.42, 'rgba(255,122,26,.62)'); g.addColorStop(.75, 'rgba(194,65,12,.28)'); g.addColorStop(1, 'rgba(194,65,12,0)');
          ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, R1, 0, 7); ctx.fill(); ctx.restore(); } };
      if (!front) {
        ctx.globalCompositeOperation = 'lighter'; let g = ctx.createRadialGradient(0, 0, hr, 0, 0, hr * 5.5); g.addColorStop(0, 'rgba(255,150,60,.22)'); g.addColorStop(.4, 'rgba(255,110,30,.08)'); g.addColorStop(1, 'rgba(255,110,30,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, hr * 5.5, 0, 7); ctx.fill();
        g = ctx.createRadialGradient(0, -hr * .12, hr * .98, 0, -hr * .12, hr * 1.95); g.addColorStop(0, 'rgba(255,236,200,.95)'); g.addColorStop(.12, 'rgba(255,190,90,.7)'); g.addColorStop(.45, 'rgba(255,125,30,.28)'); g.addColorStop(1, 'rgba(255,110,30,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, -hr * .12, hr * 1.95, 0, 7); ctx.fill();
        ctx.globalCompositeOperation = 'source-over'; disk('back');
      } else {
        ctx.fillStyle = '#000'; ctx.beginPath(); ctx.arc(0, 0, hr, 0, 7); ctx.fill();
        ctx.save(); ctx.globalCompositeOperation = 'lighter'; const fl = Math.max(0, 1 - (performance.now() - (window.__bhFlash || 0)) / 520); ctx.lineWidth = Math.max(1.3, hr * .045) * (1 + fl * 1.8); ctx.shadowColor = 'rgba(255,170,70,.95)'; ctx.shadowBlur = hr * (.45 + fl * 1.2); ctx.strokeStyle = 'rgba(255,244,222,.95)'; ctx.beginPath(); ctx.arc(0, 0, hr * 1.01, 0, 7); ctx.stroke(); ctx.restore();
        disk('front'); }
      ctx.restore(); }; let orbDone = false;
    geo.forEach(G => { if (!orbDone && G.z > 0) { orb(false); orb(true); orbDone = true; }
      const depth = (G.z + 1.4) / 2.8, hot = hover && hover.G.p === G.p, [c1, c2] = hue(G.p.d), a = .05 + .14 * depth + (hot ? .12 : 0), q = G.quad, lg = ctx.createLinearGradient(q[0][0], q[0][1], q[2][0], q[2][1]);
      lg.addColorStop(0, c1 + a + ')'); lg.addColorStop(1, c2 + a * .7 + ')'); ctx.beginPath(); q.forEach((v, i) => i ? ctx.lineTo(v[0], v[1]) : ctx.moveTo(v[0], v[1])); ctx.closePath();
      ctx.fillStyle = lg; ctx.fill();
      const hv = G.p.hv, ea = .22 + .55 * depth + hv * .3;
      ctx.save(); ctx.shadowColor = c1 + (.5 + .4 * hv) + ')'; ctx.shadowBlur = 8 + 12 * hv + 6 * depth; ctx.lineWidth = 1.1 + hv * .8; ctx.lineJoin = 'round';
      const eg = ctx.createLinearGradient(q[0][0], q[0][1], q[2][0], q[2][1]); eg.addColorStop(0, c1 + ea + ')'); eg.addColorStop(1, c2 + ea * .9 + ')'); ctx.strokeStyle = eg; ctx.stroke(); ctx.restore();
      ctx.save(); ctx.strokeStyle = 'rgba(245,247,255,' + (.35 + .5 * depth + hv * .15) + ')'; ctx.lineWidth = 1.6; ctx.lineCap = 'round';
      q.forEach((v, i) => { const nx = q[(i + 1) % 4], pv = q[(i + 3) % 4], l = .16; ctx.beginPath(); ctx.moveTo(v[0] + (pv[0] - v[0]) * l, v[1] + (pv[1] - v[1]) * l); ctx.lineTo(v[0], v[1]); ctx.lineTo(v[0] + (nx[0] - v[0]) * l, v[1] + (nx[1] - v[1]) * l); ctx.stroke(); }); ctx.restore();
      G.dots.forEach(({mm, q: d}) => { const r = Math.max(1.3, d[3] * .011) * (hover && hover.dot && hover.dot.mm === mm ? 1.7 : 1), s = stat(mm.id); ctx.globalAlpha = .25 + .75 * depth; ctx.beginPath(); ctx.arc(d[0], d[1], r, 0, 7);
        if (s === 'entregue') { ctx.fillStyle = '#43f0a6'; ctx.shadowColor = 'rgba(67,240,166,.8)'; ctx.shadowBlur = 6; ctx.fill(); ctx.shadowBlur = 0; }
        else if (s === 'producao') { ctx.strokeStyle = '#ffc046'; ctx.lineWidth = 1.4; ctx.stroke(); ctx.beginPath(); ctx.arc(d[0], d[1], r, Math.PI / 2, Math.PI * 1.5); ctx.fillStyle = '#ffc046'; ctx.fill(); }
        else { ctx.strokeStyle = 'rgba(142,166,255,.85)'; ctx.lineWidth = 1; ctx.stroke(); } ctx.globalAlpha = 1; });
      { const nm = SHORT[G.p.d.key] || G.p.d.name, ex = [q[1][0] - q[0][0], q[1][1] - q[0][1]], ey = [q[3][0] - q[0][0], q[3][1] - q[0][1]], det = ex[0] * ey[1] - ex[1] * ey[0], face = Math.abs(det) / ((Math.hypot(ex[0], ex[1]) * Math.hypot(ey[0], ey[1])) || 1);
        const al = Math.min(1, face * 2.2) * Math.min(1, .25 + depth * 1.1);
        if (al > .05) { const fl = det < 0, o0 = fl ? q[1] : q[0], bx = fl ? [-ex[0], -ex[1]] : ex, sz = Math.min(5.2, G.wd * 100 * .9 / (nm.length * .56));
          ctx.save(); ctx.beginPath(); q.forEach((v, i) => i ? ctx.lineTo(v[0], v[1]) : ctx.moveTo(v[0], v[1])); ctx.closePath(); ctx.clip(); ctx.setTransform(dpr * bx[0] / (G.wd * 100), dpr * bx[1] / (G.wd * 100), dpr * ey[0] / (G.hg * 100), dpr * ey[1] / (G.hg * 100), dpr * o0[0], dpr * o0[1]);
          ctx.font = `600 ${sz}px "Space Grotesk",system-ui,sans-serif`; ctx.textBaseline = 'top'; ctx.fillStyle = `rgba(245,247,255,${al})`; ctx.shadowColor = 'rgba(0,0,0,.6)'; ctx.shadowBlur = 3; ctx.fillText(nm, 3.2, 3.4); ctx.restore(); } } });
    if (!orbDone) { orb(false); orb(true); }
    if (hover) { const pos = {}; geo.forEach(G => G.dots.forEach(x => { pos[x.mm.id] = x.q; })); ctx.lineWidth = 1; ctx.strokeStyle = 'rgba(63,224,255,.42)';
      C.E.forEach(([pi, qi]) => { const pid = C.ids[pi], qid = C.ids[qi]; if (MODS[qid].d !== hover.G.p.d || MODS[pid].d === hover.G.p.d) return; const a = pos[qid], b = pos[pid]; if (!a || !b) return;
        ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.quadraticCurveTo((a[0] + b[0]) / 2 * .6 + W * .2, (a[1] + b[1]) / 2 * .6 + H * .188, b[0], b[1]); ctx.stroke(); }); } }
  const inQuad = (x, y, q) => { let s = 0; for (let i = 0; i < 4; i++) { const a = q[i], b = q[(i + 1) % 4], c = (b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0]); if (c !== 0) { if (s && Math.sign(c) !== s) return false; s = Math.sign(c); } } return true; };
  const hit = (x, y) => { for (let i = geo.length - 1; i >= 0; i--) { const G = geo[i]; if (!inQuad(x, y, G.quad)) continue; let dot = null, best2 = 81; G.dots.forEach(d => { const dd = (d.q[0] - x) ** 2 + (d.q[1] - y) ** 2; if (dd < best2) { best2 = dd; dot = d; } }); return {G, dot}; } return null; };
  const showTip = (h, x, y) => { if (!h) { tip.classList.remove('on'); return; } const d = h.G.p.d, s = h.dot && stat(h.dot.mm.id);
    tip.innerHTML = h.dot ? `<b>${esc(h.dot.mm.m.disp)} ${esc(h.dot.mm.m.name)}</b><small>${esc(SHORT[d.key] || d.name)} · ${s ? ST[s][1].toLowerCase() : 'sem vídeo'}</small>` : `<b>${esc(SHORT[d.key] || d.name)}</b><small>${h.G.p.mods.length} módulos · ${Math.round(100 * cover(d.mods).entregue / d.mods.length)}% entregue</small>`;
    tip.classList.add('on'); const tw = tip.offsetWidth, th = tip.offsetHeight; tip.style.left = Math.min(W - tw - 10, Math.max(10, x + 14)) + 'px'; tip.style.top = Math.max(10, Math.min(H - th - 10, y - th - 12)) + 'px'; };
  const loc = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  cv.addEventListener('pointermove', e => { const [x, y] = loc(e); if (drag) { const dx = x - drag.x; const dy = y - drag.y; drag.moved += Math.abs(dx) + Math.abs(dy); rot += dx * .006; vel = dx * .006; if (e.pointerType === 'mouse') { tilt = Math.max(-.93, Math.min(.82, tilt - dy * .005)); vtilt = -dy * .005; } drag.x = x; drag.y = y; dirty = true; tip.classList.remove('on'); return; }
    if (e.pointerType === 'mouse') { tx = x / W - .5; ty = y / H - .5; } const h = hit(x, y); hover = h; dirty = true; showTip(h, x, y); cv.style.cursor = h ? 'pointer' : 'grab'; });
  cv.addEventListener('pointerleave', () => { hover = null; tx = ty = 0; dirty = true; tip.classList.remove('on'); });
  cv.addEventListener('pointerdown', e => { const [x, y0] = loc(e); drag = {x, y: y0, moved: 0}; vel = 0; cv.classList.add('drag'); });
  cv.addEventListener('pointerup', e => { if (!drag) return; const mv = drag.moved; drag = null; cv.classList.remove('drag');
    if (mv < 6) { const [x, y] = loc(e), h = hit(x, y); if (h) { const open = () => { if (h.dot) go(h.dot.mm.id); else { setTab(h.G.p.d.key); render(); scrollTo({top: 0, behavior: RM ? 'auto' : 'smooth'}); } };
      if (RMo || glide) open(); else { const th = h.G.p.th; let b = -th - px * .35; while (b - rot > Math.PI) b -= 2 * Math.PI; while (rot - b > Math.PI) b += 2 * Math.PI; glide = {a: rot, b, t: performance.now(), d: 520, f: open}; } } } });
  cv.addEventListener('pointercancel', () => { drag = null; cv.classList.remove('drag'); });
  cv.addEventListener('wheel', e => { if (e.deltaY > 0 && Zt <= 1) return; e.preventDefault(); const [x, y] = loc(e), z1 = Math.max(1, Math.min(3.2, Zt * (e.deltaY < 0 ? 1.18 : 1 / 1.18)));
    if (z1 === 1) panT = [0, 0]; else { const ax = x - W / 2, ay = y - H / 2; panT = [ax - (ax - panT[0]) * z1 / Zt, ay - (ay - panT[1]) * z1 / Zt]; }
    Zt = z1; dirty = true; }, {passive: false});
  cv.addEventListener('dblclick', () => { Zt = 1; panT = [0, 0]; dirty = true; });
  cv.addEventListener('keydown', e => { if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { e.preventDefault(); vel = (e.key === 'ArrowLeft' ? -1 : 1) * .03; dirty = true; } });
  sec.__planos = {planes, geo: () => geo, hit}; requestAnimationFrame(frame);
}

/* Dados do canal: filtros interativos sobre os vídeos, por disciplina e por módulo */
function dadosH(){
  const okv = v => (DS.k === 'tudo' || v.k === DS.k) && (DS.s === 'todas' || v.s === DS.s);
  const modInfo = m => { const vs = (VBY[m.id] || []).filter(okv); return {m, vs, L: vs.filter(v => v.k === 'longo').length, C: vs.filter(v => v.k === 'curto').length, st: vs.some(v => v.s === 'entregue') ? 'entregue' : vs.length ? 'producao' : ''}; };
  const all = DATA.discs.map(d => ({d, mods: d.mods.map(modInfo)}));
  const sel = DS.d ? all.filter(x => x.d.key === DS.d) : all;
  const flat = sel.flatMap(x => x.mods), vids = flat.flatMap(x => x.vs);
  const nL = vids.filter(v => v.k === 'longo').length, nC = vids.filter(v => v.k === 'curto').length, nE = vids.filter(v => v.s === 'entregue').length, nP = vids.filter(v => v.s === 'producao').length;
  const cov = flat.filter(x => x.st).length, tot = flat.length, pla = DS.d ? planSum(DS.d) : planAll();
  const chip = (g, k, l, on, extra) => `<button type="button" class="dchip" data-dg="${g}" data-dv="${esc(k)}" aria-pressed="${on}">${extra || ''}${l}</button>`;
  const ctl = `<div class="dctl"><div class="dgrp" role="group" aria-label="Formato"><span>Formato</span>${[['tudo','Todos'],['longo','Longos'],['curto','Curtos']].map(([k,l]) => chip('k', k, l, DS.k === k)).join('')}</div>
    <div class="dgrp" role="group" aria-label="Situação"><span>Situação</span>${[['todas','Todas'],['entregue','Entregue'],['producao','Em produção']].map(([k,l]) => chip('s', k, l, DS.s === k, k in ST ? `<i class="lamp ${ST[k][0]}"></i>` : '')).join('')}</div>
    <div class="dgrp" role="group" aria-label="Visão"><span>Visão</span>${[['disc','Por disciplina'],['mod','Por módulo'],['vid','Lista de vídeos']].map(([k,l]) => chip('v', k, l, DS.v === k)).join('')}</div>
    <label class="dsel"><span>Disciplina</span><select data-dsel><option value="">Todas</option>${DATA.discs.map(d => `<option value="${d.key}"${DS.d === d.key ? ' selected' : ''}>${esc(FAM[d.key])}</option>`).join('')}</select></label></div>`;
  const kp = (n, l, c) => `<div class="dkp ${c || ''}"><b>${n}</b><small>${l}</small></div>`;
  const kpis = `<div class="dkpi">${kp(vids.length, 'vídeos', 'all')}${kp(nL, 'longos')}${kp(nC, 'curtos')}${kp(nE, 'entregues', 'ok')}${kp(nP, 'em produção', 'prod')}${kp(cov + '/' + tot, 'módulos com vídeo')}${pla ? kp(pla.t + pla.e, 'vídeos no plano') + kp(hrs(pla.min), 'a produzir') : ''}</div>`;
  let body = '';
  if (DS.v === 'disc') {
    const mx = Math.max(1, ...sel.map(x => x.mods.reduce((a, m) => a + m.vs.length, 0)));
    body = `<div class="dbars">${sel.map(x => { const n = x.mods.length, e = x.mods.filter(m => m.st === 'entregue').length, p = x.mods.filter(m => m.st === 'producao').length, nv = x.mods.reduce((a, m) => a + m.vs.length, 0), L = x.mods.reduce((a, m) => a + m.L, 0), C = x.mods.reduce((a, m) => a + m.C, 0);
      return `<button type="button" class="drow" data-ddisc="${x.d.key}"><span class="dn2">${esc(FAM[x.d.key])}</span><span class="dbar" title="${e} entregue(s), ${p} em produção, ${n - e - p} sem vídeo (módulos)"><i class="e" style="width:${e / n * 100}%"></i><i class="p" style="width:${p / n * 100}%"></i></span><span class="dnum"><b>${nv}</b> vídeos · ${L} longos · ${C} curtos · ${e + p}/${n} módulos</span></button>`; }).join('')}</div><p class="dnote">Barra: módulos com vídeo entregue (verde) e em produção (âmbar) de cada disciplina. Toque numa linha para ver os módulos.</p>`;
  } else if (DS.v === 'mod') {
    body = sel.map(x => `<div class="dmg"><h3>${esc(FAM[x.d.key])}</h3><div class="dgrid">${x.mods.map(m => `<button type="button" class="dmod ${m.st ? ST[m.st][0] : ''}" data-go="${m.m.id}" title="${esc(m.m.disp + ' ' + m.m.name)}"><b>${esc(m.m.disp)}</b><span>${esc(m.m.name)}</span><em>${m.L ? m.L + 'L' : ''}${m.L && m.C ? ' · ' : ''}${m.C ? m.C + 'C' : ''}</em></button>`).join('')}</div></div>`).join('') + '<p class="dnote">L = longos, C = curtos. Verde: com vídeo entregue; âmbar: em produção; vazio: sem vídeo neste filtro.</p>';
  } else {
    body = vids.length ? `<div class="dvl">${vids.slice().sort((a, b) => a.id < b.id ? -1 : 1).map(v => { const pub = v.pub && /^https:\/\//.test(v.pub.url || '') ? v.pub.url : '', r = MODS[v.m]; return `<div class="dv"><span class="kind ${v.k}">${v.k === 'longo' ? 'LONGO' : 'CURTO'}<em>${v.id.split('_')[1]}</em></span><span>${esc(v.t)}</span><small>${r ? esc(SH[r.d.key] || FAM[r.d.key]) + ' ' + esc(r.m.disp) : ''} · ${ST[v.s][1]}${pub ? ` · <a href="${esc(pub)}" target="_blank" rel="noopener">no ar</a>` : ''}</small></div>`; }).join('')}</div>` : '<p class="dnote">Nenhum vídeo com esse filtro.</p>';
  }
  return `<section class="dados" id="dados"><div class="sechr"><h2 class="sech">Dados do canal</h2></div>${ctl}${kpis}${body}</section>`;
}
document.addEventListener('click', e => {
  const c = e.target.closest('[data-dg]'); const r = e.target.closest('[data-ddisc]');
  if (!c && !r) return;
  if (c) DS[c.dataset.dg] = c.dataset.dv; else { DS.d = r.dataset.ddisc; DS.v = 'mod'; }
  const el = document.getElementById('dados'); if (el) { const y = scrollY; el.outerHTML = dadosH(); scrollTo(0, y); }
});
document.addEventListener('change', e => { const x = e.target.closest('[data-dsel]'); if (!x) return; DS.d = x.value; const el = document.getElementById('dados'); if (el) el.outerHTML = dadosH(); });

/* ===== Prioridade: ranking das trilhas e rotação (notas em dados/prioridade.json; Feitos e Custo vêm das marcações) ===== */
var PRIO_ALL = false;
function prioCalc(){
  const C = (PRIO && PRIO.criterios) || [], N = (PRIO && PRIO.notas) || {};
  return DATA.discs.filter(d => N[d.key]).map(d => {
    const sl = slotsOf(d), st = sl.map(x => slotState(x.slot, x.ok)), tot = sl.length;
    const ent = st.filter(x => x === 'entregue').length, prod = st.filter(x => x === 'producao').length, feitos = ent + prod, rest = tot - feitos;
    const sc = Object.assign({}, N[d.key], {cus: Math.min(5, (rest <= 40 ? 5 : rest <= 50 ? 4 : rest <= 60 ? 3 : rest <= 70 ? 2 : 1) + (N[d.key].cus_aj || 0))});
    const nota = C.reduce((a, c) => a + c[2] * (sc[c[0]] || 0), 0) / 100;
    return {k: d.key, tot, ent, prod, feitos, rest, sc, nota};
  }).filter(r => r.tot && r.rest > 0).sort((a, b) => b.nota - a.nota || a.rest - b.rest);
}
/* Próximo vídeo de cada trilha e o que está em produção, pelas marcações: nada de EP. escrito à mão */
function epDoSlot(slot){ const [dk, disp, sl] = slot.split('|'), pl = planOf(dk, disp), n = +sl.slice(1) - 1; return (pl && pl.eps && pl.eps[(sl[0] === 'E' ? pl.t.length : 0) + n]) || 0; }
function andamento(k){
  const d = DATA.discs.find(x => x.key === k); if (!d) return '';
  const S = slotsOf(d).map(x => ({...x, ep: epDoSlot(x.slot), st: slotState(x.slot, x.ok)}));
  const nome = x => x.ep ? `EP. ${String(x.ep).padStart(2, '0')}` : x.lab, prod = S.filter(x => x.st === 'producao'), prox = S.find(x => x.st === 'sem');
  return (prod.length ? `<span class="prp">Em produção: ${esc(prod.slice(0, 4).map(nome).join(', ') + (prod.length > 4 ? '…' : ''))}</span>` : '')
    + (prox ? `<span class="prx">Próximo: ${esc(nome(prox))}, ${esc(prox.t === 'Integrador do módulo' ? 'exercícios do módulo ' + prox.lab.split('-')[0] : prox.t)}</span>` : '');
}
function regraTxt(x){
  if (typeof x === 'string') return esc(x);
  const [k, ep] = x.ate, d = DATA.discs.find(y => y.key === k); if (!d) return esc(x.txt);
  const falta = slotsOf(d).filter(y => { const e = epDoSlot(y.slot); return e && e <= ep && slotState(y.slot, y.ok) !== 'entregue'; }).length;
  return `${esc(x.txt)}: <b>${falta ? (falta === 1 ? 'falta 1 vídeo' : `faltam ${falta} vídeos`) : 'já pode abrir'}</b>.`;
}
function prioH(){
  if (!PRIO || !PRIO.criterios) return '';
  const R = prioCalc(), pos = {}; R.forEach((r, i) => pos[r.k] = i + 1);
  const n2 = x => x.toFixed(2).replace('.', ',');
  const bar = r => `<span class="prb" title="${r.ent} entregue(s), ${r.prod} em produção, ${r.rest} sem vídeo"><i class="e" style="width:${r.ent / r.tot * 100}%"></i><i class="p" style="width:${r.prod / r.tot * 100}%"></i></span>`;
  const rot = (PRIO.rotacao || []).map(v => { const rr = v.keys.map(k => R.find(r => r.k === k)).filter(Boolean);
    return `<div class="prv"><b class="prn">${esc(v.vaga)}</b><div>${rr.map(r => `<button type="button" data-tab="${r.k}" class="prt">${esc(FAM[r.k])}<small>${r.feitos}/${r.tot} · ${pos[r.k]}º</small></button><p>${andamento(r.k)}</p>`).join('')}${v.txt ? `<p>${esc(v.txt)}</p>` : ''}</div></div>`; }).join('');
  const C = PRIO.criterios, vis = PRIO_ALL ? R : R.slice(0, 10);
  const th = `<tr><th>#</th><th>Trilha</th><th>Feitos</th>${C.map(c => `<th class="pc" title="${esc(c[3])} · peso ${c[2]}%">${esc(c[1])}<small>${c[2]}%</small></th>`).join('')}<th>Nota</th></tr>`;
  const tr = vis.map((r, i) => `<tr${PRIO.rotacao && PRIO.rotacao.some(v => v.keys.includes(r.k)) ? ' class="rot"' : ''}><td class="pi">${i + 1}</td><td><button type="button" data-tab="${r.k}" title="${esc(r.sc.pq || '')}">${esc(FAM[r.k])}</button>${r.sc.pq ? `<small class="pq">${esc(r.sc.pq)}</small>` : ''}</td><td class="pf">${bar(r)}<small>${r.feitos}/${r.tot}</small></td>${C.map(c => `<td class="pc s${r.sc[c[0]]}">${r.sc[c[0]]}</td>`).join('')}<td class="pnt"><b>${n2(r.nota)}</b></td></tr>`).join('');
  return `<section class="prio" id="prio"><div class="sechr"><h2 class="sech">Prioridade</h2><span class="prd">notas de ${esc(PRIO.data || '')} · feitos ao vivo</span></div>
<p class="prl">Rotação de lançamentos: uma vaga por vez, em ciclo, cada uma andando um módulo inteiro.</p><div class="prot">${rot}</div>
<ul class="prg">${(PRIO.regras || []).map(x => `<li>${regraTxt(x)}</li>`).join('')}</ul>
<div class="ptw"><table class="ptab"><thead>${th}</thead><tbody>${tr}</tbody></table></div>
<div class="pfoot"><button type="button" class="pmore" data-prall>${PRIO_ALL ? 'Mostrar só as 10 primeiras' : `Ver as ${R.length} trilhas`}</button><small>${esc(PRIO.fontes || '')} Destacadas: trilhas em rotação. Passe o mouse no critério para ver o que ele mede.</small></div></section>`;
}
document.addEventListener('click', e => { const b = e.target.closest('[data-prall]'); if (!b) return; PRIO_ALL = !PRIO_ALL; const el = document.getElementById('prio'); if (el) { const y = scrollY; el.outerHTML = prioH(); scrollTo(0, y); } });

/* ===== Calendário de postagens: grade em dados/calendario.json, dias pulados no banco (documento `calendario`) ===== */
function calIso(d){ return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; }
function calDt(s){ const [a, m, d] = s.split('-').map(Number); return new Date(a, m - 1, d, 12); }
function calPlano(){
  const fila = {}, idx = {}, out = {};
  const S = k => fila[k] || (fila[k] = (() => { const d = DATA.discs.find(x => x.key === k); return d ? slotsOf(d) : []; })());
  Object.entries(CAL.postados).forEach(([k, n]) => { idx[k] = n; });
  const d = calDt(CAL.inicio);
  for (let i = 0; i < 366; i++, d.setDate(d.getDate() + 1)) {
    const dia = calIso(d), ex = (CAL.excecoes || {})[dia];
    const ops = ex !== undefined ? (ex ? [{k: ex}] : []) : CAL.grade[d.getDay()] || [];
    const v = ops.find(o => (idx[o.k] || 0) < Math.min(o.ate || 1e9, S(o.k).length)); if (!v) continue;
    const n = idx[v.k] || 0, x = S(v.k)[n], pulo = CAL_PULOS.includes(dia); if (!pulo) idx[v.k] = n + 1;
    out[dia] = {k: v.k, pulo, ep: epDoSlot(x.slot) || n + 1, st: slotState(x.slot, x.ok), mid: x.mid,
      t: /-E\d+$/.test(x.lab) ? 'Exercícios: ' + MODS[x.mid].m.name : x.t};
  }
  return out;
}
function calH(){
  if (!CAL || !CAL.grade) return '';
  const P = calPlano(), dias = Object.keys(P), hoje = calIso(new Date());
  const meses = [...new Set(dias.map(d => d.slice(0, 7)))]; if (!meses.length) return '';
  if (!meses.includes(CAL_MES)) { const h = hoje.slice(0, 7); CAL_MES = meses.includes(h) ? h : meses[0]; }
  const mi = meses.indexOf(CAL_MES), [a, m] = CAL_MES.split('-').map(Number), ini = new Date(a, m - 1, 1, 12), nd = new Date(a, m, 0).getDate();
  const nomeM = ini.toLocaleDateString('pt-BR', {month: 'long', year: 'numeric'}), SEM = ['dom', 'seg', 'ter', 'qua', 'qui', 'sex', 'sáb'];
  const cel = n => { const dia = `${CAL_MES}-${String(n).padStart(2, '0')}`, x = P[dia], w = calDt(dia).getDay();
    const cls = ['cld', dia === hoje ? 'hj' : '', dia < hoje ? 'ps' : '', x ? '' : 'vz', x && x.pulo ? 'pu' : ''].filter(Boolean).join(' ');
    return `<div class="${cls}"${x ? ` style="--c:${CAL.cores[x.k] || 'var(--cyan)'}"` : ''}><span class="cln">${n}<i> ${SEM[w]}</i>${dia === hoje ? '<b>hoje</b>' : ''}</span>${x ? (x.pulo ? '<span class="clt">dia pulado</span>' : `<button type="button" class="clv" data-go="${x.mid}" title="${esc(x.t)}"><b>${esc(SHORT[x.k] || FAM[x.k])} · EP. ${String(x.ep).padStart(2, '0')}</b><span class="clt">${esc(x.t)}</span>${x.st === 'entregue' ? '' : `<em>${x.st === 'producao' ? 'em produção' : 'falta produzir'}</em>`}</button>`) + `<button type="button" class="clp" data-clpulo="${dia}">${x.pulo ? 'Voltar o dia' : 'Pular o dia'}</button>` : ''}</div>`; };
  const vaz = '<div class="cld fora"></div>', antes = (ini.getDay() + 6) % 7, corta = mi ? 0 : Math.floor((antes + calDt(CAL.inicio).getDate() - 1) / 7) * 7, de = Math.max(0, corta - antes), depois = (7 - (antes + nd) % 7) % 7;
  const falta = dias.find(d => d >= hoje && !P[d].pulo && P[d].st !== 'entregue'), F = falta && P[falta];
  const leg = Object.keys(CAL.cores).map(k => { const r = dias.filter(d => d >= hoje && P[d].k === k && !P[d].pulo && P[d].st === 'entregue').length;
    return `<span style="--c:${CAL.cores[k]}"><i></i>${esc(SHORT[k] || FAM[k])} <small>${r} na fila</small></span>`; }).join('');
  return `<section class="cal" id="cal"><div class="sechr"><h2 class="sech">Calendário de postagens</h2><span class="prd">sugestão de ${calDt(CAL.data).toLocaleDateString('pt-BR')} · ${esc(CAL.hora)}</span></div>
<p class="prl">${esc(CAL.nota)}</p>
<div class="clnav"><button type="button" data-clm="-1" aria-label="Mês anterior"${mi ? '' : ' disabled'}>←</button><b>${esc(cap(nomeM))}</b><button type="button" data-clm="1" aria-label="Próximo mês"${mi < meses.length - 1 ? '' : ' disabled'}>→</button></div>
<div class="clg"><div class="clh">${[1, 2, 3, 4, 5, 6, 0].map(i => `<span>${SEM[i]}</span>`).join('')}</div>${vaz.repeat(corta ? 0 : antes)}${Array.from({length: nd - de}, (_, i) => cel(de + i + 1)).join('')}${vaz.repeat(depois)}</div>
<div class="cll">${leg}</div>${F ? `<p class="clf">Primeira data sem vídeo pronto: <b>${calDt(falta).toLocaleDateString('pt-BR')}</b>, ${esc(FAM[F.k])} EP. ${String(F.ep).padStart(2, '0')}.</p>` : ''}</section>`;
}
function calRefaz(){ const el = document.getElementById('cal'); if (el) { const y = scrollY; el.outerHTML = calH(); scrollTo(0, y); } }
document.addEventListener('click', e => {
  const n = e.target.closest('[data-clm]'), p = e.target.closest('[data-clpulo]');
  if (n) { const meses = [...new Set(Object.keys(calPlano()).map(d => d.slice(0, 7)))]; CAL_MES = meses[meses.indexOf(CAL_MES) + +n.dataset.clm] || CAL_MES; calRefaz();
    const b = document.querySelector(`[data-clm="${n.dataset.clm}"]`); if (b) b.focus({preventScroll: true}); }
  else if (p && calSalva) calSalva(p.dataset.clpulo);
});
