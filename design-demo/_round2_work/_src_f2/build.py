# -*- coding: utf-8 -*-
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
import shared as S
import zh as ZH
import client_clean as CC

OUT = sys.argv[1] if len(sys.argv) > 1 else ".."
B = os.path.dirname(os.path.abspath(__file__))

DIRS = {
 "a": dict(folder="A_yuge", name="湯気と和紙",
           fonts="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&family=Noto+Sans+JP:wght@400;500&display=swap"),
 "b": dict(folder="B_shokudo", name="街の食堂",
           fonts="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;700&family=Noto+Sans+JP:wght@400;500&display=swap"),
 "c": dict(folder="C_mincho", name="余白と明朝",
           fonts="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@500;600&family=Zen+Kaku+Gothic+New:wght@400;500&display=swap"),
 "e": dict(folder="E_hafuhafu", name="ハフハフ",
           fonts="https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Shippori+Mincho+B1:wght@500;600&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap"),
 "f": dict(folder="F_akari", name="あかり",
           fonts="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@500;600&family=Zen+Kaku+Gothic+New:wght@400;500&display=swap"),
 "d": dict(folder="D_standard", name="信頼のスタンダード",
           fonts="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&display=swap"),
}

def social_cards(d):
    out = []
    for i, (k, ja, en, txt, img) in enumerate(S.SOCIAL):
        if d == "a":
            out.append(f'<a class="s-card rv" style="--d:{i}" href="#"><div class="s-img"><img src="{S.IMG}{img}" alt="" loading="lazy"></div><p class="s-en">{en.upper()}</p><h3>{ja}</h3><p>{txt}</p><span class="s-more">詳しく見る →</span></a>')
        elif d == "b":
            out.append(f'<article class="s-card rv" style="--d:{i}"><span class="s-img"><img src="{S.IMG}{img}" alt="" loading="lazy"></span><span class="s-body"><h3 class="s-ttl">{ja}</h3><span class="s-txt">{txt}</span></span></article>')
        elif d == "c":
            kan = "一二三"[i]
            out.append(f'<article class="s-card rv" style="--d:{i}"><span class="s-kan" aria-hidden="true">{kan}</span><span class="s-img"><img src="{S.IMG}{img}" alt="" loading="lazy"></span><h3 class="s-ttl">{ja}</h3><span class="s-txt">{txt}</span></article>')
        else:
            out.append(f'<a class="s-card s-{k} rv" style="--d:{i}" href="#"><span class="s-img"><img src="{S.IMG}{img}" alt="" loading="lazy"></span><span class="s-ttl">{ja}</span><span class="s-txt">{txt}</span><span class="s-more">詳しく見る</span></a>')
    return "\n".join(out)

def soc_mini():
    return "".join(f'<a class="soc-mini rv" style="--d:{i}" href="index.html#social"><img src="{S.IMG}{img}" alt="" loading="lazy"><span><b>{ja}</b><span>{txt[:30]}…</span></span></a>'
                   for i, (k, ja, en, txt, img) in enumerate(S.SOCIAL))

def history(d):
    out = []
    for i, (y, t, s) in enumerate(S.HISTORY):
        if d == "a":
            out.append(f'<li class="rv" style="--d:{i}"><span class="yr">{y}</span><span class="pt" aria-hidden="true"></span><div><h3>{t}</h3><p>{s}</p></div></li>')
        elif d == "b":
            ic, img = S.HISTORY_B[i]
            out.append(f'<li class="rv" style="--d:{i}"><span class="tl-node" aria-hidden="true">{S.lucide(ic)}</span><span class="yr">{y}</span>'
                       f'<span class="tl-img"><img src="{S.IMG}{img}" alt="{S.HISTORY_ALT[i]}" loading="lazy"></span><div class="tl-b"><h3>{t}</h3><p>{s}</p></div></li>')
        elif d == "c":
            img = S.HISTORY_B[i][1]
            out.append(f'<li class="rv" style="--d:{i}"><figure class="tl-photo"><img src="{S.IMG}{img}" alt="{S.HISTORY_ALT[i]}" loading="lazy"></figure>'
                       f'<div class="tl-b"><span class="yr">{y}</span><h3>{t}</h3><p>{s}</p></div></li>')
        else:
            out.append(f'<li class="rv" style="--d:{i}"><span class="yr">{y}</span><div class="tl-b"><h3>{t}</h3><p>{s}</p></div></li>')
    return "\n".join(out)

KV_TOGGLE = ('<button type="button" class="kv-toggle" data-kv-toggle aria-pressed="false">'
             '<svg class="i-pause" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>'
             '<svg class="i-play" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 5v14l12-7z"/></svg><span>動画を一時停止</span></button>')

