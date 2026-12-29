// W3: what is new, started or done; the "We did it!" block; the child's stamp; the way back to where reading stopped.
import { h, ctx, t, on, link, episode, say, pref } from './core.js';
import { store } from './store.js';

const pid = () => store.current()?.id || 'c1';
/** what this child opened, and when: { EP: {at, place} } (the store keeps no time of the last visit) */
export const seen = () => pref.get('seen.' + pid(), {});

on('route:changed', e => {
  const r = e.detail;
  if (r?.name !== 'episode' || !episode(r.params.ep)) return;
  const all = seen();
  all[r.params.ep] = { at: Date.now(), place: r.params.place || all[r.params.ep]?.place || '' };
  pref.set('seen.' + pid(), all);
});

export function state(ep, p, s = seen()) {
  if (p?.doneAt) return 'done';
  if (p?.startedAt || p?.place || Object.values(p?.steps || {}).some(Boolean) || s[ep]) return 'started';
  return 'new';
}
export const stateWord = st => t('progress.' + st);

/** the adventure to offer next: the one begun last and not finished, else the next after the last finished */
export function suggest(all, s = seen()) {
  const eps = ctx.ed.episodes;
  const when = e => s[e.id]?.at || all.get(e.id)?.startedAt || 0;
  const open = eps.filter(e => state(e.id, all.get(e.id), s) === 'started').sort((a, b) => new Date(when(b)) - new Date(when(a)));
  if (open[0]) return open[0];
  // else the one after the adventure finished last (the end card of that adventure names the same one), else the first not finished
  const todo = e => !all.get(e.id)?.doneAt, last = eps.filter(e => !todo(e)).sort((a, b) => all.get(b.id).doneAt - all.get(a.id).doneAt)[0];
  return (last && eps.slice(eps.indexOf(last) + 1).find(todo)) || eps.find(todo) || null;
}

/** where reading stopped, newest first: {ep, place} or null */
export function lastPlace(all) {
  const s = seen();
  const list = Object.keys(s).filter(ep => episode(ep) && !all.get(ep)?.doneAt).sort((a, b) => s[b].at - s[a].at);
  const ep = list[0] || [...all.keys()].find(k => episode(k) && state(k, all.get(k), s) === 'started');
  if (!ep) return null;
  const p = all.get(ep)?.place;
  return { ep, place: (typeof p === 'string' && p) || s[ep]?.place || '' };
}

export async function summary() {
  const all = await store.allProgress(), s = seen(), out = { done: 0, started: 0, total: ctx.ed.episodes.length };
  for (const e of ctx.ed.episodes) { const st = state(e.id, all.get(e.id), s); if (st !== 'new') out[st]++; }
  return out;
}

/** a small chip that follows the state of one adventure */
export function badge(ep) {
  const n = h('span.state-chip');
  let off, was = false;
  const draw = async () => {
    const st = state(ep, await store.progress(ep));
    n.dataset.state = st;
    n.textContent = (st === 'done' ? '✓ ' : st === 'started' ? '… ' : '') + stateWord(st);
  };
  off = on('progress:changed', e => {
    if (n.isConnected) was = true; else if (was) return off();
    if (e.detail.ep === ep) draw();
  });
  draw();
  return n;
}

const NS = 'http://www.w3.org/2000/svg';
export function s(tag, attrs, ...kids) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs || {})) if (v != null && v !== false) e.setAttribute(k, v);
  e.append(...kids.flat().filter(x => x != null && x !== false));
  return e;
}
export const shortDate = ms => new Intl.DateTimeFormat(ctx.lang, { day: 'numeric', month: 'short' }).format(new Date(ms));

