// The places to write, tick and draw inside a page (SPEC.md §5.2). hydrate(root, {ep, dir}) fills every [data-nf] and gives
// every figure[data-ink] its drawing tool. The page keeps its own words; only the empty places are filled.
import { h, t, on } from './core.js';
import { store } from './store.js';
import { Ink, toolbar, studio, drawingSVG, icon, ask, tool, setTool } from './ink.js';

const HAND = '.hw';                        // handwriting of a field is kept beside its text: `<field id>.hw`
const frag = s => { const d = document.createElement('template'); d.innerHTML = s; return d.content; };
export const TICK = '<svg class="tickmark" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 13.5l5.5 5.5L21 5" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const FIELD = window.CSS && CSS.supports('field-sizing', 'content');
const squash = s => s.replace(/\s+/g, ' ').trim();

/** the words that belong to a place to write: the sentence before it, or the row and column of its table */
export function labelFor(span) {
  const td = span.closest('td,th');
  if (td) {
    const tr = td.parentElement, i = [...tr.children].indexOf(td), head = tr.closest('table').querySelector('tr');
    const row = squash(tr.children[0] === td ? '' : tr.children[0].textContent), col = head === tr ? '' : squash(head.children[i]?.textContent || '');
    if (row || col) return [row, col].filter(Boolean).join(', ');
  }
  const p = span.dataset.nk === 'lines' ? null : span.closest('p,li,td,th,h2,h3') || span.parentElement;
  let s = '';
  if (p) {
    const r = document.createRange(); r.selectNodeContents(p);
    if (span.dataset.nk === 'check') { r.setStartAfter(span); s = squash(r.toString()).slice(0, 80); if (s) return s; r.selectNodeContents(p); }
    r.setEndBefore(span); s = squash(r.toString());
  }
  if (!s) { let q = (p && p !== span.parentElement ? p : span).previousElementSibling; while (q && !squash(q.textContent)) q = q.previousElementSibling; if (q) s = squash(q.textContent); }
  return s.slice(-120);
}
function tickLabel(span) {
  const fig = span.closest('figure'), a = span.getBoundingClientRect(); let best = '', d = a.width * 5 + 60;
  for (const x of fig ? fig.querySelectorAll('.fig-text text') : []) {
    const b = x.getBoundingClientRect(), dx = Math.max(0, b.left - a.right, a.left - b.right), dy = Math.max(0, b.top - a.bottom, a.top - b.bottom), q = dx + dy * 2 + (b.right < a.left ? 40 : 0);
    if (q < d) { d = q; best = squash(x.textContent); }
  }
  return best || t('notes.tick_n', { n: [...(fig || document).querySelectorAll('[data-nk=tick]')].indexOf(span) + 1 });
}

/* ---- one page full of fields */
export async function hydrate(root, { ep }) {
  await store.loadEpisode(ep);
  const parts = new Map(), stop = [];
  const add = (fid, part) => { parts.has(fid) ? parts.get(fid).push(part) : parts.set(fid, [part]); };
  const env = { ep, add, stop, get: f => store.get(ep, f), set: (f, v, by) => store.set(ep, f, v, by) };
  root.querySelectorAll('[data-nf]').forEach(s => add(s.dataset.nf, field(s, env)));
  const seen = new IntersectionObserver(l => l.forEach(e => e.target.sjInk && e.target.sjInk.near(e.isIntersecting)), { rootMargin: '500px 200px' });
  root.querySelectorAll('figure[data-ink]:not([data-ink=none])').forEach(f => { const x = drawable(f, env); add(f.dataset.fid, x); seen.observe(f); });
  const refresh = async () => { await store.loadEpisode(ep); parts.forEach(l => l.forEach(p => p.refresh())); };
  stop.push(() => seen.disconnect(), on('profile:changed', refresh),
    on('note:changed', e => { const { ep: x, fid, by } = e.detail; if (x === ep) (parts.get(fid) || []).forEach(p => p !== by && p.refresh()); }));
  const warn = storageNotice(); if (warn) { root.prepend(warn); stop.push(() => { warn.stop(); warn.remove(); }); }
  typingBar(root, stop);
  return { destroy() { parts.forEach(l => l.forEach(p => p.destroy && p.destroy())); stop.forEach(f => f()); store.flush(); } };
}
/** a visible line when notes cannot be kept (no storage, or it is full) */
export function storageNotice() {
  const p = h('p.nt-warn', { role: 'alert', hidden: true });
  const draw = () => { p.hidden = store.persistent && !store.failed; p.textContent = p.hidden ? '' : t(store.persistent ? 'notes.full' : 'notes.no_store'); };
  p.stop = on('store:changed', draw); draw();
  return p;
}

