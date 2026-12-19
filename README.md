# Linear Algebra · 线性代数知识库

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](requirements.txt)

学习顺序：**3Blue1Brown《线性代数的本质》**（几何思想与基础直觉）→ **MIT 18.06SC**（正式体系）→ **MIT 18.065**（数据与 ML 中的矩阵方法）。用「一篇笔记一个知识点」沉淀**理论推导、代码验证与可视化**。可单独学习本块，也可作为更大知识地图中的一章接入。

> 课程怎么学 / 内容介绍 → [notebooks/README.md](notebooks/README.md)  
> 有哪些知识点 → [notebooks/线性代数目录.md](notebooks/线性代数目录.md)  
> 3B1B 几何基础 → [notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md](notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md)

---

## Why this repo

- **双文件讲解**：同一知识点用 `.md` 讲清定义与推导，用 `.ipynb` 做实现与作图，二者互跳，理论与代码不脱节。
- **可复现工程骨架**：`notebooks/` / `src/` / `assets/` / `references/` 分工明确；相对路径引用，clone 即可渲染。
- **块内密网阅读**：配合 Obsidian + Folders to Graph 补丁（`1.2.0+block.*`），在**本仓库作为 vault 根**打开时，课程与知识点关联可以更密、更清楚。

## Features

| 能力 | 说明 |
| --- | --- |
| 课程主线 | 先 3Blue1Brown 建几何直觉 → 18.06SC 向量与空间等 → 18.065 数据/信号/ML 中的矩阵方法 |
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

### 三维互动（PNG 静图 + Pages 真互动 + Obsidian embed）

GitHub **笔记 blob 不能跑 JS/Plotly**，故不能在 `.md` 预览里嵌滑条。同款 Plotly 互动放在 **GitHub Pages**（`/docs`）；Obsidian 用包内 **HTML Embed 1.0.3（loopback）**。`.stl` 仅可选粗网格（单色、无轴标签，观感远弱于 PNG）。

| 场景 | 验收方式 |
| --- | --- |
| **GitHub Pages（推荐）** | [互动索引](https://xxzy0626.github.io/Linear_Algebra/) → 两向量平面 / 第三向量扫空间，可调参数并旋转。 |
| **GitHub 笔记** | [Linear_Combinations_Span_Bases.md](https://github.com/XXZY0626/Linear_Algebra/blob/main/notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Bases.md) §6：PNG 对照图2；文内链到 Pages。 |
| **Obsidian** | 先跑上面的 `setup.py` → 阅读视图打开同上笔记 §6 → `html-embed` 可拖。 |
| 静帧 | PNG 两边都能看。 |

```bash
# 重导可选粗网格 STL（只写 assets，不灌回 md）
python tool/ch02_figure_generators/_gen_ch02_stl.py
# 重导 Plotly HTML（assets + docs/，供 embed 与 Pages）
python tool/ch02_figure_generators/_gen_ch02_interactive_html.py
```

`notebooks/` 课程目录在 GitHub 上只保留 **`.md` / `.ipynb`**；图示生成脚本在 [`tool/ch02_figure_generators/`](tool/ch02_figure_generators/README.md)。

上传章节 md 前，建议跑一次 Obsidian→GitHub 数学/链接适配（原地改写，Obsidian 仍可读）：

```bash
python tool/obsidian_github_md/adapt_md.py notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md
python tool/check_secrets.py
```

详见 [`tool/obsidian_github_md/README.md`](tool/obsidian_github_md/README.md)。

## Repository layout

```
Linear_Algebra/
├── README.md                 # 本文件（公众主页与复现入口）
├── notebooks/                # 课程笔记：md 理论 + ipynb 实验（无 .py）
├── src/                      # 可复用 Python 模块
├── assets/                   # 图示、*.stl、figures/vendor/Plotly
├── references/               # 讲义、论文、作业（大文件见 .local/）
├── tool/                     # Obsidian 呈现包、图谱补丁、图示生成、md 适配、密钥扫描
├── requirements.txt
└── LICENSE
```

| 路径 | 图谱 |
| --- | --- |
| `notebooks/**/*.md`（非目录/串联类） | 显示为知识点 |
| `notebooks/**/*.ipynb`、`src/`、`assets/`、`references/`、`tool/` | 默认不显示或整夹排除 |

引用一律相对路径，禁止机器绝对路径。

## Learning entry

- [notebooks/README.md](notebooks/README.md) — 三条线（3B1B → 18.06SC → 18.065）：视频、作业、**课程内容介绍**与学习步骤  
- [notebooks/线性代数目录.md](notebooks/线性代数目录.md) — 知识点清单与跳转  
- [3Blue1Brown《线性代数的本质》](notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md) — **18.06SC 之前的几何基础**：串联脊柱 + 章节正文（Ch1–2 已齐）  

## Related projects

- [Probabilistic_Machine_Learning](https://github.com/XXZY0626/Probabilistic_Machine_Learning) — 跨块知识地图与全局疏网图谱  

## License & Acknowledgements

MIT（见 [LICENSE](LICENSE)）。知识来源：MIT OpenCourseWare **18.06SC Linear Algebra**、**18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine Learning**；几何直观辅线参考 [3Blue1Brown — Essence of Linear Algebra](https://www.3blue1brown.com/topics/linear-algebra)。
