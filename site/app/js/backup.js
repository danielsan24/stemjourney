// A copy of one child's notes as a file, and back again; and the notes on paper. The file never leaves the device by itself.
import { h, t, ctx } from './core.js';
import { store, COLOURS, AVATARS } from './store.js';
import { ask } from './ink.js';
import { nameOf } from './profiles.js';

const KIND = 'stemjourney-notes', MAX = 60e6;
const day = (d = new Date()) => { const z = n => String(n).padStart(2, '0'); return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}`; };
export const niceDate = at => new Intl.DateTimeFormat(ctx.lang, { dateStyle: 'long' }).format(new Date(at));

/** downloads stemjourney-<name>-<date>.json; resolves to the file name */
export async function exportProfile(pid = store.current().id) {
  const p = (await store.profiles()).find(x => x.id === pid), notes = await store.allNotes(pid);
  const progress = (await store.progressOf(pid)).map(({ ep, value, at }) => ({ ep, value, at }));
  const { id, name, colour, avatar, created } = p;
  const text = JSON.stringify({ kind: KIND, v: 1, at: Date.now(), profile: { id, name, colour, avatar, created }, notes, progress, prefs: store.prefsOf(pid) });
  const slug = nameOf(p).normalize('NFKD').replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-|-$/g, '').toLowerCase() || 'notes', file = `stemjourney-${slug}-${day()}.json`;
  const url = URL.createObjectURL(new Blob([text], { type: 'application/json' })), a = h('a', { href: url, download: file, hidden: true });
  document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 60000);
  await store.saveProfile({ id: pid, copied: Date.now() });
  return file;
}

/* ---- reading a file: only known fields of the right kind get in */
const num = (x, a = -1e4, b = 1e4) => typeof x === 'number' && x >= a && x <= b;
const col = c => typeof c === 'string' && /^#[0-9a-f]{6}$/i.test(c);
const isEp = x => typeof x === 'string' && /^[A-Z]{2}[-+]\d$/.test(x), isFid = x => typeof x === 'string' && /^[\w.-]{1,48}$/.test(x), isAt = x => num(x, 0, 1e14);
function cleanValue(v) {
  if (v === true || (typeof v === 'string' && v && v.length <= 20000)) return v;
  if (!v || typeof v !== 'object' || !num(v.w, 1, 2000) || !num(v.h, 1, 2000) || !Array.isArray(v.strokes) || !Array.isArray(v.fills)) return null;
  const strokes = v.strokes.filter(s => s && ['pen', 'marker', 'erase'].includes(s.t) && num(s.s, 0.01, 100) && (s.t === 'erase' || col(s.c)) && Array.isArray(s.p) && s.p.length >= 3 && s.p.length % 3 === 0 && s.p.every(x => num(x)))
    .map(s => ({ t: s.t, ...(s.t === 'erase' ? {} : { c: s.c }), s: s.s, p: s.p }));
  const fills = v.fills.filter(f => f && num(f.x) && num(f.y) && col(f.c)).map(f => ({ x: f.x, y: f.y, c: f.c, n: num(f.n, 0, 1e6) ? f.n : 0 }));
  return strokes.length || fills.length ? { v: 1, w: v.w, h: v.h, strokes, fills } : null;
}
function cleanProgress(v) {
  if (!v || typeof v !== 'object') return null;
  const flags = o => Object.fromEntries(Object.entries(o && typeof o === 'object' ? o : {}).filter(([k, x]) => /^[\w.-]{1,48}$/.test(k) && x === true));
  const out = { steps: flags(v.steps), parts: flags(v.parts) };
  for (const k of ['place', 'startedAt', 'doneAt', 'stamp', 'stars']) if (num(v[k], 0, 1e14) || typeof v[k] === 'boolean' || (typeof v[k] === 'string' && /^[\w.:#-]{1,48}$/.test(v[k]))) out[k] = v[k];
  return out;
}
/** `seen`: adventure -> when it was last open */
const cleanPrefs = p => p && p.seen && typeof p.seen === 'object' && !Array.isArray(p.seen) ? { seen: Object.fromEntries(Object.entries(p.seen).filter(([k, v]) => isEp(k) && v && isAt(v.at)).map(([k, v]) => [k, { at: v.at, place: typeof v.place === 'string' && /^[\w.-]{1,48}$/.test(v.place) ? v.place : '' }])) } : {};
export function parseBackup(text) {
  const d = JSON.parse(text);
  if (!d || d.kind !== KIND || d.v !== 1 || !d.profile || !Array.isArray(d.notes) || !Array.isArray(d.progress)) throw new Error('not a copy of notes');
  const p = d.profile;
  return { at: isAt(d.at) ? d.at : Date.now(),
    profile: { id: typeof p.id === 'string' && /^c\w{1,30}$/.test(p.id) ? p.id : '', name: typeof p.name === 'string' ? p.name.slice(0, 30) : '', colour: COLOURS.includes(p.colour) ? p.colour : COLOURS[0], avatar: AVATARS.includes(p.avatar) ? p.avatar : AVATARS[0], created: isAt(p.created) ? p.created : Date.now() },
    notes: d.notes.filter(n => n && isEp(n.ep) && isFid(n.fid) && isAt(n.at)).map(n => ({ ep: n.ep, fid: n.fid, at: n.at, value: cleanValue(n.value) })).filter(n => n.value != null),
    progress: d.progress.filter(n => n && isEp(n.ep) && isAt(n.at)).map(n => ({ ep: n.ep, at: n.at, value: cleanProgress(n.value) })).filter(n => n.value), prefs: cleanPrefs(d.prefs) };
}

/** reads a copy; asks where it goes and what to do where both have something else; resolves to the child or null */
export async function importFile(file) {
  let d;
  try { if (file.size > MAX) throw new Error('too big'); d = parseBackup(await file.text()); }
  catch (e) { console.warn('import:', e.message); await ask({ title: t('notes.bad_title'), text: t('notes.bad_text'), actions: [{ label: t('notes.ok') }] }); return null; }
  const kids = await store.profiles(), counts = new Map();
  for (const k of kids) counts.set(k.id, (await store.allNotes(k.id)).length);
  const same = kids.find(k => k.id === d.profile.id), blank = kids.find(k => !counts.get(k.id) && !k.name), name = nameOf(d.profile);
  let to = same ? same.id : blank ? blank.id : 'new';
  const opt = (id, text) => h('label.nt-choice', null, h('input', { type: 'radio', name: 'nt-to', checked: id === to, onchange: () => { to = id; } }), text);
  const body = h('div', { role: 'radiogroup' }, !same && opt('new', t('notes.in_new')), kids.map(k => opt(k.id, t('notes.in_to', { name: nameOf(k) }))));
  if (!await ask({ title: t('notes.in_title', { name }), text: t('notes.in_text', { n: d.notes.length, date: niceDate(d.at) }), body, actions: [{ label: t('notes.cancel'), value: false, kind: 'alt' }, { label: t('notes.in_go'), value: true }] })) return null;
  let notes = d.notes, progress = d.progress, kid;
  if (to === 'new') kid = await store.saveProfile({ ...d.profile, id: kids.some(k => k.id === d.profile.id) ? '' : d.profile.id });
  else {
    kid = kids.find(k => k.id === to);
    const mine = new Map((await store.allNotes(to)).map(n => [`${n.ep}|${n.fid}`, n])), other = n => { const m = mine.get(`${n.ep}|${n.fid}`); return m && JSON.stringify(m.value) !== JSON.stringify(n.value) ? m : null; };
    const clash = notes.filter(other); let newer = false;
    if (clash.length) {
      const a = await ask({ title: t('notes.clash_title'), text: t('notes.clash_text', { n: clash.length }), actions: [{ label: t('notes.cancel'), value: null, kind: 'alt' }, { label: t('notes.clash_mine'), value: 'mine', kind: 'alt' }, { label: t('notes.clash_new'), value: 'new' }] });
      if (!a) return null; newer = a === 'new';
    }
    notes = notes.filter(n => { const m = mine.get(`${n.ep}|${n.fid}`); return !m || (newer && other(n) && n.at > m.at); });
    // what is done stays done on both sides
    const old = new Map((await store.progressOf(to)).map(p => [p.ep, p]));
    progress = progress.map(p => { const o = old.get(p.ep); if (!o) return p; const [a, b] = o.at > p.at ? [p, o] : [o, p]; return { ep: p.ep, at: b.at, value: { ...a.value, ...b.value, steps: { ...a.value.steps, ...b.value.steps }, parts: { ...a.value.parts, ...b.value.parts } } }; });
    if (!kid.name && d.profile.name && !counts.get(to)) kid = await store.saveProfile({ ...d.profile, id: kid.id, created: kid.created });
  }
  const prefs = { ...d.prefs };
  if (prefs.seen) { const a = store.prefsOf(kid.id).seen || {}; for (const k in a) if (!(prefs.seen[k]?.at > a[k]?.at)) prefs.seen[k] = a[k]; }
  await store.importRecords(kid.id, notes, progress, prefs);
  await store.setCurrent(kid.id);
  await ask({ title: t('notes.in_done', { name: nameOf(kid) }), actions: [{ label: t('notes.ok') }] });
  return kid;
}
export function importButton() {
  const pick = h('input', { type: 'file', accept: '.json,application/json', hidden: true, 'aria-label': t('notes.open_copy') });
  pick.addEventListener('change', async () => { const f = pick.files[0]; if (f) await importFile(f); pick.value = ''; });
  return h('span', null, pick, h('button.nt-btn.alt', { type: 'button', onclick: () => pick.click() }, t('notes.open_copy')));
}

/** the notes of one adventure (or all) on paper or as a PDF, through the print window of the device */
export async function printNotes(ep) {
  const { sheet } = await import('./notebook.js');
  const page = h('div.nt-print', { lang: ctx.lang }, h('h1', null, t('notes.title', { name: nameOf(store.current()) })), h('p', null, t('notes.printed_on', { date: niceDate(Date.now()) })), await sheet(ep, true));
  document.body.append(page); document.documentElement.classList.add('nt-printing');
  await Promise.all([...page.querySelectorAll('img')].map(i => i.decode().catch(() => {})));
  await new Promise(r => setTimeout(r, 50));
  const end = () => { page.remove(); document.documentElement.classList.remove('nt-printing'); removeEventListener('afterprint', end); };
  addEventListener('afterprint', end);
  try { print(); } catch (e) { console.error(e); end(); }
}
