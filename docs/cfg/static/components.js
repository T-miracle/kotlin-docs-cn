// 标准 Writerside 会丢弃部分 Kotlin 站点扩展属性。保留原生的编辑器、折叠和链接。
(() => {
  const data = window.kotlinDocComponents;
  if (!data) return;
  const page = location.pathname.split('/').pop().replace(/\.html$/, '');
  const welcome = page === 'kotlin-tour-welcome';
  const track = data.tracks.find(items => items.includes(page));
  const meta = data.pages[page] || {};

  function prepareArticle(article) {
    // automaticLinkSummaries 是全站开关，只保留与上游子站一致的链接摘要。
    for (const link of article.querySelectorAll('a[data-tooltip]')) {
      const target = new URL(link.href).pathname.split('/').pop().replace(/\.html$/, '');
      if (!data.summaries.includes(target)) link.removeAttribute('data-tooltip');
    }
    // 页首 tldr 单独序列化成 HTML 片段，官网在这类摘要内不再弹出摘要。
    for (const el of article.querySelectorAll('.micro-format[data-content*="data-tooltip"]')) {
      const content = JSON.parse(el.dataset.content);
      if (!Array.isArray(content.microFormat)) continue;
      content.microFormat = content.microFormat.map(fragment =>
        fragment.replace(/ data-tooltip="[^"]*"/g, ''));
      el.dataset.content = JSON.stringify(content);
    }
    // 独立构建保留 as，预览则移除它。统一走标准链接渲染，保留悬浮摘要。
    for (const link of article.querySelectorAll('a[as="button"]')) {
      link.removeAttribute('as');
    }
    for (const [id, files] of Object.entries(meta.exercises || {})) {
      const block = document.getElementById(id);
      if (!block || block.querySelector('.hidden-dependency')) continue;
      block.dataset.targetPlatform = 'junit';
      // 参考答案是静态的折叠代码。插入子节点会被标准渲染器输出为 [object Object]。
      if (block.classList.contains('code-collapse')) continue;
      for (const file of files) {
        const input = document.createElement('textarea');
        input.className = 'hidden-dependency';
        input.hidden = true;
        input.textContent = data.files[file];
        block.append(input);
      }
    }
  }

  // Playground 仅在初始化时读取测试依赖，必须在 Writerside 解析文章之前补齐。
  // 等完整的 article 出现，避免把尚未解析完的代码截断。
  const prepare = new MutationObserver(() => {
    const article = document.querySelector('article.article');
    if (!article || (!article.nextSibling && !document.querySelector('body > script[src*="app.js"]'))) return;
    prepare.disconnect();
    prepareArticle(article);
  });
  prepare.observe(document.documentElement, { childList: true, subtree: true });
  document.addEventListener('DOMContentLoaded', () => prepare.disconnect(), { once: true });

  if (!welcome && !track && !meta.buttons && !meta.exercises) return;

  function decorate(article) {
    const buttons = [...(meta.buttons || [])];
    for (const link of article.querySelectorAll('a.link[href]')) {
      const index = buttons.findIndex(button =>
        link.getAttribute('href') === button.href && link.textContent.trim() === button.label);
      if (index === -1) continue;
      const [button] = buttons.splice(index, 1);
      link.dataset.mode = button.mode;
      link.dataset.icon = button.icon;
      link.classList.add('kotlin-action');
    }
    for (const [id, numbered] of Object.entries(meta.lists || {})) {
      const list = document.getElementById(id)?.closest('dl');
      if (!list) continue;
      list.dataset.appearance = 'clear';
      if (numbered) list.dataset.numbered = 'true';
    }
  }

  const prefix = location.pathname.slice(0, location.pathname.lastIndexOf('/') + 1);
  const lastKey = items => prefix + 'kotlin-tour:last:' +
    (items[0].startsWith('kotlin-tour-intermediate-') ? 'intermediate' : 'beginner');
  const completedKey = prefix + 'kotlin-docs:completed:';
  function read(key) {
    try { return localStorage.getItem(key); } catch { return null; }
  }
  function write(key, value) {
    try { localStorage.setItem(key, value); } catch { /* 禁用存储时仍可阅读和运行练习。 */ }
  }

  function showOverview() {
    for (const start of document.querySelectorAll('a[id^="kotlin-tour-start-"]')) {
      const items = data.tracks.find(group => start.getAttribute('href') === group[0] + '.html');
      if (!items) continue;
      const parent = start.parentElement;
      parent.querySelector('.tour-resume')?.remove();
      parent.querySelector('.tour-progress')?.remove();
      const last = read(lastKey(items));
      if (items.some(name => name + '.html' === last) && last !== start.getAttribute('href')) {
        const resume = document.createElement('a');
        resume.className = 'tour-resume';
        resume.href = last;
        resume.textContent = '继续学习';
        start.after(resume);
      }
      const count = items.filter(name => read(completedKey + name)).length;
      if (count) {
        const progress = document.createElement('span');
        progress.className = 'tour-progress';
        progress.textContent = '已读 ' + count + ' / ' + items.length + ' 章';
        parent.append(progress);
      }
    }
  }

  function trackReading(article) {
    if (page.startsWith('kotlin-tour-')) write(lastKey(track), page + '.html');
    const heading = meta.point && document.getElementById(meta.point);
    if (meta.point && !heading) return;
    // 标题本身可能在目录滚动时被替换，观察独立的阅读位置标记。
    const point = document.createElement('div');
    point.dataset.completionPoint = 'true';
    point.setAttribute('aria-hidden', 'true');
    if (heading) heading.parentElement.before(point);
    else article.append(point);
    const progress = document.createElement('span');
    progress.className = 'tour-progress';
    progress.setAttribute('role', 'status');
    article.querySelector('h1')?.parentElement.after(progress);
    const status = '第 ' + (track.indexOf(page) + 1) + ' / ' + track.length + ' 章';
    progress.textContent = status;
    function complete() {
      progress.textContent = status + ' · 已读';
      write(completedKey + page, '1');
    }
    if (read(completedKey + page)) complete();
    else {
      const observer = new IntersectionObserver(entries => {
        if (entries.some(entry => entry.isIntersecting)) {
          observer.disconnect();
          complete();
        }
      });
      observer.observe(point);
    }
  }

  // 只在 Writerside 挂载文章后运行一次，避免反复修改编辑器的 DOM。
  function mount() {
    const article = document.querySelector('[data-test="article"]');
    if (!article) return false;
    decorate(article);
    if (track) trackReading(article);
    if (welcome) {
      showOverview();
      window.addEventListener('pageshow', event => {
        if (event.persisted) showOverview();
      });
    }
    return true;
  }
  document.addEventListener('DOMContentLoaded', () => {
    if (mount()) return;
    const ready = new MutationObserver(() => {
      if (mount()) ready.disconnect();
    });
    ready.observe(document.body, { childList: true, subtree: true });
    setTimeout(() => ready.disconnect(), 10000);
  });
})();
