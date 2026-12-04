import type {
  Approval,
  Ingredient,
  IngredientCategory,
  Locale,
  MenuItem,
  MenuKind,
  NewsEntry,
  Region,
  ResponsibilityItem,
  Store,
  StoreStatus,
} from './types.ts';
import { APPROVALS, LOCALES, MENU_KINDS, NEWS_CATEGORY_KEYS, RESPONSIBILITY_TOPIC_IDS, STORE_STATUSES } from './types.ts';
import { reservedNewsSlug } from '../site/routes.ts';

const LOCALE_SET = new Set<string>(LOCALES);
const APPROVAL_SET = new Set<string>(APPROVALS);
const KIND_SET = new Set<string>(MENU_KINDS);
const STATUS_SET = new Set<string>(STORE_STATUSES);
const RESPONSIBILITY_SET = new Set<string>(RESPONSIBILITY_TOPIC_IDS);
const NEWS_CATEGORY_SET = new Set<string>(NEWS_CATEGORY_KEYS);
const ID_PATTERN = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

export function isIsoDate(value: string): boolean {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const year = Number(value.slice(0, 4));
  const month = Number(value.slice(5, 7));
  const day = Number(value.slice(8, 10));
  const date = new Date(Date.UTC(year, month - 1, day));
  return date.getUTCFullYear() === year && date.getUTCMonth() === month - 1 && date.getUTCDate() === day;
}

function fail(record: string, detail: string): never {
  throw new Error(`${record}：${detail}`);
}

function assertId(id: string, record: string): void {
  if (!ID_PATTERN.test(id)) fail(record, `id「${id}」必须是小写连字符形式`);
}

function assertUnique(ids: readonly string[], label: string): void {
  const seen = new Map<string, number>();
  ids.forEach((id, index) => {
    const previous = seen.get(id);
    if (previous !== undefined) {
      fail(`${label} id="${id}"`, `与第 ${previous + 1} 条记录的 id 重复`);
    }
    seen.set(id, index);
  });
}

function assertNamedTranslations(
  translations: Partial<Record<Locale, { name?: string }>>,
  record: string,
): void {
  for (const [locale, value] of Object.entries(translations)) {
    if (!LOCALE_SET.has(locale)) fail(record, `未知语言「${locale}」`);
    if (!value || typeof value.name !== 'string' || value.name.trim() === '') {
      fail(record, `语言「${locale}」缺少 name`);
    }
  }
}

export function validateLabels(
  items: readonly { id: string; translations: Partial<Record<Locale, { name: string }>> }[],
  label: string,
): void {
  items.forEach((item, index) => {
    const record = `${label}[${index}] id="${item.id}"`;
    assertId(item.id, record);
    assertNamedTranslations(item.translations, record);
  });
  assertUnique(
    items.map((item) => item.id),
    label,
  );
}

export function validateMenuItems(items: readonly MenuItem[]): void {
  items.forEach((item, index) => {
    const record = `MenuItem[${index}] id="${item.id}"`;
    assertId(item.id, record);
    if (!KIND_SET.has(item.kind)) fail(record, `kind「${String(item.kind)}」无效`);
    if (!APPROVAL_SET.has(item.approval)) fail(record, `approval「${String(item.approval)}」无效`);
    assertNamedTranslations(item.translations, record);
  });
  assertUnique(
    items.map((item) => item.id),
    'MenuItem',
  );
}

export function validateIngredients(
  items: readonly Ingredient[],
  categories: readonly IngredientCategory[],
): void {
  const categoryIds = new Set(categories.map((category) => category.id));
  items.forEach((item, index) => {
    const record = `Ingredient[${index}] id="${item.id}"`;
    assertId(item.id, record);
    if (!categoryIds.has(item.categoryId)) fail(record, `categoryId「${item.categoryId}」不存在`);
    if (!APPROVAL_SET.has(item.approval)) fail(record, `approval「${String(item.approval)}」无效`);
    assertNamedTranslations(item.translations, record);
  });
  assertUnique(
    items.map((item) => item.id),
    'Ingredient',
  );
}

