// STUB (W3)
import { h, ctx, link } from './core.js';
export async function render(root) {
  root.append(h('h1', null, 'StemJourney'), h('ul', null, [...ctx.ed.episodes, ...ctx.ed.extras].map(e => h('li', null, h('a', { href: link(e.id) }, `${e.n || ''} ${e.title}`)))));
}
