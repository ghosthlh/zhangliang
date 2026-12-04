// -*- coding: utf-8 -*-
// 去 AI 味手术：阴影清理 / 眉标减量 / 对比度 / D 首屏焦点 / poster / 渐变扁平化
const fs = require("fs");
const DIR = "C:/Users/a6460/Documents/Develop/张亮/design-demo/_src/";
const IMGDIR = "C:/Users/a6460/Documents/Develop/张亮/design-demo/assets/img/official/";

// ---------- 0) poster ----------
fs.copyFileSync("C:/Users/a6460/Documents/Develop/张亮/design-demo/_src/frame_1_3.5.jpg", IMGDIR + "bone-soup-poster.jpg");
for (const f of ["a_index.html", "b_index.html", "c_index.html", "d_index.html"]) {
  let t = fs.readFileSync(DIR + f, "utf8");
  t = t.replace('data-src="{{IMG}}official/bone-soup-video.mp4"',
                'poster="{{IMG}}official/bone-soup-poster.jpg" data-src="{{IMG}}official/bone-soup-video.mp4"');
  fs.writeFileSync(DIR + f, t);
}
console.log("poster: file copied + attrs added");

// ---------- 1) 阴影清理 ----------
const KEEP = ["site-header", ".dd{", ".dd ", "map-pop", "map-pin", "spbar", "hero-tag", "float", "hero-chip", "soup-num", ".ing-ico", ".ing{", ".ing ", ".ing,"];

function stripElevations(css) {
  return css.split("\n").map(line => {
    if (!line.includes("box-shadow")) return line;
    if (KEEP.some(k => line.includes(k))) return line;
    // 提取 box-shadow 值，按括号深度分割
    const m = line.match(/box-shadow:([^;]+)(;?)/);
    if (!m) return line;
    const segs = [];
    let depth = 0, cur = "";
    for (const ch of m[1]) {
      if (ch === "(") depth++;
      if (ch === ")") depth--;
      if (ch === "," && depth === 0) { segs.push(cur); cur = ""; }
      else cur += ch;
    }
    segs.push(cur);
    const kept = segs.filter(sg => /^\s*0(?:px)?\s+0(?:px)?\s+0(?:px)?/.test(sg)); // 只留环状描边
    if (kept.length === segs.length) return line; // 全是环，原样保留
    if (kept.length === 0) {
      let out = line.replace(/box-shadow:[^;]+;?/, "");
      out = out.replace(/\{\s*\}/, "{}").replace(/;;+/g, ";").replace(/;}/, "}");
      return out;
    }
    return line.replace(/box-shadow:[^;]+/, "box-shadow:" + kept.join(","));
  }).join("\n");
}

for (const f of ["a.css", "b.css", "c.css", "d.css"]) {
  let css = fs.readFileSync(DIR + f, "utf8");
  const before = (css.match(/box-shadow/g) || []).length;
  css = css.replace(/text-shadow:[^;}]+[;}]/g, "");
  css = stripElevations(css);
  const after = (css.match(/box-shadow/g) || []).length;
  fs.writeFileSync(DIR + f, css);
  console.log(f, "box-shadow", before, "->", after);
}

// ---------- 2) 渐变扁平化 ----------
function edit(file, pairs) {
  let s = fs.readFileSync(DIR + file, "utf8");
  let hit = 0;
  for (const [o, n] of pairs) { if (s.includes(o)) { s = s.split(o).join(n); hit++; } else console.log("  MISS", file, o.slice(0, 50)); }
  fs.writeFileSync(DIR + file, s);
  console.log(file, hit + "/" + pairs.length);
}

edit("b.css", [
  ["background:radial-gradient(circle at 50% 60%, color-mix(in srgb,var(--soup-c,#E9573A) 12%,#fff), #fff 72%)",
   "background:color-mix(in srgb,var(--soup-c,#E9573A) 9%,#fff)"],
]);
edit("d.css", [
  ["background:radial-gradient(circle at 50% 58%, color-mix(in srgb,var(--soup-c,#E23A1E) 10%,#fff), #fff 74%)",
   "background:color-mix(in srgb,var(--soup-c,#E23A1E) 8%,#fff)"],
  [".hero{background:linear-gradient(180deg,var(--paper) 0%,#fff 100%);padding:", ".hero{background:var(--paper);padding:"],
]);

