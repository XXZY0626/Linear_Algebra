# 课程指南：3Blue1Brown 几何基础 → MIT 18.06SC → 18.065

> 本文件只讲**课程本身**：视频在哪、作业在哪、课程讲什么、怎么学一个知识点。  
> 有哪些知识点、怎么跳转 → [线性代数目录.md](线性代数目录.md)（知识点目录）  
> 项目 / Obsidian 同款呈现 → 仓库根 [README.md](../README.md)；细则 [`tool/obsidian_vault_setup/README.md`](../tool/obsidian_vault_setup/README.md)

本目录三条线，**推荐顺序**：

1. **3Blue1Brown《线性代数的本质》** — 在进 18.06SC **之前**建立向量/变换的**几何思想与基础直觉**  
2. **MIT 18.06SC** — 正式定义、证明与课堂体系  
3. **MIT 18.065** — 把矩阵方法接到数据与机器学习  

**Clone 后要用 Obsidian 复现笔记效果（给人 / Agent）：** 在仓库根执行 `python tool/obsidian_vault_setup/setup.py` 与 `--check` → 用 Obsidian **打开仓库根** → 信任并启用社区插件 → **不要**点 Folders to Graph / HTML Embed 的社区「更新」。

---

## 一、课程清单与视频链接

| 顺序 | 课程 | 本地目录 | 官方主页 | 视频 / 讲义入口 |
| --- | --- | --- | --- | --- |
| **① 先** | **3Blue1Brown Essence of Linear Algebra**（几何思想与基础直觉） | [`3Blue1Brown_The_Essence_Of_Linear_Algebra/`](3Blue1Brown_The_Essence_Of_Linear_Algebra/) | [系列说明](3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md) | 串联 [所有内容串联.md](3Blue1Brown_The_Essence_Of_Linear_Algebra/所有内容串联.md)；正文如 [Vectors.md](3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md)、[Linear_Combinations_Span_Basis.md](3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Basis.md) |
| **② 中** | **18.06SC Linear Algebra**（线性代数，Fall 2011） | `MIT_18.06SC_Linear Algebra_线性代数/` | [MIT OCW 18.06SC](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/) | [课程视频与讲义](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/lecture-notes/)、[教师见解](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/instructor-insights/) |
| **③ 后** | **18.065 Matrix Methods**（数据分析、信号处理与机器学习中的矩阵方法，Spring 2018） | `MIT_18.065 数据分析信号处理与机器学习中的矩阵方法/` | [MIT OCW 18.065](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/) | [课程视频与讲义](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/pages/lecture-notes/) |

> 说明：18.06SC 本地文件夹名里的 "Spring 2005" 是历史标注，实际课程是 Fall 2011，以上面官方链接为准。  
> 3Blue1Brown 目录写法（串联脊柱 vs 章节正文）见 [3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md](3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md)。它**不是** 18.06 的习题替代，而是进入课堂体系前的几何地基。

## 二、课程内容介绍

学习路径一句话：**先 3B1B 看懂「空间里发生了什么」→ 再 18.06SC 学会「矩阵为何如此定义、如何证明」→ 再 18.065 学会「这些方法怎么用在数据上」。**

### ① 3Blue1Brown《线性代数的本质》—— 18.06SC 之前的几何思想体系

目录：[`3Blue1Brown_The_Essence_Of_Linear_Algebra/`](3Blue1Brown_The_Essence_Of_Linear_Algebra/)

在正式啃 18.06SC 的符号与证明之前，用这一条线把**向量、线性组合、张成、基、线性变换**先在脑子里立成可操作的几何图景。目标不是刷题，而是建立「为什么后面那些定义说得通」的直觉底座；与 18.06SC **同主题对照**时，这里负责「看见」，课堂线负责「写严谨」。

- 向量两种看法与数乘/加法的几何含义  
- 线性组合、张成（span）、线性相关/无关、基与坐标  
- 矩阵即变换、行列式的面积/体积直观（后续章）  
- 特征与高维几何的铺垫（后续章）  

**本仓入口与进度**

