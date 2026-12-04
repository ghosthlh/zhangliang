# -*- coding: utf-8 -*-
"""Shared fragments for the 張亮麻辣燙 Japan site demos (4 directions x 2 pages)."""
import math

IMG = "../assets/img/"

SOUPS = [
    dict(key="mala", name="麻辣", kana="マーラー", img="official/processed/soup-mala.webp", heat=3, tint="#E9573A",
         badge="人気No.1", note="※当社店舗の売上実績に基づく（デモ表記）",
         desc="花椒のしびれる香りと、毎朝炊く牛骨スープのコク。いちばん選ばれている定番の一杯。",
         who="はじめての方、本場の香りを味わいたい方に", base="牛骨スープ"),
    dict(key="tomato", name="トマト", kana="", img="official/processed/soup-tomato.webp", heat=0, tint="#F08A3C",
         badge="", note="", desc="完熟トマトのやさしい酸味。辛いものが苦手な方やお子さまにも。",
         who="辛さ0で楽しみたい方、お子さま連れに", base="トマトスープ"),
    dict(key="kinoko", name="きのこ", kana="", img="official/processed/soup-kinoko.webp", heat=0, tint="#B8936A",
         badge="", note="", desc="姫松茸のうま味をいかした、すっきり和風のだし。体にしみる、あっさり派の一杯。",
         who="あっさり派の方、〆まで飲み干したい方に", base="きのこだし"),
    dict(key="tomyum", name="トムヤムクン風", kana="", img="official/processed/soup-tomyam.webp", heat=2, tint="#E46A4E",
         badge="", note="", desc="レモングラスの爽やかな香りと、甘・酸・辛のバランス。",
         who="エスニック好きの方に", base="トムヤム風スープ"),
    dict(key="kin", name="酸辣金湯", kana="サンラーキントウ", img="official/processed/soup-golden.webp", heat=2, tint="#E7A93A",
         badge="", note="", desc="黄金色のスープに、ほどよい酸味と辛味。食欲がないときにも箸が進む。",
         who="さっぱり＆ピリ辛が好きな方に", base="酸辣スープ"),
    dict(key="xiangguo", name="四川麻辣香鍋", kana="シャングォ", img="official/processed/soup-xiangguo.webp", heat=4, tint="#C8452B",
         badge="", note="", desc="スープなしで炒め上げる、香ばしい“汁なし”スタイル。しっかり辛い派へ。",
         who="辛いもの好き、ごはんと合わせたい方に", base="汁なし（炒め）"),
]
SEASONAL = dict(key="season", name="秋の香り麻辣拌", kana="", img="official/processed/banmen-gold.webp", heat=3,
                tint="#B4632F", badge="季節限定", note="", desc="香ばしい麻辣ダレを具材にからめる、秋だけの特別な一杯。",
                who="いつもと違う一杯を探している方に", base="汁なし（拌）")
ALL_SOUPS = SOUPS + [SEASONAL]

INGREDIENTS = [
    ("beef", "牛肉スライス", "牛骨スープと相性抜群の、やわらかな薄切り。"),
    ("yuba", "湯葉", "スープをたっぷり含む、もちっと食感。"),
    ("chingen", "チンゲン菜", "シャキッと青い、定番の葉もの。"),
    ("kinoko", "きのこ", "えのき・しめじ。うま味のもと。"),
    ("renkon", "れんこん", "煮てもシャキシャキ、食感のアクセント。"),
    ("dango", "肉団子", "ひとつ入れると、満足感がぐっと上がる。"),
    ("harusame", "春雨", "つるっと太め。スープをよくまとう。"),
    ("tako", "タコさんウインナー", "お子さまにも人気の、ちいさな楽しみ。"),
]

