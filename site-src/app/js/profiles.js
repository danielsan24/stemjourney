// Children on this device: list, add, change, remove (settings), and the button that shows who is here (shell).
import { h, t, on, say } from './core.js';
import { store, COLOURS, AVATARS } from './store.js';
import { ask } from './ink.js';

const ART = {      // own small drawings, 32 x 32, white on the child's colour
  coil: '<path d="M4 24h20c4 0 5-3 5-7M29 17l-2-5M29 17l1.500-4.500"/><circle cx="14" cy="15" r="8"/><path d="M14 15a2 2 0 1 1 2 2.500a4.500 4.500 0 1 1 2-6"/>',
  rocket: '<path d="M16 4c5 4 6 10 5 17H11C10 14 11 8 16 4zM11 16l-4 5v4l4-3M21 16l4 5v4l-4-3M14 25l2 4 2-4"/><circle cx="16" cy="13" r="2"/>',
  star: '<path d="M16 4l3.700 7.800 8.300 1.100-6.100 5.900 1.500 8.400L16 23.100l-7.400 4.100 1.500-8.400L4 12.900l8.300-1.100z"/>',
  leaf: '<path d="M6 26C5 13 12 6 27 5c0 14-7 21-18 18M6 27C9 20 14 15 20 12"/>',
  fish: '<path d="M4 16c5-8 14-8 19 0-5 8-14 8-19 0zM23 16l6-6v12z"/><circle cx="10" cy="14.500" r="1"/>',
  moon: '<path d="M21 5a12 12 0 1 0 6 17A11 11 0 0 1 21 5z"/>',
  boat: '<path d="M4 21h24l-4 6H8zM15 21V4c6 4 8 8 9 13h-9M12 9c-3 3-4 5-5 8h5"/>',
  bulb: '<path d="M12 22c0-3-4-5-4-10a8 8 0 0 1 16 0c0 5-4 7-4 10zM13 26h6M14 29h4"/>',
};
/** the child's picture; also for a stamp on the map */
export const avatar = (p, size = 40) => h('span.avatar', { 'aria-hidden': 'true', style: `width:${size}px;height:${size}px;background:${COLOURS.includes(p.colour) ? p.colour : COLOURS[0]}`,
  html: `<svg viewBox="0 0 32 32" fill="none" stroke="#fff" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round">${ART[p.avatar] || ART.coil}</svg>` });
export const nameOf = p => p.name || t('notes.explorer');

/** add or change a child in a box; resolves to the saved child or null */
export async function editProfile(p) {
  const v = { colour: COLOURS[0], avatar: AVATARS[0], ...p };
  const name = h('input.nt-input', { type: 'text', maxlength: 30, autocomplete: 'off', id: 'nt-name', value: v.name || '' });
  const pick = (list, key, label, show) => {
    const bs = list.map((x, i) => h('button.pick', { type: 'button', 'aria-label': label(x, i), 'aria-pressed': String(v[key] === x), onclick: () => { v[key] = x; draw(); } }, show(x)));
    const draw = () => { bs.forEach((b, i) => { b.setAttribute('aria-pressed', String(v[key] === list[i])); }); redraw(); };
    return h('div.picks', null, bs);
  };
  const names = ['colour_sky', 'colour_leaf', 'colour_sun', 'colour_coral', 'colour_plum', 'colour_grey'];
  let arts = null; const redraw = () => arts && arts.querySelectorAll('.avatar').forEach(a => { a.style.background = v.colour; });
  arts = pick(AVATARS, 'avatar', x => t(`notes.avatar_${x}`), x => avatar({ avatar: x, colour: v.colour }, 44));
  const body = h('div', null, h('label.nt-label', { for: 'nt-name' }, t('notes.name')), name, h('p.nt-label', null, t('notes.picture')), arts,
    h('p.nt-label', null, t('notes.colour')), pick(COLOURS, 'colour', (x, i) => t('notes.' + names[i]), x => h('i.pot', { style: `background:${x}` })));
  const ok = await ask({ title: p && p.id ? t('notes.edit_who', { name: nameOf(p) }) : t('notes.add'), body, actions: [{ label: t('notes.cancel'), value: false, kind: 'alt' }, { label: t('notes.save'), value: true }] });
  return ok ? store.saveProfile({ ...v, name: name.value }) : null;
}

export async function profilesPanel(root) {
  const list = h('ul.kids'), msg = h('p.nt-msg', { role: 'status' });
  const draw = async () => {
    const all = await store.profiles(), me = store.current();
    list.replaceChildren(...all.map(p => h(`li.kid${p.id === me.id ? '.is-now' : ''}`, null, avatar(p, 48), h('b.kid-name', null, nameOf(p)),
      p.id === me.id ? h('span.kid-now', null, t('notes.now')) : h('button.nt-btn', { type: 'button', onclick: () => store.setCurrent(p.id) }, t('notes.switch', { name: nameOf(p) })),
      h('button.nt-btn.alt', { type: 'button', 'aria-label': t('notes.edit_who', { name: nameOf(p) }), onclick: () => editProfile(p) }, t('notes.edit')),
      h('button.nt-btn.alt', { type: 'button', onclick: async () => { const { exportProfile } = await import('./backup.js'); msg.textContent = t('notes.copy_saved', { file: await exportProfile(p.id) }); } }, t('notes.save_copy')),
      h('button.nt-btn.alt', { type: 'button', onclick: async () => {
        const n = (await store.allNotes(p.id)).length;
        if (await ask({ title: t('notes.remove_title', { name: nameOf(p) }), text: t('notes.remove_text', { n }), actions: [{ label: t('notes.keep_it'), value: false }, { label: t('notes.remove_yes'), value: true, kind: 'danger' }] })) await store.removeProfile(p.id);
      } }, t('notes.remove')))));
  };
  const { importButton } = await import('./backup.js');
  const off = on('profile:changed', () => root.isConnected ? draw() : off());
  root.append(h('p', null, t('notes.children_text')), list, h('div.nt-row', null,
    h('button.nt-btn', { type: 'button', onclick: async () => { const p = await editProfile(); if (p) await store.setCurrent(p.id); } }, t('notes.add')), importButton()), msg, h('p.nt-small', null, t('notes.copy_note')));
  await draw();
}

/** who is here: opens a box to change the child */
export function profileButton() {
  const b = h('button.kid-button', { type: 'button', 'aria-haspopup': 'dialog' });
  const draw = () => { const p = store.current(); b.setAttribute('aria-label', t('notes.current', { name: nameOf(p) })); b.replaceChildren(avatar(p, 36), h('span.kid-name', null, nameOf(p))); };
  b.addEventListener('click', async () => {
    const me = store.current(), all = await store.profiles(); let go = null;
    const body = h('div.kid-picks', null, all.map(p => h('button.kid-pick', { type: 'button', 'aria-pressed': String(p.id === me.id), onclick: e => { go = p.id; e.currentTarget.closest('dialog').close(); } }, avatar(p, 48), h('b', null, nameOf(p)))));
    const r = await ask({ title: t('notes.who'), body, actions: [{ label: t('notes.add'), value: 'add', kind: 'alt' }, { label: t('notes.cancel'), value: null, kind: 'alt' }] });
    if (r === 'add') { const p = await editProfile(); go = p && p.id; }
    if (go) { await store.setCurrent(go); say(t('notes.now') + ': ' + nameOf(store.current())); }
    b.focus();
  });
  on('profile:changed', draw); on('language:changed', draw); draw();
  return b;
}
