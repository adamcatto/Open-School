{ // "Your changes" on the public site: what this browser and the reader's account keep, and sending it to GitHub as a pull request
const make = (tag, props = {}, ...inside) => { const e = Object.assign(document.createElement(tag), props); e.append(...inside); return e; };
const button = (text, onclick, props) => make('button', { type: 'button', textContent: text, onclick, ...props });
const field = (label, input, about) => { const l = make('label', { className: 'v-field' }, make('span', { textContent: label }), input); if (about) l.append(make('small', { textContent: about })); return l; };
const link = (href, text, props) => make('a', { href, textContent: text, ...props });
const note = () => make('p', { className: 'v-note', role: 'status' }), tell = (n, t, bad) => { n.textContent = t; n.classList.toggle('bad', !!bad); };
const doing = (n, f) => async e => { const b = e && e.currentTarget; if (b) b.disabled = true; tell(n, ''); try { await f(); } catch (x) { tell(n, x.message, true); if (x.status === 401) n.append(' ', signIn()); } finally { if (b) b.disabled = false; } };
const section = (id, title, ...inside) => make('section', { id }, make('h2', { textContent: title }), make('div', {}, ...inside));
const signIn = () => link('/_viewer/sign-in?to=/changes/', 'Sign in with GitHub', { className: 'v-go' });
const lines = d => make('pre', { className: 'v-diff' }, ...d.split('\n').map(l => make('span', { className: l[0] === '+' ? 'add' : l[0] === '-' ? 'del' : l[0] === '@' ? 'at' : '', textContent: l.startsWith('@@') ? ' ' : l || ' ' })));
const asking = (first, question, yes, act) => { const b = button(first, () => { const s = make('span', { className: 'v-sure' }, question + ' ', button(yes, act), button('Keep', () => s.replaceWith(b), { className: 'v-quiet' })); b.replaceWith(s); }, { className: 'v-quiet' }); return b; };
const page = document.getElementById('changes'), kept = { get: k => { try { return JSON.parse(localStorage.getItem(k)) || {}; } catch { return {}; } }, set: (k, v) => { try { v ? localStorage.setItem(k, JSON.stringify(v)) : localStorage.removeItem(k); } catch { } } };

// a screenshot, made smaller if it is very large
async function shrink(file) {
  const u = URL.createObjectURL(file), i = new Image(); i.src = u;
  try { await i.decode(); } catch { throw new Error(`${file.name} cannot be read as a picture.`); } finally { URL.revokeObjectURL(u); }
  const k = Math.min(1, 2000 / Math.max(i.naturalWidth, i.naturalHeight)), c = make('canvas', { width: Math.round(i.naturalWidth * k), height: Math.round(i.naturalHeight * k) }); c.getContext('2d').drawImage(i, 0, 0, c.width, c.height);
  return { data: c.toDataURL('image/jpeg', .88).split(',')[1] };
}

function course(draft, a, me) {
  const n = note(), list = make('div', { className: 'v-files' });
  const extra = a.files.filter(f => /^figures\/|sources\.toml$/.test(f.path)).length;      // a picture's script and origin: written by the site, so only counted
  for (const f of a.files) {
    if (/^figures\/|sources\.toml$/.test(f.path)) continue;
    const away = asking('Discard', 'Throw away your changes to this file?', 'Discard', doing(n, async () => { await change(async (get, put) => { const d = await get('drafts', draft.course); delete d.files[f.path]; delete d.base[f.path]; await put('drafts', d); return [`draft:${d.course}`]; }); await show(); }));
    list.append(make('details', {}, make('summary', {}, make('span', { textContent: f.title || f.path.replace(/^data\//, 'Picture: ') }), make('small', { textContent: f.state })), make('div', { className: 'v-acts' }, ...(f.page ? [link(f.page, 'See it on the page')] : []), ...(f.path.startsWith('chapters/') ? [away] : [])),
      f.diff ? lines(f.diff) : make('p', { className: 'v-small', textContent: 'Shown in the chapter that you added it to.' })));
  }
  if (extra) list.append(make('p', { className: 'v-small', textContent: `And ${extra} small file${extra > 1 ? 's' : ''} that put the pictures in the course and say where they are from.` }));
  const parts = [list, n]; if (a.clashes.length) parts.unshift(make('p', { className: 'v-hint', textContent: `The published course changed in places that you changed too, in ${a.clashes.join(' and ')}. Your version is kept there. Look at Changes on the page before you send it.` }));
  if (me.login) parts.push(form(draft, a)); else parts.push(make('p', {}, 'To send these changes, sign in with GitHub.'), make('div', { className: 'v-acts' }, signIn()));
  return section('', a.title, ...parts);
}

function form(draft, a) {
  const key = `v-form:${draft.course}`, was = { ...draft.form, ...kept.get(key) }, n = note(), pages = a.files.filter(f => f.page);
  const title = make('input', { maxLength: 72, placeholder: 'Explain what a wavelength is', value: was.title || '' }), text = (rows, k) => make('textarea', { rows, value: was[k] || '' }), what = text(3, 'what'), known = text(2, 'known'), unsure = text(2, 'unsure');
  const helped = make('input', { type: 'checkbox', checked: !!was.helped }), shots = make('input', { type: 'file', accept: 'image/*', multiple: true }), values = () => ({ title: title.value, what: what.value, known: known.value, unsure: unsure.value, helped: helped.checked });
  const send = button(draft.number ? 'Add to the pull request' : 'Contribute', doing(n, async () => {
    if (!title.value.trim()) throw new Error('Say what you changed, in a few words.'); if (!what.value.trim()) throw new Error('Say what changes, and why.');
    tell(n, 'Sending. The first time this takes up to half a minute, because GitHub makes a copy for you.');
    const d = await Site.get('drafts', draft.course); if (!d) throw new Error('These changes were sent or discarded in another window. Reload the page.');
    const pictures = Object.fromEntries(Object.entries(d.files).filter(([, v]) => typeof v !== 'string')), files = Object.fromEntries(Object.entries(d.files).map(([k, v]) => [k, typeof v === 'string' ? v : null]));
    const r = await Site.call('contribute', { ...values(), course: d.course, draft: { files, base: d.base }, pictures, shots: await Promise.all([...shots.files].slice(0, 6).map(shrink)), number: d.number });
    await change(async (get, put, drop) => { await put('sent', { url: r.url, number: r.number, title: r.title, at: Date.now(), draft: { ...d, form: values(), number: r.number } }); await drop('drafts', d.course); return [`draft:${d.course}`, `sent:${r.number}`]; }); kept.set(key, null);
    await show(); const s = document.getElementById('sent'); if (s) s.scrollIntoView();
  }), { className: 'v-main' });
  const f = make('div', { className: 'v-send' }, make('h3', { textContent: 'Contribute' }), field('What you changed', title, 'In a few words. It becomes the title.'), field('What changes, and why', what), field('How you know it is right', known, 'Sources you opened, for example.'), field('Not checked, or unsure', unsure),
    field('Screenshots', shots, 'Optional if you only edited text, without AI. Otherwise open the changed page, take a screenshot, and choose it here.'), make('div', { className: 'v-acts' }, ...pages.map(p => link(p.page, `Open ${p.title}`))), make('label', { className: 'v-check' }, helped, 'An AI tool wrote part of it'),
    make('p', { className: 'v-small', textContent: `${draft.number ? `This adds to pull request ${draft.number}, if it is still open.` : 'This opens a pull request from your GitHub account.'} Everyone can see it. Your text and pictures are shared under CC BY 4.0. Someone reviews them before they appear here.` }), make('div', { className: 'v-acts' }, send), n);
  f.addEventListener('input', () => kept.set(key, values())); return f;
}

function github(me) {
  const n = note();
  if (me.login) return section('github', 'GitHub', make('p', {}, 'Signed in as ', make('b', { textContent: me.login }), '.'), make('div', { className: 'v-acts' }, button('Sign out', doing(n, async () => { await Site.call('sign-out', {}); location.reload(); }))), n);
  return section('github', 'GitHub', make('p', { textContent: 'Reading and editing work without an account. To send a change you need a GitHub account, which is free.' }), make('div', { className: 'v-acts' }, signIn()),
    make('p', { className: 'v-small', textContent: 'GitHub will ask you for two permissions. Public repositories: to put your change on your account and open the pull request, only when you press Contribute. Gists: to keep your unsent changes on your account, so that every device where you sign in has them. That gist is not listed anywhere, but anyone who has its link can read it. The key stays in this browser. The site keeps no accounts.' }));
}

// what was sent from the site, on any device, and other open pull requests of this account that change a course's text
function sent(rows) {
  const n = note(), list = make('ul', { className: 'v-sent' });
  const mine = pulls.map(p => ({ ...p, at: Date.parse(p.at) })), all = rows.map(s => ({ ...s, state: (mine.find(p => p.url === s.url) || {}).state })).concat(mine.filter(p => p.text && !rows.some(s => s.url === p.url)));
  if (!all.length) return '';
  for (const s of all.sort((a, b) => b.at - a.at)) list.append(make('li', {}, link(s.url, s.title), make('small', { textContent: `Pull request ${s.number}, ${new Date(s.at).toLocaleDateString()}${s.state ? `, ${s.state}` : ''}` }), !s.draft ? '' : make('div', { className: 'v-acts' },
    button('Change it again', doing(n, async () => { await change(async (get, put, drop) => { if (await get('drafts', s.draft.course)) throw new Error('You have other changes in this course. Send or discard them first.'); await put('drafts', s.draft); await drop('sent', s.url); return [`draft:${s.draft.course}`, `sent:${s.number}`]; }); await show(); scrollTo(0, 0); }), { className: 'v-quiet' }),
    asking('Forget', 'Remove it from this list? The pull request stays on GitHub.', 'Forget', doing(n, async () => { await change(async (get, put, drop) => { await drop('sent', s.url); return [`sent:${s.number}`]; }); await show(); })))));
  return section('sent', 'Sent', make('p', { textContent: 'These are on GitHub. The site shows the published text until they are accepted.' }), list, n);
}

// where the changes are kept, which depends on whether the account's copy could be reached
let pulls = [], copy = null; const where = make('div', { id: 'where' });
function tellWhere(me) {
  const p = (...x) => make('p', {}, ...x), only = 'Only this browser has your unsent changes. Clearing its data deletes them, and Safari clears it by itself after a week without a visit.';
  if (!me.login) where.replaceChildren(p(only + ' To have them on your other devices too, ', link('#github', 'sign in with GitHub'), '.'));
  else if (!me.follows) where.replaceChildren(p(only + ' To have them on your other devices too, sign in once more: GitHub has to ask you for one more permission.'), make('div', { className: 'v-acts' }, signIn()));
  else if (!copy) where.replaceChildren(p('Looking for changes from your other devices…'));
  else if (copy.error) where.replaceChildren(make('p', { className: 'v-note bad', role: 'alert' }, `Your other devices do not have the newest changes yet. ${copy.error} `, button('Try again', follow, { className: 'v-quiet' })));
  else where.replaceChildren(p(`The same changes are shown on every device where you sign in as ${me.login}.`, ...(copy.url ? [' They are kept in ', link(copy.url, 'a gist on your GitHub account'), '. It is not listed anywhere, but anyone who has the link can read it.'] : [])),
    ...(copy.clashes.length ? [make('p', { className: 'v-hint' }, `Two devices changed the same passage in ${copy.clashes.join(' and ')}. The version from this device is kept. The other one is in `, link(`${copy.url}/revisions`, 'the history of the gist'), '.')] : []));
}
async function follow() {
  const me = await Site.me().catch(() => ({})); if (!me.login || !me.follows) return;
  copy = null; tellWhere(me);
  try { copy = await Site.follow(); } catch (e) { copy = { error: e.message }; }
  tellWhere(me);
}

const change = async f => { await Site.change(f); follow(); };
const past = make('div'), showPast = async () => past.replaceChildren(...[sent(await Site.all('sent'))].filter(Boolean));

async function show() {
  const me = await Site.me().catch(() => ({})), drafts = await Site.all('drafts'), parts = [];
  for (const d of drafts) try { const [a, now] = await Site.withDraft('changes', d.course, {}); if (a.files.length) parts.push(course(now, a, me)); }
    catch (e) { parts.push(section('', d.course, make('p', { className: 'v-note bad', textContent: e.message }), make('div', { className: 'v-acts' }, asking('Discard', 'Throw away all your changes to this course?', 'Discard', async () => { await change(async (get, put, drop) => { await drop('drafts', d.course); return [`draft:${d.course}`]; }); show(); })))); }
  await showPast(); const none = !parts.length, how = new URLSearchParams(location.search).get('sign-in');
  page.replaceChildren(make('h1', { textContent: 'Your changes' }), ...(how ? [make('p', { className: 'v-note bad', role: 'alert', textContent: how === 'stopped' ? 'You are not signed in: the sign-in was stopped.' : 'The sign-in did not work. Try again.' })] : []),
    make('p', { textContent: none ? 'You have no changes to send. Open a chapter and press Edit.' : 'These are not sent yet.' }), where, ...(none ? [make('p', {}, link('/courses/', 'See all courses'))] : []), ...parts, past, github(me)); tellWhere(me);
}
show().then(() => { const s = location.hash && document.getElementById(location.hash.slice(1)); if (s) s.scrollIntoView(); Site.onmove(show); follow(); return Site.me().then(me => me.login && Site.call('pulls', {}).then(a => { pulls = a.pulls; return showPast(); })).catch(() => { }); }).catch(e => page.append(make('p', { className: 'v-note bad', textContent: e.message })));
addEventListener('hashchange', () => { const s = document.getElementById(location.hash.slice(1)); if (s) s.scrollIntoView(); });
}
