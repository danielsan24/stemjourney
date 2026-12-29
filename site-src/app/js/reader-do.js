// Step by step. Every screen of a page carries that page's safety lines in full, next to the step or under it.
import { h, t, ctx, link, say, on } from './core.js';
import { hydrate } from './notes.js';
import { draw, doneButton, timers } from './reader-blocks.js';
import { store } from './store.js';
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
  // first what the booklet has before the steps: what you need and the Grown-up check, whole (a card lists them on its cover)
  for (const s of data.sections.filter(x => x.role === 'adult' || (data.card && x.role === 'cover'))) out.push({ key: `${s.id}g`, page: s.page, adult: true, blocks: s.blocks, lead: [], rest: [] });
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

/** the blocks with words (a picture with a caption comes along), live: the same places to write, with what is in them.
    Other pictures and frames to draw in stay on the screen that holds the block itself */
export const wordsOf = bs => bs.flatMap(b => (b.t === 'fig' && b.cap) || ['head', 'text', 'list', 'table', 'box'].includes(b.t) ? [b] : b.t === 'group' ? wordsOf(b.blocks) : b.t === 'grid' ? b.items.flatMap(i => wordsOf(i.blocks)) : []);

/** the order beside a step: bans and dangers first (generator: care 2; every Grown-up box), then the other rules (care 1), then the page's other words;
    within each, what stands nearest to the step first. A heading goes in front of the first of its words. */
export function ordered(blocks) {
  const groups = [];
  for (const b of blocks) { if (b.t === 'head' || !groups.length) groups.push({ head: b.t === 'head' ? b : null, list: [] }); if (b.t !== 'head') groups.at(-1).list.push(b); }
  const care = [], more = [];
  const used = new Set(), put = (out, g, list) => { if (!list.length) return; if (g.head && !used.has(g)) out.push(g.head); used.add(g); out.push(...list); };
  const grade = b => b.kind === 'grown-up' ? 2 : b.care || 0;
  for (const n of [2, 1]) for (const g of groups) put(care, g, g.list.filter(b => grade(b) === n));
  for (const g of groups) { put(more, g, g.list.filter(b => !grade(b))); if (g.head && !used.has(g)) more.push(g.head); }
  return { care, more };
}

