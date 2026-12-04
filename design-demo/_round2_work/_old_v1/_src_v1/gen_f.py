# -*- coding: utf-8 -*-
"""F「あかり食堂」明るい日式・安定版 — index.html / about.html を生成"""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "../F_akari"
IMG = "../assets/img/"
FONTS = "https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@500;600&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap"

SOUPS = [
    ("麻辣", "唐辛子と花椒。しびれと辛さが残る、牛骨スープの定番。", 3, "中辛", "soup-mala", "#FBE6DE"),
    ("濃厚トマト", "完熟トマトの甘みと酸味。お子さまにもやさしい。", 0, "辛さ0", "soup-tomato", "#FDEBDA"),
    ("姫松茸きのこ", "きのこのうま味。〆まで飲み干せる、やさしい一杯。", 0, "辛さ0", "soup-kinoko", "#F3ECE0"),
    ("トムヤムクン", "ココナッツとレモングラス。甘・酸・辛のバランス。", 2, "ちょい辛", "soup-tomyum", "#FBE4DA"),
    ("酸辣金湯", "牛骨のうま味を重ねた黄金色。すっきり酸っぱ辛い。", 2, "ちょい辛", "soup-kin", "#FCF0D2"),
    ("麻辣香鍋", "炒め上げる、香ばしい汁なし。しっかり辛い派へ。", 4, "大辛", "soup-xiangguo", "#F9DFD3"),
    ("秋の香り麻辣拌", "香ばしいタレをからめる、汁なしの季節の一杯。", 3, "中辛", "soup-banmen", "#EEF2E2"),
]
KAN = "壱弐参"

def heat(n, label):
    return '<span class="heat" aria-label="辛さ %d／4">%s%s<b>%s</b></span>' % (n, '<i class="on"></i>' * n, '<i></i>' * (4 - n), label)

SNS = {
 "Instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "LINE": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 3C6.5 3 2 6.6 2 11c0 3.9 3.5 7.2 8.3 7.9.3.1.8.2.9.5.1.3 0 .7 0 1l-.1.9c0 .3-.2 1 .9.5s6-3.5 8.2-6C21.7 14.2 22 12.7 22 11c0-4.4-4.5-8-10-8z"/></svg>',
 "TikTok": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.6 5.8A4.3 4.3 0 0 1 15.5 3h-3.1v12.4a2.6 2.6 0 1 1-2.6-2.6c.3 0 .5 0 .8.1V9.7a5.7 5.7 0 1 0 4.9 5.7V9a7.4 7.4 0 0 0 4.3 1.4V7.3a4.3 4.3 0 0 1-3.2-1.5z"/></svg>',
}
ARW = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
BOWL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 11h18a9 9 0 0 1-18 0zM8 7c0-2 2-2 2-4M13 7c0-2 2-2 2-4"/></svg>'

def head(title, desc):
    return f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#FFFFFF">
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
    <a class="logo" href="index.html" aria-label="張亮麻辣燙 ホーム"><img src="{IMG}logo_jp.png" alt="張亮麻辣燙 マーラータン" width="188" height="30"></a>
    <nav class="nav" id="gnav" aria-label="メインメニュー">
      {a("#", "メニュー", "menu")}{a("index.html#stores", "店舗情報", "stores")}{a("about.html", "張亮について", "about")}{a("about.html#social", "社会への取り組み", "social")}{a("#", "お知らせ", "news")}
      <a class="btn-s" href="#" data-wip>お問い合わせ</a>
    </nav>
    <button class="menu-btn" type="button" aria-controls="gnav" aria-expanded="false" aria-label="メニューを開く"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
</header>'''

def footer():
    sns = "".join(f'<a href="#" data-wip aria-label="{k}">{v}</a>' for k, v in SNS.items())
    return f'''<footer class="ftr">
  <div class="wrap">
    <div class="ftr-in">
      <div><img src="{IMG}logo_jp.png" alt="張亮麻辣燙" width="200" height="32" style="height:32px;width:auto"><div class="sns">{sns}</div></div>
      <nav class="ftr-nav" aria-label="フッターメニュー">
        <a href="#" data-wip>メニュー</a><a href="index.html#stores">店舗情報</a><a href="about.html">張亮について</a>
        <a href="about.html#social">社会への取り組み</a><a href="#" data-wip>お知らせ</a><a href="#" data-wip>お問い合わせ</a>
        <a href="#" data-wip>プライバシーポリシー</a><a href="about.html#company">会社概要</a>
      </nav>
    </div>
    <small>© ZHANGLIANG JAPAN ／ デザインデモ（写真・数値・文言は仮掲載、客先確認中）</small>
  </div>
