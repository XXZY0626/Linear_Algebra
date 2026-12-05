# assets/ 静态资源约定

本目录**只存放非代码性质的静态文件**，且唯一目的是服务于 `README.md` 与 `notebooks/*.ipynb` 的渲染展示。

## 允许存放

| 子目录 | 内容 | 格式 |
| --- | --- | --- |
| `diagrams/` | 架构图、示意图、公式结构图 | SVG（优先）、PNG |
| `figures/` | 收敛曲线、矩阵热力图、推导关键步骤截图 | PNG、SVG |
| `media/` | 演示动图、音频、视频 | GIF、MP4、MP3 |

## 严禁存放

- 任何 `.py`、`.ipynb` 或其他代码文件
- 讲义 PDF、论文、原始数据集、纯文本草稿 → 放 `references/`
- `requirements.txt`、配置文件、README 草稿
- 本机绝对路径的截图引用或其他机器无法解析的资源

## 引用规范（必须使用相对路径）

| 引用位置 | 正确写法 | 错误写法 |
| --- | --- | --- |
| 根目录 `README.md` | `![向量空间](assets/diagrams/vector-space.svg)` | `![...](C:\Users\...)` |
| `notebooks/xx.ipynb` | `![SVD](../assets/diagrams/svd.svg)` | `![...](assets/diagrams/svd.svg)` |
| Notebook Python | `display(Image('../assets/figures/loss.png'))` | `Image('/home/me/...')` |

Clone 到本地或 Docker 容器后，所有图片必须仍能渲染；凡是依赖某台机器目录结构的引用都视为缺陷。

## 命名建议

- 小写英文 + 连字符或下划线，例如 `svd-geometry.svg`、`least-squares-residual.png`
- 避免中文路径、空格和特殊字符
- 图片内文字尽量用英文或公式，避免跨机器字体缺失
