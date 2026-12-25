# 项目更新日志（给人与 Agent）

按日期倒序记录**已合入 `main`、影响后续协作**的工作。细节以所列路径与 commit 为准；本地-only 草稿不写在此。

日常改站流程 → [`tool/pages_site/MAINTENANCE.md`](tool/pages_site/MAINTENANCE.md)。  
课程规范变更表 → [`notebooks/README.md`](notebooks/README.md)「六、规范变更记录」。  
3B1B 章文件名约定 → [`notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md`](notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md)。

---

## 2026-12-26

### Ch2 换基图列向量标注与张成表居中

- **配图** [`3b1b_ch02_alt_basis_combo.png`](assets/figures/3b1b_ch02_alt_basis_combo.png)：右上「新基坐标 ≠ 标准基数对」；tip 旁绿色紧凑 `[3;-2]`；分式向量在**固定外框**内略放大字号并拉开上下间距；`5/2 v₂` 标签避开 x=3 刻度。生成器：[`tool/ch02_figure_generators/_gen_ch02_figures.py`](tool/ch02_figure_generators/_gen_ch02_figures.py)（`col_vec_*` badge + `_blank_xticks`）。  
- **标准基图** [`3b1b_ch02_std_basis_combo.png`](assets/figures/3b1b_ch02_std_basis_combo.png)：列向量缩小；竖箭挡住的 x=3 刻度隐藏。  
- **张成三种情形表**：HTML `<table>` + **flex 居中**（勿用 `<p>` 包 `<table>`）。样板写入 [`MAINTENANCE.md`](tool/pages_site/MAINTENANCE.md) §1；**后续表格照此**。笔记：[`Linear_Combinations_Span_Basis.md`](notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Basis.md) §4。  
- **验收**：github.io Ch2 页；换基图定稿保持 `379257f` 一带观感；表居中定稿维持现状。

### 承接 12-25（已合入，此处索引）

- Pages Instant/¶ 后 MathJax 重排版 → `pages_site 1.1.0`。  
- 行内二维列向量统一：`matrix`+`\\[1pt]`、不加 `\large`；Pages 为准。

---

## 2026-12-25

### Pages：点标题后公式变 LaTeX 原文 → 工具升 **`pages_site 1.1.0`**

- **原因**：启用了 Material `navigation.instant`，点 ¶ / 侧栏换页会替换正文 HTML，但未在 `document$` 回调里调用 MathJax 重排版。  
- **处理**：[`tool/pages_site/build_site.py`](tool/pages_site/build_site.py) 的 `MATH_CONFIG_JS` 增加 `document$.subscribe` → `typesetClear` / `typesetPromise`；引入 `VERSION = "1.1.0"`。  
- **留痕**：[`tool/pages_site/MAINTENANCE.md`](tool/pages_site/MAINTENANCE.md) 版本表 + §1 行内向量定稿 + §4 Instant/¶ 验收项；同目录 `README.md` 同步。

### 二维列向量定稿（行内 + 展示）

- **行内二维列向量（统一）**：`$\left[\begin{matrix}…\\[1pt]…\end{matrix}\right]$`（整数与分式同结构；分式用 `\frac`，禁止斜线；**不加** `\large`）。Ch2 / Vectors 已对齐。  
- **展示 `$$` 简单 2×1**：同上结构（收紧默认 `bmatrix` 大行距；整式尽量单行以免 GH 吞行末 `\\`）。  
- **复杂矩阵**仍可用四反斜杠分行 `bmatrix`。约定见 3B1B `README`；`adapt_md` 升 1.0.5 另笔（验收通过后）。  
- **验收入口 = github.io**：以 Pages 为准；GFM blob 不作验收。勿为 blob 改斜线分数、升行内 `$$`，或把 `\atop` / `\large` 当行内定稿。

### github.io 上 `.ipynb` 链接 404

- **原因**：Pages 只由 `notebooks/**/*.md` 生成 HTML，不发布 notebook 文件；相对链接 `Linear_Combinations_Span_Basis.ipynb` 会落到 `….github.io/…/*.ipynb` → 404。
- **处理**：[`tool/pages_site/build_site.py`](tool/pages_site/build_site.py) 在**构建副本**中把 Markdown 的 `*.ipynb` 链接改写成 `https://github.com/XXZY0626/Linear_Algebra/blob/main/…`；Obsidian / 仓库源文件仍用相对路径。
- **Agent**：勿指望在 github.io 上直接打开 `.ipynb`；站内应跳到 GitHub blob（或本地 Jupyter）。

