// -*- coding: utf-8 -*-
// 真实门店数据替换：24店・6地域
const fs = require("fs");
const DIR = "C:/Users/a6460/Documents/Develop/张亮/design-demo/_src/";
let miss = [];

function edit(file, pairs) {
  let s = fs.readFileSync(DIR + file, "utf8");
  let hit = 0;
  for (const [o, n] of pairs) {
    if (s.includes(o)) { s = s.split(o).join(n); hit++; }
    else miss.push(file + " :: " + o.slice(0, 55));
  }
  fs.writeFileSync(DIR + file, s);
  console.log(file, hit + "/" + pairs.length);
}

// ---------- shared.py STORE_AREAS 重写 ----------
const AREAS = `STORE_AREAS = [
    dict(key="kanto", dir="r", name="関東", lon=139.75, lat=35.72, stores=[
        ("駒込本店", "東京都豊島区"), ("大久保店", "東京都新宿区"), ("池袋店", "東京都豊島区"),
        ("中野店", "東京都中野区"), ("新小岩店", "東京都葛飾区"), ("町田店", "東京都町田市"),
        ("イオンモール多摩平の森店", "東京都日野市"), ("越谷レイクタウン店", "埼玉県越谷市"),
        ("西川口店", "埼玉県川口市"), ("イオンモール八千代緑が丘店", "千葉県八千代市"),
        ("イオンモール柏店", "千葉県柏市"), ("横浜中華街大通店", "神奈川県横浜市"), ("横浜関内店", "神奈川県横浜市")]),
    dict(key="tokai", dir="t", name="東海", lon=136.9, lat=35.17, stores=[
        ("名古屋大須店", "愛知県名古屋市")]),
    dict(key="kinki", dir="l", name="近畿", lon=135.35, lat=34.68, stores=[
        ("神戸南京町店", "兵庫県神戸市"), ("三宮店", "兵庫県神戸市"), ("三宮高架下店", "兵庫県神戸市"),
        ("大阪店", "大阪府・準備中"), ("心斎橋店", "大阪府・準備中"), ("和歌山イオン店", "和歌山県和歌山市")]),
    dict(key="tohoku", dir="t", name="東北", lon=140.88, lat=38.27, stores=[
        ("仙台商店街店", "宮城県仙台市")]),
    dict(key="kyushu", dir="l", name="九州", lon=130.7, lat=32.75, stores=[
        ("新市街店", "熊本県熊本市"), ("HAB@店", "熊本県熊本市・準備中")]),
    dict(key="shikoku", dir="t", name="四国", lon=133.6, lat=33.95, stores=[
        ("イオンモール店", "出店地確認中")]),
]`;

let sh = fs.readFileSync(DIR + "shared.py", "utf8");
const m = sh.match(/STORE_AREAS = \[[\s\S]*?\n\]/);
if (m) { sh = sh.replace(m[0], AREAS); fs.writeFileSync(DIR + "shared.py", sh); console.log("shared.py STORE_AREAS rewritten"); }
else miss.push("shared.py :: STORE_AREAS block");

// ---------- 数字 6 → 24 ----------
for (const f of ["a_index.html", "b_index.html", "c_index.html", "d_index.html", "a_about.html", "b_about.html", "c_about.html", "d_about.html"]) {
  edit(f, [
    ['data-count="6">6<', 'data-count="24">24<'],
    // 地区行：3行 → 6行（各版结构略有差异，统一旧块整体替换的命中串在下方单独处理）
  ]);
}

// ---------- A area-list ----------
edit("a_index.html", [
  [`<li id="store-kanto"><b>関東</b><span>池袋・新宿・横浜中華街</span></li>
        <li id="store-tokai"><b>東海</b><span>名古屋大須</span></li>
        <li id="store-kansai"><b>関西</b><span>三宮・心斎橋</span></li>`,
   `<li id="store-kanto"><b>関東</b><span>池袋・新宿・横浜中華街 ほか全13店</span></li>
        <li id="store-tokai"><b>中部</b><span>名古屋大須</span></li>
        <li id="store-kinki"><b>近畿</b><span>三宮・神戸南京町・心斎橋 ほか</span></li>
        <li id="store-tohoku"><b>東北</b><span>仙台商店街</span></li>
        <li id="store-kyushu"><b>九州</b><span>熊本新市街</span></li>
        <li id="store-shikoku"><b>四国</b><span>準備中</span></li>`],
  ["※店舗名・店舗数はデモ用のダミーです", "※店舗データはご提出の店舗一覧より（準備中を含む）"],
]);

