// STUB (W3)
import { h, ctx, loadJSON } from './core.js';
export async function render(root) { const m = await loadJSON(`data/${ctx.dir}/map.json`); root.append(h('img', { src: m.src, alt: '', style: 'width:100%' })); }
