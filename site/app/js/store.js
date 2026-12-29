// What a child writes, draws and has done: IndexedDB on this device only (SPEC.md §5.2). Nothing here ever uses the network.
import { emit, pref } from './core.js';

const DB = 'stemjourney', STORES = ['profiles', 'notes', 'progress', 'kv'];
export const COLOURS = ['#2f6fb0', '#2e8b57', '#b07d00', '#d4553a', '#7a4fa3', '#59636e'];
export const AVATARS = ['coil', 'rocket', 'star', 'leaf', 'fish', 'moon', 'boat', 'bulb'];

let db = null, current = null, persistAsked = false, timer = 0, writing = Promise.resolve();
const mem = { profiles: new Map(), notes: new Map(), progress: new Map(), kv: new Map() };   // used when there is no IndexedDB
let cache = new Map();                    // `ep|fid` -> value, the loaded episodes of the current child
let loaded = new Map();                   // ep -> promise
let prog = new Map();                     // ep -> progress of the current child
const pending = new Map();                // `pid|ep|fid` -> record, or null for "delete"

export const newId = () => 'c' + Array.from(crypto.getRandomValues(new Uint8Array(9)), b => b.toString(36).padStart(2, '0')).join('').slice(0, 14);
const wrap = r => new Promise((ok, no) => { r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); });

function open() {
  return new Promise((ok, no) => {
    const r = indexedDB.open(DB, 1);
    r.onupgradeneeded = () => {
      const d = r.result;
      d.createObjectStore('profiles', { keyPath: 'id' });
      d.createObjectStore('notes').createIndex('pid', 'pid');
      d.createObjectStore('progress').createIndex('pid', 'pid');
      d.createObjectStore('kv');
    };
    r.onsuccess = () => { r.result.onversionchange = () => r.result.close(); ok(r.result); };
    r.onerror = () => no(r.error);
    r.onblocked = () => no(new Error('blocked'));
  });
}
const all = (s, pid) => db
  ? wrap(pid ? db.transaction(s).objectStore(s).index('pid').getAll(pid) : db.transaction(s).objectStore(s).getAll())
  : Promise.resolve([...mem[s].values()].filter(v => !pid || v.pid === pid));
const kvGet = k => db ? wrap(db.transaction('kv').objectStore('kv').get(k)) : Promise.resolve(mem.kv.get(k));

/** ops: [[store, key, value | null]] in one transaction; key is ignored for profiles that are written */
function write(ops) {
  if (!ops.length) return Promise.resolve();
  if (!db) { for (const [s, k, v] of ops) v == null ? mem[s].delete(k) : mem[s].set(k, v); return Promise.resolve(); }
  return new Promise((ok, no) => {
    const tx = db.transaction([...new Set(ops.map(o => o[0]))], 'readwrite');
    for (const [s, k, v] of ops) { const o = tx.objectStore(s); v == null ? o.delete(k) : s === 'profiles' ? o.put(v) : o.put(v, k); }
    tx.oncomplete = ok; tx.onerror = tx.onabort = () => no(tx.error);
  });
}
const queue = fn => (writing = writing.then(fn, fn));

async function start() {
  try {
    if (!('indexedDB' in self)) throw new Error('no IndexedDB');
    db = await open();
  } catch (e) { console.warn('notes: no lasting storage', e); db = null; store.persistent = false; }
  let list = await all('profiles');
  if (!list.length) {
    const first = { id: newId(), name: '', colour: COLOURS[0], avatar: AVATARS[0], created: Date.now() };
    await write([['profiles', first.id, first], ['kv', 'current', first.id]]);
    list = [first];
  }
  const id = await kvGet('current');
  current = list.find(p => p.id === id) || list.sort((a, b) => a.created - b.created)[0];
  await unpark(list);
  await loadProgress();
  const leave = () => { park(); store.flush(); };
  addEventListener('pagehide', leave);
  document.addEventListener('visibilitychange', () => { if (document.hidden) leave(); });
}
/** a page that closes may not finish its last write: what is still waiting also goes to localStorage, and in at the next start */
const PARK = 'sj.waiting';
function park() {
  if (!pending.size || !db) return;
  try { localStorage.setItem(PARK, JSON.stringify([...pending].map(([k, r]) => [k, r, Date.now()]))); } catch { /* full: the database write is still on its way */ }
}
async function unpark(list) {
  let l = null; try { l = JSON.parse(localStorage.getItem(PARK)); } catch { /* none */ }
  if (!l || !db) return;
  try {
    const have = new Map((await all('notes')).map(r => [`${r.pid}|${r.ep}|${r.fid}`, r.at]));
    await write(l.filter(([k, , at]) => list.some(p => k.startsWith(p.id + '|')) && !(have.get(k) > at)).map(([k, r]) => ['notes', k, r]));
    localStorage.removeItem(PARK);
  } catch (e) { console.warn('notes: last words not read', e); }
}
async function loadProgress() { prog = new Map((await all('progress', current.id)).map(r => [r.ep, r.value])); }
const empty = v => v == null || v === '' || v === false || (typeof v === 'object' && !(v.strokes || []).length && !(v.fills || []).length);
const blankProgress = () => ({ steps: {}, parts: {} });