</footer>
<nav class="spbar" aria-label="クイックメニュー">
  <a href="index.html#stores">{PIN}お店を探す</a><a href="#" data-wip>{BOWL}メニュー</a><a href="#" data-wip>{SNS["LINE"]}LINE</a>
</nav>
<script src="main.js"></script>
</body>
</html>'''

def noren(title_html, kana):
    return f'''<div class="noren">
    <img src="{IMG}logo.png" alt="" width="40" height="40">
    {title_html}
    {f'<span class="kana">{kana}</span>' if kana else ''}
  </div>'''

def index():
    soups = "\n".join(f'''<article class="soup rv" style="--d:{i%4};--tint:{t}">
  <div class="plate"><img src="{IMG}soup/{img}.webp" alt="{n}の一杯" loading="lazy"></div>
  <h3>{n}</h3><p>{d}</p>{heat(h, hl)}
</article>''' for i, (n, d, h, hl, img, t) in enumerate(SOUPS))
    soups += f'''
<article class="soup is-more rv" style="--d:3"><h3>メニューと<br>食べ方</h3><p>具材・辛さ・小料台、はじめての方の注文方法はこちら。</p><a class="btn" href="#" data-wip>メニューを見る{ARW}</a></article>'''
    gal = ["overhead-red", "condiment", "golden", "lift-green", "shrimp-close", "yellow-hands", "sides-hands", "overhead-noodle", "lotus", "golden-sides"]
    galhtml = "".join(f'<img src="{IMG}round2/{g}.jpg" alt="" loading="lazy">' for g in gal)
    return head("張亮麻辣燙 チョウリョウマーラータン｜自分だけの一杯を、あたたかく。（デザインデモF）", "張亮麻辣燙 日本公式サイト デザインデモ F：あかり食堂") + header() + f'''
<main>
<section class="hero" aria-label="メインビジュアル">
  <div class="hero-slides">
    <img class="is-on" src="{IMG}round2/spread.jpg" alt="テーブルいっぱいに並ぶ麻辣燙と小皿" fetchpriority="high">
    <img src="{IMG}round2/lift-noodle.jpg" alt="六角の器から麺を持ち上げる">
    <img src="{IMG}round2/golden-sides.jpg" alt="黄金色のスープの麻辣燙" loading="lazy">
  </div>
  {noren('<h1>自分だけの<span class="r">一杯</span>を、<br>あたたかく。</h1>', "")}
  <div class="hero-dots" role="group" aria-label="写真の切り替え"><button class="is-on" aria-label="写真1"></button><button aria-label="写真2"></button><button aria-label="写真3"></button></div>
</section>

<nav class="quick" aria-label="よく見られているページ">
  <div class="wrap"><ul>
    <li><a href="#" data-wip><img src="{IMG}round2/overhead-bag.jpg" alt=""><span><b>メニューを見る</b><span>7つのスープと100種類の具材</span></span><span class="arw">{ARW}</span></a></li>
    <li><a href="#stores"><img src="{IMG}round2/bright-bowls.jpg" alt=""><span><b>お店を探す</b><span>全国22店舗・地域から</span></span><span class="arw">{ARW}</span></a></li>
    <li><a href="#howto"><img src="{IMG}round2/sides-hands.jpg" alt=""><span><b>はじめての方へ</b><span>注文は3ステップ</span></span><span class="arw">{ARW}</span></a></li>
  </ul>
  <div class="ticker"><a href="#" data-wip><span class="lbl">お知らせ</span><time>2026.11.12</time><span>名古屋大須店 リニューアルオープンのお知らせ</span><span class="more">一覧へ →</span></a></div>
  </div>
</nav>

<section class="sec" aria-labelledby="sp-ttl">
  <div class="wrap">
    <div class="hd rv"><div><span class="en">Soup</span><h2 id="sp-ttl">スープを選ぶ</h2></div><p>7つのスープから、きょうの気分で。辛さは0〜4から選べます。</p></div>
    <div class="soup-grid">{soups}</div>
  </div>
</section>

