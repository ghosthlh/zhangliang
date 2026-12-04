import assert from 'node:assert/strict';
import fs from 'node:fs';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { brandStats, categories, ingredients, menuItems, regions, responsibilityItems, stores } from '../src/data/records.ts';
import {
  groupVisibleStores,
  hasDetailLink,
  homeNews,
  newsInCategory,
  presentResponsibility,
  relatedNews,
  selectBrandStats,
  selectBroths,
  selectIngredients,
  selectMenuItems,
  selectNews,
  selectStores,
  visibleMapUrl,
} from '../src/data/select.ts';
import type { MenuItem, NewsEntry, Store } from '../src/data/types.ts';
import { validateMenuItems, validateNews } from '../src/data/validate.ts';
import { localeLabels, messages } from '../src/i18n/messages.ts';
import { resolveMode } from '../src/site/target.ts';

test('未知模式按默认内容筛选', () => {
  assert.equal(resolveMode(undefined), 'default');
  assert.equal(resolveMode('local-preview'), 'local-preview');
  assert.equal(resolveMode('production'), 'default');
  assert.equal(selectMenuItems(menuItems, 'ja', resolveMode('staging')).length, 0);
});

test('已审批记录能进入默认筛选，缺译文会被跳过', () => {
  const approved: MenuItem = {
    id: 'approved-soup-test',
    kind: 'broth',
    approval: 'approved',
    translations: {
      ja: { name: '承認済みテストスープ' },
      'zh-CN': { name: '已审批测试汤底' },
    },
  };
  const jaOnly: MenuItem = {
    id: 'approved-ja-only',
    kind: 'broth',
    approval: 'approved',
    translations: { ja: { name: '日本語のみの承認済み' } },
  };
  assert.equal(selectMenuItems([approved], 'ja', 'default')[0]?.translation.name, '承認済みテストスープ');
  assert.equal(selectMenuItems([approved], 'zh-CN', 'default')[0]?.translation.name, '已审批测试汤底');
  assert.equal(selectMenuItems([jaOnly], 'ja', 'default').length, 1);
  assert.equal(selectMenuItems([jaOnly], 'zh-CN', 'default').length, 0);
  assert.equal(selectMenuItems([jaOnly], 'zh-CN', 'local-preview').length, 0);
});

test('草稿两边都不进入结果，样例只进入预览', () => {
  const sample: MenuItem = {
    id: 'sample-only',
    kind: 'broth',
    approval: 'sample',
    translations: { ja: { name: '見本' } },
  };
  const draft: MenuItem = {
    id: 'draft-only',
    kind: 'broth',
    approval: 'draft',
    translations: { ja: { name: '草稿' } },
  };
  assert.equal(selectMenuItems([sample, draft], 'ja', 'default').length, 0);
  assert.deepEqual(selectMenuItems([sample, draft], 'ja', 'local-preview').map((item) => item.id), ['sample-only']);
});

test('干货不进入汤底区块', () => {
  const dry: MenuItem = {
    id: 'approved-dry-test',
    kind: 'dry',
    approval: 'approved',
    translations: { ja: { name: '承認済み乾物' } },
  };
  assert.equal(selectBroths([dry], 'ja', 'default').length, 0);
  assert.equal(selectMenuItems([dry], 'ja', 'default').length, 1);
});

