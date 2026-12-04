// -*- coding: utf-8 -*-
// 全局文案瘦身：删冗余副标题、卡片描述、重复注释 + C 大汉字序号重构
const fs = require("fs");
const DIR = "C:/Users/a6460/Documents/Develop/张亮/design-demo/_src/";
let misses = [];

function edit(file, pairs) {
  let s = fs.readFileSync(DIR + file, "utf8");
  let hit = 0;
  for (const [oldS, newS] of pairs) {
    if (s.includes(oldS)) { s = s.split(oldS).join(newS); hit++; }
    else misses.push(file + " :: " + oldS.slice(0, 60));
  }
  fs.writeFileSync(DIR + file, s);
  console.log(file, hit + "/" + pairs.length);
}

/* ---------- shared.py ---------- */
edit("shared.py", [
  // 社会卡：一句话化
  ["毎日の衛生管理と食材のていねいな補充。自分で量を選べるから、食べすぎず、ちょうどいい一杯に。",
   "毎日の衛生管理と、ていねいな食材補充。"],
  ["量り売りで、食べきれる分だけ。食品ロスを減らし、テイクアウトには環境に配慮した容器を使っています。",
   "食べきれる分だけの量り売りで、食品ロスを減らす。"],
  ["日本の各地で、ともに働く仲間を育てています。お店のある街の行事にも、少しずつ参加しています。",
   "各地の仲間と育てる、お店と街の日々。"],
  // 图鉴卡：只留名称
  [`f'<b>{name}</b><small>{d}</small></li>'`, `f'<b>{name}</b></li>'`],
  // 散开素材：只留名称
  [`{ing_icon(k)}<span class="ing-txt"><b>{n}</b><small>{d}</small></span></li>`,
   `{ing_icon(k)}<span class="ing-txt"><b>{n}</b></span></li>`],
  // 菜单行：删一句说明
  [`f'<span class="mr-desc">{s["desc"]}</span>'\n            `, ``],
  // 页脚注释：一行化
  ["本ページはデザイン確認用のデモです。スープなどの製品写真は公式サイト公開素材を加工した仮置きで、本番はクライアント提供の撮影素材に差し替えます。店舗・人物写真は仮素材、数値・店舗情報はダミーです。",
   "本ページはデザイン確認用のデモです。写真・動画は公式サイト公開素材の仮置き、数値・店舗情報はダミーです。"],
]);

/* ---------- C：大汉字序号 + lead 瘦身 ---------- */
for (const f of ["c_index.html", "c_menu.html"]) {
  let s = fs.readFileSync(DIR + f, "utf8");
  s = s.replace(/<span class="ch-no" aria-hidden="true">[^<]*<\/span>/g, "");
  s = s.replace(`<span class="ch rv"><div><p class="en-i">Soup</p>`, `<span class="ch rv"><div><p class="en-i">Soup</p>`);
  s = s.replace(`<p class="lead">六つのスープと、季節の一杯。辛さはお好みで、0から調整できます。</p>`, `<p class="lead">辛さは0〜4で調整できます。</p>`);
  s = s.replace(`<p class="lead">つぎ足し自由の食材カウンターから、よく使われているものをご紹介。</p>`, ``);
  s = s.replace(`<p class="lead">はじめてでも、迷わない。注文は三つの手順です。</p>`, ``);
  s = s.replace(`<p class="lead">食べる人、働く人、お店のある街。そのどれにも、やさしいお店でありたい。</p>`, `<p class="lead">食べる人、働く人、お店のある街のために。</p>`);
  s = s.replace(`<p class="lead">朱色の印にふれると、そのエリアのお店が見られます。</p>`, `<p class="lead">地図の印から、エリアのお店を表示します。</p>`);
  s = s.replace(`<p class="lead">スープに含まれる主な特定原材料（7品目）の一覧です。</p>`, `<p class="lead">主な特定原材料（7品目）の一覧。</p>`);
  s = s.replace(`<p>毎朝炊く牛骨スープに、好きな具材を。</p>`, ``);
  s = s.replace(`<p>スープは毎朝、店内で牛骨から炊き上げます。立ちのぼる湯気の香りが、その日の一杯の味を決めます。</p>`, `<p>スープは毎朝、店内で牛骨から炊き上げます。</p>`);
  fs.writeFileSync(DIR + f, s);
  console.log(f, "ch-no removed + leads trimmed");
}