---

## 2026-12-20

### Ch2 正名：`Linear_Combinations_Span_Basis`（弃用 `…_Bases`）

- **定名**：正文文件与 notebook 统一为 `Linear_Combinations_Span_Basis.md` / `.ipynb`（`Basis` 单数）。对齐笔记「一组基 / basis」与 3Blue1Brown 官网标题 *Linear combinations, span, and basis vectors*；旧名 `Linear_Combinations_Span_Bases` 不再使用、勿新建外链。
- **联动更新**：`Vectors.md`、`所有内容串联.md`、`notebooks/README.md`、3B1B `README.md`、`tool/pages_site/mkdocs.yml`、`build_site.py`、ch02 生成器脚注文案、`tool/obsidian_*` README 中的路径与导航文案。
- **§6 插图**：两处 orbit **GIF 改回静图** `3b1b_ch02_span_3d_plane.png`、`3b1b_ch02_span_3d_third.png`；保留 Obsidian / 站点用的 `html-embed`；去掉因 github.io 已可互动而不再需要的 Pages/STL 长说明。
- **发布**：commit `823cb82` → `main`；Pages Actions 重建后验收通过：
  - Blob：[`…/Linear_Combinations_Span_Basis.md`](https://github.com/XXZY0626/Linear_Algebra/blob/main/notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Basis.md)（旧 `…_Bases.md` 404）
  - 站：[`…/Linear_Combinations_Span_Basis.html`](https://xxzy0626.github.io/Linear_Algebra/notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Basis.html)（导航 Basis、静图 PNG、iframe 互动仍在）
- **Agent 注意**：改 Ch2 或写链接时只用 **Basis**；`docs/` 为构建产物，勿手改当正文（由 `.github/workflows/pages.yml` 从 `notebooks/` + `assets/` 生成）。

---

## 2026-12-19

### 阅读入口与站点维护准则

- **查阅主入口**：根 [`README.md`](README.md) 明确 **读笔记 → [github.io](https://xxzy0626.github.io/Linear_Algebra/)**；仓库存源码 / Obsidian；`github.com` blob **不能**跑 JS/`iframe`，无法嵌滑条。
- **`docs/` 定位**：GitHub Pages 构建产物，**不是**第二套手写笔记；勿合并进 `notebooks/` / `assets/`（commits `46b9aca`、`030429b` 一带）。
- **维护活文档**：新增 [`tool/pages_site/MAINTENANCE.md`](tool/pages_site/MAINTENANCE.md)（只改源头、`mkdocs.yml` nav、发布方式 A=Actions / B=`/docs` 手同步、推送前检查 + 问题留痕表）；[`tool/pages_site/README.md`](tool/pages_site/README.md) 去本机绝对路径并链到 MAINTENANCE（`9e422fb`…`d152438`）。
- **推荐发布**：Settings → Pages → Source = **GitHub Actions**（`.github/workflows/pages.yml`）。

### 公式适配与 Ch2 互动（同日及稍早合入、供续读）

- **`adapt_md` 1.0.0–1.0.4**：GitHub blob 公式硬化（行内/整行矩阵、`\atop`、保留 `\textcolor` 等）；修改历史见 [`tool/obsidian_github_md/README.md`](tool/obsidian_github_md/README.md)。
- **Ch2 三维**：Plotly 互动站 + 数值输入框；笔记侧 STL 降级；曾短暂用 orbit GIF 补 blob 动效，**已被 2026-12-20 静图方案取代**（互动仍靠 github.io / `html-embed`）。

---

## 如何续写本文件

1. 新在上；写清**为何**、**改了哪些相对路径**、**关键 commit / 验收 URL**。  
2. 站点故障与发布踩坑可同时追加一行到 `tool/pages_site/MAINTENANCE.md`「问题与版本记录」。  
3. 不把本机绝对路径、token、个人会话态写进本日志。
