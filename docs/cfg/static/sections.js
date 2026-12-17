// 两个 WebHelp 实例有独立的 config.json 和 HelpTOC.json，跨站切换必须完整加载页面。
(() => {
  // WebHelp 初始化时从根元素读取语言，用内置中文资源渲染编辑链接和反馈表单。
  document.documentElement.lang = 'zh-CN';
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

  const months = 'January February March April May June July August September October November December'.split(' ');
  function localizeDate(container) {
    for (const text of container.childNodes) {
      if (text.nodeType !== Node.TEXT_NODE) continue;
      const match = /^(\d{1,2}) ([A-Za-z]+) (\d{4})$/.exec(text.data);
      if (!match) continue;
      const month = months.indexOf(match[2]) + 1;
      if (month) text.data = `${match[3]}年${month}月${Number(match[1])}日`;
    }
  }

  // 手机端主菜单挂在页眉之外，桌面端则在悬停时才创建子菜单。
  const menuSelector = '.kt-app__header, .kt-menu-vertical--level-0';
  const menuLabels = new Map([
    ['Main menu', '主菜单'], ['Home', '首页'], ['Solutions', '解决方案'],
    ['Case studies', '案例研究'], ['Docs', '文档'], ['Community', '社区'],
    ['Teach', '教学'], ['Play', '在线练习'],
    ['Multiplatform', '多平台'], ['Backend', '后端'], ['Android', 'Android 开发'],
    ['Kotlin LTS', 'Kotlin 长期支持版'], ['Language guide', '语言指南'],
    ['Multiplatform development', '多平台开发'], ['APIs overview', 'API 概览'],
    ['Standard library', '标准库'], ['Test library', '测试库'], ['Coroutines', '协程'],
    ['Serialization', '序列化'], ['Kotlin I/O library', 'Kotlin I/O 库'],
    ['Date and time', '日期和时间'], ['Collections Immutable', '不可变集合'],
    ['JVM Metadata', 'JVM 元数据'], ['Kotlin Gradle plugins', 'Kotlin Gradle 插件'],
    ['Playground', '在线运行代码'], ['Koans', 'Kotlin 习题']
  ]);

  function localizeMenu(menu) {
    const walker = document.createTreeWalker(menu, NodeFilter.SHOW_TEXT);
    for (let text = walker.nextNode(); text; text = walker.nextNode()) {
      const label = menuLabels.get(text.data.replaceAll('\u00a0', ' '));
      if (label) text.data = label;
    }
    const search = menu.querySelector('[data-test="search-button"]');
    if (search) search.setAttribute('aria-label', '搜索');
    const toggle = menu.querySelector('[data-test="header-hamburger"]');
    if (toggle) toggle.setAttribute('aria-label', '切换菜单');
    // 官网前端在菜单中硬编码了 /docs/。只替换文档入口，保留其他站外链接。
    if (!preview) {
      for (const a of menu.querySelectorAll('a[href^="/docs/"]')) {
        const page = a.getAttribute('href').slice(6);
        if (pages.includes(page) || page === 'api-references.html') a.href = new URL(page, root).href;
      }
    }
  }

  // Kotlin 自定义页脚不使用 WebHelp 语言包。只改文本节点，保留链接和退出跟踪的事件。
  const footerLabels = new Map([
    ['Contributing to Kotlin', '参与 Kotlin 开发'], ['Releases', '版本发布'],
    ['Press Kit', '媒体资料包'], ['Security', '安全'], ['Blog', '官方博客'],
    ['Issue Tracker', '问题跟踪器'], ['Brand Assets', '品牌资源'],
    ['Careers', '加入我们'], ['Kotlin Merch', 'Kotlin 周边'], ['Opt-Out', '停用跟踪'],
    ['Kotlin™ is protected under the', 'Kotlin™ 受'], ['Kotlin Foundation', 'Kotlin 基金会'],
    ['and licensed under the ', '保护，采用 '], ['Apache 2 license', 'Apache 2.0 许可证'],
    ['.', '。'], ['Supported and developed by ', '开发与支持：']
  ]);
  function localizeFooter(footer) {
    const walker = document.createTreeWalker(footer, NodeFilter.SHOW_TEXT);
    for (let text = walker.nextNode(); text; text = walker.nextNode()) {
      const original = text.data.replaceAll('\u00a0', ' ');
      if (original === 'and licensed under the ' && text.previousSibling?.data === ' ') {
        text.previousSibling.data = '';
      }
      const label = footerLabels.get(original);
      if (label) text.data = label;
    }
    const links = footer.querySelector('.kt-footer__links');
    const blog = 'https://blog.namichong.com/';
    if (!links || links.querySelector(`a[href="${blog}"]`)) return;
    const link = document.createElement('a');
    link.className = 'kt-footer__link kt-footer__link--bordered';
    link.href = blog;
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    link.textContent = '译者站点';
    links.append(link);
  }

  function mount() {
    document.querySelectorAll(menuSelector).forEach(localizeMenu);
    document.querySelectorAll('.sub-title__edit-info > span').forEach(localizeDate);
    document.querySelectorAll('.kt-footer').forEach(localizeFooter);
    for (const toc of document.querySelectorAll('ul[data-test="toc"]')) {
      const container = toc.parentElement;
      if (container.querySelector(':scope > .doc-sections')) continue;
      const first = container.querySelector(':scope > ul.toc') || toc;
      container.insertBefore(nav.cloneNode(true), first);
    }
  }

  // 移动版在菜单打开时才创建目录，Writerside 在切换页面时也可能重新挂载它。
  const observer = new MutationObserver(records => {
    for (const { addedNodes, target } of records) {
      // 单页导航可能只更新日期文本，窄屏切换时页脚也会重新创建署名。
      const element = target.nodeType === Node.TEXT_NODE ? target.parentElement : target;
      if (element?.closest(`${menuSelector}, .sub-title__edit-info, .kt-footer`)) return mount();
      for (const node of addedNodes) {
        if (node.nodeType !== 1) continue;
        const selector = `ul[data-test="toc"], ${menuSelector}, .sub-title__edit-info, .kt-footer`;
        if (node.matches(selector) || node.querySelector(selector)) return mount();
      }
    }
  });
  observer.observe(document.documentElement, { childList: true, characterData: true, subtree: true });
  mount();
})();
