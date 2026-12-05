# Linear Algebra · 线性代数知识库

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](requirements.txt)

以 **MIT 18.06SC** 与 **MIT 18.065** 为主线，用「一篇笔记一个知识点」沉淀线性代数的**理论推导、代码验证与可视化**。可单独学习，也可作为更大知识地图中的一块基础学科。

> 课程怎么学 → [notebooks/README.md](notebooks/README.md)  
> 知识点清单 → [notebooks/线性代数目录.md](notebooks/线性代数目录.md)

---

## Why this repo

- **理论与实现不脱节**：同一知识点用 `.md` 讲清定义与推导，用 `.ipynb` 做数值与作图，二者互链。
- **块内知识可成网**：在 Obsidian 中查看课程夹与知识点；Folders to Graph 补丁（`1.2.0+block.1`）按块内密网布局，关联可以比「大地图」更密。
- **可复现、可迁移**：相对路径、可复用 `src/`、大文件进 `.local/`（不入库）；clone 后即可跑 Jupyter。

---

## Features

| 能力 | 说明 |
| --- | --- |
| 双文件讲解 | `notebooks/<课程>/` 下成对的 md + ipynb |
| 可复用代码 | `src/` 模块带类型注解与文档字符串 |
| 块内图谱补丁 | `tool/Obsidian全局图谱插件工具/`（入库源码；`.obsidian/` 不入库） |
| 素材分层 | 图在 `assets/`，讲义/数据在 `references/`（大文件 `.local/`） |

---

## Relationship to Probabilistic Machine Learning

本仓库内容会以 **git submodule** 挂入主项目 [Probabilistic_Machine_Learning](https://github.com/XXZY0626/Probabilistic_Machine_Learning) 的 `1_Theoretical_Basics/Linear_Algebra`。

| | **本仓库（块项目）** | **Probabilistic_Machine_Learning（主项目）** |
| --- | --- | --- |
| 目标 | 线性代数**内部**讲透 | 跨块关联，理解深度学习发展路径 |
| 正文 / 代码 / 目录 | **同一套**（本仓为上游） | submodule 检出同一 commit |
| 知识关联 | 课内 / 跨课宜**密** | 跨主题（概率、优化、模型…）宜**疏** |
| Obsidian 图谱 | 根「线性代数知识库」；补丁 **`block.*`**；显示 `notebooks` 层 | 根「概率机器学习」；补丁 **`layered.*`**；常透明 `notebooks`；排除本仓 `tool/` |
| 插件配置 | 打开**本目录**为 vault；`.obsidian/` 不入库 | 打开**主仓库根**为 vault；主仓分发自己的 `.obsidian` |
| 全局构造工具 | 仅本仓 `tool/` | 仅主仓根目录 `tool/Obsidian全局图谱插件工具/` |

**一句话**：改笔记和代码只推本仓；改「怎么连、怎么画图、用哪套插件」则各 vault 自管，互不覆盖。

---

## Quick start

### 1. Clone & Python

```bash
git clone https://github.com/XXZY0626/Linear_Algebra.git
cd Linear_Algebra

python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

从仓库根启动 Jupyter；在 notebook 里用相对路径导入 `src`。

### 2. Obsidian（可选）

1. 「打开本地仓库文件夹」选中本仓库根目录。  
2. 信任作者并启用社区插件。  
3. 生成 Folders to Graph 补丁（`.obsidian` 默认不在仓库中）：

```bash
cd tool/Obsidian全局图谱插件工具
python apply.py
```

4. `Ctrl + G`：应看到「线性代数知识库」→ `notebooks` → 课夹 → 知识点。

**不要**在社区插件市场点击 Folders to Graph 的「更新」，官方包会覆盖补丁。

---

## Repository layout

```
Linear_Algebra/
├── README.md                 # 本文件（GitHub 主页）
├── requirements.txt
├── LICENSE
├── notebooks/                # 课程笔记（md 理论 + ipynb 实验）
├── src/                      # 可复用 Python
├── assets/                   # 随仓静态资源
├── references/               # 讲义 / 论文 / 数据清单（大文件见 .local/）
└── tool/Obsidian全局图谱插件工具/   # 块内密网补丁源码（block.*）
```

| 路径 | 图谱中 |
| --- | --- |
| `notebooks/**/*.md`（非目录/串联类） | 显示为知识点 |
| `notebooks/**/*.ipynb`、`src/`、`assets/`、`references/`、`tool/` | 默认不显示 |

引用一律相对路径，禁止机器相关绝对路径。

---

## Learning entry

- [notebooks/README.md](notebooks/README.md) — 视频、作业、学习步骤  
- [notebooks/线性代数目录.md](notebooks/线性代数目录.md) — 知识点清单与跳转  

---

## Related projects

- [Probabilistic_Machine_Learning](https://github.com/XXZY0626/Probabilistic_Machine_Learning) — 跨块知识地图与疏网全局图谱  
- 环境与 submodule 说明见主仓 `98_环境配置/README.md`

---

## License & acknowledgements

MIT License — 见 [LICENSE](LICENSE)。

知识来源：MIT OpenCourseWare [18.06SC Linear Algebra](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/)、[18.065 Matrix Methods…](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/)。本仓库是学习者整理与再组织，不是课程或教材的复制。