# ---------- hand-drawn style ingredient icons (designer-made placeholders) ----------
ING_SVG = {
 "beef": '<path d="M10 34c4-12 18-18 30-16 9 1 15 6 14 13-1 8-11 13-24 14-13 1-23-3-20-11z" fill="#F2A08F"/><path d="M18 30c6-4 12-5 18-3M22 38c5 1 12 0 18-4M40 24c2 3 2 6 0 9" fill="none" stroke="#FCE3DA" stroke-width="2.4" stroke-linecap="round"/><path d="M10 34c4-12 18-18 30-16 9 1 15 6 14 13-1 8-11 13-24 14-13 1-23-3-20-11z" fill="none" stroke="var(--ing-line)" stroke-width="2"/>',
 "yuba": '<path d="M12 20c10-4 30-4 40 2-2 8-2 16 2 24-12 4-30 4-42-2 3-8 3-16 0-24z" fill="#F4D9A6"/><path d="M14 30c10 3 24 3 36 0M15 38c10 2 22 2 33 0" fill="none" stroke="#E2BB72" stroke-width="2" stroke-linecap="round"/><path d="M12 20c10-4 30-4 40 2-2 8-2 16 2 24-12 4-30 4-42-2 3-8 3-16 0-24z" fill="none" stroke="var(--ing-line)" stroke-width="2"/>',
 "chingen": '<path d="M32 58c-3-10-4-22 0-34 4 12 3 24 0 34z" fill="#E9F2D8"/><path d="M30 26C16 22 10 10 18 4c8 4 13 12 12 22zM34 26c14-4 20-16 12-22-8 4-13 12-12 22z" fill="#7FB069"/><path d="M32 58c-6-8-14-14-16-26 6 2 12 8 14 16M32 58c6-8 14-14 16-26-6 2-12 8-14 16" fill="#A6CD86"/><path d="M32 58c-3-10-4-22 0-34 4 12 3 24 0 34zM30 26C16 22 10 10 18 4c8 4 13 12 12 22zM34 26c14-4 20-16 12-22-8 4-13 12-12 22z" fill="none" stroke="var(--ing-line)" stroke-width="2" stroke-linejoin="round"/>',
 "kinoko": '<path d="M14 30c0-10 8-16 18-16s18 6 18 16c-6 3-30 3-36 0z" fill="#C98F5C"/><path d="M26 32c0 10-1 18-3 24h18c-2-6-3-14-3-24" fill="#F6EBDD"/><circle cx="25" cy="22" r="2.2" fill="#E8C29C"/><circle cx="37" cy="20" r="1.8" fill="#E8C29C"/><path d="M14 30c0-10 8-16 18-16s18 6 18 16c-6 3-30 3-36 0zM26 32c0 10-1 18-3 24h18c-2-6-3-14-3-24" fill="none" stroke="var(--ing-line)" stroke-width="2" stroke-linejoin="round"/>',
 "renkon": '<circle cx="32" cy="32" r="22" fill="#F3E6D0"/><circle cx="32" cy="32" r="22" fill="none" stroke="var(--ing-line)" stroke-width="2"/><circle cx="32" cy="32" r="4.5" fill="#fff" stroke="#C9AE86" stroke-width="1.6"/><g fill="#fff" stroke="#C9AE86" stroke-width="1.6"><circle cx="32" cy="18" r="4"/><circle cx="44" cy="25" r="4"/><circle cx="44" cy="39" r="4"/><circle cx="32" cy="46" r="4"/><circle cx="20" cy="39" r="4"/><circle cx="20" cy="25" r="4"/></g>',
 "dango": '<circle cx="32" cy="34" r="19" fill="#B9774F"/><circle cx="26" cy="28" r="5" fill="#CF9470"/><g fill="#8E5536"><circle cx="38" cy="30" r="1.6"/><circle cx="30" cy="42" r="1.6"/><circle cx="41" cy="40" r="1.4"/><circle cx="22" cy="37" r="1.4"/></g><circle cx="32" cy="34" r="19" fill="none" stroke="var(--ing-line)" stroke-width="2"/>',
 "harusame": '<path d="M8 22c8-6 14 6 22 0s14 6 22 0 8 2 8 2M6 32c8-6 14 6 22 0s14 6 22 0 8 2 8 2M8 42c8-6 14 6 22 0s14 6 22 0" fill="none" stroke="#E7DCCB" stroke-width="5" stroke-linecap="round"/><path d="M8 22c8-6 14 6 22 0s14 6 22 0M6 32c8-6 14 6 22 0s14 6 22 0M8 42c8-6 14 6 22 0s14 6 22 0" fill="none" stroke="var(--ing-line)" stroke-width="1.6" stroke-linecap="round" opacity=".7"/>',
 "tako": '<path d="M18 30c0-10 6-16 14-16s14 6 14 16v4H18z" fill="#EF6B4F"/><path d="M18 34c-2 8-6 12-8 16M24 34c0 8-2 14-4 18M30 34v18M36 34c0 8 2 14 4 18M42 34c2 8 4 12 6 16" fill="none" stroke="#EF6B4F" stroke-width="5" stroke-linecap="round"/><circle cx="27" cy="25" r="2" fill="var(--ing-line)"/><circle cx="37" cy="25" r="2" fill="var(--ing-line)"/><path d="M18 30c0-10 6-16 14-16s14 6 14 16v4H18z" fill="none" stroke="var(--ing-line)" stroke-width="2"/>',
}

def ing_icon(key, cls="ing-ico"):
    return f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true">{ING_SVG[key]}</svg>'

# scatter target positions (percent of stage, from center) — arranged around the bowl
SCATTER_POS = [(-40, -36), (40, -36), (50, -12), (50, 12), (40, 36), (-40, 36), (-50, 12), (-50, -12)]

def scatter_items():
    out = []
    for i, (k, n, d) in enumerate(INGREDIENTS):
        x, y = SCATTER_POS[i]
        side = "l" if x < -10 else ("r" if x > 10 else "c")
        out.append(
            f'<li class="ing" data-side="{side}" style="--tx:{x};--ty:{y};--i:{i}">'
            f'{ing_icon(k)}<span class="ing-txt"><b>{n}</b></span></li>')
    return "\n".join(out)

# ---------- soup switcher fragments ----------
def heat_label(h):
    return ["辛さ 0", "ピリ辛", "ちょい辛", "中辛", "大辛"][h]

def soup_tabs(cls="soup-tab"):
    out = []
    for i, s in enumerate(ALL_SOUPS):
        sel = "true" if i == 0 else "false"
        extra = ' data-seasonal' if s["key"] == "season" else ""
        out.append(f'<button type="button" role="tab" class="{cls}" id="tab-{s["key"]}" aria-selected="{sel}" '
                   f'aria-controls="soup-panel" data-soup="{i}"{extra} style="--soup:{s["tint"]}">'
                   f'<span class="dot" aria-hidden="true"></span>{s["name"]}</button>')
    return "\n".join(out)

def soup_imgs(cls="soup-img"):
    out = []
    for i, s in enumerate(ALL_SOUPS):
        act = " is-active" if i == 0 else ""
        lazy = "" if i == 0 else ' loading="lazy"'
        out.append(f'<img class="{cls}{act}" src="{IMG}{s["img"]}" alt="{s["name"]}スープのイメージ"{lazy} data-soup-img="{i}">')
    return "\n".join(out)

def soup_json():
    import json
    keep = ["name", "kana", "heat", "tint", "badge", "note", "desc", "who", "base"]
    return json.dumps([{k: s[k] for k in keep} for s in ALL_SOUPS], ensure_ascii=False)

