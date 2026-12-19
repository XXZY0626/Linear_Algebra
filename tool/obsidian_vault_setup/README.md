# Obsidian vault setup（块内密网 + 笔记同款呈现）

本目录是 **可入库的共享呈现包**：别人（或 Agent）clone 本仓后跑一次 `setup.py`，即可在本机生成与维护者对齐的 `.obsidian/`（插件、图谱参数、HTML Embed 1.0.3、公式 CSS），**不含**个人 `workspace.json` / `graph.json` 会话态。

> `.obsidian/` 仍被根 `.gitignore` 忽略（避免 submodule / 个人缩放态进库）。**真相源在本目录**，生成结果只在本地。

## Agent / 协作者：最短路径

```bash
git clone https://github.com/XXZY0626/Linear_Algebra.git
cd Linear_Algebra
python tool/obsidian_vault_setup/setup.py
python tool/obsidian_vault_setup/setup.py --check
```

然后：

1. Obsidian → **打开文件夹作为库** → 选中**本仓库根**（含 `notebooks/`、`assets/` 的那一层）。
2. 若提示信任作者 / 启用社区插件 → **允许**。
3. **不要**在社区插件里点 Folders to Graph 或 HTML Embed 的「更新」（会冲掉补丁 / loopback）。

### 验收

| 项 | 期望 |
| --- | --- |
| `setup.py --check` | 打印 `CHECK OK` |
| `Ctrl+G` 全局图 | 红色根节点「线性代数知识库」→ `notebooks` → 课夹 → 知识点 |
| Ch2 §6 | [Linear_Combinations_Span_Bases.md](../../notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Bases.md) 阅读视图：`html-embed` 可拖且非空白；若仍白屏，用 embed 下「Open … in browser」 |
| Dataview / Breadcrumbs | 笔记末尾 dataview 块与 frontmatter `up`/`down`/`related` 可用 |
| 公式细线 | CSS 片段 `fix-mathjax-operators` 已启用（`appearance.json`） |

GitHub 网页预览**不需要**本套配置；网页三维看 `stl`，见根 [README.md](../../README.md)。

## 本包包含什么

| 路径 | 作用 |
| --- | --- |
| `vault/community-plugins.json` | 启用插件清单 |
| `vault/app.json` / `core-plugins.json` / `appearance.json` / `hotkeys.json` | 开箱应用与核心插件 |
| `vault/snippets/fix-mathjax-operators.css` | 高 DPI 下 MathJax 细线可见 |
| `plugins/folders2graph/data.json` | 密网过滤、放射布局、根标签（**相对路径**） |
| `plugins/folders2graph/manifest.json` | 插件清单；`main.js` 由 `../Obsidian全局图谱插件工具/apply.py` 生成 |
| `plugins/html-embed/` | **1.0.3 loopback**（`127.0.0.1`），避免 `app://` iframe 空白 WebGL |
| `plugins/dataview` / `breadcrumbs` / `obsidian-hover-editor` / `in-file-nav-history` | 笔记图谱链与阅读辅助 |

**故意不包含：** `workspace.json`、`graph.json`、`cache`、插件 `data-backup*`、个人导航历史（`in-file-nav-history` 安装时重置为空）。

## 与 Folders to Graph 补丁的关系

- 补丁源码：[`../Obsidian全局图谱插件工具/`](../Obsidian全局图谱插件工具/README.md)（`1.2.0+block.1`）
- `setup.py` 会调用 `apply.py` 写入 `.obsidian/plugins/folders2graph/main.js`
- 图谱**业务参数**在本包的 `data.json`，不依赖个人 `graph.json`

## 维护者：更新本包

改完本机已验证的 `.obsidian` 呈现后，把**共享部分**同步回本目录（勿拷会话态），再提交：

- 插件 `main.js` / `manifest` / 非个人 `data.json`
- `vault/*` 与 snippets
- 升 HTML Embed 或 folders2graph 补丁时：同步副本 + 跑 `setup.py --check` + 实机验收上表
