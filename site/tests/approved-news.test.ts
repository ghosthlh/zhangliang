import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import test from 'node:test';

test('首条获批资讯通过冒烟，关联门店只链接到可渲染的店卡', () => {
  const site = path.resolve(import.meta.dirname, '..');
  const scratch = path.join(site, '.acceptance');
  fs.mkdirSync(scratch, { recursive: true });
  const project = fs.mkdtempSync(path.join(scratch, 'approved-news-'));

  function run(command: string, args: string[]) {
    const result = spawnSync(command, args, {
      cwd: project,
      env: { ...process.env, SITE_MODE: 'local-preview', ASTRO_TELEMETRY_DISABLED: '1' },
      encoding: 'utf8',
      timeout: 60_000,
    });
    assert.ifError(result.error);
    assert.equal(result.status, 0, `${command} ${args.join(' ')}\n${result.stdout}\n${result.stderr}`);
  }

  try {
    for (const entry of ['src', 'public', 'tests', 'astro.config.mjs', 'package.json', 'tsconfig.json']) {
      fs.cpSync(path.join(site, entry), path.join(project, entry), { recursive: true });
    }
    fs.symlinkSync(path.join(site, 'node_modules'), path.join(project, 'node_modules'), 'dir');
    fs.appendFileSync(path.join(project, 'src/data/records.ts'), `
const reviewRegion = { id: 'review-region', translations: { ja: { name: '検証地区' } } };
const reviewStore: Store = {
  id: 'review-store', regionId: reviewRegion.id, approval: 'approved', status: 'unknown',
  translations: { ja: { name: '検証店舗' }, en: { name: 'Review fixture store' } },
};
(regions as Region[]).push(reviewRegion);
(stores as Store[]).push(reviewStore);
validateLabels(regions, 'Region');
validateStores(stores, regions);
`);
    for (const [locale, slug, approval, title] of [
      ['ja', 'review-approval-probe', 'approved', '公開承認の検証見出し'],
      ['en', 'review-english-probe', 'approved', `A review fixture's "headline"`],
      ['ja', 'review-draft-probe', 'draft', '未公開草稿の検証見出し'],
    ]) {
      fs.writeFileSync(path.join(project, 'src', 'content', 'news', `${slug}.md`), [
        '---', `locale: ${locale}`, `slug: ${slug}`, 'publishedAt: 2026-01-10',
        `title: ${JSON.stringify(title)}`, `approval: ${approval}`, 'category: media', 'storeId: review-store',
        'summary: "隔離テスト用の仮データ"', '---', '', `Test fixture body: ${slug}`, '',
      ].join('\n'));
    }

    run('npm', ['run', 'build']);
    assert.equal(fs.existsSync(path.join(project, 'dist-preview')), false);
    const article = fs.readFileSync(path.join(project, 'dist/news/review-approval-probe/index.html'), 'utf8');
    assert.match(article, /公開承認の検証見出し/);
    assert.match(article, /Test fixture body: review-approval-probe/);
    assert.match(article, /href="\/stores\/#store-review-store"/);
    assert.match(fs.readFileSync(path.join(project, 'dist/stores/index.html'), 'utf8'), /id="store-review-store"/);
    assert.equal(fs.existsSync(path.join(project, 'dist/en')), false);
    assert.equal(fs.existsSync(path.join(project, 'dist/news/review-draft-probe')), false);
    run('npm', ['run', 'build:preview']);
    const preview = (route: string) => fs.readFileSync(path.join(project, 'dist-preview', route, 'index.html'), 'utf8');
    assert.equal(preview('en').includes('Review fixture store'), false, '英文首页不展示缺少地区译名的门店');
    assert.equal(preview('en/stores').includes('id="store-review-store"'), false);
    assert.equal(preview('en/news/review-english-probe').includes('href="/en/stores/#store-review-store"'), false, '英文资讯不得链接到不存在的店卡');
    run(process.execPath, ['--experimental-strip-types', 'tests/smoke.mjs']);
  } finally {
    fs.rmSync(project, { recursive: true, force: true });
  }
});
