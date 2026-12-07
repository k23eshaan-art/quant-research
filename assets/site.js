(function () {
  'use strict';
  var root = document.documentElement;
  var themeButton = document.querySelector('.theme-toggle');
  var resetButton = document.querySelector('.system-theme');
  var media = window.matchMedia('(prefers-color-scheme: dark)');
  function isDark() {
    return root.dataset.theme ? root.dataset.theme === 'dark' : media.matches;
  }
  function updateThemeButton() {
    var dark = isDark();
    themeButton.setAttribute('aria-pressed', String(dark));
    themeButton.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
    themeButton.querySelector('.theme-label').textContent = dark ? 'Dark' : 'Light';
  }
  function saveTheme(value) {
    if (value) { root.dataset.theme = value; }
    else { delete root.dataset.theme; }
    try {
      if (value) { localStorage.setItem('eshaan-theme', value); }
      else { localStorage.removeItem('eshaan-theme'); }
    } catch (error) { /* Theme switching also works without persistence. */ }
    updateThemeButton();
  }
  if (themeButton && resetButton) {
    themeButton.hidden = false;
    resetButton.hidden = false;
    themeButton.addEventListener('click', function () { saveTheme(isDark() ? 'light' : 'dark'); });
    resetButton.addEventListener('click', function () { saveTheme(null); });
    if (media.addEventListener) { media.addEventListener('change', updateThemeButton); }
    updateThemeButton();
  }
  var menu = document.querySelector('.menu-toggle');
  var nav = document.querySelector('#site-nav');
  if (menu && nav) {
    function closeMenu() { menu.setAttribute('aria-expanded', 'false'); }
    menu.hidden = false;
    root.classList.add('nav-ready');
    menu.addEventListener('click', function () {
      menu.setAttribute('aria-expanded', String(menu.getAttribute('aria-expanded') !== 'true'));
    });
    nav.addEventListener('click', function (event) { if (event.target.closest('a')) { closeMenu(); } });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
        closeMenu(); menu.focus();
      }
    });
    document.addEventListener('click', function (event) {
      if (!nav.contains(event.target) && !menu.contains(event.target)) { closeMenu(); }
    });
    var narrow = window.matchMedia('(max-width: 66rem)');
    if (narrow.addEventListener) { narrow.addEventListener('change', closeMenu); }
  }
}());


(function () { 'use strict'; document.querySelectorAll('.print-page').forEach(function (button) { button.hidden = false; button.addEventListener('click', function () { window.print(); }); }); }());
