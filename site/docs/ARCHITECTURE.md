# 张亮麻辣烫日本官网｜第一阶段架构

本阶段交付可在本地构建和验收的官网骨架。范围以 [PROJECT.md](PROJECT.md) 为准。实现由外部工具在隔离目录完成，由小幽验收后再纳入 `site/`。对外只转交 [BUILD-HANDOFF.md](BUILD-HANDOFF.md)，本文件供项目内部使用。

## 架构决策

- Astro + TypeScript，静态生成 HTML。普通 CSS 和 CSS 变量负责基础排版、容器和组件样式。第一阶段的视觉以排版、层级和留白满足阅读为准。客户定稿后，再替换区块的构图、媒体和局部样式。
- 页面、路由、语言和数据各自有明确入口。页面负责组合区块，布局负责全站外壳，区块接收已经按语言和发布状态筛选的数据。菜单、门店和新闻在构建时读取，不需要浏览器请求内容接口。
- 本地预览允许日文、简体中文和标明身份的虚构数据。默认构建采用正式内容筛选规则，只生成日文和已审批内容。本阶段这个产物也只用于本地验收。两个产物使用不同目录，均带 `noindex`。
- 客户 Demo 独立保留。正式站沿用信息结构、稳定锚点和经确认的素材；B/C 的页面结构与样式在选定方案后按区块迁移。第一阶段依赖范围为 Astro、TypeScript 和本地检查所需的工具。

## 页面与区块映射

日文使用无前缀地址，页面标记 `lang="ja"`。预览的简体中文使用 `/zh/` 前缀，页面标记 `lang="zh-CN"`。每个页面有稳定的逻辑键，语言切换按同一键找已生成的对应页。所有导航、面包屑、跨页锚点和语言链接从同一套路由信息生成。

| 页面键 | 日文地址 | 简体中文预览地址 | 第一阶段内容 |
| --- | --- | --- | --- |
| `home` | `/` | `/zh/` | 首屏媒体位、汤底 `#soup`、食材与品牌卖点 `#kodawari`、吃法 `#howto`、品牌故事 `#story`、门店 `#stores`、新闻 `#news`、社媒 `#social-links`、加盟及联系 `#contact`。 |
| `menu` | `/menu/` | `/zh/menu/` | 汤底 `#menu-soup`、食材图鉴 `#zukan`、吃法 `#howto`、过敏原信息占位 `#allergy`。首页汤底项按稳定 ID 链到菜单对应条目。 |
| `about` | `/about/` | `/zh/about/` | 品牌介绍 `#brand`、沿革 `#history`、社会行动 `#social`、公司信息 `#company`。各区块可在数据待确认时呈现简洁空态。 |
| `notFound` | Astro 生成 `404.html` | 同一个日文错误页 | 访问未知地址收到 HTTP 404，显示清楚的提示和指向 `/` 的链接。 |

- **首页。** B/C 已有视频首屏、汤底切换、食材散开、牛骨汤说明、吃法、品牌故事、门店、新闻、社会行动和加盟。骨架把牛骨汤说明的内容位并入 `#kodawari`，把社会行动正文放在品牌页 `#social`，把原来分布在新闻和页脚附近的社媒入口集中到 `#social-links`。主页保留可阅读的汤底摘要和门店列表，暂用静态列表呈现。 [B 首页](../../design-demo/_src/b_index.html) · [C 首页](../../design-demo/_src/c_index.html)
- **菜单。** B/C 已有四个菜单锚点和食材分类。沿用区块顺序及链接语义，先以静态条目展示。吃法从同一份本地化内容读取，首页取摘要。过敏原区块仅显示本地化状态提示，待核实数据后再设计正式表格。 [菜单模板](../../design-demo/_src/b_menu.html) · [内容生成](../../design-demo/_src/shared.py)
- **品牌。** B/C 均有历程、社会行动及公司表。沿用结构和已存在的主要锚点。品牌数量、沿革年份和运营主体待确认，第一阶段用空态承接。 [品牌模板](../../design-demo/_src/c_about.html)
- **导航。** 门店、新闻和联系分别指向当前语言的首页锚点。尚无目标的外部入口显示状态文字。原 Demo 的 `href="#"`、占位邮箱和 `data-wip` 不进入实现。门店独立页、新闻列表及详情、英文路由均待确认，第一阶段路由表中无对应条目。 [Demo 导航和联系入口](../../design-demo/_src/shared.py)

## 内容与数据契约

共用 `Locale` 为 `ja` 和 `zh-CN`。`approval` 统一使用 `sample`、`draft`、`approved`。本地预览读取适用语言的 `sample` 和 `approved`，并为样例提供可见文字标签。默认构建仅读取 `approved` 中有当前语言文案的记录。`draft` 在两个目标中均不渲染。缺少译文时跳过该条记录，区块为空则展示当前语言的空态。内容筛选在构建时完成，原始记录留在源码目录。

