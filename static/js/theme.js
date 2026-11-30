(() => {
  const key = 'intellifaq-chat-theme';
  const root = document.documentElement;
  const initial = localStorage.getItem(key) || 'dark';
  root.dataset.theme = initial;
  document.addEventListener('DOMContentLoaded', () => {
    const button = document.getElementById('theme-toggle');
    const apply = theme => {
      root.dataset.theme = theme;
      localStorage.setItem(key, theme);
      if (button) {
        button.textContent = theme === 'dark' ? '☀ Light mode' : '☾ Dark mode';
        button.setAttribute('aria-label', theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode');
      }
    };
    apply(root.dataset.theme || 'dark');
    if (button) button.addEventListener('click', () => apply(root.dataset.theme === 'dark' ? 'light' : 'dark'));
  });
})();
