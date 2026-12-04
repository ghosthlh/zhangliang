export const LOCALES = ['ja', 'en', 'zh-CN'] as const;
export type Locale = (typeof LOCALES)[number];

export const APPROVALS = ['sample', 'draft', 'approved'] as const;
export type Approval = (typeof APPROVALS)[number];

export const MENU_KINDS = ['broth', 'dry'] as const;
export type MenuKind = (typeof MENU_KINDS)[number];

export const STORE_STATUSES = ['open', 'planned', 'closed', 'unknown'] as const;
export type StoreStatus = (typeof STORE_STATUSES)[number];

export const RESPONSIBILITY_TOPIC_IDS = ['food-safety', 'environment', 'community'] as const;
export type ResponsibilityTopicId = (typeof RESPONSIBILITY_TOPIC_IDS)[number];

export const NEWS_CATEGORY_KEYS = ['opening', 'product', 'event', 'responsibility', 'media'] as const;
export type NewsCategoryKey = (typeof NEWS_CATEGORY_KEYS)[number];

export interface MenuTranslation {
  name: string;
  summary?: string;
  heatLabel?: string;
}

export interface IngredientTranslation {
  name: string;
  summary?: string;
}

export interface StoreTranslation {
  name: string;
  address?: string;
}

export interface LabelTranslation {
  name: string;
}

export interface MenuItem {
  id: string;
  kind: MenuKind;
  approval: Approval;
  translations: Partial<Record<Locale, MenuTranslation>>;
}

export interface IngredientCategory {
  id: string;
  translations: Partial<Record<Locale, LabelTranslation>>;
}

export interface Ingredient {
  id: string;
  categoryId: string;
  approval: Approval;
  translations: Partial<Record<Locale, IngredientTranslation>>;
}

export interface Region {
  id: string;
  translations: Partial<Record<Locale, LabelTranslation>>;
}

export interface Store {
  id: string;
  regionId: string;
  approval: Approval;
  status: StoreStatus;
  translations: Partial<Record<Locale, StoreTranslation>>;
  mapUrl?: string;
}

export interface ResponsibilityTranslation {
  title: string;
  summary: string;
  body?: string;
}

export interface ResponsibilityItem {
  id: ResponsibilityTopicId;
  approval: Approval;
  translations: Partial<Record<Locale, ResponsibilityTranslation>>;
}

export interface BrandStatTranslation {
  label: string;
  value?: string;
  scope?: string;
  source?: string;
  asOf?: string;
}

export interface BrandStat {
  id: string;
  approval: Approval;
  translations: Partial<Record<Locale, BrandStatTranslation>>;
}

export interface NewsEntry {
  locale: Locale;
  slug: string;
  publishedAt: string;
  title: string;
  approval: Approval;
  summary?: string;
  category?: NewsCategoryKey;
  translationKey?: string;
  storeId?: string;
  body?: string;
}