/* ---- text, cells, ticks */
function field(s, env) {
  const fid = s.dataset.nf, kind = s.dataset.nk;
  s.classList.add('nf');
  if (kind === 'check' || kind === 'tick') return tick(s, fid, kind, env);
  if (kind === 'choice') return choose(s, fid, env);
  const label = labelFor(s) || t('notes.write_here'), lines = kind === 'lines', rows = +s.dataset.rows || 1;
  const me = {}, i = h('textarea', { rows: lines ? Math.max(2, rows) : 1, 'aria-label': label, autocomplete: 'off', autocapitalize: kind === 'cell' ? 'off' : 'sentences', enterkeyhint: lines ? null : 'next', spellcheck: 'false', placeholder: ' ' });
  const pic = h('button.nf-hand', { type: 'button', hidden: true, 'aria-label': t('notes.hand_edit', { what: label }) });
  if (lines) i.style.setProperty('--rows', rows);
  if (s.dataset.size === 'long') s.classList.add('long');
  const size = () => { if (!FIELD) { if (lines) { i.style.height = 'auto'; i.style.height = i.scrollHeight + 2 + 'px'; } else i.style.width = Math.min(30, Math.max(5, i.value.length + 2)) + 'ch'; } };
  i.addEventListener('input', () => { if (!lines && i.value.includes('\n')) i.value = i.value.replace(/\s*\n\s*/g, ' '); env.set(fid, i.value, me); size(); });
  i.addEventListener('keydown', e => { if (e.key === 'Enter' && !lines && !e.isComposing) { e.preventDefault(); step(i, 1); } });
  s.replaceChildren(i, pic);
  let pad = null;
  me.write = async () => {                 // write by hand: a strip of paper for a word, a ruled page for lines
    if (lines) { openPad(true); return; }
    const long = s.dataset.size === 'long', w = long ? 170 : kind === 'cell' ? 70 : 110, hh = long ? 60 : 36;
    const old = env.get(fid + HAND);
    await studio({ title: label, hint: label, w: old?.w || w, h: old?.h || hh, ruled: old ? old.h / Math.round(old.h / 18) : 18, bold: true, value: old, onchange: v => env.set(fid + HAND, v) });
    (pic.hidden ? i : pic).focus({ preventScroll: true });
  };
  const openPad = go => {
    const old = env.get(fid + HAND), narrow = innerWidth < 700;
    if (pad && old && (old.w !== pad.w || old.h !== pad.h)) { pad.destroy(); pad.fig.remove(); pad.refresh = () => {}; pad = null; }
    if (!pad) {                            // on a phone the paper is narrower and higher, so that words fit a finger
      const pw = old?.w || (narrow ? 90 : 182), ph = old?.h || Math.max(narrow ? 60 : 36, (rows + 1) * 12);
      const f = h('figure.fig.nf-pad', { 'data-fid': fid + HAND, 'data-ink': 'open', 'data-ruled': 12, 'data-blank': '', style: `--w:${pw};--h:${ph};--mm:9` });
      s.append(f); pad = drawable(f, env); f.sjInk.near(true); env.add(fid + HAND, pad);
      Object.assign(pad, { w: pw, h: ph, onstop: () => { const v = env.get(fid + HAND); f.hidden = !v; toHand.hidden = !!v; } });
    }
    pad.fig.hidden = false;
    if (go) { toHand.hidden = true; pad.start(); }
  };
  const toHand = lines && h('button.nt-btn.alt.nf-tohand', { type: 'button', onclick: () => openPad(true) }, icon('pen'), t('notes.by_hand'));
  if (lines) s.append(toHand);
  pic.addEventListener('click', () => me.write());
  i.sjField = me;
  let turn = 0;
  me.refresh = () => { const v = env.get(fid); i.value = typeof v === 'string' ? v : ''; size(); hand(); };
  const hand = async () => {
    const v = env.get(fid + HAND), n = ++turn;
    if (lines) { if (v) { openPad(false); toHand.hidden = true; } else if (pad) { if (!pad.busy()) pad.onstop(); } return; }
    const svg = v ? await drawingSVG(trim(v), '', 700) : null; if (n !== turn) return;
    pic.hidden = !svg; s.classList.toggle('has-hand', !!svg); pic.replaceChildren(...(svg ? [svg] : []));
    if (svg) pic.style.aspectRatio = svg.getAttribute('viewBox').split(' ').slice(2).join('/');
  };
  if (!lines) env.add(fid + HAND, { refresh: hand });
  me.refresh();
  return me;
}
/** cut the empty paper away on the right of a handwritten word */
function trim(v) {
  let a = v.w, b = 0; for (const s of v.strokes) for (let i = 0; i < s.p.length; i += 3) { a = Math.min(a, s.p[i]); b = Math.max(b, s.p[i]); }
  return b > a ? { ...v, w: Math.min(v.w, Math.max(b + 5, v.h)) } : v;
}
/** "yes / no": a tap draws a ring round the word, a second tap takes it away; the note is the word's place (1, 2, 3), so it
    is the same in every language */