export function validateStores(items: readonly Store[], regions: readonly Region[]): void {
  const regionIds = new Set(regions.map((region) => region.id));
  items.forEach((item, index) => {
    const record = `Store[${index}] id="${item.id}"`;
    assertId(item.id, record);
    if (!regionIds.has(item.regionId)) fail(record, `regionId「${item.regionId}」不存在`);
    if (!STATUS_SET.has(item.status)) fail(record, `status「${String(item.status)}」无效`);
    if (!APPROVAL_SET.has(item.approval)) fail(record, `approval「${String(item.approval)}」无效`);
    if (item.mapUrl !== undefined && typeof item.mapUrl !== 'string') {
      fail(record, 'mapUrl 必须是字符串');
    }
    assertNamedTranslations(item.translations, record);
  });
  assertUnique(
    items.map((item) => item.id),
    'Store',
  );
}

export function validateResponsibility(items: readonly ResponsibilityItem[]): void {
  items.forEach((item, index) => {
    const record = `ResponsibilityItem[${index}] id="${item.id}"`;
    assertId(item.id, record);
    if (!RESPONSIBILITY_SET.has(item.id)) fail(record, `id「${item.id}」不是社会责任主题`);
    if (!APPROVAL_SET.has(item.approval)) fail(record, `approval「${String(item.approval)}」无效`);
    for (const [locale, value] of Object.entries(item.translations)) {
      if (!LOCALE_SET.has(locale)) fail(record, `未知语言「${locale}」`);
      if (!value || value.title.trim() === '' || value.summary.trim() === '') {
        fail(record, `语言「${locale}」缺少 title 或 summary`);
      }
    }
  });
  assertUnique(
    items.map((item) => item.id),
    'ResponsibilityItem',
  );
}

export function validateNews(entries: readonly NewsEntry[]): void {
  const seenSlugs = new Map<string, number>();
  const seenKeys = new Map<string, number>();
  entries.forEach((entry, index) => {
    const record = `NewsEntry[${index}] locale="${entry.locale}" slug="${entry.slug}"`;
    if (!LOCALE_SET.has(entry.locale)) fail(record, `locale「${String(entry.locale)}」无效`);
    if (!ID_PATTERN.test(entry.slug)) fail(record, `slug「${entry.slug}」无效`);
    if (entry.slug === reservedNewsSlug) fail(record, `slug「${entry.slug}」保留给分类路径`);
    if (!APPROVAL_SET.has(entry.approval)) fail(record, `approval「${String(entry.approval)}」无效`);
    if (!isIsoDate(entry.publishedAt)) {
      fail(record, `publishedAt「${entry.publishedAt}」不是有效的 YYYY-MM-DD 日期`);
    }
    if (typeof entry.title !== 'string' || entry.title.trim() === '') fail(record, '缺少 title');
    if (entry.category !== undefined && !NEWS_CATEGORY_SET.has(entry.category)) {
      fail(record, `category「${String(entry.category)}」无效`);
    }
    if (entry.translationKey !== undefined && !ID_PATTERN.test(entry.translationKey)) {
      fail(record, `translationKey「${entry.translationKey}」无效`);
    }
    if (entry.storeId !== undefined && !ID_PATTERN.test(entry.storeId)) {
      fail(record, `storeId「${entry.storeId}」无效`);
    }
    const slugKey = `${entry.locale}:${entry.slug}`;
    const previousSlug = seenSlugs.get(slugKey);
    if (previousSlug !== undefined) {
      fail(record, `与第 ${previousSlug + 1} 条记录在同一语言下 slug 重复`);
    }
    seenSlugs.set(slugKey, index);
    if (entry.translationKey !== undefined) {
      const translationKey = `${entry.locale}:${entry.translationKey}`;
      const previousKey = seenKeys.get(translationKey);
      if (previousKey !== undefined) {
        fail(record, `translationKey「${entry.translationKey}」与第 ${previousKey + 1} 条记录在同一语言下重复`);
      }
      seenKeys.set(translationKey, index);
    }
  });
}

export function isApproval(value: string): value is Approval {
  return APPROVAL_SET.has(value);
}

export function isMenuKind(value: string): value is MenuKind {
  return KIND_SET.has(value);
}

export function isStoreStatus(value: string): value is StoreStatus {
  return STATUS_SET.has(value);
}
