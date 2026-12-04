# -*- coding: utf-8 -*-
"""Shared fragments for the 張亮麻辣燙 Japan site demos (4 directions x 2 pages)."""
import math

IMG = "../assets/img/"

SOUPS = [
    dict(key="mala", name="麻辣", kana="マーラー", img="soup/soup-mala.webp", heat=3, tint="#E9573A",
         badge="人気No.1", note="※当社店舗の売上実績に基づく（デモ表記）",
         desc="唐辛子と花椒が重なり、しびれと辛さが残る。牛骨スープの定番。",
         who="はじめての方、本場の香りを味わいたい方に", base="牛骨スープ"),
    dict(key="tomato", name="濃厚トマト", kana="", img="soup/soup-tomato.webp", heat=0, tint="#F08A3C",
         badge="", note="", desc="完熟トマトの甘みと酸味。そのまま一杯にして、お子さまにもやさしい。",
         who="辛さ0で楽しみたい方、お子さま連れに", base="トマトスープ"),
    dict(key="kinoko", name="姫松茸きのこ", kana="", img="soup/soup-kinoko.webp", heat=0, tint="#B8936A",
         badge="", note="", desc="姫松茸を中心に、きのこのうま味。やさしい味わいで〆まで飲み干せる一杯。",
         who="あっさり派の方、〆まで飲み干したい方に", base="きのこスープ"),
    dict(key="tomyum", name="トムヤムクン", kana="", img="soup/soup-tomyum.webp", heat=2, tint="#E46A4E",
         badge="", note="", desc="ココナッツミルクとレモングラス。甘・酸・辛のバランスがよい一杯。",
         who="エスニック好きの方に", base="トムヤムスープ"),
    dict(key="kin", name="酸辣金湯", kana="サンラーキントウ", img="soup/soup-kin.webp", heat=2, tint="#E7A93A",
         badge="", note="", desc="牛骨のうま味を重ねた黄金色の酸辣。すっきり、あと引く酸っぱ辛さ。",
         who="さっぱり＆ピリ辛が好きな方に", base="牛骨ベースの酸辣スープ"),
    dict(key="xiangguo", name="麻辣香鍋", kana="マーラーシャングォ", img="soup/soup-xiangguo.webp", heat=4, tint="#C8452B",
         badge="", note="", desc="炒め上げる、香ばしい汁なしの一杯。しっかり辛いものが好きな方へ。",
         who="辛いもの好き、ごはんと合わせたい方に", base="汁なし（炒め）"),
]
SEASONAL = dict(key="season", name="秋の香り麻辣拌", kana="", img="soup/soup-banmen.webp", heat=3,
                tint="#B4632F", badge="", note="", desc="唐辛子と豆板醤で香ばしいタレに仕上げ、汁なしでからめる一杯。",
                who="いつもと違う一杯を探している方に", base="汁なし（拌）")
ALL_SOUPS = SOUPS + [SEASONAL]

INGREDIENTS = [
    # Left — inner arc
    ("beef", "牛肉スライス", ""),
    ("renkon", "れんこん", ""),
    ("kikurage", "きくらげ", ""),
    # Left — outer arc
    ("corn", "とうもろこし", ""),
    ("spam", "ランチョンミート", ""),
    ("shiitake", "しいたけ", ""),
    # Right — inner arc
    ("chingen", "チンゲン菜", ""),
    ("shrimp", "えび", ""),
    ("enoki", "えのき", ""),
    # Right — outer arc
    ("pakuchi", "パクチー", ""),
    ("itaharusame", "板春雨", ""),
    ("uzura", "うずらの卵", ""),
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
 "hakusai": '<path d="M18 36c2-16 10-24 14-26 4 2 12 10 14 26-6 8-22 8-28 0z" fill="#F4F7EC"/><path d="M24 34c2-10 6-16 8-18M32 16c2 8 3 16 2 22M42 32c-2-8-6-14-8-16" fill="none" stroke="#C5D6A4" stroke-width="2" stroke-linecap="round"/><path d="M18 36c2-16 10-24 14-26 4 2 12 10 14 26-6 8-22 8-28 0z" fill="none" stroke="var(--ing-line)" stroke-width="2" stroke-linejoin="round"/>',
 "lettuce": '<path d="M32 14c8 2 16 10 16 20 0 10-8 16-16 16s-16-6-16-16 8-18 16-20z" fill="#8FCB6A"/><path d="M32 18c-6 6-8 14-6 24M32 18c6 6 8 14 6 24M22 30c6 2 14 2 20 0M24 38c5 2 11 2 16 0" fill="none" stroke="#E7F6D4" stroke-width="2" stroke-linecap="round"/><path d="M32 14c8 2 16 10 16 20 0 10-8 16-16 16s-16-6-16-16 8-18 16-20z" fill="none" stroke="var(--ing-line)" stroke-width="2"/>',
 "moyashi": '<g fill="none" stroke-linecap="round"><path d="M16 48c4-14 6-22 2-30" stroke="#E7D7A8" stroke-width="4"/><path d="M28 50c2-16 2-24-2-32" stroke="#E7D7A8" stroke-width="4"/><path d="M40 48c-2-14 0-22 2-30" stroke="#E7D7A8" stroke-width="4"/><path d="M50 46c-4-12-2-20 0-28" stroke="#E7D7A8" stroke-width="4"/><path d="M18 20c0-6 2-8 0-10M26 18c2-6 0-8 0-10M42 20c0-6 2-8 1-10M50 20c0-5 2-7 1-9" stroke="#F4E4BC" stroke-width="2.4"/><path d="M16 48c4-14 6-22 2-30M28 50c2-16 2-24-2-32M40 48c-2-14 0-22 2-30M50 46c-4-12-2-20 0-28" stroke="var(--ing-line)" stroke-width="1.6"/></g>',
 "broccoli": '<path d="M29 40c-1 8 0 14 1 18h4c1-4 2-10 1-18" fill="#DCECC4"/><circle cx="24" cy="30" r="8" fill="#6FA84E"/><circle cx="36" cy="26" r="9" fill="#7FB85A"/><circle cx="42" cy="36" r="7" fill="#6FA84E"/><circle cx="30" cy="36" r="7" fill="#8FCB6A"/><path d="M29 40c-1 8 0 14 1 18h4c1-4 2-10 1-18" fill="none" stroke="var(--ing-line)" stroke-width="2" stroke-linejoin="round"/><g fill="none" stroke="var(--ing-line)" stroke-width="2"><circle cx="24" cy="30" r="8"/><circle cx="36" cy="26" r="9"/><circle cx="42" cy="36" r="7"/><circle cx="30" cy="36" r="7"/></g>',
 "kikurage": '<path d="M16 30c2-12 14-18 24-12 8 4 12 14 8 22-8 4-16 2-22-2-2 8-12 12-16 6 2-6 4-10 6-14z" fill="#6B3E32"/><path d="M24 28c6 2 12 2 16-2M26 36c6 2 10 1 14-3" fill="none" stroke="#C48A78" stroke-width="2" stroke-linecap="round"/><path d="M16 30c2-12 14-18 24-12 8 4 12 14 8 22-8 4-16 2-22-2-2 8-12 12-16 6 2-6 4-10 6-14z" fill="none" stroke="var(--ing-line)" stroke-width="2" stroke-linejoin="round"/>',
 "lamb": '<path d="M12 36c2-10 12-16 22-14 8 1 16 6 16 14-1 8-8 14-18 14-12 1-22-4-20-14z" fill="#F0B8B0"/><path d="M20 32c6-3 16-2 22 2M22 40c6 2 14 1 20-3" fill="none" stroke="#F8E4E0" stroke-width="2" stroke-linecap="round"/><path d="M12 36c2-10 12-16 22-14 8 1 16 6 16 14-1 8-8 14-18 14-12 1-22-4-20-14z" fill="none" stroke="var(--ing-line)" stroke-width="2"/>',
 "pork": '<path d="M16 22h32c2 0 4 4 4 8v6c0 8-6 12-12 12H24c-6 0-12-4-12-12v-6c0-4 2-8 4-8z" fill="#F3C2C2"/><path d="M18 30h28M18 36h28M20 42h22" fill="none" stroke="#FFF6F4" stroke-width="3" stroke-linecap="round"/><path d="M16 22h32c2 0 4 4 4 8v6c0 8-6 12-12 12H24c-6 0-12-4-12-12v-6c0-4 2-8 4-8z" fill="none" stroke="var(--ing-line)" stroke-width="2" stroke-linejoin="round"/>',
 "chicken": '<path d="M20 42c0-14 8-22 16-22 8 0 12 6 14 12 6 1 8 8 4 12-8 2-12-2-16-6-4 8-14 10-18 4z" fill="#F6D7A8"/><path d="M30 26c2 6 2 12 0 16" fill="none" stroke="#E7B56A" stroke-width="2" stroke-linecap="round"/><path d="M20 42c0-14 8-22 16-22 8 0 12 6 14 12 6 1 8 8 4 12-8 2-12-2-16-6-4 8-14 10-18 4z" fill="none" stroke="var(--ing-line)" stroke-width="2" stroke-linejoin="round"/>',
 "ham": '<circle cx="32" cy="34" r="16" fill="#F0A0A0"/><circle cx="32" cy="34" r="7" fill="#F8D4D0"/><path d="M32 18v5" fill="none" stroke="var(--ing-line)" stroke-width="2" stroke-linecap="round"/><circle cx="32" cy="34" r="16" fill="none" stroke="var(--ing-line)" stroke-width="2"/>',
 "shrimp": '<path d="M16 42c8-2 10-12 10-18 0-8 6-14 14-12 6 2 8 8 4 14-6 8-2 14 4 16" fill="none" stroke="#F08A62" stroke-width="6" stroke-linecap="round"/><path d="M18 30c-4 0-7 3-7 3M22 36c-5 1-7 4-7 4M44 24c4-4 8-3 10 0" fill="none" stroke="#F08A62" stroke-width="2" stroke-linecap="round"/><circle cx="46" cy="22" r="2.2" fill="var(--ing-line)"/><path d="M16 42c8-2 10-12 10-18 0-8 6-14 14-12 6 2 8 8 4 14-6 8-2 14 4 16" fill="none" stroke="var(--ing-line)" stroke-width="2" stroke-linecap="round"/>',
 "squid": '<path d="M32 12c10 2 14 12 12 20-2 6-6 8-10 10 0 6-2 12-4 14-2-2-4-8-4-14-4-2-8-4-10-10-2-8 2-18 16-20z" fill="#F4EFE6"/><path d="M26 48c-4 6-8 6-10 4M38 48c4 6 8 6 10 4M32 46v8" fill="none" stroke="#E4D3C4" stroke-width="3" stroke-linecap="round"/><path d="M32 12c10 2 14 12 12 20-2 6-6 8-10 10 0 6-2 12-4 14-2-2-4-8-4-14-4-2-8-4-10-10-2-8 2-18 16-20z" fill="none" stroke="var(--ing-line)" stroke-width="2" stroke-linejoin="round"/>',
 "fishball": '<circle cx="32" cy="34" r="16" fill="#F7F1E6"/><path d="M22 34c4-6 16-6 20 0-4 6-16 6-20 0z" fill="none" stroke="#E3D3BC" stroke-width="2"/><circle cx="32" cy="34" r="16" fill="none" stroke="var(--ing-line)" stroke-width="2"/>',
 "tofu": '<path d="M14 28l18-8 18 8-18 8z" fill="#F7F4EE"/><path d="M14 28v14l18 8V36z" fill="#E7E2D8"/><path d="M50 28v14l-18 8V36z" fill="#F3EFE6"/><path d="M14 28l18-8 18 8-18 8zM14 28v14l18 8V36zM50 28v14l-18 8V36z" fill="none" stroke="var(--ing-line)" stroke-width="2" stroke-linejoin="round"/>',
 "atsuage": '<path d="M14 28l18-8 18 8-18 8z" fill="#E7B15A"/><path d="M14 28v14l18 8V36z" fill="#C9863A"/><path d="M50 28v14l-18 8V36z" fill="#F0C56E"/><path d="M14 28l18-8 18 8-18 8zM14 28v14l18 8V36zM50 28v14l-18 8V36z" fill="none" stroke="var(--ing-line)" stroke-width="2" stroke-linejoin="round"/>',
 "koyadofu": '<rect x="16" y="18" width="32" height="28" rx="4" fill="#F0E2C8"/><g fill="#E4C99A"><circle cx="26" cy="28" r="3"/><circle cx="36" cy="26" r="2.4"/><circle cx="32" cy="36" r="3"/><circle cx="40" cy="36" r="2"/><circle cx="24" cy="38" r="2"/></g><rect x="16" y="18" width="32" height="28" rx="4" fill="none" stroke="var(--ing-line)" stroke-width="2"/>',
 "potato": '<path d="M18 36c2-12 10-18 20-16 8 1 14 8 12 16-2 10-10 16-20 14-10-1-14-6-12-14z" fill="#E2C08A"/><g fill="#C49A62"><circle cx="28" cy="32" r="1.6"/><circle cx="38" cy="36" r="1.4"/><circle cx="34" cy="28" r="1.2"/></g><path d="M18 36c2-12 10-18 20-16 8 1 14 8 12 16-2 10-10 16-20 14-10-1-14-6-12-14z" fill="none" stroke="var(--ing-line)" stroke-width="2"/>',
 "noodle": '<g fill="none" stroke-linecap="round"><path d="M12 24c8 8 10-8 18 0s10-8 18 0" stroke="#F0D78A" stroke-width="4.5"/><path d="M10 34c8 8 12-8 18 0s10-8 18 0 6 2 8 0" stroke="#E7C56A" stroke-width="4.5"/><path d="M14 44c8 6 8-6 16 0s10-6 16 0" stroke="#F0D78A" stroke-width="4.5"/><path d="M12 24c8 8 10-8 18 0s10-8 18 0M10 34c8 8 12-8 18 0s10-8 18 0M14 44c8 6 8-6 16 0s10-6 16 0" stroke="var(--ing-line)" stroke-width="1.5" opacity=".65"/></g>',
}

def ing_icon(key, cls="ing-ico"):
    return f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true">{ING_SVG[key]}</svg>'

# scatter target positions: 18-item organic 3-layer constellation (9 left + 9 right), all labeled below
# (x, y, scale, rot_deg, layer)
# symmetric 12-item layout: inner arc (3) + outer arc (3) on each side
SCATTER_POS = [
    (-65, -53, 1.0, -3, 0),
    (-84, 0, 1.0, -3, 0),
    (-65, 53, 1.0, 3, 0),
    (-112, -58, 1.0, -3, 1),
    (-166, 0, 1.0, -3, 1),
    (-112, 58, 1.0, 3, 1),
    (65, -53, 1.0, 3, 0),
    (84, 0, 1.0, 3, 0),
    (65, 53, 1.0, -3, 0),
    (112, -58, 1.0, 3, 1),
    (166, 0, 1.0, 3, 1),
    (112, 58, 1.0, -3, 1),
]

def scatter_items():
    out = []
    for i, (k, n, d) in enumerate(INGREDIENTS):
        x, y, sc, rot, layer = SCATTER_POS[i]
        side = "l" if x < 0 else "r"
        out.append(
            f'<li class="ing" data-side="{side}" data-layer="{layer}" style="--tx:{x};--ty:{y};--sc:{sc};--rot:{rot}deg;--i:{i}">'
            f'<span class="ing-pic"><img src="{IMG}ingredient/{k}.webp" alt="{n}" width="160" height="160" loading="lazy"></span>'
            f'<span class="ing-txt"><b>{n}</b></span></li>')
    return "\n".join(out)

# ---------- soup switcher fragments ----------
def heat_label(h):
    return ["辛さ0", "ピリ辛", "ちょい辛", "中辛", "大辛"][h]

def soup_tabs(cls="soup-tab"):
    out = []
    for i, s in enumerate(ALL_SOUPS):
        sel = "true" if i == 0 else "false"
        extra = ""
        out.append(f'<button type="button" role="tab" class="{cls}" id="tab-{s["key"]}" aria-selected="{sel}" '
                   f'aria-controls="soup-panel" data-soup="{i}"{extra} style="--soup:{s["tint"]}">'
                   f'<span class="dot" aria-hidden="true"></span>{s["name"]}</button>')
    return "\n".join(out)

KANJI_NUM = "一二三四五六七八九"

