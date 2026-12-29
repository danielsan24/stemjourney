// Panel by panel: swipe, tap the arrows or press the arrow keys. A wide screen shows two panels side by side.
import { h, t, ctx, link } from './core.js';
import { panel } from './reader-blocks.js';
import * as tts from './reader-voice.js';
import { hydrate } from './notes.js';
import { store } from './store.js';

export function comicView(root, S, at) {
  const parts = ['comic1', 'comic2'].map(r => S.data.sections.filter(s => s.role === r).flatMap(s => s.blocks.filter(b => b.t === 'comic').flatMap(b => b.panels)));
  const list = parts.flat(), split = parts[0].length;            // one film: the first half, a card "what do you think?", the second half
  const n0 = +at || S.progress.panel || list[0].n;
  const rail = h('div.film', { tabindex: 0, 'aria-label': t('reader.mode_comic') }), count = h('span.film-count', { 'aria-live': 'polite' });
  const slides = [];
  let bound = null, turn = 0;
  const guess = S.data.sections.find(s => s.role === 'comic1' && s.blocks.some(b => b.t === 'box')), build1 = S.data.sections.find(s => s.role === 'instructions'), map = S.data.sections.find(s => s.role === 'map');
  const card = (key, title, ...links) => ({ ns: [key], el: h('div.slide.end', { lang: ctx.lang }, h('div.panel-end', null, h('h2', null, t(title)), h('p', null, links.filter(Boolean)))) });
  const middle = () => card('mid', 'reader.comic_end_1',
    guess && h('a.btn', { href: link(S.ep, guess.blocks.find(b => b.t === 'box').id) }, t('reader.comic_to_guess')), ' ',
    build1 && h('a.btn.alt', { href: link(S.ep, 'do-start') }, t('reader.comic_to_do')), ' ',
    h('button.btn.alt', { type: 'button', onclick: () => to(cur() + 1) }, t('reader.story_end'), ' ›'));

  function build() {
    const wide = innerWidth >= 900 && innerHeight >= 560;
    slides.length = 0;
    for (let i = 0; i < list.length;) {
      if (i === split && parts[1].length && split) slides.push(middle());
      const a = list[i], b = i + 1 === split ? null : list[i + 1], pair = wide && b && a.vb[2] < 120 && b.vb[2] < 120;
      const shown = (pair ? [a, b] : [a]).map(p => panel(p, S, false)), own = shown.map(f => f.querySelector('.gloss.tr'));
      const beside = wide && a.vb[2] < 120 && own.some(Boolean);
      const el = h(`div.slide${pair ? '.two' : ''}${beside ? '.beside' : ''}`, null, shown,
        beside && h('div.lines-col', null, own.map((g, j) => g && h('section', null, h('b.line-n', { 'aria-hidden': 'true' }, [a, b][j].n), g))));
      slides.push({ ns: pair ? [a.n, b.n] : [a.n], el });
      i += pair ? 2 : 1;
    }
    slides.push(card('end', 'reader.comic_end_2', map && h('a.btn', { href: link(S.ep, map.id) }, t('reader.comic_to_map'))));
    rail.replaceChildren(...slides.map(s => s.el));
    slides.forEach(s => s.el.addEventListener('scroll', () => more(s.el), { passive: true }));
    bound?.destroy(); bound = null;
    const me = ++turn;
    hydrate(rail, { ep: S.ep, dir: S.dir }).then(b => { if (me === turn) bound = b; else b.destroy(); });      // the pencils on the panels
  }
  const cur = () => Math.max(0, Math.min(slides.length - 1, Math.round(rail.scrollLeft / (rail.clientWidth || 1))));
  const to = (i, how = 'smooth') => rail.scrollTo({ left: Math.max(0, Math.min(slides.length - 1, i)) * rail.clientWidth, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : how });
  /** a slide taller than the screen fades out at its lower edge until it is scrolled to the end */
  const more = el => el.classList.toggle('more', el.scrollHeight - el.clientHeight - el.scrollTop > 6);
  function mark() {
    const s = slides[cur()], n = s.ns.at(-1), panelNo = Number.isInteger(n);
    slides.forEach(x => more(x.el));
    count.textContent = !panelNo ? '' : t('reader.panel_of', { n: s.ns.join('–'), all: list.at(-1).n });
    prev.disabled = cur() === 0; next.disabled = cur() === slides.length - 1;
    if (panelNo && location.hash !== link(S.ep, `comic-${s.ns[0]}`)) history.replaceState(history.state, '', link(S.ep, `comic-${s.ns[0]}`));
    if (panelNo && S.progress.panel !== s.ns[0]) { S.progress.panel = s.ns[0]; store.patchProgress(S.ep, { panel: s.ns[0] }); }
    if (panelNo) tts.follow(() => list.filter(p => s.ns.includes(p.n)).flatMap(p => (p.lines || []).filter(l => l.k !== 'fx')).map(l => ({ text: (l.t && ctx.dir !== 'en-us' ? l.t : l.t || l.s), lang: S.data.lang })));
  }
  const prev = h('button.film-btn', { type: 'button', 'aria-label': t('reader.prev'), onclick: () => to(cur() - 1) }, '‹');
  const next = h('button.film-btn', { type: 'button', 'aria-label': t('reader.next'), onclick: () => to(cur() + 1) }, '›');
  const keys = e => { if (e.target.closest('input,textarea,dialog')) return; if (e.key === 'ArrowRight' || e.key === ' ') { to(cur() + 1); e.preventDefault(); } else if (e.key === 'ArrowLeft') { to(cur() - 1); e.preventDefault(); } };
  let tick, size = innerWidth;
  rail.addEventListener('scroll', () => { clearTimeout(tick); tick = setTimeout(mark, 90); }, { passive: true });
  const again = () => { if (innerWidth === size) return; size = innerWidth; const n = slides[cur()].ns[0]; build(); goTo(n); };
  addEventListener('keydown', keys); addEventListener('resize', again);
  const goTo = v => { const n = v === 'start' ? S.progress.panel || list[0].n : v, i = slides.findIndex(s => s.ns.includes(+n) || s.ns.includes(n)); to(Math.max(0, i), 'auto'); mark(); };
  root.append(h('div.film-wrap', null, rail, h('div.film-bar', { lang: ctx.lang }, prev, count, next)));
  build();
  const api = { goTo, destroy() { removeEventListener('keydown', keys); removeEventListener('resize', again); clearTimeout(tick); turn++; bound?.destroy(); tts.follow(null); } };
  goTo(n0); mark();
  if (innerHeight < 500) rail.parentElement.scrollIntoView({ block: 'start' });      // a phone on its side: the film and its arrows fill the screen
  return api;
}
