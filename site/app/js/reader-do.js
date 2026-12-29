// Step by step. Every screen of a page carries that page's safety lines in full, next to the step or under it.
import { h, t, ctx, link, say, on } from './core.js';
import { hydrate } from './notes.js';
import { draw, stepCard, stepTools } from './reader-blocks.js';
import * as tts from './reader-voice.js';

const holdsSteps = b => b.kind === 'steps' || [...(b.blocks || []), ...(b.items || []).flatMap(i => i?.blocks || [])].some(holdsSteps);
/** steps that stand inside a box or a column come out to the page's own row of blocks, in the printed order */
function unfold(blocks) {
  return blocks.flatMap(b => {
    if (b.kind === 'steps') {
      const out = [];
      let row = null;
      for (const i of b.items) {
        if (!i.key && i.blocks.some(holdsSteps)) { row = null; out.push(...unfold(i.blocks)); continue; }
        if (!row) out.push(row = { ...b, items: [] });
        row.items.push(i);
      }
      return out;
    }
    if (!holdsSteps(b)) return [b];
    const inner = unfold(b.blocks || b.items.flatMap(i => i.blocks));
    return b.title ? [{ t: 'head', id: `${b.id}t`, level: 3, html: b.title }, ...inner] : inner;
  });
}

/** the screens of an episode: [{ key, page, step?, blocks?, lead, rest }]; every block of the instruction pages is on one of
    them. With each step stand ALL the words of its page that are not another step's: lead = what goes with this step
    (what is printed above it, the nearest first, and what follows its row of steps up to the next heading, such as
    "A part cracks? Stop."), rest = what the page says about other things. tools/app/e2e/steps.py proves it. */
export function screens(data) {
  const out = [];
  for (const s of data.sections.filter(x => x.blocks.some(holdsSteps) || x.role === 'instructions' || x.role === 'result')) {
    const all = unfold(s.blocks), has = all.some(b => b.kind === 'steps');
    let wait = [], k = 0;
    const flush = tag => { if (wait.some(b => b.t !== 'head')) { out.push({ key: `${s.id}${tag}`, page: s.page, blocks: wait, lead: [], rest: [] }); wait = []; } };
    all.forEach((b, at) => {
      if (b.kind !== 'steps') { wait.push(b); return; }
      flush(k++ ? `m${k}` : 'a');
      let end = at + 1;
      while (end < all.length && all[end].t !== 'head' && all[end].kind !== 'steps') end++;
      const from = all.slice(0, at).findLastIndex(x => x.kind === 'steps' || x.t === 'head') + 1, plain = x => x.kind !== 'steps';
      const start = from && all[from - 1].t === 'head' ? from - 1 : from;
      const lead = [...all.slice(start, at), ...all.slice(at + 1, end).filter(x => x.t === 'text'), ...all.slice(0, start).filter(plain)];
      const rest = [...all.slice(at + 1, end).filter(x => x.t !== 'text'), ...all.slice(end).filter(plain)];
      let loose = wait;                                         // a heading alone goes with the first step
      wait = [];
      for (const i of b.items) {
        if (!i.key) { loose.push(...i.blocks); continue; }      // a picture or a line that stands before its step
        out.push({ key: i.key, page: s.page, step: i, before: loose, lead, rest });
        loose = [];
      }
      if (loose.length) out.at(-1).after = loose;
    });
    if (wait.length) out.push({ key: `${s.id}${has ? 'z' : 'a'}`, page: s.page, blocks: wait, lead: [], rest: [] });
  }
  // words that stand loose in a row of steps ("Stiff lid? A grown-up ...") are the page's words too: every step has them
  for (const x of out) {
    if (!x.step) continue;
    const mine = new Set([...(x.before || []), ...(x.after || [])]);
    x.lead = [...x.lead, ...out.filter(y => y.step && y.page === x.page).flatMap(y => [...(y.before || []), ...(y.after || [])]).filter(b => b.t !== 'fig' && !mine.has(b) && !x.lead.includes(b))];
  }
  return out;
}

/** the words of blocks (a picture with a caption comes along); other pictures and frames to draw in stay on the screen that holds the block itself */
export const wordsOf = bs => bs.flatMap(b => (b.t === 'fig' && b.cap) || ['head', 'text', 'list', 'table', 'box'].includes(b.t) ? [b] : b.t === 'group' ? wordsOf(b.blocks) : b.t === 'grid' ? b.items.flatMap(i => wordsOf(i.blocks)) : []);

export async function doView(root, S, at) {
  const list = screens(S.data), steps = list.filter(x => x.step);
  let i = 0, bound = null, dead = false;
  const stage = h('div.do-stage', { lang: S.data.lang }), bar = h('div.do-bar'), here = h('div.do-bar.in-flow');
  root.append(h('div.do-view', null, stage, bar));

  /** a second showing of a block: its places to write stay on the page's own screen */
  const copy = bs => bs.map(b => {
    const e = draw(b, S);
    e.querySelectorAll('[data-nf]').forEach(f => { f.removeAttribute('data-nf'); f.textContent = f.dataset.nk === 'blank' ? '___' : ''; });
    e.querySelectorAll('.write,.do-link').forEach(f => f.remove());
    [e, ...e.querySelectorAll('[id],[data-ink]')].forEach(f => { f.removeAttribute('id'); f.removeAttribute('data-ink'); });
    return e;
  });
  async function show(k, focus = true) {
    i = Math.max(0, Math.min(list.length - 1, k));
    const x = list[i];
    bound?.destroy(); bound = null;
    const lead = wordsOf(x.lead), rest = wordsOf(x.rest), rules = lead.some(b => b.t !== 'head');
    // on a phone the order is: the step, what always goes with it, then "Done" and "Next", then the rest of the page
    const main = x.step
      ? h('div.do-main', null,
        h('div.do-step', null, (x.before || []).map(b => draw(b, S)), stepCard(x.step, S, true), (x.after || []).map(b => draw(b, S))),
        rules && h('aside.do-lead', { 'aria-label': t('reader.do_lead') }, h('h2.do-lead-title', { lang: ctx.lang }, t('reader.do_lead')), copy(lead)),
        h('div.do-act', { 'data-step': x.key }, stepTools(x.step, S), here),
        rest.length > 0 && h('aside.do-rest', { 'aria-label': t('reader.page', { n: x.page }) }, h('h2.do-lead-title', { lang: ctx.lang }, t('reader.page', { n: x.page })), copy(rest)))
      : h('div.do-main.pagepart', null, x.blocks.map(b => draw(b, S)), here);
    stage.replaceChildren(h(rules || rest.length ? 'div.do-screen.with-lead' : 'div.do-screen', { 'data-key': x.key }, main));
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
    // a phone has the buttons at the end of the screen's words, a tablet in a bar at the bottom edge (reader.css shows one)
    for (const el of [bar, here]) el.replaceChildren(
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
