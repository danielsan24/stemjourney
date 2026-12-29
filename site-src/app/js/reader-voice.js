// "Read to me": the device's own voice, only when it has one for the language that works without the network.
import { h, t, ctx } from './core.js';
import { icon } from './shell.js';

const synth = window.speechSynthesis;
let source = null, on_ = false, btn = null;
const voice = lang => { const all = synth ? synth.getVoices().filter(v => v.lang.replace('_', '-').toLowerCase().startsWith(lang.slice(0, 2).toLowerCase())) : [];
  return all.find(v => v.localService && v.lang.replace('_', '-') === lang) || all.find(v => v.localService) || null; };
const text = s => { const d = document.createElement('template'); d.innerHTML = s; d.content.querySelectorAll('.reader').forEach(e => e.remove()); return d.content.textContent.trim(); };

export function stop() { synth?.cancel(); setOn(false); }
function setOn(v) { on_ = v; if (btn) btn.setAttribute('aria-pressed', v); document.body.toggleAttribute('data-voice', v); }
function speak(parts) {
  synth.cancel();
  for (const p of parts) {
    const s = p.html ? text(p.html) : p.text;
    if (!s) continue;
    const u = new SpeechSynthesisUtterance(s), v = voice(p.lang);
    if (!v) return;
    u.voice = v; u.lang = v.lang; u.rate = 0.92;
    synth.speak(u);
  }
}
/** comic and step mode say what to read on the current screen; while the voice is on, a new screen is read at once */
export function follow(get) { source = get; if (on_ && get) speak(get()); else synth?.cancel(); }

export function toggle() {
  if (!synth) return null;
  btn = h('button.voice', { type: 'button', 'aria-pressed': 'false', 'aria-label': t('reader.voice'), title: t('reader.voice'), hidden: !voice(ctx.lang), onclick: () => {
    if (on_) return stop();
    setOn(true);
    if (source) speak(source());
  } }, icon('voice'));
  if (btn.hidden) synth.addEventListener('voiceschanged', () => { if (btn) btn.hidden = !voice(ctx.lang); }, { once: true });
  return btn;
}
// in the book: with the voice on, a tap on a paragraph reads it
document.addEventListener('click', e => {
  if (!on_ || source || e.target.closest('a,button,input,textarea,label,canvas')) return;
  const p = e.target.closest('.book p, .book li, .book h1, .book h2, .book h3, .book .panel');
  if (p) speak([{ text: (p.matches('.panel') ? p.querySelector('.gloss, .fig-text') : p)?.textContent || '', lang: p.closest('[lang]').lang }]);
});
