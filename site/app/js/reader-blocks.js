// Blocks (SPEC.md §4) -> DOM. The only place that knows how a block looks.
import { h, t, ctx, link, say, emit } from './core.js';
import { store } from './store.js';
import { startTimer } from './timer.js';

const frag = s => { const d = document.createElement('template'); d.innerHTML = s; return d.content; };
export const plain = s => { const d = document.createElement('template'); d.innerHTML = s; return d.content.textContent; };
export function* walk(blocks) {
  for (const b of blocks) {
    yield b;
    if (b.blocks) yield* walk(b.blocks);
    for (const i of b.items || []) if (i && i.blocks) yield* walk(i.blocks);
  }
}

export function figure(b, cls = 'fig') {
  const [x, y, w, hh] = b.vb;
  const stage = h('div.fig-stage', { style: `aspect-ratio:${w}/${hh}` }, b.blank ? null :
    h('img.fig-base', { src: b.src, alt: b.alt || '', lang: 'en', width: Math.round(w * 10), height: Math.round(hh * 10), loading: 'lazy', decoding: 'async', draggable: 'false' }));
  if (b.text) stage.append(frag(`<svg class="fig-text" viewBox="${b.vb.join(' ')}" xmlns="http://www.w3.org/2000/svg">${b.text}</svg>`)), near.observe(stage.lastElementChild);
  for (const k of b.ticks || []) stage.append(h('span', { 'data-nf': k.id, 'data-nk': 'tick',
    style: `left:${(k.x - x) / w * 100}%;top:${(k.y - y) / hh * 100}%;width:${k.w / w * 100}%;height:${k.h / hh * 100}%` }));
  return h(`figure.${cls}`, { id: b.id, 'data-fid': b.id, 'data-name': b.name, 'data-ink': b.draw || 'offer', 'data-blank': !!b.blank, style: `--w:${w};--h:${hh};--mm:${b.mm || 6}` },
    h('div.fig-scroll', { tabindex: w > 90 ? 0 : null }, stage), b.cap && h('figcaption', { html: b.cap }));
}

/** one picture on the whole screen: move it with a finger, make it larger with two fingers or the buttons */
export function viewer(b) {
  const [, , w, hh] = b.vb, least = w / (b.mm || 6) * 18;
  let k = Math.max(innerWidth - 24, least);
  const pic = figure({ ...b, id: undefined, ticks: null }), stage = pic.querySelector('.fig-stage'), pane = h('div.viewer-pane', { tabindex: 0 }, stage);
  const size = v => { const cx = (pane.scrollLeft + pane.clientWidth / 2) / k, cy = (pane.scrollTop + pane.clientHeight / 2) / k; k = Math.max(innerWidth * .6, Math.min(w * 60, v)); stage.style.width = `${k}px`; pane.scrollTo(cx * k - pane.clientWidth / 2, cy * k - pane.clientHeight / 2); };
  const box = h('dialog.viewer', { lang: ctx.lang, 'aria-label': b.alt ? b.alt.slice(0, 120) : t('notes.bigger') }, pane,
    h('div.viewer-bar', null, h('button', { type: 'button', 'aria-label': t('notes.zoom_out'), onclick: () => size(k / 1.35) }, '−'),
      h('button', { type: 'button', 'aria-label': t('notes.zoom_in'), onclick: () => size(k * 1.35) }, '+'),
      h('button', { type: 'button', 'aria-label': t('reader.back'), onclick: () => box.close() }, '✕')));
  let two = 0, k0 = 0;
  const gap = e => Math.hypot(e.touches[0].clientX - e.touches[1].clientX, e.touches[0].clientY - e.touches[1].clientY);
  pane.addEventListener('touchstart', e => { if (e.touches.length === 2) { two = gap(e); k0 = k; } }, { passive: true });
  pane.addEventListener('touchmove', e => { if (e.touches.length === 2 && two) { e.preventDefault(); size(k0 * gap(e) / two); } }, { passive: false });
  box.addEventListener('close', () => box.remove());
  addEventListener('hashchange', () => box.open && box.close(), { once: true });
  document.body.append(box);
  stage.style.width = `${k}px`;
  box.showModal();
}

/** Android's letters are not the ones the drawings were measured with: words that would cross the edge of their picture
    are set a little narrower (never smaller). Called when a picture comes near the screen. */
const near = new IntersectionObserver(es => { for (const e of es) if (e.isIntersecting) { near.unobserve(e.target); fit(e.target); } }, { rootMargin: '600px' });
function fit(svg) {
  const b = svg.getBoundingClientRect();
  if (!b.width) return;
  const jobs = [];
  for (const x of svg.querySelectorAll('text')) {
    if (x.querySelector('textPath')) continue;
    const lines = [...x.children].filter(c => c.tagName === 'tspan' && c.hasAttribute('x'));
    for (const el of lines.length ? lines : [x]) {
      const r = el.getBoundingClientRect();
      if (r.width < 4 || r.height > r.width * 1.5 || r.right <= b.left || r.left >= b.right) continue;       // upright words are left alone
      const over = Math.max(r.right - b.right, b.left - r.left) + 1.5;
      if (over <= 1.5 || over > r.width * .3) continue;
      const anchor = getComputedStyle(el).textAnchor, want = r.width - (anchor === 'middle' ? 2 : 1) * over;
      jobs.push([el, el.getComputedTextLength() * want / r.width]);
    }
  }
  for (const [el, n] of jobs) { el.setAttribute('textLength', n.toFixed(2)); el.setAttribute('lengthAdjust', 'spacingAndGlyphs'); }
}

