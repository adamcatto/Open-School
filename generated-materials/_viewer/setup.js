{ // the profile page and the page with all changes
const make = (tag, props = {}, ...inside) => { const e = Object.assign(document.createElement(tag), props); e.append(...inside); return e; };
const button = (text, onclick, props) => make('button', { type: 'button', textContent: text, onclick, ...props });
const field = (label, input, about) => { const l = make('label', { className: 'v-field' }, make('span', { textContent: label }), input); if (about) l.append(make('small', { textContent: about })); return l; };
const link = (href, text) => make('a', { href, textContent: text });
const api = async (name, data) => {
  let r; const read = data === undefined || data instanceof URLSearchParams;
  try { r = await fetch(`/_viewer/api/${name}${read && data ? '?' + data : ''}`, read ? {} : { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) }); }
  catch { throw new Error('The viewer does not answer. Is it still running?'); }
  const a = await r.json().catch(() => ({ error: 'The viewer refused this request.' })); if (!r.ok) throw new Error(a.error); return a;
};
const wait = async (id, each) => { for (;;) { const j = await api('job', new URLSearchParams({ id })); if (each) each(j); if (j.state !== 'running') return j; await new Promise(r => setTimeout(r, 700)); } };
const note = () => make('p', { className: 'v-note', role: 'status' }), tell = (n, t, bad) => { n.textContent = t; n.classList.toggle('bad', !!bad); };
// a button's work, with its errors shown beside it
const doing = (n, f) => async e => { const b = e && e.currentTarget; if (b) b.disabled = true; tell(n, ''); try { await f(); } catch (x) { tell(n, x.message, true); } finally { if (b) b.disabled = false; } };
const section = (id, title, ...inside) => make('section', { id }, make('h2', { textContent: title }), make('div', {}, ...inside));

const profile = document.getElementById('profile'), changes = document.getElementById('changes');

