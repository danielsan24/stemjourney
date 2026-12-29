// STUB (W4): fills #nav, applies theme and text size
import { h, on, link } from './core.js';
export async function init() {
  const nav = document.getElementById('nav');
  const draw = () => nav.replaceChildren(...[['', '⌂'], ['map', '🗺'], ['notes', '✎'], ['settings', '⚙']].map(([v, i]) => h('a', { href: link(v) }, i)));
  on('language:changed', draw);
}
