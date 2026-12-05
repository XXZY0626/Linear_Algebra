笔记中主要存放两个线性代数相关课程内容笔记
MIT18.06: Linear Algebra 线性代数 ————— Spring 2005
课程链接：[教师见解 |线性代数 |数学 |麻省理工学院开放课件 (mit.edu)](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/instructor-insights/)

> 本节是 **v0 草稿**。撰写规范会在实际写了几篇之后继续磨合修改，每次改动记在文末「规范变更记录」，不要求一次定死。

## 课程清单与官方入口（v0）

| 课程 | 本地目录 | 官方主页 | 说明 |
| --- | --- | --- | --- |
| 18.06SC Linear Algebra（线性代数，Fall 2011；文件夹名里的 Spring 2005 按你的主题标注保留） | `MIT_18.06SC_Linear Algebra_线性代数/` | [MIT OCW 18.06SC](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/) | 你上面写的[教师见解](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/instructor-insights/)保留为补充入口 |
| 18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine Learning（Spring 2018） | `MIT18.065 数据分析信号处理与机器学习中的矩阵方法/` | [MIT OCW 18.065](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/) | 低秩、SVD、优化与机器学习视角 |

本 `README.md` 就是 notebooks 的总索引：课程清单 + 主题对照表都放这里，不另建首页笔记。

# notebooks/ 约定

交互式推导与实验：**理论 + 代码混排**，一篇笔记讲清一个知识点。

## 命名规范

```
NN_slug.ipynb
```

- `NN` 为两位数字，按知识地图模块顺序递增（01 向量空间、02 分解、03 最小二乘、04 降维）。
- `slug` 用小写英文与下划线，例如 `01_vectors_and_spaces.ipynb`。

## 单篇笔记结构

每个 Markdown cell 依次回答：

1. **问题定义**：这个知识点解决什么问题？
2. **数学推导**：公式、矩阵形状、假设条件。
3. **代码验证**：调用 `src` 里的函数或手写最小实现。
4. **图形解释**：引用 `../assets/figures/` 中的图，或现场绘图。
5. **小结**：一句话结论 + 易错点。

## 引用资源

笔记实际位于 `notebooks/<课程目录>/` 下，比 `notebooks/` 又深一级：

- 引用仓库内轻量 `assets/` 时向上两级：

  ```markdown
  ![SVD 示意](../../assets/diagrams/svd.svg)
  ```

- Python 显示仓库内小图：

  ```python
  from IPython.display import Image, display
  display(Image('../../assets/figures/convergence.png'))
  ```

- 大图按下面的「大文件方案」走 `../../.local/assets/...`。

- **禁止绝对路径**（`C:\...` / `/home/...`），禁止引用 `references/` 中的原始 PDF 或数据集路径。讲义结论请转述为 Markdown 文本或自己重绘的图。

## 提炼规则

当某段代码在两篇以上笔记重复出现时，把它移到 `src/` 对应模块，并在原笔记中改为导入调用。

---

## 大文件方案（已确定：只存本地，不入库）

**决策**：大图、作业、作业源文件、讲座 PPT / PDF、数据集、音视频等，**只保存在本机，不进 git，不进 `assets/`**。仓库里只有代码、笔记和文字说明。

本地根目录：

```
F:\Product\DeepLearning\Linear_Algebra\.local\
```

这个目录在仓库内但已被 `.gitignore` 忽略，Clone 到别的机器不会带过去；换机器时需要你自己把资料放回来。结构如下：

```
.local/
├── assets/          大图、公式截图、GIF、视频（PNG/SVG/JPG/GIF/MP4）
├── courseware/      讲座 PPT、讲义 PDF
├── homework/        作业 PDF / Word / 图片
├── homework_src/    作业原始代码（.py / .ipynb / .m）
├── datasets/        原始数据集
└── manifest.csv     本地资料清单（不入库）：id, 相对路径, 来源, 用途, 对应笔记
```

引用方式（从课程目录里的 notebook 出发，向上一级到仓库根）：

```markdown
![SVD 几何示意](../../.local/assets/svd-geometry.png)
```

```python
from IPython.display import Image, display
display(Image('../../.local/assets/convergence.png'))
```

从本 `README.md`（在 `notebooks/` 下）引用则是 `../.local/assets/xxx.png`。

**规则**

