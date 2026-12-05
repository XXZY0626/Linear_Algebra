# Linear Algebra · 线性代数知识库

以 MIT 18.06SC 与 MIT 18.065 为主线，沉淀线性代数的**理论推导、代码实现与可视化解释**。

> 本文件只讲**项目本身**：这是什么、目录怎么组织、怎么用 Obsidian 和插件阅读。
> 课程怎么学 → [notebooks/README.md](notebooks/README.md)（课程指南）
> 有哪些知识点、怎么跳转 → [notebooks/线性代数目录.md](notebooks/线性代数目录.md)（知识点目录）

---

## 一、这是什么

一个可复现、可引用、可迁移的线性代数知识工程骨架，沿用 [XXZY0626/Linear_Algebra](https://github.com/XXZY0626/Linear_Algebra) 的主题并保留其 MIT LICENSE。原始仓库只有 README / LICENSE / .gitignore，现在的目录结构是为知识沉淀重构的。

它同时也挂在主项目 `Probabilistic_Machine_Learning` 中（submodule）：主项目关注**跨知识点关联**与深度学习发展路径上的全局图谱（宜疏）；**本仓库专注线性代数块内部**的讲解与课内关联（图谱可以更密）。笔记内容来自同一上游、统一更新；阅读配置与图谱插件各管各的。维护者本地副本另见 `README-阅读配置说明.md`（不入库）；主项目说明见 PML 的 `98_环境配置/README.md`。

## 二、目录框架及含义

```
Linear_Algebra/
├── README.md              本文件：项目介绍
├── README-阅读配置说明.md  本地副本专属：两处定位、同步、配置说明（不入库）
├── requirements.txt       Python 依赖
├── .gitignore             忽略临时文件、.local/、本机 Obsidian 配置
│
├── notebooks/             课程笔记：理论 + 代码混排
│   ├── README.md          课程指南（视频、作业、学习步骤）
│   ├── 线性代数目录.md  知识点目录（清单 + 跳转）
│   └── <课程目录>/         每门课的 .ipynb 与 .md 知识点
│
├── src/                   从 notebook 提炼的可复用 Python 模块
├── assets/                随仓库分发的静态资源（图、GIF、音视频）
└── references/            讲义、论文、作业、数据集、草稿
    └── .local/            本机大文件（不入库）
```

**四类内容的分工**（"知识节点"与"素材"是两回事）：

| 目录 | 放什么 | 在 Obsidian 图谱里 |
| --- | --- | --- |
| `notebooks/**/*.md` | 知识点讲解（理论、定义、推导） | **显示**为灰色知识点节点 |
| `notebooks/**/*.ipynb` | 代码验证、作图、实现 | 不显示（附件） |
| `src/` | 可复用代码 | 不显示 |
| `assets/` | 示意图等静态资源 | 不显示 |
| `references/`、`.local/` | 讲义、论文、作业、数据 | 不显示 |

文件归属规则：推导与实验进 `notebooks/`，可复用函数进 `src/`（要有 docstring 与类型注解），图片音视频进 `assets/`，讲义论文作业数据进 `references/`（大文件放 `.local/`）。`assets/` 只放服务于展示的非代码静态文件，任何原始资料都不放这里。

引用一律用相对路径，禁止绝对路径（`C:\...`、`/home/...`、`file:///...`）。Clone 到任意机器后必须仍能渲染。各目录自己的 README 写具体约定（如 `assets/README.md`、`references/README.md`）。

## 三、用 Obsidian 阅读

**配置说明**：本仓库的 `.obsidian/` 不入库（在 `.gitignore` 里），所以 clone 下来需要自己放一份阅读配置，或向维护者索取本地配置副本。

1. 用 Obsidian「打开本地仓库文件夹」选中本目录。
2. 点「信任仓库作者并启用插件」。
3. 按 `Ctrl + G` 打开全局图谱：红色中心「线性代数知识库」→ 蓝色 `notebooks` → 橙色/绿色课程夹 → 灰色课内知识点。ipynb、图片、讲义、README/目录/串联默认不显示，块内关联可密。

图谱参数在 `.obsidian/plugins/folders2graph/data.json`（不入库）。补丁源码在 [`tool/Obsidian全局图谱插件工具/`](tool/Obsidian全局图谱插件工具/README.md)（**入库**，版本 `1.2.0+block.1`，与主项目 `layered.*` 分治）。

### 插件

| 插件 | 作用 |
| --- | --- |
| Dataview | 按属性自动汇总知识点表格 |
| Breadcrumbs | 沿 `up` 字段显示层级路径 |
| Folders to Graph（`1.2.0+block.1`） | 块内密网：文件夹层级、折叠、放射布局、悬停关联 |
| Hover Editor | 悬停链接弹出预览小窗 |
| In-File Navigation History | `Alt + [` / `Alt + ]` 精确后退 / 前进 |

**注意**：不要点 Folders to Graph 的「更新」。clone 后在 `tool/Obsidian全局图谱插件工具/` 执行 `python apply.py` 生成本地 `.obsidian` 插件；或向维护者索取阅读配置副本。

## 四、用 Jupyter 写代码

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

从仓库根目录启动，notebook 里通过相对路径导入 `src`，无需安装包。笔记之间的相对路径互跳、大文件放 `.local/` 等细节见 [notebooks/README.md](notebooks/README.md)。

## 五、内容入口

- [notebooks/README.md](notebooks/README.md)：课程指南——视频链接、作业位置、学习步骤
- [notebooks/线性代数目录.md](notebooks/线性代数目录.md)：知识点目录——有哪些知识点、怎么跳转

## 六、许可与致谢

原仓库 LICENSE（MIT）保留在 `LICENSE`。知识来源：MIT OpenCourseWare 18.06SC Linear Algebra、18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine Learning。