- **串联脊柱**（复习扫读）：[所有内容串联.md](3Blue1Brown_The_Essence_Of_Linear_Algebra/所有内容串联.md)  
- **章节正文**（完整讲解 + 图示/互动）：[Vectors.md](3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md)（Ch1 已齐）、[Linear_Combinations_Span_Basis.md](3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Basis.md)（Ch2 已齐）；Ch3–10 待建  
- **呈现**：GitHub 用 [Pages 互动](https://xxzy0626.github.io/Linear_Algebra/) + 笔记内 PNG；Obsidian 用 `html-embed`（须先跑仓库根 `python tool/obsidian_vault_setup/setup.py`）  
- 写法细则：[3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md](3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md)

### ② 18.06SC —— 矩阵为什么这样定义

在 3B1B 几何直觉之上，从向量空间出发讲透线性代数的**核心结构与推导**，是课堂与习题的主体系。

- 向量空间、线性映射、四个基本子空间  
- 矩阵分解：LU / QR / 特征值 / SVD  
- 最小二乘与正交投影  
- 行列式、特征值与对角化  

### ③ 18.065 —— 这些矩阵方法怎么用在数据上

把 18.06SC 的理论接到数据与机器学习，是「数学 → 应用」的桥。

- 低秩近似与 SVD  
- 最小二乘与回归  
- PCA 与降维  
- 优化与机器学习中的矩阵方法  

18.06SC 与 18.065 共享 **SVD / 最小二乘 / 低秩**：前者偏定义与推导，后者偏用法与场景。知识点目录里可把同主题的 MIT 笔记与 3B1B 对应章对照排列。

## 三、作业与源文件放哪

**作业、讲义 PDF、数据集、作业源码等大文件只放本机，不进 git、不进 `assets/`。**

本机的本地资料根目录：

```
<仓库根>/.local/
├── assets/          大图、公式截图、GIF、视频
├── courseware/      讲座 PPT、讲义 PDF
├── homework/        作业 PDF / Word / 图片
├── homework_src/    作业原始代码（.py / .ipynb / .m）
├── datasets/        原始数据集
└── manifest.csv     本地资料清单（不入库）：id, 相对路径, 来源, 用途, 对应笔记
```

`.local/` 已被 `.gitignore` 忽略，clone 到别的机器不会带过去；换机器要自己把资料放回来。

**笔记里怎么引用**：正文不写本机绝对路径，只写"资料 id + 结论转述"，例如 `（来源：mit1806-lecture01，见 .local/manifest.csv）`。图示用小图放 `assets/` 并用相对路径引用（从课程目录出发是 `../../assets/figures/xxx.png`）；大图放 `.local/assets/`。

若某份资料以后要公开，再单独移到 `assets/` 或改成外链；默认不外发。

## 四、怎么学一个知识点（推荐步骤）

以一个主题为例（新概念建议 **先扫 3B1B 同主题章**，再进 18.06SC）：

1. **看目录定位**：打开 [线性代数目录.md](线性代数目录.md)，看清它属于哪条线、前置是什么。  
2. **（若有）先读 3B1B 几何章**：在 [`3Blue1Brown_The_Essence_Of_Linear_Algebra/`](3Blue1Brown_The_Essence_Of_Linear_Algebra/) 建立空间直觉。  
3. **读 18.06SC / 18.065 理论 md**：定义、推导、易错点。  
4. **跑 ipynb 验证**：点笔记里的 `.ipynb`，把公式变成可观察结果。  
5. **对照其它线**：共享主题（SVD / 最小二乘 / 低秩）对照另一门 MIT；几何再回看 3B1B。  
6. **做作业巩固**：作业 PDF 与源码在 `.local/homework/`、`.local/homework_src/`；做完把关键结论转述进笔记，不把原始文件塞进仓库。  
7. **连到全局**：在 Obsidian 图谱里悬停这个知识点，看它和哪些笔记相连；补上 `up` / `related` / `used_by` 字段，让它进入知识网络。  


每篇笔记遵循同一节奏：**问题定义 → 数学推导 → 代码验证 → 图形解释 → 小结**。

## 五、写代码与互跳

从仓库根目录启动 Jupyter，保证相对链接基准一致：

```bash
cd <仓库根目录>
jupyter lab
```

- 同课程笔记互跳：`01_vectors_and_spaces.ipynb`（同目录，最短）
- 跨课程：`../MIT_18.065 .../00_course_overview.ipynb`
- 回本指南：`../README.md`
- md 跳 ipynb 用标准 Markdown 链接 + 相对路径，**不要用 `[[双链]]`**（ipynb 是附件，双链不生效）；md 跳 md 才用 `[[双链]]`，这样能进图谱。
- 不能稳定跳到 ipynb 的某个 cell；需要定位时，在链接文字里带搜索词，打开后 `Ctrl+F`。

## 六、规范变更记录

| 日期 | 变更 | 原因 |
| --- | --- | --- |
| 2026-12-20 | Ch2 正名 `Linear_Combinations_Span_Basis`（弃用 `…_Bases`）；§6 静图 PNG；项目级 [`CHANGELOG.md`](../CHANGELOG.md) | 对齐 basis / 3B1B 标题；github.io 已承载互动，笔记不再依赖 orbit GIF 与冗长发布说明 |
| 2026-12-19 | 根 README：github.io 为主查阅入口；`docs/`=构建产物；[`tool/pages_site/MAINTENANCE.md`](../tool/pages_site/MAINTENANCE.md) | 读站 vs 改源分工；给 Agent 可维护的站点准则 |
| 2026-12-01 | v0：确定两门课目录、大文件只存 `.local/`、相对路径互跳 | 先跑起来再磨合 |
| 2026-12-05 | 重构为「课程指南」：视频链接、作业位置、内容介绍、学习步骤；知识点清单移到 `线性代数目录.md` | 区分课程指南与知识点目录，避免内容混杂 |
| 2026-12-08 | 增加 3Blue1Brown 辅线目录；约定「所有内容串联」= 精炼复习脊柱、各章独立 md = 图谱正文 | 避免串联与正文长文重复；支持分屏与密网双链 |
| 2026-12-19 | 课程内容介绍补 3B1B；文首指向 `tool/obsidian_vault_setup`（信任插件、勿点社区更新） | clone 后 Agent/协作者可复现笔记呈现 |
| 2026-12-19 | 将 3B1B 提到「二、课程内容介绍」**第一节**，明确为 18.06SC 之前的几何思想体系 | 推荐路径：几何地基 → 课堂体系 → 数据应用 |