| 实体 | 稳定字段和约束 | 消费位置 |
| --- | --- | --- |
| `MenuItem` | `id` 为唯一小写连字符标识，`kind` 为 `broth` 或 `dry`，`approval`，`translations` 含 `name` 与可选 `summary`、`heatLabel`。条目锚点为 `item-{id}`。辣度未核实可省略。 | 首页汤底摘要与同语言菜单条目使用相同 ID。每条首页链接都能找到菜单里的目标元素。 |
| `Ingredient` | `id`，`categoryId`，`approval`，`translations` 含 `name` 与可选 `summary`。分类显示名称从语言文案查找，食材图鉴与动效素材清单可引用同一个 ID。 | 菜单食材图鉴。首页复用食材标识，展示与动效所选条目可独立编排。 |
| `Store` | `id`，`regionId`，`status` 为 `open`、`planned`、`closed` 或 `unknown`，`approval`，`translations` 含 `name` 与可选 `address`，可选 `mapUrl`。地区和状态标签本地化；地图链接仅在数据获批且为有效 HTTPS 地址时显示。 | 首页 `#stores`。营业状态和门店审批状态各自独立。阶段一虚构门店使用 `unknown`，不展示营业时间、地址或地图。 |
| `NewsEntry` | `locale`，该语言内唯一的 `slug`，`publishedAt` 为有效的 `YYYY-MM-DD` 日期，`title`，`approval`，可选 `summary`。Markdown 可承接未来正文。本阶段首页只读已筛选的摘要，按日期降序，同日按 `slug` 排序。 | 首页 `#news`。新闻条目当前没有详情链接。 |

菜单、食材、门店先用带类型的本地数据，新闻用 Astro 内容集合读取本地 Markdown。校验重复 ID、同语言重复 slug、枚举和日期，发现无效记录时给出有定位信息的错误。增加一条有独立标题的虚构新闻草稿，作为排除测试的输入。品牌文案、吃法步骤、分类名、空态和导航文案集中存放，使用语言键和逻辑页键引用。价格、数量宣称、营业时间和过敏原暂不设公共输出字段。Demo 的汤底键、食材分类和门店地区可作为内部迁移参考，源代码里的价格、状态、历史数字及外部链接须逐项核对。 [Demo 数据和标注](../../design-demo/_src/shared.py) · [演示清理脚本](../../design-demo/_src/client_clean.py)

## 目录与组件职责

```text
site/
  docs/                  项目说明、内部架构、独立转交稿
  README.md              固定 Node LTS、命令、输出目录和验收方法
  package.json           npm 命令、依赖和 Node 版本要求
  package-lock.json      依赖锁定
  astro.config.mjs       静态输出和目录索引配置
  tsconfig.json          TypeScript 检查设置
  src/
    pages/               [...path].astro 和 404.astro
    site/                routes.ts、build-target.ts
    layouts/             SiteLayout.astro
    components/site/     SiteHeader、LanguageLinks、Breadcrumbs、SiteFooter
    components/pages/    HomePage、MenuPage、AboutPage
    components/sections/ 首屏、汤底、食材、吃法、简介、门店、新闻等区块
    i18n/                日中对应文案、分类和状态标签
    data/                契约、菜单、食材、门店、供页面使用的筛选函数
    content/news/        两种语言的虚构新闻样例
    content.config.ts    新闻字段校验
    styles/              base.css、tokens.css
  tests/                 构建产物的浏览器冒烟检查
```

