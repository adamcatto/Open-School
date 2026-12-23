// Shows a block of a chapter's Markdown as the build would, close enough to judge it while writing.
// The build (_kit/build.py) decides how it finally looks. Text is escaped first, so it cannot bring in HTML of its own.
window.Kitmark = (() => {
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const PYTHON = /(#.*)|("""[\s\S]*?"""|'''[\s\S]*?'''|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')|\b(and|as|assert|break|class|continue|def|del|elif|else|except|finally|for|from|global|if|import|in|is|lambda|not|or|pass|raise|return|try|while|with|yield|None|True|False)\b|\b(\d[\d_.]*(?:e[+-]?\d+)?j?)\b/g;
const python = s => { let out = '', at = 0; for (const m of s.matchAll(PYTHON)) { out += esc(s.slice(at, m.index)) + `<span class="p-${m[1] ? 'c1' : m[2] ? 's1' : m[3] ? 'k' : 'mi'}">${esc(m[0])}</span>`; at = m.index + m[0].length; } return out + esc(s.slice(at)); };

// ctx: refs, programs, pictures, outputs, page (address of this chapter's page), notes (counter), errors (list)
function formula(tex, display, ctx) {
  try { return katex.renderToString(tex, { displayMode: display, throwOnError: true, strict: false, output: 'html', macros: { ...window.SHORTHANDS } }); }
  catch (e) { ctx.errors.push(`This formula has a mistake: ${String(e.message).replace(/^KaTeX parse error: /, '')}`); return `<code class="v-wrong">${esc(tex)}</code>`; }
}
function inline(text, ctx) {
  const kept = [], keep = h => `\uE000${kept.push(h) - 1}\uE001`;
  let s = text;
  s = s.replace(/(`+)([\s\S]*?[^`])\1(?!`)/g, (_, t, c) => keep(`<code>${esc(c.trim())}</code>`));
  s = s.replace(/\$\$([\s\S]+?)\$\$(?:\s*\{#eq:([\w-]+)\})?/g, (_, t, id) => {
    const n = id && ctx.refs['eq:' + id], h = formula(t.trim() + (n ? `\\tag{${n[0].replace(/[()]/g, '')}}` : ''), true, ctx);
    return keep(id ? `<span class="eq" id="eq-${id}">${h}</span>` : h); });
  s = s.replace(/\\\$/g, () => keep('$')).replace(/\$(?!\s)((?:[^$\\]|\\[\s\S])*?[^\s$\\]|(?:[^$\\]|\\[\s\S])*?\\[^\s])\$(?!\d)([,.;:)?]*)/g, (_, t, end) => keep(`<span class="nb">${formula(t, false, ctx)}${end}</span>`));
  for (let i; (i = s.indexOf('^[')) >= 0;) {                      // side notes, with brackets inside them
    let d = 1, j = i + 2; while (d && j < s.length) d += { '[': 1, ']': -1 }[s[j++]] || 0;
    if (d) { ctx.errors.push('A side note is not closed with ].'); break; }
    const n = ctx.notes = (ctx.notes || 0) + 1, body = s.slice(i + 2, j - 1).replace(/\uE000(\d+)\uE001/g, (_, k) => kept[k]);
    s = s.slice(0, i) + keep(`<span class="sr">${n}</span><span class="sn"><i class="sr">${n}</i> ${/\uE000|</.test(body) ? tail(s.slice(i + 2, j - 1), kept, ctx) : inline(body, ctx)}</span>`) + s.slice(j);
  }
  return tail(s, kept, ctx, keep);
}
function tail(s, kept, ctx, keep = h => `\uE000${kept.push(h) - 1}\uE001`) {
  s = s.replace(/\{@([\w:.-]+)\}/g, (_, k) => { const r = ctx.refs[k]; if (!r) { ctx.errors.push(`Nothing here is called ${k}.`); return keep(`<code class="v-wrong">${esc(k)}</code>`); } return keep(`<a class="x" href="${esc(r[1])}">${esc(r[0])}</a>`); });
  s = s.replace(/\\([\\`*_{}[\]()#+.!~^>-])/g, (_, c) => keep(esc(c)));
  s = esc(s).replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, t, u) => /^(https?:|[\w./#-]+$)/.test(u) ? `<a href="${u}">${t}</a>` : t);
  s = s.replace(/\*\*(?=\S)([\s\S]+?)(?<=\S)\*\*/g, '<strong>$1</strong>').replace(/\*(?=[^\s*])([\s\S]*?[^\s*])\*/g, '<em>$1</em>').replace(/(^|[\s(])_(?=\S)([^_]+)_(?!\w)/g, '$1<em>$2</em>');
  s = s.replace(/\^([^\s^]+)\^/g, '<sup>$1</sup>').replace(/~([^\s~]+)~/g, '<sub>$1</sub>');
  s = s.replace(/---/g, '—').replace(/--/g, '–').replace(/\.\.\./g, '…').replace(/(^|[\s(\[—–]|<\w+>)&quot;/g, '$1“').replace(/&quot;/g, '”').replace(/(^|[\s(\[“])'/g, '$1‘').replace(/'/g, '’');
  while (/\uE000\d+\uE001/.test(s)) s = s.replace(/\uE000(\d+)\uE001/g, (_, k) => kept[k]);
  return s;
}
const ITEM = /^(?:[-*+]|(\d+)[.)])\s+/;
function blocks(body) {                                             // paragraphs and lists inside a box or an answer
  const out = [];
  for (const b of body.split(/\n[ \t]*\n+/).filter(b => b.trim())) {
    const last = out[out.length - 1];
    if (last && ITEM.test(last) && (/^\s{2,}/.test(b) || (ITEM.test(b) && !!ITEM.exec(b)[1] === !!ITEM.exec(last)[1]))) out[out.length - 1] += '\n\n' + b; else out.push(b);
  }
  return out;
}
function plain(b, ctx) {
  let m;
  if ((m = b.match(/^(#{1,4}) ([\s\S]*)$/))) return `<h${m[1].length}>${inline(m[2].replace(/\s+#+$/, ''), ctx)}</h${m[1].length}>`;
  if (/^```/.test(b)) return `<pre class="src"><code>${esc(b.replace(/^```.*\n?|\n?```$/g, ''))}</code></pre>`;
  if (ITEM.test(b)) {
    const items = [], n = ITEM.exec(b)[1]; let loose = false;
    for (const l of b.split('\n')) { if (ITEM.test(l)) items.push(l.replace(ITEM, '')); else { if (!l.trim()) loose = true; items[items.length - 1] += '\n' + l.replace(/^\s{1,4}/, ''); } }
    const li = items.map(i => { const [first, ...rest] = i.trim().split(/\n(?=(?:[-*+]|\d+[.)])\s)/); return `<li>${loose ? all(first, ctx) : inline(first, ctx)}${rest.length ? all(rest.join('\n'), ctx) : ''}</li>`; }).join('');
    return n ? `<ol${n === '1' ? '' : ` start="${n}"`}>${li}</ol>` : `<ul>${li}</ul>`;
  }
  if (/^\|/.test(b) && /^\|[ :|-]+\|\s*$/m.test(b)) {
    const rows = b.split('\n').map(r => r.trim().replace(/^\||\|$/g, '').split(/(?<!\\)\|/).map(c => c.trim())), row = (r, t) => `<tr>${r.map(c => `<${t}>${inline(c, ctx)}</${t}>`).join('')}</tr>`;
    return `<div class="scroll"><table><thead>${row(rows[0], 'th')}</thead><tbody>${rows.slice(2).map(r => row(r, 'td')).join('')}</tbody></table></div>`;
  }
  return `<p>${inline(b, ctx)}</p>`;
}
const all = (body, ctx) => blocks(body).map(b => plain(b, ctx)).join('');
const pairs = (b, q, a) => [...b.replace(/\n:::\s*$/, '').matchAll(new RegExp(`^${q}: ([\\s\\S]*?)\\n${a}: ([\\s\\S]*?)(?=\\n${q}: |$(?![\\s\\S]))`, 'gm'))].map(m => [m[1].trim(), m[2].trim()]);
const parts = b => b.replace(/^\{\{|\}\}$/g, '').split('|').map(x => x.trim());

function one(b, ctx) {
  let m;
  if ((m = b.match(/^::: (math|key|history|algo) ?([^\n]*)\n([\s\S]*?)\n?:::\s*$/))) return `<section class="box ${m[1]}">${m[2] ? `<h4>${inline(m[2], ctx)}</h4>` : ''}${all(m[3], ctx)}</section>`;
  if (/^::: cards/.test(b)) return `<section class="cards"><h3>Recall</h3><p class="hint">Answer from memory, then check.</p><div class="deck">${pairs(b, 'Q', 'A').map(([q, a]) => `<div class="card"><p class="q">${inline(q, ctx)}</p><details><summary>Show answer</summary><div class="a">${inline(a, ctx)}</div></details></div>`).join('')}</div></section>`;
  if (/^::: problems/.test(b)) return `<section class="probs"><h3>Problems</h3>${pairs(b, 'P', 'S').map(([p, s], i) => `<div class="prob"><b>${ctx.number ? ctx.number + '.' : ''}${i + 1}</b><div>${all(p, ctx)}<details><summary>Worked solution</summary>${all(s, ctx)}</details></div></div>`).join('')}</section>`;
  if (/^\{\{(fig|widget)\b/.test(b)) {
    const p = parts(b), [tag, id, ...cls] = p[0].split(/\s+/), n = ctx.refs['fig:' + id], label = n ? n[0] : 'Figure', live = tag === 'widget', file = ctx.pictures[id];
    const pic = live ? `<div class="w" data-w="${esc(id)}"></div>` : file ? `<div class="fs"><img src="${esc(file)}" alt=""></div>` : `<div class="fs"><img class="lt" src="fig/${esc(id)}.svg" alt=""><img class="dk" src="fig/${esc(id)}-dark.svg" alt=""></div>`;
    return `<figure id="fig-${esc(id)}" class="${live ? 'wide widget' : esc(cls.join(' '))}">${pic}<figcaption><b>${label}.</b> ${inline(p[1] || '', ctx)}</figcaption></figure>`;
  }
  if (/^\{\{code\b/.test(b)) {
    const p = parts(b), file = p[0].split(/\s+/)[1] || '', id = file.replace(/\.py$/, ''), n = ctx.refs['code:' + id], out = ctx.outputs[file];
    const said = out == null ? '<div class="out v-later"><span>Output</span><pre>Run the program to see its output.</pre></div>' : `<div class="out"><span>Output</span><pre>${esc(out)}</pre></div>`;
    return `<div class="code" id="code-${esc(id)}"><p class="ct"><b>${n ? n[0] : 'Listing'}.</b> ${inline(p[1] || '', ctx)} <span class="fn">${esc(file)}</span></p><pre class="src"><code>${python((ctx.programs[file] || '').trimEnd())}</code></pre>${said}</div>`;
  }
  return all(b, ctx);
}

// Words that were taken out or put in, for the Changes view. A formula, note, reference or bold phrase counts as one word.
const WORDS = /\$\$[\s\S]+?\$\$(?:\s*\{#eq:[\w-]+\})?|\^\[(?:[^[\]]|\[[^\]]*\])*\]|\*\*[^*]+\*\*|\*[^*\s][^*]*\*|\$[^$]+\$|`[^`]+`|\[[^\]]+\]\([^)]+\)|\{@[^}]+\}|\s+|[^\s$^*`[{]+|[\s\S]/g;
function merge(a, b) {
  const x = a.match(WORDS) || [], y = b.match(WORDS) || [], n = x.length, m = y.length;
  if (n * m > 4e6) return null;
  const t = Array.from({ length: n + 1 }, () => new Uint16Array(m + 1));
  for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) t[i][j] = x[i] === y[j] ? t[i + 1][j + 1] + 1 : Math.max(t[i + 1][j], t[i][j + 1]);
  const runs = []; let i = 0, j = 0; const put = (k, w) => { const l = runs[runs.length - 1]; if (l && l[0] === k) l[1] += w; else runs.push([k, w]); };
  while (i < n || j < m) { if (i < n && j < m && x[i] === y[j]) { put('=', x[i++]); j++; } else if (i < n && (j >= m || t[i + 1][j] >= t[i][j + 1])) put('-', x[i++]); else put('+', y[j++]); }
  const out = []; let del = '', ins = '';                           // changes with only a space between them read better as one
  const flush = () => { if (del) out.push(['-', del]); if (ins) out.push(['+', ins]); del = ins = ''; };
  runs.forEach(([k, w], i) => { if (k === '-') del += w; else if (k === '+') ins += w; else if (!w.trim() && (del || ins) && runs[i + 1]) { del += w; ins += w; } else { flush(); out.push([k, w]); } });
  flush(); return out;
}
function changes(a, b, ctx) {                                       // null when old and new are better shown one after the other
  const lead = /^(#{1,4} )/, h = a.match(lead); if ((h && h[1]) !== ((b.match(lead) || [])[1] || null) || [a, b].some(x => /^(:::|\{\{|\||```)/.test(x) || ITEM.test(x) || /\n[ \t]*\n/.test(x))) return null;
  const strip = x => x.replace(lead, ''), runs = merge(strip(a), strip(b)); if (!runs) return null;
  const same = runs.filter(r => r[0] === '=').reduce((n, r) => n + r[1].length, 0); if (same < .45 * Math.max(a.length, b.length)) return null;
  const body = runs.map(([k, w]) => k === '=' ? inline(w, ctx) : !w.trim() ? (k === '+' ? w : '') : `<${k === '-' ? 'del' : 'ins'}>${inline(w.trim(), ctx)}</${k === '-' ? 'del' : 'ins'}> `).join('');
  return h ? `<h${h[1].length - 1}>${body}</h${h[1].length - 1}>` : `<p>${body}</p>`;
}
return { one, changes, pairs, parts, inline, python };
})();