1. 仓库内 `assets/` 只保留必须随仓库分发的小示意图（建议 SVG、尽量 < 100 KB）；大图一律进 `.local/assets/`。
2. 笔记正文不写 PPT / PDF / 数据集的本机路径，只写「资料 id + 结论转述」，例如：`（来源：mit1806-lecture01，见 .local/manifest.csv）`。
3. 后续你要补充某份资料时，告诉我文件名和用途，我加进 `.local/manifest.csv` 并在对应笔记里登记，不需要改仓库结构。
4. 若某份资料以后决定公开，再单独把它移到仓库 `assets/` 或改成外链；默认不外发。

---

## Notebook 之间怎么互跳（低延迟方案）

**做法：相对路径 Markdown 链接 + JupyterLab。** 点击 Markdown 里的 `.ipynb` 链接，JupyterLab 直接在当前标签/窗口打开目标笔记，不做 HTML 转换、不发网络请求，延迟基本等于本地打开文件。

启动方式（**必须从仓库根目录启动**）：

```bash
cd F:\Product\DeepLearning\Linear_Algebra
jupyter lab
```

### 三种链接

从 `MIT_18.06SC_Linear Algebra_线性代数/03_least_squares.ipynb` 出发：

```markdown
[课程索引](../README.md)
[上一讲](02_matrix_decomposition.ipynb)
[下一讲](04_pca.ipynb)
[关联：18.065 低秩近似](<../MIT18.065 数据分析信号处理与机器学习中的矩阵方法/03_low_rank.ipynb>)
```

- 同课程：`文件名.ipynb`（同目录，最短）
- 跨课程：`../另一课程目录/文件.ipynb`（`..` 回到 `notebooks/`）
- 回索引：`../README.md`

### 每篇笔记顶部的固定导航 cell

新建笔记时，第一格用这个模板：

```markdown
[课程索引](../README.md) · [上一讲](NN_previous.ipynb) · [下一讲](NN_next.ipynb) · [关联主题](<../MIT18.065 数据分析信号处理与机器学习中的矩阵方法/NN_related.ipynb>)

**主题**：xxx　**课程**：18.06SC / 18.065　**前置**：xxx
```

导航 cell 里的链接填错或目标文件还没建时，先保留占位链接并在括号标注 `（待建）`，不要写绝对路径。

### 主题对照表（维护入口）

总索引就是本 `README.md`。新增笔记时，在这里加一行，让两门课的同主题能互跳：

| 主题 | 18.06SC 笔记 | 18.065 笔记 | 备注 |
| --- | --- | --- | --- |
| 向量空间与范数 | `MIT_18.06SC_Linear Algebra_线性代数/01_vectors_and_spaces.ipynb` | （待建） | 先建 18.06SC |
| SVD / 低秩近似 | （待建） | （待建） | 两课共通主题，建成后互链 |

### .md 能不能跳到 notebook 里的某一段？

- **能跳到文件**：`[01 向量范数](MIT_18.06SC_Linear Algebra_线性代数/01_vectors_and_spaces.ipynb)`，点击打开整篇笔记。
- **不能稳定跳到某个 cell / 某一节**：JupyterLab 原生没有跨文件的 cell 锚点，Markdown 里的 `#anchor` 对 `.ipynb` 不保证生效，点进去通常停在开头。
- 本项目的规范是**一篇笔记一个知识点**，所以文件级跳转一般就够了。
- 需要定位到具体小节时，在链接文字里带上搜索词，读者打开文件后 `Ctrl+F` 搜该标题：

  ```markdown
  [最小二乘求解（打开后搜索「2. 最小二乘」）](MIT_18.06SC_Linear Algebra_线性代数/01_vectors_and_spaces.ipynb)
  ```

- 如果以后确实要网页级精准锚点，可考虑 Jupyter Book / `nbconvert` HTML 方案，但那需要构建步骤，不作为日常互跳方式。

### 低延迟原则

- 只用相对路径；不用 `file:///F:/...`、不用 `C:\...`。
- 不用 JS `window.location` 跳转，Markdown 链接最稳，JupyterLab 和 VS Code 都认。
- 日常阅读直接 `.ipynb`；`nbconvert` / 静态站点只用于对外分享，不作为日常互跳方式。
- 大图放 `.local/`，不要内嵌 base64；笔记里只放路径和短说明。
- 从仓库根目录启动 Jupyter，保证所有相对链接的基准一致。

---

## 规范变更记录

| 日期 | 变更 | 原因 |
| --- | --- | --- |
| 2026-12-01 | v0：确定两门课目录、大文件只存 `.local/`、相对路径互跳、README 作总索引 | 先跑起来再磨合；规范可随时改 |
