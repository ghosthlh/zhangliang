# A3 本地验收

日期：2026-12-04。工作目录：`site/`。Node `v22.23.4`（仅本次命令前置 `PATH=/opt/homebrew/opt/node@22/bin:$PATH`；未加此前缀时 shell 上的 `node` 是 v20.19.4）。未发布、未推送。未使用客户素材。未做 B1、B2。

## 结果

五个分类页在当前构建允许的语言下都会生成，空分类仍是可读空态。详情只给当前模式可见、带分类且有正文的条目。`translationKey` 用来找另一种语言的同一篇；slug 相同不会当成译文。没有对应详情页时，语言切换不出现。

首页 `#news` 最多 3 篇，并链到资讯总表。没有正文的旧摘要仍出现在总表，标题不是链接。门店 `#openings` 只用 `opening` 分类；日期旁写明是文章日期。社会责任页链到同语言 `/news/category/responsibility/`。相关资讯是同语言、同分类、不含本篇、最多 3 条。关联门店只在同语言门店页已有 `#store-{id}` 时链接。

预览原稿都是虚构样例：`sample-topic-one` 与 `sample-topic-yi` 同键不同 slug；`sample-topic-two` 有正文，中文 `sample-topic-er` 只有摘要；`sample-topic-opening` / `sample-topic-kai` 指向 `sample-store-b`；`sample-topic-one` 的 `storeId` 没有对应店卡。旧的 `sample-news-a` 仍无分类、无正文。草稿 `sample-draft-a` 即使带分类和正文也不进入两种构建。

## 命令与退出码

| 命令 | 退出码 |
| --- | --- |
| `npm run check` | 0（52 files，0 error / 0 warning / 0 hint） |
| `npm run build` | 0（`dist/`，12 页） |
| `npm run build:preview` | 0（`dist-preview/`，28 页） |
| `npm run smoke` | 0（单元测试 19 通过，随后打印 `smoke ok`） |

`npm run check` 的 stderr 出现过一次沙箱 `EPERM`，路径在工作区外的 Cursor 语言包文件。检查随后完成，退出码为 0。未为此申请工作区外权限。

构建前已删除 `dist/` 与 `dist-preview/`。默认构建是 12 个 HTML：原有 7 个加上 5 个日文分类页，没有样例详情。预览构建是 28 个 HTML：日中页面、10 个分类页，以及 5 个详情（日文三篇、中文 `sample-topic-yi` 与 `sample-topic-kai`）。冒烟测试读取的是这两次产物。

## 地址

`npm run preview:dist` 因 `127.0.0.1:4411` 已被占用而没有启动。改在 `PORT=4471` 上实际查看：`/`、`/news/`、`/news/category/opening/`、`/news/category/responsibility/`、`/stores/`、`/sustainability/` 为 200。`/news/sample-topic-one/`、`/news/sample-draft-a/`、`/news/category/`、`/zh/news/category/opening/`、`/en/` 为 404。默认首页和分类页有空态，没有「架空の話題」或「虚构」。默认 `/sustainability/` 含 `href="/news/category/responsibility/"`。默认 `/stores/` 的 `#openings` 仍是空态。

`npm run preview` 在 `PORT=4472` 上的状态：`/`、`/zh/news/`、`/news/category/product/`、`/news/category/event/`、`/news/sample-topic-one/`、`/news/sample-topic-two/`、`/news/sample-topic-opening/`、`/zh/news/sample-topic-yi/`、`/zh/news/sample-topic-kai/`、`/stores/`、`/zh/stores/`、`/sustainability/`、`/zh/sustainability/` 为 200。`/zh/news/sample-topic-er/`、`/news/sample-news-a/`、`/news/sample-draft-a/`、`/privacy/`、`/contact/` 为 404。

日文首页同时有「架空の新店予告」「架空の話題二」「架空の話題一」，没有「架空のお知らせ A」，并有到 `/news/` 的列表链接。商品分类页有话题一和话题二，没有新店预告和旧摘要；活动分类是空态。话题一详情有正文、「一覧へ戻る」、相关链接 `/news/sample-topic-two/`，语言切换指向 `/zh/news/sample-topic-yi/`，页面没有 `sample-store-missing`。话题二详情没有语言切换。新店详情链到 `/stores/#store-sample-store-b`，正文写明还没有开业日。中文新店详情链到 `/zh/stores/#store-sample-store-b`，店名是「示例门店 B」。中文资讯总表有「虚构话题二」，没有 `/zh/news/sample-topic-er/`。这些页面没有 `<script>`。

默认端口 4321 未使用。4471 与 4472 的静态服务在查看后仍在监听：沙箱拒绝结束进程 68992 和 68995。没有为此申请额外权限。

## 未执行

没有打开图形浏览器，因此没有视口、截图，也没有实际按下键盘 Enter、Tab 或触屏。分类切换、返回列表和语言链接只通过静态 HTML 与本机 HTTP 状态确认。本机静态预览不能代替华为浏览器或中国大陆网络实测。
