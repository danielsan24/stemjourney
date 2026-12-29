// The reader (W1). First pass: one scrolling page per episode; panel and step modes come in stage 2.
import { h, t, ctx, episode, loadJSON, link } from './core.js';
import { hydrate } from './notes.js';
import { mountFinish } from './progress.js';
import { offlineButton } from './offline.js';

let current = null;
const frag = s => { const d = document.createElement('template'); d.innerHTML = s; return d.content; };

export function figure(b, cls = 'fig') {
  const [x, y, w, hh] = b.vb;
  const stage = h('div.fig-stage', { style: `aspect-ratio:${w}/${hh}` },
    h('img.fig-base', { src: b.src, alt: b.alt || '', width: Math.round(w * 10), height: Math.round(hh * 10), loading: 'lazy', decoding: 'async' }));
  if (b.text) stage.append(frag(`<svg class="fig-text" viewBox="${b.vb.join(' ')}" xmlns="http://www.w3.org/2000/svg">${b.text}</svg>`));
  for (const k of b.ticks || []) stage.append(h('span', { 'data-nf': k.id, 'data-nk': 'tick',
    style: `left:${(k.x - x) / w * 100}%;top:${(k.y - y) / hh * 100}%;width:${k.w / w * 100}%;height:${k.h / hh * 100}%` }));
  return h(`figure.${cls}`, { 'data-fid': b.id, 'data-name': b.name, 'data-ink': b.draw || 'offer', style: `--w:${w};--h:${hh};--mm:${b.mm || 6}` },
    h('div.fig-scroll', null, stage), b.cap && h('figcaption', { html: b.cap }));
}
function panel(p) {
  const f = figure({ ...p, draw: 'offer' }, 'panel');
  f.id = p.id; f.dataset.n = p.n;
  const tr = (p.lines || []).filter(l => l.t && l.k !== 'fx');
  if (tr.length) f.append(h('div.gloss', null, tr.map(l => h('p', null, l.who && h('b', null, `${l.who}: `), l.t))));
  return f;
}
function block(b) {
  switch (b.t) {
    case 'head': return h(`h${b.level === 1 ? 1 : b.level}`, { id: b.id, html: b.html });
    case 'text': return h('p', { id: b.id, class: b.cls, html: b.html });
    case 'list': return h(b.ol ? 'ol' : 'ul', { id: b.id, start: b.ol }, b.items.map(i => h('li', { html: i })));
    case 'fig': return figure(b);
    case 'comic': return h('div.comic', { id: b.id }, b.panels.map(panel));
    case 'lines': return h('div.write', { id: b.id, 'data-nf': b.nf, 'data-nk': 'lines', 'data-rows': b.rows });
    case 'table': return h('div.table-scroll', { id: b.id }, h('table', null, b.rows.map(r => h('tr', null, r.map(c => h(c.th ? 'th' : 'td', { html: c.h, colspan: c.colspan, rowspan: c.rowspan }))))));
    case 'group': return h('div.group', { id: b.id }, b.blocks.map(block));
    case 'box': return h(`section.box.${b.kind}`, { id: b.id }, b.title && h('h3.box-title', { html: b.title }), b.blocks.map(block));
    case 'grid': return h(`div.grid.${b.kind}`, { id: b.id, style: `--n:${b.items.length}` }, b.items.map(i => i.step
      ? h('article.step', { id: `step-${i.step}`, 'data-step': i.step }, i.blocks.map(block))
      : h('div.cell', null, i.blocks.map(block))));
  }
  return h('p', null, JSON.stringify(b));
}
export async function render(root, { ep, place }) {
  const e = episode(ep), dir = e && e.dir ? e.dir : ctx.dir, data = await loadJSON(`data/${dir}/${ep}.json`);
  current = { ep, data };
  root.append(h('header.ep-head', null, h('a.back', { href: link() }, t('reader.home')), h('span.ep-id', null, ep), offlineButton(ep)));
  const body = h('div.book', { lang: data.lang, 'data-ep': ep });
  for (const s of data.sections) {
    body.append(h(`section.sheet.${s.role}`, { id: s.id, 'data-page': s.page }, h('span.page-no', null, t('reader.page', { n: s.page })), s.blocks.map(block),
      s.role === 'map' || s.role === 'result' ? h('div', { 'data-slot': 'finish' }) : null));
  }
  root.append(body);
  const bound = await hydrate(body, { ep, dir });
  const slot = body.querySelector('[data-slot=finish]');
  if (slot) await mountFinish(slot, { ep, dir });
  if (place) update({ place });
  return () => { bound.destroy(); current = null; };
}
export function update({ place }) {
  const e = place && document.getElementById(place);
  if (e) e.scrollIntoView({ block: 'start' }); else window.scrollTo(0, 0);
}
