// Step by step. Every screen of a page carries that page's safety lines in full, next to the step or under it.
import { h, t, ctx, link, say, on } from './core.js';
import { hydrate } from './notes.js';
import { draw, stepCard, walk } from './reader-blocks.js';
import * as tts from './reader-voice.js';

/** the screens of an episode: [{ key, page, step?, blocks?, lead }] ; every block of the instruction pages is on one of them */
export function screens(data) {
  const out = [];
  for (const s of data.sections.filter(x => x.blocks.some(b => b.kind === 'steps') || x.role === 'instructions' || x.role === 'result')) {
    let rest = [];
    const at = s.blocks.findIndex(b => b.kind === 'steps');
    const lead = at < 0 ? [] : s.blocks.slice(0, at), flush = tag => { if (rest.length) out.push({ key: `${s.id}${tag}`, page: s.page, blocks: rest, lead: tag === 'a' ? [] : lead }); rest = []; };
    let n = 0;
    for (const b of s.blocks) {
      if (b.kind !== 'steps') { rest.push(b); continue; }
      flush(n++ ? `m${n}` : 'a');
      let loose = [];
      for (const i of b.items) {
        if (!i.key) { loose.push(...i.blocks); continue; }      // a picture or a line that stands before its step
        out.push({ key: i.key, page: s.page, step: i, before: loose, lead });
        loose = [];
      }
      if (loose.length) out.at(-1).after = loose;
    }
    flush(at < 0 ? 'a' : 'z');
  }
  return out;
}

export async function doView(root, S, at) {
  const list = screens(S.data), steps = list.filter(x => x.step);
  let i = 0, bound = null, dead = false;
  const stage = h('div.do-stage', { lang: S.data.lang }), bar = h('div.do-bar');
  root.append(h('div.do', null, stage, bar));

  /** the words of the page before its steps, whole; only its pictures, tables and heading stay on the page's first screen */
  const words = bs => bs.flatMap(b => ['text', 'list', 'box'].includes(b.t) ? [b] : b.t === 'group' ? words(b.blocks) : b.t === 'grid' && b.kind !== 'steps' ? b.items.flatMap(i => words(i.blocks)) : []);
  async function show(k, focus = true) {
    i = Math.max(0, Math.min(list.length - 1, k));
    const x = list[i];
    bound?.destroy(); bound = null;
    const main = x.step
      ? h('div.do-main', null, (x.before || []).map(b => draw(b, S)), stepCard(x.step, S, true), (x.after || []).map(b => draw(b, S)))
      : h('div.do-main.pagepart', null, x.blocks.map(b => draw(b, S)));
    const lead = words(x.lead);
    const side = x.step && lead.length ? h('aside.do-lead', { 'aria-label': t('reader.do_lead') }, h('h2.do-lead-title', { lang: ctx.lang }, t('reader.do_lead')), lead.map(b => draw(b, S))) : null;
    side?.querySelectorAll('[data-nf]').forEach(e => { e.removeAttribute('data-nf'); e.textContent = '___'; });   // the field itself is on the page's first screen
    side?.querySelectorAll('[id]').forEach(e => e.removeAttribute('id'));
    stage.replaceChildren(h(side ? 'div.do-screen.with-lead' : 'div.do-screen', { 'data-key': x.key }, main, side));
    const hash = link(S.ep, `do-${x.key}`);
    if (location.hash !== hash) history.replaceState(null, '', hash);
    controls();
    window.scrollTo(0, 0);
    const b = await hydrate(stage, { ep: S.ep, dir: S.dir });
    if (dead) b.destroy(); else bound = b;
    tts.follow(() => [...(x.step ? x.step.blocks : x.blocks)].filter(b => b.t === 'text').map(b => ({ html: b.html, lang: S.data.lang })));
    if (focus) say(x.step ? t('reader.step_of', { n: x.step.step, all: steps.length }) : '');
  }
  function controls() {
    const x = list[i], done = steps.filter(s => S.progress.steps?.[s.key]).length;
    bar.replaceChildren(
      h('button.btn.alt', { type: 'button', disabled: i === 0, onclick: () => show(i - 1) }, t('reader.back')),
      h('div.do-where', null, h('span', null, x.step ? t('reader.step', { n: x.step.step }) : t('reader.page', { n: x.page })),
        h('progress', { max: steps.length, value: done, 'aria-label': t('reader.steps_done', { n: done, all: steps.length }) }), h('span.do-count', null, t('reader.steps_done', { n: done, all: steps.length }))),
      i < list.length - 1 ? h('button.btn', { type: 'button', onclick: () => show(i + 1) }, t('reader.next')) : h('a.btn', { href: link(S.ep, after(S)) }, t('reader.do_end')));
  }
  const goTo = k => { const j = list.findIndex(x => x.key === k || x.step?.also?.includes(k)); show(j < 0 ? list.findIndex(x => x.step) : j); };
  const keys = e => { if (e.target.closest('input,textarea,dialog,[contenteditable],canvas')) return; if (e.key === 'ArrowRight' && i < list.length - 1) show(i + 1); if (e.key === 'ArrowLeft' && i) show(i - 1); };
  addEventListener('keydown', keys);
  const off = on('progress:changed', () => setTimeout(() => !dead && controls(), 30));
  const j = list.findIndex(x => x.key === at || x.step?.also?.includes(at));
  // a start at the page's first step opens the page's own words first
  const first = j > 0 && list[j].step && list[j - 1].key === `p${list[j].page}a` && !S.progress.steps?.[list[j].key] ? j - 1 : j;
  await show(first < 0 ? 0 : first, false);
  return { goTo, destroy() { dead = true; bound?.destroy(); off(); removeEventListener('keydown', keys); tts.follow(null); } };
}
const after = S => (S.data.sections.find(s => s.role === 'comic2') || S.data.sections.find(s => s.role === 'result') || S.data.sections.at(-1)).id;
