import type { BrandStat, Ingredient, IngredientCategory, MenuItem, Region, ResponsibilityItem, Store } from './types.ts';
import {
  validateIngredients,
  validateLabels,
  validateMenuItems,
  validateResponsibility,
  validateStores,
} from './validate.ts';

export const categories: readonly IngredientCategory[] = [
  {
    id: 'sample-category-a',
    translations: {
      ja: { name: 'サンプル分類 A' },
      'zh-CN': { name: '示例分类 A' },
    },
  },
];

export const ingredients: readonly Ingredient[] = [
  {
    id: 'sample-ingredient-a',
    categoryId: 'sample-category-a',
    approval: 'sample',
    translations: {
      ja: { name: '試作用食材 A', summary: '仮の食材項目です。' },
      'zh-CN': { name: '示例食材 A', summary: '用于预览的食材条目。' },
    },
  },
];

export const regions: readonly Region[] = [
  {
    id: 'sample-region-a',
    translations: {
      ja: { name: 'サンプル地域 A' },
      'zh-CN': { name: '示例地区 A' },
    },
  },
  {
    id: 'sample-region-b',
    translations: {
      ja: { name: 'サンプル地域 B' },
      'zh-CN': { name: '示例地区 B' },
    },
  },
];

export const stores: readonly Store[] = [
  {
    id: 'sample-store-a',
    regionId: 'sample-region-a',
    approval: 'sample',
    status: 'unknown',
    translations: {
      ja: { name: 'サンプル店舗 A' },
      'zh-CN': { name: '示例门店 A' },
    },
  },
  {
    id: 'sample-store-b',
    regionId: 'sample-region-b',
    approval: 'sample',
    status: 'unknown',
    translations: {
      ja: { name: 'サンプル店舗 B' },
      'zh-CN': { name: '示例门店 B' },
    },
  },
];

export const responsibilityItems: readonly ResponsibilityItem[] = [
  {
    id: 'food-safety',
    approval: 'sample',
    translations: {
      ja: { title: '食と安心', summary: '架空の食と安心の短い説明です。' },
      'zh-CN': { title: '食与安心', summary: '虚构的食与安心短说明。' },
    },
  },
  {
    id: 'environment',
    approval: 'sample',
    translations: {
      ja: { title: '環境', summary: '架空の環境の短い説明です。' },
      'zh-CN': { title: '环境', summary: '虚构的环境短说明。' },
    },
  },
  {
    id: 'community',
    approval: 'sample',
    translations: {
      ja: { title: '地域と人', summary: '架空の地域と人の短い説明です。' },
      'zh-CN': { title: '地区与人', summary: '虚构的地区与人短说明。' },
    },
  },
];

export const brandStats: readonly BrandStat[] = [];

export const menuItems: readonly MenuItem[] = [
  {
    id: 'sample-soup-a',
    kind: 'broth',
    approval: 'sample',
    translations: {
      ja: { name: '試作用スープ A', summary: '仮のスープ項目です。' },
      'zh-CN': { name: '示例汤底 A', summary: '用于预览的汤底条目。' },
    },
  },
];

validateLabels(categories, 'IngredientCategory');
validateLabels(regions, 'Region');
validateIngredients(ingredients, categories);
validateStores(stores, regions);
validateMenuItems(menuItems);
validateResponsibility(responsibilityItems);