# ---------- simplified dot map of Japan (main islands only, no borders / remote islands) ----------
ISLANDS = [
 [(140.0,41.5),(141.2,41.8),(141.7,42.6),(143.3,42.0),(145.6,43.3),(145.3,44.3),(144.0,44.1),(142.0,45.4),(141.6,45.2),(141.4,43.3),(140.3,43.3),(139.9,42.2)],
 [(141.5,41.5),(141.7,40.5),(142.0,39.6),(141.6,38.4),(141.0,38.2),(140.9,37.0),(140.6,36.3),(140.8,35.7),(140.4,35.1),(139.8,34.9),(139.7,35.4),(139.2,35.2),(138.8,34.6),(138.2,34.6),(137.0,34.6),(136.8,34.3),(136.2,33.5),(135.8,33.4),(135.1,33.8),(135.4,34.6),(134.2,34.7),(133.0,34.4),(132.2,34.0),(131.0,33.9),(130.9,34.3),(131.8,34.7),(132.6,35.4),(133.5,35.5),(134.5,35.6),(135.5,35.6),(136.0,35.8),(136.8,37.1),(137.3,36.8),(138.5,37.4),(139.4,38.1),(139.9,39.0),(140.0,40.0),(139.9,40.6),(140.3,41.2),(140.9,41.2)],
 [(130.9,33.9),(131.6,33.6),(131.9,32.6),(131.5,31.4),(130.7,31.0),(130.2,31.3),(130.2,32.0),(129.8,32.8),(129.6,33.3),(130.3,33.6)],
 [(132.4,33.3),(133.0,32.8),(134.2,33.3),(134.7,33.8),(134.6,34.2),(133.5,34.4),(132.9,34.1)],
]
LON0, LON1, LAT0, LAT1 = 129.4, 146.0, 30.8, 45.6
STEP = 0.36

def _inside(x, y, poly):
    c = False; j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]; xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi + 1e-12) + xi):
            c = not c
        j = i
    return c

def _proj(lon, lat):
    W = (LON1 - LON0) / STEP; H = (LAT1 - LAT0) / STEP / 0.82
    return ((lon - LON0) / STEP * 10, (LAT1 - lat) / STEP / 0.82 * 10, W * 10, H * 10)

STORE_AREAS = [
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
]

def japan_map(prefix="map"):
    dots = []
    lat = LAT0
    while lat <= LAT1:
        lon = LON0
        while lon <= LON1:
            if any(_inside(lon, lat, p) for p in ISLANDS):
                x, y, W, H = _proj(lon, lat)
                dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.3"/>')
            lon += STEP
        lat += STEP * 0.82
    _, _, W, H = _proj(LON0, LAT0)
    pins = []
    for a in STORE_AREAS:
        x, y, _, _ = _proj(a["lon"], a["lat"])
        lis = "".join(f'<li><a href="#store-{a["key"]}">{n}<small>{addr}</small></a></li>' for n, addr in a["stores"])
        pins.append(
            f'<div class="{prefix}-pin" data-dir="{a["dir"]}" style="left:{x/W*100:.2f}%;top:{y/H*100:.2f}%" data-pin>'
            f'<button type="button" class="{prefix}-pin-btn" aria-expanded="false" aria-controls="pop-{a["key"]}">'
            f'<span class="{prefix}-pin-bowl" aria-hidden="true"></span><span class="{prefix}-pin-label">{a["name"]}<b>{len(a["stores"])}</b>店</span></button>'
            f'<div class="{prefix}-pop" id="pop-{a["key"]}" role="dialog" aria-label="{a["name"]}の店舗"><p class="{prefix}-pop-ttl">{a["name"]}エリア<button type="button" class="{prefix}-pop-x" data-pop-close aria-label="閉じる">×</button></p><ul>{lis}</ul></div></div>')
    svg = (f'<svg class="{prefix}-dots" viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="店舗のある主なエリアを示した日本の簡略図">'
           f'<g>{"".join(dots)}</g></svg>')
    return f'<div class="{prefix}" style="aspect-ratio:{W:.0f}/{H:.0f}">{svg}{"".join(pins)}</div>'

# ---------- logo ----------
def logo(cls="logo", src="logo_jp.png"):
    return f'<img class="{cls}" src="{IMG}{src}" alt="張亮麻辣燙 チョウリョウマーラータン" width="252" height="40">'

# ---------- header / footer (structure shared, styled per direction) ----------
NAV = [("menu", "メニュー", "MENU"), ("stores", "店舗情報", "SHOP"), ("about", "張亮について", "ABOUT"),
       ("social", "社会への取り組み", "SOCIAL"), ("news", "お知らせ", "NEWS")]

def header(home="index.html#", about="about.html", en=False):
    def href(k):
        if k == "about":
            return about
        if k == "social":
            return home + "social"
        return home + {"menu": "soup", "stores": "stores", "news": "news"}[k]
    items = []
    for k, ja, e in NAV:
        sub = f'<span class="nav-en" aria-hidden="true">{e}</span>' if en else ""
        if k == "menu":
            items.append(
                f'<li class="has-dd" data-dd><a href="{href(k)}" class="nav-a">{sub}{ja}</a>'
                f'<button type="button" class="dd-btn" aria-expanded="false" aria-label="メニューの項目を開く"></button>'
                f'<ul class="dd"><li><a href="{home}soup">スープ</a></li><li><a href="{home}kodawari">食材</a></li>'
                f'<li><a href="{home}howto">食べ方・価格</a></li><li><a href="{home}howto">アレルギー情報</a></li></ul></li>')
        else:
            items.append(f'<li><a href="{href(k)}" class="nav-a">{sub}{ja}</a></li>')
    return f'''<header class="site-header" data-header>
  <div class="hd-in">
    <a class="hd-logo" href="{home.split('#')[0] or 'index.html'}">{logo()}</a>
    <nav class="gnav" id="gnav" aria-label="グローバルナビゲーション">
      <ul class="gnav-list">{"".join(items)}</ul>
      <div class="hd-sub">
        <div class="lang" role="group" aria-label="言語"><a href="#" aria-current="true">日本語</a><a href="#">EN</a><a href="#">中文</a></div>
        <a class="hd-contact" href="#contact">お問い合わせ</a>
      </div>
    </nav>
    <button class="burger" type="button" aria-expanded="false" aria-controls="gnav" data-menu-toggle><span></span><span></span><span class="sr">メニューを開く</span></button>
  </div>
</header>'''

