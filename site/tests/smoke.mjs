import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { parseFrontmatter } from '@astrojs/internal-helpers/frontmatter';
import { messages } from '../src/i18n/messages.ts';
import { createStaticApp } from './static-server.mjs';

const failures = [];
const TEXT_EXT = new Set(['.html', '.css', '.js', '.mjs', '.svg', '.txt', '.json', '.xml', '.map']);
const ALLOWED_HTTP = new Set(['http://www.w3.org/2000/svg']);
const DRAFT_TITLE = '非公開テスト草稿 A';
const OLD_NEWS_JA = '架空のお知らせ A';
const OLD_NEWS_ZH = '虚构公告 A';
const NEWS_CATEGORIES = ['event', 'media', 'opening', 'product', 'responsibility'];
const NEWS_PREFIX = { ja: '', en: '/en', 'zh-CN': '/zh' };
const DETAIL_PATH = /^\/(?:(?:en|zh)\/)?news\/(?!category\/)[a-z0-9-]+\/$/;
const SAMPLE_EN = [
  'Fictional sample',
  'Fictional topic one',
  'A short fictional product note.',
  'This is fictional product copy. It is not an announcement.',
  'The rehearsal is complete. Nothing was sent.',
  'Privacy policy text has not been provided.',
];
const SAMPLE_JA = [
  '架空のサンプル',
  '試作用スープ A',
  '試作用食材 A',
  'サンプル分類 A',
  'サンプル店舗 A',
  'サンプル地域 A',
  'サンプル店舗 B',
  'サンプル地域 B',
  '架空の食と安心の短い説明です。',
  '架空の環境の短い説明です。',
  '架空の地域と人の短い説明です。',
];
const SAMPLE_ZH = [
  '虚构示例',
  '示例汤底 A',
  '示例食材 A',
  '示例分类 A',
  '示例门店 A',
  '示例地区 A',
  '示例门店 B',
  '示例地区 B',
  '虚构的食与安心短说明。',
  '虚构的环境短说明。',
  '虚构的地区与人短说明。',
];
const SAMPLE_BODY = [
  OLD_NEWS_JA,
  OLD_NEWS_ZH,
  '架空の話題一',
  '架空の話題二',
  '架空の新店予告',
  '架空の商品についての短い説明です。',
  '架空の別の商品についての短い説明です。',
  '架空の新しい店舗についての短い説明です。',
  '虚构话题一',
  '虚构话题二',
  '虚构新店预告',
  '虚构商品的短说明。',
  '虚构的另一则商品短说明。',
  '虚构新店的短说明。',
  'ローカル確認用の架空のお知らせです。',
  '用于本地确认的虚构公告。',
  '架空の商品本文です。',
  '架空の別商品本文です。',
  '架空の新店本文です。',
  '这是虚构的商品正文',
  '这是虚构的新店正文',
];
const newsRoot = path.resolve('src/content/news');
const newsEntries = relativeFiles(newsRoot).filter((file) => file.endsWith('.md')).map((file) => {
  const { frontmatter, content } = parseFrontmatter(fs.readFileSync(path.join(newsRoot, file), 'utf8'));
  const date = frontmatter.publishedAt;
  return {
    ...frontmatter,
    publishedAt: date instanceof Date ? date.toISOString().slice(0, 10) : date,
    body: content.trim(),
  };
});

function expect(condition, message) {
  if (!condition) failures.push(message);
}

function walk(dir) {
  const files = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) files.push(...walk(full));
    else files.push(full);
  }
  return files;
}

function relativeFiles(root) {
  return walk(root).map((file) => path.relative(root, file).split(path.sep).join('/')).sort();
}

function hrefs(html) {
  return [...html.matchAll(/\bhref="([^"]*)"/g)].map((match) => match[1]);
}

function metaContent(html, name) {
  const tags = html.match(/<meta\b[^>]*>/gi) ?? [];
  for (const tag of tags) {
    const nameMatch = tag.match(/\bname="([^"]+)"/i);
    const contentMatch = tag.match(/\bcontent="([^"]*)"/i);
    if (nameMatch?.[1] === name) return contentMatch?.[1];
  }
  return undefined;
}

function headingText(html, tag) {
  return [...html.matchAll(new RegExp(`<${tag}\\b[^>]*>([\\s\\S]*?)</${tag}>`, 'gi'))].map((match) =>
    match[1].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim(),
  );
}

function section(html, id) {
  const match = html.match(new RegExp(`<section\\b[^>]*\\bid="${id}"[\\s\\S]*?</section>`));
  return match?.[0] ?? '';
}

function visibleText(html) {
  return html.replace(/<[^>]+>/g, '');
}