def render(d, page, lang="ja"):
    cfg = DIRS[d]
    sd = "c" if d in "ef" else d  # E/F は C の構成（セクション・部品）をそのまま使う
    css = open(os.path.join(B, f"{d}.css"), encoding="utf-8").read()
    if d == "f" and page == "index":
        with open(os.path.join(B, "f_home.css"), encoding="utf-8") as home_css:
            css += "\n" + home_css.read()
    body = open(os.path.join(B, f"{d}_{page}.html"), encoding="utf-8").read()
    en = d == "b"
    if page == "index":
        title = "張亮麻辣燙 チョウリョウマーラータン｜自分だけの一杯を、あたたかく。"
        home = "#"
    elif page == "menu":
        title = "メニュー・食べ方｜張亮麻辣燙 チョウリョウマーラータン"
        home = "index.html#"
    else:
        title = "張亮について｜張亮麻辣燙 チョウリョウマーラータン"
        home = "index.html#"
    toks = {
        "HEADER": S.header(home=home, about="about.html", en=en, current={"menu": "menu", "about": "about"}.get(page, ""), page=page),
        "STORE_LIST": S.store_list(), "STORE_CHIPS": S.store_chips(), "AREA_LIST": S.area_accordion(), "AREA_GEO": S.area_geo_json(),
        "SOCIAL_NOTE": S.SOCIAL_NOTE, "LINE_URL": S.LINE_URL, "KV_TOGGLE": KV_TOGGLE,
        "FOOTER": S.footer(home="index.html#" if page != "index" else "#", demo=sd in "bc"),
        "SCRIPTS": S.scripts(),
        "SOUP_TABS": S.soup_tabs(), "SOUP_MENU": S.soup_menu_items(), "SOUP_BOARD": S.soup_menu_board(), "SOUP_PIC_TABS": S.soup_pic_tabs(), "SOUP_IMGS": S.soup_imgs(),
        "SCATTER": S.scatter_items(), "BOWL_FRAMES": S.bowl_frames(), "MAP": S.japan_map(),
        "NEWS": S.news_cards(), "NEWS_NOTE": S.NEWS_NOTE, "INSTA": S.insta_grid(),
        "HEAT": "<i></i>" * 4,
        "SOCIAL_CARDS": social_cards(sd), "SOC_MINI": soc_mini(),
        "HISTORY_A": history(sd), "HISTORY": history(sd), "HISTORY_NOTE": S.HISTORY_NOTE,
        "SOUP_MENU_ROWS": S.soup_menu_rows(), "SOUP_PHOTO_MENU": S.soup_photo_menu(), "HEAT_STEPS": S.heat_steps_html(), "HEAT_SCALE": S.heat_scale_html(), "MILD_COMBO": S.MILD_COMBO,
        "ZUKAN": S.zukan_items(), "ALLERGEN": S.allergen_rows(), "ALLERGEN_PREVIEW": S.allergen_preview_rows(),
        "COMPANY": S.company_rows(), "IMG": S.IMG,
        "F2_SOUP_MENU": S.f2_soup_menu(), "F2_AREA_TABS": S.f2_area_tabs(), "F2_STORE_CARDS": S.f2_store_cards(),
    }
    for k in S.ING_SVG:
        toks["ICO_" + k] = S.ing_icon(k)
    for k in S.LUCIDE:
        toks["LU_" + k] = S.lucide(k)
    for k, v in toks.items():
        body = body.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{[A-Z_a-z]+\}\}", body)
    if left:
        print("UNRESOLVED", d, page, set(left))
    desc = "張亮麻辣燙（チョウリョウマーラータン）日本公式サイト デザインデモ（" + cfg["name"] + "）"
    html = S.head(title, desc, cfg["fonts"], css) + "\n" + body
    folder = os.path.join(OUT, cfg["folder"])
    if lang == "zh":
        html = ZH.apply(html, page)
        folder = os.path.join(folder, "zh")
    if sd in "bc":
        html = CC.apply(html)
        for m in set(CC.LEFT.findall(re.sub(r"<style.*?</style>", "", html, flags=re.S))):
            print("  LEFT", d, page, lang, m)
    os.makedirs(folder, exist_ok=True)
    p = os.path.join(folder, f"{page}.html")
    open(p, "w", encoding="utf-8").write(html)
    return p

if __name__ == "__main__":
    which = sys.argv[2] if len(sys.argv) > 2 else "abc"  # D案は廃止
    for d in which:
        for page in ("index", "about", "menu"):
            if os.path.exists(os.path.join(B, f"{d}_{page}.html")):
                print(render(d, page))
                if d in "bc":
                    print(render(d, page, lang="zh"))
