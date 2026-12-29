// The reader (W1): one episode in three modes that show the same blocks.
//   book   #/en/DY-1  .../p7 .../step-12 .../panel-5     the whole booklet, one page after the other
//   comic  .../comic-5                                    panel by panel
//   do     .../do-12                                      one step at a time, the page's safety lines always with it
import { h, t, ctx, episode, loadJSON, link, on, bytes } from './core.js';
import { hydrate } from './notes.js';
import { mountFinish } from './progress.js';
import { offlineButton } from './offline.js';
import { store } from './store.js';
import { draw as drawBlock, walk, plain, setPlace } from './reader-blocks.js';
import { comicView } from './reader-comic.js';
import { doView } from './reader-do.js';
import * as tts from './reader-voice.js';
import { keepAwake } from './timer.js';

let S = null;      // { root, ep, dir, data, mode, bound, offs, body }

export async function render(root, { ep, place, y }) {
  const e = episode(ep), dir = e && e.dir ? e.dir : ctx.dir;
  const data = await loadJSON(`data/${dir}/${ep}.json`);
  S = { root, ep, dir, data, file: e?.files.booklet.u, mode: '', offs: [], progress: await store.progress(ep) };
  setPlace({ ep, dir });
  document.title = `${data.title} · StemJourney`;
  const top = head(e);
  root.append(top, S.body = h('div.reader-body'));
  const ro = new ResizeObserver(() => root.style.setProperty('--head', top.offsetHeight + 'px'));     // the sticky head: other sizes count on it
  ro.observe(top); S.offs.push(() => ro.disconnect());
  root.style.setProperty('--head', top.offsetHeight + 'px');
  await show(place || '', y);
  S.offs.push(on('progress:changed', async x => { if (S && x.detail.ep === ep) { S.progress = await store.progress(ep); marks(); } }));
  S.offs.push(on('profile:changed', () => { const p = placeNow; S.mode = ''; show(p); }));
  if (!S.progress.startedAt) store.patchProgress(ep, { startedAt: Date.now() });
  return () => { close(); S.offs.forEach(f => f()); root.style.removeProperty('--head'); tts.stop(); document.title = 'StemJourney'; S = null; };
}
export const update = ({ place, y }) => show(place || '', y);

let placeNow = '';
async function show(place, y) {
  placeNow = place;
  const m = /^(comic|do)-(.+)$/.exec(place), mode = m ? m[1] : 'book';
  tts.stop();
  if (mode !== S.mode) {
    close();
    S.mode = mode;
    S.root.dataset.mode = document.body.dataset.reader = mode;
    S.body.replaceChildren();
    if (mode === 'book') await book();
    else if (mode === 'comic') S.view = comicView(S.body, S, m[2]);
    else S.view = await doView(S.body, S, m[2]);
    tabs();
  } else if (S.view) S.view.goTo(m[2]);
  if (mode === 'book') { if (y != null) back(y); else jump(place); }
  keepAwake(mode === 'do');
}
function close() {
  if (!S) return;
  S.watch?.disconnect(); S.watch = null;
  S.bound?.destroy(); S.bound = null;
  S.view?.destroy(); S.view = null;
  delete document.body.dataset.reader;
  keepAwake(false);
}

// ---------------------------------------------------------------- the head: back, title, the three modes, contents
const hasComic = d => d.sections.some(s => s.blocks.some(b => b.t === 'comic'));
function head(e) {
  const d = S.data, first = firstStep(d);
  return h('header.ep-head', null,
    h('div.ep-bar', null,
      h('a.back', { href: link(), 'aria-label': t('reader.home') }, '←'),
      h('p.ep-title', null, d.n ? h('span.ep-n', null, d.n) : null, h('b', { lang: d.lang }, d.title)),
      h('div.modes', { role: 'group', 'aria-label': t('reader.modes') },
        h('a', { 'data-mode': 'book', href: link(d.id) }, t('reader.mode_book')),
        hasComic(d) && h('a', { 'data-mode': 'comic', href: link(d.id, 'comic-start') }, t('reader.mode_comic')),
        first && h('a', { 'data-mode': 'do', href: link(d.id, 'do-start') }, t('reader.mode_do'))),
      h('div.ep-tools', null, tts.toggle(), offlineButton(d.id))),
    h('nav.toc', { 'aria-label': t('reader.contents') }, contents(d).map(c => h('a', { href: link(d.id, c.id), 'data-pages': c.pages.join(' '), lang: c.lang }, c.title))));
}
const firstStep = d => { for (const s of d.sections) for (const b of walk(s.blocks)) if (b.kind === 'steps') for (const i of b.items) if (i.key) return i.key; };

/** one entry for each run of pages that belong together */
function contents(d) {
  const out = [];
  for (const s of d.sections) {
    const c = { comic1: t('reader.story'), comic2: t('reader.story_end'), cover: t('reader.cover') }[s.role];
    const title = c || plain(s.title || '') || t('reader.page', { n: s.page }), last = out[out.length - 1];
    if (last && last.title === title) last.pages.push(s.page);
    else out.push({ id: s.id, title, pages: [s.page], lang: c ? null : d.lang });
  }
  return out;
}
function tabs() {
  S.root.querySelectorAll('.modes a').forEach(a => a.toggleAttribute('data-on', a.dataset.mode === S.mode) || a.removeAttribute('aria-current'));
  S.root.querySelector(`.modes a[data-mode=${S.mode}]`)?.setAttribute('aria-current', 'page');
}

