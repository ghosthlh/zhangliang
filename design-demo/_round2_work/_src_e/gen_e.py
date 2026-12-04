# -*- coding: utf-8 -*-
"""E「ハフハフ」大胆日式版 — index.html / about.html を生成"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../_src"))
OUT = sys.argv[1] if len(sys.argv) > 1 else "../E_hafuhafu"
IMG = "../assets/img/"
FONTS = "https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap"

SOUPS = [
    ("麻辣", "唐辛子と花椒。しびれと辛さが残る、牛骨スープの定番。", 3, "中辛", "soup-mala", "#FCE3D9"),
    ("濃厚トマト", "完熟トマトの甘みと酸味。お子さまにもやさしい。", 0, "辛さ0", "soup-tomato", "#FDE6CF"),
    ("姫松茸きのこ", "きのこのうま味。〆まで飲み干せる、やさしい一杯。", 0, "辛さ0", "soup-kinoko", "#EFE6D6"),
    ("トムヤムクン", "ココナッツとレモングラス。甘・酸・辛のバランス。", 2, "ちょい辛", "soup-tomyum", "#FBE0D6"),
    ("酸辣金湯", "牛骨のうま味を重ねた黄金色。すっきり酸っぱ辛い。", 2, "ちょい辛", "soup-kin", "#FDEFC8"),
    ("麻辣香鍋", "炒め上げる、香ばしい汁なし。しっかり辛い派へ。", 4, "大辛", "soup-xiangguo", "#F9D9CC"),
    ("秋の香り麻辣拌", "香ばしいタレをからめる、汁なしの季節の一杯。", 3, "中辛", "soup-banmen", "#E5F0D8"),
]

def heat(n, label):
    return '<span class="heat" aria-label="辛さ %d／4">%s%s<b>%s</b></span>' % (n, '<i class="on"></i>' * n, '<i></i>' * (4 - n), label)

SNS = {
 "Instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "LINE": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 3C6.5 3 2 6.6 2 11c0 3.9 3.5 7.2 8.3 7.9.3.1.8.2.9.5.1.3 0 .7 0 1l-.1.9c0 .3-.2 1 .9.5s6-3.5 8.2-6C21.7 14.2 22 12.7 22 11c0-4.4-4.5-8-10-8z"/></svg>',
 "TikTok": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.6 5.8A4.3 4.3 0 0 1 15.5 3h-3.1v12.4a2.6 2.6 0 1 1-2.6-2.6c.3 0 .5 0 .8.1V9.7a5.7 5.7 0 1 0 4.9 5.7V9a7.4 7.4 0 0 0 4.3 1.4V7.3a4.3 4.3 0 0 1-3.2-1.5z"/></svg>',
}

def head(title, desc):
    return f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#FFF8EC">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="style.css">
</head>
<body>'''

def header(cur=""):
    def a(href, label, key):
        c = ' aria-current="page"' if key == cur else ""
        return f'<a href="{href}"{c}>{label}</a>'
    return f'''<header class="hdr">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="張亮麻辣燙 ホーム"><img src="{IMG}logo_jp.png" alt="張亮麻辣燙 マーラータン" width="175" height="28"></a>
    <nav class="nav" id="gnav" aria-label="メインメニュー">
      {a("#", "メニュー", "menu")}{a("index.html#stores", "お店をさがす", "stores")}{a("about.html", "張亮について", "about")}{a("index.html#news", "お知らせ", "news")}
      <a class="btn-s" href="#" data-wip>LINEで友だち追加</a>
    </nav>
    <button class="menu-btn" type="button" aria-controls="gnav" aria-expanded="false" aria-label="メニューを開く"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
</header>'''

def footer():
    sns = "".join(f'<a href="#" data-wip aria-label="{k}">{v}</a>' for k, v in SNS.items())
    return f'''<footer class="ftr">
  <div class="wrap">
    <div class="ftr-top">
      <div>
        <img src="{IMG}logo_jp.png" alt="張亮麻辣燙" width="200" height="32" style="height:32px;width:auto">
        <div class="sns">{sns}</div>
      </div>
      <nav class="ftr-nav" aria-label="フッターメニュー">
        <a href="#" data-wip>メニュー</a><a href="index.html#stores">お店をさがす</a><a href="about.html">張亮について</a>
        <a href="about.html#social">社会への取り組み</a><a href="index.html#news">お知らせ</a><a href="#" data-wip>お問い合わせ</a>
        <a href="#" data-wip>プライバシーポリシー</a><a href="about.html#company">会社概要</a>
      </nav>
    </div>
    <p class="ftr-giant" aria-hidden="true">ハフハフ、張亮。</p>
    <small>運営会社：張亮株式会社　© ZHANGLIANG MALATANG JAPAN</small>
  </div>
</footer>
<nav class="spbar" aria-label="クイックメニュー">
  <a href="index.html#stores">お店をさがす</a><a href="#" data-wip>メニュー</a><a href="#" data-wip>LINE</a>
</nav>
<script src="main.js"></script>
</body>
</html>'''

STAMP = '''<div class="stamp" aria-hidden="true">
  <svg viewBox="0 0 200 200"><defs><path id="cp" d="M100,100 m-80,0 a80,80 0 1,1 160,0 a80,80 0 1,1 -160,0"/></defs>
  <circle cx="100" cy="100" r="98" fill="#FFF8EC"/>
  <text font-family="Dela Gothic One" font-size="17" letter-spacing="4" fill="#E8492C"><textPath href="#cp">まいあさ炊く牛骨スープ ・ ZHANGLIANG ・ MALATANG ・ </textPath></text></svg>
  <span class="core">牛骨<br>スープ</span>
</div>'''

def marquee(words, cls=""):
    s = "".join(f"<span>{w}</span>" for w in words)
    return f'<div class="marquee {cls}" aria-hidden="true"><div class="track">{s}{s}</div></div>'

SOUP_BASE = ["牛骨スープ", "トマトスープ", "きのこスープ", "トムヤムスープ", "牛骨ベースの酸辣スープ", "汁なし（炒め）", "汁なし（拌）"]
SOUP_WHO = ["はじめての方、本場の香りを味わいたい方に", "辛さ0で楽しみたい方、お子さま連れに", "あっさり派の方、〆まで飲み干したい方に",
            "エスニック好きの方に", "さっぱり＆ピリ辛が好きな方に", "辛いもの好き、ごはんと合わせたい方に", "いつもと違う一杯を探している方に"]
ING_CHIPS = [("beef", "牛肉スライス"), ("renkon", "れんこん"), ("kikurage", "きくらげ"), ("chingen", "チンゲン菜"),
             ("shrimp", "えび"), ("enoki", "えのき"), ("itaharusame", "板春雨"), ("spam", "ランチョンミート")]

def index():
    import shared as S
    soups = "\n".join(f"""<article class="soup rv" style="--d:{i};--tint:{t}">
  <span class="no">{i+1:02d}</span>
  <div class="plate"><img src="{IMG}soup/{img}.webp" alt="{n}の一杯" loading="lazy"></div>
  <h3>{n}</h3><p>{d}</p>{heat(h, hl)}
  <dl class="soup-meta"><div><dt>ベース</dt><dd>{SOUP_BASE[i]}</dd></div><div><dt>おすすめ</dt><dd>{SOUP_WHO[i]}</dd></div></dl>
