// Installing and updating (W4). The service worker itself is sw.js.
import { h, t, on, emit, pref } from './core.js';

let asked = null, reg = null, installed = false, told = null, reloading = false, lastLook = 0;
const alone = () => ['standalone', 'fullscreen', 'minimal-ui'].some(m => matchMedia(`(display-mode: ${m})`).matches) || navigator.standalone === true;

addEventListener('beforeinstallprompt', e => { e.preventDefault(); asked = e; emit('pwa:changed'); });
addEventListener('appinstalled', () => { asked = null; installed = true; persist(); emit('pwa:changed'); });

/** ask the browser not to clear our storage when space is short; Chrome answers without a question to the reader */
export async function persist() {
  try { return (await navigator.storage?.persisted?.()) || !!(await navigator.storage?.persist?.()); } catch { return false; }
}
export const isInstalled = () => installed || alone();
export const canInstall = () => !!asked;
export async function install() {
  if (!asked) return false;
  const e = asked;
  asked = null;                                              // Chrome allows one use of each offer
  await e.prompt();
  const { outcome } = await e.userChoice;
  emit('pwa:changed');
  return outcome === 'accepted';
}

export async function init() {
  if (!('serviceWorker' in navigator)) return;
  const sw = navigator.serviceWorker;
  let had = !!sw.controller;                                 // the first worker takes over without a reload: page and worker are the same version
  sw.addEventListener('controllerchange', async () => {
    if (!had) { had = true; return; }
    if (reloading) return;
    reloading = true;
    try { await (await import('./store.js')).store.flush(); } catch { /* nothing to save */ }
    location.reload();
  });
  try { reg = await sw.register('sw.js', { scope: './', updateViaCache: 'none' }); }
  catch (e) { console.warn('offline mode is not available:', String(e)); return; }
  const watch = w => w?.addEventListener('statechange', () => { if (w.state === 'installed' && sw.controller) offer(); });
  watch(reg.installing);
  reg.addEventListener('updatefound', () => watch(reg.installing));
  if (reg.waiting && sw.controller) offer();
  lastLook = Date.now();
  document.addEventListener('visibilitychange', () => {       // an installed app can stay open for days
    if (document.visibilityState !== 'visible' || !navigator.onLine) return;
    if (reg.waiting && sw.controller && !told) offer();
    if (Date.now() - lastLook > 36e5) { lastLook = Date.now(); reg.update().catch(() => {}); }
  });
  sw.ready.then(async () => { const o = await import('./offline.js'); setTimeout(() => o.tend().catch(e => console.warn(String(e))), 1500); });
}
async function offer() {
  const { toast } = await import('./shell.js');
  told = toast(t('shell.update'), { id: 'update', action: { label: t('shell.update_go'), run: useNew } });
}
/** true when a newer version waits */
export const updateWaiting = () => !!(reg && reg.waiting && navigator.serviceWorker.controller);
export function useNew() { if (reg?.waiting) reg.waiting.postMessage('sj:use-new-version'); else location.reload(); }
/** look for a new version now -> 'new' | 'same' | 'offline' */
export async function lookForUpdate() {
  if (!reg || !navigator.onLine) return 'offline';
  try { await reg.update(); } catch { return 'offline'; }
  const w = reg.installing;
  if (w) await new Promise(r => { const f = () => { if (w.state !== 'installing') r(); }; w.addEventListener('statechange', f); f(); });
  return reg.waiting ? 'new' : 'same';
}

/** The calm install card. null when the app is installed; on home the reader can put it away for a month. */
export function installCard({ always = false } = {}) {
  if (isInstalled()) return null;
  if (!always && Date.now() - pref.get('install.later', 0) < 30 * 864e5) return null;
  const card = h('section.panel.install');
  const draw = () => {
    if (isInstalled()) { card.replaceChildren(h('img', { src: 'icons/icon.svg', alt: '' }), h('div.words', null, h('p', null, t('settings.install_done')))); return; }
    card.replaceChildren(h('img', { src: 'icons/icon.svg', alt: '' }),
      h('div.words', null, h('h2', null, t('settings.install_title')), h('p', null, t('settings.install_text'))),
      h('div.btns', null,
        h('button.btn', { type: 'button', 'data-act': 'install', onclick: () => (canInstall() ? install() : howTo()) }, t(canInstall() ? 'settings.install_go' : 'settings.install_how')),
        !always && h('button.btn.alt', { type: 'button', 'data-act': 'later', onclick: () => { pref.set('install.later', Date.now()); card.remove(); } }, t('settings.install_later'))));
  };
  draw();
  const off = on('pwa:changed', () => { if (card.isConnected) draw(); else off(); });
  return card;
}
async function howTo() {
  const { dialog } = await import('./shell.js');
  const apple = /iPad|iPhone/.test(navigator.userAgent) || (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
  const steps = (apple ? ['apple_1', 'apple_2', 'apple_3'] : ['chrome_1', 'chrome_2', 'chrome_3']).map(k => h('li', null, t(`settings.${k}`)));
  await dialog({ title: t('settings.install_title'), body: [h('ol.howto', null, steps), h('p.muted', null, t('settings.install_note'))] });
}
