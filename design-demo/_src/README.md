# 生成方法
8个页面由这些模板生成：shared.py（共用的汤底数据、食材插画、日本地图、页头页脚、交互JS）、a/b/c/d.css（各方案样式）、*_index.html / *_about.html（各方案正文）。

修改后在本目录运行： python3 build.py ..   即可重新输出到上一级的 A_yuge / B_shokudo / C_mincho / D_standard。
