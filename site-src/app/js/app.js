// Boot and router. Routes (SPEC.md §2): #/<dir>/ , /map[/<EP>] , /notes , /settings , /safety , /<EP>[/<place>]
import { ctx, useLanguage, pref, emit, t, h } from './core.js';

const VIEWS = { '': './home.js', map: './map.js', notes: './notebook.js', settings: './settings.js', safety: './safety.js' };
const EP = /^[A-Z]{2}[-+]\d$/;
let cleanup = null, shown = '', turn = 0, backTo = null, popped = false;
history.scrollRestoration = 'manual';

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
  // Back after a new language was chosen: the page before, in the language chosen
  const m = sessionStorage.getItem('sj.moved')?.split('>'), was = location.hash.split('/')[1];
  if (m && popped && was === m[0]) history.replaceState(history.state, '', location.hash.replace(`#/${m[0]}`, `#/${m[1]}`));
  popped = false;
  const me = ++turn, r = parse(), y = backTo;
  backTo = null;
  if (r.redirect) { location.replace(r.redirect); return; }
  if (r.dir !== ctx.dir || !ctx.ed) { await useLanguage(r.dir); pref.set('dir', r.dir); emit('language:changed', { dir: r.dir }); shown = ''; }
  r.params.y = y;
  const view = document.getElementById('view');
  let mod;
  try { mod = await import(r.file); } catch (e) { console.error(e); if (me === turn) sorry(view, r, e); return; }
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
    if (me === turn && y != null && r.name !== 'episode') window.scrollTo(0, y);
  } catch (e) {
    console.error(e);
    sorry(view, r, e);
  }
  emit('route:changed', r);
}

/** a page that is not kept on this device, or a broken connection: say so, and offer to try again */
function sorry(view, r, e) {
  shown = '';
  const away = r.name === 'episode' && (!navigator.onLine || e instanceof TypeError || /: 50\d/.test(e?.message));      // no network, or one that leads nowhere
  view.replaceChildren(h('div.panel', { role: 'alert' }, h('h1', null, t(away ? 'app.away_title' : 'app.error_title')), h('p', null, t(away ? 'app.away_text' : 'app.error_text')),
    h('p', null, h('button.btn', { type: 'button', onclick: () => location.reload() }, t('app.again')), ' ', h('a.btn.alt', { href: `#/${r.dir}/` }, t('app.home')))));
}

async function boot() {
  const { loadJSON } = await import('./core.js');
  ctx.index = await loadJSON('data/index.json');
  const { store } = await import('./store.js');
  await store.ready;
  const shell = await import('./shell.js');
  await shell.init();
  // Back brings the reader to the place that was left: every history entry carries how far its page was scrolled
  let still;
  const keep = () => { try { history.replaceState({ ...history.state, y: Math.round(scrollY) }, ''); } catch { /* too many in a row: the next one counts */ } };
  addEventListener('scroll', () => { clearTimeout(still); still = setTimeout(keep, 120); }, { passive: true });
  document.addEventListener('click', e => { if (e.target.closest?.('a[href^="#"]')) { clearTimeout(still); keep(); } }, true);
  addEventListener('popstate', e => { clearTimeout(still); backTo = e.state?.y ?? null; popped = !!e.state; });
  window.addEventListener('hashchange', route);
  await route();
  import('./pwa.js').then(m => m.init()).catch(e => console.error(e));
  document.documentElement.dataset.ready = '1';          // the tests wait for this
}
boot();
