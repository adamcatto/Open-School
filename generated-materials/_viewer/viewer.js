{ // side menu and course switcher; the course's own script (book.js) opens the menu on phones and marks chapters as read
const $$ = (s, r = document) => [...r.querySelectorAll(s)], side = document.querySelector('.v-side'), courses = document.querySelector('.v-courses');
document.addEventListener('click', e => { if (!courses.contains(e.target)) courses.open = false; });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && courses.open) { courses.open = false; courses.firstElementChild.focus(); } });
if (side) {
  $$('.v-toggle', side).forEach(b => b.onclick = () => {
    const open = b.getAttribute('aria-expanded') !== 'true';
    b.setAttribute('aria-expanded', open); document.getElementById(b.getAttribute('aria-controls')).hidden = !open;
  });
  const close = () => { side.classList.remove('open'); document.getElementById('menu').setAttribute('aria-expanded', 'false'); };
  side.addEventListener('click', e => { if (e.target.closest('a')) close(); });
  const show = el => { const a = el.getBoundingClientRect(), b = side.getBoundingClientRect(); if (a.top < b.top || a.bottom > b.bottom) side.scrollTop += a.top - b.top - b.height / 3; };
  const reveal = () => { const c = side.querySelector('[aria-current=page]'); if (c) show(c); };
  reveal(); document.getElementById('menu').addEventListener('click', reveal);
  // mark the section being read
  const links = $$('a[href^="#"]', side), heads = links.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1))));
  let last = -1, queued = false;
  const mark = () => {
    queued = false; let i = -1; const end = innerHeight + scrollY >= document.documentElement.scrollHeight - 2;
    heads.forEach((h, k) => { if (h && h.getBoundingClientRect().top < (end ? innerHeight : 140)) i = k; });
    if (i === last) return; if (links[last]) links[last].removeAttribute('aria-current');
    if (links[i]) { links[i].setAttribute('aria-current', 'location'); show(links[i]); } last = i;
  };
  if (links.length) { addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(mark); } }, { passive: true }); addEventListener('load', mark); mark(); }
}
}
