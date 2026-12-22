{ // an excerpt tells the landing page how tall it is, so that it never scrolls inside its frame
if (document.body.classList.contains('v-excerpt')) {
  const main = document.querySelector('main'), tell = () => parent.postMessage({ height: Math.ceil(main.getBoundingClientRect().height) }, location.origin);
  new ResizeObserver(tell).observe(main);
} else addEventListener('message', e => {
  const frame = [...document.querySelectorAll('iframe')].find(f => f.contentWindow === e.source);
  if (frame && e.origin === location.origin && e.data.height) frame.style.height = e.data.height + 'px';
});
}
