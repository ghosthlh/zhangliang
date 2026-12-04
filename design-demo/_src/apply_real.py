// 应用真实素材替换 + 插入视频带
const fs = require("fs");
const DIR = "C:/Users/a6460/Documents/Develop/张亮/design-demo/_src/";

let s = fs.readFileSync(DIR + "shared.py", "utf8");
s = s.replace('"毎日の衛生管理と食材のていねいな補充。自分で量を選べるから、食べすぎず、ちょうどいい一杯に。", "ingredients-board.jpg"',
              '"毎日の衛生管理と食材のていねいな補充。自分で量を選べるから、食べすぎず、ちょうどいい一杯に。", "official/real-kitchen.jpg"');
s = s.replace('"日本の各地で、ともに働く仲間を育てています。お店のある街の行事にも、少しずつ参加しています。", "community-hotpot.jpg"',
              '"日本の各地で、ともに働く仲間を育てています。お店のある街の行事にも、少しずつ参加しています。", "official/real-team.jpg"');
s = s.replace('"地域のこども食堂へ、食材の寄付を行いました", "table-sharing.jpg"',
              '"地域のこども食堂へ、食材の寄付を行いました", "official/real-school.jpg"');
s = s.replace('INSTA = ["official/processed/soup-lemon.webp", "official/processed/banmen-sesame.webp", "bowl-colorful.jpg", "steamers.jpg", "bowl-bright.jpg", "japan-torii.jpg"]',
              'INSTA = ["official/processed/soup-lemon.webp", "official/processed/banmen-sesame.webp", "official/real-handbowl.jpg", "official/real-event.jpg", "steamers.jpg", "japan-torii.jpg"]');
fs.writeFileSync(DIR + "shared.py", s);
console.log("shared.py updated");

const KV = [
  '<section class="kv" aria-labelledby="kv-ttl">',
  '  <div class="wrap kv-in">',
  '    <figure class="kv-media rv"><video src="{{IMG}}official/bone-soup-video.mp4" muted loop playsinline preload="metadata" aria-label="店内で牛骨スープを炊く様子（ブランド動画）"></video></figure>',
  '    <div class="kv-txt rv" style="--d:1"><span class="sticker">毎日の仕込み</span><h2 id="kv-ttl" class="disp">毎朝、牛骨を炊く<br>ところから。</h2><p>スープは毎朝、店内で牛骨から炊き上げます。立ちのぼる湯気の香りが、その日の一杯の味を決めます。</p></div>',
  '  </div>',
  '</section>',
  '',
].join("\n");

for (const f of ["a_index.html", "b_index.html", "c_index.html", "d_index.html"]) {
  let t = fs.readFileSync(DIR + f, "utf8");
  t = t.split("staff-smiling.jpg").join("official/real-franchisee.jpg");
  if (!t.includes('class="kv"')) {
    t = t.replace('<section class="sec howto"', KV + '<section class="sec howto"');
  }
  fs.writeFileSync(DIR + f, t);
  console.log(f, "updated");
}
for (const f of ["a_about.html", "b_about.html", "c_about.html", "d_about.html"]) {
  let t = fs.readFileSync(DIR + f, "utf8");
  t = t.split("staff-smiling.jpg").join("official/real-franchisee.jpg");
  fs.writeFileSync(DIR + f, t);
  console.log(f, "fc updated");
}
