// Blocks (SPEC.md §4) -> DOM. The only place that knows how a block looks.
import { h, t, ctx, link, say, emit } from './core.js';
import { store } from './store.js';
import { startTimer } from './timer.js';
import { hydrate } from './notes.js';
import letters from './letters.js';
import { icon as shellIcon } from './shell.js';

const icon = shellIcon;

const frag = s => { const d = document.createElement('template'); d.innerHTML = s; return d.content; };
export const plain = s => { const d = document.createElement('template'); d.innerHTML = s; return d.content.textContent; };
export function* walk(blocks) {
  for (const b of blocks) {
    yield b;
    if (b.blocks) yield* walk(b.blocks);
    for (const i of b.items || []) if (i && i.blocks) yield* walk(i.blocks);
  }
}

/** A picture is always shown whole, as wide as there is room. Its own size in the drawing decides how wide its words need
    it (--least); when there is less room it is "tiny": then its words stand under it as text, and a tap opens it large. */
const sizes = new ResizeObserver(es => { for (const e of es) { const f = e.target.closest('figure'); if (f && e.contentRect.width) f.classList.toggle('tiny', e.contentRect.width < (+f.dataset.least || 0) * .97); } });
const least = b => b.text || b.inside ? b.vb[2] / (b.mm || 6) * 16.2 : 0;

export function figure(b, cls = 'fig', { zoom = true } = {}) {
  const [x, y, w, hh] = b.vb;
  const stage = h('div.fig-stage', { style: `aspect-ratio:${w}/${hh}` }, b.blank ? null :
    h('img.fig-base', { src: b.src, alt: b.alt || '', lang: 'en', width: Math.round(w * 10), height: Math.round(hh * 10), loading: 'lazy', decoding: 'async', draggable: 'false' }));
  if (b.text) stage.append(frag(`<svg class="fig-text" viewBox="${b.vb.join(' ')}" xmlns="http://www.w3.org/2000/svg">${b.text}</svg>`)), near.observe(stage.lastElementChild);
  for (const k of b.ticks || []) stage.append(h('span', { 'data-nf': k.id, 'data-nk': 'tick',
    style: `left:${(k.x - x) / w * 100}%;top:${(k.y - y) / hh * 100}%;width:${k.w / w * 100}%;height:${k.h / hh * 100}%` }));
  const care = new Set(b.facts ? b.facts.map(f => f.s) : b.safe || []);
  const f = h(`figure.${cls}`, { id: b.id, 'data-fid': b.id, 'data-name': b.name, 'data-ink': b.draw || 'offer', 'data-blank': !!b.blank, 'data-least': Math.round(least(b)), style: `--w:${w};--h:${hh};--mm:${b.mm || 6}` },
    h('div.fig-scroll', null, stage), b.cap && h('figcaption', { html: b.cap }),
    // the words of the picture that nobody may miss, as text: the facts of a cover (the warning first), else its safety words
    b.facts && h('ul.fig-facts', null, b.facts.map(q => h(q.warn ? 'li.warn' : 'li', null, q.s))),
    b.safe && h('p.fig-safe', null, b.safe.map((q, i) => [i ? ' · ' : '', h('span', null, q)])),
    cls === 'fig' && b.said?.some(q => !care.has(q)) && !b.facts && h('p.fig-said', null, b.said.filter(q => !care.has(q)).join(' · ')),
    b.turned && h('p.fig-said.turned', null, b.turned),        // answers printed upside down stay upside down
    h('div.fig-foot', null, zoom && !b.blank && h('button.zoom-open', { type: 'button', lang: ctx.lang, 'aria-label': t('notes.bigger'), title: t('notes.bigger'), onclick: () => viewer(b) }, icon('large'))));
  if (b.blank) return f;
  sizes.observe(stage);
  if (b.ticks) stage.addEventListener('click', e => {        // boxes too small for a finger: they are ticked in the large view
    if (zoom && f.matches('.tiny') && !stage.closest('.drawing')) { e.stopPropagation(); e.preventDefault(); viewer(b); }
  }, true);
  if (zoom) stage.addEventListener('click', e => {
    if (e.target.closest('[data-nk],button,a') || stage.closest('.drawing') || f.closest('.choice .cell')?.tapped) return;      // drawing, or a card to tick
    viewer(b);
  });
  return f;
}

