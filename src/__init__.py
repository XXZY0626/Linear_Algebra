"""src: 从 notebooks/ 提炼出的线性代数核心模块。"""

from .linear_ops import (
    vector_norm,
    matrix_rank,
    eigen_decomposition,
    svd,
    least_squares,
    pca,
)

__all__ = [
    "vector_norm",
    "matrix_rank",
    "eigen_decomposition",
    "svd",
    "least_squares",
    "pca",
]