test('重复 id、无效枚举和坏日期会指向记录', () => {
  const item: MenuItem = {
    id: 'dup-soup',
    kind: 'broth',
    approval: 'approved',
    translations: { ja: { name: '重复甲' } },
  };
  assert.throws(() => validateMenuItems([item, { ...item, translations: { ja: { name: '重复乙' } } }]), (error: unknown) => {
    assert.ok(error instanceof Error);
    assert.match(error.message, /dup-soup/);
    assert.match(error.message, /重复/);
    return true;
  });
  assert.throws(() => validateMenuItems([{ ...item, id: 'bad-kind', kind: 'soup' } as unknown as MenuItem]), (error: unknown) => {
    assert.ok(error instanceof Error);
    assert.match(error.message, /bad-kind/);
    return true;
  });

  const news: NewsEntry = {
    locale: 'ja',
    slug: 'bad-date',
    publishedAt: '2020-02-31',
    title: '坏日期',
    approval: 'approved',
  };
  assert.throws(() => validateNews([news]), (error: unknown) => {
    assert.ok(error instanceof Error);
    assert.match(error.message, /bad-date/);
    assert.match(error.message, /2020-02-31/);
    return true;
  });
  const same: NewsEntry = {
    locale: 'ja',
    slug: 'same-slug',
    publishedAt: '2020-01-10',
    title: '甲',
    approval: 'approved',
  };
  assert.throws(() => validateNews([same, { ...same, title: '乙' }]), (error: unknown) => {
    assert.ok(error instanceof Error);
    assert.match(error.message, /same-slug/);
    assert.match(error.message, /重复/);
    return true;
  });
  validateNews([same, { ...same, locale: 'zh-CN', title: '乙' }]);
  assert.throws(() => validateNews([{ ...same, slug: 'category', title: '保留' }]), (error: unknown) => {
    assert.ok(error instanceof Error);
    assert.match(error.message, /category/);
    assert.match(error.message, /保留/);
    return true;
  });
  assert.throws(() => validateNews([{ ...same, category: 'launch' } as unknown as NewsEntry]), (error: unknown) => {
    assert.ok(error instanceof Error);
    assert.match(error.message, /launch/);
    return true;
  });
  const keyed: NewsEntry = { ...same, slug: 'keyed-a', translationKey: 'shared-topic' };
  assert.throws(() => validateNews([keyed, { ...keyed, slug: 'keyed-b', title: '丙' }]), (error: unknown) => {
    assert.ok(error instanceof Error);
    assert.match(error.message, /shared-topic/);
    assert.match(error.message, /重复/);
    return true;
  });
  validateNews([keyed, { ...keyed, locale: 'zh-CN', slug: 'keyed-other', title: '丁' }]);
  assert.throws(() => validateNews([{ ...same, storeId: 'Not A Store' }]), (error: unknown) => {
    assert.ok(error instanceof Error);
    assert.match(error.message, /storeId/);
    return true;
  });
});

test('首页、分类、详情和相关资讯使用同一排序结果', () => {
  const entries: NewsEntry[] = [
    { locale: 'ja', slug: 'z-current', publishedAt: '2024-01-01', title: '当前', approval: 'approved', category: 'product', body: '正文' },
    { locale: 'ja', slug: 'd-new', publishedAt: '2024-05-01', title: '新', approval: 'approved', category: 'product', body: '正文' },
    { locale: 'ja', slug: 'c-mid', publishedAt: '2024-04-02', title: '丙', approval: 'approved', category: 'product', body: '正文' },
    { locale: 'ja', slug: 'b-mid', publishedAt: '2024-04-02', title: '乙', approval: 'approved', category: 'product', body: '正文' },
    { locale: 'ja', slug: 'a-old', publishedAt: '2024-03-01', title: '旧', approval: 'approved', category: 'product', summary: '只有摘要' },
    { locale: 'ja', slug: 'open-one', publishedAt: '2024-06-01', title: '新店', approval: 'approved', category: 'opening', body: '预告' },
    { locale: 'zh-CN', slug: 'd-new', publishedAt: '2024-05-01', title: '中文同 slug', approval: 'approved', category: 'product', body: '正文' },
    { locale: 'ja', slug: 'plain', publishedAt: '2024-07-01', title: '无分类', approval: 'approved', summary: '旧摘要' },
  ];
  const visible = selectNews(entries, 'ja', 'default');
  assert.deepEqual(homeNews(visible).map((entry) => entry.slug), ['plain', 'open-one', 'd-new']);
  assert.deepEqual(newsInCategory(visible, 'product').map((entry) => entry.slug), ['d-new', 'b-mid', 'c-mid', 'a-old', 'z-current']);
  assert.deepEqual(newsInCategory(visible, 'opening').map((entry) => entry.slug), ['open-one']);
  assert.deepEqual(newsInCategory(visible, 'event'), []);
  const current = visible.find((entry) => entry.slug === 'z-current');
  assert.ok(current);
  assert.deepEqual(relatedNews(visible, current).map((entry) => entry.slug), ['d-new', 'b-mid', 'c-mid']);
  assert.equal(relatedNews(visible, current).some((entry) => entry.slug === 'z-current' || entry.slug === 'open-one' || entry.locale !== 'ja'), false);
  assert.equal(hasDetailLink(current), true);
  assert.equal(hasDetailLink(visible.find((entry) => entry.slug === 'a-old') as NewsEntry), false);
  assert.equal(hasDetailLink(visible.find((entry) => entry.slug === 'plain') as NewsEntry), false);
  assert.equal(hasDetailLink({ ...current, body: '  \n' }), false);
});

