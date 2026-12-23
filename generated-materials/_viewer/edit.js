{ // editing a chapter where it is read: shows saved changes in the page, and opens each passage for editing
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const { course, chapter } = document.body.dataset, article = $('article'), head = $('main .ch'), pencil = $('.v-edit');
const make = (tag, props = {}, ...inside) => { const e = Object.assign(document.createElement(tag), props); e.append(...inside); return e; };
const button = (text, onclick, props) => make('button', { type: 'button', textContent: text, onclick, ...props });
const html = h => { const t = document.createElement('template'); t.innerHTML = h; return [...t.content.children]; };
const site = window.Site, SAVED = site ? 'Saved in this browser.' : 'Saved in your folder.', TAP = matchMedia('(pointer: coarse)').matches ? 'Tap' : 'Click';      // site.js, on the public site only
const api = site ? site.api : async (name, data) => {
  let r; const read = data === undefined || data instanceof URLSearchParams;
  try { r = await fetch(`/_viewer/api/${name}${read && data ? '?' + data : ''}`, read ? {} : { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) }); }
  catch { throw new Error('The viewer does not answer. Is it still running? Your text is kept in this browser.'); }
  const a = await r.json().catch(() => ({ error: r.status === 403 ? 'The viewer refused this request.' : 'The viewer gave no answer.' })); if (!r.ok) throw new Error(a.error); return a;
};
const wait = async (id, each) => { for (;;) { const j = await api('job', new URLSearchParams({ id })); if (each) each(j); if (j.state !== 'running') return j; await new Promise(r => setTimeout(r, 500)); } };
const kept = { get: k => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch { } } };

const built = [...article.children], builtHead = head.innerHTML, live = new Map($$('.w[data-w]', article).map(w => [w.dataset.w, [w, w.parentNode]]));
const outputs = {};                       // what programs printed: from the page, and later from Run
$$('.code', article).forEach(c => { const f = $('.fn', c), o = $('.out pre', c); if (f) outputs[f.textContent] = o ? o.textContent : ''; });
const printed = { ...outputs };
let S = null, me = null, nodes = [], view = 'after', on = false, open = null, current = -1;

// ---------------------------------------------------------------- showing the source in the page
const load = src => new Promise((ok, no) => document.head.append(make('script', { src, onload: ok, onerror: no })));
const formulas = () => window.katex ? Promise.resolve() : load('/_viewer/formulas.js');
const context = old => ({ refs: S.refs, pictures: S.pictures, programs: old ? S.base_programs : S.programs, outputs: old ? printed : outputs, number: /^\d+$/.test(S.head.n) ? S.head.n : '', errors: [], notes: 0 });
function render(block, old, ctx = context(old)) {
  const n = html(Kitmark.one(block.text, ctx))[0] || make('p');
  $$('.w[data-w]', n).forEach(w => { const l = live.get(w.dataset.w); if (l && !old) w.replaceWith(l[0]); else w.replaceWith(make('p', { className: 'hint', textContent: 'The live figure itself is not changed.' })); });
  return n;
}
function mark(n, what) { n.dataset.change = what; return n; }
function draw() {
  for (const [w, home] of live.values()) if (w.parentNode !== home) home.prepend(w);
  const fits = S.base && (S.behind || S.base.length === built.length), out = []; nodes = [];
  const add = (n, i) => { out.push(n); if (i != null) nodes[i] = n; };
  if (!fits) S.blocks.forEach((b, i) => add(render(b), i));
  else for (const [op, a, b, c, d] of S.ops) {
    if (op === 'equal') { for (let i = a; i < b; i++) add(S.behind ? render(S.blocks[c + i - a]) : built[i], c + i - a); continue; }
    if (view === 'before') { for (let i = a; i < b; i++) add(mark(render(S.base[i], true), 'before')); continue; }
    for (let k = 0; k < Math.max(b - a, d - c); k++) {
      const was = a + k < b ? S.base[a + k] : null, now = c + k < d ? S.blocks[c + k] : null;
      if (view === 'changes') {
        const both = was && now && was.text !== now.text && Kitmark.changes(was.text, now.text, context());
        if (both) { add(mark(html(both)[0], 'edited'), c + k); continue; }
        if (was) add(mark(render(was, true), 'removed'));
        if (now) add(mark(render(now), 'added'), c + k);
      } else if (now) add(mark(render(now), was ? 'edited' : 'added'), c + k);
      else if (on) add(mark(make('p', { className: 'v-gone' }, 'A passage was deleted here. ', button('Put it back', () => save([{ at: c, remove: 0, add: [was.text] }], {}, c), { className: 'v-quiet' })), 'gone'));
    }
  }
  article.replaceChildren(...out);
  const h = S.head, b = S.base_head; if (view !== 'before' && b && (h.title !== b.title || h.lede !== b.lede)) { const c = context(); $('h1', head).innerHTML = Kitmark.inline(h.title, c); $('.lede', head).innerHTML = Kitmark.inline(h.lede, c); mark(head, 'edited'); }
  else { head.innerHTML = builtHead; delete head.dataset.change; }
  if (on) nodes.forEach((n, i) => { if (n) { n.tabIndex = 0; n.dataset.at = i; } }); else $$('[data-at]').forEach(n => { n.removeAttribute('tabindex'); delete n.dataset.at; });
  strip();
}
const count = () => S ? S.ops.filter(o => o[0] !== 'equal').reduce((n, [, a, b, c, d]) => n + Math.max(b - a, d - c), 0) + (head.dataset.change ? 1 : 0) : 0;

