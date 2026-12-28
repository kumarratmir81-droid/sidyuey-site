'use strict';
// During the page-by-page migration, unconverted pages remain on the original site.
const migrated = new Set(['index.html']);
for (const a of document.querySelectorAll('a[data-route]')) {
  const route = a.dataset.route;
  if (migrated.has(route.split('#')[0])) a.setAttribute('href', route);
}
const toggle = document.querySelector('.menu-toggle');
const nav = document.getElementById('navigation');
toggle.addEventListener('click', () => {
  const open = nav.classList.toggle('open');
  toggle.setAttribute('aria-expanded', String(open));
});
const catalog = document.querySelector('.catalog-menu');
document.addEventListener('click', e => {
  if (!catalog.contains(e.target)) catalog.open = false;
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && catalog.open) {
    catalog.open = false;
    catalog.querySelector('summary').focus();
  }
});
const dialog = document.getElementById('lightbox');
let previousFocus = null;
for (const button of document.querySelectorAll('[data-image]')) {
  button.addEventListener('click', () => {
    previousFocus = button;
    const image = dialog.querySelector('img');
    image.src = button.dataset.image;
    image.alt = button.dataset.caption;
    dialog.querySelector('p').textContent = button.dataset.caption;
    dialog.showModal();
  });
}
dialog.querySelector('.close').addEventListener('click', () => dialog.close());
dialog.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
dialog.addEventListener('close', () => { if (previousFocus) previousFocus.focus(); });
