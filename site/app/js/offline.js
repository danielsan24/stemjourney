// Keeping adventures on the device (W4). What to store is listed in data/<dir>/files.json; the store is the cache sj-books-v1 (see sw.js).
import { h, t, ctx, on, emit, pref, loadJSON, episode, bytes, say } from './core.js';
import { persist } from './pwa.js';

const BOOKS = 'sj-books-v1', ALL = '*';
const can = 'caches' in window;
const abs = p => new URL(p, document.baseURI).href.split('#')[0];
const home = (dir, ep) => (ep.includes('+') ? 'en' : dir);                       // activity cards exist in English only
const key = (dir, ep) => `${ep === ALL ? dir : home(dir, ep)}/${ep}`;
const jobs = new Map();                                                         // key -> {done, total, ctrl}
const failed = new Set();
const kept = dir => pref.get(`kept.${dir}`, []);                                // what the family asked to keep
const mark = (dir, ep, yes) => pref.set(`kept.${dir}`, yes ? [...new Set([...kept(dir), ep])] : kept(dir).filter(x => x !== ep));
const newer = new Map();                                                       // lists read again after an update of the app
const lists = dir => newer.get(dir) || loadJSON(`data/${dir}/files.json`);
const changed = dir => { have = null; emit('offline:changed', { dir }); };

let have = null;                                                                // Set of stored addresses, read once until something changes
const stored = () => (have ||= can ? caches.open(BOOKS).then(c => c.keys()).then(k => new Set(k.map(r => r.url))) : Promise.resolve(new Set()));

/** -> {episodes: {EP: 'full'|'part'|'none'}, left: {EP: bytes still to fetch, about}, base: bool, bytes: all, missing: bytes} ; includes the cards */
export async function status(dir) {
  const [own, en, has] = [await lists(dir), dir === 'en' ? null : await lists('en').catch(() => null), await stored()];
  const all = { ...own.episodes };
  if (en) for (const [k, v] of Object.entries(en.episodes)) if (k.includes('+')) all[k] = v;
  const out = { episodes: {}, left: {}, base: own.base.files.every(f => has.has(abs(f))), bytes: own.base.bytes, missing: 0 };
  for (const [ep, e] of Object.entries(all)) {
    const n = e.files.filter(f => has.has(abs(f))).length;
    out.episodes[ep] = n === e.files.length ? 'full' : has.has(abs(e.files[0])) || kept(home(dir, ep)).includes(ep) ? 'part' : 'none';
    out.left[ep] = Math.round(e.bytes * (1 - n / e.files.length));
    out.bytes += e.bytes; out.missing += out.left[ep];
  }
  return out;
}

const wait = ms => new Promise(r => setTimeout(r, ms));
async function get(path, signal) {
  for (let i = 0; ; i++) {
    try {
      const r = await fetch(abs(path), { signal, cache: path.startsWith('data/') ? 'no-cache' : 'default', headers: { 'x-sj-save': '1' } });
      if (r.status !== 200) throw new Error(`${path}: ${r.status}`);
      return new Response(await r.blob(), { headers: { 'content-type': r.headers.get('content-type') || '' } });      // whole, or not at all
    } catch (e) {
      if (signal?.aborted || i === 2) throw e;
      await wait(400 * 3 ** i);
    }
  }
}
const PICS_IN = /img\/[0-9a-f]+\.svg/g;
/** The texts are read first, to know every picture they name; the pictures are stored first: a text that is stored always has its pictures. */
async function fetchFiles(list, { signal, tick, fresh }) {
  const cache = await caches.open(BOOKS), has = await stored(), texts = new Map(), files = new Set(list);
  for (const f of list) {
    if (!f.startsWith('data/')) continue;
    const r = fresh || !has.has(abs(f)) ? await get(f, signal) : null;
    if (r) texts.set(f, r);
    if (!f.endsWith('/files.json')) for (const p of (await (r ? r.clone() : await cache.match(abs(f)))?.text())?.match(PICS_IN) || []) files.add(p);
  }
  const pics = [...files].filter(f => f.startsWith('img/') && !has.has(abs(f)));
  let i = 0, done = files.size - pics.length;
  tick(done, files.size);
  const worker = async () => { while (i < pics.length) { const f = pics[i++]; await cache.put(abs(f), await get(f, signal)); has.add(abs(f)); tick(++done, files.size); } };
  await Promise.all(Array.from({ length: 6 }, worker));
  for (const [f, r] of texts) { await cache.put(abs(f), r); has.add(abs(f)); }
}
let line = Promise.resolve();                                                   // one download after the other
const queue = fn => { const p = line.then(fn, fn); line = p.catch(() => {}); return p; };

