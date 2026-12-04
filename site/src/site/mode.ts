import { resolveMode, type SiteMode } from './target.ts';

export function siteModeFromAstro(): SiteMode {
  let mode: string | undefined;
  try {
    mode = import.meta.env.MODE;
  } catch {
    mode = undefined;
  }
  return resolveMode(mode);
}