test('新闻按日期降序，同一天按 slug 升序', () => {
  const entries: NewsEntry[] = [
    { locale: 'ja', slug: 'b-slug', publishedAt: '2020-01-10', title: '乙', approval: 'approved' },
    { locale: 'ja', slug: 'later', publishedAt: '2020-02-01', title: '后', approval: 'approved' },
    { locale: 'ja', slug: 'a-slug', publishedAt: '2020-01-10', title: '甲', approval: 'approved' },
    { locale: 'ja', slug: 'hidden', publishedAt: '2020-03-01', title: '草稿', approval: 'draft' },
    { locale: 'zh-CN', slug: 'later', publishedAt: '2020-02-01', title: '中文', approval: 'approved' },
  ];
  assert.deepEqual(selectNews(entries, 'ja', 'default').map((entry) => entry.slug), ['later', 'a-slug', 'b-slug']);
  assert.deepEqual(selectNews(entries, 'zh-CN', 'default').map((entry) => entry.title), ['中文']);
});

test('地图链接只在已审批且为有效 https 时出现', () => {
  assert.equal(visibleMapUrl('sample', 'https://example.com/map'), undefined);
  assert.equal(visibleMapUrl('approved', 'http://example.com/map'), undefined);
  assert.equal(visibleMapUrl('approved', 'not a url'), undefined);
  assert.equal(visibleMapUrl('approved', 'https://example.com/maps/a'), 'https://example.com/maps/a');
});

test('随站虚构记录与简报一致，默认构建不会选中它们', () => {
  assert.equal(menuItems.length, 1);
  assert.equal(menuItems[0].id, 'sample-soup-a');
  assert.equal(menuItems[0].kind, 'broth');
  assert.equal(menuItems[0].approval, 'sample');
  assert.equal(menuItems[0].translations.ja?.name, '試作用スープ A');
  assert.equal(menuItems[0].translations['zh-CN']?.name, '示例汤底 A');
  assert.equal(ingredients[0].id, 'sample-ingredient-a');
  assert.equal(ingredients[0].categoryId, 'sample-category-a');
  assert.equal(ingredients[0].translations.ja?.name, '試作用食材 A');
  assert.equal(ingredients[0].translations['zh-CN']?.name, '示例食材 A');
  assert.equal(categories[0].translations.ja?.name, 'サンプル分類 A');
  assert.equal(categories[0].translations['zh-CN']?.name, '示例分类 A');
  assert.equal(stores.length, 2);
  assert.equal(regions.length, 2);
  assert.equal(stores[0].id, 'sample-store-a');
  assert.equal(stores[0].regionId, 'sample-region-a');
  assert.equal(stores[0].status, 'unknown');
  assert.equal(stores[0].mapUrl, undefined);
  assert.equal(stores[0].translations.ja?.address, undefined);
  assert.equal(stores[0].translations.ja?.name, 'サンプル店舗 A');
  assert.equal(stores[0].translations['zh-CN']?.name, '示例门店 A');
  assert.equal(stores[1].id, 'sample-store-b');
  assert.equal(stores[1].regionId, 'sample-region-b');
  assert.equal(stores[1].approval, 'sample');
  assert.equal(stores[1].status, 'unknown');
  assert.equal(stores[1].mapUrl, undefined);
  assert.equal(stores[1].translations.ja?.address, undefined);
  assert.equal(stores[1].translations['zh-CN']?.address, undefined);
  assert.equal(stores[1].translations.ja?.name, 'サンプル店舗 B');
  assert.equal(stores[1].translations['zh-CN']?.name, '示例门店 B');
  assert.equal(regions[0].id, 'sample-region-a');
  assert.equal(regions[1].id, 'sample-region-b');
  assert.equal(regions[0].translations.ja?.name, 'サンプル地域 A');
  assert.equal(regions[0].translations['zh-CN']?.name, '示例地区 A');
  assert.equal(regions[1].translations.ja?.name, 'サンプル地域 B');
  assert.equal(regions[1].translations['zh-CN']?.name, '示例地区 B');
  assert.equal(selectStores(stores, 'ja', 'default').length, 0);
  assert.deepEqual(selectStores(stores, 'ja', 'local-preview').map((item) => item.id), ['sample-store-a', 'sample-store-b']);
  assert.equal(responsibilityItems.length, 3);
  assert.ok(responsibilityItems.every((item) => item.approval === 'sample' && item.translations.ja?.body === undefined));
  assert.equal(selectBroths(menuItems, 'ja', 'default').length, 0);
  assert.equal(selectBroths(menuItems, 'ja', 'local-preview')[0]?.translation.name, '試作用スープ A');
  assert.equal(selectIngredients(ingredients, 'zh-CN', 'default').length, 0);
  assert.equal(selectIngredients(ingredients, 'zh-CN', 'local-preview')[0]?.translation.name, '示例食材 A');
  assert.equal(selectStores(stores, 'ja', 'local-preview')[0]?.translation.name, 'サンプル店舗 A');
});

