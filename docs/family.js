/* Shared, same-origin version navigation across AgentDoG 2.0, 1.5 and 1.0. */
(() => {
  const header = document.querySelector('.family-header');
  if (!header) return;
  const versions = header.querySelector('#version-picker');
  const menu = header.querySelector('#menu-toggle');
  const chapters = header.querySelector('#nav-links');
  const language = header.querySelector('#language-toggle');
  const legacy = header.dataset.familyVersion !== '2.0';
  const closeChapters = () => {
    chapters.classList.remove('open');
    menu.setAttribute('aria-expanded', 'false');
  };
  const syncLanguageLinks = () => {
    const lang = document.documentElement.lang.startsWith('zh') ? 'zh' : 'en';
    header.querySelectorAll('[data-version-link]').forEach(link => {
      const target = new URL(link.getAttribute('href'), window.location.href);
      target.searchParams.set('lang', lang);
      // Keep links relative so the family stays together on any preview or official host.
      link.setAttribute('href', '../' + target.pathname.split('/').filter(Boolean).at(-1) + '/?' + target.searchParams);
    });
    language.textContent = lang === 'zh' ? 'EN' : '中文';
    language.setAttribute('aria-label', lang === 'zh' ? 'Switch to English' : '切换到中文');
    menu.setAttribute('aria-label', lang === 'zh' ? '切换导航菜单' : 'Toggle navigation');
  };
  if (legacy && new URLSearchParams(location.search).get('lang') === 'zh') {
    window.toggleLanguage?.();
  }
  syncLanguageLinks();
  language.addEventListener('click', () => {
    if (legacy) {
      const lang = document.documentElement.lang.startsWith('zh') ? 'zh' : 'en';
      const url = new URL(location.href);
      url.searchParams.set('lang', lang);
      history.replaceState(null, '', url);
    }
    syncLanguageLinks();
  });
  versions.querySelector('summary').addEventListener('click', () => {
    syncLanguageLinks();
    closeChapters();
  });
  versions.addEventListener('toggle', () => {
    if (versions.open) {
      syncLanguageLinks();
      closeChapters();
    }
  });
  menu.addEventListener('click', () => {
    const open = chapters.classList.toggle('open');
    menu.setAttribute('aria-expanded', String(open));
    versions.open = false;
  });
  chapters.querySelectorAll('a').forEach(link => link.addEventListener('click', closeChapters));
  document.addEventListener('click', event => {
    if (!versions.contains(event.target)) versions.open = false;
    if (!header.contains(event.target)) closeChapters();
  });
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    const hadVersions = versions.open;
    versions.open = false;
    closeChapters();
    if (hadVersions) versions.querySelector('summary').focus();
  });
  new MutationObserver(syncLanguageLinks).observe(document.documentElement, {attributes: true, attributeFilter: ['lang']});
})();