/** a comic panel; in a bilingual edition the translated lines stand under it, as in the booklet */
export function panel(p, S, open = true) {
  const f = figure({ ...p, draw: 'offer' }, 'panel');
  f.dataset.n = p.n;
  const tr = (p.lines || []).filter(l => l.t && l.k !== 'fx');
  if (p.lines?.length) {      // where a panel is shown whole but small (a wide one on a phone, any on a tiny screen) its words stand under it
    if (p.vb[2] > 100) f.classList.add('wide');
    f.append(h('div.gloss.said', { lang: 'en' }, p.lines.filter(l => l.k !== 'fx').map(l => h(l.who ? 'p.line' : 'p', null, l.who && h('b', null, `${l.who}: `), ctx.dir === 'en-us' && l.t || l.s))));
  }
  if (tr.length && ctx.dir !== 'en-us') f.append(h('div.gloss.tr', { lang: S.data.lang }, tr.map(l => h(l.who ? 'p.line' : 'p', null, l.who && h('b', null, `${l.who}: `), l.t))));
  if (open) f.querySelector('.fig-stage').append(h('a.panel-open', { href: link(S.ep, `comic-${p.n}`), 'aria-label': t('reader.panel_open', { n: p.n }), lang: ctx.lang }, '⤢'));
  return f;
}

export function stepTools(i, S) {
  const flip = async () => {
    const pr = await store.progress(S.ep), steps = { ...pr.steps };
    if (steps[i.key]) delete steps[i.key]; else steps[i.key] = true;
    await store.patchProgress(S.ep, { steps });
    say(steps[i.key] ? t('reader.step_done_say', { n: i.step }) : t('reader.step_undone_say', { n: i.step }));
    if (steps[i.key]) emit('step:done', { ep: S.ep, key: i.key });
  };
  return h('div.step-tools', { lang: ctx.lang },
    h('button.step-tick', { type: 'button', 'aria-pressed': !!S.progress.steps?.[i.key] + '', onclick: flip }, h('span.tick-box', { 'aria-hidden': 'true' }), t('reader.step_done')),
    (i.timers || []).map(x => h('button.step-timer', { type: 'button', onclick: () => startTimer(x.s, t('reader.timer_for', { n: i.step })) }, '⏱ ', h('span', { lang: S.data.lang }, x.label))));
}
export function stepCard(i, S, big = false) {
  const a = h(big ? 'article.step.big' : 'article.step', { id: `step-${i.key}`, 'data-step': i.key }, (i.also || []).map(n => h('span', { id: `step-${n}` })), i.blocks.map(b => draw(b, S)), big ? null : stepTools(i, S));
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
    case 'fig': if (!(S.cover && b.name === 'cover')) return figure(b);
      { // the cover is shown whole; its small letters can be read in the whole-screen view
        const f = figure({ ...b, mm: 99 });
        if (b.text) f.querySelector('.fig-stage').append(h('button.zoom-open', { type: 'button', lang: ctx.lang, 'aria-label': t('notes.bigger'), onclick: () => viewer(b) }, '⤢'));
        return f;
      }
    case 'comic': return h('div.comic', { id: b.id }, b.panels.map(p => panel(p, S)));
    case 'lines': return h('div.write', { id: b.id, 'data-nf': b.nf, 'data-nk': 'lines', 'data-rows': b.rows });
    case 'table': return h('div.table-scroll', { id: b.id, tabindex: 0 }, h('table', null, h('tbody', null, b.rows.map(r => h('tr', null, r.map(c => h(c.th ? 'th' : 'td', { html: c.h, colspan: c.colspan, rowspan: c.rowspan }, c.fig && figure(c.fig))))))));
    case 'group': return h('div.group', { id: b.id }, b.blocks.map(x => draw(x, S, inBox)));
    case 'box': return box(b, S);
    case 'grid': if (b.kind === 'matrix') return h('div.table-scroll', { id: b.id, tabindex: 0 }, h('div.grid.matrix', { style: `--cols:${b.cols}` }, b.items.map(i => h('div.cell', null, i.blocks.map(x => draw(x, S, inBox))))));
      return h(`div.grid.${b.kind}`, { id: b.id, style: `--n:${b.items.length}` }, b.items.map(i => i.key
      ? stepCard(i, S)
      : h('div.cell', { 'data-only': i.blocks.length === 1 ? i.blocks[0].t : null }, i.blocks.map(x => draw(x, S, inBox)))));
  }
  return h('p', null, JSON.stringify(b));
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
