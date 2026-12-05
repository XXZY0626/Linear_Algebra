---
type: 知识点
layer: "1_Theoretical_Basics"
tags: [线性代数, 18.065, 课程总览]
status: 草稿
up: []
down: []
related:
  - "[[01_vectors_and_spaces]]"
used_by: []
---

# 18.065 课程总览

> MIT 18.065 *Matrix Methods in Data Analysis, Signal Processing, and Machine Learning*（Spring 2018）。代码入口见 [00_course_overview.ipynb](00_course_overview.ipynb)。

## 一句话定义
18.065 把 [[01_vectors_and_spaces|18.06SC]] 的矩阵理论接到**低秩近似、SVD、优化与机器学习**，回答"这些矩阵方法怎么用在数据上"。

## 为什么需要它
线性代数本身讲结构，18.065 讲这些结构在数据场景里的用途：矩阵分解怎么做降维、最小二乘怎么做回归、低秩假设怎么压缩信息。它是从"数学"走向"机器学习"的桥。

## 计划笔记
- `01_svd_and_low_rank.ipynb`：SVD 与低秩近似（待建）
- `02_least_squares_and_regression.ipynb`：最小二乘与回归（待建）
- `03_pca.ipynb`：PCA 与降维（待建）

## 与 18.06SC 的关系
- 18.06SC 讲"矩阵为什么这样定义"；18.065 讲"这些矩阵方法怎么用在数据和机器学习里"。
- 两门课共享 SVD / 最小二乘 / 低秩三个主题，在 `notebooks/README.md` 的主题对照表里维护互链。
- 本页 `related` 指向 [[01_vectors_and_spaces]]，在图谱里形成跨课程连线。

## 与谁相连
- 联想（related）：[[01_vectors_and_spaces]] —— 18.06SC 的基础，本课程的起点。
- 全局串联：[[线性代数知识地图]]。