SNS = [("LINE", '<path d="M12 3C6.5 3 2 6.6 2 11c0 3.9 3.5 7.2 8.3 7.9.3.1.8.2.9.5.1.3 0 .7 0 1l-.1.9c0 .3-.2 1 .9.5s6-3.5 8.2-6C21.7 14.2 22 12.7 22 11c0-4.4-4.5-8-10-8z"/>'),
       ("Instagram", '<rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2"/>'),
       ("TikTok", '<path d="M14 3h3c.2 1.9 1.6 3.4 3.5 3.6v3c-1.3 0-2.5-.4-3.5-1v6.2A5.8 5.8 0 1 1 11 9v3.1a2.8 2.8 0 1 0 3 2.8z"/>'),
       ("X", '<path d="M4 4h4.5l4 5.6L17.3 4H20l-6.2 7.2L20.5 20H16l-4.3-6-5 6H4l6.5-7.6z"/>'),
       ("小红書", '<rect x="2.5" y="5" width="19" height="14" rx="4" fill="none" stroke="currentColor" stroke-width="2"/><text x="12" y="15.6" font-size="7.6" font-weight="500" fill="currentColor" text-anchor="middle" font-family="sans-serif">红书</text>')]

def sns_links(cls="sns"):
    return f'<ul class="{cls}">' + "".join(
        f'<li><a href="#" aria-label="{n}"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true">{p}</svg></a></li>' for n, p in SNS) + "</ul>"

def footer(home="index.html#", about="about.html"):
    return f'''<footer class="site-footer">
  <div class="ft-in">
    <div class="ft-brand">{logo("logo ft-logo")}<p class="ft-catch">自分だけの一杯を、あたたかく。</p>{sns_links()}</div>
    <nav class="ft-nav" aria-label="フッターナビゲーション"><ul>
      <li><a href="{home}soup">メニュー・食べ方</a></li><li><a href="{home}stores">店舗情報</a></li><li><a href="{about}">張亮について</a></li>
      <li><a href="{home}social">社会への取り組み</a></li><li><a href="{home}news">お知らせ</a></li><li><a href="#contact">お問い合わせ</a></li></ul>
      <ul class="ft-legal"><li><a href="#">プライバシーポリシー</a></li><li><a href="#">サイトのご利用について</a></li></ul>
    </nav>
  </div>
  <div class="ft-bottom"><p>運営会社：株式会社〇〇〇〇（日本運営会社名・客先確認中）</p><p>© ZHANGLIANG MALATANG JAPAN</p></div>
  <p class="ft-demo">本ページはデザイン確認用のデモです。写真・動画は公式サイト公開素材の仮置き、数値・店舗情報はダミーです。</p>
</footer>'''

NEWS = [
    ("2026.11.12", "新店", "名古屋大須店 リニューアルオープンのお知らせ", "official/real-store-event.jpg"),
    ("2026.11.01", "商品", "季節限定「秋の香り麻辣拌」はじまりました", "official/processed/banmen-gold.webp"),
    ("2026.10.20", "社会への取り組み", "地域のこども食堂へ、食材の寄付を行いました", "official/real-school.jpg"),
]

def news_cards(cls="news-card"):
    return "\n".join(
        f'<li><a class="{cls}" href="#"><span class="nc-img"><img src="{IMG}{img}" alt="" loading="lazy"></span>'
        f'<span class="nc-meta"><time>{d}</time><span class="nc-cat">{c}</span></span><span class="nc-ttl">{t}</span></a></li>'
        for d, c, t, img in NEWS)

INSTA = ["official/processed/soup-lemon.webp", "official/processed/banmen-sesame.webp", "official/real-handbowl.jpg", "official/real-event.jpg", "official/real-store-event.jpg", "official/bone-soup-poster.jpg"]

# ---------- メニュー・食べ方 page data ----------
def soup_menu_rows():
    out = []
    for i, s in enumerate(ALL_SOUPS):
        kotsu = ""
        badge = '<span class="mr-kana">' + s["badge"] + "</span>" if s["badge"] == "季節限定" else ""
        heat_dots = '<span class="heat">' + '<i class="on"></i>' * s["heat"] + '<i></i>' * (4 - s["heat"]) + "</span>"
        out.append(
            f'<li class="mr-row rv" style="--d:{i%4};--tc:{s["tint"]}">'
            f'<span class="mr-thumb"><img src="{IMG}{s["img"]}" alt="{s["name"]}スープのイメージ" loading="lazy"></span>'
            f'<span class="mr-body"><span class="mr-top"><b class="mr-name">{s["name"]}</b><i class="mr-kana">{s["kana"]}</i>'
            f'{badge}{kotsu}</span>'
            f'<span class="mr-meta"><span class="mr-m"><small>辛さ</small>{heat_dots}{heat_label(s["heat"])}</span>'
            f'<span class="mr-m"><small>ベース</small>{s["base"]}</span>'
            f'<span class="mr-m"><small>おすすめ</small>{s["who"]}</span></span></span></li>')
    return "\n".join(out)

HEAT_SCALE = [
    (0, "辛さ0", "辛くない。お子さまや辛いものが苦手な方に。"),
    (1, "ピリ辛", "ほんのり刺激。初チャレンジにちょうどいい。"),
    (2, "ちょい辛", "辛さを感じつつ、旨味が前に出る。"),
    (3, "中辛", "しっかり麻辣。いちばん選ばれているレベル。"),
    (4, "大辛", "ガツンと来る本場派へ。"),
]

def heat_scale_html():
    return "\n".join(
        f'<li class="hs-row rv" style="--d:{i}"><span class="hs-dots"><span class="heat">{ "<i class=on></i>"*lv }{ "<i></i>"*(4-lv) }</span><b>{name}</b></span><span>{d}</span></li>'
        for i, (lv, name, d) in enumerate(HEAT_SCALE))

