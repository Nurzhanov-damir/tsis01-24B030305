(function () {
  'use strict';
  var LANGS = ['kk', 'ru', 'en'];
  var menu = document.querySelector('.menu');
  var nav = document.getElementById('nav');
  document.documentElement.classList.add('js');

  // Storage can be blocked by the browser, so every access is guarded.
  function readLang() {
    try { return localStorage.getItem('lang'); } catch (e) { return null; }
  }
  function saveLang(lang) {
    try { localStorage.setItem('lang', lang); } catch (e) { /* keep working without it */ }
  }

  function setLang(lang) {
    if (LANGS.indexOf(lang) === -1) lang = 'en';
    var text = window.I18N[lang];
    document.documentElement.lang = lang;
    document.title = text.title;
    document.querySelector('meta[name="description"]').content = text.desc;
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      el.textContent = text[el.dataset.i18n];
    });
    document.querySelectorAll('[data-lang]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.dataset.lang === lang));
    });
    saveLang(lang);
  }

  function setMenu(open) {
    nav.classList.toggle('open', open);
    menu.setAttribute('aria-expanded', String(open));
  }

  document.querySelectorAll('[data-lang]').forEach(function (b) {
    b.addEventListener('click', function () { setLang(b.dataset.lang); });
  });
  menu.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
  nav.addEventListener('click', function (e) { if (e.target.tagName === 'A') setMenu(false); });

  setLang(readLang() || 'en');
}());
