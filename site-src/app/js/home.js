// W3: the library. Where to go on, the adventures by place with their covers and state, the activity cards,
// the files for printing and the way to the map and the safety page.
import { h, ctx, loadJSON, t, on, link, episode, bytes } from './core.js';
import { store } from './store.js';
import { s, state, stateWord, suggest, lastPlace, seen } from './progress.js';
import { offlineButton } from './offline.js';

const FIRST = ['MA-2', 'OP-2', 'BI-1'];
const filters = { q: '', age: '', time: '', print: '', done: '' };     // kept while the app is open
const plain = x => String(x || '').normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
const session = e => (filters.age && e.session[filters.age]) || Math.min(...Object.values(e.session));
const num = n => new Intl.NumberFormat(ctx.lang, { maximumFractionDigits: 1 }).format(n);

export async function render(root) {
  let alive = true;
  const covers = new IntersectionObserver((list, obs) => list.forEach(x => {
    if (!x.isIntersecting) return;
    obs.unobserve(x.target);
    drawCover(x.target);
  }), { rootMargin: '300px' });

  async function drawCover(box) {
    const { ep, dir } = box.dataset;
    try {
      const data = await loadJSON(`data/${dir}/${ep}.json`);
      const find = list => { for (const b of list || []) { if (b.t === 'fig' && (b.name === 'cover' || b.name === 'hero')) return b; const x = find(b.blocks) || find((b.items || []).flatMap(i => i.blocks)); if (x) return x; } return null; };
      const f = find(data.sections[0]?.blocks);
      if (!f || !alive) return;
      const art = s('svg', { viewBox: f.vb.join(' '), 'aria-hidden': 'true', focusable: 'false' },
        s('image', { href: f.src, x: f.vb[0], y: f.vb[1], width: f.vb[2], height: f.vb[3] }));
      if (f.text) { const g = s('g'); g.innerHTML = f.text; art.append(g); }
      box.replaceChildren(art);
    } catch (e) { console.error(e); }
  }

  const fileLink = (label, f) => f && h('li', null, h('a.file', { href: f.u, rel: 'noopener' }, h('span', null, label), h('span.size', null, bytes(f.b))));

  function files(e) {
    return h('details.files', null, h('summary', null, t('home.files')),
      h('p', null, t('home.print_grown_up')),
      h('ul', null, fileLink(t('home.file_booklet'), e.files.booklet), fileLink(t('home.file_print', { mm: 220 }), e.files.print220), fileLink(t('home.file_print', { mm: 180 }), e.files.print180)));
  }

  function item(e, { card = false, dir = ctx.dir } = {}) {
    const href = `#/${dir}/${e.id}`, st = h('span.state-chip');
    const facts = [t('home.ages', { ages: e.bands.join(', ') }),
      t('home.minutes', { n: e.bands.map(b => e.session[b]).filter(Boolean).filter((v, i, a) => a.indexOf(v) === i).join(' / ') }),
      t('home.print_hours', { n: num(e.hours) })];
    const cover = h('a.cover', { href: e.ready ? href : e.files.booklet.u, tabindex: -1, 'aria-hidden': 'true', 'data-ep': e.id, 'data-dir': card ? 'en' : ctx.dir });
    cover.append(h('span.cover-n', null, card ? e.id : String(e.n)));
    if (e.ready) covers.observe(cover);
    const li = h('li.ep-card', { 'data-ep': e.id }, cover,
      h('div.ep-body', null,
        h('h3', null, e.ready ? h('a', { href }, card ? e.title : t('home.numbered', { n: e.n, title: e.title }))
          : h('a', { href: e.files.booklet.u }, t('home.pdf_only', { title: e.title }))),
        h('p.ep-q', null, e.q),
        card && h('p.ep-from', null, t('home.from', { title: episode(e.from)?.title || e.from })),
        h('ul.ep-facts', null, facts.map(f => h('li', null, f))),
        h('p.ep-state', null, st),
        h('div.ep-actions', null, e.ready && offlineButton(e.id), files(e))));
    li.entry = e; li.chip = st;
    return li;
  }

  // ---------------------------------------------------------------- the top
  const go = h('section.go-on', { 'aria-label': t('home.go_on') });
  const tally = h('p.tally');
  const install = h('div.install-slot');
  const first = h('section.first', { 'aria-labelledby': 'first-h' });
  const honest = h('p.honest', null, t('home.honest'), ' ', h('a', { href: link('safety') }, t('home.safety_first')));
  const quick = h('nav.quick', { 'aria-label': t('home.quick') },
    h('a.quick-link', { href: link('map') }, h('b', null, t('home.map')), h('span', null, t('home.map_sub'))),
    h('a.quick-link', { href: link('safety') }, h('b', null, t('home.safety')), h('span', null, t('home.safety_sub'))),
    h('a.quick-link', { href: '#home-print', onclick: ev => { ev.preventDefault(); const x = document.getElementById('home-print'); x.scrollIntoView(); x.focus({ preventScroll: true }); } },
      h('b', null, t('home.downloads')), h('span', null, t('home.downloads_sub'))));

  // ---------------------------------------------------------------- search and filters
  const select = (key, label, options) => h('label.filter', null, h('span', null, label),
    h('select', { onchange: ev => { filters[key] = ev.target.value; apply(); }, 'data-filter': key },
      options.map(([v, text]) => h('option', { value: v, selected: filters[key] === v }, text))));
  const search = h('input', { type: 'search', value: filters.q, placeholder: t('home.search_hint'), autocomplete: 'off', enterkeyhint: 'search',
    oninput: ev => { filters.q = ev.target.value; apply(); } });
  const finder = h('div.finder', { role: 'search' },
    h('label.filter.search', null, h('span', null, t('home.search')), search),
    select('age', t('home.f_age'), [['', t('home.any')], ['6-8', '6-8'], ['9-12', '9-12']]),
    select('time', t('home.f_time'), [['', t('home.any')], ...[30, 45, 60].map(n => [String(n), t('home.up_to_min', { n })])]),
    select('print', t('home.f_print'), [['', t('home.any')], ...[1, 2, 4].map(n => [String(n), t('home.up_to_h', { n })])]),
    select('done', t('home.f_state'), [['', t('home.any')], ...['new', 'started', 'done'].map(x => [x, stateWord(x)])]));
  const none = h('p.none', { hidden: true, role: 'status' }, t('home.nothing'));

  // ---------------------------------------------------------------- places and cards
  const places = Object.entries(ctx.ed.places).map(([arc, p]) => h('section.place', { 'data-arc': arc, 'aria-labelledby': 'place-' + arc },
    h('h2', { id: 'place-' + arc }, p.place), h('p.theme', null, p.theme),
    h('ul.ep-list', null, ctx.ed.episodes.filter(e => String(e.arc) === arc).map(e => item(e)))));
  const english = ctx.index.editions.en?.extras || [];
  const own = ctx.ed.extras.length ? ctx.ed.extras : english;
  const cards = own.length && h('section.place.cards', { 'aria-labelledby': 'cards-h' },
    h('h2', { id: 'cards-h' }, t('home.cards')), h('p.theme', null, t('home.cards_sub')),
    !ctx.dir.startsWith('en') && h('p.note', null, t('home.cards_english')),
    h('ul.ep-list', null, own.map(e => item(e, { card: true }))));
  const f = ctx.ed.files;
  const prints = h('section.print', { id: 'home-print', tabindex: -1, 'aria-labelledby': 'print-h' },
    h('h2', { id: 'print-h' }, t('home.downloads')), h('p.theme', null, t('home.print_note')),
    h('ul.file-list', null, fileLink(t('home.file_map'), f.map), fileLink(t('home.file_map2'), f.map2), fileLink(t('home.file_safety'), f.safety), fileLink(t('home.file_gauge'), f.fitgauge)),
    h('p', null, h('a', { href: `../${ctx.dir}/` }, t('home.family_site'))));

  root.append(h('div.home', null,
    h('header.home-head', null, h('h1', null, t('home.title')), tally),
    go, install, honest, quick, first, finder, none, places, cards, prints));

  // ---------------------------------------------------------------- what changes
  function apply() {
    let shown = 0;
    const q = plain(filters.q).trim();
    for (const sec of root.querySelectorAll('.place')) {
      let any = 0;
      for (const li of sec.querySelectorAll('.ep-card')) {
        const e = li.entry;
        const ok = (!q || plain(`${e.n || ''} ${e.id} ${e.title} ${e.q}`).includes(q))
          && (!filters.age || e.bands.includes(filters.age))
          && (!filters.time || session(e) <= +filters.time)
          && (!filters.print || e.hours <= +filters.print)
          && (!filters.done || li.dataset.state === filters.done);
        li.hidden = !ok;
        if (ok) any++;
      }
      sec.hidden = !any;
      shown += any;
    }
    none.hidden = !!shown;
    first.hidden = !first.childElementCount || Object.values(filters).some(Boolean);
  }

  let turn = 0;
  async function refresh() {
    const me = ++turn, all = await store.allProgress(), sn = seen();
    if (me !== turn || !alive) return;
    for (const li of root.querySelectorAll('.ep-card')) {
      const st = state(li.entry.id, all.get(li.entry.id), sn);
      li.dataset.state = li.chip.dataset.state = st;
      li.chip.textContent = (st === 'done' ? '✓ ' : st === 'started' ? '… ' : '') + stateWord(st);
    }
    const done = ctx.ed.episodes.filter(e => all.get(e.id)?.doneAt).length;
    tally.textContent = t('home.tally', { done, total: ctx.ed.episodes.length });
    const last = lastPlace(all), e = last ? episode(last.ep) : suggest(all);
    go.replaceChildren(...(e ? [
      h('p.go-kicker', null, last ? t('home.go_on') : done ? t('home.next') : t('home.start')),
      h('h2', null, e.title), h('p', null, e.q),
      h('a.btn.big', { href: last ? link(last.ep, last.place) : link(e.id), 'data-go': e.id }, last ? t('home.go_on_button') : t('home.open'))
    ] : [h('h2', null, t('home.all_done'))]));
    const fresh = !done && !last;
    if (!fresh) first.replaceChildren();
    else if (!first.childElementCount) first.replaceChildren(h('h2', { id: 'first-h' }, t('home.first')), h('p.theme', null, t('home.first_sub')),
      h('ul.first-list', null, FIRST.map(id => episode(id)).filter(Boolean).map(x => h('li', null, h('a.quick-link', { href: link(x.id) }, h('b', null, x.title), h('span', null, x.q))))));
    apply();
  }

  async function mountInstall() {
    try {
      const card = (await import('./pwa.js')).installCard?.();
      if (alive) install.replaceChildren(...(card ? [card] : []));
    } catch (e) { console.error(e); }
  }

  await refresh();
  mountInstall();
  const offs = [on('progress:changed', refresh), on('profile:changed', refresh), on('pwa:changed', mountInstall)];
  return () => { alive = false; covers.disconnect(); offs.forEach(x => x()); };
}
