import { h, t, ctx, loadJSON } from './core.js';
export async function render(root) {
  const d = await loadJSON(`data/${ctx.dir}/safety.json`);
  root.append(h('article.prose.safety', { html: d.html }), h('p', null, h('a.btn.alt', { href: ctx.ed.files.safety.u }, t('reader.safety_pdf'))));
}