test('区域只来自可见门店，社会责任三项在默认构建为空', () => {
  const extraRegion = {
    id: 'sample-region-c',
    translations: { ja: { name: '使われない地域' }, 'zh-CN': { name: '未使用地区' } },
  };
  const grouped = groupVisibleStores(selectStores(stores, 'ja', 'local-preview'), [...regions, extraRegion], 'ja');
  assert.deepEqual(grouped.map((group) => group.regionId), ['sample-region-a', 'sample-region-b']);
  assert.deepEqual(grouped.map((group) => group.stores.map((item) => item.id)), [['sample-store-a'], ['sample-store-b']]);
  assert.equal(groupVisibleStores(selectStores(stores, 'ja', 'default'), regions, 'ja').length, 0);

  const hidden: Store = {
    id: 'sample-store-hidden',
    regionId: 'sample-region-a',
    approval: 'draft',
    status: 'open',
    mapUrl: 'https://example.com/map',
    translations: { ja: { name: '非公開店舗', address: '架空の住所' } },
  };
  const visible = selectStores([hidden, ...stores], 'ja', 'local-preview');
  assert.equal(visible.some((item) => item.id === 'sample-store-hidden'), false);

  const fallback = messages.ja.responsibility.topics;
  const published = presentResponsibility(responsibilityItems, 'ja', 'default', fallback);
  assert.deepEqual(published.map((item) => item.id), ['food-safety', 'environment', 'community']);
  assert.ok(published.every((item) => item.summary === undefined && item.body === undefined && item.title === fallback[item.id]));
  const preview = presentResponsibility(responsibilityItems, 'ja', 'local-preview', fallback);
  assert.deepEqual(preview.map((item) => item.summary), [
    '架空の食と安心の短い説明です。',
    '架空の環境の短い説明です。',
    '架空の地域と人の短い説明です。',
  ]);
  assert.equal(presentResponsibility(responsibilityItems, 'zh-CN', 'local-preview', messages['zh-CN'].responsibility.topics)[1]?.summary, '虚构的环境短说明。');
});