/* ---------- a_index ---------- */
edit("a_index.html", [
  ["<p>6種類のスープと季節限定。辛さは0からお好みで調整できます。</p>", "<p>辛さは0から、お好みで。</p>"],
  ["<p>毎朝お店で炊く牛骨スープに、野菜・お肉・麺など好きな具材を。注文ごとに、ひと鍋ずつ煮立てます。</p>", ""],
  ["<p>注文はかんたん3ステップ。迷ったらスタッフに声をかけてください。</p>", ""],
  ["<p>食べる人、働く人、お店のある街。そのどれにも、やさしいお店でありたいと考えています。</p>", "<p>食べる人、働く人、お店のある街のために。</p>"],
  ["<p>地図のアイコンにふれると、そのエリアのお店が見られます。</p>", "<p>地図のアイコンから、エリアのお店を表示します。</p>"],
  ["<p>スープは毎朝、店内で牛骨から炊き上げます。立ちのぼる湯気の香りが、その日の一杯の味を決めます。</p>", "<p>スープは毎朝、店内で牛骨から炊き上げます。</p>"],
]);

/* ---------- b_index ---------- */
edit("b_index.html", [
  ["<p>6種類のスープと季節限定。タップすると味・辛さ・おすすめが切り替わります。</p>", "<p>辛さは0から調整できます。</p>"],
  ["<p>毎朝店内で炊く牛骨スープ。野菜・お肉・麺など、ずらりと並ぶ食材。注文ごとに、ひと鍋ずつ煮立てます。</p>", ""],
  ["<p>注文はかんたん3ステップ。迷ったらスタッフに声をかけてください。</p>", ""],
  ["<p>食べる人、働く人、お店のある街。そのどれにも、やさしいお店でありたいと考えています。</p>", "<p>食べる人、働く人、お店のある街のために。</p>"],
  ["<p>地図のアイコンにふれると、そのエリアのお店が表示されます。</p>", "<p>地図のアイコンから、エリアのお店を表示します。</p>"],
  ["<p>スープは毎朝、店内で牛骨から炊き上げます。立ちのぼる湯気の香りが、その日の一杯の味を決めます。</p>", "<p>スープは毎朝、店内で牛骨から炊き上げます。</p>"],
]);

/* ---------- d_index ---------- */
edit("d_index.html", [
  ["<p>6種類のスープと季節限定。辛さは0からお好みで調整できます。</p>", "<p>辛さは0から、お好みで。</p>"],
  ["<p>毎朝店内で炊く牛骨スープに、選べる具材をどっさり。注文ごとに、ひと鍋ずつ煮立てます。</p>", ""],
  ["<p>注文はかんたん3ステップ。迷ったらスタッフにお声がけください。</p>", ""],
  ["<p>食べる人、働く人、お店のある街のために、できることから。</p>", "<p>食べる人、働く人、お店のある街のために。</p>"],
  ["<p>地図のアイコンにふれると、そのエリアのお店が表示されます。</p>", "<p>地図のアイコンから、エリアのお店を表示します。</p>"],
  ["<p>スープは毎朝、店内で牛骨から炊き上げます。立ちのぼる湯気の香りが、その日の一杯の味を決めます。</p>", "<p>スープは毎朝、店内で牛骨から炊き上げます。</p>"],
]);

/* ---------- a_menu / b_menu / d_menu ---------- */
for (const f of ["a_menu.html", "b_menu.html", "d_menu.html"]) {
  edit(f, [
    ["辛さは0〜4で、お好みに合わせて調整できます。", "辛さは0〜4で調整できます。"],
    ["<p>つぎ足し自由の食材カウンターから、よく使われているものをご紹介。</p>", ""],
    ["<p>注文はかんたん3ステップ。迷ったらスタッフに声をかけてください。</p>", ""],
    ["<p>注文はかんたん3ステップ。迷ったらスタッフにお声がけください。</p>", ""],
    ["<p>スープに含まれる主な特定原材料（7品目）の一覧です。</p>", "<p>主な特定原材料（7品目）の一覧。</p>"],
    ["<p class=\"tiny\">※価格・辣度の表記はデモ用です。正式版は店舗の提供内容にあわせて更新します。</p>", ""],
    ["<p class=\"tiny\">※食材のラインナップは店舗により異なります（デモ表記）。</p>", ""],
    ["※食材カウンターの具材は素材ごとに異なります。原材料の詳細は確認中のため、本デモではダミーの表記です。食材・交差汚染の最終確認は店舗スタッフにお尋ねください。",
     "※原材料の詳細は確認中（デモ表記）。最終確認は店舗スタッフまで。"],
  ]);
}