def soup_menu_items():
    out = []
    for i, s in enumerate(ALL_SOUPS):
        sel = "true" if i == 0 else "false"
        mark = '<span class="om-mark">人気</span>' if s["badge"] else ""
        heat = "".join('<i class="on"></i>' if k < s["heat"] else "<i></i>" for k in range(4))
        kana = f'<span class="om-kana">{s["kana"]}</span>' if s["kana"] else ""
        side = f'<span class="om-side">{kana}{mark}</span>' if (kana or mark) else ""
        out.append(
            f'<button type="button" role="tab" class="om-item" id="tab-{s["key"]}" aria-selected="{sel}" '
            f'aria-controls="soup-panel" data-soup="{i}">'
            f'<span class="om-no">{KANJI_NUM[i]}</span>'
            f'<span class="om-v"><span class="om-name">{s["name"]}</span>{side}</span>'
            f'<span class="om-heat" aria-label="辛さ{s["heat"]}">{heat}</span></button>')
    return "\n".join(out)

def bowl_frames(n=40):
    out = []
    for i in range(1, n + 1):
        src = f'{IMG}soup/frames/f{i:02d}.webp'
        if i == 1:
            out.append(f'<img class="bowl-f" src="{src}" alt="牛骨スープの一杯（公式製品写真）">')
        else:
            out.append(f'<img class="bowl-f" data-frame-src="{src}" alt="" aria-hidden="true">')
    return "\n".join(out)

def soup_pic_tabs():
    out = []
    for i, s in enumerate(ALL_SOUPS):
        sel = "true" if i == 0 else "false"
        tag = '<span class="sp-tag">人気No.1</span>' if s["badge"] else ""
        out.append(
            f'<button type="button" role="tab" class="sp-tab rv" id="tab-{s["key"]}" aria-selected="{sel}" '
            f'aria-controls="soup-panel" data-soup="{i}" style="--d:{i};--soup:{s["tint"]}">'
            f'{tag}<span class="sp-pic"><img src="{IMG}{s["img"]}" alt="" loading="lazy"></span>'
            f'<span class="sp-nm">{s["name"]}</span></button>')
    return "\n".join(out)

def soup_menu_board():
    out = []
    for i, s in enumerate(ALL_SOUPS):
        mark = '<span class="om-mark">人気</span>' if s["badge"] else ""
        heat = "".join('<i class="on"></i>' if k < s["heat"] else "<i></i>" for k in range(4))
        kana = f'<span class="om-kana">{s["kana"]}</span>' if s["kana"] else ""
        out.append(
            f'<li class="ob-item{" has-mark" if mark else ""}">'
            f'<span class="om-no">{KANJI_NUM[i]}</span>'
            f'<span class="ob-thumb"><img src="{IMG}{s["img"]}" alt="{s["name"]}スープのイメージ" loading="lazy"></span>'
            f'<span class="ob-v"><b class="om-name">{s["name"]}</b>{kana}<span class="ob-desc">{s["desc"]}</span></span>'
            f'<span class="ob-meta"><span class="om-heat" aria-label="辛さ{s["heat"]}">{heat}</span>'
            f'<span class="ob-heat">{heat_label(s["heat"])}</span></span>'
            f'<span class="ob-base">{s["base"]}</span>{mark}</li>')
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
    # lx/ly：ラベルのずらし（px）。dir は r/l/t/b。営業中のみ件数に数える。
    dict(key="kanto", dir="r", lx=-20, ly=-20, name="関東", lon=139.385, lat=35.720, stores=[
        ("駒込本店", "東京都豊島区"), ("大久保店", "東京都新宿区"), ("池袋店", "東京都豊島区"),
        ("中野店", "東京都中野区"), ("新小岩店", "東京都葛飾区"), ("町田店", "東京都町田市"),
        ("イオンモール多摩平の森店", "東京都日野市"), ("越谷レイクタウンアウトレット店", "埼玉県越谷市"),
        ("西川口店", "埼玉県川口市"), ("イオンモール八千代緑が丘店", "千葉県八千代市"),
        ("イオンモール柏店", "千葉県柏市"), ("横浜中華街大通店", "神奈川県横浜市"), ("横浜関内店", "神奈川県横浜市"), ("鎌倉大船店", "神奈川県鎌倉市・準備中")]),
    dict(key="tokai", dir="b", lx=28, ly=-2, name="東海", lon=137.265, lat=35.259, stores=[
        ("名古屋大須店", "愛知県名古屋市")]),
    dict(key="kansai", dir="t", lx=-26, ly=-6, name="関西", lon=135.200, lat=34.947, stores=[
        ("神戸南京町店", "兵庫県神戸市"), ("三宮店", "兵庫県神戸市"), ("三宮高架下店", "兵庫県神戸市"), ("イオンモール和歌山店", "和歌山県和歌山市"),
        ("三宮東口店", "兵庫県神戸市・準備中"), ("大阪店", "大阪府・準備中"), ("心斎橋店", "大阪府・準備中")]),
    dict(key="tohoku", dir="t", lx=0, ly=-4, name="東北", lon=141.013, lat=38.536, stores=[
        ("仙台商店街店", "宮城県仙台市")]),
    dict(key="kyushu", dir="l", lx=112, ly=24, name="九州", lon=130.965, lat=32.839, stores=[
        ("新市街店", "熊本県熊本市"), ("熊本HAB@店", "熊本県熊本市")]),
    dict(key="shikoku", dir="b", lx=52, ly=10, name="四国", lon=133.965, lat=33.772, stores=[
        ("イオンモール徳島店", "徳島県徳島市")]),
]


FULL_ADDR = {
    "駒込本店": "東京都豊島区駒込1-39-2", "大久保店": "東京都新宿区百人町1-10-12", "池袋店": "東京都豊島区西池袋1-29-3",
    "中野店": "東京都中野区中野5-65-10", "新小岩店": "東京都葛飾区東新小岩1-2-1", "町田店": "東京都町田市原町田4-7-18",
    "イオンモール多摩平の森店": "東京都日野市多摩平2-4-1", "越谷レイクタウンアウトレット店": "埼玉県越谷市レイクタウン4-1-12",
    "西川口店": "埼玉県川口市西川口1-24-3", "イオンモール八千代緑が丘店": "千葉県八千代市緑が丘2-1-3",
    "イオンモール柏店": "千葉県柏市豊町2-5-25", "横浜中華街大通店": "神奈川県横浜市中区山下町149",
    "横浜関内店": "神奈川県横浜市中区伊勢佐木町2-67", "名古屋大須店": "愛知県名古屋市中区大須3-27-12",
    "神戸南京町店": "兵庫県神戸市中央区元町通1-2-1", "三宮店": "兵庫県神戸市中央区下山手通2-10-4",
    "三宮高架下店": "兵庫県神戸市中央区北長狭通1-31-5", "イオンモール和歌山店": "和歌山県和歌山市ふじと台23",
    "仙台商店街店": "宮城県仙台市青葉区中央2-6-6", "新市街店": "熊本県熊本市中央区新市街6-14",
    "熊本HAB@店": "熊本県熊本市中央区手取本町5-1", "イオンモール徳島店": "徳島県徳島市南末広町4-1",
}

def _is_prep(addr):
    return "準備中" in addr

def _open_count(stores):
    return sum(1 for _name, addr in stores if not _is_prep(addr))

def _addr_text(addr):
    return addr.replace("・準備中", "").replace("準備中", "").strip("・ ")

def _maps_url(name, addr):
    from urllib.parse import quote
    return "https://www.google.com/maps/search/?api=1&query=" + quote(f"張亮麻辣燙 {name} {FULL_ADDR.get(name, _addr_text(addr))}")

EXT_ICO = '<svg class="ext" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>'

def _store_li(area, name, addr):
    if _is_prep(addr):
        return (f'<li class="is-prep" data-area="{area}"><span class="s-row"><b>{name}</b><span>{area}・{_addr_text(addr)}</span></span>'
                f'<i class="stag">オープン準備中</i></li>')
    return (f'<li data-area="{area}"><a class="s-row" href="{_maps_url(name, addr)}" target="_blank" rel="noopener">'
            f'<b>{name}</b><span>{area}・{_addr_text(addr)}</span><em class="s-map">地図{EXT_ICO}<span class="sr">（Googleマップを新しいタブで開きます）</span></em></a></li>')

def store_list():
    return "".join(_store_li(a["name"], n, addr) for a in STORE_AREAS for n, addr in a["stores"])

def store_chips():
    out = ['<button type="button" data-area="all" aria-pressed="true">すべて</button>']
    for a in STORE_AREAS:
        n = _open_count(a["stores"])
        out.append(f'<button type="button" id="store-{a["key"]}" data-area="{a["name"]}" aria-pressed="false">{a["name"]}<b>{n if n else "準備中"}</b></button>')
    return "".join(out)

AREA_HINT = {"kanto": "池袋・新宿・横浜中華街 ほか", "tokai": "名古屋大須", "kansai": "三宮・神戸南京町・和歌山",
             "tohoku": "仙台商店街", "kyushu": "熊本新市街・HAB@", "shikoku": "イオンモール徳島"}

def area_accordion():
    out = []
    for a in STORE_AREAS:
        n = _open_count(a["stores"])
        em = f'<em>{n}</em>' if n else '<em class="is-prep">準備中</em>'
        lis = "".join(_store_li(a["name"], nm, addr) for nm, addr in a["stores"])
        out.append(f'<li id="store-{a["key"]}" class="area-item"><button type="button" class="area-btn" aria-expanded="false" aria-controls="area-{a["key"]}">'
                   f'<b>{a["name"]}</b><span>{AREA_HINT[a["key"]]}</span>{em}<i class="area-ic" aria-hidden="true"></i></button>'
                   f'<ul class="area-stores slist" id="area-{a["key"]}" hidden>{lis}</ul></li>')
    return "".join(out)

def area_geo_json():
    import json
    return json.dumps([dict(name=a["name"], key=a["key"], lon=a["lon"], lat=a["lat"], n=_open_count(a["stores"])) for a in STORE_AREAS], ensure_ascii=False)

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
    # 件数の多い地域から順に出す。同数は関東から遠い順で、外へ広がる。
    origin = next(a for a in STORE_AREAS if a["key"] == "kanto")
    pin_order = {a["key"]: i for i, a in enumerate(sorted(
        STORE_AREAS,
        key=lambda a: (-_open_count(a["stores"]), (a["lon"] - origin["lon"]) ** 2 + (a["lat"] - origin["lat"]) ** 2),
    ))}
    pins = []
    for a in STORE_AREAS:
        x, y, _, _ = _proj(a["lon"], a["lat"])
        n_open = _open_count(a["stores"])
        prep = n_open == 0
        label = f'{a["name"]} <b>準備中</b>' if prep else f'{a["name"]}<b>{n_open}</b>店'
        lis = []
        for n, addr in a["stores"]:
            tag = '<i class="stag">オープン準備中</i>' if _is_prep(addr) else ""
            lis.append(f'<li><a href="#store-{a["key"]}">{n}{tag}<small>{_addr_text(addr)}</small></a></li>')
        lx, ly = a.get("lx", 0), a.get("ly", 0)
        cls = f'{prefix}-pin is-prep' if prep else f'{prefix}-pin'
        pins.append(
            f'<div class="{cls}" data-dir="{a["dir"]}" style="left:{x/W*100:.2f}%;top:{y/H*100:.2f}%;--lx:{lx}px;--ly:{ly}px;--i:{pin_order[a["key"]]}" data-pin>'
            f'<button type="button" class="{prefix}-pin-btn" aria-expanded="false" aria-controls="pop-{a["key"]}">'
            f'<span class="{prefix}-pin-bowl" aria-hidden="true"></span><span class="{prefix}-pin-label">{label}</span></button>'
            f'<div class="{prefix}-pop" id="pop-{a["key"]}" role="dialog" aria-label="{a["name"]}の店舗"><p class="{prefix}-pop-ttl">{a["name"]}エリア<button type="button" class="{prefix}-pop-x" data-pop-close aria-label="閉じる">×</button></p><ul>{"".join(lis)}</ul></div></div>')
    svg = (f'<svg class="{prefix}-dots" viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="店舗のある主なエリアを示した日本の簡略図">'
           f'<g>{"".join(dots)}</g></svg>')
    return f'<div class="{prefix}" style="aspect-ratio:{W:.0f}/{H:.0f}">{svg}{"".join(pins)}</div>'

# ---------- logo ----------
def logo(cls="logo", src="logo_jp.png"):
    return f'<img class="{cls}" src="{IMG}{src}" alt="張亮麻辣燙 チョウリョウマーラータン" width="252" height="40">'

# ---------- header / footer (structure shared, styled per direction) ----------
NAV = [("menu", "メニュー", "MENU"), ("stores", "店舗情報", "SHOP"), ("about", "張亮について", "ABOUT"),
       ("social", "社会への取り組み", "SOCIAL"), ("news", "お知らせ", "NEWS")]

def header(home="index.html#", about="about.html", en=False, current="", page="index"):
    def cur(k):
        return ' aria-current="page"' if k == current else ""
    def href(k):
        if k == "about":
            return about
        if k == "social":
            return home + "social"
        if k == "menu":
            return "menu.html"
        return home + {"stores": "stores", "news": "news"}[k]
    items = []
    for k, ja, e in NAV:
        sub = f'<span class="nav-en" aria-hidden="true">{e}</span>' if en else ""
        if k == "menu":
            items.append(
                f'<li class="has-dd" data-dd><a href="{href(k)}" class="nav-a"{cur(k)}>{sub}{ja}</a>'
                f'<button type="button" class="dd-btn" aria-expanded="false" aria-controls="dd-menu" aria-label="メニューの項目を開く"></button>'
                f'<ul class="dd" id="dd-menu"><li><a href="menu.html#menu-soup">スープと辛さ</a></li><li><a href="menu.html#zukan">食材図鑑</a></li>'
                f'<li><a href="menu.html#howto">食べ方・価格</a></li><li><a href="menu.html#allergy">アレルギー情報</a></li></ul></li>')
        elif k in ("stores", "social", "news"):
            items.append(f'<li><a href="#" class="nav-a" data-wip>{sub}{ja}</a></li>')
        else:
            items.append(f'<li><a href="{href(k)}" class="nav-a"{cur(k)}>{sub}{ja}</a></li>')
    return f'''<header class="site-header" data-header>
  <div class="hd-in">
    <a class="hd-logo" href="{home.split('#')[0] or 'index.html'}">{logo()}</a>
    <nav class="gnav" id="gnav" aria-label="グローバルナビゲーション">
      <ul class="gnav-list">{"".join(items)}</ul>
      <div class="hd-sub">
        <div class="lang" data-lang>
          <button type="button" class="lang-btn" aria-expanded="false" aria-controls="lang-menu" aria-label="言語を選択（現在：日本語）"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg><span>日本語</span><i aria-hidden="true"></i></button>
          <ul class="lang-menu" id="lang-menu"><li><a lang="ja" aria-current="true">日本語</a></li><li><a lang="en" aria-disabled="true">English<small lang="ja">準備中</small></a></li><li><a lang="zh-CN" href="zh/{page}.html">中文</a></li></ul>
        </div>
        <a class="hd-contact" href="#" data-wip>お問い合わせ</a>
      </div>
    </nav>
    <button class="burger" type="button" aria-expanded="false" aria-controls="gnav" data-menu-toggle><span></span><span></span><span class="sr" data-menu-label>メニューを開く</span></button>
  </div>
</header>'''

