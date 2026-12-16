// 两个 WebHelp 实例有独立的 config.json 和 HelpTOC.json，跨站切换必须完整加载页面。
(() => {
  const script = document.currentScript;
  const multi = script.dataset.section === 'mpd';
  const preview = ['localhost', '127.0.0.1'].includes(location.hostname) &&
    location.pathname.includes('/preview/');
  const root = new URL(multi ? '../../' : '../', script.src);
  const pages = ['home.html', 'multiplatform/get-started.html'];
  // Kotlin 页眉首次挂载时会请求这个固定地址来读取版本。只重定向该请求一次。
  if (!preview && root.pathname !== '/docs/') {
    const original = window.fetch;
    window.fetch = function fetchVersion(input, options) {
      if (input === '/docs/config.json') {
        if (window.fetch === fetchVersion) window.fetch = original;
        input = new URL('config.json', root);
      }
      return original.call(window, input, options);
    };
  }
  const nav = document.createElement('nav');
  nav.className = 'doc-sections';
  nav.setAttribute('aria-label', '文档切换');
  for (const [index, title] of ['语言', '多平台'].entries()) {
    const link = document.createElement('a');
    link.textContent = title;
    // IDEA 的内置预览只提供当前实例。另一个实例由本地双站预览提供。
    const current = multi === Boolean(index);
    const base = preview && !current ? 'http://127.0.0.1:18798/kotlin/' : root;
    link.href = new URL(pages[index], base).href;
    if (current) link.setAttribute('aria-current', 'true');
    nav.append(link);
  }

  function mount() {
    for (const toc of document.querySelectorAll('ul[data-test="toc"]')) {
      const container = toc.parentElement;
      if (container.querySelector(':scope > .doc-sections')) continue;
      const first = container.querySelector(':scope > ul.toc') || toc;
      container.insertBefore(nav.cloneNode(true), first);
    }
    // 官网前端在页眉中硬编码了 /docs/。只替换文档入口，保留其他站外链接。
    if (!preview) {
      for (const a of document.querySelectorAll('header a[href^="/docs/"]')) {
        const page = a.getAttribute('href').slice(6);
        if (pages.includes(page) || page === 'api-references.html') a.href = new URL(page, root).href;
      }
    }
  }

  // 移动版在菜单打开时才创建目录，Writerside 在切换页面时也可能重新挂载它。
  const observer = new MutationObserver(records => {
    for (const { addedNodes } of records) {
      for (const node of addedNodes) {
        if (node.nodeType !== 1) continue;
        const selector = 'ul[data-test="toc"], header, a[href^="/docs/"]';
        if (node.matches(selector) || node.querySelector(selector)) return mount();
      }
    }
  });
  observer.observe(document.documentElement, { childList: true, subtree: true });
  mount();
})();
