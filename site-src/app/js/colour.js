// Tap to fill: which area of a picture lies around a point? Only the point is stored; the area is found again from the
// drawing each time, at a fixed resolution, so it is the same on every screen.
const PX = 8, MAX = 1.6e6;                 // 8 px per mm, at most 1.6 million pixels
const pics = new Map();                    // src -> promise of ImageData (the last few)

export function grid(w, h) { const k = Math.min(PX, Math.sqrt(MAX / (w * h))); return { k, W: Math.round(w * k), H: Math.round(h * k) }; }
export function canvas(W, H, read) { const c = document.createElement('canvas'); c.width = W; c.height = H; return [c, c.getContext('2d', { willReadFrequently: !!read })]; }

/** the picture without its words, on white, as pixels (src may be empty: white paper) */
export function picture(src, w, h) {
  const key = `${src || ''}|${w}|${h}`;
  if (!pics.has(key)) {
    const p = (async () => {
      const { W, H } = grid(w, h), [, g] = canvas(W, H, true);
      g.fillStyle = '#fff'; g.fillRect(0, 0, W, H);
      if (src) { const i = new Image(); i.src = src; await i.decode(); g.drawImage(i, 0, 0, W, H); }
      return g.getImageData(0, 0, W, H);
    })();
    p.catch(() => pics.delete(key));
    pics.set(key, p);
    if (pics.size > 3) pics.delete(pics.keys().next().value);
  }
  return pics.get(key);
}

const TOL = 20, DARK = 105;                // an area ends where the colour changes, or at a dark line
/** the area around (px, py): {x, y, w, h, bits, n} or null on a dark place; walls: optional ImageData of the child's own pen lines */
export function area(img, px, py, walls) {
  const { width: W, height: H, data: d } = img, wd = walls && walls.data;
  const dark = i => { const j = i * 4; return (d[j] * 3 + d[j + 1] * 6 + d[j + 2]) / 10 < DARK || (wd && wd[j + 3] > 110); };
  px = Math.max(0, Math.min(W - 1, Math.round(px))); py = Math.max(0, Math.min(H - 1, Math.round(py)));
  let s = py * W + px;
  if (dark(s)) {                           // a finger on the line: take the nearest light place
    let best = 1e9, r = 14, at = -1;
    for (let y = Math.max(0, py - r); y <= Math.min(H - 1, py + r); y++) for (let x = Math.max(0, px - r); x <= Math.min(W - 1, px + r); x++) {
      const q = (x - px) ** 2 + (y - py) ** 2;
      if (q < best && !dark(y * W + x)) { best = q; at = y * W + x; }
    }
    if (at < 0) return null;
    s = at;
  }
  const r0 = d[s * 4], g0 = d[s * 4 + 1], b0 = d[s * 4 + 2], mask = new Uint8Array(W * H);
  const ok = i => { const j = i * 4; return !mask[i] && Math.abs(d[j] - r0) <= TOL && Math.abs(d[j + 1] - g0) <= TOL && Math.abs(d[j + 2] - b0) <= TOL && !(wd && wd[j + 3] > 110); };
  if (!ok(s)) return null;
  const stack = [s]; let x0 = W, x1 = 0, y0 = H, y1 = 0, n = 0;
  while (stack.length) {
    const i = stack.pop();
    if (mask[i]) continue;
    const y = (i / W) | 0, row = y * W;
    let a = i, b = i;
    while (a > row && ok(a - 1)) a--;
    while (b < row + W - 1 && ok(b + 1)) b++;
    mask.fill(1, a, b + 1); n += b - a + 1;
    if (a - row < x0) x0 = a - row; if (b - row > x1) x1 = b - row; if (y < y0) y0 = y; if (y > y1) y1 = y;
    for (const o of [y > 0 ? -W : 0, y < H - 1 ? W : 0]) if (o) for (let j = a + o, on = false; j <= b + o; j++) {
      const go = ok(j); if (go && !on) stack.push(j); on = go;
    }
  }
  // grow by two pixels, so that no white rim stays along the lines
  x0 = Math.max(0, x0 - 2); y0 = Math.max(0, y0 - 2); x1 = Math.min(W - 1, x1 + 2); y1 = Math.min(H - 1, y1 + 2);
  const w = x1 - x0 + 1, h = y1 - y0 + 1; let bits = new Uint8Array(w * h);
  for (let y = 0; y < h; y++) bits.set(mask.subarray((y + y0) * W + x0, (y + y0) * W + x0 + w), y * w);
  for (let t = 0; t < 2; t++) {
    const o = bits.slice();
    for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) if (!bits[i] && ((x && bits[i - 1]) || (x < w - 1 && bits[i + 1]) || (y && bits[i - w]) || (y < h - 1 && bits[i + w]))) o[i] = 1;
    bits = o;
  }
  return { x: x0, y: y0, w, h, bits, n };
}
/** a found area as a picture in one colour */
export function patch(a, colour) {
  const [c, g] = canvas(a.w, a.h), m = g.createImageData(a.w, a.h), p = new Uint32Array(m.data.buffer), v = parseInt(colour.slice(1), 16);
  const px = (255 << 24 | (v & 255) << 16 | (v & 0xff00) | v >> 16) >>> 0;
  for (let i = 0; i < p.length; i++) if (a.bits[i]) p[i] = px;
  g.putImageData(m, 0, 0);
  return c;
}
