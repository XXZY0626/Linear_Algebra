# Linear Algebra · 线性代数知识库

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](requirements.txt)

以 **MIT 18.06SC** 与 **MIT 18.065** 为主线，用「一篇笔记一个知识点」沉淀线性代数的**理论推导、代码验证与可视化**。可单独学习本块，也可作为更大知识地图中的一章接入。

> 课程怎么学 → [notebooks/README.md](notebooks/README.md)  
> 有哪些知识点 → [notebooks/线性代数目录.md](notebooks/线性代数目录.md)

---

## Why this repo

- **双文件讲解**：同一知识点用 `.md` 讲清定义与推导，用 `.ipynb` 做实现与作图，二者互跳，理论与代码不脱节。
- **可复现工程骨架**：`notebooks/` / `src/` / `assets/` / `references/` 分工明确；相对路径引用，clone 即可渲染。
- **块内密网阅读**：配合 Obsidian + Folders to Graph 补丁（`1.2.0+block.*`），在**本仓库作为 vault 根**打开时，课程与知识点关联可以更密、更清楚。

## Features

| 能力 | 说明 |
| --- | --- |
| 课程主线 | 18.06SC 向量与空间等；18.065 数据/信号/ML 中的矩阵方法 |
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

**Obsidian（复现维护者同款笔记呈现）**

clone 后**必须先跑**共享呈现安装（Agent 与人手同一条命令）：

```bash
python tool/obsidian_vault_setup/setup.py
python tool/obsidian_vault_setup/setup.py --check
```

1. Obsidian → 打开文件夹作为库 → 选中**本仓库根**（含 `notebooks/`、`assets/`）。  
2. 信任作者并启用社区插件。  
3. `Ctrl + G`：红色「线性代数知识库」→ `notebooks` → 课夹 → 知识点。  
4. **不要**点 Folders to Graph / HTML Embed 的社区「更新」（会冲掉 `block.*` 补丁与 1.0.3 loopback）。  

说明与插件清单见 [`tool/obsidian_vault_setup/README.md`](tool/obsidian_vault_setup/README.md)。`.obsidian/` 仍 gitignore（不含个人 `workspace`/`graph`）；可复现源在 `tool/obsidian_vault_setup/`。

### 三维互动（写在 `.md` 里直接拖）

GitHub 的 md 预览**不能跑任意 JS/Plotly**，但官方支持 **` ```stl ` ASCII 三维块**在网页预览里直接拖转。Obsidian 用包内 **HTML Embed 1.0.3（loopback）** 内嵌 Plotly。同一几何、两套呈现，**无需外链**：

| 场景 | 验收方式 |
| --- | --- |
| **GitHub** | 打开 [Linear_Combinations_Span_Bases.md](https://github.com/XXZY0626/Linear_Algebra/blob/main/notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Bases.md) 预览 → §6 两个 `stl` 块可鼠标拖转。 |
| **Obsidian** | 先跑上面的 `setup.py` → 阅读视图打开同上笔记 §6 → `html-embed` 可拖（需 `assets/figures/*_interactive.html` + `vendor/plotly-*.min.js`，已入库）。 |
| 静帧 | PNG 两边都能看。 |

```bash
# 重导 GitHub 用 STL（并写回 md 内围栏）
python tool/ch02_figure_generators/_gen_ch02_stl.py
# 重导 Obsidian 用 HTML（含 vendor/plotly）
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

- [notebooks/README.md](notebooks/README.md) — 视频、作业、学习步骤  
- [notebooks/线性代数目录.md](notebooks/线性代数目录.md) — 知识点清单与跳转  

## Related projects

- [Probabilistic_Machine_Learning](https://github.com/XXZY0626/Probabilistic_Machine_Learning) — 跨块知识地图与全局疏网图谱  

## License & Acknowledgements

MIT（见 [LICENSE](LICENSE)）。知识来源：MIT OpenCourseWare **18.06SC Linear Algebra**、**18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine Learning**。