<section class="sec is-beige" id="howto" aria-labelledby="ht-ttl">
  <div class="wrap">
    <div class="hd rv"><div><span class="en">How to order</span><h2 id="ht-ttl">はじめての方へ</h2></div><p>トングでとって、はかって、待つだけ。お会計は重さで決まります。</p></div>
    <ol class="steps">
      <li class="step rv"><div class="ph"><img src="{IMG}photo/step-pick.jpg" alt="ショーケースから具材を選ぶ" loading="lazy"><span class="kan">{KAN[0]}</span></div><h3>具材を選ぶ</h3><p>ボウルとトングを持って、好きな具材を好きなだけ。</p></li>
      <li class="step rv" style="--d:1"><div class="ph"><img src="{IMG}round2/golden-sides.jpg" alt="スープの入った麻辣燙" loading="lazy"><span class="kan">{KAN[1]}</span></div><h3>はかって、スープを選ぶ</h3><p>レジで重さをはかり、スープと辛さを選びます。</p></li>
      <li class="step rv" style="--d:2"><div class="ph"><img src="{IMG}round2/condiment.jpg" alt="薬味の小皿" loading="lazy"><span class="kan">{KAN[2]}</span></div><h3>薬味コーナーで仕上げ</h3><p>ごま・パクチー・にんにくなど、お好みで味を足して。</p></li>
    </ol>
    <div class="after rv"><div class="l"><img src="{IMG}icecream.jpg" alt="" loading="lazy"><div><b>食後に、ミニソフトを。</b><p class="tiny">お食事のあとに、ちいさなデザートを（実施店舗は客先確認中）</p></div></div><p class="price">100gあたり ○○円〜<small>税込・料金体系は客先確認中</small></p></div>
  </div>
</section>

<section class="kd" aria-labelledby="kd-ttl">
  <div class="kd-photo"><img src="{IMG}round2/golden-noodle.jpg" alt="黄金色のスープから麺を持ち上げる" loading="lazy"></div>
  <div class="kd-card rv">
    <h2 id="kd-ttl">牛骨を、<br><span class="r">まいあさ</span>炊く。</h2>
    <div>
      <span class="en">Beef bone soup</span>
      <p style="margin-top:16px">使うのは、牛一頭からわずか8本しかとれない脚の骨。毎朝お店でじっくり炊き出したまろやかなスープが、すべての一杯の土台になります。</p>
      <p>好きな具材と辛さを合わせて、あなただけの一杯に。</p>
      <div class="facts"><div><b>8<small>本</small></b><span>牛一頭からとれる脚の骨</span></div><div><b>100<small>種+</small></b><span>えらべる具材</span></div></div>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="gl-ttl">
  <div class="wrap"><div class="hd rv"><div><span class="en">Instagram</span><h2 id="gl-ttl">きょうの一杯</h2></div><a class="btn is-line" href="#" data-wip>@zhangliang_japan {ARW}</a></div></div>
  <div class="gallery" aria-hidden="true"><div class="track">{galhtml}{galhtml}</div></div>
</section>

<section class="sec is-beige" id="stores" aria-labelledby="sh-ttl">
  <div class="wrap shop">
    <div class="ph rv"><img src="{IMG}round2/bright-bowls.jpg" alt="明るい店内で並ぶ麻辣燙" loading="lazy"></div>
    <div class="rv" style="--d:1">
      <span class="en">Shop</span><h2 id="sh-ttl" style="font-size:var(--fs-h2);margin-top:8px">お近くの張亮へ</h2>
      <p style="margin-top:16px;color:var(--ink-2)">東京・横浜・名古屋・神戸・熊本など。地域を選ぶと、営業時間と地図をご覧いただけます。</p>
      <div class="areas">
        <a class="area" href="#" data-wip><b>関東</b><span><em>13</em> 店舗</span></a>
        <a class="area" href="#" data-wip><b>関西</b><span><em>4</em> 店舗</span></a>
        <a class="area" href="#" data-wip><b>東海</b><span><em>1</em> 店舗</span></a>
        <a class="area" href="#" data-wip><b>九州</b><span><em>2</em> 店舗</span></a>
        <a class="area" href="#" data-wip><b>東北</b><span><em>1</em> 店舗</span></a>
        <a class="area" href="#" data-wip><b>四国</b><span><em>1</em> 店舗</span></a>
      </div>
      <a class="btn" href="#" data-wip>店舗一覧を見る{ARW}</a>
      <p class="tiny note">※店舗数はデモ用の仮表記です（客先確認中）。</p>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="st-ttl">
  <div class="wrap story">
    <div class="ph rv"><img src="{IMG}round2/overhead-red.jpg" alt="真っ赤な麻辣スープの一杯" loading="lazy"></div>
    <div class="rv" style="--d:1">
      <span class="en">Our story</span>
      <h2 id="st-ttl">2008年の一杯から、<br>日本の街へ。</h2>
      <p>中国・ハルビンで生まれた張亮麻辣燙。2016年に海外1号店を東京にひらき、いまは日本の各地で、毎日の一杯をお届けしています。</p>
      <div class="nums3"><div><b>6,000<small>+</small></b><span>世界の店舗</span></div><div><b>20<small>+</small></b><span>国・地域</span></div><div><b>22</b><span>日本の店舗</span></div></div>
      <a class="btn is-line" href="about.html">張亮について{ARW}</a>
    </div>
  </div>
