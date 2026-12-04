import assert from 'node:assert/strict';
import test from 'node:test';
import {
  categoryLanguageTargets,
  categoryRoutes,
  contactHref,
  detailLanguageTargets,
  detailRoutes,
  franchiseContactHref,
  getStaticPathsForTarget,
  homeSectionHref,
  hrefFor,
  hrefForIdentity,
  isGeneratedIdentity,
  itemHref,
  languageSwitchTargets,
  localePrefix,
  menuSubnav,
  newsStoreHref,
  pageLanguageTargets,
  pathParam,
  primaryNav,
  reservedNewsSlug,
  routeCatalog,
  routesForMode,
  sectionIds,
  utilityLanguageTargets,
  utilityRoutes,
} from '../src/site/routes.ts';
import type { NewsEntry } from '../src/data/types.ts';
import { resolveMode } from '../src/site/target.ts';

test('默认模式只有日文六页，预览模式有十八页', () => {
  const defaults = routesForMode('default');
  assert.deepEqual(defaults.map((route) => route.href), [
    '/',
    '/menu/',
    '/about/',
    '/stores/',
    '/sustainability/',
    '/news/',
  ]);
  assert.ok(defaults.every((route) => route.locale === 'ja'));

  const preview = routesForMode('local-preview');
  assert.deepEqual(preview.map((route) => route.href), [
    '/',
    '/menu/',
    '/about/',
    '/stores/',
    '/sustainability/',
    '/news/',
    '/en/',
    '/en/menu/',
    '/en/about/',
    '/en/stores/',
    '/en/sustainability/',
    '/en/news/',
    '/zh/',
    '/zh/menu/',
    '/zh/about/',
    '/zh/stores/',
    '/zh/sustainability/',
    '/zh/news/',
  ]);
  assert.equal(preview[0].path, undefined);
  assert.equal(preview.find((route) => route.href === '/zh/menu/')?.path, 'zh/menu');
  assert.equal(preview.find((route) => route.href === '/zh/news/')?.path, 'zh/news');
});

test('旧环境变量与未知模式都不授予预览路径', () => {
  const previous = process.env.SITE_MODE;
  try {
    delete process.env.SITE_MODE;
    assert.equal(getStaticPathsForTarget().length, 6);
    process.env.SITE_MODE = 'local-preview';
    assert.equal(getStaticPathsForTarget().length, 6);
    process.env.SITE_MODE = 'staging';
    assert.equal(getStaticPathsForTarget().length, 6);
  } finally {
    if (previous === undefined) delete process.env.SITE_MODE;
    else process.env.SITE_MODE = previous;
  }
});

test('语言切换只指向已生成的页面', () => {
  assert.deepEqual(languageSwitchTargets(pageLanguageTargets('menu', 'default'), 'ja'), []);
  assert.deepEqual(pageLanguageTargets('menu', 'local-preview').map((target) => target.href), ['/menu/', '/en/menu/', '/zh/menu/']);
  assert.deepEqual(languageSwitchTargets(pageLanguageTargets('home', 'local-preview'), 'zh-CN').map((target) => target.href), ['/', '/en/', '/zh/']);
  assert.deepEqual(languageSwitchTargets(pageLanguageTargets('stores', 'local-preview'), 'en').map((target) => target.href), ['/stores/', '/en/stores/', '/zh/stores/']);
  assert.deepEqual(languageSwitchTargets(pageLanguageTargets('news', 'default'), 'ja'), []);
  assert.equal(languageSwitchTargets(pageLanguageTargets('sustainability', 'local-preview'), 'zh-CN').some((target) => target.href === '/sustainability/'), true);
  assert.equal(hrefFor('about', 'zh-CN'), '/zh/about/');
  assert.equal(hrefFor('about', 'en'), '/en/about/');
  assert.equal(hrefFor('home', 'en'), '/en/');
  assert.equal(localePrefix('ja'), '');
  assert.equal(localePrefix('en'), '/en');
  assert.equal(hrefFor('sustainability', 'ja'), '/sustainability/');
});

