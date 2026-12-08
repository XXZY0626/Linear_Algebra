# 课程指南：两门 MIT 线性代数课

> 本文件只讲**课程本身**：视频在哪、作业在哪、课程讲什么、怎么学一个知识点。
> 有哪些知识点、怎么跳转 → [线性代数目录.md](线性代数目录.md)（知识点目录）
> 项目是什么、怎么用 Obsidian → 仓库根目录 `README.md`

本目录存放两门线性代数课程的内容：**MIT 18.06SC**（基础）与 **MIT 18.065**（矩阵方法在数据与机器学习中的应用）。

---

## 一、课程清单与视频链接

| 课程 | 本地目录 | 官方主页 | 视频 / 讲义入口 |
| --- | --- | --- | --- |
| **18.06SC Linear Algebra**（线性代数，Fall 2011） | `MIT_18.06SC_Linear Algebra_线性代数/` | [MIT OCW 18.06SC](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/) | [课程视频与讲义](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/lecture-notes/)、[教师见解](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/instructor-insights/) |
| **18.065 Matrix Methods**（数据分析、信号处理与机器学习中的矩阵方法，Spring 2018） | `MIT_18.065 数据分析信号处理与机器学习中的矩阵方法/` | [MIT OCW 18.065](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/) | [课程视频与讲义](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/pages/lecture-notes/) |
| **3Blue1Brown Essence of Linear Algebra**（几何直观辅线） | `3Blue1Brown_The_Essence_Of_Linear_Algebra/` | [系列说明](3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md) | 串联脊柱 [所有内容串联.md](3Blue1Brown_The_Essence_Of_Linear_Algebra/所有内容串联.md)；章节正文如 [Vectors.md](3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md) |

> 说明：18.06SC 的本地文件夹名里保留 "Spring 2005" 是历史标注，实际课程是 Fall 2011，以上面官方链接为准。  
> 3Blue1Brown 线：**串联精炼** vs **章节正文** 分工见该目录 [README.md](3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md)；与 MIT 线互补，不互相替代。

## 二、课程内容介绍

### 18.06SC —— 矩阵为什么这样定义

从向量空间出发，讲透线性代数的核心结构，是后续一切的基础。

- 向量空间、线性映射、四个基本子空间
- 矩阵分解：LU / QR / 特征值 / SVD
- 最小二乘与正交投影
- 行列式、特征值与对角化

### 18.065 —— 这些矩阵方法怎么用在数据上

把 18.06SC 的理论接到数据与机器学习，是"数学 → 应用"的桥。

- 低秩近似与 SVD
- 最小二乘与回归
- PCA 与降维
- 优化与机器学习中的矩阵方法

两门课共享 **SVD / 最小二乘 / 低秩** 三个主题——18.06SC 讲定义与推导，18.065 讲用法与场景。知识点目录里把同主题的两门课笔记对照排列。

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

以一个主题（如"向量范数与最小二乘"）为例：

1. **看目录定位**：打开 [线性代数目录.md](线性代数目录.md)，找到这个知识点，看清它属于哪门课、前置是什么。
2. **读理论 md**：打开对应的 `.md` 知识点笔记，读懂定义、直觉、公式和易错点。
3. **跑 ipynb 验证**：点笔记里的 `.ipynb` 链接，在 JupyterLab 里跑代码、看作图，把抽象公式变成可观察的结果。
4. **对照另一门课**：如果是共享主题（SVD / 最小二乘 / 低秩），再看另一门课的同主题笔记，理解"定义"与"应用"两侧。
5. **做作业巩固**：作业 PDF 与源码在 `.local/homework/`、`.local/homework_src/`；做完把关键结论转述进笔记，不把原始文件塞进仓库。
6. **连到全局**：在 Obsidian 图谱里悬停这个知识点，看它和哪些笔记相连；补上 `up` / `related` / `used_by` 字段，让它进入知识网络。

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
| 2026-12-01 | v0：确定两门课目录、大文件只存 `.local/`、相对路径互跳 | 先跑起来再磨合 |
| 2026-12-05 | 重构为「课程指南」：视频链接、作业位置、内容介绍、学习步骤；知识点清单移到 `线性代数目录.md` | 区分课程指南与知识点目录，避免内容混杂 |
| 2026-12-08 | 增加 3Blue1Brown 辅线目录；约定「所有内容串联」= 精炼复习脊柱、各章独立 md = 图谱正文 | 避免串联与正文长文重复；支持分屏与密网双链 |
