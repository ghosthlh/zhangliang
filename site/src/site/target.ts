import type { Approval, Locale } from '../data/types.ts';

export type SiteMode = 'default' | 'local-preview';

export function resolveMode(value: string | undefined): SiteMode {
  return value === 'local-preview' ? 'local-preview' : 'default';
}

export function allowedLocales(mode: SiteMode): readonly Locale[] {
  return mode === 'local-preview' ? ['ja', 'en', 'zh-CN'] : ['ja'];
}

export function allowedApprovals(mode: SiteMode): readonly Approval[] {
  return mode === 'local-preview' ? ['sample', 'approved'] : ['approved'];
}