let where = null;
/** the adventure on the screen: { ep, dir } */
export const setPlace = x => { where = x; };
/** one picture on the whole screen: move it with a finger, make it larger with two fingers or the buttons */
export function viewer(b) {
  const [, , w, hh] = b.vb, least = w / (b.mm || 6) * 18;
  let k = Math.max(innerWidth - 24, least);
  const pic = figure({ ...b, id: undefined, draw: 'none' }, 'fig', { zoom: false }), stage = pic.querySelector('.fig-stage'), pane = h('div.viewer-pane', { tabindex: 0 }, stage);
  const size = v => { const cx = (pane.scrollLeft + pane.clientWidth / 2) / k, cy = (pane.scrollTop + pane.clientHeight / 2) / k; k = Math.max(innerWidth * .6, Math.min(w * 60, v)); stage.style.width = `${k}px`; pane.scrollTo(cx * k - pane.clientWidth / 2, cy * k - pane.clientHeight / 2); };
  const box = h('dialog.viewer', { lang: ctx.lang, 'aria-label': b.alt ? b.alt.slice(0, 120) : t('notes.bigger') }, pane,
    h('div.viewer-bar', null, h('button', { type: 'button', 'aria-label': t('notes.zoom_out'), onclick: () => size(k / 1.35) }, '−'),
      h('button', { type: 'button', 'aria-label': t('notes.zoom_in'), onclick: () => size(k * 1.35) }, '+'),
      h('button', { type: 'button', 'aria-label': t('reader.back'), onclick: () => box.close() }, '✕')));
  let two = 0, k0 = 0;
  const gap = e => Math.hypot(e.touches[0].clientX - e.touches[1].clientX, e.touches[0].clientY - e.touches[1].clientY);
  pane.addEventListener('touchstart', e => { if (e.touches.length === 2) { two = gap(e); k0 = k; } }, { passive: true });
  pane.addEventListener('touchmove', e => { if (e.touches.length === 2 && two) { e.preventDefault(); size(k0 * gap(e) / two); } }, { passive: false });
  let live = null;
  if (b.ticks && where) hydrate(pane, where).then(x => { live = x; });
  box.addEventListener('close', () => { live?.destroy(); box.remove(); });
  addEventListener('hashchange', () => box.open && box.close(), { once: true });
  document.body.append(box);
  stage.style.width = `${k}px`;
  box.showModal();
}

/** Android's letters are not the ones the drawings were measured with. letters.js knows how wide each word is in print:
    a word that comes out wider here is set to that width, so it stays off the edge and off its neighbour. Never wider. */
const near = new IntersectionObserver(es => { for (const e of es) if (e.isIntersecting) { near.unobserve(e.target); fit(e.target); } }, { rootMargin: '900px' });
export function fit(svg) {
  const jobs = [];
  for (const x of svg.querySelectorAll('text')) {
    if (x.querySelector('textPath')) continue;
    const spans = [...x.children].filter(c => c.tagName === 'tspan');
    for (const el of spans.some(c => c.hasAttribute('x')) ? spans : [x]) {
      const have = el.getComputedTextLength();
      let want = 0;
      for (const n of el.tagName === 'text' && spans.length ? x.childNodes : [el]) {
        const e = n.nodeType === 1 ? n : x, s = getComputedStyle(e), w = letters[Math.round((+s.fontWeight || 400) / 100) * 100] || letters[600];
        for (const c of n.textContent) want += (w[c] ?? 560) * parseFloat(s.fontSize) / 1000;
      }
      if (have > want * 1.004 + .02 && want) jobs.push([el, want]);
    }
  }
  const set = (el, n) => { el.setAttribute('textLength', n.toFixed(2)); el.setAttribute('lengthAdjust', 'spacingAndGlyphs'); };
  for (const [el, n] of jobs) set(el, n);
  // two words of one line that still touch: the left one gives way a little
  const row = [...svg.querySelectorAll('text')].filter(x => !x.children.length).map(x => ({ x, r: x.getBoundingClientRect() })).filter(q => q.r.width);
  for (const p of row) for (const q of row) {
    const gap = q.r.left - p.r.right, most = p.r.height * .16;
    if (p !== q && q.r.left > p.r.left && gap < most && gap > -p.r.width * .1 && Math.abs(q.r.top - p.r.top) < p.r.height * .3 && getComputedStyle(p.x).textAnchor === 'start') set(p.x, p.x.getComputedTextLength() * Math.max(.9, 1 - (most - gap) / p.r.width));
  }
}

