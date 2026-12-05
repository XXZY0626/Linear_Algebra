# src/ 模块约定

这里只放**从 notebook 推导中提炼出的可复用函数**，不放实验、不画图、不写死数据路径。

## 现有模块

| 模块 | 内容 | 数学背景 |
| --- | --- | --- |
| `linear_ops.py` | `vector_norm`, `matrix_rank`, `eigen_decomposition`, `svd`, `least_squares`, `pca` | MIT 18.06SC / 18.065 |

## 新增函数的要求

1. 函数必须有类型注解与 docstring，docstring 中写明数学定义。
2. 只接受数组 / 标量作为输入，不直接读取 `assets/` 或 `references/` 中的文件。
3. 每个函数在 `notebooks/` 中至少有一篇推导笔记对应，笔记里用 `from src import xxx` 验证。
4. 数值实现优先调用 `numpy.linalg`，避免手写不稳定算法。
5. 若函数需要可视化，绘图代码留在 notebook，不进 `src/`。

## 从 Notebook 导入

笔记实际位于 `notebooks/<课程目录>/`，因此要向上两级才是仓库根目录：

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd().parent.parent))

from src.linear_ops import svd, least_squares
```
