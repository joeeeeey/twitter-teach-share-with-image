// i18n toggle — ZH is the canonical text in the DOM; EN lives in data-en.
(function () {
  const nodes = document.querySelectorAll('[data-i18n]');
  // snapshot the authored ZH so toggling back is lossless
  nodes.forEach((el) => { el.dataset.zh = el.innerHTML; });

  function setLang(lang) {
    nodes.forEach((el) => {
      el.innerHTML = lang === 'en' ? (el.dataset.en ?? el.dataset.zh) : el.dataset.zh;
    });
    document.documentElement.lang = lang === 'en' ? 'en' : 'zh';
    document.body.classList.toggle('lang-en', lang === 'en');
    document.body.classList.toggle('lang-zh', lang !== 'en');
    document.querySelectorAll('.controls [data-lang]').forEach((b) => {
      b.classList.toggle('active', b.dataset.lang === lang);
    });
    try { localStorage.setItem('teachcard-lang', lang); } catch (e) {}
  }

  document.querySelectorAll('.controls [data-lang]').forEach((b) => {
    b.addEventListener('click', () => setLang(b.dataset.lang));
  });

  let saved = 'zh';
  try { saved = localStorage.getItem('teachcard-lang') || 'zh'; } catch (e) {}
  setLang(saved);
})();
