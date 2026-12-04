# -*- coding: utf-8 -*-
"""全页截图压缩 + 超长拆分，便于评审"""
import os
from PIL import Image

QA = "C:/Users/a6460/Documents/Develop/张亮/design-demo/_qa"
OUT = os.path.join(QA, "review")
os.makedirs(OUT, exist_ok=True)

for f in sorted(os.listdir(QA)):
    if not f.endswith(".png"):
        continue
    path = os.path.join(QA, f)
    img = Image.open(path).convert("RGB")
    w, h = img.size
    if f.startswith("pc_"):
        tw = 880
    else:
        tw = 470
    th = int(h * tw / w)
    img = img.resize((tw, th), Image.LANCZOS)
    stem = f[:-4]
    if th > 3200:
        half = th // 2
        top = img.crop((0, 0, tw, half))
        bot = img.crop((0, half, tw, th))
        top.save(os.path.join(OUT, stem + "_a.jpg"), quality=80)
        bot.save(os.path.join(OUT, stem + "_b.jpg"), quality=80)
        print(stem, "-> a + b", top.size, bot.size)
    else:
        img.save(os.path.join(OUT, stem + ".jpg"), quality=80)
        print(stem, img.size)
