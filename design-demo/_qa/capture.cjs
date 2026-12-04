// 全页截图：PC + SP
const path = require("path");
const fs = require("fs");
const RUNTIME = "C:/Users/a6460/AppData/Local/frontend-design-director/runtime";
const { chromium } = require(path.join(RUNTIME, "node_modules", "playwright-core"));

const BASE = "http://127.0.0.1:8092/design-demo";
const OUT = "C:/Users/a6460/Documents/Develop/张亮/design-demo/_qa";
fs.mkdirSync(OUT, { recursive: true });

const PAGES = process.argv[2] ? [[process.argv[2], "index"], [process.argv[2], "about"], [process.argv[2], "menu"]] : [
  ["A_yuge", "index"], ["A_yuge", "menu"], ["A_yuge", "about"],
  ["B_shokudo", "index"], ["B_shokudo", "menu"], ["B_shokudo", "about"],
  ["C_mincho", "index"], ["C_mincho", "menu"], ["C_mincho", "about"],
  ["D_standard", "index"], ["D_standard", "menu"], ["D_standard", "about"],
];

(async () => {
  const browser = await chromium.launch({ channel: "chrome" });
  for (const [vpName, vp] of [["pc", { width: 1440, height: 900 }], ["sp", { width: 390, height: 844 }]]) {
    const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    for (const [v, p] of PAGES) {
      const url = `${BASE}/${v}/${p}.html`;
      await page.goto(url, { waitUntil: "load", timeout: 30000 });
      await page.waitForTimeout(1200);
      await page.evaluate(() => {
        document.querySelectorAll(".rv").forEach(e => e.classList.add("is-in"));
        document.documentElement.style.scrollBehavior = "auto";
      });
      // 触发懒加载图片
      await page.evaluate(async () => {
        const H = document.body.scrollHeight;
        for (let y = 0; y < H; y += 700) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); }
        window.scrollTo(0, 0);
      });
      await page.waitForTimeout(800);
      await page.screenshot({ path: `${OUT}/${vpName}_${v}_${p}.png`, fullPage: true });
      console.log(`${vpName}_${v}_${p} done`);
    }
    await ctx.close();
  }
  await browser.close();
})();