</section>
</main>
''' + footer()

def about():
    return head("張亮について｜張亮麻辣燙（デザインデモF）", "張亮麻辣燙 日本公式サイト デザインデモ F：張亮について") + header("about") + f'''
<main>
<section class="ph-hero" aria-label="張亮について">
  <img src="{IMG}round2/overhead-bag.jpg" alt="具だくさんの麻辣燙を箸でつまむ" fetchpriority="high">
  {noren('<h1>張亮について</h1>', "About Zhangliang")}
</section>
<div class="wrap"><nav class="crumb" aria-label="パンくず"><a href="index.html">ホーム</a> ／ <span aria-current="page">張亮について</span></nav></div>

<section class="sec" aria-labelledby="mf-ttl">
  <div class="wrap">
    <div class="manifest">
      <h2 id="mf-ttl" class="rv">えらぶ楽しさと、<br><span class="r">あたたかい一杯</span>を。</h2>
      <div class="body rv" style="--d:1">
        <span class="en">Our story</span>
        <p style="margin-top:16px">麻辣燙（マーラータン）は、好きな具材を選んでスープで煮込む「自分専用のスープ鍋」。2008年に中国・ハルビンで生まれた張亮麻辣燙は、いまでは世界で年間2億杯以上が選ばれています。</p>
        <p>おひとりさまのランチにも、友だちや家族との晩ごはんにも。その一杯を、日本の毎日にちょうどいいかたちでお届けします。</p>
      </div>
    </div>
    <ul class="values">
      <li class="value rv"><div class="ph"><img src="{IMG}round2/golden-noodle.jpg" alt="黄金色のスープ" loading="lazy"><span class="kan">壱</span></div><h3>牛骨からとるスープ</h3><p>牛一頭からわずか8本の脚の骨だけを使い、じっくり炊き出します。</p></li>
      <li class="value rv" style="--d:1"><div class="ph"><img src="{IMG}round2/spread2.jpg" alt="並んだ具材と麻辣燙" loading="lazy"><span class="kan">弐</span></div><h3>自由に組み合わせる</h3><p>100種類以上の食材と、スープ・辛さを自由に。野菜だけの一杯もつくれます。</p></li>
      <li class="value rv" style="--d:2"><div class="ph"><img src="{IMG}round2/lotus.jpg" alt="れんこんを持ち上げる" loading="lazy"><span class="kan">参</span></div><h3>一人ひと鍋、できたて</h3><p>注文ごとに、ひと鍋ずつ。いちばんおいしい瞬間にお出しします。</p></li>
    </ul>
  </div>
</section>