/** a comic panel; in a bilingual edition the translated lines stand under it, as in the booklet */
export function panel(p, S, open = true) {
  const f = figure({ ...p, draw: 'offer' }, 'panel', { zoom: false });
  f.dataset.n = p.n;
  const tr = (p.lines || []).filter(l => l.t && l.k !== 'fx');
  if (p.lines?.length) {      // where a panel is shown whole but small (a wide one on a phone, any on a tiny screen) its words stand under it
    if (p.vb[2] > 100) f.classList.add('wide');
    f.append(h('div.gloss.said', { lang: 'en' }, p.lines.filter(l => l.k !== 'fx').map(l => h(l.who ? 'p.line' : 'p', null, l.who && h('b', null, `${l.who}: `), ctx.dir === 'en-us' && l.t || l.s))));
  }
  if (tr.length && ctx.dir !== 'en-us') f.append(h('div.gloss.tr', { lang: S.data.lang }, tr.map(l => h(l.who ? 'p.line' : 'p', null, l.who && h('b', null, `${l.who}: `), l.t))));
  if (open) f.querySelector('.fig-foot').prepend(h('a.panel-open', { href: link(S.ep, `comic-${p.n}`), 'aria-label': t('reader.panel_open', { n: p.n }), title: t('reader.panel_open', { n: p.n }), lang: ctx.lang }, icon('large')));
  return f;
}

/** the "Done" button of a step */
export function doneButton(i, S) {
  const flip = async () => {
    const pr = await store.progress(S.ep), steps = { ...pr.steps };
    if (steps[i.key]) delete steps[i.key]; else steps[i.key] = true;
    await store.patchProgress(S.ep, { steps });
    say(steps[i.key] ? t('reader.step_done_say', { n: i.step }) : t('reader.step_undone_say', { n: i.step }));
    if (steps[i.key]) emit('step:done', { ep: S.ep, key: i.key });
  };
  return h('button.step-tick', { type: 'button', lang: ctx.lang, 'data-step-tick': i.key, 'aria-pressed': !!S.progress.steps?.[i.key] + '', onclick: flip }, h('span.tick-box', { 'aria-hidden': 'true' }), t('reader.step_done'));
}
const stepTools = (i, S) => h('div.step-tools', { lang: ctx.lang }, doneButton(i, S), timers(i, S));
export const timers = (i, S) => (i.timers || []).map(x => h('button.step-timer', { type: 'button', onclick: () => startTimer(x.s, `${t('reader.timer_for', { n: i.step })} · ${S.data.title}`) }, '⏱ ', h('span', { lang: S.data.lang }, x.label)));
export function stepCard(i, S) {
  const need = Math.max(0, ...i.blocks.filter(b => b.t === 'fig').map(least));       // a wide drawing gets the room of two or more steps
  const a = h(need > 640 ? 'article.step.span3' : need > 290 ? 'article.step.span2' : 'article.step', { id: `step-${i.key}`, 'data-step': i.key }, (i.also || []).map(n => h('span', { id: `step-${n}` })), i.blocks.map(b => draw(b, S)), stepTools(i, S));
  if (S.progress.steps?.[i.key]) a.classList.add('done');
  return a;
}

/** "Needed: a · b · c": every thing can be ticked off when it lies on the table (the words and their order stay) */
function checklist(b, S) {
  const parts = b.html.split(' · ');
  if (parts.length < 3 || parts.some(p => (p.match(/<(b|a|i|span)\b/g) || []).length !== (p.match(/<\/(b|a|i|span)>/g) || []).length)) return null;
  const m = /^(<b>[^<]*<\/b>)([\s\S]*)$/.exec(parts[0]);
  if (!m) return null;
  parts[0] = m[2];
  const box = h('div.needs', { id: b.id }, h('p', { html: m[1] }));
  parts.forEach((p, k) => {
    const key = `${b.id}.${k}`, on_ = !!S.progress.parts?.[key];
    const i = h('input', { type: 'checkbox', checked: on_, onchange: async () => { const pr = await store.progress(S.ep), all = { ...pr.parts }; if (i.checked) all[key] = true; else delete all[key]; store.patchProgress(S.ep, { parts: all }); } });
    box.append(h('label.need', null, i, h('span.tick-box', { 'aria-hidden': 'true' }), h('span', { html: p.trim() }), k < parts.length - 1 && h('span.sr', null, ' · ')));
  });
  return box;
}