MILD_COMBO = "辛さが苦手なら「トマト」か「きのこ」× 辛さ0がおすすめ。花椒の香りだけ楽しめる「微麻」も人気です。"

ING_ZUKAN = [
    ("野菜", [
        ("chingen", "チンゲン菜", "シャキッと青い、定番の葉もの。"),
        (None, "白菜", "しんなり甘い。スープをよく含む。"),
        (None, "レタス", "くたくたになるまで煮てもおいしい。"),
        (None, "もやし", "安くて軽い。食感の名脇役。"),
        ("renkon", "れんこん", "煮てもシャキシャキ、穴にスープがからむ。"),
        (None, "ブロッコリー", "具だくさんの見た目を引き立てる。"),
        ("kinoko", "きのこ", "えのき・しめじ。うま味のもと。"),
        (None, "きくらげ", "コリコリ食感。丼のアクセント。"),
    ]),
    ("肉類", [
        ("beef", "牛肉スライス", "牛骨スープと相性抜群の、やわらかな薄切り。"),
        (None, "羊肉スライス", "麻辣燙の定番。香りのファンも多い。"),
        (None, "豚バラ", "脂の甘みがスープに溶ける。"),
        (None, "鶏肉", "あっさり派のたんぱく源。"),
        (None, "ハム", "子どもにもなじみのある味。"),
    ]),
    ("海鮮・団子", [
        (None, "えび", "火が通ると甘みがぎゅっと。"),
        (None, "イカ", "ぷりっと弾む食感。"),
        ("tako", "タコさんウィンナー", "お子さまにも人気の、ちいさな楽しみ。"),
        ("dango", "肉団子", "ひとつ入れると、満足感がぐっと上がる。"),
        (None, "フィッシュボール", "ふわっと弾む、スープのお供。"),
    ]),
    ("豆製品", [
        ("yuba", "湯葉", "スープをたっぷり含む、もちっと食感。"),
        (None, "豆腐", "熱々をすくって、ふうふう。"),
        (None, "厚揚げ", "外はやわらか、中はじゅわり。"),
        (None, "凍り豆腐", "スープを吸って味が染みる。"),
    ]),
    ("麺・その他", [
        ("harusame", "春雨", "つるっと太め。スープをよくまとう。"),
        (None, "じゃがいも", "ほっこりホクホク、かさ増しの王様。"),
        (None, "中華麺", "汁なし麻辣拌でも味わえる。"),
    ]),
]

def zukan_items():
    out = []
    for gi, (cat, items) in enumerate(ING_ZUKAN):
        lis = "".join(
            f'<li class="zk-card rv" style="--d:{i%4}">'
            + (f'<span class="zk-ico">{ing_icon(key, "ing-ico")}</span>' if key else f'<span class="zk-ico zk-dot" aria-hidden="true">{cat[0]}</span>')
            + f'<b>{name}</b></li>'
            for i, (key, name, d) in enumerate(items))
        out.append(f'<div class="zk-group" data-cat="{cat}"><h3>{cat}</h3><ul class="zk-grid">{lis}</ul></div>')
    return "\n".join(out)

ALLERGEN = [
    ("麻辣", "-", "○", "-", "○", "-", "-", "-"),
    ("トマト", "○", "-", "-", "-", "-", "-", "-"),
    ("きのこ", "-", "○", "-", "-", "-", "-", "-"),
    ("トムヤムクン風", "-", "○", "-", "-", "○", "○", "-"),
    ("酸辣金湯", "○", "-", "○", "-", "○", "-", "-"),
    ("四川麻辣香鍋", "○", "-", "-", "-", "○", "-", "-"),
]

def allergen_rows():
    out = []
    for row in ALLERGEN:
        tds = "".join(f"<td>{v}</td>" for v in row[1:])
        out.append(f"<tr><th scope=\"row\">{row[0]}</th>{tds}</tr>")
    return "\n".join(out)

def insta_grid(cls="insta"):
    return f'<ul class="{cls}">' + "".join(
        f'<li><a href="#" aria-label="Instagramの投稿を見る"><img src="{IMG}{f}" alt="" loading="lazy"></a></li>' for f in INSTA) + "</ul>"

SOCIAL = [
    ("food", "食と安心", "Food & Safety", "毎日の衛生管理と、ていねいな食材補充。", "official/real-kitchen.jpg"),
    ("eco", "環境", "Environment", "食べきれる分だけの量り売りで、食品ロスを減らす。", "veggie-bowl.jpg"),
    ("people", "地域と人", "Community", "各地の仲間と育てる、お店と街の日々。", "official/real-team.jpg"),
]

HISTORY = [
    ("2008", "創業", "一杯の麻辣燙から、張亮麻辣燙がはじまる。"),
    ("2016", "海外1号店を東京に", "海外ではじめてのお店を、東京にひらく。"),
    ("2018–", "日本各地へ", "関東・東海・関西へ、少しずつお店を広げる。"),
    ("いま", "あたたかい一杯を、もっと近くに", "はじめての方にも、安心して選んでもらえるお店へ。"),
]
HISTORY_NOTE = "※年表の節目は客先確認中です（デモ表記）"

COMPANY = [("会社名", "株式会社〇〇〇〇（客先確認中）"), ("所在地", "東京都〇〇区〇〇 0-0-0"), ("代表者", "代表取締役　〇〇 〇〇"),
           ("設立", "20XX年X月"), ("事業内容", "麻辣燙専門店「張亮麻辣燙」の運営、フランチャイズ事業")]

def company_rows():
    return "".join(f"<tr><th scope=\"row\">{a}</th><td>{b}</td></tr>" for a, b in COMPANY)

