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
  if (b.text) stage.append(frag(`<svg class="fig-text" viewBox="${b.vb.join(' ')}" xmlns="http://www.w3.org/2000/svg">${b.text}</svg>`));
  for (const k of b.ticks || []) stage.append(h('span', { 'data-nf': k.id, 'data-nk': 'tick',
    style: `left:${(k.x - x) / w * 100}%;top:${(k.y - y) / hh * 100}%;width:${k.w / w * 100}%;height:${k.h / hh * 100}%` }));
  return h(`figure.${cls}`, { id: b.id, 'data-fid': b.id, 'data-name': b.name, 'data-ink': b.draw || 'offer', 'data-blank': !!b.blank, style: `--w:${w};--h:${hh};--mm:${b.mm || 6}` },
    h('div.fig-scroll', { tabindex: w > 90 ? 0 : null }, stage), b.cap && h('figcaption', { html: b.cap }));
}

/** a comic panel; in a bilingual edition the translated lines stand under it, as in the booklet */
export function panel(p, S, open = true) {
  const f = figure({ ...p, draw: 'offer' }, 'panel');
  f.dataset.n = p.n;
  const tr = (p.lines || []).filter(l => l.t && l.k !== 'fx');
  if (p.vb[2] > 120 && p.lines?.length) {     // a panel over the whole width: on a phone it is shown whole, with its words under it
    f.classList.add('wide');
    f.append(h('div.gloss.said', { lang: 'en' }, p.lines.filter(l => l.k !== 'fx').map(l => h(l.who ? 'p.line' : 'p', null, l.who && h('b', null, `${l.who}: `), ctx.dir === 'en-us' && l.t || l.s))));
  }
  if (tr.length && ctx.dir !== 'en-us') f.append(h('div.gloss', { lang: S.data.lang }, tr.map(l => h(l.who ? 'p.line' : 'p', null, l.who && h('b', null, `${l.who}: `), l.t))));
  if (open) f.append(h('a.panel-open', { href: link(S.ep, `comic-${p.n}`), 'aria-label': t('reader.panel_open', { n: p.n }), lang: ctx.lang }, '⤢'));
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
  const a = h(big ? 'article.step.big' : 'article.step', { id: `step-${i.key}`, 'data-step': i.key }, (i.also || []).map(n => h('span', { id: `step-${n}` })), i.blocks.map(b => draw(b, S)), stepTools(i, S));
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
    case 'fig': return figure(S.cover && b.name === 'cover' ? { ...b, mm: 99 } : b);      // the letters on a cover are part of the drawing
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