// ---------- 3) 眉标减量 ----------
// b_index：只留 SOUP + PARTNERSHIP
edit("b_index.html", [
  ['<p class="sh-en">KODAWARI</p>', ""],
  ['<p class="sh-en">HOW TO</p>', ""],
  ['<p class="sh-en">OUR STORY</p>', ""],
  ['<p class="sh-en">SOCIAL</p>', ""],
  ['<p class="sh-en">SHOP</p>', ""],
  ['<p class="sh-en">NEWS</p>', ""],
]);
// b_menu：只留 SOUP
edit("b_menu.html", [
  ['<p class="sh-en">INGREDIENTS</p>', ""],
  ['<p class="sh-en">HOW TO</p>', ""],
  ['<p class="sh-en">ALLERGY</p>', ""],
]);
// d_index：只留 スープ / ストーリー / パートナー募集
edit("d_index.html", [
  ['<span class="sticker">こだわり</span>', ""],
  ['<span class="sticker">毎日の仕込み</span>', ""],
  ['<span class="sticker">はじめての方へ</span>', ""],
  ['<span class="sticker">社会への取り組み</span>', ""],
  ['<span class="sticker">店舗情報</span>', ""],
  ['<span class="sticker">お知らせ</span>', ""],
]);
// d_menu：只留 スープ / パートナー募集
edit("d_menu.html", [
  ['<span class="sticker">食材</span>', ""],
  ['<span class="sticker">はじめての方へ</span>', ""],
  ['<span class="sticker">アレルギー</span>', ""],
]);
// b 社会卡装饰编号移除
edit("build.py", [
  ['<span class="s-no">0{i+1}</span>', ""],
]);

// ---------- 4) 对比度加深 ----------
edit("a.css", [["--brand:#E8481C", "--brand:#C33410"]]);
edit("b.css", [["--brand:#E8481C", "--brand:#C33410"]]);
edit("d.css", [["--brand:#E23A1E", "--brand:#BF3510"]]);
edit("c.css", [
  ["--sub:#7A675C", "--sub:#6B5D4F"],
  ["body{font-family:var(--f-min);font-weight:500;font-size:15.5px", "body{font-family:var(--f-min);font-weight:500;font-size:16px"],
]);

// c 的运行文本提到全墨
let c = fs.readFileSync(DIR + "c.css", "utf8");
c = c.replace(".ch p.lead{color:var(--sub);max-width:34em}", ".ch p.lead{color:#4E4338;max-width:34em}");
c = c.replace(".lead{color:var(--sub)", ".lead{color:#4E4338");
fs.writeFileSync(DIR + "c.css", c);
console.log("c.css lead inked");

// ---------- 5) 小字下限 ----------
for (const f of ["a.css", "b.css", "c.css", "d.css"]) {
  let css = fs.readFileSync(DIR + f, "utf8");
  css = css.split("font-size:11px").join("font-size:12px");
  css = css.split("font-size:11.5px").join("font-size:12.5px");
  fs.writeFileSync(DIR + f, css);
}
console.log("small-text floors raised");

// ---------- 6) D 首屏焦点 ----------
edit("d.css", [
  ["--t-h1:clamp(30px,4.2vw,44px)", "--t-h1:clamp(34px,4.8vw,56px)"],
  [".hero-grid{display:grid;grid-template-columns:1.05fr .95fr;", ".hero-grid{display:grid;grid-template-columns:1fr 1.1fr;"],
  [".hero-pic img{width:100%;aspect-ratio:4/3.4;object-fit:cover;", ".hero-pic img{width:100%;aspect-ratio:16/10;object-fit:cover;"],
]);

// ---------- 7) C 图鉴网格紧凑（名称一行后） ----------
edit("c.css", [
  [".zk-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));border-top:1px solid var(--line);border-left:1px solid var(--line)}",
   ".zk-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));border-top:1px solid var(--line);border-left:1px solid var(--line)}"],
]);
console.log("done");
