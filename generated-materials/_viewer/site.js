// On the public site: keeps a reader's changes in this browser and, once they sign in, on their GitHub account. It gives edit.js the same answers as the viewer on your own computer.
// One draft for each course: { course, files: { path in src/: text, or { type, data } for a picture }, base: { path: published text } }.
window.Site = (() => {
const opened = new Promise((ok, no) => {
  const r = indexedDB.open('open-school', 1);
  r.onupgradeneeded = () => { r.result.createObjectStore('drafts', { keyPath: 'course' }); r.result.createObjectStore('sent', { keyPath: 'url' }); };
  r.onsuccess = () => ok(r.result); r.onerror = () => no(new Error('This browser does not let the site keep your changes. A private window is often the reason.'));
});
opened.catch(() => { });
const store = async (name, mode, f) => { const db = await opened; return new Promise((ok, no) => { const t = db.transaction(name, mode), r = f(t.objectStore(name)); t.oncomplete = () => ok(r.result); t.onerror = t.onabort = () => no(new Error('This browser could not keep your change. It may be out of space.')); }); };
const all = name => store(name, 'readonly', s => s.getAll()), get = (name, k) => store(name, 'readonly', s => s.get(k));
const put = (name, v) => store(name, 'readwrite', s => s.put(v)), drop = (name, k) => store(name, 'readwrite', s => s.delete(k));

async function call(name, data, signal) {
  let r; try { r = await fetch(`/_viewer/api/${name}`, data ? { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data), signal } : {}); }
  catch { throw new Error('The site does not answer. Your changes are still in this browser. Try again in a minute.'); }
  const a = await r.json().catch(() => ({ error: 'The site gave no answer. Your changes are still in this browser. Try again in a minute.' }));
  if (!r.ok) throw Object.assign(new Error(a.error), { status: r.status }); return a;
}
const texts = d => ({ files: Object.fromEntries(Object.entries(d.files).map(([k, v]) => [k, typeof v === 'string' ? v : null])), base: d.base });
// one at a time, also when the site is open in two tabs
const lock = f => navigator.locks ? navigator.locks.request('open-school', f) : f();
// what this browser knows about the account's copy: { login, seen: { id, version }, changed: { name: 1 } }. Names are draft:<course> and sent:<number>
const account = { get: () => { try { return JSON.parse(localStorage.getItem('v-account')); } catch { return null; } }, set: a => { try { localStorage.setItem('v-account', JSON.stringify(a)); } catch { } } };
const changed = (...names) => { const a = account.get(); if (a) { for (const n of names) a.changed[n] = 1; account.set(a); } };
// ask about a course with its draft, and keep the draft that comes back
const withDraft = (...args) => lock(() => ask(...args));
async function ask(name, course, q, picture) {
  const old = await get('drafts', course) || { course, files: {}, base: {} }, had = Object.keys(old.files).length;
  const a = await call(name, { ...q, course, draft: texts(old) }), d = { ...old, files: {}, base: a.draft.base };
  for (const [k, v] of Object.entries(a.draft.files)) d.files[k] = v !== null ? v : old.files[k] || picture;
  if (Object.keys(d.files).length) await put('drafts', d); else if (had) await drop('drafts', course);
  if (name === 'edit' || (had && !Object.keys(d.files).length)) changed(`draft:${course}`);
  if (!had && navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => { });      // ask the browser not to clear it by itself
  delete a.draft; return [a, d];
}
let who; const me = () => who = who || call('me').catch(e => { who = null; throw e; });
async function api(name, data) {
  if (name === 'me') { const m = await me(); return { web: true, name: m.name, github: m.login ? { login: m.login } : null, agent: null, agents: [], folder: { git: true } }; }
  const { course, ...q } = data instanceof URLSearchParams ? Object.fromEntries(data) : data, p = q.picture;
  const [a, d] = await withDraft(name, course, p ? { ...q, picture: { ...p, data: p.data.slice(0, 16) } } : q, p && { type: p.type, data: p.data });
  for (const [k, v] of Object.entries(d.files)) if (typeof v !== 'string') a.pictures[k.replace(/^data\/|\.\w+$/g, '')] = `data:image/${v.type};base64,${v.data}`;
  if (name === 'edit') follow().catch(() => { });      // the page Your changes says so if this does not work
  return a;
}
// change what is kept, outside the editor. f gets (get, put, drop) and gives the names it changed. Call follow() after it
const change = f => lock(async () => changed(...await f(get, put, drop)));

// bring this browser and the account to the same state. Gives null if the reader is not signed in, else { url, clashes }
const same = (a, b) => !!a && !!b && Object.keys({ ...a.files, ...b.files }).every(k => JSON.stringify(a.files[k]) === JSON.stringify(b.files[k]));
let queue = Promise.resolve(), last = 0; const listeners = [], follow = () => queue = queue.catch(() => { }).then(run);
async function run() {
  const m = await me(); if (!m.login || !m.follows) return null; last = Date.now();
  const [r, moved] = await lock(async () => {
    const local = {}; for (const d of await all('drafts')) local[`draft:${d.course}`] = d; for (const s of await all('sent')) local[`sent:${s.number}`] = s;
    const away = n => n.startsWith('draft:') ? drop('drafts', n.slice(6)) : drop('sent', local[n].url), every = () => Object.fromEntries(Object.keys(local).map(n => [n, 1]));
    let a = account.get();
    if (a && a.login !== m.login) { for (const n of Object.keys(local)) if (!a.changed[n]) { await away(n); delete local[n]; } a = null; }      // someone else signed in here: what the other account has stays there
    a = a || { login: m.login, seen: null, changed: every() };
    const send = () => call('follow', { seen: a.seen, changed: Object.fromEntries(Object.keys(a.changed).map(n => [n, local[n] || null])) }, AbortSignal.timeout ? AbortSignal.timeout(40000) : undefined);
    let r = await send(); if (r.all) { a.seen = null; a.changed = every(); r = await send(); }
    const moved = [];
    if (!r.same) {
      for (const n of Object.keys(local)) if (!r.items[n]) { await away(n); moved.push(n); }
      for (const [n, x] of Object.entries(r.items)) { if (n.startsWith('draft:') ? !same(local[n], x) : !local[n]) moved.push(n); await put(n.startsWith('draft:') ? 'drafts' : 'sent', x); }
    }
    account.set({ login: m.login, seen: r.id ? { id: r.id, version: r.version } : null, changed: {} }); return [r, moved];
  });
  if (moved.length) for (const f of listeners) f(moved);
  return { url: r.url, clashes: r.clashes || [] };
}
document.addEventListener('visibilitychange', () => { if (!document.hidden && Date.now() - last > 20000) follow().catch(() => { }); });
const touches = async (course, chapter) => { const d = await get('drafts', course); return !!d && Object.entries(d.files).some(([k, v]) => k.startsWith('chapters/') && new RegExp(`^id: ${chapter}\\s*$`, 'm').test(v.slice(0, 600))); };
return { api, call, withDraft, touches, me, all, get, change, follow, onmove: f => listeners.push(f) };
})();