# ---------- shared CSS: mechanics only; look comes from each direction ----------
SHARED_CSS = r"""
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;scroll-padding-top:88px}
body{margin:0;-webkit-font-smoothing:antialiased;overflow-x:hidden}
img{max-width:100%;display:block}
a{color:inherit}
button{font:inherit;color:inherit;cursor:pointer}
ul,ol{list-style:none;margin:0;padding:0}
h1,h2,h3,h4,p,figure,dl,dd{margin:0}
.sr,.sr-only{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
:focus-visible{outline:3px solid var(--focus,#E8481C);outline-offset:3px;border-radius:4px}
/* header mechanics */
.site-header{position:sticky;top:0;z-index:50;transition:background-color .3s,box-shadow .3s,padding .3s}
.hd-in{display:flex;align-items:center;gap:24px}
.hd-logo{flex:none;display:block}
.hd-logo .logo{height:30px;width:auto}
.gnav{display:flex;align-items:center;gap:24px;margin-left:auto}
.gnav-list{display:flex;gap:8px}
.gnav-list>li{position:relative;display:flex;align-items:center}
.nav-a{display:flex;flex-direction:column;align-items:center;white-space:nowrap;text-decoration:none;padding:8px 16px;line-height:1.2}
.dd-btn{display:none}
.dd{position:absolute;top:100%;left:50%;transform:translate(-50%,6px);min-width:180px;padding:8px;opacity:0;visibility:hidden;transition:.2s}
.has-dd:hover .dd,.has-dd:focus-within .dd{opacity:1;visibility:visible;transform:translate(-50%,0)}
.dd a{display:block;padding:8px 16px;white-space:nowrap;text-decoration:none;border-radius:8px}
.hd-sub{display:flex;align-items:center;gap:16px}
.lang{display:flex;gap:0;font-size:var(--fs-13);letter-spacing:var(--ls-13);line-height:var(--lh-13)}
.lang a{text-decoration:none;padding:8px 8px;opacity:.6;white-space:nowrap}
.lang a[aria-current]{opacity:1;font-weight:500}
.hd-contact{white-space:nowrap;text-decoration:none}
.burger{display:none;position:relative;width:44px;height:44px;border:0;background:none;margin-left:auto}
.burger span:not(.sr){position:absolute;left:11px;right:11px;height:2px;background:currentColor;border-radius:2px;transition:.25s}
.burger span:nth-child(1){top:17px}.burger span:nth-child(2){top:25px}
.menu-open .burger span:nth-child(1){top:21px;transform:rotate(45deg)}
.menu-open .burger span:nth-child(2){top:21px;transform:rotate(-45deg)}
@media (max-width:1080px){
  .burger{display:block}
  .gnav{position:fixed;inset:var(--hd-h,64px) 0 0 0;flex-direction:column;align-items:stretch;gap:0;padding:16px 24px 48px;overflow:auto;
    opacity:0;visibility:hidden;transform:translateY(-8px);transition:.25s;margin:0}
  .menu-open .gnav{opacity:1;visibility:visible;transform:none}
  .menu-open{overflow:hidden}
  .gnav-list{flex-direction:column;gap:0}
  .gnav-list>li{flex-wrap:wrap;border-bottom:1px solid var(--line,rgba(0,0,0,.1))}
  .nav-a{flex:1;flex-direction:row;gap:16px;align-items:baseline;padding:16px 8px;font-size:var(--fs-15);letter-spacing:var(--ls-15);line-height:var(--lh-15)}
  .dd-btn{display:block;width:48px;height:48px;border:0;background:none;position:relative}
  .dd-btn::before,.dd-btn::after{content:"";position:absolute;left:17px;top:23px;width:14px;height:2px;background:currentColor;transition:.2s}
  .dd-btn::after{transform:rotate(90deg)}
  .has-dd.open .dd-btn::after{transform:rotate(0)}
  .dd{position:static;transform:none;opacity:1;visibility:visible;display:none;width:100%;min-width:0;padding:0 0 16px;box-shadow:none;background:none}
  .has-dd:hover .dd,.has-dd:focus-within .dd{transform:none}
  .has-dd.open .dd{display:grid;grid-template-columns:1fr 1fr;gap:8px}
  .hd-sub{flex-direction:column;align-items:stretch;gap:16px;padding-top:24px}
  .lang{justify-content:center;font-size:var(--fs-14);letter-spacing:var(--ls-14);line-height:var(--lh-14)}
  .hd-contact{text-align:center}
}
/* reveal */
.js .rv{opacity:0;transform:translateY(22px);transition:opacity .8s cubic-bezier(.2,.7,.2,1),transform .8s cubic-bezier(.2,.7,.2,1);transition-delay:calc(var(--d,0)*90ms)}
.js .rv.is-in{opacity:1;transform:none}
/* keyboard focus forces reveal (hidden elements must not trap focus) */
.js .rv:focus-visible,.js .rv:focus-within{opacity:1;transform:none;transition:opacity 0s,transform 0s}
/* soup switcher */
.soup-stage{position:relative}
.soup-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.04) rotate(-6deg);transition:opacity .6s ease,transform .9s cubic-bezier(.2,.7,.2,1)}
.soup-img.is-active{opacity:1;transform:none}
.soup-tabs{display:flex;gap:8px;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:none;padding:8px 0 8px}
.soup-tabs::-webkit-scrollbar{display:none}
.soup-tab{flex:none;scroll-snap-align:start;white-space:nowrap;min-height:44px}
.heat{display:flex;gap:8px}
.heat i{width:22px;height:8px;border-radius:4px;background:var(--heat-off,#eee);transition:background-color .3s}
.heat i.on{background:var(--soup-c,#E8481C)}
.soup-fade{transition:opacity .25s}
.soup-fade.out{opacity:0}
/* ingredient scatter */
.ing-ico{width:56px;height:56px;flex:none;--ing-line:#5a3f2e}
.scatter{position:relative}
.scatter-stage{position:relative;margin:0 auto}
.scatter-bowl{position:relative;z-index:2;border-radius:50%;overflow:hidden}
.scatter-bowl img{width:100%;height:100%;object-fit:cover}
.ing-list{position:absolute;inset:0;z-index:3;pointer-events:none}
.ing{position:absolute;left:50%;top:50%;display:flex;align-items:center;gap:8px;width:max-content;max-width:240px;
  transform:translate(-50%,-50%) translate(calc(var(--tx)*var(--p,0)*var(--u,7px)),calc(var(--ty)*var(--p,0)*var(--uy,var(--u,7px)))) scale(calc(.45 + .55*var(--p,0)));
  opacity:clamp(0,calc(var(--p,0)*3 - .2),1)}
.ing[data-side="l"]{flex-direction:row-reverse;text-align:right}
.ing-txt{display:flex;flex-direction:column;gap:0;opacity:clamp(0,calc(var(--p,0)*4 - 2.6),1);transition:opacity .2s}
.ing-txt b{font-size:var(--fs-15);letter-spacing:var(--ls-15);line-height:var(--lh-15);white-space:nowrap}
.ing-txt small{font-size:var(--fs-13);letter-spacing:var(--ls-13);line-height:var(--lh-13);max-width:15em}
@media (min-width:821px){
  .scatter{height:230vh}
  .scatter-sticky{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;justify-content:center;overflow:hidden}
}
@media (max-width:820px){
  .scatter-stage{width:auto!important;aspect-ratio:auto!important;margin-top:24px!important}
  .scatter-stage::before,.scatter-stage::after{display:none!important}
  .scatter-bowl{width:min(280px,72vw);height:auto;aspect-ratio:1;margin:0 auto}
  .ing-list{position:static;display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:24px;pointer-events:auto}
  .ing{position:relative;left:auto;top:auto;transform:scale(.6);opacity:0;width:auto;max-width:none;transition:transform .5s cubic-bezier(.3,1.6,.5,1),opacity .4s;transition-delay:calc(var(--i)*110ms);flex-direction:column;text-align:center;gap:8px}
  .ing[data-side="l"]{flex-direction:column;text-align:center}
  .ing-txt{opacity:1}
  .scatter.is-in .ing{transform:none;opacity:1}
  .no-js .ing{transform:none;opacity:1}
}
/* map */
.map{position:relative;width:100%}
.map-dots{position:absolute;inset:0;width:100%;height:100%}
.map-pin{position:absolute;margin:-22px 0 0 -22px;z-index:2}
.map-pin.open{z-index:5}
.map-pin-btn{position:relative;display:block;border:0;background:none;padding:0;width:44px;height:44px}
.map-pin-label{position:absolute;white-space:nowrap;top:50%;transform:translateY(-50%)}
.map-pin[data-dir="r"] .map-pin-label{left:calc(100% + 2px)}
.map-pin[data-dir="l"] .map-pin-label{right:calc(100% + 2px)}
.map-pin[data-dir="t"] .map-pin-label{left:50%;top:auto;bottom:calc(100% + 2px);transform:translateX(-50%)}
@media (max-width:760px){.map-pin[data-dir="l"] .map-pin-label{right:auto;left:0;top:100%;transform:none}.map-pin[data-dir="l"] .map-pop{left:0;transform:translate(0,6px)}.map-pin[data-dir="l"].open .map-pop{transform:none}}
.map-pop{position:absolute;left:50%;bottom:calc(100% + 6px);transform:translate(-50%,6px);min-width:220px;opacity:0;visibility:hidden;transition:.2s;z-index:6}
.map-pin.open .map-pop{opacity:1;visibility:visible;transform:translate(-50%,0)}
.map-pop ul a{display:flex;flex-direction:column;padding:8px 8px;text-decoration:none;border-radius:8px}
.map-pop small{font-size:var(--fs-13);letter-spacing:var(--ls-13);line-height:var(--lh-13);opacity:.7}
.map-pop-ttl{display:flex;justify-content:space-between;align-items:center;font-weight:500;padding:8px 8px 8px}
.map-pop-x{border:0;background:none;font-size:var(--fs-20);letter-spacing:var(--ls-20);line-height:var(--lh-20);width:36px;height:36px;display:none}
@media (max-width:820px){
  .map-pop{position:fixed;left:0;right:0;bottom:0;top:auto;transform:translateY(100%);min-width:0;border-radius:20px 20px 0 0!important;padding:16px 16px calc(20px + env(safe-area-inset-bottom))!important;z-index:80}
  .map-pin.open .map-pop{transform:none}
  .map-pop-x{display:block}
  .map-pop ul a{padding:16px 8px}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
  .js .rv{opacity:1;transform:none}
  .ing{--p:1!important}
  .scatter{height:auto!important}
  .scatter-sticky{position:static!important;height:auto!important;padding:64px 0}
}
"""