// ---------------------------------------------------------------- the whole booklet
async function book() {
  const { data, ep, dir } = S, el = h('div.book', { lang: data.lang, 'data-ep': ep });
  const slotAt = data.sections.findLast(s => s.role === 'map' || s.role === 'result') || data.sections.at(-1);
  for (const s of data.sections) {
    const sec = h(`section.sheet.${s.role === 'cover' ? 'front' : s.role}`, { id: s.id, 'data-page': s.page, 'aria-label': t('reader.page', { n: s.page }) },
      h('span.page-no', { lang: ctx.lang }, t('reader.page', { n: s.page })), s.blocks.map(b => drawBlock(b, needs(s))));
    if (s.role === 'instructions' && s.blocks.some(b => b.kind === 'steps')) {
      const k = s.blocks.find(b => b.kind === 'steps').items.find(i => i.key)?.key;
      sec.querySelector('.grid.steps')?.before(h('p.do-link', { lang: ctx.lang }, h('a.btn.alt', { href: link(ep, `do-${k}`) }, t('reader.do_start'))));
    }
    if (s === data.sections.find(x => x.role === 'adult')) { const f = episode(ep)?.files; if (f) sec.append(h('p.print-file', { lang: ctx.lang }, [220, 180].map(mm => h('a', { href: f[`print${mm}`].u }, `${t('home.file_print', { mm })} (${bytes(f[`print${mm}`].b)})`)))); }
    if (s === slotAt) sec.append(h('div', { 'data-slot': 'finish', lang: ctx.lang }));
    el.append(sec);
  }
  el.append(h('section.sheet.free', { id: 'free', lang: ctx.lang }, h('h2', null, t('reader.free_title')), h('p', null, t('reader.free_text')),
    h('div.write', { 'data-nf': 'free.text', 'data-nk': 'lines', 'data-rows': 4 }),
    h('figure.fig', { 'data-fid': 'free.ink', 'data-name': 'free', 'data-ink': 'open', 'data-blank': '', style: '--w:182;--h:120;--mm:8' },
      h('div.fig-scroll', null, h('div.fig-stage', { style: 'aspect-ratio:182/120' })))),
    h('p.print-file', { lang: ctx.lang }, h('a', { href: episode(ep)?.files.booklet.u }, t('reader.print_file'))));
  S.body.append(el);
  S.bound = await hydrate(el, { ep, dir });
  if (!S || !el.isConnected) return;
  const slot = el.querySelector('[data-slot=finish]');
  if (slot) await mountFinish(slot, { ep, dir });
  marks(); watch(el);
}

/** on the pages that list what you need, the list can be ticked off */
const needs = s => s.role === 'adult' || s.role === 'cover' ? Object.assign(Object.create(S), { file: episode(S.ep)?.files.booklet.u, adult: s.role === 'adult' || !!S.data.card, cover: s.role === 'cover' }) : S;

function marks() {
  const steps = S?.progress.steps || {};
  S?.root.querySelectorAll('.step[data-step]').forEach(a => {
    const on_ = !!steps[a.dataset.step];
    a.classList.toggle('done', on_);
    const b = a.querySelector('.step-tick'); if (b) b.setAttribute('aria-pressed', on_);
  });
}

/** which page is on screen: marks the contents and remembers the place for "go on" */
function watch(el) {
  let timer;
  S.watch = new IntersectionObserver(es => {
    const v = es.filter(e => e.isIntersecting).map(e => e.target)[0];
    if (!v || !S) return;
    S.root.querySelectorAll('.toc a').forEach(a => {
      const here = a.dataset.pages.split(' ').includes(v.dataset.page);
      if (here && !a.hasAttribute('aria-current')) { a.setAttribute('aria-current', 'location'); const n = a.parentElement; n.scrollTo({ left: a.offsetLeft - n.clientWidth / 2 + a.clientWidth / 2, behavior: 'auto' }); }
      if (!here) a.removeAttribute('aria-current');
    });
    clearTimeout(timer);
    timer = setTimeout(() => S && v.dataset.page && S.progress.place !== v.id && store.patchProgress(S.ep, { place: v.id }), 900);
  }, { rootMargin: '-35% 0px -60% 0px' });
  el.querySelectorAll('.sheet').forEach(s => S.watch.observe(s));
}
/** Back returns to the very place that was left (app.js keeps it with the history entry) */
function back(y) { window.scrollTo(0, y); requestAnimationFrame(() => window.scrollTo(0, y)); }
function jump(place) {
  const e = place && document.getElementById(place);
  if (!place) return window.scrollTo(0, 0);
  if (!e) return;
  e.scrollIntoView({ block: 'start' });
  // pictures above load late, but their boxes have their size already: one more look is enough
  requestAnimationFrame(() => e.isConnected && e.scrollIntoView({ block: 'start' }));
  if (/^(step|panel)-/.test(place)) { e.classList.add('here'); setTimeout(() => e.classList.remove('here'), 1600); }
}
