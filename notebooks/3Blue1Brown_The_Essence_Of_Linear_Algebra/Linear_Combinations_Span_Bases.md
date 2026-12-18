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
> 该篇笔记对应 3Blue1Brown《线性代数的本质》第 2 章「Linear combinations, span and bases」。课程视频：[02 - 线性组合、张成空间与基](https://www.bilibili.com/video/BV1ys411472E?p=3)。图示与代码：[Linear_Combinations_Span_Bases.ipynb](Linear_Combinations_Span_Bases.ipynb)。课程脊柱（精炼复习）：[[所有内容串联]]。分工说明：[README.md](README.md)

# 线性组合、张成与基

上一章把向量说成「箭头」和「数字列表」，并强调线代围着**加法**与**数乘**转。本章问三件事：

1. 几个向量怎样用加法和数乘合在一起？→ **线性组合**「linear combination」
2. 这样能到达哪些向量？→ **张成**「span」
3. 怎样选一组「刚好够用、又不浪费」的向量当尺子？→ **基**「basis」

主要用**二维**把概念钉牢，再用**三维**看清「平面 / 全空间」和「多余的向量」。互动与重导图见同名 [Linear_Combinations_Span_Bases.ipynb](Linear_Combinations_Span_Bases.ipynb)。

---

## 1. 从上一章接过来：坐标 = 对基向量数乘再相加

选定平面坐标系后，有两个特别的单位向量：

- $\hat{\imath}$「i-hat」：沿 $x$ 轴正方向，长度 $1$；  
- $\hat{\jmath}$「j-hat」：沿 $y$ 轴正方向，长度 $1$。

于是数字列表里的每个分量，都可以看成**缩放其中一个单位向量的标量**。例如

$$
\begin{bmatrix} 3 \\ -2 \end{bmatrix}
=
3\,\hat{\imath}
+
(-2)\,\hat{\jmath}.
$$

先把 $\hat{\imath}$ 拉长到 $3$，再把 $\hat{\jmath}$ 反向缩放到长度为 $2$，尖接尾后得到目标箭头。这与 [[Vectors]] 里「从原点出发、分量沿轴走多远」是同一件事，只是这里把「沿轴的单位步」明确叫成基向量。

<p align="center">
<img src="../../assets/figures/3b1b_ch02_std_basis_combo.png" width="400" alt="标准基下 3 i-hat 加 -2 j-hat">
</p>

> 图由 [Linear_Combinations_Span_Bases.ipynb](Linear_Combinations_Span_Bases.ipynb) 生成。

$\hat{\imath}$ 与 $\hat{\jmath}$ 合起来，叫做这个坐标系的**基向量**（basis vectors）。  
**每当我们用一对数描述平面向量，都默认依赖当前正在使用的那一组基。**

---

## 2. 换一组基：仍能互译，但「配方」不同

不一定非用 $\hat{\imath}$、$\hat{\jmath}$。另选两个不共线的向量当基，例如

$$
\vec{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix},\quad
\vec{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

上一节那根**同一个**几何箭头——尖端仍在 $(3,-2)$——现在可以改写成

$$
\begin{bmatrix} 3 \\ -2 \end{bmatrix}
=
\frac{1}{2}\,\vec{v}_1
+
\frac{5}{2}\,\vec{v}_2,
$$

因为 $\frac{1}{2}(1,1)+\frac{5}{2}(1,-1)=(3,-2)$。  
于是：在标准基下，它的坐标是 $\begin{bmatrix} 3 \\ -2 \end{bmatrix}$；在 $\{\vec{v}_1,\vec{v}_2\}$ 这组新基下，坐标变成 $\begin{bmatrix} \frac{1}{2} \\ \frac{5}{2} \end{bmatrix}$。箭头没变，**数对变了**。

<p align="center">
<img src="../../assets/figures/3b1b_ch02_alt_basis_combo.png" width="400" alt="同一向量 [3,-2] 在另一组基下的线性组合">
</p>

> 图由 [Linear_Combinations_Span_Bases.ipynb](Linear_Combinations_Span_Bases.ipynb) 生成。

新基同样允许「数对 ↔ 箭头」互译——翻译机制还在，尺子换了。从数到箭头的「配方」变成「$x$ 乘 $\vec{v}_1$、$y$ 乘 $\vec{v}_2$」，不再是「$3\,\hat{\imath}+(-2)\,\hat{\jmath}$」。

两套坐标之间怎样**精确换算**（怎样从 $(3,-2)$ 系统地得到 $\left(\frac{1}{2},\frac{5}{2}\right)$，或反过来），要等到矩阵与线性变换几章才算清楚（见脊柱 [[所有内容串联#chapter-3-matrices-as-linear-transformations]]）。本章只立牌：换基 = 换一套系数的含义。

---

## 3. 线性组合（linear combination）

把上面的手续说成定义：

> 若干向量各自乘上一个标量，再全部加起来，得到的新向量叫做这些向量的一个**线性组合**。

二维两个向量时：

$$
a\,\vec{v} + b\,\vec{w}.
$$

三维三个向量时：

$$
a\,\vec{v} + b\,\vec{w} + c\,\vec{u}.
$$

这正是 [[Vectors]] 里两种运算的合用：先数乘，再加法。后面「张成」「基」都建立在线性组合之上。

---

## 4. 张成（span）：二维三种情形

固定一个标量、让另一个自由变化时，线性组合的终点往往扫出一条**过原点的直线**。  
若让两个标量**同时**自由变化，看「所有可能得到的向量」，二维里常见三种结局：

| 初始两个向量 | 张成出来的东西 |
| --- | --- |
| 方向不同（不共线） | 整个二维平面上的全部向量 |
| 共线（含其中一个为零、另一个非零） | 一条过原点的直线上的全部向量 |
| 都是零向量 | 只剩原点那一个向量 |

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

> **在笔记里直接拖三维（双轨 · 可验收）**  
> - **GitHub 网页预览**（推送后打开本文件的 blob 页）：拖正文里的 **`stl` 块**（官方 3D Viewer；单色、无滑条）。  
> - **本地 Obsidian**（vault 根 = 本仓库 `Linear_Algebra`）：  
>   1. 设置 → 社区插件 → 浏览 → 搜索并安装 **HTML Embed** → 启用；  
>   2. 打开本笔记 → **阅读视图**；  
>   3. 拖下面的 **`html-embed`** 块（彩色 + 滑条；依赖 `assets/figures/vendor/plotly-*.min.js` 与同目录 `*_interactive.html`）。  
> - 静帧 PNG 两边都能看。`stl` 在 Obsidian 里通常只显示为代码——属预期；本地互动靠 `html-embed`。

### 两个向量

在三维空间里取两个指向不同方向的向量，它们的全体线性组合，一般填满某个**过原点的平面**——所有终点落在这个平面上的向量，就是这两个向量的张成。

<p align="center">
<img src="../../assets/figures/3b1b_ch02_span_3d_plane.png" width="420" alt="三维中两向量张成过原点的平面">
</p>

```html-embed
file: assets/figures/3b1b_ch02_span_3d_plane_interactive.html
height: 560
```

> Obsidian：上块可拖转。GitHub：上块只显示为代码 fence，请用下一节的 `stl` 块拖转对照图。

### 再加上第三个向量

三个向量的线性组合：$a\vec{v}+b\vec{w}+c\vec{u}$。

- 若第三个向量**已经落在**前两个所张成的平面上，再怎么调 $c$，也离不开这个平面 → **张成不变**（第三个是「多余」的）。  
- 若第三个指向平面外，缩放它会把那张平面沿其方向来回平移，从而**扫过整个三维空间** → 张成变成全部三维向量。

<p align="center">
<img src="../../assets/figures/3b1b_ch02_span_3d_third.png" width="520" alt="第三向量在平面上或穿出平面">
</p>

**GitHub 预览可拖（左：u 在平面上；右：u 穿出平面）**

左 · u 落在 $\mathrm{span}\{v,w\}$ 上（张成仍是平面）：

```stl
solid span_u_in_plane
  facet normal -0.0377 -0.2565 0.9658
    outer loop
      vertex -2.1726 -2.0330 -0.5524
      vertex 1.5474 -1.4130 -0.2424
      vertex 2.1674 1.9970 0.6876
    endloop
  endfacet
  facet normal -0.0377 -0.2565 0.9658
    outer loop
      vertex -2.1726 -2.0330 -0.5524
      vertex 2.1674 1.9970 0.6876
      vertex -1.5526 1.3770 0.3776
    endloop
  endfacet
  facet normal 0.0377 0.2565 -0.9658
    outer loop
      vertex -2.1674 -1.9970 -0.6876
      vertex 2.1726 2.0330 0.5524
      vertex 1.5526 -1.3770 -0.3776
    endloop
  endfacet
  facet normal 0.0377 0.2565 -0.9658
    outer loop
      vertex -2.1674 -1.9970 -0.6876
      vertex -1.5474 1.4130 0.2424
      vertex 2.1726 2.0330 0.5524
    endloop
  endfacet
  facet normal 0.1793 -0.9525 -0.2460
    outer loop
      vertex -2.1674 -1.9970 -0.6876
      vertex 1.5526 -1.3770 -0.3776
      vertex 1.5474 -1.4130 -0.2424
    endloop
  endfacet
  facet normal 0.1793 -0.9525 -0.2460
    outer loop
      vertex -2.1674 -1.9970 -0.6876
      vertex 1.5474 -1.4130 -0.2424
      vertex -2.1726 -2.0330 -0.5524
    endloop
  endfacet
  facet normal 0.9842 -0.1766 -0.0085
    outer loop
      vertex 1.5526 -1.3770 -0.3776
      vertex 2.1726 2.0330 0.5524
      vertex 2.1674 1.9970 0.6876
    endloop
  endfacet
  facet normal 0.9842 -0.1766 -0.0085
    outer loop
      vertex 1.5526 -1.3770 -0.3776
      vertex 2.1674 1.9970 0.6876
      vertex 1.5474 -1.4130 -0.2424
    endloop
  endfacet
  facet normal -0.1793 0.9525 0.2460
    outer loop
      vertex 2.1726 2.0330 0.5524
      vertex -1.5474 1.4130 0.2424
      vertex -1.5526 1.3770 0.3776
    endloop
  endfacet
  facet normal -0.1793 0.9525 0.2460
    outer loop
      vertex 2.1726 2.0330 0.5524
      vertex -1.5526 1.3770 0.3776
      vertex 2.1674 1.9970 0.6876
    endloop
  endfacet
  facet normal -0.9842 0.1766 0.0085
    outer loop
      vertex -1.5474 1.4130 0.2424
      vertex -2.1674 -1.9970 -0.6876
      vertex -2.1726 -2.0330 -0.5524
    endloop
  endfacet
  facet normal -0.9842 0.1766 0.0085
    outer loop
      vertex -1.5474 1.4130 0.2424
      vertex -2.1726 -2.0330 -0.5524
      vertex -1.5526 1.3770 0.3776
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0121 -0.0482 -0.0493
      vertex 0.0115 -0.0690 0.0000
    endloop
  endfacet
  facet normal -0.1828 0.9062 0.3814
    outer loop
      vertex 0.0115 -0.0690 0.0000
      vertex 0.9235 0.0830 0.0760
      vertex 0.9241 0.1038 0.0267
    endloop
  endfacet
  facet normal -0.1828 0.9062 0.3814
    outer loop
      vertex 0.0115 -0.0690 0.0000
      vertex 0.9241 0.1038 0.0267
      vertex 0.0121 -0.0482 -0.0493
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9235 0.0830 0.0760
      vertex 0.9241 0.1038 0.0267
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0057 0.0009 -0.0698
      vertex 0.0121 -0.0482 -0.0493
    endloop
  endfacet
  facet normal -0.1376 0.3650 0.9208
    outer loop
      vertex 0.0121 -0.0482 -0.0493
      vertex 0.9241 0.1038 0.0267
      vertex 0.9177 0.1529 0.0062
    endloop
  endfacet
  facet normal -0.1376 0.3650 0.9208
    outer loop
      vertex 0.0121 -0.0482 -0.0493
      vertex 0.9177 0.1529 0.0062
      vertex 0.0057 0.0009 -0.0698
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9241 0.1038 0.0267
      vertex 0.9177 0.1529 0.0062
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0041 0.0495 -0.0493
      vertex 0.0057 0.0009 -0.0698
    endloop
  endfacet
  facet normal -0.0117 -0.3899 0.9208
    outer loop
      vertex 0.0057 0.0009 -0.0698
      vertex 0.9177 0.1529 0.0062
      vertex 0.9079 0.2015 0.0267
    endloop
  endfacet
  facet normal -0.0117 -0.3899 0.9208
    outer loop
      vertex 0.0057 0.0009 -0.0698
      vertex 0.9079 0.2015 0.0267
      vertex -0.0041 0.0495 -0.0493
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9177 0.1529 0.0062
      vertex 0.9079 0.2015 0.0267
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0115 0.0690 -0.0000
      vertex -0.0041 0.0495 -0.0493
    endloop
  endfacet
  facet normal 0.1210 -0.9165 0.3814
    outer loop
      vertex -0.0041 0.0495 -0.0493
      vertex 0.9079 0.2015 0.0267
      vertex 0.9005 0.2210 0.0760
    endloop
  endfacet
  facet normal 0.1210 -0.9165 0.3814
    outer loop
      vertex -0.0041 0.0495 -0.0493
      vertex 0.9005 0.2210 0.0760
      vertex -0.0115 0.0690 -0.0000
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9079 0.2015 0.0267
      vertex 0.9005 0.2210 0.0760
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0121 0.0482 0.0493
      vertex -0.0115 0.0690 -0.0000
    endloop
  endfacet
  facet normal 0.1828 -0.9062 -0.3814
    outer loop
      vertex -0.0115 0.0690 -0.0000
      vertex 0.9005 0.2210 0.0760
      vertex 0.8999 0.2002 0.1253
    endloop
  endfacet
  facet normal 0.1828 -0.9062 -0.3814
    outer loop
      vertex -0.0115 0.0690 -0.0000
      vertex 0.8999 0.2002 0.1253
      vertex -0.0121 0.0482 0.0493
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9005 0.2210 0.0760
      vertex 0.8999 0.2002 0.1253
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0057 -0.0009 0.0698
      vertex -0.0121 0.0482 0.0493
    endloop
  endfacet
  facet normal 0.1376 -0.3650 -0.9208
    outer loop
      vertex -0.0121 0.0482 0.0493
      vertex 0.8999 0.2002 0.1253
      vertex 0.9063 0.1511 0.1458
    endloop
  endfacet
  facet normal 0.1376 -0.3650 -0.9208
    outer loop
      vertex -0.0121 0.0482 0.0493
      vertex 0.9063 0.1511 0.1458
      vertex -0.0057 -0.0009 0.0698
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.8999 0.2002 0.1253
      vertex 0.9063 0.1511 0.1458
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0041 -0.0495 0.0493
      vertex -0.0057 -0.0009 0.0698
    endloop
  endfacet
  facet normal 0.0117 0.3899 -0.9208
    outer loop
      vertex -0.0057 -0.0009 0.0698
      vertex 0.9063 0.1511 0.1458
      vertex 0.9161 0.1025 0.1253
    endloop
  endfacet
  facet normal 0.0117 0.3899 -0.9208
    outer loop
      vertex -0.0057 -0.0009 0.0698
      vertex 0.9161 0.1025 0.1253
      vertex 0.0041 -0.0495 0.0493
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9063 0.1511 0.1458
      vertex 0.9161 0.1025 0.1253
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0115 -0.0690 0.0000
      vertex 0.0041 -0.0495 0.0493
    endloop
  endfacet
  facet normal -0.1210 0.9165 -0.3814
    outer loop
      vertex 0.0041 -0.0495 0.0493
      vertex 0.9161 0.1025 0.1253
      vertex 0.9235 0.0830 0.0760
    endloop
  endfacet
  facet normal -0.1210 0.9165 -0.3814
    outer loop
      vertex 0.0041 -0.0495 0.0493
      vertex 0.9235 0.0830 0.0760
      vertex 0.0115 -0.0690 0.0000
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9161 0.1025 0.1253
      vertex 0.9235 0.0830 0.0760
    endloop
  endfacet
  facet normal 0.5421 -0.7763 -0.3218
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.9334 0.0238 0.0760
      vertex 0.9345 0.0626 -0.0156
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9345 0.0626 -0.0156
      vertex 0.9334 0.0238 0.0760
    endloop
  endfacet
  facet normal 0.5002 -0.2756 -0.8209
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.9345 0.0626 -0.0156
      vertex 0.9225 0.1538 -0.0536
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9225 0.1538 -0.0536
      vertex 0.9345 0.0626 -0.0156
    endloop
  endfacet
  facet normal 0.3838 0.4229 -0.8209
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.9225 0.1538 -0.0536
      vertex 0.9043 0.2439 -0.0156
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9043 0.2439 -0.0156
      vertex 0.9225 0.1538 -0.0536
    endloop
  endfacet
  facet normal 0.2610 0.9101 -0.3218
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.9043 0.2439 -0.0156
      vertex 0.8906 0.2802 0.0760
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.8906 0.2802 0.0760
      vertex 0.9043 0.2439 -0.0156
    endloop
  endfacet
  facet normal 0.2038 0.9006 0.3840
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.8906 0.2802 0.0760
      vertex 0.8895 0.2414 0.1676
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.8895 0.2414 0.1676
      vertex 0.8906 0.2802 0.0760
    endloop
  endfacet
  facet normal 0.2456 0.3999 0.8830
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.8895 0.2414 0.1676
      vertex 0.9015 0.1502 0.2056
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9015 0.1502 0.2056
      vertex 0.8895 0.2414 0.1676
    endloop
  endfacet
  facet normal 0.3620 -0.2986 0.8830
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.9015 0.1502 0.2056
      vertex 0.9197 0.0601 0.1676
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9197 0.0601 0.1676
      vertex 0.9015 0.1502 0.2056
    endloop
  endfacet
  facet normal 0.4848 -0.7858 0.3840
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.9197 0.0601 0.1676
      vertex 0.9334 0.0238 0.0760
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9334 0.0238 0.0760
      vertex 0.9197 0.0601 0.1676
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0510 0.0038 -0.0478
      vertex 0.0689 -0.0125 0.0000
    endloop
  endfacet
  facet normal -0.9267 0.0677 0.3696
    outer loop
      vertex 0.0689 -0.0125 0.0000
      vertex 0.2209 0.8235 0.2280
      vertex 0.2030 0.8398 0.1802
    endloop
  endfacet
  facet normal -0.9267 0.0677 0.3696
    outer loop
      vertex 0.0689 -0.0125 0.0000
      vertex 0.2030 0.8398 0.1802
      vertex 0.0510 0.0038 -0.0478
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.2209 0.8235 0.2280
      vertex 0.2030 0.8398 0.1802
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0032 0.0178 -0.0676
      vertex 0.0510 0.0038 -0.0478
    endloop
  endfacet
  facet normal -0.4193 -0.1671 0.8923
    outer loop
      vertex 0.0510 0.0038 -0.0478
      vertex 0.2030 0.8398 0.1802
      vertex 0.1552 0.8538 0.1604
    endloop
  endfacet
  facet normal -0.4193 -0.1671 0.8923
    outer loop
      vertex 0.0510 0.0038 -0.0478
      vertex 0.1552 0.8538 0.1604
      vertex 0.0032 0.0178 -0.0676
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.2030 0.8398 0.1802
      vertex 0.1552 0.8538 0.1604
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0464 0.0215 -0.0478
      vertex 0.0032 0.0178 -0.0676
    endloop
  endfacet
  facet normal 0.3337 -0.3040 0.8923
    outer loop
      vertex 0.0032 0.0178 -0.0676
      vertex 0.1552 0.8538 0.1604
      vertex 0.1056 0.8575 0.1802
    endloop
  endfacet
  facet normal 0.3337 -0.3040 0.8923
    outer loop
      vertex 0.0032 0.0178 -0.0676
      vertex 0.1056 0.8575 0.1802
      vertex -0.0464 0.0215 -0.0478
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1552 0.8538 0.1604
      vertex 0.1056 0.8575 0.1802
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0689 0.0125 -0.0000
      vertex -0.0464 0.0215 -0.0478
    endloop
  endfacet
  facet normal 0.8912 -0.2628 0.3696
    outer loop
      vertex -0.0464 0.0215 -0.0478
      vertex 0.1056 0.8575 0.1802
      vertex 0.0831 0.8485 0.2280
    endloop
  endfacet
  facet normal 0.8912 -0.2628 0.3696
    outer loop
      vertex -0.0464 0.0215 -0.0478
      vertex 0.0831 0.8485 0.2280
      vertex -0.0689 0.0125 -0.0000
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1056 0.8575 0.1802
      vertex 0.0831 0.8485 0.2280
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0510 -0.0038 0.0478
      vertex -0.0689 0.0125 -0.0000
    endloop
  endfacet
  facet normal 0.9267 -0.0677 -0.3696
    outer loop
      vertex -0.0689 0.0125 -0.0000
      vertex 0.0831 0.8485 0.2280
      vertex 0.1010 0.8322 0.2758
    endloop
  endfacet
  facet normal 0.9267 -0.0677 -0.3696
    outer loop
      vertex -0.0689 0.0125 -0.0000
      vertex 0.1010 0.8322 0.2758
      vertex -0.0510 -0.0038 0.0478
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.0831 0.8485 0.2280
      vertex 0.1010 0.8322 0.2758
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0032 -0.0178 0.0676
      vertex -0.0510 -0.0038 0.0478
    endloop
  endfacet
  facet normal 0.4193 0.1671 -0.8923
    outer loop
      vertex -0.0510 -0.0038 0.0478
      vertex 0.1010 0.8322 0.2758
      vertex 0.1488 0.8182 0.2956
    endloop
  endfacet
  facet normal 0.4193 0.1671 -0.8923
    outer loop
      vertex -0.0510 -0.0038 0.0478
      vertex 0.1488 0.8182 0.2956
      vertex -0.0032 -0.0178 0.0676
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1010 0.8322 0.2758
      vertex 0.1488 0.8182 0.2956
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0464 -0.0215 0.0478
      vertex -0.0032 -0.0178 0.0676
    endloop
  endfacet
  facet normal -0.3337 0.3040 -0.8923
    outer loop
      vertex -0.0032 -0.0178 0.0676
      vertex 0.1488 0.8182 0.2956
      vertex 0.1984 0.8145 0.2758
    endloop
  endfacet
  facet normal -0.3337 0.3040 -0.8923
    outer loop
      vertex -0.0032 -0.0178 0.0676
      vertex 0.1984 0.8145 0.2758
      vertex 0.0464 -0.0215 0.0478
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1488 0.8182 0.2956
      vertex 0.1984 0.8145 0.2758
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0689 -0.0125 0.0000
      vertex 0.0464 -0.0215 0.0478
    endloop
  endfacet
  facet normal -0.8912 0.2628 -0.3696
    outer loop
      vertex 0.0464 -0.0215 0.0478
      vertex 0.1984 0.8145 0.2758
      vertex 0.2209 0.8235 0.2280
    endloop
  endfacet
  facet normal -0.8912 0.2628 -0.3696
    outer loop
      vertex 0.0464 -0.0215 0.0478
      vertex 0.2209 0.8235 0.2280
      vertex 0.0689 -0.0125 0.0000
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1984 0.8145 0.2758
      vertex 0.2209 0.8235 0.2280
    endloop
  endfacet
  facet normal 0.9192 0.3149 -0.2364
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.2799 0.8127 0.2280
      vertex 0.2467 0.8430 0.1392
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.2467 0.8430 0.1392
      vertex 0.2799 0.8127 0.2280
    endloop
  endfacet
  facet normal 0.4535 0.5305 -0.7162
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.2467 0.8430 0.1392
      vertex 0.1580 0.8691 0.1024
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1580 0.8691 0.1024
      vertex 0.2467 0.8430 0.1392
    endloop
  endfacet
  facet normal -0.2377 0.6561 -0.7162
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.1580 0.8691 0.1024
      vertex 0.0658 0.8759 0.1392
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.0658 0.8759 0.1392
      vertex 0.1580 0.8691 0.1024
    endloop
  endfacet
  facet normal -0.7495 0.6183 -0.2364
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.0658 0.8759 0.1392
      vertex 0.0241 0.8593 0.2280
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.0241 0.8593 0.2280
      vertex 0.0658 0.8759 0.1392
    endloop
  endfacet
  facet normal -0.7821 0.4392 0.4421
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.0241 0.8593 0.2280
      vertex 0.0573 0.8290 0.3168
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.0573 0.8290 0.3168
      vertex 0.0241 0.8593 0.2280
    endloop
  endfacet
  facet normal -0.3164 0.2237 0.9219
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.0573 0.8290 0.3168
      vertex 0.1460 0.8029 0.3536
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1460 0.8029 0.3536
      vertex 0.0573 0.8290 0.3168
    endloop
  endfacet
  facet normal 0.3748 0.0980 0.9219
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.1460 0.8029 0.3536
      vertex 0.2382 0.7961 0.3168
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.2382 0.7961 0.3168
      vertex 0.1460 0.8029 0.3536
    endloop
  endfacet
  facet normal 0.8866 0.1358 0.4421
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.2382 0.7961 0.3168
      vertex 0.2799 0.8127 0.2280
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.2799 0.8127 0.2280
      vertex 0.2382 0.7961 0.3168
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0367 -0.0345 -0.0486
      vertex 0.0414 -0.0564 0.0000
    endloop
  endfacet
  facet normal -0.6039 0.7028 0.3760
    outer loop
      vertex 0.0414 -0.0564 0.0000
      vertex 0.7558 0.4680 0.1672
      vertex 0.7511 0.4899 0.1186
    endloop
  endfacet
  facet normal -0.6039 0.7028 0.3760
    outer loop
      vertex 0.0414 -0.0564 0.0000
      vertex 0.7511 0.4899 0.1186
      vertex 0.0367 -0.0345 -0.0486
    endloop
  endfacet
  facet normal 0.7922 0.5815 0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.7558 0.4680 0.1672
      vertex 0.7511 0.4899 0.1186
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0105 0.0077 -0.0688
      vertex 0.0367 -0.0345 -0.0486
    endloop
  endfacet
  facet normal -0.3645 0.2071 0.9079
    outer loop
      vertex 0.0367 -0.0345 -0.0486
      vertex 0.7511 0.4899 0.1186
      vertex 0.7249 0.5321 0.0984
    endloop
  endfacet
  facet normal -0.3645 0.2071 0.9079
    outer loop
      vertex 0.0367 -0.0345 -0.0486
      vertex 0.7249 0.5321 0.0984
      vertex 0.0105 0.0077 -0.0688
    endloop
  endfacet
  facet normal 0.7922 0.5815 0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.7511 0.4899 0.1186
      vertex 0.7249 0.5321 0.0984
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0219 0.0453 -0.0486
      vertex 0.0105 0.0077 -0.0688
    endloop
  endfacet
  facet normal 0.0884 -0.4098 0.9079
    outer loop
      vertex 0.0105 0.0077 -0.0688
      vertex 0.7249 0.5321 0.0984
      vertex 0.6925 0.5697 0.1186
    endloop
  endfacet
  facet normal 0.0884 -0.4098 0.9079
    outer loop
      vertex 0.0105 0.0077 -0.0688
      vertex 0.6925 0.5697 0.1186
      vertex -0.0219 0.0453 -0.0486
    endloop
  endfacet
  facet normal 0.7922 0.5815 0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.7249 0.5321 0.0984
      vertex 0.6925 0.5697 0.1186
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0414 0.0564 -0.0000
      vertex -0.0219 0.0453 -0.0486
    endloop
  endfacet
  facet normal 0.4895 -0.7868 0.3760
    outer loop
      vertex -0.0219 0.0453 -0.0486
      vertex 0.6925 0.5697 0.1186
      vertex 0.6730 0.5808 0.1672
    endloop
  endfacet
  facet normal 0.4895 -0.7868 0.3760
    outer loop
      vertex -0.0219 0.0453 -0.0486
      vertex 0.6730 0.5808 0.1672
      vertex -0.0414 0.0564 -0.0000
    endloop
  endfacet
  facet normal 0.7922 0.5815 0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.6925 0.5697 0.1186
      vertex 0.6730 0.5808 0.1672
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0367 0.0345 0.0486
      vertex -0.0414 0.0564 -0.0000
    endloop
  endfacet
  facet normal 0.6039 -0.7028 -0.3760
    outer loop
      vertex -0.0414 0.0564 -0.0000
      vertex 0.6730 0.5808 0.1672
      vertex 0.6777 0.5589 0.2158
    endloop
  endfacet
  facet normal 0.6039 -0.7028 -0.3760
    outer loop
      vertex -0.0414 0.0564 -0.0000
      vertex 0.6777 0.5589 0.2158
      vertex -0.0367 0.0345 0.0486
    endloop
  endfacet
  facet normal 0.7922 0.5815 0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.6730 0.5808 0.1672
      vertex 0.6777 0.5589 0.2158
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0105 -0.0077 0.0688
      vertex -0.0367 0.0345 0.0486
    endloop
  endfacet
  facet normal 0.3645 -0.2071 -0.9079
    outer loop
      vertex -0.0367 0.0345 0.0486
      vertex 0.6777 0.5589 0.2158
      vertex 0.7039 0.5167 0.2360
    endloop
  endfacet
  facet normal 0.3645 -0.2071 -0.9079
    outer loop
      vertex -0.0367 0.0345 0.0486
      vertex 0.7039 0.5167 0.2360
      vertex -0.0105 -0.0077 0.0688
    endloop
  endfacet
  facet normal 0.7922 0.5815 0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.6777 0.5589 0.2158
      vertex 0.7039 0.5167 0.2360
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0219 -0.0453 0.0486
      vertex -0.0105 -0.0077 0.0688
    endloop
  endfacet
  facet normal -0.0884 0.4098 -0.9079
    outer loop
      vertex -0.0105 -0.0077 0.0688
      vertex 0.7039 0.5167 0.2360
      vertex 0.7363 0.4791 0.2158
    endloop
  endfacet
  facet normal -0.0884 0.4098 -0.9079
    outer loop
      vertex -0.0105 -0.0077 0.0688
      vertex 0.7363 0.4791 0.2158
      vertex 0.0219 -0.0453 0.0486
    endloop
  endfacet
  facet normal 0.7922 0.5815 0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.7039 0.5167 0.2360
      vertex 0.7363 0.4791 0.2158
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0414 -0.0564 0.0000
      vertex 0.0219 -0.0453 0.0486
    endloop
  endfacet
  facet normal -0.4895 0.7868 -0.3760
    outer loop
      vertex 0.0219 -0.0453 0.0486
      vertex 0.7363 0.4791 0.2158
      vertex 0.7558 0.4680 0.1672
    endloop
  endfacet
  facet normal -0.4895 0.7868 -0.3760
    outer loop
      vertex 0.0219 -0.0453 0.0486
      vertex 0.7558 0.4680 0.1672
      vertex 0.0414 -0.0564 0.0000
    endloop
  endfacet
  facet normal 0.7922 0.5815 0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.7363 0.4791 0.2158
      vertex 0.7558 0.4680 0.1672
    endloop
  endfacet
  facet normal 0.8642 -0.4216 -0.2745
    outer loop
      vertex 0.9400 0.6900 0.2200
      vertex 0.7913 0.4196 0.1672
      vertex 0.7825 0.4604 0.0769
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.7825 0.4604 0.0769
      vertex 0.7913 0.4196 0.1672
    endloop
  endfacet
  facet normal 0.6437 0.0351 -0.7645
    outer loop
      vertex 0.9400 0.6900 0.2200
      vertex 0.7825 0.4604 0.0769
      vertex 0.7338 0.5387 0.0395
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.7338 0.5387 0.0395
      vertex 0.7825 0.4604 0.0769
    endloop
  endfacet
  facet normal 0.2264 0.6036 -0.7645
    outer loop
      vertex 0.9400 0.6900 0.2200
      vertex 0.7338 0.5387 0.0395
      vertex 0.6737 0.6086 0.0769
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.6737 0.6086 0.0769
      vertex 0.7338 0.5387 0.0395
    endloop
  endfacet
  facet normal -0.1432 0.9509 -0.2745
    outer loop
      vertex 0.9400 0.6900 0.2200
      vertex 0.6737 0.6086 0.0769
      vertex 0.6375 0.6292 0.1672
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.6375 0.6292 0.1672
      vertex 0.6737 0.6086 0.0769
    endloop
  endfacet
  facet normal -0.2486 0.8735 0.4185
    outer loop
      vertex 0.9400 0.6900 0.2200
      vertex 0.6375 0.6292 0.1672
      vertex 0.6463 0.5884 0.2575
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.6463 0.5884 0.2575
      vertex 0.6375 0.6292 0.1672
    endloop
  endfacet
  facet normal -0.0281 0.4168 0.9086
    outer loop
      vertex 0.9400 0.6900 0.2200
      vertex 0.6463 0.5884 0.2575
      vertex 0.6950 0.5101 0.2949
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.6950 0.5101 0.2949
      vertex 0.6463 0.5884 0.2575
    endloop
  endfacet
  facet normal 0.3892 -0.1517 0.9086
    outer loop
      vertex 0.9400 0.6900 0.2200
      vertex 0.6950 0.5101 0.2949
      vertex 0.7551 0.4402 0.2575
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.7551 0.4402 0.2575
      vertex 0.6950 0.5101 0.2949
    endloop
  endfacet
  facet normal 0.7588 -0.4990 0.4185
    outer loop
      vertex 0.9400 0.6900 0.2200
      vertex 0.7551 0.4402 0.2575
      vertex 0.7913 0.4196 0.1672
    endloop
  endfacet
  facet normal -0.7922 -0.5815 -0.1854
    outer loop
      vertex 0.7144 0.5244 0.1672
      vertex 0.7913 0.4196 0.1672
      vertex 0.7551 0.4402 0.2575
    endloop
  endfacet
endsolid span_u_in_plane
```

右 · u 穿出平面（可与 $v,w$ 一起张成全空间）：

```stl
solid span_u_out_plane
  facet normal -0.0377 -0.2565 0.9658
    outer loop
      vertex -2.1726 -2.0330 -0.5524
      vertex 1.5474 -1.4130 -0.2424
      vertex 2.1674 1.9970 0.6876
    endloop
  endfacet
  facet normal -0.0377 -0.2565 0.9658
    outer loop
      vertex -2.1726 -2.0330 -0.5524
      vertex 2.1674 1.9970 0.6876
      vertex -1.5526 1.3770 0.3776
    endloop
  endfacet
  facet normal 0.0377 0.2565 -0.9658
    outer loop
      vertex -2.1674 -1.9970 -0.6876
      vertex 2.1726 2.0330 0.5524
      vertex 1.5526 -1.3770 -0.3776
    endloop
  endfacet
  facet normal 0.0377 0.2565 -0.9658
    outer loop
      vertex -2.1674 -1.9970 -0.6876
      vertex -1.5474 1.4130 0.2424
      vertex 2.1726 2.0330 0.5524
    endloop
  endfacet
  facet normal 0.1793 -0.9525 -0.2460
    outer loop
      vertex -2.1674 -1.9970 -0.6876
      vertex 1.5526 -1.3770 -0.3776
      vertex 1.5474 -1.4130 -0.2424
    endloop
  endfacet
  facet normal 0.1793 -0.9525 -0.2460
    outer loop
      vertex -2.1674 -1.9970 -0.6876
      vertex 1.5474 -1.4130 -0.2424
      vertex -2.1726 -2.0330 -0.5524
    endloop
  endfacet
  facet normal 0.9842 -0.1766 -0.0085
    outer loop
      vertex 1.5526 -1.3770 -0.3776
      vertex 2.1726 2.0330 0.5524
      vertex 2.1674 1.9970 0.6876
    endloop
  endfacet
  facet normal 0.9842 -0.1766 -0.0085
    outer loop
      vertex 1.5526 -1.3770 -0.3776
      vertex 2.1674 1.9970 0.6876
      vertex 1.5474 -1.4130 -0.2424
    endloop
  endfacet
  facet normal -0.1793 0.9525 0.2460
    outer loop
      vertex 2.1726 2.0330 0.5524
      vertex -1.5474 1.4130 0.2424
      vertex -1.5526 1.3770 0.3776
    endloop
  endfacet
  facet normal -0.1793 0.9525 0.2460
    outer loop
      vertex 2.1726 2.0330 0.5524
      vertex -1.5526 1.3770 0.3776
      vertex 2.1674 1.9970 0.6876
    endloop
  endfacet
  facet normal -0.9842 0.1766 0.0085
    outer loop
      vertex -1.5474 1.4130 0.2424
      vertex -2.1674 -1.9970 -0.6876
      vertex -2.1726 -2.0330 -0.5524
    endloop
  endfacet
  facet normal -0.9842 0.1766 0.0085
    outer loop
      vertex -1.5474 1.4130 0.2424
      vertex -2.1726 -2.0330 -0.5524
      vertex -1.5526 1.3770 0.3776
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0121 -0.0482 -0.0493
      vertex 0.0115 -0.0690 0.0000
    endloop
  endfacet
  facet normal -0.1828 0.9062 0.3814
    outer loop
      vertex 0.0115 -0.0690 0.0000
      vertex 0.9235 0.0830 0.0760
      vertex 0.9241 0.1038 0.0267
    endloop
  endfacet
  facet normal -0.1828 0.9062 0.3814
    outer loop
      vertex 0.0115 -0.0690 0.0000
      vertex 0.9241 0.1038 0.0267
      vertex 0.0121 -0.0482 -0.0493
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9235 0.0830 0.0760
      vertex 0.9241 0.1038 0.0267
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0057 0.0009 -0.0698
      vertex 0.0121 -0.0482 -0.0493
    endloop
  endfacet
  facet normal -0.1376 0.3650 0.9208
    outer loop
      vertex 0.0121 -0.0482 -0.0493
      vertex 0.9241 0.1038 0.0267
      vertex 0.9177 0.1529 0.0062
    endloop
  endfacet
  facet normal -0.1376 0.3650 0.9208
    outer loop
      vertex 0.0121 -0.0482 -0.0493
      vertex 0.9177 0.1529 0.0062
      vertex 0.0057 0.0009 -0.0698
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9241 0.1038 0.0267
      vertex 0.9177 0.1529 0.0062
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0041 0.0495 -0.0493
      vertex 0.0057 0.0009 -0.0698
    endloop
  endfacet
  facet normal -0.0117 -0.3899 0.9208
    outer loop
      vertex 0.0057 0.0009 -0.0698
      vertex 0.9177 0.1529 0.0062
      vertex 0.9079 0.2015 0.0267
    endloop
  endfacet
  facet normal -0.0117 -0.3899 0.9208
    outer loop
      vertex 0.0057 0.0009 -0.0698
      vertex 0.9079 0.2015 0.0267
      vertex -0.0041 0.0495 -0.0493
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9177 0.1529 0.0062
      vertex 0.9079 0.2015 0.0267
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0115 0.0690 -0.0000
      vertex -0.0041 0.0495 -0.0493
    endloop
  endfacet
  facet normal 0.1210 -0.9165 0.3814
    outer loop
      vertex -0.0041 0.0495 -0.0493
      vertex 0.9079 0.2015 0.0267
      vertex 0.9005 0.2210 0.0760
    endloop
  endfacet
  facet normal 0.1210 -0.9165 0.3814
    outer loop
      vertex -0.0041 0.0495 -0.0493
      vertex 0.9005 0.2210 0.0760
      vertex -0.0115 0.0690 -0.0000
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9079 0.2015 0.0267
      vertex 0.9005 0.2210 0.0760
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0121 0.0482 0.0493
      vertex -0.0115 0.0690 -0.0000
    endloop
  endfacet
  facet normal 0.1828 -0.9062 -0.3814
    outer loop
      vertex -0.0115 0.0690 -0.0000
      vertex 0.9005 0.2210 0.0760
      vertex 0.8999 0.2002 0.1253
    endloop
  endfacet
  facet normal 0.1828 -0.9062 -0.3814
    outer loop
      vertex -0.0115 0.0690 -0.0000
      vertex 0.8999 0.2002 0.1253
      vertex -0.0121 0.0482 0.0493
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9005 0.2210 0.0760
      vertex 0.8999 0.2002 0.1253
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0057 -0.0009 0.0698
      vertex -0.0121 0.0482 0.0493
    endloop
  endfacet
  facet normal 0.1376 -0.3650 -0.9208
    outer loop
      vertex -0.0121 0.0482 0.0493
      vertex 0.8999 0.2002 0.1253
      vertex 0.9063 0.1511 0.1458
    endloop
  endfacet
  facet normal 0.1376 -0.3650 -0.9208
    outer loop
      vertex -0.0121 0.0482 0.0493
      vertex 0.9063 0.1511 0.1458
      vertex -0.0057 -0.0009 0.0698
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.8999 0.2002 0.1253
      vertex 0.9063 0.1511 0.1458
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0041 -0.0495 0.0493
      vertex -0.0057 -0.0009 0.0698
    endloop
  endfacet
  facet normal 0.0117 0.3899 -0.9208
    outer loop
      vertex -0.0057 -0.0009 0.0698
      vertex 0.9063 0.1511 0.1458
      vertex 0.9161 0.1025 0.1253
    endloop
  endfacet
  facet normal 0.0117 0.3899 -0.9208
    outer loop
      vertex -0.0057 -0.0009 0.0698
      vertex 0.9161 0.1025 0.1253
      vertex 0.0041 -0.0495 0.0493
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9063 0.1511 0.1458
      vertex 0.9161 0.1025 0.1253
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0115 -0.0690 0.0000
      vertex 0.0041 -0.0495 0.0493
    endloop
  endfacet
  facet normal -0.1210 0.9165 -0.3814
    outer loop
      vertex 0.0041 -0.0495 0.0493
      vertex 0.9161 0.1025 0.1253
      vertex 0.9235 0.0830 0.0760
    endloop
  endfacet
  facet normal -0.1210 0.9165 -0.3814
    outer loop
      vertex 0.0041 -0.0495 0.0493
      vertex 0.9235 0.0830 0.0760
      vertex 0.0115 -0.0690 0.0000
    endloop
  endfacet
  facet normal 0.9831 0.1638 0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9161 0.1025 0.1253
      vertex 0.9235 0.0830 0.0760
    endloop
  endfacet
  facet normal 0.5421 -0.7763 -0.3218
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.9334 0.0238 0.0760
      vertex 0.9345 0.0626 -0.0156
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9345 0.0626 -0.0156
      vertex 0.9334 0.0238 0.0760
    endloop
  endfacet
  facet normal 0.5002 -0.2756 -0.8209
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.9345 0.0626 -0.0156
      vertex 0.9225 0.1538 -0.0536
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9225 0.1538 -0.0536
      vertex 0.9345 0.0626 -0.0156
    endloop
  endfacet
  facet normal 0.3838 0.4229 -0.8209
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.9225 0.1538 -0.0536
      vertex 0.9043 0.2439 -0.0156
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9043 0.2439 -0.0156
      vertex 0.9225 0.1538 -0.0536
    endloop
  endfacet
  facet normal 0.2610 0.9101 -0.3218
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.9043 0.2439 -0.0156
      vertex 0.8906 0.2802 0.0760
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.8906 0.2802 0.0760
      vertex 0.9043 0.2439 -0.0156
    endloop
  endfacet
  facet normal 0.2038 0.9006 0.3840
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.8906 0.2802 0.0760
      vertex 0.8895 0.2414 0.1676
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.8895 0.2414 0.1676
      vertex 0.8906 0.2802 0.0760
    endloop
  endfacet
  facet normal 0.2456 0.3999 0.8830
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.8895 0.2414 0.1676
      vertex 0.9015 0.1502 0.2056
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9015 0.1502 0.2056
      vertex 0.8895 0.2414 0.1676
    endloop
  endfacet
  facet normal 0.3620 -0.2986 0.8830
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.9015 0.1502 0.2056
      vertex 0.9197 0.0601 0.1676
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9197 0.0601 0.1676
      vertex 0.9015 0.1502 0.2056
    endloop
  endfacet
  facet normal 0.4848 -0.7858 0.3840
    outer loop
      vertex 1.2000 0.2000 0.1000
      vertex 0.9197 0.0601 0.1676
      vertex 0.9334 0.0238 0.0760
    endloop
  endfacet
  facet normal -0.9831 -0.1638 -0.0819
    outer loop
      vertex 0.9120 0.1520 0.0760
      vertex 0.9334 0.0238 0.0760
      vertex 0.9197 0.0601 0.1676
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0510 0.0038 -0.0478
      vertex 0.0689 -0.0125 0.0000
    endloop
  endfacet
  facet normal -0.9267 0.0677 0.3696
    outer loop
      vertex 0.0689 -0.0125 0.0000
      vertex 0.2209 0.8235 0.2280
      vertex 0.2030 0.8398 0.1802
    endloop
  endfacet
  facet normal -0.9267 0.0677 0.3696
    outer loop
      vertex 0.0689 -0.0125 0.0000
      vertex 0.2030 0.8398 0.1802
      vertex 0.0510 0.0038 -0.0478
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.2209 0.8235 0.2280
      vertex 0.2030 0.8398 0.1802
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0032 0.0178 -0.0676
      vertex 0.0510 0.0038 -0.0478
    endloop
  endfacet
  facet normal -0.4193 -0.1671 0.8923
    outer loop
      vertex 0.0510 0.0038 -0.0478
      vertex 0.2030 0.8398 0.1802
      vertex 0.1552 0.8538 0.1604
    endloop
  endfacet
  facet normal -0.4193 -0.1671 0.8923
    outer loop
      vertex 0.0510 0.0038 -0.0478
      vertex 0.1552 0.8538 0.1604
      vertex 0.0032 0.0178 -0.0676
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.2030 0.8398 0.1802
      vertex 0.1552 0.8538 0.1604
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0464 0.0215 -0.0478
      vertex 0.0032 0.0178 -0.0676
    endloop
  endfacet
  facet normal 0.3337 -0.3040 0.8923
    outer loop
      vertex 0.0032 0.0178 -0.0676
      vertex 0.1552 0.8538 0.1604
      vertex 0.1056 0.8575 0.1802
    endloop
  endfacet
  facet normal 0.3337 -0.3040 0.8923
    outer loop
      vertex 0.0032 0.0178 -0.0676
      vertex 0.1056 0.8575 0.1802
      vertex -0.0464 0.0215 -0.0478
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1552 0.8538 0.1604
      vertex 0.1056 0.8575 0.1802
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0689 0.0125 -0.0000
      vertex -0.0464 0.0215 -0.0478
    endloop
  endfacet
  facet normal 0.8912 -0.2628 0.3696
    outer loop
      vertex -0.0464 0.0215 -0.0478
      vertex 0.1056 0.8575 0.1802
      vertex 0.0831 0.8485 0.2280
    endloop
  endfacet
  facet normal 0.8912 -0.2628 0.3696
    outer loop
      vertex -0.0464 0.0215 -0.0478
      vertex 0.0831 0.8485 0.2280
      vertex -0.0689 0.0125 -0.0000
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1056 0.8575 0.1802
      vertex 0.0831 0.8485 0.2280
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0510 -0.0038 0.0478
      vertex -0.0689 0.0125 -0.0000
    endloop
  endfacet
  facet normal 0.9267 -0.0677 -0.3696
    outer loop
      vertex -0.0689 0.0125 -0.0000
      vertex 0.0831 0.8485 0.2280
      vertex 0.1010 0.8322 0.2758
    endloop
  endfacet
  facet normal 0.9267 -0.0677 -0.3696
    outer loop
      vertex -0.0689 0.0125 -0.0000
      vertex 0.1010 0.8322 0.2758
      vertex -0.0510 -0.0038 0.0478
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.0831 0.8485 0.2280
      vertex 0.1010 0.8322 0.2758
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0032 -0.0178 0.0676
      vertex -0.0510 -0.0038 0.0478
    endloop
  endfacet
  facet normal 0.4193 0.1671 -0.8923
    outer loop
      vertex -0.0510 -0.0038 0.0478
      vertex 0.1010 0.8322 0.2758
      vertex 0.1488 0.8182 0.2956
    endloop
  endfacet
  facet normal 0.4193 0.1671 -0.8923
    outer loop
      vertex -0.0510 -0.0038 0.0478
      vertex 0.1488 0.8182 0.2956
      vertex -0.0032 -0.0178 0.0676
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1010 0.8322 0.2758
      vertex 0.1488 0.8182 0.2956
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0464 -0.0215 0.0478
      vertex -0.0032 -0.0178 0.0676
    endloop
  endfacet
  facet normal -0.3337 0.3040 -0.8923
    outer loop
      vertex -0.0032 -0.0178 0.0676
      vertex 0.1488 0.8182 0.2956
      vertex 0.1984 0.8145 0.2758
    endloop
  endfacet
  facet normal -0.3337 0.3040 -0.8923
    outer loop
      vertex -0.0032 -0.0178 0.0676
      vertex 0.1984 0.8145 0.2758
      vertex 0.0464 -0.0215 0.0478
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1488 0.8182 0.2956
      vertex 0.1984 0.8145 0.2758
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0689 -0.0125 0.0000
      vertex 0.0464 -0.0215 0.0478
    endloop
  endfacet
  facet normal -0.8912 0.2628 -0.3696
    outer loop
      vertex 0.0464 -0.0215 0.0478
      vertex 0.1984 0.8145 0.2758
      vertex 0.2209 0.8235 0.2280
    endloop
  endfacet
  facet normal -0.8912 0.2628 -0.3696
    outer loop
      vertex 0.0464 -0.0215 0.0478
      vertex 0.2209 0.8235 0.2280
      vertex 0.0689 -0.0125 0.0000
    endloop
  endfacet
  facet normal 0.1728 0.9503 0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1984 0.8145 0.2758
      vertex 0.2209 0.8235 0.2280
    endloop
  endfacet
  facet normal 0.9192 0.3149 -0.2364
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.2799 0.8127 0.2280
      vertex 0.2467 0.8430 0.1392
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.2467 0.8430 0.1392
      vertex 0.2799 0.8127 0.2280
    endloop
  endfacet
  facet normal 0.4535 0.5305 -0.7162
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.2467 0.8430 0.1392
      vertex 0.1580 0.8691 0.1024
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1580 0.8691 0.1024
      vertex 0.2467 0.8430 0.1392
    endloop
  endfacet
  facet normal -0.2377 0.6561 -0.7162
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.1580 0.8691 0.1024
      vertex 0.0658 0.8759 0.1392
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.0658 0.8759 0.1392
      vertex 0.1580 0.8691 0.1024
    endloop
  endfacet
  facet normal -0.7495 0.6183 -0.2364
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.0658 0.8759 0.1392
      vertex 0.0241 0.8593 0.2280
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.0241 0.8593 0.2280
      vertex 0.0658 0.8759 0.1392
    endloop
  endfacet
  facet normal -0.7821 0.4392 0.4421
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.0241 0.8593 0.2280
      vertex 0.0573 0.8290 0.3168
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.0573 0.8290 0.3168
      vertex 0.0241 0.8593 0.2280
    endloop
  endfacet
  facet normal -0.3164 0.2237 0.9219
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.0573 0.8290 0.3168
      vertex 0.1460 0.8029 0.3536
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.1460 0.8029 0.3536
      vertex 0.0573 0.8290 0.3168
    endloop
  endfacet
  facet normal 0.3748 0.0980 0.9219
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.1460 0.8029 0.3536
      vertex 0.2382 0.7961 0.3168
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.2382 0.7961 0.3168
      vertex 0.1460 0.8029 0.3536
    endloop
  endfacet
  facet normal 0.8866 0.1358 0.4421
    outer loop
      vertex 0.2000 1.1000 0.3000
      vertex 0.2382 0.7961 0.3168
      vertex 0.2799 0.8127 0.2280
    endloop
  endfacet
  facet normal -0.1728 -0.9503 -0.2592
    outer loop
      vertex 0.1520 0.8360 0.2280
      vertex 0.2799 0.8127 0.2280
      vertex 0.2382 0.7961 0.3168
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0470 -0.0490 0.0171
      vertex -0.0684 0.0000 0.0147
    endloop
  endfacet
  facet normal 0.8923 0.3790 -0.2453
    outer loop
      vertex -0.0684 0.0000 0.0147
      vertex 0.1596 0.1520 1.0787
      vertex 0.1810 0.1030 1.0811
    endloop
  endfacet
  facet normal 0.8923 0.3790 -0.2453
    outer loop
      vertex -0.0684 0.0000 0.0147
      vertex 0.1810 0.1030 1.0811
      vertex -0.0470 -0.0490 0.0171
    endloop
  endfacet
  facet normal 0.2075 0.1383 0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.1596 0.1520 1.0787
      vertex 0.1810 0.1030 1.0811
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0020 -0.0693 0.0095
      vertex -0.0470 -0.0490 0.0171
    endloop
  endfacet
  facet normal 0.3474 0.9150 -0.2052
    outer loop
      vertex -0.0470 -0.0490 0.0171
      vertex 0.1810 0.1030 1.0811
      vertex 0.2300 0.0827 1.0735
    endloop
  endfacet
  facet normal 0.3474 0.9150 -0.2052
    outer loop
      vertex -0.0470 -0.0490 0.0171
      vertex 0.2300 0.0827 1.0735
      vertex 0.0020 -0.0693 0.0095
    endloop
  endfacet
  facet normal 0.2075 0.1383 0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.1810 0.1030 1.0811
      vertex 0.2300 0.0827 1.0735
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0498 -0.0490 -0.0037
      vertex 0.0020 -0.0693 0.0095
    endloop
  endfacet
  facet normal -0.4010 0.9150 -0.0448
    outer loop
      vertex 0.0020 -0.0693 0.0095
      vertex 0.2300 0.0827 1.0735
      vertex 0.2778 0.1030 1.0603
    endloop
  endfacet
  facet normal -0.4010 0.9150 -0.0448
    outer loop
      vertex 0.0020 -0.0693 0.0095
      vertex 0.2778 0.1030 1.0603
      vertex 0.0498 -0.0490 -0.0037
    endloop
  endfacet
  facet normal 0.2075 0.1383 0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.2300 0.0827 1.0735
      vertex 0.2778 0.1030 1.0603
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0684 -0.0000 -0.0147
      vertex 0.0498 -0.0490 -0.0037
    endloop
  endfacet
  facet normal -0.9145 0.3790 0.1418
    outer loop
      vertex 0.0498 -0.0490 -0.0037
      vertex 0.2778 0.1030 1.0603
      vertex 0.2964 0.1520 1.0493
    endloop
  endfacet
  facet normal -0.9145 0.3790 0.1418
    outer loop
      vertex 0.0498 -0.0490 -0.0037
      vertex 0.2964 0.1520 1.0493
      vertex 0.0684 -0.0000 -0.0147
    endloop
  endfacet
  facet normal 0.2075 0.1383 0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.2778 0.1030 1.0603
      vertex 0.2964 0.1520 1.0493
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex 0.0470 0.0490 -0.0171
      vertex 0.0684 -0.0000 -0.0147
    endloop
  endfacet
  facet normal -0.8923 -0.3790 0.2453
    outer loop
      vertex 0.0684 -0.0000 -0.0147
      vertex 0.2964 0.1520 1.0493
      vertex 0.2750 0.2010 1.0469
    endloop
  endfacet
  facet normal -0.8923 -0.3790 0.2453
    outer loop
      vertex 0.0684 -0.0000 -0.0147
      vertex 0.2750 0.2010 1.0469
      vertex 0.0470 0.0490 -0.0171
    endloop
  endfacet
  facet normal 0.2075 0.1383 0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.2964 0.1520 1.0493
      vertex 0.2750 0.2010 1.0469
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0020 0.0693 -0.0095
      vertex 0.0470 0.0490 -0.0171
    endloop
  endfacet
  facet normal -0.3474 -0.9150 0.2052
    outer loop
      vertex 0.0470 0.0490 -0.0171
      vertex 0.2750 0.2010 1.0469
      vertex 0.2260 0.2213 1.0545
    endloop
  endfacet
  facet normal -0.3474 -0.9150 0.2052
    outer loop
      vertex 0.0470 0.0490 -0.0171
      vertex 0.2260 0.2213 1.0545
      vertex -0.0020 0.0693 -0.0095
    endloop
  endfacet
  facet normal 0.2075 0.1383 0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.2750 0.2010 1.0469
      vertex 0.2260 0.2213 1.0545
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0498 0.0490 0.0037
      vertex -0.0020 0.0693 -0.0095
    endloop
  endfacet
  facet normal 0.4010 -0.9150 0.0448
    outer loop
      vertex -0.0020 0.0693 -0.0095
      vertex 0.2260 0.2213 1.0545
      vertex 0.1782 0.2010 1.0677
    endloop
  endfacet
  facet normal 0.4010 -0.9150 0.0448
    outer loop
      vertex -0.0020 0.0693 -0.0095
      vertex 0.1782 0.2010 1.0677
      vertex -0.0498 0.0490 0.0037
    endloop
  endfacet
  facet normal 0.2075 0.1383 0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.2260 0.2213 1.0545
      vertex 0.1782 0.2010 1.0677
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.0000 0.0000 0.0000
      vertex -0.0684 0.0000 0.0147
      vertex -0.0498 0.0490 0.0037
    endloop
  endfacet
  facet normal 0.9145 -0.3790 -0.1418
    outer loop
      vertex -0.0498 0.0490 0.0037
      vertex 0.1782 0.2010 1.0677
      vertex 0.1596 0.1520 1.0787
    endloop
  endfacet
  facet normal 0.9145 -0.3790 -0.1418
    outer loop
      vertex -0.0498 0.0490 0.0037
      vertex 0.1596 0.1520 1.0787
      vertex -0.0684 0.0000 0.0147
    endloop
  endfacet
  facet normal 0.2075 0.1383 0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.1782 0.2010 1.0677
      vertex 0.1596 0.1520 1.0787
    endloop
  endfacet
  facet normal -0.7753 -0.3129 0.5486
    outer loop
      vertex 0.3000 0.2000 1.4000
      vertex 0.1009 0.1520 1.0912
      vertex 0.1408 0.0610 1.0957
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.1408 0.0610 1.0957
      vertex 0.1009 0.1520 1.0912
    endloop
  endfacet
  facet normal -0.2604 -0.8194 0.5106
    outer loop
      vertex 0.3000 0.2000 1.4000
      vertex 0.1408 0.0610 1.0957
      vertex 0.2318 0.0233 1.0816
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.2318 0.0233 1.0816
      vertex 0.1408 0.0610 1.0957
    endloop
  endfacet
  facet normal 0.4468 -0.8194 0.3591
    outer loop
      vertex 0.3000 0.2000 1.4000
      vertex 0.2318 0.0233 1.0816
      vertex 0.3205 0.0610 1.0572
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.3205 0.0610 1.0572
      vertex 0.2318 0.0233 1.0816
    endloop
  endfacet
  facet normal 0.9320 -0.3129 0.1828
    outer loop
      vertex 0.3000 0.2000 1.4000
      vertex 0.3205 0.0610 1.0572
      vertex 0.3551 0.1520 1.0368
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.3551 0.1520 1.0368
      vertex 0.3205 0.0610 1.0572
    endloop
  endfacet
  facet normal 0.9111 0.4034 0.0849
    outer loop
      vertex 0.3000 0.2000 1.4000
      vertex 0.3551 0.1520 1.0368
      vertex 0.3152 0.2430 1.0323
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.3152 0.2430 1.0323
      vertex 0.3551 0.1520 1.0368
    endloop
  endfacet
  facet normal 0.3962 0.9099 0.1229
    outer loop
      vertex 0.3000 0.2000 1.4000
      vertex 0.3152 0.2430 1.0323
      vertex 0.2242 0.2807 1.0464
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.2242 0.2807 1.0464
      vertex 0.3152 0.2430 1.0323
    endloop
  endfacet
  facet normal -0.3110 0.9099 0.2744
    outer loop
      vertex 0.3000 0.2000 1.4000
      vertex 0.2242 0.2807 1.0464
      vertex 0.1355 0.2430 1.0708
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.1355 0.2430 1.0708
      vertex 0.2242 0.2807 1.0464
    endloop
  endfacet
  facet normal -0.7963 0.4034 0.4508
    outer loop
      vertex 0.3000 0.2000 1.4000
      vertex 0.1355 0.2430 1.0708
      vertex 0.1009 0.1520 1.0912
    endloop
  endfacet
  facet normal -0.2075 -0.1383 -0.9684
    outer loop
      vertex 0.2280 0.1520 1.0640
      vertex 0.1009 0.1520 1.0912
      vertex 0.1355 0.2430 1.0708
    endloop
  endfacet
endsolid span_u_out_plane
```

```html-embed
file: assets/figures/3b1b_ch02_span_3d_sweep_interactive.html
height: 560
```

> Obsidian：拖上面的 `html-embed`（可调 $a,b,c$）。GitHub：拖两个 `stl` 块。网格文件亦存于 `assets/figures/3b1b_ch02_span_3d_u_*.stl`；重导：`python _gen_ch02_stl.py`。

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

标准基 $\{\hat{\imath},\hat{\jmath}\}$ 张成全平面且无关，所以是 $\mathbb{R}^2$ 的一组基。  
任意两个不共线的平面向量，同样是 $\mathbb{R}^2$ 的一组基——只是坐标数值与标准基下不同（换算见后文矩阵章）。

---

## 学完后面章节再回来看

1. **不同坐标系（不同基）之间的确切换算** → 矩阵把「新坐标」映成「标准坐标」等；见 [[所有内容串联#chapter-3-matrices-as-linear-transformations]] 及后续复合、换基相关章。  
2. **列空间 / 零空间** 会把「张成」「相关」说成矩阵语言；见脊柱 Chapter 6 一带。  
3. **抽象向量空间**里，「基」的定义形式不变，对象可以不再是箭头；见系列末章接口。

---

## 与谁相连

- 前置（up）：[[Vectors]]（对象 + 加法 / 数乘 + 从原点出发的坐标）。  
- 下级（down）：Chapter 3「矩阵与线性变换」（正文待建；路径见 [[所有内容串联]]）。  
- 联想（related）：可与 MIT 18.06SC 中线性无关 / 基 / 维数条目对照（有笔记后补链）。  
- 被用于（used_by）：矩阵列的张成、维数、特征问题等后续几乎所有主题。

## 谁引用了本页

```dataview
TABLE WITHOUT ID file.link AS "引用了本页的笔记", file.folder AS "所在目录"
FROM ""
WHERE contains(file.outlinks, this.file.link) AND file.name != this.file.name
```