// the line at the foot of the window: how much changed, and three ways to see it
const foot = make('div', { className: 'v-foot', hidden: true }); document.body.append(foot);
function strip() {
  const n = count(); foot.hidden = !on && !n; document.body.classList.toggle('v-footed', !foot.hidden); foot.replaceChildren(make('span', { textContent: n ? `${n} change${n > 1 ? 's' : ''} on this page` : `${TAP} a passage to change it` }));
  if (!n) return;
  const seg = make('div', { className: 'v-seg', role: 'group', ariaLabel: 'What to show' });
  for (const [k, t] of [['before', 'Before'], ['changes', 'Changes'], ['after', 'After']]) { const b = button(t, () => { if (open && !open.leave()) return; view = k; tools(-1); draw(); }); b.setAttribute('aria-pressed', view === k); seg.append(b); }
  foot.append(seg, make('a', { href: '/changes/', textContent: site ? 'Send your changes' : 'All your changes' }));
}
async function fetchState() { S = await api('chapter', new URLSearchParams({ course, chapter })); await formulas(); if (S.clashes && S.clashes.length) say('The published course changed in places that you changed too. Your version is kept there. Look at Changes, below.', true); }
function say(text, bad) { const old = $('.v-say'); if (old) old.remove(); const n = make('p', { className: 'v-say' + (bad ? ' bad' : ''), role: bad ? 'alert' : 'status', textContent: text }); document.body.append(n); setTimeout(() => n.remove(), bad ? 12000 : 3000); }

