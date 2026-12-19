---
type: 知识点
layer: "1_Theoretical_Basics"
tags: [线性代数, 3Blue1Brown, 线性组合, 张成, 基]
status: 草稿
up: []
down: []
related: []
used_by: []
---
> 该篇笔记对应 3Blue1Brown《线性代数的本质》第 2 章「Linear combinations, span and bases」。课程视频：[02 - 线性组合、张成空间与基](https://www.bilibili.com/video/BV1ys411472E?p=3)。图示与代码：[Linear_Combinations_Span_Bases.ipynb](Linear_Combinations_Span_Bases.ipynb)。课程脊柱（精炼复习）：[所有内容串联](所有内容串联.md)。分工说明：[README.md](README.md)

# 线性组合、张成与基

上一章把向量说成「箭头」和「数字列表」，并强调线代围着**加法**与**数乘**转。本章问三件事：1

1. 几个向量怎样用加法和数乘合在一起？→ **线性组合**「linear combination」
2. 这样能到达哪些向量？→ **张成**「span」
3. 怎样选一组「刚好够用、又不浪费」的向量当尺子？→ **基**「basis」

主要用**二维**把概念钉牢，再用**三维**看清「平面 / 全空间」和「多余的向量」。互动与重导图见同名 [Linear_Combinations_Span_Bases.ipynb](Linear_Combinations_Span_Bases.ipynb)。

---

## 1. 从上一章接过来：坐标 = 对基向量数乘再相加

选定平面坐标系后，有两个特别的单位向量：

- $\hat{\mathrm{i}}$「i-hat」：沿 $x$ 轴正方向，长度 $1$；  
- $\hat{\mathrm{j}}$「j-hat」：沿 $y$ 轴正方向，长度 $1$。

于是数字列表里的每个分量，都可以看成**缩放其中一个单位向量的标量**。例如

$$
\begin{bmatrix}
3\\\\
-2
\end{bmatrix} = 3\hat{\mathrm{i}} + (-2)\hat{\mathrm{j}}.
$$

先把 $\hat{\mathrm{i}}$ 拉长到 $3$，再把 $\hat{\mathrm{j}}$ 反向缩放到长度为 $2$，尖接尾后得到目标箭头。这与 [Vectors](Vectors.md) 里「从原点出发、分量沿轴走多远」是同一件事，只是这里把「沿轴的单位步」明确叫成基向量。

<p align="center">
<img src="../../assets/figures/3b1b_ch02_std_basis_combo.png" width="400" alt="标准基下 3 i-hat 加 -2 j-hat">
</p>

> 图由 [Linear_Combinations_Span_Bases.ipynb](Linear_Combinations_Span_Bases.ipynb) 生成。

$\hat{\mathrm{i}}$ 与 $\hat{\mathrm{j}}$ 合起来，叫做这个坐标系的**基向量**（basis vectors）。  
**每当我们用一对数描述平面向量，都默认依赖当前正在使用的那一组基。**

---

## 2. 换一组基：仍能互译，但「配方」不同

不一定非用 $\hat{\mathrm{i}}, \hat{\mathrm{j}}$。另选两个不共线的向量当基，例如

$$
\vec{v}₁ = \begin{bmatrix}
1\\\\
1
\end{bmatrix},\quad \vec{v}₂ = \begin{bmatrix}
1\\\\
-1
\end{bmatrix}.
$$

上一节那根**同一个**几何箭头——尖端仍在 $(3,-2)$——现在可以改写成

$$
\begin{bmatrix}
3\\\\
-2
\end{bmatrix} = \frac{1}{2}\vec{v}₁ + \frac{5}{2}\vec{v}₂,
$$

因为 $\frac{1}{2}(1,1)+\frac{5}{2}(1,-1)=(3,-2)$。  
于是：在标准基下，它的坐标是 

$$
\begin{bmatrix}
3\\\\
-2
\end{bmatrix}
$$

；在 ｛ $\vec{v}₁$, $\vec{v}₂$ ｝ 这组新基下，坐标变成 

$$
\begin{bmatrix}
\frac{1}{2}\\\\
\frac{5}{2}
\end{bmatrix}
$$

。箭头没变，**数对变了**。

<p align="center">
<img src="../../assets/figures/3b1b_ch02_alt_basis_combo.png" width="400" alt="同一向量 [3,-2] 在另一组基下的线性组合">
</p>

> 图由 [Linear_Combinations_Span_Bases.ipynb](Linear_Combinations_Span_Bases.ipynb) 生成。

新基同样允许「数对 ↔ 箭头」互译——翻译机制还在，尺子换了。从数到箭头的配方变成「 $x\vec{v}₁, y\vec{v}₂$ 」，不再是标准基下的

$$
3\hat{\mathrm{i}}+(-2)\hat{\mathrm{j}}.
$$

两套坐标之间怎样**精确换算**（怎样从 $(3,-2)$ 系统地得到 $\left(\frac{1}{2},\frac{5}{2}\right)$，或反过来），要等到矩阵与线性变换几章才算清楚（见脊柱 [所有内容串联](所有内容串联.md#chapter-3-matrices-as-linear-transformations)）。本章只立牌：换基 = 换一套系数的含义。

---

## 3. 线性组合（linear combination）

把上面的手续说成定义：

> 若干向量各自乘上一个标量，再全部加起来，得到的新向量叫做这些向量的一个**线性组合**。

二维两个向量时：

$$
a\vec{v} + b\vec{w}.
$$

三维三个向量时：

$$
a\vec{v} + b\vec{w} + c\vec{u}.
$$

这正是 [Vectors](Vectors.md) 里两种运算的合用：先数乘，再加法。后面「张成」「基」都建立在线性组合之上。

---

## 4. 张成（span）：二维三种情形

固定一个标量、让另一个自由变化时，线性组合的终点往往扫出一条**过原点的直线**。  
若让两个标量**同时**自由变化，看「所有可能得到的向量」，二维里常见三种结局：

| 初始两个向量            | 张成出来的东西        |
| ----------------- | -------------- |
| 方向不同（不共线）         | 整个二维平面上的全部向量   |
| 共线（含其中一个为零、另一个非零） | 一条过原点的直线上的全部向量 |
| 都是零向量             | 只剩原点那一个向量      |

**定义**：所有能写成给定向量之线性组合的向量，组成的集合，叫做这些向量的**张成空间**（span）。

<p align="center">
<img src="../../assets/figures/3b1b_ch02_span_2d_cases.png" width="520" alt="二维张成：整平面与共线成直线">
</p>

> 图由 [Linear_Combinations_Span_Bases.ipynb](Linear_Combinations_Span_Bases.ipynb) 生成。

一句话接回上一章：两个向量的张成，其实是在问——**只用加法和数乘，你能从它们出发到达哪些向量？**

---

## 5. 技巧：把向量看作点

若只盯一根箭头，画成箭头很自然。  
若要同时想象「一整条直线 / 整个平面上的全部向量」，箭头会挤成一团。习惯做法是：

- 仍规定起点在原点；  
- 只用**终点**代表该向量（把向量看作点）。

于是：「落在某直线上的全部向量」≈ 看那条直线本身；「全部二维向量」≈ 看整个平面。下面三维张成也靠这个画法。

---

## 6. 张成（span）：三维

> 下面图可**直接拖转**看张成：GitHub 网页预览拖三维模型；本地 Obsidian 阅读视图可拖彩色图并调标量。静帧 PNG 两边都能看。

### 两个向量

在三维空间里取两个指向不同方向的向量，它们的全体线性组合，一般填满某个**过原点的平面**——所有终点落在这个平面上的向量，就是这两个向量的张成。

<p align="center">
<img src="../../assets/figures/3b1b_ch02_span_3d_plane.png" width="420" alt="三维中两向量张成过原点的平面">
</p>

> **图（两边）**：上方 PNG 是静图对照。**同款可调 $a,b$ 互动（Plotly）**：[GitHub Pages · 两向量张成平面](https://xxzy0626.github.io/Linear_Algebra/interactive/ch02/3b1b_ch02_span_3d_plane_interactive.html)（与下方 Obsidian `html-embed` 同源）。GitHub 笔记页本身不能跑 JS，故不能在 blob 里直接嵌滑条。

```html-embed
file: assets/figures/3b1b_ch02_span_3d_plane_interactive.html
height: 720
```


### 再加上第三个向量

三个向量的线性组合：

$$
a\vec{v} + b\vec{w} + c\vec{u}.
$$

- 若第三个向量**已经落在**前两个所张成的平面上，再怎么调 $c$，也离不开这个平面 → **张成不变**（第三个是「多余」的）。  
- 若第三个指向平面外，缩放它会把那张平面沿其方向来回平移，从而**扫过整个三维空间** → 张成变成全部三维向量。

<p align="center">
<img src="../../assets/figures/3b1b_ch02_span_3d_third.png" width="520" alt="第三向量在平面上或穿出平面：左 u 在平面，右 u 穿出">
</p>

**上方 PNG 对照（静图，笔记内即可看清）**

- **左**：`u in plane → span unchanged` —— $u$ 落在 $\mathrm{span}$｛ $v$, $w$ ｝上，张成仍是平面。  
- **右**：`u out of plane → can fill space` —— $u$ 穿出平面，可与 $v,w$ 一起张成全空间。

**同款可调参数互动（推荐，与本地 Obsidian 一致）**

- [GitHub Pages · 第三向量扫空间](https://xxzy0626.github.io/Linear_Algebra/interactive/ch02/3b1b_ch02_span_3d_sweep_interactive.html)（可调 $a,b,c$、拖转；输入框可填精确值如 `0`）  
- 索引：[Linear Algebra · 互动图](https://xxzy0626.github.io/Linear_Algebra/)

**可选 · 粗网格（GitHub `.stl` 查看器，无颜色/轴标签，观感远弱于上方 PNG）**

- [u 在平面 · 粗网格](../../assets/figures/3b1b_ch02_span_3d_u_in_plane.stl)（对应上图**左**）  
- [u 穿出平面 · 粗网格](../../assets/figures/3b1b_ch02_span_3d_u_out_plane.stl)（对应上图**右**）

> **图（两边）**：PNG = 彩色对照；Pages = 真互动；`.stl` 仅可选粗拖。**Obsidian**：下一方块 `html-embed` 同 Pages（GitHub blob 上该围栏只是普通短代码，不是缺图）。

```html-embed
file: assets/figures/3b1b_ch02_span_3d_sweep_interactive.html
height: 720
```


---
## 7. 线性相关与线性无关

用语：

- **线性相关**（linearly dependent）：这组向量里至少有一个是多余的——去掉它，张成不缩小；等价说法：其中一个可以写成其余向量的线性组合（它已落在其余向量的张成里）。  
- **线性无关**（linearly independent）：每个向量都给张成贡献了新的方向；去掉任何一个，张成都会变小。

二维里：两个共线向量相关；两个不共线向量无关。  
三维里：落在前两个张成平面上的第三个向量，与前两个相关；穿出平面的第三个，与前两个无关（三者一起可无关地张成全空间）。

<p align="center">
<img src="../../assets/figures/3b1b_ch02_dependent_independent.png" width="520" alt="线性相关与线性无关示意">
</p>

> 图由 [Linear_Combinations_Span_Bases.ipynb](Linear_Combinations_Span_Bases.ipynb) 生成。

---

## 8. 基（basis）的严格说法

> 向量空间的一组**基**，是**张成该空间**、并且**线性无关**的一组向量。

为何合乎情理？

- **张成**：尺子要够用——目标空间里每个向量都能写成它们的线性组合（都有坐标）。  
- **线性无关**：尺子不浪费——没有多余向量；坐标在这组基下是唯一的。

标准基 ｛ $\hat{\mathrm{i}}$, $\hat{\mathrm{j}}$ ｝ 张成全平面且无关，所以是 $\mathbb{R}^2$ 的一组基。  
任意两个不共线的平面向量，同样是 $\mathbb{R}^2$ 的一组基——只是坐标数值与标准基下不同（换算见后文矩阵章）。

---

## 学完后面章节再回来看

1. **不同坐标系（不同基）之间的确切换算** → 矩阵把「新坐标」映成「标准坐标」等；见 [所有内容串联](所有内容串联.md#chapter-3-matrices-as-linear-transformations) 及后续复合、换基相关章。  
2. **列空间 / 零空间** 会把「张成」「相关」说成矩阵语言；见脊柱 Chapter 6 一带。  
3. **抽象向量空间**里，「基」的定义形式不变，对象可以不再是箭头；见系列末章接口。

---

## 与谁相连

- 前置（up）：[Vectors](Vectors.md)（对象 + 加法 / 数乘 + 从原点出发的坐标）。  
- 下级（down）：Chapter 3「矩阵与线性变换」（正文待建；路径见 [所有内容串联](所有内容串联.md)）。  
- 联想（related）：可与 MIT 18.06SC 中线性无关 / 基 / 维数条目对照（有笔记后补链）。  
- 被用于（used_by）：矩阵列的张成、维数、特征问题等后续几乎所有主题。

## 谁引用了本页

```dataview
TABLE WITHOUT ID file.link AS "引用了本页的笔记", file.folder AS "所在目录"
FROM ""
WHERE contains(file.outlinks, this.file.link) AND file.name != this.file.name
```