test('汤底、门店、新闻和联系入口使用真实地址', () => {
  assert.equal(itemHref('ja', 'sample-soup-a'), '/menu/#item-sample-soup-a');
  assert.equal(itemHref('zh-CN', 'sample-soup-a'), '/zh/menu/#item-sample-soup-a');
  assert.equal(homeSectionHref('ja', 'stores'), '/#stores');
  assert.equal(homeSectionHref('ja', 'news'), '/#news');
  assert.equal(homeSectionHref('ja', 'contact'), '/#contact');
  assert.equal(homeSectionHref('zh-CN', 'stores'), '/zh/#stores');
  assert.equal(pathParam('/'), undefined);
  assert.equal(pathParam('/menu/'), 'menu');
});

test('分类页随语言生成，详情只跟随有正文的可见条目', () => {
  const entries: NewsEntry[] = [
    {
      locale: 'ja',
      slug: 'sample-topic-one',
      publishedAt: '2024-04-01',
      title: '甲',
      approval: 'sample',
      category: 'product',
      translationKey: 'sample-topic-one',
      body: '本文',
      storeId: 'sample-store-missing',
    },
    {
      locale: 'zh-CN',
      slug: 'sample-topic-yi',
      publishedAt: '2024-04-01',
      title: '乙',
      approval: 'sample',
      category: 'product',
      translationKey: 'sample-topic-one',
      body: '正文',
    },
    {
      locale: 'ja',
      slug: 'sample-topic-two',
      publishedAt: '2024-05-01',
      title: '丙',
      approval: 'sample',
      category: 'product',
      translationKey: 'sample-topic-two',
      body: '本文',
    },
    {
      locale: 'zh-CN',
      slug: 'sample-topic-er',
      publishedAt: '2024-05-01',
      title: '丁',
      approval: 'sample',
      category: 'product',
      translationKey: 'sample-topic-two',
      summary: '无正文',
    },
    {
      locale: 'ja',
      slug: 'sample-news-a',
      publishedAt: '2020-01-10',
      title: '旧',
      approval: 'sample',
      summary: '摘要',
    },
    {
      locale: 'ja',
      slug: 'sample-draft-a',
      publishedAt: '2024-07-01',
      title: '草稿',
      approval: 'draft',
      category: 'opening',
      body: '隐藏',
    },
    {
      locale: 'en',
      slug: 'sample-topic-first',
      publishedAt: '2024-04-01',
      title: 'First',
      approval: 'sample',
      category: 'product',
      translationKey: 'sample-topic-one',
      body: 'Body',
    },
    {
      locale: 'ja',
      slug: 'sample-topic-opening',
      publishedAt: '2024-06-01',
      title: '新店',
      approval: 'sample',
      category: 'opening',
      body: '予告',
      storeId: 'sample-store-b',
    },
  ];
  assert.deepEqual(categoryRoutes('default').map((route) => route.href), [
    '/news/category/opening/',
    '/news/category/product/',
    '/news/category/event/',
    '/news/category/responsibility/',
    '/news/category/media/',
  ]);
  assert.equal(categoryRoutes('local-preview').length, 15);
  assert.equal(categoryRoutes('local-preview').find((route) => route.locale === 'zh-CN' && route.category === 'responsibility')?.href, '/zh/news/category/responsibility/');
  assert.equal(categoryRoutes('local-preview').find((route) => route.locale === 'en' && route.category === 'opening')?.href, '/en/news/category/opening/');
  assert.deepEqual(detailRoutes('default', entries).map((route) => route.href), []);
  assert.deepEqual(detailRoutes('local-preview', entries).map((route) => route.href), [
    '/news/sample-topic-opening/',
    '/news/sample-topic-two/',
    '/news/sample-topic-one/',
    '/en/news/sample-topic-first/',
    '/zh/news/sample-topic-yi/',
  ]);
  const shared = detailLanguageTargets(entries[0], entries, 'local-preview');
  assert.deepEqual(shared.map((target) => target.href), [
    '/news/sample-topic-one/',
    '/en/news/sample-topic-first/',
    '/zh/news/sample-topic-yi/',
  ]);
  assert.deepEqual(languageSwitchTargets(detailLanguageTargets(entries[1], entries, 'local-preview'), 'zh-CN').map((target) => target.href), [
    '/news/sample-topic-one/',
    '/en/news/sample-topic-first/',
    '/zh/news/sample-topic-yi/',
  ]);
  assert.deepEqual(languageSwitchTargets(detailLanguageTargets(entries[2], entries, 'local-preview'), 'ja'), []);
  assert.deepEqual(languageSwitchTargets(detailLanguageTargets(entries[2], entries, 'default'), 'ja'), []);
  assert.deepEqual(categoryLanguageTargets('product', 'local-preview').map((target) => target.href), [
    '/news/category/product/',
    '/en/news/category/product/',
    '/zh/news/category/product/',
  ]);
  assert.deepEqual(languageSwitchTargets(categoryLanguageTargets('opening', 'default'), 'ja'), []);
  assert.equal(newsStoreHref('ja', 'sample-store-b', ['sample-store-a', 'sample-store-b']), '/stores/#store-sample-store-b');
  assert.equal(newsStoreHref('zh-CN', 'sample-store-b', ['sample-store-b']), '/zh/stores/#store-sample-store-b');
  assert.equal(newsStoreHref('ja', 'sample-store-missing', ['sample-store-b']), undefined);
  assert.equal(newsStoreHref('ja', undefined, ['sample-store-b']), undefined);
});