function unexpectedUrls(text) {
  const matches = text.match(/https?:\/\/[^\s"'<>)]+/g) ?? [];
  return matches.filter((url) => !ALLOWED_HTTP.has(url));
}

function request(port, pathname) {
  return new Promise((resolve, reject) => {
    const req = http.request({
      hostname: '127.0.0.1',
      port,
      path: pathname,
      method: 'GET',
    }, (response) => {
      const chunks = [];
      response.on('data', (chunk) => chunks.push(chunk));
      response.on('end', () => {
        resolve({
          status: response.statusCode ?? 0,
          html: Buffer.concat(chunks).toString('utf8'),
          location: response.headers.location ?? '',
          type: response.headers['content-type'] ?? '',
        });
      });
    });
    req.on('error', reject);
    req.end();
  });
}

function assertCommonPage(html, locale, pageKey, options = {}) {
  const copy = messages[locale];
  const lang = locale;
  expect(new RegExp(`<html\\b[^>]*\\blang="${lang}"`).test(html), `${locale} ${pageKey} lang`);
  expect(html.includes('<title>') && html.match(/<title>([^<]*)<\/title>/)?.[1] === copy.meta[pageKey].title, `${locale} ${pageKey} 标题`);
  expect(metaContent(html, 'description') === copy.meta[pageKey].description, `${locale} ${pageKey} 描述`);
  expect(metaContent(html, 'robots') === 'noindex', `${locale} ${pageKey} noindex`);
  expect(!/rel=["']canonical["']/i.test(html), `${locale} ${pageKey} 不应有 canonical`);
  expect(!/hreflang=/i.test(html), `${locale} ${pageKey} 不应有 hreflang`);
  const h1 = headingText(html, 'h1');
  expect(h1.length === 1 && h1[0] === copy.headings[pageKey], `${locale} ${pageKey} 主标题 ${JSON.stringify(h1)}`);
  expect(hrefs(html).includes('#main'), `${locale} ${pageKey} 跳到主内容`);
  expect(html.includes('id="main"'), `${locale} ${pageKey} main`);
  expect(!/<form\b/i.test(html), `${locale} ${pageKey} 不应有表单`);
  if (!options.drill) {
    expect(!/<button\b/i.test(html), `${locale} ${pageKey} 不应有按钮`);
    expect(!/<script\b/i.test(html), `${locale} ${pageKey} 不应依赖脚本`);
  }
  expect(!/mailto:/i.test(html), `${locale} ${pageKey} 不应有邮箱链接`);
  expect(!/[¥￥]/.test(html), `${locale} ${pageKey} 不应有价格`);
  expect(!html.includes('営業時間') && !html.includes('营业时间'), `${locale} ${pageKey} 不应有营业时间`);
  const links = hrefs(html);
  expect(!links.some((href) => href === '#' || href === ''), `${locale} ${pageKey} 不应有空链接`);
  expect(html.includes('name="viewport"') && metaContent(html, 'viewport')?.includes('width=device-width'), `${locale} ${pageKey} viewport`);
}

function assertHeaderContact(html, locale, pathname) {
  const header = html.match(/<header\b[\s\S]*?<\/header>/)?.[0] ?? '';
  const contact = header.match(/<a\b[^>]*class="header-contact"[^>]*>[\s\S]*?<\/a>/)?.[0] ?? '';
  const href = `${NEWS_PREFIX[locale]}/contact/`;
  expect(hrefs(contact)[0] === href && visibleText(contact).trim() === messages[locale].headings.contact, `${pathname} 页头提供同语言的独立咨询入口`);
  expect(contact.includes('aria-current="page"') === (pathname === href), `${pathname} 页头咨询当前页状态`);
}

function assertContactDrill(html, locale, mode, pathname) {
  const copy = messages[locale].contactDrill;
  if (mode === 'default') {
    expect(html.includes(messages.ja.contactStatus) && html.includes(messages.ja.contactClosed), `${pathname} 渠道未启用`);
    expect(!/<form\b|<button\b|<input\b|<textarea\b|<select\b|<script\b/i.test(html), `${pathname} 没有演练控件`);
    expect(!html.includes(copy.done) && !html.includes('演练已完成，内容未发送'), `${pathname} 没有完成文案`);
    return;
  }
  expect(html.includes(copy.intro) && html.includes(copy.sampleHint) && html.includes(copy.scriptOff), `${pathname} 演练说明`);
  expect(html.includes('<template id="contact-drill-template"') && html.includes('id="contact-drill"'), `${pathname} 演练标记`);
  expect(html.includes('hidden'), `${pathname} 控件在脚本前隐藏`);
  expect(!/<form\b/i.test(html), `${pathname} 没有表单`);
  const script = html.match(/<script>([\s\S]*?)<\/script>/)?.[1] ?? '';
  expect(script.includes(copy.done), `${pathname} 完成文案只在脚本中`);
  const visible = html.replace(/<script[\s\S]*?<\/script>/gi, '');
  expect(!visible.includes(copy.done), `${pathname} 初始可见内容没有完成文案`);
  expect(script.includes('location.search') && !script.includes("get('step')") && !script.includes('get("step")'), `${pathname} 不从地址进入确认或完成`);
  for (const token of ['fetch(', 'XMLHttpRequest', 'WebSocket', 'sendBeacon', 'localStorage', 'sessionStorage', 'indexedDB', 'document.cookie', 'pushState', 'replaceState', 'location.assign', 'location.replace', 'location.href', 'innerHTML', 'document.write', 'eval(', 'new Function', 'mailto:']) {
    expect(!script.includes(token), `${pathname} 脚本含 ${token}`);
  }
}

function assertNoSamples(html, label) {
  for (const text of [...SAMPLE_JA, ...SAMPLE_ZH, ...SAMPLE_BODY, DRAFT_TITLE]) {
    expect(!html.includes(text), `${label} 不应包含 ${text}`);
  }
}

function newsHref(entry) {
  return `${NEWS_PREFIX[entry.locale]}/news/${entry.slug}/`;
}

function titleInHtml(title) {
  return title.replace(/\s+/g, ' ').trim()
    .replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;').replaceAll("'", '&#39;');
}

async function checkOutput(root, mode) {
  const files = relativeFiles(root);
  const visibleNews = newsEntries.filter((entry) => mode === 'preview'
    ? entry.approval === 'approved' || entry.approval === 'sample'
    : entry.locale === 'ja' && entry.approval === 'approved');
  const expectedDetails = new Map(visibleNews
    .filter((entry) => NEWS_CATEGORIES.includes(entry.category) && entry.body)
    .map((entry) => [newsHref(entry), entry]));
  const visibleTitles = new Set(visibleNews.map((entry) => entry.title));
  const hiddenTitles = new Set(newsEntries
    .filter((entry) => !visibleTitles.has(entry.title))
    .map((entry) => titleInHtml(entry.title)));
  const hiddenRoute = /^(?:\/(?:en|zh)(?:\/|$)|\/(?:privacy|terms)(?:\/|$))/;
  expect(files.includes('404.html'), `${mode} 缺少 404.html`);
  expect(!files.some((file) => path.basename(file).toLowerCase().includes('sitemap')), `${mode} 不应有 sitemap`);

  for (const file of files) {
    if (mode === 'default') expect(!hiddenRoute.test(`/${file}`), `默认产物 ${file} 是未发布路径`);
    if (!TEXT_EXT.has(path.extname(file))) continue;
    const text = fs.readFileSync(path.join(root, file), 'utf8');
    const urls = unexpectedUrls(text);
    expect(urls.length === 0, `${mode} ${file} 含远程地址 ${urls.join(', ')}`);
    expect(!text.includes(DRAFT_TITLE), `${mode} ${file} 含草稿标题`);
    expect(!/rel=["']canonical["']/i.test(text), `${mode} ${file} canonical`);
    expect(!/hreflang=/i.test(text), `${mode} ${file} hreflang`);
    expect(!/href\s*=\s*["']#["']/.test(text), `${mode} ${file} 空锚点`);
    if (file.endsWith('.html')) {
      const route = `/${file.replace(/index\.html$/, '')}`;
      if (DETAIL_PATH.test(route)) expect(expectedDetails.has(route), `${mode} 生成了不可见资讯详情 ${route}`);
      for (const href of hrefs(text).map((link) => link.split(/[?#]/, 1)[0])) {
        if (DETAIL_PATH.test(href)) expect(expectedDetails.has(href), `${mode} ${file} 链接到不可见资讯详情 ${href}`);
        if (mode === 'default') expect(!hiddenRoute.test(href), `${file} 链接到未发布路径 ${href}`);
      }
      for (const heading of ['h1', 'h2', 'h3'].flatMap((tag) => headingText(text, tag))) {
        expect(!hiddenTitles.has(heading), `${mode} ${file} 显示未经发布的资讯标题 ${heading}`);
      }
    }
    const drillFile = mode === 'preview' && (file === 'contact/index.html' || file === 'zh/contact/index.html' || file === 'en/contact/index.html');
    if (file.endsWith('.html') && !drillFile) {
      expect(!/<script\b/i.test(text), `${mode} ${file} 不应有脚本`);
      expect(!/<button\b/i.test(text), `${mode} ${file} 不应有按钮`);
      expect(!/<form\b/i.test(text), `${mode} ${file} 不应有表单`);
      expect(!/<input\b/i.test(text), `${mode} ${file} 不应有输入`);
    }
    if (file.endsWith('.html') && drillFile) {
      expect(!/<form\b/i.test(text), `${mode} ${file} 不应有表单`);
    }
    if (mode === 'default') {
      for (const textSample of [
        ...SAMPLE_JA,
        ...SAMPLE_ZH,
        ...SAMPLE_BODY,
        '简体中文',
        'demo@example.invalid',
        '000-0000-0000',
        '演習は完了しました。内容は送信していません。',
        '演练已完成，内容未发送',
        '送信しました',
        '提交成功',
        ...SAMPLE_EN,
      ]) {
        expect(!text.includes(textSample), `默认产物 ${file} 含 ${textSample}`);
      }
    }
  }

  const app = createStaticApp(root);
  const port = await app.listen(0);
  try {
    for (const [pathname, entry] of expectedDetails) {
      const { status, html } = await request(port, pathname);
      const title = titleInHtml(entry.title);
      const newsIndex = `${NEWS_PREFIX[entry.locale]}/news/`;
      expect(status === 200, `${mode} 可见资讯 ${pathname} 返回 ${status}`);
      expect(html.includes(`<html lang="${entry.locale}"`), `${pathname} 详情语言`);
      assertHeaderContact(html, entry.locale, pathname);
      const headings = headingText(html, 'h1');
      expect(headings.length === 1 && headings[0] === title, `${pathname} 详情标题`);
      expect(metaContent(html, 'robots') === 'noindex', `${pathname} 详情 noindex`);
      expect(/class="news-body">\s*\S/.test(html), `${pathname} 缺少正文`);
      expect(hrefs(html).includes(newsIndex) && hrefs(html).includes(`${newsIndex}category/${entry.category}/`), `${pathname} 详情回到列表和分类`);
      const article = html.split('id="related-news"', 1)[0];
      expect(article.includes(messages[entry.locale].sampleFlag) === (entry.approval === 'sample'), `${pathname} 资讯样例标记`);
    }
    const pages = [
      ['/', 'ja', 'home'],
      ['/menu/', 'ja', 'menu'],
      ['/about/', 'ja', 'about'],
      ['/stores/', 'ja', 'stores'],
      ['/sustainability/', 'ja', 'sustainability'],
      ['/news/', 'ja', 'news'],
      ['/contact/', 'ja', 'contact'],
    ];
    for (const category of NEWS_CATEGORIES) {
      pages.push([`/news/category/${category}/`, 'ja', 'news']);
    }
    if (mode === 'preview') {
      pages.push(
        ['/zh/', 'zh-CN', 'home'],
        ['/zh/menu/', 'zh-CN', 'menu'],
        ['/zh/about/', 'zh-CN', 'about'],
        ['/zh/stores/', 'zh-CN', 'stores'],
        ['/zh/sustainability/', 'zh-CN', 'sustainability'],
        ['/zh/news/', 'zh-CN', 'news'],
        ['/zh/contact/', 'zh-CN', 'contact'],
        ['/privacy/', 'ja', 'privacy'],
        ['/terms/', 'ja', 'terms'],
        ['/zh/privacy/', 'zh-CN', 'privacy'],
        ['/zh/terms/', 'zh-CN', 'terms'],
        ['/en/', 'en', 'home'],
        ['/en/menu/', 'en', 'menu'],
        ['/en/about/', 'en', 'about'],
        ['/en/stores/', 'en', 'stores'],
        ['/en/sustainability/', 'en', 'sustainability'],
        ['/en/news/', 'en', 'news'],
        ['/en/contact/', 'en', 'contact'],
        ['/en/privacy/', 'en', 'privacy'],
        ['/en/terms/', 'en', 'terms'],
      );
      for (const category of NEWS_CATEGORIES) {
        pages.push([`/zh/news/category/${category}/`, 'zh-CN', 'news']);
        pages.push([`/en/news/category/${category}/`, 'en', 'news']);
      }
    }

    for (const [pathname, locale, pageKey] of pages) {
      const response = await request(port, pathname);
      expect(response.status === 200, `${mode} ${pathname} 状态 ${response.status}`);
      assertCommonPage(response.html, locale, pageKey, { drill: mode === 'preview' && pageKey === 'contact' });
      assertHeaderContact(response.html, locale, pathname);
      const links = hrefs(response.html);
      if (mode === 'default') {
        expect(!links.some((href) => href === '/zh' || href.startsWith('/zh/') || href.startsWith('/zh#')), `${pathname} 含中文路由`);
        expect(!links.some((href) => href === '/en' || href.startsWith('/en/') || href.startsWith('/en#')), `${pathname} 含英文路由`);
        assertNoSamples(response.html, `默认 ${pathname}`);
      }
      const prefix = locale === 'en' ? '/en' : locale === 'zh-CN' ? '/zh' : '';
      const homeHref = `${prefix}/`;
      const menuHref = `${prefix}/menu/`;
      expect(response.html.includes(`<a class="brand" href="${homeHref}"`), `${pathname} Logo 回首页`);
      expect(JSON.stringify(hrefs(response.html.match(/<nav class="site-nav"[\s\S]*?<\/nav>/)?.[0] ?? '')) === JSON.stringify([
        menuHref,
        `${menuHref}#menu-soup`,
        `${menuHref}#zukan`,
        `${menuHref}#howto`,
        `${menuHref}#allergy`,
        `${prefix}/stores/`,
        `${prefix}/about/`,
        `${prefix}/sustainability/`,
        `${prefix}/news/`,
      ]), `${pathname} 主导航`);
      expect(response.html.includes('<details class="menu-sections">') && response.html.includes('<summary>'), `${pathname} 菜单可展开`);
      const footerExpected = [
        menuHref,
        `${prefix}/stores/`,
        `${prefix}/about/`,
        `${prefix}/sustainability/`,
        `${prefix}/news/`,
        `${prefix}/contact/`,
      ];
      if (mode === 'preview') footerExpected.push(`${prefix}/privacy/`, `${prefix}/terms/`);
      expect(JSON.stringify(hrefs(response.html.match(/<nav class="footer-nav"[\s\S]*?<\/nav>/)?.[0] ?? '')) === JSON.stringify(footerExpected), `${pathname} 页脚导航`);
      const forbiddenExact = mode === 'preview' ? [] : ['/privacy/', '/terms/', '/en/'];
      expect(!links.some((href) => forbiddenExact.includes(href.split('#')[0].split('?')[0])), `${pathname} 含未生成页面`);
      if (mode === 'default') expect(!links.some((href) => href.startsWith('/en/')), `${pathname} 含英文路径`);
      if (pageKey === 'contact') assertContactDrill(response.html, locale, mode, pathname);
      if (pageKey === 'privacy' || pageKey === 'terms') {
        const pending = pageKey === 'privacy' ? messages[locale].policy.pendingPrivacy : messages[locale].policy.pendingTerms;
        expect(response.html.includes(pending), `${pathname} 政策占位`);
        expect(!/<script\b|<form\b|<button\b|<input\b/i.test(response.html), `${pathname} 政策页没有演练控件`);
      }
      if (pageKey === 'news') {
        const category = pathname.match(/\/category\/([^/]+)\/$/)?.[1];
        const items = visibleNews.filter((entry) => entry.locale === locale && (!category || entry.category === category));
        const titles = headingText(response.html, category ? 'h3' : 'h2');
        for (const entry of items) {
          expect(titles.includes(titleInHtml(entry.title)), `${pathname} 缺少资讯 ${entry.slug}`);
          if (expectedDetails.has(newsHref(entry))) expect(links.includes(newsHref(entry)), `${pathname} 缺少详情入口 ${entry.slug}`);
        }
        if (items.length === 0) expect(response.html.includes(messages[locale].empty), `${pathname} 空态`);
      }
      if (pageKey === 'home' || pageKey === 'stores') {
        const isHome = pageKey === 'home';
        const candidates = visibleNews.filter((entry) => entry.locale === locale && (isHome || entry.category === 'opening'));
        candidates.sort((left, right) => right.publishedAt.localeCompare(left.publishedAt) || left.slug.localeCompare(right.slug));
        const items = isHome ? candidates.slice(0, 3) : candidates;
        const summary = section(response.html, isHome ? 'news' : 'openings');
        expect(JSON.stringify(headingText(summary, 'h3')) === JSON.stringify(items.map((entry) => titleInHtml(entry.title))), `${pathname} 资讯摘要和顺序`);
        for (const entry of items) {
          if (expectedDetails.has(newsHref(entry))) expect(hrefs(summary).includes(newsHref(entry)), `${pathname} 资讯摘要缺少详情入口 ${entry.slug}`);
        }
      }
      if (pageKey === 'sustainability' && mode === 'preview' && locale !== 'en') {
        expect(response.html.includes(messages[locale].responsibility.longformPending), `${pathname} 长文未提供`);
      }
      if (pageKey === 'sustainability' && mode === 'preview' && locale === 'en') {
        expect(response.html.includes(messages.en.empty) && !response.html.includes(messages.en.responsibility.longformPending), `${pathname} 缺英文译文时用空态`);
      }
      const stylesheet = links.find((href) => href.endsWith('.css'));
      if (stylesheet) {
        const cssPath = stylesheet.startsWith('/') ? stylesheet : new URL(stylesheet, `http://127.0.0.1${pathname}`).pathname;
        const css = await request(port, cssPath);
        expect(css.status === 200, `${cssPath} 状态 ${css.status}`);
        expect(css.html.includes(':focus-visible'), '样式缺少可见焦点');
        expect(css.html.includes('.store-directory:has(.region-group:target)'), '样式缺少区域筛选');
        expect(css.html.includes('.store-card:target'), '样式缺少店卡直达');
        expect(unexpectedUrls(css.html).length === 0, '样式含远程地址');
      } else {
        expect(response.html.includes(':focus-visible'), `${pathname} 缺少可见焦点样式`);
      }
      const icon = await request(port, '/favicon.svg');
      const ico = await request(port, '/favicon.ico');
      expect(icon.status === 200 && icon.html.includes('<svg'), `${pathname} favicon.svg`);
      expect(ico.status === 200, `${pathname} favicon.ico 状态 ${ico.status}`);
    }

    if (mode === 'preview') {
      const localePrefixes = [['ja', ''], ['en', '/en'], ['zh-CN', '/zh']];
      const sharedPages = ['', 'menu/', 'about/', 'stores/', 'sustainability/', 'news/', 'contact/', 'privacy/', 'terms/'];
      for (const [locale, prefix] of localePrefixes) {
        for (const page of sharedPages) {
          const pathname = `${prefix}/${page}`;
          const response = await request(port, pathname);
          const switcher = response.html.match(/<nav class="language-switch"[\s\S]*?<\/nav>/)?.[0] ?? '';
          const switchHrefs = hrefs(switcher);
          for (const [otherLocale, otherPrefix] of localePrefixes) {
            if (otherLocale === locale) continue;
            const alternate = `${otherPrefix}/${page}`;
            expect(switchHrefs.includes(alternate), `${pathname} 语言切换应指向 ${alternate}`);
          }
          expect(!switchHrefs.includes(pathname), `${pathname} 语言切换不应把当前页做成链接`);
        }
      }

      const jaHome = (await request(port, '/')).html;
      const zhHome = (await request(port, '/zh/')).html;
      const enHome = (await request(port, '/en/')).html;
      const jaMenu = (await request(port, '/menu/')).html;
      const zhMenu = (await request(port, '/zh/menu/')).html;
      const enMenu = (await request(port, '/en/menu/')).html;
      const jaAbout = (await request(port, '/about/')).html;
      const zhAbout = (await request(port, '/zh/about/')).html;
      const enAbout = (await request(port, '/en/about/')).html;

      for (const text of SAMPLE_JA) expect(jaHome.includes(text), `日文首页缺少 ${text}`);
      for (const text of SAMPLE_ZH) expect(!jaHome.includes(text), `日文首页不应有 ${text}`);
      for (const text of SAMPLE_ZH) expect(zhHome.includes(text), `中文首页缺少 ${text}`);
      for (const text of SAMPLE_JA) expect(!zhHome.includes(text), `中文首页不应有 ${text}`);
      expect(zhHome.includes('虚构示例'), '中文首页缺少虚构示例标识');
      expect(!jaHome.includes(DRAFT_TITLE) && !zhHome.includes(DRAFT_TITLE) && !enHome.includes(DRAFT_TITLE), '首页出现草稿');
      for (const text of [...SAMPLE_JA, ...SAMPLE_ZH]) expect(!enHome.includes(text), `英文首页不应有 ${text}`);
      expect(enHome.includes(messages.en.empty), '英文首页空态');
      expect(enMenu.includes(messages.en.empty) && enMenu.includes(`id="allergy"`), '英文菜单空态');

      const homeOrder = ['data-media="hero"', 'id="soup"', 'id="kodawari"', 'data-media="bowl"', 'id="howto"', 'id="story"', 'id="stores"', 'id="news"', 'id="responsibility"', 'id="social-links"', 'id="contact"'];
      let cursor = -1;
      for (const token of homeOrder) {
        const index = jaHome.indexOf(token);
        expect(index > cursor, `日文首页顺序缺少 ${token}`);
        cursor = index;
      }
      expect(section(jaHome, 'soup').includes('href="/menu/#item-sample-soup-a"'), '日文汤底链接');
      expect(section(zhHome, 'soup').includes('href="/zh/menu/#item-sample-soup-a"'), '中文汤底链接');
      expect(section(jaMenu, 'menu-soup').includes('id="item-sample-soup-a"'), '日文菜单锚点');
      expect(section(zhMenu, 'menu-soup').includes('id="item-sample-soup-a"'), '中文菜单锚点');
      for (const id of ['menu-soup', 'zukan', 'howto', 'allergy']) {
        expect(jaMenu.includes(`id="${id}"`) && jaMenu.includes(`href="#${id}"`), `日文菜单 ${id}`);
        expect(zhMenu.includes(`id="${id}"`) && zhMenu.includes(`href="#${id}"`), `中文菜单 ${id}`);
      }
      for (const id of ['brand', 'history', 'numbers', 'social', 'company']) {
        expect(jaAbout.includes(`id="${id}"`) && jaAbout.includes(`href="#${id}"`), `日文品牌页 ${id}`);
        expect(zhAbout.includes(`id="${id}"`) && zhAbout.includes(`href="#${id}"`), `中文品牌页 ${id}`);
        expect(enAbout.includes(`id="${id}"`) && enAbout.includes(`href="#${id}"`), `英文品牌页 ${id}`);
      }
      for (const id of ['brand', 'history', 'social', 'company']) {
        expect(section(jaAbout, id).includes(messages.ja.empty), `日文品牌页 ${id} 空态`);
        expect(section(zhAbout, id).includes(messages['zh-CN'].empty), `中文品牌页 ${id} 空态`);
        expect(section(enAbout, id).includes(messages.en.empty), `英文品牌页 ${id} 空态`);
      }
      for (const [homeHtml, aboutHtml, copy] of [
        [jaHome, jaAbout, messages.ja],
        [enHome, enAbout, messages.en],
        [zhHome, zhAbout, messages['zh-CN']],
      ]) {
        expect(section(homeHtml, 'story').includes(copy.numbersEmpty), `${copy.siteName} 首页数字摘要`);
        expect(section(aboutHtml, 'numbers').includes(copy.numbersEmpty), `${copy.siteName} 品牌数字空态`);
        expect(!/\d/.test(visibleText(section(aboutHtml, 'numbers'))), `${copy.siteName} 数字墙没有数字`);
        expect(!/\d/.test(visibleText(homeHtml.match(/data-numbers="summary"[\s\S]*?<\/div>/)?.[0] ?? '9')), `${copy.siteName} 首页数字摘要没有数字`);
      }
      expect(section(jaAbout, 'social').includes('href="/sustainability/"'), '品牌页社会行动仍进入独立页');
      expect(jaHome.includes('id="stores"') && jaHome.includes('id="news"') && jaHome.includes('id="contact"') && jaHome.includes('id="social-links"'), '日文首页保留原锚点');
      expect(zhHome.includes('id="stores"') && zhHome.includes('id="news"') && zhHome.includes('id="contact"'), '中文首页保留原锚点');
      expect(jaHome.includes('href="/contact/?type=franchise"') && zhHome.includes('href="/zh/contact/?type=franchise"'), '首页加盟联系页');
      expect(jaHome.includes('href="/stores/"') && jaHome.includes('href="/news/"') && zhHome.includes('href="/zh/stores/"'), '门店和资讯指向独立页');
      expect(jaMenu.includes('href="/stores/"') && zhMenu.includes('href="/zh/contact/"'), '菜单页通往门店页和联系页');
      expect(jaHome.includes(messages.ja.howto.summary) && !jaHome.includes(messages.ja.howto.steps[0]), '首页吃法只用摘要');
      expect(messages.ja.howto.steps.every((step) => jaMenu.includes(step)), '菜单吃法包含步骤');
      expect(section(jaHome, 'story').includes(messages.ja.empty) && section(jaHome, 'story').includes('href="/about/#numbers"'), '故事空态并连到数字墙');
      expect(section(jaMenu, 'allergy').includes(messages.ja.allergyStatus), '过敏原状态');
      expect(!jaMenu.includes('小麦') && !zhMenu.includes('花生'), '不应出现具体过敏原');
      expect(section(jaHome, 'social-links').includes(messages.ja.socialStatus), '社媒状态');
      expect(!section(jaHome, 'social-links').includes('href='), '社媒区块不应有链接');
      expect(section(jaHome, 'contact').includes(messages.ja.contactStatus) && section(jaHome, 'contact').includes('href="/contact/?type=franchise"'), '日文首页联系状态和加盟入口');
      expect(section(zhHome, 'contact').includes(messages['zh-CN'].contactStatus) && section(zhHome, 'contact').includes('href="/zh/contact/?type=franchise"'), '中文首页联系状态和加盟入口');
      expect(jaHome.includes('data-media="hero"') && jaHome.includes('data-media="bowl"'), '两个媒体占位');

      const jaStores = (await request(port, '/stores/')).html;
      const zhStores = (await request(port, '/zh/stores/')).html;
      const jaResponsibility = (await request(port, '/sustainability/')).html;
      const zhResponsibility = (await request(port, '/zh/sustainability/')).html;
      for (const id of ['region-sample-region-a', 'region-sample-region-b', 'store-sample-store-a', 'store-sample-store-b', 'stores-directory', 'openings']) {
        expect(jaStores.includes(`id="${id}"`), `日文门店页缺少 ${id}`);
        expect(zhStores.includes(`id="${id}"`), `中文门店页缺少 ${id}`);
      }
      expect(jaStores.includes('href="#stores-directory"') && jaStores.includes('href="#region-sample-region-a"') && jaStores.includes('href="#region-sample-region-b"'), '日文区域导航');
      expect(zhStores.includes('href="#region-sample-region-b"'), '中文区域导航');
      expect(jaStores.includes(messages.ja.storesPage.mapPending) && jaStores.includes('data-media="map"'), '日文地图未接入');
      expect(zhStores.includes(messages['zh-CN'].storesPage.mapPending), '中文地图未接入');
      expect(section(jaStores, 'openings').includes('href="/news/sample-topic-opening/"'), '新店预告链到已生成详情');
      expect(section(jaStores, 'openings').includes(messages.ja.newsPage.articleDate), '新店预告使用文章日期');
      expect(section(zhStores, 'openings').includes('href="/zh/news/sample-topic-kai/"'), '中文新店预告链到已生成详情');
      expect(!section(jaStores, 'openings').includes(OLD_NEWS_JA), '新店预告不含其他分类');
      expect(!jaStores.includes('営業中') && !zhStores.includes('营业中'), '样例门店不应计为营业中');
      expect(!jaStores.includes('href="https://') && !jaStores.includes('tel:') && !jaStores.includes('営業時間'), '样例门店无商用字段');
      expect(jaStores.includes('サンプル店舗 A') && jaStores.includes('サンプル店舗 B') && jaStores.includes('サンプル地域 B'), '日文门店完整列表');
      expect(!jaStores.includes('示例门店') && zhStores.includes('示例门店 B') && !zhStores.includes('サンプル店舗'), '门店语言隔离');
      for (const id of ['food-safety', 'environment', 'community']) {
        expect(jaResponsibility.includes(`id="${id}"`) && jaHome.includes(`href="/sustainability/#${id}"`), `日文社会责任 ${id}`);
        expect(zhResponsibility.includes(`id="${id}"`) && zhHome.includes(`href="/zh/sustainability/#${id}"`), `中文社会责任 ${id}`);
      }
      const jaSummary = section(jaHome, 'responsibility');
      const zhSummary = section(zhHome, 'responsibility');
      for (const text of ['架空の食と安心の短い説明です。', '架空の環境の短い説明です。', '架空の地域と人の短い説明です。']) {
        expect(jaSummary.includes(text) && jaResponsibility.includes(text), `日文摘要与完整页 ${text}`);
        expect(!zhSummary.includes(text) && !zhResponsibility.includes(text), `中文页不应有 ${text}`);
      }
      for (const text of ['虚构的食与安心短说明。', '虚构的环境短说明。', '虚构的地区与人短说明。']) {
        expect(zhSummary.includes(text) && zhResponsibility.includes(text), `中文摘要与完整页 ${text}`);
        expect(!jaSummary.includes(text) && !jaResponsibility.includes(text), `日文页不应有 ${text}`);
      }
      expect(!section(jaHome, 'social-links').includes('食と安心'), '社媒区不是社会责任');
      expect(section(jaAbout, 'social').includes('href="/sustainability/"') && section(jaAbout, 'social').includes(messages.ja.empty), '品牌页社会行动入口');
      expect(!section(jaAbout, 'social').includes('架空の食と安心'), '品牌页社会行动不放虚构正文');
      expect(jaResponsibility.includes('href="/news/category/responsibility/"'), '日文社会责任链到分类');
      expect(zhResponsibility.includes('href="/zh/news/category/responsibility/"'), '中文社会责任链到分类');
      expect(!jaHome.includes(OLD_NEWS_JA) && !zhHome.includes(OLD_NEWS_ZH), '首页最多三篇，旧摘要不在首页');
      const jaNews = (await request(port, '/news/')).html;
      const zhNews = (await request(port, '/zh/news/')).html;
      expect(jaNews.includes(OLD_NEWS_JA) && !jaNews.includes('href="/news/sample-news-a/"'), '旧摘要没有详情链接');
      expect(zhNews.includes(OLD_NEWS_ZH) && !zhNews.includes('href="/zh/news/sample-news-a/"'), '中文旧摘要没有详情链接');
      expect(zhNews.includes('虚构话题二') && !zhNews.includes('href="/zh/news/sample-topic-er/"'), '无正文的译文没有详情入口');
      const jaProduct = (await request(port, '/news/category/product/')).html;
      expect(jaProduct.includes('架空の話題一') && jaProduct.includes('架空の話題二') && !jaProduct.includes('架空の新店予告') && !jaProduct.includes(OLD_NEWS_JA), '商品分类是直接筛选结果');
      const jaDetail = (await request(port, '/news/sample-topic-one/')).html;
      const zhDetail = (await request(port, '/zh/news/sample-topic-yi/')).html;
      const jaSecond = (await request(port, '/news/sample-topic-two/')).html;
      const jaOpening = (await request(port, '/news/sample-topic-opening/')).html;
      expect(jaDetail.includes('架空の商品本文です。') && jaDetail.includes(messages.ja.newsPage.backToList), '日文详情有正文和返回列表');
      const related = section(jaDetail, 'related-news');
      expect(!hrefs(related).includes('/news/sample-topic-one/') && headingText(related, 'h3').length <= 3, '相关资讯不含本篇且最多三条');
      expect(!jaDetail.includes('sample-store-missing'), '缺失店卡不造链接');
      expect(jaOpening.includes('href="/stores/#store-sample-store-b"') && jaOpening.includes('サンプル店舗 B'), '合格店卡可直达');
      expect(jaOpening.includes('開店日はまだありません。'), '文章日期不代替开业日');
      const enDetail = (await request(port, '/en/news/sample-topic-first/')).html;
      const jaSwitch = jaDetail.match(/<nav class="language-switch"[\s\S]*?<\/nav>/)?.[0] ?? '';
      const secondSwitch = jaSecond.match(/<nav class="language-switch"[\s\S]*?<\/nav>/)?.[0] ?? '';
      const zhSwitch = zhDetail.match(/<nav class="language-switch"[\s\S]*?<\/nav>/)?.[0] ?? '';
      const enSwitch = enDetail.match(/<nav class="language-switch"[\s\S]*?<\/nav>/)?.[0] ?? '';
      const openingSwitch = jaOpening.match(/<nav class="language-switch"[\s\S]*?<\/nav>/)?.[0] ?? '';
      expect(hrefs(jaSwitch).includes('/zh/news/sample-topic-yi/') && hrefs(jaSwitch).includes('/en/news/sample-topic-first/'), '日文详情按翻译键对应');
      expect(!hrefs(jaSwitch).includes('/zh/news/sample-topic-one/') && !hrefs(jaSwitch).includes('/news/sample-topic-one/'), '详情语言不猜 slug');
      expect(hrefs(zhSwitch).includes('/news/sample-topic-one/') && hrefs(zhSwitch).includes('/en/news/sample-topic-first/'), '中文详情按翻译键对应');
      expect(hrefs(enSwitch).includes('/news/sample-topic-one/') && hrefs(enSwitch).includes('/zh/news/sample-topic-yi/'), '英文详情按翻译键对应');
      expect(!hrefs(enSwitch).includes('/en/news/sample-topic-one/'), '英文详情不使用日文 slug');
      expect(enDetail.includes('This is fictional product copy. It is not an announcement.') && enDetail.includes(messages.en.newsPage.backToList), '英文详情有正文和返回列表');
      expect(enDetail.match(/<title>([^<]*)<\/title>/)?.[1] === `Fictional topic one｜${messages.en.siteName}`, '英文详情标题');
      expect(metaContent(enDetail, 'description') === 'A short fictional product note.', '英文详情描述');
      expect(headingText(enDetail, 'h1')[0] === 'Fictional topic one', '英文详情主标题');
      expect(enDetail.includes('href="/en/news/"') && enDetail.includes('href="/en/news/category/product/"'), '英文详情回链和分类');
      expect(secondSwitch === '', '没有对应详情时省略语言入口');
      expect(hrefs(openingSwitch).includes('/zh/news/sample-topic-kai/') && !hrefs(openingSwitch).some((href) => href.startsWith('/en/')), '没有英文译文时省略英文入口');
      const enProduct = (await request(port, '/en/news/category/product/')).html;
      expect(enProduct.includes('Fictional topic one') && !enProduct.includes('架空の話題一') && !enProduct.includes('虚构话题'), '英文商品分类只显示英文译文');
      for (const category of NEWS_CATEGORIES) {
        const categoryPage = (await request(port, `/news/category/${category}/`)).html;
        const switcher = categoryPage.match(/<nav class="language-switch"[\s\S]*?<\/nav>/)?.[0] ?? '';
        expect(hrefs(switcher).includes(`/zh/news/category/${category}/`) && hrefs(switcher).includes(`/en/news/category/${category}/`), `${category} 分类语言切换`);
      }
      expect(section(jaHome, 'stores').includes('href="/stores/#store-sample-store-a"') && section(jaHome, 'stores').includes('href="/stores/#region-sample-region-b"'), '首页店卡直达');
    } else {
      const home = (await request(port, '/')).html;
      const menu = (await request(port, '/menu/')).html;
      const about = (await request(port, '/about/')).html;
      expect(home.includes(messages.ja.empty), '默认首页空态');
      expect(menu.includes(messages.ja.empty), '默认菜单空态');
      expect(about.includes(messages.ja.empty), '默认品牌页空态');
      expect(section(about, 'numbers').includes(messages.ja.numbersEmpty) && !/\d/.test(visibleText(section(about, 'numbers'))), '默认数字墙是空态');
      expect(section(home, 'story').includes(messages.ja.numbersEmpty) && section(home, 'story').includes('href="/about/#numbers"'), '默认首页数字摘要同源');
      expect(home.includes('id="stores"') && home.includes('id="news"') && home.includes('id="contact"'), '默认首页保留原锚点');
      expect(home.includes('href="/contact/?type=franchise"') && home.includes('href="/stores/"'), '默认首页加盟联系页与门店页');
      expect(section(home, 'contact').includes(messages.ja.contactStatus), '默认首页联系状态');
      expect(home.includes('data-media="hero"') && home.includes('data-media="bowl"'), '默认构建仍有媒体占位');
      expect(home.includes('id="responsibility"'), '默认首页社会责任摘要');
      const storesPage = (await request(port, '/stores/')).html;
      const responsibilityPage = (await request(port, '/sustainability/')).html;
      expect(storesPage.includes('data-media="map"') && storesPage.includes(messages.ja.storesPage.mapPending), '默认地图未接入');
      expect(responsibilityPage.includes('href="/news/category/responsibility/"'), '默认社会责任链到已生成分类');
      expect(!storesPage.includes('id="store-sample-store-a"') && !storesPage.includes('営業中'), '默认门店目录无样例');
      for (const id of ['food-safety', 'environment', 'community']) {
        expect(responsibilityPage.includes(`id="${id}"`) && home.includes(`href="/sustainability/#${id}"`), `默认社会责任 ${id}`);
      }
      expect(!responsibilityPage.includes(messages.ja.responsibility.longformPending), '默认社会责任不用预览长文说明冒充内容');
      expect(section(home, 'social-links').includes(messages.ja.socialStatus), '默认社媒状态仍在');
      expect(home.includes(messages.ja.howto.summary), '默认首页吃法摘要');
      for (const pathname of ['/zh/', '/zh/menu/', '/zh/about/', '/zh/stores/', '/zh/sustainability/', '/zh/news/', '/zh/news/category/opening/', '/en/', '/en/menu/', '/en/about/', '/en/contact/', '/en/privacy/', '/en/news/sample-topic-first/', '/privacy/', '/terms/', '/zh/contact/', '/zh/privacy/', '/zh/terms/']) {
        const response = await request(port, pathname);
        expect(response.status === 404, `默认 ${pathname} 应是 404，实际 ${response.status}`);
        expect(headingText(response.html, 'h1')[0] === messages.ja.headings.notFound, `默认 ${pathname} 错误页`);
      }
    }

    for (const pathname of ['/contact/?type=franchise', '/contact/?type=not-a-type', '/contact/?step=done']) {
      const queried = await request(port, pathname);
      expect(queried.status === 200, `${mode} ${pathname} 状态 ${queried.status}`);
      if (mode === 'default') {
        expect(!/<form\b|<button\b|<input\b|<textarea\b|<select\b|<script\b/i.test(queried.html), `${mode} ${pathname} 仍是状态页`);
        expect(!queried.html.includes('演练已完成，内容未发送') && !queried.html.includes('演習は完了しました。内容は送信していません。'), `${mode} ${pathname} 没有完成文案`);
      } else {
        const visible = queried.html.replace(/<script[\s\S]*?<\/script>/gi, '');
        expect(!visible.includes(messages.ja.contactDrill.done), `${pathname} 完成文案不在初始页面`);
        expect(!visible.includes('selected'), `${pathname} 静态标记不预选`);
      }
    }

    const hiddenPaths = [
      '/news/sample-draft-a/',
      '/news/sample-news-a/',
      '/news/category/',
      '/news/category/unknown/',
      '/news/not-a-topic/',
      ...(mode === 'preview'
        ? [
          '/news/sample-topic-yi/',
          '/news/sample-topic-kai/',
          '/news/sample-topic-first/',
          '/zh/news/sample-topic-one/',
          '/zh/news/sample-topic-er/',
          '/zh/news/sample-topic-two/',
          '/zh/news/sample-topic-first/',
          '/en/news/sample-topic-one/',
          '/en/news/sample-topic-two/',
          '/en/news/sample-topic-yi/',
        ]
        : ['/news/sample-topic-one/', '/news/sample-topic-two/', '/news/sample-topic-opening/', '/en/news/sample-topic-first/', '/zh/news/sample-topic-yi/']),
    ];
    for (const pathname of hiddenPaths) {
      const hidden = await request(port, pathname);
      expect(hidden.status === 404, `${mode} ${pathname} 应是 404，实际 ${hidden.status}`);
      expect(headingText(hidden.html, 'h1')[0] === messages.ja.headings.notFound, `${mode} ${pathname} 自定义 404`);
    }

    const missing = await request(port, '/this-route-does-not-exist');
    expect(missing.status === 404, `${mode} 未知地址状态 ${missing.status}`);
    expect(headingText(missing.html, 'h1')[0] === messages.ja.headings.notFound, `${mode} 自定义 404`);
    expect(hrefs(missing.html).includes('/'), `${mode} 404 返回首页`);
    expect(!missing.html.includes('data-media="hero"'), `${mode} 未知地址不应返回首页`);
    expect(missing.html.includes(messages.ja.notFound.message), `${mode} 404 说明`);

    const slash = await request(port, '/menu');
    expect(slash.status === 308 && slash.location === '/menu/', `${mode} 目录索引跳转 ${slash.status} ${slash.location}`);

    const sneak = await request(port, '/%2e%2e/%2e%2e/package.json');
    expect(sneak.status === 404, `${mode} 路径穿越状态 ${sneak.status}`);
    expect(!sneak.html.includes('restaurant-preview-site'), `${mode} 路径穿越不应读出 package.json`);
  } finally {
    await app.close();
  }
}

const defaultRoot = path.resolve('dist');
const previewRoot = path.resolve('dist-preview');
if (!fs.existsSync(defaultRoot) || !fs.existsSync(previewRoot)) {
  console.error('请先在 site 目录运行 npm run build 和 npm run build:preview。');
  process.exit(1);
}

await checkOutput(defaultRoot, 'default');
await checkOutput(previewRoot, 'preview');

if (failures.length > 0) {
  console.error(failures.map((failure) => `- ${failure}`).join('\n'));
  process.exit(1);
}

console.log('smoke ok');
