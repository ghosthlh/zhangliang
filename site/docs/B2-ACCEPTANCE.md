# B2 本地验收

日期：2026-12-04。工作目录：`site/`。Node `v22.23.4`（命令前置 `PATH=/opt/homebrew/opt/node@22/bin:$PATH`）。未部署、未发布、未推送，也没有改既有客户 Demo。未安装依赖，没有为沙箱外的语言包权限扩权。

## 结果

本地预览增加 `/en/`。日文仍无前缀。预览语言顺序是 `ja`、`en`、`zh-CN`，HTML `lang` 使用这三个值。默认构建即使继承 `SITE_MODE=local-preview`，仍只写 `dist/`，当时 `dist-preview/` 还不存在。默认产物只有日文，不含英文路由、样例、草稿、政策占位和联系演练。

预览生成日文、英文、简体中文的页面、五个分类、联系演练，以及隐私和条款占位。语言切换列出已生成的同页或同分类；当前语言不是链接。新闻详情只按 `translationKey` 链到实际有正文的译文。虚构稿 `sample-topic-one` 的日文、英文 `sample-topic-first`、中文 `sample-topic-yi` 可以互指。`sample-topic-two` 没有可发布的其他语言正文，页面上不出现语言切换。新店稿没有英文译文，语言切换只有中文，不出现 `/en/`。

英文菜单、门店和社会责任正文没有译文，页面显示同语言空态，不借用日文或中文样例。政策页仍是未批准占位，不是有效条款。联系演练仍只在预览里，完成句是 “The rehearsal is complete. Nothing was sent.”，地址不拼字段，也不写入存储。

品牌页新增 `#numbers`。首页 `#story` 里的摘要和这面数字墙使用同一份 `selectBrandStats`。源数据是空数组。缺译文、缺范围、出处、统计日期，或未获批准的记录都不会显示。两处现在都只有不含数字的空态。`#social` 仍链到同语言社会责任页。

## 命令与退出码

构建前已删除 `dist/` 和 `dist-preview/`。默认构建是带旧变量的普通命令。冒烟读取的是这两次新产物。

| 命令 | 退出码 |
| --- | --- |
| `npm run check` | 0（55 files，0 error / 0 warning / 0 hint） |
| `SITE_MODE=local-preview npm run build` | 0（`dist/`，13 页；结束后 `dist-preview/` 不存在） |
| `npm run build:preview` | 0（`dist-preview/`，49 页） |
| `npm run smoke` | 0（单元测试 23 通过，随后打印 `smoke ok`） |

`npm run check` 的 stderr 出现过一次沙箱 `EPERM`，路径在工作区外的 Cursor 语言包文件。检查随后完成，退出码为 0。未为此申请工作区外权限。

## 浏览器

临时静态服务由本轮启动，监听 `127.0.0.1` 的随机端口。预览 `60506`，默认产物 `60507`。浏览器视口由模拟覆盖测量，设备像素比按 1 记录。截图工具的画布比所设视口更宽，右侧有空白；是否横向溢出以 `documentElement.scrollWidth` 和 `clientWidth` 为准。这不是华为真机，也不是中国大陆网络。

| 页面 | 视口 | 结果 |
| --- | --- | --- |
| 英文 `/en/` | 320×640 | `innerWidth` 320，无横向溢出。导航换行。 |
| 英文 `/en/` | 390×844 | `innerWidth` 390，无横向溢出。菜单当时已展开。 |
| 英文 `/en/` | 1280×900 | `innerWidth` 1280，`clientWidth` 1265，无横向溢出。 |
| 英文 `/en/about/#numbers` | 320×640 | `lang=en`，数字墙只有空态，无横向溢出。 |
| 英文 `/en/contact/?type=franchise` | 沿用 1280 | 预选 Franchise。虚构样例填入后，在姓名栏按 Enter 进入确认，再在 “Finish rehearsal” 上按 Enter 显示未发送完成句。地址仍是原查询。 |

减少动态效果：`prefers-reduced-motion: reduce` 为真，根元素 `animation-duration` 和 `transition-duration` 都是 `0.00001s`。

断外网：对浏览器设置拦截 `http://*` 和 `https://*` 后，`https://example.com/` 的 `fetch` 失败，同一页面再取 `http://127.0.0.1:60506/favicon.svg` 仍是 200。这只说明这次浏览器拦截下的结果，不是大陆网络实测。

英文演练期间，页面里包过的 `fetch`、`XMLHttpRequest`、`sendBeacon`、`pushState`、`replaceState`、`Storage.setItem` 都是 0 次。`localStorage`、`sessionStorage` 和 cookie 为空。

菜单：在 320px 点击 “Menu sections” 后，`details.open` 为真。日文详情 `/news/sample-topic-one/` 的语言导航有 English 和简体中文。直接打开 `/en/news/sample-topic-first/` 后，标题是 “Fictional topic one｜Restaurant preview”，并链回日文和中文译文。`/news/sample-topic-two/` 没有语言导航。

默认 `http://127.0.0.1:60507/contact/?type=franchise` 只显示渠道未启用，以及不能填写、确认或发送。页脚没有隐私、条款或 English。浏览器内请求默认 `/en/`、`/privacy/`、`/terms/` 都是 404，主标题是 “ページが見つかりません”。默认 `/about/` 为 200，含 `#numbers`，不含 English。

截图文件名是 `b2-en-home-390.png`、`b2-en-home-desktop.png`、`b2-en-contact-done.png`、`b2-en-about-320.png`。它们留在浏览器工具自己的截图目录，没有写进 `dist/` 或 `dist-preview/`。复制进 `site/` 时，沙箱拒绝读取该目录，因此 `site/` 里没有这些图片。320px 首页只在当次会话里看过，没有单独的命名文件。

## 未执行

关闭脚本没有做成。调用禁用脚本后再打开英文联系页，加盟仍被预选；空表点 “Review” 仍列出缺项。这个环境没有真正停掉页面脚本。无脚本时的说明、隐藏控件和没有表单，只由预览 HTML 与冒烟测试确认。

Tab 和原生 Enter 没有做成。本轮按键工具发出的是页面键盘事件：Tab 后焦点仍停在 `body` 或原来的控件，`:focus-visible` 不成立；焦点已在菜单按钮上时，Enter 没有关上 `details`。联系演练的 Enter 是页面自己的 `keydown` 收到的，姓名栏和完成按钮当时已由点击取得焦点。可见焦点环没有在浏览器里确认。样式表里的 `:focus-visible` 由冒烟测试检查。

没有用华为真机或华为浏览器，也没有在中国大陆网络、无 VPN 的条件下访问。现有浏览器模拟不能代替这两项。

临时服务进程 `81605` 曾监听 `60506` 和 `60507`。验收写完时沙箱还不能向它发停止信号；该进程随后退出，退出码 143，两个端口不再由它占用。
