// The service worker (W4). The build fills the two constants below: every file of the frame, and one hash over all of them.
//   sj-core-<VERSION>  the frame, stored as one set. The set is checked against the hash before it is used, so a page is never
//                      a mix of two versions, even when a new version is being published at that very moment.
//   sj-books-v1        pictures (their names are hashes of their content: they never change) and the texts of the adventures.
// Nothing outside this folder is touched, and nothing is ever sent anywhere.
const CORE = ["./", "css/home.css", "css/notes.css", "css/reader.css", "css/shell.css", "css/tokens.css", "data/index.json", "icons/icon-192.png", "icons/icon-512.png", "icons/icon.svg", "icons/maskable-192.png", "icons/maskable-512.png", "icons/shot-narrow.webp", "icons/shot-wide.webp", "index.html", "js/app.js", "js/backup.js", "js/colour.js", "js/core.js", "js/home.js", "js/ink.js", "js/letters.js", "js/map.js", "js/notebook.js", "js/notes.js", "js/offline.js", "js/profiles.js", "js/progress.js", "js/pwa.js", "js/reader-blocks.js", "js/reader-comic.js", "js/reader-do.js", "js/reader-voice.js", "js/reader.js", "js/safety.js", "js/settings.js", "js/shell.js", "js/store.js", "js/timer.js", "manifest.webmanifest", "strings/de.json", "strings/en-us.json", "strings/en.json", "strings/es.json", "strings/fr.json", "strings/it.json"];
const VERSION = 'd1946114c310';
const SHELL = `sj-core-${VERSION}`, BOOKS = 'sj-books-v1';
const HOME = new URL('./', self.location.href);
const FRAME = new Set(CORE);
const LARGE = /^icons\/shot-/;                              // pictures for the install window of Chrome: checked, not stored

async function precache() {
  const files = CORE.filter(f => f !== './'), got = new Array(files.length);
  let next = 0;
  const worker = async () => {
    while (next < files.length) {
      const i = next++, r = await fetch(new URL(files[i], HOME), { cache: 'no-cache' });
      if (!r.ok) throw new Error(`${files[i]}: ${r.status}`);
      got[i] = { type: r.headers.get('content-type') || '', buf: await r.arrayBuffer() };
    }
  };
  await Promise.all(Array.from({ length: 6 }, worker));
  if (VERSION) {
    const all = await new Blob(files.flatMap((f, i) => [f, got[i].buf])).arrayBuffer();
    const sum = [...new Uint8Array(await crypto.subtle.digest('SHA-256', all))].map(b => b.toString(16).padStart(2, '0')).join('');
    if (!sum.startsWith(VERSION)) throw new Error('the files on the server are not one version yet; trying again later');
  }
  const cache = await caches.open(SHELL);
  await Promise.all(files.map((f, i) => (LARGE.test(f) ? null : cache.put(new URL(f, HOME), new Response(got[i].buf, { headers: { 'content-type': got[i].type } })))));
}
self.addEventListener('install', e => e.waitUntil(precache().catch(async err => { await caches.delete(SHELL); throw err; })));

self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith('sj-core-') && k !== SHELL) await caches.delete(k);
  await self.clients.claim();
})()));

// the page asks for this when the reader has said yes to "Reload"
self.addEventListener('message', e => { if (e.data === 'sj:use-new-version') self.skipWaiting(); });

self.addEventListener('fetch', e => {
  const q = e.request, url = new URL(q.url);
  if (q.method !== 'GET' || url.origin !== HOME.origin || !url.pathname.startsWith(HOME.pathname) || q.headers.has('x-sj-save')) return;
  const path = url.pathname.slice(HOME.pathname.length);
  if (q.mode === 'navigate') {
    if (path === '' || path === 'index.html') e.respondWith(frame('index.html', q));
  } else if (FRAME.has(path)) e.respondWith(frame(path, q));
  else if (path.startsWith('img/')) e.respondWith(picture(q, url, e));
  else if (path.startsWith('data/')) e.respondWith(text(q, url, e));
});

async function frame(path, q) {
  const hit = await (await caches.open(SHELL)).match(new URL(path, HOME));
  return hit || fetch(q);
}
async function keep(cache, key, res) {
  try { await cache.put(key, res); } catch (err) { console.warn('not stored:', String(err)); }     // the disk is full: reading goes on
}
async function picture(q, url, e) {
  const cache = await caches.open(BOOKS), key = url.origin + url.pathname, hit = await cache.match(key);
  if (hit) return hit;
  const r = await fetch(q);
  if (r.status === 200) e.waitUntil(keep(cache, key, r.clone()));
  return r;
}
async function text(q, url, e) {
  const cache = await caches.open(BOOKS), key = url.origin + url.pathname, hit = await cache.match(key);
  if (!hit) {
    const r = await fetch(q);
    if (r.status === 200) e.waitUntil(keep(cache, key, r.clone()));
    return r;
  }
  e.waitUntil(renew(cache, key, hit.clone()).catch(() => {}));      // shown at once; a newer text is there the next time
  return hit;
}
/** A newer text replaces the old one only after its pictures are stored, when the old one was complete: an adventure that works offline keeps working. */
async function renew(cache, key, old) {
  const r = await fetch(key, { cache: 'no-cache' });
  if (r.status !== 200) return;
  const [a, b] = [await old.text(), await r.clone().text()];
  if (a === b) return;
  if (!key.endsWith('/files.json')) {
    const pics = s => [...new Set(s.match(/img\/[0-9a-f]+\.svg/g) || [])].map(p => new URL(p, HOME).href);
    const has = async p => !!(await cache.match(p));
    const whole = (await Promise.all(pics(a).map(has))).every(Boolean);
    if (whole) for (const p of pics(b)) if (!(await has(p))) { const x = await fetch(p); if (x.status !== 200) return; await cache.put(p, x); }
  }
  await cache.put(key, r);
}