</article>""" for i, (n, d, h, hl, img, t) in enumerate(SOUPS))
    chips = "".join(f'<li><img src="{IMG}ingredient/{k}.webp" alt="" loading="lazy"><span>{n}</span></li>' for k, n in ING_CHIPS)
    return head("張亮麻辣燙 チョウリョウマーラータン｜ハフハフ、じぶんの一杯。", "張亮麻辣燙（チョウリョウマーラータン）日本公式サイト") + header() + f"""
<main>
<section class="hero" aria-label="メインビジュアル">
  <div class="hero-slides">
    <img class="is-on" src="{IMG}round2/lift-noodle.jpg" alt="六角の器から麺を持ち上げる" fetchpriority="high">
    <img src="{IMG}round2/spread.jpg" alt="テーブルいっぱいに並ぶ麻辣燙と小皿">
    <img src="{IMG}round2/lotus.jpg" alt="れんこんを箸で持ち上げる" loading="lazy">
  </div>
  {STAMP}
  <h1 class="hero-copy disp"><span class="ln">ハフハフ、</span><span class="ln">じぶんの<em>一杯</em>。</span>
    <span class="hero-sub disp" style="font-family:var(--f-body);font-weight:700">好きな具材を、好きなだけ。張亮麻辣燙（マーラータン）</span></h1>
  <div class="hero-btns"><a class="btn is-chili" href="#soup">メニューを見る<i>→</i></a><a class="btn is-paper" href="#stores">お店を探す<i>→</i></a></div>
  <div class="hero-dots" role="group" aria-label="写真の切り替え"><button class="is-on" aria-label="写真1"></button><button aria-label="写真2"></button><button aria-label="写真3"></button></div>