SNS = [  # Simple Icons（CC0）
       ("LINE", '<path d="M19.365 9.863c.349 0 .63.285.63.631 0 .345-.281.63-.63.63H17.61v1.125h1.755c.349 0 .63.283.63.63 0 .344-.281.629-.63.629h-2.386c-.345 0-.627-.285-.627-.629V8.108c0-.345.282-.63.63-.63h2.386c.346 0 .627.285.627.63 0 .349-.281.63-.63.63H17.61v1.125h1.755zm-3.855 3.016c0 .27-.174.51-.432.596-.064.021-.133.031-.199.031-.211 0-.391-.09-.51-.25l-2.443-3.317v2.94c0 .344-.279.629-.631.629-.346 0-.626-.285-.626-.629V8.108c0-.27.173-.51.43-.595.06-.023.136-.033.194-.033.195 0 .375.104.495.254l2.462 3.33V8.108c0-.345.282-.63.63-.63.345 0 .63.285.63.63v4.771zm-5.741 0c0 .344-.282.629-.631.629-.345 0-.627-.285-.627-.629V8.108c0-.345.282-.63.63-.63.346 0 .628.285.628.63v4.771zm-2.466.629H4.917c-.345 0-.63-.285-.63-.629V8.108c0-.345.285-.63.63-.63.348 0 .63.285.63.63v4.141h1.756c.348 0 .629.283.629.63 0 .344-.282.629-.629.629M24 10.314C24 4.943 18.615.572 12 .572S0 4.943 0 10.314c0 4.811 4.27 8.842 10.035 9.608.391.082.923.258 1.058.59.12.301.079.766.038 1.08l-.164 1.02c-.045.301-.24 1.186 1.049.645 1.291-.539 6.916-4.078 9.436-6.975C23.176 14.393 24 12.458 24 10.314"/>'),
       ("Instagram", '<path d="M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"/>'),
       ("TikTok", '<path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/>'),
       ("X", '<path d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/>'),
       ("小紅書", '<path d="M22.405 9.879c.002.016.01.02.07.019h.725a.797.797 0 0 0 .78-.972.794.794 0 0 0-.884-.618.795.795 0 0 0-.692.794c0 .101-.002.666.001.777zm-11.509 4.808c-.203.001-1.353.004-1.685.003a2.528 2.528 0 0 1-.766-.126.025.025 0 0 0-.03.014L7.7 16.127a.025.025 0 0 0 .01.032c.111.06.336.124.495.124.66.01 1.32.002 1.981 0 .01 0 .02-.006.023-.015l.712-1.545a.025.025 0 0 0-.024-.036zM.477 9.91c-.071 0-.076.002-.076.01a.834.834 0 0 0-.01.08c-.027.397-.038.495-.234 3.06-.012.24-.034.389-.135.607-.026.057-.033.042.003.112.046.092.681 1.523.787 1.74.008.015.011.02.017.02.008 0 .033-.026.047-.044.147-.187.268-.391.371-.606.306-.635.44-1.325.486-1.706.014-.11.021-.22.03-.33l.204-2.616.022-.293c.003-.029 0-.033-.03-.034zm7.203 3.757a1.427 1.427 0 0 1-.135-.607c-.004-.084-.031-.39-.235-3.06a.443.443 0 0 0-.01-.082c-.004-.011-.052-.008-.076-.008h-1.48c-.03.001-.034.005-.03.034l.021.293c.076.982.153 1.964.233 2.946.05.4.186 1.085.487 1.706.103.215.223.419.37.606.015.018.037.051.048.049.02-.003.742-1.642.804-1.765.036-.07.03-.055.003-.112zm3.861-.913h-.872a.126.126 0 0 1-.116-.178l1.178-2.625a.025.025 0 0 0-.023-.035l-1.318-.003a.148.148 0 0 1-.135-.21l.876-1.954a.025.025 0 0 0-.023-.035h-1.56c-.01 0-.02.006-.024.015l-.926 2.068c-.085.169-.314.634-.399.938a.534.534 0 0 0-.02.191.46.46 0 0 0 .23.378.981.981 0 0 0 .46.119h.59c.041 0-.688 1.482-.834 1.972a.53.53 0 0 0-.023.172.465.465 0 0 0 .23.398c.15.092.342.12.475.12l1.66-.001c.01 0 .02-.006.023-.015l.575-1.28a.025.025 0 0 0-.024-.035zm-6.93-4.937H3.1a.032.032 0 0 0-.034.033c0 1.048-.01 2.795-.01 6.829 0 .288-.269.262-.28.262h-.74c-.04.001-.044.004-.04.047.001.037.465 1.064.555 1.263.01.02.03.033.051.033.157.003.767.009.938-.014.153-.02.3-.06.438-.132.3-.156.49-.419.595-.765.052-.172.075-.353.075-.533.002-2.33 0-4.66-.007-6.991a.032.032 0 0 0-.032-.032zm11.784 6.896c0-.014-.01-.021-.024-.022h-1.465c-.048-.001-.049-.002-.05-.049v-4.66c0-.072-.005-.07.07-.07h.863c.08 0 .075.004.075-.074V8.393c0-.082.006-.076-.08-.076h-3.5c-.064 0-.075-.006-.075.073v1.445c0 .083-.006.077.08.077h.854c.075 0 .07-.004.07.07v4.624c0 .095.008.084-.085.084-.37 0-1.11-.002-1.304 0-.048.001-.06.03-.06.03l-.697 1.519s-.014.025-.008.036c.006.01.013.008.058.008 1.748.003 3.495.002 5.243.002.03-.001.034-.006.035-.033v-1.539zm4.177-3.43c0 .013-.007.023-.02.024-.346.006-.692.004-1.037.004-.014-.002-.022-.01-.022-.024-.005-.434-.007-.869-.01-1.303 0-.072-.006-.071.07-.07l.733-.003c.041 0 .081.002.12.015.093.025.16.107.165.204.006.431.002 1.153.001 1.153zm2.67.244a1.953 1.953 0 0 0-.883-.222h-.18c-.04-.001-.04-.003-.042-.04V10.21c0-.132-.007-.263-.025-.394a1.823 1.823 0 0 0-.153-.53 1.533 1.533 0 0 0-.677-.71 2.167 2.167 0 0 0-1-.258c-.153-.003-.567 0-.72 0-.07 0-.068.004-.068-.065V7.76c0-.031-.01-.041-.046-.039H17.93s-.016 0-.023.007c-.006.006-.008.012-.008.023v.546c-.008.036-.057.015-.082.022h-.95c-.022.002-.028.008-.03.032v1.481c0 .09-.004.082.082.082h.913c.082 0 .072.128.072.128V11.19s.003.117-.06.117h-1.482c-.068 0-.06.082-.06.082v1.445s-.01.068.064.068h1.457c.082 0 .076-.006.076.079v3.225c0 .088-.007.081.082.081h1.43c.09 0 .082.007.082-.08v-3.27c0-.029.006-.035.033-.035l2.323-.003c.098 0 .191.02.28.061a.46.46 0 0 1 .274.407c.008.395.003.79.003 1.185 0 .259-.107.367-.33.367h-1.218c-.023.002-.029.008-.028.033.184.437.374.871.57 1.303a.045.045 0 0 0 .04.026c.17.005.34.002.51.003.15-.002.517.004.666-.01a2.03 2.03 0 0 0 .408-.075c.59-.18.975-.698.976-1.313v-1.981c0-.128-.01-.254-.034-.38 0 .078-.029-.641-.724-.998z"/>')]

def sns_links(cls="sns", line=None):
    entries = []
    for name, icon in SNS:
        url = line if name == "LINE" and line else SNS_URL[name]
        local = name == "LINE" and line
        target = '' if local else ' target="_blank" rel="noopener"'
        label = 'LINEのご案内' if local else f'{name}（新しいタブで開きます）'
        entries.append(f'<li><a href="{url}"{target} aria-label="{label}">'
                       f'<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true">{icon}</svg></a></li>')
    return f'<ul class="{cls}">' + "".join(entries) + '</ul>'

SNS_URL = {
    "LINE": "https://line.me/R/ti/p/@861lxaig",
    "Instagram": "https://www.instagram.com/zhangliang.japan",
    "TikTok": "https://www.tiktok.com/@zhangliang_japan",
    "X": "https://x.com/zhangliangjapan?s=11",
    "小紅書": "https://www.xiaohongshu.com/user/profile/67ca5348000000000a03c96b",
}
LINE_URL = SNS_URL["LINE"]

def footer(home="index.html#", about="about.html", demo=False):
    return f'''<footer class="site-footer">
  <div class="ft-in">
    <div class="ft-brand">{logo("logo ft-logo")}<p class="ft-catch">自分だけの一杯を、あたたかく。</p>{sns_links()}</div>
    <nav class="ft-nav" aria-label="フッターナビゲーション"><ul>
      <li><a href="menu.html">メニュー</a></li><li><a href="#" data-wip>店舗情報</a></li><li><a href="{about}">張亮について</a></li>
      <li><a href="#" data-wip>社会への取り組み</a></li><li><a href="#" data-wip>お知らせ</a></li><li><a href="#" data-wip>お問い合わせ</a></li></ul>
      <ul class="ft-legal"><li><a href="#" data-wip>プライバシーポリシー</a></li><li><a href="#" data-wip>サイトのご利用について</a></li></ul>
    </nav>
  </div>
  <div class="ft-bottom"><p>運営会社：張亮株式会社</p><p>© ZHANGLIANG MALATANG JAPAN</p></div>
  <p class="ft-demo">本ページはデザイン確認用のデモです。写真・動画は公式サイト公開素材とブランドブック掲載写真の仮置きです。ブランド全体の数値はブランドブック（2025年版）の記載値、日本の店舗情報・価格・連絡先はデモ用の仮表記です。</p>
</footer>'''

NEWS = [
    ("2026.11.12", "新店", "名古屋大須店 リニューアルオープンのお知らせ", "clean/real-store-event.jpg"),
    ("2026.11.01", "商品", "「秋の香り麻辣拌」が加わりました", "photo/news-banmen.jpg"),
    ("2026.10.20", "メディア", "張亮麻辣燙が、日本のテレビ番組で紹介されました", "brandbook/tv-nagoya-osu.jpg"),
]
NEWS_NOTE = "※お知らせの日付・内容はデモ用の仮掲載です（客先確認中）。"

def news_cards(cls="news-card"):
    return "\n".join(
        f'<li class="rv" style="--d:{i}"><article class="{cls}"><span class="nc-img"><img src="{IMG}{img}" alt="" loading="lazy"></span>'
        f'<span class="nc-meta"><time datetime="{d.replace(".", "-")}">{d}</time><span class="nc-cat">{c}</span></span><span class="nc-ttl">{t}</span></article></li>'
        for i, (d, c, t, img) in enumerate(NEWS))

INSTA = [
    "photo/sns-1.jpg", "photo/sns-2.jpg", "photo/sns-3.jpg", "photo/sns-4.jpg", "photo/sns-5.jpg", "photo/sns-6.jpg",
    "photo/step-pick.jpg", "photo/step-soup.jpg", "clean/real-kitchen.jpg", "clean/real-store-event.jpg",
    "clean/real-expo.jpg", "official/real-handbowl.jpg", "ingredients-market.jpg", "brandbook/store-tokyo.jpg",
]

# ---------- メニュー・食べ方 page data ----------
def soup_menu_rows():
    out = []
    for i, s in enumerate(ALL_SOUPS):
        kotsu = ""
        heat_dots = '<span class="heat">' + '<i class="on"></i>' * s["heat"] + '<i></i>' * (4 - s["heat"]) + "</span>"
        out.append(
            f'<li class="mr-row rv" style="--d:{i%4};--tc:{s["tint"]}">'
            f'<span class="mr-thumb"><img src="{IMG}{s["img"]}" alt="{s["name"]}スープのイメージ" loading="lazy"></span>'
            f'<span class="mr-body"><span class="mr-top"><b class="mr-name">{s["name"]}</b><i class="mr-kana">{s["kana"]}</i>'
            f'{kotsu}</span>'
            f'<span class="mr-meta"><span class="mr-m"><small>辛さ</small>{heat_dots}{heat_label(s["heat"])}</span>'
            f'<span class="mr-m"><small>ベース</small>{s["base"]}</span>'
            f'<span class="mr-m"><small>おすすめ</small>{s["who"]}</span></span></span></li>')
    return "\n".join(out)

def soup_photo_menu():
    out = []
    for i, s in enumerate(ALL_SOUPS):
        tag = f'<span class="pm-tag">{s["badge"]}</span>' if s["badge"] else ""
        heat = '<span class="heat">' + '<i class="on"></i>' * s["heat"] + '<i></i>' * (4 - s["heat"]) + "</span>"
        kana = f'<small>{s["kana"]}</small>' if s["kana"] else ""
        out.append(
            f'<li class="pm-item rv" style="--d:{i % 4};--tc:{s["tint"]}">'
            f'<div class="pm-pic"><span class="pm-no">{i + 1:02d}</span>{tag}<img src="{IMG}{s["img"]}" alt="{s["name"]}のイメージ" loading="lazy"></div>'
            f'<h3 class="pm-name">{s["name"]}{kana}</h3><p class="pm-desc">{s["desc"]}</p>'
            f'<dl class="pm-meta"><div><dt>辛さ</dt><dd>{heat}{heat_label(s["heat"])}</dd></div><div><dt>ベース</dt><dd>{s["base"]}</dd></div></dl></li>')
    out.append('<li class="pm-item pm-more rv" style="--d:3"><a href="#zukan"><b>100<small>+</small></b><span>8カテゴリーの具材から、<br>好きなものを好きなだけ。</span><em>食材図鑑を見る</em></a></li>')
    return "\n".join(out)

def heat_steps_html():
    return "\n".join(
        f'<li><b>{lv}</b><span class="heat hst-heat" aria-hidden="true">{"<i class=on></i>"*lv}{"<i></i>"*(4-lv)}</span><span class="hst-name">{name}</span><span class="hst-d">{d}</span></li>'
        for lv, name, d in HEAT_SCALE)

HEAT_SCALE = [
    (0, "辛さ0", "辛くない。お子さまや辛いものが苦手な方に。"),
    (1, "ピリ辛", "ほんのり刺激。初チャレンジにちょうどいい。"),
    (2, "ちょい辛", "辛さを感じつつ、旨味が前に出る。"),
    (3, "中辛", "しっかり麻辣。本場の香りを楽しみたい方に。"),
    (4, "大辛", "ガツンと来る本場派へ。"),
]

def heat_scale_html():
    return "\n".join(
        f'<li class="hs-row rv" style="--d:{i}"><span class="hs-dots"><span class="heat">{ "<i class=on></i>"*lv }{ "<i></i>"*(4-lv) }</span><b>{name}</b></span><span>{d}</span></li>'
        for i, (lv, name, d) in enumerate(HEAT_SCALE))

MILD_COMBO = "辛さが苦手なら「トマト」か「きのこ」× 辛さ0がおすすめ。しびれが気になる方は、注文時にスタッフへご相談ください。"

