import type {
  Approval,
  BrandStat,
  BrandStatTranslation,
  Ingredient,
  Locale,
  MenuItem,
  NewsCategoryKey,
  NewsEntry,
  Region,
  ResponsibilityItem,
  ResponsibilityTopicId,
  Store,
} from './types.ts';
import { RESPONSIBILITY_TOPIC_IDS } from './types.ts';
import type { SiteMode } from '../site/target.ts';
import { allowedApprovals } from '../site/target.ts';

function takeLocalized<TRecord extends { approval: Approval; translations: Partial<Record<Locale, object>> }>(
  records: readonly TRecord[],
  locale: Locale,
  mode: SiteMode,
): Array<TRecord & { translation: NonNullable<TRecord['translations'][Locale]> }> {
  const approvals = new Set<Approval>(allowedApprovals(mode));
  const selected: Array<TRecord & { translation: NonNullable<TRecord['translations'][Locale]> }> = [];
  for (const record of records) {
    if (!approvals.has(record.approval)) continue;
    const translation = record.translations[locale];
    if (!translation) continue;
    selected.push({ ...record, translation });
  }
  return selected;
}

export function selectMenuItems(records: readonly MenuItem[], locale: Locale, mode: SiteMode) {
  return takeLocalized(records, locale, mode);
}

export function selectBroths(records: readonly MenuItem[], locale: Locale, mode: SiteMode) {
  return selectMenuItems(
    records.filter((item) => item.kind === 'broth'),
    locale,
    mode,
  );
}

export function selectIngredients(records: readonly Ingredient[], locale: Locale, mode: SiteMode) {
  return takeLocalized(records, locale, mode);
}

export function selectStores(records: readonly Store[], locale: Locale, mode: SiteMode) {
  return takeLocalized(records, locale, mode);
}

export interface StoreGroup<TStore> {
  regionId: string;
  regionName: string;
  stores: TStore[];
}

export function groupVisibleStores<TStore extends { regionId: string }>(
  items: readonly TStore[],
  regions: readonly Region[],
  locale: Locale,
): Array<StoreGroup<TStore>> {
  const groups: Array<StoreGroup<TStore>> = [];
  for (const item of items) {
    let group = groups.find((entry) => entry.regionId === item.regionId);
    if (!group) {
      const regionName = labelName(regions, item.regionId, locale);
      if (!regionName) continue;
      group = { regionId: item.regionId, regionName, stores: [] };
      groups.push(group);
    }
    group.stores.push(item);
  }
  return groups;
}

export interface BrandStatView {
  id: string;
  label: string;
  value: string;
  scope: string;
  source: string;
  asOf: string;
}

function filled(value: string | undefined): value is string {
  return typeof value === 'string' && value.trim() !== '';
}

function isCountDate(value: string): boolean {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const year = Number(value.slice(0, 4));
  const month = Number(value.slice(5, 7));
  const day = Number(value.slice(8, 10));
  const date = new Date(Date.UTC(year, month - 1, day));
  return date.getUTCFullYear() === year && date.getUTCMonth() === month - 1 && date.getUTCDate() === day;
}

function completeStat(translation: BrandStatTranslation): BrandStatView | undefined {
  if (!filled(translation.label) || !filled(translation.value) || !filled(translation.scope) || !filled(translation.source) || !filled(translation.asOf)) {
    return undefined;
  }
  const asOf = translation.asOf.trim();
  if (!isCountDate(asOf)) return undefined;
  return {
    id: '',
    label: translation.label.trim(),
    value: translation.value.trim(),
    scope: translation.scope.trim(),
    source: translation.source.trim(),
    asOf,
  };
}

export function selectBrandStats(records: readonly BrandStat[], locale: Locale, mode: SiteMode): BrandStatView[] {
  const approvals = new Set<Approval>(allowedApprovals(mode));
  const views: BrandStatView[] = [];
  for (const record of records) {
    if (!approvals.has(record.approval)) continue;
    const translation = record.translations[locale];
    if (!translation) continue;
    const view = completeStat(translation);
    if (!view) continue;
    views.push({ ...view, id: record.id });
  }
  return views;
}

export function selectResponsibility(records: readonly ResponsibilityItem[], locale: Locale, mode: SiteMode) {
  return takeLocalized(records, locale, mode);
}

export interface ResponsibilityView {
  id: ResponsibilityTopicId;
  title: string;
  summary?: string;
  body?: string;
  approval?: Approval;
}

export function presentResponsibility(
  records: readonly ResponsibilityItem[],
  locale: Locale,
  mode: SiteMode,
  fallbackTitles: Record<ResponsibilityTopicId, string>,
): ResponsibilityView[] {
  const visible = new Map(selectResponsibility(records, locale, mode).map((item) => [item.id, item]));
  return RESPONSIBILITY_TOPIC_IDS.map((id) => {
    const item = visible.get(id);
    if (!item) return { id, title: fallbackTitles[id] };
    return {
      id,
      title: item.translation.title,
      summary: item.translation.summary,
      body: item.translation.body,
      approval: item.approval,
    };
  });
}

export function selectNews(entries: readonly NewsEntry[], locale: Locale, mode: SiteMode): NewsEntry[] {
  const approvals = new Set<Approval>(allowedApprovals(mode));
  return entries
    .filter((entry) => entry.locale === locale && approvals.has(entry.approval))
    .sort((left, right) => {
      const byDate = right.publishedAt.localeCompare(left.publishedAt);
      if (byDate !== 0) return byDate;
      return left.slug.localeCompare(right.slug);
    });
}

export const HOME_NEWS_LIMIT = 3;
export const RELATED_NEWS_LIMIT = 3;

export function hasDetailLink(entry: NewsEntry): boolean {
  return entry.category !== undefined && entry.body !== undefined && entry.body.trim() !== '';
}

export function homeNews(entries: readonly NewsEntry[]): NewsEntry[] {
  return entries.slice(0, HOME_NEWS_LIMIT);
}

export function newsInCategory(entries: readonly NewsEntry[], category: NewsCategoryKey): NewsEntry[] {
  return entries.filter((entry) => entry.category === category);
}

export function relatedNews(entries: readonly NewsEntry[], current: NewsEntry): NewsEntry[] {
  if (current.category === undefined) return [];
  return entries
    .filter((entry) => entry.locale === current.locale && entry.slug !== current.slug && entry.category === current.category)
    .slice(0, RELATED_NEWS_LIMIT);
}

export function labelName(
  records: readonly { id: string; translations: Partial<Record<Locale, { name: string }>> }[],
  id: string,
  locale: Locale,
): string | undefined {
  return records.find((record) => record.id === id)?.translations[locale]?.name;
}

export function visibleMapUrl(approval: Approval, mapUrl: string | undefined): string | undefined {
  if (approval !== 'approved' || mapUrl === undefined || mapUrl.trim() === '') return undefined;
  try {
    const url = new URL(mapUrl);
    if (url.protocol !== 'https:' || url.hostname === '') return undefined;
    return url.toString();
  } catch {
    return undefined;
  }
}