</section>

{marquee(["好きな具材を", "好きなだけ", "はかって", "煮込んで", "ハフハフ"])}

<section class="sec soups" id="soup" aria-labelledby="sp-ttl">
  <div class="wrap">
    <div class="sec-hd rv"><div><p class="label">SOUP</p><h2 id="sp-ttl">スープは、7つ。</h2></div>
      <div class="rail-ctrl"><button type="button" data-rail-btn="-1" aria-label="前へ">←</button><button type="button" data-rail-btn="1" aria-label="次へ">→</button></div></div>
  </div>
  <div class="soup-rail" data-rail>{soups}</div>
  <div class="wrap"><p class="rail-foot rv"><a class="btn" href="#" data-wip>スープと辛さの詳細へ<i>→</i></a></p></div>
</section>

<section class="sec intro" id="kodawari" aria-labelledby="in-ttl">
  <div class="wrap">
    <div class="rv">
      <p class="label">KODAWARI</p>
      <p class="intro-big" aria-hidden="true">100<small>種類〜</small></p>
      <h2 id="in-ttl">きょうの気分で、<br>えらんで、つくる。</h2>
      <p>炊きたての牛骨スープに、好きな具材を。8カテゴリーの食材から、その日の気分で。</p>
      <ul class="chips">{chips}</ul>
      <p class="tiny">ここに並ぶのは、ほんの一部です（品揃えは店舗により異なります）。</p>
      <a class="btn" href="#" data-wip>食材図鑑を見る<i>→</i></a>
    </div>
    <div class="collage rv" style="--d:2">
      <figure class="ph p1"><img src="{IMG}round2/overhead-bag.jpg" alt="具だくさんの麻辣燙を箸でつまむ" loading="lazy"></figure>
      <figure class="ph p2"><img src="{IMG}round2/sides-hands.jpg" alt="小皿のきゅうりと揚げ湯葉" loading="lazy"></figure>
      <img class="ing i1" src="{IMG}ingredient/chingen.webp" alt="" loading="lazy">
      <img class="ing i2" src="{IMG}ingredient/shrimp.webp" alt="" loading="lazy">
      <img class="ing i3" src="{IMG}ingredient/renkon.webp" alt="" loading="lazy">
    </div>
  </div>
</section>

{marquee(["牛骨スープ", "まいあさ炊く", "辛さは0から4", "ひと鍋ずつ"], "is-mustard")}

<section class="kodawari" aria-labelledby="kd-ttl">
  <img src="{IMG}round2/golden-noodle.jpg" alt="黄金色のスープから麺を持ち上げる" loading="lazy">
  <div class="card rv">
    <p class="label">BEEF BONE SOUP</p>
    <h2 id="kd-ttl">スープは、<br><em>牛骨</em>から。</h2>
    <p>使うのは、牛一頭からわずか8本の脚の骨。じっくり炊き出したスープが、定番の麻辣スープを支える味の土台です。</p>
    <div class="facts"><div><b>8<small>本</small></b><span>牛一頭からとれる脚の骨</span></div><div><b>1<small>鍋</small></b><span>注文ごとに、ひと鍋ずつ</span></div></div>
  </div>
</section>

