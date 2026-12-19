# Linear Algebra · 线性代数知识库

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](requirements.txt)
[![Site](https://img.shields.io/badge/Read-github.io-blue.svg)](https://xxzy0626.github.io/Linear_Algebra/)

## 怎么读（主入口）

| 用途 | 去哪 |
| --- | --- |
| **查阅笔记（推荐）** | **[https://xxzy0626.github.io/Linear_Algebra/](https://xxzy0626.github.io/Linear_Algebra/)** — 正文、公式与可拖拽 3D / 调参同页呈现 |
| **本仓库** | 源码与工程：`notebooks/`、`assets/`、`tool/`、站点构建脚本等；clone 后可本地 Obsidian / Jupyter 复现 |
| **github.com 源码预览** | `…/blob/main/….md` 仅适合看源文件；GitHub 安全策略在该页**禁用 JS 与 `<iframe>`**，**无法**嵌入可拖滑条，也**无法**与 github.io 合并成同一预览页 |

一句话：**读笔记 → [github.io](https://xxzy0626.github.io/Linear_Algebra/)；改实现 / 存 Obsidian 与工程文件 → 本仓库。**

### 仓库里去哪找文件

| 你想找… | 打开 |
| --- | --- |
| **在线读笔记 / 拖 3D、调参** | [https://xxzy0626.github.io/Linear_Algebra/](https://xxzy0626.github.io/Linear_Algebra/) |
| **Obsidian 正文源（手改笔记）** | [`notebooks/`](notebooks/)（如 [`notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/`](notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/)） |
| **图、互动 HTML、Plotly** | [`assets/figures/`](assets/figures/) |
| **站点构建脚本** | [`tool/pages_site/`](tool/pages_site/)（由 `notebooks/` + `assets/` 生成网站） |
| **网站日常维护** | [`tool/pages_site/MAINTENANCE.md`](tool/pages_site/MAINTENANCE.md)（只改源头、导航、发布 A/B、推送前检查；问题留痕） |
| **项目更新日志（Agent）** | [`CHANGELOG.md`](CHANGELOG.md)（已合入 `main` 的协作要点；按日倒序） |
| **Pages 生成站（勿当笔记源、勿手改当正文）** | [`docs/`](docs/) — 构建产物，不是第二套手写笔记 |
| **Obsidian 开箱呈现** | [`tool/obsidian_vault_setup/`](tool/obsidian_vault_setup/) |

学习顺序：**3Blue1Brown《线性代数的本质》**（几何思想与基础直觉）→ **MIT 18.06SC**（正式体系）→ **MIT 18.065**（数据与 ML 中的矩阵方法）。用「一篇笔记一个知识点」沉淀**理论推导、代码验证与可视化**。可单独学习本块，也可作为更大知识地图中的一章接入。

> **先打开网站读** → [xxzy0626.github.io/Linear_Algebra](https://xxzy0626.github.io/Linear_Algebra/)  
> 仓库内课程导航 → [notebooks/README.md](notebooks/README.md)  
> 有哪些知识点 → [notebooks/线性代数目录.md](notebooks/线性代数目录.md)  
> 3B1B 几何基础（源文件） → [notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md](notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md)

---

## Why this repo

- **双文件讲解**：同一知识点用 `.md` 讲清定义与推导，用 `.ipynb` 做实现与作图，二者互跳，理论与代码不脱节。
- **可复现工程骨架**：`notebooks/` / `src/` / `assets/` / `references/` 分工明确；相对路径引用，clone 即可渲染。
- **在线交互知识库**：由 `notebooks/` 构建 MkDocs Material 站，托管于 GitHub Pages（[github.io](https://xxzy0626.github.io/Linear_Algebra/)），解决 blob 预览无法运行互动控件的问题。
- **块内密网阅读**：配合 Obsidian + Folders to Graph 补丁（`1.2.0+block.*`），在**本仓库作为 vault 根**打开时，课程与知识点关联可以更密、更清楚。

## Features

| 能力 | 说明 |
| --- | --- |
| 课程主线 | 先 3Blue1Brown 建几何直觉 → 18.06SC 向量与空间等 → 18.065 数据/信号/ML 中的矩阵方法 |
| 在线阅读站 | [github.io](https://xxzy0626.github.io/Linear_Algebra/)：公式 + 可拖 3D / 调参；源出 `notebooks/`，构建见 `tool/pages_site/` |
| 知识节点 | 课内 md 进图谱；ipynb / 图片 / 讲义作附件不占图 |
| 可复用代码 | 从 notebook 提炼到 `src/`，带类型与文档字符串 |
| 补丁可审计 | 图谱补丁源码在 [`tool/Obsidian全局图谱插件工具/`](tool/Obsidian全局图谱插件工具/README.md)，版本线与主项目分治 |

## Relationship to Probabilistic Machine Learning

本仓内容会以 **git submodule** 挂入组织主库 [Probabilistic_Machine_Learning](https://github.com/XXZY0626/Probabilistic_Machine_Learning) 的 `1_Theoretical_Basics/Linear_Algebra`。

| | **本仓库（块项目）** | **Probabilistic_Machine_Learning（主项目）** |
| --- | --- | --- |
| 目标 | 线性代数**内部**讲透 | 理解深度学习发展路径；**跨块**关联 |
| 正文 / 代码 / 目录 | **相同**（同一上游，git 同步） | **相同** |
| 知识关联 | 课内、跨课可**密** | 与概率、优化、模型等跨主题，图宜**疏** |
| 图谱与插件 | 打开**本目录**为 vault；补丁 `block.*` | 打开**主仓根**为 vault；补丁 `layered.*`；过滤本仓 `tool/` 等工程夹 |
| 配置 | `.obsidian/` **不入库**（个人会话）；共享呈现由 [`tool/obsidian_vault_setup/`](tool/obsidian_vault_setup/README.md) 一键生成 | 主仓 `.obsidian/` 可随环境说明分发 |

一句话：**内容一份，呈现两套。** 改笔记推本仓即可两边更新；改图谱观感只影响当前打开的 vault。

## Quick Start

```bash
git clone https://github.com/XXZY0626/Linear_Algebra.git
cd Linear_Algebra

python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

**Obsidian（复现维护者同款笔记呈现 · 给人与 Agent）**

`.obsidian/` **不入库**；clone 后必须用共享包生成，否则图谱补丁、HTML Embed 1.0.3、Dataview 等都不会出现。

```bash
python tool/obsidian_vault_setup/setup.py
python tool/obsidian_vault_setup/setup.py --check   # 应打印 CHECK OK
```

然后：

1. 用 **Obsidian 打开本仓库根**（必须含 `notebooks/`、`assets/`、`tool/` 的那一层，不要只打开某个课夹）。  
2. 弹窗提示 **信任作者 / 启用社区插件** → 一律允许；设置里确认社区插件已开，且已启用：`folders2graph`、`html-embed`、`dataview`、`breadcrumbs`、`obsidian-hover-editor`、`in-file-nav-history`。  
3. **禁止**在社区插件市场点 Folders to Graph 或 HTML Embed 的「更新」——会冲掉本仓 `1.2.0+block.*` 补丁与 **HTML Embed 1.0.3 loopback**（WebGL 又会空白）。  
4. 验收：`Ctrl+G` 见红色根「线性代数知识库」；打开 Ch2 笔记 §6，阅读视图里 `html-embed` 可拖（白屏则用 embed 下方 Open in browser）。  

完整清单与维护约定：[`tool/obsidian_vault_setup/README.md`](tool/obsidian_vault_setup/README.md)。

### 阅读与三维互动（github.io / blob / Obsidian）

GitHub 在 **`github.com/.../blob/...md` 源码预览页**禁用 JS 与 `<iframe>`，因此**不能**在该页嵌入可拖拽调参控件，也**无法**把互动站「嵌回」blob。完整交互阅读请用 Pages；仓库负责存放与构建源文件。

| 场景 | 做什么 |
| --- | --- |
| **主查阅（推荐）** | 打开 **[github.io 知识库](https://xxzy0626.github.io/Linear_Algebra/)**：正文 + 公式 + 可拖 3D / 滑条同页（MkDocs Material，由 `notebooks/` 构建）。 |
| **GitHub blob** | 适合看 `.md` 源码；可有 PNG / GIF 作静或动参考，**不是**完整控件预览。 |
| **Obsidian** | 先跑上面的 `setup.py` → 阅读视图打开章节 → `html-embed` 可拖（与 Pages 同源 HTML）。 |

站点构建（远程已有；push `main` 可由 Actions 部署）：

- 配置与脚本：[`tool/pages_site/`](tool/pages_site/)（`mkdocs.yml`、`build_site.py`）  
- 工作流：[`.github/workflows/pages.yml`](.github/workflows/pages.yml)  
- 本地可选：`python tool/pages_site/build_site.py`（需 `mkdocs-material`）

图示 / 互动 HTML 重导（维护用）：

```bash
python tool/ch02_figure_generators/_gen_ch02_stl.py
python tool/ch02_figure_generators/_gen_ch02_interactive_html.py
```

`notebooks/` 课程目录以 **`.md` / `.ipynb`** 为主；图示生成脚本在 [`tool/ch02_figure_generators/`](tool/ch02_figure_generators/README.md)。

上传章节 md 前，建议跑一次 Obsidian→GitHub 数学/链接适配（原地改写，Obsidian 仍可读）：

```bash
python tool/obsidian_github_md/adapt_md.py notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md
python tool/check_secrets.py
```

详见 [`tool/obsidian_github_md/README.md`](tool/obsidian_github_md/README.md)。

## Repository layout

```
Linear_Algebra/
├── README.md                 # 本文件（公众说明；阅读主入口见 github.io）
├── notebooks/                # 课程笔记：md 理论 + ipynb 实验（站点正文源）
├── docs/                     # Pages 构建产物（HTML 站）；勿合并进 notebooks/，勿当 Obsidian 源
├── src/                      # 可复用 Python 模块
├── assets/                   # 图示、互动 HTML、vendor/Plotly 等（站点资源源）
├── references/               # 讲义、论文、作业（大文件见 .local/）
├── tool/
│   ├── pages_site/           # MkDocs 构建源（mkdocs.yml、build_site.py）→ 产出网站
│   ├── obsidian_vault_setup/ # Obsidian 开箱呈现
│   └── …                     # 图谱补丁、图示生成、md 适配、密钥扫描
├── .github/workflows/        # 含 Pages 自动部署
├── requirements.txt
└── LICENSE
```

**`docs/` 说明**：由 `tool/pages_site/` 从 `notebooks/` + `assets/` 生成，供 github.io 托管。它与 `notebooks/` 不是并列的两套手写正文；**不要**把 `docs/` 里的 HTML「合并回」`notebooks/` 或 `assets/`。

| 路径 | 图谱 |
| --- | --- |
| `notebooks/**/*.md`（非目录/串联类） | 显示为知识点 |
| `notebooks/**/*.ipynb`、`src/`、`assets/`、`references/`、`tool/`、`docs/` | 默认不显示或整夹排除 |

引用一律相对路径，禁止机器绝对路径。

## Learning entry

- **[在线知识库](https://xxzy0626.github.io/Linear_Algebra/)** — 网页主查阅（公式 + 互动）  
- [notebooks/README.md](notebooks/README.md) — 三条线（3B1B → 18.06SC → 18.065）：视频、作业、**课程内容介绍**与学习步骤  
- [notebooks/线性代数目录.md](notebooks/线性代数目录.md) — 知识点清单与跳转  
- [3Blue1Brown《线性代数的本质》](notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md) — **18.06SC 之前的几何基础**：串联脊柱 + 章节正文（Ch1–2 已齐）  

## Related projects

- [Probabilistic_Machine_Learning](https://github.com/XXZY0626/Probabilistic_Machine_Learning) — 跨块知识地图与全局疏网图谱  

## License & Acknowledgements

MIT（见 [LICENSE](LICENSE)）。知识来源：MIT OpenCourseWare **18.06SC Linear Algebra**、**18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine Learning**；几何直观辅线参考 [3Blue1Brown — Essence of Linear Algebra](https://www.3blue1brown.com/topics/linear-algebra)。