/** the child's stamp, drawn in a box -16..16 */
export function stamp(doneAt) {
  const c = store.current()?.colour || '#2e8b57';
  return s('g', { class: 'stamp', fill: 'none', stroke: c, 'stroke-width': 1.3, 'stroke-linejoin': 'round' },
    s('circle', { r: 12.5, fill: '#fff', 'fill-opacity': 0.85, 'stroke-width': 1.8 }), s('circle', { r: 10, 'stroke-width': .6, 'stroke-dasharray': '1.6 1.2' }),
    s('path', { d: 'M-4.6,-2.2 L-1.4,1.2 L5,-5.6', 'stroke-width': 2.4, 'stroke-linecap': 'round' }),
    s('text', { y: 5.6, 'text-anchor': 'middle', 'font-size': 3.4, 'font-weight': 800, fill: '#1f2328', stroke: 'none' }, shortDate(doneAt)));
}

function celebrate(box) {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const bits = h('div.confetti', { 'aria-hidden': 'true' }, Array.from({ length: 36 }, (_, i) =>
    h('i', { style: `--x:${(i * 37) % 100}%;--d:${(i % 9) * 60}ms;--r:${(i * 67) % 360}deg;--c:var(--${['sun', 'coral', 'sky', 'leaf', 'plum'][i % 5]})` })));
  box.append(bits);
  setTimeout(() => bits.remove(), 2200);
}

/** the block at the end of a booklet */
export async function mountFinish(slot, { ep }) {
  const box = h('section.finish', { 'aria-label': t('progress.finish_label') });
  slot.append(box);
  const entry = episode(ep), isCard = !ctx.ed.episodes.some(e => e.id === ep);
  const next = () => {
    if (isCard) return null;
    const i = ctx.ed.episodes.findIndex(e => e.id === ep);
    return ctx.ed.episodes[i + 1] || null;
  };
  async function draw(party) {
    const p = await store.progress(ep), done = !!p.doneAt;
    box.classList.toggle('done', done);
    if (!done) {
      box.replaceChildren(h('h2', null, t('progress.question')),
        h('button.btn.big', { type: 'button', onclick: async () => {
          await store.patchProgress(ep, { doneAt: Date.now(), stamp: true });
          say(t('progress.saved'));
          await draw(true);
          box.querySelector('h2')?.focus({ preventScroll: true });
        } }, t('progress.did_it')));
      return;
    }
    const n = next();
    const stars = h('div.stars', { role: 'group', 'aria-label': t('progress.how') }, h('span', { 'aria-hidden': 'true' }, t('progress.how')), [1, 2, 3].map(k =>
      h('button.star', { type: 'button', 'aria-pressed': String((p.stars || 0) >= k), 'aria-label': t('progress.star_' + k),
        onclick: async () => { await store.patchProgress(ep, { stars: k }); await draw(); box.querySelectorAll('.star')[k - 1]?.focus(); } }, (p.stars || 0) >= k ? '★' : '☆')));
    box.replaceChildren(
      h('h2', { tabindex: -1 }, t('progress.we_did_it')),
      s('svg', { class: 'finish-stamp', viewBox: '-14 -14 28 28', width: 128, height: 128, role: 'img', 'aria-label': t('progress.done_on', { date: shortDate(p.doneAt) }) }, stamp(p.doneAt)),
      h('p', null, t('progress.done_on', { date: shortDate(p.doneAt) })),
      stars,
      h('div.finish-actions', null,
        !isCard && h('a.btn', { href: link('map', ep) }, t('progress.colour_trail')),
        n && h('a.btn.alt', { href: link(n.id) }, t('progress.next', { title: n.title })),
        isCard && entry?.from && h('a.btn', { href: link(entry.from) }, t('progress.back_to', { title: episode(entry.from)?.title || entry.from })),
        h('button.btn.alt', { type: 'button', onclick: async () => {
          await store.patchProgress(ep, { doneAt: null, stamp: null, stars: null });
          await draw();
          box.querySelector('button')?.focus();
        } }, t('progress.undo'))));
    if (party) celebrate(box);
  }
  await draw();
  let was = false;
  const off = on('progress:changed', e => {
    if (box.isConnected) was = true; else if (was) return off();
    if (e.detail.ep === ep && box.classList.contains('done') !== !!e.detail.done) store.progress(ep).then(p => { if (box.classList.contains('done') !== !!p.doneAt) draw(); });
  });
}