test('文案使用约定的站点名、样例标识和空态', () => {
  assert.equal(messages.ja.siteName, '飲食店のプレビュー');
  assert.equal(messages.en.siteName, 'Restaurant preview');
  assert.equal(messages['zh-CN'].siteName, '餐饮品牌预览');
  assert.equal(messages.ja.sampleFlag, '架空のサンプル');
  assert.equal(messages['zh-CN'].sampleFlag, '虚构示例');
  assert.equal(localeLabels.ja, '日本語');
  assert.equal(localeLabels.en, 'English');
  assert.equal(localeLabels['zh-CN'], '简体中文');
  assert.equal(messages.ja.empty, '現在、公開できる情報はありません。');
  assert.equal(messages['zh-CN'].empty, '目前没有可展示的信息。');
  assert.equal(messages.ja.meta.home.title, '飲食店のプレビュー');
  assert.equal(messages.ja.meta.menu.title, 'メニュー｜飲食店のプレビュー');
  assert.equal(messages.ja.meta.about.title, 'ブランド｜飲食店のプレビュー');
  assert.equal(messages.ja.headings.notFound, 'ページが見つかりません');
  assert.equal(messages.ja.notFound.home, 'トップページへ戻る');
  assert.equal(messages['zh-CN'].meta.home.title, '餐饮品牌预览');
  assert.equal(messages['zh-CN'].meta.menu.title, '菜单｜餐饮品牌预览');
  assert.equal(messages['zh-CN'].meta.about.title, '品牌｜餐饮品牌预览');
  assert.equal(new Set(Object.values(messages.ja.meta).map((item) => item.description)).size, 10);
  assert.equal(messages.ja.contactDrill.done, '演習は完了しました。内容は送信していません。');
  assert.equal(messages.en.contactDrill.done, 'The rehearsal is complete. Nothing was sent.');
  assert.equal(messages['zh-CN'].contactDrill.done, '演练已完成，内容未发送');
  assert.equal(messages.en.numbersEmpty.includes('0'), false);
  assert.equal(/\d/.test(messages.ja.numbersEmpty), false);
  assert.equal(/\d/.test(messages.en.numbersEmpty), false);
  assert.equal(/\d/.test(messages['zh-CN'].numbersEmpty), false);
  assert.equal(messages.en.policy.pendingPrivacy, messages.en.meta.privacy.description);
  assert.equal(messages.ja.policy.pendingPrivacy, messages.ja.meta.privacy.description);
  assert.equal(messages['zh-CN'].policy.pendingTerms, messages['zh-CN'].meta.terms.description);
  assert.equal(messages.ja.contactDrill.samples.email, 'demo@example.invalid');
  assert.ok(!messages.ja.contactDrill.done.includes('送信しました'));
  assert.ok(!messages['zh-CN'].contactDrill.done.includes('提交成功'));
  assert.notEqual(messages.ja.meta.home.description, messages['zh-CN'].meta.home.description);
  assert.equal(messages.ja.howto.steps.length, 3);
  assert.equal(messages.en.howto.steps.length, 3);
  assert.equal(messages['zh-CN'].howto.steps.length, 3);
});

test('品牌数字缺字段、缺译文或未批准时不显示，源数据不造数字', () => {
  assert.deepEqual(brandStats, []);
  assert.equal(selectBrandStats(brandStats, 'ja', 'local-preview').length, 0);
  assert.equal(selectBrandStats(brandStats, 'en', 'default').length, 0);
  const complete = {
    id: 'stores-global',
    approval: 'approved' as const,
    translations: {
      ja: { label: '店', value: '12', scope: '全球', source: '内部台账', asOf: '2024-01-02' },
    },
  };
  assert.equal(selectBrandStats([complete], 'ja', 'default')[0]?.value, '12');
  assert.equal(selectBrandStats([complete], 'en', 'default').length, 0);
  assert.equal(selectBrandStats([complete], 'zh-CN', 'local-preview').length, 0);
  assert.equal(selectBrandStats([{ ...complete, approval: 'sample' }], 'ja', 'default').length, 0);
  assert.equal(selectBrandStats([{ ...complete, approval: 'draft' }], 'ja', 'local-preview').length, 0);
  assert.equal(selectBrandStats([{ ...complete, approval: 'sample' }], 'ja', 'local-preview')[0]?.asOf, '2024-01-02');
  assert.equal(selectBrandStats([{
    ...complete,
    translations: { ja: { label: '店', value: '12', scope: '全球', source: '内部台账' } },
  }], 'ja', 'default').length, 0);
  assert.equal(selectBrandStats([{
    ...complete,
    translations: { ja: { label: '店', value: '   ', scope: '全球', source: '内部台账', asOf: '2024-01-02' } },
  }], 'ja', 'default').length, 0);
  assert.equal(selectBrandStats([{
    ...complete,
    translations: { ja: { label: '店', value: '12', scope: '全球', source: '内部台账', asOf: '2024-02-31' } },
  }], 'ja', 'default').length, 0);
});