// ---------------------------------------------------------------- profile
async function showProfile() {
  const me = await api('me'); const parts = [];
  { const n = note(), name = make('input', { value: me.name, autocomplete: 'name' }), form = make('form', { className: 'v-line' }, field('Name', name, 'Used as the author of your changes, if git has no name for you, and as the credit for your pictures.'), make('button', { textContent: 'Save' })); form.onsubmit = e => { e.preventDefault(); doing(n, async () => { await api('name', { name: name.value }); tell(n, 'Saved.'); })(); }; parts.push(section('name', 'You', form, n)); }
  { const n = note(), g = me.github, box = make('div', { className: 'v-code-box', hidden: true });
    const connect = button(g ? 'Check the connection' : 'Connect GitHub', doing(n, async () => {
      const a = await api('github', {}); if (a.user) { await again('github'); return; }
      let shown = false; const j = await wait(a.job, j => { const code = (j.out + j.err).match(/\b[A-Z0-9]{4}-[A-Z0-9]{4}\b/); if (code && !shown) { shown = true; box.hidden = false; box.replaceChildren(make('p', { textContent: 'Enter this code on GitHub:' }), make('strong', { textContent: code[0] }), make('a', { href: 'https://github.com/login/device', target: '_blank', rel: 'noopener', className: 'v-go', textContent: 'Open github.com' }), make('p', { textContent: 'This page goes on by itself when you are done.' })); } });
      box.hidden = true; if (j.state !== 'done') throw new Error(j.err || 'GitHub did not confirm the sign-in.'); await again('github');
    }), { className: g ? '' : 'v-main', disabled: !me.gh });
    parts.push(section('github', 'GitHub', make('p', {}, g ? make('b', { textContent: g.login }) : 'Not connected. ', g ? ' is connected.' : 'Needed only to send your changes. Reading and editing work without it.'),
      me.gh ? make('p', { className: 'v-small', textContent: 'The sign-in is done by GitHub’s own program, gh, which also keeps the login. The viewer never sees a password and stores only your user name.' }) : make('p', {}, 'This uses GitHub’s own program, gh, which is not installed here. ', link('https://cli.github.com', 'Get gh'), ', then reload this page.'),
      make('div', { className: 'v-acts' }, connect, ...(g ? [button('Forget', doing(n, async () => { await api('github-forget', {}); await again('github'); }), { className: 'v-quiet', title: 'Remove your user name from this profile. gh stays signed in.' })] : [])), box, n)); }
  { const n = note(), list = make('div', { className: 'v-agents' });
    for (const a of me.agents) { const on = me.agent === a.id; list.append(make('div', {}, make('b', { textContent: a.name }), make('span', { textContent: on ? 'Connected' : a.found ? 'Found on this computer' : 'Not found on this computer' }), on ? button('Disconnect', doing(n, async () => { await api('agent', { agent: null }); await again('agent'); }), { className: 'v-quiet' }) : a.found ? button('Connect', doing(n, async () => { await api('agent', { agent: a.id }); await again('agent'); })) : link(a.get, 'How to install'))); }
    parts.push(section('agent', 'Agent', make('p', { textContent: 'Your own coding agent can write or change a passage while you edit. It uses the login and the plan you have with it.' }), list, make('p', { className: 'v-small', textContent: 'The agent is asked to read the folder and answer with text. The text goes into the editor, and nothing is saved until you press Save.' }), n)); }
  { const n = note(), path = make('input', { value: '', placeholder: '~/my-open-school', spellcheck: false, autocomplete: 'off' }), found = make('datalist', { id: 'v-folders' }), form = make('form', { className: 'v-line' }, field('Another folder', path, 'A copy of Open School, or a new folder to put a copy in.'), found, make('button', { textContent: 'Use this folder' })); path.setAttribute('list', 'v-folders');
    let last = 0; path.oninput = async () => { const mine = ++last; const l = await api('folders', new URLSearchParams({ path: path.value })).catch(() => []); if (mine === last) found.replaceChildren(...l.map(f => make('option', { value: f.path, label: f.school ? 'Open School' : '' }))); };
    const use = async copy => { const a = await api('folder', { path: path.value, copy }); if (a.offer) { tell(n, `There is no copy of Open School in ${a.offer} yet. `); n.append(button('Make a copy there', doing(n, () => { n.textContent = 'Copying…'; return use(true); }))); } else await again('folder'); };
    form.onsubmit = e => { e.preventDefault(); doing(n, () => use(false))(); };
    parts.push(section('folder', 'Folder', make('p', {}, 'Your changes are saved in ', make('code', { textContent: me.folder.path }), me.folder.own ? ', the copy that this viewer was started from.' : '.'), make('p', { className: me.folder.git ? 'v-small' : 'v-note bad', textContent: me.folder.git ? `Git tracks them there${me.folder.branch ? `, on the branch ${me.folder.branch}` : ''}.` : 'This copy has no git, so it cannot be edited here. Choose one made with git clone, or a new folder.' }), form, n)); }
  profile.replaceChildren(make('h1', { textContent: 'Profile' }), make('p', {}, 'Kept on this computer only, in ', make('code', { textContent: me.saved_in }), '.'), ...parts);
}
async function again(id) { await showProfile(); const s = document.getElementById(id); if (s) s.scrollIntoView({ block: 'nearest' }); }