// ---------- C area ----------
edit("c_index.html", [
  [`<li id="store-kanto"><b>関東</b><span>池袋・新宿・横浜中華街</span><em>3</em></li>
          <li id="store-tokai"><b>東海</b><span>名古屋大須</span><em>1</em></li>
          <li id="store-kansai"><b>関西</b><span>三宮・心斎橋</span><em>2</em></li>`,
   `<li id="store-kanto"><b>関東</b><span>池袋・新宿・横浜中華街 ほか</span><em>13</em></li>
          <li id="store-tokai"><b>中部</b><span>名古屋大須</span><em>1</em></li>
          <li id="store-kinki"><b>近畿</b><span>三宮・神戸南京町・心斎橋 ほか</span><em>6</em></li>
          <li id="store-tohoku"><b>東北</b><span>仙台商店街</span><em>1</em></li>
          <li id="store-kyushu"><b>九州</b><span>熊本新市街</span><em>1</em></li>
          <li id="store-shikoku"><b>四国</b><span>準備中</span><em>1</em></li>`],
  ["※店舗名・店舗数はデモ用のダミーです", "※店舗データはご提出の店舗一覧より（準備中を含む）"],
]);

// ---------- D area ----------
edit("d_index.html", [
  [`<li id="store-kanto"><b>関東</b><span>池袋・新宿・横浜中華街</span></li>
        <li id="store-tokai"><b>東海</b><span>名古屋大須</span></li>
        <li id="store-kansai"><b>関西</b><span>三宮・心斎橋</span></li>`,
   `<li id="store-kanto"><b>関東</b><span>池袋・新宿・横浜中華街 ほか全13店</span></li>
        <li id="store-tokai"><b>中部</b><span>名古屋大須</span></li>
        <li id="store-kinki"><b>近畿</b><span>三宮・神戸南京町・心斎橋 ほか</span></li>
        <li id="store-tohoku"><b>東北</b><span>仙台商店街</span></li>
        <li id="store-kyushu"><b>九州</b><span>熊本新市街</span></li>
        <li id="store-shikoku"><b>四国</b><span>準備中</span></li>`],
  ["※店舗名・店舗数はデモ用のダミーです", "※店舗データはご提出の店舗一覧より（準備中を含む）"],
]);

// ---------- B panel：chips + 全 24 店列表 ----------
edit("b_index.html", [
  [`<div class="chips"><a href="#" id="store-kanto">関東<b>3</b></a><a href="#" id="store-tokai">東海<b>1</b></a><a href="#" id="store-kansai">関西<b>2</b></a></div>`,
   `<div class="chips"><a href="#" id="store-kanto">関東<b>13</b></a><a href="#" id="store-tokai">中部<b>1</b></a><a href="#" id="store-kinki">近畿<b>6</b></a><a href="#" id="store-tohoku">東北<b>1</b></a><a href="#" id="store-kyushu">九州<b>1</b></a><a href="#" id="store-shikoku">四国<b>1</b></a></div>`],
  [`<ul class="slist"><li><b>池袋店</b><span>関東・東京都</span></li><li><b>新宿店</b><span>関東・東京都</span></li><li><b>横浜中華街店</b><span>関東・神奈川県</span></li><li><b>名古屋大須店</b><span>東海・愛知県</span></li><li><b>三宮店</b><span>関西・兵庫県</span></li><li><b>心斎橋店</b><span>関西・大阪府</span></li></ul>`,
   `<ul class="slist">
<li><b>駒込本店</b><span>関東・東京都豊島区</span></li><li><b>大久保店</b><span>関東・東京都新宿区</span></li><li><b>池袋店</b><span>関東・東京都豊島区</span></li><li><b>中野店</b><span>関東・東京都中野区</span></li><li><b>新小岩店</b><span>関東・東京都葛飾区</span></li><li><b>町田店</b><span>関東・東京都町田市</span></li><li><b>イオンモール多摩平の森店</b><span>関東・東京都日野市</span></li><li><b>越谷レイクタウン店</b><span>関東・埼玉県越谷市</span></li><li><b>西川口店</b><span>関東・埼玉県川口市</span></li><li><b>イオンモール八千代緑が丘店</b><span>関東・千葉県八千代市</span></li><li><b>イオンモール柏店</b><span>関東・千葉県柏市</span></li><li><b>横浜中華街大通店</b><span>関東・神奈川県横浜市</span></li><li><b>横浜関内店</b><span>関東・神奈川県横浜市</span></li><li><b>名古屋大須店</b><span>中部・愛知県名古屋市</span></li><li><b>神戸南京町店</b><span>近畿・兵庫県神戸市</span></li><li><b>三宮店</b><span>近畿・兵庫県神戸市</span></li><li><b>三宮高架下店</b><span>近畿・兵庫県神戸市</span></li><li><b>大阪店</b><span>近畿・準備中</span></li><li><b>心斎橋店</b><span>近畿・準備中</span></li><li><b>和歌山イオン店</b><span>近畿・和歌山県</span></li><li><b>仙台商店街店</b><span>東北・宮城県仙台市</span></li><li><b>新市街店</b><span>九州・熊本県熊本市</span></li><li><b>HAB@店</b><span>九州・準備中</span></li><li><b>イオンモール店</b><span>四国・準備中</span></li></ul>`],
  ["※店舗名・店舗数はデモ用のダミーです", "※店舗データはご提出の店舗一覧より（準備中を含む）"],
]);

// ---------- A/C/D/B story 数字标签 ----------
console.log("\nMISSES:", miss.length ? miss.join("\n  ") : "none");
