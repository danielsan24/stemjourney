// The frame: navigation, theme, text size, dialogs and toasts (W4). dialog() and toast() are for everybody.
import { h, on, t, link, ctx, pref, say } from './core.js';
import './pwa.js';                                          // early, so that Chrome's install event is not missed

const $ = id => document.getElementById(id);
const svg = d => { const s = document.createElement('span'); s.innerHTML = `<svg viewBox="0 0 28 28" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`; return s.firstChild; };
const ICONS = {
  home: '<path d="M14 7C11 4.6 7 4.2 3.5 5v17c3.500-.8 7.500-.4 10.500 2 3-2.400 7-2.800 10.500-2V5C21 4.200 17 4.600 14 7v17"/>',
  map: '<path d="M10 4.500 3.500 7v17L10 21.500 18 24l6.500-2.500v-17L18 7zM10 4.500v17M18 7v17"/>',
  notes: '<path d="m4 24 1.500-6L19 4.500a2.800 2.800 0 0 1 4 0l.5.5a2.800 2.800 0 0 1 0 4L10 22.500zM16.500 7l4.500 4.500"/>',
  settings: '<path d="M4 8h9M19 8h5M4 20h5M15 20h9"/><circle cx="16" cy="8" r="3"/><circle cx="12" cy="20" r="3"/>',
  large: '<path d="M16.500 4H24v7.500M24 4l-8 8M11.500 24H4v-7.500M4 24l8-8"/>',
  voice: '<path d="M4 11v6h4.500l6.500 5V6l-6.500 5zM19 10.500c1.800 2 1.800 5 0 7M22 7.500c3.500 3.700 3.500 9.300 0 13"/>',
  child: '<circle cx="14" cy="10" r="5"/><path d="M4.500 24c1-5.500 5-7.500 9.500-7.500s8.500 2 9.500 7.500"/>',
};
/** icon('map') -> <svg>, the line icons of the frame */
export const icon = name => svg(ICONS[name]);

/* ---- theme and text size */
const night = matchMedia('(prefers-color-scheme: dark)');
export function applyLook() {
  const root = document.documentElement, want = pref.get('theme', 'auto');
  root.dataset.theme = ['light', 'sepia', 'dark'].includes(want) ? want : night.matches ? 'dark' : 'light';
  const z = Number(pref.get('zoom', 1));
  root.style.setProperty('--zoom', z >= 1 && z <= 2 ? z : 1);
  const c = getComputedStyle(root).getPropertyValue('--nav-bg').trim();
  document.querySelector('meta[name=theme-color]')?.setAttribute('content', c);
}

/* ---- navigation */
let place = '';
const ITEMS = [['home', ''], ['map', 'map'], ['notes', 'notes'], ['settings', 'settings']];
let turn = 0;
async function drawNav() {
  const me = ++turn, nav = $('nav');
  let who = null;
  try { const { store } = await import('./store.js'); who = store.current(); } catch { /* no store: no name */ }
  if (me !== turn) return;
  const here = r => (place === r ? 'page' : null);
  let face = h('span.ico', null, icon('child'));
  try { const m = await import('./profiles.js'); if (m.avatar && who) face = h('span.ico', null, m.avatar(who)); } catch { /* not there: the plain icon */ }
  if (me !== turn) return;
  nav.setAttribute('aria-label', t('shell.nav'));
  nav.replaceChildren(
    h('a.brand', { href: link(), tabindex: '-1', 'aria-hidden': 'true' }, h('img', { src: 'icons/icon.svg', alt: '', width: 64, height: 64 })),
    ...ITEMS.map(([name, path]) => h('a.item', { href: path ? link(path) : `${link()}/`, 'data-nav': name, 'aria-current': here(name) }, h('span.ico', null, icon(name)), h('span.word', null, t(`shell.${name}`)))),
    h('button.item.who', { type: 'button', 'data-nav': 'child', style: 'border:0;background:none;cursor:pointer', 'aria-label': t('shell.child', { name: who?.name || t('shell.explorer') }), onclick: openChildren }, face));
}
async function openChildren() {
  const body = h('div');
  try { await (await import('./profiles.js')).profilesPanel(body); }
  catch (e) { console.warn(e); location.hash = link('settings'); return; }
  dialog({ title: t('shell.children'), body, actions: [{ label: t('shell.done'), value: 'done' }] });
}

