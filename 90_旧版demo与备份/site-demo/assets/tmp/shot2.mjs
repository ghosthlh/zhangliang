import { createRequire } from 'module';
const require = createRequire('/Users/HAI/.cache/frontend-design-director/runtime/node_modules/');
const { chromium } = require('playwright-core');
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const page = await browser.newPage({ viewport: { width: 1280, height: 700 } });
await page.goto('file://' + process.cwd() + '/sheet2.html', { waitUntil: 'networkidle' });
await page.screenshot({ path: 'sheet2.png', fullPage: true });
await browser.close();
console.log('shot saved');
