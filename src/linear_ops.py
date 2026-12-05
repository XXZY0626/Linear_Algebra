"""线性代数核心运算：可复现、可测试、只依赖 numpy。

约定：
- 所有输入先转为 numpy 数组，不修改调用方数据。
- 数值函数返回 numpy 数组或标量，不返回绘图对象。
- 每个函数对应 notebooks/ 中的一次推导，docstring 里给出数学定义。
"""

from __future__ import annotations

import numpy as np


def vector_norm(v: np.ndarray, ord: int | float | str = 2) -> float:
    """向量范数 ||v||_ord。ord=2 为欧氏范数，ord=1 为曼哈顿范数。"""
    arr = np.asarray(v)
    if arr.ndim != 1:
        raise ValueError(f"vector_norm 需要一维向量，得到 shape={arr.shape}")
    return float(np.linalg.norm(arr, ord=ord))


def matrix_rank(A: np.ndarray, tol: float | None = None) -> int:
    """矩阵秩：基于 SVD 的数值秩，tol 为奇异值阈值。"""
    return int(np.linalg.matrix_rank(np.asarray(A), tol=tol))


def eigen_decomposition(A: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """方阵特征值分解 A @ v = lambda * v。

    返回 (eigenvalues, eigenvectors)，eigenvectors 按列排列。
    """
    arr = np.asarray(A)
    if arr.ndim != 2 or arr.shape[0] != arr.shape[1]:
        raise ValueError(f"eigen_decomposition 需要方阵，得到 shape={arr.shape}")
    return np.linalg.eig(arr)


def svd(A: np.ndarray, full_matrices: bool = False):
    """奇异值分解 A = U @ diag(S) @ Vh。

    返回 (U, S, Vh)，S 为降序奇异值一维数组。
    """
    return np.linalg.svd(np.asarray(A), full_matrices=full_matrices)


def least_squares(A: np.ndarray, b: np.ndarray) -> np.ndarray:
    """最小二乘解 argmin_x ||A @ x - b||_2，使用 SVD 稳定求解。"""
    A_arr = np.asarray(A)
    b_arr = np.asarray(b)
    x, *_ = np.linalg.lstsq(A_arr, b_arr, rcond=None)
    return x


def pca(X: np.ndarray, n_components: int):
    """主成分分析：中心化后对协方差矩阵做 SVD。

    返回 (principal_axes, scores, explained_variance_ratio)。
    - principal_axes: shape (n_features, n_components)，每列一个主成分方向
    - scores: 样本在主成分上的投影，shape (n_samples, n_components)
    """
    arr = np.asarray(X, dtype=float)
    if arr.ndim != 2:
        raise ValueError(f"pca 需要二维矩阵，得到 shape={arr.shape}")
    centered = arr - arr.mean(axis=0, keepdims=True)
    U, S, _ = np.linalg.svd(centered, full_matrices=False)
    k = min(n_components, S.size)
    axes = U[:, :k]
    scores = centered @ axes
    ratio = (S[:k] ** 2) / np.sum(S**2)
    return axes, scores, ratio