test('主导航只指向已生成页面，详情身份本身不构成地址', () => {
  assert.deepEqual(primaryNav('ja', 'default').map((item) => item.href), [
    '/menu/',
    '/stores/',
    '/about/',
    '/sustainability/',
    '/news/',
  ]);
  assert.deepEqual(primaryNav('zh-CN', 'default'), []);
  assert.deepEqual(menuSubnav('ja', 'default').map((item) => item.href), [
    '/menu/#menu-soup',
    '/menu/#zukan',
    '/menu/#howto',
    '/menu/#allergy',
  ]);
  assert.deepEqual(menuSubnav('zh-CN', 'local-preview').map((item) => item.href), [
    '/zh/menu/#menu-soup',
    '/zh/menu/#zukan',
    '/zh/menu/#howto',
    '/zh/menu/#allergy',
  ]);
  assert.equal(contactHref('ja', 'default'), '/contact/');
  assert.equal(contactHref('zh-CN', 'default'), undefined);
  assert.equal(contactHref('ja', 'local-preview'), '/contact/');
  assert.equal(contactHref('zh-CN', 'local-preview'), '/zh/contact/');
  assert.equal(contactHref('en', 'local-preview'), '/en/contact/');
  assert.equal(contactHref('en', 'default'), undefined);
  assert.equal(franchiseContactHref('ja', 'default'), '/contact/?type=franchise');
  assert.equal(franchiseContactHref('zh-CN', 'local-preview'), '/zh/contact/?type=franchise');
  assert.equal(franchiseContactHref('en', 'local-preview'), '/en/contact/?type=franchise');
  assert.equal(franchiseContactHref('zh-CN', 'default'), undefined);
  assert.deepEqual(utilityRoutes('default').map((route) => route.href), ['/contact/']);
  assert.deepEqual(utilityRoutes('local-preview').map((route) => route.href), [
    '/contact/',
    '/privacy/',
    '/terms/',
    '/en/contact/',
    '/en/privacy/',
    '/en/terms/',
    '/zh/contact/',
    '/zh/privacy/',
    '/zh/terms/',
  ]);
  assert.deepEqual(utilityLanguageTargets('contact', 'local-preview').map((target) => target.href), ['/contact/', '/en/contact/', '/zh/contact/']);
  assert.deepEqual(languageSwitchTargets(utilityLanguageTargets('privacy', 'local-preview'), 'zh-CN').map((target) => target.href), ['/privacy/', '/en/privacy/', '/zh/privacy/']);
  assert.deepEqual(languageSwitchTargets(utilityLanguageTargets('terms', 'default'), 'ja'), []);
  assert.deepEqual(languageSwitchTargets(utilityLanguageTargets('contact', 'default'), 'ja'), []);
  assert.equal(reservedNewsSlug, 'category');
  assert.equal(routeCatalog.some((identity) => identity.kind === 'news-detail'), true);
  assert.equal(routeCatalog.filter((identity) => identity.kind === 'news-category').length, 5);
  assert.equal(hrefForIdentity({ kind: 'contact' }, 'ja', 'default'), '/contact/');
  assert.equal(hrefForIdentity({ kind: 'contact' }, 'zh-CN', 'default'), undefined);
  assert.equal(hrefForIdentity({ kind: 'privacy' }, 'ja', 'local-preview'), '/privacy/');
  assert.equal(hrefForIdentity({ kind: 'privacy' }, 'ja', 'default'), undefined);
  assert.equal(hrefForIdentity({ kind: 'terms' }, 'zh-CN', 'local-preview'), '/zh/terms/');
  assert.equal(hrefForIdentity({ kind: 'terms' }, 'zh-CN', 'default'), undefined);
  assert.equal(hrefForIdentity({ kind: 'news-detail' }, 'ja', 'local-preview'), undefined);
  assert.equal(hrefForIdentity({ kind: 'news-category', category: 'opening' }, 'ja', 'local-preview'), '/news/category/opening/');
  assert.equal(hrefForIdentity({ kind: 'news-category', category: 'opening' }, 'zh-CN', 'default'), undefined);
  assert.equal(hrefForIdentity({ kind: 'news-category', category: 'responsibility' }, 'zh-CN', 'local-preview'), '/zh/news/category/responsibility/');
  assert.equal(isGeneratedIdentity({ kind: 'news-category', category: 'media' }), true);
  assert.equal(hrefForIdentity({ kind: 'page', pageKey: 'stores' }, 'ja', 'default'), '/stores/');
  assert.equal(hrefForIdentity({ kind: 'page', pageKey: 'news' }, 'zh-CN', 'default'), undefined);
  assert.equal(isGeneratedIdentity({ kind: 'page', pageKey: 'sustainability' }), true);
  assert.equal(isGeneratedIdentity({ kind: 'contact' }), true);
  assert.equal(isGeneratedIdentity({ kind: 'contact' }, 'local-preview'), true);
  assert.equal(isGeneratedIdentity({ kind: 'privacy' }), false);
  assert.equal(isGeneratedIdentity({ kind: 'privacy' }, 'local-preview'), true);
  assert.equal(isGeneratedIdentity({ kind: 'terms' }, 'local-preview'), true);
  assert.equal(isGeneratedIdentity({ kind: 'terms' }, 'default'), false);
  assert.equal(resolveMode('development'), 'default');
  assert.equal(resolveMode(''), 'default');
});

test('区块锚点与契约一致', () => {
  assert.equal(sectionIds.soup, 'soup');
  assert.equal(sectionIds.kodawari, 'kodawari');
  assert.equal(sectionIds.howto, 'howto');
  assert.equal(sectionIds.story, 'story');
  assert.equal(sectionIds.stores, 'stores');
  assert.equal(sectionIds.news, 'news');
  assert.equal(sectionIds.social, 'social-links');
  assert.equal(sectionIds.responsibility, 'responsibility');
  assert.equal(sectionIds.contact, 'contact');
  assert.equal(sectionIds.menuSoup, 'menu-soup');
  assert.equal(sectionIds.zukan, 'zukan');
  assert.equal(sectionIds.allergy, 'allergy');
  assert.equal(sectionIds.brand, 'brand');
  assert.equal(sectionIds.history, 'history');
  assert.equal(sectionIds.socialAction, 'social');
  assert.equal(sectionIds.company, 'company');
  assert.equal(sectionIds.numbers, 'numbers');
});
