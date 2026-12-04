import { getCollection } from 'astro:content';
import { siteModeFromAstro } from '../site/mode.ts';
import { messages } from '../i18n/messages.ts';
import { categories, ingredients, menuItems, regions, responsibilityItems, stores } from './records.ts';
import { groupVisibleStores, presentResponsibility, selectBroths, selectIngredients, selectNews, selectStores } from './select.ts';
import type { Locale, NewsEntry } from './types.ts';
import { validateNews } from './validate.ts';

function normalizeDate(value: string | Date): string {
  if (typeof value === 'string') return value;
  if (Number.isNaN(value.getTime())) return '';
  return value.toISOString().slice(0, 10);
}

export async function loadNews(): Promise<NewsEntry[]> {
  const collection = await getCollection('news');
  const entries: NewsEntry[] = collection.map((entry) => {
    const body = entry.body?.trim();
    return {
      locale: entry.data.locale,
      slug: entry.data.slug,
      publishedAt: normalizeDate(entry.data.publishedAt),
      title: entry.data.title,
      approval: entry.data.approval,
      summary: entry.data.summary,
      category: entry.data.category,
      translationKey: entry.data.translationKey,
      storeId: entry.data.storeId,
      body: body ? body : undefined,
    };
  });
  validateNews(entries);
  return entries;
}

export async function getPublishedContent(locale: Locale) {
  const mode = siteModeFromAstro();
  const news = selectNews(await loadNews(), locale, mode);
  return {
    broths: selectBroths(menuItems, locale, mode),
    ingredients: selectIngredients(ingredients, locale, mode),
    storeGroups: groupVisibleStores(selectStores(stores, locale, mode), regions, locale),
    responsibility: presentResponsibility(responsibilityItems, locale, mode, messages[locale].responsibility.topics),
    news,
    categories,
  };
}