export const store = {
  persistent: true,            // false: only in memory (private window, storage off)
  failed: false,               // true: the last write did not work (storage full)
  ready: null,

  profiles: async () => (await all('profiles')).sort((a, b) => a.created - b.created),
  current: () => current,
  async setCurrent(id) {
    if (current && id === current.id) return;
    const p = (await all('profiles')).find(x => x.id === id);
    if (!p) return;
    await store.flush();
    current = p; cache = new Map(); loaded = new Map();
    await write([['kv', 'current', id]]);
    await loadProgress();
    emit('profile:changed', { id });
  },
  async saveProfile(p) {
    const old = (await all('profiles')).find(x => x.id === p.id);
    const q = { name: '', colour: COLOURS[0], avatar: AVATARS[0], created: Date.now(), ...old, ...p, id: p.id || newId() };
    q.name = String(q.name).trim().slice(0, 30);
    await write([['profiles', q.id, q]]);
    if (current.id === q.id) current = q;
    emit('profile:changed', { id: current.id });
    return q;
  },
  async removeProfile(id) {
    await store.flush();
    const list = await store.profiles();
    if (!list.some(p => p.id === id)) return;
    const ops = [['profiles', id, null]];
    for (const n of await all('notes', id)) ops.push(['notes', `${id}|${n.ep}|${n.fid}`, null]);
    for (const n of await all('progress', id)) ops.push(['progress', `${id}|${n.ep}`, null]);
    await write(ops);
    try { for (const k of Object.keys(store.prefsOf(id))) localStorage.removeItem(`sj.${k}.${id}`); } catch { /* no localStorage */ }
    if (id !== current.id) { emit('profile:changed', { id: current.id }); return; }
    const rest = list.filter(p => p.id !== id);
    await store.setCurrent((rest[0] || await store.saveProfile({})).id);
  },

  loadEpisode(ep) {
    const pid = current.id, into = cache;
    if (!loaded.has(ep)) loaded.set(ep, (async () => {
      if (db) {
        const s = db.transaction('notes').objectStore('notes');
        for (const r of await wrap(s.getAll(IDBKeyRange.bound(`${pid}|${ep}|`, `${pid}|${ep}|\uffff`)))) if (!into.has(`${ep}|${r.fid}`)) into.set(`${ep}|${r.fid}`, r.value);
      } else for (const r of mem.notes.values()) if (r.pid === pid && r.ep === ep) into.set(`${ep}|${r.fid}`, r.value);
      for (const [k, r] of pending) if (k.startsWith(`${pid}|${ep}|`)) { const f = `${ep}|${k.split('|')[2]}`; r ? into.set(f, r.value) : into.delete(f); }
    })());
    return loaded.get(ep).then(() => new Map([...into].filter(([k]) => k.startsWith(ep + '|')).map(([k, v]) => [k.slice(ep.length + 1), v])));
  },
  get: (ep, fid) => cache.get(`${ep}|${fid}`),
  /** by: the field that made the change (it need not refresh itself) */
  set(ep, fid, value, by) {
    const k = `${ep}|${fid}`, pid = current.id;
    if (empty(value)) { cache.delete(k); pending.set(`${pid}|${k}`, null); }
    else { cache.set(k, value); pending.set(`${pid}|${k}`, { pid, ep, fid, value, at: Date.now() }); }
    clearTimeout(timer); timer = setTimeout(() => store.flush(), 300);
    if (!persistAsked) { persistAsked = true; navigator.storage?.persist?.().catch(() => {}); }
    emit('note:changed', { ep, fid, by });
  },
  flush() {
    clearTimeout(timer);
    if (!pending.size) return writing;
    const ops = [...pending].map(([k, r]) => ['notes', k, r]);
    return queue(async () => {
      try {
        await write(ops);
        for (const [, k, r] of ops) if (pending.get(k) === r) pending.delete(k);
        try { localStorage.removeItem(PARK); } catch { /* none */ }
        if (document.hidden) park();
        if (store.failed) { store.failed = false; emit('store:changed'); }
      } catch (e) { console.error('notes: not saved', e); store.failed = true; emit('store:changed'); }   // stays pending: tried again with the next change
    });
  },
  async allNotes(pid = current.id) {
    await store.flush();
    return (await all('notes', pid)).map(({ ep, fid, value, at }) => ({ ep, fid, value, at }));
  },

  progress: async ep => ({ ...blankProgress(), ...prog.get(ep) }),
  allProgress: async () => new Map(prog),
  async patchProgress(ep, patch) {
    const value = { ...blankProgress(), ...prog.get(ep), ...patch }, pid = current.id;
    for (const k in value) if (value[k] == null) delete value[k];
    prog.set(ep, value);
    emit('progress:changed', { ep });
    await queue(() => write([['progress', `${pid}|${ep}`, { pid, ep, value, at: Date.now() }]])
      .catch(e => { console.error('progress: not saved', e); store.failed = true; emit('store:changed'); }));
  },

  /* for backup.js */
  /** small settings of one child, kept by other modules as pref `<name>.<child id>` (now: `seen`, when each adventure was last open) */
  prefsOf(pid) {
    const out = {};
    try { for (const k of Object.keys(localStorage)) if (k.startsWith('sj.') && k.endsWith('.' + pid)) out[k.slice(3, -pid.length - 1)] = pref.get(k.slice(3)); } catch { /* no localStorage */ }
    return out;
  },
  progressOf: pid => all('progress', pid),
  async importRecords(pid, notes, progress, prefs = {}) {
    await store.flush();
    await write([...notes.map(n => ['notes', `${pid}|${n.ep}|${n.fid}`, { pid, ep: n.ep, fid: n.fid, value: n.value, at: n.at }]),
      ...progress.map(p => ['progress', `${pid}|${p.ep}`, { pid, ep: p.ep, value: p.value, at: p.at }])]);
    for (const [k, v] of Object.entries(prefs)) pref.set(`${k}.${pid}`, v);
    if (pid === current.id) { cache = new Map(); loaded = new Map(); await loadProgress(); }
    emit('profile:changed', { id: current.id });
  },
};
store.ready = start();