ING_ZUKAN = [
    ("野菜", [
        ("chingen", "チンゲン菜", "シャキッと青く、スープに映える定番。"),
        ("hakusai", "白菜", "煮ると甘くしんなり、味をよく含む。"),
        ("lettuce", "レタス", "くたくたに煮ても、甘みが残る葉。"),
        ("moyashi", "もやし", "軽い食感で、かさ増しにも便利。"),
        ("renkon", "れんこん", "煮てもシャキシャキ、穴に味がからむ。"),
        ("broccoli", "ブロッコリー", "緑がきれいな、具だくさんの彩り。"),
        ("pakuchi", "パクチー", "香り立つ、麻辣燙の定番薬味野菜。"),
        ("horenso", "ほうれん草", "とろりとやわらかく、スープと好相性。"),
        ("kushinsai", "空心菜", "シャキシャキ食感が楽しい中華青菜。"),
        ("corn", "とうもろこし", "辛さの中でほっとする自然な甘み。"),
        ("kinoko", "きのこ", "しめじなど、うま味の土台になる定番。"),
        ("enoki", "えのき", "スープをたっぷり絡める細身のきのこ。"),
        ("shiitake", "しいたけ", "噛むほどに旨味が広がる肉厚きのこ。"),
        ("eringi", "エリンギ", "プリッとした歯ごたえがクセになる。"),
        ("kikurage", "きくらげ", "コリコリ食感が、一杯のアクセント。"),
        ("shirokikurage", "白きくらげ", "ぷるぷる食感が人気のヘルシー食材。"),
    ]),
    ("肉類", [
        ("beef", "牛肉スライス", "牛骨スープと合う、やわらかな薄切り。"),
        ("lamb", "羊肉スライス", "麻辣燙の定番。香り立つ薄切り肉。"),
        ("pork", "豚バラ", "脂の甘みが、熱いスープに溶ける。"),
        ("chicken", "鶏肉", "あっさり食べたいときのたんぱく。"),
        ("spam", "ランチョンミート", "塩気と旨味がスープに溶け出す定番。"),
        ("senmai", "センマイ", "コリコリ食感が本場派に大人気。"),
        ("kamochi", "鴨血（ヤーシュエ）", "ぷるんと滑らかな本場麻辣燙の名物。"),
        ("horumon", "豚ホルモン", "コクのある旨味が辛いスープに合う。"),
        ("kamocho", "鴨腸（ヤーチャン）", "さっと火を通して楽しむコリコリ食感。"),
        ("bacon", "ベーコン", "燻製の香りが一杯にコクをプラス。"),
        ("sausage", "チーズソーセージ", "パリッと弾ける、チーズ入りの人気具材。"),
        ("ham", "ハム", "お子さまにもなじみやすい塩味。"),
    ]),
    ("海鮮・団子", [
        ("gyoshibao", "魚卵入り団子", "プチプチ弾ける食感が大人気の名物。"),
        ("cheesetok", "チーズトッポギ", "もちもち生地からとろけるチーズ。"),
        ("fukubukuro", "魚卵入り巾着", "スープを吸ったお揚げにプチプチ食感。"),
        ("ebitsumire", "えびつみれ", "ぷりぷりの海老の旨味がぎゅっと凝縮。"),
        ("shrimp", "えび", "火を通すと、甘みがぎゅっと香る。"),
        ("squid", "イカ", "ぷりっと弾む、噛みごたえのある食感。"),
        ("hotate", "ほたて", "海の旨味がスープに広がる贅沢具材。"),
        ("kanikama", "カニカマ", "ほろっとほどけてスープによく絡む。"),
        ("dango", "肉団子", "ひとつ入れると、満足感がぐっと増す。"),
        ("fishball", "フィッシュボール", "ふわっと弾む、スープによく合う一品。"),
        ("uzura", "うずらの卵", "ひと口サイズで食べやすい定番具材。"),
        ("tako", "タコさんウインナー", "お子さまにも人気の、ちいさな楽しみ。"),
    ]),
    ("豆製品", [
        ("xianglin", "揚げ湯葉ロール", "3秒くぐらせるだけでスープが染みわたる。"),
        ("yuba", "湯葉", "スープを含んで、もちっとした食感。"),
        ("hoshidofu", "干し豆腐", "しっかり歯ごたえで食べ応え抜群。"),
        ("fuchiku", "棒湯葉（フージュー）", "もちっと弾力のある本場の湯葉。"),
        ("tofu", "豆腐", "熱々をすくって、ふうふう食べる。"),
        ("atsuage", "厚揚げ", "外はふんわり、中はじゅわっと。"),
        ("koyadofu", "凍り豆腐", "スープを吸って、味がしっかり染みる。"),
        ("gyodofu", "魚豆腐", "ふんわり弾む、海鮮風味の人気豆腐。"),
    ]),
    ("麺・その他", [
        ("itaharusame", "板春雨", "もちもち極太。麻辣燙いちばん人気の麺。"),
        ("bunmoja", "ぶんもじゃ", "SNSで話題のもちぷる極太春雨。"),
        ("harusame", "春雨", "つるっと太く、スープをよくまとう。"),
        ("cornnoodle", "とうもろこし麺", "つるっと喉ごしがよく、ほのかに甘い。"),
        ("tosakumen", "刀削麺", "不揃いな幅がスープをしっかり持ち上げる。"),
        ("noodle", "中華麺", "汁なしの麻辣拌にもよくからむ。"),
        ("youtiao", "揚げパン（油条）", "スープに浸すとじゅわっと旨味が広がる。"),
        ("potato", "じゃがいも", "ほっくり甘く、食べごたえのある一品。"),
    ]),
]

def zukan_items():
    out = []
    for cat, items in ING_ZUKAN:
        lis = "".join(
            f'<li class="zk-card{" zk-extra" if i >= 6 else ""} rv" style="--d:{i%4}">'
            f'<span class="zk-ico zk-ph"><img src="{IMG}ingredient/{key}.webp" alt="" width="180" height="180" loading="lazy"></span>'
            f'<b>{name}</b><small>{desc}</small></li>'
            for i, (key, name, desc) in enumerate(items))
        more = '<button type="button" class="zk-more" aria-expanded="false">もっと見る</button>' if len(items) > 6 else ""
        out.append(f'<div class="zk-group" data-cat="{cat}"><h3>{cat}</h3><ul class="zk-grid">{lis}</ul>{more}</div>')
    return "\n".join(out)

ALLERGEN = [
    ("麻辣", "-", "○", "-", "○", "-", "-", "-"),
    ("濃厚トマト", "○", "-", "-", "-", "-", "-", "-"),
    ("姫松茸きのこ", "-", "○", "-", "-", "-", "-", "-"),
    ("トムヤムクン", "-", "○", "-", "-", "○", "○", "-"),
    ("酸辣金湯", "○", "-", "○", "-", "○", "-", "-"),
    ("麻辣香鍋", "○", "-", "-", "-", "○", "-", "-"),
]

def allergen_rows():
    out = []
    for row in ALLERGEN:
        tds = "".join(f"<td>{v}</td>" for v in row[1:])
        out.append(f"<tr><th scope=\"row\">{row[0]}</th>{tds}</tr>")
    return "\n".join(out)

AL_PREVIEW = {  # 小麦 そば 卵 乳 落花生 えび かに くるみ（モック値）
    "麻辣": "●---●---", "濃厚トマト": "●-●●----", "姫松茸きのこ": "●-------", "トムヤムクン": "●--●-●●-",
    "酸辣金湯": "●-●-----", "麻辣香鍋": "●---●●--", "秋の香り麻辣拌": "●---●---",
}

def allergen_preview_rows():
    out = []
    for soup in ALL_SOUPS:
        v = AL_PREVIEW.get(soup["name"], "--------")
        cells = "".join(f'<td>{"●" if c == "●" else "-"}</td>' for c in v)
        out.append(f'<tr><th scope="row">{soup["name"]}</th>{cells}</tr>')
    return "".join(out)

def insta_grid(cls="insta"):
    items = "".join(
        f'<li><a href="{SNS_URL["Instagram"]}" target="_blank" rel="noopener" aria-label="Instagramで見る（新しいタブで開きます）"><img src="{IMG}{f}" alt=""></a></li>' for f in INSTA)
    return f'<div class="marquee"><ul class="{cls}">{items}{items}</ul></div>'

SOCIAL = [
    ("play", "子どもたちの遊び場", "Playground Project", "中国の5つの省に、11か所の運動場を寄贈。5万枚以上の床タイルを敷き、子どもたちが安心して遊べる場所に。", "brandbook/csr-playground-2.jpg"),
    ("study", "学びたい気持ちを、応援", "Education Support", "創業の地・黒龍江省の奨学支援活動に協力し、経済的な事情を抱える学生の進学を応援しています。", "brandbook/csr-school.jpg"),
    ("people", "街で働く人に、ひと休み", "Everyday Kindness", "お店を拠点に、清掃スタッフや配達員など屋外で働く方へ、救急セットや飲み水を無料でお渡ししています。", "brandbook/csr-outdoor-worker.jpg"),
]
SOCIAL_NOTE = "※中国でのブランドの取り組み事例です（ブランドブックより）。日本での実施内容は客先確認中。"

HISTORY = [
    ("2008", "ハルビンで創業", "中国・ハルビンで、張亮麻辣燙の1号店がオープン。"),
    ("2016", "海外1号店を東京に", "海外ではじめてのお店を、東京にひらく。"),
    ("2024", "世界6,000店舗へ", "世界の店舗数が6,000店を超える。"),
    ("2025", "日本にも海外拠点", "タイ・シンガポール・アメリカ・日本に海外オフィスを開設。ブランドデザインも一新。"),
]
HISTORY_NOTE = "※ブランドブック（2025年版）の年表より抜粋。日本国内の沿革は客先確認中です。"
HISTORY_B = [("soup", "brandbook/ms-2008-bowl.jpg"), ("plane", "brandbook/store-tokyo.jpg"), ("globe", "round2/spread2.jpg"), ("map-pin", "brandbook/store-kobe.jpg")]
HISTORY_ALT = ["2008年当時の麻辣燙（ブランドブック掲載写真）", "東京の店舗（ブランドブック掲載写真）", "世界に広がる店舗網のイメージ（ブランドブック掲載）", "神戸の店舗（ブランドブック掲載写真）"]

LUCIDE = {
    "soup": '<path d="M12 21a9 9 0 0 0 9-9H3a9 9 0 0 0 9 9Z"/><path d="M7 21h10"/><path d="M19.5 12 22 6"/><path d="M16.25 3c.27.1.8.53.75 1.36-.06.83-.93 1.2-1 2.02-.05.78.34 1.24.73 1.62"/><path d="M11.25 3c.27.1.8.53.74 1.36-.05.83-.93 1.2-.98 2.02-.06.78.33 1.24.72 1.62"/><path d="M6.25 3c.27.1.8.53.75 1.36-.06.83-.93 1.2-1 2.02-.05.78.34 1.24.74 1.62"/>',
    "plane": '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
    "map": '<path d="M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z"/><path d="M15 5.764v15"/><path d="M9 3.236v15"/>',
    "heart": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
    "store": '<path d="m2 7 4.41-4.41A2 2 0 0 1 7.83 2h8.34a2 2 0 0 1 1.42.59L22 7"/><path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/><path d="M15 22v-4a2 2 0 0 0-2-2h-2a2 2 0 0 0-2 2v4"/><path d="M2 7h20"/><path d="M22 7v3a2 2 0 0 1-2 2a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 16 12a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 12 12a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 8 12a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 4 12a2 2 0 0 1-2-2V7"/>',
    "map-pin": '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
    "carrot": '<path d="M2.27 21.7s9.87-3.5 12.73-6.36a4.5 4.5 0 0 0-6.36-6.37C5.77 11.84 2.27 21.7 2.27 21.7zM8.64 14l-2.05-2.04M15.34 15l-2.46-2.46"/><path d="M22 9s-1.33-2-3.5-2C16.86 7 15 9 15 9s1.33 2 3.5 2S22 9 22 9z"/><path d="M15 2s-2 1.33-2 3.5S15 9 15 9s2-1.84 2-3.5C17 3.33 15 2 15 2z"/>',
}

def lucide(name):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{LUCIDE[name]}</svg>'

COMPANY = [("会社名", "張亮株式会社"), ("所在地", "〒170-0003 東京都豊島区駒込1-39-2-301"), ("代表者", "代表取締役　副島 春美"),
           ("事業内容", "中華料理店「張亮麻辣燙」の運営（直営店舗を中心に展開）"),
           ("ブランド本部", "張亮麻辣燙（中国・上海／ハルビン）　2008年創業"),
           ("ブランド公式サイト", '<a href="https://www.zlmlt.com" target="_blank" rel="noopener">www.zlmlt.com<span class="sr">（新しいタブで開きます）</span></a>')]

def company_rows():
    return "".join(f"<tr><th scope=\"row\">{a}</th><td>{b}</td></tr>" for a, b in COMPANY)