function choose(s, fid, env) {
  const me = {}, words = s.textContent.split(' / '), bs = words.map((w, i) => h('button.nf-opt', { type: 'button', role: 'radio', onclick: () => { env.set(fid, env.get(fid) === i + 1 ? null : i + 1, me); me.refresh(); } }, w));
  s.setAttribute('role', 'radiogroup'); s.setAttribute('aria-label', labelFor(s) || words.join(' / '));
  s.replaceChildren(...bs.flatMap((b, i) => i ? [' / ', b] : [b]));
  me.refresh = () => bs.forEach((b, i) => b.setAttribute('aria-checked', String(env.get(fid) === i + 1)));
  me.refresh();
  return me;
}
function tick(s, fid, kind, env) {
  const me = {}, b = h('button.nf-tick', { type: 'button', role: 'checkbox', html: TICK });
  const toggle = () => { const v = !env.get(fid); env.set(fid, v, me); me.refresh(); };
  b.addEventListener('click', e => { e.stopPropagation(); toggle(); });
  if (kind === 'check') {                  // the words after the box belong to it: a tap on them ticks too
    const lab = h('span.nf-lab'); let n = s.nextSibling;
    while (n && !(n.nodeType === 1 && (n.matches('[data-nk=check],br') || n.querySelector('[data-nk=check]')))) { const q = n.nextSibling; lab.append(n); n = q; }
    if (squash(lab.textContent)) { s.after(lab); b.setAttribute('aria-label', squash(lab.textContent).slice(0, 80)); lab.addEventListener('click', e => { if (!e.target.closest('a,button,textarea,[data-nf]')) toggle(); }); }
    else { lab.replaceWith(...lab.childNodes); if (lab.childNodes.length) s.after(...lab.childNodes); b.setAttribute('aria-label', labelFor(s) || t('notes.tick_n', { n: 1 })); }
  } else b.addEventListener('focus', () => b.setAttribute('aria-label', tickLabel(s)), { once: true });
  if (kind === 'tick') b.setAttribute('aria-label', tickLabel(s));
  s.replaceChildren(b);
  me.refresh = () => b.setAttribute('aria-checked', !!env.get(fid));
  me.refresh();
  return me;
}

/* ---- the bar above the keyboard: write by hand, the place before, the next place */
const step = (from, d) => {
  const l = [...from.closest('.book, [data-ep], main, body').querySelectorAll('.nf textarea')].filter(x => x.offsetParent), n = l[l.indexOf(from) + d];
  n ? (n.focus({ preventScroll: true }), n.scrollIntoView({ block: 'center' })) : from.blur();
};
function typingBar(root, stop) {
  let now = null, away = 0;
  const b = (key, kids, fn, cls = '') => h(`button.nt-btn.alt${cls}`, { type: 'button', 'aria-label': t(key), onpointerdown: e => e.preventDefault(), onclick: fn }, kids);
  const bar = h('div.type-bar', { hidden: true, role: 'toolbar', 'aria-label': t('notes.typing') },
    b('notes.by_hand', [icon('pen'), h('span', null, t('notes.by_hand'))], () => { const x = now; x.blur(); x.sjField.write(); }, '.grow'),
    b('notes.before', '‹', () => step(now, -1)), b('notes.next', '›', () => step(now, 1)), b('notes.done', [icon('done')], () => now.blur()));
  const vv = window.visualViewport;
  const put = () => { if (!bar.hidden && vv) bar.style.bottom = Math.max(0, innerHeight - vv.offsetTop - vv.height) + 'px'; };
  const focus = e => {
    if (!e.target.sjField) return;
    clearTimeout(away); now = e.target; bar.hidden = false; put();
  };
  const blur = () => { away = setTimeout(() => { bar.hidden = true; }, 60); };
  root.addEventListener('focusin', focus); root.addEventListener('focusout', blur);
  vv && ['resize', 'scroll'].forEach(n => vv.addEventListener(n, put));
  document.body.append(bar);
  stop.push(() => { clearTimeout(away); bar.remove(); root.removeEventListener('focusin', focus); root.removeEventListener('focusout', blur); vv && ['resize', 'scroll'].forEach(n => vv.removeEventListener(n, put)); });
}

