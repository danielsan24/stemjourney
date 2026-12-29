// Drawing on a picture: Ink (one canvas over one picture), its tool bar, the full-screen drawing view, and a small question box.
// A drawing is {v:1, w, h, strokes:[{t, c, s, p:[x,y,pressure, ...]}], fills:[{x, y, c, n}]}, in mm from the picture's top left
// corner; n = how many strokes were there when the area was filled, so everything is painted again in the same order.
import { h, t, on, emit, pref, say } from './core.js';
import { grid, canvas, picture, area, patch } from './colour.js';

/* ---- small shared parts */
const P = {
  pen: 'M4 20l1-4L16 5l3 3L8 19z M14 7l3 3', marker: 'M9 21h6M8 17h8v-5l-2-3V4l-4-1.5V9l-2 3z', fill: 'M5 11l7-7 8 8-7 7z M5 11h14 M12 4L9.5 1.5 M21 15c1.5 2 2 3 2 4a2 2 0 0 1-4 0c0-1 .5-2 2-4z',
  erase: 'M8 20l-5-5L14 4l6 6L10 20z M8 10l6 6 M10 20h11', undo: 'M9 5L4 10l5 5 M4 10h10a6 6 0 0 1 0 12h-3', redo: 'M15 5l5 5-5 5 M20 10H10a6 6 0 0 0 0 12h3',
  clear: 'M4 7h16 M9 7V4h6v3 M6 7l1 13h10l1-13 M10 11v5 M14 11v5', big: 'M14 4h6v6 M20 4l-7 7 M10 20H4v-6 M4 20l7-7', plus: 'M12 5v14 M5 12h14', minus: 'M5 12h14',
  done: 'M4 13l5 5L20 6', finger: 'M9 12V5a2 2 0 0 1 4 0v6l5 1.5a2 2 0 0 1 1.4 2.4L18 21H10l-5-6a1.7 1.7 0 0 1 2.6-2.2L9 14', close: 'M5 5l14 14 M19 5L5 19',
};
export const icon = n => h('span.ic', { 'aria-hidden': 'true', html: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="${P[n]}"/></svg>` });

/** ask({title, text, body, actions:[{label, value, kind}]}) -> the value of the pressed button, null when closed */
export function ask({ title, text, body, actions }) {
  return new Promise(ok => {
    let out = null;
    const d = h('dialog.nt-ask', { 'aria-label': title }, h('h2', null, title), text && h('p', null, text), body,
      h('div.nt-row', null, actions.map(a => h(`button.nt-btn${a.kind ? '.' + a.kind : ''}`, { type: 'button', onclick: () => { out = a.value; d.close(); } }, a.label))));
    d.addEventListener('close', () => { d.remove(); ok(out); });
    document.body.append(d); d.showModal();
  });
}

/* ---- the tools a child holds, the same on every picture */
export const PALETTE = [['ink', '#1f2328'], ['sky', '#2f6fb0'], ['leaf', '#2e8b57'], ['sun', '#e0a100'], ['coral', '#d4553a'], ['plum', '#7a4fa3'],
  ['brown', '#8a5a3c'], ['lightblue', '#8cc6ec'], ['lightgreen', '#a4d27a'], ['yellow', '#ffe14d'], ['pink', '#f29ab0'], ['peach', '#f3d2b3']];
const SIZES = { pen: [0.7, 1.4, 2.8], marker: [3, 6, 10], erase: [4, 8, 14] };
export const tool = { t: 'pen', c: '#2f6fb0', s: 1, ...pref.get('ink', {}) };
export const setTool = o => { Object.assign(tool, o); pref.set('ink', { t: tool.t, c: tool.c, s: tool.s }); emit('ink:tool'); };
let penAt = 0, penMode = false;            // a pen was seen: fingers scroll, they do not draw, until somebody turns the finger on
const fingerDraws = () => !penMode && pref.get('finger', true);

/* ---- painting */
const wide = p => 0.4 + 1.2 * p;
export function paintStroke(g, s, k, from = 0) {
  const p = s.p, n = p.length / 3, X = i => p[i * 3] * k, Y = i => p[i * 3 + 1] * k, W = i => s.s * k * (s.t === 'pen' ? wide(p[i * 3 + 2]) : 1);
  const mx = i => (X(i) + X(i + 1)) / 2, my = i => (Y(i) + Y(i + 1)) / 2;
  g.save();
  g.lineCap = g.lineJoin = 'round'; g.strokeStyle = g.fillStyle = s.c || '#000';
  if (s.t === 'erase') g.globalCompositeOperation = 'destination-out';
  if (n === 1) { if (s.t === 'marker') g.globalAlpha = 0.5; g.beginPath(); g.arc(X(0), Y(0), W(0) / 2, 0, 7); g.fill(); g.restore(); return; }
  if (s.t === 'marker') {
    g.globalAlpha = 0.5; g.globalCompositeOperation = 'multiply'; g.lineWidth = W(0);
    g.beginPath(); g.moveTo(X(0), Y(0)); for (let i = 1; i < n - 1; i++) g.quadraticCurveTo(X(i), Y(i), mx(i), my(i)); g.lineTo(X(n - 1), Y(n - 1)); g.stroke();
  } else for (let i = from; i < n; i++) piece(g, i, n, X, Y, W, mx, my, true);
  g.restore();
}
function piece(g, i, n, X, Y, W, mx, my, last) {
  g.lineWidth = W(i); g.beginPath();
  if (i === 0) { g.moveTo(X(0), Y(0)); g.lineTo(mx(0), my(0)); }
  else if (i === n - 1) { if (!last) return; g.moveTo(mx(i - 1), my(i - 1)); g.lineTo(X(i), Y(i)); }
  else { g.moveTo(mx(i - 1), my(i - 1)); g.quadraticCurveTo(X(i), Y(i), mx(i), my(i)); }
  g.stroke();
}
/** patches of the filled areas, in order; `kept` (WeakMap) saves work while somebody draws */
async function patches(v, src, w, hh, kept = new WeakMap()) {
  const out = [];
  if (!v.fills || !v.fills.length) return out;
  const { k, W, H } = grid(w, hh);
  let img, wall, wg, drawn = 0, walls = null;
  for (const f of v.fills) {
    let p = kept.get(f);
    if (!p) {
      img = img || await picture(src, w, hh);
      const upto = Math.min(f.n || 0, v.strokes.length);
      for (; drawn < upto; drawn++) if (v.strokes[drawn].t !== 'marker') {
        if (!wall) [wall, wg] = canvas(W, H, true);
        paintStroke(wg, v.strokes[drawn], k); walls = null;
      }
      if (wall && !walls) walls = wg.getImageData(0, 0, W, H);
      const a = area(img, f.x * k, f.y * k, walls);
      p = a ? { c: patch(a, f.c), x: a.x, y: a.y, key: `${a.x},${a.y},${a.w},${a.h},${a.n}` } : { key: '' };
      kept.set(f, p);
    }
    out.push(p);
  }
  return out;
}
function paintAll(g, v, k, w, hh, ps) {
  const q = grid(w, hh).k, s = k / q; let j = 0;
  const upto = n => { for (; j < ps.length && (v.fills[j].n || 0) <= n; j++) if (ps[j].c) g.drawImage(ps[j].c, ps[j].x * s, ps[j].y * s, ps[j].c.width * s, ps[j].c.height * s); };
  v.strokes.forEach((x, i) => { upto(i); paintStroke(g, x, k); });
  upto(1e9);
}
/** a saved drawing as an <svg> with one picture in it (for the map, the notebook and paper) */
export async function drawingSVG(v, src, max = 900) {
  const k = Math.min(12, max / Math.max(v.w, v.h)), [c, g] = canvas(Math.round(v.w * k), Math.round(v.h * k));
  paintAll(g, v, k, v.w, v.h, await patches(v, src, v.w, v.h).catch(() => []));
  const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg'), i = document.createElementNS('http://www.w3.org/2000/svg', 'image');
  s.setAttribute('viewBox', `0 0 ${v.w} ${v.h}`); s.setAttribute('class', 'ink-image'); s.setAttribute('aria-hidden', 'true');
  i.setAttribute('width', v.w); i.setAttribute('height', v.h); i.setAttribute('href', c.toDataURL());
  s.append(i);
  return s;
}

/* ---- one picture */
const r2 = x => Math.round(x * 100) / 100;
const NONE = { strokes: [], fills: [] };
export class Ink {
  /** o: {w, h, src, value, onchange(value), onpen(), ongesture({dx,dy,scale,cx,cy}|null), pen: a pen draws at once} */
  constructor(stage, o) {
    this.stage = stage; this.o = o; this.v = o.value || NONE; this.past = []; this.next = []; this.kept = new WeakMap();
    this.unit = Math.max(0.3, Math.min(1.2, Math.sqrt(o.w * o.h) / 100)) * (o.bold ? 1.8 : 1);
    this.c = h('canvas.ink', { 'aria-hidden': 'true' }); this.live = h('canvas.ink.live', { 'aria-hidden': 'true' });
    const img = stage.querySelector('.fig-base');
    img ? img.after(this.c, this.live) : stage.prepend(this.c, this.live);
    this.off = new AbortController();
    const L = (n, f, x) => stage.addEventListener(n, f.bind(this), { signal: this.off.signal, ...x });
    L('pointerdown', this.down); L('pointermove', this.move); L('pointerup', this.up); L('pointercancel', this.cancel);
    L('dragstart', e => e.preventDefault());
    L('contextmenu', e => { if (this.editing) e.preventDefault(); });
    // a pen stroke must not scroll the page; nor must the hand that rests on the glass beside it
    L('touchstart', e => { if (this.penDown || ((this.editing || this.o.pen) && performance.now() - penAt < 700)) e.preventDefault(); }, { passive: false });
    L('touchmove', e => { if (this.penDown && e.cancelable) e.preventDefault(); }, { passive: false });
    this.touches = new Map();
    this.watch = new ResizeObserver(() => { const w = Math.round(stage.clientWidth); if (w && w !== this.cssW) this.render(); });
    this.watch.observe(stage);
    this.subs = [on('ink:tool', () => this.touchAction()), on('pref:changed', e => e.detail.key === 'finger' && this.touchAction())];
  }
  destroy() { this.finish(); this.off.abort(); this.watch.disconnect(); this.subs.forEach(f => f()); this.stage.style.touchAction = ''; this.stage.classList.remove('inking'); this.c.width = this.live.width = 0; this.c.remove(); this.live.remove(); this.dead = true; }
  edit(yes) { if (!yes) this.finish(); this.editing = yes; this.stage.classList.toggle('inking', yes); this.touchAction(); }
  touchAction() { this.stage.style.touchAction = this.editing ? (fingerDraws() ? 'none' : this.o.ownPan ? 'none' : 'pan-x pan-y') : ''; }

  async render() {
    const w = this.stage.clientWidth, hh = this.stage.clientHeight; if (!w || this.dead) return;
    const turn = this.turn = (this.turn || 0) + 1;
    let ps = [];
    try { ps = await patches(this.v, this.o.src, this.o.w, this.o.h, this.kept); } catch (e) { console.warn('ink: picture not here', e); ps = this.v.fills.map(() => ({})); }
    if (turn !== this.turn || this.dead) return;
    const d = Math.min(devicePixelRatio || 1, Math.sqrt(5e6 / (w * hh)));
    this.cssW = Math.round(w); this.k = w * d / this.o.w;
    const W = Math.round(w * d), H = Math.round(hh * d);
    if (this.c.width !== W || this.c.height !== H) { this.c.width = this.live.width = W; this.c.height = this.live.height = H; }
    this.g = this.c.getContext('2d'); this.lg = this.live.getContext('2d');
    this.g.clearRect(0, 0, W, H);
    paintAll(this.g, this.v, this.k, this.o.w, this.o.h, ps);
    if (this.s) this.s.shown = 0;          // a stroke under way is painted again from its start
  }
  put(v, how) {
    if (how !== 'back') this.past.push(this.v); if (!how) this.next = [];
    if (this.past.length > 60) this.past.shift();
    this.v = v;
    const full = { v: 1, w: r2(this.o.w), h: r2(this.o.h), strokes: v.strokes, fills: v.fills };
    this.o.onchange && this.o.onchange(full); emit('ink:changed', { ink: this });
  }
  set(value) { this.v = value || NONE; this.past = []; this.next = []; this.render(); emit('ink:changed', { ink: this }); }
  undo() { this.finish(); const v = this.past.pop(); if (v) { this.next.push(this.v); this.put(v, 'back'); this.render(); } }
  redo() { this.finish(); const v = this.next.pop(); if (v) { this.put(v, 'again'); this.render(); } }
  clear() { this.finish(); if (!this.empty) { this.put(NONE); this.render(); } }
  get empty() { return !this.v.strokes.length && !this.v.fills.length; }

  at(e) { const r = this.box; return [(e.clientX - r.left) / r.width * this.o.w, (e.clientY - r.top) / r.height * this.o.h]; }
  down(e) {
    const hit = e.target.closest('button,a,textarea,[data-nf]'); if (hit && this.stage.contains(hit)) return;
    const pen = e.pointerType === 'pen';
    if (pen) {
      penAt = performance.now();
      if (!this.editing) { if (!this.o.pen) return; this.o.onpen && this.o.onpen(); }
      if (!penMode) { penMode = true; this.abandon(); emit('ink:tool'); }
    }
    if (!this.editing) return;
    if (e.pointerType === 'touch') {
      this.touches.set(e.pointerId, [e.clientX, e.clientY]);
      if (penMode && performance.now() - penAt > 60000) { penMode = false; emit('ink:tool'); }    // the pen was put away
      if (this.penDown || performance.now() - penAt < (tool.t === 'fill' ? 300 : 700)) return;    // a tap to fill is meant: wait less
      if (this.touches.size === 2) {       // two fingers: move and zoom
        if (this.s) (performance.now() - this.s.t0 < 350 || this.s.p.length < 24) ? this.abandon() : this.finish();
        this.tap = null; this.pinch = this.spread(); this.hold = [...this.touches.keys()];
      }
      if (this.pinch) { this.catch(e); return; }
      if (!fingerDraws() && tool.t !== 'fill') {       // the paint bucket is a tap: a finger always may
        emit('ink:refused', { ink: this }); if (this.o.ownPan) { this.pan = [e.clientX, e.clientY]; this.catch(e); } return; }
    } else if (e.button > 0 && !pen) return;
    if (this.s || this.tap) return;
    if (pen) this.penDown = true;
    e.preventDefault(); this.catch(e);
    this.box = this.c.getBoundingClientRect();
    const [x, y] = this.at(e), kind = pen && (e.buttons & 34) ? 'erase' : tool.t;    // the pen's eraser end or side button
    if (kind === 'fill') { this.tap = { id: e.pointerId, x, y, cx: e.clientX, cy: e.clientY }; return; }
    if (!this.g) this.render();
    this.s = { id: e.pointerId, t: kind, c: tool.c, s: r2(SIZES[kind][tool.s] * this.unit), p: [], shown: 0, t0: performance.now(), pen };
    this.add(e); this.show();
  }
  catch(e) { try { this.stage.setPointerCapture(e.pointerId); } catch { /* the pointer is gone */ } }
  spread() { const [a, b] = [...this.touches.values()]; return { cx: (a[0] + b[0]) / 2, cy: (a[1] + b[1]) / 2, d: Math.hypot(a[0] - b[0], a[1] - b[1]) || 1 }; }
  add(e) {
    const s = this.s, [x, y] = this.at(e), n = s.p.length, pr = s.pen ? Math.max(0.05, e.pressure || 0.5) : 0.5;
    const near = 0.7 / (this.box.width / this.o.w);                      // closer than 0.7 px says nothing new
    if (n && Math.hypot(x - s.p[n - 3], y - s.p[n - 2]) < Math.min(near, 0.4)) return;
    const q = n && s.pen ? s.p[n - 1] * 0.6 + pr * 0.4 : pr;             // pressure changes softly
    s.p.push(r2(x), r2(y), r2(q));
  }
  show() {                                                             // paint what is new, once a frame
    if (this.frame) return;
    this.frame = requestAnimationFrame(() => {
      this.frame = 0; const s = this.s; if (!s || !this.g) return;
      const n = s.p.length / 3, k = this.k, on = s.t === 'marker' ? this.lg : this.g, p = s.p;
      if (n === 1) return;
      const X = i => p[i * 3] * k, Y = i => p[i * 3 + 1] * k, W = i => s.s * k * (s.t === 'pen' ? wide(p[i * 3 + 2]) : 1), mx = i => (X(i) + X(i + 1)) / 2, my = i => (Y(i) + Y(i + 1)) / 2;
      on.save(); on.lineCap = on.lineJoin = 'round'; on.strokeStyle = s.c; if (s.t === 'erase') on.globalCompositeOperation = 'destination-out';
      for (; s.shown < n - 1; s.shown++) piece(on, s.shown, n, X, Y, W, mx, my, false);
      on.restore();
    });
  }
  move(e) {
    if (e.pointerType === 'pen') penAt = performance.now();            // also while it hovers
    if (this.touches.has(e.pointerId)) this.touches.set(e.pointerId, [e.clientX, e.clientY]);
    if (this.pinch) {
      if (this.touches.size < 2) return;
      const q = this.spread(), o = this.pinch;
      this.o.ongesture && this.o.ongesture({ dx: q.cx - o.cx, dy: q.cy - o.cy, scale: q.d / o.d, cx: q.cx, cy: q.cy }); this.pinch = q; return;
    }
    if (this.pan && e.pointerType === 'touch') { this.o.ongesture({ dx: e.clientX - this.pan[0], dy: e.clientY - this.pan[1], scale: 1, cx: e.clientX, cy: e.clientY }); this.pan = [e.clientX, e.clientY]; return; }
    if (this.tap && e.pointerId === this.tap.id) { if (Math.hypot(e.clientX - this.tap.cx, e.clientY - this.tap.cy) > 14) {
      this.tap.moved = true;
      if (this.o.ownPan && e.pointerType === 'touch' && !fingerDraws()) { this.pan = [e.clientX, e.clientY]; this.tap = null; }    // a finger that pans
    } return; }
    if (!this.s || e.pointerId !== this.s.id) return;
    const l = e.getCoalescedEvents ? e.getCoalescedEvents() : [];
    for (const x of l.length ? l : [e]) this.add(x);
    this.show();
  }
  up(e) {
    if (e.pointerType === 'pen') { penAt = performance.now(); this.penDown = false; }
    this.touches.delete(e.pointerId);
    if (this.pinch || this.pan) { if (!this.touches.size) { this.pinch = this.pan = null; this.o.ongesture && this.o.ongesture(null); } return; }
    if (this.tap && this.tap.id === e.pointerId) { const q = this.tap; this.tap = null; if (!q.moved) this.fill(q.x, q.y); return; }
    if (this.s && this.s.id === e.pointerId) this.finish();
  }
  cancel(e) {
    if (e.pointerType === 'pen') this.penDown = false;
    this.touches.delete(e.pointerId); this.tap = null;
    if (!this.touches.size) { if (this.pinch || this.pan) this.o.ongesture && this.o.ongesture(null); this.pinch = this.pan = null; }
    if (this.s && this.s.id === e.pointerId) this.s.pen ? this.finish() : this.abandon();
  }
  abandon() { this.tap = null; if (this.s) { this.s = null; this.lg && this.lg.clearRect(0, 0, this.live.width, this.live.height); this.render(); } }
  finish() {
    const s = this.s; if (!s) return; this.s = null;
    cancelAnimationFrame(this.frame); this.frame = 0;
    const st = { t: s.t, c: s.c, s: s.s, p: thin(s.p) }; if (s.t === 'erase') delete st.c;
    if (this.g) {
      if (s.t === 'marker') { this.lg.clearRect(0, 0, this.live.width, this.live.height); paintStroke(this.g, st, this.k); }
      else paintStroke(this.g, s, this.k, s.p.length === 3 ? 0 : s.shown);
    }
    this.put({ strokes: [...this.v.strokes, st], fills: this.v.fills });
  }
  async fill(x, y) {
    const f = { x: r2(x), y: r2(y), c: tool.c, n: this.v.strokes.length }, base = this.v;
    let ps; try { ps = await patches({ strokes: base.strokes, fills: [...base.fills, f] }, this.o.src, this.o.w, this.o.h, this.kept); } catch { say(t('notes.fill_no')); return; }
    if (this.v !== base || this.dead) return;
    const p = ps[ps.length - 1];
    if (!p.c) { say(t('notes.fill_no')); return; }
    // the same area again: the new colour takes the place of the old one
    const fills = base.fills.filter((o, i) => !(ps[i].key === p.key && !base.strokes.slice(o.n || 0).length));
    this.put({ strokes: base.strokes, fills: [...fills, f] }); this.render();
  }
}
/** drop points that lie on the line between their neighbours (0.03 mm), so a stroke stays small */
function thin(p) {
  const n = p.length / 3; if (n < 4) return p;
  const o = [p[0], p[1], p[2]]; let a = 0;
  for (let i = 1; i < n - 1; i++) {
    const [ax, ay] = [p[a * 3], p[a * 3 + 1]], [bx, by] = [p[i * 3 + 3], p[i * 3 + 4]], L = Math.hypot(bx - ax, by - ay) || 1e-6;
    let far = L > 2.5;
    for (let j = a + 1; j <= i && !far; j++) far = Math.abs((bx - ax) * (p[j * 3 + 1] - ay) - (by - ay) * (p[j * 3] - ax)) / L > 0.03 || Math.abs(p[j * 3 + 2] - p[a * 3 + 2]) > 0.08;
    if (far) { o.push(p[i * 3], p[i * 3 + 1], p[i * 3 + 2]); a = i; }
  }
  o.push(p[n * 3 - 3], p[n * 3 - 2], p[n * 3 - 1]);
  return o;
}

/* ---- the tool bar */
/** o: {done, big, zoom(factor), small: few tools} */
export function toolbar(ink, o = {}) {
  const b = (cls, key, ic, fn, extra) => h(`button.it-b.${cls}`, { type: 'button', 'aria-label': t(key), title: t(key), onclick: fn, ...extra }, typeof ic === 'string' ? icon(ic) : ic);
  const tools = ['pen', 'marker', 'fill', 'erase'].map(k => b(`tool-${k}`, `notes.tool_${k}`, k, () => setTool({ t: k }), { 'data-tool': k }));
  const sizes = [0, 1, 2].map(i => b('size', `notes.size_${i}`, h('i.dot', { style: `width:${[7, 13, 21][i]}px;height:${[7, 13, 21][i]}px` }), () => setTool({ s: i }), { 'data-size': i }));
  const cols = PALETTE.map(([n, c]) => b('col', `notes.colour_${n}`, h('i.pot', { style: `background:${c}` }), () => setTool({ c, ...(tool.t === 'erase' ? { t: 'pen' } : {}) }), { 'data-colour': c }));
  const undo = b('undo', 'notes.undo', 'undo', () => ink.undo()), redo = b('redo', 'notes.redo', 'redo', () => ink.redo());
  const clear = b('clear', 'notes.clear', 'clear', async () => {
    if (await ask({ title: t('notes.clear_title'), text: t('notes.clear_text'), actions: [{ label: t('notes.keep_it'), value: false }, { label: t('notes.clear_yes'), value: true, kind: 'danger' }] })) ink.clear();
  });
  const finger = b('finger', 'notes.finger', 'finger', () => { if (fingerDraws()) penMode = true; else { penMode = false; pref.set('finger', true); } emit('ink:tool'); });
  // a finger stroke was refused after the pen: say so, with the way out (inside the bar, so that the drawing view shows it too)
  const hint = h('div.it-hint', { role: 'status', hidden: true }, h('span', null, t('notes.pen_hint')),
    h('button.nt-btn.it-usefinger', { type: 'button', onclick: () => { penMode = false; pref.set('finger', true); emit('ink:tool'); } }, icon('finger'), t('notes.finger')));
  let hintTimer = 0;
  const bar = h(`div.ink-bar${o.small ? '.small' : ''}`, { role: 'toolbar', 'aria-label': t('notes.tools') },
    hint, h('div.it-g.g-tools', null, tools, sizes), h('div.it-g.g-cols', null, cols),
    h('div.it-g.g-do', null, undo, redo, clear, finger, o.zoom && b('zoom', 'notes.zoom_out', 'minus', () => o.zoom(1 / 1.5)), o.zoom && b('zoom', 'notes.zoom_in', 'plus', () => o.zoom(1.5)),
      o.big && b('big', 'notes.bigger', 'big', o.big), o.done && h('button.nt-btn.it-done', { type: 'button', onclick: o.done }, icon('done'), t('notes.done'))));
  const draw = () => {
    for (const x of tools) x.setAttribute('aria-pressed', x.dataset.tool === tool.t);
    for (const x of sizes) { x.setAttribute('aria-pressed', +x.dataset.size === tool.s); x.disabled = tool.t === 'fill'; }
    for (const x of cols) x.setAttribute('aria-pressed', x.dataset.colour === tool.c && tool.t !== 'erase');
    undo.disabled = !ink.past.length; redo.disabled = !ink.next.length; clear.disabled = ink.empty;
    finger.hidden = !penMode && pref.get('finger', true); finger.setAttribute('aria-pressed', fingerDraws());
    if (fingerDraws() || tool.t === 'fill') hint.hidden = true;
  };
  const nudge = () => { finger.classList.remove('nudge'); void finger.offsetWidth; finger.classList.add('nudge'); };      // "press here to draw with a finger"
  const refused = e => {
    if (e.detail?.ink !== ink) return;
    nudge(); hint.hidden = false; clearTimeout(hintTimer); hintTimer = setTimeout(() => { hint.hidden = true; }, 8000);
  };
  const subs = [on('ink:refused', refused), on('ink:tool', draw), on('ink:changed', draw)];
  bar.stop = () => { clearTimeout(hintTimer); subs.forEach(f => f()); };
  draw();
  return bar;
}

/* ---- the full-screen drawing view (phones, small pictures, handwriting) */
/** o: {title, hint, w, h, src, words: svg element, value, round, ruled, bold (handwriting), onchange}; resolves when it is closed */
export function studio(o) {
  return new Promise(ok => {
    const stage = h(`div.fig-stage${o.round ? '.round' : ''}${o.ruled ? '.ruled' : ''}`, { style: '' }, o.src && h('img.fig-base', { src: o.src, alt: '' }));
    if (o.words) stage.append(o.words.cloneNode(true));
    const tip = h('p.st-tip', null, t('notes.two_fingers')), area = h('div.st-area', null, tip, stage), d = h('dialog.studio', { 'aria-label': o.title || t('notes.draw') });
    const view = { z: 1, x: 0, y: 0 }; let fit = 1, live = null;
    const place = () => {
      const W = area.clientWidth, H = area.clientHeight, w = o.w * fit * view.z, hh = o.h * fit * view.z;
      const lim = (p, a, b) => b <= a ? (a - b) / 2 : Math.min(0, Math.max(a - b, p));
      view.x = lim(view.x, W, w); view.y = lim(view.y, H, hh);
      stage.style.cssText = `--rule:${(o.ruled || o.h) / o.h * 100}%;left:${view.x}px;top:${view.y}px;width:${w}px;height:${hh}px`; live = null;
      ink.touchAction();
    };
    const measure = () => { fit = Math.max(0.1, Math.min((area.clientWidth - 12) / o.w, (area.clientHeight - 12) / o.h)); tip.hidden = area.clientHeight - o.h * fit < 120; place(); };
    const zoom = (f, cx = area.clientWidth / 2, cy = area.clientHeight / 2) => {
      const z = Math.max(1, Math.min(6, view.z * f)), q = z / view.z;
      view.x = cx - (cx - view.x) * q; view.y = cy - (cy - view.y) * q; view.z = z;
    };
    const ink = new Ink(stage, { w: o.w, h: o.h, src: o.src, value: o.value, bold: o.bold, ownPan: true, onchange: o.onchange, ongesture: e => {
      if (!e) { place(); return; }
      const r = area.getBoundingClientRect(); live = live || { ...view };
      view.x += e.dx; view.y += e.dy; zoom(e.scale, e.cx - r.left, e.cy - r.top);
      stage.style.transformOrigin = '0 0'; stage.style.transform = `translate(${view.x - live.x}px,${view.y - live.y}px) scale(${view.z / live.z})`;
    } });
    const bar = toolbar(ink, { done: () => d.close(), zoom: f => { zoom(f); place(); } });
    d.append(h('div.st-main', null, o.hint && h('p.st-hint', null, o.hint), area), bar);
    d.addEventListener('keydown', e => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'z') { e.preventDefault(); e.shiftKey ? ink.redo() : ink.undo(); } });
    const ro = new ResizeObserver(measure);
    d.addEventListener('close', () => { ro.disconnect(); bar.stop(); ink.destroy(); d.remove(); ok(); });
    document.body.append(d); d.showModal(); ink.edit(true); ro.observe(area); measure();
    bar.querySelector('[data-tool][aria-pressed=true]')?.focus();
  });
}