// ---------------------------------------------------------------- edit mode
async function toggle(want) {
  if (!want && open && !open.leave()) return;
  try { if (want) { me = await api('me'); if (!me.folder.git) throw new Error('This copy of Open School has no git, so changes could not be tracked. Choose another folder in your profile.'); if (!S) await fetchState(); } } catch (e) { return say(e.message, true); }
  on = want; pencil.setAttribute('aria-pressed', on); pencil.textContent = on ? 'Done' : 'Edit'; document.body.classList.toggle('v-editing', on);
  try { on ? sessionStorage.setItem('v-edit', 1) : sessionStorage.removeItem('v-edit'); } catch { }
  const at = nodes[current]; tools(-1); if (S) { if (view === 'before') view = 'after'; draw(); } if (at) at.scrollIntoView({ block: 'nearest' });
}
pencil.onclick = () => toggle(!on);
const bar = make('div', { className: 'v-tools', role: 'toolbar', ariaLabel: 'This passage' });
const NAMES = { text: 'Text', heading: 'Heading', list: 'List', table: 'Table', figure: 'Figure', widget: 'Live figure', code: 'Program', cards: 'Recall questions', problems: 'Problems', box: 'Box' };
const fixed = b => site && b.kind === 'code';      // programs are changed where they can be run
function tools(i) {
  bar.remove(); $$('.v-now').forEach(n => n.classList.remove('v-now')); current = i; if (!on || i < 0 || !nodes[i]) return;
  const n = nodes[i], b = S.blocks[i]; n.classList.add('v-now');
  const move = (to, label, sign) => button(sign, () => save([{ at: i, remove: 1, add: [] }, { at: to, remove: 0, add: [b.text] }], {}, to), { ariaLabel: label, title: label, disabled: to < 0 || to >= S.blocks.length });
  const changed = S.ops.find(([op, , , c, d]) => op !== 'equal' && op === 'replace' && i >= c && i < d);
  bar.replaceChildren(make('span', { textContent: NAMES[b.kind] + (fixed(b) ? ', change it in the viewer on your own computer' : '') }), ...(fixed(b) ? [] : [button('Edit', () => edit(i))]), button('Add below', () => choose(i + 1)), move(i - 1, 'Move up', '↑'), move(i + 1, 'Move down', '↓'));
  if (changed) bar.append(button('Restore', () => save([{ at: i, remove: 1, add: [S.base[changed[1]].text] }], b.kind === 'code' && S.base_programs[Kitmark.parts(b.text)[0].split(/\s+/)[1]] ? { programs: { [Kitmark.parts(b.text)[0].split(/\s+/)[1]]: S.base_programs[Kitmark.parts(b.text)[0].split(/\s+/)[1]] } } : {}, i), { title: 'Put back what was here before' }));
  bar.append(button('Delete', () => save([{ at: i, remove: 1, add: [] }], {}, Math.max(0, i - 1), 'Deleted. ', [{ at: i, remove: 0, add: [b.text] }])));
  n.after(bar);
}
article.addEventListener('click', e => { if (!on || open || e.target.closest('.v-tools,.v-panel')) return; const n = e.target.closest('[data-at]'); if (n && n.parentNode === article) { if (e.target.closest('a')) e.preventDefault(); if (+n.dataset.at !== current) tools(+n.dataset.at); } });
article.addEventListener('dblclick', e => { if (!on || open) return; const n = e.target.closest('[data-at]'); if (n && !e.target.closest('button,.w') && !fixed(S.blocks[+n.dataset.at])) edit(+n.dataset.at); });
article.addEventListener('focusin', e => { if (on && !open && e.target.dataset.at && +e.target.dataset.at !== current) tools(+e.target.dataset.at); });
article.addEventListener('keydown', e => { if (on && !open && e.key === 'Enter' && e.target.dataset.at && !fixed(S.blocks[+e.target.dataset.at])) { e.preventDefault(); edit(+e.target.dataset.at); } });
head.addEventListener('click', () => { if (on && !open) editHead(); });

async function save(splices, more = {}, stay = -1, note = '', back) {
  try { S = await api('edit', { course, chapter, version: S.version, splices, ...more }); } catch (e) { return say(e.message, true); }
  if (view === 'before') view = 'after'; draw(); tools(stay);
  if (back) { say(''); const n = $('.v-say'); n.append(note, button('Put it back', () => save(back, {}, back[0].at))); } else say(SAVED);
}

// ---------------------------------------------------------------- what can be added
const NEW = [
  ['text', 'Text', 'One or more paragraphs', ''], ['heading', 'Heading', 'Starts a new section', '## '], ['list', 'List', 'Points or numbered steps', '- '],
  ['figure', 'Picture', site ? 'From this device, with its source' : 'From your computer, with its source', ''], ['code', 'Program', 'Python that runs, with its output', ''], ['cards', 'Recall questions', 'Short questions with answers', '::: cards\nQ: \nA: \n:::'],
  ['problems', 'Problem', 'An exercise with a worked solution', '::: problems\nP: \nS: \n:::'], ['text', 'Formula', 'On its own line, with a number', '$$  $$ {#eq:name}'], ['box', 'Box', 'Key idea, derivation, history or steps', '::: key \n\n:::'],
  ['table', 'Table', 'Rows and columns', '| Name | Value |\n|---|---|\n|  |  |']];
function choose(at) {
  bar.remove(); const p = make('div', { className: 'v-panel v-choose' }), close = () => { p.remove(); open = null; tools(at - 1); };
  p.append(make('h3', { textContent: 'Add below' }), make('div', { className: 'v-kinds' }, ...NEW.filter(([kind]) => !(site && kind === 'code')).map(([kind, name, about, text]) => { const b = button('', () => { p.remove(); open = null; editor({ at, remove: 0, kind, text, name }); }); b.append(make('b', { textContent: name }), make('span', { textContent: about })); return b; })), button('Cancel', close, { className: 'v-quiet' }));
  if (nodes[at - 1]) nodes[at - 1].after(p); else article.prepend(p); open = { leave: () => { close(); return true; } }; $('button', p).focus();
}