/* ---- pictures */
let active = null;                         // one picture at a time is in drawing mode
function hintFor(fig) {
  let q = fig.previousElementSibling;
  while (q && !(q.matches('p,h1,h2,h3,li') && squash(q.textContent))) q = q.previousElementSibling;
  const s = q ? squash(q.innerText || q.textContent) : ''; return s.length <= 200 && !q?.querySelector('[data-nf]') ? s : '';
}
/** picture and tools on the screen together, under the sticky head of the reader */
function fit(fig) {
  const r = fig.getBoundingClientRect(), x = document.elementFromPoint(r.left + r.width / 2, 4), bar = x && x.closest('header,[class*=head],[class*=bar]'), top = bar && !fig.contains(bar) ? Math.max(0, bar.getBoundingClientRect().bottom) : 0;
  scrollBy({ top: r.top - top - Math.max(6, (innerHeight - top - r.height) / 2), behavior: 'instant' });
}
function drawable(fig, env) {
  const fid = fig.dataset.fid, open = fig.dataset.ink === 'open';
  const num = n => parseFloat(fig.style.getPropertyValue(n)), w = num('--w') || 182, hh = num('--h') || 120;
  let stage = fig.querySelector('.fig-stage');
  if (!stage) { stage = h('div.fig-stage', { style: `aspect-ratio:${w}/${hh}` }); fig.prepend(h('div.fig-scroll', null, stage)); }
  if (fig.dataset.ruled) { stage.classList.add('ruled'); stage.style.setProperty('--rule', fig.dataset.ruled / hh * 100 + '%'); }
  if ('blank' in fig.dataset) stage.classList.add('blank');
  const base = stage.querySelector('.fig-base'), src = base ? base.getAttribute('src') : '';
  if (!open && (w < 30 || hh < 18)) { fig.dataset.ink = 'none'; return { refresh() {} }; }      // tiny signs: nothing to colour
  const me = { fig }; let ink = null, bar = null, btn = null, isNear = false;
  const val = () => { const v = env.get(fid); return v && typeof v === 'object' ? v : null; };
  const make = () => ink || (ink = new Ink(stage, { w, h: hh, src, value: val(), pen: open, bold: fid.endsWith(HAND), onchange: v => env.set(fid, v, me), onpen: () => { if (tool.t !== 'pen') setTool({ t: 'pen' }); start(true); },
    ongesture: e => { if (e) { fig.querySelector('.fig-scroll').scrollLeft -= e.dx; scrollBy(0, -e.dy); } } }));
  const drop = () => { if (ink && !ink.editing) { ink.destroy(); ink = null; } };
  const start = pen => {
    if (ink && ink.editing) return;
    const wide = stage.clientWidth >= 640 && innerWidth >= 900 && stage.clientHeight <= innerHeight - 240 && !fig.closest('.upside');
    if (!wide && !pen) { full(); return; }
    active && active(); active = stopIt;
    make().edit(true); if (!ink.g) ink.render();
    fig.classList.add('drawing');
    bar = toolbar(ink, { done: () => { stopIt(); btn && btn.focus({ preventScroll: true }); }, big: () => { stopIt(); full(); }, small: !wide });
    fig.append(bar);
    if (!pen) fit(fig);
  };
  const stopIt = () => { if (active === stopIt) active = null; if (!ink) return; ink.edit(false); bar && (bar.stop(), bar.remove()); bar = null; fig.classList.remove('drawing'); label(); me.onstop && me.onstop(); if (!open && !val()) drop(); };
  const full = async () => {
    const pad = fid.endsWith(HAND);
    await studio({ title: t('notes.draw'), hint: pad ? '' : hintFor(fig), w, h: hh, src, words: stage.querySelector('.fig-text'), ruled: fig.dataset.ruled, bold: pad, value: val(), onchange: v => env.set(fid, v) });
    label(); me.onstop && me.onstop(); btn && btn.focus({ preventScroll: true });
  };
  const label = () => { fig.classList.toggle('has-ink', !!val()); if (open && btn) btn.lastChild.textContent = t(val() ? 'notes.draw_more' : fid.endsWith(HAND) ? 'notes.by_hand' : 'notes.draw_here'); };
  if (open) { btn = h('button.nt-btn.ink-open', { type: 'button', onclick: () => start() }, icon('pen'), h('span')); fig.append(btn); }
  else {
    btn = h('button.ink-pen', { type: 'button', hidden: true, 'aria-label': t('notes.draw_on', { what: (base && base.alt || '').slice(0, 60) }), title: t('notes.draw'), onclick: e => { e.stopPropagation(); start(); } }, h('i', null, icon('pen')));
  }
  /** the small pencil stands outside the picture, under it on the right: it can hide neither words nor drawing */
  const corner = () => {
    const foot = fig.querySelector('.fig-foot');
    if (foot) { if (btn.parentElement !== foot) foot.append(btn); } else if (!btn.isConnected) fig.querySelector('.fig-scroll').after(btn);
    btn.dataset.at = 'under'; btn.hidden = !stage.getBoundingClientRect().width;
  };
  const ro = open ? null : new ResizeObserver(() => { if (isNear) corner(); });
  fig.sjInk = { near(yes) {               // drawings use memory only while they are near the screen
    isNear = yes; if (!yes) { drop(); return; }
    if (!open) corner(); if (open || val()) make(); label();
  } };
  if (ro) ro.observe(stage);
  me.start = () => start();
  me.busy = () => !!(ink && ink.editing);
  me.refresh = () => { if (ink) { ink.set(val()); if (!open && !val() && !ink.editing) drop(); } else if (isNear && val()) make(); label(); };
  me.destroy = () => { stopIt(); ro && ro.disconnect(); if (ink) { ink.destroy(); ink = null; } btn && btn.remove(); delete fig.sjInk; };
  label();
  return me;
}