- 路由入口用 `getStaticPaths` 从路由表生成启用的页面，根路由使用空 rest 参数。共享布局接收 `locale`、页面键、标题和描述，提供跳到主内容的链接、页头导航、`main` 和页脚。内页的面包屑使用同一套路由。语言链接只在当前构建有对应页时出现。阶段一可用直接可见的原生链接，避免给移动导航增加脚本依赖。 [Astro 静态路由](https://docs.astro.build/en/guides/routing/) · [Astro 404 页面](https://docs.astro.build/en/basics/astro-pages/#custom-404-error-page)
- 页面组件决定区块顺序，区块负责可见标题、列表、媒体位、空态和样式。各语言使用相同区块和锚点。系统字体、基础网格、颜色和间距放在全局 CSS 变量里，各块独立持有构图。首屏和碗的媒体位用两个独立组件预留固定比例，纯 CSS 即可显示占位。
- **定稿后迁移。** 首屏媒体组件接获批的视频和封面，负责播放、暂停和失败回退。碗场景可复用 40 帧 WebP、首帧回退、近视口加载和桌面滚动进度映射。桌面停留、食材轨迹、圆环和手机动效在选定方案下逐个验收。碗场景的脚本只随该区块接入，慢网、加载失败、脚本关闭和减少动态效果时保留静态内容与菜单入口。本阶段两个媒体位都只用静态占位。 [Demo 帧清单](../../design-demo/_src/shared.py#L145) · [Demo 滚动与视频逻辑](../../design-demo/_src/shared.py#L1212)

## 构建、预览和验收

| 命令 | 契约 |
| --- | --- |
| `npm run dev` | 本机开发预览，明确使用 `local-preview` 构建模式。 |
| `npm run check` | 运行 Astro 类型和模板检查，错误返回非零退出码。 |
| `npm run build` | 默认静态构建，输出 `dist/`。阶段一只生成日文，发布筛选只读 `approved` 内容；没有合格记录时显示空态。未知模式使用同一默认筛选。 |
| `npm run build:preview` | 以明确的 `local-preview` 模式构建，输出 `dist-preview/`，包含六个语言页面和带标签的虚构样例。 |
| `npm run preview` | 只在本机回环地址提供 `dist-preview/`。README 另外写明如何在本机检查 `dist/`。 |
| `npm run smoke` | 针对两套已构建产物运行检查。可由测试启动本机静态预览，输出实际通过、失败和未运行项。 |

必须显式匹配 `local-preview` 模式才能启用预览语言和样例。以构建模式统一选择路由和内容，避免导航单独判断。验收两份静态产物均使用支持目录索引和自定义 404 的本地静态服务。测试在本机运行，须直接请求深层路径，避免客户端回退掩盖缺失页面。基础命令顺序为 `npm ci`、`npm run check`、`npm run build`、`npm run build:preview`、`npm run smoke`。Node LTS、npm 和 Astro 的实际版本由实现时锁定并记录。 [Astro CLI](https://docs.astro.build/en/reference/cli-reference/) · [构建模式](https://docs.astro.build/en/guides/environment-variables/#setting-environment-variables)

| 编号 | 执行用例 | 通过条件 |
| --- | --- | --- |
| A1 | 从干净的项目目录按锁文件安装，执行检查和两个构建 | 命令退出码为 0，分别生成 `dist/` 和 `dist-preview/`，均有 `404.html`。 |
| A2 | 对预览产物直接访问六个内容地址 | 均返回 200，各页有本地化标题和说明、一个主标题、正确的 `lang`。每组日中页面双向切换到同一逻辑页。关闭脚本后仍可读取主内容、使用主导航。 |
| A3 | 点首页汤底、菜单跳转和门店／新闻／联系导航 | 同语种 URL 及目标元素匹配，菜单四个锚点可直接访问，品牌页沿革、社会行动、公司锚点存在。页面没有借助 `#`、占位邮箱或无目标按钮。 |
| A4 | 直接访问随机不存在的地址，然后从错误页返回 | HTTP 状态为 404，显示错误提示，错误页首页链接可达。 |
| A5 | 在 320px、390px 视口检查六个页面，并用桌面和手机尺寸做键盘测试 | 无横向页面溢出，文本和链接可用。Tab 可进入跳转链接、导航和语言入口，焦点可见，Enter 能访问目标。 |
| A6 | 对照两份产物的语言和数据 | 预览有带标识的虚构样例，默认产物的三条日文路由返回 200，三条中文路由返回 404，无中文切换链接和样例内容。两份产物均排除虚构草稿，筛选后无记录时显示空态，均有 `noindex`，均无 canonical、`hreflang` 和 sitemap。 |
| A7 | 拦截非本地请求并检查媒体、控制台和页面反馈 | 构建页面可离线浏览；两个独立媒体位、文本和入口可见；无异常请求、页面错误、模拟过敏原、价格或营业信息。减少动态效果时仍可完整浏览。 |

优先用 Playwright 做可以重复的路由、布局和键盘检查。另用只存在于测试输入中的虚构记录验证 `approved` 能进入默认结果、缺译文会跳过。人工看 320px、390px 和桌面截图，记录媒体占位的阅读顺序与视觉层级。Demo 的截图脚本依赖固定环境，且会强制显示入场元素，只作截图参考。验收交付保留命令、退出结果、用例明细和截图，失败和未执行分别记录。 [Demo 截图脚本](../../design-demo/_qa/capture.cjs)

## 实施切分与待确认

| 顺序 | 实施工作 | 当步核对 |
| --- | --- | --- |
| 1 | 在隔离目录搭建 npm、Astro、TypeScript、静态路由及布局。确定共享导航和语言链接规则。 | 能构建并直接打开日文和中文预览的页面外壳及 404。 |
| 2 | 增加本地化文案、内容契约、虚构样例和审批筛选。 | 两个构建目标的路由和样例差异可用静态产物验证。 |
| 3 | 接上区块、锚点、首页到菜单的 ID 关联、媒体位和移动样式。 | 两语种链接、空态、键盘操作和小屏布局可验收。 |
| 4 | 运行 A1–A7，交付实现源码、锁文件、README、测试和真实结果。 | 小幽在隔离环境复验及审阅内容边界后，再把验收通过的文件落入 `site/`。 |

待确认事项包括 B/C 视觉、正式语言范围、门店和新闻是否有独立页、CMS 及内容维护人、主机、正式域名和线上 URL。真实菜单、品牌及公司声明、门店、新闻、过敏原、社媒和联系渠道需审批，正式视频与图片须确认授权。第一阶段可以先完成本地骨架，正式发布另行验收。
