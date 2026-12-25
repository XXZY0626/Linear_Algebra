# GitHub Pages 日常维护准则

面向本仓网站 [https://xxzy0626.github.io/Linear_Algebra/](https://xxzy0626.github.io/Linear_Algebra/)：给人与 Agent 读的**活文档**。准则会随版本改，请改完后更新本文件；站点故障、踩坑、发布变更往文末「问题与版本记录」追加。

构建原理与本地预览见同目录 [`README.md`](README.md)。路径一律相对仓库根。

---

## 1. 日常写内容（只改源头）

| 改什么 | 说明 |
| --- | --- |
| `notebooks/**/*.md` | 在 Obsidian 里写正文、公式、图片引用与 `html-embed` 代码块（3D 交互）即可。**不要**手改网页 HTML（`docs/` / `site/`）。 |
| `assets/figures/` | 配图（PNG）、动态 GIF、可拖拽 Plotly `*_interactive.html`。生成脚本示例：`tool/ch02_figure_generators/`。 |

读者在 **github.io** 读；维护者在 **`notebooks/` + `assets/`** 写。`docs/` 是构建产物，不是第二套手写笔记，勿合并进 `notebooks/` / `assets/`。

---

## 2. 新增章节时更新导航

编辑 [`mkdocs.yml`](mkdocs.yml) 的 `nav:`：新建章节 `.md` 后加一行菜单标题与相对路径，就会出现在网页左侧目录。

示例（路径相对构建镜像后的 docs 树，与现有条目一致）：

```yaml
nav:
  - 首页: index.md
  - 某课程:
      - 新章节标题: notebooks/某课程/新笔记.md
```

改网站标题、主题配色：同文件 `site_name` / `theme.palette`。首页文案：[`build_site.py`](build_site.py) 里的 `index_md`（或等价首页生成逻辑）。

---

## 3. 发布到线上 github.io（二选一）

### 方式 A（推荐）

仓库 **Settings → Pages → Build and deployment → Source** 选 **GitHub Actions**。

之后只需改 `notebooks/`、`assets/figures/`（及必要时 `mkdocs.yml`）并推送到 `main`；[`.github/workflows/pages.yml`](../../.github/workflows/pages.yml) 会安装 `mkdocs-material`、跑 `python tool/pages_site/build_site.py`，并把 `./site` 部署到 Pages。

### 方式 B（备选：Source = Deploy from a branch → `/docs`）

每次改完笔记后本地：

1. `python tool/pages_site/build_site.py`（产出到仓库根 `site/`）
2. 将 `site/` **同步覆盖**进 `docs/`
3. **保留** `docs/.nojekyll` 与 `docs/interactive/`（若存在，勿删）
4. 提交并推送 `docs/` 到 `main`

方式 B 适合暂时不能改 Pages Source 时；长期维护优先切到方式 A，避免手同步漂移。

---

## 4. 推送前检查（建议）

| 检查 | 命令 / 动作 |
| --- | --- |
| blob 源码页公式与链接 | `python tool/obsidian_github_md/adapt_md.py <修改的.md>`，保证别人在 `github.com` 看 `.md` 时也能渲染 |
| 本地预览站 | `python tool/pages_site/build_site.py --serve` → 打开提示的本地地址，确认导航、公式、iframe 互动 |
| 敏感与本机指纹 | 待上传文件勿含绝对路径、token、本机代理端口；公开说明只用仓库相对路径 |

---

## 问题与版本记录

以后站点构建失败、导航漏页、iframe / MathJax 异常、发布源切换等，**在此追加一行**（新在上）。

| 日期 | 现象 / 需求 | 处理与结论 | 涉及路径 |
| --- | --- | --- | --- |
| 2026-12-25 | 点标题 ¶ / Instant 跳转后公式变 `\(...\)` 原文 | `navigation.instant` 换正文后未重跑 MathJax；在 `MATH_CONFIG_JS` 加 `document$.subscribe` → `typesetPromise` | `tool/pages_site/build_site.py` |
| 2026-12-25 | 展示式简单 2×1 `bmatrix` 行距过疏 | 改为 `$\left[\begin{matrix}a\\[1pt]b\end{matrix}\right]$`（单行 `$$`）；复杂矩阵仍四反斜杠 `bmatrix`；`adapt_md` 1.0.5 待观感确认后跟 | Ch2/Vectors 展示式；3B1B README |
| 2026-12-25 | 站内点相对链接 `….ipynb` → github.io 404 | MkDocs 只构建 `.md`；在 `build_site.py` 构建副本中把 `*.ipynb` 链接改写为 GitHub blob（源笔记相对路径不变） | `tool/pages_site/build_site.py` |
| 2026-12-20 | Ch2 正名 Bases→Basis；§6 GIF 改静图；需 Agent 可续读的项目日志 | 文件与 nav 全仓改 `Linear_Combinations_Span_Basis`；§6 用 `plane.png`/`third.png` + `html-embed`；commit `823cb82`，Actions 验收站侧栏/插图；新增根 [`CHANGELOG.md`](../../CHANGELOG.md) 汇总 12-19～12-20 | `notebooks/.../Linear_Combinations_Span_Basis.md`、`mkdocs.yml`、`CHANGELOG.md` |
| 2026-12-19 | 需要可随版本更新的日常维护准则，供开发者与 Agent 续读 | 新建本文件；四类：只改源头、`nav`、发布 A/B、推送前检查；根 README 短链至此 | `tool/pages_site/MAINTENANCE.md` |
