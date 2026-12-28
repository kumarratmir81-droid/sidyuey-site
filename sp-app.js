'use strict';
// During the page-by-page migration, unconverted pages remain on the original site.
const migrated = new Set(["admiral.html", "alexandr.html", "amigo.html", "argo.html", "askona.html", "astoria.html", "atlant.html", "baden.html", "bar.html", "bella.html", "betta.html", "bond.html", "bsh.html", "ch430.html", "ch696.html", "ch9801.html", "ch_jp.html", "ch_tk.html", "chairs.html", "city.html", "conference.html", "deko.html", "dipl.html", "direktor.html", "divan.html", "dostavka.html", "drift.html", "ep600.html", "ep703.html", "ep705.html", "ep708.html", "ep911.html", "era.html", "erachair.html", "euro_leath.html", "euro_neleath.html", "euro_tkan.html", "fidgi.html", "fiks.html", "fiksplus.html", "forum.html", "fotogalery.html", "galant.html", "golf.html", "index.html", "index.html", "intellekta.html", "isit.html", "isitlux.html", "iso.html", "jack.html", "jaluzi.html", "jocker.html", "karta.html", "katalog.html", "ken.html", "kent.html", "keys.html", "king1.html", "klio.html", "kod.html", "kontakts-print.html", "kontakts.html", "kovrik.html", "kredo.html", "kron.html", "leath.html", "leo.html", "leon.html", "long.html", "manager.html", "managerch.html", "map.html", "mebel.html", "metall.html", "metro.html", "metta.html", "minikitchen.html", "minister.html", "mobile.html", "monolux.html", "msh.html", "mshl.html", "mustang.html", "neleath.html", "nerey.html", "news.html", "nov01.html", "nov02.html", "nov03.html", "nov04.html", "nov05.html", "nov06.html", "nov07.html", "nov08.html", "nov09.html", "nov10.html", "nov11.html", "nov12.html", "nov13.html", "nov14.html", "nov15.html", "novosti.html", "opera.html", "orion.html", "orioncf.html", "os.html", "pereg.html", "polo.html", "preschoolers.html", "prestige.html", "reception.html", "regal.html", "relax.html", "remont.html", "renome.html", "richard.html", "rio.html", "sam.html", "samba.html", "sambagtp.html", "samurai.html", "selim.html", "setka.html", "seven.html", "shmu.html", "sho.html", "siluet.html", "silwia_podl.html", "sovetnik.html", "sp279.html", "spring.html", "star.html", "stolica.html", "stolpr.html", "stool.html", "svet.html", "sylwia.html", "task.html", "taskgtp.html", "tema.html", "teodor.html", "tk.html", "tkan.html", "torus.html", "trend.html", "tsena.html", "ultra.html", "valencia.html", "vesh.html", "wood.html", "workplace.html", "yappi.html"]);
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