# ---------- shared CSS: mechanics only; look comes from each direction ----------
SHARED_CSS = r"""
/* ===== motion tokens — 全站一套动效语言。B/C 在各自 :root 覆盖时长与弹性 =====
   ease-out    出现・展开・跟手（快起慢停）     ease-in   离场・收起（干脆退出）
   ease-in-out 位置/颜色在两态间往返            ease-spring 小物件的轻微回弹（C 版无回弹）
   dur-1 按下・颜色   dur-2 悬停・标签・下拉   dur-3 面板・抽屉・换内容   dur-4 入场・图片交叉淡化 */
:root{
  --ease-out:cubic-bezier(.22,1,.36,1);--ease-in:cubic-bezier(.55,0,.75,.2);--ease-in-out:cubic-bezier(.65,0,.35,1);
  --ease-spring:cubic-bezier(.34,1.45,.64,1);
  --dur-1:120ms;--dur-2:200ms;--dur-3:320ms;--dur-4:560ms;--dur-count:1100ms;
  --stagger:60ms;--rv-y:16px;
  color-scheme:only light;
}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:auto;scroll-padding-top:88px;scrollbar-gutter:stable}
@media(max-width:820px){html{scrollbar-gutter:auto}}
@view-transition{navigation:auto}
::view-transition-old(root),::view-transition-new(root){animation-duration:var(--dur-3);animation-timing-function:var(--ease-out)}
.site-header{view-transition-name:site-header}
.wip-toast{position:fixed;left:50%;top:50%;z-index:300;transform:translate(-50%,-50%) scale(.94);min-width:min(320px,calc(100vw - 48px));padding:28px 36px;border-radius:20px;background:rgba(30,24,20,.94);color:#fff;font-size:17px;font-weight:500;line-height:1.6;letter-spacing:.06em;text-align:center;box-shadow:0 24px 60px -20px rgba(0,0,0,.5);opacity:0;pointer-events:none;transition:opacity .25s ease,transform .25s ease}
.wip-toast::before{content:"";display:block;width:36px;height:36px;margin:0 auto 12px;border-radius:50%;border:2px solid rgba(255,255,255,.85);background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='2' stroke-linecap='round'%3E%3Cpath d='M12 7v6'/%3E%3Ccircle cx='12' cy='17' r='.6' fill='white'/%3E%3C/svg%3E") center/22px no-repeat}
.wip-toast.is-on{opacity:1;transform:translate(-50%,-50%) scale(1)}
::view-transition-group(site-header){animation-duration:0s}
body{margin:0;-webkit-font-smoothing:antialiased;overflow-x:hidden}
img{max-width:100%;display:block}
a{color:inherit}
button{font:inherit;color:inherit;cursor:pointer}
ul,ol{list-style:none;margin:0;padding:0}
h1,h2,h3,h4,p,figure,dl,dd{margin:0}
.sr,.sr-only{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
:focus-visible{outline:3px solid var(--focus,#E8481C);outline-offset:3px;animation:focus-in var(--dur-2) var(--ease-out)}
@keyframes focus-in{from{outline-offset:7px;outline-color:transparent}}
/* hover feedback on plain links (component rules with their own transition win) */
.nav-a,.dd a,.lang-menu a,.lang-btn,.hd-contact,.ft-nav a,.sns a,.map-pop ul a,.crumb a,.geo,.chips button,.zk-pill{transition:color var(--dur-1) var(--ease-out),background-color var(--dur-1) var(--ease-out),border-color var(--dur-1) var(--ease-out),box-shadow var(--dur-1) var(--ease-out),opacity var(--dur-1) var(--ease-out)}
/* the grey tap flash is replaced by each direction's own :active state */
.btn,.hd-contact,.quick a,.spbar a,.sp-tab,.om-item,.chips button,.zk-pill,.burger,.lang-btn,.sns a{-webkit-tap-highlight-color:transparent}
/* header mechanics */
.site-header{position:sticky;top:0;z-index:50;transition:background-color var(--dur-3) var(--ease-out),box-shadow var(--dur-3) var(--ease-out),border-color var(--dur-3) var(--ease-out)}
html.is-away .spbar{transform:translateY(calc(100% + 24px));opacity:0;pointer-events:none;visibility:hidden;transition:transform var(--dur-2) var(--ease-in),opacity var(--dur-2) var(--ease-in),visibility 0s linear var(--dur-2)}
.hd-in{display:flex;align-items:center;gap:24px}
.hd-logo{flex:none;display:flex}
.hd-logo .logo{height:30px;width:auto}
.gnav{display:flex;align-items:center;gap:24px;margin-left:auto}
@media (min-width:1130px){
  .hd-in{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:center;gap:16px}
  .hd-logo{justify-self:start}
  .gnav{display:contents;margin:0}
  .gnav-list{justify-self:center}
  .hd-sub{justify-self:end}
}
.gnav-list{display:flex;gap:var(--space-4)}
.gnav-list>li{position:relative;display:flex;align-items:center}
.nav-a{display:flex;flex-direction:column;align-items:center;white-space:nowrap;text-decoration:none;padding:8px 16px;line-height:1.2}
.dd-btn{display:none}
.dd{position:absolute;top:100%;left:50%;transform:translate(-50%,-4px) scale(.98);transform-origin:50% 0;min-width:180px;padding:8px;opacity:0;visibility:hidden;
  transition:opacity var(--dur-2) var(--ease-in) 80ms,transform var(--dur-2) var(--ease-in) 80ms,visibility 0s linear calc(var(--dur-2) + 80ms)}
.has-dd:hover .dd,.has-dd:focus-within .dd{opacity:1;visibility:visible;transform:translate(-50%,0);
  transition:opacity var(--dur-2) var(--ease-out),transform var(--dur-3) var(--ease-out),visibility 0s}
.dd a{display:block;padding:8px 16px;white-space:nowrap;text-decoration:none;border-radius:8px}
.hd-sub{display:flex;align-items:center;gap:16px}
.lang{position:relative;font-size:var(--fs-13);letter-spacing:var(--ls-13);line-height:var(--lh-13)}
.lang-btn{display:flex;align-items:center;gap:8px;min-height:44px;padding:0 8px;border:0;background:none;font:inherit;color:inherit;cursor:pointer;white-space:nowrap}
.lang-btn svg{width:16px;height:16px;flex:none}
.lang-btn i{width:6px;height:6px;margin:-3px 0 0 2px;border-right:1.5px solid currentColor;border-bottom:1.5px solid currentColor;transform:rotate(45deg);transition:transform var(--dur-2) var(--ease-out)}
.lang.open .lang-btn i{transform:translateY(3px) rotate(-135deg)}
.lang-menu{position:absolute;top:100%;right:0;min-width:160px;padding:8px;opacity:0;visibility:hidden;transform:translateY(-4px) scale(.97);transform-origin:100% 0;z-index:5;
  transition:opacity var(--dur-1) var(--ease-in),transform var(--dur-1) var(--ease-in),visibility 0s linear var(--dur-1)}
.lang.open .lang-menu{opacity:1;visibility:visible;transform:none;transition:opacity var(--dur-2) var(--ease-out),transform var(--dur-3) var(--ease-out),visibility 0s}
.lang-menu a{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:44px;padding:0 16px;text-decoration:none;white-space:nowrap}
.lang-menu a[aria-current]{font-weight:500}
.lang-menu a[aria-current]::after{content:"";width:8px;height:4px;border-left:1.5px solid currentColor;border-bottom:1.5px solid currentColor;transform:translateY(-2px) rotate(-45deg)}
.hd-contact{white-space:nowrap;text-decoration:none}
.burger{display:none;position:relative;width:44px;height:44px;border:0;background:none;margin-left:auto}
.burger span:not(.sr){position:absolute;left:11px;right:11px;top:21px;height:2px;background:currentColor;border-radius:2px;transition:transform var(--dur-3) var(--ease-out)}
.burger span:nth-child(1){transform:translateY(-4px)}.burger span:nth-child(2){transform:translateY(4px)}
.menu-open .burger span:nth-child(1){transform:rotate(45deg)}
.menu-open .burger span:nth-child(2){transform:rotate(-45deg)}
@media (width < 1130px){
  .burger{display:block}
  .gnav{position:fixed;inset:var(--hd-h,64px) 0 0 0;width:100%;min-width:0;flex-direction:column;align-items:stretch;gap:0;padding:16px 24px 48px;overflow:auto;pointer-events:none;
    opacity:0;visibility:hidden;transform:translateY(-8px);margin:0;
    transition:opacity var(--dur-2) var(--ease-in),transform var(--dur-2) var(--ease-in),visibility 0s linear var(--dur-2)}
  .menu-open .gnav{opacity:1;visibility:visible;transform:none;pointer-events:auto;transition:opacity var(--dur-3) var(--ease-out),transform var(--dur-3) var(--ease-out),visibility 0s}
  .gnav-list>li,.hd-sub{opacity:0;transform:translateY(-6px);transition:opacity var(--dur-1) var(--ease-in),transform var(--dur-1) var(--ease-in)}
  .menu-open .gnav-list>li,.menu-open .hd-sub{opacity:1;transform:none;transition:opacity var(--dur-3) var(--ease-out),transform var(--dur-3) var(--ease-out);transition-delay:calc(var(--i,0) * 30ms + 40ms)}
  .gnav-list>li:nth-child(2){--i:1}.gnav-list>li:nth-child(3){--i:2}.gnav-list>li:nth-child(4){--i:3}.gnav-list>li:nth-child(5){--i:4}.hd-sub{--i:5}
  .menu-open{overflow:hidden}
  .menu-open .site-header{z-index:90}
  .menu-open .gnav-list>li:focus-within{opacity:1;transform:none;transition:none}
  .gnav-list{flex-direction:column;gap:0}
  .gnav-list>li{flex-wrap:wrap;border-bottom:1px solid var(--line,rgba(0,0,0,.1))}
  .nav-a{flex:1;flex-direction:row;gap:16px;align-items:baseline;padding:16px 8px;font-size:var(--fs-15);letter-spacing:var(--ls-15);line-height:var(--lh-15)}
  .dd-btn{display:block;width:48px;height:48px;border:0;background:none;position:relative}
  .dd-btn::before,.dd-btn::after{content:"";position:absolute;left:17px;top:23px;width:14px;height:2px;background:currentColor;transition:transform var(--dur-3) var(--ease-out)}
  .dd-btn::after{transform:rotate(90deg)}
  .has-dd.open .dd-btn::after{transform:rotate(0)}
  /* accordion: rows 0fr→1fr so the list below slides instead of jumping */
  .dd{position:static;transform:none;opacity:0;visibility:hidden;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:0fr 0fr;grid-auto-rows:0fr;gap:0 8px;width:100%;min-width:0;padding:0;box-shadow:none;background:none;
    transition:grid-template-rows var(--dur-3) var(--ease-out),row-gap var(--dur-3) var(--ease-out),padding var(--dur-3) var(--ease-out),opacity var(--dur-2) var(--ease-in),visibility 0s linear var(--dur-3)}
  .dd>li{min-height:0;overflow:hidden}
  .has-dd:hover .dd,.has-dd:focus-within .dd{transform:none;opacity:0;visibility:hidden}
  .has-dd.open .dd,.has-dd.open:hover .dd,.has-dd.open:focus-within .dd{grid-template-rows:1fr 1fr;grid-auto-rows:1fr;row-gap:8px;padding:0 0 16px;opacity:1;visibility:visible;
    transition:grid-template-rows var(--dur-3) var(--ease-out),row-gap var(--dur-3) var(--ease-out),padding var(--dur-3) var(--ease-out),opacity var(--dur-3) var(--ease-out) 60ms,visibility 0s}
  .hd-sub{flex-direction:column;align-items:stretch;gap:16px;padding-top:24px}
  .lang{font-size:var(--fs-14);letter-spacing:var(--ls-14);line-height:var(--lh-14)}
  .lang-btn{display:none}
  .lang-menu{position:static;display:flex;justify-content:center;gap:8px;min-width:0;padding:0;opacity:1;visibility:hidden;transform:none;background:none!important;border:0!important;box-shadow:none!important}
  .menu-open .lang-menu{visibility:visible}
  .lang-menu a{min-height:44px;padding:0 12px;opacity:.6}
  .lang-menu a[aria-current]{opacity:1}
  .lang-menu a[aria-current]::after{display:none}
  .hd-contact{text-align:center}
}
/* reveal */
.js .rv{opacity:0;transform:translateY(var(--rv-y));transition:opacity var(--dur-4) var(--ease-out),transform calc(var(--dur-4) * 1.4) var(--ease-out);transition-delay:calc(var(--d,0) * var(--stagger))}
.js .rv.rv-img{transform:scale(1.04);overflow:hidden}
.js .rv.is-in,.js .rv.rv-img.is-in{opacity:1;transform:none}
.ph-frame img,.ph-img img{animation:hero-settle 1.8s var(--ease-out) both}
/* page entrance: hero image settles once (no endless Ken Burns) */
@keyframes hero-settle{from{transform:scale(var(--hero-from,1.04))}}
/* lazy images fade in over their placeholder instead of popping */
.img-wait{opacity:0}
/* content swap (soup fields): leave up, arrive from below */
.sw{transition:opacity var(--dur-3) var(--ease-out),transform var(--dur-3) var(--ease-out)}
.sw.sw-out{opacity:0;transform:translateY(-4px);transition:opacity var(--dur-1) var(--ease-in),transform var(--dur-1) var(--ease-in)}
.sw.sw-pre{opacity:0;transform:translateY(6px);transition:none}
/* sliding tab indicator */
.tab-ink{position:absolute;left:0;bottom:-1px;width:100px;height:4px;background:var(--brand);transform-origin:0 0;pointer-events:none;transition:transform var(--dur-3) var(--ease-out),background-color var(--dur-3) var(--ease-out)}
.tab-ink.no-anim{transition:none}
/* video: poster layer fades out once the first frame is really playing */
.kv-media,[data-vid-box]{position:relative}
.kv-media.has-poster::after,[data-vid-box].has-poster::after{content:"";position:absolute;inset:0;z-index:1;border-radius:var(--r,0);background:var(--poster) center/cover no-repeat;pointer-events:none;transition:opacity var(--dur-4) var(--ease-out)}
.kv-media.is-playing::after,[data-vid-box].is-playing::after{opacity:0}
.hero [data-vid-box].has-poster::after{border-radius:0}
/* keyboard focus forces reveal (hidden elements must not trap focus) */
.js .rv:focus-visible,.js .rv:focus-within{opacity:1;transform:none;transition:opacity 0s,transform 0s}
/* soup switcher */
.soup-stage{position:relative}
/* bowl turns through: leaves toward --dir, the next one arrives from the other side */
.soup-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;
  transform:rotate(calc(var(--dir,1) * var(--soup-rot,8deg))) scale(var(--soup-scale,.94));
  transition:opacity var(--dur-3) var(--ease-in),transform var(--dur-4) var(--ease-in-out)}
.soup-img.is-pre{transform:rotate(calc(var(--dir,1) * var(--soup-rot,8deg) * -1)) scale(var(--soup-scale,.94));transition:none}
.soup-img.is-active{opacity:1;transform:none;transition:opacity var(--dur-4) var(--ease-out),transform var(--dur-4) var(--ease-out)}
.soup-tabs{display:flex;gap:8px;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:none;padding:8px 0 8px}
.soup-tabs::-webkit-scrollbar{display:none}
.soup-tab{flex:none;scroll-snap-align:start;white-space:nowrap;min-height:44px}
.heat{display:flex;gap:8px}
.heat i{width:22px;height:8px;border-radius:4px;background:var(--heat-off,#eee)}
.heat i.on{background:var(--soup-c,#E8481C)}
/* heat meter fills / drains one step at a time, in reading order */
[data-heat] i{transition:background-color var(--dur-3) var(--ease-out);transition-delay:calc(var(--k,0) * 60ms)}
[data-heat] i:nth-child(2){--k:1}[data-heat] i:nth-child(3){--k:2}[data-heat] i:nth-child(4){--k:3}
/* ingredient scatter */
.ing-ico{width:56px;height:56px;flex:none;--ing-line:#5a3f2e}
.ing-pic{width:84px;height:84px;flex:none;border-radius:50%;overflow:hidden;display:block;transition:transform var(--dur-3) var(--ease-spring),box-shadow var(--dur-2) var(--ease-out)}
.ing-pic img{width:100%;height:100%;object-fit:cover;transform:scale(1.06)}
.scatter{position:relative}
.scatter-stage{position:relative;margin:0 auto}
.scatter-bowl{position:relative;z-index:2;width:100%;height:100%;transform:scale(calc(0.95 + var(--tilt,0) * 0.07 + var(--e,0) * 0.02));will-change:transform}
.scatter-bowl img{width:100%;height:100%;object-fit:contain;display:block}
.scatter-bowl .bowl-f{position:absolute;inset:0;opacity:0;will-change:opacity}
.scatter-bowl .bowl-f:first-child{opacity:1}
.scatter-stage{perspective:1400px}
.ing-list{position:absolute;inset:0;z-index:3;pointer-events:none}
.ing{position:absolute;left:50%;top:50%;display:flex;flex-direction:column;align-items:center;gap:8px;width:max-content;max-width:128px;text-align:center;pointer-events:auto;
  transform:translate(-50%,-50%) translate(calc(var(--tx)*var(--p,0)*var(--u,7px)),calc(var(--ty)*var(--p,0)*var(--uy,var(--u,7px)))) scale(calc((.55 + .45*var(--p,0)) * var(--sc,1))) rotate(calc((1 - var(--p,0)) * var(--rot,0deg)));
  opacity:clamp(0,calc(var(--p,0)*3.2 - .12),1)}
.ing:hover{z-index:8}
.ing:hover .ing-pic{transform:scale(1.12) rotate(var(--rot,0deg))}
.is-end .ing-pic{animation:ing-float 5.2s ease-in-out infinite alternate;animation-delay:calc(var(--i,0) * -0.45s)}
@keyframes ing-float{from{transform:translateY(-2px)}to{transform:translateY(2px)}}
.ing-txt{display:flex;flex-direction:column;gap:0;background:none;border:0;box-shadow:none;padding:0;opacity:clamp(0,calc(var(--p,0)*4.2 - 2.6),1)}
.ing-txt b{font-size:var(--fs-13);letter-spacing:var(--ls-13);line-height:1.3;white-space:nowrap}
.ing-txt small{font-size:var(--fs-13);letter-spacing:var(--ls-13);line-height:var(--lh-13);max-width:15em}
.ing-more{position:relative;z-index:4;display:flex;align-items:center;justify-content:center;gap:16px;margin:64px auto 0;text-align:left;color:var(--ink)}
.marquee{overflow:hidden;width:100vw;margin-left:calc(50% - 50vw);margin-top:48px}
.insta{display:flex;width:max-content;animation:reel 56s linear infinite}
.insta li{flex:none;width:clamp(160px,22vw,240px);margin-right:16px}
.insta a{display:block;aspect-ratio:1;overflow:hidden}
.insta img{width:100%;height:100%;object-fit:cover;display:block}
.marquee:hover .insta{animation-play-state:paused}
@keyframes reel{to{transform:translateX(-50%)}}
.ing-more-n{font-family:var(--f-disp,var(--f-min));font-size:56px;line-height:1;letter-spacing:-.02em;color:var(--brand);font-weight:var(--fw-strong,700)}
.ing-more-n i{font-style:normal;font-size:.6em;vertical-align:.5em;margin-left:2px}
.ing-more span{display:flex;flex-direction:column;gap:2px;font-size:var(--fs-15);letter-spacing:var(--ls-15);line-height:var(--lh-15);font-weight:500}
.ing-more small{font-size:var(--fs-13);letter-spacing:var(--ls-13);line-height:var(--lh-13);color:var(--sub);font-weight:400}
.kd-cta{margin-left:16px;flex:none}
.kd-done{display:none}
.kd-steps{display:none}
@media (min-width:1100px) and (min-height:700px) and (prefers-reduced-motion:no-preference){
  [data-wide-scatter] .scatter-stage{
    --u:min(3.95px,.255vw);
    --uy:clamp(2.26px,calc((100svh - 435px) / 118),5.2px);
  }
  [data-wide-scatter] .scatter-stage .ing[data-layer="0"] .ing-pic{width:68px;height:68px}
  /* 内圈 6 个用同一单位排在半径 84u 的正圆上，圆环穿过它们的中心 */
  [data-wide-scatter] .scatter-stage .ing[data-layer="0"]{--uy:var(--u)}
  [data-wide-scatter] .scatter-stage .ing[data-layer="1"] .ing-pic{width:96px;height:96px}
  .scatter{height:240vh}
  .ing-more{opacity:clamp(0,calc(var(--p,0)*3.2 - 1.6),1);transform:translateY(calc((1 - var(--p,0)) * 20px))}
  .no-js .ing-more{opacity:1;transform:none}
  .kd-cta{opacity:0;visibility:hidden;transform:translateX(-8px);transition:opacity var(--dur-2) var(--ease-in),transform var(--dur-2) var(--ease-in),visibility 0s var(--dur-2)}
  .is-end .kd-cta{opacity:1;visibility:visible;transform:none;transition:opacity var(--dur-3) var(--ease-out),transform var(--dur-3) var(--ease-out),visibility 0s}
  .kd-steps{position:absolute;left:50%;bottom:24px;transform:translateX(-50%);display:flex;gap:24px;margin:0;padding:0;list-style:none;font-size:var(--fs-13);letter-spacing:var(--ls-13);line-height:var(--lh-13);color:var(--sub);counter-reset:kd}
  .kd-steps li{counter-increment:kd;display:flex;flex-direction:column;gap:8px;min-width:120px;transition:color var(--dur-2) var(--ease-out)}
  .kd-steps li::before{content:"0" counter(kd);font-weight:var(--fw-strong,700);letter-spacing:.06em}
  .kd-steps li::after{content:"";height:2px;border-radius:2px;background:linear-gradient(var(--brand),var(--brand)) no-repeat 0 0/calc(var(--f,0) * 100%) 100%,var(--line)}
  .kd-steps li.is-on{color:var(--ink)}
  .no-js .scatter,.no-js .scatter .ing{--p:1;--tilt:1}
}
@media (min-width:1100px) and (max-width:1340px) and (min-height:700px) and (prefers-reduced-motion:no-preference){
  #kodawari[data-wide-scatter] .kd-steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;width:300px}
  #kodawari[data-wide-scatter] .kd-steps li{min-width:0}
  #kodawari[data-wide-scatter] .ing-more{max-width:calc(100% - 2 * var(--edge) - 324px);gap:16px}
  #kodawari[data-wide-scatter] .ing-more span{min-width:0}
}
@media (min-width:1100px) and (min-height:700px) and (max-height:740px) and (prefers-reduced-motion:no-preference){
  [data-wide-scatter] .scatter-stage .ing[data-layer="0"] .ing-pic{width:62px;height:62px}
  [data-wide-scatter] .scatter-stage .ing[data-layer="1"] .ing-pic{width:88px;height:88px}
}
@media (min-width:1100px) and (min-height:700px) and (prefers-reduced-motion:no-preference) and (max-height:860px){
  #kodawari .scatter-stage{width:min(300px,34vh);margin-top:48px}
  #kodawari .ing-more{margin-top:48px}
  #kodawari .ing-more-n{font-size:48px}
  .kd-steps{bottom:24px}
}
@media (width < 1100px), (height < 700px), (prefers-reduced-motion:reduce){
  .ing-more{margin-top:48px;gap:16px;flex-wrap:wrap}
  .ing-more-n{font-size:44px}
  .ing-more span{flex:1;min-width:0}
  .kd-cta{margin:8px 0 0;width:100%;justify-content:center}
  .kd-done{display:none}
}
@media (min-width:1100px) and (min-height:700px) and (prefers-reduced-motion:no-preference){
  .scatter-sticky{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;justify-content:center;overflow:hidden}
  /* pinned scatter eats scroll (200px of wheel ≈ 100px on screen); this one stays 1:1 */
  [data-scatter][data-static]{height:auto}
  [data-scatter][data-static] .scatter-sticky{position:relative;top:auto;height:auto;min-height:max(720px,calc(100svh - var(--hd-h,80px)));overflow:visible}
}
@media (width < 1100px), (height < 700px){
  .scatter-stage{container-type:size;width:100%!important;max-width:420px;aspect-ratio:1/1.02!important;margin:8px auto 0!important;position:relative}
  .scatter-stage::before,.scatter-stage::after{display:none!important}
  .scatter-bowl{position:absolute!important;left:50%;top:50%;width:min(210px,56cqw)!important;height:auto!important;aspect-ratio:1;margin:0!important;transform:translate(-50%,-50%)!important;z-index:2}
  .scatter-bowl .bowl-f{display:block;position:absolute;inset:0}
  .scatter-arc{display:block!important;position:absolute;left:50%;top:50%;width:84cqw;height:84cqw;border:1px dashed color-mix(in srgb,var(--ink) 28%,transparent);border-radius:50%;opacity:.9;pointer-events:none;transform:translate(-50%,-50%);mask-image:none}
  .ing-list{position:absolute;inset:0;display:block;margin:0;pointer-events:none}
  .scatter-stage .ing-pic{width:52px;height:52px}
  .ing-txt{opacity:1}
  .ing-txt b{font-size:12px;line-height:1.25;white-space:nowrap;max-width:none;letter-spacing:0}
  .ing{position:absolute;left:50%;top:50%;width:52px;height:52px;max-width:none;margin:0;pointer-events:auto;flex-direction:column;text-align:center;gap:0;
    --sx:calc(cos(var(--a)) * var(--r));--sy:calc(sin(var(--a)) * var(--r));--r:42cqw}
  .ing-txt{position:absolute;width:max-content}
  .ing:nth-child(1) .ing-txt,.ing:nth-child(2) .ing-txt,.ing:nth-child(11) .ing-txt{bottom:calc(100% + 8px);left:50%;transform:translateX(-50%)}
  .ing:nth-child(3) .ing-txt,.ing:nth-child(5) .ing-txt,.ing:nth-child(7) .ing-txt,.ing:nth-child(8) .ing-txt,.ing:nth-child(9) .ing-txt{top:calc(100% + 8px);left:50%;transform:translateX(-50%)}
  .ing:nth-child(4),.ing:nth-child(6),.ing:nth-child(10),.ing:nth-child(12){display:none}
  .ing:nth-child(1){--a:-90deg}.ing:nth-child(2){--a:-45deg}.ing:nth-child(3){--a:0deg}
  .ing:nth-child(5){--a:45deg}.ing:nth-child(7){--a:90deg}.ing:nth-child(8){--a:135deg}
  .ing:nth-child(9){--a:180deg}.ing:nth-child(11){--a:225deg}
  .ing[data-side="l"]{text-align:center}
}
@media (width < 1100px) and (prefers-reduced-motion:no-preference), (height < 700px) and (prefers-reduced-motion:no-preference){
  .ing{opacity:0;transform:translate(-50%,-50%) scale(.35);transition:transform var(--dur-4) var(--ease-out),opacity var(--dur-3) var(--ease-out);transition-delay:calc(var(--i) * 40ms)}
  .scatter.is-in .ing,.no-js .ing{opacity:1;transform:translate(-50%,-50%) translate(var(--sx),var(--sy)) scale(1)}
  .scatter.is-in .ing-pic{animation:ing-float 5.2s ease-in-out infinite alternate;animation-delay:calc(var(--i) * -0.4s)}
}
@media (width < 1100px) and (prefers-reduced-motion:reduce), (height < 700px) and (prefers-reduced-motion:reduce){
  .ing{opacity:1;transform:translate(-50%,-50%) translate(var(--sx),var(--sy))}
}
@media (prefers-reduced-motion:reduce){
  .scatter-bowl .bowl-f{opacity:0!important}
  .scatter-bowl .bowl-f:first-child,.scatter-bowl .bowl-f:last-child.is-loaded,.scatter-bowl .bowl-f:last-child[src]:not([data-frame-src]){opacity:1!important}
}

/* map */
.map{position:relative;width:100%}
.map-dots{position:absolute;inset:0;width:100%;height:100%}
.map-pin{position:absolute;margin:-22px 0 0 -22px;z-index:2}
@media (prefers-reduced-motion:no-preference){
  .js .map-pin{opacity:0;visibility:hidden;transform:scale(.72);transform-origin:22px 22px;pointer-events:none}
  .js .map.is-in .map-pin{opacity:1;visibility:visible;transform:none;pointer-events:auto;
    transition:opacity var(--dur-3) var(--ease-out),transform var(--dur-3) var(--ease-spring),visibility 0s linear;
    transition-delay:calc(var(--i,0) * 260ms),calc(var(--i,0) * 260ms),calc(var(--i,0) * 260ms)}
}
.map-pin.open{z-index:5}
.map-pin-btn{position:relative;display:block;border:0;background:none;padding:0;width:44px;height:44px}
.map-pin{--k:1}
@media (max-width:760px){.map-pin{--k:.45}}
.map-pin-label{position:absolute;white-space:nowrap;top:50%;transform:translate(calc(var(--lx,0px) * var(--k)),calc(-50% + var(--ly,0px) * var(--k)))}
.map-pin[data-dir="r"] .map-pin-label{left:calc(100% + 2px)}
.map-pin[data-dir="l"] .map-pin-label{right:calc(100% + 2px)}
.map-pin[data-dir="t"] .map-pin-label{left:50%;top:auto;bottom:calc(100% + 2px);transform:translate(calc(-50% + var(--lx,0px) * var(--k)),calc(var(--ly,0px) * var(--k)))}
.map-pin[data-dir="b"] .map-pin-label{left:50%;top:calc(100% + 2px);bottom:auto;transform:translate(calc(-50% + var(--lx,0px) * var(--k)),calc(var(--ly,0px) * var(--k)))}
@media (max-width:760px){.map-pin[data-dir="l"] .map-pin-label{right:auto;left:0;top:auto;bottom:calc(100% + 2px);transform:none}}
.map-pin.is-prep .map-pin-label{width:max-content;white-space:nowrap;text-align:center;line-height:1.25;opacity:.72}
.map-pin.is-prep .map-pin-label b{display:inline;margin:0 0 0 4px;font-size:inherit;font-weight:500}
.map-pin.is-prep .map-pin-bowl{opacity:.45}
.stag{display:inline-block;margin-left:8px;padding:0 8px;border:1px solid currentColor;border-radius:999px;font-style:normal;font-weight:500;font-size:var(--fs-13);letter-spacing:var(--ls-13);line-height:1.6;white-space:nowrap;opacity:.8}
.slist li.is-prep{flex-wrap:wrap;row-gap:4px}
.map-pop ul a{align-items:flex-start}
.map-pop .stag{margin:4px 0 0}
@media (max-width:820px){.map{margin-bottom:24px}}
.map-pop{position:absolute;left:50%;bottom:calc(100% + 6px);transform:translate(-50%,6px) scale(.97);transform-origin:50% 100%;min-width:220px;opacity:0;visibility:hidden;z-index:6;
  transition:opacity var(--dur-1) var(--ease-in),transform var(--dur-1) var(--ease-in),visibility 0s linear var(--dur-1)}
.map-pin.open .map-pop{opacity:1;visibility:visible;transform:translate(-50%,0);transition:opacity var(--dur-2) var(--ease-out),transform var(--dur-3) var(--ease-out),visibility 0s}
.map-pop ul a{display:flex;flex-direction:column;padding:8px 8px;text-decoration:none;border-radius:8px}
.map-pop small{font-size:var(--fs-13);letter-spacing:var(--ls-13);line-height:var(--lh-13);opacity:.7}
.map-pop-ttl{display:flex;justify-content:space-between;align-items:center;font-weight:500;padding:8px 8px 8px}
.map-pop-x{border:0;background:none;font-size:var(--fs-20);letter-spacing:var(--ls-20);line-height:var(--lh-20);width:44px;height:44px;display:none}
@media (max-width:820px){
  .map-pop{position:fixed;left:0;right:0;bottom:0;top:auto;max-height:65dvh;overflow:auto;overscroll-behavior:contain;transform:translateY(100%);min-width:0;border-radius:20px 20px 0 0!important;padding:16px 16px calc(20px + env(safe-area-inset-bottom))!important;z-index:80}
  .map-pop{transition:transform var(--dur-2) var(--ease-in),opacity var(--dur-2) var(--ease-in),visibility 0s linear var(--dur-2)}
  .map-pin.open .map-pop{transform:none;transition:transform var(--dur-3) var(--ease-out),opacity var(--dur-1) linear,visibility 0s}
  .map-open .spbar{visibility:hidden;pointer-events:none;opacity:0;transition:none}
  .map-open .stores .rv:has(.map-pin.open){transform:none}
  .map-pop-x{display:block}
  .map-pop ul a{padding:16px 8px}
}
/* ux: state & affordance */
.hd-logo{align-items:center;min-height:44px}
.crumb a{display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px}
.co-table a{display:inline-flex;align-items:center;min-height:44px}
.gnav .dd a{display:flex;align-items:center;min-height:44px}
.hd-sub .hd-contact{display:inline-flex;align-items:center;justify-content:center;min-height:44px}
.site-footer .ft-nav a{display:inline-flex;align-items:center;min-height:44px}
@media (min-width:1130px){.gnav-list .nav-a{justify-content:center;min-height:44px}}
.gnav-list .nav-a[aria-current]{color:var(--brand)}
/* current-section bar: always laid out, only scaled — following the scroll never changes the header height */
.gnav-list .nav-a{position:relative}
.gnav-list .nav-a::after{content:"";position:absolute;left:50%;bottom:2px;width:20px;height:2px;margin-left:-10px;border-radius:2px;background:currentColor;transform:scaleX(0);transition:transform var(--dur-3) var(--ease-out)}
.gnav-list .nav-a[aria-current]::after{transform:none}
.lang-menu a[aria-disabled]{opacity:.5;cursor:default}
.lang-menu a small{margin-left:8px;font-size:var(--fs-13);letter-spacing:.04em;opacity:.9}
.lang-menu a[aria-current]{cursor:default}
.kv-toggle{position:absolute;right:16px;bottom:16px;z-index:2;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 16px;border:0;border-radius:999px;background:rgba(0,0,0,.55);color:#fff;font-size:var(--fs-13);line-height:1;letter-spacing:.04em;-webkit-tap-highlight-color:transparent;
  transition:background-color var(--dur-1) var(--ease-out),transform var(--dur-2) var(--ease-out)}
.kv-toggle:hover{background:rgba(0,0,0,.72)}
.kv-toggle:active{transform:scale(.96);transition-duration:var(--dur-1)}
.kv-toggle svg{width:16px;height:16px}
.kv-toggle .i-play{display:none}.kv-toggle[aria-pressed="true"] .i-play{display:block}.kv-toggle[aria-pressed="true"] .i-pause{display:none}
.slist .s-row{display:flex;flex:1;align-items:center;justify-content:space-between;gap:8px;min-width:0;min-height:44px;text-decoration:none;color:inherit}
.slist a.s-row b{flex:1}
.slist .s-map{display:inline-flex;align-items:center;gap:8px;flex:none;font-style:normal;font-weight:500;font-size:var(--fs-13);letter-spacing:var(--ls-13);line-height:1;color:var(--brand-d,var(--brand))}
.slist a.s-row:hover b{text-decoration:underline;text-underline-offset:3px}
.geo-msg{margin:8px 0 0;font-size:var(--fs-13);letter-spacing:var(--ls-13);line-height:var(--lh-13)}
.geo-msg:empty{display:none}
.open-now{display:flex;align-items:center;gap:8px;margin:0 0 16px;font-size:var(--fs-13);letter-spacing:var(--ls-13);line-height:var(--lh-13)}
.open-now:empty{display:none}
.open-now::before{content:"";width:8px;height:8px;border-radius:50%;background:#9A9A9A;flex:none}
.open-now.is-open::before{background:#2E9E5B}
@media (width < 1130px){
  .gnav-list .nav-a{padding:16px 8px}
  .gnav-list .nav-a[aria-current]::after{display:none}
  .gnav-list .nav-a[aria-current]{font-weight:700}
  .lang-menu a small{display:block;margin:0;font-size:var(--fs-13)}
  .lang-menu a[aria-disabled]{flex-direction:column;justify-content:center;gap:0;line-height:1.2}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
  /* no travel, no scale — content swaps keep only a very short cross-fade so the change is still noticed */
  .soup-img,.soup-img.is-pre,.soup-img.is-active{transform:none!important;transition:opacity 120ms linear!important}
  .sw,.sw.sw-out,.sw.sw-pre{transform:none!important;transition:opacity 120ms linear!important}
  .tab-ink{transition:none!important}
  .js .rv{opacity:1;transform:none}
  .scatter,.ing{--p:1!important;--tilt:1!important}
  .scatter-bowl .bowl-f{opacity:0!important}
  .scatter-bowl .bowl-f:first-child,.scatter-bowl .bowl-f:last-child.is-loaded,.scatter-bowl .bowl-f:last-child[src]:not([data-frame-src]){opacity:1!important}
  .ing-more{opacity:1!important;transform:none!important}
  .kd-cta{opacity:1!important;visibility:visible!important;transform:none!important}
  .kd-steps,.kd-done{display:none!important}
  .scatter-bowl{transform:none!important}
  .scatter{height:auto!important}
  .scatter-sticky{position:static!important;height:auto!important;padding:64px 0}
}
@media (prefers-reduced-motion:reduce){@view-transition{navigation:none}}

/* Menu landmarks and prototype disclosures */
.menu-index.wrap{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-block:24px 0}
.menu-index a{
  display:flex;justify-content:space-between;align-items:center;gap:.6rem;min-height:48px;padding:8px 14px;
  font-weight:500;font-size:var(--fs-14);text-decoration:none;text-wrap:pretty;
}
.menu-index a span{flex:none;color:var(--brand-d,var(--brand))}
.menu-index + .menu-soup{padding-top:clamp(48px,6vw,88px)}
.order-price{display:block;margin-top:.75em}
.order-price b,.order-price small{display:block}
.order-price b{color:var(--ink);font-weight:700}
.order-price small{margin-top:3px;color:var(--sub);font-size:var(--fs-13)}
.al-demo{margin:0 0 12px;font-size:var(--fs-14);color:var(--sub)}
.al-demo strong{margin-right:6px;color:var(--brand-d,var(--brand))}
.al-note{margin-top:12px}
.al-sp{display:none}
.line-demo{display:block;margin-top:5px}
.kv-toggle[hidden]{display:none}
@media (max-width:650px){
  .menu-index.wrap{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:16px}
  .menu-index a{padding-inline:10px}
  .al-note .al-sp{display:inline}
}

"""