/* ---------- c_menu（lead 已在上面处理，tiny 注释同 a） ---------- */
for (const f of ["c_menu.html"]) {
  edit(f, [
    ["<p class=\"tiny\">※価格・辣度の表記はデモ用です。正式版は店舗の提供内容にあわせて更新します。</p>", ""],
    ["<p class=\"tiny\">※食材のラインナップは店舗により異なります（デモ表記）。</p>", ""],
    ["※食材カウンターの具材は素材ごとに異なります。原材料の詳細は確認中のため、本デモではダミーの表記です。食材・交差汚染の最終確認は店舗スタッフにお尋ねください。",
     "※原材料の詳細は確認中（デモ表記）。最終確認は店舗スタッフまで。"],
  ]);
}

/* ---------- b_menu 的 sh 结构不同：<p> 在 div 外 ---------- */
edit("b_menu.html", [
  ["<p>辛さは0〜4で調整できます。</p></div>", "</div>"], // b_menu soup p（若在 div 外则无效果，miss 也不影响）
]);

/* ---------- c.css：.ch 重构（去大字列） ---------- */
let c = fs.readFileSync(DIR + "c.css", "utf8");
c = c.replace(
  ".ch{display:grid;grid-template-columns:auto 1fr;gap:clamp(20px,4vw,60px);align-items:start;margin-bottom:var(--space-5)}",
  ".ch{display:block;margin-bottom:var(--space-5)}"
);
c = c.replace(
  ".ch h2{font-family:var(--f-min);font-weight:600;font-size:var(--t-h2);letter-spacing:.14em;line-height:1.5;margin:6px 0 12px}",
  ".ch h2{font-family:var(--f-min);font-weight:600;font-size:var(--t-h2);letter-spacing:.14em;line-height:1.5;margin:8px 0 10px}"
);
c = c.replace(
  ".en-i{font-family:var(--f-min);font-style:italic;letter-spacing:.12em;font-size:13px;color:var(--sub)}",
  ".en-i{font-family:var(--f-min);font-style:italic;letter-spacing:.12em;font-size:13px;color:var(--sub);display:inline-flex;align-items:center;gap:12px}\n.en-i::before{content:\"\";width:24px;height:1px;background:var(--shu)}"
);
c = c.replace("  .ch{grid-template-columns:1fr;gap:4px}\n", "");
c = c.replace("  .ch-no{font-size:56px}\n", "");
fs.writeFileSync(DIR + "c.css", c);
console.log("c.css .ch restyled");

/* ---------- 图鉴卡变紧凑（名称一行后） ---------- */
for (const [f, from, to] of [
  ["a.css", ".zk-card{background:transparent;border:1.5px dashed var(--line);border-radius:16px;padding:16px 14px;text-align:center;transition:border-color .25s}", ".zk-card{background:transparent;border:1.5px dashed var(--line);border-radius:16px;padding:14px 10px;text-align:center;transition:border-color .25s}"],
  ["b.css", ".zk-card{background:var(--panel);border-radius:18px;padding:16px 14px;text-align:center}", ".zk-card{background:var(--panel);border-radius:18px;padding:14px 10px;text-align:center}"],
  ["c.css", ".zk-card{background:var(--bg);padding:18px 14px;text-align:center;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}", ".zk-card{background:var(--bg);padding:16px 10px;text-align:center;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}"],
  ["d.css", ".zk-card{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px 14px;text-align:center}", ".zk-card{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 10px;text-align:center}"],
]) {
  let css = fs.readFileSync(DIR + f, "utf8");
  if (css.includes(from)) { css = css.split(from).join(to); fs.writeFileSync(DIR + f, css); console.log(f, "zk-card compact"); }
  else misses.push(f + " :: zk-card rule");
}

console.log("\nMISSES:", misses.length ? misses.join("\n  ") : "none");
