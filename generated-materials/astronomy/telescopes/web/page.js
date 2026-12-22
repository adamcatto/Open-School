{ // layout of a course opened as files: contents drawer and progress line
const $ = s => document.querySelector(s);
const menu = $('#menu'), toc = $('#toc');
const toggle = v => { toc.classList.toggle('open', v); menu.setAttribute('aria-expanded', toc.classList.contains('open')); };
menu.onclick = () => toggle();
document.addEventListener('click', e => { if (!toc.contains(e.target) && e.target !== menu) toggle(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') toggle(false); });
if ($('main').dataset.ch) addEventListener('scroll', () => {
  const h = document.documentElement; $('.pg').style.width = 100 * h.scrollTop / Math.max(1, h.scrollHeight - innerHeight) + '%';
}, { passive: true });
}
