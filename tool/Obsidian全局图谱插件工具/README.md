# Folders to Graph 补丁：1.2.0+block.1（Linear_Algebra 块内密网）

- 上游：[Folders to Graph](https://github.com/ratibus11/folders2graph) 1.2.0，MIT
- 本线：从主项目 `layered.23` **分叉**，专供本块仓库；与 PML 的 `layered.*` **分治**，勿混用版本号
- 位置：`tool/Obsidian全局图谱插件工具/` → `apply.py` 写入仓库根 `.obsidian/plugins/folders2graph/main.js`  
- **协作者 / Agent**：优先跑 [`../obsidian_vault_setup/setup.py`](../obsidian_vault_setup/README.md)（会调用本 `apply.py`，并安装 `data.json` 与其它插件）

## 块内目标

- 展示：`线性代数知识库` → `notebooks` → 两门 MIT 课夹 → 课内知识点 md（关联可密）
- 隐藏：README / `*目录.md` / `*串联.md` 等元文件与工程夹（由 `data.json` 的 `hidePathPatterns` / `folderFilterList`）
- **不**默认透明 `notebooks`（与 PML 全局图不同：块内保留 notebooks 层）

## 用法

```bash
cd tool/Obsidian全局图谱插件工具
python apply.py
python apply.py --check
python apply.py --out %TEMP%\f2g-la.js
node test_patch.js %TEMP%\f2g-la.js
```

改完后：**禁用/启用插件或重启 Obsidian**。  
**不要**点 Folders to Graph 的社区插件「更新」（会冲掉 `block.*`）。协作者请走 `obsidian_vault_setup/setup.py`，不要只手拷 `main.js`。

## 修改历史

| 版本 | 日期 | 说明 |
| --- | --- | --- |
| **`1.2.0+block.1`** | 2026-12-05 | 自 PML `layered.23` 分叉落地本仓；透明夹/路径隐藏/放射布局/课夹锥/rest 空隙等能力可用；块内 `data.json` 按密网调参 |

## 安全自检

- 上游 `upstream/main.js` SHA-256 须为官方 1.2.0：`0be17834…`
- 仅布局与本地 `data.json`；无网络 / `eval`
- `.obsidian/` 不提交；本 `tool/` **入库**，便于组织仓管理补丁源码
