// Shared helpers. Every other module imports only from here (and from the modules SPEC.md names).
export const bus = new EventTarget();
export const emit = (type, detail) => bus.dispatchEvent(new CustomEvent(type, { detail }));
export const on = (type, fn, opts) => { bus.addEventListener(type, fn, opts); return () => bus.removeEventListener(type, fn, opts); };

/** ctx: { dir, lang, index, ed } : site language folder, HTML lang, data/index.json, index.editions[dir] */
export const ctx = { dir: 'en', lang: 'en-GB', index: null, ed: null };

const jsonCache = new Map();
export function loadJSON(path) {
  if (!jsonCache.has(path)) {
    const p = fetch(path).then(r => { if (!r.ok) throw new Error(`${path}: ${r.status}`); return r.json(); });
    p.catch(() => jsonCache.delete(path));
    jsonCache.set(path, p);
  }
  return jsonCache.get(path);
}

let words = {};
export async function useLanguage(dir) {
  ctx.index = ctx.index || await loadJSON('data/index.json');
  const l = ctx.index.langs.find(x => x.dir === dir) || ctx.index.langs[0];
  words = await loadJSON(`strings/${l.dir}.json`);
  Object.assign(ctx, { dir: l.dir, lang: l.lang, ed: ctx.index.editions[l.dir] });
  document.documentElement.lang = l.lang;
}
/** t('reader.step', {n: 3}); an unknown key shows itself, so a gap is seen in a test */
export const t = (key, vars) => (words[key] ?? key).replace(/\{(\w+)\}/g, (m, k) => vars && k in vars ? vars[k] : m);

/** h('button.big', {type:'button', onclick:fn, 'aria-label':'x'}, 'text', node, [nodes]) */
export function h(sel, props, ...kids) {
  const [tag, ...cls] = sel.split('.');
  const e = document.createElement(tag || 'div');
  if (cls.length) e.className = cls.join(' ');
  for (const [k, v] of Object.entries(props || {})) {
    if (v == null || v === false) continue;
    if (k.startsWith('on')) e.addEventListener(k.slice(2), v);
    else if (k === 'html') e.innerHTML = v;                  // only for generated data and own strings
    else if (k === 'style') e.style.cssText = v;
    else e.setAttribute(k, v === true ? '' : v);
  }
  e.append(...kids.flat(9).filter(x => x != null && x !== false));
  return e;
}
export const link = (...parts) => '#/' + [ctx.dir, ...parts].filter(Boolean).join('/');
export const go = (...parts) => { location.hash = link(...parts); };
/** the index entry of an episode of this edition, or of an English activity card */
export const episode = id => ctx.ed.episodes.find(e => e.id === id) || ctx.ed.extras.find(e => e.id === id);
export const say = msg => { const l = document.getElementById('live'); if (l) l.textContent = msg; };
export const bytes = n => new Intl.NumberFormat(ctx.lang, { maximumFractionDigits: n < 1e7 ? 1 : 0 }).format(n / 1e6) + ' MB';
/** small device-wide settings (theme, text size, last language ...): localStorage, prefix sj. */
export const pref = {
  get(k, d) { try { const v = localStorage.getItem('sj.' + k); return v == null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem('sj.' + k, JSON.stringify(v)); } catch { /* private mode */ } emit('pref:changed', { key: k, value: v }); },
};
