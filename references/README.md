# references/ 资料目录与两种工程化放置方案

本目录存放**讲义 PDF、外部论文、原始数据集、纯文本草稿备份**。

**铁律**：这些资料严禁与 `src/` 或 `assets/` 混放。`assets/` 只放用于渲染的静态图片 / 音视频，`src/` 只放可复用代码。讲义与论文里的结论请转述为 Markdown 文本或自己重绘的图，不要在 Notebook 里直接引用 PDF 路径。

## 子目录

| 路径 | 内容 |
| --- | --- |
| `courseware/` | MIT 18.06SC / 18.065 课件 PDF、讲义 |
| `papers/` | 论文 PDF |
| `drafts/` | 纯文本草稿备份（`.txt` / `.md`） |
| `datasets/` | 原始数据集（本地缓存默认不入库） |
| `.cache/` | 外链方案下载的大文件缓存（已 gitignore） |

---

## 方案 A：仓库内分类型存放

**适用**：体积小、需要版本化、纯文本或小 PDF（建议单文件 < 10 MB）。

**做法**：直接按类型放进上面四个子目录，正常 `git add` 提交。

**大文件处理**：若单个 PDF / 数据文件超过 10 MB，用 Git LFS 跟踪。在仓库根目录加 `.gitattributes`：

```gitattributes
references/**/*.pdf filter=lfs diff=lfs merge=lfs -text
references/**/*.zip filter=lfs diff=lfs merge=lfs -text
references/datasets/** filter=lfs diff=lfs merge=lfs -text
```

使用前需 `git lfs install`。LFS 有免费额度，超出需付费，长期看不如方案 B 划算。

**优点**：Clone 即得全部资料，离线可用，版本可追溯。
**缺点**：仓库体积随文件增长，二进制 diff 无意义，LFS 超额要花钱。

---

## 方案 B：外链清单 + 本地缓存（推荐用于大文件）

**适用**：大体积 PDF、数据集、视频；不想让仓库变胖；多人协作但资料来源公开。

**做法**：

1. 复制 `manifest.example.csv` 为 `manifest.csv`，每行登记一份资料：

   | 字段 | 含义 |
   | --- | --- |
   | `id` | 唯一标识，如 `mit1806-lecture01` |
   | `title` | 人读标题 |
   | `type` | `courseware` / `paper` / `dataset` / `draft` |
   | `source_url` | 原始下载地址（公开、可复现） |
   | `sha256` | 文件哈希，用于校验完整性 |
   | `local_path` | 下载后的相对路径，必须在 `references/.cache/` 下 |
   | `purpose` | 用途说明，对应哪篇笔记 |

2. 实际文件下载到 `references/.cache/`，该目录已在 `.gitignore` 中，**不入库**。
3. 运行校验脚本：

   ```bash
   python references/fetch_manifest.py --manifest references/manifest.csv
   ```

   脚本会下载缺失文件、校验 SHA-256，失败时报错而不污染目录。

4. 在笔记里只写「结论 + 来源 id」，例如：`（来源：mit1806-lecture01，见 manifest.csv）`，不写本机文件路径。

**优点**：仓库始终轻量；来源可追溯、可校验；换机器只需重跑脚本。
**缺点**：首次使用需要联网；源站失效时需更新 URL。

---

## 混合策略（本项目采用）

- `drafts/` 里的纯文本备份 → **方案 A**，直接入库，体积小且可 diff。
- `courseware/` / `papers/` 的小 PDF → **方案 A**。
- 大 PDF、数据集、视频 → **方案 B**，登记进 `manifest.csv`，本地缓存不入库。
- 所有笔记对资料的引用统一使用 `id`，而不是路径；这样两种方案对上层完全透明。