export function draw(b, S, inBox = false) {
  switch (b.t) {
    case 'head': return h(`h${b.level}`, { id: b.id, html: b.html });
    case 'text': return (!inBox && S.adult && checklist(b, S)) || h('p', { id: b.id, class: b.cls, html: b.html });
    case 'list': return h(b.ol ? 'ol' : 'ul', { id: b.id, start: b.ol }, b.items.map(i => h('li', { html: i })));
    case 'fig': {
      const f = figure(b);
      if (S.cover && b.name === 'cover') f.classList.add('front-art');
      if (b.size) f.append(h('p.true-size', { lang: ctx.lang }, t('reader.true_size'), ' ', h('a', { href: S.file }, t('reader.true_size_link'))));
      return f;
    }
    case 'comic': return h('div.comic', { id: b.id }, b.panels.map(p => panel(p, S)));
    case 'lines': return h('div.write', { id: b.id, 'data-nf': b.nf, 'data-nk': 'lines', 'data-rows': b.rows });
    case 'table': return table(b);
    case 'group': return h('div.group', { id: b.id }, b.blocks.map(x => draw(x, S, inBox)));
    case 'box': return box(b, S);
    case 'grid': if (b.kind === 'matrix') return h('div.grid.matrix', { id: b.id, style: `--cols:${b.cols}` }, b.items.map(i => h('div.cell', null, i.blocks.map(x => draw(x, S, inBox)))));
      if (b.kind === 'choice') return choice(b, S, inBox);
      return h(`div.grid.${b.kind}`, { id: b.id, style: `--n:${b.items.length}` }, b.items.map(i => i.key
      ? stepCard(i, S)
      : h('div.cell', { 'data-only': i.blocks.length === 1 ? i.blocks[0].t : null }, i.blocks.map(x => draw(x, S, inBox)))));
  }
  return h('p', null, JSON.stringify(b));
}

/** picture cards to choose from: a tap on the picture ticks its box, as the text asks */
function choice(b, S, inBox) {
  return h('div.grid.choice', { id: b.id, style: `--n:${b.items.length}` }, b.items.map(i => {
    const c = h('div.cell', null, i.blocks.map(x => draw(x, S, inBox))), boxes = () => c.querySelectorAll('[data-nk=check] button,[data-nk=check] [role=checkbox],[data-nk=check] input');
    if (c.querySelectorAll('[data-nk=check]').length === 1) { c.tapped = 1; c.querySelectorAll('.fig-stage').forEach(p => p.addEventListener('click', e => { if (!e.target.closest('button') && !c.querySelector('.drawing')) boxes()[0]?.click(); })); }
    return c;
  }));
}

/** a table; where it has no room it becomes one card for each row, with the column's name before every value */
const rooms = new ResizeObserver(es => { for (const e of es) stack(e.target.closest('.table-box')); });      // the table too: it grows when its places to write come in
function stack(box) {
  const tb = box.firstElementChild, w = String(box.clientWidth);
  if (!box.clientWidth) return;
  const over = () => tb.scrollWidth > box.clientWidth + 1 || tb.offsetWidth > box.clientWidth + 1;
  if (box.dataset.at !== w) { box.dataset.at = w; box.classList.remove('stack', 'tight'); }      // a new width: from the start
  // the table grows when its places to write come in (they may come late): it is looked at again each time
  if (box.matches('.stack')) return;
  if (over()) box.classList.add('tight');                                      // first closer together,
  if (box.matches('.tight') && over()) { box.classList.remove('tight'); box.classList.add('stack'); }      // then as cards
}
function table(b) {
  const top = b.rows[0].every(c => c.th) || b.rows[0].some(c => c.th) && !b.rows.slice(1).some(r => r[0]?.th && r.length === 1) ? b.rows[0] : null;
  const box = h('div.table-box', { id: b.id }, h('table', null, h('tbody', null, b.rows.map((r, n) => h(top && !n ? 'tr.top' : 'tr', null, r.map((c, k) =>
    h(c.th ? 'th' : 'td', { colspan: c.colspan, rowspan: c.rowspan }, top && n && k && top[k]?.h ? h('span.col', { 'aria-hidden': 'true', html: top[k].h }) : null, h('span.val', { html: c.h }), c.fig && figure(c.fig))))))));
  rooms.observe(box); rooms.observe(box.firstElementChild);
  return box;
}

function box(b, S) {
  const title = b.title && h('h3.box-title', { html: b.title });
  const el = h(`section.box.${b.kind}`, { id: b.id }, title);
  if (b.kind === 'upside') {         // printed upside down in the booklet: it tells what to expect
    const inner = h('div.turn', null, b.blocks.map(x => draw(x, S, true)));
    el.append(inner, h('button.turn-btn', { type: 'button', lang: ctx.lang, 'aria-pressed': 'false', onclick: e => e.currentTarget.setAttribute('aria-pressed', el.classList.toggle('up')) }, '↻ ', t('reader.turn')));
  } else el.append(...b.blocks.map(x => draw(x, S, true)));
  return el;
}
