import type { Locale, NewsCategoryKey, NewsEntry } from '../data/types.ts';
import { NEWS_CATEGORY_KEYS } from '../data/types.ts';
import { hasDetailLink, selectNews } from '../data/select.ts';
import { siteModeFromAstro } from './mode.ts';
import type { SiteMode } from './target.ts';
import { allowedLocales } from './target.ts';

export type PageKey = 'home' | 'menu' | 'about' | 'stores' | 'sustainability' | 'news';
export type UtilityPageKey = 'contact' | 'privacy' | 'terms';
export type LayoutPageKey = PageKey | UtilityPageKey | 'notFound';

export const sectionIds = {
  soup: 'soup',
  kodawari: 'kodawari',
  howto: 'howto',
  story: 'story',
  stores: 'stores',
  news: 'news',
  social: 'social-links',
  responsibility: 'responsibility',
  contact: 'contact',
  menuSoup: 'menu-soup',
  zukan: 'zukan',
  allergy: 'allergy',
  brand: 'brand',
  history: 'history',
  socialAction: 'social',
  company: 'company',
  numbers: 'numbers',
} as const;

export const newsCategoryKeys = NEWS_CATEGORY_KEYS;
export type { NewsCategoryKey };
export const reservedNewsSlug = 'category';

export type NewsView =
  | { kind: 'category'; category: NewsCategoryKey }
  | { kind: 'detail'; slug: string; category: NewsCategoryKey };

export interface CategoryRoute {
  locale: Locale;
  href: string;
  path: string | undefined;
  category: NewsCategoryKey;
}

export interface DetailRoute {
  locale: Locale;
  href: string;
  path: string | undefined;
  slug: string;
  category: NewsCategoryKey;
}

export type RouteIdentity =
  | { kind: 'page'; pageKey: PageKey }
  | { kind: 'news-category'; category: NewsCategoryKey }
  | { kind: 'news-detail' }
  | { kind: 'contact' }
  | { kind: 'privacy' }
  | { kind: 'terms' };

const PAGE_KEYS: readonly PageKey[] = ['home', 'menu', 'about', 'stores', 'sustainability', 'news'];

export const routeCatalog: readonly RouteIdentity[] = [
  ...PAGE_KEYS.map((pageKey) => ({ kind: 'page' as const, pageKey })),
  ...newsCategoryKeys.map((category) => ({ kind: 'news-category' as const, category })),
  { kind: 'news-detail' },
  { kind: 'contact' },
  { kind: 'privacy' },
  { kind: 'terms' },
];

export function isUtilityPageKey(value: LayoutPageKey): value is UtilityPageKey {
  return value === 'contact' || value === 'privacy' || value === 'terms';
}

export function isGeneratedIdentity(identity: RouteIdentity, mode: SiteMode = 'default'): boolean {
  if (identity.kind === 'page' || identity.kind === 'news-category' || identity.kind === 'contact') return true;
  if (identity.kind === 'privacy' || identity.kind === 'terms') return mode === 'local-preview';
  return false;
}

export const primaryNavKeys = ['menu', 'stores', 'about', 'sustainability', 'news'] as const;
export type PrimaryNavKey = (typeof primaryNavKeys)[number];

export const menuAnchorKeys = ['menuSoup', 'zukan', 'howto', 'allergy'] as const;
export type MenuAnchorKey = (typeof menuAnchorKeys)[number];

export interface PageRoute {
  pageKey: PageKey;
  locale: Locale;
  href: string;
  path: string | undefined;
}

const localePrefixes: Record<Locale, string> = {
  ja: '',
  en: '/en',
  'zh-CN': '/zh',
};

export function localePrefix(locale: Locale): string {
  return localePrefixes[locale];
}

export function hrefFor(pageKey: PageKey, locale: Locale): string {
  const prefix = localePrefix(locale);
  if (pageKey === 'home') return `${prefix}/`;
  return `${prefix}/${pageKey}/`;
}

