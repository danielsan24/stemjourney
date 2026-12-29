// STUB (W2 replaces this file; SPEC.md §5.2)
import { h } from './core.js';
import { store } from './store.js';
export async function hydrate(root, { ep }) {
  await store.loadEpisode(ep);
  root.querySelectorAll('[data-nf]').forEach(s => {
    const f = s.dataset.nf, kind = s.dataset.nk;
    const i = kind === 'check' || kind === 'tick' ? h('input', { type: 'checkbox' }) : kind === 'lines' ? h('textarea', { rows: s.dataset.rows }) : h('input', { type: 'text', size: 6 });
    if (i.type === 'checkbox') i.checked = !!store.get(ep, f); else i.value = store.get(ep, f) || '';
    i.addEventListener('input', () => store.set(ep, f, i.type === 'checkbox' ? i.checked : i.value));
    s.replaceChildren(i);
  });
  return { destroy() {} };
}
