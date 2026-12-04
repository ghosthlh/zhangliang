# 餐饮品牌官网骨架

本地可构建的双语静态站点。页面使用虚构名称「飲食店のプレビュー / 餐饮品牌预览」，只供本机查看。正式视觉还没有选定，当前是中性排版，方便以后替换区块。

## 环境

验收使用已安装的 Node.js **v22.23.4**（`/opt/homebrew/opt/node@22/bin/node`）和 Astro **7.4.14**。没有改系统默认的 `node`。Astro 7.4.14 需要 Node `>=22.23.4`。

如果终端里的 `node` 仍指向 Node 20，先把 Node 22 放到 PATH 前面：

```bash
export PATH="/opt/homebrew/opt/node@22/bin:$PATH"
node -v
```

依赖只从 npm 官方注册表安装，版本锁在 `package-lock.json`。不要做全局安装。

```bash
npm ci --registry https://registry.npmjs.org/
```

## 命令

| 命令 | 行为 |
| --- | --- |
| `npm run dev` | 用 `local-preview` 在 `127.0.0.1:4321` 启动开发预览。 |
| `npm run check` | 运行 Astro 类型和模板检查。 |
| `npm run build` | 输出 `dist/`。只有日文三页和自定义 404。没有已审批记录时，列表显示日文空态。 |
| `npm run build:preview` | 输出 `dist-preview/`。日文和简体中文各三页，加上自定义 404，并包含带标识的虚构记录。 |
| `npm run preview` | 在 `127.0.0.1:4321` 提供 `dist-preview/`。 |
| `npm run preview:dist` | 在 `127.0.0.1:4321` 提供 `dist/`。端口占用时用 `PORT=4322 npm run preview:dist`。 |
| `npm run smoke` | 先跑数据与路由测试，再检查两套已生成的产物。失败时退出码非 0。 |

`SITE_MODE=local-preview` 才会生成中文页和 `sample` 记录。不设置，或其他任何值，都按默认模式处理。两种模式都排除 `draft`。两套产物都带 `noindex`，不生成 canonical、hreflang 或 sitemap。

构建脚本设置了 `ASTRO_TELEMETRY_DISABLED=1`，避免 Astro 向外发送遥测。

## 浏览

预览构建：

```bash
npm run preview
```

打开 `http://127.0.0.1:4321`。服务只监听本机回环地址。`/menu/` 这类目录会返回 `index.html`；未知地址返回 HTTP 404 和日文错误页，页内有指向 `/` 的链接。

默认构建：

```bash
npm run preview:dist
```

## 内容

结构化记录在 `src/data/records.ts`，新闻在 `src/content/news/`。筛选发生在构建时，原始数据不会变成浏览器接口。样例在日文显示「架空のサンプル」，在简体中文显示「虚构示例」。

首页汤底链接到同语言菜单的 `#item-{id}`。门店、新闻、联系入口指向同语言首页锚点。没有目的地的社媒、加盟、联系和过敏原只显示文字，不放空链接、外链、表单或邮箱。价格、营业时间和具体过敏原本阶段不写。

`kind=dry` 的菜单记录可以进入数据层，但这一阶段页面只展示汤底，干货没有独立区块。

## 替换边界

正式设计可以替换 `src/styles/global.css` 和 `src/components/sections/`。路由、语言模式和内容筛选在 `src/site/` 与 `src/data/`。首屏和碗场景是两个独立占位，视频、滚动动画和地图不在这一阶段。
