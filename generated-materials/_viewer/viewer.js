{ // side menu, course switcher and progress line; the course's own script (book.js) marks chapters as read
const $$ = (s, r = document) => [...r.querySelectorAll(s)], side = document.querySelector('.v-side'), courses = document.querySelector('.v-courses'), you = document.querySelector('.v-you');
const button = document.querySelector('.v-menu'), line = document.querySelector('.v-progress');
for (const m of [courses, you].filter(Boolean)) {     // a public server shows no profile menu
  document.addEventListener('click', e => { if (!m.contains(e.target) || e.target.closest('nav a')) m.open = false; });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && m.open) { m.open = false; m.firstElementChild.focus({ preventScroll: true }); } });
}
if (side) {
  $$('.v-toggle', side).forEach(b => b.onclick = () => {
    const open = b.getAttribute('aria-expanded') !== 'true';
    b.setAttribute('aria-expanded', open); document.getElementById(b.getAttribute('aria-controls')).hidden = !open;
  });
  const toggle = open => { side.classList.toggle('open', open); button.setAttribute('aria-expanded', open); if (open) reveal(); };
  button.onclick = () => toggle(!side.classList.contains('open'));
  side.addEventListener('click', e => { if (e.target.closest('a')) toggle(false); });
  document.addEventListener('click', e => { if (!side.contains(e.target) && !button.contains(e.target)) toggle(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && side.classList.contains('open')) { toggle(false); button.focus({ preventScroll: true }); } });
  const show = el => { const a = el.getBoundingClientRect(), b = side.getBoundingClientRect(); if (a.top < b.top || a.bottom > b.bottom) side.scrollTop += a.top - b.top - b.height / 3; };
  const reveal = () => { for (const k of ['page', 'location']) { const c = side.querySelector(`[aria-current=${k}]`); if (c) show(c); } };
  // mark the section being read
  const links = $$('a[href^="#"]', side), heads = links.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1))));
  let last = -1, queued = false;
  const mark = () => {
    queued = false; let i = -1; const h = document.documentElement, end = innerHeight + scrollY >= h.scrollHeight - 2;
    line.style.width = 100 * h.scrollTop / Math.max(1, h.scrollHeight - innerHeight) + '%';
    heads.forEach((h, k) => { if (h && h.getBoundingClientRect().top < (end ? innerHeight : 140)) i = k; });
    if (i === last) return; if (links[last]) links[last].removeAttribute('aria-current');
    if (links[i]) { links[i].setAttribute('aria-current', 'location'); show(links[i]); } last = i;
  };
  if (document.querySelector('main').dataset.ch) { addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(mark); } }, { passive: true }); addEventListener('load', mark); mark(); }
}
}