<section class="sec steps" id="howto" aria-labelledby="st-ttl">
  <div class="wrap">
    <div class="sec-hd rv"><div><p class="label">HOW TO</p><h2 id="st-ttl">はじめてでも、<br>3ステップ。</h2></div><p>トングでとって、はかって、待つだけ。お会計は重さで決まります。</p></div>
    <ol class="step-list">
      <li class="step rv"><span class="no" aria-hidden="true">1</span><div class="ph"><img src="{IMG}photo/step-pick.jpg" alt="ショーケースから具材をえらぶ" loading="lazy"></div><h3>えらぶ</h3><p>カゴとトングを手に、好きな食材を好きなだけ。</p></li>
      <li class="step rv" style="--d:1"><span class="no" aria-hidden="true">2</span><div class="ph"><img src="{IMG}round2/golden-sides.jpg" alt="スープの入った麻辣燙と小皿" loading="lazy"></div><h3>はかって、スープを決める</h3><p>レジで重さをはかり、スープと辛さをえらびます。</p></li>
      <li class="step rv" style="--d:2"><span class="no" aria-hidden="true">3</span><div class="ph"><img src="{IMG}round2/condiment.jpg" alt="薬味の小皿" loading="lazy"></div><h3>薬味で、しあげる</h3><p>ごま、パクチー、にんにく。自由に味を足して、ハフハフ。</p></li>
    </ol>
    <div class="steps-foot rv">
      <p class="price"><small style="margin:0 8px 0 0">お会計は重さで</small>具材 100gあたり <em>400</em>円<span class="free">スープ無料</span></p>
      <div class="ice"><img src="{IMG}icecream.jpg" alt="" loading="lazy"><div><b>食後は、ミニソフトをどうぞ。</b><p class="tiny">お食事のあとの、ちいさな楽しみをご用意しています。</p></div></div>
    </div>
  </div>
</section>

{marquee(["SINCE 2008", "ハルビン生まれ", "東京から日本の街へ", "世界6,000店"])}

<section class="sec story" id="story" aria-labelledby="sy-ttl">
  <div class="wrap">
    <div class="story-in">
      <div class="rv">
        <p class="label">OUR STORY</p>
        <h2 id="sy-ttl">2008年の一杯から、<br><em>日本の街</em>へ。</h2>
        <p>張亮麻辣燙は2008年、中国・ハルビンで生まれました。2016年、海外ではじめてのお店を東京にひらき、いまは世界6,000店舗以上。日本でも関東から九州まで、街のお店が増えています。変わらないのは、ひとりひとりの「好き」に合わせた、あたたかい一杯です。</p>
        <a class="btn" href="about.html">張亮について<i>→</i></a>
      </div>
      <figure class="story-ph rv" style="--d:1"><img src="{IMG}round2/spread2.jpg" alt="テーブルに並ぶ麻辣燙" loading="lazy"><span class="hexsticker">SINCE<br>2008</span></figure>
    </div>
    <div class="nums nums3 rv">
      <div><b>6,000<small>+</small></b><span>世界の店舗</span></div>
      <div><b>20<small>+</small></b><span>国・地域で展開</span></div>
      <div><b>22</b><span>日本の店舗</span></div>
    </div>
    <p class="tiny" style="margin-top:16px">※世界の店舗数・国と地域数は2025年時点の数値です。</p>
  </div>
</section>

<section class="sec stores" id="stores" aria-labelledby="sh-ttl">
  <div class="wrap">
    <div class="stores-in">
      <div class="rv">
        <p class="label">SHOP</p><h2 id="sh-ttl">ちかくの<br>張亮へ。</h2>
        <p>地図の印かエリア名から、お近くのお店を探せます。</p>
        <button type="button" class="geo" data-geo><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/><circle cx="12" cy="12" r="7"/></svg>現在地から近いエリアを表示</button>
        <p class="geo-msg" role="status" data-geo-msg></p>
        <ul class="acc">{S.area_accordion()}</ul>
        <p class="tiny" style="margin-top:16px">※件数は営業中の店舗です。エリア名を押すと店舗が開き、店名を押すとGoogleマップが開きます。</p>
        <a class="btn is-chili" href="#" data-wip style="margin-top:24px">店舗一覧を見る<i>→</i></a>
      </div>
      <div class="map-wrap rv" style="--d:1">{S.japan_map()}</div>
    </div>
  </div>
</section>

