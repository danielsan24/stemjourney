// "My notebook": all notes and drawings of the child who is here, adventure by adventure, each with its question (SPEC.md §5.2).
import { h, t, on, ctx, link, loadJSON, episode, say } from './core.js';
import { store } from './store.js';
import { answered, storageNotice, HAND, TICK } from './notes.js';
import { drawingSVG } from './ink.js';
import { nameOf, avatar } from './profiles.js';
import { exportProfile, importButton, printNotes, niceDate } from './backup.js';

const frag = s => { const d = document.createElement('template'); d.innerHTML = s; return d.content; };
const isInk = v => v && typeof v === 'object';
const order = () => [...ctx.ed.episodes, ...ctx.ed.extras].map(e => e.id);

/** a picture with its words, ticks and the child's drawing on it */
async function picture(b, vals, ink) {
  const [x, y, w, hh] = b.vb, box = h('div.nb-pic', { style: `aspect-ratio:${w}/${hh};max-width:${Math.min(620, Math.round(w * 7))}px` }, b.src && h('img', { src: b.src, alt: b.alt || '', loading: 'lazy' }));
  if (ink) box.append(await drawingSVG(ink, b.src));
  if (b.text) box.append(frag(`<svg class="nb-words" viewBox="${b.vb.join(' ')}" xmlns="http://www.w3.org/2000/svg">${b.text}</svg>`));
  for (const k of b.ticks || []) if (vals.get(k.id)) box.append(h('span.nb-tick', { role: 'img', 'aria-label': t('notes.ticked'), html: TICK, style: `left:${(k.x - x) / w * 100}%;top:${(k.y - y) / hh * 100}%;width:${k.w / w * 100}%` }));
  return box;
}
async function pad(v, ruled) { return h('div.nb-pic.nb-paper', { style: `aspect-ratio:${v.w}/${v.h};max-width:${Math.min(620, Math.round(v.w * 5))}px${ruled ? `;--rule:${ruled / v.h * 100}%` : ''}`, ...(ruled ? { 'data-ruled': '' } : {}) }, await drawingSVG(v, '')); }