// ---------------------------------------------------------------- forms: each gives the Markdown it stands for
const field = (label, input, about) => { const l = make('label', { className: 'v-field' }, make('span', { textContent: label }), input); if (about) l.append(make('small', { textContent: about })); return l; };
const area = (value, props) => { const t = make('textarea', { value, spellcheck: true, ...props }); const fit = () => { t.style.height = 'auto'; t.style.height = t.scrollHeight + 2 + 'px'; }; t.addEventListener('input', fit); requestAnimationFrame(fit); t.fit = fit; return t; };
const FORMAT = [['B', 'Bold', '**', '**', 'word'], ['I', 'Italic', '*', '*', 'word'], ['Code', 'Code', '`', '`', 'name'], ['Formula', 'Formula in the text', '$', '$', 'x^2'], ['Link', 'Link', '[', '](https://)', 'text'], ['Side note', 'Note in the margin', '^[', ']', 'A note.']];
function formatting(t) {
  const wrap = (a, b, sample) => { const { selectionStart: i, selectionEnd: j, value: v } = t, x = v.slice(i, j) || sample; t.focus(); t.setRangeText(a + x + b, i, j, 'end'); t.setSelectionRange(i + a.length, i + a.length + x.length); t.dispatchEvent(new Event('input', { bubbles: true })); };
  const pick = make('select', { ariaLabel: 'Refer to a figure, formula, program or chapter' }, make('option', { value: '', textContent: 'Refer to' }));
  for (const [k, [label, , title]] of Object.entries(S.refs)) pick.append(make('option', { value: k, textContent: k.startsWith('ch:') ? `${label}: ${title}` : `${k.startsWith('eq') ? 'Equation ' : ''}${label}, ${k.split(':')[1]}` }));
  pick.onchange = () => { if (pick.value) wrap(`{@${pick.value}}`, '', ''); pick.value = ''; };
  t.addEventListener('keydown', e => { const k = (e.ctrlKey || e.metaKey) && { b: 0, i: 1 }[e.key]; if (k != null && k !== false) { e.preventDefault(); const f = FORMAT[k]; wrap(f[2], f[3], f[4]); } });
  return make('div', { className: 'v-format' }, ...FORMAT.map(([s, title, a, b, sample]) => button(s, () => wrap(a, b, sample), { title })), pick);
}
const FORMS = {
  text(text) { const t = area(text, { ariaLabel: 'Text', rows: 4 }); return { el: make('div', {}, formatting(t), t), get: () => t.value, set: v => { t.value = v; t.fit(); }, main: t }; },
  pairs(text, q, a, names, open) {
    const list = make('div', { className: 'v-pairs' }), rows = [];
    const row = (x = '', y = '') => { const r = { q: area(x, { rows: 1, ariaLabel: names[0] }), a: area(y, { rows: q === 'P' ? 4 : 2, ariaLabel: names[1] }) }; r.el = make('div', { className: 'v-pair' }, field(names[0], r.q), field(names[1], r.a), button('Remove', () => { rows.splice(rows.indexOf(r), 1); r.el.remove(); list.dispatchEvent(new Event('input', { bubbles: true })); }, { className: 'v-quiet' })); rows.push(r); list.append(r.el); return r; };
    const set = v => { rows.length = 0; list.replaceChildren(); const p = Kitmark.pairs(v, q, a); (p.length ? p : [['', '']]).forEach(x => row(...x)); }; set(text);
    return { el: make('div', {}, list, button(`Add another ${names[2]}`, () => row().q.focus(), { className: 'v-quiet' })), set, get main() { return rows[0] && rows[0].q; },
      get: () => { const r = rows.filter(r => r.q.value.trim() || r.a.value.trim()); return r.length ? `::: ${open}\n${r.map(r => `${q}: ${r.q.value.trim()}\n${a}: ${r.a.value.trim()}`).join('\n')}\n:::` : ''; },
      wrong: () => rows.some(r => !r.q.value.trim() !== !r.a.value.trim()) ? 'Every question needs an answer.' : '' };
  },
  cards(text) { return FORMS.pairs(text, 'Q', 'A', ['Question', 'Answer', 'question'], 'cards'); },
  problems(text) { return FORMS.pairs(text, 'P', 'S', ['Problem', 'Worked solution', 'problem'], 'problems'); },
  box(text) {
    const kind = make('select', {}, ...[['key', 'Key idea'], ['math', 'Derivation'], ['history', 'History'], ['algo', 'Steps']].map(([value, textContent]) => make('option', { value, textContent }))), title = make('input'), body = area('', { rows: 5, ariaLabel: 'Text of the box' });
    const set = v => { const m = v.match(/^::: (\w+) ?([^\n]*)\n([\s\S]*?)\n?:::\s*$/) || [0, 'key', '', v]; kind.value = m[1]; title.value = m[2]; body.value = m[3].trim(); body.fit(); }; set(text);
    return { el: make('div', {}, make('div', { className: 'v-two' }, field('Kind', kind), field('Title', title)), formatting(body), body), get: () => body.value.trim() ? `::: ${kind.value}${title.value.trim() ? ' ' + title.value.trim() : ''}\n${body.value.trim()}\n:::` : '', set, main: body };
  },
  code(text) {
    const p = Kitmark.parts(text), file = (p[0] || '').split(/\s+/)[1] || '', name = make('input', { value: file, placeholder: 'falling_ball.py', disabled: !!file, spellcheck: false }), title = make('input', { value: p[1] || '' });
    const code = area(file ? (S.programs[file] || '').trimEnd() : '"""What this program works out."""\n', { rows: 10, className: 'v-code', spellcheck: false, ariaLabel: 'Program' }), out = make('pre', { className: 'v-out', hidden: true });
    code.addEventListener('keydown', e => { if (e.key === 'Tab' && !e.shiftKey && !e.altKey) { e.preventDefault(); code.setRangeText('    ', code.selectionStart, code.selectionEnd, 'end'); } });
    let job = null; const start = file && file in outputs ? code.value : null; let ran = start;
    const run = button('Run', async () => {
      if (job) return api('stop', { id: job });
      try { const tried = code.value; job = (await api('run', { course, code: tried })).job; run.textContent = 'Stop'; out.hidden = false; out.textContent = 'Running…'; const j = await wait(job); if (j.state === 'done') { ran = tried; outputs[name.value.trim()] = j.out; }
        out.classList.toggle('bad', j.state !== 'done'); out.textContent = (j.out + (j.state === 'done' ? '' : '\n' + j.err)).trim() || 'It printed nothing.'; code.dispatchEvent(new Event('input', { bubbles: true })); } catch (e) { out.hidden = false; out.textContent = e.message; } finally { job = null; run.textContent = 'Run'; }
    });
    return { el: make('div', {}, make('div', { className: 'v-two' }, field('File name', name), field('Title', title)), code, make('div', { className: 'v-row2' }, run, make('small', { textContent: 'Runs on this computer, with your rights. Tab indents. Press Escape, then Tab, to leave the program.' })), out), main: code,
      get: () => name.value.trim() || title.value.trim() || code.value.trim() ? `{{code ${name.value.trim()} | ${title.value.trim()}}}` : '', set: v => { code.value = v.replace(/^```\w*\n|\n```$/g, ''); code.fit(); }, passage: () => code.value,
      extra: () => { if (ran !== code.value) delete outputs[name.value.trim()]; return { programs: { [name.value.trim()]: code.value } }; }, preview: c => { c.programs = { ...c.programs, [name.value.trim()]: code.value }; if (ran !== code.value) { c.outputs = { ...c.outputs }; delete c.outputs[name.value.trim()]; } },
      wrong: () => !/^[a-z][a-z0-9_]*\.py$/.test(name.value.trim()) ? 'Give the program a file name of small letters, digits and _, ending in .py.' : !title.value.trim() ? 'Give the program a title.' : !file && S.programs[name.value.trim()] ? 'There is already a program with that name.' : '' };
  },
  figure(text) {
    if (text) return FORMS.caption(text);
    const pick = make('input', { type: 'file', accept: 'image/*' }), shot = make('img', { alt: '', hidden: true }), drop = make('label', { className: 'v-drop' }, make('span', { textContent: 'Choose a picture, or drop or paste one here' }), pick, shot);
    const id = make('input', { placeholder: 'forest-fire', spellcheck: false }), caption = area('', { rows: 3, ariaLabel: 'Caption' }), own = make('input', { type: 'checkbox' });
    const maker = make('input', { value: me.name || kept.get('v-name') || '', autocomplete: 'name' }), mine = field('Your name', maker, 'For the credit.'); mine.hidden = true;
    const origin = make('input', { placeholder: 'What it is, and where you found it' }), url = make('input', { type: 'url', placeholder: 'https://' }), credit = make('input'), licence = make('select', {}, make('option', { value: '', textContent: 'Choose' }), ...[['CC-BY-4.0', 'CC BY 4.0'], ['CC-BY-3.0', 'CC BY 3.0'], ['CC0-1.0', 'CC0'], ['public-domain', 'Public domain'], ['public-archive', 'Public archive, free with credit'], ['PDDL-1.0', 'PDDL'], ['MIT', 'MIT'], ['BSD-3-Clause', 'BSD'], ['Apache-2.0', 'Apache 2.0']].map(([value, textContent]) => make('option', { value, textContent })));
    const from = make('div', { className: 'v-two' }, field('What it is', origin), field('Web address', url), field('Who made it', credit), field('Licence', licence, 'Others must be allowed to reuse it.'));
    own.onchange = () => { from.hidden = own.checked; mine.hidden = !(site && own.checked); }; let data = null;
    // drawn again at a sensible size, which also leaves out the place and camera that a photo may carry
    const take = async f => { if (!f || !f.type.startsWith('image/')) return; const u = URL.createObjectURL(f), i = new Image(); i.src = u; try { await i.decode(); } catch { return say('That picture cannot be read.', true); }
      const k = Math.min(1, 1600 / Math.max(i.naturalWidth, i.naturalHeight)), c = make('canvas', { width: Math.round(i.naturalWidth * k) || 800, height: Math.round(i.naturalHeight * k) || 600 }); c.getContext('2d').drawImage(i, 0, 0, c.width, c.height); URL.revokeObjectURL(u);
      const type = f.type === 'image/jpeg' ? 'jpeg' : 'png', src = c.toDataURL(`image/${type}`, .88); data = { type, w: c.width, h: c.height, data: src.split(',')[1], changes: k < 1 ? 'Made smaller.' : 'Saved again without hidden data.' }; shot.src = src; shot.hidden = false; if (!id.value) id.value = f.name.replace(/\.\w+$/, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40); caption.dispatchEvent(new Event('input', { bubbles: true })); };
    pick.onchange = () => take(pick.files[0]); drop.ondragover = e => e.preventDefault(); drop.ondrop = e => { e.preventDefault(); take(e.dataTransfer.files[0]); };
    const el = make('div', {}, drop, field('Caption', caption, 'Say what to notice. Someone who reads only the captions should follow the chapter.'), field('Short name', id), make('label', { className: 'v-check' }, own, 'I made this picture and share it under CC BY 4.0'), mine, from);
    el.addEventListener('paste', e => { const f = [...e.clipboardData.files][0]; if (f) { e.preventDefault(); take(f); } });
    return { el, main: pick, get: () => data || caption.value.trim() ? `{{fig ${id.value.trim()} | ${caption.value.trim().replace(/\s*\n\s*/g, ' ')}}}` : '', set: v => { caption.value = Kitmark.parts(v)[1] || v; caption.fit(); }, preview: c => { if (data) c.pictures = { ...c.pictures, [id.value.trim()]: shot.src }; },
      extra: () => ({ picture: { ...data, id: id.value.trim(), ...(own.checked ? { origin: 'Made for this course.', url: 'https://github.com/adamcatto/open-school', licence: 'CC-BY-4.0', credit: site ? maker.value : me.name || (me.github && me.github.login) || '' } : { origin: origin.value, url: url.value, licence: licence.value, credit: credit.value }) } }),
      wrong: () => !data ? 'Choose a picture.' : !/^[a-z0-9][a-z0-9-]*$/.test(id.value.trim()) ? 'The short name may have small letters, digits and hyphens.' : caption.value.trim().length < 40 ? 'The caption needs at least 40 characters: say what to notice.' : own.checked ? site ? (maker.value.trim() ? (kept.set('v-name', maker.value.trim()), '') : 'Enter your name, for the credit.') : (me.name || me.github ? '' : 'Enter your name in your profile first, so that you get the credit.') : ![origin, url, credit, licence].every(x => x.value.trim()) ? 'Fill in where the picture is from.' : '' };
  },
  caption(text) {                         // a figure or live figure that exists: its words can change, the drawing cannot
    const p = Kitmark.parts(text), boxes = p.slice(1).map((v, i) => p.length === 4 && i === 1 ? null : area(v, { rows: 3, ariaLabel: 'Caption' })), wide = make('input', { type: 'checkbox', checked: /\bwide\b/.test(p[0]) });
    const names = p.length === 4 ? ['Caption on the web', '', 'Caption in print'] : ['Caption'], el = make('div', {}, ...boxes.map((b, i) => b && field(names[i], b)).filter(Boolean)); if (p.length === 2) el.append(make('label', { className: 'v-check' }, wide, 'Use the margin too'));
    const clean = v => v.trim().replace(/\s*\n\s*/g, ' ');
    return { el, main: boxes[0], set: v => { const q = Kitmark.parts(v); boxes.forEach((b, i) => { if (b && q[i + 1]) { b.value = q[i + 1]; b.fit(); } }); }, wrong: () => boxes.some(b => b && b.value.trim().length < 40) ? 'A caption needs at least 40 characters: say what to notice.' : '',
      get: () => { let h = p[0]; if (p.length === 2) h = h.replace(/\s+wide\b/, '') + (wide.checked ? ' wide' : ''); return `{{${h} | ${boxes.map((b, i) => b ? clean(b.value) : p[i + 1]).join(' | ')}}}`; } };
  },
  widget(text) { return FORMS.caption(text); },
};
FORMS.heading = FORMS.list = FORMS.table = FORMS.text;