// ---------------------------------------------------------------- changes
const lines = d => { const pre = make('pre', { className: 'v-diff' }); for (const l of d.split('\n')) { if (/^(diff |index |--- |\+\+\+ |new file|deleted file|\\)/.test(l) || (!l && !pre.childNodes.length)) continue; pre.append(make('span', { className: l[0] === '+' ? 'add' : l[0] === '-' ? 'del' : l[0] === '@' ? 'at' : '', textContent: l.startsWith('@@') ? l.replace(/^@@.*?@@ ?/, '') || ' ' : l || ' ' })); } return pre; };
const short = p => p.replace(/^generated-materials\//, '');
async function showChanges(c) {
  c = c || await api('changes'); const me = await api('me'); const out = [make('h1', { textContent: 'Your changes' })], plain = ['', 'main', 'master', c.main].includes(c.branch);
  if (!c.git) { changes.replaceChildren(...out, make('p', {}, 'This copy of Open School has no git, so changes are not tracked. ', link('/profile/#folder', 'Choose another folder'))); return; }
  out.push(make('p', {}, 'In ', make('code', { textContent: c.path }), plain ? '.' : ', on the branch ', plain ? '' : make('code', { textContent: c.branch }), plain ? '' : '.'));
  if (!c.files.length && !c.commits.length && !c.built) { changes.replaceChildren(...out, make('p', { textContent: 'You have changed nothing yet. Open a chapter and press Edit.' }), make('p', {}, link('/courses/', 'See all courses')), ...(plain ? [] : [fresh()])); return; }
  function fresh() { const n = note(); return make('div', { className: 'v-acts' }, button('Start a new change', doing(n, async () => showChanges(await api('new', {}))), { title: `Go back to ${c.main} and get its newest version. This branch stays.` }), n); }

  if (c.files.length || c.built) {
    const list = make('div', { className: 'v-files' });
    for (const f of c.files) { const n = note(), sure = button('Undo', () => { sure.replaceWith(make('span', { className: 'v-sure' }, 'Undo all changes to this file? ', button('Undo', doing(n, async () => showChanges(await api('undo', { path: f.path })))), button('Keep', () => showChanges(c), { className: 'v-quiet' }))); }, { className: 'v-quiet' });
      list.append(make('details', { open: c.files.length < 4 }, make('summary', {}, make('span', { textContent: short(f.path) }), make('small', { textContent: f.state + (f.unused ? ', not used in any chapter' : '') })), make('div', { className: 'v-acts' }, ...(f.page ? [link(f.page, 'See it on the page')] : []), sure, n), f.diff ? lines(f.diff) : make('p', { className: 'v-small', textContent: 'This file is not text.' }))); }
    out.push(section('files', 'Changed', list, ...(c.built ? [make('p', { className: 'v-small', textContent: `And ${c.built} built file${c.built > 1 ? 's' : ''} from rebuilding.` })] : []), make('p', { className: 'v-small' }, 'Undone versions are kept in ', make('code', { textContent: '.open-school/undone' }), '. ', link('/_viewer/changes.patch', 'Download all changes as a patch'))));
  }
  { const n = note(), found = make('div'), log = make('pre', { className: 'v-out', hidden: true });
    const check = button('Check the rules', doing(n, async () => { found.replaceChildren(); tell(n, 'Checking…'); const j = await wait((await api('check', {})).job); let r; try { r = JSON.parse(j.out); } catch { throw new Error(j.err || 'The check did not finish.'); }
      tell(n, r.ok ? 'All rules pass.' : `${r.findings.length} thing${r.findings.length > 1 ? 's' : ''} to look at.`, !r.ok); found.replaceChildren(make('ul', { className: 'v-found' }, ...r.findings.map(f => make('li', {}, make('b', { textContent: f.title || f.rule }), ` ${short(f.path)}${f.line ? ', line ' + f.line : ''}: ${f.message}`)))); if (r.findings.some(f => f.rule === 'BUILD-1')) found.append(make('p', { className: 'v-small', textContent: 'The pages are older than the text until the course is rebuilt.' })); }));
    const builds = c.stale.map(t => button(`Rebuild ${t.split('/')[1]}`, doing(n, async () => { const id = (await api('build', { course: t })).job; tell(n, 'Rebuilding. The first time this takes several minutes, because every program and figure runs once.'); log.hidden = false; const j = await wait(id, j => { log.textContent = j.out.split('\n').slice(-6).join('\n'); }); if (j.state !== 'done') { log.textContent = j.err; throw new Error('The rebuild stopped.'); } await showChanges(); })));
    out.push(section('checks', 'Check', make('p', { textContent: 'Checking finds broken links, missing answers and similar. Rebuilding makes the finished pages, the PDF and the flashcards from your text. If you cannot rebuild, say so when you contribute, and someone will do it for you.' }), make('div', { className: 'v-acts' }, check, ...builds, n), found, log)); }

  const title = make('input', { maxLength: 72, placeholder: 'Explain what a wavelength is' }), n = note(), anyway = make('input', { type: 'checkbox' }), force = make('label', { className: 'v-check', hidden: true }, anyway, 'Commit although a check fails');
  if (c.files.length || c.built) {
    const branch = make('input', { placeholder: 'Made from the title', spellcheck: false });
    const go = button('Commit', doing(n, async () => { try { await showChanges(await api('commit', { title: title.value, branch: branch.value, anyway: anyway.checked })); } catch (e) { if (/FAIL|rules checked/.test(e.message)) force.hidden = false; throw e; } }), { className: 'v-main' });
    out.push(section('commit', 'Commit', make('p', { textContent: plain ? 'Puts these files, and nothing else, on a branch of their own.' : 'Adds these files to the branch.' }), field('What you changed', title), ...(plain ? [make('details', { className: 'v-more' }, make('summary', { textContent: 'Name the branch yourself' }), field('Branch', branch))] : []), force, make('div', { className: 'v-acts' }, go, n)));
  }
  if (c.commits.length) {
    const subject = make('input', { value: c.commits[c.commits.length - 1][1] }), what = make('textarea', { rows: 3 }), known = make('textarea', { rows: 2 }), unsure = make('textarea', { rows: 2 }), n = note(), done = make('p');
    const waiting = c.files.length || c.built, ready = me.github && !waiting && !plain;
    const send = button('Send to GitHub', doing(n, async () => { if (!what.value.trim()) throw new Error('Say what changes, and why.'); tell(n, 'Sending…'); const a = await api('contribute', { title: subject.value, what: what.value, known: known.value, unsure: unsure.value, helped: helped.checked }); tell(n, ''); done.replaceChildren('Your branch is on GitHub. ', make('a', { href: a.url, target: '_blank', rel: 'noopener', className: 'v-go', textContent: 'Open the pull request form' })); }), { className: 'v-main', disabled: !ready }), helped = make('input', { type: 'checkbox', checked: c.agent.length > 0 });
    out.push(section('contribute', 'Contribute', make('ul', { className: 'v-commits' }, ...c.commits.map(([h, t]) => make('li', {}, make('code', { textContent: h }), ' ', t))), ...(plain ? [make('p', { textContent: `These commits are on ${c.main}. Move them to a branch of their own to contribute them.` })] : [field('Title', subject), field('What changes, and why', what), field('How you know it is right', known, 'Sources you opened, programs you ran.'), field('Not checked, or unsure', unsure), make('label', { className: 'v-check' }, helped, 'An AI agent wrote part of it'),
      make('p', { className: 'v-small', textContent: 'This sends your branch to GitHub, to a copy on your account if you need one, and gives you a filled-in form. There you add screenshots and send it yourself.' }), make('div', { className: 'v-acts' }, send, n), done, ...(me.github ? [] : [make('p', {}, link('/profile/#github', 'Connect GitHub'), ' to send it.')]), ...(waiting ? [make('p', { textContent: 'Commit the changes above first.' })] : [])]), ...(waiting ? [] : [fresh()])));
  }
  if (c.agent.length) out.splice(2, 0, make('p', { className: 'v-hint', textContent: 'An agent wrote part of these changes. Read them closely, and see that made_with in the course’s book.json is still true.' }));
  changes.replaceChildren(...out);
}
const root = profile || changes, begin = profile ? showProfile : showChanges;
begin().then(() => { const s = location.hash && document.getElementById(location.hash.slice(1)); if (s) s.scrollIntoView(); }).catch(e => root.append(make('p', { className: 'v-note bad', textContent: e.message })));
if (profile) addEventListener('hashchange', () => { const s = document.getElementById(location.hash.slice(1)); if (s) s.scrollIntoView(); });
}