/* ---- for the map and others */
/** a stand-alone drawing that is always ready to draw */
export async function inkField(root, { ep, fid, vb = [0, 0, 32, 32], src = '', round = false }) {
  await store.loadEpisode(ep);
  const [, , w, hh] = vb, me = {}, val = () => store.get(ep, fid) || null;
  const stage = h(`div.fig-stage${round ? '.round' : ''}`, { style: `aspect-ratio:${w}/${hh}` }, src && h('img.fig-base', { src, alt: '' }));
  const box = h('div.ink-field', null, stage); root.append(box);
  const ink = new Ink(stage, { w, h: hh, src, value: val(), onchange: v => store.set(ep, fid, v, me) });
  const bar = toolbar(ink); box.append(bar); ink.edit(true);
  const off = [on('note:changed', e => { const d = e.detail; if (d.ep === ep && d.fid === fid && d.by !== me) ink.set(val()); }),
    on('profile:changed', async () => { await store.loadEpisode(ep); ink.set(val()); })];
  return { destroy() { off.forEach(f => f()); bar.stop(); ink.destroy(); box.remove(); store.flush(); } };
}
/** the saved drawing as a picture, or null */
export async function inkImage(ep, fid) {
  await store.loadEpisode(ep);
  const v = store.get(ep, fid);
  return v && typeof v === 'object' ? drawingSVG(v, '', 400) : null;
}

/* ---- the same places as plain words, for the notebook and for paper */
/** block html with the answers in it; vals: Map fid -> value */
export function answered(html, vals) {
  const box = h('div'); box.append(frag(html)); let any = false;
  box.querySelectorAll('[data-nf]').forEach(s => {
    const f = s.dataset.nf, v = vals.get(f), hw = vals.get(f + HAND), kind = s.dataset.nk;
    if (kind === 'check' || kind === 'tick') { if (v) any = true; s.replaceWith(h(`span.ans-tick${v ? '.on' : ''}`, { role: 'img', 'aria-label': t(v ? 'notes.ticked' : 'notes.not_ticked'), html: v ? TICK : '' })); return; }
    if (kind === 'choice') { if (v) any = true; const w = s.textContent.split(' / '); s.replaceChildren(...w.flatMap((x, i) => [i ? ' / ' : '', v === i + 1 ? h('b.ans', null, x) : x])); return; }
    if (v || hw) any = true;
    const out = h('b.ans', null, v || (hw ? '' : '\u2009…\u2009'));
    if (!v && !hw) out.className = 'ans none';
    if (hw) { const p = h('span.ans-hand'); out.append(p); drawingSVG(trim(hw), '', 700).then(x => { p.style.aspectRatio = x.getAttribute('viewBox').split(' ').slice(2).join('/'); p.append(x); }); }
    s.replaceWith(out);
  });
  return any ? box : null;
}
export { HAND, ask };
