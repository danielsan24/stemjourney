// W3: the journey map. One picture, words over it, and on top the trail the child has coloured, stamps, drawings
// and a link for every circle. One finger moves, two zoom; buttons, double tap and keys do the same.
import { h, ctx, loadJSON, t, on, link, episode, say } from './core.js';
import { store } from './store.js';
import * as notes from './notes.js';
import { s, state, stateWord, suggest, stamp } from './progress.js';

const B = 4;                    // the stage is drawn at 4 px per mm, then scaled
const START = 3.6, MAX = 12;    // px per mm on the screen
let view = null;                // where the child was: {k, x, y} = scale and the map point in the middle
let api = null;

export async function render(root, params) {
  const m = await loadJSON(`data/${ctx.dir}/map.json`);
  const [, , W, H] = m.vb;
  const byId = new Map(m.stations.map(x => [x.id, x]));
  let k = 1, tx = 0, ty = 0, selected = '', next = '', field = null, alive = true, turn = 0;

  const overlay = s('svg', { viewBox: m.vb.join(' '), width: W * B, height: H * B, class: 'map-svg', role: 'group', 'aria-label': t('map.label') });
  const mask = s('mask', { id: 'sj-map-mask', maskUnits: 'userSpaceOnUse', x: 0, y: 0, width: W, height: H },
    s('rect', { width: W, height: H, fill: '#fff' }), m.stations.map(c => s('circle', { cx: c.x, cy: c.y, r: c.r + .2, fill: '#000' })));
  const trail = s('g', { class: 'map-trail', mask: 'url(#sj-map-mask)', 'aria-hidden': 'true' });
  const words = s('g', { class: 'map-words', 'aria-hidden': 'true' });
  words.innerHTML = m.text;
  const marks = s('g', { 'aria-hidden': 'true' });
  const links = s('g');
  overlay.append(s('defs', null, mask), trail, words, marks, links);
  const stage = h('div.map-stage', { style: `width:${W * B}px;height:${H * B}px` },
    h('img.map-base', { src: m.src, alt: '', width: W * B, height: H * B, decoding: 'async', draggable: 'false' }), overlay);
  const port = h('div.map-port', { tabindex: 0, role: 'region', 'aria-label': t('map.label'), 'aria-describedby': 'map-help' }, stage);
  const count = h('p.map-count');
  const card = h('aside.map-card', { hidden: true, 'aria-live': 'polite' });
  const tool = (label, text, fn) => h('button.map-tool', { type: 'button', 'aria-label': label, onclick: fn }, text);
  const tools = h('div.map-tools', { role: 'toolbar', 'aria-label': t('map.tools') },
    tool(t('map.zoom_out'), '−', () => zoomBy(1 / 1.5)), tool(t('map.zoom_in'), '+', () => zoomBy(1.5)),
    tool(t('map.whole'), t('map.whole'), () => whole()), tool(t('map.mine'), t('map.mine'), () => { const c = byId.get(next) || m.stations[0]; centre(c.x, c.y, START, true); }));
  const wrap = h('div.map-wrap', null,
    h('div.map-head', null, h('h1', null, t('map.title')), count, tools),
    h('p.sr', { id: 'map-help' }, t('map.help')),
    h('div.map-body', null, port, card));
  root.append(wrap);

  // ---------------------------------------------------------------- pan and zoom
  const size = () => [port.clientWidth, port.clientHeight];
  const fit = () => { const [w, hh] = size(); return Math.min(w / W, hh / H) || 1; };
  function apply() {
    const [w, hh] = size(), sw = W * k, sh = H * k;
    tx = sw <= w ? (w - sw) / 2 : Math.min(24, Math.max(w - sw - 24, tx));
    ty = sh <= hh ? (hh - sh) / 2 : Math.min(24, Math.max(hh - sh - 24, ty));
    stage.style.transform = `translate(${tx}px,${ty}px) scale(${k / B})`;
    port.dataset.k = k.toFixed(3);
    if (w) view = { k, x: (w / 2 - tx) / k, y: (hh / 2 - ty) / k };
  }
  let glideTimer = 0;
  function glide(on) {
    clearTimeout(glideTimer);
    stage.classList.toggle('glide', on && !matchMedia('(prefers-reduced-motion: reduce)').matches);
    if (on) glideTimer = setTimeout(() => stage.classList.remove('glide'), 350);
  }
  const clampK = v => Math.min(MAX, Math.max(Math.min(fit(), START), v));
  function zoomAt(nk, px, py, smooth) {
    nk = clampK(nk);
    tx = px - (px - tx) * nk / k; ty = py - (py - ty) * nk / k; k = nk;
    glide(!!smooth); apply();
  }
  const zoomBy = f => { const [w, hh] = size(); zoomAt(k * f, w / 2, hh / 2, true); };
  function centre(x, y, nk = k, smooth) {
    const [w, hh] = size();
    k = clampK(nk); tx = w / 2 - x * k; ty = hh / 2 - y * k;
    glide(!!smooth); apply();
  }
  const whole = () => centre(W / 2, H / 2, fit(), true);

  const pts = new Map();
  let moved = 0, downAt = null, lastTap = { t: 0, x: 0, y: 0 };
  const local = e => { const r = port.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; };
  port.addEventListener('pointerdown', e => {
    if (e.pointerType === 'mouse' && e.button) return;
    if (!pts.size) { moved = 0; downAt = local(e); }
    pts.set(e.pointerId, local(e));
    if (pts.size > 1) moved = 99;
    glide(false); stage.classList.add('moving');
  });
  port.addEventListener('pointermove', e => {
    const old = pts.get(e.pointerId);
    if (!old) return;
    const p = local(e);
    if (pts.size === 1) {
      moved = Math.max(moved, Math.hypot(p.x - downAt.x, p.y - downAt.y));
      if (moved > 8) {
        if (!port.hasPointerCapture(e.pointerId)) port.setPointerCapture(e.pointerId);
        tx += p.x - old.x; ty += p.y - old.y; pts.set(e.pointerId, p); apply();
      }
      return;
    }
    const [a0, b0] = [...pts.values()];
    pts.set(e.pointerId, p);
    const [a1, b1] = [...pts.values()];
    const mid = (a, b) => ({ x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 }), dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y) || 1;
    const c0 = mid(a0, b0), c1 = mid(a1, b1);
    tx += c1.x - c0.x; ty += c1.y - c0.y;
    zoomAt(k * dist(a1, b1) / dist(a0, b0), c1.x, c1.y);
  });
  const up = e => {
    if (!pts.delete(e.pointerId)) return;
    if (!pts.size) stage.classList.remove('moving');
    if (e.type === 'pointerup' && !pts.size && moved <= 8 && !e.target.closest('a')) {
      const p = local(e), now = performance.now();
      if (now - lastTap.t < 350 && Math.hypot(p.x - lastTap.x, p.y - lastTap.y) < 40) { zoomAt(k * 2, p.x, p.y, true); lastTap.t = 0; }
      else lastTap = { t: now, x: p.x, y: p.y };
    }
  };
  port.addEventListener('pointerup', up);
  port.addEventListener('pointercancel', up);
  port.addEventListener('click', e => {
    if (e.detail === 0) return;                                    // the keyboard: let the link work
    if (moved > 8) { e.preventDefault(); e.stopPropagation(); return; }
    const a = e.target.closest('a[data-r]');
    if (a && 2 * a.dataset.r * k < 46) { e.preventDefault(); centre(+a.dataset.x, +a.dataset.y, START, true); }   // too small to aim at: zoom first
  }, true);
  port.addEventListener('wheel', e => { e.preventDefault(); const p = local(e); zoomAt(k * Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0015)), p.x, p.y); }, { passive: false });
  port.addEventListener('dragstart', e => e.preventDefault());
  port.addEventListener('keydown', e => {
    const step = { ArrowLeft: [60, 0], ArrowRight: [-60, 0], ArrowUp: [0, 60], ArrowDown: [0, -60] }[e.key];
    if (step) { tx += step[0]; ty += step[1]; apply(); e.preventDefault(); }
    else if (e.key === '+' || e.key === '=') zoomBy(1.4);
    else if (e.key === '-') zoomBy(1 / 1.4);
    else if (e.key === '0') whole();
    else if (e.key === 'Escape' && selected) location.hash = link('map');
  });
  port.addEventListener('scroll', () => { port.scrollLeft = port.scrollTop = 0; });
  port.addEventListener('focusin', e => {                         // a circle reached with the keyboard comes into view
    const a = e.target.closest('a[data-r]');
    if (!a || !a.matches(':focus-visible')) return;
    const [w, hh] = size(), x = tx + a.dataset.x * k, y = ty + a.dataset.y * k, r = a.dataset.r * k;
    if (x - r < 0 || x + r > w || y - r < 0 || y + r > hh) centre(+a.dataset.x, +a.dataset.y, Math.max(k, 48 / (2 * a.dataset.r)), true);
  });

  // ---------------------------------------------------------------- circles, stamps, drawings
  const anchor = (id, x, y, r, label, href, cls) => s('a', { href, class: cls, 'data-ep': id, 'data-x': x, 'data-y': y, 'data-r': r, 'aria-label': label },
    s('circle', { cx: x, cy: y, r, class: 'hit' }));

  async function paint() {
    const me = ++turn;
    const all = await store.allProgress();
    const drawings = new Map();
    if (notes.inkImage) await Promise.all(m.stations.map(async c => {
      try { const d = await notes.inkImage(c.id, 'map.ink'); if (d) drawings.set(c.id, d); } catch (e) { console.error(e); }
    }));
    if (me !== turn || !alive) return;
    next = suggest(all)?.id || '';
    trail.replaceChildren(...m.trail.filter(x => all.get(x.to)?.doneAt).map(x => s('path', { d: x.d, class: 'done', 'data-to': x.to })));
    const focused = document.activeElement?.closest?.('.map-svg a')?.dataset.ep;
    const g = [], a = [];
    for (const c of [...m.stations].sort((p, q) => p.n - q.n)) {
      const e = episode(c.id);
      if (!e) continue;
      const p = all.get(c.id), st = state(c.id, p), d = drawings.get(c.id), at = `translate(${c.x} ${c.y})`;
      if (d) {
        d.setAttribute('x', -c.r + .8); d.setAttribute('y', -c.r + .8); d.setAttribute('width', 2 * c.r - 1.6); d.setAttribute('height', 2 * c.r - 1.6);
        g.push(s('g', { transform: at, class: 'drawing', 'data-ep': c.id }, s('g', { style: 'clip-path:circle(50%);' }, d)));
      }
      if (st === 'done') g.push(s('g', { transform: d ? `translate(${c.x} ${c.y - c.r * .62}) scale(.45)` : at, 'data-stamp': c.id }, stamp(p.doneAt)));
      if (st === 'started') g.push(s('circle', { cx: c.x, cy: c.y, r: c.r - 1.4, class: 'ring started' }));
      if (c.id === next) {
        g.push(s('circle', { cx: c.x, cy: c.y, r: d ? c.r + .4 : c.r - 2, class: 'ring next' }));   // never over the child's drawing
        if (!d) {
          const word = t(st === 'started' ? 'map.go_on' : 'map.next');
          g.push(s('text', { x: c.x, y: c.y + 2.2, class: 'next-word', 'text-anchor': 'middle', 'font-size': Math.min(5.6, 42 / Math.max(6, word.length)) }, word));
        }
      }
      if (c.id === selected) g.push(s('circle', { cx: c.x, cy: c.y, r: c.r - 1, class: 'ring selected' }));
      const label = [t('map.station', { n: c.n, title: e.title }), stateWord(st), c.id === next ? t('map.next') : ''].filter(Boolean).join('. ');
      const node = anchor(c.id, c.x, c.y, c.r, label, link('map', c.id), 'station ' + st);
      if (c.id === selected) node.setAttribute('aria-current', 'true');
      a.push(node);
    }
    // side circles of the map that have an activity card: the circle opens the card
    for (const x of ctx.ed.extras) {
      const txt = [...words.querySelectorAll('text')].find(n => n.textContent.trim() === x.id);
      if (!txt) continue;
      const cx = +txt.getAttribute('x') + 3.35, cy = +txt.getAttribute('y') - 1.2;
      if (all.get(x.id)?.doneAt) g.push(s('circle', { cx, cy, r: 6.6, class: 'ring card-done' }));
      a.push(anchor(x.id, cx, cy, 6.6, t('map.side', { title: x.title }) + '. ' + stateWord(state(x.id, all.get(x.id))), link(x.id), 'side'));
    }
    marks.replaceChildren(...g);
    links.replaceChildren(...a);
    if (focused) links.querySelector(`a[data-ep="${focused}"]`)?.focus({ preventScroll: true });
    count.textContent = t('map.count', { done: ctx.ed.episodes.filter(e => all.get(e.id)?.doneAt).length, total: ctx.ed.episodes.length });
  }

  // ---------------------------------------------------------------- the card of one circle
  async function closeDrawing() {
    if (!field) return;
    const f = field; field = null;
    card.classList.remove('drawing');
    try { await f.destroy(); await store.flush(); } catch (e) { console.error(e); }
  }
  async function showCard() {
    await closeDrawing();
    const c = byId.get(selected), e = c && episode(selected);
    if (!e) { card.hidden = true; card.replaceChildren(); return; }
    const st = state(e.id, await store.progress(e.id)), place = ctx.ed.places[e.arc]?.place || '';
    const draw = h('div.map-draw');
    const drawBtn = notes.inkField && h('button.btn.alt', { type: 'button', 'aria-expanded': 'false', onclick: async () => {
      if (field) { await closeDrawing(); drawBtn.setAttribute('aria-expanded', 'false'); drawBtn.textContent = t('map.draw'); draw.replaceChildren(); paint(); return; }
      card.classList.add('drawing');
      await store.loadEpisode(e.id);
      field = await notes.inkField(draw, { ep: e.id, fid: 'map.ink', vb: [0, 0, 32, 32], round: true });
      drawBtn.setAttribute('aria-expanded', 'true'); drawBtn.textContent = t('map.draw_done');
    } }, t('map.draw'));
    card.replaceChildren(
      h('div.map-card-head', null,
        h('p.map-card-where', null, t('map.where', { n: c.n, place })),
        h('a.map-close', { href: link('map'), 'aria-label': t('map.close') }, '×')),
      h('h2', null, e.title),
      h('p.map-q', null, e.q),
      h('p.map-state', null, h('span.state-chip', { 'data-state': st }, stateWord(st))),
      h('div.map-card-actions', null,
        h('a.btn', { href: link(e.id), 'data-open': e.id }, t('map.open')),
        drawBtn),
      draw);
    card.hidden = false;
  }

  // ---------------------------------------------------------------- size
  function layout() {
    const nav = document.getElementById('nav')?.getBoundingClientRect();
    const below = nav && nav.top > innerHeight / 2 ? innerHeight - nav.top : 0;
    const top = wrap.getBoundingClientRect().top + scrollY;
    wrap.style.height = Math.max(340, innerHeight - top - below - 4) + 'px';
  }
  let was = [0, 0];
  const ro = new ResizeObserver(() => {
    const [w, hh] = size();
    if (!w || !hh || !view) return;
    if (was[0] !== w || was[1] !== hh) { was = [w, hh]; centre(view.x, view.y, view.k); }
  });
  const resize = () => layout();
  addEventListener('resize', resize);

  async function select(id) {
    selected = byId.has(id) ? id : '';
    await showCard();
    await paint();
    if (selected) {
      const c = byId.get(selected);
      was = size();
      centre(c.x, c.y, Math.max(k, 3), true);
      say(t('map.station', { n: c.n, title: episode(c.id)?.title || '' }));
    }
  }

  layout();
  requestAnimationFrame(layout);             // once the frame around it has its place
  selected = byId.has(params.id) ? params.id : '';
  await showCard();
  await paint();
  layout();
  was = size();
  const at = byId.get(selected) || (!view && byId.get(next));
  if (at) centre(at.x, at.y, selected ? Math.max(view?.k || START, 3) : START);
  else if (view) centre(view.x, view.y, view.k);
  else centre(m.stations[0].x, m.stations[0].y, START);
  ro.observe(port);

  let timer = 0;
  const later = () => { clearTimeout(timer); timer = setTimeout(paint, 120); };
  const offs = [on('progress:changed', later), on('profile:changed', () => { select(selected); }),
    on('note:changed', e => { if (e.detail.fid === 'map.ink') later(); })];
  api = { select };
  return () => {
    alive = false; api = null;
    offs.forEach(f => f());
    clearTimeout(timer); ro.disconnect(); removeEventListener('resize', resize);
    closeDrawing();
  };
}

export function update(params) { api?.select(params.id); }
