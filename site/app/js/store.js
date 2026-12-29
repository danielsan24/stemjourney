// STUB (W2 replaces this file; the API is SPEC.md §5.2)
import { emit } from './core.js';
const mem = new Map(), prog = new Map(), child = { id: 'c1', name: '', colour: '#2f6fb0', avatar: 'coil', created: 0 };
const k = (ep, f) => `${ep}|${f}`;
export const store = {
  ready: Promise.resolve(),
  profiles: async () => [child], current: () => child, setCurrent: async () => {}, saveProfile: async p => Object.assign(child, p), removeProfile: async () => {},
  loadEpisode: async ep => new Map([...mem].filter(([x]) => x.startsWith(ep + '|')).map(([x, v]) => [x.slice(ep.length + 1), v])),
  get: (ep, f) => mem.get(k(ep, f)),
  set: (ep, f, v) => { v == null || v === '' || v === false ? mem.delete(k(ep, f)) : mem.set(k(ep, f), v); emit('note:changed', { ep, fid: f }); },
  flush: async () => {}, allNotes: async () => [...mem].map(([x, v]) => ({ ep: x.split('|')[0], fid: x.split('|')[1], value: v })),
  progress: async ep => prog.get(ep) || { steps: {}, parts: {} }, allProgress: async () => new Map(prog),
  patchProgress: async (ep, p) => { prog.set(ep, { steps: {}, parts: {}, ...prog.get(ep), ...p }); emit('progress:changed', { ep }); },
};
