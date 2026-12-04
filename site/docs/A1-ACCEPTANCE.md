# A1 本地验收

日期：2026-12-04。工作目录：`site/`。Node `v22.23.4`（仅本次命令前置 `PATH=/opt/homebrew/opt/node@22/bin:$PATH`）。未发布、未推送。

## 结果

继承 `SITE_MODE=local-preview` 时，`npm run build` 使用 Astro `production` 模式，只写入 `dist/`。当时 `dist-preview/` 不存在。默认产物为 6 个日文页加 `404.html`。`npm run build:preview` 使用 `local-preview`，写入 `dist-preview/`，12 个日文和中文页加 `404.html`。

门店、社会责任、资讯三个页面已有标题和空态。主导航顺序为菜单、门店、品牌、社会责任、资讯；Logo 回到当前语言首页。菜单用 `details` / `summary` 展开四个现有锚点。联系页、政策页、英文页、资讯分类和详情未生成，页面里没有这些链接。首页仍保留 `#stores`、`#news`、`#contact`、`#social-links`，联系入口仍是首页 `#contact`。

## 命令与退出码

| 命令 | 退出码 |
| --- | --- |
| `npm run check` | 0（诊断 0 error / 0 warning / 0 hint） |
| `SITE_MODE=local-preview npm run build` | 0 |
| `npm run build:preview` | 0 |
| `npm run smoke` | 0（单元测试 16 通过，随后打印 `smoke ok`） |

`npm run check` 的 stderr 出现过一次沙箱 `EPERM`，路径在工作区外的 Cursor 语言包文件。检查随后完成，退出码为 0。未为此申请工作区外权限。

构建前已删除 `dist/` 与 `dist-preview/`。污染环境构建结束后：`dist/` 有 7 个 HTML，`dist-preview/` 不存在。预览构建为 13 个 HTML。

## 地址

`npm run preview:dist` 在 `PORT=4411` 上的状态：`/`、`/menu/`、`/about/`、`/stores/`、`/sustainability/`、`/news/` 为 200；`/zh/`、`/en/`、`/contact/`、`/news/category/opening/` 为 404。

`npm run preview` 在 `PORT=4412` 上的状态：`/`、`/zh/`、`/zh/menu/`、`/zh/about/`、`/zh/stores/`、`/zh/sustainability/`、`/zh/news/` 为 200；`/en/`、`/privacy/`、`/terms/` 为 404。

默认端口 4321 已被占用，所以这两次使用了 `PORT`。冒烟测试另外用同一静态服务器检查了尾斜杠、自定义 404、语言切换、旧菜单锚点、主导航顺序、空态、无虚构记录和草稿。

## 未执行

没有打开图形浏览器，因此没有视口、截图，也没有实际按下键盘 Enter 或触屏。菜单展开控件是不依赖脚本的 `summary`。本机静态预览不能代替华为浏览器或中国大陆网络实测。