async function job(k, dir, opts, work) {
  if (!can) throw new Error('no cache storage');
  if (jobs.has(k)) return jobs.get(k).promise;
  const ctrl = new AbortController(), j = { done: 0, total: 1, ctrl };
  opts.signal?.addEventListener('abort', () => ctrl.abort());
  jobs.set(k, j); failed.delete(k); paint();
  j.promise = queue(async () => {
    let lamp = null;
    try {
      ctrl.signal.throwIfAborted();
      if (!opts.quiet) { persist(); lamp = await navigator.wakeLock?.request('screen').catch(() => null); }
      await work((done, total) => { j.done = done; j.total = total; opts.onProgress?.(done, total); paint(); }, ctrl.signal);
    } catch (e) {
      if (!ctrl.signal.aborted) failed.add(k);
      throw ctrl.signal.aborted ? new DOMException('stopped', 'AbortError') : e;
    } finally { lamp?.release().catch(() => {}); jobs.delete(k); changed(dir); }
  });
  return j.promise;
}
/** keep one adventure (with the map and the safety page of the language) */
export function save(dir, ep, opts = {}) {
  const d = home(dir, ep);
  return job(key(dir, ep), d, opts, async (tick, signal) => {
    const own = await lists(d), e = own.episodes[ep];
    if (!e) throw new Error(`${ep}: not in the list`);
    if (!opts.quiet) mark(d, ep, true);
    const base = dir === d ? own.base : (await lists(dir)).base;
    await fetchFiles([`data/${d}/files.json`, ...base.files, ...e.files], { signal, tick, fresh: opts.fresh });
  });
}
/** keep every adventure of a language, and the activity cards */
export function saveAll(dir, opts = {}) {
  return job(key(dir, ALL), dir, opts, async (tick, signal) => {
    const own = await lists(dir), en = await lists('en');
    const eps = [...Object.entries(own.episodes).map(([k, v]) => [dir, k, v]), ...(dir === 'en' ? [] : Object.entries(en.episodes).filter(([k]) => k.includes('+')).map(([k, v]) => ['en', k, v]))];
    const total = eps.reduce((n, x) => n + x[2].files.length, own.base.files.length);
    let sum = 0;
    await fetchFiles([`data/${dir}/files.json`, 'data/en/files.json', ...own.base.files], { signal, tick: () => {} });
    sum += own.base.files.length;
    for (const [d, ep, e] of eps) {
      mark(d, ep, true);
      await fetchFiles(e.files, { signal, tick: (n, all) => tick(sum + n / all * e.files.length, total) });
      sum += e.files.length;
    }
  });
}
export const stop = (dir, ep = ALL) => jobs.get(key(dir, ep))?.ctrl.abort();
export const running = (dir, ep = ALL) => jobs.get(key(dir, ep)) || null;

/** take one adventure, or a whole language, off the device; pictures that another stored adventure uses stay. Notes are never touched. */
export async function remove(dir, ep) {
  if (!can) return;
  const cache = await caches.open(BOOKS);
  let eps = ep ? [ep] : [...new Set([...Object.keys((await lists(dir)).episodes), ...kept(dir)])];
  if (!ep && !ctx.index.langs.some(l => l.dir !== dir && kept(l.dir).some(x => !x.includes('+')))) eps = [...new Set([...eps, ...kept('en').filter(x => x.includes('+'))])];
  for (const e of eps) {
    const d = home(dir, e);
    await cache.delete(abs(`data/${d}/${e}.json`));
    mark(d, e, false); failed.delete(key(dir, e));
  }
  await prune(cache);
  changed(dir);
}
async function prune(cache) {
  const keys = await cache.keys(), used = new Set();
  for (const r of keys) if (/\/data\/.*\.json$/.test(r.url) && !r.url.endsWith('/files.json'))
    for (const p of (await (await cache.match(r)).text()).match(PICS_IN) || []) used.add(abs(p));
  const here = new Set(keys.map(r => r.url));
  for (const { dir } of ctx.index.langs) {                                      // and what the lists name for an adventure that stays
    if (!here.has(abs(`data/${dir}/files.json`))) continue;
    const l = await (await cache.match(abs(`data/${dir}/files.json`))).json();
    for (const e of [l.base, ...Object.values(l.episodes)]) if (here.has(abs(e.files[0]))) e.files.forEach(f => used.add(abs(f)));
  }
  await Promise.all(keys.filter(r => /\/img\/[^/]+$/.test(r.url) && !used.has(r.url)).map(r => cache.delete(r)));
}
/** -> {used, free, persisted} in bytes; used = everything of this address on the device */
export async function usage() {
  const e = await navigator.storage?.estimate?.().catch(() => null), persisted = await navigator.storage?.persisted?.().catch(() => false);
  return { used: e?.usage ?? 0, free: e ? Math.max(0, e.quota - e.usage) : null, persisted: !!persisted };
}

/** After the start, in the background: the map and safety page of this language are always there; what the family keeps is completed,
    and brought up to date when the app itself is new. */
