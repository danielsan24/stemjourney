// Boot and router. Routes (SPEC.md §2): #/<dir>/ , /map[/<EP>] , /notes , /settings , /safety , /<EP>[/<place>]
import { ctx, useLanguage, pref, emit, t, h } from './core.js';

const VIEWS = { '': './home.js', map: './map.js', notes: './notebook.js', settings: './settings.js', safety: './safety.js' };
const EP = /^[A-Z]{2}[-+]\d$/;
let cleanup = null, shown = '', turn = 0;

function parse() {
  const p = decodeURIComponent(location.hash.replace(/^#\/?/, '')).split('/').filter(Boolean);
  const dirs = ctx.index.langs.map(l => l.dir);
  const guess = pref.get('dir') || dirs.find(d => d === navigator.language.toLowerCase()) || dirs.find(d => d === navigator.language.slice(0, 2)) || 'en';
  if (!dirs.includes(p[0])) return { redirect: `#/${dirs.includes(guess) ? guess : 'en'}/${p.join('/')}` };
  const [dir, a = '', b = ''] = p;
  if (EP.test(a)) return { dir, name: 'episode', file: './reader.js', params: { ep: a, place: b } };
  if (a in VIEWS) return { dir, name: a || 'home', file: VIEWS[a], params: { id: b } };
  return { redirect: `#/${dir}/` };
}

async function route() {
  const me = ++turn, r = parse();
  if (r.redirect) { location.replace(r.redirect); return; }
  if (r.dir !== ctx.dir || !ctx.ed) { await useLanguage(r.dir); pref.set('dir', r.dir); emit('language:changed', { dir: r.dir }); shown = ''; }
  const mod = await import(r.file), view = document.getElementById('view');
  if (me !== turn) return;
  const key = `${r.dir}/${r.name}/${r.params.ep || ''}`;
  if (key === shown && mod.update) { mod.update(r.params); emit('route:changed', r); return; }    // same view, another place in it
  if (cleanup) { try { cleanup(); } catch (e) { console.error(e); } cleanup = null; }
  view.replaceChildren(); view.dataset.view = r.name; view.className = ''; window.scrollTo(0, 0);
  shown = key;
  document.body.dataset.view = r.name;
  try {
    const done = await mod.render(view, r.params);
    if (me !== turn && done) done(); else cleanup = done || null;
  } catch (e) {
    console.error(e);
    view.replaceChildren(h('div.panel', { role: 'alert' }, h('h1', null, t('app.error_title')), h('p', null, t('app.error_text')),
      h('a.btn', { href: `#/${r.dir}/` }, t('app.home'))));
  }
  emit('route:changed', r);
}

async function boot() {
  const { loadJSON } = await import('./core.js');
  ctx.index = await loadJSON('data/index.json');
  const { store } = await import('./store.js');
  await store.ready;
  const shell = await import('./shell.js');
  await shell.init();
  window.addEventListener('hashchange', route);
  await route();
  import('./pwa.js').then(m => m.init()).catch(e => console.error(e));
  document.documentElement.dataset.ready = '1';          // the tests wait for this
}
boot();
