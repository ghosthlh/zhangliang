# -*- coding: utf-8 -*-
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
import shared as S

OUT = sys.argv[1] if len(sys.argv) > 1 else ".."
B = os.path.dirname(os.path.abspath(__file__))

DIRS = {
 "a": dict(folder="A_yuge", name="湯気と和紙",
           fonts="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&family=Noto+Sans+JP:wght@400;500&display=swap"),
 "b": dict(folder="B_shokudo", name="街の食堂",
           fonts="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;700&family=Noto+Sans+JP:wght@400;500&display=swap"),
 "c": dict(folder="C_mincho", name="余白と明朝",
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
            out.append(f'<a class="s-card rv" style="--d:{i}" href="#"><span class="s-img"><img src="{S.IMG}{img}" alt="" loading="lazy"></span><span class="s-body"><span class="s-ttl">{ja}</span><span class="s-txt">{txt}</span><span class="s-more">詳しく見る</span></span></a>')
        elif d == "c":
            kan = "一二三"[i]
            out.append(f'<a class="s-card rv" style="--d:{i}" href="#"><span class="s-kan" aria-hidden="true">{kan}</span><span class="s-img"><img src="{S.IMG}{img}" alt="" loading="lazy"></span><span class="s-en">{en}</span><span class="s-ttl">{ja}</span><span class="s-txt">{txt}</span><span class="s-more">詳しく見る</span></a>')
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
                       f'<span class="tl-img"><img src="{S.IMG}{img}" alt="" loading="lazy"></span><div class="tl-b"><h3>{t}</h3><p>{s}</p></div></li>')
        else:
            out.append(f'<li class="rv" style="--d:{i}"><span class="yr">{y}</span><div class="tl-b"><h3>{t}</h3><p>{s}</p></div></li>')
    return "\n".join(out)

def render(d, page):
    cfg = DIRS[d]
    css = open(os.path.join(B, f"{d}.css"), encoding="utf-8").read()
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
        "HEADER": S.header(home=home, about="about.html", en=en),
        "FOOTER": S.footer(home="index.html#" if page != "index" else "#"),
        "SCRIPTS": S.scripts(),
        "SOUP_TABS": S.soup_tabs(), "SOUP_MENU": S.soup_menu_items(), "SOUP_BOARD": S.soup_menu_board(), "SOUP_PIC_TABS": S.soup_pic_tabs(), "SOUP_IMGS": S.soup_imgs(),
        "SCATTER": S.scatter_items(), "MAP": S.japan_map(),
        "NEWS": S.news_cards(), "INSTA": S.insta_grid(),
        "HEAT": "<i></i>" * 4,
        "SOCIAL_CARDS": social_cards(d), "SOC_MINI": soc_mini(),
        "HISTORY_A": history(d), "HISTORY": history(d), "HISTORY_NOTE": S.HISTORY_NOTE,
        "SOUP_MENU_ROWS": S.soup_menu_rows(), "SOUP_PHOTO_MENU": S.soup_photo_menu(), "HEAT_STEPS": S.heat_steps_html(), "HEAT_SCALE": S.heat_scale_html(), "MILD_COMBO": S.MILD_COMBO,
        "ZUKAN": S.zukan_items(), "ALLERGEN": S.allergen_rows(),
        "COMPANY": S.company_rows(), "IMG": S.IMG,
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
    os.makedirs(os.path.join(OUT, cfg["folder"]), exist_ok=True)
    p = os.path.join(OUT, cfg["folder"], f"{page}.html")
    open(p, "w", encoding="utf-8").write(html)
    return p

if __name__ == "__main__":
    which = sys.argv[2] if len(sys.argv) > 2 else "abc"  # D案は廃止
    for d in which:
        for page in ("index", "about", "menu"):
            if os.path.exists(os.path.join(B, f"{d}_{page}.html")):
                print(render(d, page))