SHARED_JS = r"""
(function(){
var d=document,root=d.documentElement;root.classList.remove('no-js');root.classList.add('js');
var SOUPS=__SOUPS__;
var rmq=window.matchMedia('(prefers-reduced-motion: reduce)'),reduce=rmq.matches;
if(rmq.addEventListener)rmq.addEventListener('change',function(e){reduce=e.matches});
function cssMs(name,fb){var v=getComputedStyle(root).getPropertyValue(name).trim();var n=parseFloat(v);return isNaN(n)?fb:(/ms$/.test(v)?n:n*1000)}
function cssEase(){return getComputedStyle(root).getPropertyValue('--ease-out').trim()||'ease-out'}
/* header */
var hd=d.querySelector('[data-header]');
var lastY=window.scrollY,dirAcc=0;
function setAway(on){if(d.body.classList.contains('menu-open'))on=false;root.classList.toggle('is-away',on)}
function onScroll(){
  var y=window.scrollY,dy=y-lastY;lastY=y;
  if(hd)hd.classList.toggle('is-compact',y>40);
  root.classList.toggle('is-scrolled',y>40);
  if(d.body.classList.contains('menu-open')||y<=8){dirAcc=0;setAway(false);return}
  if(!dy)return;
  if((dy>0)!==(dirAcc>0))dirAcc=0;
  dirAcc+=dy;
  if(dirAcc>24)setAway(true);
  else if(dirAcc<-24)setAway(false);
}
window.addEventListener('scroll',onScroll,{passive:true});onScroll();
if(hd)hd.addEventListener('focusin',function(){setAway(false)});
/* smooth only for in-page jumps; wheel and trackpad stay 1:1 */
d.addEventListener('click',function(e){var a=e.target.closest('a[href^="#"]');if(!a)return;var id=a.getAttribute('href').slice(1);if(!id)return;var el=d.getElementById(id);if(!el)return;e.preventDefault();el.scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'});history.pushState(null,'','#'+id)});
if(hd)root.style.setProperty('--hd-h',hd.offsetHeight+'px');
var tg=d.querySelector('[data-menu-toggle]'),gnav=d.getElementById('gnav');
var tgl=tg&&tg.querySelector('[data-menu-label]');
var menuBackground=d.querySelectorAll('main,.site-footer,.spbar,.hd-logo');
function setMenu(open){
  if(!tg||!gnav)return;
  if(d.body.classList.contains('menu-open')===open)return;
  d.body.classList.toggle('menu-open',open);
  if(open)root.classList.remove('is-away');
  tg.setAttribute('aria-expanded',open);
  if(tgl)tgl.textContent=open?'メニューを閉じる':'メニューを開く';
  if(hd)root.style.setProperty('--hd-h',hd.offsetHeight+'px');
  menuBackground.forEach(function(el){el.inert=open});
  if(open)gnav.querySelector('.nav-a')?.focus({preventScroll:true});
  else if(getComputedStyle(tg).display!=='none')tg.focus({preventScroll:true});
}
if(tg)tg.addEventListener('click',function(){setMenu(!d.body.classList.contains('menu-open'))});
if(gnav)gnav.querySelectorAll('a[href]').forEach(function(a){a.addEventListener('click',function(){setMenu(false)})});
window.matchMedia('(min-width: 1130px)').addEventListener('change',function(e){if(e.matches)setMenu(false)});
d.querySelectorAll('[data-dd] .dd-btn').forEach(function(b){b.addEventListener('click',function(){var li=b.closest('[data-dd]');var o=li.classList.toggle('open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'メニューの項目を閉じる':'メニューの項目を開く')})});
/* current section in header nav (index only: links pointing to sections on this page) */
var navIn=[].slice.call(d.querySelectorAll('.gnav-list .nav-a[href^="#"]'));
if(navIn.length&&'IntersectionObserver' in window){var navMap={};navIn.forEach(function(a){var s=d.getElementById(a.getAttribute('href').slice(1));if(s)navMap[s.id]=a});
 var nio=new IntersectionObserver(function(es){es.forEach(function(e){var a=navMap[e.target.id];if(!a)return;if(e.isIntersecting){navIn.forEach(function(x){x.removeAttribute('aria-current')});a.setAttribute('aria-current','location')}else if(a.getAttribute('aria-current')==='location'){a.removeAttribute('aria-current')}})},{rootMargin:'-45% 0px -50% 0px'});
 Object.keys(navMap).forEach(function(k){nio.observe(d.getElementById(k))})}
var lang=d.querySelector('[data-lang]');
function closeLang(){if(lang){lang.classList.remove('open');lang.querySelector('.lang-btn').setAttribute('aria-expanded','false')}}
if(lang){lang.querySelector('.lang-btn').addEventListener('click',function(e){e.stopPropagation();var o=lang.classList.toggle('open');this.setAttribute('aria-expanded',o)});
 d.addEventListener('click',function(e){if(!e.target.closest('[data-lang]'))closeLang()});
 lang.addEventListener('focusout',function(e){if(!lang.contains(e.relatedTarget))closeLang()});
 lang.querySelector('.lang-menu').addEventListener('click',function(e){if(e.target.closest('a[aria-current]'))closeLang()})}
d.addEventListener('keydown',function(e){
  if(e.key==='Escape'){
    if(d.body.classList.contains('menu-open'))setMenu(false);
    closePins(null,true);
    closeLang();
  }
  if(e.key!=='Tab'||!d.body.classList.contains('menu-open'))return;
  var links=[].slice.call(gnav.querySelectorAll('a[href],button')).filter(function(el){
    return el.getClientRects().length&&getComputedStyle(el).visibility==='visible';
  });
  var active=d.activeElement,last=links[links.length-1];
  if((!e.shiftKey&&active===last)||(e.shiftKey&&active===links[0])){
    e.preventDefault();tg.focus();
  }else if(active===tg){
    e.preventDefault();(e.shiftKey?last:links[0])?.focus();
  }
});
/* reveal */
var rv=d.querySelectorAll('.rv');
/* once revealed, drop .rv so the element's own hover/press transitions apply (no inherited reveal delay) */
function rvDone(el){var t=setTimeout(fin,cssMs('--dur-4',560)*1.4+(+getComputedStyle(el).getPropertyValue('--d')||0)*cssMs('--stagger',60)+80);
 function fin(){clearTimeout(t);el.removeEventListener('transitionend',on);el.classList.remove('rv','is-in')}
 function on(e){if(e.target===el&&e.propertyName==='transform')fin()}
 el.addEventListener('transitionend',on)}
if('IntersectionObserver' in window&&!reduce){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target);rvDone(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:0.01});rv.forEach(function(el){io.observe(el)})}else{rv.forEach(function(el){el.classList.add('is-in')})}
/* map pins: one by one, largest area first */
var maps=[].slice.call(d.querySelectorAll('.map'));
if(maps.length){if('IntersectionObserver' in window&&!reduce){var mio=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;e.target.classList.add('is-in');mio.unobserve(e.target)})},{threshold:.4});maps.forEach(function(el){mio.observe(el)})}else{maps.forEach(function(el){el.classList.add('is-in')})}}
/* soup switcher */
var tabs=[].slice.call(d.querySelectorAll('[data-soup]'));
var cur=-1,swT=0,imgTok=0;
var swEls=[].slice.call(d.querySelectorAll('[data-soup-name],[data-soup-kana],[data-soup-desc],[data-soup-who],[data-soup-base],[data-soup-heatlabel],[data-soup-note],[data-soup-num],[data-soup-mark]'));
swEls.forEach(function(el){el.classList.add('sw')});
var sImgs=[].slice.call(d.querySelectorAll('[data-soup-img]'));
function fill(i,heat){var s=SOUPS[i];
 q('[data-soup-name]',s.name);q('[data-soup-kana]',s.kana);q('[data-soup-desc]',s.desc);q('[data-soup-who]',s.who);q('[data-soup-base]',s.base);
 q('[data-soup-heatlabel]',['辛さ0','ピリ辛','ちょい辛','中辛','大辛'][s.heat]);
 d.querySelectorAll('[data-soup-badge]').forEach(function(b){b.textContent=s.badge;b.hidden=!s.badge});
 /* note keeps its (reserved) box so the button below does not jump */
 d.querySelectorAll('[data-soup-note]').forEach(function(b){b.textContent=s.note;b.style.visibility=s.note?'':'hidden'});
 d.querySelectorAll('[data-soup-num]').forEach(function(b){b.textContent=('0'+(i+1)).slice(-2)});
 d.querySelectorAll('[data-soup-mark]').forEach(function(b){var n=tabs[i].querySelector('.om-no');b.textContent=n?n.textContent:i+1});
 if(heat!==false)d.querySelectorAll('[data-heat]').forEach(function(h){h.querySelectorAll('i').forEach(function(x,k){x.classList.toggle('on',k<s.heat)})});
}
/* reserve the tallest variant of every swapped field -> switching never reflows the page */
function reserve(){if(cur<0)return;swEls.forEach(function(el){el.style.minHeight=''});var mx=swEls.map(function(){return 0});
 SOUPS.forEach(function(_,j){fill(j,false);swEls.forEach(function(el,k){var h=el.getBoundingClientRect().height;if(h>mx[k])mx[k]=h})});
 fill(cur,false);swEls.forEach(function(el,k){if(getComputedStyle(el).display!=='inline')el.style.minHeight=mx[k]+'px'})}
var rsT;window.addEventListener('resize',function(){clearTimeout(rsT);rsT=setTimeout(function(){reserve();inkAll(true)},150)});
if(d.fonts&&d.fonts.ready)d.fonts.ready.then(function(){reserve();inkAll(true)});
function showImg(i,dir,now){var tok=++imgTok;
 var nx=sImgs.filter(function(im){return +im.getAttribute('data-soup-img')===i});
 function go(){if(tok!==imgTok)return;
  sImgs.forEach(function(im){im.style.setProperty('--dir',dir);var on=nx.indexOf(im)>-1;
   if(on&&!now&&!im.classList.contains('is-active')){im.classList.add('is-pre');void im.offsetWidth;im.classList.remove('is-pre')}
   im.classList.toggle('is-active',on);im.setAttribute('aria-hidden',String(!on))})}
 var pend=now?[]:nx.filter(function(im){return !im.complete});
 if(!pend.length)return go();
 var done=false;function fin(){if(!done){done=true;go()}}
 pend.forEach(function(im){im.loading='eager';im.addEventListener('load',fin,{once:true});im.addEventListener('error',fin,{once:true})});setTimeout(fin,450)}
/* warm up the other bowls before the user reaches the switcher (no blank frame on first switch) */
if(sImgs.length&&'IntersectionObserver' in window){var pio=new IntersectionObserver(function(es){if(es[0].isIntersecting){sImgs.forEach(function(im){im.loading='eager'});pio.disconnect()}},{rootMargin:'800px 0px'});pio.observe(sImgs[0])}
/* sliding indicator for picture tabs: travels from the old tab to the new one */
var inks=[];[].slice.call(d.querySelectorAll('[role="tablist"]')).forEach(function(l){if(!l.querySelector('.sp-tab'))return;var k=d.createElement('span');k.className='tab-ink no-anim';k.setAttribute('aria-hidden','true');l.appendChild(k);l.classList.add('has-ink');inks.push(k)});
function ink(k,now){var t=k.parentNode.querySelector('[aria-selected="true"]');if(!t)return;
 if(now)k.classList.add('no-anim');k.style.transform='translateX('+t.offsetLeft+'px) scaleX('+(t.offsetWidth/100)+')';
 if(now){void k.offsetWidth;k.classList.remove('no-anim')}}
function inkAll(now){inks.forEach(function(k){ink(k,now)})}
function setSoup(i,focus){var s=SOUPS[i];if(!s)return;var first=cur<0,dir=i>=cur?1:-1;
 if(i===cur){if(focus)tabs[i].focus();return}
 cur=i;
 tabs.forEach(function(t,k){t.setAttribute('aria-selected',k===i);t.tabIndex=k===i?0:-1});
 var panel=d.getElementById(tabs[i].getAttribute('aria-controls'));
 if(panel)panel.setAttribute('aria-labelledby',tabs[i].id);
 inkAll(first);
 root.style.setProperty('--soup-c',s.tint);
 showImg(i,dir,first);
 if(focus)tabs[i].focus();
 if(first){fill(i);return}
 /* fields leave quickly, swap while invisible, then arrive in reading order; a new click mid-way just retargets */
 clearTimeout(swT);
 swEls.forEach(function(el){el.style.transitionDelay='';el.classList.remove('sw-pre');el.classList.add('sw-out')});
 d.querySelectorAll('[data-heat]').forEach(function(h){h.querySelectorAll('i').forEach(function(x,k){x.classList.toggle('on',k<s.heat)})});
 swT=setTimeout(function(){fill(i,false);
  swEls.forEach(function(el){el.classList.remove('sw-out');el.classList.add('sw-pre')});void root.offsetWidth;
  swEls.forEach(function(el,k){el.style.transitionDelay=Math.min(k,6)*24+'ms';el.classList.remove('sw-pre')})
 },cssMs('--dur-1',120));
}
function q(sel,v){d.querySelectorAll(sel).forEach(function(el){el.textContent=v})}
tabs.forEach(function(t,i){t.addEventListener('click',function(){setSoup(i);var l=t.parentElement;if(l.scrollWidth>l.clientWidth+1)l.scrollTo({left:t.offsetLeft-(l.clientWidth-t.offsetWidth)/2,behavior:reduce?'auto':'smooth'})});
 t.addEventListener('keydown',function(e){var n=null;if(e.key==='ArrowRight'||e.key==='ArrowDown')n=(i+1)%tabs.length;if(e.key==='ArrowLeft'||e.key==='ArrowUp')n=(i-1+tabs.length)%tabs.length;if(n!==null){e.preventDefault();setSoup(n,true)}})});
if(tabs.length){setSoup(0);reserve()}
/* 未完成ページ：遷移せず「準備中」を知らせる */
(function(){var tt=null,box=null;function toast(){if(!box){box=d.createElement('div');box.className='wip-toast';box.setAttribute('role','status');box.setAttribute('aria-live','polite');d.body.appendChild(box)}
 box.textContent='このページは現在準備中です。';box.classList.add('is-on');clearTimeout(tt);tt=setTimeout(function(){box.classList.remove('is-on')},3600)}
 d.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-wip]');if(!a)return;e.preventDefault();toast()})})();
/* scatter */
var sc=d.querySelector('[data-scatter]');
if(sc){var mq=window.matchMedia('(min-width: 1100px) and (min-height: 700px)');
 var ings=[].slice.call(sc.querySelectorAll('.ing')),steps=[].slice.call(sc.querySelectorAll('.kd-steps li')),bFrames=[].slice.call(sc.querySelectorAll('.bowl-f'));
 if(reduce){sc.style.setProperty('--p','1');sc.style.setProperty('--e','1');ings.forEach(function(el){el.style.setProperty('--p','1')});sc.classList.add('is-end','is-in')}
 function cl(x){return Math.min(1,Math.max(0,x))}
 function ease(x){return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2}
 function easeBurst(x){var c1=1.25,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)}
 var nearBowl=false,finalFrame=bFrames[bFrames.length-1];
 function loadFrames(){
   if(!nearBowl)return;
   var frames=reduce?[finalFrame]:bFrames;
   frames.forEach(function(im){
     if(!im||im.hasAttribute('src')||!im.dataset.frameSrc)return;
     im.addEventListener('load',function(){im.classList.add('is-loaded');tick()},{once:true});
     im.src=im.dataset.frameSrc;
   });
 }
 if(finalFrame&&finalFrame.dataset.frameSrc&&'IntersectionObserver' in window){
   var frameObserver=new IntersectionObserver(function(es){
     if(es[0].isIntersecting){nearBowl=true;loadFrames();frameObserver.disconnect()}
   },{rootMargin:'1600px 0px'});
   frameObserver.observe(sc);
 }else{nearBowl=true;loadFrames()}
 mq.addEventListener('change',loadFrames);
 rmq.addEventListener('change',loadFrames);
 function setBowl(tilt){
   if(!bFrames.length)return;
   var pos=tilt*(bFrames.length-1);
   var canShow=bFrames[Math.floor(pos)].naturalWidth&&bFrames[Math.ceil(pos)].naturalWidth;
   var lo=Math.floor(pos),fr=pos-lo;bFrames.forEach(function(im,k){var o=!canShow?String(k===0?1:0):(k===lo?'1':(k===lo+1?fr.toFixed(2):'0'));if(im._o!==o){im._o=o;im.style.opacity=o}});
 }
 function bloom(){var t0=null,dur=1150;sc.style.setProperty('--bp','0');function frame(ts){if(!t0)t0=ts;var t=Math.min(1,(ts-t0)/dur);
   ings.forEach(function(el,i){var k=cl(t*1.45-i*0.035);el.style.setProperty('--p',easeBurst(k).toFixed(3))});
   sc.style.setProperty('--p',ease(t).toFixed(3));
   setBowl(ease(cl(t*1.6)));
   if(t<1)requestAnimationFrame(frame);else{sc._lock=true;setBowl(1);sc.classList.add('is-end')}}requestAnimationFrame(frame)}
 var wCur=null,wRaf=0;
 function tickWide(){var r=sc.getBoundingClientRect();var tot=sc.offsetHeight-window.innerHeight;if(tot<=0)return;
  var target=cl((-r.top)/(tot*0.92));if(wCur===null)wCur=target;
  if(!wRaf)wRaf=requestAnimationFrame(function step(){var dlt=target-wCur;wCur+=dlt*0.2;if(Math.abs(dlt)<0.0006)wCur=target;renderWide(wCur);
    var r2=sc.getBoundingClientRect();target=cl((-r2.top)/(tot*0.92));wRaf=(Math.abs(target-wCur)>0.0006)?requestAnimationFrame(step):0})}
 function renderWide(t){var tilt=ease(cl(t/0.26)),burst=cl((t-0.22)/0.44),fin=ease(cl((t-0.66)/0.16));
  sc.style.setProperty('--tilt',tilt.toFixed(3));
  setBowl(tilt);
  sc.style.setProperty('--p',ease(burst).toFixed(3));
  sc.style.setProperty('--e',fin.toFixed(3));
  ings.forEach(function(el,i){var ly=+(el.getAttribute('data-layer')||0);var ord=ly*0.13+(i%4)*0.025;var k=cl((burst-ord)/(1-ord));el.style.setProperty('--p',(1-Math.pow(1-k,3)).toFixed(3))});
  var f=[tilt,ease(burst),fin];steps.forEach(function(li,k){li.style.setProperty('--f',f[k].toFixed(3));li.classList.toggle('is-on',k===(fin>0.1?2:burst>0.05?1:0))});
  sc.classList.toggle('is-end',burst>0.84)}
 /* phone: the bowl turns while it travels up the screen. No extra sticky height, so scroll stays 1:1. */
 function tickPhone(){var stage=sc.querySelector('.scatter-stage');if(!stage)return;
  var br=stage.getBoundingClientRect(),vh=window.innerHeight,center=br.top+br.height/2;
  var t=cl((vh*0.92-center)/(vh*0.55));
  setBowl(ease(t));
  sc.classList.toggle('is-in',t>0.86)}
 function tick(){if(reduce||sc._lock||sc.hasAttribute('data-static'))return;if(mq.matches)tickWide();else tickPhone()}
 /* one tick per frame, and only while the section is on screen (no style writes elsewhere on the page) */
 if(sc.hasAttribute('data-static')){if(!reduce){var ioB=new IntersectionObserver(function(es){if(es[0].isIntersecting&&mq.matches){bloom();ioB.disconnect()}},{threshold:.45});ioB.observe(sc)}}
 else{var scQ=false,scOn=true;function req(){if(!scQ&&scOn){scQ=true;requestAnimationFrame(function(){scQ=false;tick()})}}
  if('IntersectionObserver' in window)new IntersectionObserver(function(es){scOn=es[0].isIntersecting;if(scOn)req()},{rootMargin:'100px 0px'}).observe(sc);
  window.addEventListener('scroll',req,{passive:true});window.addEventListener('resize',tick);tick()}
 if(reduce){if('IntersectionObserver' in window){var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)sc.classList.add('is-in')})},{threshold:.15});io2.observe(sc)}else sc.classList.add('is-in')}
 if(reduce)sc.style.setProperty('--p',1);
}
/* count up */
var cs=d.querySelectorAll('[data-count]');
function run(el){var to=+el.getAttribute('data-count');if(reduce){el.textContent=to.toLocaleString();return}var t0=null,dur=cssMs('--dur-count',1100);
 function step(ts){if(!t0)t0=ts;var k=Math.min(1,(ts-t0)/dur);var e=1-Math.pow(1-k,4);el.textContent=Math.round(to*e).toLocaleString();if(k<1)requestAnimationFrame(step)}requestAnimationFrame(step)}
/* the box is locked to the final width, so neighbours (「+」, other columns) never shift while digits roll */
if('IntersectionObserver' in window&&!reduce){var io3=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){run(e.target);io3.unobserve(e.target)}})},{threshold:.4});
 cs.forEach(function(c){c.style.display='inline-block';c.style.textAlign='right';c.style.fontVariantNumeric='tabular-nums';var f=(+c.getAttribute('data-count')).toLocaleString();c.style.minWidth=(f.replace(/\D/g,'').length+(f.length-f.replace(/\D/g,'').length)*.4)+'ch';c.textContent='0';io3.observe(c)})}
/* videos (hero & kv): poster dissolves once frames paint, lazy-load offscreen data-src, pause/play toggle */
d.querySelectorAll('.kv-media,[data-vid-box]').forEach(function(box){
 var v=box.querySelector('video');if(!v)return;
 if(v.poster){box.style.setProperty('--poster','url("'+v.poster+'")');box.classList.add('has-poster');
  var paint=function(){var go=function(){box.classList.add('is-playing')};if(v.requestVideoFrameCallback)v.requestVideoFrameCallback(go);else go()};
  v.addEventListener('playing',paint);if(!v.paused&&v.readyState>=2)paint()}
 var b=box.querySelector('[data-kv-toggle]'),isHero=box.matches('[data-vid-box]');
 var inView=false,mediaObserver;
 function sync(){
   if(!b)return;
   var playing=!v.paused;
   b.setAttribute('aria-pressed',String(!playing));
   b.querySelector('span').textContent=playing?'動画を一時停止':'動画を再生';
 }
 function play(){
   if(!v.hasAttribute('src')&&v.dataset.src)v.src=v.dataset.src;
   var pending=v.play();
   if(pending)pending.catch(sync);
 }
 function autoplay(){
   if(!reduce&&inView&&v.paused&&!v.hasAttribute('data-paused'))play();
 }
 if(reduce){v.removeAttribute('autoplay');v.pause()}
 if(v.dataset.src&&'IntersectionObserver' in window){
   mediaObserver=new IntersectionObserver(function(es){
     inView=es[0].isIntersecting;
     if(!inView||reduce)return;
     if(isHero)requestAnimationFrame(function(){requestAnimationFrame(autoplay)});
     else autoplay();
     mediaObserver.disconnect();
   },{rootMargin:isHero?'0px':'400px 0px'});
   mediaObserver.observe(box);
 }else{
   inView=true;autoplay();
 }
 rmq.addEventListener('change',function(e){
   if(e.matches)v.pause();
   else autoplay();
 });
 v.addEventListener('play',sync);
 v.addEventListener('pause',sync);
 v.addEventListener('error',function(){
   box.classList.remove('is-playing');
   if(b)b.hidden=true;
 });
 if(b){
   sync();
   b.addEventListener('click',function(){
     if(v.paused){v.removeAttribute('data-paused');play()}
     else{v.setAttribute('data-paused','');v.pause()}
   });
 }
});
/* spbar: hidden on the first screen; shows after the hero shortcuts scroll away */
var qk=d.querySelector('.quick,.hero-btns'),sb=d.querySelector('.spbar');
if(qk&&sb){var sbT=0;function sbSync(){
  sbT=0;
  var rect=qk.getBoundingClientRect();
  sb.classList.toggle('is-hidden',rect.bottom>(hd?hd.offsetHeight:0));
}
sb.classList.add('is-hidden');
sbSync();window.addEventListener('scroll',function(){if(!sbT)sbT=requestAnimationFrame(sbSync)},{passive:true});window.addEventListener('resize',sbSync)}
/* map pins */
var pins=[].slice.call(d.querySelectorAll('[data-pin]'));
function setPin(pin,open,pinned){
  pin.classList.toggle('open',open);
  pin.toggleAttribute('data-pinned',pinned);
  pin.querySelector('.map-pin-btn').setAttribute('aria-expanded',open);
  d.body.classList.toggle('map-open',pins.some(function(p){return p.hasAttribute('data-pinned')}));
}
function closePins(ex,restore){
  pins.forEach(function(p){
    if(p===ex||!p.classList.contains('open'))return;
    var opener=p.querySelector('.map-pin-btn');
    if(restore&&(p.hasAttribute('data-pinned')||p.contains(d.activeElement)))opener.focus({preventScroll:true});
    setPin(p,false,false);
  });
}
var hover=window.matchMedia('(hover: hover) and (min-width: 821px)');
var sheet=window.matchMedia('(max-width: 820px)');
pins.forEach(function(p){
  var b=p.querySelector('.map-pin-btn'),x=p.querySelector('[data-pop-close]');
  b.addEventListener('click',function(e){
    e.stopPropagation();
    var open=!p.hasAttribute('data-pinned');
    closePins(p);
    setPin(p,open,open);
    if(open&&sheet.matches)x?.focus({preventScroll:true});
    else if(open&&e.detail===0)p.querySelector('.map-pop a')?.focus({preventScroll:true});
  });
  p.addEventListener('mouseenter',function(){
    clearTimeout(p._lt);
    if(!hover.matches||pins.some(function(pin){return pin.hasAttribute('data-pinned')}))return;
    closePins(p);
    setPin(p,true,false);
  });
  p.addEventListener('mouseleave',function(){
    if(!hover.matches||p.hasAttribute('data-pinned'))return;
    p._lt=setTimeout(function(){
      if(!p.hasAttribute('data-pinned')&&!p.querySelector('.map-pop').contains(d.activeElement))setPin(p,false,false);
    },120);
  });
  if(x)x.addEventListener('click',function(e){e.stopPropagation();closePins(null,true)});
});
d.addEventListener('click',function(e){if(!e.target.closest('[data-pin]'))closePins()});
/* lazy images: hold transparent until decoded, then dissolve in (WAAPI, so component transitions stay untouched) */
[].slice.call(d.querySelectorAll('img[loading="lazy"]:not([data-soup-img])')).forEach(function(im){if(im.complete)return;im.classList.add('img-wait');
 function done(){im.classList.remove('img-wait');if(!reduce&&im.animate)im.animate([{opacity:0},{opacity:1}],{duration:cssMs('--dur-4',560),easing:cssEase()})}
 im.addEventListener('load',done,{once:true});im.addEventListener('error',function(){im.classList.remove('img-wait')},{once:true})});
/* ingredient categories are disclosures that can be selected again after resetting. */
var ingredients=d.querySelectorAll('[data-zk]');
var groups=d.querySelectorAll('.zk-group');
ingredients.forEach(function(button){
  button.addEventListener('click',function(){
    var category=button.dataset.zk;
    if(button.getAttribute('aria-pressed')==='true')category='all';
    ingredients.forEach(function(option){option.setAttribute('aria-pressed',option.dataset.zk===category)});
    groups.forEach(function(group){group.hidden=category!=='all'&&group.dataset.cat!==category});
  });
});
/* SP: each ingredient category shows 6, the rest open from the button */
d.querySelectorAll('.zk-more').forEach(function(btn){
  btn.addEventListener('click',function(){
    var group=btn.closest('.zk-group');
    var open=group.classList.toggle('is-open');
    btn.setAttribute('aria-expanded',open?'true':'false');
    btn.textContent=open?'閉じる':'もっと見る';
    if(open)group.querySelectorAll('.zk-extra').forEach(function(el){el.classList.add('is-in')});
  });
});
/* filtered lists (食材図鑑 / 店舗リスト): items that come back arrive with a short rise instead of popping in */
function enter(list){if(reduce||!list.length||!list[0].animate)return;list.slice(0,16).forEach(function(el,k){el.animate([{opacity:0,transform:'translateY(8px)'},{opacity:1,transform:'none'}],{duration:cssMs('--dur-3',320),delay:k*18,easing:cssEase(),fill:'backwards'})})}
if('MutationObserver' in window){var fT=0,fq=[];new MutationObserver(function(ms){ms.forEach(function(m){var el=m.target;if(m.oldValue!==null&&!el.hidden&&el.matches('.zk-group,.slist li,.area-stores'))fq.push(el)});
  clearTimeout(fT);fT=setTimeout(function(){var out=[];fq.forEach(function(el){var cards=el.querySelectorAll('.zk-card,.area-stores>li');if(cards.length)out=out.concat([].slice.call(cards));else out.push(el)});fq=[];enter(out.filter(function(el){return !el.classList.contains('rv')}))},0)})
 .observe(d.body,{subtree:true,attributes:true,attributeFilter:['hidden'],attributeOldValue:true})}
})();
"""

