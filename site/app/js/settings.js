// The settings page (W4): language, look, who is exploring, offline, install, about.
import { h, t, ctx, on, pref, link, bytes } from './core.js';
import { icon, dialog, toast } from './shell.js';
import { installCard, isInstalled, lookForUpdate, useNew, updateWaiting } from './pwa.js';
import * as off from './offline.js';

function choice(name, title, list, value, pick) {
  return h('fieldset', null, h('legend', null, title), h('div.choices', null, list.map(([v, label, extra, lang]) => {
    const i = h('input', { type: 'radio', name, value: v, onchange: () => pick(v) });
    i.checked = String(v) === String(value);
    return h('label.choice', { lang }, i, extra, h('span', null, label));
  })));
}
const swatch = c => h('span.swatch', { 'aria-hidden': 'true', style: `background:${c}` });
const panel = (id, title, ...kids) => h('section.panel', { id: `set-${id}`, 'aria-labelledby': `set-${id}-h` }, h('h2', { id: `set-${id}-h` }, title), kids);

export async function render(root) {
  const stopList = [];
  const here = Number(pref.get('zoom', 1));
  const finger = h('input', { type: 'checkbox', role: 'switch', onchange: () => pref.set('finger', finger.checked) });
  finger.checked = pref.get('finger', true) !== false;
  const kids = h('div'), keep = h('div'), space = h('p.muted'), update = h('div.btns');

  const left = h('div', null,
    panel('language', t('settings.language'),
      choice('lang', t('settings.language_pick'), ctx.index.langs.map(l => [l.dir, l.name, null, l.lang]), ctx.dir, d => { sessionStorage.setItem('sj.moved', `${ctx.dir}>${d}`); location.replace(`#/${d}/settings`); })),
    panel('look', t('settings.look'),
      choice('theme', t('settings.theme'), [['auto', t('settings.theme_auto'), swatch('linear-gradient(90deg,#fbfaf6 50%,#14181d 50%)')], ['light', t('settings.theme_light'), swatch('#fbfaf6')],
        ['sepia', t('settings.theme_sepia'), swatch('#efe3cb')], ['dark', t('settings.theme_dark'), swatch('#14181d')]], pref.get('theme', 'auto'), v => pref.set('theme', v)),
      choice('zoom', t('settings.size'), [[1, 'size_1'], [1.15, 'size_2'], [1.3, 'size_3'], [1.5, 'size_4']].map(([v, k]) => [v, t(`settings.${k}`), h('span', { 'aria-hidden': 'true', style: `font-size:${v * 18}px;font-weight:800` }, 'A')]), here, v => pref.set('zoom', v)),
      h('label.switch', null, h('span', null, h('b', null, t('settings.finger')), t('settings.finger_text')), finger)),
    panel('children', t('settings.children'), kids, h('p.muted', null, t('settings.privacy'))));
  const right = h('div', null,
    installCard({ always: true }),
    panel('offline', t('settings.offline'), h('p', null, t('settings.offline_text')), keep, space),
    panel('about', t('settings.about'), h('p', null, t(isInstalled() ? 'settings.about_installed' : 'settings.about_text')),
      h('ul.links', null,
        h('li', null, h('a', { href: link('safety') }, t('settings.safety'))),
        h('li', null, h('a', { href: `../${ctx.dir}/` }, t('settings.site'))),
        h('li', null, h('a', { href: 'https://github.com/danielsan24/stemjourney', rel: 'noopener' }, t('settings.source')))),
      update));
  root.append(h('div.settings', null, h('h1', null, t('settings.title')), h('div.panes', null, left, right)));

  /* who is exploring */
  try { await (await import('./profiles.js')).profilesPanel(kids); } catch (e) { console.warn(String(e)); }

  /* offline */
  const more = h('details.fold', null, h('summary', null, t('settings.pick')), h('ul.keep'));
  const others = h('details.fold', null, h('summary', null, t('settings.others')), h('ul.keep'));
  const mine = h('div');
  keep.append(mine, more, others);
  more.addEventListener('toggle', () => {
    const ul = more.lastChild;
    if (more.open && !ul.children.length) ul.append(...[...ctx.ed.episodes, ...ctx.ed.extras].filter(e => e.ready).map(e => h('li', null, h('span.title', null, e.n ? `${e.n}. ${e.title}` : e.title), off.offlineButton(e.id))));
  });
  others.addEventListener('toggle', () => { if (others.open) drawOthers(); });

  const count = st => { const v = Object.values(st.episodes); return { n: v.filter(x => x === 'full').length, all: v.length }; };
  // the activity cards belong to every language: when only they are left, they are taken off one by one
  const ownKept = st => Object.entries(st.episodes).some(([k, v]) => v === 'full' && !k.includes('+'));
  async function askAll(dir) {
    const st = await off.status(dir), name = ctx.index.langs.find(l => l.dir === dir).name, free = (await off.usage()).free;
    if (free != null && free < st.missing * 1.05) { await dialog({ title: t('settings.all_title', { name }), body: t('offline.no_space') }); return; }
    const yes = await dialog({ title: t('settings.all_title', { name }), body: [h('p', null, t('settings.all_text', { size: bytes(st.missing), net: bytes(st.missing / 4) })), off.costly() && h('p', null, h('b', null, t('settings.all_costly')))],
      actions: [{ label: t('shell.cancel'), value: null, kind: 'alt' }, { label: t('settings.all_go'), value: 'go' }] });
    if (yes !== 'go') return;
    const run = off.saveAll(dir, { onProgress: step(dir) });
    draw();
    if (others.open) drawOthers();
    try { await run; toast(t('settings.all_done', { name })); } catch (e) { if (e.name !== 'AbortError') toast(off.why(e)); }
  }
  async function dropAll(dir) {
    const name = ctx.index.langs.find(l => l.dir === dir).name;
    if (await dialog({ title: t('settings.drop_title', { name }), body: t('offline.kept_text'), actions: [{ label: t('shell.cancel'), value: null, kind: 'alt' }, { label: t('settings.drop_go'), value: 'go' }] }) === 'go') await off.remove(dir);
  }
  const step = dir => () => { if (dir === ctx.dir && mine.isConnected) meter(off.running(dir)); };
  function meter(j) {
    const m = mine.querySelector('.meter'), n = j ? Math.floor(j.done / j.total * 100) : null;
    if (n == null) return;
    if (!m || m.dataset.busy !== '1') { draw(); return; }
    m.style.setProperty('--done', `${n}%`); m.setAttribute('aria-valuenow', n);
    mine.querySelector('.now').textContent = t('offline.saving', { n });
  }
  let turn = 0;
  async function draw() {
    const me = ++turn, dir = ctx.dir, j = off.running(dir);
    let st;
    try { st = await off.status(dir); } catch { mine.replaceChildren(h('p', null, t('offline.no_net'))); return; }
    if (me !== turn) return;
    const { n, all } = count(st), pc = j ? Math.floor(j.done / j.total * 100) : Math.round(n / Math.max(1, all) * 100);
    mine.replaceChildren(
      h('p.now', { 'aria-live': j ? null : 'polite' }, j ? t('offline.saving', { n: pc }) : t(n === all && all ? 'settings.count_all' : 'settings.count', { n, all })),
      h('div.meter', { role: 'progressbar', 'aria-label': t('settings.offline'), 'aria-valuemin': 0, 'aria-valuemax': 100, 'aria-valuenow': pc, 'data-busy': j ? '1' : '0', style: `--done:${pc}%` }, h('i')),
      h('div.btns', null,
        j ? h('button.btn.alt', { type: 'button', 'data-act': 'stop', onclick: () => off.stop(dir) }, t('settings.stop'))
          : n < all && h('button.btn', { type: 'button', 'data-act': 'keep-all', onclick: () => askAll(dir) }, t('settings.all', { size: bytes(st.missing) })),
        !j && ownKept(st) && h('button.btn.alt', { type: 'button', 'data-act': 'remove-all', onclick: () => dropAll(dir) }, t('settings.drop'))));
    const u = await off.usage();
    if (me === turn) space.textContent = t('settings.space', { size: bytes(u.used) });
  }
  async function drawOthers() {
    const rows = await Promise.all(ctx.index.langs.filter(l => l.dir !== ctx.dir).map(async l => {
      const name = h('span.title', { lang: l.lang }, l.name);
      try {
        const st = await off.status(l.dir), { n, all } = count(st), j = off.running(l.dir);
        return h('li', null, name, h('span.muted', null, t('settings.count_short', { n, all })),
          j ? h('button.btn.alt', { type: 'button', onclick: () => off.stop(l.dir) }, t('settings.stop'))
            : n < all && h('button.btn.alt', { type: 'button', onclick: () => askAll(l.dir) }, t('settings.all_short', { size: bytes(st.missing) })),
          !j && ownKept(st) && h('button.btn.alt', { type: 'button', onclick: () => dropAll(l.dir) }, t('settings.drop')));
      } catch { return h('li', null, name, h('span.muted', null, t('offline.no_net'))); }
    }));
    others.lastChild.replaceChildren(...rows);
  }
  stopList.push(on('offline:changed', () => { draw(); if (others.open) drawOthers(); }));

  /* version */
  const look = h('button.btn.alt', { type: 'button', 'data-act': 'update', onclick: async () => {
    if (updateWaiting()) { useNew(); return; }
    look.disabled = true;
    const r = await lookForUpdate();
    look.disabled = false;
    if (r === 'new') look.textContent = t('settings.update_go');
    else toast(t(r === 'same' ? 'settings.update_none' : 'offline.no_net'));
  } }, t(updateWaiting() ? 'settings.update_go' : 'settings.update'));
  if ('serviceWorker' in navigator) update.append(look);
  await draw();
  return () => { stopList.forEach(f => f()); };
}
