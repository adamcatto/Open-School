// On the public site: keeps a reader's changes in this browser, and gives edit.js the same answers as the viewer on your own computer.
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

async function call(name, data) {
  let r; try { r = await fetch(`/_viewer/api/${name}`, data ? { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) } : {}); }
  catch { throw new Error('The site does not answer. Your changes are still in this browser. Try again in a minute.'); }
  const a = await r.json().catch(() => ({ error: 'The site gave no answer. Your changes are still in this browser. Try again in a minute.' }));
  if (!r.ok) throw Object.assign(new Error(a.error), { status: r.status }); return a;
}
const texts = d => ({ files: Object.fromEntries(Object.entries(d.files).map(([k, v]) => [k, typeof v === 'string' ? v : null])), base: d.base });
// ask about a course with its draft, and keep the draft that comes back
async function withDraft(name, course, q, picture) {
  const old = await get('drafts', course) || { course, files: {}, base: {} }, had = Object.keys(old.files).length;
  const a = await call(name, { ...q, course, draft: texts(old) }), d = { ...old, files: {}, base: a.draft.base };
  for (const [k, v] of Object.entries(a.draft.files)) d.files[k] = v !== null ? v : old.files[k] || picture;
  if (Object.keys(d.files).length) await put('drafts', d); else if (had) await drop('drafts', course);
  if (!had && navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => { });      // ask the browser not to clear it by itself
  delete a.draft; return [a, d];
}
let who; const me = () => who = who || call('me').catch(e => { who = null; throw e; });
async function api(name, data) {
  if (name === 'me') { const m = await me(); return { web: true, name: m.name, github: m.login ? { login: m.login } : null, agent: null, agents: [], folder: { git: true } }; }
  const { course, ...q } = data instanceof URLSearchParams ? Object.fromEntries(data) : data, p = q.picture;
  const [a, d] = await withDraft(name, course, p ? { ...q, picture: { ...p, data: p.data.slice(0, 16) } } : q, p && { type: p.type, data: p.data });
  for (const [k, v] of Object.entries(d.files)) if (typeof v !== 'string') a.pictures[k.replace(/^data\/|\.\w+$/g, '')] = `data:image/${v.type};base64,${v.data}`;
  return a;
}
const touches = async (course, chapter) => { const d = await get('drafts', course); return !!d && Object.entries(d.files).some(([k, v]) => k.startsWith('chapters/') && new RegExp(`^id: ${chapter}\\s*$`, 'm').test(v.slice(0, 600))); };
return { api, call, withDraft, touches, me, all, get, put, drop };
})();
