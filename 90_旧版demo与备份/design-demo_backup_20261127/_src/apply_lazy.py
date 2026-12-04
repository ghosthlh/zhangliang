// 视频懒加载：data-src + IntersectionObserver
const fs = require("fs");
const DIR = "C:/Users/a6460/Documents/Develop/张亮/design-demo/_src/";

for (const f of ["a_index.html", "b_index.html", "c_index.html", "d_index.html"]) {
  let t = fs.readFileSync(DIR + f, "utf8");
  t = t.replace(
    'src="{{IMG}}official/bone-soup-video.mp4" autoplay muted loop playsinline preload="metadata"',
    'data-src="{{IMG}}official/bone-soup-video.mp4" muted loop playsinline autoplay'
  );
  fs.writeFileSync(DIR + f, t);
  console.log(f, "lazy-src");
}

let s = fs.readFileSync(DIR + "shared.py", "utf8");
const marker = "/* map pins */";
const lazyJs = [
  "/* kv video lazy load (Chrome defers offscreen autoplay media -> avoid aborted requests) */",
  "var kvv=d.querySelector('.kv-media video[data-src]');",
  "if(kvv){var kio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){kvv.src=kvv.getAttribute('data-src');kvv.load();var p=kvv.play();if(p&&p.catch)p.catch(function(){});kio.disconnect()}})},{rootMargin:'400px 0px'});kio.observe(kvv)}",
  marker,
].join("\n");
if (!s.includes("kv video lazy load")) {
  s = s.replace(marker, lazyJs);
}
fs.writeFileSync(DIR + "shared.py", s);
console.log("shared.py lazy loader added");
