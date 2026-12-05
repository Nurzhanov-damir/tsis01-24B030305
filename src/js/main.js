(function () {
  'use strict';
  var menu = document.querySelector('.menu');
  var nav = document.getElementById('nav');
  var langButtons = document.querySelectorAll('[data-lang]');
  document.documentElement.classList.add('js');

  // Storage can be blocked by the browser, so every access is guarded.
  function readLang() {
    try { return localStorage.getItem('lang'); } catch (e) { return null; }
  }
  function saveLang(lang) {
    try { localStorage.setItem('lang', lang); } catch (e) { /* keep working without it */ }
  }

  function setLang(lang) {
    if (!Object.prototype.hasOwnProperty.call(window.I18N, lang)) lang = 'en';
    var text = window.I18N[lang];
    document.documentElement.lang = lang;
    document.title = text.title;
    document.querySelector('meta[name="description"]').content = text.desc;
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      el.textContent = text[el.dataset.i18n];
    });
    langButtons.forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.dataset.lang === lang));
    });
    saveLang(lang);
  }

  function setMenu(open) {
    nav.classList.toggle('open', open);
    menu.setAttribute('aria-expanded', String(open));
  }

  langButtons.forEach(function (b) {
    b.addEventListener('click', function () { setLang(b.dataset.lang); });
  });
  menu.addEventListener('click', function () { setMenu(menu.getAttribute('aria-expanded') !== 'true'); });
  nav.addEventListener('click', function (e) { if (e.target.tagName === 'A') setMenu(false); });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
      setMenu(false);
      menu.focus();
    }
  });

  setLang(readLang() || 'en');
}());
