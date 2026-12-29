// Runs inside the page (added by lib.py): measures what a person would see. Nothing here changes the app.
window.SJ = (() => {
  const skip = e => e.closest('.sr,.skip,[aria-hidden=true],script,style,noscript,template');
  const vis = e => { if (!e.checkVisibility({ opacityProperty: true, visibilityProperty: true, contentVisibilityAuto: false })) return false; const r = e.getBoundingClientRect(); return r.width > 0.5 && r.height > 0.5; };
  const name = e => { if (!e || !e.tagName) return '?'; const own = e.id ? '#' + e.id : e.dataset && e.dataset.nf ? `[data-nf=${e.dataset.nf}]` : '';
    const c = typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/).slice(0, 2).join('.') : '';
    const near = own ? '' : (() => { const p = e.parentElement && e.parentElement.closest('[id],[data-fid],[data-nf]'); return p ? (p.id ? '#' + p.id : `[${p.dataset.fid ? 'data-fid=' + p.dataset.fid : 'data-nf=' + p.dataset.nf}]`) + ' ' : ''; })();
    return near + e.tagName.toLowerCase() + own + c; };
  const label = e => (e.getAttribute('aria-label') || e.innerText || e.value || e.title || (e.querySelector && e.querySelector('[alt]') || { alt: '' }).alt || '').trim().replace(/\s+/g, ' ');
  const find = css => [...document.querySelectorAll(css)].filter(vis);
  const mark = (sel, words) => { const re = new RegExp(words, 'i'); const e = find(sel).find(x => re.test(label(x))); if (!e) return null;
    document.querySelectorAll('[data-sjmark]').forEach(x => x.removeAttribute('data-sjmark')); e.setAttribute('data-sjmark', '1'); return '[data-sjmark="1"]'; };
  const aim = css => { const e = find(css)[0]; if (!e) return null; const box = () => e.tagName === 'A' && getComputedStyle(e).display === 'inline' ? [...e.getClientRects()].sort((a, b) => b.width - a.width)[0] : e.getBoundingClientRect(); let r = box();
    if (r.top < 70 || r.bottom > innerHeight - 90 || r.left < 0 || r.right > innerWidth) { e.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' }); r = box(); }
    let x = r.x + r.width / 2, y = r.y + r.height / 2, t = document.elementFromPoint(x, y);
    if (!t || !(e === t || e.contains(t))) { e.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' }); r = box(); x = r.x + r.width / 2; y = r.y + r.height / 2; t = document.elementFromPoint(x, y); }      // under a bar: a person scrolls it into the open
    const hit = !!t && (e === t || e.contains(t) || (t.closest('label') && t.closest('label').contains(e)));
    return { x, y, w: r.width, h: r.height, hit, by: name(t) }; };
  const scroller = e => { for (let p = e.parentElement; p && p !== document.body; p = p.parentElement) { const s = getComputedStyle(p); if (/(auto|scroll|hidden|clip)/.test(s.overflowX)) return p; } return null; };

  const hscroll = () => { const d = document.scrollingElement, out = [], W = innerWidth;
    if (d.scrollWidth > W + 1) { out.push({ kind: 'page scrolls sideways', el: 'html', d: `${d.scrollWidth} > ${W}` });
      for (const e of document.body.querySelectorAll('*')) { const r = e.getBoundingClientRect(); if (r.right > W + 1 && r.width && !scroller(e) && !skip(e)) { out.push({ kind: 'sticks out to the right', el: name(e), d: Math.round(r.right - W) + ' px' }); if (out.length > 6) break; } } }
    return out; };

  // text leaves: elements that hold words themselves
  const leaves = root => { const s = new Set(), w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) if (n.data.trim() && n.parentElement && !skip(n.parentElement)) s.add(n.parentElement); return [...s]; };
  const text = (root = document.getElementById('view')) => {
    const out = [], L = leaves(root), html = [];
    for (const e of L) {
      if (!vis(e)) continue;
      const s = getComputedStyle(e);
      if (e instanceof SVGElement) {
        const svg = e.closest('svg'), t = e.closest('text'); if (!t || !svg) continue;
        const m = t.getScreenCTM(), px = parseFloat(s.fontSize) * Math.hypot(m.b, m.d);
        const said = t.closest('.panel')?.querySelector('.gloss.said') || t.closest('figure')?.querySelector('.zoom-open');      // its words stand under the panel in full size, or the cover opens on the whole screen
        if (px < 15.45 && !(said && vis(said))) out.push({ kind: 'picture words too small', el: name(svg.closest('[data-fid]') || svg), d: `${px.toFixed(1)} px "${t.textContent.slice(0, 30)}"`, v: px });
        const r = t.getBoundingClientRect(), b = svg.getBoundingClientRect();
        const level = r.bottom > b.top && r.top < b.bottom;      // wholly above or below = clipped in the booklet too; left or right of the drawing the booklet shows words
        if (level && (r.left < b.left - 1.5 || r.right > b.right + 1.5 || r.top < b.top - 4 - r.height * .2 || r.bottom > b.bottom + 4 + r.height * .25)) out.push({ kind: 'picture words leave the picture', el: name(svg.closest('[data-fid]') || svg), d: `"${t.textContent.slice(0, 40)}" by ${Math.round(Math.max(b.left - r.left, r.right - b.right, b.top - r.top, r.bottom - b.bottom))} px` });
        continue;
      }
      if (/^(OPTION|SELECT)$/.test(e.tagName)) continue;
      const px = parseFloat(s.fontSize);
      if (px < 15.95 && !/^(SUP|SUB)$/.test(e.tagName)) out.push({ kind: 'text under 16 px', el: name(e), d: `${px.toFixed(1)} px "${e.textContent.trim().slice(0, 30)}"`, v: px });
      html.push(e);
    }
    for (const f of root.querySelectorAll('figure .fig-stage')) { const r = f.getBoundingClientRect(), W = innerWidth; if (r.width > W * (W < 700 ? 3.2 : 1.6)) out.push({ kind: 'picture far too large', el: name(f.closest('[data-fid]')), d: `${Math.round(r.width)} px wide on a screen of ${W}` }); }
    // clipped: a box that hides overflow and holds more than it shows
    for (const e of root.querySelectorAll('*')) { if (e instanceof SVGElement || skip(e) || e.clientWidth < 3) continue; const s = getComputedStyle(e);
      if ((/(hidden|clip)/.test(s.overflowX) && e.scrollWidth > e.clientWidth + 2 || /(hidden|clip)/.test(s.overflowY) && e.scrollHeight > e.clientHeight + 2) && vis(e) && e.innerText && e.innerText.trim() && e.tagName !== 'INPUT' && e.tagName !== 'TEXTAREA' && !e.matches('.map-port,.film,.ep-title b,.fig-stage'))      // a long title in the bar may end in dots: the page has it in full
        out.push({ kind: 'text cut off', el: name(e), d: `${e.scrollWidth}x${e.scrollHeight} in ${e.clientWidth}x${e.clientHeight}` }); }
    // overlap: line boxes of different leaves on top of each other
    const rects = []; for (const e of html) { if (e.closest('#overlay') || pinned(e)) continue;
      for (const n of e.childNodes) if (n.nodeType === 3 && n.data.trim()) { const g = document.createRange(); g.selectNodeContents(n); let L = -1e9, R = 1e9, T = -1e9, B = 1e9; for (let q = scroller(e); q; q = scroller(q)) { const x = q.getBoundingClientRect(); L = Math.max(L, x.left); R = Math.min(R, x.right); T = Math.max(T, x.top); B = Math.min(B, x.bottom); }      // only what a sideways scroller shows
        for (const r of g.getClientRects()) if (Math.min(r.right, R) - Math.max(r.left, L) > 2 && Math.min(r.bottom - r.height * .2, B) - Math.max(r.top + r.height * .2, T) > 2) rects.push([Math.max(r.left, L), Math.max(r.top + r.height * .2, T), Math.min(r.right, R), Math.min(r.bottom - r.height * .2, B), e]); } }
    const over = (R, kind) => { R.sort((a, b) => a[1] - b[1]); const seen = new Set();
      for (let i = 0; i < R.length; i++) for (let j = i + 1; j < R.length && R[j][1] < R[i][3]; j++) { const a = R[i], b = R[j]; if (a[4] === b[4] || a[4].textContent === b[4].textContent) continue;
        const w = Math.min(a[2], b[2]) - Math.max(a[0], b[0]), hh = Math.min(a[3], b[3]) - Math.max(a[1], b[1]); if (w > 1.5 && hh > 1.5) { const k = name(a[4]) + name(b[4]) + a[4].textContent.slice(0, 9); if (!seen.has(k)) { seen.add(k); out.push({ kind, el: name(a[4]), d: `"${a[4].textContent.trim().slice(0, 25)}" x "${b[4].textContent.trim().slice(0, 25)}" ${Math.round(w)}x${Math.round(hh)} px` }); } } } };
    over(rects, 'text over text');
    for (const svg of root.querySelectorAll('svg.fig-text')) { if (!vis(svg)) continue; const R = [...svg.querySelectorAll('text')].map(t => { const r = t.getBoundingClientRect(); return [r.left, r.top + r.height * .25, r.right, r.bottom - r.height * .25, t]; }).filter(r => r[2] > r[0]); const k = out.length; over(R, 'picture words over each other'); for (const o of out.slice(k)) o.el = name(svg.closest('[data-fid]') || svg); }
    return out; };

  const pinned = e => { for (let p = e; p && p !== document.body; p = p.parentElement) if (/fixed|sticky/.test(getComputedStyle(p).position)) return true; return false; };
  const norm = s => s.normalize('NFC').replace(/[\u00ad\u200b\u2060]/g, '').replace(/\s+/g, '').toLowerCase();
  // want: [[id, [pieces of text], safety]] -> the ones not on the page, or there but not to be seen
  const words = want => { const book = document.querySelector('.book') || document.getElementById('view'), all = norm(book.textContent), out = [];
    for (let [id, pieces, safe] of want) { const e = document.getElementById(id), own = e ? norm(e.textContent) : '';
      pieces = pieces.filter(p => p && p.trim()); if (!pieces.length) continue;
      const miss = pieces.filter(p => { const n = norm(p); return n && !own.includes(n) && !all.includes(n); });
      if (miss.length) { out.push({ id, safe, why: 'missing', d: miss[0].trim().slice(0, 80) }); continue; }
      if (e) { const r = e.getBoundingClientRect(); if (!vis(e) || r.height < 8) { out.push({ id, safe, why: 'hidden', d: pieces[0].trim().slice(0, 80) }); continue; }
        const cl = e.closest('details:not([open])'); if (cl) { out.push({ id, safe, why: 'folded away', d: pieces[0].trim().slice(0, 80) }); continue; }
        if (safe) { const px = parseFloat(getComputedStyle(e).fontSize); if (px < 16) out.push({ id, safe, why: 'small', d: px + ' px' });
          for (let p = e; p && p !== document.body; p = p.parentElement) { const s = getComputedStyle(p); if (/(hidden|clip|auto|scroll)/.test(s.overflowY) && p.scrollHeight > p.clientHeight + 2) { const b = p.getBoundingClientRect(); if (r.bottom > b.bottom + 2 || r.top < b.top - 2) { out.push({ id, safe, why: 'cut off', d: name(p) }); break; } } } } } }
    return out; };

  const lum = c => { const f = c.map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }); return .2126 * f[0] + .7152 * f[1] + .0722 * f[2]; };
  const cv = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  const rgba = s => { cv.clearRect(0, 0, 1, 1); cv.fillStyle = s; cv.fillRect(0, 0, 1, 1); const d = cv.getImageData(0, 0, 1, 1).data; return [d[0], d[1], d[2], d[3] / 255]; };
  const mix = (a, b) => [0, 1, 2].map(i => a[i] * a[3] + b[i] * (1 - a[3]));
  const ground = e => { const st = []; for (let p = e; p; p = p.parentElement) { const s = getComputedStyle(p); if (s.backgroundImage !== 'none') return null; const c = rgba(s.backgroundColor); if (c[3] > 0) { st.push(c); if (c[3] > .99) break; } } let g = [255, 255, 255]; for (const c of st.reverse()) g = mix(c, g); return g; };
  const contrast = (root = document.body) => { const out = new Map(); for (const e of leaves(root)) { if (e instanceof SVGElement || !vis(e) || e.closest(':disabled,[aria-disabled=true]')) continue; const s = getComputedStyle(e), g = ground(e); if (!g) continue;
      const c = mix(rgba(s.color), g), a = lum(c), b = lum(g), r = (Math.max(a, b) + .05) / (Math.min(a, b) + .05), big = parseFloat(s.fontSize) >= 24 || parseFloat(s.fontSize) >= 18.6 && +s.fontWeight >= 700;
      if (r < (big ? 3 : 4.5)) { const k = name(e).replace(/#\S+/g, '') + s.color; if (!out.has(k)) out.set(k, { kind: 'contrast', el: name(e), d: `${r.toFixed(2)}:1 ${s.color} on rgb(${g.map(Math.round)}) "${e.textContent.trim().slice(0, 25)}"` }); } }
    return [...out.values()]; };
  // words of a picture against the page ground when the picture has none is judged by eye (screenshots)

  const targets = () => { const out = []; for (const e of find('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=tab],[role=checkbox],[tabindex="0"]')) {
      if (skip(e)) continue; const r = e.getBoundingClientRect();
      if (e.tagName === 'A' && getComputedStyle(e).display === 'inline' && e.closest('p,li,td,th,figcaption')) continue;   // a link inside a sentence
      if (/^(P|DIV|SECTION|MAIN|FIGURE)$/.test(e.tagName) && !e.getAttribute('role')) continue;
      let w = r.width, h = r.height; const lab = e.closest('label') || (e.id && document.querySelector(`label[for="${CSS.escape(e.id)}"]`)); if (lab) { const l = lab.getBoundingClientRect(); w = Math.max(w, l.width); h = Math.max(h, l.height); }
      const wide = /^(TEXTAREA|SELECT)$/.test(e.tagName) || e.tagName === 'INPUT' && !/checkbox|radio|color|range|file/.test(e.type);
      if (h >= 47 && (w >= 47 || wide)) continue;
      const cx = r.x + r.width / 2, cy = r.y + r.height / 2, on = (x, y) => { if (x < 0 || y < 0 || x > innerWidth || y > innerHeight) return null; const t = document.elementFromPoint(x, y); return !!t && (t === e || e.contains(t) || !!(lab && lab.contains(t)) || t.contains(e) && t.dataset && !!t.dataset.nf); };
      const pts = [[0, -23], [0, 23]].concat(wide ? [] : [[-23, 0], [23, 0]]).map(([a, b]) => on(cx + a, cy + b)); if (pts.every(p => p === true)) continue;   // the area is larger than the box
      if (r.top > innerHeight || r.bottom < 0) { e.scrollIntoView({ block: 'center', behavior: 'instant' }); const q = e.getBoundingClientRect(), X = q.x + q.width / 2, Y = q.y + q.height / 2; if ([[0, -23], [0, 23]].concat(wide ? [] : [[-23, 0], [23, 0]]).every(([a, b]) => on(X + a, Y + b) === true)) continue; }
      out.push({ kind: 'small target', el: name(e), d: `${Math.round(w)}x${Math.round(h)} "${label(e).slice(0, 25)}"`, v: Math.min(h, wide ? 99 : w) }); }
    return out; };

  const links = () => [...document.querySelectorAll('#view a[href]')].map(a => ({ href: a.getAttribute('href'), el: name(a), text: label(a).slice(0, 40), seen: vis(a), book: !!a.closest('.book') }));
  const focus = () => { const e = document.activeElement; if (!e || e === document.body) return null; const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    const ring = s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0 || s.boxShadow !== 'none' || !!e.querySelector('.hit') && getComputedStyle(e.querySelector('.hit')).stroke !== 'none'; window.__seen = window.__seen || new Map(); if (!window.__seen.has(e)) window.__seen.set(e, window.__seen.size);
    return { el: name(e), n: window.__seen.get(e), label: label(e).slice(0, 30), x: r.x, y: r.y, w: r.width, h: r.height, ring, sr: !!e.closest('.sr') }; };
  // a button over a picture hides words or drawing: they all stand outside (while a child draws, the tools may lie over it)
  const covered = () => { const out = []; for (const f of document.querySelectorAll('figure')) { const st = f.querySelector('.fig-stage'); if (!st || !vis(st) || f.classList.contains('drawing') || f.querySelector('.drawing')) continue; const a = st.getBoundingClientRect();
    for (const b of document.querySelectorAll(`figure[data-fid="${CSS.escape(f.dataset.fid || '')}"] :is(button,a)`)) { if (!f.contains(b) || !vis(b) || b.closest('[data-nk]')) continue; const r = b.getBoundingClientRect(); if (Math.min(r.right, a.right) - Math.max(r.left, a.left) > 1.5 && Math.min(r.bottom, a.bottom) - Math.max(r.top, a.top) > 1.5) out.push({ kind: 'a button lies over the picture', el: name(f), d: label(b).slice(0, 40) }); } } return out; };
  // safety words inside a picture must also stand as text with it, wholly on the screen without a scroll sideways or a tap
  const safe = (ids, re) => { const rx = new RegExp(re, 'i'), out = [], flat = t => t.replace(/[\s\u00ad-]/g, ''); for (const id of ids) { const f = document.getElementById(id); if (!f) { out.push({ kind: 'SAFETY words of a picture', el: id, d: 'the picture is not on the page' }); continue; }
    const twins = [...f.querySelectorAll('.fig-safe,.fig-facts li')].filter(e => { const r = e.getBoundingClientRect(); return vis(e) && r.left >= -0.5 && r.right <= innerWidth + 0.5 && parseFloat(getComputedStyle(e).fontSize) >= 16 && e.scrollWidth <= e.clientWidth + 1; }).map(e => flat(e.textContent)).join('|');
    const words = f.querySelector('.fig-facts') ? [...f.querySelectorAll('.fig-facts .warn')].map(t => t.textContent.trim()) : [...f.querySelectorAll('svg.fig-text text')].map(t => t.textContent.trim()).filter(t => rx.test(t));      // of a cover's facts the warning
    for (const w of words) if (!twins.includes(flat(w))) out.push({ kind: 'SAFETY words of a picture', el: name(f), d: `"${w}" has no text beside the picture` });
    if (!twins) out.push({ kind: 'SAFETY words of a picture', el: name(f), d: 'no text beside the picture' }); } return out; };
  // no picture and no table is cut at the side or waits behind a sideways scroll
  const cut = () => { const out = [], W = innerWidth; for (const e of document.querySelectorAll('#view .fig-stage,#view .table-box,#view table')) { if (!vis(e) || e.closest('.film')) continue; const r = e.getBoundingClientRect(); if (r.left < -1 || r.right > W + 1) { out.push({ kind: 'a picture or table is cut at the side', el: name(e.closest('[id]') || e), d: `${Math.round(r.left)} to ${Math.round(r.right)} of ${W}` }); continue; }
      for (let p = e.parentElement; p && p.id !== 'view'; p = p.parentElement) { if (/(auto|scroll|hidden|clip)/.test(getComputedStyle(p).overflowX) && p.scrollWidth > p.clientWidth + 2) { out.push({ kind: 'a picture or table is cut at the side', el: name(e.closest('[id]') || e), d: `inside ${name(p)}: ${p.scrollWidth} in ${p.clientWidth}` }); break; } } } return out; };
  // step by step: every part of the screen ends above the bar, says when there is more, and its places to write are alive
  const step = () => { const out = [], bar = document.querySelector('.do-bar').getBoundingClientRect(), nav = document.getElementById('nav').getBoundingClientRect(); const say = (kind, d) => out.push({ kind, el: '.do-view', d });
    if (bar.bottom > innerHeight + 1 || (nav.top > innerHeight / 2 && bar.bottom > nav.top + 1) || bar.top < 0) say('the bar with Next is not on the screen', `${Math.round(bar.top)} to ${Math.round(bar.bottom)}`);
    for (const p of document.querySelectorAll('.do-pane')) { const r = p.getBoundingClientRect(); if (r.bottom > bar.top + 1) say('words run under the bar', `${Math.round(r.bottom)} > ${Math.round(bar.top)}`); if (p.scrollHeight - p.clientHeight - p.scrollTop > 14 && !vis(p.parentElement.querySelector('.do-more'))) say('no sign that there is more below', p.className); }
    for (const f of document.querySelectorAll('.do-stage [data-nf]')) if (!f.querySelector('textarea,button,input')) say('a place to write is dead', f.dataset.nf);
    const s = document.querySelector('.step.big'), l = document.querySelector('.do-lead'), pic = document.querySelector('.do-pic');
    if (s) { const a = s.getBoundingClientRect(); if (l) { const b = l.getBoundingClientRect(); if (b.left < a.right - 2) { if (b.top < a.bottom - 2 || b.top > a.bottom + 60 || (pic.firstChild && pic.getBoundingClientRect().top < b.bottom - 2)) say('the rules are not right under the words of the step', ''); } else if (b.top > l.closest('.do-pane').getBoundingClientRect().top + 40) say('the rules are not at the top beside the step', ''); }
      { const q = s.closest('.do-pane').getBoundingClientRect(); if (a.top > q.top + 40 || a.top + 40 > q.bottom) say('the words of the step are not in the first view', `${Math.round(a.top - q.top)} px down`); const f = l && [...l.children].find(e => !/^H/.test(e.tagName)); if (f && f.getBoundingClientRect().top > l.closest('.do-pane').getBoundingClientRect().bottom - 60) say('the first rule is not in the first view', f.textContent.slice(0, 50)); }
      const t = document.querySelector('.step-timer'); if (t && innerWidth < 700 && t.getBoundingClientRect().bottom > bar.top) say('the timer is below the first screen', ''); }
    return out; };
  return { cut, step, covered, safe, find, mark, aim, hscroll, text, words, contrast, targets, links, focus, vis, name, label };
})();
