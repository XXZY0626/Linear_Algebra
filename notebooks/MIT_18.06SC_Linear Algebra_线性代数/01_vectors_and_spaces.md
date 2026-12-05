---
type: 知识点
layer: "1_Theoretical_Basics"
tags: [线性代数, 向量空间, 范数, 最小二乘]
status: 草稿
up: []
down: []
related: []
used_by: []
---

# 向量范数与最小二乘

> 课程 18.06SC 的第一块内容。代码验证见同目录的 [01_vectors_and_spaces.ipynb](01_vectors_and_spaces.ipynb)；跨课程入口见 [18.065 课程总览](<../MIT_18.065 数据分析信号处理与机器学习中的矩阵方法/00_course_overview.ipynb>)。

## 一句话定义

**向量范数**把"长度"从二维、三维推广到任意维度；**最小二乘**在方程组无精确解时，给出让误差最小的近似解。两者都是把" closeness（接近程度）"变成可计算的数字。

## 为什么需要它

现实中的数据几乎总是"方程数多于未知数"且带噪声——比如用 20 个观测估 3 个参数，不可能全部满足。最小二乘给出唯一的最优近似；而范数是衡量"误差多大"的尺子，没有它就连"最优"都无法定义。

## 直觉理解

向量 $v=(3,4)$ 的长度是 5（勾股定理），这就是 $\ell_2$ 范数。如果规定"只能横着走再竖着走"，总路程是 $3+4=7$，这就是 $\ell_1$ 范数。不同的范数对应不同的"距离"定义，选择哪种取决于问题。

最小二乘则是：把 $b$ 投影到 $A$ 的列空间上，投影点就是 $Ax$，它离 $b$ 最近——几何上"最短垂线"，代数上"残差平方和最小"。

## 关键要点 / 公式

- **$\ell_2$ 范数**：$\|v\|_2=\sqrt{\sum_i v_i^2}$　　**$\ell_1$ 范数**：$\|v\|_1=\sum_i |v_i|$
- **最小二乘**：给定 $A\in\mathbb{R}^{m\times n}$、$b\in\mathbb{R}^m$，求
  $$x^{*}=\arg\min_x\|Ax-b\|_2$$
- **闭式解**（$A$ 列满秩时）：$x^{*}=(A^{\top}A)^{-1}A^{\top}b$
- **数值实现**：用 SVD 更稳定，避免直接求 $(A^{\top}A)^{-1}$ 带来的条件数放大。
- **易错点**：列不满秩时解不唯一；SVD 实现会给出**最小范数解**。

## 代码验证

[01_vectors_and_spaces.ipynb](01_vectors_and_spaces.ipynb) 里做了两件事：
1. 取 $v=(3,4)$，验证 `vector_norm(v, ord=2)=5`、`ord=1=7`；
2. 构造带噪声的超定方程组，用 `least_squares` 估计参数，残差很小，说明解正确。

## 与谁相连

- 前置（up）：无——这是线性代数的起点。
- 下级（down）：（待补）矩阵分解、正交投影等后续知识点。
- 联想（related）：（待补）18.065 中同一主题的矩阵视角。
- 被用于（used_by）：（待补）后续回归、降维等内容。

## 谁引用了本页

```dataview
TABLE WITHOUT ID file.link AS "引用了本页的笔记", file.folder AS "所在目录"
FROM ""
WHERE contains(file.outlinks, this.file.link) AND file.name != this.file.name
```
