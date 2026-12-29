// A kitchen timer that stays on screen while the family turns pages; also keeps the screen on in step mode.
import { h, t, ctx, pref, say, on } from './core.js';

let end = 0, label = '', left = 0, el = null, tick = 0, wanted = false, lock = null;
const fmt = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;

export function startTimer(seconds, name) { end = Date.now() + seconds * 1000; left = 0; label = name; save(); draw(); }
const save = () => pref.set('timer', end || left ? { end, left, label } : null);
function stop() { end = left = 0; save(); clearInterval(tick); el?.remove(); el = null; keepAwake(wanted); }
function draw() {
  clearInterval(tick);
  if (!el) el = h('div.timer', { role: 'timer' });
  dock();
  const face = h('b.timer-face');
  el.className = 'timer'; el.lang = ctx.lang;
  el.replaceChildren(face, h('span.timer-name', null, label),
    h('button', { type: 'button', onclick: () => { if (left) { end = Date.now() + left; left = 0; } else { left = end - Date.now(); end = 0; } save(); draw(); } }, t(left ? 'reader.timer_go' : 'reader.timer_pause')),
    h('button', { type: 'button', 'aria-label': t('reader.timer_stop'), onclick: stop }, '✕'));
  const step = () => {
    const ms = left || end - Date.now();
    face.textContent = fmt(Math.max(0, Math.ceil(ms / 1000)));
    if (ms <= 0) ring();
  };
  step();
  if (!left && end) tick = setInterval(step, 250);
  keepAwake(wanted);
}
/** in the reader the timer is a row of the sticky head, elsewhere a bar at the top: it never lies over the words */
export function dock() {
  if (!el) return;
  const head = document.querySelector('.ep-head'), view = document.getElementById('view');
  if (head) { if (el.parentElement !== head) head.append(el); } else if (el.nextElementSibling !== view) view.before(el);
}
on('route:changed', dock);
function ring() {
  dock();
  clearInterval(tick); end = left = 0; save();
  el.classList.add('rings');
  el.replaceChildren(h('b.timer-face', null, t('reader.timer_over')), h('span.timer-name', null, label), h('button', { type: 'button', onclick: stop }, t('reader.timer_ok')));
  say(t('reader.timer_over'));
  navigator.vibrate?.([200, 100, 200, 100, 400]);
  try {
    const a = new AudioContext();
    [0, 0.35, 0.7].forEach(s => { const o = a.createOscillator(), g = a.createGain(); o.frequency.value = 660; g.gain.setValueAtTime(0.0001, a.currentTime + s); g.gain.exponentialRampToValueAtTime(0.25, a.currentTime + s + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, a.currentTime + s + 0.3); o.connect(g).connect(a.destination); o.start(a.currentTime + s); o.stop(a.currentTime + s + 0.32); });
    setTimeout(() => a.close(), 1500);
  } catch { /* no sound allowed: the banner and the vibration stay */ }
}
{ const s = pref.get('timer'); if (s) { ({ end, left, label } = s); if (left || end > Date.now() - 6e5) addEventListener('hashchange', () => el || !(end || left) || draw(), { once: true }), setTimeout(() => el || draw(), 1200); else { end = left = 0; save(); } } }

export async function keepAwake(yes) {
  wanted = yes;
  const need = yes || !!end;
  try {
    if (need && !lock && document.visibilityState === 'visible') { lock = await navigator.wakeLock?.request('screen'); lock?.addEventListener('release', () => { lock = null; }); }
    if (!need && lock) { lock.release(); lock = null; }
  } catch { /* not allowed on low battery */ }
}
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible' && (wanted || end)) keepAwake(wanted); });