<section class="sec" id="news" aria-labelledby="nw-ttl">
  <div class="wrap">
    <div class="sec-hd rv"><div><p class="label">NEWS</p><h2 id="nw-ttl">お知らせ</h2></div><a class="btn" href="#" data-wip>一覧へ<i>→</i></a></div>
    <ul class="news-list rv">
      <li><a href="#" data-wip><time>2026.11.12</time><span class="cat">新店</span><span class="t">名古屋大須店 リニューアルオープンのお知らせ</span><img src="{IMG}round2/bright-bowls.jpg" alt="" loading="lazy"></a></li>
      <li><a href="#" data-wip><time>2026.11.01</time><span class="cat">商品</span><span class="t">「秋の香り麻辣拌」が加わりました</span><img src="{IMG}photo/news-banmen.jpg" alt="" loading="lazy"></a></li>
      <li><a href="#" data-wip><time>2026.10.20</time><span class="cat">メディア</span><span class="t">張亮麻辣燙が、日本のテレビ番組で紹介されました</span><img src="{IMG}round2/spread2.jpg" alt="" loading="lazy"></a></li>
    </ul>
    <a class="line-bnr rv" id="line" href="#" data-wip><span class="ic">{SNS["LINE"]}</span><span><b>LINE 友だち追加</b><span>会員カードとクーポンをお届けします。</span></span><i>→</i></a>
    <div class="sec-hd rv" style="margin-top:var(--s6)"><div><p class="label">INSTAGRAM</p><h2 id="ms-ttl">きょうの一杯。</h2></div><p>みんなの「好き」の組み合わせ。Instagramでも紹介しています。</p></div>
    <div class="mosaic">
      <figure class="m1 rv"><img src="{IMG}round2/overhead-red.jpg" alt="真っ赤な麻辣スープの一杯" loading="lazy"><figcaption>麻辣 × 揚げ湯葉</figcaption></figure>
      <figure class="m2 rv" style="--d:1"><img src="{IMG}round2/condiment.jpg" alt="薬味の小皿" loading="lazy"><figcaption>薬味で、じぶん好みに</figcaption></figure>
      <figure class="m3 rv" style="--d:2"><img src="{IMG}round2/golden.jpg" alt="黄金色の酸辣スープ" loading="lazy"><figcaption>酸辣金湯</figcaption></figure>
      <figure class="m4 rv"><img src="{IMG}round2/lift-green.jpg" alt="麺を持ち上げる" loading="lazy"><figcaption>麺は、たっぷり</figcaption></figure>
      <figure class="m5 rv" style="--d:1"><img src="{IMG}round2/shrimp-close.jpg" alt="えびとトッポギ" loading="lazy"><figcaption>えび、入れました</figcaption></figure>
      <figure class="m6 rv" style="--d:2"><img src="{IMG}round2/yellow-hands.jpg" alt="具だくさんの一杯" loading="lazy"><figcaption>ふたりでシェア</figcaption></figure>
    </div>
  </div>
</section>

<section class="sec history" id="social" aria-labelledby="sc-ttl">
  <div class="wrap">
    <div class="sec-hd rv"><div><p class="label">SOCIAL</p><h2 id="sc-ttl">社会への取り組み</h2></div><p>食べる人、働く人、お店のある街のために。</p></div>
    <div class="social-cards">
      <article class="s-card rv"><div class="ph"><img src="{IMG}brandbook/csr-playground-2.jpg" alt="" loading="lazy"></div><h3>子どもたちの遊び場</h3><p>中国の5つの省に、11か所の運動場を寄贈。子どもたちが安心して遊べる場所に。</p></article>
      <article class="s-card rv" style="--d:1"><div class="ph"><img src="{IMG}brandbook/csr-school.jpg" alt="" loading="lazy"></div><h3>学びたい気持ちを、応援</h3><p>創業の地・黒龍江省の奨学支援活動に協力し、学生の進学を応援しています。</p></article>
      <article class="s-card rv" style="--d:2"><div class="ph"><img src="{IMG}brandbook/csr-outdoor-worker.jpg" alt="" loading="lazy"></div><h3>街で働く人に、ひと休み</h3><p>お店を拠点に、屋外で働く方へ救急セットや飲み水を無料でお渡ししています。</p></article>
    </div>
    <p class="demo-note">※中国でのブランドの取り組み事例です。</p>
  </div>
</section>

<section class="sec fc" id="contact" aria-labelledby="fc-ttl">
  <div class="wrap">
    <div class="fc-card rv">
      <figure class="fc-ph"><img src="{IMG}clean/real-franchisee.jpg" alt="店で働くスタッフ" loading="lazy"></figure>
      <div class="fc-b">
        <p class="label">FRANCHISE</p>
        <h2 id="fc-ttl">一緒に、<br><em>広げませんか</em>。</h2>
        <p>あたたかい一杯を、あなたの街にも。東京のトレーニングセンターで、開業準備から運営まで伴走します。フランチャイズ加盟について、お気軽にご相談ください。</p>
        <a class="btn is-chili" href="#" data-wip>加盟のご相談<i>→</i></a>
        <p class="tiny" style="margin-top:16px">店舗・商品についてのご質問は<a href="#" data-wip style="text-decoration:underline">お客様窓口</a>へ</p>
      </div>
    </div>
  </div>