function readNewsFile(file: string): NewsEntry {
  const text = fs.readFileSync(file, 'utf8');
  const front = text.match(/^---\n([\s\S]*?)\n---/)?.[1];
  if (!front) throw new Error(`缺少 frontmatter: ${file}`);
  const field = (key: string) => {
    const line = front.match(new RegExp(`^${key}:\\s*(.+)$`, 'm'));
    if (!line) throw new Error(`${file} 缺少 ${key}`);
    return line[1].trim().replace(/^"|"$/g, '');
  };
  const optional = (key: string) => {
    const line = front.match(new RegExp(`^${key}:\\s*(.+)$`, 'm'));
    return line ? line[1].trim().replace(/^"|"$/g, '') : undefined;
  };
  const body = text.slice(text.indexOf('\n---\n') + 5).trim();
  return {
    locale: field('locale') as NewsEntry['locale'],
    slug: field('slug'),
    publishedAt: field('publishedAt'),
    title: field('title'),
    approval: field('approval') as NewsEntry['approval'],
    summary: optional('summary'),
    category: optional('category') as NewsEntry['category'],
    translationKey: optional('translationKey'),
    storeId: optional('storeId'),
    body: body || undefined,
  };
}

test('新闻原稿包含分类正文、单语正文、旧摘要和草稿', () => {
  const directory = fileURLToPath(new URL('../src/content/news/', import.meta.url));
  assert.deepEqual(fs.readdirSync(directory).sort(), [
    'en-sample-topic-one.md',
    'ja-sample-draft-a.md',
    'ja-sample-news-a.md',
    'ja-sample-topic-one.md',
    'ja-sample-topic-opening.md',
    'ja-sample-topic-two.md',
    'zh-cn-sample-news-a.md',
    'zh-cn-sample-topic-one.md',
    'zh-cn-sample-topic-opening.md',
    'zh-cn-sample-topic-two.md',
  ]);
  const entries = fs.readdirSync(directory).map((name) => readNewsFile(`${directory}/${name}`));
  validateNews(entries);
  const ja = selectNews(entries, 'ja', 'local-preview');
  const en = selectNews(entries, 'en', 'local-preview');
  const zh = selectNews(entries, 'zh-CN', 'local-preview');
  assert.deepEqual(selectNews(entries, 'ja', 'default').map((entry) => entry.title), []);
  assert.deepEqual(homeNews(ja).map((entry) => entry.slug), ['sample-topic-opening', 'sample-topic-two', 'sample-topic-one']);
  assert.equal(ja.some((entry) => entry.slug === 'sample-news-a' && entry.category === undefined && !hasDetailLink(entry)), true);
  assert.equal(ja.some((entry) => entry.title === '非公開テスト草稿 A'), false);
  const shared = ja.find((entry) => entry.translationKey === 'sample-topic-one');
  const sharedZh = zh.find((entry) => entry.translationKey === 'sample-topic-one');
  const sharedEn = en.find((entry) => entry.translationKey === 'sample-topic-one');
  assert.equal(shared?.slug, 'sample-topic-one');
  assert.equal(sharedZh?.slug, 'sample-topic-yi');
  assert.equal(sharedEn?.slug, 'sample-topic-first');
  assert.equal(en.some((entry) => entry.translationKey === 'sample-topic-two'), false);
  assert.equal(hasDetailLink(zh.find((entry) => entry.slug === 'sample-topic-er') as NewsEntry), false);
  assert.equal(hasDetailLink(ja.find((entry) => entry.translationKey === 'sample-topic-two') as NewsEntry), true);
  assert.deepEqual(newsInCategory(ja, 'product').map((entry) => entry.slug), ['sample-topic-two', 'sample-topic-one']);
  assert.deepEqual(newsInCategory(ja, 'opening').map((entry) => entry.storeId), ['sample-store-b']);
  assert.equal(entries.some((entry) => entry.title === '非公開テスト草稿 A' && entry.approval === 'draft' && entry.category === 'opening'), true);
});