<section class="sec is-beige" aria-labelledby="hs-ttl">
  <div class="wrap">
    <div class="hd rv"><div><span class="en">History</span><h2 id="hs-ttl">これまでの歩み</h2></div><p class="tiny">※ブランドブック（2025年版）の年表より抜粋。日本国内の沿革は客先確認中です。</p></div>
    <ol class="tl">
      <li class="rv"><span class="yr">2008</span><div class="img"><img src="{IMG}brandbook/ms-2008-bowl.jpg" alt="2008年当時の麻辣燙" loading="lazy"></div><h3>ハルビンで創業</h3><p>中国・ハルビンで、1号店がオープン。</p></li>
      <li class="rv" style="--d:1"><span class="yr">2016</span><div class="img"><img src="{IMG}round2/bright-bowls.jpg" alt="明るい店内の麻辣燙" loading="lazy"></div><h3>海外1号店を東京に</h3><p>海外ではじめてのお店を、東京にひらく。</p></li>
      <li class="rv" style="--d:2"><span class="yr">2024</span><div class="img"><img src="{IMG}round2/spread.jpg" alt="並んだ麻辣燙" loading="lazy"></div><h3>世界6,000店舗へ</h3><p>世界の店舗数が6,000店を超える。</p></li>
      <li class="rv" style="--d:3"><span class="yr">2025</span><div class="img"><img src="{IMG}round2/overhead-noodle.jpg" alt="麻辣燙の一杯" loading="lazy"></div><h3>日本にも海外拠点</h3><p>日本などに海外オフィスを開設。ブランドデザインも一新。</p></li>
    </ol>
  </div>
</section>

<section class="sec" aria-labelledby="nm-ttl">
  <div class="wrap">
    <div class="hd rv"><div><span class="en">Numbers</span><h2 id="nm-ttl">数字で見る張亮</h2></div><p class="tiny">※日本の店舗数以外はブランドブック（2025年版）の記載値。日本の店舗数はデモ用の仮表記です。</p></div>
    <div class="nums rv"><div><b>6,000<small>+</small></b><span>世界の店舗</span></div><div><b>20<small>+</small></b><span>国・地域</span></div><div><b>100<small>+</small></b><span>えらべる食材</span></div><div><b>22</b><span>日本の店舗</span></div></div>
  </div>
</section>

<section class="sec is-beige" id="social" aria-labelledby="sc-ttl">
  <div class="wrap">
    <div class="hd rv"><div><span class="en">Social</span><h2 id="sc-ttl">社会への取り組み</h2></div><p>食べる人、働く人、お店のある街のために。</p></div>
    <div class="cards3">
      <article class="s-card rv"><div class="ph"><img src="{IMG}brandbook/csr-playground-2.jpg" alt="" loading="lazy"></div><div class="b"><h3>子どもたちの遊び場</h3><p>5つの省に、11か所の運動場を寄贈。子どもたちが安心して遊べる場所に。</p></div></article>
      <article class="s-card rv" style="--d:1"><div class="ph"><img src="{IMG}brandbook/csr-school.jpg" alt="" loading="lazy"></div><div class="b"><h3>学びたい気持ちを、応援</h3><p>創業の地の奨学支援活動に協力し、学生の進学を応援しています。</p></div></article>
      <article class="s-card rv" style="--d:2"><div class="ph"><img src="{IMG}brandbook/csr-outdoor-worker.jpg" alt="" loading="lazy"></div><div class="b"><h3>街で働く人に、ひと休み</h3><p>お店を拠点に、屋外で働く方へ救急セットや飲み水をお渡ししています。</p></div></article>
    </div>
    <p class="tiny note">※中国でのブランドの取り組み事例です（ブランドブックより）。日本での実施内容は客先確認中。</p>
  </div>
</section>

<section class="sec" id="company" aria-labelledby="co-ttl">
  <div class="wrap co">
    <div class="rv"><span class="en">Company</span><h2 id="co-ttl" style="font-size:var(--fs-h2);margin-top:8px">会社概要</h2><p style="margin-top:24px;color:var(--ink-2)">日本では、張亮株式会社が直営店舗を中心にブランド展開を進めています。本場の味を大切にしながら、日本の毎日に合うお店づくりを行っています。</p></div>
    <table class="rv" style="--d:1">
      <tr><th scope="row">会社名</th><td>張亮株式会社</td></tr>
      <tr><th scope="row">所在地</th><td>〒170-0003 東京都豊島区駒込1-39-2-301</td></tr>
      <tr><th scope="row">代表者</th><td>代表取締役　副島 春美</td></tr>
      <tr><th scope="row">事業内容</th><td>飲食店「張亮麻辣燙」の運営（直営店舗を中心に展開）</td></tr>
      <tr><th scope="row">ブランド本部</th><td>張亮麻辣燙　2008年創業</td></tr>
    </table>
  </div>
</section>
</main>
''' + footer()

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(index())
open(os.path.join(OUT, "about.html"), "w", encoding="utf-8").write(about())
print("ok", OUT)