def head(title, desc, fonts_href, extra_css):
    return f'''<!doctype html>
<html lang="ja" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="color-scheme" content="only light">
<script>document.documentElement.className=document.documentElement.className.replace('no-js','js')</script>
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

# ---------- F v2（2026-12-04）：写真つきお品書き・店舗カード ----------
def f2_soup_menu():
    out = []
    for i, s in enumerate(ALL_SOUPS):
        sel = "true" if i == 0 else "false"
        heat = "".join('<i class="on"></i>' if k < s["heat"] else "<i></i>" for k in range(4))
        kana = f'<span class="om-kana">{s["kana"]}</span>' if s["kana"] else ""
        mark = '<span class="f2-mark">人気</span>' if s["badge"] else ""
        out.append(
            f'<button type="button" role="tab" class="f2-om" id="tab-{s["key"]}" aria-selected="{sel}" aria-controls="soup-panel" data-soup="{i}">'
            f'<span class="f2-om-pic"><img src="{IMG}{s["img"]}" alt="" loading="lazy"></span>'
            f'<span class="f2-om-row"><span class="om-no">{KANJI_NUM[i]}</span>'
            f'<span class="f2-om-v"><span class="om-name">{s["name"]}</span>{kana}</span>'
            f'<span class="om-heat" aria-label="辛さ{s["heat"]}">{heat}</span></span>{mark}</button>')
    return "\n".join(out)

F2_STORE_PH = ["brandbook/store-kobe.jpg", "round2/bright-bowls.jpg", "clean/store-wash.jpg",
               "round2/yellow-hands.jpg", "round2/lift-noodle.jpg", "round2/overhead-noodle.jpg"]

def f2_area_tabs():
    out = []
    for i, a in enumerate(STORE_AREAS):
        n = _open_count(a["stores"])
        sel = "true" if i == 0 else "false"
        out.append(f'<button type="button" class="f2-area" role="tab" aria-selected="{sel}" data-f2-area="{a["key"]}">{a["name"]}<small>{n}</small></button>')
    return "".join(out)

def f2_store_cards():
    out = []
    k = 0
    for a in STORE_AREAS:
        for name, addr in a["stores"]:
            if _is_prep(addr):
                continue
            ph = F2_STORE_PH[k % len(F2_STORE_PH)]
            k += 1
            full = FULL_ADDR.get(name, _addr_text(addr))
            out.append(
                f'<li class="f2-store" data-area="{a["key"]}"><a href="{_maps_url(name, addr)}" target="_blank" rel="noopener">'
                f'<span class="f2-store-ph"><img src="{IMG}{ph}" alt="" loading="lazy"></span>'
                f'<span class="f2-store-b"><b>{name}</b><span class="f2-store-ad">{full}</span>'
                f'<span class="f2-store-h">11:00–22:00<small>（店舗により異なります）</small></span>'
                f'<em>Googleマップで見る{EXT_ICO}</em></span></a></li>')
    return "".join(out)