SHARED_JS = r"""
(function(){
var d=document,root=d.documentElement;root.classList.remove('no-js');root.classList.add('js');
var SOUPS=__SOUPS__;
var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
/* header */
var hd=d.querySelector('[data-header]');
function onScroll(){if(hd)hd.classList.toggle('is-compact',window.scrollY>40)}
window.addEventListener('scroll',onScroll,{passive:true});onScroll();
if(hd)root.style.setProperty('--hd-h',hd.offsetHeight+'px');
var tg=d.querySelector('[data-menu-toggle]');
if(tg)tg.addEventListener('click',function(){var o=d.body.classList.toggle('menu-open');tg.setAttribute('aria-expanded',o);if(hd)root.style.setProperty('--hd-h',hd.offsetHeight+'px')});
d.querySelectorAll('.gnav a').forEach(function(a){a.addEventListener('click',function(){d.body.classList.remove('menu-open');if(tg)tg.setAttribute('aria-expanded','false')})});
d.querySelectorAll('[data-dd] .dd-btn').forEach(function(b){b.addEventListener('click',function(){var li=b.closest('[data-dd]');var o=li.classList.toggle('open');b.setAttribute('aria-expanded',o)})});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){d.body.classList.remove('menu-open');if(tg)tg.setAttribute('aria-expanded','false');closePins()}});
/* reveal */
var rv=d.querySelectorAll('.rv');
if('IntersectionObserver' in window&&!reduce){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:0.01});rv.forEach(function(el){io.observe(el)})}else{rv.forEach(function(el){el.classList.add('is-in')})}
/* soup switcher */
var tabs=[].slice.call(d.querySelectorAll('[data-soup]'));
function setSoup(i,focus){var s=SOUPS[i];if(!s)return;
 tabs.forEach(function(t,k){t.setAttribute('aria-selected',k===i);t.tabIndex=k===i?0:-1});
 d.querySelectorAll('[data-soup-img]').forEach(function(im){im.classList.toggle('is-active',+im.getAttribute('data-soup-img')===i)});
 root.style.setProperty('--soup-c',s.tint);
 var f=d.querySelectorAll('.soup-fade');f.forEach(function(el){el.classList.add('out')});
 setTimeout(function(){
  q('[data-soup-name]',s.name);q('[data-soup-kana]',s.kana);q('[data-soup-desc]',s.desc);q('[data-soup-who]',s.who);q('[data-soup-base]',s.base);
  q('[data-soup-heatlabel]',['辛さ 0','ピリ辛','ちょい辛','中辛','大辛'][s.heat]);
  d.querySelectorAll('[data-soup-badge]').forEach(function(b){b.textContent=s.badge;b.hidden=!s.badge});
  d.querySelectorAll('[data-soup-note]').forEach(function(b){b.textContent=s.note;b.hidden=!s.note});
  d.querySelectorAll('[data-soup-num]').forEach(function(b){b.textContent=('0'+(i+1)).slice(-2)});
  d.querySelectorAll('[data-heat]').forEach(function(h){h.querySelectorAll('i').forEach(function(x,k){x.classList.toggle('on',k<s.heat)})});
  f.forEach(function(el){el.classList.remove('out')});
 },reduce?0:220);
 if(focus)tabs[i].focus();
}
function q(sel,v){d.querySelectorAll(sel).forEach(function(el){el.textContent=v})}
tabs.forEach(function(t,i){t.addEventListener('click',function(){setSoup(i);t.scrollIntoView({block:'nearest',inline:'center',behavior:reduce?'auto':'smooth'})});
 t.addEventListener('keydown',function(e){var n=null;if(e.key==='ArrowRight'||e.key==='ArrowDown')n=(i+1)%tabs.length;if(e.key==='ArrowLeft'||e.key==='ArrowUp')n=(i-1+tabs.length)%tabs.length;if(n!==null){e.preventDefault();setSoup(n,true)}})});
if(tabs.length)setSoup(0);
/* scatter */
var sc=d.querySelector('[data-scatter]');
if(sc){var mq=window.matchMedia('(min-width: 821px)');
 function tick(){if(!mq.matches||reduce)return;var r=sc.getBoundingClientRect();var tot=sc.offsetHeight-window.innerHeight;var p=Math.min(1,Math.max(0,(-r.top+window.innerHeight*0.15)/(tot*0.75)));sc.style.setProperty('--p',p.toFixed(3))}
 window.addEventListener('scroll',function(){requestAnimationFrame(tick)},{passive:true});window.addEventListener('resize',tick);tick();
 if('IntersectionObserver' in window){var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){sc.classList.add('is-in')}})},{threshold:.15});io2.observe(sc)}else sc.classList.add('is-in');
 if(reduce)sc.style.setProperty('--p',1);
}
/* count up */
var cs=d.querySelectorAll('[data-count]');
function run(el){var to=+el.getAttribute('data-count');if(reduce){el.textContent=to.toLocaleString();return}var t0=null;function step(ts){if(!t0)t0=ts;var k=Math.min(1,(ts-t0)/1400);var e=1-Math.pow(1-k,3);el.textContent=Math.round(to*e).toLocaleString();if(k<1)requestAnimationFrame(step)}requestAnimationFrame(step)}
if('IntersectionObserver' in window){var io3=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){run(e.target);io3.unobserve(e.target)}})},{threshold:.4});cs.forEach(function(c){c.textContent='0';io3.observe(c)})}
/* kv video lazy load (Chrome defers offscreen autoplay media -> avoid aborted requests) */
var kvv=d.querySelector('.kv-media video[data-src]');
if(kvv){var kio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){kvv.src=kvv.getAttribute('data-src');kvv.load();var p=kvv.play();if(p&&p.catch)p.catch(function(){});kio.disconnect()}})},{rootMargin:'400px 0px'});kio.observe(kvv)}
/* map pins */
var pins=[].slice.call(d.querySelectorAll('[data-pin]'));
function closePins(ex){pins.forEach(function(p){if(p!==ex){p.classList.remove('open');p.querySelector('button').setAttribute('aria-expanded','false')}})}
var hover=window.matchMedia('(hover: hover) and (min-width: 821px)');
pins.forEach(function(p){var b=p.querySelector('button');
 b.addEventListener('click',function(e){e.stopPropagation();var o=hover.matches?true:!p.classList.contains('open');closePins(p);p.classList.toggle('open',o);b.setAttribute('aria-expanded',o)});
 p.addEventListener('mouseenter',function(){if(hover.matches){closePins(p);p.classList.add('open');b.setAttribute('aria-expanded','true')}});
 p.addEventListener('mouseleave',function(){if(hover.matches){p.classList.remove('open');b.setAttribute('aria-expanded','false')}});
 var x=p.querySelector('[data-pop-close]');if(x)x.addEventListener('click',function(e){e.stopPropagation();closePins()});
});
d.addEventListener('click',function(e){if(!e.target.closest('[data-pin]'))closePins()});
})();
"""

def head(title, desc, fonts_href, extra_css):
    return f'''<!doctype html>
<html lang="ja" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{IMG}logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts_href}" rel="stylesheet">
<style>{SHARED_CSS}
{extra_css}</style>
</head>'''

def scripts():
    return "<script>" + SHARED_JS.replace("__SOUPS__", soup_json()) + "</script>"