/** the answered blocks of one section */
async function answers(sec, vals, used) {
  const out = []; let words = null;        // the last words before a place to write: its question
  const see = html => { for (const m of html.matchAll(/data-nf="([^"]+)"/g)) { used.add(m[1]); used.add(m[1] + HAND); } };
  const has = html => { const d = h('div'); d.append(frag(html)); d.querySelectorAll('[data-nf]').forEach(e => e.remove()); return d.textContent.trim().length > 1; };
  const html = (s, tag = 'div') => { see(s); const a = answered(s, vals); if (!a) return null; const e = h(`${tag}.nb-text`); e.append(...a.childNodes); return e; };
  const lead = () => { if (words) { out.push(h('p.nb-q', { html: words.replace(/<span data-nf[^>]*><\/span>/g, '') })); words = null; } };
  const walk = async list => {
    for (const b of list || []) {
      if (b.t === 'text' || b.t === 'head') { const a = html(b.html); if (a) { if (!has(b.html)) lead(); out.push(a); words = null; } else if (has(b.html)) words = b.html; }
      else if (b.t === 'list') { for (const i of b.items) { const a = html(i); if (a) out.push(a); } }
      else if (b.t === 'table') {
        const all = b.rows.flat().map(c => c.h).join(' '); see(all);
        if (answered(all, vals)) { lead(); out.push(h('div.nb-table', null, h('table', null, b.rows.map(r => h('tr', null, r.map(c => { const e = h(c.th ? 'th' : 'td', { colspan: c.colspan, rowspan: c.rowspan }), a = answered(c.h, vals); a ? e.append(...a.childNodes) : e.append(frag(c.h)); return e; })))))); }
      } else if (b.t === 'lines') {
        used.add(b.nf); used.add(b.nf + HAND); const v = vals.get(b.nf), d = vals.get(b.nf + HAND);
        if (v || d) { lead(); if (v) out.push(h('p.ans.nb-long', null, v)); if (d) out.push(await pad(d, 12)); }
      } else if (b.t === 'fig') {
        used.add(b.id); (b.ticks || []).forEach(k => used.add(k.id)); const d = vals.get(b.id);
        if (isInk(d) || (b.ticks || []).some(k => vals.get(k.id))) { lead(); out.push(await picture(b, vals, isInk(d) ? d : null)); }
      } else if (b.t === 'comic') { for (const p of b.panels) { used.add(p.id); const d = vals.get(p.id); if (isInk(d)) out.push(await picture(p, vals, d)); } }
      else if (b.t === 'grid') { for (const i of b.items) await walk(i.blocks); }
      else if (b.blocks) await walk(b.blocks);
    }
  };
  await walk(sec.blocks);
  return out;
}
async function chapter(ep, vals, paper) {
  const e = episode(ep), used = new Set(), box = h('section.nb-ep', { id: `nb-${ep}`, 'aria-label': e ? e.title : ep });
  box.append(h('div.nb-head', null, h('h2', null, e && e.n ? `${e.n}. ${e.title}` : e ? e.title : ep), !paper && h('button.nt-btn.alt', { type: 'button', 'aria-label': t('notes.print_one'), onclick: () => printNotes(ep) }, t('notes.print'))));
  let data = null;
  try { data = await loadJSON(`data/${e && e.dir ? e.dir : ctx.dir}/${ep}.json`); } catch { box.append(h('p', null, t('notes.no_text'))); }
  const part = (title, place, kids) => box.append(h('article.nb-part', null, title && h('h3', { html: title }), kids, !paper && place && h('p.nb-go', null, h('a.nb-link', { href: link(ep, place) }, /^p\d+$/.test(place) ? t('notes.to_page', { n: place.slice(1) }) : t('notes.to_place')))));
  for (const s of data ? data.sections : []) { const a = await answers(s, vals, used); if (a.length) part(s.title || '', s.id, a); }
  const free = [], rest = [];
  for (const [f, v] of vals) {
    if (used.has(f)) continue;
    const el = isInk(v) ? await pad(v, f.endsWith(HAND) ? 12 : 0) : v === true ? h('p.nb-text', null, h('span.ans-tick.on', { role: 'img', 'aria-label': t('notes.ticked'), html: TICK })) : h('p.ans.nb-long', null, String(v));
    if (f === 'map.ink') { el.classList.add('nb-round'); part(t('notes.map_picture'), '', [el, !paper && h('p.nb-go', null, h('a.nb-link', { href: link('map', ep) }, t('notes.to_place')))]); } else (f.startsWith('free.') ? free : rest).push(el);
  }
  if (free.length) part(t('notes.my_page'), 'free.text', free);
  if (rest.length) part(t('notes.other'), '', rest);
  return box;
}
async function grouped() {
  const by = new Map();
  for (const n of await store.allNotes()) { if (!by.has(n.ep)) by.set(n.ep, new Map()); by.get(n.ep).set(n.fid, n.value); }
  const o = order(); return [...by].sort((a, b) => (o.indexOf(a[0]) + 1 || 999) - (o.indexOf(b[0]) + 1 || 999));
}
/** the notes of one adventure, or of all, as one block (paper: without buttons and links) */
export async function sheet(ep, paper) {
  const box = h('div.nb-sheet');
  for (const [id, vals] of await grouped()) if (!ep || id === ep) box.append(await chapter(id, vals, paper));
  if (paper) box.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
  return box;
}

export async function render(root) {
  let turn = 0;
  const draw = async () => {
    const me = ++turn, p = store.current(), notes = await grouped(), kids = [], msg = h('p.nt-msg', { role: 'status' });
    const copied = h('span', null, p.copied ? t('notes.copy_last', { date: niceDate(p.copied) }) : t('notes.copy_never'));
    const save = h('button.nt-btn.alt', { type: 'button', onclick: async () => { const file = await exportProfile(); say(t('notes.copy_saved', { file })); const m = root.querySelector('.nt-msg'); if (m) m.textContent = t('notes.copy_saved', { file }); } }, t('notes.save_copy'));
    kids.push(h('header.nb-top', null, avatar(p, 56), h('div', null, h('h1', null, t('notes.title', { name: nameOf(p) })), h('p', null, t('notes.intro')))));
    if (notes.length) {
      kids.push(h('div.nt-row', null, h('button.nt-btn', { type: 'button', onclick: () => printNotes() }, t('notes.print_all')), save, importButton()));
      if (notes.length > 1) kids.push(h('nav.nb-toc', { 'aria-label': t('notes.contents') }, notes.map(([ep]) => h('button.nt-btn.alt', { type: 'button', onclick: () => root.querySelector(`[id="nb-${ep}"]`).scrollIntoView({ block: 'start' }) }, episode(ep)?.title || ep))));
    } else kids.push(h('div.nb-empty', null, h('h2', null, t('notes.none_title')), h('p', null, t('notes.none')), h('div.nt-row', null, h('a.nt-btn', { href: link() }, t('notes.to_adventures')), importButton())));
    kids.push(msg, h('p.nt-small', null, t('notes.copy_note'), ' ', copied));
    const chapters = [];
    for (const [ep, vals] of notes) { chapters.push(await chapter(ep, vals)); if (me !== turn) return; }
    const warn = storageNotice(), old = root.querySelector('.nt-msg')?.textContent; if (old) msg.textContent = old;
    root.replaceChildren(h('div.nb', null, warn, kids, chapters));
  };
  await draw();
  const off = on('profile:changed', draw);
  return () => { turn++; off(); };
}
