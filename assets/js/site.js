// Progressive enhancement: navigation, photos and contact work without JavaScript.
const toggle = document.querySelector('.nav-toggle');
const nav = document.querySelector('#site-nav');
const mobile = window.matchMedia('(max-width: 900px)');
const resetNav = () => {
  toggle.hidden = !mobile.matches;
  nav.hidden = mobile.matches;
  toggle.setAttribute('aria-expanded', String(!nav.hidden));
};
resetNav();
mobile.addEventListener('change', resetNav);
toggle.addEventListener('click', () => {
  nav.hidden = !nav.hidden;
  toggle.setAttribute('aria-expanded', String(!nav.hidden));
  toggle.setAttribute('aria-label', nav.hidden ? 'Abrir menú' : 'Cerrar menú');
});
nav.addEventListener('click', (event) => {
  if (event.target.closest('a') && mobile.matches) {
    nav.hidden = true;
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Abrir menú');
  }
});
const dialog = document.querySelector('#photo-dialog');
if (dialog && typeof dialog.showModal === 'function') {
  document.querySelectorAll('[data-photo]').forEach(link => {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      const image = dialog.querySelector('img');
      image.src = link.href;
      image.alt = link.querySelector('img').alt;
      dialog.showModal();
    });
  });
  dialog.querySelector('button').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
}