export async function init() {
  // the very first run, opened without a language in the address: the home page asks for one (a link with a language has chosen)
  const asked = location.hash.split('/')[1];
  if (pref.get('dir') == null && !ctx.index.langs.some(l => l.dir === asked)) pref.set('welcome', true);
  applyLook();
  night.addEventListener('change', applyLook);
  on('pref:changed', e => { if (['theme', 'zoom'].includes(e.detail.key)) applyLook(); });
  on('language:changed', drawNav);
  on('profile:changed', drawNav);
  on('route:changed', e => {
    const n = e.detail.name;
    place = n === 'episode' || n === 'safety' ? 'home' : n;
    document.querySelectorAll('#nav .item[data-nav]').forEach(a => (a.dataset.nav === place ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current')));
    while (open.length) open[open.length - 1].close(null);           // a dialog never outlives its page
  });
  addEventListener('offline', () => toast(t('shell.offline')));
  const skip = document.querySelector('.skip');
  const words = () => { skip.textContent = t('shell.skip'); };
  on('language:changed', words);
  skip.addEventListener('click', e => { e.preventDefault(); $('view').focus(); });   // the hash belongs to the router
}

/* ---- dialog and toast */
const open = [];
/** dialog({title, body: text | Node | [Nodes], actions: [{label, value, kind: 'alt'|'warn'}], className}) -> Promise(value of the button; null = closed) */
export function dialog({ title, body, actions, className }) {
  return new Promise(resolve => {
    const back = document.activeElement, id = `dlg${Date.now()}${open.length}`;
    let watcher = null, done = false;
    const close = value => {
      if (done) return;
      done = true;
      open.splice(open.indexOf(me), 1);
      wrap.remove();
      removeEventListener('keydown', key, true);
      watcher?.destroy();
      freeze();
      if (back?.isConnected) back.focus({ preventScroll: true });
      resolve(value);
    };
    const me = { close };
    const list = actions || [{ label: t('shell.ok'), value: true }];
    const box = h(`div.dlg${className ? `.${className}` : ''}`, { role: 'dialog', 'aria-modal': 'true', 'aria-labelledby': title ? id : null, tabindex: '-1' },
      title && h('h2', { id }, title), typeof body === 'string' ? h('p', null, body) : body,
      h('div.btns', null, list.map(a => h(`button.btn${a.kind ? `.${a.kind}` : ''}`, { type: 'button', onclick: () => close(a.value ?? null) }, a.label))));
    const wrap = h('div.dlg-back', { onclick: e => { if (e.target === wrap) close(null); } }, box);
    const key = e => {
      if (open[open.length - 1] !== me) return;
      if (e.key === 'Escape' && !watcher) { e.preventDefault(); e.stopPropagation(); close(null); }
      if (e.key !== 'Tab') return;
      const f = [...box.querySelectorAll('a[href],button:not(:disabled),input:not(:disabled),select,textarea,summary,[tabindex="0"]')].filter(x => x.offsetParent);
      const first = f[0], last = f[f.length - 1], at = document.activeElement;
      if (!f.length) { e.preventDefault(); return; }
      if (!box.contains(at) || (e.shiftKey && (at === first || at === box))) { e.preventDefault(); (e.shiftKey ? last : first).focus(); }
      else if (!e.shiftKey && at === last) { e.preventDefault(); first.focus(); }
    };
    if ('CloseWatcher' in window) { watcher = new CloseWatcher(); watcher.onclose = () => close(null); }   // Esc, and "back" on Android
    addEventListener('keydown', key, true);
    open.push(me);
    $('overlay').append(wrap);
    freeze();
    box.focus({ preventScroll: true });
  });
}
function freeze() {
  const on = open.length > 0;
  for (const id of ['nav', 'view', 'foot']) $(id).inert = on;
  document.documentElement.style.overflow = on ? 'hidden' : '';
}

/** toast('Saved', {action: {label, run}, ms, id}) -> close(); with an action it stays until it is used or closed */
export function toast(msg, { action, ms, id } = {}) {
  let box = document.querySelector('.toasts');
  if (!box) document.body.append(box = h('div.toasts'));
  if (id) box.querySelector(`[data-id="${id}"]`)?.remove();
  while (box.children.length > 2) box.firstChild.remove();
  const close = () => e.remove();
  const e = h('div.toast', { 'data-id': id }, h('p', null, msg), action && h('button.do', { type: 'button', onclick: () => { close(); action.run(); } }, action.label),
    h('button', { type: 'button', 'aria-label': t('shell.close'), onclick: close }, '✕'));
  box.append(e);
  say(msg);
  if (ms !== 0 && !action) setTimeout(close, ms || Math.max(5000, msg.length * 90));
  return close;
}
