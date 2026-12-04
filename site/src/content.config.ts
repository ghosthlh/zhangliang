import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { NEWS_CATEGORY_KEYS } from './data/types.ts';
import { isIsoDate } from './data/validate.ts';
import { reservedNewsSlug } from './site/routes.ts';

const publishedAt = z.preprocess((value) => {
  if (value instanceof Date && !Number.isNaN(value.getTime())) {
    return value.toISOString().slice(0, 10);
  }
  return value;
}, z.string().regex(/^\d{4}-\d{2}-\d{2}$/).refine((value) => isIsoDate(value), {
  message: 'publishedAt 必须是真实存在的 YYYY-MM-DD 日期',
}));

const news = defineCollection({
  loader: glob({
    pattern: '**/*.md',
    base: './src/content/news',
    // slug 只在同一语言内唯一，不能当作全集合 id。
    generateId: ({ entry }) => entry.replace(/\\/g, '/').replace(/^\.\//, '').replace(/\.md$/i, ''),
  }),
  schema: z.object({
    locale: z.enum(['ja', 'en', 'zh-CN']),
    slug: z.string().regex(/^[a-z0-9]+(?:-[a-z0-9]+)*$/).refine((value) => value !== reservedNewsSlug, {
      message: 'slug 保留给分类路径',
    }),
    publishedAt,
    title: z.string().min(1),
    approval: z.enum(['sample', 'draft', 'approved']),
    summary: z.string().optional(),
    category: z.enum(NEWS_CATEGORY_KEYS).optional(),
    translationKey: z.string().regex(/^[a-z0-9]+(?:-[a-z0-9]+)*$/).optional(),
    storeId: z.string().regex(/^[a-z0-9]+(?:-[a-z0-9]+)*$/).optional(),
  }),
});

export const collections = { news };