export async function tend() {
  if (!can || !navigator.onLine) return;
  const version = (await caches.keys()).filter(k => k.startsWith('sj-core-')).sort().join();
  const isNew = pref.get('kept.version') !== version;
  if (isNew) {
    const cache = await caches.open(BOOKS);
    for (const dir of new Set([ctx.dir, 'en', ...ctx.index.langs.map(l => l.dir).filter(d => kept(d).length)])) {
      const r = await get(`data/${dir}/files.json`);
      newer.set(dir, r.clone().json());
      await cache.put(abs(`data/${dir}/files.json`), r);
    }
    changed(ctx.dir);
  }
  await basics();
  if (!isNew && navigator.connection?.saveData) return;
  for (const { dir } of ctx.index.langs) {
    if (!kept(dir).length) continue;
    const st = await status(dir);
    for (const ep of kept(dir)) if (st.episodes[ep] && (isNew || st.episodes[ep] !== 'full')) await save(dir, ep, { quiet: true, fresh: isNew });
  }
  if (isNew) { await queue(async () => prune(await caches.open(BOOKS))); changed(ctx.dir); }       // pictures of the old version go
  pref.set('kept.version', version);
}
async function basics() {
  const own = await lists(ctx.dir), has = await stored(), files = [`data/${ctx.dir}/files.json`, 'data/en/files.json', ...own.base.files];
  if (files.every(f => has.has(abs(f)))) return;
  await queue(() => fetchFiles(files, { tick: () => {} }));
  changed(ctx.dir);
}
if (can) {
  on('language:changed', () => { if (document.documentElement.dataset.ready && navigator.onLine) basics().catch(() => {}); });
  addEventListener('online', () => tend().catch(() => {}));
}

/* ---- the button on every adventure */
const pic = d => `<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`;
const PICS = { keep: pic('<path d="M12 3v12m-5-5 5 5 5-5M4 20h16"/>'), saving: pic('<path d="M7 7l10 10M17 7 7 17"/>'), kept: pic('<circle cx="12" cy="12" r="9"/><path d="m7.500 12.500 3 3 6-6.500"/>'), retry: pic('<path d="M19 12a7 7 0 1 1-2-5l2 2M19 4v5h-5"/>') };
const states = new Map();                                                       // dir -> status promise, for one round of painting
export function offlineButton(ep) {
  const dir = ctx.dir, b = h('button.offline', { type: 'button', 'data-ep': ep, 'data-dir': dir, 'data-state': 'wait', hidden: !can || episode(ep)?.ready === false });
  b.addEventListener('click', () => press(b));
  if (can) look(b);
  return b;
}
async function look(b) {
  const { ep, dir } = b.dataset, job1 = running(dir, ep);
  if (job1) { show(b, 'saving', { n: Math.floor(job1.done / job1.total * 100) }); return; }
  try {
    if (!states.has(dir)) { states.set(dir, status(dir)); states.get(dir).catch(() => states.delete(dir)); }
    const st = await states.get(dir);
    if (running(dir, ep)) return;
    if (!st.episodes[ep]) { b.hidden = true; return; }
    if (st.episodes[ep] === 'full') show(b, 'kept');
    else if (failed.has(key(dir, ep))) show(b, 'retry');
    else show(b, 'keep', { size: bytes(st.left[ep]) });
  } catch { show(b, 'keep', { size: '' }); b.disabled = !navigator.onLine; }
}
function show(b, state, v = {}) {
  if (state === 'saving') b.style.setProperty('--done', `${v.n}%`);
  const label = t(`offline.${state}`, v);
  if (b.dataset.state === state && b.dataset.label === label) return;
  const e = episode(b.dataset.ep);
  b.dataset.state = state; b.dataset.label = label; b.disabled = false; b.hidden = false;
  b.innerHTML = PICS[state];
  const at = v.size ? label.indexOf(v.size) : -1;       // the reader's narrow bar shows the picture and the size only
  if (at < 0) b.append(h('span.words', null, label.trim()));
  else b.append(h('span.words', null, label.slice(0, at)), h('span.mb', null, v.size), h('span.words', null, label.slice(at + v.size.length)));
  b.setAttribute('aria-label', state === 'saving' ? t('offline.saving_aria', { title: e?.title || '' }) : `${label.trim()}: ${e?.title || ''}`);
}
let frame = 0;
function paint() {
  if (frame) return;
  frame = requestAnimationFrame(() => { frame = 0; document.querySelectorAll('button.offline[data-ep]').forEach(look); });
}
on('offline:changed', () => { states.clear(); paint(); });

async function press(b) {
  const { ep, dir, state } = b.dataset, e = episode(ep), title = e?.title || ep;
  if (state === 'saving') { stop(dir, ep); return; }
  const { dialog, toast } = await import('./shell.js');
  if (state === 'kept') {
    if (await dialog({ title: t('offline.kept_title', { title }), body: t('offline.kept_text'), actions: [{ label: t('offline.remove_one'), value: 'remove', kind: 'alt' }, { label: t('shell.ok'), value: null }] }) === 'remove') {
      await remove(dir, ep); say(t('offline.removed', { title }));
    }
    return;
  }
  try { await save(dir, ep); toast(t('offline.saved', { title })); }
  catch (err) { if (err.name !== 'AbortError') toast(why(err)); }
}
/** the reason of a failed download in plain words */
export const why = err => t(err.name === 'QuotaExceededError' ? 'offline.no_space' : navigator.onLine ? 'offline.failed' : 'offline.no_net');
/** on mobile data or with data saving on: true when Chrome says so */
export const costly = () => !!(navigator.connection && (navigator.connection.saveData || navigator.connection.type === 'cellular'));
