# Linear Algebra · 线性代数知识库

以 MIT 18.06SC 与 MIT 18.065 为主线，沉淀线性代数的**理论推导、代码实现与可视化解释**。本仓库是一个知识工程骨架，内容按「可复现、可引用、可迁移」三个原则组织。

> 本仓库沿用 [XXZY0626/Linear_Algebra](https://github.com/XXZY0626/Linear_Algebra) 的主题，并保留原仓库的 MIT LICENSE。原始项目仅含 README / LICENSE / .gitignore，本目录结构为后续知识沉淀而重构。

## 目录结构

```
Linear_Algebra/
├── README.md               # 项目总览与知识地图（本文件）
├── requirements.txt        # 依赖环境锁定
├── .gitignore              # 忽略 .ipynb_checkpoints 等临时文件
├── notebooks/              # 交互式推导与实验：理论 + 代码混排
│   └── README.md           # Notebook 命名与结构约定
│
├── src/                    # 从 Notebook 提炼出的核心 Python 模块
│	├── README.md
│   ├── __init__.py
│   ├── core/               # 核心数学算子（对应课程基础推导）
│	│   ├── __init__.py
│	│   ├── elimination.py      # 高斯消元与 LU 分解 (Lecture 2-4)
│	│   ├── subspaces.py        # 四大基本子空间求解 (Lecture 6-10)
│	│   └── eigen.py            # 特征值与对角化 (Lecture 21-22)
│	│	
│	├── models/                 # 映射至 AI 的算法模型（对应课程应用部分）
│	│   ├── __init__.py
│	│   ├── least_squares.py    # 最小二乘法与投影矩阵 (Lecture 15-16)
│	│   └── svd_recommender.py  # 基于 SVD 的降维与推荐逻辑 (Lecture 30)
│	│
│	└── utils/                  # 辅助工具
│		├── __init__.py
│		└── visualization.py    # 向量空间与子空间可视化
│
├── assets/                 # 非代码静态资源，仅服务于 Markdown / Notebook 渲染
│   ├── README.md           # 引用规范（必须使用相对路径）
│   ├── diagrams/           # 架构图、示意图（SVG / PNG）
│   ├── figures/            # 曲线图、推导截图、收敛图
│   └── media/              # GIF / 音频 / 视频演示素材
│
└── references/             # 讲义、论文、数据集、草稿：严禁与 src/ 或 assets/ 混放
    ├── README.md           # 两种工程化放置方案
    ├── courseware/         # MIT 课件 PDF、讲义
    ├── papers/             # 论文
    ├── drafts/             # 纯文本草稿备份
    ├── datasets/           # 原始数据集（本地缓存默认不入库）
    └── manifest.example.csv # 外链清单示例
```

## 知识地图

| 模块 | 主题 | 对应笔记 | 核心实现 |
| --- | --- | --- | --- |
| M1 | 向量空间、线性映射、四个基本子空间 | `notebooks/01_*` | `linear_ops.vector_norm`, `matrix_rank` |
| M2 | 矩阵分解：LU / QR / 特征值 / SVD | `notebooks/02_*` | `linear_ops.eigen_decomposition`, `svd` |
| M3 | 最小二乘、正交投影、回归 | `notebooks/03_*` | `linear_ops.least_squares` |
| M4 | 降维与低秩：PCA、矩阵近似 | `notebooks/04_*` | `linear_ops.pca` |

每篇笔记遵循同一节奏：**问题定义 → 数学推导 → 代码验证 → 图形解释 → 小结**。

## 快速开始

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

从 `notebooks/01_vectors_and_spaces.ipynb` 开始阅读；Notebook 中通过父目录导入 `src`，无需安装包。

## 文件归属规则（重要）

| 文件类型 | 放到哪里 | 说明 |
| --- | --- | --- |
| 推导过程、实验代码 | `notebooks/` | 理论 + 代码混排 |
| 可复用函数、类 | `src/` | 必须有 docstring 与类型注解 |
| 图片、图、GIF、音视频 | `assets/` | **只能用相对路径引用** |
| 讲义 PDF、论文、数据集、草稿文本 | `references/` | 严禁与 `src/` / `assets/` 混放 |

`assets/` 只存放**非代码性质的静态文件**，服务于展示；任何原始资料、讲义、数据都不放入 `assets/`。

## 资料放置的两种工程化方案

详见 `references/README.md`。简要决策：

- **方案 A（仓库内分类型）**：小体积、需版本化的纯文本 / 草稿 / 小 PDF，直接放 `references/` 对应子目录；超过 10 MB 的二进制用 Git LFS。
- **方案 B（外链清单 + 本地缓存）**：大体积 PDF / 数据集不入库，在 `manifest.csv` 登记来源 URL、SHA-256 和用途，实际文件放 `references/.cache/`（已 gitignore），用 `references/fetch_manifest.py` 拉取校验。

两种方案可并用：**文本入库，大文件外链**。

## 引用规范

- README（仓库根目录）：`![向量空间示意](assets/diagrams/vector-space.svg)`
- Notebook（`notebooks/` 下）：`![SVD 示意](../assets/diagrams/svd.svg)`
- 禁止绝对路径（如 `C:\...`）、禁止依赖本机目录结构；Clone 到任意机器或 Docker 容器后必须仍能渲染。
- Notebook 里用 Python 显示图片时同样使用相对路径：`display(Image('../assets/figures/xxx.png'))`。

## 许可与致谢

原仓库 LICENSE（MIT）保留在 `LICENSE`。知识来源：MIT OpenCourseWare 18.06SC Linear Algebra、18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine Learning。
