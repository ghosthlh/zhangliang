# A2 本地验收

日期：2026-12-04。工作目录：`site/`。Node `v22.23.4`（仅本次命令前置 `PATH=/opt/homebrew/opt/node@22/bin:$PATH`）。未发布、未推送。未接地图服务、客户资料或原版 Demo。未做 A3 及以后工单。

## 结果

`/stores/` 按当前语言的可见门店生成区域导航和分组。区域锚点是 `#region-{id}`，店卡锚点是 `#store-{id}`，`#stores-directory` 回到全量。完整名单写在 HTML 里，没有脚本。筛选用链接加上产物里的 `:target` 样式；未选中时两组都在。预览包含一期 `sample-region-a` / `sample-store-a`，以及 `sample-region-b` / `sample-store-b`。两家样例都是 `unknown`，没有地址、电话、地图链接或账号。地图只有本地占位，文案写明画面、标记和经纬度尚未接入。`#openings` 仍是空态，没有资讯分类链接。

社会责任页有 `food-safety`、`environment`、`community` 三个图文位。首页 `#responsibility` 使用同一份筛选结果。预览显示带「架空のサンプル／虚构示例」的短说明，长文位置写明正文尚未提供。默认构建这三个位置只有主题名和空态，没有虚构说明。`/about/#social` 仍是空态，并链到已生成的社会责任页。`#social-links` 仍是社媒状态。

## 命令与退出码

| 命令 | 退出码 |
| --- | --- |
| `npm run check` | 0（诊断 0 error / 0 warning / 0 hint） |
| `SITE_MODE=local-preview npm run build` | 0 |
| `npm run build` | 0 |
| `npm run build:preview` | 0 |
| `npm run smoke` | 0（单元测试 17 通过，随后打印 `smoke ok`） |

`npm run check` 的 stderr 出现过一次沙箱 `EPERM`，路径在工作区外的 Cursor 语言包文件。检查随后完成，退出码为 0。未为此申请工作区外权限。

构建前已删除 `dist/` 与 `dist-preview/`。继承 `SITE_MODE=local-preview` 的默认构建结束后：`dist/` 有 7 个 HTML，`dist-preview/` 不存在。随后的普通 `npm run build` 仍是 7 个 HTML。预览构建为 13 个 HTML。冒烟测试读取的是这两次最终产物。

## 地址

`npm run preview:dist` 在 `PORT=4411` 上的状态：`/`、`/menu/`、`/about/`、`/stores/`、`/sustainability/`、`/news/` 为 200；`/zh/`、`/en/`、`/contact/`、`/news/category/opening/` 为 404。默认 `/stores/` 有地图未接入说明和空态，没有「サンプル店舗」。默认 `/sustainability/` 有三个主题锚点，没有「架空の」。

`npm run preview` 在 `PORT=4412` 上的状态：`/`、`/zh/`、`/zh/menu/`、`/zh/about/`、`/zh/stores/`、`/zh/sustainability/`、`/zh/news/` 为 200；`/en/`、`/privacy/`、`/terms/` 为 404。日文 `/stores/` 同时含两组区域、两张店卡、全量链接、地图占位和新店预告空态，页面没有 `script` 或 `button`。日文首页 `#responsibility` 与 `/sustainability/` 含同一组三句虚构短说明；首页店名指向 `/stores/#store-sample-store-b`。社会责任页没有 `/news/category/`。

默认端口 4321 未使用。这两次预览结束后已停止。冒烟测试另外用同一静态服务器检查了尾斜杠、自定义 404、语言切换、旧锚点、主导航、样例隔离、店卡锚点、三项摘要和区域样式选择器。

## 未执行

没有打开图形浏览器，因此没有视口、截图，也没有实际按下键盘 Enter、Tab 或触屏。区域选中后隐藏其他组、以及 `#stores-directory` 恢复全量，只确认了 HTML 全量名单和构建 CSS 中的 `:target` 规则，没有在浏览器里看隐藏结果。本机静态预览不能代替华为浏览器或中国大陆网络实测。