export async function doView(root, S, at) {
  const list = screens(S.data), steps = list.filter(x => x.step), wide = matchMedia('(min-width:900px) and (min-height:501px)');
  let i = 0, bound = null, dead = false, turn = 0;
  const stage = h('div.do-stage', { lang: S.data.lang }), bar = h('div.do-bar', { lang: ctx.lang });
  root.append(h('div.do-view', null, stage, bar));

  const draws = bs => (bs || []).map(b => draw(b, S));
  /** a part of the screen that scrolls by itself, always above the bar; a sign at its lower edge says that there is more */
  function pane(cls, ...kids) {
    const box = h(`div.do-pane${cls}`, { tabindex: 0 }, kids), sign = h('button.do-more', { type: 'button', lang: ctx.lang, hidden: true, onclick: () => box.scrollBy({ top: box.clientHeight * .8, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }) }, t('reader.more_below'), ' ↓');
    const see = () => { sign.hidden = box.scrollHeight - box.clientHeight - box.scrollTop < 12; };
    box.addEventListener('scroll', see, { passive: true });
    const ro = new ResizeObserver(see); ro.observe(box); [...box.children].forEach(c => ro.observe(c));
    return h('div.do-frame', null, box, sign);
  }
  async function show(k, focus = true) {
    i = Math.max(0, Math.min(list.length - 1, k));
    const x = list[i], me = ++turn;
    bound?.destroy(); bound = null;
    let panes;
    if (!x.step) panes = [pane('.pagepart', draws(x.blocks))];
    else {
      const { care, more } = ordered(wordsOf(x.lead)), rest = wordsOf(x.rest), pics = b => b.t === 'fig', st = x.step;
      const said = h('article.step.big', { id: `step-${x.key}`, 'data-step': x.key }, draws(st.blocks.filter(b => !pics(b))), st.timers && h('div.step-tools', { lang: ctx.lang }, timers(st, S)));
      const pic = h('div.do-pic', null, draws(x.before), draws(st.blocks.filter(pics)), draws(x.after));
      const lead = care.some(b => b.t !== 'head') && h('aside.do-lead', { 'aria-label': t('reader.do_lead') }, h('h2.do-lead-title', { lang: ctx.lang }, t('reader.do_lead')), draws(care));
      const others = [...more, ...rest];
      const page = others.length > 0 && h('aside.do-rest', { 'aria-label': t('reader.page', { n: x.page }) }, h('h2.do-lead-title', { lang: ctx.lang }, t('reader.page', { n: x.page })), draws(others));
      // tablet: the step on the left, the words of its page on the right. Phone: one column, the rules right under the step's words
      panes = wide.matches ? [pane('.do-step', pic, said), (lead || page) && pane('.do-side', lead, page)] : [pane('.do-one', said, lead, pic, page)];
    }
    stage.replaceChildren(h('div.do-screen', { 'data-key': x.key }, h('div.do-main', null, panes)));
    const hash = link(S.ep, `do-${x.key}`);
    if (location.hash !== hash) history.replaceState(history.state, '', hash);
    controls();
    window.scrollTo(0, 0);
    if (S.progress.place !== `do-${x.key}` && focus) store.patchProgress(S.ep, { place: `do-${x.key}` });
    const b = await hydrate(stage, { ep: S.ep, dir: S.dir });
    if (dead || me !== turn) b.destroy(); else bound = b;
    tts.follow(() => [...(x.step ? x.step.blocks : x.blocks)].filter(b => b.t === 'text').map(b => ({ html: b.html, lang: S.data.lang })));
    if (focus) say(x.step ? t('reader.step_of', { n: x.step.step, all: steps.length }) : '');
  }
  function controls() {
    const x = list[i], done = steps.filter(s => S.progress.steps?.[s.key]).length;
    bar.replaceChildren(
      h('button.btn.alt', { type: 'button', disabled: i === 0, onclick: () => show(i - 1) }, t('reader.back')),
      h('div.do-where', null, h('span', null, x.step ? t('reader.step', { n: x.step.step }) : t('reader.page', { n: x.page })),
        h('progress', { max: steps.length, value: done, 'aria-label': t('reader.steps_done', { n: done, all: steps.length }) }), h('span.do-count', null, t('reader.steps_done', { n: done, all: steps.length }))),
      x.step ? doneButton(x.step, S) : '',
      i < list.length - 1 ? h('button.btn', { type: 'button', onclick: () => show(i + 1) }, t('reader.next')) : h('a.btn', { href: link(S.ep, after(S)) }, t(S.data.card ? 'reader.mode_book' : 'reader.do_end')));
  }
  const find = k => list.findIndex(x => x.key === k || x.step?.also?.includes(k));
  const goTo = k => show(Math.max(0, k === 'start' ? first() : find(k)));
  /** where "Step by step" opens: at the first page for the grown-up; after a pause at the first step that is not ticked */
  const first = () => { const p = S.progress.steps || {}, j = Object.keys(p).length ? list.findIndex(x => x.step && !p[x.key]) : 0; return Math.max(0, j); };
  const keys = e => { if (e.target.closest('input,textarea,dialog,[contenteditable],canvas,[role=radio]')) return; if (e.key === 'ArrowRight' && i < list.length - 1) show(i + 1); if (e.key === 'ArrowLeft' && i) show(i - 1); };
  const turned = () => show(i, false);
  addEventListener('keydown', keys); wide.addEventListener('change', turned);
  const off = on('progress:changed', () => setTimeout(() => !dead && controls(), 30));
  await show(at === 'start' ? first() : Math.max(0, find(at)), false);
  return { goTo, destroy() { dead = true; bound?.destroy(); off(); removeEventListener('keydown', keys); wide.removeEventListener('change', turned); tts.follow(null); } };
}
const after = S => (S.data.sections.find(s => s.role === 'comic2') || S.data.sections.find(s => s.role === 'result') || S.data.sections.at(-1)).id;