// ---------------------------------------------------------------- the editor
const edit = i => editor({ at: i, remove: 1, kind: S.blocks[i].kind, text: S.blocks[i].text, name: NAMES[S.blocks[i].kind] });
function editor({ at, remove, kind, text, name }) {
  const picked = String(getSelection()).trim(), chosen = /\s/.test(picked) ? picked : '', old = remove ? nodes[at] : null; bar.remove();
  const f = FORMS[kind](text), start = f.get(), key = `v-draft:${course}/${chapter}:${remove ? text : 'new ' + name}`, startPassage = f.passage && f.passage();
  const shown = make('div', { className: 'v-preview' }), note = make('p', { className: 'v-note', role: 'status' }), p = make('section', { className: 'v-panel', ariaLabel: `Edit: ${name}` });
  let node = old, helped = false, busy = false, errors = [], queued = 0;
  const dirty = () => f.get() !== start || (f.passage && f.passage() !== startPassage);
  const preview = () => { queued = 0; const c = context(); if (f.preview) f.preview(c); const t = f.get(), made = t.trim() ? html(Kitmark.one(t, c)) : []; errors = [...new Set(c.errors)]; made.forEach(m => $$('.w[data-w]', m).forEach(w => { const l = live.get(w.dataset.w); if (l) w.replaceWith(l[0]); })); shown.replaceChildren(...made); tell(errors[0] || '', !!errors[0]); };
  const tell = (t, bad) => { note.textContent = t; note.classList.toggle('bad', !!bad); };
  const close = () => { p.remove(); shown.remove(); open = null; draw(); tools(remove ? at : at - 1); const n = nodes[current]; if (n) n.focus({ preventScroll: true }); };
  const cancel = () => { kept.set(key, null); close(); };
  const go = async () => {
    const t = f.get().trim(); if (busy) return; if (!t) return tell(remove ? 'It is empty. To take the passage out, press Cancel and then Delete.' : 'Write something first.', true);
    const wrong = (f.wrong && f.wrong()) || errors[0]; if (wrong) return tell(wrong, true);
    if (!dirty() && remove) return close(); busy = true; sure.disabled = true; tell('Saving…');
    try { S = await api('edit', { course, chapter, version: S.version, splices: [{ at, remove, add: [t] }], agent: helped, ...(f.extra ? f.extra() : {}) }); kept.set(key, null); remove = 1; if (view === 'before') view = 'after'; close(); say(SAVED); } catch (e) { tell(e.message, true); } finally { busy = false; sure.disabled = false; }
  };
  const sure = button('Save', go, { className: 'v-main' }), acts = make('div', { className: 'v-acts' }, sure, button('Cancel', cancel, { className: 'v-quiet' }), note);
  const changed = () => { if (!queued) queued = requestAnimationFrame(preview); if (!f.extra) kept.set(key, dirty() ? f.get() : null); };
  p.append(make('h3', { textContent: remove ? `Edit: ${name}` : `New: ${name}` }), f.el, helper(), acts); p.addEventListener('input', e => { if (!e.target.closest('.v-agent')) changed(); });
  p.addEventListener('keydown', e => { if ((e.ctrlKey || e.metaKey) && (e.key === 's' || e.key === 'Enter')) { e.preventDefault(); go(); } else if (e.key === 'Escape') { if (!dirty()) cancel(); else if (e.target.classList.contains('v-code')) sure.focus(); } });
  if (old) old.replaceWith(shown); else if (nodes[at - 1]) nodes[at - 1].after(shown); else article.prepend(shown);
  shown.after(p); open = { dirty, leave: () => { if (dirty()) { tell('Save or cancel this passage first.', true); p.scrollIntoView({ block: 'nearest' }); return false; } cancel(); return true; } };
  const draft = !f.extra && kept.get(key); if (draft && draft !== start) f.set(draft);
  preview(); if (draft && draft !== start) tell('This is the text you had not saved yet. Cancel throws it away.'); if (f.main) f.main.focus({ preventScroll: true }); p.scrollIntoView({ block: 'nearest' });

  function helper() {                     // the reader's own agent, asked about this passage only
    if (site) return '';
    if (!me.agent) return make('p', { className: 'v-agent v-none' }, make('a', { href: '/profile/#agent', textContent: 'Connect an agent' }), ' to have it write or change a passage here.');
    if (kind === 'figure' && !text) return '';
    const who = me.agents.find(a => a.id === me.agent).name, wish = area('', { rows: 1, placeholder: remove ? 'Explain this for someone who has not met the word before' : 'What should it write?' }), said = make('p', { className: 'v-said', role: 'status', hidden: true }); let job = null, last = null;
    const ask = button('Ask', async () => {
      if (job) return api('stop', { id: job }).catch(() => { }); if (!wish.value.trim()) return wish.focus();
      const begin = Date.now(), t = setInterval(() => { said.textContent = `${who} is working, ${Math.round((Date.now() - begin) / 1000)} s`; }, 1000); said.hidden = false; said.textContent = `${who} is working`; said.classList.remove('bad'); ask.textContent = 'Stop';
      try { const now = f.passage ? f.passage() : f.get(); job = (await api('ask', { course, chapter, kind, passage: now, wish: wish.value, focus: chosen && text.includes(chosen) ? chosen : '', after: remove || !S.blocks[at - 1] ? '' : S.blocks[at - 1].text })).job; const j = await wait(job); clearInterval(t);
        if (j.state !== 'done') throw new Error([j.err, j.out.trim().slice(-600)].filter(Boolean).join('\n') || 'The agent stopped without an answer.'); last = now; f.set(j.result.text); helped = true; changed(); said.textContent = `${j.result.notes || 'Done.'} Check it before you save.`; undo.hidden = false; } catch (e) { clearInterval(t); said.textContent = e.message; said.classList.add('bad'); } finally { clearInterval(t); job = null; ask.textContent = 'Ask'; }
    }), undo = button('Back to my text', () => { f.set(last); undo.hidden = true; said.hidden = true; helped = false; changed(); }, { className: 'v-quiet', hidden: true });
    wish.addEventListener('keydown', e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); e.stopPropagation(); if (!job) ask.click(); } });
    return make('div', { className: 'v-agent' }, field(`Ask ${who}`, wish, chosen && text.includes(chosen) ? `About “${chosen.slice(0, 80)}”` : ''), ask, undo, said);
  }
}
function editHead() {
  const t = make('input', { value: S.head.title }), l = area(S.head.lede, { rows: 2 }), note = make('p', { className: 'v-note', role: 'status' }), close = () => { p.remove(); open = null; };
  const p = make('section', { className: 'v-panel v-head' }, make('h3', { textContent: 'Edit: title and summary' }), field('Title', t), field('Summary', l), make('div', { className: 'v-acts' }, button('Save', async () => { try { S = await api('edit', { course, chapter, version: S.version, head: { title: t.value, lede: l.value } }); close(); draw(); say(SAVED); } catch (e) { note.textContent = e.message; note.classList.add('bad'); } }, { className: 'v-main' }), button('Cancel', close, { className: 'v-quiet' }), note));
  tools(-1); head.after(p); const dirty = () => t.value !== S.head.title || l.value !== S.head.lede; open = { dirty, leave: () => { if (dirty()) { note.textContent = 'Save or cancel first.'; return false; } close(); return true; } }; t.focus();
}
addEventListener('beforeunload', e => { if (open && open.dirty && open.dirty()) e.preventDefault(); });

let resume = false; try { resume = !!sessionStorage.getItem('v-edit'); } catch { }
if (site) {                               // changes that arrive from the reader's other devices
  site.onmove(async names => { if (names.includes(`draft:${course}`) && !open) try { await fetchState(); if (!open) { tools(-1); draw(); } } catch (e) { say(e.message, true); } });
  site.follow().catch(() => { });
}
if (resume) toggle(true); else if (site) site.touches(course, chapter).then(yes => yes && fetchState().then(draw)).catch(e => say(e.message, true));
else if ('changed' in document.body.dataset) fetchState().then(draw).catch(e => say(e.message, true));
}
