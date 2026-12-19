# Obsidian vault setup（块内密网 + 笔记同款呈现）

本目录是 **可入库的共享呈现包**：别人或 **Agent** clone 本仓后跑一次 `setup.py`，即可在本机生成与维护者对齐的 `.obsidian/`（插件、图谱参数、HTML Embed 1.0.3、公式 CSS），**不含**个人 `workspace.json` / `graph.json` 会话态。

> `.obsidian/` 仍被根 `.gitignore` 忽略。**真相源在本目录**；生成结果只在本地。  
> 根 [README.md](../../README.md) Quick Start 与本文一致；Agent 以本文件为操作细则。

## Agent 复现清单（按序执行）

1. `git clone https://github.com/XXZY0626/Linear_Algebra.git` → `cd Linear_Algebra`
2. `python tool/obsidian_vault_setup/setup.py`
3. `python tool/obsidian_vault_setup/setup.py --check` → 必须看到 `CHECK OK`，否则不要宣称已复现
4. 启动 Obsidian → **Open folder as vault** → 选中**仓库根**（含 `notebooks/`、`assets/`、`tool/`）
5. 若提示 **Trust author** / **Enable community plugins** → **允许**；不要选「受限模式」长期关掉社区插件
6. 设置 → 社区插件：确认下列已启用（`setup.py` 已写入二进制与 `community-plugins.json`，一般无需再从商店安装）  
   - `folders2graph`（Folders to Graph，已打 `block.*` 补丁）  
   - `html-embed`（必须是包内 **1.0.3**，带 `127.0.0.1` loopback）  
   - `dataview` · `breadcrumbs` · `obsidian-hover-editor` · `in-file-nav-history`
7. **不要**点 Folders to Graph / HTML Embed 的社区「更新」
8. 验收见下表；仅 GitHub 网页阅读笔记则**不必**跑本套（三维看 `stl` 即可）

```bash
git clone https://github.com/XXZY0626/Linear_Algebra.git
cd Linear_Algebra
python tool/obsidian_vault_setup/setup.py
python tool/obsidian_vault_setup/setup.py --check
```

## 验收

| 项 | 期望 |
| --- | --- |
| `setup.py --check` | 打印 `CHECK OK` |
| Vault 根 | Obsidian 打开的是仓库根，不是某个子课夹 |
| `Ctrl+G` 全局图 | 红色根节点「线性代数知识库」→ `notebooks` → 课夹 → 知识点 |
| Ch2 §6 | [Linear_Combinations_Span_Basis.md](../../notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Basis.md) 阅读视图：`html-embed` 可拖且非空白；若仍白屏，用 embed 下「Open … in browser」 |
| Dataview / Breadcrumbs | 笔记末尾 dataview 块与 frontmatter `up`/`down`/`related` 可用 |
| 公式细线 | CSS 片段 `fix-mathjax-operators` 已启用（`appearance.json`） |

### 常见失败

| 现象 | 处理 |
| --- | --- |
| 无社区插件 / 图谱不像密网 | 未跑 `setup.py`，或 Obsidian 打开了错误目录 |
| `html-embed` 白屏 | 被商店「更新」冲掉 1.0.3 → 再跑 `setup.py`；或先 Open in browser |
| Folders to Graph 行为变回官方 | 点了社区「更新」→ 再跑 `setup.py`（会重打 `apply.py` 补丁） |
| `--check` 报 html-embed 版本不对 | 以本包 `plugins/html-embed` 为准，勿用手装商店版覆盖 |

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

改完本机已验证的 `.obsidian` 呈现后，把**共享部分**同步回本目录（勿拷会话态），再提交并 push：

- 插件 `main.js` / `manifest` / 非个人 `data.json`
- `vault/*` 与 snippets
- 升 HTML Embed 或 folders2graph 补丁时：同步副本 + 跑 `setup.py --check` + 实机验收上表