</section>
</main>
<script>window.AREAS={S.area_geo_json()};</script>
""" + footer()

def about():
    return head("張亮について｜張亮麻辣燙 チョウリョウマーラータン", "張亮麻辣燙（チョウリョウマーラータン）日本公式サイト") + header("about") + f'''
<main>
<section class="ph-hero" aria-label="張亮について">
  <img src="{IMG}round2/spread.jpg" alt="テーブルいっぱいに並ぶ麻辣燙と小皿" fetchpriority="high">
  <nav class="crumb" aria-label="パンくず"><a href="index.html">ホーム</a> ／ <span aria-current="page">張亮について</span></nav>
  <h1 class="hero-copy disp"><span class="ln">張亮って、</span><span class="ln"><em>どんな</em>お店？</span></h1>
</section>

{marquee(["SINCE 2008", "ハルビン生まれ", "東京から日本の街へ", "世界6,000店"])}

<section class="sec manifest" aria-labelledby="mf-ttl">
  <div class="wrap">
    <h2 id="mf-ttl" class="rv">えらぶ楽しさと、<br><em>あたたかい</em><br>一杯を。</h2>
    <div class="body rv" style="--d:1">
      <p class="label">OUR STORY</p>
      <p style="margin-top:16px">麻辣燙（マーラータン）は、好きな具材を選んでスープで煮込む「自分専用のスープ鍋」。2008年に中国・ハルビンで生まれた張亮麻辣燙は、いまでは世界で年間2億杯以上が選ばれています。</p>
      <p>おひとりさまのランチにも、友だちや家族との晩ごはんにも。その一杯を、日本の毎日にちょうどいいかたちでお届けします。</p>
    </div>
  </div>
  <div class="wrap vals">
    <ul class="values">
      <li class="value rv"><div class="ph"><img src="{IMG}round2/golden-noodle.jpg" alt="黄金色のスープ" loading="lazy"></div><span class="k">01</span><h3>牛骨からとるスープ</h3><p>牛一頭からわずか8本の脚の骨だけを使い、じっくり炊き出します。</p></li>
      <li class="value rv" style="--d:1"><div class="ph"><img src="{IMG}round2/spread2.jpg" alt="並んだ具材と麻辣燙" loading="lazy"></div><span class="k">02</span><h3>自由に組み合わせる</h3><p>100種類以上の食材と、スープ・辛さを自由に。野菜だけの一杯もつくれます。</p></li>
      <li class="value rv" style="--d:2"><div class="ph"><img src="{IMG}round2/lotus.jpg" alt="れんこんを持ち上げる" loading="lazy"></div><span class="k">03</span><h3>一人ひと鍋、できたて</h3><p>注文ごとに、ひと鍋ずつ。いちばんおいしい瞬間にお出しします。</p></li>
    </ul>
  </div>
</section>

<section class="sec history" aria-labelledby="hs-ttl">
  <div class="wrap">
    <div class="sec-hd rv"><div><p class="label">HISTORY</p><h2 id="hs-ttl">これまでの歩み</h2></div><p>創業から、日本の街へ。</p></div>
    <ol class="tl">
      <li class="rv"><span class="yr">2008</span><div class="img"><img src="{IMG}brandbook/ms-2008-bowl.jpg" alt="2008年当時の麻辣燙" loading="lazy"></div><div class="b"><h3>ハルビンで創業</h3><p>中国・ハルビンで、1号店がオープン。</p></div></li>
      <li class="rv" style="--d:1"><span class="yr">2016</span><div class="img"><img src="{IMG}round2/bright-bowls.jpg" alt="明るい店内の麻辣燙" loading="lazy"></div><div class="b"><h3>海外1号店を東京に</h3><p>海外ではじめてのお店を、東京にひらく。</p></div></li>
      <li class="rv" style="--d:2"><span class="yr">2024</span><div class="img"><img src="{IMG}round2/overhead-red.jpg" alt="真っ赤な麻辣スープの一杯" loading="lazy"></div><div class="b"><h3>世界6,000店舗へ</h3><p>世界の店舗数が6,000店を超える。</p></div></li>
      <li class="rv" style="--d:3"><span class="yr">2025</span><div class="img"><img src="{IMG}round2/overhead-noodle.jpg" alt="麻辣燙の一杯" loading="lazy"></div><div class="b"><h3>日本にも海外拠点</h3><p>日本などに海外オフィスを開設。ブランドデザインも一新。</p></div></li>
    </ol>
  </div>
</section>

<section class="sec" aria-labelledby="nm-ttl">
  <div class="wrap">
    <div class="sec-hd rv"><div><p class="label">NUMBERS</p><h2 id="nm-ttl">数字で見る張亮</h2></div><p class="tiny">※数値は2025年時点のものです。</p></div>
    <div class="nums rv">
      <div><b>6,000<small>+</small></b><span>世界の店舗</span></div>
      <div><b>20<small>+</small></b><span>国・地域</span></div>
      <div><b>100<small>+</small></b><span>えらべる食材</span></div>
      <div><b>22</b><span>日本の店舗</span></div>
    </div>
    <p class="tiny" style="margin-top:16px">フロスト＆サリバン認証「世界をリードする麻辣燙ブランド」／世界の飲食チェーン上位25社（2025年）・中国ファストフード5強（2017年）ほか</p>
  </div>
</section>

<section class="sec" id="social" aria-labelledby="sc-ttl" style="padding-top:0">
  <div class="wrap">
    <div class="sec-hd rv"><div><p class="label">SOCIAL</p><h2 id="sc-ttl">社会への取り組み</h2></div><p>食べる人、働く人、お店のある街のために。</p></div>
    <div class="social-cards">
      <article class="s-card rv"><div class="ph"><img src="{IMG}brandbook/csr-playground-2.jpg" alt="" loading="lazy"></div><h3>子どもたちの遊び場</h3><p>5つの省に、11か所の運動場を寄贈。子どもたちが安心して遊べる場所に。</p></article>
      <article class="s-card rv" style="--d:1"><div class="ph"><img src="{IMG}brandbook/csr-school.jpg" alt="" loading="lazy"></div><h3>学びたい気持ちを、応援</h3><p>創業の地の奨学支援活動に協力し、学生の進学を応援しています。</p></article>
      <article class="s-card rv" style="--d:2"><div class="ph"><img src="{IMG}brandbook/csr-outdoor-worker.jpg" alt="" loading="lazy"></div><h3>街で働く人に、ひと休み</h3><p>お店を拠点に、屋外で働く方へ救急セットや飲み水をお渡ししています。</p></article>
    </div>
    <p class="demo-note">※中国でのブランドの取り組み事例です。</p>
  </div>
</section>

<section class="sec history" id="company" aria-labelledby="co-ttl">
  <div class="wrap co">
    <div class="rv"><p class="label">COMPANY</p><h2 id="co-ttl" class="disp" style="font-size:var(--fs-h2);margin-top:16px">会社概要</h2><p style="margin-top:24px">日本では、張亮株式会社が直営店舗を中心にブランド展開を進めています。本場の味を大切にしながら、日本の毎日に合うお店づくりを行っています。</p></div>
    <table class="rv" style="--d:1">
      <tr><th scope="row">会社名</th><td>張亮株式会社</td></tr>
      <tr><th scope="row">所在地</th><td>〒170-0003 東京都豊島区駒込1-39-2-301</td></tr>
      <tr><th scope="row">代表者</th><td>代表取締役　副島 春美</td></tr>
      <tr><th scope="row">事業内容</th><td>飲食店「張亮麻辣燙」の運営（直営店舗を中心に展開）</td></tr>
      <tr><th scope="row">ブランド本部</th><td>張亮麻辣燙（中国・上海／ハルビン）　2008年創業</td></tr>
      <tr><th scope="row">ブランド公式サイト</th><td><a href="https://www.zlmlt.com" target="_blank" rel="noopener" style="text-decoration:underline">www.zlmlt.com</a></td></tr>
    </table>
  </div>
</section>
</main>
''' + footer()

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(index())
open(os.path.join(OUT, "about.html"), "w", encoding="utf-8").write(about())
print("ok", OUT)
