# 3Blue1Brown《线性代数的本质》· 本目录怎么用

本目录是块仓内 **进入 MIT 18.06SC 之前** 的几何思想与基础直觉线：先建立「向量 / 组合 / 张成 / 基 / 变换」的空间图景，再进课堂做定义与证明。与 18.06SC / 18.065 **对照、不互相替代**（这里不负责习题节奏）。

## 两层文件（务必分清）

| 层 | 文件 | 作用 |
| --- | --- | --- |
| **串联（脊柱）** | [所有内容串联.md](所有内容串联.md) | 课程路径、章间衔接、文首/文末总问题；每章只有**精炼段** |
| **章节正文** | 如 [Vectors.md](Vectors.md) | 一章一份完整讲解；图谱主节点；可与另一章**分屏**对照 |

```text
复习扫「所有内容串联」精炼段
        │
        ├─ 想起了 → 直接读下一章精炼段
        └─ 忘了   → 点 [[章节文件]] 深读正文，再回来续读
```

**正文只维护一份**：不把 `Vectors.md` 的长文再复制进串联。串联负责「想起 / 衔接 / 跳转」；正文负责定义、推导、图示、跨章与跨课双链。

## 串联里每章精炼段写什么

控制在约半屏，四块即可（用大白话小标题，少用黑话）：

1. **这一章要记住什么**：2–4 句主线（复习扫一眼能想起）。  
2. **和下一章怎么接上**：1–2 句，不讲细节。  
3. **去哪里看详细内容**：`[[章节文件]]` + 课程视频（链接**文案不要用** `_下划线_`，以免斜体泄漏）+ 可选同名 `.ipynb`。  
4. **和开篇大问题的关系**（可选一句）：本章是否直接回答文首那三个问题；若否，点明留给后文。

## 章节正文与图谱

- `type: 知识点`；`up` / `down` 链相邻章；`related` 可链 MIT 同主题笔记。  
- 章与章强相关：正文里写 `[[另一章]]`，便于密网出边，也便于左右分屏。  
- YAML `tags` 便于检索；**图谱拓扑靠双链指向的笔记节点**。少数跨多章反复出现的概念，可再拆短概念笔记并 `[[链接]]`。  
- 引用块指回 `[[所有内容串联]]`；串联一般不塞进各章 `related` 堆。

## 当前进度

| Chapter | 正文文件 | 状态 |
| --- | --- | --- |
| 1 Vectors | [Vectors.md](Vectors.md) / [Vectors.ipynb](Vectors.ipynb) | **样板已齐**：双线+互译桥+三图；串联 Ch1 已精炼 |
| 2 Linear combinations, span, and basis vectors | [Linear_Combinations_Span_Basis.md](Linear_Combinations_Span_Basis.md) / [Linear_Combinations_Span_Basis.ipynb](Linear_Combinations_Span_Basis.ipynb) | **已齐**：组合→张成→相关→基；PNG + [Pages 互动](https://xxzy0626.github.io/Linear_Algebra/) + Obsidian `html-embed`；串联 Ch2 已精炼 |
| 3–10 | （待建） | 未开始 |

**Ch2 文件名约定（2026-12-20）**：正名 **`Linear_Combinations_Span_Basis`**（`Basis` 单数）。对齐笔记概念「一组基 / basis」与 3B1B 官网标题 *… and basis vectors*；旧名 `…_Span_Bases`（复数 Bases）已废弃，勿再新建或外链。展示标题可用全称 *Linear combinations, span, and basis vectors*。

**二维列向量（定稿）** — **以 GitHub Pages（github.io）为准**；GFM blob 不作验收。

| 场景 | 写法 |
| --- | --- |
| **行内**（整数或分式，统一） | `$\left[\begin{matrix}3\\[1pt]-2\end{matrix}\right]$` / `$\left[\begin{matrix}\frac{1}{2}\\[1pt]\frac{5}{2}\end{matrix}\right]$`（`matrix` + `\\[1pt]`；**不加** `\large`） |
| 展示 `$$`、简单 2×1 | `$\left[\begin{matrix}3\\[1pt]-2\end{matrix}\right]$`（同结构；整式尽量同一物理行，让 `\\[1pt]` 留在公式内而非 MD 行末） |

- **阅读入口**：正式验收打开 [Pages 站](https://xxzy0626.github.io/Linear_Algebra/)，不要用 blob 预览判断行内列向量是否合格。  
- **blob 已知限制**：GFM 行内 MathJax 对「`matrix` + 行中 `\\[1pt]`」常原文泄漏或排得很扁；**无法**改 GitHub 引擎规则。不要为迁就 blob 改写成斜线分数、升 `$$`，或退回 `\atop` / 加 `\large` 当站上定稿。  
- **禁止** `1/2`、`5/2` 斜线分数；分式一律 `\frac{…}{…}`。  
- **禁止**为撑大而把**行内**列向量拆成单独一行 `$$…$$`（除非另有约定）。  
- **复杂矩阵**（≥3 行 / 多列 / `\textcolor` 等）：展示式仍可用 `\begin{bmatrix}` + 行末四反斜杠（GitHub 安全）；不要强行改成 `matrix`+`1pt`。

**正文表格居中（2026-12-26）**：HTML `<table>` 外包 `display:flex; justify-content:center`；**勿用** `<p>` 包表。样板与细则见 [`tool/pages_site/MAINTENANCE.md`](../../tool/pages_site/MAINTENANCE.md) §1；Ch2 §4 张成表为样例。后续新表照此。

旧稿 `LineaCombinations_Span_Basis.md`、各类「副本 / 备份 / 原件」仅本地草稿，不作为正式入口。

## 三维互动（Ch2）

- **GitHub Pages（同本地滑条）**：  
  [https://xxzy0626.github.io/Linear_Algebra/](https://xxzy0626.github.io/Linear_Algebra/)  
  → 两向量平面 / 第三向量扫空间（可调 $a,b(,c)$、数值框、旋转）。源：`docs/interactive/ch02/`（与 `assets/figures/*_interactive.html` 同源）。  
- **GitHub 笔记 blob**：打开  
  [Linear_Combinations_Span_Basis.md](https://github.com/XXZY0626/Linear_Algebra/blob/main/notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Basis.md)  
  §6：PNG = 彩色对照（左 u 在平面 / 右 u 穿出）；文内链到 Pages。blob **不能**跑 Plotly。可选 `.stl` 粗网格远弱于 PNG。  
- **本地 Obsidian**：仓库根 `python tool/obsidian_vault_setup/setup.py` 与 `--check` → 打开仓库根 → 信任插件 → **不要**更新 Folders to Graph / HTML Embed → 阅读视图 §6 拖 **`html-embed`**。细则见 [`tool/obsidian_vault_setup/README.md`](../../tool/obsidian_vault_setup/README.md)。  

- 重导：`python tool/ch02_figure_generators/_gen_ch02_stl.py`（仅 assets）·  
  `python tool/ch02_figure_generators/_gen_ch02_interactive_html.py`（assets + docs）。  
- 上传 md 前可跑：`python tool/obsidian_github_md/adapt_md.py <本章.md>`。

## 和 MIT 线的关系（推荐顺序）

1. **本目录（3B1B）** — 18.06SC **之前**的几何地基与思想体系。  
2. **`MIT_18.06SC_…`** — 正式定义、证明、作业主线。  
3. **`MIT_18.065_…`** — 矩阵方法在数据 / ML 中的用法。  

总目录见 [线性代数目录.md](../线性代数目录.md)；三条线怎么排见上级 [课程指南 README.md](../README.md)「二、课程内容介绍」。