export function pathParam(href: string): string | undefined {
  const trimmed = href.replace(/^\//, '').replace(/\/$/, '');
  return trimmed === '' ? undefined : trimmed;
}

export function routesForMode(mode: SiteMode): PageRoute[] {
  const routes: PageRoute[] = [];
  for (const locale of allowedLocales(mode)) {
    for (const identity of routeCatalog) {
      if (!isGeneratedIdentity(identity) || identity.kind !== 'page') continue;
      const href = hrefFor(identity.pageKey, locale);
      routes.push({ pageKey: identity.pageKey, locale, href, path: pathParam(href) });
    }
  }
  return routes;
}

export function categoryHref(locale: Locale, category: NewsCategoryKey): string {
  return `${hrefFor('news', locale)}category/${category}/`;
}

export function newsDetailHref(locale: Locale, slug: string): string {
  return `${hrefFor('news', locale)}${slug}/`;
}

export function categoryRoutes(mode: SiteMode): CategoryRoute[] {
  const routes: CategoryRoute[] = [];
  for (const locale of allowedLocales(mode)) {
    for (const category of newsCategoryKeys) {
      const href = categoryHref(locale, category);
      routes.push({ locale, href, path: pathParam(href), category });
    }
  }
  return routes;
}

export function detailRoutes(mode: SiteMode, entries: readonly NewsEntry[]): DetailRoute[] {
  const routes: DetailRoute[] = [];
  for (const locale of allowedLocales(mode)) {
    for (const entry of selectNews(entries, locale, mode)) {
      if (entry.slug === reservedNewsSlug || !entry.category || !hasDetailLink(entry)) continue;
      const href = newsDetailHref(locale, entry.slug);
      routes.push({ locale, href, path: pathParam(href), slug: entry.slug, category: entry.category });
    }
  }
  return routes;
}

export interface LanguageTarget {
  locale: Locale;
  href: string;
}

export function languageSwitchTargets(targets: readonly LanguageTarget[], current: Locale): LanguageTarget[] {
  if (!targets.some((target) => target.locale !== current)) return [];
  return [...targets];
}

export function categoryLanguageTargets(category: NewsCategoryKey, mode: SiteMode): LanguageTarget[] {
  return allowedLocales(mode).map((locale) => ({ locale, href: categoryHref(locale, category) }));
}

export function detailLanguageTargets(entry: NewsEntry, entries: readonly NewsEntry[], mode: SiteMode): LanguageTarget[] {
  const targets: LanguageTarget[] = [];
  for (const locale of allowedLocales(mode)) {
    const match = entry.translationKey
      ? selectNews(entries, locale, mode).find((item) => item.translationKey === entry.translationKey && hasDetailLink(item))
      : locale === entry.locale && hasDetailLink(entry)
        ? entry
        : undefined;
    if (!match) continue;
    targets.push({ locale, href: newsDetailHref(locale, match.slug) });
  }
  return targets;
}

export function newsStoreHref(locale: Locale, storeId: string | undefined, visibleStoreIds: readonly string[]): string | undefined {
  if (!storeId || !visibleStoreIds.includes(storeId)) return undefined;
  return `${hrefFor('stores', locale)}#store-${storeId}`;
}

export function utilityHref(pageKey: UtilityPageKey, locale: Locale): string {
  return `${localePrefix(locale)}/${pageKey}/`;
}

export interface UtilityRoute {
  pageKey: UtilityPageKey;
  locale: Locale;
  href: string;
  path: string | undefined;
}

export function utilityRoutes(mode: SiteMode): UtilityRoute[] {
  const keys: UtilityPageKey[] = mode === 'local-preview' ? ['contact', 'privacy', 'terms'] : ['contact'];
  const routes: UtilityRoute[] = [];
  for (const locale of allowedLocales(mode)) {
    for (const pageKey of keys) {
      const href = utilityHref(pageKey, locale);
      routes.push({ pageKey, locale, href, path: pathParam(href) });
    }
  }
  return routes;
}

export function utilityLanguageTargets(pageKey: UtilityPageKey, mode: SiteMode): LanguageTarget[] {
  return utilityRoutes(mode)
    .filter((route) => route.pageKey === pageKey)
    .map((route) => ({ locale: route.locale, href: route.href }));
}

export function hrefForIdentity(identity: RouteIdentity, locale: Locale, mode: SiteMode): string | undefined {
  if (!allowedLocales(mode).includes(locale) || !isGeneratedIdentity(identity, mode)) return undefined;
  if (identity.kind === 'page') return hrefFor(identity.pageKey, locale);
  if (identity.kind === 'news-category') return categoryHref(locale, identity.category);
  if (identity.kind === 'contact' || identity.kind === 'privacy' || identity.kind === 'terms') return utilityHref(identity.kind, locale);
  return undefined;
}

export function getUtilityStaticPaths() {
  return utilityRoutes(siteModeFromAstro()).map((route) => ({
    params: { path: route.path },
    props: { pageKey: route.pageKey, locale: route.locale },
  }));
}

export function getContentStaticPaths(mode: SiteMode, entries: readonly NewsEntry[]) {
  return [
    ...categoryRoutes(mode).map((route) => ({
      params: { path: route.path },
      props: {
        pageKey: 'news' as const,
        locale: route.locale,
        newsView: { kind: 'category' as const, category: route.category },
      },
    })),
    ...detailRoutes(mode, entries).map((route) => ({
      params: { path: route.path },
      props: {
        pageKey: 'news' as const,
        locale: route.locale,
        newsView: { kind: 'detail' as const, slug: route.slug, category: route.category },
      },
    })),
  ];
}

export function getStaticPathsForTarget() {
  return routesForMode(siteModeFromAstro()).map((route) => ({
    params: { path: route.path },
    props: { pageKey: route.pageKey, locale: route.locale },
  }));
}

export function pageLanguageTargets(pageKey: PageKey, mode: SiteMode): LanguageTarget[] {
  return routesForMode(mode)
    .filter((route) => route.pageKey === pageKey)
    .map((route) => ({ locale: route.locale, href: route.href }));
}

export function itemHref(locale: Locale, id: string): string {
  return `${hrefFor('menu', locale)}#item-${id}`;
}

export function homeSectionHref(locale: Locale, section: 'stores' | 'news' | 'contact'): string {
  return `${hrefFor('home', locale)}#${sectionIds[section]}`;
}

export function menuAnchorHref(locale: Locale, key: MenuAnchorKey): string {
  return `${hrefFor('menu', locale)}#${sectionIds[key]}`;
}

export function primaryNav(locale: Locale, mode: SiteMode): Array<{ pageKey: PrimaryNavKey; href: string }> {
  const generated = new Set(
    routesForMode(mode).filter((route) => route.locale === locale).map((route) => route.pageKey),
  );
  return primaryNavKeys
    .filter((pageKey) => generated.has(pageKey))
    .map((pageKey) => ({ pageKey, href: hrefFor(pageKey, locale) }));
}

export function menuSubnav(locale: Locale, mode: SiteMode): Array<{ key: MenuAnchorKey; href: string }> {
  const generated = routesForMode(mode).some((route) => route.locale === locale && route.pageKey === 'menu');
  if (!generated) return [];
  return menuAnchorKeys.map((key) => ({ key, href: menuAnchorHref(locale, key) }));
}

export function contactHref(locale: Locale, mode: SiteMode): string | undefined {
  return hrefForIdentity({ kind: 'contact' }, locale, mode);
}

export function franchiseContactHref(locale: Locale, mode: SiteMode): string | undefined {
  const href = contactHref(locale, mode);
  if (!href) return undefined;
  return `${href}?type=franchise`;
}
